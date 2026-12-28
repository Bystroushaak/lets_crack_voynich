#!/usr/bin/env python3
"""
M111: Block-Move `17 x 4` Wheel Reconstruction Solver (Exact Quarter EM + Hungarian Quarter
Alignment + Block 2-Opt Swaps + Block SA + Carrier/Stem Polish) — Directly Solving the Open
Search Bottleneck From `opus_astrolab/2026-12-26_pieces`.

Why `opus_astrolab`'s exchange solver stalled on `PieceWheel` at B's density:
  1. Single-stem / single-group exchange moves cannot permute the 17 sign labels of one quarter
     as a block to align them with the other three quarters.
  2. In `four_copies.Corpus`, `TOP_ENDINGS = 15` collapses 53 of `PieceWheel`'s 68 equal endings
     into one `<OTHER>` bucket, dropping initial quarter purity from ~0.99 to ~0.78.

What M111 does:
  1. Tests our `Block17x4Solver` on THREE 100%-RT B-density plants:
       - `PLANT_OPUS_E15`  : exact 1:1 `opus_astrolab` `PieceWheel` plant (`TOP_ENDINGS=15`,
                             600 stems, `seam 4 = 8.274`, `truth = 7.940`)
       - `PLANT_OPUS_E68`  : same `PieceWheel` plant keeping all 68 endings (`TOP_ENDINGS=68`)
       - `PLANT_B_LIKE_E15`: realistic 100%-RT B-density plant whose 15 endings match Currier B's
                             actual ending frequencies AND whose middle `M` carries the 17 signs
                             inside each of 4 quarters (`carrier M`, 600 stems, exact B mirror!)
  2. Once calibrated to recover truth and beat `seam 4` decisively on the plants, runs the EXACT
     SAME `Block17x4Solver` on real Currier B (`ZL` & `IT`) vs within-line shuffled nulls under:
       - `b_split` (`pme_split`, `carrier M`, exact 1:1 with `opus_astrolab/pieces`)
       - `clean_split` (dropout-free morphological split keeping `lchedy`/`olkeedy`/`raiin`, `carrier M`)
"""

from __future__ import annotations

import importlib.util
import math
import os
import random
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

import harness
import probes

_spec_fc = importlib.util.spec_from_file_location(
    "four_copies", RESULTS / "2026-12-26_lab_four_copies/machine.py"
)
fc = importlib.util.module_from_spec(_spec_fc)
_spec_fc.loader.exec_module(fc)

_spec_pc = importlib.util.spec_from_file_location(
    "opus_pieces", RESULTS / "2026-12-26_lab_pieces/machine.py"
)
pc = importlib.util.module_from_spec(_spec_pc)
_spec_pc.loader.exec_module(pc)

SIGNS, QUARTERS = 17, 4


# ---------------------------------------------------------------------------
# Fast Vectorized Exact Objective & Block Moves for `17 x 4` Model
# ---------------------------------------------------------------------------

def exact_loglik(ns: np.ndarray, nq: np.ndarray, nc: np.ndarray) -> float:
    """
    Exact log-likelihood of `fc.Model` (up to constant word-unigram terms):
      sum xlx(ns) - sum xlx(ns.sum(1)) + sum xlx(nq) - sum xlx(nq.sum(1)) - sum xlx(nc)
    """
    return float(
        fc.xlogx(ns) - fc.xlogx(ns.sum(1))
        + fc.xlogx(nq) - fc.xlogx(nq.sum(1))
        - fc.xlogx(nc)
    )


def build_trans_matrix(corpus) -> np.ndarray:
    V = len(corpus.types)
    tr = np.zeros((V, V), dtype=float)
    t = corpus.train
    np.add.at(tr, (t[:, 0], t[:, 2]), 1.0)
    return tr


def recompute_counts(sign: np.ndarray, quarter: np.ndarray, corpus) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    t = corpus.train
    ns = np.zeros((SIGNS, SIGNS), dtype=float)
    np.add.at(ns, (sign[t[:, 0]], sign[t[:, 2]]), 1.0)
    nq = np.zeros((corpus.n_end, QUARTERS), dtype=float)
    np.add.at(nq, (t[:, 1], quarter[t[:, 2]]), 1.0)
    nc = np.zeros((SIGNS, QUARTERS), dtype=float)
    np.add.at(nc, (sign, quarter), corpus.unigram)
    return ns, nq, nc


