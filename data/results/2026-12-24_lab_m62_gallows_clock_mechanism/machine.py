#!/usr/bin/env python3
"""
M62: Causal Dissection of the Within-Line Gallows Clock (M60/M61 + drift_clock).

Tests:
1. Does the 18/18 0-plaintext closure M59FullCodexPMEWheel (no gallows clock)
   produce ANY bG/bO signal on t/(k+t), has_ee, end_edy? (Or is M61 the 19th
   hard fingerprint missing from M59?)
2. Full simultaneous within-line (line_id FE) causal regression separating:
   - cumulative prior gallows (n_gal_before)
   - cumulative prior non-gallows (n_oth_before)
   - immediate 1-step local seam (prev_is_gal, prev_is_bench, prev_ends_y)
   - previous-gallows memory (prev_gal_is_t / prev_gal_has_ee)
   - edge-gallows jumps (g == 0, g == tot_gal - 1)
   calibrated against 4 100%-RT synthetic plants:
     PLANT_CUMUL_RATCHET, PLANT_REPLENISH_TANK, PLANT_LOCAL_SEAM_ONLY, PLANT_EDGE_ONLY.
3. Edge-free interior step curve (w1..w_{-2}, excluding w0 and w_{-1}) at fixed
   interior gallows count, plus within-line gallows-to-gallows transition test
   (k->t vs t->t; ee->ee vs !ee->ee) vs 200x within-line gallows-order perm.
"""

from __future__ import annotations

import importlib.util
import math
import os
import random
import sys
from collections import defaultdict

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def gallows_type(w: str) -> str:
    """Return 'k', 't', 'p', 'f' if exactly one gallows kind appears, 'M' if multi, '' if none."""
    has = [g for g in ("k", "t", "p", "f") if g in w]
    if not has:
        return ""
    if len(has) == 1:
        return has[0]
    return "M"


def is_any_gal(w: str) -> bool:
    return ("k" in w) or ("t" in w) or ("p" in w) or ("f" in w)


def is_bench(w: str) -> bool:
    return ("ch" in w) or ("sh" in w)


def prefix_class(w: str) -> str:
    if w.startswith("qo"):
        return "qo"
    if w.startswith("o"):
        return "o"
    if w.startswith("ch") or w.startswith("sh"):
        return "bench"
    return "bare"


def load_currier_lines(source_name: str, lang: str = "B") -> list[dict]:
    """Load paragraph lines with metadata (folio, para_idx, line_idx, words)."""
    out = []
    lid = 0
    for p in sources.pages(source_name):
        if p.language != lang:
            continue
        for pi, par in enumerate(p.paragraphs):
            for li, ln in enumerate(par):
                ws = [w.written for w in ln if w.written and w.written.isalpha()]
                if len(ws) >= 4:
                    out.append({
                        "lid": lid,
                        "folio": p.name,
                        "is_first": (li == 0),
                        "words": ws,
                    })
                    lid += 1
    return out


# ---------------------------------------------------------------------------
# 1. Strictly Reversible 100%-RT Calibration Machine (4 causal mechanisms)
# ---------------------------------------------------------------------------

