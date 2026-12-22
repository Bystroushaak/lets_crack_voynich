#!/usr/bin/env python3
"""Deep lag 1..6 autocorrelation / alternation test across 6 morphological features
on BOTH ZL3b-n and IT2a-n (Currier B, Currier A, H1, H2, H3) vs 500 within-folio
word shuffles, PLUS rapid 1-line-resetting Cardan grille & 2-state alternating slot test.

Features (testing whether Voynich B's lag-1 qokedy/qokeedy & lag-2 chedy/shedy peaks
are isolated word pairs OR systematic manuscript-wide alternation/inertia):
  - ch_vs_sh  : word starts 'ch' (0) vs 'sh' (1)   [other ignored]
  - k_vs_t    : single gallows 'k' (0) vs 't' (1)
  - qo_vs_o   : starts 'qo' (1) vs bare 'o' (0)
  - e_vs_ee   : contains 'ee' (1) vs single 'e' not 'ee' (0)
  - l_vs_r    : ends 'l' (0) vs 'r' (1)
  - dy_vs_y   : ends 'dy' (1) vs non-d 'y' (0)
Also tests 'minus top-2 pairs' (removing chedy/shedy & qokedy/qokeedy) to prove generality!
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import sys
import time
from pathlib import Path

import numpy as np

AUDIT = Path(__file__).resolve().parent
ROOT = AUDIT.parents[2]
LCV_DATA = AUDIT.parents[2]  # data/ when inside data/results/<dir>/

sys.path.insert(0, str(AUDIT))
import lag_separation_audit as ls  # noqa: E402
import next_hypothesis_battery as nh  # noqa: E402


def feat_fn(name: str):
    if name == "ch_vs_sh":
        return lambda w: 0 if w.startswith("ch") else (1 if w.startswith("sh") else -1)
    if name == "k_vs_t":
        return lambda w: 0 if ("k" in w and "t" not in w) else (1 if ("t" in w and "k" not in w) else -1)
    if name == "qo_vs_o":
        return lambda w: 1 if w.startswith("qo") else (0 if w.startswith("o") else -1)
    if name == "e_vs_ee":
        return lambda w: 1 if "ee" in w else (0 if "e" in w else -1)
    if name == "l_vs_r":
        return lambda w: 0 if w.endswith("l") else (1 if w.endswith("r") else -1)
    if name == "dy_vs_y":
        return lambda w: 1 if w.endswith("dy") else (0 if w.endswith("y") else -1)
    raise ValueError(name)


def lag_same_rate_z(pages: list[dict], fname: str, lags=(1, 2, 3, 4, 5, 6), n_perms: int = 500, seed: int = 777, exclude_words: set[str] | None = None) -> dict:
    """Measure P(f(w_i) == f(w_{i+d}) | both defined) within lines vs within-folio word shuffles."""
    rng = random.Random(seed)
    fn = feat_fn(fname)
    pg_seqs = []
    for pg in pages:
        lns = []
        for ln in pg["lines"]:
            arr = [-1 if (exclude_words and w in exclude_words) else fn(w) for w in ln]
            lns.append(arr)
        pg_seqs.append(lns)

    # Pre-flatten per page with vectorized shifted masks (100x faster than Python loop!)
    all_vals = []
    lag_pairs = {d: ([], []) for d in lags}
    pg_slices = []
    base = 0
    for lns in pg_seqs:
        pg_start = base
        for arr in lns:
            L = len(arr)
            all_vals.extend(arr)
            for d in lags:
                if L > d:
                    lag_pairs[d][0].extend(range(base, base + L - d))
                    lag_pairs[d][1].extend(range(base + d, base + L))
            base += L
        pg_slices.append((pg_start, base))
    arr_obs = np.array(all_vals, dtype=np.int8)
    lag_idx = {d: (np.array(a, dtype=np.int64), np.array(b, dtype=np.int64)) for d, (a, b) in lag_pairs.items()}

    def calc_rates(vec: np.ndarray):
        out = {}
        for d in lags:
            ia, ib = lag_idx[d]
            if ia.size == 0:
                out[d] = (0.0, 0)
                continue
            a = vec[ia]
            b = vec[ib]
            m = (a >= 0) & (b >= 0)
            tot = int(m.sum())
            same = int((a[m] == b[m]).sum()) if tot else 0
            out[d] = (same / tot if tot else 0.0, tot)
        return out

    obs = calc_rates(arr_obs)
    nulls = {d: [] for d in lags}
    work = arr_obs.copy()
    np_rng = np.random.default_rng(rng.randrange(1, 2**31))
    for _ in range(n_perms):
        for s, e in pg_slices:
            np_rng.shuffle(work[s:e])
        rr = calc_rates(work)
        for d in lags:
            nulls[d].append(rr[d][0])

    res = {}
    for d in lags:
        vals = np.array(nulls[d], dtype=np.float64)
        mu = float(vals.mean())
        sd = float(vals.std(ddof=1)) if len(vals) > 1 else 1e-9
        rate, tot = obs[d]
        z = (rate - mu) / max(sd, 1e-9)
        res[f"lag{d}"] = {"n": tot, "same_pct": round(100.0 * rate, 2), "null_pct": round(100.0 * mu, 2), "delta_pp": round(100.0 * (rate - mu), 2), "z": round(z, 2)}
    return res


def gen_rapid_2state_slot_plus_echo(even_lines: list[list[str]], page_lens: list[list[int]], seed: int = 501) -> list[dict]:
    """Tests whether a NON-LINGUISTIC 2-state alternating (lag-1 inertia, lag-2 switch)
    per-line resettable slot generator + folio vocabulary hits ALL 4 Voynich B targets!
    """
    rng = random.Random(seed)
    # Build two distinct vocabulary pools from ZL_B_even unigrams ONLY (zero bigrams!)
    # Pool A: 'ch-'/'e'/'dy' favored; Pool B: 'sh-'/'ee'/'qo'/'y' favored (alternating!)
    uni = {}
    for ln in even_lines:
        for w in ln:
            uni[w] = uni.get(w, 0) + 1
    from collections import Counter
    pool_ch = Counter({w: c for w, c in uni.items() if w.startswith("ch")})
    pool_sh = Counter({w: c for w, c in uni.items() if w.startswith("sh")})
    pool_qo = Counter({w: c for w, c in uni.items() if w.startswith("qo")})
    pool_ot = Counter({w: c for w, c in uni.items() if not w.startswith(("ch", "sh", "qo"))})
    p_ch = ls._weighted_picker(pool_ch, rng)
    p_sh = ls._weighted_picker(pool_sh, rng)
    p_qo = ls._weighted_picker(pool_qo, rng)
    p_ot = ls._weighted_picker(pool_ot, rng)
    pick_uni = ls._weighted_picker(Counter(uni), rng)
    # Assign 6 folio clusters for realistic page drop
    words_sorted = sorted(uni.keys())
    wt = {w: rng.randrange(6) for w in words_sorted}

    def pick_theme(picker, theme):
        w = picker()
        if wt.get(w, -1) != theme and rng.random() < 0.7:
            for _ in range(3):
                w2 = picker()
                if wt.get(w2, -1) == theme:
                    return w2
        return w

    pages = []
    for pi, pl in enumerate(page_lens):
        th = pi % 6
        lns = []
        for L in pl:
            # 1-line fast state alternating every ~1-2 tokens (resets EVERY line -> zero l8-16!)
            st = rng.randrange(2)
            ln = []
            for i in range(L):
                r = rng.random()
                if st == 0:
                    w = pick_theme(p_ch, th) if r < 0.25 else (pick_theme(p_qo, th) if r < 0.55 else pick_theme(p_ot, th))
                else:
                    w = pick_theme(p_sh, th) if r < 0.20 else (pick_theme(p_qo, th) if r < 0.50 else pick_theme(p_ot, th))
                ln.append(w)
                st = 1 - st if rng.random() < 0.65 else st
            lns.append(ln)
        pages.append({"page": f"s2_{pi:03d}", "lines": lns})
    return pages


def gen_rapid_1line_grille(page_lens: list[list[int]], seed: int = 502) -> list[dict]:
    """Cardan grille that rotates EVERY SINGLE LINE (tests whether 1-line rotation kills l8-16=16.7)."""
    rng = random.Random(seed)
    prefs = ["qo", "o", "ch", "sh", "d", "s", "y", "ok", "ot", "ol", "or", ""]
    cores = ["ke", "kee", "te", "che", "she", "e", "ee", "a", "o", "k", "t", "ch", "sh", "d", "ckh", "cth", "l", "r"]
    ends = ["y", "dy", "ey", "edy", "aiin", "ain", "ol", "or", "al", "ar", "am", "n", "l", "r"]
    pages = []
    for pi, pl in enumerate(page_lens):
        lns = []
        for L in pl:
            cp = rng.sample(prefs, 4)
            cc = rng.sample(cores, 6)
            ce = rng.sample(ends, 4)
            lns.append([rng.choice(cp) + rng.choice(cc) + rng.choice(ce) for _ in range(L)])
        pages.append({"page": f"cg1_{pi:03d}", "lines": lns})
    return pages


def main() -> int:
    t0 = time.time()
    zl_all = nh.load_pages_with_meta(LCV_DATA / "ZL3b-n.txt")
    it_all = nh.load_pages_with_meta(LCV_DATA / "IT2a-n.txt")
    filt = lambda pgs, fn: [{"page": p["page"], "lines": p["lines"]} for p in pgs if fn(p)]

    zl_b = filt(zl_all, lambda p: p["lang"] == "B")
    it_b = filt(it_all, lambda p: p["lang"] == "B")
    zl_a = filt(zl_all, lambda p: p["lang"] == "A")
    it_a = filt(it_all, lambda p: p["lang"] == "A")
    zl_h2 = filt(zl_all, lambda p: p["hand"] == "2")
    zl_h3 = filt(zl_all, lambda p: p["hand"] == "3")
    zl_h1 = filt(zl_all, lambda p: p["hand"] == "1")

    feats = ("ch_vs_sh", "k_vs_t", "qo_vs_o", "e_vs_ee", "l_vs_r", "dy_vs_y")
    print("=== 1. LAG 1..6 SAME-STATE Z-SCORES (500 within-folio perms) ===")
    feat_res = {}
    for label, pgs in (("ZL_B", zl_b), ("IT_B", it_b), ("ZL_A", zl_a), ("IT_A", it_a), ("ZL_H1", zl_h1), ("ZL_H2", zl_h2), ("ZL_H3", zl_h3)):
        feat_res[label] = {}
        print(f"\n--- {label} ---", flush=True)
        for fn in feats:
            r = lag_same_rate_z(pgs, fn, n_perms=500, seed=777)
            feat_res[label][fn] = r
            zs = " ".join(f"L{d}:{r[f'lag{d}']['z']:+5.2f}({r[f'lag{d}']['delta_pp']:+4.1f})" for d in range(1, 7))
            print(f"  {fn:<10} {zs}", flush=True)

    # Check excluding top-4 frequent pairs (chedy, shedy, qokedy, qokeedy)
    excl = {"chedy", "shedy", "chey", "shey", "qokedy", "qokeedy", "qokeey", "okedy", "okeedy", "okeey"}
    print("\n--- ZL_B EXCLUDING TOP-10 FREQUENT ECHO WORDS ---", flush=True)
    excl_res = {}
    for fn in feats:
        r = lag_same_rate_z(zl_b, fn, n_perms=500, seed=777, exclude_words=excl)
        excl_res[fn] = r
        zs = " ".join(f"L{d}:{r[f'lag{d}']['z']:+5.2f}({r[f'lag{d}']['delta_pp']:+4.1f})" for d in range(1, 7))
        print(f"  {fn:<10} {zs}", flush=True)

    # 2. Rapid 1-line grille & 2-state alternating slot generator vs Voynich B
    zl_ev = [pg for i, pg in enumerate(zl_b) if i % 2 == 0]
    ev_lines = [ln for pg in zl_ev for ln in pg["lines"]]
    pg_lens = [[len(ln) for ln in pg["lines"]] for pg in zl_b]
    print("\n=== 2. RAPID 1-LINE GRILLE & 2-STATE ALTERNATING GENERATOR (n_shuf=200) ===", flush=True)
    rapid_res = {}
    for nm, pgs in [
        ("RAPID_2STATE_ALT_SLOT", gen_rapid_2state_slot_plus_echo(ev_lines, pg_lens, 501)),
        ("RAPID_1LINE_GRILLE36", gen_rapid_1line_grille(pg_lens, 502)),
    ]:
        r = nh.eval_profile(pgs, n_shuf=200)
        rapid_res[nm] = r
        print(f"  {nm:<24} tok={r['n_tok']:5d} G={r['G_l1_4']['excess_sv_mass']:5.2f} F={r['F_l1_4']['excess_sv_mass']:5.2f} NoEd={r['F_NoEd']['excess_sv_mass']:5.2f} l1={r['F_l1_NoEd']['excess_sv_mass']:4.2f} l2={r['F_l2_NoEd']['excess_sv_mass']:4.2f} l8-16={r['F_l8_16']['excess_sv_mass']:5.2f} dE1={r['win8']['delta_edit1_pp']:+5.2f} ddE1={r['delta_delta_E1_8_pp']:+5.2f} drop={r['page_drop_pct']:5.1f}%", flush=True)

    payload = {"lag_feature_z": feat_res, "zl_b_excl_top10": excl_res, "rapid_generators": rapid_res}
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    out = {"meta": {"runtime_s": round(time.time() - t0, 2), "numeric_sha256": sha}, **payload}
    p = AUDIT / "lag2_alternation_out.json"
    p.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nWROTE {p.name} runtime_s={out['meta']['runtime_s']} sha={sha[:16]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
