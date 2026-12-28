#!/usr/bin/env python3
"""
M135 (task-48): Dissection of `opus/prefix_key` `same-P` off-seam excess (`99/1000`)
and `opus/two_discs` open next step (`P`-sequence, `E`-sequence, and `(P, E)`-pair
`adjacent_repeat` + SVD rank-1 tests).

Part 1 — `same-P` trace (`99` off-diagonal beyond s1):
  1. Reproduce `opus/prefix_key/same_part.py` on B `ZL` and `IT` (all pairs + off-diagonal).
  2. Test against escalating nulls:
     - `NULL_INLINE`: `opus`'s in-line shuffle of whole core words.
     - `NULL_P_LOCKED`: keep exact `P` sequence fixed per line, shuffle `(M, E)` only among words
       with the EXACT same `P` (within same folio / globally) -> kills `P`-mixture artifact!
     - `NULL_SEAM_PE`: draw `M_{t+1}` conditioned on `(P_t, E_t, P_{t+1})` -> kills per-prefix seams!
  3. Per-prefix isolated matrices (`P = "", "qo", "o", "d", "y", "s"`) and per-section (`BALNEO`,
     `HERBAL`, `STARS`) breakdown.
  4. 100%-RT positive controls: `PLANT_KEY_P` (`rot = rot[P]`) and `PLANT_SAME_P_LOCK`
     (wheel holds rotation whenever `P_t == P_{t-1}`, jumps randomly otherwise).

Part 2 — `P`, `E`, and `(P, E)` chains (`opus/two_discs` Next):
  Tests whether a 1-letter/word chain (fixed key or movement wheel, with free homophones)
  lives in `P` (6-place / 10-place), `E` (10-place / 17-place), or `(P, E)` (17-place)
  instead of `M`, using exact 100%-RT positive controls on B's skeleton (`ZL` + `IT`).
"""

from __future__ import annotations

import importlib.util
import math
import os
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


pk = _load_mod("opus_prefix_key", "2026-12-26_lab_prefix_key/machine.py")
fh = pk.fh
N = 17


def is_core(m: str) -> bool:
    return any(g in m for g in ("k", "t", "p", "f", "ch", "sh"))


def b_folio_pme(reading: str) -> dict[str, list[list[tuple[str, str, str]]]]:
    return {
        f: [[probes.pme_split(w) for w in ln.words] for par in ps for ln in par if ln.words]
        for f, ps in harness.load_b(reading).items()
    }


def svd_excess(real: np.ndarray, null_mats: list[np.ndarray], zero_diag: bool = False) -> tuple[float, float, float, float]:
    """
    Returns `(tot_excess, s1_share, beyond_s1_total, beyond_s1_per_1000)`.
    """
    r = real.copy()
    nms = [m.copy() for m in null_mats]
    if zero_diag:
        np.fill_diagonal(r, 0.0)
        for m in nms:
            np.fill_diagonal(m, 0.0)
    n_obs = float(r.sum())
    if n_obs < 30:
        return 0.0, 0.0, 0.0, 0.0
    half = len(nms) // 2
    exp = np.maximum(sum(nms[:half]) / half, 0.5)
    sv = lambda m: np.linalg.svd((m - exp) / np.sqrt(exp), compute_uv=False) ** 2
    sr = sv(r)
    sn = sum(sv(m) for m in nms[half:]) / max(1, len(nms) - half)
    ex = np.clip(sr - sn, 0.0, None)
    tot = float(ex.sum())
    s1_sh = float(ex[0] / tot) if tot > 1e-9 else 0.0
    bey = float(ex[1:].sum())
    return tot, s1_sh, bey, 1000.0 * bey / n_obs


# ---------------------------------------------------------------------------
# PART 1: Dissection of `same-P` (`99/1000` off-diagonal)
# ---------------------------------------------------------------------------

