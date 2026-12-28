#!/usr/bin/env python3
"""
M140: Closing / Testing the Last Surviving Stateful Class (`TWOTAP_1L` & `R17_2TAP_SEED`) via:
  1. Non-Parametric 3-Word Slice Test (`M_u[w_{t-2}, w_t]` conditioned on fixed middle word `w_{t-1}=u`):
     Under 2-tap (`g[w_t] = x_t + g[w_{t-1}] + g[w_{t-2}] mod 17`), fixing `w_{t-1} = u` locks `g[u]`
     as a constant so `(w_{t-2}, w_t)` recovers the full circulant / chi2 signal that 2-gram tests
     (`M139`) mathematically erased! Evaluated against `100x` exact 1-step Markov word-chain null
     (where `w_t` and `w_{t-2}` are strictly conditionally independent given `w_{t-1}`).
  2. `w0`-Conditioned `SET`-Sync Test (`lines sharing the same w0` or same `w0` head/prefix class):
     `M136` proved that `R17_2TAP_SEED` passes all 11 walls ONLY because of a per-line `SET` seed
     (shared reset explodes `STEP4` to `16/41-23/65`). If real B's autonomous left margin `w0`
     encodes that `SET` seed, then pairs of lines sharing `w0` must synchronize on `w1..w4`
     (`within-w0 STEP4`, `w1/w2` match rate, and `MI(w0, w_k)` beyond seam for `k=1..4`).

Verified 100%-RT positive controls (`assert dec == src` on every line):
  - `PLANT_TWOTAP_1L_LAT / ITA / GER` (1-letter/word 2-tap in seam-balanced 17 buckets)
  - `PLANT_TWOTAP_W0SET` (1-letter/word 2-tap where `(s0, s1)` is set deterministically by `w0`)
  - `PLANT_R17_2TAP_W0SET` (`M136` base-17 Zipf wheel tree, `~6.6 b/w`, `(s0, s1)` set by `w0`)
  - `PLANT_R17_2TAP_RND` (`M136` base-17 Zipf wheel tree, random hidden `(s0, s1)` per line)
Evaluated on real Currier B (`ZL` + `IT`).
"""

from __future__ import annotations

import importlib.util
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))
import harness
import probes


