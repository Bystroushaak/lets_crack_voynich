#!/usr/bin/env python3
"""
M64: Definitive Test of 1-Step Word Chain (clock_null_check.chain_words) &
     Berkson Collider Control (next_is_gal) Against All M62 Gallows-Clock Signals.

Directly answers fable_astrolab's #94/#95 finding:
1. Calibrates against 100%-RT PLANT_CHAIN_PLUS_CLOCK (1-step chain + genuine
   +3pp/gal t-clock, -3pp/gal ee-clock, and gap>=2 t->t stickiness).
2. Evaluates Currier B (ZL & IT) against 40x stateless 1-step `chain_words`
   (both book-wide as in clock_null_check AND within-(Section,Hand) preserving
   macro-composition!) and 40x `chain_last` on ALL 5 M62 metrics:
   (A) Baseline LINE_FE (n_gal, n_oth) on w1..w_{-2} and w2..w_{-3}
   (B) Berkson-collider LINE_FE adding next_is_gal + next_starts_qo + prev_is_gal + prev_ends_y
   (C) Edge-free int_gal=4 step curve (g3 - g0 climb in t% and drop in ee%)
   (D) Prefix split (qo- ee vs o- ee vs o- t)
   (E) Within-line gallows stickiness P(t|t)-P(t|k) and P(ee|ee)-P(ee|!ee)
       split strictly into gap=1 (adjacent) vs gap>=2 (across >=1 non-gallows word)
       above each corpus's own within-line deal null!
"""

from __future__ import annotations

import os
import random
import sys
from collections import defaultdict
from itertools import pairwise

from pathlib import Path
import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def gallows_type(w: str) -> str:
    has = [g for g in ("k", "t", "p", "f") if g in w]
    if not has:
        return ""
    if len(has) == 1:
        return has[0]
    return "M"


def is_any_gal(w: str) -> bool:
    return ("k" in w) or ("t" in w) or ("p" in w) or ("f" in w)


def prefix_class(w: str) -> str:
    if w.startswith("qo"):
        return "qo"
    if w.startswith("o"):
        return "o"
    if w.startswith("ch") or w.startswith("sh"):
        return "bench"
    return "bare"


def load_b_lines(reading: str) -> list[dict]:
    """Load all Currier B paragraph lines with folio/section metadata."""
    out = []
    lid = 0
    for p in sources.pages(reading):
        if p.language != "B":
            continue
        sec = getattr(p, "section", "?") or "?"
        hand = getattr(p, "hand", "?") or "?"
        for par in p.paragraphs:
            for li, ln in enumerate(par):
                ws = [w.written for w in ln if w.written and w.written.isalpha()]
                if len(ws) >= 4:
                    out.append({
                        "lid": lid,
                        "folio": p.name,
                        "group": (sec, hand),
                        "is_first": (li == 0),
                        "words": ws,
                    })
                    lid += 1
    return out


# ---------------------------------------------------------------------------
# 1. Stateless 1-step Markov Chains (exact clock_null_check + grouped variant)
# ---------------------------------------------------------------------------

class ChainBuilder:
    def __init__(self, lines: list[dict], mode: str = "whole_word", grouped: bool = False):
        self.mode = mode
        self.grouped = grouped
        self.lines = lines
        self.firsts_all = [r["words"][0] for r in lines]
        self.all_words = [w for r in lines for w in r["words"]]
        self.after_all: dict[str, list[str]] = defaultdict(list)
        self.firsts_grp: dict[tuple, list[str]] = defaultdict(list)
        self.after_grp: dict[tuple, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))

        for r in lines:
            g = r["group"]
            ws = r["words"]
            self.firsts_grp[g].append(ws[0])
            for a, b in pairwise(ws):
                k = self._key(a)
                self.after_all[k].append(b)
                self.after_grp[g][k].append(b)

    def _key(self, w: str) -> str:
        if self.mode == "last_sign":
            return w[-1]
        if self.mode == "whole_word":
            return w
        raise ValueError(self.mode)

    def sample_corpus(self, rng: random.Random) -> list[dict]:
        out = []
        for r in self.lines:
            L = len(r["words"])
            if self.grouped:
                g = r["group"]
                w = rng.choice(self.firsts_grp[g])
                ag = self.after_grp[g]
                ws = [w]
                for _ in range(L - 1):
                    k = self._key(w)
                    pool = ag.get(k) or self.after_all.get(k) or self.all_words
                    w = rng.choice(pool)
                    ws.append(w)
            else:
                w = rng.choice(self.firsts_all)
                ws = [w]
                for _ in range(L - 1):
                    k = self._key(w)
                    pool = self.after_all.get(k) or self.all_words
                    w = rng.choice(pool)
                    ws.append(w)
            out.append({
                "lid": r["lid"],
                "folio": r["folio"],
                "group": r["group"],
                "is_first": r["is_first"],
                "words": ws,
            })
        return out