def pair_mat(lines: list[list[tuple[str, str, str]]], top: list[str], same: bool | None, only_p: str | None = None) -> np.ndarray:
    idx = {c: i for i, c in enumerate(top)}
    m = np.zeros((len(top), len(top)), dtype=np.float64)
    for ln in lines:
        for a, b in zip(ln, ln[1:]):
            if a[1] not in idx or b[1] not in idx:
                continue
            if only_p is not None:
                if a[0] != only_p or b[0] != only_p:
                    continue
            elif same is not None and (a[0] == b[0]) != same:
                continue
            m[idx[a[1]], idx[b[1]]] += 1.0
    return m


def shuffle_inline(lines: list[list[tuple[str, str, str]]], rng: random.Random) -> list[list[tuple[str, str, str]]]:
    out = []
    for ln in lines:
        pos = [i for i, w in enumerate(ln) if is_core(w[1])]
        vals = [ln[i] for i in pos]
        rng.shuffle(vals)
        nw = list(ln)
        for i, v in zip(pos, vals):
            nw[i] = v
        out.append(nw)
    return out


def shuffle_p_locked(
    by_folio: dict[str, list[list[tuple[str, str, str]]]],
    rng: random.Random,
    within_folio: bool = False,
) -> list[list[tuple[str, str, str]]]:
    """
    Keep exact `P` sequence on every line fixed; permute `(M, E)` strictly among core words
    having the EXACT SAME `P` (either globally or within each folio).
    """
    out: list[list[tuple[str, str, str]]] = []
    if within_folio:
        for ls in by_folio.values():
            pools: dict[str, list[tuple[str, str]]] = defaultdict(list)
            for ln in ls:
                for p, m, e in ln:
                    if is_core(m):
                        pools[p].append((m, e))
            for pool in pools.values():
                rng.shuffle(pool)
            ptrs = {p: 0 for p in pools}
            for ln in ls:
                nw = []
                for p, m, e in ln:
                    if is_core(m):
                        nm, ne = pools[p][ptrs[p]]
                        ptrs[p] += 1
                        nw.append((p, nm, ne))
                    else:
                        nw.append((p, m, e))
                out.append(nw)
    else:
        pools = defaultdict(list)
        for ls in by_folio.values():
            for ln in ls:
                for p, m, e in ln:
                    if is_core(m):
                        pools[p].append((m, e))
        for pool in pools.values():
            rng.shuffle(pool)
        ptrs = {p: 0 for p in pools}
        for ls in by_folio.values():
            for ln in ls:
                nw = []
                for p, m, e in ln:
                    if is_core(m):
                        nm, ne = pools[p][ptrs[p]]
                        ptrs[p] += 1
                        nw.append((p, nm, ne))
                    else:
                        nw.append((p, m, e))
                out.append(nw)
    return out


def sample_exact_pe_locked(
    by_folio: dict[str, list[list[tuple[str, str, str]]]],
    rng: random.Random,
    within_folio: bool = True,
) -> list[list[tuple[str, str, str]]]:
    """
    Scalpel null: keep EVERY word's exact `(P, E)` pair fixed on every line, and permute `M`
    strictly among core words sharing the EXACT SAME `(P, E)` pair (within folio, falling back
    to global pool when folio pool has < 2 items). Preserves 100% of `M <-> (P, E)` grammar and
    100% of `E_{t-1} -> P_t` seam filtering, while destroying any cross-word `M_1 -> M_2` chain!
    """
    g_pools: dict[tuple[str, str], list[str]] = defaultdict(list)
    for ls in by_folio.values():
        for ln in ls:
            for p, m, e in ln:
                if is_core(m):
                    g_pools[(p, e)].append(m)
    out: list[list[tuple[str, str, str]]] = []
    if within_folio:
        for ls in by_folio.values():
            f_pools: dict[tuple[str, str], list[str]] = defaultdict(list)
            for ln in ls:
                for p, m, e in ln:
                    if is_core(m):
                        f_pools[(p, e)].append(m)
            for pool in f_pools.values():
                rng.shuffle(pool)
            ptrs = {k: 0 for k in f_pools}
            for ln in ls:
                nw = []
                for p, m, e in ln:
                    if is_core(m):
                        key = (p, e)
                        if len(f_pools[key]) >= 2:
                            nm = f_pools[key][ptrs[key]]
                            ptrs[key] += 1
                        else:
                            nm = rng.choice(g_pools[key])
                        nw.append((p, nm, e))
                    else:
                        nw.append((p, m, e))
                out.append(nw)
    else:
        pools = {k: list(v) for k, v in g_pools.items()}
        for pool in pools.values():
            rng.shuffle(pool)
        ptrs = {k: 0 for k in pools}
        for ls in by_folio.values():
            for ln in ls:
                nw = []
                for p, m, e in ln:
                    if is_core(m):
                        key = (p, e)
                        nm = pools[key][ptrs[key]]
                        ptrs[key] += 1
                        nw.append((p, nm, e))
                    else:
                        nw.append((p, m, e))
                out.append(nw)
    return out


