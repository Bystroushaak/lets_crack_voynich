#!/usr/bin/env python3
"""
M121 (Task 34): Mirror Read (`Inward A+B` vs `Outward B+A`, `MirrorReadWheel`,
`f57v_stupne_volnosti.md` §2) on Clean Prose P* Currier B (`ZL` + `IT`).

Part 1 — Direct Forensic Test for Piece-Swapped `(u+v, v+u)` & Reversed `(w, rev(w))` Pairs:
  If the hand alternates between reading a spoke outward-in (`u+v`) and inward-out (`v+u`,
  `len(u)>=2, len(v)>=2, u!=v`), adjacent/same-line and same-paragraph pairs must show an
  excess of piece-swapped pairs `(u+v, v+u)` over 200x within-folio word shuffling!
  Calibrated by 100.0% RT `PLANT_MIRROR_10` (10% of lines receive a swapped copy `v+u` of an
  earlier word `u+v` on the same line, verified `read(write) == x`).

Part 2 — 100.0% RT `MirrorReadWheel` (Out->In `A+B` vs In->Out `B+A` Over 15th-c. Latin):
  Builds two 100% RT mirror-reading wheels (2 rings of 17 real B pieces; direction flips on
  bench/trigger or every step) and evaluates them against Currier B (`ZL` + `IT`) on:
    - `slot_cut` canonical PME parse rate (testing whether B's rigid `P < M < E` order survives!)
    - `E->P/P->E`, `SH->q`, `Hap%`, `TTR1k`, `AA/ABA`, `K4_SD`, `K3/STEP4`, and `SAME_LINE_SWAP`!
"""

from __future__ import annotations

import os
import random
import sys
from pathlib import Path
from collections import Counter

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

harness.attach_voynich_box()
from box.sources import slot_cut


# ---------------------------------------------------------------------------
# 1. Exact Piece-Swap `(u+v) <-> (v+u)` Detector (len(u)>=2, len(v)>=2, u!=v)
# ---------------------------------------------------------------------------

def is_piece_swap(w1: str, w2: str) -> bool:
    """True iff len(w1)==len(w2)>=4, w1!=w2, and there exists k in 2..L-2 with w1[:k]==w2[L-k:] and w1[k:]==w2[:L-k]."""
    L = len(w1)
    if L != len(w2) or L < 4 or w1 == w2:
        return False
    for k in range(2, L - 1):
        u, v = w1[:k], w1[k:]
        if u != v and v + u == w2:
            return True
    return False


def is_char_rev(w1: str, w2: str) -> bool:
    return len(w1) >= 4 and w1 != w2 and w1 == w2[::-1]


def count_swap_pairs(folios: list[dict]) -> dict[str, float]:
    """
    Counts:
      - `adj_swap`  : adjacent pairs (w_i, w_{i+1}) on same line that are piece-swaps (per 10k pairs)
      - `line_swap` : any pair (w_i, w_j) on same line that are piece-swaps (per 10k pairs)
      - `para_swap` : any pair on different lines of same paragraph (per 10k pairs)
      - `line_rev`  : any pair on same line that are exact character reverses (per 10k pairs)
    """
    adj_h = adj_n = 0
    ln_h = ln_n = rev_h = 0
    pr_h = pr_n = 0

    # Pre-cache swap lookups on unique word pairs by length for blazing speed!
    pair_cache: dict[tuple[str, str], bool] = {}

    def check_swap(a: str, b: str) -> bool:
        if len(a) != len(b) or len(a) < 4 or a == b:
            return False
        key = (a, b) if a < b else (b, a)
        v = pair_cache.get(key)
        if v is None:
            v = is_piece_swap(a, b)
            pair_cache[key] = v
        return v

    for f in folios:
        for par in f["paras"]:
            for ln in par:
                L = len(ln)
                for i in range(L):
                    a = ln[i]
                    if i + 1 < L:
                        adj_n += 1
                        if check_swap(a, ln[i + 1]):
                            adj_h += 1
                    for j in range(i + 1, L):
                        b = ln[j]
                        ln_n += 1
                        if check_swap(a, b):
                            ln_h += 1
                        if is_char_rev(a, b):
                            rev_h += 1
            # Cross-line same-paragraph sample (adjacent lines in paragraph)
            for ri in range(len(par) - 1):
                for a in par[ri]:
                    for b in par[ri + 1]:
                        pr_n += 1
                        if check_swap(a, b):
                            pr_h += 1

    return {
        "adj_swap": 10000.0 * adj_h / max(1, adj_n),
        "line_swap": 10000.0 * ln_h / max(1, ln_n),
        "para_swap": 10000.0 * pr_h / max(1, pr_n),
        "line_rev": 10000.0 * rev_h / max(1, ln_n),
        "adj_h": adj_h,
        "ln_h": ln_h,
        "rev_h": rev_h,
    }