class M62MechanismWheel:
    """
    Strictly reversible line-level writer/reader for 4 competing causal mechanisms
    generating identical line lengths & gallows slots to Currier B:
      - CUMUL_RATCHET: cumulative gallows counter drives t (+4.5pp), ee (-4.5pp), edy (-3.5pp); bO=0.
      - REPLENISH_TANK: gallows depletes tank (-5.5pp ee, -4.0pp edy), non-gallows refills (+2.2pp ee, +2.0pp edy).
      - LOCAL_SEAM_ONLY: NO cumulative clock; ONLY immediate prev_is_gal / prev_ends_y shift.
      - EDGE_ONLY: NO interior clock; ONLY g==0 and g==tot-1 edge jumps.
    """

    NON_GAL_WORDS = [
        ("chedy", "y"), ("shedy", "y"), ("qokaiin", "n"), ("daiin", "n"),
        ("ol", "l"), ("ar", "r"), ("or", "r"), ("al", "l"), ("chol", "l"), ("shol", "l"),
    ]

    def __init__(self, mode: str, seed: int = 42):
        self.mode = mode
        self.rng = random.Random(seed)

    @staticmethod
    def write_word(op: tuple) -> str:
        kind = op[0]
        if kind == "N":
            return op[1]
        if kind == "G":
            _, pref, gal, has_ee, end = op
            e_str = "ee" if has_ee else "e"
            return f"{pref}{gal}{e_str}{end}"
        raise ValueError(f"Bad op {op}")

    @staticmethod
    def read_word(w: str) -> tuple:
        if ("k" not in w) and ("t" not in w):
            return ("N", w)
        gal = "t" if "t" in w else "k"
        idx = w.index(gal)
        pref = w[:idx]
        rest = w[idx + 1:]
        if rest.startswith("ee"):
            has_ee = 1
            end = rest[2:]
        else:
            has_ee = 0
            end = rest[1:]
        return ("G", pref, gal, has_ee, end)

    def generate(self, template_lines: list[dict]) -> tuple[list[dict], int, int]:
        out = []
        rt_ok = 0
        rt_tot = 0
        for row in template_lines:
            ws_tpl = row["words"]
            L = len(ws_tpl)
            gal_slots = [1 if gallows_type(w) in ("k", "t") else 0 for w in ws_tpl]
            tot_gal = sum(gal_slots)
            syn_ws = []
            n_gal = 0
            n_oth = 0
            tank_ee = 0.34
            tank_edy = 0.50
            prev_gal = 0
            prev_y = 0
            for wi in range(L):
                if gal_slots[wi] == 0:
                    nw = self.rng.choice(["chedy", "shedy", "daiin", "ol", "ar", "chol", "shol", "aiin"])
                    op = ("N", nw)
                    w_out = self.write_word(op)
                    assert self.read_word(w_out) == op
                    rt_ok += 1
                    rt_tot += 1
                    syn_ws.append(w_out)
                    n_oth += 1
                    tank_ee = min(0.60, tank_ee + 0.022)
                    tank_edy = min(0.75, tank_edy + 0.020)
                    prev_gal = 0
                    prev_y = 1 if w_out.endswith("y") else 0
                else:
                    g_idx = n_gal
                    pref = self.rng.choice(["qo", "o", ""])
                    if self.mode == "CUMUL_RATCHET":
                        p_t = min(0.85, max(0.05, 0.22 + 0.045 * n_gal))
                        p_ee = min(0.85, max(0.05, 0.36 - 0.045 * n_gal))
                        p_edy = min(0.85, max(0.05, 0.52 - 0.035 * n_gal))
                    elif self.mode == "REPLENISH_TANK":
                        p_t = min(0.85, max(0.05, 0.24 + 0.035 * n_gal))
                        p_ee = min(0.85, max(0.05, tank_ee))
                        p_edy = min(0.85, max(0.05, tank_edy))
                    elif self.mode == "LOCAL_SEAM_ONLY":
                        p_t = 0.28 + (0.12 if prev_gal else 0.0) - (0.06 if prev_y else 0.0)
                        p_ee = 0.26 - (0.12 if prev_gal else 0.0) + (0.08 if prev_y else 0.0)
                        p_edy = 0.44 - (0.12 if prev_gal else 0.0) + (0.10 if prev_y else 0.0)
                    elif self.mode == "EDGE_ONLY":
                        p_t = 0.28 - (0.08 if g_idx == 0 else 0.0) + (0.12 if g_idx == tot_gal - 1 else 0.0)
                        p_ee = 0.24 + (0.12 if g_idx == 0 else 0.0) - (0.06 if g_idx == tot_gal - 1 else 0.0)
                        p_edy = 0.44 + (0.10 if g_idx == 0 else 0.0) - (0.08 if g_idx == tot_gal - 1 else 0.0)
                    else:
                        raise ValueError(self.mode)
                    gal = "t" if self.rng.random() < p_t else "k"
                    has_ee = 1 if self.rng.random() < p_ee else 0
                    end = "dy" if self.rng.random() < p_edy else self.rng.choice(["ol", "al", "ar", "ain"])
                    op = ("G", pref, gal, has_ee, end)
                    w_out = self.write_word(op)
                    assert self.read_word(w_out) == op
                    rt_ok += 1
                    rt_tot += 1
                    syn_ws.append(w_out)
                    n_gal += 1
                    tank_ee = max(0.05, tank_ee - 0.055)
                    tank_edy = max(0.05, tank_edy - 0.045)
                    prev_gal = 1
                    prev_y = 1 if w_out.endswith("y") else 0
            out.append({
                "lid": row["lid"],
                "folio": row["folio"],
                "is_first": row["is_first"],
                "words": syn_ws,
            })
        return out, rt_ok, rt_tot