def sample_per_p_seam(
    by_folio: dict[str, list[list[tuple[str, str, str]]]],
    rng: random.Random,
) -> list[list[tuple[str, str, str]]]:
    """
    Keep exact `P` and `E` on every line fixed, and draw `M_t` conditioned on `(P_{t-1}, E_{t-1}, P_t)`
    (exact test of `opus`'s hypothesis: mixture of per-prefix seams).
    """
    by_ctx: dict[tuple[str, str, str], list[str]] = defaultdict(list)
    by_ep: dict[tuple[str, str], list[str]] = defaultdict(list)
    by_p: dict[str, list[str]] = defaultdict(list)
    for ls in by_folio.values():
        for ln in ls:
            prev_p, prev_e = "^", "^"
            for p, m, e in ln:
                if is_core(m):
                    by_ctx[(prev_p, prev_e, p)].append(m)
                    by_ep[(prev_e, p)].append(m)
                    by_p[p].append(m)
                prev_p, prev_e = p, e
    out = []
    for ls in by_folio.values():
        for ln in ls:
            prev_p, prev_e = "^", "^"
            nw = []
            for p, m, e in ln:
                if is_core(m):
                    pool = by_ctx.get((prev_p, prev_e, p))
                    if not pool or len(pool) < 5:
                        pool = by_ep.get((prev_e, p))
                    if not pool or len(pool) < 5:
                        pool = by_p[p]
                    nm = rng.choice(pool)
                    nw.append((p, nm, e))
                else:
                    nw.append((p, m, e))
                prev_p, prev_e = p, e
            out.append(nw)
    return out


def make_plant_same_p_lock(seed: int = 135) -> dict[str, list[list[tuple[str, str, str]]]]:
    """
    100%-RT positive control: whenever `P_t == P_{t-1}`, wheel holds rotation `rot` (fixed key
    across shared-P pairs -> Latin bigram in `M`!); whenever `P_t != P_{t-1}`, `rot` jumps
    deterministically by `(rot + 1 + rot_step[P_t]) mod 17`.
    """
    rng = random.Random(seed)
    homo = fh.FreeHomo(seed)
    stream = probes.load_latin_stream(120000)
    bf = b_folio_pme("zl")
    all_ps = sorted({w[0] for ls in bf.values() for ln in ls for w in ln if is_core(w[1])})
    p_step = {p: rng.randrange(1, N) for p in all_ps}
    at = 0
    out: dict[str, list[list[tuple[str, str, str]]]] = {}
    for fn, ls in bf.items():
        rows = []
        for ln in ls:
            rot = 0
            prev_p: str | None = None
            nw = []
            src = []
            for p, m, e in ln:
                if not is_core(m):
                    nw.append((p, m, e))
                    prev_p = p
                    continue
                if prev_p is not None and p != prev_p:
                    rot = (rot + p_step[p]) % N
                l0 = stream[at]; at += 1
                src.append(l0)
                nm = homo.write([(l0 + rot) % N])[0]
                nw.append((p, nm, e))
                prev_p = p
            # 100% RT verification on every line!
            rot_d = 0
            prev_pd: str | None = None
            dec = []
            for p, m, e in nw:
                if not is_core(m):
                    prev_pd = p
                    continue
                if prev_pd is not None and p != prev_pd:
                    rot_d = (rot_d + p_step[p]) % N
                dec.append((homo.read([m])[0] - rot_d) % N)
                prev_pd = p
            assert dec == src, f"PLANT_SAME_P_LOCK RT FAILED on {fn}"
            rows.append(nw)
        out[fn] = rows
    return out


