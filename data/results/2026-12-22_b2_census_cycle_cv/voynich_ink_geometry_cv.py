#!/usr/bin/env python3
"""Capped automated ink-geometry CV for Yale Beinecke MS 408 (IIIF v2, 1200px).

Tests 3 un-peeked physical ink hypotheses for the pre-specified MS 408 checks across
ALL matched MS 408 text folios (zero Colab CCUs when run locally; identical code
runs in the companion capped Colab .ipynb with hard MAX_MINUTES wall-time stop):

1. I534 Ascender Headroom (H1 vs H2 vs H3, top/paragraph-opening vs body lines)
2. Word-Gap Width Distribution vs ZL3b-n uncertain-comma ',' density
3. Pigment-Occupied Drawing Breaks vs ZL3b-n '<->' break counts

Supports: --mode pilot (4 diverse gold folios + annotated PNG)
          --mode full  (all 184 ZL3b-n-matched folios, polite rate limit, cached)
"""
from __future__ import annotations

import argparse
import json
import math
import re
import time
import urllib.request
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from scipy import ndimage, signal, stats

BASE_DIR = Path(__file__).resolve().parent
CACHE_DIR = BASE_DIR / "img_cache_1200"
OUT_DIR = BASE_DIR / "results"
ZL_PATH = BASE_DIR.parents[2] / "ZL3b-n.txt"
if not ZL_PATH.exists():
    # Fallback for Colab / portable runs
    ZL_PATH = BASE_DIR / "ZL3b-n.txt"

CATALOG_PATH = BASE_DIR / "yale_folio_catalog.json"

GOLD_22 = [
    "f113r", "f105v", "f114r", "f113v", "f22r", "f9v", "f49r", "f88r",
    "f80r", "f76v", "f108v", "f111r", "f75r", "f33v", "f34r", "f26r",
    "f111v", "f76r", "f84r", "f58r", "f1r", "f93r",
]


def parse_zl_folio_counts(zl_path: Path) -> dict[str, dict]:
    """Count P-text words, ',' uncertain spaces, '<->' breaks, and top-line p/f flags."""
    if not zl_path.exists():
        return {}
    locus_re = re.compile(r"^<([a-z0-9]+)\.(\d+),([^>]+)>\s+(.*)$")
    hdr_re = re.compile(r"^<([a-z0-9]+)>\s+<!\s*(.*?)>")
    kv_re = re.compile(r"\$([A-Z])=([A-Za-z0-9?]+)")
    cmt_re = re.compile(r"\{[^}]*\}")
    out: dict[str, dict] = {}
    meta: dict[str, dict] = {}
    for raw in zl_path.read_text(encoding="utf-8", errors="replace").splitlines():
        hm = hdr_re.match(raw)
        if hm:
            meta[hm.group(1)] = dict(kv_re.findall(hm.group(2)))
            continue
        lm = locus_re.match(raw)
        if not lm:
            continue
        f, _, tag, body = lm.group(1), lm.group(2), lm.group(3), lm.group(4)
        if "P" not in tag:
            continue
        clean = cmt_re.sub("", body)
        d = out.setdefault(f, {"n_p_lines": 0, "n_commas": 0, "n_dots": 0, "n_draw_breaks": 0, "n_words": 0, "top_pf": 0, "body_pf": 0, "top_kt": 0, "body_kt": 0})
        d["n_p_lines"] += 1
        d["n_commas"] += clean.count(",")
        d["n_dots"] += clean.count(".")
        d["n_draw_breaks"] += clean.count("<->")
        s_clean = clean.replace("<%>", "").replace("<$>", "").replace("<~>", "").replace("<->", ".")
        parts = [p.strip() for p in re.split(r"[.,]", s_clean) if p.strip() and "?" not in p and "<" not in p]
        d["n_words"] += len(parts)
        is_top = ("<%>") in clean or d["n_p_lines"] == 1
        n_pf = sum(p.count("p") + p.count("f") for p in parts)
        n_kt = sum(p.count("k") + p.count("t") for p in parts)
        if is_top:
            d["top_pf"] += n_pf
            d["top_kt"] += n_kt
        else:
            d["body_pf"] += n_pf
            d["body_kt"] += n_kt
    for f, d in out.items():
        tot_gaps = d["n_commas"] + d["n_dots"]
        d["comma_rate"] = round(d["n_commas"] / max(tot_gaps, 1), 4)
        d["draw_break_per_line"] = round(d["n_draw_breaks"] / max(d["n_p_lines"], 1), 3)
        m = meta.get(f, {})
        d["H"] = m.get("H")
        d["L"] = m.get("L")
        d["I"] = m.get("I")
    return out


