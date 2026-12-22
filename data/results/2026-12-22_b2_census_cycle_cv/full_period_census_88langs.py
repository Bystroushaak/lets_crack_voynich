#!/usr/bin/env python3
"""Full 677-text / 88-language local period census on the 4 FROZEN Currier B coordinates.

Zero new metric fishing — strictly evaluates the exact 4 coordinates surviving Path A:
  1. skip_pos0 cross-line MI z-score (B strict = -0.89 / -1.17)
  2. len_ext_3v6 L1 AND len_med L1 z-scores (B strict = +11.86..+15.61 / +12.26..+15.25)
  3. end_top2 tent peak = L2 - max(L1, L3) (B strict = +3.74 / +4.16)
  4. L1 edit=1 echo delta_e1_pp + prefix share pref% (B strict = +0.75..+0.86 pp, 42.7-44.1%)

Universal cleaning: NFKC, strip combining marks (Category M) + bidi/format (Cf),
strip Hebrew geresh/gershayim/maqaf/paseq/sof-pasuq (\u05f3\u05f4\u05be\u05c0\u05c3),
strip XML/HTML tags, skip Persian Mansuri lines 1-9 CIP cataloging header.
Lineation rule: keep REAL newlines if >=30% of non-empty lines have 3-20 words;
otherwise mark is_real_lines=False and slice into prose chunks of 9 words.
Skips unspaced character runs (e.g. raw Chinese) where median word len > 15 or tok < 2000.

Runs fast with vectorized NumPy + ProcessPoolExecutor across local CPU cores (0 CCUs!).
"""
from __future__ import annotations

import json
import os
import re
import time
import unicodedata
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

AUDIT_DIR = Path(__file__).resolve().parent
PERIOD_DIR = AUDIT_DIR.parents[2] / "period"

WORD_UNI_RE = re.compile(r"[^\W\d_]+", re.UNICODE)
HEB_JOIN_PUNCT_RE = re.compile(r"[\u05f3\u05f4\u05be\u05c0\u05c3]")
HTML_TAG_RE = re.compile(r"<[^>]+>")


def _fast_ed1(a: str, b: str) -> bool:
    if a == b:
        return False
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la == lb:
        d = 0
        for x, y in zip(a, b):
            if x != y:
                d += 1
                if d > 1:
                    return False
        return d == 1
    if la > lb:
        a, b = b, a
        la, lb = lb, la
    i = j = d = 0
    while i < la and j < lb:
        if a[i] == b[j]:
            i += 1
            j += 1
        else:
            d += 1
            j += 1
            if d > 1:
                return False
    return True


def _pref_or_end(a: str, b: str) -> str:
    la, lb = len(a), len(b)
    if la == lb:
        pos = -1
        for i in range(la):
            if a[i] != b[i]:
                pos = i
                break
        if pos == 0:
            return "pref"
        if pos == la - 1:
            return "end"
        return "mid"
    short, long_ = (a, b) if la < lb else (b, a)
    pos = len(short)
    for i in range(len(short)):
        if short[i] != long_[i]:
            pos = i
            break
    if pos == 0:
        return "pref"
    if pos == len(short):
        return "end"
    return "mid"


def _mi_bits_fast(xs: np.ndarray, ys: np.ndarray, k_dim: int) -> float:
    n = len(xs)
    if n == 0:
        return 0.0
    keys = xs * k_dim + ys
    _, cnts = np.unique(keys, return_counts=True)
    px = np.bincount(xs, minlength=k_dim).astype(np.float64) / n
    py = np.bincount(ys, minlength=k_dim).astype(np.float64) / n
    # Compute joint entropy & marginal entropies cleanly (H(X)+H(Y)-H(X,Y))
    p_xy = cnts.astype(np.float64) / n
    hx = -float(np.sum(px[px > 0] * np.log2(px[px > 0])))
    hy = -float(np.sum(py[py > 0] * np.log2(py[py > 0])))
    hxy = -float(np.sum(p_xy * np.log2(p_xy)))
    return hx + hy - hxy


