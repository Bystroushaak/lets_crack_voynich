#!/usr/bin/env python3
"""
I617: Adjacent-line same-column (dl=1, dj=0) vertical coupling in sh/ch and
ee/e on strictly interior, different-stem words in Currier B vs. Currier A,
within-page line-order shuffles (500x), adjacent columns dj=+-1, dl=2..3,
right-margin alignment, word-index vs. physical char-x alignment, negative
control axes, and three synthetic controls.
Text-level measurement; does not call box.wheel.
"""

from collections import defaultdict
import csv
import math
from pathlib import Path
import random
import re
import sys

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from box import sources

OUT_DIR = Path(__file__).resolve().parent
SEED = 20261221
N_SHUF = 500
N_PLANT = 5
CHAR_TOL = 3.0


def wtext(tok):
    r = tok.readings()
    return "".join(r[0]) if r and r[0] else ""


def norm_stem(w):
    s = w
    for p in ("qo", "o"):
        if s.startswith(p) and len(s) > len(p) and s[len(p)] in "ktpf":
            s = s[len(p):]
            break
    s = s.replace("sh", "ch")
    s = re.sub(r"e+", "e", s)
    s = re.sub(r"i+", "i", s)
    return s.replace("a", "o")


def end4(w):
    for e in ("y", "l", "r", "n"):
        if w.endswith(e):
            return e
    return "oth"


def gal_cls(w):
    for p in ("qo", "o"):
        if w.startswith(p) and len(w) > len(p) and w[len(p)] in "ktpf":
            return w[len(p)]
    return w[0] if (w and w[0] in "ktpf") else None


def axis_val(w, ax):
    if ax == "sh_ch":
        if w.startswith("sh"):
            return 1
        if w.startswith("ch"):
            return 0
        return None
    if ax == "ee_e":
        er = [len(x) for x in re.findall(r"e+", w)]
        return (1 if max(er) >= 2 else 0) if er else None
    if ax == "ii_i":
        ir = [len(x) for x in re.findall(r"i+", w)]
        return (1 if max(ir) >= 2 else 0) if ir else None
    if ax == "qo_nonqo":
        if w.startswith("qo") and len(w) > 2 and w[2] in "ktpf":
            return 1
        if (w.startswith("o") and len(w) > 1 and w[1] in "ktpf") or (w and w[0] in "ktpf"):
            return 0
        return None
    return None


def load_pages(ed, lang):
    out = []
    for p in sources.pages(ed):
        if p.language != lang:
            continue
        lns = []
        for li, ln in enumerate(p.lines(), 1):
            ws = [wtext(t) for t in ln if wtext(t)]
            if ws:
                lns.append((li, ws))
        if lns:
            out.append((p.name, str(p.hand), lns))
    return out


def load_exact_agreed_pages(lang):
    zl = {pn: (h, lns) for pn, h, lns in load_pages("zl", lang)}
    it = {pn: (h, lns) for pn, h, lns in load_pages("it", lang)}
    out = []
    for pn, (h, lns) in zl.items():
        if pn not in it:
            continue
        ilns = it[pn][1]
        # Keep line slot structure: empty line breaks adjacency when a line disagrees
        good = [
            (li, ws if (i < len(ilns) and ws == ilns[i][1]) else [])
            for i, (li, ws) in enumerate(lns)
        ]
        if any(ws for _, ws in good):
            out.append((pn, h, good))
    return out


def load_token_agreed_pages(lang):
    zl = {pn: (h, lns) for pn, h, lns in load_pages("zl", lang)}
    it = {pn: (h, lns) for pn, h, lns in load_pages("it", lang)}
    out = []
    for pn, (h, lns) in zl.items():
        if pn not in it:
            continue
        ilns = it[pn][1]
        n_l = min(len(lns), len(ilns))
        rows = []
        for i in range(n_l):
            li, zws = lns[i]
            _, iws = ilns[i]
            if len(zws) != len(iws):
                rows.append((li, []))
            else:
                # Mask disagreeing tokens as None while keeping exact word indices
                masked = [zw if zw == iw else None for zw, iw in zip(zws, iws)]
                rows.append((li, masked))
        if any(ws for _, ws in rows):
            out.append((pn, h, rows))
    return out