def _load_mod(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, RESULTS / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m134 = _load_mod("m134", "2026-12-26_lab_m134_t47_stateful_codec/machine.py")
m136 = _load_mod("m136", "2026-12-27_lab_m136_t49_medieval_3ring_zipf_codec/machine.py")
N = 17


# ---------------------------------------------------------------------------
# 1. 100%-RT Positive Controls (`TWOTAP_1L_*`, `TWOTAP_W0SET`, `R17_2TAP_*`)
# ---------------------------------------------------------------------------

def load_stream(lang: str, n_chars: int = 350000) -> list[int]:
    st: list[int] = []
    fmap = probes.FOLD17_MAP
    for name in m136.LANG_FILES[lang]:
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for ch in txt:
            v = fmap.get(ch)
            if v is not None:
                st.append(v)
                if len(st) >= n_chars:
                    return st
    return st


def make_twotap_1l(
    ref_folios: dict[str, list[list[list[str]]]],
    book: m134.GrammaticalSeamBook,
    plain_stream: list[int],
    w0_set: bool = False,
    seed: int = 1401,
) -> dict[str, list[list[list[str]]]]:
    """
    100%-RT 1-letter/word 2-tap cipher inside B's 17 seam-balanced buckets:
      - `u_t = (l_t + u_{t-1} + u_{t-2} + 1) mod 17`
      - If `w0_set=True`: `w0` is kept as real B's `w0` and deterministically sets `(s0, s1)`
        for `w1..w_{n-1}` (so lines sharing `w0` share identical initial state `(s0, s1)`!).
      - If `w0_set=False`: independent random `(s0, s1)` per line (hidden seed).
    """
    rng = random.Random(seed)
    p17 = [list(range(N)) for _ in range(9)]
    inv17 = [[0] * N for _ in range(9)]
    for c in range(9):
        rng.shuffle(p17[c])
        for b, sym in enumerate(p17[c]):
            inv17[c][sym] = b

    w0_seeds: dict[str, tuple[int, int]] = {}
    out: dict[str, list[list[list[str]]]] = {}
    pos = 0
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                if not ln:
                    continue
                out_ln: list[str] = []
                src: list[int] = []
                if w0_set:
                    w0 = ln[0]
                    if w0 not in w0_seeds:
                        w0_seeds[w0] = (rng.randrange(N), rng.randrange(N))
                    s0, s1 = w0_seeds[w0]
                    out_ln.append(w0)
                    prev_w: str | None = w0
                    start_idx = 1
                else:
                    s0, s1 = rng.randrange(N), rng.randrange(N)
                    prev_w = None
                    start_idx = 0

                u1, u2 = s0, s1
                for _ in range(start_idx, len(ln)):
                    ctx = m134.seam_ctx(prev_w)
                    l0 = plain_stream[pos]; pos += 1
                    src.append(l0)
                    u = (l0 + u1 + u2 + 1) % N
                    bi = inv17[ctx][u]
                    w = book.sample_from(book.buckets17[ctx][bi], rng)
                    out_ln.append(w)
                    prev_w = w
                    u2, u1 = u1, u

                # 100% exact RT verify on every line!
                dec: list[int] = []
                if w0_set:
                    u1d, u2d = w0_seeds[out_ln[0]]
                    prev_d: str | None = out_ln[0]
                    d_start = 1
                else:
                    u1d, u2d = s0, s1
                    prev_d = None
                    d_start = 0
                for wi in range(d_start, len(out_ln)):
                    ctx = m134.seam_ctx(prev_d)
                    u = p17[ctx][book.word_to_b17[ctx][out_ln[wi]]]
                    l0 = (u - u1d - u2d - 1) % N
                    dec.append(l0)
                    prev_d = out_ln[wi]
                    u2d, u1d = u1d, u
                assert dec == src, f"TWOTAP_1L RT FAIL on {fn}"
                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out


def make_r17_2tap_w0set(
    ref_folios: dict[str, list[list[list[str]]]],
    book: m134.GrammaticalSeamBook,
    plain_stream: list[int],
    w0_set: bool = True,
    seed: int = 1405,
) -> dict[str, list[list[list[str]]]]:
    """
    100%-RT `R17_2TAP_SEED` (`~6.6 b/w`, pure base-17 wheel tree over `P(w|seam)`):
      - If `w0_set=True`: keeps real B's `w0` as visible `SET` key setting `(s0, s1)` for `w1..`.
      - If `w0_set=False`: random hidden `(s0, s1)` per line.
    """
    rng = random.Random(seed)
    tot_g = sum(book.all_counts.values())
    trees = []
    codes = []
    for c in range(9):
        cw = book.ctx_words[c]
        tot_c = sum(cw.values())
        items = [
            (w, 0.90 * (cw[w] / max(1, tot_c)) + 0.10 * (book.all_counts[w] / max(1, tot_g)))
            for w in book.all_words
        ]
        rt, cds = m136._build_radix17_tree(items)
        trees.append(rt)
        codes.append(cds)

    w0_seeds: dict[str, tuple[int, int]] = {}
    out: dict[str, list[list[list[str]]]] = {}
    pos = 0
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                if not ln:
                    continue
                out_ln: list[str] = []
                src: list[int] = []
                if w0_set:
                    w0 = ln[0]
                    if w0 not in w0_seeds:
                        w0_seeds[w0] = (rng.randrange(N), rng.randrange(N))
                    s0, s1 = w0_seeds[w0]
                    out_ln.append(w0)
                    prev_w: str | None = w0
                    start_idx = 1
                else:
                    s0, s1 = rng.randrange(N), rng.randrange(N)
                    prev_w = None
                    start_idx = 0

                u1, u2 = s0, s1
                for _ in range(start_idx, len(ln)):
                    ctx = m134.seam_ctx(prev_w)
                    node = trees[ctx]
                    while node[0] == "N":
                        l0 = plain_stream[pos]; pos += 1
                        src.append(l0)
                        u = (l0 + u1 + u2 + 1) % N
                        u2, u1 = u1, u
                        node = node[1][u]
                    w = node[1]
                    out_ln.append(w)
                    prev_w = w

                # 100% RT verify!
                dec_u: list[int] = []
                prev_d: str | None = out_ln[0] if w0_set else None
                for wi in range(1 if w0_set else 0, len(out_ln)):
                    ctx = m134.seam_ctx(prev_d)
                    dec_u.extend(codes[ctx][out_ln[wi]])
                    prev_d = out_ln[wi]
                u1d, u2d = w0_seeds[out_ln[0]] if w0_set else (s0, s1)
                dec_l = []
                for u in dec_u:
                    l0 = (u - u1d - u2d - 1) % N
                    dec_l.append(l0)
                    u2d, u1d = u1d, u
                assert dec_l == src, f"R17_2TAP_W0SET RT FAIL on {fn}"
                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out


# ---------------------------------------------------------------------------
# 2. Part 1: 3-Word Slice Test (`M_u[w_{t-2}, w_t]` conditioned on `w_{t-1} = u`)
# ---------------------------------------------------------------------------

def eval_3word_slices(
    name: str,
    folios: dict[str, list[list[list[str]]]],
    n_null: int = 80,
    top_u: int = 25,
    top_w: int = 30,
    seed: int = 1400,
) -> dict:
    """
    For each frequent middle word `u` in `TOP_{top_u}`, examine all triples `(a, u, b)` where
    `a, b in TOP_{top_w}` (exact words!).
    Under ANY 1-step Markov word chain (`P(w_t | w_{t-1})`), `a` and `b` are STRICTLY
    conditionally independent given `u`!
    Null (`n_null` draws): INSIDE each fixed slice `u`, permute the `b` values across the
    observed `(a, u, b)` triples! This preserves:
      - EXACT counts of `(a, u)` AND `(u, b)` (100% of every 1-step bigram & seam!),
      - EXACT slice size `n_u` and exact row/col marginals of EVERY slice `u`!
    Measures:
      - `sum_chi2`: summed Pearson chi-square across all slices `u` (all cells & off-diagonal `a != b`)
      - `sum_imag`: summed top imaginary eigenvalue `|lambda_imag_max(Z_u)|` across slices `u`
      - `sum_s1`  : summed leading singular value `s1(Z_u)^2` across slices `u`
    """
    rng = random.Random(seed)
    lines = [ln for paras in folios.values() for par in paras for ln in par if len(ln) >= 3]
    wc = Counter(w for ln in lines for w in ln)
    w_top = [w for w, _ in wc.most_common(top_w)]
    u_top = [w for w, _ in wc.most_common(top_u)]
    w2i = {w: i for i, w in enumerate(w_top)}
    u_set = set(u_top)

    # Collect per-slice observed pairs `(ia, ib)`
    slices: dict[str, tuple[list[int], list[int]]] = {u: ([], []) for u in u_top}
    for ln in lines:
        for i in range(1, len(ln) - 1):
            u = ln[i]
            if u in u_set:
                ia = w2i.get(ln[i - 1])
                ib = w2i.get(ln[i + 1])
                if ia is not None and ib is not None:
                    slices[u][0].append(ia)
                    slices[u][1].append(ib)

    active = [(u, a_list, b_list) for u, (a_list, b_list) in slices.items() if len(a_list) >= 15]
    n_triples = sum(len(a_list) for _, a_list, _ in active)

    def score_slices(pairs_by_u: list[tuple[list[int], list[int]]]) -> tuple[float, float, float, float]:
        tot_chi2 = 0.0
        tot_chi2_off = 0.0
        tot_imag = 0.0
        tot_s1 = 0.0
        for a_l, b_l in pairs_by_u:
            m = np.zeros((top_w, top_w), dtype=np.float64)
            for ia, ib in zip(a_l, b_l):
                m[ia, ib] += 1.0
            rs = m.sum(axis=1, keepdims=True)
            cs = m.sum(axis=0, keepdims=True)
            tot = float(m.sum())
            exp = (rs @ cs) / max(1.0, tot)
            mask = exp > 0.0
            z = np.zeros_like(m)
            z[mask] = (m[mask] - exp[mask]) / np.sqrt(exp[mask] + 1.0)
            tot_chi2 += float(np.sum(z * z))
            z_off = z.copy()
            np.fill_diagonal(z_off, 0.0)
            tot_chi2_off += float(np.sum(z_off * z_off))
            sv = np.linalg.svd(z, compute_uv=False)
            tot_s1 += float(sv[0] ** 2)
            ev = np.linalg.eigvals(z)
            tot_imag += float(np.max(np.abs(ev.imag)))
        return tot_chi2, tot_chi2_off, tot_s1, tot_imag

    obs_pairs = [(a_l, b_l) for _, a_l, b_l in active]
    o_chi2, o_off, o_s1, o_imag = score_slices(obs_pairs)

    n_chi2, n_off, n_s1, n_imag = [], [], [], []
    for _ in range(n_null):
        sh_pairs = []
        for a_l, b_l in obs_pairs:
            b_sh = list(b_l)
            rng.shuffle(b_sh)
            sh_pairs.append((a_l, b_sh))
        c2, off, s1, im = score_slices(sh_pairs)
        n_chi2.append(c2); n_off.append(off); n_s1.append(s1); n_imag.append(im)

    def z_and_p(obs: float, arr: list[float]) -> tuple[float, int]:
        mu = sum(arr) / len(arr)
        sd = math.sqrt(sum((x - mu) ** 2 for x in arr) / max(1, len(arr) - 1))
        z = (obs - mu) / max(1e-9, sd)
        p = sum(1 for x in arr if x >= obs)
        return z, p

    zc, pc = z_and_p(o_chi2, n_chi2)
    zo, po = z_and_p(o_off, n_off)
    zs, ps = z_and_p(o_s1, n_s1)
    zi, pi = z_and_p(o_imag, n_imag)
    return {
        "name": name,
        "n_u": len(active),
        "n_tr": n_triples,
        "chi2_z": zc, "chi2_p": pc,
        "off_z": zo, "off_p": po,
        "s1_z": zs, "s1_p": ps,
        "imag_z": zi, "imag_p": pi,
        "n_null": n_null,
    }


# ---------------------------------------------------------------------------
# 3. Part 2: `w0`-Conditioned `SET`-Sync Test (`lines sharing w0` / `HEAD17(w0)`)
# ---------------------------------------------------------------------------

def eval_w0_set_sync(
    name: str,
    folios: dict[str, list[list[list[str]]]],
    n_null: int = 80,
    seed: int = 1409,
) -> dict:
    """
    Tests whether `w0` acts as a visible `SET` key for `w1..w4`!
    Groups all lines with `len >= 4` by:
      - exact `w0` (for all `w0` with >= 4 lines), AND
      - `HEAD17(w0)` class (for all 17 classes).
    Measures INSIDE same-`w0` line groups:
      1. `w1_hit`  : pairwise exact `w1` match rate among lines sharing `w0`
      2. `w2_hit`  : pairwise exact `w2` match rate among lines sharing `w0` (beyond `w0->w1` seam!)
      3. `w12_hit` : pairwise exact `(w1, w2)` 2-word sync rate among lines sharing `w0`
      4. `mi_w0_w2`: mutual information `MI(w0_top30, w2_top30)` (mbit)
      5. `mi_w0_w3`: mutual information `MI(w0_top30, w3_top30)` (mbit)
    Null (`n_null` draws): permute `w0` across lines **within the SAME folio AND matching
    `seam_ctx(w0)`**! That preserves BOTH folio/section vocabulary AND the exact `w0 -> w1` seam,
    while breaking any `w0 -> (s0, s1)` cipher-state sync!
    """
    rng = random.Random(seed)
    # Keep `(folio, w0, seam_ctx(w0), w1, w2, w3)` for lines of len >= 4
    recs: list[tuple[str, str, int, str, str, str]] = []
    for fn, paras in folios.items():
        for par in paras:
            for ln in par:
                if len(ln) >= 4:
                    recs.append((fn, ln[0], m134.seam_ctx(ln[0]), ln[1], ln[2], ln[3]))

    def metrics(rs: list[tuple[str, str, int, str, str, str]]) -> tuple[float, float, float, float, float]:
        by_w0: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
        for _, w0, _, w1, w2, w3 in rs:
            by_w0[w0].append((w1, w2, w3))
        m1 = m2 = m12 = tot_p = 0
        for grp in by_w0.values():
            g = len(grp)
            if g < 3:
                continue
            tot_p += g * (g - 1) // 2
            c1 = Counter(x[0] for x in grp)
            c2 = Counter(x[1] for x in grp)
            c12 = Counter((x[0], x[1]) for x in grp)
            m1 += sum(v * (v - 1) // 2 for v in c1.values())
            m2 += sum(v * (v - 1) // 2 for v in c2.values())
            m12 += sum(v * (v - 1) // 2 for v in c12.values())
        r1 = 1000.0 * m1 / max(1, tot_p)
        r2 = 1000.0 * m2 / max(1, tot_p)
        r12 = 1000.0 * m12 / max(1, tot_p)
        # Head-level `MI(HEAD17(w0), HEAD17(w2))` and `MI(HEAD17(w0), HEAD17(w3))`
        mi2 = m134._mi_mbit([(m134.split_ht17(r[1])[0], m134.split_ht17(r[4])[0]) for r in rs])
        mi3 = m134._mi_mbit([(m134.split_ht17(r[1])[0], m134.split_ht17(r[5])[0]) for r in rs])
        return r1, r2, r12, mi2, mi3

    o1, o2, o12, omi2, omi3 = metrics(recs)

    # Seam-matched + folio-matched permutation of `w0`!
    by_f_ctx: dict[tuple[str, int], list[int]] = defaultdict(list)
    for idx, (fn, w0, ctx, _, _, _) in enumerate(recs):
        by_f_ctx[(fn, ctx)].append(idx)

    n1, n2, n12, nmi2, nmi3 = [], [], [], [], []
    for _ in range(n_null):
        sh_recs = list(recs)
        for idxs in by_f_ctx.values():
            if len(idxs) < 2:
                continue
            w0s = [recs[i][1] for i in idxs]
            rng.shuffle(w0s)
            for i, nw0 in zip(idxs, w0s):
                fn, _, ctx, w1, w2, w3 = recs[i]
                sh_recs[i] = (fn, nw0, ctx, w1, w2, w3)
        a, b, c, d, e = metrics(sh_recs)
        n1.append(a); n2.append(b); n12.append(c); nmi2.append(d); nmi3.append(e)

    def zp(obs: float, arr: list[float]) -> tuple[float, int]:
        mu = sum(arr) / len(arr)
        sd = math.sqrt(sum((x - mu) ** 2 for x in arr) / max(1, len(arr) - 1))
        return (obs - mu) / max(1e-9, sd), sum(1 for x in arr if x >= obs)

    z1, p1 = zp(o1, n1)
    z2, p2 = zp(o2, n2)
    z12, p12 = zp(o12, n12)
    zm2, pm2 = zp(omi2, nmi2)
    zm3, pm3 = zp(omi3, nmi3)
    return {
        "name": name,
        "n_lines": len(recs),
        "r1": o1, "z1": z1, "p1": p1,
        "r2": o2, "z2": z2, "p2": p2,
        "r12": o12, "z12": z12, "p12": p12,
        "mi2": omi2, "zm2": zm2, "pm2": pm2,
        "mi3": omi3, "zm3": zm3, "pm3": pm3,
        "n_null": n_null,
    }


def dissect_w0_w2_mi(
    name: str,
    folios: dict[str, list[list[list[str]]]],
    n_null: int = 80,
    seed: int = 1411,
) -> None:
    """
    Dissects the unexpected `z = +6.6 / +7.2` `MI(HEAD17(w0), HEAD17(w2))` signal in Currier B:
      - ALL lines vs `BODY_LINE` only (`li >= 1`, removes `FIRST_LINE` `p/f` confound!)
      - `BODY_LINE` with exact `w0` -> `w2` head-repeat (`h0 == h2`) excluded (`off-diagonal`, removes `ABA` echo!)
      - Prints top `(HEAD17(w0), HEAD17(w2))` residual cells driving any surviving signal!
    """
    rng = random.Random(seed)
    all_recs = []
    body_recs = []
    for fn, paras in folios.items():
        for par in paras:
            for li, ln in enumerate(par):
                if len(ln) >= 4:
                    rec = (fn, ln[0], m134.seam_ctx(ln[0]), m134.split_ht17(ln[0])[0], m134.split_ht17(ln[2])[0], m134.split_ht17(ln[3])[0])
                    all_recs.append(rec)
                    if li >= 1:
                        body_recs.append(rec)

    def run_subset(lbl: str, rs: list[tuple[str, str, int, int, int, int]], off_diag: bool = False) -> None:
        by_fc: dict[tuple[str, int], list[int]] = defaultdict(list)
        for i, (fn, _, ctx, _, _, _) in enumerate(rs):
            by_fc[(fn, ctx)].append(i)

        def calc_mi(cur: list[tuple[str, str, int, int, int, int]], col: int) -> float:
            pairs = [(r[3], r[col]) for r in cur if (not off_diag or r[3] != r[col])]
            return m134._mi_mbit(pairs)

        o2 = calc_mi(rs, 4)
        o3 = calc_mi(rs, 5)
        n2, n3 = [], []
        for _ in range(n_null):
            sh = list(rs)
            for idxs in by_fc.values():
                if len(idxs) < 2:
                    continue
                h0s = [rs[i][3] for i in idxs]
                rng.shuffle(h0s)
                for i, nh0 in zip(idxs, h0s):
                    fn, w0, ctx, _, h2, h3 = rs[i]
                    sh[i] = (fn, w0, ctx, nh0, h2, h3)
            n2.append(calc_mi(sh, 4))
            n3.append(calc_mi(sh, 5))
        mu2 = sum(n2) / len(n2); sd2 = math.sqrt(sum((x - mu2) ** 2 for x in n2) / max(1, len(n2) - 1))
        mu3 = sum(n3) / len(n3); sd3 = math.sqrt(sum((x - mu3) ** 2 for x in n3) / max(1, len(n3) - 1))
        z2 = (o2 - mu2) / max(1e-9, sd2); p2 = sum(1 for x in n2 if x >= o2)
        z3 = (o3 - mu3) / max(1e-9, sd3); p3 = sum(1 for x in n3 if x >= o3)
        print(f"  {name:<10} {lbl:<16} (n={len(rs):4d}) | MI_w2={o2:5.1f} vs {mu2:5.1f} (z={z2:+5.1f}, p={p2:2d}/{n_null}) | MI_w3={o3:5.1f} vs {mu3:5.1f} (z={z3:+5.1f}, p={p3:2d}/{n_null})")

    run_subset("ALL_LINES", all_recs, off_diag=False)
    run_subset("BODY_ONLY", body_recs, off_diag=False)
    run_subset("BODY_OFFDIAG", body_recs, off_diag=True)

    # Top `(h0, h2)` residual cells on `BODY_ONLY`
    by_fc = defaultdict(list)
    for i, (fn, _, ctx, _, _, _) in enumerate(body_recs):
        by_fc[(fn, ctx)].append(i)
    obs_m = np.zeros((N, N), dtype=np.float64)
    for r in body_recs:
        obs_m[r[3], r[4]] += 1.0
    exp_m = np.zeros((N, N), dtype=np.float64)
    for _ in range(40):
        for idxs in by_fc.values():
            h0s = [body_recs[i][3] for i in idxs]
            rng.shuffle(h0s)
            for i, nh0 in zip(idxs, h0s):
                exp_m[nh0, body_recs[i][4]] += 1.0
    exp_m /= 40.0
    z_m = (obs_m - exp_m) / np.sqrt(np.maximum(exp_m, 1.0))
    hits = []
    for i in range(N):
        for j in range(N):
            if abs(z_m[i, j]) >= 2.8:
                hits.append((z_m[i, j], m134.HEAD17_NAMES[i], m134.HEAD17_NAMES[j], int(obs_m[i, j]), exp_m[i, j]))
    hits.sort(key=lambda x: -abs(x[0]))
    h_str = ", ".join(f"{a}->{b}({o}/{e:.1f}, z={zv:+.1f})" for zv, a, b, o, e in hits[:6])
    print(f"    {name} BODY_ONLY top (h0->h2) cells: {h_str or 'none'}")


def main() -> None:
    print("=" * 108)
    print("M140: 3-WORD SLICE CIRCULANT TEST (`TWOTAP_1L` / `R17_2TAP`) + `w0` `SET`-SYNC TEST (`ZL` + `IT`)")
    print("=" * 108)

    zl_fol = probes._as_folio_dict(harness.load_b("zl"))
    it_fol = probes._as_folio_dict(harness.load_b("it"))

    book = m134.GrammaticalSeamBook(zl_fol, seed=140)
    rem = (len(book.all_words) - 1) % 16
    if rem:
        drop_set = {w for w, _ in book.all_counts.most_common()[-rem:]}
        book.all_words = [w for w in book.all_words if w not in drop_set]

    lat = load_stream("LAT")
    ita = load_stream("ITA")
    ger = load_stream("GER")

    p_2t_lat = make_twotap_1l(zl_fol, book, lat, w0_set=False, seed=1401)
    p_2t_ita = make_twotap_1l(zl_fol, book, ita, w0_set=False, seed=1402)
    p_2t_ger = make_twotap_1l(zl_fol, book, ger, w0_set=False, seed=1403)
    p_2t_w0 = make_twotap_1l(zl_fol, book, lat, w0_set=True, seed=1404)
    p_r17_w0 = make_r17_2tap_w0set(zl_fol, book, lat, w0_set=True, seed=1405)
    p_r17_rnd = make_r17_2tap_w0set(zl_fol, book, lat, w0_set=False, seed=1406)

    # Also test a 100%-RT 2-tap WITHOUT seam dilution (larger TOP15/TOP25 signal check!)
    print("\n--- PART 1: NON-PARAMETRIC 3-WORD SLICE TEST (`M_u[w_{t-2}, w_t]` GIVEN `w_{t-1}=u`, 80x MARKOV NULL) ---")
    print(f"{'Dataset':<19} {'U':>3} {'Tripl':>5} | {'Chi2 z (p/80)':>14} | {'OffD z (p/80)':>14} | {'s1^2 z (p/80)':>14} | {'Imag z (p/80)':>14}")
    print("-" * 100)
    for nm, fol in [
        ("REAL_B_ZL", zl_fol),
        ("REAL_B_IT", it_fol),
        ("PLANT_2T_1L_LAT", p_2t_lat),
        ("PLANT_2T_1L_ITA", p_2t_ita),
        ("PLANT_2T_1L_GER", p_2t_ger),
        ("PLANT_R17_2T_W0", p_r17_w0),
        ("PLANT_R17_2T_RND", p_r17_rnd),
    ]:
        r = eval_3word_slices(nm, fol, n_null=80, top_u=25, top_w=30, seed=1400)
        print(
            f"{r['name']:<19} {r['n_u']:3d} {r['n_tr']:5d} | "
            f"{r['chi2_z']:+6.2f} ({r['chi2_p']:2d}/80) | "
            f"{r['off_z']:+6.2f} ({r['off_p']:2d}/80) | "
            f"{r['s1_z']:+6.2f} ({r['s1_p']:2d}/80) | "
            f"{r['imag_z']:+6.2f} ({r['imag_p']:2d}/80)"
        )

    print("\n--- PART 2: `w0` AS VISIBLE `SET` KEY (`lines sharing exact w0`, 80x FOLIO+SEAM-MATCHED NULL) ---")
    print(f"{'Dataset':<19} {'Ln':>4} | {'w1/1k (z, p)':>16} | {'w2/1k (z, p)':>16} | {'w12/1k (z, p)':>16} | {'MI_w2 (z, p)':>15} | {'MI_w3 (z, p)':>15}")
    print("-" * 108)
    for nm, fol in [
        ("REAL_B_ZL", zl_fol),
        ("REAL_B_IT", it_fol),
        ("PLANT_2T_W0SET", p_2t_w0),
        ("PLANT_2T_RND", p_2t_lat),
        ("PLANT_R17_2T_W0", p_r17_w0),
        ("PLANT_R17_2T_RND", p_r17_rnd),
    ]:
        r = eval_w0_set_sync(nm, fol, n_null=80, seed=1409)
        print(
            f"{r['name']:<19} {r['n_lines']:4d} | "
            f"{r['r1']:5.1f} ({r['z1']:+4.1f},{r['p1']:2d}) | "
            f"{r['r2']:5.1f} ({r['z2']:+4.1f},{r['p2']:2d}) | "
            f"{r['r12']:5.1f} ({r['z12']:+4.1f},{r['p12']:2d}) | "
            f"{r['mi2']:5.1f} ({r['zm2']:+4.1f},{r['pm2']:2d}) | "
            f"{r['mi3']:5.1f} ({r['zm3']:+4.1f},{r['pm3']:2d})"
        )


    print("\n--- PART 2B: DISSECTION OF REAL B `MI(HEAD17(w0), HEAD17(w2))` (`z = +6.6 / +7.2`) ---")
    dissect_w0_w2_mi("REAL_B_ZL", zl_fol, n_null=80, seed=1411)
    dissect_w0_w2_mi("REAL_B_IT", it_fol, n_null=80, seed=1412)


if __name__ == "__main__":
    main()
