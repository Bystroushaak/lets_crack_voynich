#!/usr/bin/env python3
"""
M70 (Cryptanalysis of Family F2): Hunting for a Working Cryptanalytic Detector
for 100%-RT Two-Speed Zipf-Slicing Autokey (M68_A / M68_B / M68_SLOW_PARA) vs
Matched Shuffled-Digram Null (M68_NULL_2GRAM_SHUF) and Currier B (ZL + IT).

Tests 6 genuine cryptanalytic probes (all calibrated against M68_NULL_2GRAM_SHUF,
which has the EXACT same digram & word frequency distribution as M68_A Latin,
differing ONLY in sequential Latin word/sentence continuity!):
  K1: LZMA compression gain (bits/word) over within-folio 1-step chain_words
  K2: Friedman Index of Coincidence IC(d) at lags d=2..20 (excess over within-para shuf)
  K3: Autokey Sync-Run Continuation P(w_{i+2}==w_{j+2} | w_i==w_j & w_{i+1}==w_{j+1})
      and near-window P(w_{i+1}==w_{j+1} | w_i==w_j, |i-j|<=30) vs 1-step chain null
  K4: Same-Folio vs Cross-Folio Follow-Word Match Rate P(w_{i+1}==w_{j+1} | w_i==w_j)
  K5: 3-gram Frequency-Tier Synergy I(T_{t-1}; T_{t+1} | T_t, last_char_t)
  K6: Cross-Folio Rare-Word Pair Co-occurrence (does 2-speed autokey destroy topic co-oc?)
"""

from __future__ import annotations

import importlib.util
import lzma
import math
import os
import random
import sys
from collections import Counter, defaultdict
from itertools import pairwise
from pathlib import Path

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()


