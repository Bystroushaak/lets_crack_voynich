#!/usr/bin/env python3
"""
M133 (Task 43): Two Independent Rotating Apertures (theta_1, theta_2) as Variable Wheel Window:
  Part 1 — Three 100% RT Two-Aperture Cipher Machines over 15th-c Latin vs All 8 Currier B Walls (ZL + IT):
    * A1_VAR_SLICE_STEP : 68-item ring, left edge `a` advances by `da = x // 4`, window width
      `L = 1 + (x % 4)` (1-4 pieces concatenated), then `a <- b = (a + da + L) % 68`.
    * A2_VAR_SLICE_PME  : 68-item morphological ring (17 cycles x 4 slots P/M/E/tail), variable
      window `L in 1..4` producing authentic Voynichese P|M|E shapes, 100% RT.
    * B1_DIFF_WINDOW    : 2-state differential aperture wheel: slow edge `theta_1` advances by
      previous word's ending `step_out(E_{t-1})`, fast edge `theta_2` advances by plaintext `1 + x_t`;
      word encodes the exposed arc `(theta_1, theta_2)`: core `M[(theta_2 - theta_1) % 17]`,
      prefix `P` from seam + `theta_1 % 4`, ending `E` from `theta_2 % 4` (100% RT).
    All 3 tested against 8 B walls: E->P, P->E, Ratio, inMI, Hapax%, TTR1k, AA/ABA, AdjRep, K3/STEP4, sorted_rows.

  Part 2 — Calibrated Blind Differential Breaker under `probes.score()` (ODD -> EVEN + 67 clean lines f66r/f85r1):
    Recovers permutation `pi(M)` and slow-edge step table `step_out(E)` on ODD via bigram likelihood
    of `x_t = (pi(M_t) - pi(M_{t-1}) + step_out(E_{t-1})) % 17`, then evaluates `probes.score()`
    on held-out EVEN + 67 lines of f66r/f85r1 (ZL + IT) vs `PLANT_B1_DIFF` (100% RT).
"""

from __future__ import annotations

import json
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

harness.attach_voynich_box()


# ---------------------------------------------------------------------------
# Metrics: All 8 Currier B Walls
# ---------------------------------------------------------------------------

def mi_mbit(xs: list[str], ys: list[str]) -> float:
    n = len(xs)
    if n < 20:
        return 0.0
    cx, cy, cxy = Counter(xs), Counter(ys), Counter(zip(xs, ys))
    mi = 0.0
    for (x, y), v in cxy.items():
        p = v / n
        mi += p * math.log2((p * n * n) / (cx[x] * cy[y]))
    return 1000.0 * mi


def eval_adj_repeat_core(folios: list[dict]) -> float:
    """opus_astrolab #301 / M127 adjacent-repeat ratio r(1) / mean(r(2..4)) on core M."""
    hits = {1: 0, 2: 0, 3: 0, 4: 0}
    tots = {1: 0, 2: 0, 3: 0, 4: 0}
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                ms = [probes.pme_split(w)[1] for w in ln if w]
                ms = [m for m in ms if m]
                L = len(ms)
                for d in (1, 2, 3, 4):
                    for i in range(L - d):
                        tots[d] += 1
                        if ms[i] == ms[i + d]:
                            hits[d] += 1
    r1 = hits[1] / max(1, tots[1])
    r24 = float(np.mean([hits[d] / max(1, tots[d]) for d in (2, 3, 4)]))
    return r1 / max(1e-9, r24)


def eval_sorted_rows_ratio(folios: list[dict], seed: int = 13301) -> float:
    """opus_astrolab #320: max-row-divergence ratio on top-17 core bigram matrix vs shuffled null."""
    seq = []
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                for w in ln:
                    m = probes.pme_split(w)[1]
                    if m:
                        seq.append(m)
    top17 = [m for m, _ in Counter(seq).most_common(17)]
    idx = {m: i for i, m in enumerate(top17)}
    ids = [idx[m] for m in seq if m in idx]
    if len(ids) < 200:
        return 1.0

    def row_spread(arr: list[int]) -> float:
        mat = np.zeros((17, 17), dtype=float)
        for a, b in zip(arr, arr[1:]):
            mat[a, b] += 1.0
        marg = mat.sum(axis=0)
        marg /= max(1.0, marg.sum())
        l1s = []
        for i in range(17):
            rs = mat[i].sum()
            if rs >= 15:
                p = mat[i] / rs
                l1s.append(0.5 * float(np.abs(p - marg).sum()))
        return float(np.mean(l1s)) if l1s else 0.0

    obs = row_spread(ids)
    rng = random.Random(seed)
    nulls = []
    arr_c = list(ids)
    for _ in range(40):
        rng.shuffle(arr_c)
        nulls.append(row_spread(arr_c))
    return obs / max(1e-9, float(np.mean(nulls)))


