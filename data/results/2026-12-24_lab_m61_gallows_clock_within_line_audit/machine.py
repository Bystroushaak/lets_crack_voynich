"""
M61: Strict within-line (line_id FE) audit of the 9-sigma gallows-only clock
from M60 (separating line-composition confounds from genuine within-line ticks),
step-by-step curve g = 0..4 at fixed total_gal, Currier A vs Currier B check,
and 3 calibrated 100%-RT plants (PURE_GAL_CLOCK, WORD_POS_ONLY, LINE_COMP_ONLY).
"""

from collections import defaultdict
from pathlib import Path
import random
import sys

import numpy as np

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402

harness.attach_voynich_box()
from box import sources  # noqa: E402


def classify_kt(w):
    if "p" in w or "f" in w:
        return None
    hk = "k" in w
    ht = "t" in w
    if hk == ht:
        return None
    return (
        1 if ht else 0,
        1 if "ee" in w else 0,
        1 if w.startswith("qo") else 0,
        1 if w.endswith(("edy", "dy")) else 0,
    )


def extract_lines(reading, language="B"):
    pages = sources.pages(reading=reading, language=language, kind="P")
    out = []
    for p in pages:
        if p.name == "f57v":
            continue
        for para in p.paragraphs:
            for ln in para:
                ws = [w.written for w in ln if w.written]
                if len(ws) >= 5:
                    out.append((p.name, ws))
    return out


class M61GallowsClockWheel:
    """
    100%-RT calibrated simulator with three mutually exclusive mechanisms:
      - 'PURE_GAL_CLOCK': within-line tick advances ONLY on gallows words
      - 'WORD_POS_ONLY' : within-line drift advances on EVERY word (idx_left)
      - 'LINE_COMP_ONLY': ZERO within-line drift; lines with more gallows simply
                          have higher mean t/(k+t) and lower mean ee (confound!)
    """

    def __init__(self, mode="PURE_GAL_CLOCK", seed=42):
        self.mode = mode
        self.rng = random.Random(seed)

    def write_line(self, is_gal_seq, tags):
        L = len(is_gal_seq)
        tot_g = sum(is_gal_seq)
        out = []
        ng = 0
        for idx, (g, tag) in enumerate(zip(is_gal_seq, tags)):
            if not g:
                out.append((0, 0, 0, tag))
                continue
            if self.mode == "PURE_GAL_CLOCK":
                pt = min(max(0.24 + 0.045 * ng, 0.05), 0.90)
                pe = min(max(0.44 - 0.050 * ng, 0.05), 0.90)
            elif self.mode == "WORD_POS_ONLY":
                pt = min(max(0.24 + 0.022 * idx, 0.05), 0.90)
                pe = min(max(0.44 - 0.022 * idx, 0.05), 0.90)
            elif self.mode == "LINE_COMP_ONLY":
                # Pure between-line composition confound, zero within-line order effect
                pt = min(max(0.18 + 0.050 * tot_g, 0.05), 0.90)
                pe = min(max(0.50 - 0.045 * tot_g, 0.05), 0.90)
            else:
                raise ValueError(self.mode)
            is_t = 1 if self.rng.random() < pt else 0
            has_ee = 1 if self.rng.random() < pe else 0
            out.append((1, is_t, has_ee, tag))
            ng += 1
        return out

    def read_line(self, coded):
        return [c[0] for c in coded], [c[3] for c in coded]

    def generate_records(self, template_lines):
        records = []
        n_rt = 0
        for lid, (fid, ws) in enumerate(template_lines):
            is_g = [1 if classify_kt(w) is not None else 0 for w in ws]
            tags = [i % 4 for i in range(len(ws))]
            coded = self.write_line(is_g, tags)
            dg, dt = self.read_line(coded)
            assert dg == is_g and dt == tags, "M61 RT fail!"
            n_rt += 1
            L = len(ws)
            tot_g = sum(is_g)
            ng = no = 0
            for idx, (g, is_t, has_ee, _) in enumerate(coded):
                if g:
                    records.append((lid, fid, L, tot_g, idx, ng, no, is_t, has_ee, 0, 0))
                    ng += 1
                else:
                    no += 1
        return records, n_rt


def lines_to_records(lines):
    records = []
    for lid, (fid, ws) in enumerate(lines):
        L = len(ws)
        # Count total gallows (any k/t/p/f) on the line
        tot_g = sum(1 for w in ws if any(c in w for c in "ktpf"))
        ng = no = 0
        for idx, w in enumerate(ws):
            c = classify_kt(w)
            if c is not None:
                is_t, has_ee, is_qo, is_edy = c
                records.append((lid, fid, L, tot_g, idx, ng, no, is_t, has_ee, is_qo, is_edy))
            if any(ch in w for ch in "ktpf"):
                ng += 1
            else:
                no += 1
    return records


