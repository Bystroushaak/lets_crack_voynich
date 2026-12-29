#!/usr/bin/env python3
"""
M123 (Task 36): One Beak Sets Plaintext Letter, Remaining Three Beaks Read `(P, M, E)`
(`ThreeBeakReadWheel`, `f57v_stupne_volnosti.md` §2) Under Model-Free Profile & `probes.score()`.

Physical mechanism:
  - 4 beaks at 0, 90, 180, 270 deg over 3 concentric 17-piece strips (P-ring, M-ring, E-ring).
  - Scribe sets beak 0 to plaintext letter `x in 0..16`, then reads the output word from the
    remaining 3 beaks: `P[(x + s_p) % 17] + M[x] + E[(x + s_e) % 17]`.
  - Three 100.0% Round-Trip variants over 15th-c. Latin (`assert read(write(x)) == x`):
      1. `3BEAK_1DISK`      : `s_p = 4, s_e = 12` fixed (17 words)
      2. `3BEAK_2DISK_STEP` : `s_p` advances `+1` per word (289 words), `s_e` fixed
      3. `3BEAK_3DISK_AUTO` : `s_p` advances `+1` per word, `s_e` advances by `prev_x` (4,913 words!)

Evaluates:
  1. Model-free structural profile (M114 geometry wall): within-word `I(P;M)`, `I(M;E)`, `I(P;E)`
     vs cross-space `E->P` (in mbits), `E->P/P->E`, `SH->q`, `Hapax%`, `TTR1k`, `K3/STEP4`.
  2. Blind 2-Disk Three-Beak SA Breaker under unified ruler `probes.score()` (EVEN + 67 clean
     lines `f66r/f85r1`, `ZL` + `IT`, Latin + Italian), calibrated on 100% RT `PLANT_3BEAK_2D`.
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


def mi_mbit(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    c_xy = Counter(pairs)
    c_x = Counter(x for x, _ in pairs)
    c_y = Counter(y for _, y in pairs)
    return 1000.0 * sum((c / n) * math.log2((c * n) / (c_x[x] * c_y[y])) for (x, y), c in c_xy.items())


def eval_within_word_mis(folios: list[dict]) -> dict[str, float]:
    pm, me, pe = [], [], []
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                for w in ln:
                    p, m, e = probes.pme_split(w)
                    pm.append((p, m))
                    me.append((m, e))
                    pe.append((p, e))
    return {"I_PM": mi_mbit(pm), "I_ME": mi_mbit(me), "I_PE": mi_mbit(pe)}


# ---------------------------------------------------------------------------
# 1. 100% RT ThreeBeakReadWheel (1DISK / 2DISK_STEP / 3DISK_AUTO)
# ---------------------------------------------------------------------------

class ThreeBeakReadWheel:
    """
    100.0% RT 3-beak wheel reading P(beak1) + M(beak2) + E(beak3) when beak0 is set to `x`.
    Guaranteed injective word synthesis via canonical `probes.pme_split` or exact piece table.
    """

    def __init__(self, b_folios: list[dict], mode: str = "2disk_step", seed: int = 12301):
        self.mode = mode
        cp, cm, ce = Counter(), Counter(), Counter()
        for f in b_folios:
            for par in f["paras"]:
                for ln in par:
                    for w in ln:
                        p, m, e = probes.pme_split(w)
                        cp[p] += 1
                        if m:
                            cm[m] += 1
                        ce[e] += 1
        # 17 pieces on each ring (top frequent real B pieces)
        p_top = [k for k, _ in cp.most_common(17)]
        while len(p_top) < 17:
            p_top.append(p_top[len(p_top) % len(p_top)])
        self.p_ring = p_top[:17]
        self.m_ring = [k for k, _ in cm.most_common(17)]
        self.e_ring = [k for k, _ in ce.most_common(17)]

        # Shuffle rings deterministically so piece alignment isn't trivially frequency-sorted
        rng = random.Random(seed)
        rng.shuffle(self.p_ring)
        rng.shuffle(self.m_ring)
        rng.shuffle(self.e_ring)

        # Build exact unique inverse map (p_idx, m_idx, e_idx) -> word (resolve any string collision cleanly)
        self.triple_to_w: dict[tuple[int, int, int], str] = {}
        self.w_to_triple: dict[str, tuple[int, int, int]] = {}
        for pi in range(17):
            for mi in range(17):
                for ei in range(17):
                    w = self.p_ring[pi] + self.m_ring[mi] + self.e_ring[ei]
                    if w in self.w_to_triple:
                        # Rare concatenation collision -> disambiguate with real B ending suffix
                        cand = w + "y"
                        while cand in self.w_to_triple:
                            cand += "y"
                        w = cand
                    self.triple_to_w[(pi, mi, ei)] = w
                    self.w_to_triple[w] = (pi, mi, ei)

    def write_line(self, syms: list[int], s_p0: int = 4, s_e0: int = 12) -> list[str]:
        s_p, s_e = s_p0 % 17, s_e0 % 17
        out = []
        for x in syms:
            pi = (x + s_p) % 17
            mi = x
            ei = (x + s_e) % 17
            out.append(self.triple_to_w[(pi, mi, ei)])
            if self.mode == "2disk_step":
                s_p = (s_p + 1) % 17
            elif self.mode == "3disk_auto":
                s_p = (s_p + 1) % 17
                s_e = (s_e + x + 1) % 17
        return out

    def read_line(self, words: list[str]) -> list[int]:
        return [self.w_to_triple[w][1] for w in words]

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
                    ws = self.write_line(syms, s_p0=4, s_e0=12)
                    assert self.read_line(ws) == syms
                    out_lns.append(ws)
                out_paras.append(out_lns)
            out.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
        return out


# ---------------------------------------------------------------------------
# 2. Blind Three-Beak (M + E Coupling + Shifting P) Breaker under `probes.score()`
# ---------------------------------------------------------------------------

def make_m17_e17_maps(odd_folios: dict) -> tuple[dict[str, int], dict[str, int]]:
    cm, ce = Counter(), Counter()
    for paras in odd_folios.values():
        for par in paras:
            for ln in par:
                for w in ln:
                    _, m, e = probes.pme_split(w)
                    cm[m] += 1
                    ce[e] += 1
    m_map = {k: i for i, (k, _) in enumerate(cm.most_common(16))}
    e_map = {k: i for i, (k, _) in enumerate(ce.most_common(16))}
    return m_map, e_map


class ThreeBeakRulerModel:
    """
    `probes.score()` scorer for ThreeBeakReadWheel:
      - Recovers 17-letter mapping `m_bucket -> plaintext sym` via SA on ODD folios
      - Simultaneously models the 3-beak fixed angular offset `E_bucket | M_bucket` (beak 3
        locked at +90 deg from beak 2!) and `P` step-shift `P_bucket | (M_bucket, pos_in_line % 17)`.
      - Strictly normalized `sum P(w) <= 1.0` with `CharTrigramModel` backoff.
    """

    def __init__(self, lang_stream: list[int], n_restarts: int = 8, sa_steps: int = 2500, seed: int = 12320):
        self.lang_bg = build_lang_bigram_log2(lang_stream)
        self.lang_uni = build_lang_unigram_log2(lang_stream)
        self.n_restarts = n_restarts
        self.sa_steps = sa_steps
        self.seed = seed
        self.param_bits = math.lgamma(18.0) / math.log(2.0)  # 17! key permutation (~48.3 bits)

    def fit(self, odd_folios: dict):
        self.m_map, self.e_map = make_m17_e17_maps(odd_folios)
        self.char3 = probes.CharTrigramModel()
        self.char3.fit(odd_folios)

        all_w = [w for paras in odd_folios.values() for par in paras for ln in par for w in ln]
        n1 = sum(1 for c in Counter(all_w).values() if c == 1)
        self.p_oov = max(0.02, min(0.25, n1 / max(1, len(all_w))))

        bg_m = np.zeros((17, 17), dtype=float)
        c_em = np.full((17, 17), 0.25, dtype=float)
        c_w_by_me = defaultdict(Counter)
        c_tot_by_me = Counter()
        c_w_by_pos = defaultdict(Counter)
        c_tot_by_pos = Counter()

        for paras in odd_folios.values():
            for par in paras:
                for ln in par:
                    prev_m = -1
                    for wi, w in enumerate(ln):
                        _, m, e = probes.pme_split(w)
                        mi = self.m_map.get(m, 16)
                        ei = self.e_map.get(e, 16)
                        c_em[mi, ei] += 1.0
                        c_w_by_me[(mi, ei)][w] += 1
                        c_tot_by_me[(mi, ei)] += 1
                        c_w_by_pos[(mi, wi % 17)][w] += 1
                        c_tot_by_pos[(mi, wi % 17)] += 1
                        if prev_m != -1:
                            bg_m[prev_m, mi] += 1.0
                        prev_m = mi

        self.p_e_given_m = c_em / c_em.sum(axis=1, keepdims=True)
        self.c_w_by_me = c_w_by_me
        self.c_tot_by_me = c_tot_by_me
        self.c_w_by_pos = c_w_by_pos
        self.c_tot_by_pos = c_tot_by_pos

        # SA search for m_bucket -> plaintext sym
        rng = random.Random(self.seed)
        best_ll = -1e18
        best_pm = list(range(17))
        for _ in range(self.n_restarts):
            pm = list(range(17))
            rng.shuffle(pm)
            idx = np.array(pm, dtype=int)
            cur = float((bg_m * self.lang_bg[np.ix_(idx, idx)]).sum())
            for step in range(self.sa_steps):
                T = 25.0 * ((0.005) ** (step / self.sa_steps))
                a, b = rng.sample(range(17), 2)
                pm[a], pm[b] = pm[b], pm[a]
                idx = np.array(pm, dtype=int)
                cand = float((bg_m * self.lang_bg[np.ix_(idx, idx)]).sum())
                if cand >= cur or rng.random() < math.exp((cand - cur) / max(T, 1e-6)):
                    cur = cand
                else:
                    pm[a], pm[b] = pm[b], pm[a]
            if cur > best_ll:
                best_ll = cur
                best_pm = list(pm)
        self.m_to_sym = best_pm

    def line_probs(self, line: list[str], prev_line=None, line_in_para=0, para_len=1, folio="") -> list[float]:
        probs = []
        prev_m = -1
        for wi, w in enumerate(line):
            _, m, e = probes.pme_split(w)
            mi = self.m_map.get(m, 16)
            ei = self.e_map.get(e, 16)
            sym = self.m_to_sym[mi]
            if prev_m == -1:
                p_sym = 2.0 ** self.lang_uni[sym]
            else:
                p_sym = 2.0 ** self.lang_bg[self.m_to_sym[prev_m], sym]
            tot_pos = self.c_tot_by_pos[(mi, wi % 17)]
            tot_me = self.c_tot_by_me[(mi, ei)]
            p_pos = (self.c_w_by_pos[(mi, wi % 17)][w] / tot_pos) if tot_pos > 0 else 0.0
            p_me = (float(self.p_e_given_m[mi, ei]) * (self.c_w_by_me[(mi, ei)][w] / tot_me)) if tot_me > 0 else 0.0
            p_cell = 0.65 * p_pos + 0.35 * p_me
            p_w = p_sym * (1.0 - self.p_oov) * p_cell + self.p_oov * self.char3.prob(w)
            probs.append(max(1e-12, min(1.0, p_w)))
            prev_m = mi
        return probs


def main():
    print("=" * 124)
    print("M123 (Task 36): One Beak Sets Letter, Three Beaks Read (P, M, E) — Model-Free Profile & Unified Ruler probes.score()")
    print("=" * 124)

    b_zl = probes.load_b_structure("zl")
    b_it = probes.load_b_structure("it")
    lat_stream = load_folded17_text(("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt"))
    ita_stream = load_folded17_text(tuple(p.name for p in sorted(PERIOD_DIR.glob("italian*"))))

    w1d = ThreeBeakReadWheel(b_zl, mode="1disk", seed=12301).encode_corpus(b_zl, lat_stream)
    w2d = ThreeBeakReadWheel(b_zl, mode="2disk_step", seed=12302).encode_corpus(b_zl, lat_stream)
    w3d = ThreeBeakReadWheel(b_zl, mode="3disk_auto", seed=12303).encode_corpus(b_zl, lat_stream)

    print("\n--- PART 1: Model-Free Within-Word MI vs Cross-Space Seam & Local Walls (100.0% RT) ---")
    hdr1 = f"{'Corpus':18s} | {'I(P;M)':>7s} {'I(M;E)':>7s} {'I(P;E)':>7s} | {'E->P/P->E':>11s} {'SH->q':>6s} {'Hap%':>5s} {'TTR1k':>5s} | {'K3':>5s} {'STEP4':>9s}"
    print(hdr1)
    print("-" * len(hdr1))
    for name, ds in [
        ("3BEAK_1DISK",      w1d),
        ("3BEAK_2DISK_STEP", w2d),
        ("3BEAK_3DISK_AUTO", w3d),
        ("CURRIER_B_ZL",     b_zl),
        ("CURRIER_B_IT",     b_it),
    ]:
        mis = eval_within_word_mis(ds)
        mf, mb, rat = probes.eval_ep_asymmetry(ds)
        lw = probes.eval_local_walls(ds)
        k3 = probes.eval_k3_and_step4(ds)
        ep = f"{mf:3.0f}({rat:4.1f}x)"
        s4 = f"{k3['s4_h']}/{k3['s4_t']}"
        print(
            f"{name:18s} | {mis['I_PM']:6.0f}m {mis['I_ME']:6.0f}m {mis['I_PE']:6.0f}m | "
            f"{ep:>11s} {lw['sh_q']:+5.1f}p {lw['hap']:4.1f}% {lw['ttr']:.3f} | {k3['sync']:4.2f}x {s4:>9s}"
        )

    print("\n--- PART 2: Blind Three-Beak Breaker under Unified Ruler `probes.score()` (EVEN + 67 Clean Lines) ---")
    p2d_dict = {f["folio"]: f["paras"] for f in w2d}
    base_p2d = probes.score(probes.BaselineRulerModel(), by_folio=p2d_dict)
    m_p2d = ThreeBeakRulerModel(lat_stream, seed=12320)
    res_p2d = probes.score(m_p2d, by_folio=p2d_dict)
    print(f"  [CALIBRATION GATE] PLANT_3BEAK_2DISK_STEP (100% RT):")
    print(f"    BaselineRuler on PLANT : EVEN = {base_p2d['even_all']:.3f} b/w")
    print(f"    ThreeBeak     on PLANT : EVEN = {res_p2d['even_all']:.3f} b/w (MDL {res_p2d['even_mdl']:.3f}, d = {res_p2d['even_mdl'] - base_p2d['even_all']:+.3f} b/w)")

    hdr2 = f"{'Model / Lang / Read':24s} | {'EVEN b/w':>8s} {'EVEN MDL':>8s} {'dBase':>7s} | {'67-CLN':>7s} {'CLN MDL':>7s} {'dBase67':>7s}"
    print("\n" + hdr2)
    print("-" * len(hdr2))
    for rd in ("zl", "it"):
        br = probes.score(probes.BaselineRulerModel(), reading=rd)
        print(f"{'BaselineRuler (' + rd.upper() + ')':24s} | {br['even_all']:8.3f} {br['even_mdl']:8.3f} {'+0.000':>7s} | {br['clean']['bits_all']:7.3f} {br['clean']['mdl']:7.3f} {'+0.000':>7s}")
        for lname, lstream in (("LAT", lat_stream), ("ITA", ita_stream)):
            m = ThreeBeakRulerModel(lstream, seed=12330)
            r = probes.score(m, reading=rd)
            print(
                f"{'ThreeBeak ' + lname + ' (' + rd.upper() + ')':24s} | {r['even_all']:8.3f} {r['even_mdl']:8.3f} {r['even_mdl'] - br['even_mdl']:+7.3f} | "
                f"{r['clean']['bits_all']:7.3f} {r['clean']['mdl']:7.3f} {r['clean']['mdl'] - br['clean']['mdl']:+7.3f}"
            )


if __name__ == "__main__":
    main()