def audit_swap_excess(folios: list[dict], n_perm: int = 150, seed: int = 12101) -> dict:
    obs = count_swap_pairs(folios)
    rng = random.Random(seed)
    nulls = {k: [] for k in ("adj_swap", "line_swap", "para_swap", "line_rev")}
    for _ in range(n_perm):
        sh_folios = []
        for f in folios:
            # Within-folio word shuffle preserving exact paragraph & line lengths!
            pool = [w for par in f["paras"] for ln in par for w in ln]
            rng.shuffle(pool)
            idx = 0
            new_paras = []
            for par in f["paras"]:
                new_lns = []
                for ln in par:
                    L = len(ln)
                    new_lns.append(pool[idx : idx + L])
                    idx += L
                new_paras.append(new_lns)
            sh_folios.append({"folio": f["folio"], "idx": f["idx"], "paras": new_paras})
        st = count_swap_pairs(sh_folios)
        for k in nulls:
            nulls[k].append(st[k])

    out = {"obs": obs}
    for k, nl in nulls.items():
        mu = float(np.mean(nl))
        sd = float(np.std(nl)) + 1e-9
        ex = obs[k] - mu
        out[k] = (obs[k], ex, ex / sd, sum(1 for v in nl if v >= obs[k]))
    return out


# ---------------------------------------------------------------------------
# 2. 100% RT Calibration Plant (`PLANT_MIRROR_10`) & `MirrorReadWheel`
# ---------------------------------------------------------------------------

def make_plant_mirror(b_folios: list[dict], rate: float = 0.10, seed: int = 12110) -> list[dict]:
    """
    100% RT Plant: on `rate` fraction of lines, picks a word `u+v` (len >= 5) and replaces a
    later word on the same line with its exact piece-swap `v+u` (reversible via `(orig, k)`).
    """
    rng = random.Random(seed)
    out = []
    n_rt = 0
    for f in b_folios:
        new_paras = []
        for par in f["paras"]:
            new_lns = []
            for ln in par:
                nl = list(ln)
                if len(nl) >= 4 and rng.random() < rate:
                    cands = [i for i, w in enumerate(nl[:-1]) if len(w) >= 5]
                    if cands:
                        src_i = rng.choice(cands)
                        w = nl[src_i]
                        k = len(w) // 2
                        u, v = w[:k], w[k:]
                        if u != v:
                            sw = v + u
                            # 100% RT check: swapping back at len(v) recovers exact w!
                            assert sw[len(v) :] + sw[: len(v)] == w
                            tgt_i = src_i + 1
                            nl[tgt_i] = sw
                            n_rt += 1
                new_lns.append(nl)
            new_paras.append(new_lns)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": new_paras})
    assert n_rt > 100
    return out


class MirrorReadWheel:
    """
    100% RT 2-ring mirror-reading wheel over 15th-c. Latin:
      - Ring A has 17 frequent B prefix+core pieces `A_0..A_16`
      - Ring B has 17 frequent B ending/tail pieces `B_0..B_16`
      - Direction `dir_io in {0, 1}` alternates (0: outward-in `A + B`, 1: inward-out `B + A`),
        encoded deterministically so decoder recovers BOTH direction and exact Latin symbol `x`!
    """

    def __init__(self, b_folios: list[dict], flip_mode: str = "alternate", seed: int = 12120):
        self.flip_mode = flip_mode
        # Extract 17 disjoint frequent P+M heads and 17 frequent E tails from B
        hc, ec = Counter(), Counter()
        for f in b_folios:
            for par in f["paras"]:
                for ln in par:
                    for w in ln:
                        p, m, e = probes.pme_split(w)
                        pm = p + m
                        if 2 <= len(pm) <= 4:
                            hc[pm] += 1
                        if 2 <= len(e) <= 3:
                            ec[e] += 1
        self.ring_a = [k for k, _ in hc.most_common(40)][:17]
        used = set(self.ring_a)
        self.ring_b = [k for k, _ in ec.most_common(50) if k not in used][:17]

        # Build strictly disjoint forward (A+B) and mirror (B+A) word tables for 100% RT!
        self.fwd_w = []
        self.mir_w = []
        seen = set()
        for i in range(17):
            a = self.ring_a[i]
            b = self.ring_b[(i * 5 + 3) % 17]
            wf = a + b
            wm = b + a
            while wf in seen or wm in seen or wf == wm:
                b = self.ring_b[(self.ring_b.index(b) + 1) % 17]
                wf, wm = a + b, b + a
            seen.add(wf); seen.add(wm)
            self.fwd_w.append(wf)
            self.mir_w.append(wm)
        self.w2sym_dir = {}
        for i in range(17):
            self.w2sym_dir[self.fwd_w[i]] = (i, 0)
            self.w2sym_dir[self.mir_w[i]] = (i, 1)

    def encode_corpus(self, b_folios: list[dict], stream: list[int]) -> list[dict]:
        ptr = 0
        out = []
        for f in b_folios:
            out_paras = []
            for par in f["paras"]:
                out_lns = []
                for ln in par:
                    L = len(ln)
                    syms = stream[ptr : ptr + L]
                    ptr = (ptr + L) % (len(stream) - 100)
                    d = 0
                    ws = []
                    for x in syms:
                        w = self.fwd_w[x] if d == 0 else self.mir_w[x]
                        ws.append(w)
                        if self.flip_mode == "alternate":
                            d = 1 - d
                        else:
                            # Flip on vowels/common letters (x in {0, 4, 7, 11})
                            if x in (0, 4, 7, 11):
                                d = 1 - d
                    # 100% RT verification!
                    dec = [self.w2sym_dir[w][0] for w in ws]
                    assert dec == syms
                    out_lns.append(ws)
                out_paras.append(out_lns)
            out.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
        return out