def precompute_axis_pages(pages, ax):
    """
    Convert each page into a list of line tuples where each token is
    (stem_id, centered_val_or_None, mid_x) for fast correlation & shuffling.
    """
    stem_ids = {}
    out = []
    for pn, hand, lns in pages:
        raw_vals = []
        raw_lines = []
        for li, ws in lns:
            x = 0
            row = []
            for w in ws:
                if w is None:
                    row.append((-1, None, x + 2.5))
                    x += 6
                    continue
                st = norm_stem(w)
                sid = stem_ids.setdefault(st, len(stem_ids))
                v = axis_val(w, ax)
                if v is not None:
                    raw_vals.append(v)
                row.append((sid, v, x + 0.5 * len(w)))
                x += len(w) + 1
            raw_lines.append(row)
        if len(raw_vals) < 10:
            continue
        m = sum(raw_vals) / len(raw_vals)
        clines = []
        for row in raw_lines:
            clines.append(tuple((sid, (None if v is None else (v - m)), mx) for sid, v, mx in row))
        out.append((pn, hand, clines))
    return out


def corr_from_sums(num, vx, vy, n):
    if n < 20 or vx <= 0.0 or vy <= 0.0:
        return 0.0, n
    return num / math.sqrt(vx * vy), n


def eval_grid_fast(cpages, dl=1, dj=0, from_right=False):
    num = vx = vy = 0.0
    n = 0
    for _, _, clines in cpages:
        nl = len(clines)
        for li in range(nl - dl):
            a = clines[li]
            b = clines[li + dl]
            la = len(a)
            lb = len(b)
            if la < 3 or lb < 3:
                continue
            if not from_right:
                j_start = max(1, 1 - dj)
                j_end = min(la - 1, lb - 1 - dj)
                for j in range(j_start, j_end):
                    sa, va, _ = a[j]
                    sb, vb, _ = b[j + dj]
                    if va is not None and vb is not None and sa != sb:
                        num += va * vb
                        vx += va * va
                        vy += vb * vb
                        n += 1
            else:
                k_start = max(1, 1 - dj)
                k_end = min(la - 1, lb - 1 - dj)
                for k in range(k_start, k_end):
                    sa, va, _ = a[la - 1 - k]
                    sb, vb, _ = b[lb - 1 - (k + dj)]
                    if va is not None and vb is not None and sa != sb:
                        num += va * vb
                        vx += va * va
                        vy += vb * vb
                        n += 1
    return corr_from_sums(num, vx, vy, n)


def eval_widx_vs_charx(cpages):
    acc = {k: [0.0, 0.0, 0.0, 0] for k in ("widx_all", "char_all", "BOTH", "widx_ONLY", "char_ONLY")}

    def add(key, va, vb):
        st = acc[key]
        st[0] += va * vb
        st[1] += va * va
        st[2] += vb * vb
        st[3] += 1

    for _, _, clines in cpages:
        for li in range(len(clines) - 1):
            a = clines[li]
            b = clines[li + 1]
            la, lb = len(a), len(b)
            if la < 3 or lb < 3:
                continue
            # Word-index aligned j == j
            for j in range(1, min(la, lb) - 1):
                sa, va, amx = a[j]
                sb, vb, bmx = b[j]
                if va is None or vb is None or sa == sb:
                    continue
                add("widx_all", va, vb)
                if abs(amx - bmx) <= CHAR_TOL:
                    add("BOTH", va, vb)
                else:
                    add("widx_ONLY", va, vb)
            # Nearest physical char-x on line l+1 (strictly interior)
            for j in range(1, la - 1):
                sa, va, amx = a[j]
                if va is None:
                    continue
                best = -1
                bd = 999.0
                for jj in range(1, lb - 1):
                    d = abs(b[jj][2] - amx)
                    if d < bd:
                        bd = d
                        best = jj
                if best == -1 or bd > CHAR_TOL:
                    continue
                sb, vb, _ = b[best]
                if vb is None or sa == sb:
                    continue
                add("char_all", va, vb)
                if best != j:
                    add("char_ONLY", va, vb)
    return {k: corr_from_sums(*v) for k, v in acc.items()}