def run_part1() -> None:
    print("=" * 106)
    print("PART 1: DISSECTION OF `opus/prefix_key` `same-P` OFF-SEAM EXCESS (`99/1000` OFF-DIAGONAL)")
    print("=" * 106)
    rng = random.Random(1351)
    zl = b_folio_pme("zl")
    it = b_folio_pme("it")
    plant_keyp = pk.plant(0, 1)
    plant_lock = make_plant_same_p_lock(135)

    datasets = [
        ("REAL_B_ZL", zl),
        ("REAL_B_IT", it),
        ("PLANT_KEY_P", plant_keyp),
        ("PLANT_SAMEP_LK", plant_lock),
    ]

    print("\n1A. Escalating Nulls on `same-P` vs `diff-P` (beyond s1 per 1000 pairs; ALL and OFF-DIAGONAL):")
    print(f"{'Dataset':<15} {'Split':<6} {'Pairs':>5} | {'INLINE(all/off)':>15} | {'P_FOL(all/off)':>15} | {'PE_GLB(all/off)':>15} | {'PE_FOL(all/off)':>15}")
    print("-" * 106)
    for name, bf in datasets:
        lines = [ln for ls in bf.values() for ln in ls]
        top = [c for c, _ in Counter(w[1] for ln in lines for w in ln if is_core(w[1])).most_common(N)]
        n_in = [shuffle_inline(lines, rng) for _ in range(30)]
        n_pf = [shuffle_p_locked(bf, rng, within_folio=True) for _ in range(30)]
        n_peg = [sample_exact_pe_locked(bf, rng, within_folio=False) for _ in range(30)]
        n_pef = [sample_exact_pe_locked(bf, rng, within_folio=True) for _ in range(30)]
        for same in (True, False):
            real = pair_mat(lines, top, same)
            n_obs = int(real.sum())
            res_strs = []
            for null_set in (n_in, n_pf, n_peg, n_pef):
                nmats = [pair_mat(nl, top, same) for nl in null_set]
                _, _, _, b_all = svd_excess(real, nmats, zero_diag=False)
                _, _, _, b_off = svd_excess(real, nmats, zero_diag=True)
                res_strs.append(f"{b_all:6.1f} / {b_off:6.1f}")
            sp = "same-P" if same else "diff-P"
            print(f"{name:<15} {sp:<6} {n_obs:5d} | {res_strs[0]:>15} | {res_strs[1]:>15} | {res_strs[2]:>15} | {res_strs[3]:>15}")

    print("\n1B. Per-Prefix Isolated Matrices (`P_a == P_b == p` separately! No cross-P mixing possible):")
    print(f"{'Dataset':<15} {'P':<7} {'Pairs':>5} | {'INLINE(all/off)':>15} | {'PE_GLB(all/off)':>15} | {'PE_FOL(all/off)':>15} | {'Diag(PE_F)':>10}")
    print("-" * 106)
    for name, bf in datasets:
        lines = [ln for ls in bf.values() for ln in ls]
        top = [c for c, _ in Counter(w[1] for ln in lines for w in ln if is_core(w[1])).most_common(N)]
        n_in = [shuffle_inline(lines, rng) for _ in range(30)]
        n_peg = [sample_exact_pe_locked(bf, rng, within_folio=False) for _ in range(30)]
        n_pef = [sample_exact_pe_locked(bf, rng, within_folio=True) for _ in range(30)]
        for p_val in ("", "qo", "o", "d", "y", "s"):
            real = pair_mat(lines, top, None, only_p=p_val)
            n_obs = int(real.sum())
            if n_obs < 100:
                continue
            r_in = svd_excess(real, [pair_mat(nl, top, None, only_p=p_val) for nl in n_in], False)[3]
            o_in = svd_excess(real, [pair_mat(nl, top, None, only_p=p_val) for nl in n_in], True)[3]
            r_pg = svd_excess(real, [pair_mat(nl, top, None, only_p=p_val) for nl in n_peg], False)[3]
            o_pg = svd_excess(real, [pair_mat(nl, top, None, only_p=p_val) for nl in n_peg], True)[3]
            nm_pf = [pair_mat(nl, top, None, only_p=p_val) for nl in n_pef]
            r_pf = svd_excess(real, nm_pf, False)[3]
            o_pf = svd_excess(real, nm_pf, True)[3]
            diag_obs = float(np.trace(real))
            diag_exp = float(sum(np.trace(m) for m in nm_pf[:15]) / 15.0)
            p_lbl = "<empty>" if p_val == "" else p_val
            print(
                f"{name:<15} {p_lbl:<7} {n_obs:5d} | {r_in:6.1f} / {o_in:6.1f} | "
                f"{r_pg:6.1f} / {o_pg:6.1f} | {r_pf:6.1f} / {o_pf:6.1f} | {diag_obs / max(1e-9, diag_exp):6.2f}x"
            )

    print("\n1C. Top Contributing Shared-P Off-Diagonal Core Pairs in REAL_B_ZL (`PE_FOL` residual |z| >= 3.0):")
    lines_zl = [ln for ls in zl.values() for ln in ls]
    top_zl = [c for c, _ in Counter(w[1] for ln in lines_zl for w in ln if is_core(w[1])).most_common(N)]
    n_pef_zl = [sample_exact_pe_locked(zl, rng, within_folio=True) for _ in range(30)]
    for p_val in ("", "qo", "o"):
        real = pair_mat(lines_zl, top_zl, None, only_p=p_val)
        exp = sum(pair_mat(nl, top_zl, None, only_p=p_val) for nl in n_pef_zl) / len(n_pef_zl)
        z = (real - exp) / np.sqrt(np.maximum(exp, 1.0))
        np.fill_diagonal(z, 0.0)
        hits = []
        for i in range(N):
            for j in range(N):
                if abs(z[i, j]) >= 3.0:
                    hits.append((z[i, j], top_zl[i], top_zl[j], int(real[i, j]), exp[i, j]))
        hits.sort(key=lambda x: -abs(x[0]))
        p_lbl = "<empty>" if p_val == "" else p_val
        top_str = ", ".join(f"{a}->{b}({obs}/{ex:.1f}, z={zv:+.1f})" for zv, a, b, obs, ex in hits[:6])
        print(f"  P={p_lbl:<7}: {top_str or 'none'}")