def fit_two_clock(records, group_mode="line", target_idx=7, interior_margin=1):
    """
    Joint OLS: y ~ b_gal * n_gal_before + b_oth * n_oth_before
    demeaned strictly within `group_mode` ('line' = exact line_id FE,
    'folio_L' = M60 group).
    """
    by_g = defaultdict(list)
    for r in records:
        lid, fid, L, tot_g, idx, ng, no = r[:7]
        if idx < interior_margin or idx > L - 1 - interior_margin:
            continue
        key = lid if group_mode == "line" else (fid, L)
        by_g[key].append((ng, no, r[target_idx]))
    xs, ys = [], []
    n_groups = 0
    for pts in by_g.values():
        if len(pts) < 2:
            continue
        n_groups += 1
        mg = sum(a for a, _, _ in pts) / len(pts)
        mo = sum(b for _, b, _ in pts) / len(pts)
        my = sum(c for _, _, c in pts) / len(pts)
        for a, b, c in pts:
            xs.append((a - mg, b - mo))
            ys.append(c - my)
    X = np.array(xs, dtype=np.float64)
    y = np.array(ys, dtype=np.float64)
    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    dof = max(len(y) - n_groups - 2, 1)
    s2 = float((resid @ resid) / dof)
    cov = s2 * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    return beta[0] * 100.0, beta[0] / se[0], beta[1] * 100.0, beta[1] / se[1], len(y)


def within_line_perm_diff(records, target_idx=7, interior_margin=1, n_perm=300, seed=17):
    """
    Nonparametric within-line permutation test of (b_gal - b_oth):
    shuffles y values strictly across the k/t words WITHIN EACH LINE!
    """
    by_l = defaultdict(list)
    for r in records:
        lid, fid, L, tot_g, idx, ng, no = r[:7]
        if idx < interior_margin or idx > L - 1 - interior_margin:
            continue
        by_l[lid].append((ng, no, r[target_idx]))

    groups = []
    for pts in by_l.values():
        if len(pts) < 2:
            continue
        mg = sum(a for a, _, _ in pts) / len(pts)
        mo = sum(b for _, b, _ in pts) / len(pts)
        groups.append((
            np.array([[a - mg, b - mo] for a, b, _ in pts], dtype=np.float64),
            [c for _, _, c in pts],
        ))

    X_all = np.vstack([g[0] for g in groups])
    XtX_inv = np.linalg.inv(X_all.T @ X_all)
    Xt = X_all.T

    def solve(ys_list):
        y = np.array(ys_list, dtype=np.float64)
        b = XtX_inv @ (Xt @ y)
        return b[0] * 100.0, b[1] * 100.0

    obs_y = [c for _, cs in groups for c in cs]
    ob_g, ob_o = solve(obs_y)
    obs_diff = ob_g - ob_o

    rng = random.Random(seed)
    ge_g = ge_diff = 0
    for _ in range(n_perm):
        py = []
        for _, cs in groups:
            arr = list(cs)
            rng.shuffle(arr)
            py.extend(arr)
        pg, po = solve(py)
        if abs(pg) >= abs(ob_g):
            ge_g += 1
        if abs(pg - po) >= abs(obs_diff):
            ge_diff += 1
    return ob_g, ob_o, ge_g, ge_diff


def curve_by_g_fixed_total(records, fixed_tot_g, target_idx=7, interior_margin=0):
    """
    Exact mean y% at gallows index g = 0, 1, ..., fixed_tot_g - 1 for lines
    with EXACTLY fixed_tot_g gallows words (100% free of total_gal confound).
    """
    vals = defaultdict(list)
    for r in records:
        lid, fid, L, tot_g, idx, ng, no = r[:7]
        if tot_g != fixed_tot_g:
            continue
        if idx < interior_margin or idx > L - 1 - interior_margin:
            continue
        vals[ng].append(r[target_idx])
    return [(g, len(vals[g]), sum(vals[g]) / len(vals[g]) * 100.0) for g in range(fixed_tot_g) if vals[g]]