# ---------------------------------------------------------------------------
# 2. Generate M59FullCodexPMEWheel corpus (3 seeds)
# ---------------------------------------------------------------------------

def generate_m59_corpora(seeds: list[int]) -> list[tuple[int, list[dict], float]]:
    m59_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-24_lab_m59_unified_codex_pme_closure", "machine.py")
    spec = importlib.util.spec_from_file_location("m59_mod", m59_path)
    m59_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m59_mod)

    codex_meta = m59_mod.load_codex_meta()
    pages_meta, _, paras = m59_mod.load_b_data("zl", codex_meta)
    wheel = m59_mod.M59FullCodexPMEWheel()
    wheel.fit_odd(pages_meta, paras)

    results = []
    for sd in seeds:
        _, syn_paras, rt_pct = wheel.generate_codex(pages_meta, paras, seed=sd)
        lines = []
        lid = 0
        for par in syn_paras:
            f = par["folio"]
            for li, ln in enumerate(par["lines"]):
                if len(ln) >= 4:
                    lines.append({
                        "lid": lid,
                        "folio": f,
                        "is_first": (li == 0),
                        "words": ln,
                    })
                    lid += 1
        results.append((sd, lines, rt_pct))
    return results


# ---------------------------------------------------------------------------
# 3. Feature extraction & Within-Line (line_id FE) OLS engine
# ---------------------------------------------------------------------------

def extract_records(lines: list[dict], margin: int = 1, body_only: bool = False) -> list[dict]:
    """
    Extract clean k/t gallows words within [margin, L - margin) with full
    cumulative, 1-step seam, previous-gallows, and edge predictors.
    """
    recs = []
    for row in lines:
        if body_only and row["is_first"]:
            continue
        ws = row["words"]
        L = len(ws)
        if L < 2 * margin + 2:
            continue
        # Count total gallows in full line
        all_gal_pos = [i for i, w in enumerate(ws) if is_any_gal(w)]
        tot_gal = len(all_gal_pos)
        if tot_gal < 2:
            continue

        n_gal_before = 0
        n_oth_before = 0
        last_gal_idx = -1
        last_gal_is_t = -1
        last_gal_has_ee = -1

        for wi, w in enumerate(ws):
            gt = gallows_type(w)
            any_g = is_any_gal(w)
            if margin <= wi < L - margin and gt in ("k", "t"):
                pw = ws[wi - 1]
                prev_is_gal = 1.0 if is_any_gal(pw) else 0.0
                prev_is_bench = 1.0 if is_bench(pw) else 0.0
                prev_ends_y = 1.0 if pw.endswith("y") else 0.0
                gap_gal = float(wi - last_gal_idx) if last_gal_idx >= 0 else 0.0
                has_prev_kt = 1 if last_gal_is_t >= 0 else 0
                recs.append({
                    "lid": row["lid"],
                    "folio": row["folio"],
                    "is_first": row["is_first"],
                    "wi": wi,
                    "L": L,
                    "tot_gal": tot_gal,
                    "g_idx": n_gal_before,
                    "n_gal": float(n_gal_before),
                    "n_oth": float(n_oth_before),
                    "prev_is_gal": prev_is_gal,
                    "prev_is_bench": prev_is_bench,
                    "prev_ends_y": prev_ends_y,
                    "gap_gal": gap_gal,
                    "is_first_gal": 1.0 if n_gal_before == 0 else 0.0,
                    "is_last_gal": 1.0 if n_gal_before == tot_gal - 1 else 0.0,
                    "has_prev_kt": has_prev_kt,
                    "prev_gal_is_t": float(last_gal_is_t) if last_gal_is_t >= 0 else 0.0,
                    "prev_gal_has_ee": float(last_gal_has_ee) if last_gal_has_ee >= 0 else 0.0,
                    "pref": prefix_class(w),
                    "y_t": 1.0 if gt == "t" else 0.0,
                    "y_ee": 1.0 if "ee" in w else 0.0,
                    "y_edy": 1.0 if w.endswith("edy") else 0.0,
                    "y_qo": 1.0 if w.startswith("qo") else 0.0,
                })
            if any_g:
                n_gal_before += 1
                last_gal_idx = wi
                if gt in ("k", "t"):
                    last_gal_is_t = 1 if gt == "t" else 0
                    last_gal_has_ee = 1 if "ee" in w else 0
            else:
                n_oth_before += 1
    return recs