# ---------------------------------------------------------------------------
# PART 2: `P`, `E`, and `(P, E)` Sequence Tests (`opus/two_discs` Open Next)
# ---------------------------------------------------------------------------

class FreeSlotHomo:
    """
    Deals all observed slot values into `k` equal-weight disjoint pools (free homophones)
    preserving exact observed frequencies -> 100% deterministic RT on `write`/`read`!
    """

    def __init__(self, counts: Counter[str], k: int, seed: int) -> None:
        self.k = min(k, len(counts))
        self.rng = random.Random(seed)
        self.pools: list[list[tuple[str, int]]] = [[] for _ in range(self.k)]
        self.tok2p: dict[str, int] = {}
        loads = [0] * self.k
        items = sorted(counts.items(), key=lambda x: (-x[1], self.rng.random()))
        for idx, (tok, cnt) in enumerate(items):
            bi = idx if idx < self.k else min(range(self.k), key=lambda j: (loads[j], self.rng.random()))
            self.pools[bi].append((tok, cnt))
            loads[bi] += cnt
            self.tok2p[tok] = bi
        self.pool_tot = [sum(c for _, c in p) for p in self.pools]

    def write(self, place: int) -> str:
        items = self.pools[place]
        r = self.rng.randrange(self.pool_tot[place])
        acc = 0
        for tok, c in items:
            acc += c
            if acc > r:
                return tok
        return items[-1][0]

    def read(self, tok: str) -> int:
        return self.tok2p[tok]