def slot_cut_rate(folios: list[dict]) -> float:
    tot = ok = 0
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                for w in ln:
                    tot += 1
                    res = slot_cut.cut(w)
                    if res is not None:
                        p = "" if res[0] == "-" else res[0]
                        m = "".join("" if x == "-" else x for x in res[1:6])
                        e = "".join("" if x == "-" else x for x in res[6:])
                        if p + m + e == w:
                            ok += 1
    return 100.0 * ok / max(1, tot)


def main():
    print("=" * 124)
    print("M121 (Task 34): Mirror Read (`Inward A+B` vs `Outward B+A`, MirrorReadWheel) on Clean Prose P* (ZL + IT)")
    print("=" * 124)

    b_zl = probes.load_b_structure("zl")
    b_it = probes.load_b_structure("it")
    latin = probes.load_latin_stream(n_chars=50000)

    p_mir = make_plant_mirror(b_zl, rate=0.10, seed=12110)
    w_alt = MirrorReadWheel(b_zl, flip_mode="alternate", seed=12120).encode_corpus(b_zl, latin)
    w_trg = MirrorReadWheel(b_zl, flip_mode="trigger", seed=12121).encode_corpus(b_zl, latin)

    print("\n--- PART 1: Piece-Swapped `(u+v, v+u)` & Char-Reversed `(w, rev(w))` Pairs (per 10k pairs, 150x Within-Folio Shuffle) ---")
    hdr1 = f"{'Corpus':18s} | {'ADJ_SWAP (ex, z, p)':>22s} | {'LINE_SWAP (ex, z, p)':>22s} | {'PARA_SWAP (ex, z, p)':>22s} | {'LINE_REV (ex, z, p)':>21s}"
    print(hdr1)
    print("-" * len(hdr1))
    for name, ds in [
        ("PLANT_MIRROR_10", p_mir),
        ("MIRROR_W_ALT",    w_alt),
        ("CURRIER_B_ZL",    b_zl),
        ("CURRIER_B_IT",    b_it),
    ]:
        r = audit_swap_excess(ds, n_perm=150, seed=12101)
        def fcell(t):
            o, ex, z, p = t
            return f"{o:5.1f} ({ex:+5.1f},{z:+4.1f},{p:3d})"
        print(
            f"{name:18s} | {fcell(r['adj_swap']):>22s} | {fcell(r['line_swap']):>22s} | "
            f"{fcell(r['para_swap']):>22s} | {fcell(r['line_rev']):>21s}"
        )

    print("\n--- PART 2: 100.0% RT MirrorReadWheel vs Currier B (PME Rigidity, Local Walls & K3/STEP4) ---")
    hdr2 = f"{'Corpus':18s} | {'PME_ok%':>7s} | {'E->P/P->E':>11s} {'SH->q':>6s} {'Hap%':>5s} {'TTR1k':>5s} {'AA/ABA':>9s} | {'K3':>5s} {'STEP4':>8s}"
    print(hdr2)
    print("-" * len(hdr2))
    for name, ds in [
        ("MIRROR_W_ALT", w_alt),
        ("MIRROR_W_TRG", w_trg),
        ("CURRIER_B_ZL", b_zl),
        ("CURRIER_B_IT", b_it),
    ]:
        pme_r = slot_cut_rate(ds)
        mf, mb, rat = probes.eval_ep_asymmetry(ds)
        lw = probes.eval_local_walls(ds)
        k3 = probes.eval_k3_and_step4(ds)
        aa = f"{lw['aa']:.2f}/{lw['aba']:.2f}"
        s4 = f"{k3['s4_h']}/{k3['s4_t']}"
        ep = f"{mf:3.0f}({rat:4.1f}x)"
        print(
            f"{name:18s} | {pme_r:6.1f}% | {ep:>11s} {lw['sh_q']:+5.1f}p {lw['hap']:4.1f}% {lw['ttr']:.3f} {aa:>9s} | "
            f"{k3['sync']:4.2f}x {s4:>8s}"
        )


if __name__ == "__main__":
    main()
