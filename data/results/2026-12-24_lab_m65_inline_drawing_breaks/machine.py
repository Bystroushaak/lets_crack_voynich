#!/usr/bin/env python3
"""
M65: Natural Experiment on Inline Drawing Breaks `<->` (Fact A35, ZL & IT, Currier B & A).

When the scribe hits a drawing in the middle of a line (`w_L <-> w_R`), what resets
and what continues across the interruption?
1. Right-edge check on `w_L` (before `<->`) vs `w_last` (line end) vs `w_int` (same folios).
2. Left-edge check on `w_R` (after `<->`) vs `w0` (line start) vs `w_int` (same folios).
3. Seam check across `<->`: does `-y -> q-`, `SH/CH -> q-`, and `I(last_ch; first_ch)`
   survive across the drawing break, or snap to line-break zero?
4. Beyond-1-step signals across `<->`:
   - `lag+2` rare-core echo (`same_M_col` at distance 2 spanning `<->` vs unbroken `lag+2`),
   - `k -> t` within-line drift (does `t/(k+t)` reset back toward `k` after `<->`, or keep climbing?).
Calibrated against 100%-RT `M65BreakResetWheel` (`PLANT_RESET` vs `PLANT_CONTINUOUS`).
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from collections import Counter, defaultdict

from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[3]
ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box.sources import slot_cut

ZL_PATH = str(REPO / "data" / "ZL3b-n.txt")
IT_PATH = str(REPO / "data" / "IT2a-n.txt")


# ---------------------------------------------------------------------------
# Parsing raw lines with `<->` preserved as explicit segment boundaries
# ---------------------------------------------------------------------------

def clean_word(tok: str) -> str:
    tok = re.sub(r"\[([^:\]]+):[^\]]*\]", r"\1", tok)
    tok = re.sub(r"\{[^}]*\}", "", tok)
    tok = tok.replace("'", "").replace("!", "").strip()
    if tok.startswith("@") or not tok.isalpha():
        return ""
    return tok


def load_segmented_lines(path: str, lang_map: dict[str, str], target_lang: str) -> list[dict]:
    """
    Parse paragraph lines (`P` locator) keeping `<->` as segment splits:
    each line is a list of segments `segs: list[list[str]]`, where `len(segs) >= 2`
    means the line contains `len(segs) - 1` inline drawing breaks.
    """
    out = []
    cur_folio = None
    with open(path) as f:
        for raw in f:
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            mh = re.match(r"^<([^>.]+)>\s+<!([^>]+)>", s)
            if mh:
                cur_folio = mh.group(1)
                continue
            ml = re.match(r"^<([^>.]+)\.(\d+),([^>]+)>\s+(.*)$", s)
            if not ml:
                continue
            fol, lno, loc, txt = ml.group(1), int(ml.group(2)), ml.group(3), ml.group(4)
            if lang_map.get(fol) != target_lang:
                continue
            # Keep only paragraph prose lines (P0, P1, Pb, etc.)
            if "P" not in loc:
                continue
            # Strip non-break angle tags like <%>, <$> but keep <->
            txt = re.sub(r"<(?!->)[^>]*>", "", txt)
            parts = txt.split("<->")
            segs = []
            for p in parts:
                ws = [clean_word(t) for t in re.split(r"[.,\s]+", p)]
                ws = [w for w in ws if w]
                if ws:
                    segs.append(ws)
            if segs:
                out.append({
                    "folio": fol,
                    "lno": lno,
                    "is_first": ("@P" in loc or "<%>" in raw),
                    "segs": segs,
                })
    return out


def get_zl_lang_map() -> dict[str, str]:
    lm = {}
    with open(ZL_PATH) as f:
        for ln in f:
            m = re.match(r"^<([^>.]+)>\s+<!([^>]+)>", ln)
            if m:
                td = dict(re.findall(r"\$([A-Z])=([A-Za-z0-9-]+)", m.group(2)))
                if "L" in td:
                    lm[m.group(1)] = td["L"]
    return lm


def pme_m_col(w: str) -> str:
    res = slot_cut.cut(w)
    if res is None:
        m = w
    else:
        m = "".join("" if x == "-" else x for x in res[1:6])
    m = re.sub(r"e+", "e", m)
    m = re.sub(r"i+", "i", m)
    m = re.sub(r"[ktpf]", "G", m)
    return m


def gallows_kt(w: str) -> str:
    has = [g for g in ("k", "t", "p", "f") if g in w]
    if len(has) == 1 and has[0] in ("k", "t"):
        return has[0]
    return ""


# ---------------------------------------------------------------------------
# 100%-RT Calibrated Positive/Negative Plant: M65BreakResetWheel
# ---------------------------------------------------------------------------

class M65BreakResetWheel:
    """
    Strictly reversible 100%-RT generator on exact folio/segment lengths of real
    break-bearing lines:
      - mode="RESET": treats `<->` identically to line break (resets seam -y->q,
        sets w_L right-edge -m/-ry and w_R left-edge d-/y-/s-, resets lag+2 echo & k->t).
      - mode="CONTINUOUS": ignores `<->` (seam -y->q, lag+2 echo & k->t run smoothly across `<->`).
    """

    def __init__(self, mode: str, seed: int = 6501):
        self.mode = mode
        self.rng = random.Random(seed)

    @staticmethod
    def write_word(op: tuple[str, str, str]) -> str:
        return op[0] + op[1] + op[2]

    @staticmethod
    def read_word(w: str) -> tuple[str, str, str]:
        for p in ("qo", "y", "d", "s", "o", ""):
            if w.startswith(p):
                rest = w[len(p):]
                for e in ("edy", "aiin", "am", "ry", "ol", "ar", "y"):
                    if rest.endswith(e) and len(rest) > len(e):
                        return (p, rest[:-len(e)], e)
                return (p, rest, "")
        return ("", w, "")

    def generate(self, template_lines: list[dict]) -> tuple[list[dict], int, int]:
        out = []
        ok = tot = 0
        cores = ["k", "t", "ch", "sh", "lk", "lt", "ckh", "cth", "ke", "te"]
        for row in template_lines:
            segs_out = []
            prev_e = ""
            hist_m: list[str] = []
            n_gal_run = 0
            for si, seg in enumerate(row["segs"]):
                if si > 0 and self.mode == "RESET":
                    prev_e = ""
                    hist_m = []
                    n_gal_run = 0
                cur_seg = []
                for wi, _ in enumerate(seg):
                    is_line_start = (si == 0 and wi == 0)
                    is_seg_start = (wi == 0 and si > 0)
                    is_line_end = (si == len(row["segs"]) - 1 and wi == len(seg) - 1)
                    is_seg_end = (wi == len(seg) - 1 and si < len(row["segs"]) - 1)

                    # Choose P
                    if is_line_start or (is_seg_start and self.mode == "RESET"):
                        p = self.rng.choices(["y", "d", "s", "o", "qo", ""], weights=[22, 22, 18, 16, 8, 14])[0]
                    else:
                        if prev_e in ("edy", "y"):
                            p = self.rng.choices(["qo", "o", "", "d", "s"], weights=[40, 22, 24, 7, 7])[0]
                        else:
                            p = self.rng.choices(["qo", "o", "", "d", "s"], weights=[6, 34, 38, 12, 10])[0]

                    # Choose M (with lag+2 echo & k->t drift)
                    if len(hist_m) >= 2 and self.rng.random() < 0.14:
                        m = hist_m[-2]
                    else:
                        if self.rng.random() < 0.45:
                            p_t = min(0.75, 0.22 + 0.10 * n_gal_run)
                            m = "t" if self.rng.random() < p_t else "k"
                        else:
                            m = self.rng.choice(["ch", "sh", "ckh", "cth"])
                    # Ensure strict RT: p != '' and m doesn't collide with prefix boundary
                    if p == "" and m.startswith(("o", "d", "s", "y", "q")):
                        m = "ch"

                    # Choose E
                    if is_line_end or (is_seg_end and self.mode == "RESET"):
                        e = self.rng.choices(["am", "ry", "aiin", "edy", "ar", "ol"], weights=[24, 18, 20, 16, 14, 8])[0]
                    else:
                        e = self.rng.choices(["edy", "aiin", "ol", "ar", "y", "am"], weights=[32, 22, 20, 16, 8, 2])[0]

                    op = (p, m, e)
                    w = self.write_word(op)
                    assert self.read_word(w) == op, f"RT failed: {op} -> {w} -> {self.read_word(w)}"
                    ok += 1
                    tot += 1
                    cur_seg.append(w)
                    prev_e = e
                    hist_m.append(m)
                    if m in ("k", "t"):
                        n_gal_run += 1
                segs_out.append(cur_seg)
            out.append({"folio": row["folio"], "lno": row["lno"], "is_first": row["is_first"], "segs": segs_out})
        return out, ok, tot


# ---------------------------------------------------------------------------
# Metrics
# ---------------------------------------------------------------------------

def cos_dist(c1: Counter, c2: Counter) -> float:
    keys = set(c1) | set(c2)
    num = sum(c1[k] * c2[k] for k in keys)
    d1 = math.sqrt(sum(v * v for v in c1.values()))
    d2 = math.sqrt(sum(v * v for v in c2.values()))
    return num / max(1e-9, d1 * d2)


def mi_bits(pairs: list[tuple[str, str]]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    cxy = Counter(pairs)
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    mi = 0.0
    for (x, y), c in cxy.items():
        mi += (c / n) * math.log2((c * n) / (cx[x] * cy[y]))
    return mi * 1000.0


def mi_perm_test(pairs: list[tuple[str, str]], n_perm: int = 500, seed: int = 7) -> tuple[float, float, int]:
    obs = mi_bits(pairs)
    if not pairs:
        return 0.0, 0.0, n_perm
    xs = [a for a, _ in pairs]
    ys = [b for _, b in pairs]
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        rng.shuffle(ys)
        nulls.append(mi_bits(list(zip(xs, ys))))
    return obs, float(np.mean(nulls)), sum(1 for v in nulls if v >= obs)


def diff_perm_test(flags_x: list[int], flags_y: list[int], n_perm: int = 500, seed: int = 9) -> tuple[float, float, float, int]:
    """Compute P(y=1|x=1) - P(y=1|x=0) in pp and 1-sided perm p-value."""
    def calc(xs, ys):
        n1 = sum(xs)
        n0 = len(xs) - n1
        y1 = sum(y for x, y in zip(xs, ys) if x)
        y0 = sum(y for x, y in zip(xs, ys) if not x)
        p1 = 100.0 * y1 / max(1, n1)
        p0 = 100.0 * y0 / max(1, n0)
        return p1, p0, p1 - p0

    p1, p0, obs = calc(flags_x, flags_y)
    rng = random.Random(seed)
    ys = list(flags_y)
    ge = 0
    for _ in range(n_perm):
        rng.shuffle(ys)
        if calc(flags_x, ys)[2] >= obs:
            ge += 1
    return p1, p0, obs, ge


def analyze_corpus(label: str, lines: list[dict], restrict_to_break_folios: bool = True):
    break_folios = {r["folio"] for r in lines if len(r["segs"]) >= 2}
    if restrict_to_break_folios:
        use_lines = [r for r in lines if r["folio"] in break_folios]
    else:
        use_lines = lines

    w_before = []
    w_after = []
    w_last = []
    w_first = []
    w_int = []

    pairs_break = []    # (w_L, w_R) across <->
    pairs_int = []      # (w_i, w_{i+1}) inside segment
    pairs_line = []     # (w_last_prev_line, w0_next_line) on same folio

    # lag+2 pairs (m_col) unbroken vs spanning <->
    lag2_unbroken = []
    lag2_across = []

    # k/t before vs immediately after <-> (plus all interior before vs after break in the same line)
    kt_pre_seg = []
    kt_post_seg_first = []
    kt_post_seg_all = []

    prev_folio = None
    prev_line_last = None

    for r in use_lines:
        segs = r["segs"]
        flat = [w for seg in segs for w in seg]
        if prev_folio == r["folio"] and prev_line_last and flat:
            pairs_line.append((prev_line_last, flat[0]))
        prev_folio = r["folio"]
        prev_line_last = flat[-1] if flat else None

        if flat:
            w_first.append(flat[0])
            w_last.append(flat[-1])

        # Track positions with segment index
        pos_list = []
        for si, seg in enumerate(segs):
            for wi, w in enumerate(seg):
                pos_list.append((si, wi, len(seg), w))
                if wi < len(seg) - 1:
                    pairs_int.append((seg[wi], seg[wi + 1]))
                if si > 0 and wi == 0:
                    w_after.append(w)
                    pairs_break.append((segs[si - 1][-1], w))
                if si < len(segs) - 1 and wi == len(seg) - 1:
                    w_before.append(w)
                # Strict interior (neither line edge nor break edge)
                is_edge = (si == 0 and wi == 0) or (si == len(segs) - 1 and wi == len(seg) - 1) or (wi == 0 and si > 0) or (wi == len(seg) - 1 and si < len(segs) - 1)
                if not is_edge:
                    w_int.append(w)

        # lag+2 pairs within same line
        for idx in range(len(pos_list) - 2):
            si1, _, _, w1 = pos_list[idx]
            si2, _, _, w2 = pos_list[idx + 2]
            m1, m2 = pme_m_col(w1), pme_m_col(w2)
            if si1 == si2:
                lag2_unbroken.append((m1, m2))
            elif si2 == si1 + 1:
                lag2_across.append((m1, m2))

        # k/t before vs after first `<->` in break-bearing lines
        if len(segs) >= 2:
            pre_kt = [gallows_kt(w) for w in segs[0][1:] if gallows_kt(w)]  # excl w0
            post_kt = [gallows_kt(w) for w in segs[1][:-1] if gallows_kt(w)]  # excl line end
            if pre_kt and post_kt:
                kt_pre_seg.extend([1 if g == "t" else 0 for g in pre_kt])
                kt_post_seg_first.append(1 if post_kt[0] == "t" else 0)
                kt_post_seg_all.extend([1 if g == "t" else 0 for g in post_kt])

    def right_stats(ws: list[str]) -> str:
        n = max(1, len(ws))
        m_pct = 100.0 * sum(1 for w in ws if w.endswith("m")) / n
        ry_pct = 100.0 * sum(1 for w in ws if w.endswith(("ry", "ly"))) / n
        ol_pct = 100.0 * sum(1 for w in ws if w.endswith(("ol", "or"))) / n
        y_pct = 100.0 * sum(1 for w in ws if w.endswith("y")) / n
        mlen = float(np.mean([len(w) for w in ws])) if ws else 0.0
        return f"n={len(ws):4d} len={mlen:4.2f} -m={m_pct:4.1f}% -ry/ly={ry_pct:4.1f}% -ol/or={ol_pct:4.1f}% -y={y_pct:4.1f}%"

    def left_stats(ws: list[str]) -> tuple[str, Counter]:
        n = max(1, len(ws))
        q_pct = 100.0 * sum(1 for w in ws if w.startswith("q")) / n
        d_pct = 100.0 * sum(1 for w in ws if w.startswith("d")) / n
        y_pct = 100.0 * sum(1 for w in ws if w.startswith("y")) / n
        s_pct = 100.0 * sum(1 for w in ws if w.startswith("s")) / n
        o_pct = 100.0 * sum(1 for w in ws if w.startswith("o")) / n
        ch_pct = 100.0 * sum(1 for w in ws if w.startswith(("ch", "sh"))) / n
        c1 = Counter(w[0] for w in ws if w)
        return f"n={len(ws):4d} q-={q_pct:4.1f}% d-={d_pct:4.1f}% y-={y_pct:4.1f}% s-={s_pct:4.1f}% o-={o_pct:4.1f}% ch/sh={ch_pct:4.1f}%", c1

    print(f"\n=== {label} (folios w/ breaks={len(break_folios)}, breaks={len(pairs_break)}) ===")
    print("  [RIGHT-EDGE CHECK: w_before_<-> vs w_last vs w_int]")
    print(f"    w_int        : {right_stats(w_int)}")
    print(f"    w_before_<-> : {right_stats(w_before)}")
    print(f"    w_last (end) : {right_stats(w_last)}")

    s_int, c_int = left_stats(w_int)
    s_aft, c_aft = left_stats(w_after)
    s_w0, c_w0 = left_stats(w_first)
    print("  [LEFT-EDGE CHECK: w_after_<-> vs w0 vs w_int]")
    print(f"    w_int        : {s_int}")
    print(f"    w_after_<->  : {s_aft}  | cos(after,w0)={cos_dist(c_aft, c_w0):.3f} vs cos(after,int)={cos_dist(c_aft, c_int):.3f}")
    print(f"    w0 (start)   : {s_w0}")

    print("  [SEAM CHECK ACROSS <-> vs INTERIOR vs LINE-BREAK (500x perm)]")
    for plbl, plist in [("INTERIOR ", pairs_int), ("ACROSS<->", pairs_break), ("LINE-BRK ", pairs_line)]:
        if len(plist) < 20:
            continue
        mi_obs, mi_null, mi_p = mi_perm_test([(a[-1], b[0]) for a, b in plist], n_perm=500)
        yp1, yp0, ydiff, yp = diff_perm_test([1 if a.endswith("y") else 0 for a, _ in plist], [1 if b.startswith("q") else 0 for _, b in plist], n_perm=500)
        bp1, bp0, bdiff, bp = diff_perm_test([1 if ("sh" in a or "ch" in a) else 0 for a, _ in plist], [1 if b.startswith("q") else 0 for _, b in plist], n_perm=500)
        print(
            f"    {plbl} (n={len(plist):4d}) | MI(last;first)={mi_obs:5.1f} (ex {mi_obs-mi_null:+5.1f}, p={mi_p:3d}/500) | "
            f"-y->q: {yp1:4.1f}% vs {yp0:4.1f}% ({ydiff:+5.1f}, p={yp:3d}) | "
            f"bch->q: {bp1:4.1f}% vs {bp0:4.1f}% ({bdiff:+5.1f}, p={bp:3d})"
        )

    # Check lag+2 M_col echo unbroken vs across `<->` (against within-group shuffle)
    def match_rate_perm(plist, n_perm=500, seed=11):
        if len(plist) < 20:
            return 0.0, 0.0, 0.0, n_perm
        obs = 100.0 * sum(1 for a, b in plist if a == b) / len(plist)
        xs = [a for a, _ in plist]
        ys = [b for _, b in plist]
        rng = random.Random(seed)
        nulls = []
        for _ in range(n_perm):
            rng.shuffle(ys)
            nulls.append(100.0 * sum(1 for a, b in zip(xs, ys) if a == b) / len(plist))
        mu = float(np.mean(nulls))
        return obs, mu, obs - mu, sum(1 for v in nulls if v >= obs)

    u_o, u_m, u_d, u_p = match_rate_perm(lag2_unbroken)
    a_o, a_m, a_d, a_p = match_rate_perm(lag2_across)
    print(
        f"  [LAG+2 M_col ECHO]: UNBROKEN (n={len(lag2_unbroken):4d}) {u_o:4.2f}% vs {u_m:4.2f}% (ex {u_d:+5.2f}pp, p={u_p:3d}/500) | "
        f"ACROSS<-> (n={len(lag2_across):3d}) {a_o:4.2f}% vs {a_m:4.2f}% (ex {a_d:+5.2f}pp, p={a_p:3d}/500)"
    )
    if kt_pre_seg and kt_post_seg_all:
        print(
            f"  [k->t ACROSS <->]: pre_seg t={100*np.mean(kt_pre_seg):4.1f}% (n={len(kt_pre_seg)}) -> "
            f"1st_gal_after t={100*np.mean(kt_post_seg_first):4.1f}% (n={len(kt_post_seg_first)}) | "
            f"all_post_seg t={100*np.mean(kt_post_seg_all):4.1f}% (n={len(kt_post_seg_all)})"
        )


def main():
    print("=== M65: Natural Experiment on Inline Drawing Breaks `<->` (A35, ZL & IT, Currier B & A) ===")
    lang_map = get_zl_lang_map()

    b_zl = load_segmented_lines(ZL_PATH, lang_map, "B")
    b_it = load_segmented_lines(IT_PATH, lang_map, "B")
    a_zl = load_segmented_lines(ZL_PATH, lang_map, "A")
    a_it = load_segmented_lines(IT_PATH, lang_map, "A")

    # Calibration on break-bearing folios of Currier B ZL
    b_brk_folios = {r["folio"] for r in b_zl if len(r["segs"]) >= 2}
    tpl = [r for r in b_zl if r["folio"] in b_brk_folios]
    p_rst, ok1, tot1 = M65BreakResetWheel("RESET", seed=6501).generate(tpl)
    p_cnt, ok2, tot2 = M65BreakResetWheel("CONTINUOUS", seed=6502).generate(tpl)
    assert ok1 == tot1 and ok2 == tot2
    print(f"Calibration RT 100% PASS: PLANT_RESET ({ok1}/{tot1}), PLANT_CONTINUOUS ({ok2}/{tot2})")

    analyze_corpus("PLANT_RESET (100% RT)", p_rst, restrict_to_break_folios=False)
    analyze_corpus("PLANT_CONTINUOUS (100% RT)", p_cnt, restrict_to_break_folios=False)
    analyze_corpus("CURRIER_B_ZL", b_zl)
    analyze_corpus("CURRIER_B_IT", b_it)
    analyze_corpus("CURRIER_A_ZL", a_zl)
    analyze_corpus("CURRIER_A_IT", a_it)


if __name__ == "__main__":
    main()