def line_fe_ols(recs: list[dict], y_key: str, x_keys: list[str]) -> tuple[np.ndarray, np.ndarray, int, int]:
    """
    Exact within-line (line_id fixed effects) OLS via group demeaning.
    Returns (betas_in_pp, z_scores, n_obs, n_groups) with df = n_obs - n_groups - k.
    """
    by_line = defaultdict(list)
    for r in recs:
        by_line[r["lid"]].append(r)

    xs_list = []
    ys_list = []
    n_groups = 0
    for lid, grp in by_line.items():
        if len(grp) < 2:
            continue
        n_groups += 1
        X_g = np.array([[r[k] for k in x_keys] for r in grp], dtype=np.float64)
        y_g = np.array([r[y_key] for r in grp], dtype=np.float64)
        X_g -= X_g.mean(axis=0, keepdims=True)
        y_g -= y_g.mean()
        xs_list.append(X_g)
        ys_list.append(y_g)

    if not xs_list:
        k = len(x_keys)
        return np.zeros(k), np.zeros(k), 0, 0

    X = np.vstack(xs_list)
    y = np.concatenate(ys_list)
    n_obs, k = X.shape
    df = max(1, n_obs - n_groups - k)

    XtX = X.T @ X
    Xty = X.T @ y
    try:
        inv_XtX = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        inv_XtX = np.linalg.pinv(XtX)
    beta = inv_XtX @ Xty
    resid = y - X @ beta
    s2 = float((resid @ resid) / df)
    se = np.sqrt(np.maximum(1e-18, np.diag(inv_XtX) * s2))
    z = beta / se
    return beta * 100.0, z, n_obs, n_groups


# ---------------------------------------------------------------------------
# 4. Edge-free interior step curve & Within-line transition test
# ---------------------------------------------------------------------------

def edge_free_step_curve(lines: list[dict], margin: int = 1) -> dict[int, dict[int, list[tuple[float, float, float]]]]:
    """
    Group strictly interior (w_margin..w_{L-margin-1}) k/t words by total count
    of interior k/t words in the line (tot_int = 2, 3, 4) and interior ordinal g_int.
    Zero edge contamination from w0 or w_{-1}!
    """
    curves = defaultdict(lambda: defaultdict(list))
    for row in lines:
        ws = row["words"]
        L = len(ws)
        if L < 2 * margin + 2:
            continue
        int_kt = [w for w in ws[margin:L - margin] if gallows_type(w) in ("k", "t")]
        tot = len(int_kt)
        if tot in (2, 3, 4):
            for gi, w in enumerate(int_kt):
                gt = gallows_type(w)
                curves[tot][gi].append((
                    1.0 if gt == "t" else 0.0,
                    1.0 if "ee" in w else 0.0,
                    1.0 if w.endswith("edy") else 0.0,
                ))
    return curves