def line_shuffle_test(cpages, rng, n_shuf=N_SHUF):
    obs0, n0 = eval_grid_fast(cpages, dl=1, dj=0)
    obs_m1, _ = eval_grid_fast(cpages, dl=1, dj=-1)
    obs_p1, _ = eval_grid_fast(cpages, dl=1, dj=1)
    obs_adj = 0.5 * (obs_m1 + obs_p1)
    obs_delta = obs0 - obs_adj
    obs_dl2, _ = eval_grid_fast(cpages, dl=2, dj=0)

    null0 = []
    null_delta = []
    null_dl2 = []
    for _ in range(n_shuf):
        sp = [(pn, h, rng.sample(clines, len(clines))) for pn, h, clines in cpages]
        r0, _ = eval_grid_fast(sp, dl=1, dj=0)
        rm, _ = eval_grid_fast(sp, dl=1, dj=-1)
        rp, _ = eval_grid_fast(sp, dl=1, dj=1)
        r2, _ = eval_grid_fast(sp, dl=2, dj=0)
        null0.append(r0)
        null_delta.append(r0 - 0.5 * (rm + rp))
        null_dl2.append(r2)

    return {
        "n_col0": n0,
        "r_col0": obs0,
        "r_adj": obs_adj,
        "delta_col": obs_delta,
        "r_dl2": obs_dl2,
        "null_col0_mean": float(np.mean(null0)),
        "obs_gt_null_col0": int(sum(obs0 > x for x in null0)),
        "null_delta_mean": float(np.mean(null_delta)),
        "obs_gt_null_delta": int(sum(obs_delta > x for x in null_delta)),
        "obs_gt_null_dl2": int(sum(obs_dl2 > x for x in null_dl2)),
    }


def eval_match_rate_controls(pages):
    stats = {k: [0, 0, 0, 0] for k in ("eq_word", "eq_stem", "eq_end4_ds", "eq_gal_ds")}
    for _, _, lns in pages:
        rows = [
            [(w, norm_stem(w), end4(w), gal_cls(w)) for w in ws]
            for _, ws in lns
        ]
        for li in range(len(rows) - 1):
            a, b = rows[li], rows[li + 1]
            for j in range(1, len(a) - 1):
                for off, djs in [(0, (0,)), (2, (-1, 1))]:
                    for dj in djs:
                        jj = j + dj
                        if 1 <= jj < len(b) - 1:
                            wa, sa, ea, ga = a[j]
                            wb, sb, eb, gb = b[jj]
                            stats["eq_word"][off + 1] += 1
                            if wa == wb:
                                stats["eq_word"][off] += 1
                            stats["eq_stem"][off + 1] += 1
                            if sa == sb:
                                stats["eq_stem"][off] += 1
                            if sa != sb:
                                stats["eq_end4_ds"][off + 1] += 1
                                if ea == eb:
                                    stats["eq_end4_ds"][off] += 1
                                if ga is not None and gb is not None:
                                    stats["eq_gal_ds"][off + 1] += 1
                                    if ga == gb:
                                        stats["eq_gal_ds"][off] += 1
    out = {}
    for k, (h0, n0, h1, n1) in stats.items():
        p0 = 100.0 * h0 / n0 if n0 else 0.0
        p1 = 100.0 * h1 / n1 if n1 else 0.0
        out[k] = (p0, n0, p1, n1, p0 - p1)
    return out