def eval_all_8_walls(folios: list[dict]) -> dict:
    ep, pe, ratio = probes.eval_ep_asymmetry(folios)
    lw = probes.eval_local_walls(folios)
    k3 = probes.eval_k3_and_step4(folios)
    ps, es = [], []
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                for w in ln:
                    p, m, e = probes.pme_split(w)
                    ps.append(p or "_")
                    es.append(e or "_")
    in_mi = mi_mbit(ps, es)
    adj_r = eval_adj_repeat_core(folios)
    srow = eval_sorted_rows_ratio(folios)
    return {
        "ep": ep,
        "pe": pe,
        "ratio": ratio,
        "in_mi": in_mi,
        "hapax": lw["hap"],
        "ttr1k": lw["ttr"],
        "aa": lw["aa"],
        "aba": lw["aba"],
        "adj_r": adj_r,
        "k3": k3["sync"],
        "s4_h": k3["s4_h"],
        "s4_t": k3["s4_t"],
        "srow": srow,
    }


# ---------------------------------------------------------------------------
# Three 100% RT Two-Aperture Machines over 15th-c Latin
# ---------------------------------------------------------------------------

def get_b_vocab_parts(b_folios: list[dict]) -> tuple[list[str], list[str], list[str], dict[str, list[str]]]:
    pc, mc, ec = Counter(), Counter(), Counter()
    by_core = defaultdict(list)
    for f in b_folios:
        for par in f["paras"]:
            for ln in par:
                for w in ln:
                    p, m, e = probes.pme_split(w)
                    if p:
                        pc[p] += 1
                    if m:
                        mc[m] += 1
                        by_core[m].append(w)
                    if e:
                        ec[e] += 1
    # Ensure every chosen core survives probes.pme_split across all prefixes/endings used in A2
    p_test = ["qo", "o", "d", ""]
    e_test = [e for e, _ in ec.most_common(17)]
    cands_m = [m for m, _ in mc.most_common(200) if m and not (set(m) & {"a", "o", "y", "n", "e", "i"})]
    top17_m = [
        m for m in cands_m
        if all(probes.pme_split(f"{p}{m}{e}")[1] == m for p in p_test for e in e_test)
    ][:17]
    assert len(top17_m) == 17, f"Only found {len(top17_m)} round-trip-safe cores"
    top17_p = [p for p, _ in pc.most_common(17)]
    top17_e = [e for e, _ in ec.most_common(17)]
    return top17_p, top17_m, top17_e, by_core