def _vec_binary_l123(pages_lens: list[list[int]], pages_vals: list[np.ndarray], n_perms: int = 200, seed: int = 11) -> tuple[float | None, float | None, float | None]:
    rng = np.random.default_rng(seed)
    # Build lag offset index pairs per page
    obs = np.zeros(3, dtype=np.float64)
    tot = np.zeros(3, dtype=np.float64)
    pg_segs = []
    for lens, arr in zip(pages_lens, pages_vals):
        a_list = [[], [], []]
        b_list = [[], [], []]
        idx = 0
        for L in lens:
            for lag in (1, 2, 3):
                if L > lag:
                    i0 = np.arange(idx, idx + L - lag, dtype=np.int32)
                    a_list[lag - 1].append(i0)
                    b_list[lag - 1].append(i0 + lag)
            idx += L
        pa = [np.concatenate(x) if x else np.empty(0, dtype=np.int32) for x in a_list]
        pb = [np.concatenate(x) if x else np.empty(0, dtype=np.int32) for x in b_list]
        for lag in range(3):
            if len(pa[lag]):
                va, vb = arr[pa[lag]], arr[pb[lag]]
                m = (va != -1) & (vb != -1)
                tot[lag] += int(m.sum())
                obs[lag] += int((va[m] == vb[m]).sum())
        pg_segs.append((arr, pa, pb))
    if tot[0] < 200 or tot[1] < 200:
        return None, None, None
    null = np.zeros((3, n_perms), dtype=np.float64)
    for pi in range(n_perms):
        for arr, pa, pb in pg_segs:
            sh = rng.permutation(arr)
            for lag in range(3):
                if len(pa[lag]):
                    va, vb = sh[pa[lag]], sh[pb[lag]]
                    null[lag, pi] += int(((va != -1) & (va == vb)).sum())
    zs = []
    for lag in range(3):
        mu = float(null[lag].mean())
        sd = float(null[lag].std() + 1e-12)
        zs.append(round((float(obs[lag]) - mu) / sd, 2))
    return zs[0], zs[1], zs[2]