def main():
    print("=== M61: Strict Within-Line (line_id FE) Audit of Gallows-Only Clock ===")
    b_zl_lines = extract_lines("zl", "B")
    b_it_lines = extract_lines("it", "B")
    a_zl_lines = extract_lines("zl", "A")
    a_it_lines = extract_lines("it", "A")

    b_zl_rec = lines_to_records(b_zl_lines)
    b_it_rec = lines_to_records(b_it_lines)
    a_zl_rec = lines_to_records(a_zl_lines)
    a_it_rec = lines_to_records(a_it_lines)

    p_gal, n1 = M61GallowsClockWheel("PURE_GAL_CLOCK", seed=101).generate_records(b_zl_lines)
    p_pos, n2 = M61GallowsClockWheel("WORD_POS_ONLY", seed=102).generate_records(b_zl_lines)
    p_cmp, n3 = M61GallowsClockWheel("LINE_COMP_ONLY", seed=103).generate_records(b_zl_lines)
    print(f"Round-trip 100% PASS: PURE_GAL={n1}, WORD_POS={n2}, LINE_COMP={n3} lines")

    print("\n--- TABLE 1: Calibration & Strict WITHIN-LINE (line_id FE) vs (folio, L) Two-Clock OLS (margin=1: w1..w_{-2}) ---")
    print(f"{'Dataset':<16} | {'M60 (f,L) t: bG / bO':<24} | {'LINE_FE t: bG (z) / bO (z)':<30} | {'LINE_FE ee: bG (z) / bO (z)':<30}")
    for lbl, rec in [
        ("PLANT_PURE_GAL", p_gal),
        ("PLANT_WORD_POS", p_pos),
        ("PLANT_LINE_COMP", p_cmp),
        ("CURRIER_B_ZL", b_zl_rec),
        ("CURRIER_B_IT", b_it_rec),
        ("CURRIER_A_ZL", a_zl_rec),
        ("CURRIER_A_IT", a_it_rec),
    ]:
        fg, _, fo, _, _ = fit_two_clock(rec, "folio_L", 7, interior_margin=1)
        lg, lzg, lo, lzo, _ = fit_two_clock(rec, "line", 7, interior_margin=1)
        eg, ezg, eo, ezo, _ = fit_two_clock(rec, "line", 8, interior_margin=1)
        s_fl = f"{fg:+5.2f} / {fo:+5.2f}"
        s_lt = f"{lg:+5.2f}({lzg:+5.1f}) / {lo:+5.2f}({lzo:+5.1f})"
        s_le = f"{eg:+5.2f}({ezg:+5.1f}) / {eo:+5.2f}({ezo:+5.1f})"
        print(f"{lbl:<16} | {s_fl:<24} | {s_lt:<30} | {s_le:<30}")

    print("\n--- TABLE 2: Strict Within-Line Check on PURE INTERIOR (margin=2: w2..w_{-3}) + 300x Within-Line Perm ---")
    for lbl, rec in [("CURRIER_B_ZL", b_zl_rec), ("CURRIER_B_IT", b_it_rec)]:
        for tname, tidx in [("t/(k+t)", 7), ("has_ee ", 8), ("is_qo  ", 9), ("end_edy", 10)]:
            bg, bo, pg, pdiff = within_line_perm_diff(rec, tidx, interior_margin=1, n_perm=300, seed=21)
            bg2, bo2, pg2, pdiff2 = within_line_perm_diff(rec, tidx, interior_margin=2, n_perm=300, seed=22)
            print(
                f"  {lbl} {tname} | w1..w-2: bG={bg:+5.2f} bO={bo:+5.2f} (pG={pg:>3}, pDiff={pdiff:>3}/300) | "
                f"w2..w-3: bG={bg2:+5.2f} bO={bo2:+5.2f} (pG={pg2:>3}, pDiff={pdiff2:>3}/300)"
            )

    print("\n--- TABLE 3: Exact Step-by-Step Curve g = 0..4 at FIXED total_gal (100% confound-free) ---")
    for lbl, rec in [("CURRIER_B_ZL", b_zl_rec), ("CURRIER_B_IT", b_it_rec)]:
        for tot_g in (3, 4, 5):
            ct = curve_by_g_fixed_total(rec, tot_g, target_idx=7, interior_margin=0)
            ce = curve_by_g_fixed_total(rec, tot_g, target_idx=8, interior_margin=0)
            st = "  ".join(f"g{g}:{v:4.1f}%(n={n})" for g, n, v in ct)
            se = "  ".join(f"g{g}:{v:4.1f}%" for g, _, v in ce)
            print(f"  {lbl} tot_gal={tot_g} | t%: {st}")
            print(f"  {'':<12} tot_gal={tot_g} | ee: {se}")


if __name__ == "__main__":
    main()
