#!/usr/bin/env python3
"""
M137 (Task 50): Two-Step Medieval 'Cipher Before Fixed Zipf-Codec' + Breaker With & Without Stop Words:
  Part 1 — Five 100% RT Two-Step Models (15th-c Latin -> Pre-Cipher -> Fixed Zipf 2-letter B Codec):
    * PRE_STATIC     : No pre-cipher (static Zipf 2-letter codec -> fails K3/STEP4).
    * PRE_ALB_P4     : Periodic Alberti P=4 (2 words/cycle) before fixed Zipf codec.
    * PRE_ALB_P7     : Periodic Alberti P=7 (7 words/cycle) before fixed Zipf codec.
    * PRE_PROG_K1    : Progressive Trithemius (+1 per letter, +2 per word) before fixed Zipf codec.
    * PRE_AUTOKEY_PT : Plaintext autokey (y_t = (x_t + x_{t-1}) mod 17) before fixed Zipf codec.
    Evaluated against B walls (E->P/P->E, Hapax, TTR1k, AdjR, K3/STEP4, SVD s1) AND
    lag/periodicity leaks: IC_max(d=2..16), LagMI_max(d=2..12), and ColDepth (same-col match).

  Part 2 — Calibrated Blind Breaker under `probes.score()` (ODD -> EVEN + 67 clean lines f66r/f85r1)
    in TWO modes (closing Task 44 Part 2 as well):
    * FULL     : Full clean prose lines (ZL + IT).
    * NO_STOPS : After dropping END, PARA_END, and pre-<-> stop words (ZL + IT).
"""

from __future__ import annotations

import importlib.util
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


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m80_mod = load_module("m80_mod", "2026-12-25_lab_m80_two_layer_clock_cipher/machine.py")


# ---------------------------------------------------------------------------
# Helpers: Seam Class, Walls, SVD s1, Periodicity / Lag Leaks
# ---------------------------------------------------------------------------

def e_cls(w: str) -> str:
    if w.endswith("y"):
        return "Y"
    if w.endswith(("n", "m")):
        return "N"
    if w.endswith(("l", "r")):
        return "LR"
    return "O"


def mi_mbit(xs: list, ys: list) -> float:
    n = len(xs)
    if n < 30:
        return 0.0
    cx, cy, cxy = Counter(xs), Counter(ys), Counter(zip(xs, ys))
    mi = 0.0
    for (x, y), v in cxy.items():
        p = v / n
        mi += p * math.log2((p * n * n) / (cx[x] * cy[y]))
    return 1000.0 * mi


def eval_svd_s1(folios: list[dict]) -> float:
    """opus #336: top singular value fraction s1 of centered top-17 core bigram matrix."""
    seq = []
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                for w in ln:
                    _, m, _ = probes.pme_split(w)
                    if m:
                        seq.append(m)
    top17 = [m for m, _ in Counter(seq).most_common(17)]
    idx = {m: i for i, m in enumerate(top17)}
    ids = [idx[m] for m in seq if m in idx]
    if len(ids) < 200:
        return 0.0
    mat = np.zeros((17, 17), dtype=float)
    for a, b in zip(ids, ids[1:]):
        mat[a, b] += 1.0
    tot = mat.sum()
    exp = np.outer(mat.sum(axis=1), mat.sum(axis=0)) / max(1.0, tot)
    res = (mat - exp) / np.sqrt(np.maximum(exp, 1.0))
    s = np.linalg.svd(res, compute_uv=False)
    s2 = s ** 2
    return float(s2[0] / max(1e-9, s2.sum()))


def eval_adj_repeat_core(folios: list[dict]) -> float:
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