def fit_best_quarters(corpus, restarts: int = 12, seed: int = 11100) -> tuple[np.ndarray, float, float]:
    """Fit pure `seam 4` (`1 x 4`) from multiple starts to get maximum-likelihood quarters."""
    best_m = None
    best_tr = 1e18
    for k in range(restarts):
        m = fc.Model(corpus, 1, QUARTERS, np.random.default_rng(seed + k), smart=(k < 4))
        fc.fit(m, sweeps=40)
        tb = m.bits(corpus.train)
        if tb < best_tr:
            best_tr = tb
            best_m = m
    assert best_m is not None
    return best_m.quarter.copy(), float(best_m.bits(corpus.train)), float(best_m.bits(corpus.test))


def align_quarter_hungarian(
    sign: np.ndarray,
    quarter: np.ndarray,
    q_target: int,
    trans: np.ndarray,
    corpus,
) -> tuple[np.ndarray, bool]:
    """
    Exact Hungarian block permutation of all 17 sign labels inside `q_target` against the other
    three quarters `q' != q_target`. Evaluates the exact full objective before accepting.
    """
    ns0, nq0, nc0 = recompute_counts(sign, quarter, corpus)
    l0 = exact_loglik(ns0, nq0, nc0)

    in_q = (quarter == q_target)
    ext = ~in_q
    if not np.any(in_q) or not np.any(ext):
        return sign, False

    # Reference transition counts strictly among the other 3 quarters
    ext_idx = np.where(ext)[0]
    tr_ext = trans[np.ix_(ext_idx, ext_idx)]
    s_ext = sign[ext_idx]
    ref_ns = np.zeros((SIGNS, SIGNS), dtype=float)
    # Vectorized aggregation of (s_ext[i], s_ext[j]) weighted by tr_ext[i, j]
    M_ext = np.zeros((len(ext_idx), SIGNS), dtype=float)
    M_ext[np.arange(len(ext_idx)), s_ext] = 1.0
    ref_ns = M_ext.T @ tr_ext @ M_ext

    # Smoothed log-probabilities for outgoing (b -> s') and incoming (s' -> b)
    row_sum = ref_ns.sum(1, keepdims=True)
    col_sum = ref_ns.sum(0, keepdims=True)
    p_out = (ref_ns + 0.5) / (row_sum + 0.5 * SIGNS)
    p_in = (ref_ns + 0.5) / (col_sum + 0.5 * SIGNS)
    lp_out = np.log(p_out)  # [b, s']
    lp_in = np.log(p_in)    # [s', b]

    # Transitions between each local sign `a` in `q_target` and external signs `s'`
    q_idx = np.where(in_q)[0]
    M_q = np.zeros((len(q_idx), SIGNS), dtype=float)
    M_q[np.arange(len(q_idx)), sign[q_idx]] = 1.0
    out_q_ext = M_q.T @ trans[np.ix_(q_idx, ext_idx)] @ M_ext  # [a, s']
    in_ext_q = M_ext.T @ trans[np.ix_(ext_idx, q_idx)] @ M_q   # [s', a]

    # Score matrix W[a, b] = assigning local sign `a` in `q_target` to global sign `b`
    W = out_q_ext @ lp_out.T + in_ext_q.T @ lp_in  # [a, b]
    _, col_ind = linear_sum_assignment(-W)

    cand = sign.copy()
    cand[in_q] = col_ind[sign[in_q]]
    ns1, nq1, nc1 = recompute_counts(cand, quarter, corpus)
    if exact_loglik(ns1, nq1, nc1) > l0 + 1e-6:
        return cand, True
    return sign, False


