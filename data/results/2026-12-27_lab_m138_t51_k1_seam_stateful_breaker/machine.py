#!/usr/bin/env python3
"""
M138 (Task 51): Blind Whole-Word Stateful Breaker for Surviving 1-Letter Class `K1_SEAM_1L_STATE`:
  Part 1 — Four 100% RT `PLANT_K1_STATE` Calibration Machines over Currier B Skeleton (15th-c Latin):
    Partitions the entire Currier B vocabulary into 17 seam-balanced disjoint word groups `g(w) in 0..16`.
    At each word `t`, encodes plaintext letter `x_t in 0..16` into group `c_t = (x_t + st_t) % 17`,
    drawing `w_t` from group `c_t` conditioned on `prev_E`. Four human-executable state rules:
      (a) STEP_PLUS1     : st_t = (st_{t-1} + 1) % 17 (Trithemius)
      (b) STEP_END4      : st_t = (st_{t-1} + delta_end4(w_{t-1})) % 17
      (c) STEP_LEN_E     : st_t = (st_{t-1} + len(w_{t-1}) + count_e(w_{t-1})) % 17
      (d) STEP_AUTOKEY   : st_t = (st_{t-1} + x_{t-1}) % 17 (plaintext autokey)
    All 4 verified 100% RT (`assert dec == enc_pt`).

  Part 2 — Calibrated Blind Whole-Word Clustering Breaker (`K1StateWordBreakerModel`) under `probes.score()`:
    Given a deterministic state rule `st_t`, optimizes latent assignment `g: top-K words -> 0..16`
    on ODD folios via vectorized annealed coordinate ascent maximizing language bigram log-likelihood
    `sum log P_lang((g[w_t] - st_t) % 17 | (g[w_{t-1}] - st_{t-1}) % 17)`.
    Pays exact MDL `param_bits = K * log2(17) + 8` under `probes.score()` (EVEN + 67 clean lines f66r/f85r1).
    Evaluated on all 4 calibrated plants (checking group recovery accuracy & MDL drop) AND on
    Currier B (`ZL` + `IT` + 67 lines) across 3 languages (`LAT`, `ITA`, `GER`) x 3 rules!
"""

from __future__ import annotations

import glob
import math
import os
import random
import re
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
# Language Bigram Loaders (LAT, ITA, GER -> 17-letter log2 bigram tables)
# ---------------------------------------------------------------------------

def load_lang_stream_17(lang: str, n_chars: int = 120000) -> tuple[list[int], np.ndarray]:
    """Returns (ids_0_16, bigram_log2_17x17) for LAT, ITA, or GER."""
    if lang == "LAT":
        raw = probes.load_latin_stream(n_chars=n_chars)
        top17 = [ch for ch, _ in Counter(raw).most_common(17)]
        mp = {ch: i for i, ch in enumerate(top17)}
        ids = [mp[ch] for ch in raw if ch in mp]
    else:
        pdir = str(harness.VOYNICH_ROOT / "data" / "period")
        pat = "italian_" if lang == "ITA" else "enhg_"
        files = sorted(f for f in glob.glob(os.path.join(pdir, "*.txt")) if os.path.basename(f).lower().startswith(pat))
        assert files, f"No {lang} corpus found in {pdir}"
        txt = ""
        for fp in files:
            with open(fp, encoding="utf-8", errors="ignore") as fh:
                txt += " " + fh.read().lower()
            if len(txt) > n_chars * 2:
                break
        chars = [ch for ch in re.sub(r"[^a-z]", "", txt)][:n_chars]
        top17 = [ch for ch, _ in Counter(chars).most_common(17)]
        mp = {ch: i for i, ch in enumerate(top17)}
        ids = [mp[ch] for ch in chars if ch in mp]

    bg = np.ones((17, 17), dtype=float) * 0.5
    for a, b in zip(ids[:60000], ids[1:60001]):
        bg[a, b] += 1.0
    bg /= bg.sum(axis=1, keepdims=True)
    return ids, np.log2(bg)


# ---------------------------------------------------------------------------
# Deterministic State Transition Rules (a)-(c) + Seam Helper
# ---------------------------------------------------------------------------

