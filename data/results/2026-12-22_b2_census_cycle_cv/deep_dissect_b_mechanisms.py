#!/usr/bin/env python3
"""Deep mechanistic dissection of Currier B's two surviving strict signatures:
  (A) Extreme word-length clustering (len_med / len_ext_3v6 L1 = +12..+16 sigma)
  (B) Sharp end_y_vs_n Lag-2 tent peak (L2 = +8.4..+8.6 sigma > L1 & L3)

Tests inside BOTH ZL3b-n and IT2a-n under strict parsing (split <->, merge ','):
1. Within-folio word perm vs POSITION-PRESERVING within-folio perm vs WITHIN-LINE word perm
   (Crucial: separates adjacent word-to-word clustering from between-line length regimes!)
2. Excluding top-20 frequent words; excluding all qo- words; interior words only (drop pos0 & last)
3. Stratified by Section (B/S/H/T/P) and Hand (H2/H3)
4. Exact top-15 (end_i, end_{i+1}, end_{i+2}) triples driving the y/n Lag-2 tent peak + mean word length
   at pos0..pos8 + within-line vs between-line word-length variance ratio (ANOVA-style).
5. Also checks whether top-20-excluded words STILL show length clustering & y/n L2 peak!
"""
from __future__ import annotations

import json
import random
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

AUDIT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(AUDIT_DIR))
import path_a_local_audit as pa  # noqa: E402

DATA_DIR = pa.DATA_DIR


def load_pages_with_meta(path: Path, lang_filter: str, merge_commas: bool, split_drawings: bool) -> list[dict]:
    meta_hdr = {}
    pages_map = defaultdict(list)
    order = []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not raw or raw.startswith("#"):
            continue
        hm = pa.HEADER_RE.match(raw)
        if hm:
            meta_hdr[hm.group(1)] = dict(pa.META_KV_RE.findall(hm.group(2)))
            continue
        lm = pa.LOCUS_RE.match(raw)
        if not lm:
            continue
        page, lno, tag, body = lm.group(1), int(lm.group(2)), lm.group(3), lm.group(4)
        if "P" not in tag or meta_hdr.get(page, {}).get("L") != lang_filter:
            continue
        stripped = pa.COMMENT_RE.sub("", body).replace("<%>", "").replace("<$>", "").replace("<~>", "")
        segs = stripped.split("<->") if split_drawings else [stripped.replace("<->", ".")]
        for si, seg in enumerate(segs):
            if merge_commas:
                parts = seg.replace(",", "").split(".")
            else:
                parts = pa.re.split(r"[.,]", seg)
            ws = []
            for part in parts:
                w = pa.ALT_RE.sub(r"\1", pa.CURLY_RE.sub(r"\1", part)).replace("'", "").strip()
                if w and "?" not in w and "@" not in w and "<" not in w and ">" not in w:
                    ws.append(w)
            if not ws:
                continue
            if page not in pages_map:
                order.append(page)
            pages_map[page].append({"line_no": lno, "seg": si, "words": ws})
    return [{"page": p, "hand": meta_hdr[p].get("H", "?"), "section": meta_hdr[p].get("I", "?"), "lines": pages_map[p]} for p in order]


def autocorr_nulls(pages: list[dict], fn, null_mode: str, n_perms: int = 400, seed: int = 101) -> dict:
    """null_mode: 'folio' | 'within_line' | 'pos_pres_folio'"""
    rng = random.Random(seed)
    obs = [0, 0, 0]
    tots = [0, 0, 0]
    # Precompute
    for pg in pages:
        for ln in pg["lines"]:
            vs = [fn(w) for w in ln["words"]]
            L = len(vs)
            for lag in (1, 2, 3):
                for i in range(L - lag):
                    a, b = vs[i], vs[i + lag]
                    if a != -1 and b != -1:
                        tots[lag - 1] += 1
                        if a == b:
                            obs[lag - 1] += 1
    if tots[0] < 100 or tots[1] < 100:
        return {"L1": None, "L2": None, "L3": None, "n_l1": tots[0]}

    null = np.zeros((3, n_perms))
    # Structure per page
    pg_struct = []
    for pg in pages:
        lv = [[fn(w) for w in ln["words"]] for ln in pg["lines"]]
        pg_struct.append(lv)

    for pi in range(n_perms):
        c = [0, 0, 0]
        for lv in pg_struct:
            if null_mode == "within_line":
                sh_lines = []
                for vs in lv:
                    s = vs[:]
                    rng.shuffle(s)
                    sh_lines.append(s)
            elif null_mode == "pos_pres_folio":
                # Shuffle each column position across lines in the folio
                maxL = max((len(vs) for vs in lv), default=0)
                sh_lines = [vs[:] for vs in lv]
                for col in range(maxL):
                    idxs = [ri for ri, vs in enumerate(lv) if col < len(vs)]
                    if len(idxs) > 1:
                        vals = [lv[ri][col] for ri in idxs]
                        rng.shuffle(vals)
                        for ri, val in zip(idxs, vals):
                            sh_lines[ri][col] = val
            else:  # 'folio'
                flat = [x for vs in lv for x in vs]
                rng.shuffle(flat)
                sh_lines = []
                idx = 0
                for vs in lv:
                    L = len(vs)
                    sh_lines.append(flat[idx : idx + L])
                    idx += L
            for seg in sh_lines:
                L = len(seg)
                for lag in (1, 2, 3):
                    for i in range(L - lag):
                        a, b = seg[i], seg[i + lag]
                        if a != -1 and b != -1 and a == b:
                            c[lag - 1] += 1
        null[0, pi], null[1, pi], null[2, pi] = c[0], c[1], c[2]

    out = {"n_l1": tots[0]}
    for lag in (1, 2, 3):
        mu, sd = float(null[lag - 1].mean()), float(null[lag - 1].std() + 1e-12)
        out[f"L{lag}"] = round((obs[lag - 1] - mu) / sd, 2)
        out[f"L{lag}_obs_pct"] = round(100.0 * obs[lag - 1] / tots[lag - 1], 2)
        out[f"L{lag}_null_pct"] = round(100.0 * mu / tots[lag - 1], 2)
    return out