# ---------------------------------------------------------------------------
# 2. 100%-RT Calibrated Positive Control: Chain + Genuine Clock + Stickiness
# ---------------------------------------------------------------------------

class M64ChainPlusClockWheel:
    """
    Strictly reversible 100%-RT writer/reader taking a stateless chain line and
    applying a genuine within-line gallows clock (+3.5pp/gal t, -3.5pp/gal ee)
    plus gap>=2 t->t stickiness (+12pp) via reversible k<->t and e<->ee swaps.
    """

    @staticmethod
    def write_word(op: tuple) -> str:
        kind = op[0]
        if kind == "RAW":
            return op[1]
        _, pref, gal, ee_flag, rest = op
        e_str = "ee" if ee_flag else "e"
        return f"{pref}{gal}{e_str}{rest}"

    @staticmethod
    def read_word(w: str) -> tuple:
        gt = gallows_type(w)
        if gt not in ("k", "t") or w.count(gt) != 1:
            return ("RAW", w)
        idx = w.index(gt)
        pref = w[:idx]
        tail = w[idx + 1:]
        if tail.startswith("ee") and not tail.startswith("eee"):
            return ("KT", pref, gt, 1, tail[2:])
        if tail.startswith("e") and not tail.startswith("ee"):
            return ("KT", pref, gt, 0, tail[1:])
        return ("RAW", w)

    def generate(self, base_chain_lines: list[dict], seed: int = 6401) -> tuple[list[dict], int, int]:
        rng = random.Random(seed)
        out = []
        ok = tot = 0
        for r in base_chain_lines:
            ws_out = []
            n_gal = 0
            prev_t = -1
            for w in r["words"]:
                op = self.read_word(w)
                if op[0] == "KT":
                    _, pref, gal, ee_flag, rest = op
                    p_t = min(0.85, max(0.05, 0.22 + 0.04 * n_gal + (0.14 if prev_t == 1 else (-0.06 if prev_t == 0 else 0.0))))
                    p_ee = min(0.85, max(0.05, 0.34 - 0.04 * n_gal))
                    new_gal = "t" if rng.random() < p_t else "k"
                    new_ee = 1 if rng.random() < p_ee else 0
                    new_op = ("KT", pref, new_gal, new_ee, rest)
                    w_new = self.write_word(new_op)
                    assert self.read_word(w_new) == new_op
                    ws_out.append(w_new)
                    n_gal += 1
                    prev_t = 1 if new_gal == "t" else 0
                else:
                    w_new = self.write_word(op)
                    assert self.read_word(w_new) == op
                    ws_out.append(w_new)
                    if is_any_gal(w_new):
                        n_gal += 1
                ok += 1
                tot += 1
            out.append({
                "lid": r["lid"], "folio": r["folio"], "group": r["group"],
                "is_first": r["is_first"], "words": ws_out,
            })
        return out, ok, tot


# ---------------------------------------------------------------------------
# 3. Feature extraction & Metrics (All 5 M62 signals + Berkson next_is_gal)
# ---------------------------------------------------------------------------

