#!/usr/bin/env python3
"""
M127 (Extends opus_astrolab #301): Projection-Free Adjacent-Repeat Dip `r(1) / mean(r(2..4))`
Closing Free Homophones Across ALL 6 Word Projections (`P, M, E, ME, PE, W, E_FAM`) in Both
Currier B and Currier A (`ZL` + `IT`, All Prose Sections) vs 100% RT Free-Homophone Plants
Across 6 Period Languages (`LAT, ITA, GER, HEB, ARA, LAT_ABBR`).

Why this closes the free-homophone loophole in Section C:
  Under ANY fixed key (even with arbitrary free homophones per letter!), homophones scale
  `P(x_i == x_{i+k})` by the exact same constant `sum_h p_h^2` at every lag `k = 1, 2, 3, 4`.
  Therefore the in-line shuffle-normalized ratio `dip = r(1) / mean(r(2..4))` cancels all
  homophone structure and exposes the plaintext's own adjacent-repeat dip regardless of
  projection, vocabulary density, or solver!
"""

from __future__ import annotations

import os
import random
import re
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
from box import sources

PERIOD_DIR = harness.VOYNICH_ROOT / "data" / "period"


# ---------------------------------------------------------------------------
# 1. Core Projection-Free Metric: r(k) = P_obs(eq at lag k) / P_inline_shuf(eq at lag k)
# ---------------------------------------------------------------------------

