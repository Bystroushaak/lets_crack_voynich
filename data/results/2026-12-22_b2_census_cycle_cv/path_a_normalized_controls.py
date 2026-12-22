#!/usr/bin/env python3
"""Normalized apples-to-apples control-edition test closing Path A locally (0 CCUs).

Fixes every edition artifact flagged in path_a_local_audit_out.json:
- Strips combining marks (ENHG superscript umlauts/diacritics, 32.6-39.2 / 1k chars)
- Strips Hebrew geresh/gershayim/maqaf (\u05f3\u05f4\u05be) cleanly BEFORE tokenization
  (so abbreviations/construct chains aren't artificially shattered into 1-char tokens!)
- Strips lines 1-9 CIP/ISBN cataloging header from Persian Mansuri OCR
- Tests BOTH word-length clustering definitions side-by-side:
  (a) extreme-tail <=3 vs >=6 (exact semitic_agglut_showdown.py definition)
  (b) <= median (robust balanced split)
- Tests top-2 ending class Lag-1 -> Lag-2 autocorrelation z-score (same generic logic
  as semitic_agglut_showdown.py!) across ALL normalized real-line genres vs Voynich B & A
  under strict (<-> split, , merge) parsing.
"""
from __future__ import annotations

import json
import random
import re
import sys
import time
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np

AUDIT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(AUDIT_DIR))
import path_a_local_audit as pa  # noqa: E402
import semitic_agglut_showdown as sa  # noqa: E402

PERIOD_DIR = pa.PERIOD_DIR
WORD_UNI_RE = re.compile(r"[^\W\d_]+", re.UNICODE)
HEB_JOIN_PUNCT_RE = re.compile(r"[\u05f3\u05f4\u05be\u05c0\u05c3]")
# Generic elision/apostrophe join option for Occitan/Romance
APO_RE = re.compile(r"['’]")