def e_cls(w: str) -> str:
    if w.endswith("y"):
        return "Y"
    if w.endswith(("n", "m")):
        return "N"
    if w.endswith(("l", "r")):
        return "LR"
    return "O"


END4_STEP = {"Y": 1, "N": 3, "LR": 5, "O": 7}


def step_delta(rule: str, prev_w: str) -> int:
    if rule == "STEP_PLUS1":
        return 1
    if rule == "STEP_END4":
        return END4_STEP[e_cls(prev_w)]
    if rule == "STEP_LEN_E":
        return (len(prev_w) + prev_w.count("e")) % 17
    raise ValueError(rule)


def line_states(line: list[str], rule: str) -> list[int]:
    """Deterministically computes observable state st_t in 0..16 along a line (st_0 = 0)."""
    st = 0
    out = []
    for wi, w in enumerate(line):
        if wi > 0:
            st = (st + step_delta(rule, line[wi - 1])) % 17
        out.append(st)
    return out


# ---------------------------------------------------------------------------
# PART 1: 4x 100% RT `PLANT_K1_STATE` Builders
# ---------------------------------------------------------------------------

def build_plant_k1_state(
    b_folios: list[dict],
    pt_ids: list[int],
    rule: str,
    seed: int = 13810,
) -> tuple[list[dict], dict[str, int]]:
    """
    100% RT `K1_SEAM_1L_STATE` plant:
      - Partitions ALL Currier B word types into 17 seam-balanced disjoint groups `g(w) in 0..16`
        using greedy water-filling on total word frequency (preserving exact Zipf + Hapax + seam!).
      - Encodes 1 plaintext letter `x_t in 0..16` per word: `c_t = (x_t + st_t) % 17`, drawing
        `w_t` from group `c_t` conditioned on `e_cls(prev_w)`.
      - Verifies 100% RT decoding `assert dec == enc_pt`.
    """
    rng = random.Random(seed)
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

    # Balanced 17-way partition of all word types (each group gets ~1/17 of total token mass)
    groups: list[list[str]] = [[] for _ in range(17)]
    g_mass = [0] * 17
    word_to_g: dict[str, int] = {}
    for w, cnt in wc.most_common():
        gi = min(range(17), key=lambda k: g_mass[k])
        groups[gi].append(w)
        g_mass[gi] += cnt
        word_to_g[w] = gi

    seam_cands: dict[tuple[str, int], tuple[list[str], list[float]]] = {}
    for pe in ("Y", "N", "LR", "O"):
        c_pe = wc_by_pe[pe]
        for gi in range(17):
            ws = groups[gi]
            wts = [c_pe[w] + 0.15 * wc[w] for w in ws]
            seam_cands[(pe, gi)] = (ws, wts)

    out_folios = []
    pt_idx = 0
    enc_pt = []
    for f in b_folios:
        out_p = []
        for par in f["paras"]:
            out_l = []
            for ln in par:
                st = 0
                pe = "O"
                ws_ln = []
                for wi in range(len(ln)):
                    x = pt_ids[pt_idx % len(pt_ids)]
                    pt_idx += 1
                    enc_pt.append(x)
                    c = (x + st) % 17
                    cands, wts = seam_cands[(pe, c)]
                    w = rng.choices(cands, weights=wts, k=1)[0]
                    ws_ln.append(w)
                    if rule == "STEP_AUTOKEY":
                        st = (st + x) % 17
                    else:
                        st = (st + step_delta(rule, w)) % 17
                    pe = e_cls(w)
                out_l.append(ws_ln)
            out_p.append(out_l)
        out_folios.append({"folio": f["folio"], "paras": out_p})

    # Verify 100% RT decoding!
    dec = []
    for f in out_folios:
        for par in f["paras"]:
            for ln in par:
                st = 0
                for w in ln:
                    c = word_to_g[w]
                    x = (c - st) % 17
                    dec.append(x)
                    if rule == "STEP_AUTOKEY":
                        st = (st + x) % 17
                    else:
                        st = (st + step_delta(rule, w)) % 17
    assert dec == enc_pt, f"100% RT failed on {rule}!"
    return out_folios, word_to_g