def block_2opt_quarter(
    sign: np.ndarray,
    quarter: np.ndarray,
    q_target: int,
    trans: np.ndarray,
    corpus,
    nq_fixed: np.ndarray,
) -> tuple[np.ndarray, bool]:
    """
    Exact block 2-opt swap of sign labels `(a, b)` inside `q_target` using fast 17x17 block
    transition matrices (handles quadratic `q -> q` terms exactly!).
    """
    in_q = (quarter == q_target)
    ext = ~in_q
    q_idx = np.where(in_q)[0]
    ext_idx = np.where(ext)[0]
    if len(q_idx) == 0:
        return sign, False

    M_q = np.zeros((len(q_idx), SIGNS), dtype=float)
    M_q[np.arange(len(q_idx)), sign[q_idx]] = 1.0
    M_e = np.zeros((len(ext_idx), SIGNS), dtype=float)
    M_e[np.arange(len(ext_idx)), sign[ext_idx]] = 1.0

    T_qq = M_q.T @ trans[np.ix_(q_idx, q_idx)] @ M_q
    T_qe = M_q.T @ trans[np.ix_(q_idx, ext_idx)] @ M_e
    T_eq = M_e.T @ trans[np.ix_(ext_idx, q_idx)] @ M_q
    T_ee = M_e.T @ trans[np.ix_(ext_idx, ext_idx)] @ M_e
    u_q = M_q.T @ corpus.unigram[q_idx]  # [SIGNS]

    # Precompute constant parts of nc for other quarters
    nc_other = np.zeros((SIGNS, QUARTERS), dtype=float)
    for qq in range(QUARTERS):
        if qq != q_target:
            mask = (quarter == qq)
            np.add.at(nc_other[:, qq], sign[mask], corpus.unigram[mask])
    const_term = fc.xlogx(nq_fixed) - fc.xlogx(nq_fixed.sum(1)) - fc.xlogx(nc_other)

    perm = np.arange(SIGNS)

    def eval_perm(p: np.ndarray) -> float:
        # Permute rows/cols of T_qq, rows of T_qe, cols of T_eq, entries of u_q
        inv = np.empty(SIGNS, dtype=int)
        inv[p] = np.arange(SIGNS)
        ns = T_ee + T_qq[np.ix_(inv, inv)] + T_qe[inv, :] + T_eq[:, inv]
        return float(fc.xlogx(ns) - fc.xlogx(ns.sum(1)) - fc.xlogx(u_q[inv]) + const_term)

    cur = eval_perm(perm)
    changed = False
    for _ in range(4):
        imp = False
        for a in range(SIGNS):
            for b in range(a + 1, SIGNS):
                perm[a], perm[b] = perm[b], perm[a]
                sc = eval_perm(perm)
                if sc > cur + 1e-7:
                    cur = sc
                    imp = True
                    changed = True
                else:
                    perm[a], perm[b] = perm[b], perm[a]
        if not imp:
            break

    if changed:
        cand = sign.copy()
        cand[in_q] = perm[sign[in_q]]
        return cand, True
    return sign, False


def block_sa_align(
    sign: np.ndarray,
    quarter: np.ndarray,
    trans: np.ndarray,
    corpus,
    rng: random.Random,
    steps: int = 800,
) -> np.ndarray:
    """
    Fast simulated annealing over all 4 quarter permutations simultaneously (17x17 block matrices),
    escaping local optima where two quarters are jointly misaligned.
    """
    # Partition transitions into 4x4 block matrices of size 17x17!
    q_indices = [np.where(quarter == q)[0] for q in range(QUARTERS)]
    Ms = []
    u_qs = []
    for q in range(QUARTERS):
        idx = q_indices[q]
        M = np.zeros((len(idx), SIGNS), dtype=float)
        if len(idx) > 0:
            M[np.arange(len(idx)), sign[idx]] = 1.0
        Ms.append(M)
        u_qs.append(M.T @ corpus.unigram[idx] if len(idx) > 0 else np.zeros(SIGNS))

    T_blk = [
        [Ms[q1].T @ trans[np.ix_(q_indices[q1], q_indices[q2])] @ Ms[q2] for q2 in range(QUARTERS)]
        for q1 in range(QUARTERS)
    ]

    perms = [np.arange(SIGNS) for _ in range(QUARTERS)]
    invs = [np.arange(SIGNS) for _ in range(QUARTERS)]

    def eval_all() -> float:
        ns = np.zeros((SIGNS, SIGNS), dtype=float)
        for q1 in range(QUARTERS):
            i1 = invs[q1]
            for q2 in range(QUARTERS):
                ns += T_blk[q1][q2][np.ix_(i1, invs[q2])]
        # Note: u_q[inv] sum of xlx is invariant under permutation! Only ns changes!
        return float(fc.xlogx(ns) - fc.xlogx(ns.sum(1)))

    cur = eval_all()
    best_sc = cur
    best_perms = [p.copy() for p in perms]

    for st in range(steps):
        temp = max(0.05, 18.0 * (1.0 - st / steps))
        q = rng.randrange(1, QUARTERS)  # keep q=0 as gauge anchor!
        a, b = rng.sample(range(SIGNS), 2)
        p = perms[q]
        p[a], p[b] = p[b], p[a]
        invs[q][p[a]] = a
        invs[q][p[b]] = b
        sc = eval_all()
        if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
            cur = sc
            if cur > best_sc:
                best_sc = cur
                best_perms = [x.copy() for x in perms]
        else:
            p[a], p[b] = p[b], p[a]
            invs[q][p[a]] = a
            invs[q][p[b]] = b

    out = sign.copy()
    for q in range(QUARTERS):
        out[q_indices[q]] = best_perms[q][sign[q_indices[q]]]
    return out