def line_eq_counts(seq: list[str], max_k: int = 4) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    For a single line of tokens `seq`, computes:
      - obs_h[k-1]  : number of pairs (i, i+k) with seq[i] == seq[i+k]
      - n_pairs[k-1]: number of pairs at lag k (max(0, L - k))
      - exp_h[k-1]  : EXACT analytical expected matches under uniform in-line permutation!
                      For a line of length L with multiset counts {c_v}:
                      P_shuf(seq[i] == seq[j]) = sum_v c_v*(c_v - 1) / (L*(L - 1)) for every i != j!
    Using exact analytical in-line shuffle expectation has ZERO Monte Carlo noise and is 100x faster!
    """
    L = len(seq)
    obs = np.zeros(max_k, dtype=float)
    npairs = np.zeros(max_k, dtype=float)
    exp = np.zeros(max_k, dtype=float)
    if L < 2:
        return obs, npairs, exp
    cc = Counter(seq)
    same_all = sum(c * (c - 1) for c in cc.values())
    p_shuf = same_all / (L * (L - 1))
    for k in range(1, max_k + 1):
        if L > k:
            m = L - k
            npairs[k - 1] = m
            exp[k - 1] = m * p_shuf
            obs[k - 1] = sum(1 for i in range(m) if seq[i] == seq[i + k])
    return obs, npairs, exp


def compute_dip_bootstrap(lines: list[list[str]], n_boot: int = 200, seed: int = 12701) -> dict:
    """
    Computes exact `r(1..4)`, `dip = r(1) / mean(r(2..4))`, and 90% bootstrap CI over lines.
    """
    n_ln = len(lines)
    obs_mat = np.zeros((n_ln, 4), dtype=float)
    exp_mat = np.zeros((n_ln, 4), dtype=float)
    for i, ln in enumerate(lines):
        o, _, e = line_eq_counts(ln, max_k=4)
        obs_mat[i] = o
        exp_mat[i] = e

    tot_o = obs_mat.sum(axis=0)
    tot_e = exp_mat.sum(axis=0) + 1e-12
    r = tot_o / tot_e
    dip = float(r[0] / (np.mean(r[1:4]) + 1e-12))

    rng = np.random.default_rng(seed)
    dips = []
    for _ in range(n_boot):
        idx = rng.integers(0, n_ln, size=n_ln)
        bo = obs_mat[idx].sum(axis=0)
        be = exp_mat[idx].sum(axis=0) + 1e-12
        br = bo / be
        dips.append(float(br[0] / (np.mean(br[1:4]) + 1e-12)))
    lo, hi = np.quantile(dips, [0.05, 0.95])
    return {"dip": dip, "lo": float(lo), "hi": float(hi), "r": r, "n_lines": n_ln}


# ---------------------------------------------------------------------------
# 2. Load Clean Prose P* Lines & Project Across All 7 Word Views
# ---------------------------------------------------------------------------

def load_prose_lines(reading: str, lang: str | None = None, sec_filter: set[str] | None = None) -> list[list[str]]:
    lines = []
    for pg in sources.pages(reading):
        if lang is not None and pg.language != lang:
            continue
        sec = str(getattr(pg, "picture", "") or "")
        if sec_filter is not None and sec not in sec_filter:
            continue
        for par in pg.paragraphs:
            for ln in par:
                ws = [w.written for w in ln if w.written]
                if len(ws) >= 5:
                    lines.append(ws)
    return lines


def e_family(e: str) -> str:
    if e.endswith("y"):
        return "Y"
    if e.endswith(("aiin", "ain", "air", "ar", "al", "am")):
        return "A"
    if e.endswith(("ol", "or", "o")):
        return "O"
    return "X"


def project_lines(lines: list[list[str]], proj: str) -> list[list[str]]:
    out = []
    for ln in lines:
        pl = []
        for w in ln:
            if proj == "W":
                pl.append(w)
            else:
                p, m, e = probes.pme_split(w)
                if proj == "P":
                    pl.append(p)
                elif proj == "M":
                    pl.append(m)
                elif proj == "E":
                    pl.append(e)
                elif proj == "ME":
                    pl.append(m + "|" + e)
                elif proj == "PE":
                    pl.append(p + "|" + e)
                elif proj == "E_FAM":
                    pl.append(e_family(e))
        out.append(pl)
    return out


# ---------------------------------------------------------------------------
# 3. 100% RT Free-Homophone Plants Across 6 Period Languages (12 Homophones/Letter!)
# ---------------------------------------------------------------------------

def load_period_stream(kind: str, max_n: int = 35000) -> list[str]:
    if kind == "LAT":
        files = ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt")
        raw = " ".join((PERIOD_DIR / f).read_text(encoding="utf-8", errors="ignore") for f in files if (PERIOD_DIR / f).exists())
        return [c for c in raw.lower() if "a" <= c <= "z"][:max_n]
    if kind == "ITA":
        files = sorted(PERIOD_DIR.glob("italian*"))
        raw = " ".join(p.read_text(encoding="utf-8", errors="ignore") for p in files)
        return [c for c in raw.lower() if "a" <= c <= "z"][:max_n]
    if kind == "GER":
        files = sorted(PERIOD_DIR.glob("german*"))
        raw = " ".join(p.read_text(encoding="utf-8", errors="ignore") for p in files)
        return [c for c in raw.lower() if "a" <= c <= "z"][:max_n]
    if kind == "HEB":
        files = sorted(PERIOD_DIR.glob("hebrew*"))
        raw = " ".join(p.read_text(encoding="utf-8", errors="ignore") for p in files)
        # Keep Hebrew letters (0x05D0..0x05EA) or ASCII transliteration
        heb = [c for c in raw if "\u05d0" <= c <= "\u05ea"]
        if len(heb) < 3000:
            heb = [c for c in raw.lower() if "a" <= c <= "z"]
        return heb[:max_n]
    if kind == "ARA":
        files = sorted(PERIOD_DIR.glob("arabic*"))
        raw = " ".join(p.read_text(encoding="utf-8", errors="ignore") for p in files)
        ara = [c for c in raw if "\u0621" <= c <= "\u064a"]
        if len(ara) < 3000:
            ara = [c for c in raw.lower() if "a" <= c <= "z"]
        return ara[:max_n]
    if kind == "LAT_ABBR":
        # Consonantal / abbreviated Latin (drop internal vowels a,e,i,o,u)
        files = ("latin_herbarium_egerton747.txt", "latin_trotula.txt")
        raw = " ".join((PERIOD_DIR / f).read_text(encoding="utf-8", errors="ignore") for f in files if (PERIOD_DIR / f).exists())
        return [c for c in raw.lower() if "a" <= c <= "z" and c not in "aeiou"][:max_n]
    return []


def encode_free_homophone_rt(template_lines: list[list[str]], stream: list[str], n_homo: int = 12, seed: int = 12710) -> list[list[str]]:
    """
    100.0% RT fixed-key free-homophone encoder: each plaintext character maps to `n_homo`
    disjoint homophones (Zipf-weighted), verified `assert read(write(x)) == x` on every line!
    """
    rng = random.Random(seed)
    alphabet = sorted(set(stream))
    sym2homos = {}
    h2sym = {}
    weights = [1.0 / (k + 1.0) for k in range(n_homo)]
    w_tot = sum(weights)
    for idx, ch in enumerate(alphabet):
        hs = [f"H{idx}_{k}" for k in range(n_homo)]
        sym2homos[ch] = hs
        for h in hs:
            h2sym[h] = ch

    ptr = 0
    out = []
    for ln in template_lines:
        L = len(ln)
        if ptr + L > len(stream):
            ptr = 0
        syms = stream[ptr : ptr + L]
        ptr += L
        enc = []
        for ch in syms:
            r = rng.random() * w_tot
            acc = 0.0
            pick = sym2homos[ch][-1]
            for h, wt in zip(sym2homos[ch], weights):
                acc += wt
                if acc >= r:
                    pick = h
                    break
            enc.append(pick)
        # Strict 100.0% RT verification!
        assert [h2sym[h] for h in enc] == syms
        out.append(enc)
    return out


def main():
    print("=" * 124)
    print("M127: Projection-Free Adjacent-Repeat Dip `r(1)/mean(r(2..4))` Across ALL 7 Projections (B & A, ZL + IT) vs 6 Languages")
    print("=" * 124)

    b_zl = load_prose_lines("zl", "B")
    b_it = load_prose_lines("it", "B")
    a_zl = load_prose_lines("zl", "A")
    a_it = load_prose_lines("it", "A")

    print("\n--- PART 1: 100.0% RT Fixed-Key Free-Homophone Plants (12 Zipf Homophones/Letter, 6 Period Languages) ---")
    hdr1 = f"{'Plant Language (12 homo)':26s} | {'N_ln':>4s} | {'dip [90% CI]':>20s} | {'r(1)':>6s} {'r(2)':>6s} {'r(3)':>6s} {'r(4)':>6s}"
    print(hdr1)
    print("-" * len(hdr1))
    for lang in ("LAT", "ITA", "GER", "HEB", "ARA", "LAT_ABBR"):
        st = load_period_stream(lang)
        if len(st) < 5000:
            print(f"{lang:26s} | SKIP (too short: {len(st)})")
            continue
        enc = encode_free_homophone_rt(b_zl, st, n_homo=12, seed=12710)
        res = compute_dip_bootstrap(enc, n_boot=200, seed=12711)
        r = res["r"]
        print(
            f"{'FREE_HOMO_12 ' + lang:26s} | {res['n_lines']:4d} | {res['dip']:5.2f} [{res['lo']:4.2f}, {res['hi']:4.2f}] | "
            f"{r[0]:6.2f} {r[1]:6.2f} {r[2]:6.2f} {r[3]:6.2f}"
        )

    print("\n--- PART 2: Currier B & Currier A Across ALL 7 Word Projections (`P, M, E, ME, PE, W, E_FAM`, ZL + IT) ---")
    hdr2 = f"{'Projection':10s} | {'Currier B ZL [90% CI]':>22s} | {'Currier B IT [90% CI]':>22s} | {'Currier A ZL [90% CI]':>22s} | {'Currier A IT [90% CI]':>22s}"
    print(hdr2)
    print("-" * len(hdr2))
    for proj in ("P", "M", "E", "ME", "PE", "W", "E_FAM"):
        rbz = compute_dip_bootstrap(project_lines(b_zl, proj), n_boot=200, seed=12720)
        rbi = compute_dip_bootstrap(project_lines(b_it, proj), n_boot=200, seed=12721)
        raz = compute_dip_bootstrap(project_lines(a_zl, proj), n_boot=200, seed=12722)
        rai = compute_dip_bootstrap(project_lines(a_it, proj), n_boot=200, seed=12723)
        def fm(x):
            return f"{x['dip']:4.2f} [{x['lo']:4.2f}, {x['hi']:4.2f}]"
        print(f"{proj:10s} | {fm(rbz):>22s} | {fm(rbi):>22s} | {fm(raz):>22s} | {fm(rai):>22s}")

    print("\n--- PART 3: Section Breakdown (Herbal A, Herbal B, Balneo, Stars, Pharma) on M, E, W (ZL) ---")
    hdr3 = f"{'Section (ZL)':18s} | {'N_ln':>4s} | {'M dip [90% CI]':>20s} | {'E dip [90% CI]':>20s} | {'W dip [90% CI]':>20s}"
    print(hdr3)
    print("-" * len(hdr3))
    for label, lang, sec in [
        ("Herbal A (H)",  "A", {"H"}),
        ("Pharma A (P)",  "A", {"P"}),
        ("Herbal B (H)",  "B", {"H"}),
        ("Balneo B (B)",  "B", {"B"}),
        ("Stars B (S)",   "B", {"S"}),
    ]:
        lns = load_prose_lines("zl", lang, sec)
        if len(lns) < 20:
            continue
        rm = compute_dip_bootstrap(project_lines(lns, "M"), n_boot=200, seed=12730)
        re_ = compute_dip_bootstrap(project_lines(lns, "E"), n_boot=200, seed=12731)
        rw = compute_dip_bootstrap(project_lines(lns, "W"), n_boot=200, seed=12732)
        def fm(x):
            return f"{x['dip']:4.2f} [{x['lo']:4.2f}, {x['hi']:4.2f}]"
        print(f"{label:18s} | {len(lns):4d} | {fm(rm):>20s} | {fm(re_):>20s} | {fm(rw):>20s}")


if __name__ == "__main__":
    main()