def synthesize_vertical_control(zl_b_pages, mode, ax, rng):
    """
    Build synthetic precomputed cpages on the exact ZL_B folio/line/word-length
    skeleton (with distinct synthetic stems everywhere and exact active-bit
    positions of `ax`).
    - PLANT_PARAGRAPH_DRIFT: 4-line block drift (+-15 pp) shared across all cols.
    - PLANT_VERT_WIDX: +12 pp echo from (l, j) to (l+1, j) by word index j.
    - PLANT_VERT_CHARX: +12 pp echo from nearest physical char-x (|dx|<=3) on l.
    """
    cpages = []
    sid_counter = 0
    for pn, hand, lns in zl_b_pages:
        raw_lines = []
        raw_vals = []
        prev_row = None
        block_bias = 0.0
        for li_idx, (_, ws) in enumerate(lns):
            if li_idx % 4 == 0:
                block_bias = 0.15 if rng.random() < 0.5 else -0.15
            x = 0
            row = []
            for j, w in enumerate(ws):
                mx = x + 0.5 * len(w)
                x += len(w) + 1
                active = axis_val(w, ax) is not None
                if not active:
                    row.append((sid_counter, None, mx))
                    sid_counter += 1
                    continue
                p = 0.37 if ax == "sh_ch" else 0.34
                if mode == "PLANT_PARAGRAPH_DRIFT":
                    p += block_bias
                elif mode == "PLANT_VERT_WIDX" and prev_row is not None and j < len(prev_row):
                    pv = prev_row[j][1]
                    if pv is not None:
                        p += 0.12 if pv == 1 else -0.12
                elif mode == "PLANT_VERT_CHARX" and prev_row is not None:
                    best = None
                    bd = 999.0
                    for jj in range(len(prev_row)):
                        d = abs(prev_row[jj][2] - mx)
                        if d < bd:
                            bd = d
                            best = jj
                    if best is not None and bd <= CHAR_TOL and prev_row[best][1] is not None:
                        pv = prev_row[best][1]
                        p += 0.12 if pv == 1 else -0.12
                p = min(max(p, 0.02), 0.98)
                v = 1 if rng.random() < p else 0
                raw_vals.append(v)
                row.append((sid_counter, v, mx))
                sid_counter += 1
            raw_lines.append(row)
            prev_row = row
        if len(raw_vals) < 10:
            continue
        m = sum(raw_vals) / len(raw_vals)
        clines = [tuple((sid, (None if v is None else (v - m)), mx) for sid, v, mx in row) for row in raw_lines]
        cpages.append((pn, hand, clines))
    return cpages


