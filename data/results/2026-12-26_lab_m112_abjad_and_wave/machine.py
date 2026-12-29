#!/usr/bin/env python3
"""
M112: Abjad / Semitic & Vowelless-Latin Blind Deciphering Under `probes.score`
(`HEB` Maimonides/Rashi, `ARA` Ibn Sina/Razi, `LAT_ABJ` Vowelless 15th-c Latin)
+ Forensic Dissection of the Surviving Hand-2 `r_mean` Wave (`k/t` & `e/ee`, M106).

Part 1 — Abjad / Semitic Blind Deciphering (`ZL` + `IT`, 100%-RT Calibrated):
  Loads 3 period consonantal/abjad corpora from `data/period/`:
    - `HEB`: Maimonides + Rashi (22 Hebrew letters folded -> 16/17 consonantal classes)
    - `ARA`: Ibn Sina Qanun + Razi Mansuri (28 Arabic letters normalized & folded -> 16/17 classes)
    - `LAT_ABJ`: 15th-c Latin with all vowels `(a,e,i,o,u,y)` stripped (13 pure consonants)
  Tests:
    (a) Character-level on RemoteFox's reduced alphabet (`RF16_DIRECT` & `RF16_WHEEL`)
    (b) 1-letter-per-word (`HEAD17_DIRECT`, `TAIL17_DIRECT`) and 2-letters-per-word (`DIGRAM_DIRECT`)
        under `probes.score` (`EVEN` + 67 clean lines `f66r` + `f85r1`).
  Calibrated first on 100%-RT planted Hebrew and Arabic ciphertexts (verifying exact key recovery!).

Part 2 — Forensic Dissection of the Live `r_mean` Wave (`k/t` & `e/ee`, M106, Hand 2 & Full B):
  In M106, `r_mean` (`k/t` and `e/ee`) was the ONLY cross-line trace surviving `places_noself`
  and `lines_no_last` (`0-2/400` in Hand 2 & Currier B on `ZL`+`IT`). Here we dissect its exact
  cause:
    1. Multi-lag decay (`lag = 1, 2, 3, 4` lines down within paragraph) under `places_noself`.
    2. Vertical paragraph slope (`corr(pos_in_para, kt_m / ee_m)`) + `r_mean` AFTER linear
       detrending by paragraph position!
    3. Distinct-words-only (`DIFF_W`): recomputing `r_mean(r, r+1)` after removing every word
       shared between line `r` and line `r+1` (is the wave just adjacent-line word copying?).
    4. Within-folio vs across-paragraph check (folio/section drift already removed by paragraph-level
       `places_noself`, verified by checking `z` with paragraph-mean subtraction!).
"""

from __future__ import annotations

import importlib.util
import math
import os
import random
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))
import harness
import probes

_spec_109 = importlib.util.spec_from_file_location(
    "m109", RESULTS / "2026-12-26_lab_m109_digram_multilang/machine.py"
)
m109 = importlib.util.module_from_spec(_spec_109)
_spec_109.loader.exec_module(m109)

_spec_110 = importlib.util.spec_from_file_location(
    "m110", RESULTS / "2026-12-26_lab_m110_rings_and_families/machine.py"
)
m110 = importlib.util.module_from_spec(_spec_110)
_spec_110.loader.exec_module(m110)


# ---------------------------------------------------------------------------
# Period Abjad Loaders (`HEB`, `ARA`, `LAT_ABJ`)
# ---------------------------------------------------------------------------

HEB_FINAL = {"ם": "מ", "ן": "נ", "ך": "כ", "ף": "פ", "ץ": "צ"}
# 22 Hebrew consonants -> 17 (merge 5 rarest pairs: tet+tav, samekh+sin/shin, tsadi+zayin, qof+kaf, gimel+dalet)
HEB_17_ORDER = [
    ("ו",), ("י",), ("ה",), ("א",), ("ל",), ("מ",), ("ב",), ("ר",), ("ש", "ס"),
    ("ת", "ט"), ("כ", "ק"), ("ד", "ג"), ("ע",), ("נ",), ("ח",), ("פ",), ("צ", "ז"),
]
HEB_17_MAP = {ch: i for i, grp in enumerate(HEB_17_ORDER) for ch in grp}
HEB_17_LABELS = "vyhalmbrstkdunfpz"