def make_slot_chain_plant(
    ref_lines: list[list[str]],
    k: int,
    mode: str,
    seed: int,
) -> list[list[str]]:
    """
    100%-RT positive control for a letter chain in slot sequence `P`, `E`, or `(P, E)`:
      - `FIXED`: `place = plain mod k` (or exact 17-letter stream if `k == 17`)
      - `MOVE`: `pos_t = (pos_{t-1} + step(plain)) mod k` (movement wheel, 100% RT!)
    """
    counts = Counter(t for ln in ref_lines for t in ln)
    homo = FreeSlotHomo(counts, k, seed)
    k = homo.k
    stream = probes.load_latin_stream(120000)
    rng = random.Random(seed + 17)
    # Map 17 Latin letters onto `k` places (if k < 17, fold 17 -> k balanced; exact RT on folded symbol!)
    let_cnt = Counter(stream[:60000])
    let_map = [0] * 17
    l_loads = [0] * k
    for l0, c in sorted(let_cnt.items(), key=lambda x: (-x[1], rng.random())):
        bi = min(range(k), key=lambda j: (l_loads[j], rng.random()))
        let_map[l0] = bi
        l_loads[bi] += c
    # Step table for movement wheel: distinct steps `0..k-1`
    steps = list(range(k))
    rng.shuffle(steps)
    inv_step = {s: i for i, s in enumerate(steps)}

    at = 0
    out: list[list[str]] = []
    for ln in ref_lines:
        pos = 0
        out_ln: list[str] = []
        src: list[int] = []
        for _ in ln:
            sym = let_map[stream[at]]; at += 1
            src.append(sym)
            if mode == "FIXED":
                pl = sym
            elif mode == "MOVE":
                pos = (pos + steps[sym]) % k
                pl = pos
            else:
                raise ValueError(mode)
            out_ln.append(homo.write(pl))
        # 100% RT check on every line!
        dec: list[int] = []
        pos_d = 0
        for tok in out_ln:
            pl = homo.read(tok)
            if mode == "FIXED":
                dec.append(pl)
            else:
                st = (pl - pos_d) % k
                dec.append(inv_step[st])
                pos_d = pl
        assert dec == src, f"SLOT CHAIN RT FAIL mode={mode} k={k}"
        out.append(out_ln)
    return out