def group_exchange_sweep(
    sign: np.ndarray,
    quarter: np.ndarray,
    groups: list[np.ndarray],
    trans: np.ndarray,
    corpus,
    allow_quarter_move: bool = False,
) -> tuple[np.ndarray, np.ndarray, int]:
    """Move each carrier group `(q, piece)` to the best sign (or best `(sign, quarter)`)."""
    ns, nq, nc = recompute_counts(sign, quarter, corpus)
    moved = 0
    V = len(corpus.types)
    for g in groups:
        if len(g) == 0:
            continue
        col = trans[:, g].sum(1)
        row = trans[g, :].sum(0)
        sc = float(trans[np.ix_(g, g)].sum())
        col[g] = 0.0
        row[g] = 0.0
        vl = np.bincount(sign, weights=col, minlength=SIGNS).astype(float)
        vr = np.bincount(sign, weights=row, minlength=SIGNS).astype(float)
        uw = float(corpus.unigram[g].sum())
        s0 = int(sign[g[0]])
        q0 = int(quarter[g[0]])
        ve = corpus.left_end[g].sum(0)

        ns[:, s0] -= vl
        ns[s0, :] -= vr
        ns[s0, s0] -= sc
        nq[:, q0] -= ve
        nc[s0, q0] -= uw

        if allow_quarter_move:
            gain = (
                fc.sign_gain(ns, vl, vr, sc)[:, None]
                + fc.quarter_gain(nq, ve)[None, :]
                - (fc.xlx(nc + uw) - fc.xlx(nc))
            )
            s1, q1 = np.unravel_index(int(np.argmax(gain)), gain.shape)
            s1, q1 = int(s1), int(q1)
        else:
            gain = fc.sign_gain(ns, vl, vr, sc) - (fc.xlx(nc[:, q0] + uw) - fc.xlx(nc[:, q0]))
            s1, q1 = int(np.argmax(gain)), q0

        ns[:, s1] += vl
        ns[s1, :] += vr
        ns[s1, s1] += sc
        nq[:, q1] += ve
        nc[s1, q1] += uw
        sign[g] = s1
        quarter[g] = q1
        moved += int((s1, q1) != (s0, q0))
    return sign, quarter, moved