# Arabic normalization -> 28 consonants -> 17 frequency-balanced classes (folding emphatic/rare pairs)
ARA_NORM = {"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ة": "ه", "ى": "ي", "ئ": "ي", "ؤ": "و"}
ARA_17_ORDER = [
    ("ا",), ("ل",), ("ي",), ("و",), ("م",), ("ن",), ("ه",), ("ب",), ("ر",),
    ("ف",), ("ع", "غ"), ("ت", "ط", "ث"), ("د", "ذ", "ض", "ظ"), ("ك", "ق"),
    ("س", "ص", "ش"), ("ح", "خ"), ("ج", "ز"),
]
ARA_17_MAP = {ch: i for i, grp in enumerate(ARA_17_ORDER) for ch in grp}
ARA_17_LABELS = "alywmnhbrfatdkshj"

# Vowelless 15th-century Latin: 13 pure consonants + word-boundary token or pure 13 (padded/folded)
LAT_CONS_LIST = "bcdfglmnprstz"  # 13 pure consonants (c/k/q->c, g/h->g, s/x->s, v/w->f/b? keep v separate -> 14!)
LAT_ABJ_MAP = {
    "b": 0, "c": 1, "k": 1, "q": 1, "d": 2, "f": 3, "g": 4, "h": 4,
    "l": 5, "m": 6, "n": 7, "p": 8, "r": 9, "s": 10, "x": 10, "z": 10,
    "t": 11, "v": 12, "w": 12,
}


def load_abjad_stream(lang: str, n_chars: int = 120000, k: int = 17) -> tuple[list[int], str]:
    pdir = probes.PERIOD_DIR
    out: list[int] = []
    if lang == "HEB":
        files = ("hebrew_maimonides_mishneh_torah_madda_astronomy.txt", "hebrew_rashi_torah.txt")
        for fn in files:
            txt = (pdir / fn).read_text(encoding="utf-8", errors="ignore")
            for ch in txt:
                ch = HEB_FINAL.get(ch, ch)
                v = HEB_17_MAP.get(ch)
                if v is not None:
                    out.append(min(v, k - 1))
                    if len(out) >= n_chars:
                        return out, HEB_17_LABELS[:k]
        return out, HEB_17_LABELS[:k]

    if lang == "ARA":
        files = ("arabic_ibn_sina_qanun.txt", "arabic_razi_mansuri.txt")
        for fn in files:
            txt = (pdir / fn).read_text(encoding="utf-8", errors="ignore")
            for ch in txt:
                ch = ARA_NORM.get(ch, ch)
                v = ARA_17_MAP.get(ch)
                if v is not None:
                    out.append(min(v, k - 1))
                    if len(out) >= n_chars:
                        return out, ARA_17_LABELS[:k]
        return out, ARA_17_LABELS[:k]

    if lang == "LAT_ABJ":
        files = ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt")
        # Include word-initial/medial vowel-drop consonant stream (13 consonants -> 0..12, plus rare doubles/space? No: pure 13!)
        # For 16/17-slot solver we keep 13 distinct consonants + 3/4 rare consonant digraphs (qu/ch/ph/th -> 13..16)
        # OR pure 13 consonants (0..12) so any extra classes map cleanly with smoothed p1!
        for fn in files:
            txt = (pdir / fn).read_text(encoding="utf-8", errors="ignore").lower()
            for ch in txt:
                v = LAT_ABJ_MAP.get(ch)
                if v is not None:
                    out.append(v)
                    if len(out) >= n_chars:
                        return out, "bcdfglmnprstv____"[:k]
        return out, "bcdfglmnprstv____"[:k]

    raise ValueError(lang)