def line_len_regime_stats(pages: list[dict]) -> dict:
    # Continuous word-length correlation + between-line variance ratio
    all_l = []
    line_means = []
    line_vars_w = []
    pos_means = defaultdict(list)
    len_pairs_l1 = []
    for pg in pages:
        for ln in pg["lines"]:
            ws = ln["words"]
            ls = [len(w) for w in ws]
            all_l.extend(ls)
            if len(ls) >= 3:
                line_means.append(float(np.mean(ls)))
                line_vars_w.append(float(np.var(ls)))
            for i, L in enumerate(ls):
                if i < 10:
                    pos_means[i].append(L)
            for i in range(len(ls) - 1):
                len_pairs_l1.append((ls[i], ls[i + 1]))
    arr_a = np.array([a for a, _ in len_pairs_l1], dtype=float)
    arr_b = np.array([b for _, b in len_pairs_l1], dtype=float)
    r_raw = float(np.corrcoef(arr_a, arr_b)[0, 1])
    total_var = float(np.var(all_l))
    within_var = float(np.mean(line_vars_w))
    between_var = float(np.var(line_means))
    # Also compute lag-1 correlation INSIDE folio lines using raw lengths vs line-centered lengths
    centered_a, centered_b = [], []
    for pg in pages:
        for ln in pg["lines"]:
            ws = ln["words"]
            if len(ws) >= 4:
                ls = np.array([len(w) for w in ws], dtype=float)
                m = ls.mean()
                for i in range(len(ls) - 1):
                    centered_a.append(ls[i] - m)
                    centered_b.append(ls[i + 1] - m)
    # Expected negative bias of centered lag-1 r on random length L is ~ -1/(L-1); compute exact within-line perm mean!
    rng = random.Random(42)
    null_rs = []
    raw_lines = [[len(w) for w in ln["words"]] for pg in pages for ln in pg["lines"] if len(ln["words"]) >= 3]
    for _ in range(100):
        pa_l, pb_l = [], []
        for ls in raw_lines:
            s = ls[:]
            rng.shuffle(s)
            pa_l.extend(s[:-1])
            pb_l.extend(s[1:])
        null_rs.append(float(np.corrcoef(pa_l, pb_l)[0, 1]))
    return {
        "raw_len_pearson_r_l1": round(r_raw, 4),
        "within_line_perm_r_mean": round(float(np.mean(null_rs)), 4),
        "excess_r_above_within_line": round(r_raw - float(np.mean(null_rs)), 4),
        "total_word_len_var": round(total_var, 3),
        "mean_within_line_var": round(within_var, 3),
        "between_line_mean_var": round(between_var, 3),
        "between_share_ratio": round(between_var / total_var, 3),
        "mean_len_by_pos0_to_9": {str(i): round(float(np.mean(pos_means[i])), 2) for i in range(10) if pos_means[i]},
    }