def stem_polish(
    sign: np.ndarray,
    quarter: np.ndarray,
    corpus,
    sweeps: int = 3,
    fix_quarter: bool = False,
) -> tuple[np.ndarray, np.ndarray]:
    """Single-stem exchange polish (either joint `(s, q)` or sign-only)."""
    m = fc.Model(corpus, SIGNS, QUARTERS, np.random.default_rng(1), False)
    m.sign = sign.copy()
    m.quarter = quarter.copy()
    pc.set_counts(m)
    for _ in range(sweeps):
        if fix_quarter:
            moved = 0
            for w in range(len(corpus.types)):
                li, ln = corpus.left[w]
                ri, rn = corpus.right[w]
                vl = np.bincount(m.sign[li], weights=ln, minlength=SIGNS).astype(float)
                vr = np.bincount(m.sign[ri], weights=rn, minlength=SIGNS).astype(float)
                sc, s0, q0, uw = corpus.selfc[w], m.sign[w], m.quarter[w], corpus.unigram[w]
                m.ns[:, s0] -= vl
                m.ns[s0, :] -= vr
                m.ns[s0, s0] -= sc
                m.nc[s0, q0] -= uw
                g = fc.sign_gain(m.ns, vl, vr, sc) - (fc.xlx(m.nc[:, q0] + uw) - fc.xlx(m.nc[:, q0]))
                s = int(np.argmax(g))
                m.ns[:, s] += vl
                m.ns[s, :] += vr
                m.ns[s, s] += sc
                m.nc[s, q0] += uw
                moved += int(s != s0)
                m.sign[w] = s
            if moved == 0:
                break
        else:
            if m.sweep() == 0:
                break
    return m.sign, m.quarter


def solve_block_17x4(
    corpus,
    carrier_piece: int | None,
    restarts: int = 8,
    seed: int = 11111,
    polish_stems: bool = True,
) -> tuple[fc.Model, float, float]:
    """
    Full Block `17 x 4` Solver:
      1. Exact `seam 4` quarters (12 restarts).
      2. Inside each quarter, group stems by `(q, carrier_piece)` (if `carrier_piece` is given)
         and assign distinct initial signs `0..16` to the top-17 groups in each quarter!
      3. Alternate:
           - Group/carrier exchange sweeps (allow moving groups across signs and optionally quarters)
           - Block SA across all 4 quarter permutations simultaneously
           - Exact Hungarian alignment per quarter (`q = 0..3`)
           - Exact Block 2-Opt swaps per quarter (`q = 0..3`)
      4. Final joint stem `(s, q)` polish + final Hungarian + Block 2-Opt alignment!
    """
    trans = build_trans_matrix(corpus)
    q_init, seam_tr, seam_ev = fit_best_quarters(corpus, restarts=12, seed=seed)

    rng_py = random.Random(seed + 50)
    best_model = None
    best_tr_bits = 1e18

    for r in range(restarts):
        quarter = q_init.copy()
        sign = np.zeros(len(corpus.types), dtype=int)

        if carrier_piece is not None:
            # Build initial (q, piece) groups; give top-17 pieces in each quarter distinct signs 0..16!
            by_q: list[dict[str, list[int]]] = [{} for _ in range(QUARTERS)]
            for i, ty in enumerate(corpus.types):
                by_q[int(quarter[i])].setdefault(ty.split("|")[carrier_piece], []).append(i)
            groups = []
            for q in range(QUARTERS):
                # Sort pieces by total frequency in quarter q
                pcs = sorted(by_q[q].items(), key=lambda kv: -float(corpus.unigram[kv[1]].sum()))
                perm17 = list(range(SIGNS))
                rng_py.shuffle(perm17)
                for rank, (_, idxs) in enumerate(pcs):
                    g = np.array(idxs, dtype=int)
                    groups.append(g)
                    sign[g] = perm17[rank % SIGNS]
        else:
            # Pure stem mode: initialize by smart_start signs or random
            if r < 2:
                _, s0 = fc.smart_start(corpus, SIGNS, QUARTERS, np.random.default_rng(seed + 100 + r))
                sign = s0.copy()
            else:
                sign = np.array([rng_py.randrange(SIGNS) for _ in range(len(corpus.types))], dtype=int)
            groups = [np.array([i], dtype=int) for i in range(len(corpus.types))]

        # Outer block-alignment cycles
        for cyc in range(4):
            # (a) Local group exchange
            for _ in range(10):
                sign, quarter, mv = group_exchange_sweep(
                    sign, quarter, groups, trans, corpus, allow_quarter_move=(cyc >= 1 and carrier_piece is not None)
                )
                if mv == 0:
                    break
            # (b) Block SA across all 4 quarters simultaneously!
            sign = block_sa_align(sign, quarter, trans, corpus, rng_py, steps=900 if cyc < 2 else 450)
            # (c) Exact Hungarian + Block 2-Opt sweep across all 4 quarters
            for _ in range(3):
                any_chg = False
                _, nq_cur, _ = recompute_counts(sign, quarter, corpus)
                for q in range(QUARTERS):
                    sign, ch1 = align_quarter_hungarian(sign, quarter, q, trans, corpus)
                    sign, ch2 = block_2opt_quarter(sign, quarter, q, trans, corpus, nq_cur)
                    any_chg = any_chg or ch1 or ch2
                if not any_chg:
                    break
            # (d) Re-group if carrier_piece and allow individual boundary stems to fix wrong initial quarters!
            if polish_stems and cyc == 2:
                sign, quarter = stem_polish(sign, quarter, corpus, sweeps=6, fix_quarter=False)
                if carrier_piece is not None:
                    # Rebuild clean groups after stem quarter repair
                    by_q2: dict[tuple[int, str], list[int]] = {}
                    for i, ty in enumerate(corpus.types):
                        by_q2.setdefault((int(quarter[i]), ty.split("|")[carrier_piece]), []).append(i)
                    groups = [np.array(v, dtype=int) for v in by_q2.values()]

        if polish_stems:
            sign, quarter = stem_polish(sign, quarter, corpus, sweeps=8, fix_quarter=False)
            _, nq_cur, _ = recompute_counts(sign, quarter, corpus)
            for q in range(QUARTERS):
                sign, _ = align_quarter_hungarian(sign, quarter, q, trans, corpus)
                sign, _ = block_2opt_quarter(sign, quarter, q, trans, corpus, nq_cur)

        m = fc.Model(corpus, SIGNS, QUARTERS, np.random.default_rng(1), False)
        m.sign = sign
        m.quarter = quarter
        pc.set_counts(m)
        tb = float(m.bits(corpus.train))
        if tb < best_tr_bits:
            best_tr_bits = tb
            best_model = m

    assert best_model is not None
    return best_model, seam_tr, seam_ev