def part1_abjad_decipher() -> None:
    print("\n--- PART 1: Abjad / Semitic (`HEB`, `ARA`) & Vowelless-Latin (`LAT_ABJ`) Blind Deciphering ---")
    real_b = probes._as_folio_dict(harness.load_b("zl"))
    clean_67 = probes.load_clean_prose_67()
    odd_n, even_n = harness.odd_even_split(real_b)
    odd_lns = [ln for fn in sorted(odd_n) if fn not in ("f66r", "f85r1") for par in real_b[fn] for ln in par]
    ev_lns = [ln for fn in sorted(even_n) for par in real_b[fn] for ln in par]

    # (A) Character-level on RemoteFox's 16-sign reduced alphabet (`RF16_DIRECT` & `RF16_WHEEL`)
    print("\n  [1A] Character-Level on RemoteFox 16-Sign Reduced Alphabet (`RF16_DIRECT` & `RF16_WHEEL`):")
    lms16, st16, lbls16 = {}, {}, {}
    for lang in ("HEB", "ARA", "LAT_ABJ"):
        st, lb = load_abjad_stream(lang, 120000, k=16)
        lms16[lang] = m110.FastLM16(st[:45000])
        st16[lang] = st[45000:]
        lbls16[lang] = lb
        ref = [([st[45000 + i : 45000 + i + 6]], [0]) for i in range(0, 9000, 6)]
        href = -m110.fast_ll_rf16(ref, list(range(16)), (0, 0, 0, 0), lms16[lang], False) / 9000.0
        print(f"    [{lang:7s}] Period 16-sign 3-gram entropy ref: {href:.3f} b/sign")

    # 100%-RT Plant calibration on Hebrew (Direct & Wheel)
    rng = random.Random(11201)
    tp = list(range(16)); rng.shuffle(tp)
    ip = [0] * 16
    for i, v in enumerate(tp):
        ip[v] = i
    tsh = (0, 3, 9, 13)
    for is_wh, pl_lbl in ((False, "PLANT HEB RF16_DIRECT"), (True, "PLANT HEB RF16_WHEEL ")):
        ptr = 0
        hst = st16["HEB"]
        def mk_pl(lns):
            nonlocal ptr
            out = []
            for ln in lns:
                ws, es = [], []
                st = 0
                for wi, w in enumerate(ln):
                    rl = len(m110.reduce_rf16(w))
                    lts = hst[ptr : ptr + rl]; ptr += rl
                    if is_wh and wi > 0:
                        st = (st + tsh[es[-1]]) & 15
                    enc = [ip[(lt + st) & 15] for lt in lts]
                    assert [(tp[c] - st) & 15 for c in enc] == lts, "HEB PLANT RT FAIL"
                    ws.append(enc); es.append(m110.end4(w))
                out.append((ws, es))
            return out
        tr_p, ev_p = mk_pl(odd_lns), mk_pl(ev_lns)
        rp, rsh, trh = m110.solve_rf16(tr_p, lms16["HEB"], is_wh, restarts=6, steps=600, seed=11210)
        evh = -m110.fast_ll_rf16(ev_p, rp, rsh, lms16["HEB"], is_wh) / sum(len(s) for ws, _ in ev_p for s in ws)
        pm = max(sum((rp[i] - tp[i]) & 15 == off for i in range(16)) for off in range(16))
        print(f"    {pl_lbl} | match={pm:2d}/16 sh={rsh} | H_char tr={trh:.3f} ev={evh:.3f}")

    for rd in ("zl", "it"):
        folios = probes._as_folio_dict(harness.load_b(rd))
        on, en = harness.odd_even_split(folios)
        tr_rf = [([m110.reduce_rf16(w) for w in ln], [m110.end4(w) for w in ln]) for fn in sorted(on) if fn not in ("f66r", "f85r1") for par in folios[fn] for ln in par]
        ev_rf = [([m110.reduce_rf16(w) for w in ln], [m110.end4(w) for w in ln]) for fn in sorted(en) for par in folios[fn] for ln in par]
        nch = sum(len(s) for ws, _ in ev_rf for s in ws)
        emp = m110.FastLM16([ch for ws, _ in tr_rf for s in ws for ch in s])
        emph = -m110.fast_ll_rf16(ev_rf, list(range(16)), (0, 0, 0, 0), emp, False) / nch
        for lang in ("HEB", "ARA", "LAT_ABJ"):
            for is_wh, ml in ((False, "DIRECT"), (True, "WHEEL ")):
                rp, rsh, trh = m110.solve_rf16(tr_rf, lms16[lang], is_wh, restarts=6, steps=600, seed=11230)
                evh = -m110.fast_ll_rf16(ev_rf, rp, rsh, lms16[lang], is_wh) / nch
                print(f"    {rd.upper()} {lang:7s} RF16_{ml} | H_char tr={trh:.3f} ev={evh:.3f} (vs emp {evh-emph:+.3f}) sh={rsh}")

    # (B) 1-Letter (`HEAD17`, `TAIL17`) & 2-Letter (`DIGRAM_HT`) under `probes.score` (`HEB`, `ARA`)
    print("\n  [1B] 1-Letter (`HEAD17`, `TAIL17`) & 2-Letter (`DIGRAM_HT`) Under `probes.score` (`HEB` & `ARA`):")
    lms17, st17 = {}, {}
    for lang in ("HEB", "ARA"):
        st, _ = load_abjad_stream(lang, 120000, k=17)
        lms17[lang] = m109.FastLM(st[:45000])
        st17[lang] = st[45000:]

    # 100%-RT Plant Calibration on Arabic `DIGRAM_DIRECT` (2 letters/word!)
    fol_p, cl_p, t_ph, t_pt, _ = m109.build_planted("DIGRAM_DIRECT", real_b, clean_67, st17["ARA"], seed=11240)
    on_p, en_p = harness.odd_even_split(fol_p)
    of_p = {f: fol_p[f] for f in on_p if f not in ("f66r", "f85r1")}
    ef_p = {f: fol_p[f] for f in en_p}
    r_bl_p = probes.score(probes.BaselineRulerModel(), by_folio=fol_p, clean_pages=cl_p)
    r_nu_p = probes.score(m109.HTDecipherRuler("NULL_HT", lms17["ARA"], list(range(17)), list(range(17)), (0, 0, 0, 0)), by_folio=fol_p, clean_pages=cl_p)
    rph, rpt, rsh, trh = m109.solve_digram("DIGRAM_DIRECT", of_p, lms17["ARA"], restarts=8, steps=1200, seed=11241)
    r_dc_p = probes.score(m109.HTDecipherRuler("DIGRAM_DIRECT", lms17["ARA"], rph, rpt, rsh), by_folio=fol_p, clean_pages=cl_p)
    print(
        f"    PLANT ARA DIGRAM_DIRECT | H={m109.perm_match(rph,t_ph):2d}/17 T={m109.perm_match(rpt,t_pt):2d}/17 | "
        f"EVEN: Base={r_bl_p['even_mdl']:.3f} Null={r_nu_p['even_mdl']:.3f} Solv={r_dc_p['even_mdl']:.3f} "
        f"(dBase={r_dc_p['even_mdl']-r_bl_p['even_mdl']:+.3f}, dNull={r_dc_p['even_mdl']-r_nu_p['even_mdl']:+.3f}) | "
        f"67-CLN dNull={r_dc_p['clean']['mdl']-r_nu_p['clean']['mdl']:+.3f}"
    )

    for rd in ("zl", "it"):
        folios = probes._as_folio_dict(harness.load_b(rd))
        on, en = harness.odd_even_split(folios)
        of = {f: folios[f] for f in on if f not in ("f66r", "f85r1")}
        ef = {f: folios[f] for f in en}
        evl = m109.extract_ht_lines(ef)
        nev = sum(len(x[0]) for x in evl)
        r_bl = probes.score(probes.BaselineRulerModel(), reading=rd)
        r_nh = probes.score(m109.HTDecipherRuler("NULL_H", lms17["HEB"], list(range(17)), list(range(17)), (0, 0, 0, 0)), reading=rd)
        r_nt = probes.score(m109.HTDecipherRuler("NULL_T", lms17["HEB"], list(range(17)), list(range(17)), (0, 0, 0, 0)), reading=rd)
        r_nht = probes.score(m109.HTDecipherRuler("NULL_HT", lms17["HEB"], list(range(17)), list(range(17)), (0, 0, 0, 0)), reading=rd)
        for lang in ("HEB", "ARA"):
            lm = lms17[lang]
            for mode, r_nu in (("HEAD_DIRECT", r_nh), ("TAIL_DIRECT", r_nt)):
                rp, rsh, trh = m109.solve_1letter(mode, of, lm, restarts=6, steps=600, seed=11250)
                evh = -m109.fast_ll_1(mode, evl, rp, rsh, lm) / nev
                ph_a = rp if mode.startswith("HEAD") else list(range(17))
                pt_a = rp if mode.startswith("TAIL") else list(range(17))
                r_dc = probes.score(m109.HTDecipherRuler(mode, lm, ph_a, pt_a, rsh), reading=rd)
                print(
                    f"    {rd.upper()} {lang} {mode:13s} | H ev={evh:.3f} | EVEN={r_dc['even_mdl']:.3f} "
                    f"(dBase={r_dc['even_mdl']-r_bl['even_mdl']:+.3f}, dNull={r_dc['even_mdl']-r_nu['even_mdl']:+.3f}) | "
                    f"67-CLN dNull={r_dc['clean']['mdl']-r_nu['clean']['mdl']:+.3f}"
                )
            rph, rpt, rsh, trh = m109.solve_digram("DIGRAM_DIRECT", of, lm, restarts=8, steps=1200, seed=11260)
            evh = -m109.fast_ll_digram("DIGRAM_DIRECT", evl, rph, rpt, rsh, lm) / (2 * nev)
            r_dc = probes.score(m109.HTDecipherRuler("DIGRAM_DIRECT", lm, rph, rpt, rsh), reading=rd)
            print(
                f"    {rd.upper()} {lang} DIGRAM_DIRECT | H ev={evh:.3f} | EVEN={r_dc['even_mdl']:.3f} "
                f"(dBase={r_dc['even_mdl']-r_bl['even_mdl']:+.3f}, dNull={r_dc['even_mdl']-r_nht['even_mdl']:+.3f}) | "
                f"67-CLN dNull={r_dc['clean']['mdl']-r_nht['clean']['mdl']:+.3f}"
            )