# ---------------------------------------------------------------------------
# PART 2: Blind Whole-Word Clustering Breaker under `probes.score()`
# ---------------------------------------------------------------------------

class K1StateWordBreakerModel:
    """
    Blind whole-word clustering breaker for `K1_SEAM_1L_STATE` under `probes.score()`:
      1. Selects top-K frequent words on ODD train folios (default K=120, ~50% token coverage).
      2. Extracts all consecutive pairs `(w_{t-1}, st_{t-1}) -> (w_t, st_t)` among top-K words
         under deterministic state rule `rule`.
      3. Runs vectorized annealed coordinate ascent (5 restarts x 30 sweeps) to find `g: 0..K-1 -> 0..16`
         maximizing `sum log2 P_lang((g[v] - sv) % 17 | (g[u] - su) % 17)`.
      4. Calibrates mixture weight `alpha` on an internal 80/20 ODD split so noise gives `alpha = 0`!
      5. Charges exact MDL `param_bits = K * log2(17) + 8` under `probes.score()`.
    """
    def __init__(self, rule: str, bg_log2: np.ndarray, top_k: int = 120, seed: int = 13850):
        self.rule = rule
        self.bg_log2 = bg_log2
        self.bg_prob = 2.0 ** bg_log2
        self.top_k = top_k
        self.seed = seed
        self.base = probes.BaselineRulerModel()
        self.word_to_id: dict[str, int] = {}
        self.g_map: dict[str, int] = {}
        self.p_w_given_g: dict[int, dict[str, float]] = {}
        self.topk_mass: float = 0.0
        self.alpha: float = 0.0
        self.val_gain: float = 0.0
        self.train_ll: float = -4.087
        self.param_bits: float = top_k * math.log2(17.0) + 8.0

    def _optimize_g(
        self,
        fdict: dict[str, list[list[list[str]]]],
        word_to_id: dict[str, int],
    ) -> tuple[np.ndarray, float]:
        K = len(word_to_id)
        # Aggregate directed edges: out_e[u] = Counter((v, su, sv)), in_e[v] = Counter((u, su, sv))
        out_c: list[Counter] = [Counter() for _ in range(K)]
        in_c: list[Counter] = [Counter() for _ in range(K)]
        tot_edges = 0
        for paras in fdict.values():
            for par in paras:
                for ln in par:
                    if len(ln) < 2:
                        continue
                    sts = line_states(ln, self.rule)
                    for i in range(len(ln) - 1):
                        u = word_to_id.get(ln[i], -1)
                        v = word_to_id.get(ln[i + 1], -1)
                        if u >= 0 and v >= 0:
                            su, sv = sts[i], sts[i + 1]
                            out_c[u][(v, su, sv)] += 1
                            in_c[v][(u, su, sv)] += 1
                            tot_edges += 1

        # Convert to compact numpy arrays for fast vectorized coordinate ascent
        out_arr = []
        in_arr = []
        for u in range(K):
            if out_c[u]:
                items = list(out_c[u].items())
                out_arr.append((
                    np.array([k[0] for k, _ in items], dtype=np.int32),
                    np.array([k[1] for k, _ in items], dtype=np.int32),
                    np.array([k[2] for k, _ in items], dtype=np.int32),
                    np.array([w for _, w in items], dtype=np.float64),
                ))
            else:
                out_arr.append(None)
            if in_c[u]:
                items = list(in_c[u].items())
                in_arr.append((
                    np.array([k[0] for k, _ in items], dtype=np.int32),
                    np.array([k[1] for k, _ in items], dtype=np.int32),
                    np.array([k[2] for k, _ in items], dtype=np.int32),
                    np.array([w for _, w in items], dtype=np.float64),
                ))
            else:
                in_arr.append(None)

        bg = self.bg_log2
        c17 = np.arange(17, dtype=np.int32)[:, None]  # (17, 1)
        rng = random.Random(self.seed)

        def total_ll(g: np.ndarray) -> float:
            s = 0.0
            for u in range(K):
                oa = out_arr[u]
                if oa is not None:
                    vs, sus, svs, ws = oa
                    xu = (int(g[u]) - sus) % 17
                    xv = (g[vs] - svs) % 17
                    s += float((bg[xu, xv] * ws).sum())
            return s / max(1, tot_edges)

        best_g = np.zeros(K, dtype=np.int32)
        best_ll = -1e9
        order = list(range(K))

        for restart in range(3):
            g = np.array([rng.randrange(17) for _ in range(K)], dtype=np.int32)
            for sweep in range(22):
                rng.shuffle(order)
                temp = 0.6 * ((0.02 / 0.6) ** (sweep / 15.0)) if sweep < 15 else 0.0
                for u in order:
                    scores = np.zeros(17, dtype=np.float64)
                    oa = out_arr[u]
                    if oa is not None:
                        vs, sus, svs, ws = oa
                        xu = (c17 - sus[None, :]) % 17        # (17, E)
                        xv = (g[vs] - svs) % 17               # (E,)
                        scores += (bg[xu, xv[None, :]] * ws[None, :]).sum(axis=1)
                    ia = in_arr[u]
                    if ia is not None:
                        ps, sps, sus, ws = ia
                        xp = (g[ps] - sps) % 17               # (E,)
                        xu = (c17 - sus[None, :]) % 17        # (17, E)
                        scores += (bg[xp[None, :], xu] * ws[None, :]).sum(axis=1)
                    if temp > 0.0:
                        logits = (scores - scores.max()) / max(temp, 1e-6)
                        probs = np.exp(np.clip(logits, -40.0, 0.0))
                        probs /= probs.sum()
                        # sample from probs
                        r = rng.random()
                        acc = 0.0
                        chosen = 16
                        for ci in range(17):
                            acc += float(probs[ci])
                            if r <= acc:
                                chosen = ci
                                break
                        g[u] = chosen
                    else:
                        g[u] = int(np.argmax(scores))
            ll = total_ll(g)
            if ll > best_ll:
                best_ll = ll
                best_g = g.copy()

        return best_g, best_ll

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> "K1StateWordBreakerModel":
        self.base.fit(train_folios)
        fnames = sorted(train_folios.keys())
        cut = max(1, int(0.8 * len(fnames)))
        tr_f = {k: train_folios[k] for k in fnames[:cut]}
        va_f = {k: train_folios[k] for k in fnames[cut:]}

        # 1. Internal 80/20 validation to calibrate alpha without overfitting
        wc_tr = Counter(w for ps in tr_f.values() for p in ps for ln in p for w in ln)
        top_tr = [w for w, _ in wc_tr.most_common(self.top_k)]
        w2i_tr = {w: i for i, w in enumerate(top_tr)}
        g_tr, _ = self._optimize_g(tr_f, w2i_tr)
        g_map_tr = {w: int(g_tr[i]) for w, i in w2i_tr.items()}

        # Build P(w | g) on tr_f
        tot_tr = sum(wc_tr.values())
        topk_mass_tr = sum(wc_tr[w] for w in top_tr) / max(1, tot_tr)
        g_tot_tr = Counter()
        for w in top_tr:
            g_tot_tr[g_map_tr[w]] += wc_tr[w]
        pw_g_tr = {w: wc_tr[w] / max(1, g_tot_tr[g_map_tr[w]]) for w in top_tr}

        b_tr = probes.BaselineRulerModel()
        b_tr.fit(tr_f)
        va_records = []
        for fn, paras in va_f.items():
            if hasattr(b_tr, "begin_folio"):
                b_tr.begin_folio(fn)
            for par in paras:
                for li, ln in enumerate(par):
                    bps = b_tr.line_probs(ln, prev_line=par[li - 1] if li > 0 else None, line_in_para=li, para_len=len(par), folio=fn)
                    sts = line_states(ln, self.rule)
                    va_records.append((ln, bps, sts))

        best_val_g, best_a = 0.0, 0.0
        for a in (0.10, 0.25, 0.45, 0.65, 0.85):
            db = 0.0
            nt = 0
            for ln, bps, sts in va_records:
                for i, (w, bp) in enumerate(zip(ln, bps)):
                    nt += 1
                    if i > 0 and ln[i - 1] in g_map_tr and w in g_map_tr:
                        x_prev = (g_map_tr[ln[i - 1]] - sts[i - 1]) % 17
                        x_cur = (g_map_tr[w] - sts[i]) % 17
                        p_m = topk_mass_tr * float(self.bg_prob[x_prev, x_cur]) * pw_g_tr[w]
                        p_mix = (1.0 - a) * bp + a * p_m
                        db += (-math.log2(max(bp, 1e-300))) - (-math.log2(max(p_mix, 1e-300)))
            g_val = db / max(1, nt)
            if g_val > best_val_g:
                best_val_g, best_a = g_val, a

        self.val_gain = best_val_g

        # 2. Fit final g_map on full ODD train_folios
        wc = Counter(w for ps in train_folios.values() for p in ps for ln in p for w in ln)
        top_w = [w for w, _ in wc.most_common(self.top_k)]
        self.word_to_id = {w: i for i, w in enumerate(top_w)}
        g_full, ll_full = self._optimize_g(train_folios, self.word_to_id)
        self.train_ll = ll_full
        self.g_map = {w: int(g_full[i]) for w, i in self.word_to_id.items()}
        self.topk_mass = sum(wc[w] for w in top_w) / max(1, sum(wc.values()))
        g_tot = Counter()
        for w in top_w:
            g_tot[self.g_map[w]] += wc[w]
        self.p_w_given_g = {w: wc[w] / max(1, g_tot[self.g_map[w]]) for w in top_w}

        # Activate only if internal validation gain beats threshold
        if best_val_g > 0.015:
            self.alpha = best_a
        else:
            self.alpha = 0.0
        K1StateWordBreakerModel.last_stats = (self.train_ll, self.val_gain, self.alpha, dict(self.g_map))
        return self

    def begin_folio(self, folio: str) -> None:
        if hasattr(self.base, "begin_folio"):
            self.base.begin_folio(folio)

    def line_probs(self, line: list[str], **kwargs) -> list[float]:
        bps = self.base.line_probs(line, **kwargs)
        if self.alpha <= 0.0:
            return bps
        sts = line_states(line, self.rule)
        out = []
        a = self.alpha
        for i, (w, bp) in enumerate(zip(line, bps)):
            if i > 0 and line[i - 1] in self.g_map and w in self.g_map:
                x_prev = (self.g_map[line[i - 1]] - sts[i - 1]) % 17
                x_cur = (self.g_map[w] - sts[i]) % 17
                p_m = self.topk_mass * float(self.bg_prob[x_prev, x_cur]) * self.p_w_given_g[w]
                out.append((1.0 - a) * bp + a * p_m)
            else:
                out.append(bp)
        return out