def load_clean_lines(
    path: Path,
    max_words: int = 20000,
    strip_marks: bool = True,
    strip_heb_punct: bool = True,
    skip_header_lines: int = 0,
    min_w: int = 3,
    max_w: int = 20,
    lpp: int = 28,
    fake_chunk: int | None = None,
) -> tuple[list[dict], dict]:
    raw_lines = path.read_text(encoding="utf-8", errors="replace").splitlines()[skip_header_lines:]
    txt = "\n".join(raw_lines)
    txt = unicodedata.normalize("NFKC", txt).replace("ſ", "s")
    if strip_marks:
        txt = "".join(ch for ch in txt if not unicodedata.category(ch).startswith("M") and unicodedata.category(ch) != "Cf")
    if strip_heb_punct:
        txt = HEB_JOIN_PUNCT_RE.sub("", txt)
    txt = re.sub(r"<[^>]+>", " ", txt)

    if fake_chunk is not None:
        ws = [w.lower() for w in WORD_UNI_RE.findall(txt) if len(w) >= 1][:max_words]
        lim = (len(ws) // fake_chunk) * fake_chunk
        lines = [ws[i : i + fake_chunk] for i in range(0, lim, fake_chunk)]
    else:
        lines = []
        tot_w = 0
        for ln in txt.splitlines():
            ws = [w.lower() for w in WORD_UNI_RE.findall(ln) if len(w) >= 1]
            if min_w <= len(ws) <= max_w:
                lines.append(ws)
                tot_w += len(ws)
                if tot_w >= max_words:
                    break
    pages = []
    for pi in range(0, len(lines), lpp):
        blk = lines[pi : pi + lpp]
        if blk:
            pages.append({
                "page": f"p{pi // lpp:03d}",
                "lines": [{"line_no": li + 1, "words": ln, "is_pt": (li == 0), "is_pe": (li == len(blk) - 1)} for li, ln in enumerate(blk)],
            })
    return pages, {"n_lines": len(lines), "n_words": sum(len(x) for x in lines), "med_w": round(float(np.median([len(x) for x in lines])), 1) if lines else 0.0}


def binary_autocorr_z(pages_meta: list[dict], fn, n_perms: int = 400, seed: int = 321) -> dict:
    """Same-state binary match z-score at L1, L2, L3 under within-folio word permutation."""
    rng = random.Random(seed)
    pg_data = []
    obs = [0, 0, 0]
    tots = [0, 0, 0]
    for pg in pages_meta:
        lens = [len(ln["words"]) for ln in pg["lines"]]
        vals = [fn(w) for ln in pg["lines"] for w in ln["words"]]
        pg_data.append((lens, vals))
        idx = 0
        for L in lens:
            seg = vals[idx : idx + L]
            for lag in (1, 2, 3):
                for i in range(L - lag):
                    a, b = seg[i], seg[i + lag]
                    if a != -1 and b != -1:
                        tots[lag - 1] += 1
                        if a == b:
                            obs[lag - 1] += 1
            idx += L
    if tots[0] < 200 or tots[1] < 200:
        return {"L1": None, "L2": None, "L3": None, "n_pairs_l1": tots[0]}
    null = np.zeros((3, n_perms))
    for pi in range(n_perms):
        c = [0, 0, 0]
        for lens, vals in pg_data:
            sh = vals[:]
            rng.shuffle(sh)
            idx = 0
            for L in lens:
                seg = sh[idx : idx + L]
                for lag in (1, 2, 3):
                    for i in range(L - lag):
                        a, b = seg[i], seg[i + lag]
                        if a != -1 and b != -1 and a == b:
                            c[lag - 1] += 1
                idx += L
        null[0, pi], null[1, pi], null[2, pi] = c[0], c[1], c[2]
    return {
        "L1": round(float((obs[0] - null[0].mean()) / (null[0].std() + 1e-12)), 2),
        "L2": round(float((obs[1] - null[1].mean()) / (null[1].std() + 1e-12)), 2),
        "L3": round(float((obs[2] - null[2].mean()) / (null[2].std() + 1e-12)), 2),
        "n_pairs_l1": tots[0],
    }


def eval_full(pages_meta: list[dict], strip_set: tuple[str, ...]) -> dict:
    cl = sa.cross_line_mi(pages_meta, strip_set, n_perms=400, seed=999)
    ed = sa.edit1_profile(pages_meta)
    l1 = ed["lag1"]
    all_ws = [w for pg in pages_meta for ln in pg["lines"] for w in ln["words"]]
    med_len = float(np.median([len(w) for w in all_ws]))
    top2_end = [c for c, _ in Counter(w[-1] for w in all_ws if len(w) >= 2).most_common(2)]
    e0, e1 = top2_end[0], top2_end[1]
    len_ext = binary_autocorr_z(pages_meta, lambda w: 0 if len(w) <= 3 else (1 if len(w) >= 6 else -1))
    len_med = binary_autocorr_z(pages_meta, lambda w: 0 if len(w) <= med_len else 1)
    end_top2 = binary_autocorr_z(pages_meta, lambda w: 0 if w[-1] == e0 else (1 if w[-1] == e1 else -1))
    # Voynich-specific y vs n check if applicable
    pref = round(l1["share_pct"].get("prefix_indel", 0.0) + l1["share_pct"].get("prefix_sub", 0.0), 1)
    end_p = round(l1["share_pct"].get("ending_indel", 0.0) + l1["share_pct"].get("ending_sub", 0.0), 1)
    return {
        "n_tok": len(all_ws),
        "n_lines": sum(len(p["lines"]) for p in pages_meta),
        "med_len": med_len,
        "wrap_w0": cl["last_to_w0"]["z"],
        "wrap_str": cl["last_to_w0_stripped"]["z"],
        "skip_pos0": cl["last_to_w1_skip_pos0"]["z"],
        "len_ext_3v6": len_ext,
        "len_med": len_med,
        "end_top2_chars": f"{e0}/{e1}",
        "end_top2": end_top2,
        "L1_de1_pp": l1["delta_e1_pp"],
        "pref_pct": pref,
        "end_pct": end_p,
    }


def main() -> None:
    t0 = time.time()
    out = {}

    # Voynich B & A under strict (<-> split, , merge) and baseline
    for ed, path in (("ZL", pa.ZL_PATH), ("IT", pa.IT_PATH)):
        for lang in ("B", "A"):
            for tag, mc, sd in (("baseline", False, False), ("strict_split_draw_merge_comma", True, True)):
                if ed == "IT" and mc:
                    # IT has 0 commas; only split_draw changes anything
                    continue
                meta, _ = pa.load_voynich_variant(path, lang, merge_commas=mc, split_drawings=sd)
                r = eval_full(meta, ("d", "s", "y"))
                if lang == "B":
                    r["end_y_vs_n"] = binary_autocorr_z(meta, lambda w: 0 if w[-1] == "y" else (1 if w[-1] == "n" else -1))
                out[f"Voynich_{ed}_{lang}__{tag}"] = r
            if ed == "IT":
                meta, _ = pa.load_voynich_variant(path, lang, merge_commas=False, split_drawings=True)
                r = eval_full(meta, ("d", "s", "y"))
                if lang == "B":
                    r["end_y_vs_n"] = binary_autocorr_z(meta, lambda w: 0 if w[-1] == "y" else (1 if w[-1] == "n" else -1))
                out[f"Voynich_{ed}_{lang}__strict_split_draw"] = r

    # Normalized clean real-line controls (+ Persian header-stripped 9w prose check)
    specs = [
        ("Hebrew_IbnEzra_norm_real", "hebrew_ibn_ezra_torah.txt", ("ה", "ו", "ב"), 0, None),
        ("Hebrew_Guide_norm_real", "hebrew_maimonides_guide_ibn_tibbon.txt", ("ה", "ו", "ב"), 0, None),
        ("Hebrew_MaimonidesAstro_norm_9w", "hebrew_maimonides_mishneh_torah_madda_astronomy.txt", ("ה", "ו", "ב"), 0, 9),
        ("Persian_Mansuri_NOHDR_9w", "persian_ibn_ilyas_kifaya_mansuri.txt", ("و", "ب", "د"), 9, 9),
        ("Turkish_DedeKorkut_real_ms", "turkish_dede_korkut_dresden.txt", ("b", "k", "s"), 0, None),
        ("Turkish_YunusEmre_norm_real", "turkish_yunus_emre_ilahiler.txt", ("b", "k", "s"), 0, None),
        ("Occitan_VertutzHerbas_verse", "occitan_vertutz_de_las_herbas_chantilly_verse.txt", ("d", "l", "e"), 0, None),
        ("Castilian_CirugiaRimada_verse", "castilian_verse_cirugia_rimada_cobos.txt", ("d", "l", "e"), 0, None),
        ("Latin_MacerFloridus_hex", "latin_macer_floridus.txt", ("e", "i", "c"), 0, None),
        ("ENHG_Krauterbuch_NOMARKS_real", "enhg_krauterbuch_rezeptsammlung.txt", ("d", "v", "s"), 0, None),
        ("Venetian_Quartine_verse", "venetian_quartine_sec_xv.txt", ("d", "l", "e"), 0, None),
        ("Tamil_Tirukkural_verse", "tamil_tirukkural.txt", ("அ", "க", "ப"), 0, None),
    ]
    for label, fn, sset, skip_h, fchunk in specs:
        p = PERIOD_DIR / fn
        meta, lm = load_clean_lines(p, max_words=20000, strip_marks=True, strip_heb_punct=True, skip_header_lines=skip_h, fake_chunk=fchunk)
        r = eval_full(meta, sset)
        r["line_meta"] = lm
        r["fake_chunk"] = fchunk
        out[label] = r

    dest = AUDIT_DIR / "path_a_normalized_controls_out.json"
    dest.write_text(json.dumps({"meta": {"runtime_s": round(time.time() - t0, 2)}, "results": out}, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"WROTE {dest} in {round(time.time() - t0, 2)}s ({len(out)} rows)")


if __name__ == "__main__":
    main()