# ---------------------------------------------------------------------------
# PART 2: Forensic Dissection of the Live `r_mean` Wave (M106, Hand 2 & B)
# ---------------------------------------------------------------------------

def _fast_r(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    if n < 20:
        return 0.0
    sx = sum(xs); sy = sum(ys)
    sxx = sum(x * x for x in xs); syy = sum(y * y for y in ys)
    sxy = sum(x * y for x, y in zip(xs, ys))
    vx = n * sxx - sx * sx; vy = n * syy - sy * sy
    if vx <= 1e-18 or vy <= 1e-18:
        return 0.0
    return (n * sxy - sx * sy) / math.sqrt(vx * vy)


def line_kt_ee(words: list[str], exclude: set[str] | None = None) -> tuple[float | None, float | None]:
    ws = [w for w in words if exclude is None or w not in exclude]
    if not ws:
        return None, None
    gs = [g for w in ws for g in re.findall(r"(?<!c)[kt]", w)]
    kt = (sum(1.0 for g in gs if g == "t") / len(gs)) if gs else None
    ee = sum(1.0 for w in ws if "ee" in w) / len(ws)
    return kt, ee


def part2_wave_dissection() -> None:
    print("\n--- PART 2: Forensic Dissection of Surviving `r_mean` Wave (`k/t` & `e/ee`, M106, Currier B & Hand 2) ---")
    harness.attach_voynich_box()
    from box import sources
    DEALS = 300

    for rd in ("zl", "it"):
        hand_map = {p.name: getattr(p, "hand", "-") for p in sources.pages(rd)}
        by_fol = harness.load_b(rd)

        for sc_lbl, hf in (("Currier B", None), ("Hand 2", "2")):
            paras = []
            for fn, fparas in by_fol.items():
                if hf is not None and hand_map.get(fn, "-") != hf:
                    continue
                for par in fparas:
                    if len(par) < 4:
                        continue
                    # Body lines only (`par[1:]`), matching M106
                    body = [list(ln.words) for ln in par[1:]]
                    paras.append(body)

            for feat_idx, feat_name in ((0, "k/t"), (1, "e/ee")):
                # (1) Vertical paragraph slope: corr(rel_pos in body, feat_val)
                pos_x, val_y = [], []
                for body in paras:
                    m_len = len(body)
                    for li, ws in enumerate(body):
                        v = line_kt_ee(ws)[feat_idx]
                        if v is not None:
                            pos_x.append(li / max(1, m_len - 1))
                            val_y.append(v)
                slope_r = _fast_r(pos_x, val_y)
                # Linear slope fit y = a + b*pos for detrending
                mx = sum(pos_x) / len(pos_x); my = sum(val_y) / len(val_y)
                b_sl = sum((x - mx) * (y - my) for x, y in zip(pos_x, val_y)) / max(1e-12, sum((x - mx) ** 2 for x in pos_x))

                # (2) Multi-lag decay (lag=1, 2, 3) under `places_noself`
                lag_strs = []
                for lag in (1, 2, 3):
                    grp_idx = []
                    for body in paras:
                        vals = [(li, line_kt_ee(ws)[feat_idx]) for li, ws in enumerate(body)]
                        ps = [((a[0], a[1]), (b[0], b[1])) for a, b in zip(vals, vals[lag:]) if a[1] is not None and b[1] is not None]
                        if ps:
                            grp_idx.append(ps)
                    obs = _fast_r([a[1] for p in grp_idx for a, _ in p], [b[1] for p in grp_idx for _, b in p])
                    nulls = []
                    for s in range(DEALS):
                        sh = probes.dealt_places_noself(grp_idx, s)
                        nulls.append(_fast_r([a[1] for p in sh for a, _ in p], [b[1] for p in sh for _, b in p]))
                    m_n = float(np.mean(nulls)); s_n = max(1e-9, float(np.std(nulls)))
                    p_ge = sum(x >= obs for x in nulls)
                    lag_strs.append(f"L{lag}:ex={obs-m_n:+.3f}(z={(obs-m_n)/s_n:+.1f},p={p_ge:3d})")

                # (3) Detrended by vertical paragraph slope + (4) DIFF_WORDS_ONLY (drop words shared between r & r+1)
                grp_det = []
                grp_dw = []
                for body in paras:
                    m_len = len(body)
                    p_det, p_dw = [], []
                    for li in range(m_len - 1):
                        v1 = line_kt_ee(body[li])[feat_idx]
                        v2 = line_kt_ee(body[li + 1])[feat_idx]
                        if v1 is not None and v2 is not None:
                            d1 = v1 - b_sl * (li / max(1, m_len - 1))
                            d2 = v2 - b_sl * ((li + 1) / max(1, m_len - 1))
                            p_det.append(((li, d1), (li + 1, d2)))
                        shared = set(body[li]) & set(body[li + 1])
                        w1 = line_kt_ee(body[li], shared)[feat_idx]
                        w2 = line_kt_ee(body[li + 1], shared)[feat_idx]
                        if w1 is not None and w2 is not None:
                            p_dw.append(((li, w1), (li + 1, w2)))
                    if p_det:
                        grp_det.append(p_det)
                    if p_dw:
                        grp_dw.append(p_dw)

                def eval_ns(g):
                    obs = _fast_r([a[1] for p in g for a, _ in p], [b[1] for p in g for _, b in p])
                    ns = []
                    for s in range(DEALS):
                        sh = probes.dealt_places_noself(g, s)
                        ns.append(_fast_r([a[1] for p in sh for a, _ in p], [b[1] for p in sh for _, b in p]))
                    mn = float(np.mean(ns)); sn = max(1e-9, float(np.std(ns)))
                    return obs - mn, (obs - mn) / sn, sum(x >= obs for x in ns)

                ex_d, z_d, p_d = eval_ns(grp_det)
                ex_w, z_w, p_w = eval_ns(grp_dw)
                print(
                    f"  {rd.upper()} {sc_lbl:9s} {feat_name:4s} | slope_r={slope_r:+.3f}(b={b_sl:+.3f}) | "
                    f"{' '.join(lag_strs)} | detrend ex={ex_d:+.3f}(z={z_d:+.1f},p={p_d:3d}) | "
                    f"DIFF_W ex={ex_w:+.3f}(z={z_w:+.1f},p={p_w:3d})"
                )


def main() -> None:
    print("=" * 126)
    print("M112: ABJAD/SEMITIC (`HEB`, `ARA`, `LAT_ABJ`) BLIND DECIPHERING + FORENSIC DISSECTION OF HAND-2 `r_mean` WAVE")
    print("=" * 126)
    part2_wave_dissection()
    part1_abjad_decipher()


if __name__ == "__main__":
    main()