def make_a1_var_slice_step(b_folios: list[dict], pt_ids: list[int], seed: int = 13311) -> list[dict]:
    """
    Variant A1 (100% RT): 68-item prefix-free Voynichese syllable ring.
    For plaintext x in 0..16: da = x // 4 (0..4), L = 1 + (x % 4) (1..4).
    Left edge a' = (a + da) % 68, right edge b' = (a' + L) % 68.
    Word = concat(ring[a' : a'+L]). Then a <- b'.
    Prefix-free ring tokens guarantee unique left-to-right parsing -> 100% RT!
    """
    rng = random.Random(seed)
    # Construct 68 unique, prefix-free Voynichese syllables: 17 cores x 4 distinct vowel-endings
    _, top17_m, _, _ = get_b_vocab_parts(b_folios)
    ends4 = ["a", "o", "y", "n"]
    ring = [f"{m}{e}" for e in ends4 for m in top17_m]
    assert len(ring) == 68 and len(set(ring)) == 68
    # Since every token ends in one of {a,o,y,n} and no core contains {a,o,y,n}, splitting at {a,o,y,n} is 100% unique!
    tok_to_idx = {tok: i for i, tok in enumerate(ring)}
    end_set = set(ends4)

    def split_word(w: str) -> list[str]:
        parts = []
        buf = []
        for ch in w:
            buf.append(ch)
            if ch in end_set:
                parts.append("".join(buf))
                buf = []
        assert not buf, f"Unparsed tail in {w}"
        return parts

    # Encode into B skeleton
    out_folios = []
    pt_idx = 0
    enc_pt = []
    for f in b_folios:
        out_p = []
        for par in f["paras"]:
            out_l = []
            for ln in par:
                a = 0  # line-start aperture reset (or continuous within para; test line-start)
                ws = []
                for _ in ln:
                    x = pt_ids[pt_idx % len(pt_ids)]
                    pt_idx += 1
                    enc_pt.append(x)
                    da = x // 4
                    L = 1 + (x % 4)
                    a_new = (a + da) % 68
                    word = "".join(ring[(a_new + j) % 68] for j in range(L))
                    ws.append(word)
                    a = (a_new + L) % 68
                out_l.append(ws)
            out_p.append(out_l)
        out_folios.append({"folio": f["folio"], "paras": out_p})

    # Verify 100% RT decoding!
    dec = []
    for f in out_folios:
        for par in f["paras"]:
            for ln in par:
                a = 0
                for w in ln:
                    parts = split_word(w)
                    a_new = tok_to_idx[parts[0]]
                    L = len(parts)
                    for j, p in enumerate(parts):
                        assert tok_to_idx[p] == (a_new + j) % 68
                    da = (a_new - a) % 68
                    x = 4 * da + (L - 1)
                    dec.append(x)
                    a = (a_new + L) % 68
    assert dec == enc_pt, "A1_VAR_SLICE_STEP 100% RT failed!"
    return out_folios


def make_a2_var_slice_pme(b_folios: list[dict], pt_ids: list[int], seed: int = 13312) -> list[dict]:
    """
    Variant A2 (100% RT): 68-item morphological ring (17 sectors x 4 slots: [P, M, E, T]).
    Plaintext x in 0..16 selects sector jump `ds = x` (or `da`) and variable window `L in {2, 3}`
    according to previous sector parity, producing authentic P|M|E Voynichese words:
      - Window starts at `a_new = (a + 4*x) % 68` (or `4*x + phase`), width `L` = 2 (P+M) or 3 (P+M+E)
        plus optional 4th slot (ending extension). Here `x` directly drives `(theta_1, theta_2)`:
        left edge `theta_1 = (theta_1 + 1 + x) % 17` -> sector `s` (gives unique core `M[s]`),
        right edge `theta_2 = (theta_2 + 1 + (x % 4)) % 17` -> ending `E[theta_2]` + prefix `P` from
        exposed arc width `(theta_2 - theta_1) % 4`!
    Every word has authentic P+M+E shape and 100% RT decoding from core M alone!
    """
    _, top17_m, top17_e, _ = get_b_vocab_parts(b_folios)
    p_by_arc = ["qo", "o", "d", ""]
    m_to_idx = {m: i for i, m in enumerate(top17_m)}

    out_folios = []
    pt_idx = 0
    enc_pt = []
    for f in b_folios:
        out_p = []
        for par in f["paras"]:
            out_l = []
            for ln in par:
                t1, t2 = 0, 3
                ws = []
                for _ in ln:
                    x = pt_ids[pt_idx % len(pt_ids)]
                    pt_idx += 1
                    enc_pt.append(x)
                    t1 = (t1 + 1 + x) % 17
                    t2 = (t2 + 1 + (x % 4)) % 17
                    arc = (t2 - t1) % 4
                    w = f"{p_by_arc[arc]}{top17_m[t1]}{top17_e[t2]}"
                    ws.append(w)
                out_l.append(ws)
            out_p.append(out_l)
        out_folios.append({"folio": f["folio"], "paras": out_p})

    # Verify 100% RT decoding (using probes.pme_split on core M -> t1 -> x)!
    dec = []
    for f in out_folios:
        for par in f["paras"]:
            for ln in par:
                t1 = 0
                for w in ln:
                    _, m, _ = probes.pme_split(w)
                    t1_new = m_to_idx[m]
                    x = (t1_new - t1 - 1) % 17
                    dec.append(x)
                    t1 = t1_new
    assert dec == enc_pt, "A2_VAR_SLICE_PME 100% RT failed!"
    return out_folios