def load_m68():
    p = Path(__file__).resolve().parent.parent / "2026-12-24_lab_m68_zipf_two_speed_detector" / "machine.py"
    spec = importlib.util.spec_from_file_location("m68_mod", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m68_mod = load_m68()


# Also test a slower 2-speed variant where s_slow steps ONLY once per paragraph (still 100% RT!)
class M70SlowParaWheel(m68_mod.M68ZipfTwoSpeedSliceWheel):
    def _step_state(self, s_fast: int, s_slow: int, unit) -> tuple[int, int]:
        c1, c2 = unit
        # Fast disk steps by plaintext autokey; slow disk stays constant across the whole line/para!
        s_fast = (s_fast + c2 + 1) % 17
        return s_fast, s_slow


# ---------------------------------------------------------------------------
# Stateless 1-step Word Chain matched per corpus (within-section / book-wide)
# ---------------------------------------------------------------------------

def make_chain_corpus(folios: list[dict], seed: int = 7001) -> list[dict]:
    """Generate a 1-step word chain matching exact folio/para/line lengths of `folios`."""
    rng = random.Random(seed)
    firsts = []
    all_w = []
    after: dict[str, list[str]] = defaultdict(list)
    for fol in folios:
        for par in fol["paras"]:
            for ln in par:
                firsts.append(ln[0])
                all_w.extend(ln)
                for a, b in pairwise(ln):
                    after[a].append(b)
    out = []
    for fol in folios:
        sp = []
        for par in fol["paras"]:
            sl = []
            for ln in par:
                w = rng.choice(firsts)
                ws = [w]
                for _ in range(len(ln) - 1):
                    pool = after.get(w) or all_w
                    w = rng.choice(pool)
                    ws.append(w)
                sl.append(ws)
            sp.append(sl)
        out.append({"folio": fol["folio"], "idx": fol["idx"], "paras": sp})
    return out


# ---------------------------------------------------------------------------
# 6 Cryptanalytic Probes (K1..K6)
# ---------------------------------------------------------------------------

def probe_k1_lzma(folios: list[dict], chain_folios: list[dict]) -> tuple[float, float, float]:
    """K1: LZMA bits/word on corpus vs 1-step word chain (positive gain = structure beyond 1-step seam!)."""
    def bpw(flist):
        words = [w for fol in flist for par in fol["paras"] for ln in par for w in ln]
        raw = " ".join(words).encode("ascii", errors="ignore")
        comp = lzma.compress(raw, preset=6)
        return 8.0 * len(comp) / max(1, len(words))

    b_real = bpw(folios)
    b_chain = bpw(chain_folios)
    return b_real, b_chain, b_chain - b_real  # positive = real compresses BETTER than 1-step chain!


def probe_k2_ic_lags(folios: list[dict], seed: int = 7011) -> tuple[float, float, int]:
    """K2: Max & mean Friedman IC(d) excess over within-paragraph shuffle across lags d=2..16 (in pp)."""
    paras = [[w for ln in par for w in ln] for fol in folios for par in fol["paras"]]
    paras = [p for p in paras if len(p) >= 20]

    def ic_vec(plist):
        res = []
        for d in range(2, 17):
            h = t = 0
            for st in plist:
                n = len(st) - d
                if n <= 0: continue
                t += n
                for i in range(n):
                    if st[i] == st[i + d]:
                        h += 1
            res.append(100.0 * h / max(1, t))
        return np.array(res)

    obs = ic_vec(paras)
    rng = random.Random(seed)
    nulls = []
    for _ in range(20):
        sh = []
        for st in paras:
            s2 = list(st); rng.shuffle(s2); sh.append(s2)
        nulls.append(ic_vec(sh))
    ex = obs - np.mean(nulls, axis=0)
    best_i = int(np.argmax(ex))
    return float(ex[best_i]), float(np.mean(ex)), best_i + 2


def probe_k3_autokey_sync(folios: list[dict]) -> dict:
    """
    K3: Turing/Kasiski Autokey Sync-Run Continuation:
      (a) Near-window 1-word sync: given w_i == w_j within same folio and 2 <= |i-j| <= 30,
          what is P(w_{i+1} == w_{j+1})?
      (b) 2-word sync continuation: given (w_i, w_{i+1}) == (w_j, w_{j+1}) anywhere in the
          same folio (i != j), what is P(w_{i+2} == w_{j+2})?
      (c) Global 2-word sync continuation: given (w_i, w_{i+1}) == (w_j, w_{j+1}) across ALL folios,
          what is P(w_{i+2} == w_{j+2})?
    """
    near_h = near_t = 0
    bg_fol_h = bg_fol_t = 0
    all_bg_next: dict[tuple[str, str], list[str]] = defaultdict(list)

    for fol in folios:
        st = [w for par in fol["paras"] for ln in par for w in ln]
        n = len(st)
        # (a) Near-window 1-word sync
        pos_by_w: dict[str, list[int]] = defaultdict(list)
        for i in range(n - 1):
            w = st[i]
            nxt = st[i + 1]
            for j in pos_by_w[w]:
                if 2 <= (i - j) <= 30:
                    near_t += 1
                    if st[j + 1] == nxt:
                        near_h += 1
            pos_by_w[w].append(i)
        # (b) Same-folio 2-word sync
        bg_next: dict[tuple[str, str], list[str]] = defaultdict(list)
        for i in range(n - 2):
            bg = (st[i], st[i + 1])
            nxt2 = st[i + 2]
            for prev_nxt2 in bg_next[bg]:
                bg_fol_t += 1
                if prev_nxt2 == nxt2:
                    bg_fol_h += 1
            bg_next[bg].append(nxt2)
            all_bg_next[bg].append(nxt2)

    # (c) Global 2-word sync (exact pair-match probability sum c*(c-1) / N*(N-1))
    glob_h = glob_t = 0
    for nxt_list in all_bg_next.values():
        m = len(nxt_list)
        if m < 2:
            continue
        glob_t += m * (m - 1) // 2
        c = Counter(nxt_list)
        for v in c.values():
            glob_h += v * (v - 1) // 2

    return {
        "near1_pct": 100.0 * near_h / max(1, near_t),
        "near1_n": near_t,
        "bg_fol_pct": 100.0 * bg_fol_h / max(1, bg_fol_t),
        "bg_fol_n": bg_fol_t,
        "bg_glob_pct": 100.0 * glob_h / max(1, glob_t),
        "bg_glob_n": glob_t,
    }


def probe_k4_same_vs_diff_folio_follow(folios: list[dict]) -> tuple[float, float, float]:
    """K4: P(w_{i+1}==w_{j+1} | w_i==w_j) within SAME folio vs across DIFFERENT folios."""
    by_w_fol: dict[str, dict[int, Counter]] = defaultdict(lambda: defaultdict(Counter))
    by_w_all: dict[str, Counter] = defaultdict(Counter)
    for fi, fol in enumerate(folios):
        for par in fol["paras"]:
            for ln in par:
                for a, b in pairwise(ln):
                    by_w_fol[a][fi][b] += 1
                    by_w_all[a][b] += 1

    same_h = same_t = 0
    tot_h = tot_t = 0
    for w, c_all in by_w_all.items():
        N = sum(c_all.values())
        if N < 4:
            continue
        tot_t += N * (N - 1) // 2
        tot_h += sum(v * (v - 1) // 2 for v in c_all.values())
        for fi, c_f in by_w_fol[w].items():
            nf = sum(c_f.values())
            if nf < 2:
                continue
            same_t += nf * (nf - 1) // 2
            same_h += sum(v * (v - 1) // 2 for v in c_f.values())

    diff_t = max(1, tot_t - same_t)
    diff_h = max(0, tot_h - same_h)
    p_same = 100.0 * same_h / max(1, same_t)
    p_diff = 100.0 * diff_h / diff_t
    return p_same, p_diff, p_same - p_diff


def probe_k5_tier_3gram_synergy(folios: list[dict], n_perm: int = 30, seed: int = 7021) -> tuple[float, int]:
    """K5: Conditional 3-gram tier MI: I(tier_{t-1}; tier_{t+1} | tier_t) excess over within-(tier_t) shuffle."""
    all_w = [w for fol in folios for par in fol["paras"] for ln in par for w in ln]
    wc = Counter(all_w)
    ranked = sorted(wc, key=lambda x: -wc[x])
    tot = len(all_w)
    w_tier = {}
    acc = 0
    for w in ranked:
        w_tier[w] = min(4, int(5 * acc / max(1, tot)))
        acc += wc[w]

    triples = []
    for fol in folios:
        for par in fol["paras"]:
            for ln in par:
                for i in range(1, len(ln) - 1):
                    triples.append((w_tier[ln[i - 1]], w_tier[ln[i + 1]], w_tier[ln[i]]))

    def cmi(tr):
        n = len(tr)
        if n < 20: return 0.0
        cxyz = Counter(tr)
        cxz = Counter((x, z) for x, _, z in tr)
        cyz = Counter((y, z) for _, y, z in tr)
        cz = Counter(z for _, _, z in tr)
        return 1000.0 * sum((c / n) * math.log2((c * cz[z]) / (cxz[(x, z)] * cyz[(y, z)])) for (x, y, z), c in cxyz.items())

    obs = cmi(triples)
    by_z = defaultdict(list)
    for x, y, z in triples: by_z[z].append((x, y))
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        sh = []
        for z, xy in by_z.items():
            ys = [y for _, y in xy]; rng.shuffle(ys)
            for (x, _), y2 in zip(xy, ys): sh.append((x, y2, z))
        nulls.append(cmi(sh))
    return obs - float(np.mean(nulls)), sum(1 for v in nulls if v >= obs)


def probe_k6_cross_folio_rare_cooc(folios: list[dict], n_perm: int = 30, seed: int = 7031) -> tuple[float, int]:
    """
    K6: Cross-folio rare-word pair co-occurrence (freq 3..15 across folios):
    How often do two rare words that share folio A ALSO share a DIFFERENT folio B
    (excess over shuffling folio membership while preserving each folio's size & word df)?
    """
    fol_sets = [set(w for par in fol["paras"] for ln in par for w in ln) for fol in folios]
    df = Counter(w for s in fol_sets for w in s)
    rare_vocab = {w for w, c in df.items() if 3 <= c <= 12}
    r_sets = [sorted(s & rare_vocab) for s in fol_sets]

    def pair_reappear(slist) -> float:
        pc = Counter()
        for s in slist:
            for i in range(len(s)):
                a = s[i]
                for j in range(i + 1, len(s)):
                    pc[(a, s[j])] += 1
        if not pc:
            return 0.0
        # Mean excess pairs occurring in >=2 folios per total pair-folio incidences
        rep = sum(v * (v - 1) // 2 for v in pc.values() if v >= 2)
        tot = sum(pc.values())
        return 100.0 * rep / max(1, tot)

    obs = pair_reappear(r_sets)
    # Null: keep exact df of each word, assign each word to df distinct random folios!
    rng = random.Random(seed)
    n_f = len(r_sets)
    w_dfs = [(w, df[w]) for w in rare_vocab]
    nulls = []
    for _ in range(n_perm):
        f_bins = [[] for _ in range(n_f)]
        for w, d in w_dfs:
            for fi in rng.sample(range(n_f), min(d, n_f)):
                f_bins[fi].append(w)
        nulls.append(pair_reappear([sorted(b) for b in f_bins]))
    return obs - float(np.mean(nulls)), sum(1 for v in nulls if v >= obs)


def main():
    print("=== M70: Cryptanalytic Probe Hunt for Two-Speed Zipf Autokey vs Shuffled-Digram Null & Currier B ===")
    b_zl = m68_mod.load_b_structure("zl")
    b_it = m68_mod.load_b_structure("it")
    odd_zl = [fol for fol in b_zl if fol["idx"] % 2 == 1]

    pt_latin = m68_mod.load_latin_stream(90000)
    # Digram-shuffled Latin null: EXACT same 2-gram distribution, ZERO cross-digram continuity!
    latin_digrams = [(pt_latin[i], pt_latin[i + 1]) for i in range(0, len(pt_latin) - 1, 2)]
    rng_sh = random.Random(7099)
    shuf_dg = list(latin_digrams)
    rng_sh.shuffle(shuf_dg)
    pt_shuf_2gram = [x for pair in shuf_dg for x in pair]

    dg_cnt = Counter(latin_digrams)
    all_pairs = [(a, b) for a in range(17) for b in range(17)]
    all_pairs.sort(key=lambda p: (-dg_cnt[p], p))
    ranks = {p: i for i, p in enumerate(all_pairs)}
    seam_ranked, e_cls_fn = m68_mod.build_zipf_odd_tables(odd_zl)

    # Build 4 calibrated 100%-RT models + Real B (ZL & IT) + B 1-step chain control
    w_null = m68_mod.M68ZipfTwoSpeedSliceWheel(seam_ranked, e_cls_fn, ranks, "2CH_VAR_START", seed=6801)
    f_null, ok0, t0 = w_null.write_and_verify_codex(b_zl, pt_shuf_2gram)

    w_a = m68_mod.M68ZipfTwoSpeedSliceWheel(seam_ranked, e_cls_fn, ranks, "2CH_VAR_START", seed=6801)
    f_a, ok1, t1 = w_a.write_and_verify_codex(b_zl, pt_latin)

    w_b = m68_mod.M68ZipfTwoSpeedSliceWheel(seam_ranked, e_cls_fn, ranks, "2CH_NO_LINE_RESET", seed=6802)
    f_b, ok2, t2 = w_b.write_and_verify_codex(b_zl, pt_latin)

    w_sp = M70SlowParaWheel(seam_ranked, e_cls_fn, ranks, "2CH_VAR_START", seed=6801)
    f_sp, ok3, t3 = w_sp.write_and_verify_codex(b_zl, pt_latin)

    assert ok0 == t0 and ok1 == t1 and ok2 == t2 and ok3 == t3
    print(f"RT 100% PASS: NULL_2GRAM_SHUF ({ok0}), M68_A ({ok1}), M68_B ({ok2}), M70_SLOW_PARA ({ok3})")

    b_zl_chain = make_chain_corpus(b_zl, seed=7001)

    datasets = [
        ("M68_NULL_2GRAM_SHUF", f_null),
        ("M68_A_2SPD_LATIN", f_a),
        ("M68_B_CONT_LATIN", f_b),
        ("M70_SLOW_PARA_LAT", f_sp),
        ("CURRIER_B_ZL_CHAIN", b_zl_chain),
        ("CURRIER_B_ZL", b_zl),
        ("CURRIER_B_IT", b_it),
    ]

    print("\n--- TABLE 1: K1 (LZMA Gain > Chain), K2 (IC Lags 2..16), K4 (Same-vs-Diff Folio Follow) ---")
    print(f"{'Corpus':<20s} | {'K1 LZMA b/w (gain>ch)':<22s} | {'K2 MaxIC (lag) / Mean':<22s} | {'K4 Follow Same/Diff (ex)'}")
    for name, fols in datasets:
        ch = make_chain_corpus(fols, seed=7050)
        b_r, b_c, k1_g = probe_k1_lzma(fols, ch)
        k2_max, k2_mu, k2_d = probe_k2_ic_lags(fols)
        ps, pd, pex = probe_k4_same_vs_diff_folio_follow(fols)
        print(
            f"{name:<20s} | {b_r:5.2f} ({k1_g:+6.3f} b/w)   | "
            f"{k2_max:+5.2f}pp(d={k2_d:2d}) / {k2_mu:+5.2f} | "
            f"{ps:4.2f}% vs {pd:4.2f}% ({pex:+5.2f}pp)"
        )

    print("\n--- TABLE 2: K3 (Autokey Sync-Run Continuation), K5 (Tier 3-gram Syn), K6 (Cross-Folio Rare Co-oc) ---")
    print(f"{'Corpus':<20s} | {'K3 Near1%':>9s} {'BgFol% (n)':>13s} {'BgGlob% (n)':>14s} | {'K5 Tier3g (p/30)':<17s} | {'K6 XFolRare (p/30)'}")
    for name, fols in datasets:
        k3 = probe_k3_autokey_sync(fols)
        k5_ex, k5_p = probe_k5_tier_3gram_synergy(fols, n_perm=30)
        k6_ex, k6_p = probe_k6_cross_folio_rare_cooc(fols, n_perm=30)
        print(
            f"{name:<20s} | {k3['near1_pct']:8.2f}% {k3['bg_fol_pct']:5.2f}%({k3['bg_fol_n']:4d}) "
            f"{k3['bg_glob_pct']:5.2f}%({k3['bg_glob_n']:5d}) | "
            f"{k5_ex:+6.2f} (p={k5_p:2d}/30)  | {k6_ex:+6.2f}% (p={k6_p:2d}/30)"
        )


if __name__ == "__main__":
    main()