# ---------------------------------------------------------------------------
# Realistic B-Mirror 100%-RT Plant (15 Endings Like B, Carrier M, 600 Stems)
# ---------------------------------------------------------------------------

def build_b_mirror_plant(seed: int = 11177) -> tuple[dict, dict]:
    """
    100%-RT plant mirroring Currier B's exact ending count (15 endings -> 4 quarters) AND
    carrier-M structure (`P` = 7 prefixes with B-like frequencies, `M` carries the 17 signs
    per quarter = 68 distinct middles, ~500-600 stems total at B's exact density!).
    """
    rng = random.Random(seed)
    stream = probes.load_latin_stream(40000)
    key = list(range(SIGNS))
    rng.shuffle(key)
    sign_of = {lt: s for s, lt in enumerate(key)}

    # 15 endings partitioned cleanly into 4 quarters (like B's 15 top endings!)
    end_to_q = [i % QUARTERS for i in range(15)]
    rng.shuffle(end_to_q)
    # 7 prefixes with Zipf weights (like B's P having 7 values)
    p_wts = [1.0 / (i + 1) for i in range(7)]
    # Each (s, q) has a unique middle M_{s}_{q} (68 middles) + 7 prefixes -> up to 476 stems,
    # plus 2 middle variants per cell -> ~650 stems (exact B density!)
    m_wts = [1.0, 0.45]

    by_folio, at, truth = {}, 0, {}
    for folio, paras in harness.load_b("zl").items():
        lines = []
        for para in paras:
            for ln in para:
                n = len(ln.words)
                if at + n > len(stream):
                    break
                lines.append(stream[at : at + n])
                at += n
        if not lines:
            break
        written = []
        for r, lts in enumerate(lines):
            q = 0
            ws = []
            for lt in lts:
                s = sign_of[lt]
                pf = rng.choices(range(7), weights=p_wts, k=1)[0]
                mv = rng.choices(range(2), weights=m_wts, k=1)[0]
                e = (q * 4 + s + r) % 15
                w = f"P{pf}|M{s}q{q}v{mv}_e{e}"
                ws.append(w)
                q = end_to_q[e]
            # Strict 100% RT verification
            q_chk, dec = 0, []
            for w in ws:
                stem, e_s = w.split("_")
                m_part = stem.split("|")[1]
                s_dec = int(m_part.split("q")[0][1:])
                q_dec = int(m_part.split("q")[1].split("v")[0])
                assert q_dec == q_chk, "B_MIRROR RT FAIL"
                dec.append(key[s_dec])
                q_chk = end_to_q[int(e_s[1:])]
            assert dec == lts, "B_MIRROR RT FAIL"
            written.append(ws)
        by_folio[folio] = written

    for lines in by_folio.values():
        for ln in lines:
            for w in ln:
                stem = w.split("_")[0]
                m_part = stem.split("|")[1]
                s_dec = int(m_part.split("q")[0][1:])
                q_dec = int(m_part.split("q")[1].split("v")[0])
                truth[stem] = (s_dec, q_dec)
    return by_folio, truth