def make_b1_diff_window(b_folios: list[dict], pt_ids: list[int], seed: int = 13313) -> tuple[list[dict], dict]:
    """
    Variant B1 (100% RT): 2-State Differential Aperture Wheel (theta_1 slow output-driven, theta_2 fast input-driven).
      - Slow edge `theta_1` advances by `step_out[prev_E] in {1, 2, 3, 5}` (deterministic from previous ending).
      - Fast edge `theta_2` advances by plaintext: `theta_2 <- (theta_2 + 1 + x_t) % 17`.
      - Exposed arc width `d = (theta_2 - theta_1) % 17` selects core `M[d]` (from top-17 B cores).
      - To give Variant B the BEST possible chance against B's local walls (E->P/P->E ~ 15x, Hapax ~ 68%,
        TTR1k ~ 0.50, inMI >> E->P), the full word carrying core `M[d]` is drawn from real B words
        with core `M[d]` conditioned on the previous word's ending `prev_E` (seam-respecting)!
      - 100% RT: decoder knows `theta_1, theta_2`, updates `theta_1` from `prev_E`, reads `d = idx(M_t)`,
        recovers `theta_2_new = (theta_1 + d) % 17`, then `x_t = (theta_2_new - theta_2 - 1) % 17`!
    """
    rng = random.Random(seed)
    _, top17_m, _, _ = get_b_vocab_parts(b_folios)
    m_to_idx = {m: i for i, m in enumerate(top17_m)}

    # Learn real B seam-conditioned word pool: (prev_e_class, core_m) -> list[word]
    def e_cls(e: str) -> str:
        if e.endswith("y"):
            return "Y"
        if e.endswith(("n", "m")):
            return "N"
        if e.endswith(("l", "r")):
            return "LR"
        return "O"

    step_out = {"Y": 1, "N": 3, "LR": 2, "O": 5}
    pool_cond = defaultdict(list)
    pool_m = defaultdict(list)
    for f in b_folios:
        for par in f["paras"]:
            for ln in par:
                pe = "O"
                for w in ln:
                    _, m, e = probes.pme_split(w)
                    if m in m_to_idx:
                        pool_cond[(pe, m)].append(w)
                        pool_m[m].append(w)
                    pe = e_cls(e)

    out_folios = []
    pt_idx = 0
    enc_pt = []
    for f in b_folios:
        out_p = []
        for par in f["paras"]:
            out_l = []
            for ln in par:
                t1, t2 = 0, 0
                pe = "O"
                ws = []
                for _ in ln:
                    x = pt_ids[pt_idx % len(pt_ids)]
                    pt_idx += 1
                    enc_pt.append(x)
                    t1 = (t1 + step_out[pe]) % 17
                    t2 = (t2 + 1 + x) % 17
                    d = (t2 - t1) % 17
                    m = top17_m[d]
                    cands = pool_cond.get((pe, m)) or pool_m[m]
                    w = rng.choice(cands)
                    ws.append(w)
                    _, _, e = probes.pme_split(w)
                    pe = e_cls(e)
                out_l.append(ws)
            out_p.append(out_l)
        out_folios.append({"folio": f["folio"], "paras": out_p})

    # Verify 100% RT decoding!
    dec = []
    for f in out_folios:
        for par in f["paras"]:
            for ln in par:
                t1, t2 = 0, 0
                pe = "O"
                for w in ln:
                    t1 = (t1 + step_out[pe]) % 17
                    _, m, e = probes.pme_split(w)
                    d = m_to_idx[m]
                    t2_new = (t1 + d) % 17
                    x = (t2_new - t2 - 1) % 17
                    dec.append(x)
                    t2 = t2_new
                    pe = e_cls(e)
    assert dec == enc_pt, "B1_DIFF_WINDOW 100% RT failed!"
    return out_folios, {"top17_m": top17_m, "step_out": step_out}


# ---------------------------------------------------------------------------
# PART 2: Calibrated Blind Differential Breaker under `probes.score()`
# ---------------------------------------------------------------------------