def main() -> None:
    t0 = time.time()
    report = {}
    for ed, path, mc in (("ZL_B_strict", pa.ZL_PATH, True), ("IT_B_strict", pa.IT_PATH, False)):
        pages = load_pages_with_meta(path, "B", merge_commas=mc, split_drawings=True)
        all_ws = [w for pg in pages for ln in pg["lines"] for w in ln["words"]]
        med_len = float(np.median([len(w) for w in all_ws]))
        top20 = {w for w, _ in Counter(all_ws).most_common(20)}

        f_len = lambda w: 0 if len(w) <= med_len else 1
        f_len_no20 = lambda w: -1 if w in top20 else (0 if len(w) <= med_len else 1)
        f_len_noqo = lambda w: -1 if w.startswith("qo") else (0 if len(w) <= med_len else 1)
        f_len_ext = lambda w: 0 if len(w) <= 3 else (1 if len(w) >= 6 else -1)
        f_yn = lambda w: 0 if w[-1] == "y" else (1 if w[-1] == "n" else -1)
        f_yn_no20 = lambda w: -1 if w in top20 else (0 if w[-1] == "y" else (1 if w[-1] == "n" else -1))
        f_yn_noqo = lambda w: -1 if w.startswith("qo") else (0 if w[-1] == "y" else (1 if w[-1] == "n" else -1))

        # Interior-only lines (strip pos0 and line-last!)
        interior_pages = [
            {**pg, "lines": [{**ln, "words": ln["words"][1:-1]} for ln in pg["lines"] if len(ln["words"]) >= 5]}
            for pg in pages
        ]

        # By section
        sec_res = {}
        for sec in ("B", "S", "H", "T", "P"):
            sub = [pg for pg in pages if pg["section"] == sec]
            nw = sum(len(ln["words"]) for pg in sub for ln in pg["lines"])
            if nw >= 400:
                sec_res[sec] = {
                    "n_tok": nw,
                    "len_folio": autocorr_nulls(sub, f_len, "folio", 300),
                    "len_within_line": autocorr_nulls(sub, f_len, "within_line", 300),
                    "yn_folio": autocorr_nulls(sub, f_yn, "folio", 300),
                    "yn_pos_pres": autocorr_nulls(sub, f_yn, "pos_pres_folio", 300),
                }

        # Exact top-15 (end_i, end_{i+1}, end_{i+2}) triples where end_i == 'y' and end_{i+2} == 'y'
        trip_y_x_y = Counter()
        trip_len_x = defaultdict(list)
        w_mid_when_y_y = Counter()
        for pg in pages:
            for ln in pg["lines"]:
                ws = ln["words"]
                for i in range(len(ws) - 2):
                    a, b, c = ws[i], ws[i + 1], ws[i + 2]
                    if a[-1] == "y" and c[-1] == "y":
                        trip_y_x_y[b[-1]] += 1
                        w_mid_when_y_y[b] += 1
                        trip_len_x[b[-1]].append(len(b))
        # Baseline single-char ending distribution in interior words
        end_base = Counter(w[-1] for pg in pages for ln in pg["lines"] for w in ln["words"][1:-1])
        tot_base = sum(end_base.values())
        tot_yxy = sum(trip_y_x_y.values())
        yxy_lift = []
        for ch, cnt in trip_y_x_y.most_common(12):
            base_p = end_base[ch] / tot_base
            obs_p = cnt / tot_yxy
            yxy_lift.append({"mid_end": ch, "cnt": cnt, "obs_pct": round(100 * obs_p, 1), "base_pct": round(100 * base_p, 1), "lift": round(obs_p / max(1e-9, base_p), 2), "mean_len": round(float(np.mean(trip_len_x[ch])), 2)})

        # Exact top-15 (len_i, len_{i+1}) bigrams vs independence
        # Plus check length-regime correlation on lines >= 3
        report[ed] = {
            "n_pages": len(pages),
            "n_tok": len(all_ws),
            "med_len": med_len,
            "top20_words": sorted(list(top20)),
            "len_med_nulls": {
                "folio": autocorr_nulls(pages, f_len, "folio", 400),
                "pos_pres_folio": autocorr_nulls(pages, f_len, "pos_pres_folio", 400),
                "within_line": autocorr_nulls(pages, f_len, "within_line", 400),
                "excl_top20_folio": autocorr_nulls(pages, f_len_no20, "folio", 400),
                "excl_top20_within_line": autocorr_nulls(pages, f_len_no20, "within_line", 400),
                "excl_qo_folio": autocorr_nulls(pages, f_len_noqo, "folio", 400),
                "interior_only_folio": autocorr_nulls(interior_pages, f_len, "folio", 400),
                "interior_only_within_line": autocorr_nulls(interior_pages, f_len, "within_line", 400),
            },
            "len_ext_nulls": {
                "folio": autocorr_nulls(pages, f_len_ext, "folio", 400),
                "within_line": autocorr_nulls(pages, f_len_ext, "within_line", 400),
                "excl_top20_within_line": autocorr_nulls(pages, lambda w: -1 if w in top20 else f_len_ext(w), "within_line", 400),
            },
            "yn_nulls": {
                "folio": autocorr_nulls(pages, f_yn, "folio", 400),
                "pos_pres_folio": autocorr_nulls(pages, f_yn, "pos_pres_folio", 400),
                "within_line": autocorr_nulls(pages, f_yn, "within_line", 400),
                "excl_top20_folio": autocorr_nulls(pages, f_yn_no20, "folio", 400),
                "excl_qo_folio": autocorr_nulls(pages, f_yn_noqo, "folio", 400),
                "excl_qo_within_line": autocorr_nulls(pages, f_yn_noqo, "within_line", 400),
                "interior_only_folio": autocorr_nulls(interior_pages, f_yn, "folio", 400),
            },
            "regime_stats": line_len_regime_stats(pages),
            "by_section": sec_res,
            "y_X_y_middle_ending_lift": yxy_lift,
            "y_X_y_top15_middle_words": w_mid_when_y_y.most_common(15),
        }

    dest = AUDIT_DIR / "deep_dissect_b_out.json"
    dest.write_text(json.dumps({"meta": {"runtime_s": round(time.time() - t0, 2)}, "results": report}, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"WROTE {dest} in {round(time.time() - t0, 2)}s")


if __name__ == "__main__":
    main()