def group_recovery_acc(g_pred: dict[str, int], g_true: dict[str, int]) -> float:
    """Best accuracy over all 17 global cyclic shifts (since x -> x + c leaves bigrams invariant up to shift)."""
    shared = [w for w in g_pred if w in g_true]
    if not shared:
        return 0.0
    best = 0
    for shift in range(17):
        hits = sum(1 for w in shared if (g_pred[w] + shift) % 17 == g_true[w])
        if hits > best:
            best = hits
    return 100.0 * best / len(shared)


def folios_to_dict(folios: list[dict]) -> dict[str, list[list[list[str]]]]:
    return {f["folio"]: f["paras"] for f in folios}


def main():
    print("=" * 126)
    print("M138 (Task 51): Blind Whole-Word Stateful Breaker for K1_SEAM_1L_STATE under probes.score() (ZL + IT + 67 lines)")
    print("=" * 126)

    b_zl = probes.load_b_structure("zl")
    b_it = probes.load_b_structure("it")

    lat_ids, lat_bg = load_lang_stream_17("LAT")
    _, ita_bg = load_lang_stream_17("ITA")
    _, ger_bg = load_lang_stream_17("GER")
    lang_bgs = {"LAT": lat_bg, "ITA": ita_bg, "GER": ger_bg}

    # --- PART 1: Calibration on 4x 100% RT PLANT_K1_STATE ---
    print("\n--- PART 1: Calibration on 4x 100% RT PLANT_K1_STATE (K=120 top words, param_bits=498.5 b) ---")
    hdr1 = (
        f"{'Plant / Rule':26s} | {'RecAcc%':>7s} {'val_g':>7s} {'a':>4s} | "
        f"{'EVEN mdl (dBase)':>18s} | {'67-ln raw (dBase)':>18s} | {'Verdict':>10s}"
    )
    print(hdr1)
    print("-" * len(hdr1))

    for p_rule, b_rule, sd in [
        ("STEP_PLUS1",   "STEP_PLUS1", 13811),
        ("STEP_END4",    "STEP_END4",  13812),
        ("STEP_LEN_E",   "STEP_LEN_E", 13813),
        ("STEP_AUTOKEY", "STEP_PLUS1", 13814),  # test whether deterministic breaker catches autokey
    ]:
        p_fols, g_true = build_plant_k1_state(b_zl, lat_ids, p_rule, seed=sd)
        fdict = folios_to_dict(p_fols)
        anch = {k: fdict[k] for k in ("f66r", "f85r1") if k in fdict}
        base_m = probes.BaselineRulerModel()
        brk_m = K1StateWordBreakerModel(b_rule, lat_bg, top_k=120, seed=13850)
        sb = probes.score(base_m, by_folio=fdict, clean_pages=anch)
        sm = probes.score(brk_m, by_folio=fdict, clean_pages=anch)
        tr_ll, val_g, alp, g_mp = K1StateWordBreakerModel.last_stats
        acc = group_recovery_acc(g_mp, g_true)
        de_ev = sm["even_mdl"] - sb["even_mdl"]
        de_an = sm["clean"]["bits_all"] - sb["clean"]["bits_all"]
        verdict = "CRACKED" if de_ev < -0.05 else "FAIL/NULL"
        print(
            f"{(p_rule + ' [' + b_rule + ']'):26s} | {acc:6.1f}% {val_g:+7.4f} {alp:4.2f} | "
            f"{sm['even_mdl']:6.3f} ({de_ev:+6.3f}) | {sm['clean']['bits_all']:6.3f} ({de_an:+6.3f}) | {verdict:>10s}"
        )

    # --- PART 2: Live Blind Runs on Currier B (ZL + IT + 67 lines) across 3 Rules x 3 Languages ---
    print("\n--- PART 2: Live Blind Runs on Currier B (ZL + IT + 67 clean lines) across 3 Rules x 3 Languages ---")
    hdr2 = (
        f"{'Target / Rule / Lang':28s} | {'tr_ll':>7s} {'val_g':>7s} {'a':>4s} | "
        f"{'EVEN mdl (dBase)':>18s} | {'67-ln raw (dBase)':>18s} | {'Verdict':>10s}"
    )
    print(hdr2)
    print("-" * len(hdr2))

    sb_cache = {
        "zl": probes.score(probes.BaselineRulerModel(), reading="zl"),
        "it": probes.score(probes.BaselineRulerModel(), reading="it"),
    }

    for reading in ("zl", "it"):
        sb = sb_cache[reading]
        for rule in ("STEP_PLUS1", "STEP_END4", "STEP_LEN_E"):
            for lang in ("LAT", "ITA", "GER"):
                brk_m = K1StateWordBreakerModel(rule, lang_bgs[lang], top_k=120, seed=13850)
                sm = probes.score(brk_m, reading=reading)
                tr_ll, val_g, alp, _ = K1StateWordBreakerModel.last_stats
                de_ev = sm["even_mdl"] - sb["even_mdl"]
                de_an = sm["clean"]["bits_all"] - sb["clean"]["bits_all"]
                verdict = "CRACKED" if de_ev < -0.05 else "FAIL/NULL"
                lbl = f"B_{reading.upper()} {rule:10s} {lang}"
                print(
                    f"{lbl:28s} | {tr_ll:+7.3f} {val_g:+7.4f} {alp:4.2f} | "
                    f"{sm['even_mdl']:6.3f} ({de_ev:+6.3f}) | {sm['clean']['bits_all']:6.3f} ({de_an:+6.3f}) | {verdict:>10s}"
                )


if __name__ == "__main__":
    main()