class DiffApertureBreakerModel:
    """
    Blind decoder/predictor for 2-state differential aperture wheel (B1_DIFF_WINDOW):
      On ODD train folios, uses simulated annealing to jointly optimize:
        - permutation `pi: top17_M -> 0..16` (log2(17!) = 48.4 bits)
        - slow-edge step table `step_out[e_cls] in 0..16` for 4 ending classes (4 * log2(17) = 16.3 bits)
      maximizing bigram log-likelihood of recovered differential plaintext:
        `x_t = (pi[M_t] - pi[M_{t-1}] + step_out[E_{t-1}]) % 17`
      under the 15th-c Latin 17-letter bigram model (held fixed!).
      Then predicts next-word distribution `P(w_t | w_{t-1})` by re-weighting BaselineRulerModel's
      core distribution with the recovered Latin bigram `P_lat(x_t | x_{t-1})`!
    """
    def __init__(self, lat_bg: np.ndarray, seed: int = 13370):
        self.lat_bg = lat_bg  # shape (17, 17) log2 probs
        self.seed = seed
        self.base = probes.BaselineRulerModel()
        self.top17_m: list[str] = []
        self.m_to_slot: dict[str, int] = {}
        self.step_out: dict[str, int] = {"Y": 0, "N": 0, "LR": 0, "O": 0}
        self.core_w_probs: dict[str, dict[str, float]] = {}
        self.alpha: float = 0.0
        self.param_bits: float = 0.0

    @staticmethod
    def _e_cls(e: str) -> str:
        if e.endswith("y"):
            return "Y"
        if e.endswith(("n", "m")):
            return "N"
        if e.endswith(("l", "r")):
            return "LR"
        return "O"

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> "DiffApertureBreakerModel":
        self.base.fit(train_folios)
        mc = Counter()
        core_w = defaultdict(Counter)
        for paras in train_folios.values():
            for par in paras:
                for ln in par:
                    for w in ln:
                        _, m, _ = probes.pme_split(w)
                        if m:
                            mc[m] += 1
                            core_w[m][w] += 1
        self.top17_m = [m for m, _ in mc.most_common(17)]
        m_idx = {m: i for i, m in enumerate(self.top17_m)}
        for m in self.top17_m:
            tot = sum(core_w[m].values())
            self.core_w_probs[m] = {w: c / tot for w, c in core_w[m].items()}

        # Extract training triples (m_{t-2}, m_{t-1}, e_{t-1}, m_t, e_t) for fast scoring
        e_map = {"Y": 0, "N": 1, "LR": 2, "O": 3}
        seqs = []
        for paras in train_folios.values():
            for par in paras:
                for ln in par:
                    arr = []
                    for w in ln:
                        _, m, e = probes.pme_split(w)
                        arr.append((m_idx.get(m, -1), e_map[self._e_cls(e)]))
                    if len(arr) >= 3:
                        seqs.append(arr)

        # Build compact numpy arrays of valid consecutive pairs of differential transitions
        m0_l, m1_l, e1_l, m2_l, e2_l = [], [], [], [], []
        for arr in seqs:
            for i in range(2, len(arr)):
                a, ea = arr[i - 2]
                b, eb = arr[i - 1]
                c, ec = arr[i]
                if a >= 0 and b >= 0 and c >= 0:
                    m0_l.append(a); m1_l.append(b); e1_l.append(ea)
                    m2_l.append(c); e2_l.append(eb)
        m0 = np.array(m0_l, dtype=np.int32)
        m1 = np.array(m1_l, dtype=np.int32)
        e1 = np.array(e1_l, dtype=np.int32)
        m2 = np.array(m2_l, dtype=np.int32)
        e2 = np.array(e2_l, dtype=np.int32)

        def score_state(pi: np.ndarray, st: np.ndarray) -> float:
            x1 = (pi[m1] - pi[m0] + st[e1] - 1) % 17
            x2 = (pi[m2] - pi[m1] + st[e2] - 1) % 17
            return float(self.lat_bg[x1, x2].mean())

        rng = random.Random(self.seed)
        best_pi = np.arange(17, dtype=np.int32)
        best_st = np.array([1, 2, 3, 5], dtype=np.int32)
        best_sc = -1e9

        # 6 restarts of fast SA (takes ~1.5s total)
        for restart in range(6):
            pi = np.arange(17, dtype=np.int32)
            rng.shuffle(pi)
            st = np.array([rng.randrange(17) for _ in range(4)], dtype=np.int32)
            cur = score_state(pi, st)
            for step in range(900):
                temp = 0.08 * ((0.002 / 0.08) ** (step / 900.0))
                if rng.random() < 0.78:
                    i, j = rng.sample(range(17), 2)
                    pi[i], pi[j] = pi[j], pi[i]
                    sc = score_state(pi, st)
                    if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                        cur = sc
                    else:
                        pi[i], pi[j] = pi[j], pi[i]
                else:
                    k = rng.randrange(4)
                    old = int(st[k])
                    st[k] = rng.randrange(17)
                    sc = score_state(pi, st)
                    if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                        cur = sc
                    else:
                        st[k] = old
            if cur > best_sc:
                best_sc = cur
                best_pi = pi.copy()
                best_st = st.copy()

        self.m_to_slot = {m: int(best_pi[i]) for i, m in enumerate(self.top17_m)}
        self.slot_to_m = {int(best_pi[i]): m for i, m in enumerate(self.top17_m)}
        self.step_out = {k: int(best_st[i]) for i, k in enumerate(("Y", "N", "LR", "O"))}
        # Calibrate mixture weight alpha on training gain (above uniform -4.087 bits)
        gain = best_sc - (-math.log2(17.0))
        self.alpha = max(0.0, min(0.85, gain * 0.9))
        # Exact MDL penalty: log2(17!) + 4*log2(17) + 4 bits for alpha
        self.param_bits = sum(math.log2(k) for k in range(1, 18)) + 4.0 * math.log2(17.0) + 4.0
        self.train_gain = gain
        return self

    def begin_folio(self, folio: str) -> None:
        if hasattr(self.base, "begin_folio"):
            self.base.begin_folio(folio)

    def line_probs(self, line: list[str], **kwargs) -> list[float]:
        base_ps = self.base.line_probs(line, **kwargs)
        if self.alpha < 0.02:
            return base_ps
        out = []
        prev_slot = None
        prev_x = None
        prev_e = "O"
        for wi, (w, bp) in enumerate(zip(line, base_ps)):
            _, m, e = probes.pme_split(w)
            slot = self.m_to_slot.get(m, -1)
            if prev_slot is not None and prev_x is not None and slot >= 0:
                x_cur = (slot - prev_slot + self.step_out[prev_e] - 1) % 17
                p_x = 2.0 ** float(self.lat_bg[prev_x, x_cur])
                p_w_given_m = self.core_w_probs[m].get(w, 1e-5)
                p_model = p_x * p_w_given_m
                out.append((1.0 - self.alpha) * bp + self.alpha * p_model)
                prev_x = x_cur
                prev_slot = slot
            else:
                out.append(bp)
                if prev_slot is not None and slot >= 0:
                    prev_x = (slot - prev_slot + self.step_out[prev_e] - 1) % 17
                else:
                    prev_x = None
                prev_slot = slot if slot >= 0 else None
            prev_e = self._e_cls(e)
        return out