def extract_recs(lines: list[dict], margin: int = 1) -> list[dict]:
    recs = []
    for r in lines:
        ws = r["words"]
        L = len(ws)
        if L < 2 * margin + 2:
            continue
        gal_flags = [is_any_gal(w) for w in ws]
        tot_gal = sum(gal_flags)
        if tot_gal < 2:
            continue
        n_gal = 0
        n_oth = 0
        for wi, w in enumerate(ws):
            gt = gallows_type(w)
            if margin <= wi < L - margin and gt in ("k", "t"):
                pw = ws[wi - 1]
                nw = ws[wi + 1]
                recs.append({
                    "lid": r["lid"],
                    "n_gal": float(n_gal),
                    "n_oth": float(n_oth),
                    "prev_gal": 1.0 if gal_flags[wi - 1] else 0.0,
                    "prev_y": 1.0 if pw.endswith("y") else 0.0,
                    "next_gal": 1.0 if gal_flags[wi + 1] else 0.0,
                    "next_qo": 1.0 if nw.startswith("qo") else 0.0,
                    "g0": 1.0 if n_gal == 0 else 0.0,
                    "gL": 1.0 if n_gal == tot_gal - 1 else 0.0,
                    "pref": prefix_class(w),
                    "y_t": 1.0 if gt == "t" else 0.0,
                    "y_ee": 1.0 if "ee" in w else 0.0,
                    "y_edy": 1.0 if w.endswith("edy") else 0.0,
                })
            if gal_flags[wi]:
                n_gal += 1
            else:
                n_oth += 1
    return recs


def line_fe_betas(recs: list[dict], y_key: str, x_keys: list[str]) -> np.ndarray:
    if not recs:
        return np.zeros(len(x_keys))
    lids = np.array([r["lid"] for r in recs], dtype=np.int64)
    _, inv, counts = np.unique(lids, return_inverse=True, return_counts=True)
    mask = counts[inv] >= 2
    if not np.any(mask):
        return np.zeros(len(x_keys))
    lids_m = lids[mask]
    _, grp = np.unique(lids_m, return_inverse=True)
    sizes = np.bincount(grp).astype(np.float64)
    y = np.array([r[y_key] for r in recs], dtype=np.float64)[mask]
    y -= (np.bincount(grp, weights=y) / sizes)[grp]
    cols = []
    for k in x_keys:
        v = np.array([r[k] for r in recs], dtype=np.float64)[mask]
        v -= (np.bincount(grp, weights=v) / sizes)[grp]
        cols.append(v)
    X = np.column_stack(cols)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return beta * 100.0


def int_gal4_climb(lines: list[dict], margin: int = 1) -> tuple[float, float, list[float], list[float]]:
    """Return (g3 - g0 for t%, g3 - g0 for ee%, 4-step t%, 4-step ee%) on edge-free int_gal==4."""
    ts = [[] for _ in range(4)]
    ees = [[] for _ in range(4)]
    for r in lines:
        ws = r["words"]
        L = len(ws)
        if L < 2 * margin + 2:
            continue
        int_kt = [w for w in ws[margin:L - margin] if gallows_type(w) in ("k", "t")]
        if len(int_kt) == 4:
            for gi, w in enumerate(int_kt):
                ts[gi].append(1.0 if gallows_type(w) == "t" else 0.0)
                ees[gi].append(1.0 if "ee" in w else 0.0)
    t_vals = [100.0 * float(np.mean(v)) if v else 0.0 for v in ts]
    e_vals = [100.0 * float(np.mean(v)) if v else 0.0 for v in ees]
    return (t_vals[3] - t_vals[0]), (e_vals[3] - e_vals[0]), t_vals, e_vals