# Dropout-free morphological split for real B (keeps lchedy/olkeedy/raiin!)
SUFS = (
    "eedy", "edy", "ody", "ady", "dy", "eey", "ey", "y",
    "aiin", "ain", "iin", "in", "ol", "al", "or", "ar",
    "am", "om", "l", "r", "s", "m", "n", "o",
)


def clean_b_split(w: str) -> tuple[str, str]:
    m_p = re.match(r"^(qo|q|o|d|y|s|l|r)(?=[ktpfcs])", w)
    p = m_p.group(1) if m_p else ""
    rest = w[len(p) :]
    e = ""
    body = rest
    for sf in SUFS:
        if rest.endswith(sf) and len(rest) > len(sf):
            e = sf
            body = rest[: -len(sf)]
            break
    return f"{p}|{body}", e


def run_benchmark(
    label: str,
    by_folio: dict,
    split_fn,
    carrier_piece: int | None,
    top_endings: int = 15,
    truth: dict | None = None,
    restarts: int = 8,
) -> None:
    old_te = fc.TOP_ENDINGS
    fc.TOP_ENDINGS = top_endings
    try:
        odd, even = harness.odd_even_split(by_folio)
        corpus = fc.Corpus({f: by_folio[f] for f in odd}, {f: by_folio[f] for f in even}, split_fn)
    finally:
        fc.TOP_ENDINGS = old_te

    m_blk, seam_tr, seam_ev = solve_block_17x4(corpus, carrier_piece=carrier_piece, restarts=restarts, seed=11111)
    blk_tr = float(m_blk.bits(corpus.train))
    blk_ev = float(m_blk.bits(corpus.test))

    extra = ""
    if truth is not None:
        tm = fc.Model(corpus, SIGNS, QUARTERS, np.random.default_rng(1), False)
        tm.sign = np.array([truth[x][0] for x in corpus.types])
        tm.quarter = np.array([truth[x][1] for x in corpus.types])
        pc.set_counts(tm)
        tr_bits = float(tm.bits(corpus.test))
        w = corpus.unigram
        ts = [truth[x][0] for x in corpus.types]
        tq = [truth[x][1] for x in corpus.types]
        sp = fc.purity(m_blk.sign, ts, w)
        qp = fc.purity(m_blk.quarter, tq, w)
        extra = f" | truth={tr_bits:.3f} | purity sign={sp:.3f} q={qp:.3f}"

    print(
        f"  {label:22s} (V={len(corpus.types):3d}, E={corpus.n_end:2d}) | "
        f"seam4={seam_ev:.3f} | BLOCK_17x4={blk_ev:.3f} (dSeam={blk_ev-seam_ev:+.3f}, tr={blk_tr:.3f}){extra}",
        flush=True,
    )