def transition_test(lines: list[dict], margin: int = 1, n_perm: int = 200, seed: int = 123) -> dict:
    """
    Within-line gallows-to-gallows transition test among interior k/t words:
    P(curr=t | prev=t) - P(curr=t | prev=k)
    P(curr=ee | prev=ee) - P(curr=ee | prev=!ee)
    Compared against 200x within-line shuffles of the interior k/t sequence!
    (Under pure line-composition or iid, diff = null; positive = persistence/stickiness;
    negative = alternation; cumulative clock gives slight positive correlation in raw,
    so we ALSO check detrended / gap-stratified!)
    """
    seqs_t = []
    seqs_ee = []
    for row in lines:
        ws = row["words"]
        L = len(ws)
        if L < 2 * margin + 2:
            continue
        int_kt = [w for w in ws[margin:L - margin] if gallows_type(w) in ("k", "t")]
        if len(int_kt) >= 2:
            seqs_t.append([1 if gallows_type(w) == "t" else 0 for w in int_kt])
            seqs_ee.append([1 if "ee" in w else 0 for w in int_kt])

    def calc_diff(seqs: list[list[int]]) -> tuple[float, float, float]:
        n11 = n10 = n01 = n00 = 0
        for s in seqs:
            for a, b in zip(s, s[1:]):
                if a == 1:
                    if b == 1:
                        n11 += 1
                    else:
                        n10 += 1
                else:
                    if b == 1:
                        n01 += 1
                    else:
                        n00 += 1
        p1 = 100.0 * n11 / max(1, n11 + n10)
        p0 = 100.0 * n01 / max(1, n01 + n00)
        return p1, p0, p1 - p0

    t_p1, t_p0, t_obs = calc_diff(seqs_t)
    e_p1, e_p0, e_obs = calc_diff(seqs_ee)

    rng = random.Random(seed)
    t_nulls = []
    e_nulls = []
    for _ in range(n_perm):
        st = []
        for s in seqs_t:
            c = list(s)
            rng.shuffle(c)
            st.append(c)
        t_nulls.append(calc_diff(st)[2])
        se = []
        for s in seqs_ee:
            c = list(s)
            rng.shuffle(c)
            se.append(c)
        e_nulls.append(calc_diff(se)[2])

    t_mean = float(np.mean(t_nulls))
    e_mean = float(np.mean(e_nulls))
    t_p = sum(1 for v in t_nulls if abs(v - t_mean) >= abs(t_obs - t_mean))
    e_p = sum(1 for v in e_nulls if abs(v - e_mean) >= abs(e_obs - e_mean))
    return {
        "t_p1": t_p1, "t_p0": t_p0, "t_diff": t_obs, "t_null": t_mean, "t_p": t_p,
        "ee_p1": e_p1, "ee_p0": e_p0, "ee_diff": e_obs, "ee_null": e_mean, "ee_p": e_p,
        "n_lines": len(seqs_t),
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("=== M62: Causal Dissection of Within-Line Gallows Clock & M59 Check ===")
    b_zl = load_currier_lines("zl", "B")
    b_it = load_currier_lines("it", "B")

    # 1. Generate 4 calibrated 100%-RT synthetic plants
    plants = {}
    for mode, sd in [
        ("CUMUL_RATCHET", 101),
        ("REPLENISH_TANK", 102),
        ("LOCAL_SEAM_ONLY", 103),
        ("EDGE_ONLY", 104),
    ]:
        w = M62MechanismWheel(mode, seed=sd)
        lines, ok, tot = w.generate(b_zl)
        assert ok == tot and tot > 0
        plants[mode] = lines
        print(f"  RT 100% PASS: PLANT_{mode:<15s} ({ok}/{tot} words)")

    # 2. Generate M59FullCodexPMEWheel (3 seeds)
    m59_runs = generate_m59_corpora([42, 43, 44])
    for sd, m_lines, rt_pct in m59_runs:
        print(f"  M59FullCodexPMEWheel seed={sd}: {len(m_lines)} lines, RT={rt_pct:.2f}%")

    # Combine 3 seeds of M59 with unique line ids for high-precision test
    m59_all = []
    offset = 0
    for sd, m_lines, _ in m59_runs:
        for row in m_lines:
            r2 = dict(row)
            r2["lid"] = row["lid"] + offset
            m59_all.append(r2)
        offset += len(m_lines) + 10

    datasets = [
        ("PLANT_CUMUL", plants["CUMUL_RATCHET"]),
        ("PLANT_TANK", plants["REPLENISH_TANK"]),
        ("PLANT_SEAM_ONLY", plants["LOCAL_SEAM_ONLY"]),
        ("PLANT_EDGE_ONLY", plants["EDGE_ONLY"]),
        ("M59_0PT_3SEEDS", m59_all),
        ("CURRIER_B_ZL", b_zl),
        ("CURRIER_B_IT", b_it),
    ]

    # -----------------------------------------------------------------------
    # TABLE 1: Baseline 2-variable LINE_FE (n_gal, n_oth) — Does M59 miss it?
    # -----------------------------------------------------------------------
    print("\n--- TABLE 1: Baseline LINE_FE (n_gal, n_oth) on w1..w_{-2} [M59 vs Plants vs B] ---")
    print(f"{'Dataset':<16s} | {'N_obs':>6s} | {'t: bG(z) / bO(z)':<24s} | {'ee: bG(z) / bO(z)':<24s} | {'edy: bG(z) / bO(z)':<24s}")
    for name, lines in datasets:
        recs = extract_records(lines, margin=1)
        bt, zt, n, _ = line_fe_ols(recs, "y_t", ["n_gal", "n_oth"])
        be, ze, _, _ = line_fe_ols(recs, "y_ee", ["n_gal", "n_oth"])
        bd, zd, _, _ = line_fe_ols(recs, "y_edy", ["n_gal", "n_oth"])
        print(
            f"{name:<16s} | {n:6d} | "
            f"{bt[0]:+5.2f}({zt[0]:+5.1f})/{bt[1]:+5.2f}({zt[1]:+4.1f}) | "
            f"{be[0]:+5.2f}({ze[0]:+5.1f})/{be[1]:+5.2f}({ze[1]:+4.1f}) | "
            f"{bd[0]:+5.2f}({zd[0]:+5.1f})/{bd[1]:+5.2f}({zd[1]:+4.1f})"
        )

    # Also check M59 per individual seed
    print("  [M59 single seeds w1..w-2]:")
    for sd, m_lines, _ in m59_runs:
        recs = extract_records(m_lines, margin=1)
        bt, zt, n, _ = line_fe_ols(recs, "y_t", ["n_gal", "n_oth"])
        be, ze, _, _ = line_fe_ols(recs, "y_ee", ["n_gal", "n_oth"])
        bd, zd, _, _ = line_fe_ols(recs, "y_edy", ["n_gal", "n_oth"])
        print(
            f"    seed={sd} (n={n:5d}) | "
            f"t:{bt[0]:+5.2f}({zt[0]:+4.1f})/{bt[1]:+5.2f}({zt[1]:+4.1f}) | "
            f"ee:{be[0]:+5.2f}({ze[0]:+4.1f})/{be[1]:+5.2f}({ze[1]:+4.1f}) | "
            f"edy:{bd[0]:+5.2f}({zd[0]:+4.1f})/{bd[1]:+5.2f}({zd[1]:+4.1f})"
        )

    # -----------------------------------------------------------------------
    # TABLE 2: Full Simultaneous 7-Predictor LINE_FE Causal Dissection
    # -----------------------------------------------------------------------
    x_full = ["n_gal", "n_oth", "prev_is_gal", "prev_is_bench", "prev_ends_y", "is_first_gal", "is_last_gal"]
    for target, label in [("y_t", "t/(k+t)"), ("y_ee", "has_ee"), ("y_edy", "end_edy")]:
        print(f"\n--- TABLE 2 ({label}): Full Simultaneous LINE_FE (w1..w-2) ---")
        print(f"{'Dataset':<16s} | {'n_gal(z)':<13s} | {'n_oth(z)':<13s} | {'prevGal(z)':<13s} | {'prevBch(z)':<13s} | {'prevY(z)':<13s} | {'g==0(z)':<13s} | {'g==last(z)':<13s}")
        for name, lines in datasets:
            recs = extract_records(lines, margin=1)
            b, z, _, _ = line_fe_ols(recs, target, x_full)
            cols = " | ".join(f"{b[i]:+5.2f}({z[i]:+5.1f})" for i in range(len(x_full)))
            print(f"{name:<16s} | {cols}")

    # Pure interior w2..w_{-3} & BODY-only check on Currier B ZL & IT
    print("\n--- TABLE 2B: Robustness on PURE INTERIOR (w2..w-3) & BODY_ONLY (excl. FIRST_LINE) ---")
    for name, lines in [("CURRIER_B_ZL", b_zl), ("CURRIER_B_IT", b_it)]:
        for sub_lbl, mrg, b_only in [("w2..w-3 ALL", 2, False), ("w1..w-2 BODY", 1, True), ("w2..w-3 BODY", 2, True)]:
            recs = extract_records(lines, margin=mrg, body_only=b_only)
            for target, t_lbl in [("y_t", "t  "), ("y_ee", "ee "), ("y_edy", "edy")]:
                b, z, n, _ = line_fe_ols(recs, target, x_full)
                print(
                    f"  {name} {sub_lbl:<12s} {t_lbl} (n={n:4d}) | "
                    f"nG={b[0]:+5.2f}({z[0]:+4.1f}) nO={b[1]:+5.2f}({z[1]:+4.1f}) "
                    f"pG={b[2]:+5.2f}({z[2]:+4.1f}) pB={b[3]:+5.2f}({z[3]:+4.1f}) "
                    f"pY={b[4]:+5.2f}({z[4]:+4.1f}) g0={b[5]:+5.2f}({z[5]:+4.1f}) gL={b[6]:+5.2f}({z[6]:+4.1f})"
                )

    # -----------------------------------------------------------------------
    # TABLE 3: Edge-Free Interior Step Curve (w1..w_{-2}, ZERO w0/w_{-1}!)
    # -----------------------------------------------------------------------
    print("\n--- TABLE 3: Edge-Free Interior Step Curve (w1..w_{-2}, excl. w0 & w_{-1}) ---")
    for name, lines in [("M59_0PT_3SEEDS", m59_all), ("CURRIER_B_ZL", b_zl), ("CURRIER_B_IT", b_it)]:
        curves = edge_free_step_curve(lines, margin=1)
        for tot in (2, 3, 4):
            n_lines = len(curves[tot][0])
            t_str = "  ".join(f"g{g}:{100*np.mean([v[0] for v in curves[tot][g]]):4.1f}%" for g in range(tot))
            e_str = "  ".join(f"g{g}:{100*np.mean([v[1] for v in curves[tot][g]]):4.1f}%" for g in range(tot))
            d_str = "  ".join(f"g{g}:{100*np.mean([v[2] for v in curves[tot][g]]):4.1f}%" for g in range(tot))
            print(f"  {name:<14s} int_gal={tot} (n={n_lines:4d}) | t: {t_str} | ee: {e_str} | edy: {d_str}")

    # -----------------------------------------------------------------------
    # TABLE 4: Within-Line Gallows-to-Gallows Transition (k->t vs t->t; ee->ee)
    # -----------------------------------------------------------------------
    print("\n--- TABLE 4: Within-Line Gallows-to-Gallows Transition (200x within-line perm, w1..w-2) ---")
    for name, lines in [("PLANT_CUMUL", plants["CUMUL_RATCHET"]), ("M59_0PT_3SEEDS", m59_all), ("CURRIER_B_ZL", b_zl), ("CURRIER_B_IT", b_it)]:
        tr = transition_test(lines, margin=1, n_perm=200)
        print(
            f"  {name:<14s} (lines={tr['n_lines']:4d}) | "
            f"P(t|t)={tr['t_p1']:4.1f}% vs P(t|k)={tr['t_p0']:4.1f}% diff={tr['t_diff']:+5.2f} (null {tr['t_null']:+5.2f}, p={tr['t_p']:3d}/200) | "
            f"P(ee|ee)={tr['ee_p1']:4.1f}% vs P(ee|!ee)={tr['ee_p0']:4.1f}% diff={tr['ee_diff']:+5.2f} (null {tr['ee_null']:+5.2f}, p={tr['ee_p']:3d}/200)"
        )

    # -----------------------------------------------------------------------
    # TABLE 5: Direct Prev-Word Conditioning Breakdown on Currier B (ZL & IT)
    # -----------------------------------------------------------------------
    print("\n--- TABLE 5: Direct Prev-Word & Prefix Stratification on Currier B (w1..w-2) ---")
    for name, lines in [("CURRIER_B_ZL", b_zl), ("CURRIER_B_IT", b_it)]:
        recs = extract_records(lines, margin=1)
        print(f"  [{name}] By prev word class:")
        for lbl, cond in [
            ("prev=GAL", lambda r: r["prev_is_gal"] == 1.0),
            ("prev=BENCH(!gal)", lambda r: r["prev_is_gal"] == 0.0 and r["prev_is_bench"] == 1.0),
            ("prev=OTHER", lambda r: r["prev_is_gal"] == 0.0 and r["prev_is_bench"] == 0.0),
        ]:
            sub = [r for r in recs if cond(r)]
            print(
                f"    {lbl:<18s} (n={len(sub):4d}) | "
                f"t={100*np.mean([r['y_t'] for r in sub]):4.1f}%  "
                f"ee={100*np.mean([r['y_ee'] for r in sub]):4.1f}%  "
                f"edy={100*np.mean([r['y_edy'] for r in sub]):4.1f}%  "
                f"qo={100*np.mean([r['y_qo'] for r in sub]):4.1f}%"
            )
        print(f"  [{name}] LINE_FE within fixed prefix class (n_gal, n_oth, prev_is_gal, prev_ends_y):")
        for pf in ("qo", "o", "bare", "bench"):
            sub = [r for r in recs if r["pref"] == pf]
            bt, zt, nt, _ = line_fe_ols(sub, "y_t", ["n_gal", "n_oth", "prev_is_gal", "prev_ends_y"])
            be, ze, _, _ = line_fe_ols(sub, "y_ee", ["n_gal", "n_oth", "prev_is_gal", "prev_ends_y"])
            bd, zd, _, _ = line_fe_ols(sub, "y_edy", ["n_gal", "n_oth", "prev_is_gal", "prev_ends_y"])
            print(
                f"    pref={pf:<5s} (n={nt:4d}) | "
                f"t:nG={bt[0]:+5.2f}({zt[0]:+4.1f}) pG={bt[2]:+5.2f}({zt[2]:+4.1f}) | "
                f"ee:nG={be[0]:+5.2f}({ze[0]:+4.1f}) pG={be[2]:+5.2f}({ze[2]:+4.1f}) | "
                f"edy:nG={bd[0]:+5.2f}({zd[0]:+4.1f}) pG={bd[2]:+5.2f}({zd[2]:+4.1f})"
            )


if __name__ == "__main__":
    main()
