#!/usr/bin/env python3
"""Path A local audit:
1. Control-edition preprocessing, combining-marks, RTL/bidi, punctuation, and lineation audit.
2. Voynich ZL3b-n & IT2a-n parsing sensitivity (uncertain commas ',' and '<->' drawing breaks).
3. Genuine-newline lineated genre comparison (verse herbals, rhymed surgery, recipes, glossaries,
   Turkish verse, Venetian quatrains, 3 Hebrew texts) vs. synthetic line_len=9 chunking.
4. Selects 20 real MS 408 target folios from ZL3b-n.txt for manual Yale Beinecke IIIF inspection.

Read-only on upstream corpora. Pure local CPU (Python stdlib + NumPy).
"""
from __future__ import annotations

import hashlib
import json
import random
import re
import sys
import time
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

# Reuse clean-room stats helpers from semitic_agglut_showdown.py
AUDIT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(AUDIT_DIR))
import semitic_agglut_showdown as sa  # noqa: E402

DATA_DIR = AUDIT_DIR.parents[2]  # data/ when inside data/results/<dir>/
PERIOD_DIR = DATA_DIR / "period"
ZL_PATH = DATA_DIR / "ZL3b-n.txt"
IT_PATH = DATA_DIR / "IT2a-n.txt"

WORD_UNI_RE = re.compile(r"[^\W\d_]+", re.UNICODE)
HEADER_RE = re.compile(r"^<(f[^.>]+)>\s+<!\s*(.*?)>\s*$")
LOCUS_RE = re.compile(r"^<(f[^.>]+)\.(\d+),([^>]+)>\s+(.*)$")
META_KV_RE = re.compile(r"\$([A-Z])=([A-Za-z0-9]+)")
COMMENT_RE = re.compile(r"<!([^>]*)>")
ALT_RE = re.compile(r"\[([^:\]]+):[^\]]*\]")
CURLY_RE = re.compile(r"\{([^}]*)\}")