def main() -> None:
    print("=" * 124)
    print("M111: BLOCK-MOVE `17 x 4` SOLVER (EXACT QUARTER EM + HUNGARIAN + BLOCK 2-OPT + BLOCK SA) ON PLANTS & CURRIER B")
    print("=" * 124)

    print("\n--- 1. Calibration on 100%-RT B-Density Plants (Solving `opus_astrolab/pieces` Search Bottleneck!) ---")
    plant_opus, truth_opus = pc.plant_folios()
    # (a) Exact 1:1 with opus_astrolab/pieces (TOP_ENDINGS=15, carrier P=0)
    run_benchmark("PLANT_OPUS (E15, cP)", plant_opus, pc.plant_split, carrier_piece=0, top_endings=15, truth=truth_opus, restarts=10)
    # (b) Same PieceWheel plant keeping all 68 endings (shows why E15 hurt quarter purity!)
    run_benchmark("PLANT_OPUS (E68, cP)", plant_opus, pc.plant_split, carrier_piece=0, top_endings=68, truth=truth_opus, restarts=10)
    # (c) Pure stem mode (no carrier assumption!) on E68
    run_benchmark("PLANT_OPUS (E68, stem)", plant_opus, pc.plant_split, carrier_piece=None, top_endings=68, truth=truth_opus, restarts=8)
    # (d) Realistic B-mirror plant: 15 endings like B, 7 prefixes, carrier M=1, ~600 stems!
    plant_bm, truth_bm = build_b_mirror_plant(seed=11177)
    run_benchmark("PLANT_BMIRROR (E15,cM)", plant_bm, pc.plant_split, carrier_piece=1, top_endings=15, truth=truth_bm, restarts=10)

    print("\n--- 2. Real Currier B (`ZL` & `IT`) vs Within-Line Shuffled Null Under Calibrated `BLOCK_17x4` ---")
    for rd in ("zl", "it"):
        b = fc.b_folios(rd)
        sh = pc.shuffled(b, random.Random(11))
        # Exact 1:1 with opus_astrolab/pieces (`pme_split`, carrier M=1)
        run_benchmark(f"B {rd.upper()} (pme, cM)", b, pc.b_split, carrier_piece=1, top_endings=15, restarts=10)
        run_benchmark(f"NULL {rd.upper()} (pme, cM)", sh, pc.b_split, carrier_piece=1, top_endings=15, restarts=10)
        # Dropout-free morphological split (keeps lchedy/olkeedy/raiin!)
        run_benchmark(f"B {rd.upper()} (clean, cM)", b, clean_b_split, carrier_piece=1, top_endings=15, restarts=10)
        run_benchmark(f"NULL {rd.upper()} (clean, cM)", sh, clean_b_split, carrier_piece=1, top_endings=15, restarts=10)
        # Pure stem mode (no carrier assumption!)
        run_benchmark(f"B {rd.upper()} (clean, stem)", b, clean_b_split, carrier_piece=None, top_endings=15, restarts=8)


def run_b_only() -> None:
    print("\n--- 2b. Complete Real Currier B (`ZL` & `IT`) vs Within-Line Shuffled Null Under Calibrated `BLOCK_17x4` ---", flush=True)
    for rd in ("zl", "it"):
        b = fc.b_folios(rd)
        sh = pc.shuffled(b, random.Random(11))
        run_benchmark(f"B {rd.upper()} (pme, cM)", b, pc.b_split, carrier_piece=1, top_endings=15, restarts=6)
        run_benchmark(f"NULL {rd.upper()} (pme, cM)", sh, pc.b_split, carrier_piece=1, top_endings=15, restarts=6)
        run_benchmark(f"B {rd.upper()} (clean, cM)", b, clean_b_split, carrier_piece=1, top_endings=15, restarts=6)
        run_benchmark(f"NULL {rd.upper()} (clean, cM)", sh, clean_b_split, carrier_piece=1, top_endings=15, restarts=6)


def run_it_only() -> None:
    print("\n--- 2c. Complete Real Currier B (`IT`) vs Within-Line Shuffled Null Under Calibrated `BLOCK_17x4` ---", flush=True)
    b = fc.b_folios("it")
    sh = pc.shuffled(b, random.Random(11))
    run_benchmark("B IT (pme, cM)", b, pc.b_split, carrier_piece=1, top_endings=15, restarts=4)
    run_benchmark("NULL IT (pme, cM)", sh, pc.b_split, carrier_piece=1, top_endings=15, restarts=4)
    run_benchmark("B IT (clean, cM)", b, clean_b_split, carrier_piece=1, top_endings=15, restarts=4)
    run_benchmark("NULL IT (clean, cM)", sh, clean_b_split, carrier_piece=1, top_endings=15, restarts=4)


if __name__ == "__main__":
    if "--b-only" in sys.argv:
        run_b_only()
    elif "--it-only" in sys.argv:
        run_it_only()
    else:
        main()