def write_tsv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def main():
    rng = random.Random(SEED)
    zl_b = load_pages("zl", "B")
    it_b = load_pages("it", "B")
    tok_ag_b = load_token_agreed_pages("B")
    ex_ag_b = load_exact_agreed_pages("B")
    zl_a = load_pages("zl", "A")
    it_a = load_pages("it", "A")

    core_datasets = [
        ("ZL_B", zl_b),
        ("IT_B", it_b),
        ("TOKEN_AGREED_B", tok_ag_b),
        ("EXACT_AGREED_B", ex_ag_b),
        ("ZL_A", zl_a),
        ("IT_A", it_a),
    ]

    rows_core = []
    rows_wc = []
    rows_slices = []

    # Part 1: Core tests across all 6 datasets and 4 binary axes
    for ds_name, pages in core_datasets:
        axes = ("sh_ch", "ee_e", "qo_nonqo", "ii_i") if ds_name in ("ZL_B", "IT_B") else ("sh_ch", "ee_e")
        for ax in axes:
            cpages = precompute_axis_pages(pages, ax)
            st = line_shuffle_test(cpages, rng, N_SHUF)
            djs = {d: eval_grid_fast(cpages, dl=1, dj=d)[0] for d in (-3, -2, -1, 0, 1, 2, 3)}
            r_dl3, _ = eval_grid_fast(cpages, dl=3, dj=0)
            r_right, _ = eval_grid_fast(cpages, dl=1, dj=0, from_right=True)
            rows_core.append({
                "dataset": ds_name,
                "axis": ax,
                "n_col0": st["n_col0"],
                "r_col0": round(st["r_col0"], 4),
                "r_adj": round(st["r_adj"], 4),
                "delta_col": round(st["delta_col"], 4),
                "null_col0_mean": round(st["null_col0_mean"], 4),
                "obs_gt_null_col0": st["obs_gt_null_col0"],
                "null_delta_mean": round(st["null_delta_mean"], 4),
                "obs_gt_null_delta": st["obs_gt_null_delta"],
                "r_dl2": round(st["r_dl2"], 4),
                "obs_gt_null_dl2": st["obs_gt_null_dl2"],
                "r_dl3": round(r_dl3, 4),
                "r_right": round(r_right, 4),
                "dj_m3": round(djs[-3], 4),
                "dj_m2": round(djs[-2], 4),
                "dj_m1": round(djs[-1], 4),
                "dj_0": round(djs[0], 4),
                "dj_p1": round(djs[1], 4),
                "dj_p2": round(djs[2], 4),
                "dj_p3": round(djs[3], 4),
                "n_shuf": N_SHUF,
            })

            if ax in ("sh_ch", "ee_e") and ds_name in ("ZL_B", "IT_B", "TOKEN_AGREED_B", "ZL_A", "IT_A"):
                wc = eval_widx_vs_charx(cpages)
                rows_wc.append({
                    "dataset": ds_name,
                    "axis": ax,
                    "widx_all_r": round(wc["widx_all"][0], 4),
                    "widx_all_n": wc["widx_all"][1],
                    "char_all_r": round(wc["char_all"][0], 4),
                    "char_all_n": wc["char_all"][1],
                    "BOTH_r": round(wc["BOTH"][0], 4),
                    "BOTH_n": wc["BOTH"][1],
                    "widx_ONLY_r": round(wc["widx_ONLY"][0], 4),
                    "widx_ONLY_n": wc["widx_ONLY"][1],
                    "char_ONLY_r": round(wc["char_ONLY"][0], 4),
                    "char_ONLY_n": wc["char_ONLY"][1],
                    "widx_minus_char_ONLY": round(wc["widx_ONLY"][0] - wc["char_ONLY"][0], 4),
                })

    # Part 2: Odd/even folio halves, Hand 2/Hand 3, match-rate negative controls, and synthetic controls
    for ds_name, pages in [("ZL_B", zl_b), ("IT_B", it_b)]:
        slices = [
            (f"{ds_name}_odd", [p for i, p in enumerate(pages) if i % 2 == 0]),
            (f"{ds_name}_even", [p for i, p in enumerate(pages) if i % 2 == 1]),
            (f"{ds_name}_hand2", [p for p in pages if p[1] == "2"]),
            (f"{ds_name}_hand3", [p for p in pages if p[1] == "3"]),
        ]
        for sname, sp in slices:
            for ax in ("sh_ch", "ee_e"):
                cp = precompute_axis_pages(sp, ax)
                st = line_shuffle_test(cp, rng, N_SHUF)
                rows_slices.append({
                    "category": "folio_or_hand_slice",
                    "label": sname,
                    "axis": ax,
                    "n": st["n_col0"],
                    "r_col0": round(st["r_col0"], 4),
                    "r_adj": round(st["r_adj"], 4),
                    "delta_col": round(st["delta_col"], 4),
                    "obs_gt_null_col0": st["obs_gt_null_col0"],
                    "obs_gt_null_delta": st["obs_gt_null_delta"],
                    "extra": f"dl2={st['r_dl2']:+.4f}",
                })

        mc = eval_match_rate_controls(pages)
        for k, (p0, n0, p1, n1, diff) in mc.items():
            rows_slices.append({
                "category": "match_rate_neg_control",
                "label": ds_name,
                "axis": k,
                "n": n0,
                "r_col0": round(p0, 3),
                "r_adj": round(p1, 3),
                "delta_col": round(diff, 3),
                "obs_gt_null_col0": -1,
                "obs_gt_null_delta": -1,
                "extra": f"pct_match_n_adj={n1}",
            })

    # Three synthetic controls (5 replicates each on ZL_B skeleton)
    for pmode in ("PLANT_PARAGRAPH_DRIFT", "PLANT_VERT_WIDX", "PLANT_VERT_CHARX"):
        for ax in ("sh_ch", "ee_e"):
            r0s, radjs, dcs, lefts, rights, wos, cos = [], [], [], [], [], [], []
            w_gt_c = 0
            c_gt_w = 0
            for _ in range(N_PLANT):
                cp = synthesize_vertical_control(zl_b, pmode, ax, rng)
                r0, _ = eval_grid_fast(cp, dl=1, dj=0)
                rm, _ = eval_grid_fast(cp, dl=1, dj=-1)
                rp, _ = eval_grid_fast(cp, dl=1, dj=1)
                rr, _ = eval_grid_fast(cp, dl=1, dj=0, from_right=True)
                wc = eval_widx_vs_charx(cp)
                r0s.append(r0)
                radj = 0.5 * (rm + rp)
                radjs.append(radj)
                dcs.append(r0 - radj)
                lefts.append(r0)
                rights.append(rr)
                wo = wc["widx_ONLY"][0]
                co = wc["char_ONLY"][0]
                wos.append(wo)
                cos.append(co)
                if wo > co:
                    w_gt_c += 1
                if co > wo:
                    c_gt_w += 1
            rows_slices.append({
                "category": "synthetic_control_5x",
                "label": pmode,
                "axis": ax,
                "n": N_PLANT,
                "r_col0": round(float(np.mean(r0s)), 4),
                "r_adj": round(float(np.mean(radjs)), 4),
                "delta_col": round(float(np.mean(dcs)), 4),
                "obs_gt_null_col0": w_gt_c,
                "obs_gt_null_delta": c_gt_w,
                "extra": f"left={np.mean(lefts):+.4f} right={np.mean(rights):+.4f} widxONLY={np.mean(wos):+.4f} charONLY={np.mean(cos):+.4f}",
            })

    # Concrete agreed vertical examples (both sh_ch and ee_e diff_stem pairs where ZL==IT)
    ex_rows = []
    zl_map = {pn: (h, lns) for pn, h, lns in zl_b}
    it_map = {pn: (h, lns) for pn, h, lns in it_b}
    for ax in ("sh_ch", "ee_e"):
        taken = 0
        for pn, (h, zlns) in zl_map.items():
            if pn not in it_map or taken >= 10:
                continue
            ilns = it_map[pn][1]
            n_l = min(len(zlns), len(ilns))
            for li in range(n_l - 1):
                if taken >= 10:
                    break
                lno1, za = zlns[li]
                lno2, zb = zlns[li + 1]
                ia, ib = ilns[li][1], ilns[li + 1][1]
                if len(za) != len(ia) or len(zb) != len(ib):
                    continue
                for j in range(1, min(len(za), len(zb)) - 1):
                    if za[j] == ia[j] and zb[j] == ib[j]:
                        va, vb = axis_val(za[j], ax), axis_val(zb[j], ax)
                        if va == 1 and vb == 1 and norm_stem(za[j]) != norm_stem(zb[j]):
                            ex_rows.append({
                                "axis": ax,
                                "folio_lines": f"{pn}.{lno1}-{lno2}",
                                "hand": h,
                                "col_j": j,
                                "word_upper": za[j],
                                "word_lower": zb[j],
                                "line_upper": " ".join(za),
                                "line_lower": " ".join(zb),
                            })
                            taken += 1
                            break

    write_tsv(OUT_DIR / "vertical_core_tests.tsv", rows_core)
    write_tsv(OUT_DIR / "vertical_widx_vs_charx.tsv", rows_wc)
    write_tsv(OUT_DIR / "vertical_slices_and_controls.tsv", rows_slices)
    write_tsv(OUT_DIR / "vertical_examples.tsv", ex_rows)

    print("=== CORE VERTICAL TESTS (diff_stem, interior, 500x within-page line shuffles) ===")
    for r in rows_core:
        print(
            f"  {r['dataset']:14s} {r['axis']:8s} (n={r['n_col0']:4d}): "
            f"r0={r['r_col0']:+.4f}({r['obs_gt_null_col0']:3d}/500) | adj={r['r_adj']:+.4f} | "
            f"delta={r['delta_col']:+.4f}({r['obs_gt_null_delta']:3d}/500) | "
            f"dl2={r['r_dl2']:+.4f}({r['obs_gt_null_dl2']:3d}/500) | right={r['r_right']:+.4f}"
        )

    print("\n=== WORD-INDEX vs CHAR-X ===")
    for r in rows_wc:
        print(
            f"  {r['dataset']:14s} {r['axis']:6s}: widx={r['widx_all_r']:+.4f} | char={r['char_all_r']:+.4f} | "
            f"BOTH={r['BOTH_r']:+.4f}({r['BOTH_n']}) | widxONLY={r['widx_ONLY_r']:+.4f}({r['widx_ONLY_n']}) | "
            f"charONLY={r['char_ONLY_r']:+.4f}({r['char_ONLY_n']})"
        )

    print("\n=== SLICES & SYNTHETIC CONTROLS ===")
    for r in rows_slices:
        if r["category"] != "match_rate_neg_control":
            print(
                f"  [{r['category']:20s}] {r['label']:22s} {r['axis']:6s}: "
                f"r0={r['r_col0']:+.4f} adj={r['r_adj']:+.4f} delta={r['delta_col']:+.4f} "
                f"({r['obs_gt_null_col0']}/{r['obs_gt_null_delta']}) {r['extra']}"
            )


if __name__ == "__main__":
    main()