def fetch_folio_image(entry: dict, width: int = 1200, delay_s: float = 0.25) -> Path:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    # Use canvas idx + folio so split parts never collide
    p = CACHE_DIR / f"{entry['folio']}_{entry['idx']}.jpg"
    if p.exists() and p.stat().st_size > 10_000:
        return p
    # Check legacy pilot test_f113r_1200.jpg
    if entry["folio"] == "f113r":
        leg = BASE_DIR / "test_f113r_1200.jpg"
        if leg.exists() and leg.stat().st_size > 10_000:
            p.write_bytes(leg.read_bytes())
            return p
    url = f"{entry['iiif_base']}/full/{width},/0/default.jpg"
    req = urllib.request.Request(url, headers={"User-Agent": "VoynichResearchAudit/1.0 (scholarly CV)"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
            if len(raw) < 10_000:
                raise RuntimeError(f"Suspiciously small JPEG: {len(raw)} bytes")
            p.write_bytes(raw)
            time.sleep(delay_s)
            return p
        except Exception:
            if attempt == 2:
                raise
            time.sleep(1.5 * (attempt + 1))
    return p


def analyze_folio_image(img_path: Path, return_debug: bool = False) -> dict:
    rgb = np.asarray(Image.open(img_path).convert("RGB"), dtype=np.float32)
    H, W, _ = rgb.shape
    R, G, B = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    gray = 0.299 * R + 0.587 * G + 0.114 * B

    # 1. Parchment mask: exclude black studio border & dark binding crease
    parch_raw = (gray > 75.0) & (R > 65.0)
    # Keep largest connected component = manuscript leaf
    parch_fill = ndimage.binary_fill_holes(ndimage.binary_closing(parch_raw, iterations=3))
    labeled, n_lab = ndimage.label(parch_fill)
    if n_lab > 1:
        sizes = ndimage.sum(parch_fill, labeled, range(1, n_lab + 1))
        keep_id = int(np.argmax(sizes)) + 1
        page_mask = labeled == keep_id
    else:
        page_mask = parch_fill

    # Erode leaf mask to avoid deckled edge shadow + outer border trim
    erode_px = max(12, int(0.03 * W))
    margin_mask = ndimage.binary_erosion(page_mask, iterations=erode_px)
    # Extra trim along extreme borders (avoid folio numbers, ruler, velvet frame)
    margin_mask[: int(0.052 * H), :] = False
    margin_mask[int(0.945 * H) :, :] = False
    margin_mask[:, : int(0.045 * W)] = False
    margin_mask[:, int(0.955 * W) :] = False

    # 2. Local background illumination (normalized convolution so borders don't darken!)
    m_f = page_mask.astype(np.float32)
    num = ndimage.gaussian_filter(gray * m_f, sigma=24.0)
    den = np.maximum(ndimage.gaussian_filter(m_f, sigma=24.0), 1e-4)
    bg = num / den
    ink_score = (bg - gray) / np.maximum(bg, 45.0)

    # 3. Pigment mask (green/blue/red/ochre drawings, stars, plants, pools)
    cmax = np.maximum(np.maximum(R, G), B)
    cmin = np.minimum(np.minimum(R, G), B)
    sat = (cmax - cmin) / np.maximum(cmax, 1.0)
    # Measure local parchment median chroma so yellowed calfskin isn't flagged as pigment!
    if np.any(margin_mask):
        med_rb = float(np.median((R - B)[margin_mask]))
        med_gb = float(np.median((G - B)[margin_mask]))
        med_rg = float(np.median((R - G)[margin_mask]))
    else:
        med_rb = med_gb = med_rg = 0.0
    green_p = ((G - R) - med_gb + med_rb > 10.0) & (G - B > med_gb + 8.0) & (sat > 0.12)
    blue_p = (B - R > -med_rb + 18.0) & (sat > 0.12)
    red_p = ((R - G) > med_rg + 30.0) & (sat > 0.28)
    # Dark brown/greenish wash relative to parchment
    dark_green = ((G - R) > med_gb - med_rb + 6.0) & (ink_score > 0.10) & (sat > 0.14)
    pigment_raw = (green_p | blue_p | red_p | dark_green) & margin_mask
    # Remove tiny 1-2px noise speckles
    pigment_mask = ndimage.binary_opening(pigment_raw, iterations=1)
    pigment_mask = ndimage.binary_dilation(pigment_mask, iterations=4) & margin_mask

    # 4. Iron-gall plain text ink mask
    ink_mask = (ink_score > 0.155) & (~pigment_mask) & margin_mask
    # Remove single-pixel speckle noise
    ink_clean = ndimage.binary_opening(ink_mask, iterations=1)

    # 5. Detect text lines via crisp horizontal ink projection (tuned for ~30px line spacing at 1200w)
    text_x0 = int(0.10 * W)
    text_x1 = int(0.93 * W)
    row_ink = ink_clean[:, text_x0:text_x1].sum(axis=1).astype(np.float32)
    row_smooth = ndimage.gaussian_filter1d(row_ink, sigma=max(2.2, 0.0016 * H))
    active_rows = row_smooth[row_smooth > 3.0]
    if len(active_rows) < 25:
        return {"ok": False, "reason": "low_ink", "pigment_pct": round(100 * float(pigment_mask.sum()) / max(float(margin_mask.sum()), 1.0), 2)}
    thr = max(16.0, float(np.percentile(active_rows, 35)) * 0.65)
    min_dist = max(16, int(0.0115 * H))
    peaks, _ = signal.find_peaks(row_smooth, height=thr, distance=min_dist, prominence=max(10.0, thr * 0.38))

    if len(peaks) < 3:
        return {"ok": False, "reason": f"few_lines({len(peaks)})", "pigment_pct": round(100 * float(pigment_mask.sum()) / max(float(margin_mask.sum()), 1.0), 2)}

    # Robust single-line spacing: mode/lower-median of plausible consecutive gaps [16, 68]
    diffs = np.diff(peaks)
    plaus = diffs[(diffs >= 0.011 * H) & (diffs <= 0.045 * H)]
    line_step = float(np.median(plaus)) if len(plaus) >= 3 else float(np.percentile(diffs, 35))
    line_step = max(20.0, min(line_step, 0.055 * H))

    # 6. Per-line I534 headroom, word gaps & pigment-break pockets
    headroom_top_or_para = []
    headroom_line0 = []
    headroom_body = []
    headroom_open_above = []  # any line with gap_above >= 1.32*step (physical headroom above line!)
    gap_norms_clean = []
    n_big_gaps = 0
    n_pigment_big_gaps = 0
    line_records = []

    # First filter out sparse border/caption-noise peaks (require real text span)
    valid_peaks = []
    for py in peaks:
        c0 = max(0, int(py - 0.22 * line_step))
        c1 = min(H, int(py + 0.22 * line_step))
        col_ink = ink_clean[c0:c1, text_x0:text_x1].sum(axis=0)
        nz = np.where(col_ink >= 1)[0]
        if len(nz) >= 15 and float(col_ink.sum()) >= 260 and (int(nz[-1]) - int(nz[0])) >= 0.14 * W:
            valid_peaks.append(int(py))
    peaks = np.array(valid_peaks, dtype=int)
    if len(peaks) < 3:
        return {"ok": False, "reason": f"few_valid_lines({len(peaks)})", "pigment_pct": round(100 * float(pigment_mask.sum()) / max(float(margin_mask.sum()), 1.0), 2)}

    # Recompute exact line_step from valid text peaks
    diffs = np.diff(peaks)
    plaus = diffs[(diffs >= 0.011 * H) & (diffs <= 0.045 * H)]
    line_step = float(np.median(plaus)) if len(plaus) >= 3 else float(np.percentile(diffs, 35))
    line_step = max(20.0, min(line_step, 0.055 * H))

    for li, py in enumerate(peaks):
        gap_above = float(py - peaks[li - 1]) if li > 0 else 999.0
        is_line0 = (li == 0)
        is_para_top = is_line0 or (gap_above >= 1.32 * line_step)

        # Identical band geometry relative to py so top lines & body lines compare apple-to-apple!
        c0 = max(0, int(py - 0.18 * line_step))
        c1 = min(H, int(py + 0.22 * line_step))
        u0 = max(0, int(py - 0.56 * line_step))
        u1 = max(0, int(py - 0.20 * line_step))
        if li > 0:
            u0 = max(u0, int(peaks[li - 1] + 0.28 * line_step))

        core_band = ink_clean[c0:c1, text_x0:text_x1]
        col_ink = core_band.sum(axis=0)
        col_pig = pigment_mask[c0:c1, text_x0:text_x1].sum(axis=0) > 2
        ink_cols = np.where(col_ink >= 1)[0]
        x_lo, x_hi = int(ink_cols[0]), int(ink_cols[-1])

        hr = None
        if u1 - u0 >= 5:
            up_band = ink_clean[u0:u1, text_x0 + x_lo : text_x0 + x_hi + 1]
            # Exclude columns with pigment right above (plants/stars/pools)
            up_ok = ~pigment_mask[u0:u1, text_x0 + x_lo : text_x0 + x_hi + 1]
            core_ok = ~pigment_mask[c0:c1, text_x0 + x_lo : text_x0 + x_hi + 1]
            up_d = float((up_band & up_ok).sum()) / max(float(up_ok.sum()), 1.0)
            co_d = float((ink_clean[c0:c1, text_x0 + x_lo : text_x0 + x_hi + 1] & core_ok).sum()) / max(float(core_ok.sum()), 1.0)
            hr = up_d / max(co_d, 0.01)
            if is_line0:
                headroom_line0.append(hr)
            if is_para_top:
                headroom_top_or_para.append(hr)
                headroom_open_above.append(hr)
            else:
                headroom_body.append(hr)

        in_gap = False
        g_start = 0
        n_lg = 0
        for xi in range(x_lo, x_hi + 1):
            if col_ink[xi] == 0:
                if not in_gap:
                    in_gap = True
                    g_start = xi
            else:
                if in_gap:
                    gw = xi - g_start
                    in_gap = False
                    pig_frac = float(col_pig[g_start:xi].mean())
                    if gw >= 0.055 * W:
                        n_big_gaps += 1
                        if pig_frac >= 0.08:
                            n_pigment_big_gaps += 1
                    elif gw >= 2 and pig_frac < 0.15:
                        gn = gw / line_step
                        if gn <= 0.75:
                            gap_norms_clean.append(gn)
                        if gn >= 0.12:
                            n_lg += 1

        line_records.append({
            "y": int(py), "c0": c0, "c1": c1, "u0": u0, "u1": u1,
            "x0": text_x0 + x_lo, "x1": text_x0 + x_hi,
            "para_top": bool(is_para_top), "hr": round(hr, 4) if hr is not None else None,
            "n_gaps": n_lg,
        })

    # Gap-width histogram bins (scale-invariant units of line_step!)
    g_arr = np.array(gap_norms_clean, dtype=np.float64)
    gap_bins = {}
    if len(g_arr) >= 25:
        gw_cand = g_arr[g_arr >= 0.08]
        if len(gw_cand) >= 15:
            sk = float(stats.skew(gw_cand))
            ku = float(stats.kurtosis(gw_cand, fisher=False))
            bc = (sk * sk + 1.0) / max(ku, 1e-6)
            narrow_share = float(((gw_cand >= 0.08) & (gw_cand < 0.22)).mean())
            mid_share = float(((gw_cand >= 0.22) & (gw_cand < 0.40)).mean())
            p25, p50, p75 = [float(x) for x in np.percentile(gw_cand, [25, 50, 75])]
            for b0, b1, nm in ((0.08, 0.14, "b08_14"), (0.14, 0.20, "b14_20"), (0.20, 0.28, "b20_28"), (0.28, 0.38, "b28_38"), (0.38, 0.55, "b38_55")):
                gap_bins[nm] = round(float(((gw_cand >= b0) & (gw_cand < b1)).mean()), 4)
        else:
            bc = narrow_share = mid_share = p25 = p50 = p75 = None
    else:
        gw_cand = np.array([])
        bc = narrow_share = mid_share = p25 = p50 = p75 = None

    hr_top_med = float(np.median(headroom_top_or_para)) if headroom_top_or_para else None
    hr_body_med = float(np.median(headroom_body)) if headroom_body else None
    hr_delta = (hr_top_med - hr_body_med) if (hr_top_med is not None and hr_body_med is not None) else None
    hr_line0 = float(np.median(headroom_line0)) if headroom_line0 else None

    res = {
        "ok": True,
        "w": int(W), "h": int(H),
        "line_step_px": round(line_step, 1),
        "n_lines": len(line_records),
        "n_para_tops": len(headroom_top_or_para),
        "n_body_lines": len(headroom_body),
        "pigment_pct": round(100.0 * float(pigment_mask.sum()) / max(float(margin_mask.sum()), 1.0), 2),
        "ink_pct": round(100.0 * float(ink_clean.sum()) / max(float(margin_mask.sum()), 1.0), 2),
        "hr_line0": round(hr_line0, 4) if hr_line0 is not None else None,
        "hr_para_top_med": round(hr_top_med, 4) if hr_top_med is not None else None,
        "hr_body_med": round(hr_body_med, 4) if hr_body_med is not None else None,
        "hr_top_minus_body": round(hr_delta, 4) if hr_delta is not None else None,
        "n_gap_cands": int(len(gw_cand)),
        "gap_narrow_share_07_20": round(narrow_share, 4) if narrow_share is not None else None,
        "gap_mid_share_20_36": round(mid_share, 4) if mid_share is not None else None,
        "gap_bins": gap_bins,
        "gap_p25": round(p25, 4) if p25 is not None else None,
        "gap_p50": round(p50, 4) if p50 is not None else None,
        "gap_p75": round(p75, 4) if p75 is not None else None,
        "gap_bimodality_bc": round(bc, 4) if bc is not None else None,
        "n_big_gaps": n_big_gaps,
        "n_pigment_big_gaps": n_pigment_big_gaps,
    }
    if return_debug:
        res["_debug"] = {
            "rgb": rgb.astype(np.uint8),
            "pigment_mask": pigment_mask,
            "ink_clean": ink_clean,
            "lines": line_records,
            "gap_cands": gw_cand,
        }
    return res


def save_pilot_diagnostic(entries: list[dict], out_png: Path) -> list[dict]:
    fig, axes = plt.subplots(2, 2, figsize=(13, 16), dpi=130)
    axes = axes.ravel()
    rows = []
    for ax, ent in zip(axes, entries):
        img_p = fetch_folio_image(ent)
        r = analyze_folio_image(img_p, return_debug=True)
        dbg = r.pop("_debug")
        rows.append({"folio": ent["folio"], "H": ent["H"], "L": ent["L"], "I": ent["I"], **r})
        vis = dbg["rgb"].copy()
        # Subtle cyan tint on detected pigment mask
        pm = dbg["pigment_mask"]
        vis[pm, 0] = (vis[pm, 0] * 0.45).astype(np.uint8)
        vis[pm, 1] = np.minimum(255, vis[pm, 1] * 0.45 + 120).astype(np.uint8)
        vis[pm, 2] = np.minimum(255, vis[pm, 2] * 0.45 + 140).astype(np.uint8)
        ax.imshow(vis)
        for ln in dbg["lines"]:
            col = "#d9381e" if ln["para_top"] else "#1c606c"
            ax.plot([ln["x0"], ln["x1"]], [ln["y"], ln["y"]], color=col, lw=1.4, alpha=0.85)
            # Show upper headroom box on para-top lines
            if ln["para_top"] and ln["u1"] - ln["u0"] >= 6:
                rect = plt.Rectangle((ln["x0"], ln["u0"]), ln["x1"] - ln["x0"], ln["u1"] - ln["u0"],
                                     fill=False, edgecolor="#e69f00", lw=1.0, ls="--", alpha=0.9)
                ax.add_patch(rect)
        ax.set_title(
            f"{ent['folio']} (H{ent['H']}/L{ent['L']}/{ent['I']}) — {r['n_lines']} ln | "
            f"hr Δ={r['hr_top_minus_body']} | bigG={r['n_pigment_big_gaps']}/{r['n_big_gaps']} | "
            f"pig={r['pigment_pct']}% | gap p50={r['gap_p50']}",
            fontsize=10.5, fontweight="bold",
        )
        ax.axis("off")
    plt.tight_layout()
    fig.savefig(out_png, dpi=130)
    plt.close(fig)
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["pilot", "full"], default="pilot")
    ap.add_argument("--max-minutes", type=float, default=60.0)
    ap.add_argument("--delay", type=float, default=0.20)
    args = ap.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cat = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    zl = parse_zl_folio_counts(ZL_PATH)

    if args.mode == "pilot":
        targets = ["f113r", "f49r", "f75r", "f84r"]
        ents = [next(x for x in cat if x["folio"] == f) for f in targets]
        png = OUT_DIR / "pilot_4folio_diagnostic.png"
        rows = save_pilot_diagnostic(ents, png)
        (OUT_DIR / "pilot_4folio_metrics.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
        print(f"WROTE {png}")
        for r in rows:
            print(f"  {r['folio']} H{r['H']}/L{r['L']}/{r['I']}: lines={r['n_lines']} step={r['line_step_px']} hr_top={r['hr_para_top_med']} hr_body={r['hr_body_med']} delta={r['hr_top_minus_body']} pig={r['pigment_pct']}% bigG={r['n_pigment_big_gaps']}/{r['n_big_gaps']} g_nar={r['gap_narrow_share_07_20']} g_bc={r['gap_bimodality_bc']}")
        return

    # Full run over ALL 184 ZL3b-n-matched folios with hard wall-time cap
    t0 = time.time()
    matched = [x for x in cat if x["H"] and x["iiif_base"]]
    print(f"Running full CV on {len(matched)} ZL3b-n-matched MS 408 folios (cap={args.max_minutes} min)...")
    rows = []
    for i, ent in enumerate(matched, 1):
        elapsed_m = (time.time() - t0) / 60.0
        if elapsed_m >= args.max_minutes:
            print(f"HARD CAP REACHED at {elapsed_m:.2f} min after {i-1} folios!")
            break
        try:
            img_p = fetch_folio_image(ent, width=1200, delay_s=args.delay)
            r = analyze_folio_image(img_p, return_debug=False)
            z = zl.get(ent["folio"], {})
            rec = {
                "folio": ent["folio"], "idx": ent["idx"], "H": ent["H"], "L": ent["L"], "I": ent["I"], "Q": ent.get("Q"),
                "in_gold22": ent["folio"] in GOLD_22,
                "zl_p_lines": z.get("n_p_lines", 0),
                "zl_commas": z.get("n_commas", 0),
                "zl_dots": z.get("n_dots", 0),
                "zl_comma_rate": z.get("comma_rate"),
                "zl_draw_breaks": z.get("n_draw_breaks", 0),
                "zl_top_pf_ratio": round(z["top_pf"] / max(z["top_pf"] + z["top_kt"], 1), 3) if z.get("top_pf", 0) + z.get("top_kt", 0) > 0 else None,
                "zl_body_pf_ratio": round(z["body_pf"] / max(z["body_pf"] + z["body_kt"], 1), 3) if z.get("body_pf", 0) + z.get("body_kt", 0) > 0 else None,
                **r,
            }
            rows.append(rec)
            if i % 20 == 0 or i == len(matched):
                print(f"  [{i:3d}/{len(matched)}] elapsed={time.time()-t0:.1f}s last={ent['folio']} ok={r.get('ok')} ln={r.get('n_lines')} hrΔ={r.get('hr_top_minus_body')}")
        except Exception as e:
            rows.append({"folio": ent["folio"], "H": ent["H"], "L": ent["L"], "I": ent["I"], "ok": False, "reason": repr(e)})
            print(f"  [{i:3d}/{len(matched)}] ERR {ent['folio']}: {e}")

    out_json = OUT_DIR / "full_ms408_ink_geometry.json"
    out_json.write_text(json.dumps({"meta": {"runtime_s": round(time.time() - t0, 2), "n_target": len(matched), "n_done": len(rows), "n_ok": sum(1 for r in rows if r.get("ok"))}, "rows": rows}, indent=2), encoding="utf-8")
    print(f"WROTE {out_json} ({sum(1 for r in rows if r.get('ok'))}/{len(rows)} ok) in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