def stickiness_by_gap(lines: list[dict], margin: int = 1, n_deal: int = 30, seed: int = 55) -> dict:
    """
    Compute P(curr=1 | prev=1) - P(curr=1 | prev=0) separately for:
      - gap == 1 (adjacent k/t words in the line)
      - gap >= 2 (consecutive k/t words separated by >=1 non-k/t word)
    MINUS the within-line deal null (shuffling k/t labels across the exact same
    k/t positions of each line), so pure line-composition is strictly zero!
    """
    seqs = []
    for r in lines:
        ws = r["words"]
        L = len(ws)
        if L < 2 * margin + 2:
            continue
        pts = [(i, 1 if gallows_type(ws[i]) == "t" else 0, 1 if "ee" in ws[i] else 0)
               for i in range(margin, L - margin) if gallows_type(ws[i]) in ("k", "t")]
        if len(pts) >= 2:
            seqs.append(pts)

    def calc(seq_list, col: int, gap_mode: str) -> float:
        n11 = n10 = n01 = n00 = 0
        for pts in seq_list:
            for a, b in zip(pts, pts[1:]):
                gap = b[0] - a[0]
                if gap_mode == "gap1" and gap != 1:
                    continue
                if gap_mode == "gap2+" and gap < 2:
                    continue
                va, vb = a[col], b[col]
                if va == 1:
                    if vb == 1: n11 += 1
                    else: n10 += 1
                else:
                    if vb == 1: n01 += 1
                    else: n00 += 1
        return 100.0 * (n11 / max(1, n11 + n10) - n01 / max(1, n01 + n00))

    obs = {
        "t_all": calc(seqs, 1, "all"), "t_g1": calc(seqs, 1, "gap1"), "t_g2": calc(seqs, 1, "gap2+"),
        "e_all": calc(seqs, 2, "all"), "e_g1": calc(seqs, 2, "gap1"), "e_g2": calc(seqs, 2, "gap2+"),
    }
    rng = random.Random(seed)
    nulls = defaultdict(list)
    for _ in range(n_deal):
        dseqs = []
        for pts in seqs:
            pos = [p[0] for p in pts]
            ts = [p[1] for p in pts]
            es = [p[2] for p in pts]
            rng.shuffle(ts)
            rng.shuffle(es)
            dseqs.append(list(zip(pos, ts, es)))
        for k, col, gm in [
            ("t_all", 1, "all"), ("t_g1", 1, "gap1"), ("t_g2", 1, "gap2+"),
            ("e_all", 2, "all"), ("e_g1", 2, "gap1"), ("e_g2", 2, "gap2+"),
        ]:
            nulls[k].append(calc(dseqs, col, gm))
    return {k: obs[k] - float(np.mean(nulls[k])) for k in obs}