def eval_slot_sequence(
    name: str,
    lines: list[list[str]],
    top_k: int,
    rng: random.Random,
    seam_prev: list[list[str]] | None = None,
) -> dict:
    """
    Evaluate `adjacent_repeat` (lag 1 obs/shuf, lag 1 / lag 2-4 ratio) AND SVD rank-1 (`s1`,
    total excess, beyond `s1` per 1000 pairs) on a token sequence.
    If `seam_prev` is provided (e.g. previous word's `E` when evaluating `P`), also computes
    the seam-conditioned residual!
    """
    top = [t for t, _ in Counter(t for ln in lines for t in ln).most_common(top_k)]
    t2i = {t: i for i, t in enumerate(top)}
    k = len(top)

    def seq_mat(ls: list[list[str]]) -> np.ndarray:
        m = np.zeros((k, k), dtype=np.float64)
        for ln in ls:
            for a, b in zip(ln, ln[1:]):
                ia, ib = t2i.get(a), t2i.get(b)
                if ia is not None and ib is not None:
                    m[ia, ib] += 1.0
        return m

    def shuf_lines(ls: list[list[str]]) -> list[list[str]]:
        out = []
        for ln in ls:
            c = list(ln)
            rng.shuffle(c)
            out.append(c)
        return out

    # Lag-1 repeat obs vs in-line shuffle, and lag-1 vs lag-2..4
    same1 = tot1 = same24 = tot24 = 0
    for ln in lines:
        n = len(ln)
        for i in range(n - 1):
            tot1 += 1
            if ln[i] == ln[i + 1]:
                same1 += 1
        for d in (2, 3, 4):
            for i in range(n - d):
                tot24 += 1
                if ln[i] == ln[i + d]:
                    same24 += 1
    sh_same1 = sh_tot1 = 0
    for _ in range(10):
        for ln in shuf_lines(lines):
            for a, b in zip(ln, ln[1:]):
                sh_tot1 += 1
                if a == b:
                    sh_same1 += 1
    rep_shuf = (same1 / max(1, tot1)) / max(1e-9, sh_same1 / max(1, sh_tot1))
    rep_lag = (same1 / max(1, tot1)) / max(1e-9, same24 / max(1, tot24))

    real_m = seq_mat(lines)
    null_ms = [seq_mat(shuf_lines(lines)) for _ in range(30)]
    tot_ex, s1_sh, bey_tot, bey_1k = svd_excess(real_m, null_ms, zero_diag=False)
    _, _, _, bey_off_1k = svd_excess(real_m, null_ms, zero_diag=True)

    # Optional seam-conditioned null (e.g. draw token_t given seam_prev[t-1])
    seam_bey_1k = float("nan")
    if seam_prev is not None:
        by_sp: dict[str, list[str]] = defaultdict(list)
        all_t = [t for ln in lines for t in ln]
        for ln, sp_ln in zip(lines, seam_prev):
            for i in range(1, len(ln)):
                by_sp[sp_ln[i - 1]].append(ln[i])
        sm_nulls = []
        for _ in range(30):
            gen_ls = []
            for ln, sp_ln in zip(lines, seam_prev):
                if not ln:
                    continue
                gl = [ln[0]]
                for i in range(1, len(ln)):
                    pool = by_sp.get(sp_ln[i - 1])
                    gl.append(rng.choice(pool) if pool and len(pool) >= 5 else rng.choice(all_t))
                gen_ls.append(gl)
            sm_nulls.append(seq_mat(gen_ls))
        _, _, _, seam_bey_1k = svd_excess(real_m, sm_nulls, zero_diag=False)

    return {
        "name": name,
        "k": k,
        "pairs": int(real_m.sum()),
        "rep_shuf": rep_shuf,
        "rep_lag": rep_lag,
        "tot_ex": tot_ex,
        "s1": s1_sh,
        "bey_tot": bey_tot,
        "bey_1k": bey_1k,
        "bey_off_1k": bey_off_1k,
        "seam_bey_1k": seam_bey_1k,
    }