def sha256_lf(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def audit_period_file(path: Path) -> dict:
    raw_bytes = path.read_bytes()
    txt = raw_bytes.decode("utf-8", errors="replace")
    nfkc = unicodedata.normalize("NFKC", txt)
    lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
    word_counts = [len(WORD_UNI_RE.findall(ln)) for ln in lines]
    wc_med = float(np.median(word_counts)) if word_counts else 0.0
    wc_p90 = float(np.percentile(word_counts, 90)) if word_counts else 0.0
    comb_marks = sum(1 for ch in txt if unicodedata.category(ch).startswith("M"))
    bidi_cf = sum(1 for ch in txt if unicodedata.category(ch) == "Cf")
    html_tags = len(re.findall(r"<[^>]+>", txt))
    hebrew_punct = sum(1 for ch in txt if ch in "\u05f3\u05f4\u05be\u05c0\u05c3")
    arabic_tatweel = txt.count("\u0640")
    repl_char = txt.count("\ufffd")
    all_words = WORD_UNI_RE.findall(nfkc)
    # Count raw non-alpha separators inside whitespace tokens (e.g. Hebrew geresh/gershayim splitting words!)
    ws_toks = nfkc.split()
    mid_punct_splits = sum(
        1 for t in ws_toks
        if len(WORD_UNI_RE.findall(t)) >= 2
    )
    return {
        "file": path.name,
        "sha256_lf_16": hashlib.sha256(raw_bytes.replace(b"\r\n", b"\n")).hexdigest()[:16],
        "bytes": len(raw_bytes),
        "nonempty_lines": len(lines),
        "line_words_median": round(wc_med, 1),
        "line_words_p90": round(wc_p90, 1),
        "pct_lines_3_to_18_words": round(
            100.0 * sum(1 for c in word_counts if 3 <= c <= 18) / max(1, len(word_counts)), 1
        ),
        "total_words": len(all_words),
        "combining_marks": comb_marks,
        "combining_per_1k_chars": round(1000.0 * comb_marks / max(1, len(txt)), 2),
        "bidi_cf_controls": bidi_cf,
        "html_tag_hits": html_tags,
        "hebrew_geresh_maqaf": hebrew_punct,
        "arabic_tatweel": arabic_tatweel,
        "replacement_chars": repl_char,
        "ws_tokens_split_by_midpunct": mid_punct_splits,
        "pct_ws_tokens_split": round(100.0 * mid_punct_splits / max(1, len(ws_toks)), 2),
    }


def load_voynich_variant(path: Path, lang_filter: str, merge_commas: bool, split_drawings: bool) -> tuple[list[dict], dict]:
    pages_meta: dict[str, dict[str, str]] = {}
    pages_map: dict[str, list[dict]] = defaultdict(list)
    order: list[str] = []
    stats = {"comma_merges": 0, "drawing_splits": 0, "lines_in": 0, "segments_out": 0, "words_out": 0}
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for raw_line in f:
            line = raw_line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            hm = HEADER_RE.match(line)
            if hm:
                pages_meta[hm.group(1)] = dict(META_KV_RE.findall(hm.group(2)))
                continue
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            page, lno, tag, body = lm.group(1), int(lm.group(2)), lm.group(3), lm.group(4)
            if "P" not in tag or pages_meta.get(page, {}).get("L") != lang_filter:
                continue
            stats["lines_in"] += 1
            is_pt, is_pe = "<%>" in body, "<$>" in body
            stripped = COMMENT_RE.sub("", body).replace("<%>", "").replace("<$>", "").replace("<~>", "")
            raw_segs = stripped.split("<->")
            if len(raw_segs) > 1:
                stats["drawing_splits"] += len(raw_segs) - 1

            def parse_seg(seg: str) -> list[str]:
                out = []
                if merge_commas:
                    stats["comma_merges"] += seg.count(",")
                    seg_proc = seg.replace(",", "")
                    parts = seg_proc.split(".")
                else:
                    parts = re.split(r"[.,]", seg)
                for part in parts:
                    w = ALT_RE.sub(r"\1", CURLY_RE.sub(r"\1", part)).replace("'", "").strip()
                    if w and "?" not in w and "@" not in w and "<" not in w and ">" not in w:
                        out.append(w)
                return out

            if split_drawings:
                for si, seg in enumerate(raw_segs):
                    ws = parse_seg(seg)
                    if not ws:
                        continue
                    if page not in pages_map:
                        order.append(page)
                    pages_map[page].append({"line_no": lno, "seg": si, "words": ws, "is_pt": is_pt and si == 0, "is_pe": is_pe and si == len(raw_segs) - 1})
                    stats["segments_out"] += 1
                    stats["words_out"] += len(ws)
            else:
                ws = []
                for seg in raw_segs:
                    ws.extend(parse_seg(seg))
                if not ws:
                    continue
                if page not in pages_map:
                    order.append(page)
                pages_map[page].append({"line_no": lno, "seg": 0, "words": ws, "is_pt": is_pt, "is_pe": is_pe})
                stats["segments_out"] += 1
                stats["words_out"] += len(ws)
    return [{"page": p, "lines": pages_map[p]} for p in order], stats


def load_real_lines_meta(path: Path, max_words: int = 20000, strip_marks: bool = False, min_w: int = 3, max_w: int = 20, lpp: int = 28) -> tuple[list[dict], dict]:
    txt = unicodedata.normalize("NFKC", path.read_text(encoding="utf-8", errors="replace")).replace("ſ", "s")
    if strip_marks:
        txt = "".join(ch for ch in txt if not unicodedata.category(ch).startswith("M") and unicodedata.category(ch) != "Cf")
    txt = re.sub(r"<[^>]+>", " ", txt)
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
    meta = {
        "n_lines": len(lines),
        "n_words": tot_w,
        "median_words_per_line": round(float(np.median([len(x) for x in lines])), 1) if lines else 0.0,
    }
    return pages, meta


def quick_len_and_end_z(pages_meta: list[dict], n_perms: int = 400, seed: int = 123) -> dict:
    # Compute length short-vs-long L1/L2 autocorrelation z-score (same within-folio word-perm null)
    rng = random.Random(seed)
    all_lens = [len(w) for pg in pages_meta for ln in pg["lines"] for w in ln["words"]]
    med = float(np.median(all_lens)) if all_lens else 4.0

    def pairs_match(pages, lag: int) -> tuple[int, int]:
        m = tot = 0
        for pg in pages:
            for ln in pg["lines"]:
                ws = ln["words"]
                for i in range(len(ws) - lag):
                    a = len(ws[i]) <= med
                    b = len(ws[i + lag]) <= med
                    tot += 1
                    if a == b:
                        m += 1
        return m, tot

    obs1, tot1 = pairs_match(pages_meta, 1)
    obs2, tot2 = pairs_match(pages_meta, 2)
    if tot1 < 200:
        return {"len_med": med, "len_l1_z": None, "len_l2_z": None, "n_pairs_l1": tot1}
    # Pre-build per-page line lengths and binary word-len arrays
    pg_arrays = []
    for pg in pages_meta:
        lens = [len(ln["words"]) for ln in pg["lines"]]
        vals = [1 if len(w) <= med else 0 for ln in pg["lines"] for w in ln["words"]]
        pg_arrays.append((lens, vals))
    null1 = np.zeros(n_perms)
    null2 = np.zeros(n_perms)
    for pi in range(n_perms):
        m1 = m2 = 0
        for lens, vals in pg_arrays:
            sh = vals[:]
            rng.shuffle(sh)
            idx = 0
            for L in lens:
                if L > 1:
                    seg = sh[idx : idx + L]
                    for i in range(L - 1):
                        if seg[i] == seg[i + 1]:
                            m1 += 1
                    for i in range(L - 2):
                        if seg[i] == seg[i + 2]:
                            m2 += 1
                idx += L
        null1[pi] = m1
        null2[pi] = m2
    z1 = float((obs1 - null1.mean()) / (null1.std() + 1e-12))
    z2 = float((obs2 - null2.mean()) / (null2.std() + 1e-12))
    return {"len_med": med, "len_l1_z": round(z1, 2), "len_l2_z": round(z2, 2), "n_pairs_l1": tot1}


def eval_corpus(pages_meta: list[dict], strip_set: tuple[str, ...]) -> dict:
    cl = sa.cross_line_mi(pages_meta, strip_set, n_perms=400, seed=999)
    ed = sa.edit1_profile(pages_meta)
    lz = quick_len_and_end_z(pages_meta, n_perms=400, seed=123)
    l1 = ed["lag1"]
    pref = round(l1["share_pct"].get("prefix_indel", 0.0) + l1["share_pct"].get("prefix_sub", 0.0), 1)
    end = round(l1["share_pct"].get("ending_indel", 0.0) + l1["share_pct"].get("ending_sub", 0.0), 1)
    return {
        "n_pages": len(pages_meta),
        "n_lines": sum(len(p["lines"]) for p in pages_meta),
        "n_tok": sum(len(ln["words"]) for p in pages_meta for ln in p["lines"]),
        "wrap_w0_z": cl["last_to_w0"]["z"],
        "wrap_stripped_z": cl["last_to_w0_stripped"]["z"],
        "skip_pos0_z": cl["last_to_w1_skip_pos0"]["z"],
        "inline_bits": cl["inline_lag1_bits"],
        "L1_de1_pp": l1["delta_e1_pp"],
        "L1_pref_pct": pref,
        "L1_end_pct": end,
        "len_l1_z": lz["len_l1_z"],
        "len_l2_z": lz["len_l2_z"],
        "len_med": lz["len_med"],
    }


def select_20_iiif_folios(zl_path: Path) -> list[dict]:
    """Select 20 balanced, concrete MS 408 folios targeting all headline transcription-sensitive claims."""
    pages_meta: dict[str, dict[str, str]] = {}
    folio_data: dict[str, dict] = defaultdict(lambda: {"lines": [], "commas": 0, "draw_breaks": 0, "e_cxh": 0, "e_xch": 0, "p_f_top": 0, "pos0_dsy": 0})
    with zl_path.open("r", encoding="utf-8", errors="replace") as f:
        for raw_line in f:
            line = raw_line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            hm = HEADER_RE.match(line)
            if hm:
                pages_meta[hm.group(1)] = dict(META_KV_RE.findall(hm.group(2)))
                continue
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            page, lno, tag, body = lm.group(1), int(lm.group(2)), lm.group(3), lm.group(4)
            if "P" not in tag:
                continue
            rec = folio_data[page]
            clean = COMMENT_RE.sub("", body).replace("<%>", "").replace("<$>", "").replace("<~>", "")
            rec["commas"] += clean.count(",")
            rec["draw_breaks"] += clean.count("<->")
            rec["lines"].append((lno, body))
            plain = ALT_RE.sub(r"\1", CURLY_RE.sub(r"\1", clean))
            words = [w for seg in plain.split("<->") for w in re.split(r"[.,]", seg) if w and "?" not in w and "@" not in w and "<" not in w]
            if words and words[0][0] in ("d", "s", "y"):
                rec["pos0_dsy"] += 1
            for w in words:
                rec["e_cxh"] += len(re.findall(r"ec[kptf]h", w))
                rec["e_xch"] += len(re.findall(r"e[kptf]ch", w))
            if "<%>" in body:
                rec["p_f_top"] += sum(1 for w in words if "p" in w or "f" in w)

    picks: list[dict] = []
    used = set()

    def add_group(label: str, candidates: list[str], k: int, reason: str):
        added = 0
        for p in candidates:
            if p in used or p not in folio_data or len(folio_data[p]["lines"]) < 3:
                continue
            used.add(p)
            r = folio_data[p]
            m = pages_meta.get(p, {})
            sample_lno, sample_body = r["lines"][0]
            # Pick a richer sample line if checking drawing break or e-cXh
            if "draw" in label:
                for lno, b in r["lines"]:
                    if "<->" in b:
                        sample_lno, sample_body = lno, b
                        break
            elif "I576" in label:
                for lno, b in r["lines"]:
                    if re.search(r"e(c[kptf]h|[kptf]ch)", b):
                        sample_lno, sample_body = lno, b
                        break
            elif "comma" in label:
                for lno, b in r["lines"]:
                    if "," in b:
                        sample_lno, sample_body = lno, b
                        break
            picks.append({
                "folio": p,
                "category": label,
                "hand": m.get("H", "?"),
                "currier": m.get("L", "?"),
                "section": m.get("I", "?"),
                "n_lines": len(r["lines"]),
                "commas": r["commas"],
                "draw_breaks": r["draw_breaks"],
                "e_cxh_vs_xch": f"{r['e_cxh']}:{r['e_xch']}",
                "sample_line": f"{p}.{sample_lno}",
                "zl_excerpt": sample_body[:92],
                "check_question": reason,
            })
            added += 1
            if added >= k:
                break

    h3_pf = sorted([p for p, m in pages_meta.items() if m.get("H") == "3"], key=lambda p: -folio_data[p]["p_f_top"])
    h1_top = sorted([p for p, m in pages_meta.items() if m.get("H") == "1"], key=lambda p: -folio_data[p]["p_f_top"])
    b_draw = sorted([p for p, m in pages_meta.items() if m.get("L") == "B"], key=lambda p: -folio_data[p]["draw_breaks"])
    b_comma = sorted([p for p, m in pages_meta.items() if m.get("L") == "B"], key=lambda p: -folio_data[p]["commas"])
    i576_e = sorted(list(folio_data.keys()), key=lambda p: -(folio_data[p]["e_cxh"] + folio_data[p]["e_xch"]))
    a_dsy = sorted([p for p, m in pages_meta.items() if m.get("L") == "A"], key=lambda p: -folio_data[p]["pos0_dsy"])

    add_group("I534_H3_headroom", h3_pf, 4, "Measure p/f vs k/t crossbar/ascender height above top line (<%>) vs body lines.")
    add_group("I534_H1_control", h1_top, 2, "Negative control: confirm Hand 1 does NOT convert k/t into p/f when headroom exists.")
    add_group("I576_e_cXh_vs_Xch", i576_e, 4, "Check physical ink continuity/pen lifts between c, h, and gallows X in ecXh vs eXch.")
    add_group("B_draw_break", b_draw, 4, "Verify whether <-> drawing breaks split a sentence/clause or start fresh line-like segments.")
    add_group("B_comma_spacing", b_comma, 3, "Classify uncertain ',' gaps as true word space vs intraword hesitation (tests len_short_vs_long).")
    add_group("A_pos0_dsy_openers", a_dsy, 3, "Inspect line-initial d-/s-/y- glyphs for margin placement, sizing, or decorative flourish.")
    return picks


def main() -> None:
    t0 = time.time()
    # 1. Control-edition audit
    audit_files = [
        "hebrew_maimonides_mishneh_torah_madda_astronomy.txt",
        "hebrew_maimonides_guide_ibn_tibbon.txt",
        "hebrew_ibn_ezra_torah.txt",
        "turkish_dede_korkut_dresden.txt",
        "turkish_yunus_emre_ilahiler.txt",
        "arabic_ibn_baytar_jami.txt",
        "persian_ibn_ilyas_kifaya_mansuri.txt",
        "occitan_vertutz_de_las_herbas_chantilly_verse.txt",
        "castilian_verse_cirugia_rimada_cobos.txt",
        "castilian_verse_cantar_mio_cid.txt",
        "latin_macer_floridus.txt",
        "latin_alphita.txt",
        "enhg_25_farbrezepte_fur_garne.txt",
        "enhg_krauterbuch_rezeptsammlung.txt",
        "venetian_quartine_sec_xv.txt",
        "tamil_tirukkural.txt",
    ]
    edition_audit = [audit_period_file(PERIOD_DIR / fn) for fn in audit_files if (PERIOD_DIR / fn).exists()]

    # 2. Voynich ',' and '<->' parsing sensitivity
    voynich_sens = {}
    for edition, path in (("ZL", ZL_PATH), ("IT", IT_PATH)):
        for lang in ("B", "A"):
            for vname, mc, sd in (
                ("baseline_split_comma_join_draw", False, False),
                ("merge_comma_join_draw", True, False),
                ("split_comma_split_draw", False, True),
                ("merge_comma_split_draw", True, True),
            ):
                meta, pstats = load_voynich_variant(path, lang, merge_commas=mc, split_drawings=sd)
                res = eval_corpus(meta, ("d", "s", "y"))
                res["parse"] = pstats
                voynich_sens[f"{edition}_{lang}__{vname}"] = res

    # 3. Genuine-newline lineated genre comparison (vs fake line_len=9)
    real_line_tests = {}
    candidates = [
        ("Hebrew_Maimonides_Astro_real_lines", "hebrew_maimonides_mishneh_torah_madda_astronomy.txt", ("ה", "ו", "ב"), False),
        ("Hebrew_Maimonides_Astro_nomarks_real", "hebrew_maimonides_mishneh_torah_madda_astronomy.txt", ("ה", "ו", "ב"), True),
        ("Hebrew_Guide_IbnTibbon_real_lines", "hebrew_maimonides_guide_ibn_tibbon.txt", ("ה", "ו", "ב"), True),
        ("Hebrew_IbnEzra_Torah_real_lines", "hebrew_ibn_ezra_torah.txt", ("ה", "ו", "ב"), True),
        ("Turkish_DedeKorkut_REAL_MS_LINES", "turkish_dede_korkut_dresden.txt", ("b", "k", "s"), False),
        ("Turkish_YunusEmre_Verse_real_lines", "turkish_yunus_emre_ilahiler.txt", ("b", "k", "s"), False),
        ("Occitan_VertutzHerbas_Verse_real", "occitan_vertutz_de_las_herbas_chantilly_verse.txt", ("d", "l", "e"), False),
        ("Castilian_CirugiaRimada_Verse_real", "castilian_verse_cirugia_rimada_cobos.txt", ("d", "l", "e"), False),
        ("Castilian_CantarCid_Verse_real", "castilian_verse_cantar_mio_cid.txt", ("d", "l", "e"), False),
        ("Latin_MacerFloridus_Hexameter_real", "latin_macer_floridus.txt", ("e", "i", "c"), False),
        ("Latin_Alphita_Glossary_real", "latin_alphita.txt", ("a", "c", "s"), False),
        ("ENHG_Krauterbuch_Recipes_real", "enhg_krauterbuch_rezeptsammlung.txt", ("d", "v", "s"), False),
        ("Venetian_Quartine_Verse_real", "venetian_quartine_sec_xv.txt", ("d", "l", "e"), False),
        ("Tamil_Tirukkural_Verse_real", "tamil_tirukkural.txt", ("அ", "க", "ப"), False),
    ]
    for label, fn, sset, sm in candidates:
        p = PERIOD_DIR / fn
        if not p.exists():
            continue
        meta, lmeta = load_real_lines_meta(p, max_words=20000, strip_marks=sm)
        if lmeta["n_lines"] < 40 or lmeta["n_words"] < 400:
            real_line_tests[label] = {"skipped": True, **lmeta}
            continue
        res = eval_corpus(meta, sset)
        res["line_meta"] = lmeta
        res["strip_marks"] = sm
        real_line_tests[label] = res

    # 4. 20-folio Yale IIIF check sheet
    iiif_20 = select_20_iiif_folios(ZL_PATH)

    out = {
        "meta": {
            "runtime_s": round(time.time() - t0, 2),
            "zl_sha256_lf": sha256_lf(ZL_PATH),
            "it_sha256_lf": sha256_lf(IT_PATH),
        },
        "edition_audit": edition_audit,
        "voynich_parsing_sensitivity": voynich_sens,
        "real_line_genres": real_line_tests,
        "iiif_20_folios": iiif_20,
    }
    out_path = AUDIT_DIR / "path_a_local_audit_out.json"
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"WROTE {out_path} in {out['meta']['runtime_s']}s")
    print(f"EDITIONS={len(edition_audit)} SENS={len(voynich_sens)} REAL_LINES={len(real_line_tests)} IIIF_20={len(iiif_20)}")


if __name__ == "__main__":
    main()
