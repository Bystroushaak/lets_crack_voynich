#!/usr/bin/env python3
"""
M126 (Task 41): 4-Figure Center Graph + Rotating Rings (`TwoHeadGraphWheel`, Two-Head
Conditional FSM, `f57v_stupne_volnosti.md` §4) Under M114 Geometry Wall, K3/STEP4 & Regime
Autocorrelation Detector (`RegL1 / RegL2 / Reg46`) on Clean Prose P* (ZL + IT).

Physical mechanism (100.0% Round-Trip over 15th-c. Latin, `assert read(write(x)) == x`):
  - State: `(graph_node g in 0..3, disk1 pos1 in 0..16, disk2 pos2 in 0..16, dir d in {+1,-1})`.
  - Encodes plaintext symbol `x in 0..16` by emitting a real Currier B word from disjoint cell
    `(g, c)` where `c = (x + pos1) % 17` (so decoder reads both `g` and `c` from the word!).
  - Two-head conditional transition driven by what sits under HEAD 2 (`h2 = (pos2 + c) % 17`):
      * `h2 in {0, 4, 8, 12}` -> step along 4-figure center graph (`g = (g + 1) % 4` or `g ^= 2`)
      * `h2 in {2, 6, 10}`    -> flip direction `d = -d`
      * `pos1 = (pos1 + d) % 17`, `pos2 = (pos2 + 1 + (g % 2)) % 17`.

Two 100% RT variants:
  - `2HEAD_A_MORPH4`: 4 graph nodes correspond to 4 observable morphological output rings
                      (`q-`, `o-`, `ch/sh-`, `other`), Zipf real B words inside each cell.
  - `2HEAD_B_MIXED4`: 4 graph nodes use 4 interleaved Zipf buckets (no obvious prefix partition).

Evaluates:
  1. Model-free geometry profile (`I(P;M)`, `I(M;E)`, `E->P/P->E`, `SH->q`, `Hap%`, `TTR1k`,
     `AA/ABA`, `K4_SD`, `K3/STEP4`, `ParaF5_rare`) vs Currier B (`ZL` + `IT`).
  2. Multi-lag Regime Autocorrelation Detector (`RegL1`, `RegL2`, `Reg46` across 4-class
     prefix & ending regimes vs 40x within-paragraph shuffle): catches 4-figure ring switching!
"""

from __future__ import annotations

import math
import os
import random
import sys
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes


def mi_mbit(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    c_xy = Counter(pairs)
    c_x = Counter(x for x, _ in pairs)
    c_y = Counter(y for _, y in pairs)
    return 1000.0 * sum((c / n) * math.log2((c * n) / (c_x[x] * c_y[y])) for (x, y), c in c_xy.items())


def word_p4(w: str) -> int:
    if w.startswith("q"):
        return 0
    if w.startswith("o"):
        return 1
    if w.startswith("ch") or w.startswith("sh"):
        return 2
    return 3


def word_e4(w: str) -> int:
    if w.endswith("y"):
        return 0
    if w.endswith("n") or w.endswith("m"):
        return 1
    if w.endswith("l") or w.endswith("r"):
        return 2
    return 3


def sample_bucket(cands: list[tuple[str, float]], rng: random.Random) -> str:
    tot = sum(wt for _, wt in cands)
    r = rng.random() * tot
    acc = 0.0
    for w, wt in cands:
        acc += wt
        if acc >= r:
            return w
    return cands[-1][0]


# ---------------------------------------------------------------------------
# 1. 100% RT TwoHeadGraphWheel (4-Figure Center Graph + 2 Rotating Disks)
# ---------------------------------------------------------------------------

class TwoHeadGraphWheel:
    """
    100.0% RT two-head conditional FSM combining the 4-figure center graph with 2 rotating disks.
    """

    def __init__(self, b_folios: list[dict], mode: str = "morph4", seed: int = 12601):
        self.mode = mode
        self.rng = random.Random(seed)
        wc = Counter(w for f in b_folios for par in f["paras"] for ln in par for w in ln if w)
        cells: dict[tuple[int, int], list[tuple[str, float]]] = {(g, c): [] for g in range(4) for c in range(17)}

        if mode == "morph4":
            # 4 graph nodes = 4 observable morphological rings (q-, o-, ch/sh-, other)
            by_g = defaultdict(list)
            for w, cnt in wc.most_common():
                by_g[word_p4(w)].append((w, float(cnt)))
            for g in range(4):
                for idx, (w, cnt) in enumerate(by_g[g]):
                    cells[(g, idx % 17)].append((w, cnt))
        else:
            # 4 interleaved disjoint Zipf rings
            for idx, (w, cnt) in enumerate(wc.most_common()):
                cells[(idx // 17) % 4, idx % 17].append((w, float(cnt)))

        self.cells = cells
        self.w2gc = {w: gc for gc, wl in cells.items() for w, _ in wl}

    @staticmethod
    def _step_state(g: int, pos1: int, pos2: int, d: int, c: int) -> tuple[int, int, int, int]:
        h2 = (pos2 + c) % 17
        if h2 in (0, 4, 8, 12):
            # Conditional graph edge transition (opposite vs adjacent)
            g = (g ^ 2) if (h2 in (0, 8)) else ((g + 1) % 4)
        if h2 in (2, 6, 10):
            d = -d
        pos1 = (pos1 + d) % 17
        pos2 = (pos2 + 1 + (g % 2)) % 17
        return g, pos1, pos2, d

    def write_line(self, syms: list[int], init_state: tuple[int, int, int, int]) -> list[str]:
        g, pos1, pos2, d = init_state
        out = []
        for x in syms:
            c = (x + pos1) % 17
            w = sample_bucket(self.cells[(g, c)], self.rng)
            out.append(w)
            g, pos1, pos2, d = self._step_state(g, pos1, pos2, d, c)
        return out

    def read_line(self, words: list[str], init_state: tuple[int, int, int, int]) -> list[int]:
        g, pos1, pos2, d = init_state
        out = []
        for w in words:
            wg, c = self.w2gc[w]
            assert wg == g, f"Graph node desync: expected {g}, got {wg}"
            out.append((c - pos1) % 17)
            g, pos1, pos2, d = self._step_state(g, pos1, pos2, d, c)
        return out

    def encode_corpus(self, b_folios: list[dict], stream: list[int]) -> list[dict]:
        ptr = 0
        out = []
        for f in b_folios:
            out_paras = []
            for par in f["paras"]:
                out_lns = []
                # Continuous state across paragraph (reset per paragraph)
                st = (self.rng.randrange(4), self.rng.randrange(17), self.rng.randrange(17), 1)
                for ln in par:
                    L = len(ln)
                    syms = stream[ptr : ptr + L]
                    ptr = (ptr + L) % (len(stream) - 100)
                    ws = self.write_line(syms, st)
                    assert self.read_line(ws, st) == syms
                    # Advance st for next line
                    g, pos1, pos2, d = st
                    for w in ws:
                        _, c = self.w2gc[w]
                        g, pos1, pos2, d = self._step_state(g, pos1, pos2, d, c)
                    st = (g, pos1, pos2, d)
                    out_lns.append(ws)
                out_paras.append(out_lns)
            out.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
        return out


# ---------------------------------------------------------------------------
# 2. Multi-Lag Regime Autocorrelation Detector (RegL1, RegL2, Reg46)
# ---------------------------------------------------------------------------

def eval_regime_autocorr(folios: list[dict], cls_fn, n_perm: int = 40, seed: int = 12620) -> dict:
    """
    Measures same-regime match excess (percentage points) at lag 1, lag 2, and lags 4..6
    within paragraph lines vs 40x within-paragraph word shuffling.
    """
    seqs = []
    for f in folios:
        for par in f["paras"]:
            ws = [cls_fn(w) for ln in par for w in ln if w]
            if len(ws) >= 10:
                seqs.append(ws)

    def match_rates(slist):
        r = {}
        for name, lags in (("L1", (1,)), ("L2", (2,)), ("L46", (4, 5, 6))):
            h = t = 0
            for seq in slist:
                L = len(seq)
                for d in lags:
                    for i in range(L - d):
                        t += 1
                        if seq[i] == seq[i + d]:
                            h += 1
            r[name] = 100.0 * h / max(1, t)
        return r

    obs = match_rates(seqs)
    rng = random.Random(seed)
    nulls = {"L1": [], "L2": [], "L46": []}
    for _ in range(n_perm):
        sh = []
        for seq in seqs:
            cp = list(seq)
            rng.shuffle(cp)
            sh.append(cp)
        mr = match_rates(sh)
        for k in nulls:
            nulls[k].append(mr[k])

    out = {}
    for k in ("L1", "L2", "L46"):
        ex = obs[k] - float(np.mean(nulls[k]))
        p = sum(1 for v in nulls[k] if v >= obs[k])
        out[k] = (ex, p)
    return out


def main():
    print("=" * 124)
    print("M126 (Task 41): 4-Figure Center Graph + 2 Rotating Disks (TwoHeadGraphWheel, 100% RT Conditional FSM) vs Currier B")
    print("=" * 124)

    b_zl = probes.load_b_structure("zl")
    b_it = probes.load_b_structure("it")
    latin = probes.load_latin_stream(n_chars=60000)

    m_morph = TwoHeadGraphWheel(b_zl, mode="morph4", seed=12601).encode_corpus(b_zl, latin)
    m_mixed = TwoHeadGraphWheel(b_zl, mode="mixed4", seed=12602).encode_corpus(b_zl, latin)

    print("\n--- PART 1: M114 Geometry Wall, Local Walls & K3/STEP4 (100.0% RT TwoHeadGraphWheel vs Currier B) ---")
    hdr1 = f"{'Corpus':16s} | {'I(P;M)':>7s} {'I(M;E)':>7s} | {'E->P/P->E':>11s} {'SH->q':>6s} {'Hap%':>5s} {'TTR1k':>5s} {'AA/ABA':>9s} {'K4_SD':>5s} | {'K3':>5s} {'STEP4':>6s}"
    print(hdr1)
    print("-" * len(hdr1))
    for name, ds in [
        ("2HEAD_A_MORPH4", m_morph),
        ("2HEAD_B_MIXED4", m_mixed),
        ("CURRIER_B_ZL",   b_zl),
        ("CURRIER_B_IT",   b_it),
    ]:
        pm = [(probes.pme_split(w)[0], probes.pme_split(w)[1]) for f in ds for par in f["paras"] for ln in par for w in ln]
        me = [(probes.pme_split(w)[1], probes.pme_split(w)[2]) for f in ds for par in f["paras"] for ln in par for w in ln]
        mf, mb, rat = probes.eval_ep_asymmetry(ds)
        lw = probes.eval_local_walls(ds)
        k3 = probes.eval_k3_and_step4(ds)
        ep = f"{mf:3.0f}({rat:4.1f}x)"
        aa = f"{lw['aa']:.2f}/{lw['aba']:.2f}"
        s4 = f"{k3['s4_h']}/{k3['s4_t']}"
        print(
            f"{name:16s} | {mi_mbit(pm):6.0f}m {mi_mbit(me):6.0f}m | {ep:>11s} {lw['sh_q']:+5.1f}p {lw['hap']:4.1f}% "
            f"{lw['ttr']:.3f} {aa:>9s} {lw['k4_sd']:4.2f}x | {k3['sync']:4.2f}x {s4:>6s}"
        )

    print("\n--- PART 2: Multi-Lag Regime Autocorrelation Detector (P4 Prefix & E4 Ending Regimes, 40x Within-Para Shuffle) ---")
    hdr2 = f"{'Corpus':16s} | {'P4_L1 (p/40)':>14s} {'P4_L2 (p/40)':>14s} {'P4_L46 (p/40)':>14s} | {'E4_L1 (p/40)':>14s} {'E4_L2 (p/40)':>14s} {'E4_L46 (p/40)':>14s}"
    print(hdr2)
    print("-" * len(hdr2))
    for name, ds in [
        ("2HEAD_A_MORPH4", m_morph),
        ("2HEAD_B_MIXED4", m_mixed),
        ("CURRIER_B_ZL",   b_zl),
        ("CURRIER_B_IT",   b_it),
    ]:
        rp = eval_regime_autocorr(ds, word_p4, n_perm=40, seed=12620)
        re_ = eval_regime_autocorr(ds, word_e4, n_perm=40, seed=12621)
        def fc(t):
            return f"{t[0]:+5.2f}p ({t[1]:2d})"
        print(
            f"{name:16s} | {fc(rp['L1']):>14s} {fc(rp['L2']):>14s} {fc(rp['L46']):>14s} | "
            f"{fc(re_['L1']):>14s} {fc(re_['L2']):>14s} {fc(re_['L46']):>14s}"
        )


if __name__ == "__main__":
    main()