def run_part2() -> None:
    print("\n" + "=" * 106)
    print("PART 2: `P`-SEQUENCE, `E`-SEQUENCE, AND `(P, E)`-PAIR CHAIN TESTS (`opus/two_discs` OPEN NEXT)")
    print("=" * 106)
    rng = random.Random(1352)
    zl = b_folio_pme("zl")
    it = b_folio_pme("it")

    zl_lines = [ln for ls in zl.values() for ln in ls]
    it_lines = [ln for ls in it.values() for ln in ls]

    # Extract sequences (ALL words on line, preserving adjacency!)
    p_zl = [[w[0] for w in ln] for ln in zl_lines]
    p_it = [[w[0] for w in ln] for ln in it_lines]
    e_zl = [[w[2] for w in ln] for ln in zl_lines]
    e_it = [[w[2] for w in ln] for ln in it_lines]
    pe_zl = [[f"{w[0]}|{w[2]}" for w in ln] for ln in zl_lines]
    pe_it = [[f"{w[0]}|{w[2]}" for w in ln] for ln in it_lines]

    n_p_uniq = len({t for ln in p_zl for t in ln})
    n_e_uniq = len({t for ln in e_zl for t in ln})
    n_pe_uniq = len({t for ln in pe_zl for t in ln})
    print(f"Unique types in B ZL: P={n_p_uniq}, E={n_e_uniq}, (P,E)={n_pe_uniq}")

    sections = [
        (
            "2A. PREFIX SEQUENCE `P` (top-8 frequent prefixes, conditioned also on `E_{t-1}` seam)",
            min(8, n_p_uniq),
            [
                ("REAL_B_ZL P", p_zl, e_zl),
                ("REAL_B_IT P", p_it, e_it),
                ("PLANT_P_FIX_6", make_slot_chain_plant(p_zl, 6, "FIXED", 201), None),
                ("PLANT_P_MOV_6", make_slot_chain_plant(p_zl, 6, "MOVE", 202), None),
                (f"PLANT_P_FIX_{min(8, n_p_uniq)}", make_slot_chain_plant(p_zl, min(8, n_p_uniq), "FIXED", 203), None),
                (f"PLANT_P_MOV_{min(8, n_p_uniq)}", make_slot_chain_plant(p_zl, min(8, n_p_uniq), "MOVE", 204), None),
            ],
        ),
        (
            "2B. END SEQUENCE `E` (top-17 frequent endings)",
            17,
            [
                ("REAL_B_ZL E", e_zl, None),
                ("REAL_B_IT E", e_it, None),
                ("PLANT_E_FIX_10", make_slot_chain_plant(e_zl, 10, "FIXED", 301), None),
                ("PLANT_E_MOV_10", make_slot_chain_plant(e_zl, 10, "MOVE", 302), None),
                ("PLANT_E_FIX_17", make_slot_chain_plant(e_zl, 17, "FIXED", 303), None),
                ("PLANT_E_MOV_17", make_slot_chain_plant(e_zl, 17, "MOVE", 304), None),
            ],
        ),
        (
            "2C. COMBINED `(P, E)` PAIR WITHOUT CORE `M` (top-17 `(P, E)` pairs, conditioned also on `E_{t-1}`)",
            17,
            [
                ("REAL_B_ZL PE", pe_zl, e_zl),
                ("REAL_B_IT PE", pe_it, e_it),
                ("PLANT_PE_FIX_17", make_slot_chain_plant(pe_zl, 17, "FIXED", 401), None),
                ("PLANT_PE_MOV_17", make_slot_chain_plant(pe_zl, 17, "MOVE", 402), None),
            ],
        ),
    ]

    for title, top_k, items in sections:
        print(f"\n{title}:")
        print(f"{'Dataset':<17} {'K':>2} {'Pairs':>6} | {'Rep/Sh':>6} {'L1/L24':>6} | {'TotEx':>7} {'s1':>5} {'BeyS1':>7} {'Bey/1k':>7} {'Off/1k':>7} {'SeamBey/1k':>10}")
        print("-" * 106)
        for nm, seq, sp in items:
            r = eval_slot_sequence(nm, seq, top_k, rng, seam_prev=sp)
            sb = f"{r['seam_bey_1k']:10.1f}" if not math.isnan(r["seam_bey_1k"]) else f"{'-':>10}"
            print(
                f"{r['name']:<17} {r['k']:2d} {r['pairs']:6d} | {r['rep_shuf']:5.2f}x {r['rep_lag']:5.2f}x | "
                f"{r['tot_ex']:7.1f} {r['s1']:5.2f} {r['bey_tot']:7.1f} {r['bey_1k']:7.1f} {r['bey_off_1k']:7.1f} {sb}"
            )


def main() -> None:
    run_part1()
    run_part2()


if __name__ == "__main__":
    main()