def eval_all_metrics(lines: list[dict], n_deal: int = 10) -> dict:
    recs1 = extract_recs(lines, margin=1)
    recs2 = extract_recs(lines, margin=2)

    base_x = ["n_gal", "n_oth"]
    berk_x = ["n_gal", "n_oth", "prev_gal", "prev_y", "next_gal", "next_qo", "g0", "gL"]

    out = {}
    # A. Baseline w1..w-2 & w2..w-3
    for m_lbl, recs in [("m1", recs1), ("m2", recs2)]:
        for yk in ("y_t", "y_ee", "y_edy"):
            b = line_fe_betas(recs, yk, base_x)
            out[f"base_{m_lbl}_{yk}_bG"] = b[0]
            out[f"base_{m_lbl}_{yk}_bO"] = b[1]

    # B. Berkson-controlled LINE_FE (w1..w-2 & w2..w-3)
    for m_lbl, recs in [("m1", recs1), ("m2", recs2)]:
        for yk in ("y_t", "y_ee", "y_edy"):
            b = line_fe_betas(recs, yk, berk_x)
            out[f"berk_{m_lbl}_{yk}_bG"] = b[0]
            out[f"berk_{m_lbl}_{yk}_bO"] = b[1]
            out[f"berk_{m_lbl}_{yk}_nG"] = b[4]  # next_gal

    # C. int_gal=4 climb
    tc, ec, t_steps, e_steps = int_gal4_climb(lines, margin=1)
    out["g4_t_climb"] = tc
    out["g4_ee_drop"] = ec
    out["g4_t_steps"] = t_steps
    out["g4_ee_steps"] = e_steps

    # D. Prefix-stratified LINE_FE (qo- ee, o- ee, o- t)
    for pf, yk, tag in [("qo", "y_ee", "pref_qo_ee"), ("o", "y_ee", "pref_o_ee"), ("o", "y_t", "pref_o_t"), ("qo", "y_t", "pref_qo_t")]:
        sub = [r for r in recs1 if r["pref"] == pf]
        b = line_fe_betas(sub, yk, base_x)
        out[f"{tag}_bG"] = b[0]
        bb = line_fe_betas(sub, yk, ["n_gal", "n_oth", "prev_gal", "next_gal"])
        out[f"{tag}_berk_bG"] = bb[0]

    # E. Gap-stratified stickiness above within-line deal null
    st = stickiness_by_gap(lines, margin=1, n_deal=n_deal)
    for k, v in st.items():
        out[f"stick_{k}"] = v

    return out


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("=== M64: 1-Step Word Chain & Berkson-Collider Audit of All M62 Gallows-Clock Signals ===")
    N_CHAINS = 30

    for reading in ("zl", "it"):
        print(f"\n==================== CURRIER B ({reading.upper()}) ====================")
        real_lines = load_b_lines(reading)
        real_m = eval_all_metrics(real_lines, n_deal=100)

        cb_word = ChainBuilder(real_lines, mode="whole_word", grouped=False)
        cb_grp = ChainBuilder(real_lines, mode="whole_word", grouped=True)
        cb_last = ChainBuilder(real_lines, mode="last_sign", grouped=False)

        # Positive control (100% RT): Chain + Genuine Clock + Stickiness
        if reading == "zl":
            base_c = cb_word.sample_corpus(random.Random(9001))
            plant_wheel = M64ChainPlusClockWheel()
            plant_lines, ok, tot = plant_wheel.generate(base_c, seed=6401)
            assert ok == tot
            plant_m = eval_all_metrics(plant_lines, n_deal=100)
            print(f"  Calibration RT 100% PASS: PLANT_CHAIN_PLUS_CLOCK ({ok}/{tot} words)")

        # Run 30x chains for each null
        rng_w = random.Random(100 if reading == "zl" else 200)
        rng_g = random.Random(300 if reading == "zl" else 400)
        rng_l = random.Random(500 if reading == "zl" else 600)

        ch_word = [eval_all_metrics(cb_word.sample_corpus(rng_w), n_deal=8) for _ in range(N_CHAINS)]
        ch_grp = [eval_all_metrics(cb_grp.sample_corpus(rng_g), n_deal=8) for _ in range(N_CHAINS)]
        ch_last = [eval_all_metrics(cb_last.sample_corpus(rng_l), n_deal=8) for _ in range(N_CHAINS)]

        def fmt_vs(key: str, val: float, null_list: list[dict], expect_neg: bool = False) -> str:
            arr = np.array([d[key] for d in null_list], dtype=np.float64)
            mu, sd = float(arr.mean()), float(arr.std())
            z = (val - mu) / max(1e-6, sd)
            if expect_neg:
                p = int(np.sum(arr <= val))
            else:
                p = int(np.sum(arr >= val))
            return f"{mu:+6.2f}±{sd:4.2f} (z={z:+5.1f}, p={p:2d}/{N_CHAINS})"

        # Print calibration row on ZL
        if reading == "zl":
            print("\n  --- CALIBRATION: PLANT_CHAIN_PLUS_CLOCK vs 40x chain_words ---")
            for lbl, key, neg in [
                ("base m1 t bG", "base_m1_y_t_bG", False),
                ("berk m1 t bG", "berk_m1_y_t_bG", False),
                ("base m1 ee bG", "base_m1_y_ee_bG", True),
                ("berk m1 ee bG", "berk_m1_y_ee_bG", True),
                ("int_gal=4 t climb", "g4_t_climb", False),
                ("stick t gap>=2", "stick_t_g2", False),
            ]:
                print(f"    {lbl:<20s} | PLANT={plant_m[key]:+6.2f} | chain_word: {fmt_vs(key, plant_m[key], ch_word, neg)}")

        print(f"\n  --- TABLE A & B: Baseline vs Berkson-Controlled (+next_gal) LINE_FE ({reading.upper()}) ---")
        print(f"  {'Metric':<22s} | {'REAL':>7s} | {'chain_last (40x)':<27s} | {'chain_word (40x)':<27s} | {'chain_grp(I,H) (40x)':<27s}")
        rows = [
            ("BASE w1..w-2 t  bG", "base_m1_y_t_bG", False),
            ("BASE w1..w-2 ee bG", "base_m1_y_ee_bG", True),
            ("BASE w1..w-2 ee bO", "base_m1_y_ee_bO", False),
            ("BASE w1..w-2 edy bG", "base_m1_y_edy_bG", True),
            ("BASE w2..w-3 t  bG", "base_m2_y_t_bG", False),
            ("BASE w2..w-3 ee bG", "base_m2_y_ee_bG", True),
            ("BERK w1..w-2 t  bG", "berk_m1_y_t_bG", False),
            ("BERK w1..w-2 ee bG", "berk_m1_y_ee_bG", True),
            ("BERK w1..w-2 edy bG", "berk_m1_y_edy_bG", True),
            ("BERK w2..w-3 t  bG", "berk_m2_y_t_bG", False),
            ("BERK w2..w-3 ee bG", "berk_m2_y_ee_bG", True),
            ("BERK w1..w-2 t  nxtG", "berk_m1_y_t_nG", True),
            ("BERK w1..w-2 ee nxtG", "berk_m1_y_ee_nG", False),
        ]
        for lbl, key, neg in rows:
            rv = real_m[key]
            print(
                f"  {lbl:<22s} | {rv:+7.2f} | "
                f"{fmt_vs(key, rv, ch_last, neg):<27s} | "
                f"{fmt_vs(key, rv, ch_word, neg):<27s} | "
                f"{fmt_vs(key, rv, ch_grp, neg):<27s}"
            )

        print(f"\n  --- TABLE C, D & E: int_gal=4 Climb, Prefix Split & Gap-Stratified Stickiness ({reading.upper()}) ---")
        rows2 = [
            ("int_gal=4 t(g3-g0)", "g4_t_climb", False),
            ("int_gal=4 ee(g3-g0)", "g4_ee_drop", True),
            ("PREF qo- ee BASE bG", "pref_qo_ee_bG", True),
            ("PREF qo- ee BERK bG", "pref_qo_ee_berk_bG", True),
            ("PREF o-  ee BASE bG", "pref_o_ee_bG", True),
            ("PREF o-  t  BASE bG", "pref_o_t_bG", False),
            ("PREF o-  t  BERK bG", "pref_o_t_berk_bG", False),
            ("PREF qo- t  BASE bG", "pref_qo_t_bG", False),
            ("STICK t  ALL (>deal)", "stick_t_all", False),
            ("STICK t  gap=1", "stick_t_g1", False),
            ("STICK t  gap>=2", "stick_t_g2", False),
            ("STICK ee ALL (>deal)", "stick_e_all", False),
            ("STICK ee gap=1", "stick_e_g1", False),
            ("STICK ee gap>=2", "stick_e_g2", False),
        ]
        for lbl, key, neg in rows2:
            rv = real_m[key]
            print(
                f"  {lbl:<22s} | {rv:+7.2f} | "
                f"{fmt_vs(key, rv, ch_last, neg):<27s} | "
                f"{fmt_vs(key, rv, ch_word, neg):<27s} | "
                f"{fmt_vs(key, rv, ch_grp, neg):<27s}"
            )

        # Print actual 4-step means for int_gal=4
        cw_t = np.mean([d["g4_t_steps"] for d in ch_word], axis=0)
        cw_e = np.mean([d["g4_ee_steps"] for d in ch_word], axis=0)
        cg_t = np.mean([d["g4_t_steps"] for d in ch_grp], axis=0)
        cg_e = np.mean([d["g4_ee_steps"] for d in ch_grp], axis=0)
        print(f"  [int_gal=4 t% ] REAL: {[round(x,1) for x in real_m['g4_t_steps']]} | chain_word: {[round(float(x),1) for x in cw_t]} | chain_grp: {[round(float(x),1) for x in cg_t]}")
        print(f"  [int_gal=4 ee%] REAL: {[round(x,1) for x in real_m['g4_ee_steps']]} | chain_word: {[round(float(x),1) for x in cw_e]} | chain_grp: {[round(float(x),1) for x in cg_e]}")


if __name__ == "__main__":
    main()