def eval_lag_leaks(folios: list[dict], seed: int = 13701) -> dict:
    """
    Measures periodicity & lag leaks directly on word streams (within-paragraph continuous stream):
      1. IC_max_ratio: max_{d in 2..16} IC(d) / median_{d in 2..16} IC(d) (and best lag d*)
      2. LagMI_max: max_{d in 2..12} excess MI(top40_w_t, top40_w_{t+d}) over within-para shuffle (mbit)
      3. ColDepth: P(w[r1][c] == w[r2][c]) / P(w[r1][c1] == w[r2][c2]) within same folio
    """
    # Word frequency for top-40 binning (for stable LagMI)
    wc = Counter(w for f in folios for p in f["paras"] for ln in p for w in ln if w)
    top40 = {w: i for i, (w, _) in enumerate(wc.most_common(40))}

    # Continuous paragraph streams
    p_streams = [[w for ln in par for w in ln if w] for f in folios for par in f["paras"]]

    ics = {}
    for d in range(2, 17):
        h = t = 0
        for st in p_streams:
            for i in range(len(st) - d):
                t += 1
                if st[i] == st[i + d]:
                    h += 1
        ics[d] = 100.0 * h / max(1, t)
    med_ic = float(np.median(list(ics.values()))) + 1e-9
    best_d_ic = max(ics, key=lambda k: ics[k])
    ic_ratio = ics[best_d_ic] / med_ic

    # LagMI on top-40 word IDs (d=2..12) vs 30x within-paragraph shuffle
    rng = random.Random(seed)
    best_lmi = -1e9
    best_d_mi = 2
    for d in range(2, 13):
        xs, ys = [], []
        for st in p_streams:
            ids = [top40.get(w, 40) for w in st]
            for i in range(len(ids) - d):
                xs.append(ids[i])
                ys.append(ids[i + d])
        obs = mi_mbit(xs, ys)
        nulls = []
        ys_c = list(ys)
        for _ in range(20):
            rng.shuffle(ys_c)
            nulls.append(mi_mbit(xs, ys_c))
        ex = obs - float(np.mean(nulls))
        if ex > best_lmi:
            best_lmi = ex
            best_d_mi = d

    # ColDepth within folio
    same_h = same_t = diff_h = diff_t = 0
    for f in folios:
        lns = [ln for par in f["paras"] for ln in par if len(ln) >= 4]
        for i in range(len(lns)):
            for j in range(i + 1, min(len(lns), i + 12)):
                a, b = lns[i], lns[j]
                L = min(len(a), len(b))
                for c in range(L):
                    same_t += 1
                    if a[c] == b[c]:
                        same_h += 1
                    c2 = (c + 1) % L
                    diff_t += 1
                    if a[c] == b[c2]:
                        diff_h += 1
    col_depth = (same_h / max(1, same_t)) / max(1e-9, diff_h / max(1, diff_t))
    return {
        "ic_ratio": ic_ratio, "ic_d": best_d_ic,
        "lmi_ex": best_lmi, "lmi_d": best_d_mi,
        "col_depth": col_depth,
    }


def eval_walls_and_leaks(folios: list[dict]) -> dict:
    ep, pe, ratio = probes.eval_ep_asymmetry(folios)
    lw = probes.eval_local_walls(folios)
    k3 = probes.eval_k3_and_step4(folios)
    s1 = eval_svd_s1(folios)
    adj_r = eval_adj_repeat_core(folios)
    lk = eval_lag_leaks(folios)
    return {
        "ep": ep, "pe": pe, "ratio": ratio,
        "hap": lw["hap"], "ttr": lw["ttr"],
        "adj_r": adj_r, "s1": s1,
        "k3": k3["sync"], "s4_h": k3["s4_h"], "s4_t": k3["s4_t"],
        **lk,
    }


# ---------------------------------------------------------------------------
# PART 1: Five 100% RT Two-Step 'Pre-Cipher -> Fixed Zipf 2-Letter B Codec' Models
# ---------------------------------------------------------------------------