def process_file(fp_str: str) -> dict:
    path = Path(fp_str)
    lang = path.name.split("_")[0]
    try:
        raw_lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception as e:
        return {"file": path.name, "lang": lang, "skipped": f"read_err:{e}"}
    if path.name == "persian_ibn_ilyas_kifaya_mansuri.txt":
        raw_lines = raw_lines[9:]
    txt = unicodedata.normalize("NFKC", "\n".join(raw_lines)).replace("ſ", "s")
    txt = "".join(ch for ch in txt if not unicodedata.category(ch).startswith("M") and unicodedata.category(ch) != "Cf")
    txt = HEB_JOIN_PUNCT_RE.sub("", txt)
    txt = HTML_TAG_RE.sub(" ", txt)

    nonempty = [ln.strip() for ln in txt.splitlines() if ln.strip()]
    if not nonempty:
        return {"file": path.name, "lang": lang, "skipped": "empty"}
    raw_wcs = [len(WORD_UNI_RE.findall(ln)) for ln in nonempty[:500]]
    pct_real = sum(1 for c in raw_wcs if 3 <= c <= 20) / max(1, len(raw_wcs))
    is_real_lines = pct_real >= 0.30

    lines: list[list[str]] = []
    tot_w = 0
    if is_real_lines:
        for ln in nonempty:
            ws = [w.lower() for w in WORD_UNI_RE.findall(ln) if w]
            if 3 <= len(ws) <= 20:
                lines.append(ws)
                tot_w += len(ws)
                if tot_w >= 20000:
                    break
    else:
        ws = [w.lower() for w in WORD_UNI_RE.findall(txt) if w][:20000]
        lim = (len(ws) // 9) * 9
        lines = [ws[i : i + 9] for i in range(0, lim, 9)]
        tot_w = lim

    if tot_w < 2000 or len(lines) < 100:
        return {"file": path.name, "lang": lang, "skipped": f"too_short({tot_w}w,{len(lines)}ln)"}
    all_ws = [w for ln in lines for w in ln]
    med_len = float(np.median([len(w) for w in all_ws]))
    if med_len > 15:
        return {"file": path.name, "lang": lang, "skipped": f"unspaced_cjk_medlen({med_len:.1f})"}

    # Page blocks of 28 lines
    lpp = 28
    pages = [lines[i : i + lpp] for i in range(0, len(lines), lpp) if len(lines[i : i + lpp]) >= 6]
    if len(pages) < 3:
        return {"file": path.name, "lang": lang, "skipped": "too_few_pages"}

    # 1. Cross-line skip_pos0 MI z (200 within-folio line perms, top-160 vocab)
    vocab_top = {w: i for i, (w, _) in enumerate(Counter(all_ws).most_common(160))}
    oov = len(vocab_top)
    k_dim = oov + 1
    rng = np.random.default_rng(999)
    xs_obs, ys_obs, p_last, p_w1 = [], [], [], []
    for blk in pages:
        la = np.array([vocab_top.get(ln[-1], oov) for ln in blk], dtype=np.int32)
        w1 = np.array([vocab_top.get(ln[1], oov) if len(ln) > 1 else oov for ln in blk], dtype=np.int32)
        xs_obs.append(la[:-1])
        ys_obs.append(w1[1:])
        p_last.append(la)
        p_w1.append(w1)
    x_cat, y_cat = np.concatenate(xs_obs), np.concatenate(ys_obs)
    obs_mi = _mi_bits_fast(x_cat, y_cat, k_dim)
    null_mi = np.zeros(200, dtype=np.float64)
    for pi in range(200):
        px_l, py_l = [], []
        for la, w1 in zip(p_last, p_w1):
            ord_i = rng.permutation(len(la))
            px_l.append(la[ord_i[:-1]])
            py_l.append(w1[ord_i[1:]])
        null_mi[pi] = _mi_bits_fast(np.concatenate(px_l), np.concatenate(py_l), k_dim)
    skip_pos0_z = round((obs_mi - float(null_mi.mean())) / (float(null_mi.std()) + 1e-12), 2)

    # 2 & 3. Length clustering (ext 3v6 + med) & top-2 ending tent peak (L2 - max(L1, L3))
    top2_end = [c for c, _ in Counter(w[-1] for w in all_ws if len(w) >= 2).most_common(2)]
    if len(top2_end) < 2:
        return {"file": path.name, "lang": lang, "skipped": "no_top2_end"}
    e0, e1 = top2_end[0], top2_end[1]

    pg_lens = [[len(ln) for ln in blk] for blk in pages]
    pg_ext = [np.array([0 if len(w) <= 3 else (1 if len(w) >= 6 else -1) for ln in blk for w in ln], dtype=np.int8) for blk in pages]
    pg_med = [np.array([0 if len(w) <= med_len else 1 for ln in blk for w in ln], dtype=np.int8) for blk in pages]
    pg_end = [np.array([0 if w[-1] == e0 else (1 if w[-1] == e1 else -1) for ln in blk for w in ln], dtype=np.int8) for blk in pages]

    ext1, ext2, _ = _vec_binary_l123(pg_lens, pg_ext, 200, 11)
    med1, med2, _ = _vec_binary_l123(pg_lens, pg_med, 200, 22)
    en1, en2, en3 = _vec_binary_l123(pg_lens, pg_end, 200, 33)
    tent = round(en2 - max(en1, en3), 2) if (en1 is not None and en2 is not None and en3 is not None) else None

    # 4. L1 edit=1 delta vs within-folio shuffled baseline (1 pass deterministic) & pref%
    rng2 = np.random.default_rng(55)
    n_pairs = n_ed1 = n_pref = n_sh_ed1 = 0
    for blk in pages:
        for ln in blk:
            for i in range(len(ln) - 1):
                a, b = ln[i], ln[i + 1]
                n_pairs += 1
                if _fast_ed1(a, b):
                    n_ed1 += 1
                    if _pref_or_end(a, b) == "pref":
                        n_pref += 1
        flat = [w for ln in blk for w in ln]
        perm = rng2.permutation(len(flat))
        idx = 0
        for ln in blk:
            L = len(ln)
            for i in range(L - 1):
                if _fast_ed1(flat[perm[idx + i]], flat[perm[idx + i + 1]]):
                    n_sh_ed1 += 1
            idx += L
    d_e1_pp = round(100.0 * (n_ed1 - n_sh_ed1) / max(1, n_pairs), 2)
    pref_pct = round(100.0 * n_pref / max(1, n_ed1), 1) if n_ed1 else 0.0

    # Joint B-likeness score (strict B: sk0~-1, med1~+13.8, ext1~+13.7, tent~+4.0, dE1~+0.8, pref~43%)
    hit_sk0 = (skip_pos0_z is not None and abs(skip_pos0_z) <= 2.0)
    hit_len = (med1 is not None and med1 >= 8.0 and ext1 is not None and ext1 >= 8.0)
    hit_tent = (tent is not None and tent >= 2.0)
    hit_ed = (d_e1_pp >= 0.3 and 30.0 <= pref_pct <= 58.0)
    hits = int(hit_sk0) + int(hit_len) + int(hit_tent) + int(hit_ed)

    return {
        "file": path.name,
        "lang": lang,
        "real_lines": is_real_lines,
        "n_tok": tot_w,
        "med_len": med_len,
        "sk0": skip_pos0_z,
        "extL1": ext1,
        "medL1": med1,
        "end_chars": f"{e0}/{e1}",
        "eL1": en1,
        "eL2": en2,
        "eL3": en3,
        "tent": tent,
        "dE1": d_e1_pp,
        "pref": pref_pct,
        "n_ed1": n_ed1,
        "hits4": hits,
    }


def main() -> None:
    t0 = time.time()
    files = sorted(str(p) for p in PERIOD_DIR.glob("*.txt"))
    n_workers = min(8, max(2, (os.cpu_count() or 4) - 2))
    print(f"START census files={len(files)} workers={n_workers}", flush=True)
    rows = []
    skipped = []
    done = 0
    with ProcessPoolExecutor(max_workers=n_workers) as ex:
        futs = [ex.submit(process_file, fp) for fp in files]
        for fut in as_completed(futs):
            r = fut.result()
            done += 1
            if "skipped" in r:
                skipped.append(r)
            else:
                rows.append(r)
            if done % 100 == 0 or done == len(files):
                print(f"  progress {done}/{len(files)} ({round(time.time() - t0, 1)}s) valid={len(rows)} skip={len(skipped)}", flush=True)

    # Sort best candidates: first by hits4 desc, then tent+medL1
    rows.sort(key=lambda r: (-(r["hits4"]), -((r["medL1"] or -99) + 2.0 * (r["tent"] or -99))))
    out = {
        "meta": {"runtime_s": round(time.time() - t0, 2), "total_files": len(files), "valid": len(rows), "skipped": len(skipped)},
        "summary": {
            "hit_4_of_4": sum(1 for r in rows if r["hits4"] == 4),
            "hit_3_of_4": sum(1 for r in rows if r["hits4"] == 3),
            "hit_2_of_4": sum(1 for r in rows if r["hits4"] == 2),
            "both_len_ge_8": sum(1 for r in rows if (r["medL1"] or -99) >= 8.0 and (r["extL1"] or -99) >= 8.0),
            "tent_ge_2": sum(1 for r in rows if (r["tent"] or -99) >= 2.0),
            "sk0_abs_le_2": sum(1 for r in rows if abs(r["sk0"]) <= 2.0),
            "real_line_count": sum(1 for r in rows if r["real_lines"]),
        },
        "top40": rows[:40],
        "top_len": sorted([r for r in rows if r["medL1"] is not None], key=lambda r: -r["medL1"])[:20],
        "top_tent": sorted([r for r in rows if r["tent"] is not None], key=lambda r: -r["tent"])[:20],
        "skipped": skipped,
        "all_rows": rows,
    }
    dest = AUDIT_DIR / "full_period_census_out.json"
    dest.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"DONE in {out['meta']['runtime_s']}s SUMMARY={out['summary']}", flush=True)


if __name__ == "__main__":
    main()