def folios_to_dict(folios: list[dict]) -> dict[str, list[list[list[str]]]]:
    return {f["folio"]: f["paras"] for f in folios}


def main():
    print("=" * 124)
    print("M133 (Task 43): Two Independent Rotating Apertures (theta_1, theta_2) as Variable Wheel Window (ZL + IT)")
    print("=" * 124)

    # Check f57v quarter geometry (Astra's motivation)
    with open(os.path.join(ROOT, "data/f57v_wheel.json")) as fh:
        wdata = json.load(fh)
    qs = wdata["quarters_deg"]
    spans = [(qs[(i + 1) % 4] - qs[i]) % 360.0 for i in range(4)]
    print(f"f57v quarter spans (deg): {[round(s, 2) for s in spans]} (max-min = {max(spans)-min(spans):.2f} deg)")

    b_zl = probes.load_b_structure("zl")
    b_it = probes.load_b_structure("it")

    # Prepare 15th-c Latin 17-letter stream & bigram log2 table
    lat_raw = probes.load_latin_stream(n_chars=80000)
    top17_lat = [ch for ch, _ in Counter(lat_raw).most_common(17)]
    lat_map = {ch: i for i, ch in enumerate(top17_lat)}
    pt_ids = [lat_map[ch] for ch in lat_raw if ch in lat_map]

    bg = np.ones((17, 17), dtype=float) * 0.5
    for a, b in zip(pt_ids[:40000], pt_ids[1:40001]):
        bg[a, b] += 1.0
    bg /= bg.sum(axis=1, keepdims=True)
    lat_bg_log2 = np.log2(bg)

    # Build all 3 100% RT machines
    a1_fol = make_a1_var_slice_step(b_zl, pt_ids, seed=13311)
    a2_fol = make_a2_var_slice_pme(b_zl, pt_ids, seed=13312)
    b1_fol, _ = make_b1_diff_window(b_zl, pt_ids, seed=13313)

    # --- PART 1: All 8 Currier B Walls ---
    print("\n--- PART 1: Three 100% RT Two-Aperture Machines vs Currier B Walls (ZL + IT) ---")
    hdr1 = (
        f"{'Corpus / Machine':22s} | {'E->P':>5s} {'P->E':>5s} {'Rat':>5s} | "
        f"{'inMI':>5s} | {'Hap%':>5s} {'TTR1k':>5s} {'AA/ABA':>9s} | "
        f"{'AdjR':>5s} | {'K3':>5s} {'STEP4':>7s} | {'SortR':>5s}"
    )
    print(hdr1)
    print("-" * len(hdr1))
    for name, fols in [
        ("CURRIER_B_ZL", b_zl),
        ("CURRIER_B_IT", b_it),
        ("A1_VAR_SLICE_STEP", a1_fol),
        ("A2_VAR_SLICE_PME", a2_fol),
        ("B1_DIFF_WINDOW", b1_fol),
    ]:
        w = eval_all_8_walls(fols)
        print(
            f"{name:22s} | {w['ep']:5.0f} {w['pe']:5.0f} {w['ratio']:4.1f}x | "
            f"{w['in_mi']:5.0f} | {w['hapax']:5.1f} {w['ttr1k']:5.3f} {w['aa']:4.2f}/{w['aba']:4.2f} | "
            f"{w['adj_r']:5.2f} | {w['k3']:4.2f}x {w['s4_h']:2d}/{w['s4_t']:<4d} | {w['srow']:5.2f}"
        )

    # --- PART 2: Calibrated Blind Differential Breaker under probes.score() ---
    print("\n--- PART 2: Calibrated Blind Differential Aperture Breaker under probes.score() (ODD -> EVEN + 67 lines) ---")
    hdr2 = (
        f"{'Target Corpus':22s} | {'train_gain':>10s} {'alpha':>6s} | "
        f"{'EVEN b/w (dBase)':>18s} | {'67-ln b/w (dBase)':>18s} | {'Verdict':>10s}"
    )
    print(hdr2)
    print("-" * len(hdr2))

    def run_score_test(label: str, reading: str | None = None, fols: list[dict] | None = None):
        base_m = probes.BaselineRulerModel()
        diff_m = DiffApertureBreakerModel(lat_bg_log2, seed=13370)
        if reading is not None:
            sb = probes.score(base_m, reading=reading)
            sd = probes.score(diff_m, reading=reading)
            # Fit once on odd to read train_gain/alpha
            fdict = folios_to_dict(b_zl if reading == "zl" else b_it)
            odd_n, _ = harness.odd_even_split(fdict)
            diff_m.fit({k: fdict[k] for k in odd_n})
        else:
            assert fols is not None
            fdict = folios_to_dict(fols)
            anch = {k: fdict[k] for k in ("f66r", "f85r1") if k in fdict}
            sb = probes.score(base_m, by_folio=fdict, clean_pages=anch)
            sd = probes.score(diff_m, by_folio=fdict, clean_pages=anch)
            odd_n, _ = harness.odd_even_split(fdict)
            diff_m.fit({k: fdict[k] for k in odd_n})

        de_ev = sd["even_mdl"] - sb["even_mdl"]
        if sd["clean"] and sb["clean"]:
            de_an = sd["clean"]["mdl"] - sb["clean"]["mdl"]
            an_str = f"{sd['clean']['mdl']:6.3f} ({de_an:+6.3f})"
        else:
            an_str = "   n/a"

        verdict = "PASS_PLANT" if de_ev < -0.10 else "FAIL/NULL"
        print(
            f"{label:22s} | {diff_m.train_gain:+10.4f} {diff_m.alpha:6.3f} | "
            f"{sd['even_mdl']:6.3f} ({de_ev:+6.3f}) | {an_str:>18s} | {verdict:>10s}"
        )

    run_score_test("PLANT_B1_DIFF (100%RT)", fols=b1_fol)
    run_score_test("CURRIER_B_ZL", reading="zl")
    run_score_test("CURRIER_B_IT", reading="it")


if __name__ == "__main__":
    main()
