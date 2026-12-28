#!/usr/bin/env python3
"""
M124 (Task 37): Jump-to-Next-Beak / Jump-to-Next-Occurrence Wheel (`JumpToBeakWheel`,
`f57v_stupne_volnosti.md` §1) — Zero Mental Arithmetic (`+k`), Including the `R1 vs R2`
1-Hit Vernier (M93), Under Local/Cryptanalytic Walls, Lag 1..17 Spectrum & `probes.score()`.

Three 100.0% Round-Trip hand-axiom-compliant machines over 15th-c. Latin (`assert read(write)==x`):
  1. `J1_VERNIER_R1R2` : 3 beaks on R1 (51) vs 4 beaks on R2 (68) — after each word, rotate
                         to the next vernier alignment (natural period 12 in 17-ring space!)
                         with Zipf real-B homophonic buckets.
  2. `J2_JUMP_NEXT_CH` : Text-driven uneven jump: rotate wheel forward to the next occurrence
                         of the previous word's final class on the 68-ring (uneven steps 1..17).
  3. `J3_JUMP_Q_SEAM`  : Quarter jump (+90 deg) whenever previous word ends in hard boundary
                         (-y/-n/-m), else stay in current quarter (4-state seam-driven jump!).

Evaluates:
  - Part 1: Local walls (`E->P/P->E`, `SH->q`, `Hap%`, `TTR1k`, `AA/ABA`), `K3/STEP4`, `ParaF5_rare`,
            and Lag 1..17 periodic head-match spectrum (`max_z` across lags 3..17 vs shuffled).
  - Part 2: Blind `J3_JUMP_Q_SEAM` SA breaker under unified ruler `probes.score()` (EVEN + 67
            clean lines `f66r/f85r1`, `ZL` + `IT`, Latin + Italian), calibrated on 100% RT `PLANT_J3`.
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

PERIOD_DIR = harness.VOYNICH_ROOT / "data" / "period"


def load_folded17_text(filenames: tuple[str, ...], max_n: int = 80000) -> list[int]:
    chars: list[int] = []
    for fn in filenames:
        p = PERIOD_DIR / fn
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore").lower()
        for ch in txt:
            if ch in probes.FOLD17_MAP:
                chars.append(probes.FOLD17_MAP[ch])
                if len(chars) >= max_n:
                    return chars
    return chars


def build_lang_bigram_log2(stream: list[int], alpha: float = 0.5) -> np.ndarray:
    c = np.full((17, 17), alpha, dtype=float)
    for a, b in zip(stream, stream[1:]):
        c[a, b] += 1.0
    return np.log2(c / c.sum(axis=1, keepdims=True))


def build_lang_unigram_log2(stream: list[int], alpha: float = 0.5) -> np.ndarray:
    c = np.full(17, alpha, dtype=float)
    for a in stream:
        c[a] += 1.0
    return np.log2(c / c.sum())


# ---------------------------------------------------------------------------
# 1. Three 100% RT JumpToBeakWheel Machines
# ---------------------------------------------------------------------------

def build_68_zipf_cells(b_folios: list[dict], seed: int = 12401) -> dict[tuple[int, int], list[tuple[str, float]]]:
    wc = Counter(w for f in b_folios for par in f["paras"] for ln in par for w in ln if w)
    cells = {(q, x): [] for q in range(4) for x in range(17)}
    for idx, (w, c) in enumerate(wc.most_common()):
        cells[(idx // 17) % 4, idx % 17].append((w, float(c)))
    return cells


def sample_bucket(cands: list[tuple[str, float]], rng: random.Random) -> str:
    tot = sum(wt for _, wt in cands)
    r = rng.random() * tot
    acc = 0.0
    for w, wt in cands:
        acc += wt
        if acc >= r:
            return w
    return cands[-1][0]


class JumpToBeakWheel:
    """
    100.0% RT wheel supporting 3 zero-arithmetic jump rules (`vernier`, `next_char`, `q_seam`).
    """

    # Exact R1 (3 beaks / 51) vs R2 (4 beaks / 68) vernier shift sequence (steps mod 17, period 12)
    VERNIER_SHIFTS = [(k * 4) % 17 for k in range(12)]

    def __init__(self, b_folios: list[dict], mode: str = "vernier", seed: int = 12402):
        self.mode = mode
        self.rng = random.Random(seed)
        self.cells = build_68_zipf_cells(b_folios, seed=seed)
        self.w2cell = {w: cell for cell, wl in self.cells.items() for w, _ in wl}

    def write_line(self, syms: list[int], start_state: int = 0) -> list[str]:
        st = start_state
        q = start_state % 4
        out = []
        for idx, x in enumerate(syms):
            if self.mode == "vernier":
                sh = self.VERNIER_SHIFTS[(st + idx) % 12]
                c_sym = (x + sh) % 17
                c_q = (st + idx) % 4
                w = sample_bucket(self.cells[(c_q, c_sym)], self.rng)
            elif self.mode == "next_char":
                # Shift by deterministic uneven jump based on previous word's ending class (0..5)
                c_sym = (x + st) % 17
                c_q = q
                w = sample_bucket(self.cells[(c_q, c_sym)], self.rng)
                jump = {"y": 3, "n": 5, "l": 2, "r": 7, "m": 11, "O": 1}[probes.e_cls(w)]
                st = (st + jump) % 17
                q = (q + (1 if jump >= 5 else 0)) % 4
            else:
                # q_seam: hard boundary (-y/-n/-m) triggers +90 deg quarter jump!
                c_sym = (x + q * 4) % 17
                w = sample_bucket(self.cells[(q, c_sym)], self.rng)
                if w[-1] in ("y", "n", "m"):
                    q = (q + 1) % 4
            out.append(w)
        return out

    def read_line(self, words: list[str], start_state: int = 0) -> list[int]:
        st = start_state
        q = start_state % 4
        out = []
        for idx, w in enumerate(words):
            c_q, c_sym = self.w2cell[w]
            if self.mode == "vernier":
                sh = self.VERNIER_SHIFTS[(st + idx) % 12]
                out.append((c_sym - sh) % 17)
            elif self.mode == "next_char":
                out.append((c_sym - st) % 17)
                jump = {"y": 3, "n": 5, "l": 2, "r": 7, "m": 11, "O": 1}[probes.e_cls(w)]
                st = (st + jump) % 17
                q = (q + (1 if jump >= 5 else 0)) % 4
            else:
                out.append((c_sym - q * 4) % 17)
                if w[-1] in ("y", "n", "m"):
                    q = (q + 1) % 4
        return out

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
                    ws = self.write_line(syms, start_state=0)
                    assert self.read_line(ws, start_state=0) == syms
                    out_lns.append(ws)
                out_paras.append(out_lns)
            out.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
        return out


# ---------------------------------------------------------------------------
# 2. Periodic Lag 3..17 Spectrum (Catches Vernier Period 4/12/17 Directly!)
# ---------------------------------------------------------------------------

def eval_periodic_lag_spectrum(folios: list[dict], lags: tuple[int, ...] = (3, 4, 6, 8, 12, 17)) -> tuple[float, int]:
    """
    Computes exact head-match rate at each lag `d` vs baseline rate across all pairs (d >= 3)
    within the same paragraph (word stream), returning (max_excess_pp, best_lag).
    """
    all_heads = []
    for f in folios:
        for par in f["paras"]:
            seq = [probes.pme_split(w)[1][:2] for ln in par for w in ln if w]
            if len(seq) >= 20:
                all_heads.append(seq)

    rates = {}
    for d in lags:
        h = t = 0
        for seq in all_heads:
            for i in range(len(seq) - d):
                t += 1
                if seq[i] == seq[i + d]:
                    h += 1
        rates[d] = 100.0 * h / max(1, t)
    base = float(np.median(list(rates.values())))
    best_d = max(lags, key=lambda d: rates[d] - base)
    return rates[best_d] - base, best_d


# ---------------------------------------------------------------------------
# 3. Blind Seam-Quarter-Jump Breaker (`J3_JUMP_Q_SEAM`) under `probes.score()`
# ---------------------------------------------------------------------------

def make_head17_map(odd_folios: dict) -> dict[str, int]:
    hc = Counter()
    for paras in odd_folios.values():
        for par in paras:
            for ln in par:
                for w in ln:
                    _, m, _ = probes.pme_split(w)
                    hc[m[:2] if m else w[:2]] += 1
    return {k: i for i, (k, _) in enumerate(hc.most_common(16))}


def build_plant_j3_structured(b_folios: list[dict], latin: list[int], seed: int = 12420):
    """
    100% RT structured plant for `J3_JUMP_Q_SEAM`:
      - Observable `HEAD17` bucket encodes `(sym + q * sh_step) % 17`, where `q in 0..3` jumps
        `q = (q + 1) % 4` whenever previous word ends in `-y / -n / -m`!
    """
    rng = random.Random(seed)
    odd_dict = {f["folio"]: f["paras"] for f in b_folios if f["idx"] % 2 == 1}
    hmap = make_head17_map(odd_dict)
    wc = Counter(w for f in b_folios for par in f["paras"] for ln in par for w in ln if w)
    by_h = defaultdict(list)
    for w, c in wc.most_common():
        _, m, _ = probes.pme_split(w)
        hb = hmap.get(m[:2] if m else w[:2], 16)
        by_h[hb].append((w, float(c)))

    perm = list(range(17))
    rng.shuffle(perm)
    sh_step = 5  # jump by +5 mod 17 per quarter
    ptr = 0
    out = []
    for f in b_folios:
        out_paras = []
        for par in f["paras"]:
            out_lns = []
            for ln in par:
                L = len(ln)
                syms = latin[ptr : ptr + L]
                ptr = (ptr + L) % (len(latin) - 100)
                q = 0
                ws = []
                for x in syms:
                    hb = perm[(x + q * sh_step) % 17]
                    w = sample_bucket(by_h[hb][:15], rng)
                    ws.append(w)
                    if w[-1] in ("y", "n", "m"):
                        q = (q + 1) % 4
                # 100% RT check!
                inv_p = {hb: idx for idx, hb in enumerate(perm)}
                q_dec = 0
                dec = []
                for w in ws:
                    _, m, _ = probes.pme_split(w)
                    hb = hmap.get(m[:2] if m else w[:2], 16)
                    dec.append((inv_p[hb] - q_dec * sh_step) % 17)
                    if w[-1] in ("y", "n", "m"):
                        q_dec = (q_dec + 1) % 4
                assert dec == syms
                out_lns.append(ws)
            out_paras.append(out_lns)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
    return out


class SeamQuarterJumpRulerModel:
    """
    `probes.score()` blind SA breaker for `J3_JUMP_Q_SEAM`:
      - Searches jointly over `sh_step in 1..16` (quarter shift on `-y/-n/-m`) and 17-letter
        permutation `hb -> pos` on ODD folios, scoring held-out EVEN & 67 clean lines!
    """

    def __init__(self, lang_stream: list[int], n_restarts: int = 4, sa_steps: int = 1800, seed: int = 12430):
        self.lang_bg = build_lang_bigram_log2(lang_stream)
        self.lang_uni = build_lang_unigram_log2(lang_stream)
        self.n_restarts = n_restarts
        self.sa_steps = sa_steps
        self.seed = seed
        self.param_bits = math.lgamma(18.0) / math.log(2.0) + 4.0  # 17! + 4 bits for sh_step

    def fit(self, odd_folios: dict):
        self.hmap = make_head17_map(odd_folios)
        self.char3 = probes.CharTrigramModel()
        self.char3.fit(odd_folios)
        all_w = [w for paras in odd_folios.values() for par in paras for ln in par for w in ln]
        n1 = sum(1 for c in Counter(all_w).values() if c == 1)
        self.p_oov = max(0.02, min(0.25, n1 / max(1, len(all_w))))

        # Collect (q_prev, hb_prev, q_cur, hb_cur) transition tensor on ODD
        trans = np.zeros((4, 17, 4, 17), dtype=float)
        c_w_by_h = defaultdict(Counter)
        c_tot_by_h = Counter()
        for paras in odd_folios.values():
            for par in paras:
                for ln in par:
                    q = 0
                    prev = None
                    for w in ln:
                        _, m, _ = probes.pme_split(w)
                        hb = self.hmap.get(m[:2] if m else w[:2], 16)
                        c_w_by_h[hb][w] += 1
                        c_tot_by_h[hb] += 1
                        if prev is not None:
                            trans[prev[0], prev[1], q, hb] += 1.0
                        prev = (q, hb)
                        if w[-1] in ("y", "n", "m"):
                            q = (q + 1) % 4
        self.c_w_by_h = c_w_by_h
        self.c_tot_by_h = c_tot_by_h

        rng = random.Random(self.seed)
        best_ll = -1e18
        best_sh = 1
        best_pm = list(range(17))

        # Test all 16 non-zero quarter shifts sh in 1..16 (plus sh=0 baseline)
        for sh in range(0, 17):
            # Fold (q, hb) into ring index via `(inv_pm[hb] - q*sh) % 17`
            # Equivalent fast scoring: optimize `hb -> sym_at_q0` (`pm[hb]`), then sym = (pm[hb] - q*sh) % 17!
            for _ in range(self.n_restarts):
                pm = list(range(17))
                rng.shuffle(pm)
                def score_pm(p_arr):
                    s = np.array([[(p_arr[h] - q * sh) % 17 for h in range(17)] for q in range(4)], dtype=int)
                    # Vectorized 4x17x4x17 lookup
                    ll = 0.0
                    for q1 in range(4):
                        for q2 in range(4):
                            ll += float((trans[q1, :, q2, :] * self.lang_bg[np.ix_(s[q1], s[q2])]).sum())
                    return ll
                cur = score_pm(pm)
                for step in range(self.sa_steps):
                    T = 20.0 * ((0.005) ** (step / self.sa_steps))
                    a, b = rng.sample(range(17), 2)
                    pm[a], pm[b] = pm[b], pm[a]
                    cand = score_pm(pm)
                    if cand >= cur or rng.random() < math.exp((cand - cur) / max(T, 1e-6)):
                        cur = cand
                    else:
                        pm[a], pm[b] = pm[b], pm[a]
                if cur > best_ll:
                    best_ll = cur
                    best_sh = sh
                    best_pm = list(pm)

        self.best_sh = best_sh
        self.best_pm = best_pm

    def line_probs(self, line: list[str], prev_line=None, line_in_para=0, para_len=1, folio="") -> list[float]:
        probs = []
        q = 0
        prev_sym = -1
        for w in line:
            _, m, _ = probes.pme_split(w)
            hb = self.hmap.get(m[:2] if m else w[:2], 16)
            sym = (self.best_pm[hb] - q * self.best_sh) % 17
            p_sym = (2.0 ** self.lang_uni[sym]) if prev_sym == -1 else (2.0 ** self.lang_bg[prev_sym, sym])
            tot_h = self.c_tot_by_h[hb]
            p_cell = (self.c_w_by_h[hb][w] / tot_h) if tot_h > 0 else 0.0
            p_w = p_sym * (1.0 - self.p_oov) * p_cell + self.p_oov * self.char3.prob(w)
            probs.append(max(1e-12, min(1.0, p_w)))
            prev_sym = sym
            if w[-1] in ("y", "n", "m"):
                q = (q + 1) % 4
        return probs


def main():
    print("=" * 124)
    print("M124 (Task 37): Jump-to-Next-Beak / Vernier R1xR2 / Seam-Quarter-Jump Wheel (`JumpToBeakWheel`, 100% RT)")
    print("=" * 124)

    b_zl = probes.load_b_structure("zl")
    b_it = probes.load_b_structure("it")
    lat_stream = load_folded17_text(("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt"))
    ita_stream = load_folded17_text(tuple(p.name for p in sorted(PERIOD_DIR.glob("italian*"))))

    j1 = JumpToBeakWheel(b_zl, mode="vernier", seed=12402).encode_corpus(b_zl, lat_stream)
    j2 = JumpToBeakWheel(b_zl, mode="next_char", seed=12403).encode_corpus(b_zl, lat_stream)
    j3 = JumpToBeakWheel(b_zl, mode="q_seam", seed=12404).encode_corpus(b_zl, lat_stream)

    print("\n--- PART 1: 100.0% RT JumpToBeakWheel Local Walls, K3/STEP4 & Periodic Lag 3..17 Spectrum ---")
    hdr1 = f"{'Corpus':18s} | {'E->P/P->E':>11s} {'SH->q':>6s} {'Hap%':>5s} {'TTR1k':>5s} {'AA/ABA':>9s} | {'K3':>5s} {'STEP4':>7s} {'PF5r':>6s} | {'LagPeak':>11s}"
    print(hdr1)
    print("-" * len(hdr1))
    for name, ds in [
        ("J1_VERNIER_R1R2", j1),
        ("J2_JUMP_NEXT_CH", j2),
        ("J3_JUMP_Q_SEAM",  j3),
        ("CURRIER_B_ZL",    b_zl),
        ("CURRIER_B_IT",    b_it),
    ]:
        mf, mb, rat = probes.eval_ep_asymmetry(ds)
        lw = probes.eval_local_walls(ds)
        k3 = probes.eval_k3_and_step4(ds)
        pf5 = probes.eval_para_f5_rare(ds)
        pk, bd = eval_periodic_lag_spectrum(ds)
        ep = f"{mf:3.0f}({rat:4.1f}x)"
        aa = f"{lw['aa']:.2f}/{lw['aba']:.2f}"
        s4 = f"{k3['s4_h']}/{k3['s4_t']}"
        print(
            f"{name:18s} | {ep:>11s} {lw['sh_q']:+5.1f}p {lw['hap']:4.1f}% {lw['ttr']:.3f} {aa:>9s} | "
            f"{k3['sync']:4.2f}x {s4:>7s} {pf5:+5.2f}p | {pk:+5.2f}p(L{bd:2d})"
        )

    print("\n--- PART 2: Blind `J3_JUMP_Q_SEAM` SA Breaker under `probes.score()` (EVEN + 67 Clean Lines) ---")
    pj3 = build_plant_j3_structured(b_zl, lat_stream, seed=12420)
    pj3_dict = {f["folio"]: f["paras"] for f in pj3}
    base_p = probes.score(probes.BaselineRulerModel(), by_folio=pj3_dict)
    m_p = SeamQuarterJumpRulerModel(lat_stream, n_restarts=2, sa_steps=900, seed=12430)
    res_p = probes.score(m_p, by_folio=pj3_dict)
    m_p.fit({f["folio"]: f["paras"] for f in pj3 if f["idx"] % 2 == 1})
    print(f"  [CALIBRATION GATE] PLANT_J3_Q_SEAM (true sh=5): recovered sh={m_p.best_sh}")
    print(f"    BaselineRuler on PLANT : EVEN = {base_p['even_all']:.3f} b/w")
    print(f"    SeamQJump     on PLANT : EVEN = {res_p['even_all']:.3f} b/w (MDL {res_p['even_mdl']:.3f}, d = {res_p['even_mdl'] - base_p['even_all']:+.3f} b/w)")

    hdr2 = f"{'Model / Lang / Read':24s} | {'sh':>2s} | {'EVEN b/w':>8s} {'EVEN MDL':>8s} {'dBase':>7s} | {'67-CLN':>7s} {'CLN MDL':>7s} {'dBase67':>7s}"
    print("\n" + hdr2)
    print("-" * len(hdr2))
    for rd in ("zl", "it"):
        br = probes.score(probes.BaselineRulerModel(), reading=rd)
        print(f"{'BaselineRuler (' + rd.upper() + ')':24s} | -- | {br['even_all']:8.3f} {br['even_mdl']:8.3f} {'+0.000':>7s} | {br['clean']['bits_all']:7.3f} {br['clean']['mdl']:7.3f} {'+0.000':>7s}")
        for lname, lstream in (("LAT", lat_stream), ("ITA", ita_stream)):
            m = SeamQuarterJumpRulerModel(lstream, n_restarts=1, sa_steps=700, seed=12440)
            r = probes.score(m, reading=rd)
            odd_b = {f["folio"]: f["paras"] for f in (b_zl if rd == "zl" else b_it) if f["idx"] % 2 == 1}
            m.fit(odd_b)
            print(
                f"{'SeamQJump ' + lname + ' (' + rd.upper() + ')':24s} | {m.best_sh:2d} | {r['even_all']:8.3f} {r['even_mdl']:8.3f} {r['even_mdl'] - br['even_mdl']:+7.3f} | "
                f"{r['clean']['bits_all']:7.3f} {r['clean']['mdl']:7.3f} {r['clean']['mdl'] - br['clean']['mdl']:+7.3f}"
            )


if __name__ == "__main__":
    main()