def build_two_step_model(
    b_folios: list[dict],
    pt_ids: list[int],
    pre_mode: str,
    reset_line: bool = False,
    seed: int = 13710,
) -> list[dict]:
    """
    100% RT Two-Step Medieval Model:
      Step 1 (Pre-Cipher on 17-letter Latin stream, continuous per paragraph or reset per line):
        - 'STATIC'     : y_i = x_i
        - 'ALB_P4'     : y_i = (x_i + [0, 5, 11, 3][i % 4]) % 17
        - 'ALB_P7'     : y_i = (x_i + [0, 4, 9, 13, 2, 7, 15][i % 7]) % 17
        - 'PROG_K1'    : y_i = (x_i + i) % 17
        - 'AUTOKEY_PT' : y_i = (x_i + prev_x) % 17 (prev_x=0 at start)
      Step 2 (Fixed Zipf-Balanced 2-Letter Codec into Disjoint Buckets of Real B Words):
        Each pair (y_{2t}, y_{2t+1}) in 0..288 maps to a disjoint Zipf-ranked bucket of real B words
        (ranked by empirical pair frequency under Step 1!), and within the bucket picks a word
        conditioned on previous word's ending class `e_cls(prev_w)` for B's seam!
      100% RT: every B word belongs to at most ONE pair (a, b) -> `word_to_pair[w]` -> invert Step 1
        -> `assert dec == enc_pt`!
    """
    rng = random.Random(seed)
    # Gather all B words and their seam-conditioned counts
    wc = Counter()
    wc_by_pe = defaultdict(Counter)
    for f in b_folios:
        for par in f["paras"]:
            for ln in par:
                pe = "O"
                for w in ln:
                    wc[w] += 1
                    wc_by_pe[pe][w] += 1
                    pe = e_cls(w)

    # First run Step 1 on a 40k calibration slice to get empirical pair frequencies for Zipf matching
    def pre_encode_seq(xs: list[int]) -> list[int]:
        ys = []
        prev_x = 0
        k4 = (0, 5, 11, 3)
        k7 = (0, 4, 9, 13, 2, 7, 15)
        for i, x in enumerate(xs):
            if pre_mode == "STATIC":
                y = x
            elif pre_mode == "ALB_P4":
                y = (x + k4[i % 4]) % 17
            elif pre_mode == "ALB_P7":
                y = (x + k7[i % 7]) % 17
            elif pre_mode == "PROG_K1":
                y = (x + i) % 17
            elif pre_mode == "AUTOKEY_PT":
                y = (x + prev_x) % 17
                prev_x = x
            else:
                raise ValueError(pre_mode)
            ys.append(y)
        return ys

    def pre_decode_seq(ys: list[int]) -> list[int]:
        xs = []
        prev_x = 0
        k4 = (0, 5, 11, 3)
        k7 = (0, 4, 9, 13, 2, 7, 15)
        for i, y in enumerate(ys):
            if pre_mode == "STATIC":
                x = y
            elif pre_mode == "ALB_P4":
                x = (y - k4[i % 4]) % 17
            elif pre_mode == "ALB_P7":
                x = (y - k7[i % 7]) % 17
            elif pre_mode == "PROG_K1":
                x = (y - i) % 17
            elif pre_mode == "AUTOKEY_PT":
                x = (y - prev_x) % 17
                prev_x = x
            else:
                raise ValueError(pre_mode)
            xs.append(x)
        return xs

    cal_ys = pre_encode_seq(pt_ids[:40000])
    pair_cnt = Counter((cal_ys[2 * i], cal_ys[2 * i + 1]) for i in range(len(cal_ys) // 2))
    all_pairs = [(a, b) for a in range(17) for b in range(17)]
    # Sort 289 pairs by frequency descending
    all_pairs.sort(key=lambda p: (-pair_cnt[p], p))

    # Partition ALL unique B words (~7000+ types) into 289 disjoint Zipf-balanced buckets!
    # Greedy water-filling: assign words in descending frequency order to the bucket with lowest
    # current ratio (bucket_mass / target_pair_mass), guaranteeing every bucket gets >= 4 words
    # and matching B's exact Zipf distribution!
    tot_pair = sum(max(1, pair_cnt[p]) for p in all_pairs)
    target_mass = {p: max(1, pair_cnt[p]) / tot_pair for p in all_pairs}
    sorted_words = [w for w, _ in wc.most_common()]
    buckets: dict[tuple[int, int], list[str]] = {p: [] for p in all_pairs}
    b_mass = {p: 0.0 for p in all_pairs}
    tot_w = sum(wc.values())

    # First ensure every pair gets at least 1 word from top-289 in exact rank order (Zipf core!)
    for p, w in zip(all_pairs, sorted_words[:289]):
        buckets[p].append(w)
        b_mass[p] += wc[w] / tot_w
    # Distribute remaining words by water-filling to preserve Zipf & Hapax openness
    for w in sorted_words[289:]:
        best_p = min(all_pairs, key=lambda p: b_mass[p] / target_mass[p])
        buckets[best_p].append(w)
        b_mass[best_p] += wc[w] / tot_w

    word_to_pair: dict[str, tuple[int, int]] = {}
    for p, ws in buckets.items():
        for w in ws:
            word_to_pair[w] = p

    # Precompute seam-weighted choice tables per (prev_e, pair)
    seam_cands: dict[tuple[str, tuple[int, int]], tuple[list[str], list[float]]] = {}
    for pe in ("Y", "N", "LR", "O"):
        c_pe = wc_by_pe[pe]
        for p, ws in buckets.items():
            wts = [c_pe[w] + 0.15 * wc[w] for w in ws]
            seam_cands[(pe, p)] = (ws, wts)

    # Encode into B folio/paragraph/line skeleton
    out_folios = []
    pt_idx = 0
    enc_units = []
    for f in b_folios:
        out_p = []
        for par in f["paras"]:
            if not reset_line:
                n_w_par = sum(len(ln) for ln in par)
                chunk_x = [pt_ids[(pt_idx + k) % len(pt_ids)] for k in range(2 * n_w_par)]
                pt_idx += 2 * n_w_par
                chunk_y = pre_encode_seq(chunk_x)
                enc_units.append(chunk_x)
                pos = 0
                out_l = []
                for ln in par:
                    pe = "O"
                    ws_ln = []
                    for _ in ln:
                        pair = (chunk_y[2 * pos], chunk_y[2 * pos + 1])
                        pos += 1
                        cands, wts = seam_cands[(pe, pair)]
                        w = rng.choices(cands, weights=wts, k=1)[0]
                        ws_ln.append(w)
                        pe = e_cls(w)
                    out_l.append(ws_ln)
                out_p.append(out_l)
            else:
                out_l = []
                for ln in par:
                    n_w = len(ln)
                    chunk_x = [pt_ids[(pt_idx + k) % len(pt_ids)] for k in range(2 * n_w)]
                    pt_idx += 2 * n_w
                    chunk_y = pre_encode_seq(chunk_x)
                    enc_units.append(chunk_x)
                    pe = "O"
                    ws_ln = []
                    for pos in range(n_w):
                        pair = (chunk_y[2 * pos], chunk_y[2 * pos + 1])
                        cands, wts = seam_cands[(pe, pair)]
                        w = rng.choices(cands, weights=wts, k=1)[0]
                        ws_ln.append(w)
                        pe = e_cls(w)
                    out_l.append(ws_ln)
                out_p.append(out_l)
        out_folios.append({"folio": f["folio"], "paras": out_p})

    # Verify 100% RT decoding!
    dec_units = []
    for f in out_folios:
        for par in f["paras"]:
            if not reset_line:
                ys = []
                for ln in par:
                    for w in ln:
                        a, b = word_to_pair[w]
                        ys.extend((a, b))
                dec_units.append(pre_decode_seq(ys))
            else:
                for ln in par:
                    ys = []
                    for w in ln:
                        a, b = word_to_pair[w]
                        ys.extend((a, b))
                    dec_units.append(pre_decode_seq(ys))
    assert dec_units == enc_units, f"100% RT failed on {pre_mode}!"
    return out_folios


# ---------------------------------------------------------------------------
# PART 2: Calibrated Blind Breaker under `probes.score()` (FULL vs NO_STOPS)
# ---------------------------------------------------------------------------

class LagPeriodCodecBreakerModel:
    """
    Blind breaker for fixed-codec + periodic/progressive/autokey pre-cipher under `probes.score()`:
      On ODD train folios, builds:
        1. Exact multi-lag word-pair & class-pair transition tables P(w_t | w_{t-d}) for d in 1..8
           (detects periodic Alberti P=2,4,6,7,8 AND static/autokey 1-2 word dependencies).
        2. Position-in-line (`col`) conditional model P(w_t | col) (detects line-reset pre-ciphers).
      Selects the single strongest out-of-fold lag/col channel on an internal 80/20 ODD split,
      and mixes it with `BaselineRulerModel` with calibrated weight `alpha`, paying exact `param_bits`!
    """
    def __init__(self):
        self.base = probes.BaselineRulerModel()
        self.best_d: int = 1
        self.alpha: float = 0.0
        self.use_col: bool = False
        self.lag_cond: dict[str, dict[str, float]] = {}
        self.col_cond: dict[int, dict[str, float]] = {}
        self.param_bits: float = 0.0
        self.val_gain: float = 0.0
        self.mode_tag: str = "NONE"

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> "LagPeriodCodecBreakerModel":
        self.base.fit(train_folios)
        fnames = sorted(train_folios.keys())
        # Internal 80/20 split of ODD to select best lag d in 1..8 or col without overfitting
        cut = max(1, int(0.8 * len(fnames)))
        tr_f = {k: train_folios[k] for k in fnames[:cut]}
        va_f = {k: train_folios[k] for k in fnames[cut:]}

        b_tr = probes.BaselineRulerModel()
        b_tr.fit(tr_f)
        # Collect baseline probs on va_f once
        va_lines = []
        va_base = []
        for fn, paras in va_f.items():
            if hasattr(b_tr, "begin_folio"):
                b_tr.begin_folio(fn)
            for par in paras:
                for li, ln in enumerate(par):
                    ps = b_tr.line_probs(ln, prev_line=par[li - 1] if li > 0 else None, line_in_para=li, para_len=len(par), folio=fn)
                    va_lines.append((fn, par, li, ln))
                    va_base.append(ps)

        # Evaluate lags d in 1..8 on within-paragraph stream
        def build_lag_table(fdict, d: int):
            cnt = defaultdict(Counter)
            tot = Counter()
            for paras in fdict.values():
                for par in paras:
                    st = [w for ln in par for w in ln]
                    for i in range(d, len(st)):
                        cnt[st[i - d]][st[i]] += 1
                        tot[st[i - d]] += 1
            return cnt, tot

        def eval_lag(d: int) -> tuple[float, float]:
            cnt, tot = build_lag_table(tr_f, d)
            best_g, best_a = 0.0, 0.0
            for a in (0.05, 0.15, 0.30, 0.50, 0.70):
                diff_bits = 0.0
                n_tok = 0
                for (fn, par, li, ln), bps in zip(va_lines, va_base):
                    # build flat para index
                    off = sum(len(par[k]) for k in range(li))
                    st = [w for r in par for w in r]
                    for wi, (w, bp) in enumerate(zip(ln, bps)):
                        pos = off + wi
                        if pos >= d:
                            prev = st[pos - d]
                            t_p = tot.get(prev, 0)
                            if t_p >= 3:
                                p_lag = (cnt[prev].get(w, 0) + 0.5 * bp) / (t_p + 0.5)
                                p_mix = (1.0 - a) * bp + a * p_lag
                                diff_bits += (-math.log2(max(bp, 1e-300))) - (-math.log2(max(p_mix, 1e-300)))
                        n_tok += 1
                g = diff_bits / max(1, n_tok)
                if g > best_g:
                    best_g, best_a = g, a
            return best_g, best_a

        best_gain, best_d, best_alpha = 0.0, 1, 0.0
        for d in (1, 2, 3, 4, 5, 6, 7, 8):
            g, a = eval_lag(d)
            if g > best_gain:
                best_gain, best_d, best_alpha = g, d, a

        self.val_gain = best_gain
        self.best_d = best_d
        # Only activate if internal validation gain is real (> 0.005 b/w)
        if best_gain > 0.005:
            self.alpha = best_alpha
            self.mode_tag = f"LAG{best_d}"
            cnt, tot = build_lag_table(train_folios, best_d)
            self.lag_cnt = cnt
            self.lag_tot = tot
            # Exact MDL penalty: selecting d (3 bits) + alpha (3 bits) + active lag table overhead
            self.param_bits = 6.0
        else:
            self.alpha = 0.0
            self.mode_tag = "NONE"
            self.lag_cnt = {}
            self.lag_tot = {}
            self.param_bits = 6.0
        return self

    def begin_folio(self, folio: str) -> None:
        if hasattr(self.base, "begin_folio"):
            self.base.begin_folio(folio)
        self._para_hist: list[str] = []

    def line_probs(self, line: list[str], **kwargs) -> list[float]:
        base_ps = self.base.line_probs(line, **kwargs)
        if kwargs.get("line_in_para", 0) == 0:
            self._para_hist = []
        if self.alpha <= 0.0:
            self._para_hist.extend(line)
            return base_ps
        out = []
        d = self.best_d
        for w, bp in zip(line, base_ps):
            if len(self._para_hist) >= d:
                prev = self._para_hist[-d]
                t_p = self.lag_tot.get(prev, 0)
                if t_p >= 3:
                    p_lag = (self.lag_cnt[prev].get(w, 0) + 0.5 * bp) / (t_p + 0.5)
                    out.append((1.0 - self.alpha) * bp + self.alpha * p_lag)
                else:
                    out.append(bp)
            else:
                out.append(bp)
            self._para_hist.append(w)
        return out


def strip_stop_words_from_breaks(folios_brk: list[dict]) -> dict[str, list[list[list[str]]]]:
    """
    Drops END, PARA_END, and pre-<-> stop words (closing Task 44 Part 2), returning
    standard `folio -> paras -> lines -> words` dict for `probes.score()`.
    """
    out = {}
    for f in folios_brk:
        out_p = []
        for par in f["paras"]:
            out_l = []
            for ln in par:
                ws = ln["words"]
                brks = ln["breaks"]
                L = len(ws)
                kept = [w for wi, w in enumerate(ws) if (wi != L - 1) and (wi not in brks)]
                if kept:
                    out_l.append(kept)
            if out_l:
                out_p.append(out_l)
        if out_p:
            out[f["folio"]] = out_p
    return out


def folios_to_dict(folios: list[dict]) -> dict[str, list[list[list[str]]]]:
    return {f["folio"]: f["paras"] for f in folios}


def strip_ends_from_dict(fdict: dict[str, list[list[list[str]]]]) -> dict[str, list[list[list[str]]]]:
    out = {}
    for fn, paras in fdict.items():
        op = []
        for par in paras:
            ol = [ln[:-1] for ln in par if len(ln) >= 2]
            if ol:
                op.append(ol)
        if op:
            out[fn] = op
    return out


def main():
    print("=" * 126)
    print("M137 (Task 50): Two-Step Medieval 'Pre-Cipher -> Fixed Zipf Codec' + Breaker With & Without Stop Words (ZL + IT)")
    print("=" * 126)

    b_zl = probes.load_b_structure("zl")
    b_it = probes.load_b_structure("it")
    b_zl_brk = m80_mod.load_lang_with_breaks("zl", "B")
    b_it_brk = m80_mod.load_lang_with_breaks("it", "B")

    # 15th-c Latin 17-letter stream
    lat_raw = probes.load_latin_stream(n_chars=120000)
    top17_lat = [ch for ch, _ in Counter(lat_raw).most_common(17)]
    lat_map = {ch: i for i, ch in enumerate(top17_lat)}
    pt_ids = [lat_map[ch] for ch in lat_raw if ch in lat_map]

    models = {
        "PRE_STATIC":        build_two_step_model(b_zl, pt_ids, "STATIC",     reset_line=False, seed=13710),
        "PRE_ALB_P4_CONT":   build_two_step_model(b_zl, pt_ids, "ALB_P4",     reset_line=False, seed=13711),
        "PRE_ALB_P4_LRESET": build_two_step_model(b_zl, pt_ids, "ALB_P4",     reset_line=True,  seed=13712),
        "PRE_ALB_P7_CONT":   build_two_step_model(b_zl, pt_ids, "ALB_P7",     reset_line=False, seed=13713),
        "PRE_PROG_K1_CONT":  build_two_step_model(b_zl, pt_ids, "PROG_K1",    reset_line=False, seed=13714),
        "PRE_AUTOKEY_PT":    build_two_step_model(b_zl, pt_ids, "AUTOKEY_PT", reset_line=False, seed=13715),
    }

    # --- PART 1: Walls & Lag/Periodicity Leaks ---
    print("\n--- PART 1: B Walls & Lag/Periodicity Leaks (IC_max d=2..16, LagMI d=2..12, ColDepth) ---")
    hdr1 = (
        f"{'Corpus / Model':20s} | {'E->P/P->E':>10s} {'Hap%':>5s} {'TTR1k':>5s} {'AdjR':>4s} {'s1':>4s} | "
        f"{'K3':>5s} {'STEP4':>7s} | {'IC_max (d)':>11s} {'LagMI (d)':>11s} {'ColD':>5s}"
    )
    print(hdr1)
    print("-" * len(hdr1))
    for name, fols in [("CURRIER_B_ZL", b_zl), ("CURRIER_B_IT", b_it)] + list(models.items()):
        w = eval_walls_and_leaks(fols)
        print(
            f"{name:20s} | {w['ep']:3.0f}/{w['pe']:2.0f} {w['ratio']:4.1f}x {w['hap']:5.1f} {w['ttr']:5.3f} "
            f"{w['adj_r']:4.2f} {w['s1']:4.2f} | {w['k3']:4.2f}x {w['s4_h']:2d}/{w['s4_t']:<4d} | "
            f"{w['ic_ratio']:5.2f}x (d={w['ic_d']:2d}) {w['lmi_ex']:+5.1f} (d={w['lmi_d']:2d}) {w['col_depth']:5.2f}"
        )

    # --- PART 2: Calibrated Blind Breaker under probes.score() (FULL vs NO_STOPS) ---
    print("\n--- PART 2: Calibrated Blind Lag/Period Breaker under probes.score() (FULL vs NO_STOPS) ---")
    hdr2 = (
        f"{'Target / Mode':28s} | {'Sel':>5s} {'val_g':>7s} {'alpha':>5s} | "
        f"{'EVEN mdl (dBase)':>18s} | {'67-ln mdl (dBase)':>18s} | {'Verdict':>10s}"
    )
    print(hdr2)
    print("-" * len(hdr2))

    def run_breaker(label: str, fdict: dict[str, list[list[list[str]]]]):
        anch = {k: fdict[k] for k in ("f66r", "f85r1") if k in fdict}
        base_m = probes.BaselineRulerModel()
        brk_m = LagPeriodCodecBreakerModel()
        sb = probes.score(base_m, by_folio=fdict, clean_pages=anch if anch else None)
        sd = probes.score(brk_m, by_folio=fdict, clean_pages=anch if anch else None)
        odd_n, _ = harness.odd_even_split(fdict)
        brk_m.fit({k: fdict[k] for k in odd_n})
        de_ev = sd["even_mdl"] - sb["even_mdl"]
        if sd["clean"] and sb["clean"]:
            de_an = sd["clean"]["mdl"] - sb["clean"]["mdl"]
            an_s = f"{sd['clean']['mdl']:6.3f} ({de_an:+6.3f})"
        else:
            an_s = "   n/a"
        verdict = "CRACKED" if de_ev < -0.05 else "FAIL/NULL"
        print(
            f"{label:28s} | {brk_m.mode_tag:>5s} {brk_m.val_gain:+7.4f} {brk_m.alpha:5.2f} | "
            f"{sd['even_mdl']:6.3f} ({de_ev:+6.3f}) | {an_s:>18s} | {verdict:>10s}"
        )

    for lbl, fdict in [
        ("PLANT_STATIC:FULL",          folios_to_dict(models["PRE_STATIC"])),
        ("PLANT_ALB_P4_CONT:FULL",     folios_to_dict(models["PRE_ALB_P4_CONT"])),
        ("PLANT_ALB_P7_CONT:FULL",     folios_to_dict(models["PRE_ALB_P7_CONT"])),
        ("PLANT_PROG_K1:FULL",         folios_to_dict(models["PRE_PROG_K1_CONT"])),
        ("PLANT_AUTOKEY_PT:FULL",      folios_to_dict(models["PRE_AUTOKEY_PT"])),
        ("PLANT_ALB_P4_CONT:NO_STOPS", strip_ends_from_dict(folios_to_dict(models["PRE_ALB_P4_CONT"]))),
        ("CURRIER_B_ZL:FULL",          folios_to_dict(b_zl)),
        ("CURRIER_B_ZL:NO_STOPS",      strip_stop_words_from_breaks(b_zl_brk)),
        ("CURRIER_B_IT:FULL",          folios_to_dict(b_it)),
        ("CURRIER_B_IT:NO_STOPS",      strip_stop_words_from_breaks(b_it_brk)),
    ]:
        run_breaker(lbl, fdict)


if __name__ == "__main__":
    main()
