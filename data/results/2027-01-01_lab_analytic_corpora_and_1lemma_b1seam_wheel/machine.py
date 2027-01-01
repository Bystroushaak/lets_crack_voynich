#!/usr/bin/env python3
"""
W27:
  - Part 1:
      1.1 Full screening of all local historical corpora in data/period/ (>= 18k tokens,
          trimmed to 23,200 tokens on Currier B's structure): TypW, TypM(suf2), TypM(lem),
          Top30M%, HapM%, OOV_50/50%, TTR1k, and banded PB_W/M(B2..B5) WF/WS for the top-15
          most compact corpora overall and top-15 authentic medieval/Renaissance European
          corpora vs B_ZL, B_IT, ITAMED_3SEC, and the selected compact 3-section European
          corpus CAST_ASTRO_3SEC.
      1.2 Currier B Part 1B(P) audit: P(P_1 == P_2 | LAG>=3, same M) vs DIFF_PARA_SAME_FOL
          across B1_TOP30, B2..B3, B4..B5, V4_KEEP_ALL, V4K_LEN>=4, V4K_L4_COMP, V4K_L4_NONC
          in B_ZL, B_IT, REGLUE_ZL + clean anchors f66r & f85r1 (paired directly alongside
          Part 1B(E)).

  - Part 2: 3 strictly 100% LOSSLESS (200/200 EXACT RT, ZERO SAT, ZERO LOSSY_ABBREV_BOUND,
    0% CANON_A leak, 0 sh-split, stateless w-free & E_{t-1}-free read()) wheels testing all
    three clean escapes from the W25+W26 clamp against the complete 19-metric scorecard +
    Part 1B(P), Part 1B(E), B1xB1 core_Dir, BOTH/LEFT/RIGHT PPMI-SVD, PB_W/M, N_eff:
      1. UNIFIED_1LEMMA_B1SEAM_ITAMED3SEC_LOSSLESS_RT (ITAMED_3SEC): strict 1-lemma-per-M
         in B2..B5+Hapax + W25 seam 2-allograph E in C0..C3 + W26 stateless 2-3-head B1
         seam routing + softened P=='' head|E ~ +250 mb + E_{t-1}-indep clitic + B<->G +
         bifolio-smooth E-drift.
      2. UNIFIED_1LEMMA_B1SEAM_COMPACT_LANG_LOSSLESS_RT (CAST_ASTRO_3SEC): exact same
         unified 1-lemma + B1-seam architecture #1 over the most compact authentic 3-section
         European corpus from Part 1.1 (Alfonso X Castilian astronomical/astrological
         treatises: Saber de Astronomia + Canones de Albateni + Libro de las Cruzes).
      3. PREFIX_DISAMBIG_M1700_ITAMED3SEC_LOSSLESS_RT (ITAMED_3SEC): packs mid/rare Italian
         lemmas 2-per-M under compositional M_a+M_b (target TypM ~ 1,700-1,900) and
         disambiguates the 2 lemmas via disjoint PREFIX groups P_GROUP_0 = ('','l','r') vs
         P_GROUP_1 = ('o','qo','y','d','s'), leaving E 100% free for W25 2-allograph E
         and bifolio drift.
"""

from __future__ import annotations

import collections
import functools
import importlib.util
import math
import random
import re
import statistics
import sys
import time
import unicodedata
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

W9_DIR = LAB / "runs" / "neon_astrolab" / "2027-01-01_em_seam_anatomy_and_chain_pme"
if str(W9_DIR) not in sys.path:
    sys.path.insert(0, str(W9_DIR))

import harness
import machine as w9


def _load_mod(name: str, rel: str):
    path = LAB / rel
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


w26 = _load_mod("w26_mod", "runs/neon_astrolab/2027-01-01_balanced_m1700_packing_and_soft_head_seam/machine.py")
w25 = w26.w25
w24 = w26.w24
w22 = w26.w22
w21 = w26.w21
w20 = w26.w20
w19 = w26.w19
w18 = w26.w18
w17 = w26.w17
w16 = w26.w16
w15 = w26.w15
w14 = w26.w14
w12 = w26.w12

SEED = 20270101 + 2727
LAGS = (1, 2, 3, 4, 5, 6)
PERIOD_DIR = Path(__file__).resolve().parents[2] / "period"
CLITIC_SET = w17.CLITIC_SET
CLITIC_BY_FE = w17.CLITIC_BY_FE
ENDS_23 = w21.ENDS_23
PARADIGM_12_ALLO2_SLOTS = w25.PARADIGM_12_ALLO2_SLOTS
REV_ALLO2_E_MAP = w25.REV_ALLO2_E_MAP
PARADIGM_B1_HYBRID_SLOTS = w26.PARADIGM_B1_HYBRID_SLOTS
REV_B1_HYBRID_E_MAP = w26.REV_B1_HYBRID_E_MAP
SEAM_POLE_POS = w25.SEAM_POLE_POS
SEAM_POLE_NEG = w25.SEAM_POLE_NEG

# Disjoint CANON_A prefix groups for Machine 3 (2-lemma prefix disambiguation)
P_GROUP_0: tuple[str, ...] = ("", "l", "r")
P_GROUP_1: tuple[str, ...] = ("o", "qo", "y", "d", "s")
P_TO_GROUP: dict[str, int] = {p: 0 for p in P_GROUP_0} | {p: 1 for p in P_GROUP_1}
assert set(P_TO_GROUP.keys()) == set(w9.P_POOL_A)


@functools.lru_cache(maxsize=65536)
def cached_pme(w: str) -> tuple[str, str, str]:
    return w9.canon_pme_split(w, "CANON_A")


def is_canon_a_clean(tok: str) -> bool:
    if not tok:
        return False
    pr, m, en = cached_pme(tok)
    return pr + m + en == w9.unpack_bench_state(tok)


def check_zero_h_artifacts(corp: dict[str, list[list[list[str]]]], label: str) -> int:
    return w24.check_zero_h_artifacts(corp, label)


# ======================================================================================
# DETERMINISTIC CASTILIAN & GENERIC EUROPEAN LEMMA GROUPERS (100% LOSSLESS KEYING)
# ======================================================================================

_CAST_FUNC_GROUPS: dict[str, str] = {}
for _gk, _ws in (
    ("_C_DE", ("de", "del", "dela", "delos", "delas", "d", "des", "desde")),
    ("_C_EN", ("en", "nel", "nela", "sobre", "so", "entre", "por", "pora", "para")),
    ("_C_A", ("a", "al", "ala", "alos", "alas", "con", "sin", "sen")),
    ("_C_ET", ("e", "et", "y", "o", "u", "ni", "nin", "mas", "pero", "que", "ca", "si", "sy")),
    ("_C_ART", ("el", "la", "lo", "los", "las", "ell", "un", "una", "uno", "unos", "unas", "algund", "algun", "alguna", "algunos", "algunas")),
    ("_C_DEM", ("este", "esta", "esto", "estos", "estas", "ese", "esa", "eso", "esos", "esas", "aquel", "aquella", "aquello", "aquellos", "aquellas", "tal", "tales")),
    ("_C_NEG", ("non", "no", "nunca", "ningun", "ninguno", "ninguna", "nada")),
    ("_C_SER", ("ser", "es", "son", "sea", "sean", "era", "eran", "fue", "fueron", "fuere", "fueren", "fuesse", "fuessen", "sera", "seran", "seydo", "sido")),
    ("_C_AVER", ("auer", "aver", "haber", "ha", "a", "an", "han", "aya", "ayan", "auia", "auie", "auian", "ouo", "ouiere", "ouieren", "aura", "auran", "auido")),
    ("_C_FAZER", ("fazer", "hazer", "faze", "fazen", "faga", "fagan", "fecho", "fecha", "fechos", "fechas", "fizo", "fizieron", "fara", "faran", "faziendo")),
    ("_C_PODER", ("poder", "puede", "pueden", "pueda", "puedan", "podra", "podran", "pudo", "podia", "podie")),
    ("_C_DECIR", ("dezir", "dize", "dizen", "diga", "digan", "dicho", "dicha", "dichos", "dichas", "dixo", "dixeron", "diximos")),
    ("_C_PONER", ("poner", "pone", "ponen", "ponga", "pongan", "puesto", "puesta", "puestos", "puestas", "puso", "pondras", "pon")),
    ("_C_SABER", ("saber", "sabe", "saben", "sepa", "sepan", "sabido", "sabras", "sabra", "supo")),
    ("_C_SIGN", ("signo", "signos", "planeta", "planetas", "estrella", "estrellas", "grado", "grados", "minuto", "minutos")),
    ("_C_ADV", ("assi", "asi", "como", "commo", "quando", "donde", "onde", "pues", "despues", "antes", "luego", "entonce", "entonces", "siempre", "mucho", "mucha", "muchos", "muchas", "poco", "poca", "pocos", "pocas", "todo", "toda", "todos", "todas", "otro", "otra", "otros", "otras", "tanto", "tanta", "tantos", "tantas", "quanto", "quanta", "quantos", "quantas")),
):
    for _w in _ws:
        _CAST_FUNC_GROUPS.setdefault(_w, _gk)

_CAST_SUFS: tuple[str, ...] = (
    "amientos", "amiento", "aciones", "acion", "iciones", "icion", "edades", "idades",
    "ieron", "ieran", "iesen", "essen", "assen", "ieron", "aban", "aron", "ando", "iendo",
    "ados", "adas", "idos", "idas", "ado", "ada", "ido", "ida", "mos", "des", "les",
    "los", "las", "nes", "res", "tes", "ses", "mente", "eza", "ura", "ero", "era",
    "es", "as", "os", "an", "en", "ar", "er", "ir", "a", "e", "o", "s",
)


@functools.lru_cache(maxsize=65536)
def castilian_lemma_key(w: str) -> str:
    if w in _CAST_FUNC_GROUPS:
        return _CAST_FUNC_GROUPS[w]
    if len(w) <= 3:
        return w
    for sf in _CAST_SUFS:
        if w.endswith(sf) and len(w) - len(sf) >= 3:
            return w[: -len(sf)]
    return w


_GEN_EURO_SUFS: tuple[str, ...] = (
    "aciones", "amiento", "amenti", "imento", "azione", "izione", "ungen", "lichen",
    "ynge", "inge", "ando", "endo", "iendo", "aron", "ieron", "aban", "avano", "evano",
    "ados", "adas", "idos", "idas", "orum", "arum", "ibus", "atur", "entur", "antur",
    "ment", "tion", "sion", "ness", "heit", "keit", "lich", "isch", "ende", "ande",
    "ato", "ata", "ati", "ate", "eto", "ito", "ado", "ada", "ido", "ida", "ing", "yng",
    "eth", "ith", "est", "ist", "ung", "ten", "den", "ren", "nen", "sen", "les", "nes",
    "res", "tes", "ses", "es", "as", "os", "is", "us", "um", "am", "em", "an", "en",
    "in", "on", "ar", "er", "ir", "ed", "id", "yd", "a", "e", "i", "o", "u", "s", "n",
)


def generic_lemma_key(w: str, lang_prefix: str) -> str:
    if lang_prefix in ("italian", "italianmed", "venetian", "northitalian", "lombard", "sicilian"):
        return w25.italian_lemma_key(w)
    if lang_prefix in ("castilian", "aragonese", "judeocastilian", "aljamiado", "portuguese", "catalan"):
        return castilian_lemma_key(w)
    if lang_prefix == "latin":
        return w25.latin_lemma_key(w)
    if len(w) <= 3:
        return w
    for sf in _GEN_EURO_SUFS:
        if w.endswith(sf) and len(w) - len(sf) >= 3:
            return w[: -len(sf)]
    return w


def suf2_key(w: str) -> str:
    return w[:-2] if len(w) >= 5 else w


# ======================================================================================
# PART 1.1: FULL data/period/ SCREENING (>= 18k TOK, 23,200 TOK ON CURRIER B STRUCTURE)
# ======================================================================================

_RE_LAT = re.compile(r"[a-zA-Z\u00C0-\u024F]+")
_RE_UNI = re.compile(r"[^\W\d_]+", flags=re.UNICODE)

# Authentic European historical languages present in data/period/ (excluding modern 18th-20th c. Bible translations)
_EURO_HISTORIC_PREFIXES = frozenset({
    "castilian", "aragonese", "catalan", "portuguese", "galician", "occitan",
    "italian", "italianmed", "venetian", "northitalian", "lombard", "sicilian", "francoitalian",
    "latin", "me", "ofr", "frm", "mhg", "enhg", "mdu", "oldczech", "polish", "croatian",
    "hungarian", "greekvern", "welsh", "irish", "basque", "albanian", "danish", "swedish",
    "icelandic", "oldnorse", "scots", "lowgerman", "judeocastilian", "aljamiado",
})


_RE_ASCII_W = re.compile(r"[a-z]+")


def _fast_scan_period_file(path: Path, max_tokens: int = 23200) -> tuple[str, list[str]]:
    """
    Ultra-fast bounded scanner for all 677 data/period/ files: skips files < 65 KB,
    reads 160 KB first (fallback only if < 23.2k tokens), bulk NFKD normalization.
    """
    sz = path.stat().st_size
    if sz < 65_000:
        return "SKIP", []
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        txt = fh.read(160_000)
    head_s = txt[:4000]
    ws_lat_h = _RE_LAT.findall(head_s)
    ws_uni_h = _RE_UNI.findall(head_s)
    is_non_lat = len(ws_lat_h) < 0.5 * max(1, len(ws_uni_h))
    if is_non_lat:
        if sz > 160_000:
            with open(path, "r", encoding="utf-8", errors="replace") as fh:
                txt = fh.read(450_000)
        ws_uni = _RE_UNI.findall(txt.lower())
        return "UNI", ws_uni[:max_tokens]
    if txt.isascii():
        ws = _RE_ASCII_W.findall(txt.lower())
    else:
        norm = unicodedata.normalize("NFKD", txt.lower()).encode("ascii", "ignore").decode("ascii")
        ws = _RE_ASCII_W.findall(norm)
    if len(ws) < max_tokens and sz > 160_000:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            txt = fh.read(320_000)
        if txt.isascii():
            ws = _RE_ASCII_W.findall(txt.lower())
        else:
            norm = unicodedata.normalize("NFKD", txt.lower()).encode("ascii", "ignore").decode("ascii")
            ws = _RE_ASCII_W.findall(norm)
    return "LAT", ws[:max_tokens]


def _load_period_paras_only(path: Path, is_lat: bool, max_tokens: int = 23200) -> list[list[str]]:
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        txt = fh.read(320_000 if is_lat else 600_000)
    paras: list[list[str]] = []
    n_tot = 0
    for pg in re.split(r"\n\s*\n", txt):
        if not pg.strip():
            continue
        if is_lat:
            p_ws = []
            for w in _RE_LAT.findall(pg):
                if w.isascii():
                    s = w.lower()
                else:
                    s = "".join(c for c in unicodedata.normalize("NFKD", w.lower()) if "a" <= c <= "z")
                if s:
                    p_ws.append(s)
        else:
            p_ws = [w.lower() for w in _RE_UNI.findall(pg) if w]
        if p_ws:
            paras.append(p_ws)
            n_tot += len(p_ws)
            if n_tot >= max_tokens + 500:
                break
    return paras


def _compute_stream_compactness(ws: list[str], lang_prefix: str) -> dict[str, float]:
    n = len(ws)
    w_set = set(ws)
    suf2_map = {w: suf2_key(w) for w in w_set}
    lem_map = {w: generic_lemma_key(w, lang_prefix) for w in w_set}
    mc_lem: collections.Counter[str] = collections.Counter()
    wc = collections.Counter(ws)
    for w, c in wc.items():
        mc_lem[lem_map[w]] += c
    top30_m = 100.0 * sum(c for _, c in mc_lem.most_common(30)) / max(1, n)
    hap_m = 100.0 * sum(1 for c in mc_lem.values() if c == 1) / max(1, len(mc_lem))
    half = n // 2
    s1_w = set(ws[:half])
    oov_w = 100.0 * sum(1 for w in ws[half:] if w not in s1_w) / max(1, n - half)
    ttrs = [len(set(ws[k : k + 1000])) / 1000.0 for k in range(0, n - 999, 1000)]
    ttr1k = statistics.fmean(ttrs) if ttrs else (len(w_set) / max(1, n))
    return {
        "n_tok": float(n),
        "typ_w": float(len(w_set)),
        "typ_m_suf2": float(len(set(suf2_map.values()))),
        "typ_m_lem": float(len(mc_lem)),
        "top30_m": top30_m,
        "hap_m": hap_m,
        "oov_w": oov_w,
        "ttr1k": ttr1k,
    }


def build_cast_astro_3sec_corpus(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
) -> tuple[dict[str, list[list[list[str]]]], dict[str, dict[str, str]]]:
    """
    Constructs the most compact authentic 3-section medieval European corpus from data/period/
    (`CAST_ASTRO_3SEC`, ~23k tok, NAT_PARA aligned onto Currier B's 83-folio / bifolio / section
    geometry) using 3 disjoint Alfonso X Castilian astronomical/astrological treatises:
      - BALNEO (20 fols, ~7.0k tok): Libros del saber de astronomia
      - HERBAL_B + PHARMA_COSMO + OTHER (40 fols, ~7.2k tok): Canones de Albateni
      - STARS (23 fols, ~8.8k tok): Libro de las cruzes
    """
    p_saber = w25._load_italian_nat_paras("castilian_libros_saber_astronomia.txt", min_w=12, max_w=135, split_chunk=80)
    p_albat = w25._load_italian_nat_paras("castilian_canones_albateni.txt", min_w=12, max_w=125, split_chunk=75)
    p_cruces = w25._load_italian_nat_paras("castilian_libro_cruces.txt", min_w=10, max_w=58, split_chunk=36)

    pool_map = {"BALNEO": "BAL", "HERBAL_B": "HRB", "PHARMA_COSMO": "HRB", "OTHER": "HRB", "STARS": "STR"}
    pools = {"BAL": p_saber, "HRB": p_albat, "STR": p_cruces}
    pos = {"BAL": 0, "HRB": 0, "STR": 0}
    fols_ord = sorted(b_zl.keys(), key=lambda f: (meta_zl[f]["section"], meta_zl[f]["bifolio"], meta_zl[f]["leaf"], f))

    corp: dict[str, list[list[list[str]]]] = {}
    for f in fols_ord:
        pk = pool_map[meta_zl[f]["section"]]
        pl = pools[pk]
        f_ps: list[list[list[str]]] = []
        for p in b_zl[f]:
            tlen = sum(len(ln) for ln in p)
            if pos[pk] >= len(pl):
                pos[pk] = 0
            pw = pl[pos[pk]]
            pos[pk] += 1
            cap = 88 if pk != "STR" else 34
            if len(pw) > cap and len(pw) > int(tlen * 1.12):
                pw = pw[: max(min(tlen, cap + 10), cap)]
            avg_l = max(5, round(tlen / max(1, len(p))))
            lns = [pw[k : k + avg_l] for k in range(0, len(pw), avg_l)]
            f_ps.append(lns)
        corp[f] = f_ps
    return corp, meta_zl


def run_part1_1_period_screening(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    it3_corp: dict[str, list[list[list[str]]]],
    it3_meta: dict[str, dict[str, str]],
    cast3_corp: dict[str, list[list[list[str]]]],
    cast3_meta: dict[str, dict[str, str]],
) -> None:
    print("\n=== PART 1.1: FULL data/period/ LOW-LEMMA CORPUS SCREENING (>= 18k TOK, TRIMMED TO 23,200 ON B STRUCTURE) ===", flush=True)
    b_fols_sorted = sorted(b_zl.keys())
    b_shape = [[[len(ln) for ln in p] for p in b_zl[f]] for f in b_fols_sorted]

    files = sorted(PERIOD_DIR.glob("*.txt"))
    all_rows: list[tuple[float, str, str, str, dict[str, float], Path]] = []
    n_ge18k = 0
    for f in files:
        kind, flat = _fast_scan_period_file(f, max_tokens=23200)
        if len(flat) < 18000:
            continue
        n_ge18k += 1
        lang = f.name.split("_")[0]
        ws_trim = flat[:23200]
        st = _compute_stream_compactness(ws_trim, lang)
        all_rows.append((st["typ_m_lem"], f.name, lang, kind, st, f))

    all_rows.sort(key=lambda x: (x[0], x[4]["typ_m_suf2"], x[1]))
    euro_rows = [
        r for r in all_rows
        if r[2] in _EURO_HISTORIC_PREFIXES
        and "bible" not in r[1].lower()
        and "baibala" not in r[1].lower()
    ]
    print(f"  Scanned {len(files)} files in data/period/ -> {n_ge18k} corpora with >= 18,000 tokens ({len(euro_rows)} authentic historical European non-Bible).", flush=True)

    def _eval_aligned_pb_row(
        label: str,
        corp: dict[str, list[list[list[str]]]],
        meta: dict[str, dict[str, str]],
        m_fn,
        suf2_fn,
        seed_off: int,
    ) -> str:
        all_w = [w for ps in corp.values() for p in ps for ln in p for w in ln]
        n = len(all_w)
        half = n // 2
        s1_w = set(all_w[:half])
        oov_w = 100.0 * sum(1 for w in all_w[half:] if w not in s1_w) / max(1, n - half)
        ttrs = [len(set(all_w[k : k + 1000])) / 1000.0 for k in range(0, n - 999, 1000)]
        ttr1k = statistics.fmean(ttrs) if ttrs else (len(set(all_w)) / max(1, n))
        typm_s2 = len({suf2_fn(w) for w in set(all_w)})
        rw = w24.quick_banded_pb_summary(corp, meta, lambda w: w, n_null=4, seed=SEED + 100 + seed_off)
        rm = w24.quick_banded_pb_summary(corp, meta, m_fn, n_null=4, seed=SEED + 200 + seed_off)
        return (
            f"    {label:<44} | {int(rw['n_typ']):5d} {typm_s2:5d} {int(rm['n_typ']):5d} | "
            f"{rm['top30_pct']:5.1f}% {rm['hap_pct']:4.1f}% {oov_w:4.1f}% {ttr1k:.3f} | "
            f"{rw['pb_wf']:4.2f}/{rw['pb_ws']:4.2f}x  {rm['pb_wf']:4.2f}/{rm['pb_ws']:4.2f}x"
        )

    def _align_paras(paras: list[list[str]], target_n: int) -> tuple[dict[str, list[list[list[str]]]], dict[str, dict[str, str]]]:
        corp, _ = w17.build_aligned_corpus(paras, b_shape, target_n, force_fixed=False)
        m_out = {f: dict(meta_zl[b_fols_sorted[min(i, len(b_fols_sorted) - 1)]]) for i, f in enumerate(sorted(corp.keys()))}
        return corp, m_out

    hdr = (
        f"    {'Corpus / Reference':<44} | {'TypW':>5} {'M_s2':>5} {'M_lem':>5} | "
        f"{'T30M%':>6} {'HapM%':>5} {'OOV%':>5} {'TTR1k':>5} | {'PB_W(WF/WS)':>11}  {'PB_M(WF/WS)':>11}"
    )

    print("\n  [1.1A] References + Selected 3-Section European Corpora:")
    print(hdr)
    print("    " + "-" * 108)
    print(_eval_aligned_pb_row("REAL_CURRIER_B_ZL (CANON_A M)", b_zl, meta_zl, lambda w: cached_pme(w)[1], lambda w: cached_pme(w)[1], 1))
    print(_eval_aligned_pb_row("REAL_CURRIER_B_IT (CANON_A M)", b_it, meta_it, lambda w: cached_pme(w)[1], lambda w: cached_pme(w)[1], 2))
    print(_eval_aligned_pb_row("ITAMED_3SEC (W25 3-sec 14-15c Italian)", it3_corp, it3_meta, w25.italian_lemma_key, suf2_key, 3))
    print(_eval_aligned_pb_row("CAST_ASTRO_3SEC (3-sec Castilian Astro)", cast3_corp, cast3_meta, castilian_lemma_key, suf2_key, 4))

    pb_cache: dict[str, str] = {}
    print("\n  [1.1B] TOP-15 Most Compact Corpora OVERALL in data/period/ (>= 18k tok, ranked by TypM_lem):")
    print(hdr)
    print("    " + "-" * 108)
    for idx, (_, fname, lang, kind, st, fpath) in enumerate(all_rows[:15]):
        tn = min(23200, int(st["n_tok"]))
        paras = _load_period_paras_only(fpath, kind == "LAT", max_tokens=23200)
        corp, meta = _align_paras(paras, tn)
        lfn = lambda w, lg=lang: generic_lemma_key(w, lg)
        row_s = _eval_aligned_pb_row(fname[:44], corp, meta, lfn, suf2_key, 20 + idx)
        pb_cache[fname] = row_s
        print(row_s)

    print("\n  [1.1C] TOP-15 Most Compact AUTHENTIC HISTORICAL EUROPEAN Corpora in data/period/ (ranked by TypM_lem):")
    print(hdr)
    print("    " + "-" * 108)
    for idx, (_, fname, lang, kind, st, fpath) in enumerate(euro_rows[:15]):
        if fname in pb_cache:
            print(pb_cache[fname])
            continue
        tn = min(23200, int(st["n_tok"]))
        paras = _load_period_paras_only(fpath, kind == "LAT", max_tokens=23200)
        corp, meta = _align_paras(paras, tn)
        lfn = lambda w, lg=lang: generic_lemma_key(w, lg)
        print(_eval_aligned_pb_row(fname[:44], corp, meta, lfn, suf2_key, 50 + idx))

    # Print section balance for CAST_ASTRO_3SEC
    sec_tok: collections.Counter[str] = collections.Counter()
    sec_par: collections.Counter[str] = collections.Counter()
    for f, ps in cast3_corp.items():
        s = cast3_meta[f]["section"]
        sec_tok[s] += sum(len(ln) for p in ps for ln in p)
        sec_par[s] += len(ps)
    n_bal = sec_tok["BALNEO"]
    n_hrb = sec_tok["HERBAL_B"] + sec_tok["PHARMA_COSMO"] + sec_tok["OTHER"]
    n_str = sec_tok["STARS"]
    print(
        f"\n  Selected Part 2.2 compact 3-section European corpus CAST_ASTRO_3SEC: "
        f"BALNEO(Saber)={n_bal} tok ({sec_par['BALNEO']}p) | "
        f"HERBAL+PHARMA(Albateni)={n_hrb} tok ({sec_par['HERBAL_B']+sec_par['PHARMA_COSMO']+sec_par['OTHER']}p) | "
        f"STARS(Cruzes)={n_str} tok ({sec_par['STARS']}p) | TOTAL={n_bal+n_hrb+n_str}",
        flush=True,
    )


# ======================================================================================
# PART 1.2: FAST PART 1B(P) & PART 1B(E) IN CURRIER B (ZL, IT, REGLUE_ZL, f66r, f85r1)
# ======================================================================================

def eval_part1b_axis_fast(
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    pm: dict[str, tuple[str, str, str]],
    vm: dict[str, dict[str, str]],
    wset: set[str],
    axis: str = "P",
    n_perm: int = 40,
    seed: int = SEED + 311,
) -> dict[str, float]:
    """
    Fast exact W12/W25 DIFF_PARA_SAME_FOL cross-paragraph null for P(axis_1 == axis_2 | LAG>=3, same M),
    with axis in ('P', 'E'). Pre-caches candidate pools per (fol, pid, mc) for O(N_pairs) speed.
    """
    assert axis in ("P", "E")
    rng = random.Random(seed)
    lag3_pairs: list[tuple[tuple[str, int, str], str, bool]] = []  # ((fol, pid, mc), val1, eq)
    key_sec: dict[tuple[str, int, str], str] = {}
    pool_fol: dict[tuple[str, str], list[tuple[int, str]]] = collections.defaultdict(list)
    pool_sec: dict[tuple[str, str], list[tuple[str, str]]] = collections.defaultdict(list)
    pool_corp: dict[str, list[str]] = collections.defaultdict(list)

    for fol in sorted(corp):
        sec = meta.get(fol, {}).get("section", "OTHER")
        for pid, p in enumerate(corp[fol]):
            if len(p) <= 1:
                continue
            by_mc: dict[str, list[tuple[int, str]]] = collections.defaultdict(list)
            for li, ln in enumerate(p[1:]):
                for w in ln:
                    if w not in wset:
                        continue
                    pr, _, en = pm[w]
                    mc = vm["V4_CORE_ONLY"][w]
                    if not mc:
                        continue
                    val = pr if axis == "P" else en
                    by_mc[mc].append((li, val))
                    pool_fol[(fol, mc)].append((pid, val))
                    pool_sec[(sec, mc)].append((fol, val))
                    pool_corp[mc].append(val)
            for mc, lst in by_mc.items():
                k = len(lst)
                key = (fol, pid, mc)
                for i in range(k):
                    li1, v1 = lst[i]
                    for j in range(i + 1, k):
                        li2, v2 = lst[j]
                        if li2 - li1 >= 3:
                            lag3_pairs.append((key, v1, v1 == v2))
                            key_sec[key] = sec

    n_all = len(lag3_pairs)
    if n_all == 0:
        return {"n": 0.0, "obs": float("nan"), "null": float("nan"), "d": float("nan"), "z": 0.0, "plo": 0.0}

    obs_all = 100.0 * sum(1 for _, _, eq in lag3_pairs if eq) / n_all

    # Build cached candidate tuple once per unique (fol, pid, mc)
    cand_cache: dict[tuple[str, int, str], tuple[str, ...]] = {}
    for key, sec in key_sec.items():
        fol, pid, mc = key
        cb = [v for pid2, v in pool_fol[(fol, mc)] if pid2 != pid]
        if not cb:
            cb = [v for f2, v in pool_sec[(sec, mc)] if f2 != fol]
        if not cb:
            cb = pool_corp[mc]
        cand_cache[key] = tuple(cb)

    pair_cands = [cand_cache[k] for k, _, _ in lag3_pairs]
    pair_v1 = [v1 for _, v1, _ in lag3_pairs]

    sf_all: list[float] = []
    for _ in range(n_perm):
        eq_a = 0
        for v1, cb in zip(pair_v1, pair_cands):
            if cb and cb[rng.randrange(len(cb))] == v1:
                eq_a += 1
        sf_all.append(100.0 * eq_a / n_all)

    mu = statistics.fmean(sf_all)
    sd = statistics.stdev(sf_all) if len(sf_all) > 1 else 1e-9
    d = obs_all - mu
    z = d / max(1e-9, sd)
    plo = sum(1 for x in sf_all if x <= obs_all)
    return {"n": float(n_all), "obs": obs_all, "null": mu, "d": d, "z": z, "plo": float(plo)}


def run_part1_2_part1b_prefix_audit(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    reglue_zl: dict[str, list[list[list[str]]]],
    n_perm: int = 40,
) -> None:
    print("\n=== PART 1.2: CURRIER B Part 1B(P) [P(P1==P2 | LAG>=3, same M) vs DIFF_PARA_SAME_FOL] & ANCHORS ===", flush=True)
    for t_idx, (label, corp, meta) in enumerate((("B_ZL", b_zl, meta_zl), ("B_IT", b_it, meta_it), ("REGLUE_ZL", reglue_zl, meta_zl))):
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        mc_raw = collections.Counter(pm[w][1] for ps in corp.values() for p in ps for ln in p for w in ln)
        top30_m = {m for m, _ in mc_raw.most_common(30)}
        top30_ne = {m for m in top30_m if m}
        atoms_set = {a for m in mc_raw if m for a in w24.split_m_atoms(m)}
        chars_set = {ch for m in mc_raw for ch in m}
        v4_keep = ks["V4_CORE_ONLY"]

        def is_comp_m(m: str) -> bool:
            if len(m) < 3:
                return False
            f2, _, _, fb, _ = w24._decompose_m_flags(m, top30_ne, atoms_set, chars_set)
            return f2 or fb

        bands: tuple[tuple[str, set[str]], ...] = (
            ("B1_TOP30", {w for w in pm if pm[w][1] in top30_m}),
            ("B2..B3(10-99)", {w for w in pm if pm[w][1] not in top30_m and 10 <= mc_raw[pm[w][1]] <= 99}),
            ("B4..B5(2-9)", {w for w in pm if pm[w][1] not in top30_m and 2 <= mc_raw[pm[w][1]] <= 9}),
            ("V4_KEEP_ALL", {w for w in pm if vm["V4_CORE_ONLY"][w] in v4_keep}),
            ("V4K_LEN>=4", {w for w in pm if vm["V4_CORE_ONLY"][w] in v4_keep and len(pm[w][1]) >= 4}),
            ("V4K_L4_COMP", {w for w in pm if vm["V4_CORE_ONLY"][w] in v4_keep and len(pm[w][1]) >= 4 and is_comp_m(pm[w][1])}),
            ("V4K_L4_NONC", {w for w in pm if vm["V4_CORE_ONLY"][w] in v4_keep and len(pm[w][1]) >= 4 and not is_comp_m(pm[w][1])}),
        )
        print(f"\n    --- {label} (body_only, {n_perm}x DIFF_PARA_SAME_FOL) ---")
        print(
            f"      {'Band':<14} {'N_p':>5} | "
            f"{'P1B(P)_obs':>10} {'null':>6} {'d(pp)':>7} {'z':>6} {'p_lo':>6} | "
            f"{'P1B(E)_obs':>10} {'null':>6} {'d(pp)':>7} {'z':>6} {'p_lo':>6}"
        )
        print("      " + "-" * 102)
        for bi, (bnm, wset) in enumerate(bands):
            rp = eval_part1b_axis_fast(corp, meta, pm, vm, wset, axis="P", n_perm=n_perm, seed=SEED + 400 + t_idx * 20 + bi)
            re_ = eval_part1b_axis_fast(corp, meta, pm, vm, wset, axis="E", n_perm=n_perm, seed=SEED + 500 + t_idx * 20 + bi)
            if rp["n"] > 0:
                sp = f"{rp['obs']:9.1f}% {rp['null']:5.1f}% {rp['d']:+6.1f} {rp['z']:+6.2f} {int(rp['plo']):2d}/{n_perm:2d}"
                se = f"{re_['obs']:9.1f}% {re_['null']:5.1f}% {re_['d']:+6.1f} {re_['z']:+6.2f} {int(re_['plo']):2d}/{n_perm:2d}"
            else:
                sp = se = "     --      --     --     --    --  "
            print(f"      {bnm:<14} {int(rp['n']):5d} | {sp} | {se}")

    # Clean anchors f66r & f85r1: non-B1 LAG>=3 P(P1==P2) vs P(E1==E2)
    pm_zl, _, _ = w9.build_pme_and_keep_sets(b_zl)
    mc_zl = collections.Counter(pm_zl[w][1] for ps in b_zl.values() for p in ps for ln in p for w in ln)
    top30_m = {m for m, _ in mc_zl.most_common(30)}
    print("\n    --- Clean Anchors f66r & f85r1: Non-B1 LAG>=3 Prefix vs Ending Match ---")
    for pg in ("f66r", "f85r1"):
        cl_lines = harness.load_clean(pg, min_words=3)
        by_mc: dict[str, list[tuple[int, int, str, str, str]]] = collections.defaultdict(list)
        for li, cl in enumerate(cl_lines):
            ws = [w for raw_w in cl.words for w in raw_w.split(",") if w]
            for w in ws:
                pr, m, en = cached_pme(w)
                mc = re.sub(r"e+", "e", m)
                if not mc or m in top30_m:
                    continue
                by_mc[mc].append((li, cl.locus, w, pr, en))
        tot = eq_p = eq_e = bare_both = 0
        exs: list[str] = []
        for mc, lst in sorted(by_mc.items()):
            for i in range(len(lst)):
                li1, loc1, w1, p1, e1 = lst[i]
                for j in range(i + 1, len(lst)):
                    li2, loc2, w2, p2, e2 = lst[j]
                    if li2 - li1 < 3:
                        continue
                    tot += 1
                    eq_p += int(p1 == p2)
                    eq_e += int(e1 == e2)
                    bare_both += int(p1 == "" and p2 == "")
                    if len(exs) < 6:
                        exs.append(f"{loc1}:{w1}({p1 or 'bare'}|{e1}) <-> {loc2}:{w2}({p2 or 'bare'}|{e2})")
        print(
            f"      {pg:<5}: non-B1 LAG>=3 N={tot} | P(P1==P2)={100*eq_p/max(1,tot):.1f}% "
            f"(both_bare={100*bare_both/max(1,tot):.1f}%) | P(E1==E2)={100*eq_e/max(1,tot):.1f}%"
        )
        print("        examples:", " ; ".join(exs))


# ======================================================================================
# PART 2: 3 STRICTLY 100% LOSSLESS (200/200 RT, ZERO SAT) WHEELS
# ======================================================================================

def _is_safe_m_all_p(m: str) -> bool:
    """
    Strict CANON_A-safe stem validator ensuring ALL 8 prefixes in w9.P_POOL_A
    ('', 'qo', 'o', 'y', 'd', 'l', 'r', 's') round-trip cleanly with 0 sh-split
    and 0 CLITIC collisions across ENDS_23 core endings.
    """
    if not w25._is_safe_m_ext(m):
        return False
    for pr in w9.P_POOL_A:
        for en in ("", "edy", "aiin", "y", "ol"):
            tok = pr + m + en
            if tok in CLITIC_SET or cached_pme(tok) != (pr, m, en):
                return False
    return True


def build_safe_m_banks_w27(
    b_by_fol: dict[str, list[list[list[str]]]],
    n_b1: int,
    need_tail_by_c: dict[int, int],
) -> tuple[list[str], dict[int, list[str]]]:
    mc = collections.Counter(
        cached_pme(w)[1] for ps in b_by_fol.values() for p in ps for ln in p for w in ln
    )
    safe_all = [m for m, _ in mc.most_common() if _is_safe_m_all_p(m)]
    assert len(safe_all) >= n_b1 + 120

    by_bgo: dict[str, list[str]] = {"B": [], "G": [], "O": []}
    for m in safe_all:
        by_bgo[w14.bg_class_broad(m + "edy")].append(m)

    b1_ms: list[str] = []
    used: set[str] = set()
    pattern = ("G", "B", "G", "B", "O", "G", "B", "G", "O")
    quotas = {"G": int(round(0.46 * n_b1)), "B": int(round(0.32 * n_b1)), "O": n_b1}
    quotas["O"] = n_b1 - quotas["G"] - quotas["B"]
    taken = {"G": 0, "B": 0, "O": 0}
    ptrs = {"G": 0, "B": 0, "O": 0}
    pi = 0
    while len(b1_ms) < n_b1:
        cls = pattern[pi % len(pattern)]
        pi += 1
        if taken[cls] >= quotas[cls]:
            rem = [k for k in ("G", "B", "O") if taken[k] < quotas[k]]
            if not rem:
                break
            cls = rem[0]
        while ptrs[cls] < len(by_bgo[cls]) and by_bgo[cls][ptrs[cls]] in used:
            ptrs[cls] += 1
        if ptrs[cls] >= len(by_bgo[cls]):
            quotas[cls] = taken[cls]
            continue
        m = by_bgo[cls][ptrs[cls]]
        ptrs[cls] += 1
        b1_ms.append(m)
        used.add(m)
        taken[cls] += 1
    assert len(b1_ms) == n_b1

    pool_by_c: dict[int, list[str]] = {0: [], 1: [], 2: [], 3: []}
    for m in safe_all:
        if m in used:
            continue
        c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
        if len(pool_by_c[c]) < need_tail_by_c[c]:
            used.add(m)
            pool_by_c[c].append(m)

    left_blocks = [m for m in b1_ms if len(m) <= 3] + [
        "ek", "et", "ech", "esh", "ep", "ef", "ak", "at", "ach", "ash",
        "eek", "eet", "eech", "eesh", "eok", "eot", "eoch", "eosh",
    ]
    left_blocks = list(dict.fromkeys(left_blocks))
    right_blocks_by_c: dict[int, list[str]] = {
        0: ["k", "t", "ek", "et", "eek", "eet", "ok", "ot", "ak", "at", "ckh", "cth"],
        1: ["ch", "sh", "ech", "esh", "eech", "eesh", "och", "osh", "ach", "ash"],
        2: ["el", "er", "en", "eel", "eer", "een", "ol", "or", "on", "al", "ar", "an", "eil", "eir"],
        3: ["p", "f", "ep", "ef", "eep", "eef", "op", "of", "ap", "af", "cph", "cfh"],
    }
    for c in range(4):
        rbs = right_blocks_by_c[c]
        for a in left_blocks:
            if len(pool_by_c[c]) >= need_tail_by_c[c]:
                break
            for b in rbs:
                if len(pool_by_c[c]) >= need_tail_by_c[c]:
                    break
                cand = a + b
                if cand in used:
                    continue
                if w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(cand), -1) != c:
                    continue
                if _is_safe_m_all_p(cand):
                    used.add(cand)
                    pool_by_c[c].append(cand)
        if len(pool_by_c[c]) < need_tail_by_c[c]:
            mids = ("e", "o", "a", "k", "t", "ch", "sh", "l", "r", "eo", "ee")
            for a in left_blocks:
                if len(pool_by_c[c]) >= need_tail_by_c[c]:
                    break
                for md in mids:
                    if len(pool_by_c[c]) >= need_tail_by_c[c]:
                        break
                    for b in rbs:
                        if len(pool_by_c[c]) >= need_tail_by_c[c]:
                            break
                        cand = a + md + b
                        if cand in used:
                            continue
                        if w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(cand), -1) != c:
                            continue
                        if _is_safe_m_all_p(cand):
                            used.add(cand)
                            pool_by_c[c].append(cand)
        assert len(pool_by_c[c]) >= need_tail_by_c[c], f"Bank C{c} short: {len(pool_by_c[c])} < {need_tail_by_c[c]}"
    return b1_ms, pool_by_c


class UnifiedW27Wheel:
    """
    100% LOSSLESS (200/200 EXACT RT, ZERO SAT, ZERO LOSSY_ABBREV_BOUND, stateless w-free & E_{t-1}-free read())
    supporting all 3 Part 2 designs:
      - mode="1lemma_b1seam" (Enc1 ITAMED_3SEC & Enc2 CAST_ASTRO_3SEC):
          * B1 (29 cores, Zipf-anchored <= b1_max_forms forms/core, PARADIGM_B1_HYBRID_SLOTS) +
            statelessly reversible 2-3-head B1 routing for top `n_multi_head` B1 words driven by E_{t-1}
          * B2..B5 + Hapax: STRICT 1 LEMMA = 1 M (every non-B1 lemma gets its own unique real/compositional M)
            with W25 seam 2-allograph E in C0..C3 (PARADIGM_12_ALLO2_SLOTS) + smooth bifolio drift!
          * Softened P-seam targeting P=='' head|E ~ +230-260 mb, EP ~ 220-260, bare_P ~ 52-56%.
      - mode="prefix_disambig" (Enc3 ITAMED_3SEC):
          * B1 as above (23-29 cores + multi-head B1 routing).
          * B2..B5: pairs mid/rare Italian lemmas 2-per-M under shared compositional M_a+M_b
            (keeping ~1,050 true hapax 1-word=1-M so TypM ~ 1,700-1,900) and disambiguates the
            2 lemmas STRICTLY via disjoint PREFIX groups P_GROUP_0 = ('','l','r') (lemma 0) vs
            P_GROUP_1 = ('o','qo','y','d','s') (lemma 1), while leaving E 100% FREE for W25
            seam 2-allograph E and bifolio drift!
    """

    def __init__(
        self,
        name: str,
        b_by_fol: dict[str, list[list[list[str]]]],
        base_lab: w15.W15PosSplitZeroHomLab,
        source_corp: dict[str, list[list[list[str]]]],
        w_para_map: dict[tuple[str, int], float],
        lemma_fn,
        mode: str = "1lemma_b1seam",
        n_b1: int = 29,
        b1_max_forms: int = 11,
        target_b1_tok_frac: float = 0.70,
        n_multi_head: int = 12,
        beta_head_seam: float = 1.25,
        target_hap_m: int = 1050,
        alpha_p_seam: float = 1.42,
        alpha_bare_seam: float = 0.68,
        seam_temp: float = 0.90,
        mid_p_temp: float = 0.74,
        bare_boost: float = 0.14,
        lam_bif_allo: float = 0.44,
        lam_seam_allo: float = 0.28,
        b1_slot0_bias: float = 0.22,
        p_clitic_one: float = 0.11,
        seed: int = SEED,
    ) -> None:
        assert mode in ("1lemma_b1seam", "prefix_disambig")
        self.name = name
        self.mode = mode
        self.base = base_lab
        self.source_corp = source_corp
        self.w_para_map = w_para_map
        self.lemma_fn = lemma_fn
        self.alpha_p_seam = alpha_p_seam
        self.alpha_bare_seam = alpha_bare_seam
        self.seam_temp = seam_temp
        self.mid_p_temp = mid_p_temp
        self.bare_boost = bare_boost
        self.lam_bif_allo = lam_bif_allo
        self.lam_seam_allo = lam_seam_allo
        self.b1_slot0_bias = b1_slot0_bias
        self.beta_head_seam = beta_head_seam
        self.p_clitic_one = p_clitic_one
        self.max_mid_slots = 11
        self.max_b1_slots = 19
        self.default_m_cls = {
            "B": base_lab.bench_cores[0],
            "G": base_lab.gallows_cores[0],
            "O": base_lab.other_cores[0],
        }

        all_words = [w for ps in source_corp.values() for p in ps for ln in p for w in ln]
        wc = collections.Counter(all_words)
        n_tot = len(all_words)

        by_lem: dict[str, list[tuple[str, int]]] = collections.defaultdict(list)
        for w, cnt in wc.items():
            by_lem[lemma_fn(w)].append((w, cnt))

        lem_blocks: list[tuple[int, str, list[str]]] = []
        for lem in sorted(by_lem.keys()):
            ws_s = [w for w, _ in sorted(by_lem[lem], key=lambda kv: (-kv[1], kv[0]))]
            for bi in range(0, len(ws_s), self.max_mid_slots):
                grp = ws_s[bi : bi + self.max_mid_slots]
                lem_blocks.append((sum(wc[w] for w in grp), lem, grp))
        lem_blocks.sort(key=lambda x: (-x[0], x[1]))

        # --- Layer 1: Zipf-anchored B1 packing ---
        b1_bins: list[list[str]] = [[] for _ in range(n_b1)]
        b1_toks = [0] * n_b1
        b1_used_idx: set[int] = set()
        for bi in range(min(n_b1, len(lem_blocks))):
            ftot, _, grp = lem_blocks[bi]
            b1_bins[bi].extend(grp)
            b1_toks[bi] += ftot
            b1_used_idx.add(bi)

        eff_b1_cap = min(self.max_b1_slots - 3, b1_max_forms)
        for idx in range(n_b1, len(lem_blocks)):
            if sum(b1_toks) >= int(target_b1_tok_frac * n_tot):
                break
            ftot, _, grp = lem_blocks[idx]
            if ftot < 6:
                break
            best_bi = -1
            best_score = -1e18
            for bi in range(n_b1):
                if len(b1_bins[bi]) + len(grp) > eff_b1_cap:
                    continue
                top1_w = wc[b1_bins[bi][0]]
                new_tot = b1_toks[bi] + ftot
                top1_share = top1_w / max(1, new_tot)
                sc = -abs(top1_share - 0.48) - 0.00014 * b1_toks[bi]
                if top1_share < 0.28:
                    sc -= 2.5
                if sc > best_score:
                    best_score = sc
                    best_bi = bi
            if best_bi < 0:
                continue
            b1_bins[best_bi].extend(grp)
            b1_toks[best_bi] += ftot
            b1_used_idx.add(idx)

        for bi in range(n_b1):
            b1_bins[bi].sort(key=lambda w: (-wc[w], w))

        rem_blocks = [blk for idx, blk in enumerate(lem_blocks) if idx not in b1_used_idx]

        # Build tail assignment items: each item is (lead_lem, is_prefix_paired, list_of_group_wordlists)
        # where for 1lemma_b1seam: is_prefix_paired=False, groups=[grp]
        # and for prefix_disambig: paired items have is_prefix_paired=True, groups=[grp0, grp1]
        tail_items_by_c: dict[int, list[tuple[bool, list[list[str]]]]] = {0: [], 1: [], 2: [], 3: []}
        n_paired_m = 0
        n_single_m = 0

        if mode == "1lemma_b1seam":
            for idx, (_, lem, grp) in enumerate(rem_blocks):
                bgo = w15.lat_class_matched(lem)
                c = 1 if bgo == "B" else (2 if (bgo == "O" and idx % 3 != 0) else (0 if (bgo == "G" and idx % 4 != 0) else 3))
                tail_items_by_c[c].append((False, [list(grp)]))
                n_single_m += 1
        else:
            # prefix_disambig: keep `target_hap_m` single-occurrence words as 1-word=1-M hapaxes;
            # pair ALL remaining non-B1 lemmas 2-per-M distinguished ONLY by P_GROUP_0 vs P_GROUP_1!
            hap_singles = [blk for blk in rem_blocks if blk[0] == 1 and len(blk[2]) == 1]
            non_hap = [blk for blk in rem_blocks if not (blk[0] == 1 and len(blk[2]) == 1)]
            hap_singles.sort(key=lambda x: (-len(x[2][0]), x[2][0]))
            n_keep_hap = min(target_hap_m, len(hap_singles))
            true_haps = hap_singles[:n_keep_hap]
            spill_haps = hap_singles[n_keep_hap:]

            pair_pool = list(non_hap) + list(spill_haps)
            pair_pool.sort(key=lambda x: (-x[0], x[1]))
            rng_p = random.Random(seed + 888)
            half = len(pair_pool) // 2
            hi_half = pair_pool[:half]
            lo_half = pair_pool[half:]
            rng_p.shuffle(lo_half)

            paired_entries: list[tuple[str, bool, list[list[str]]]] = []
            for blk0, blk1 in zip(hi_half, lo_half):
                paired_entries.append((blk0[1], True, [list(blk0[2]), list(blk1[2])]))
                n_paired_m += 1
            if len(lo_half) > len(hi_half):
                blk_rem = lo_half[-1]
                paired_entries.append((blk_rem[1], False, [list(blk_rem[2])]))
                n_single_m += 1
            for blk in true_haps:
                paired_entries.append((blk[1], False, [list(blk[2])]))
                n_single_m += 1

            for idx, (lem, is_p, grps) in enumerate(paired_entries):
                bgo = w15.lat_class_matched(lem)
                c = 1 if bgo == "B" else (2 if (bgo == "O" and idx % 3 != 0) else (0 if (bgo == "G" and idx % 4 != 0) else 3))
                tail_items_by_c[c].append((is_p, grps))

        need_tail = {c: len(tail_items_by_c[c]) for c in range(4)}
        b1_ms, tail_m_by_c = build_safe_m_banks_w27(b_by_fol, n_b1, need_tail)

        self.b1_m_set: set[str] = set(b1_ms)
        self.prefix_paired_m: set[str] = set()
        # w -> (m, c, p_group (-1 if free), slot_id, bgo)
        self.w2addr: dict[str, tuple[str, int, int, int, str]] = {}
        self.w2multi_heads: dict[str, list[tuple[str, int, int, int, str, str]]] = {}
        # (m, p_group_or_-1, slot_id) -> w
        self.addr2w: dict[tuple[str, int, int], str] = {}

        b1_used_slots: dict[str, int] = {}
        for m, grp in zip(b1_ms, b1_bins):
            c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
            bgo = w14.bg_class_broad(m + "edy")
            for si, w in enumerate(grp):
                self.w2addr[w] = (m, c, -1, si, bgo)
                self.addr2w[(m, -1, si)] = w
            b1_used_slots[m] = len(grp)

        # W26 statelessly reversible 2-3-head B1 routing for top `n_multi_head` B1 words
        if n_multi_head > 0:
            b1_by_head: dict[str, list[str]] = collections.defaultdict(list)
            for m in b1_ms:
                hd = w9.core_head_canon(re.sub(r"e+", "e", m))
                b1_by_head[hd].append(m)
            b1_words_ranked = sorted(
                (w for grp in b1_bins for w in grp),
                key=lambda w: (-wc[w], w),
            )[:n_multi_head]
            pref_heads = [hd for hd in ("ch", "sh", "k", "t", "p", "l", "d") if hd in b1_by_head]
            for w in b1_words_ranked:
                m0, c0, pg0, si0, bgo0 = self.w2addr[w]
                hd0 = w9.core_head_canon(re.sub(r"e+", "e", m0))
                opts: list[tuple[str, int, int, int, str, str]] = [(m0, c0, pg0, si0, bgo0, hd0)]
                seen_hd = {hd0}
                for hd in pref_heads:
                    if len(opts) >= 3:
                        break
                    if hd in seen_hd:
                        continue
                    cand_m = None
                    for m_alt in b1_by_head[hd]:
                        if b1_used_slots[m_alt] < self.max_b1_slots:
                            cand_m = m_alt
                            break
                    if cand_m is None:
                        continue
                    si_alt = b1_used_slots[cand_m]
                    b1_used_slots[cand_m] += 1
                    c_alt = w19.TAIL_TO_C_BANK[w18.m_tail_canon(cand_m)]
                    bgo_alt = w14.bg_class_broad(cand_m + "edy")
                    assert (cand_m, -1, si_alt) not in self.addr2w
                    self.addr2w[(cand_m, -1, si_alt)] = w
                    opts.append((cand_m, c_alt, -1, si_alt, bgo_alt, hd))
                    seen_hd.add(hd)
                if len(opts) >= 2:
                    self.w2multi_heads[w] = opts

        # Bind tail M cores
        for c in range(4):
            for (is_p, grps), m_t in zip(tail_items_by_c[c], tail_m_by_c[c]):
                bgo = w14.bg_class_broad(m_t + "edy")
                if is_p:
                    self.prefix_paired_m.add(m_t)
                    for pg_id, grp in enumerate(grps):
                        for si, w in enumerate(grp):
                            self.w2addr[w] = (m_t, c, pg_id, si, bgo)
                            assert (m_t, pg_id, si) not in self.addr2w
                            self.addr2w[(m_t, pg_id, si)] = w
                else:
                    for si, w in enumerate(grps[0]):
                        self.w2addr[w] = (m_t, c, -1, si, bgo)
                        assert (m_t, -1, si) not in self.addr2w
                        self.addr2w[(m_t, -1, si)] = w

        assert len(self.w2addr) == len(wc), f"{name}: missing words ({len(self.w2addr)} != {len(wc)})"
        self.all_words = all_words
        self.n_b1_m = len(b1_ms)
        self.n_b1_words = sum(len(b) for b in b1_bins)
        self.n_paired_m = n_paired_m
        self.n_single_m = n_single_m
        self.n_tot_m = self.n_b1_m + self.n_paired_m + self.n_single_m

    def _emit_ending(self, m: str, c: int, slot_id: int, w_para: float, prev_e: str | None, rng: random.Random) -> str:
        is_b1 = m in self.b1_m_set
        grp = PARADIGM_B1_HYBRID_SLOTS[c][slot_id] if is_b1 else PARADIGM_12_ALLO2_SLOTS[c][slot_id]
        if len(grp) == 1:
            return grp[0]
        if prev_e is None:
            seam_pol = 0.0
        elif prev_e in SEAM_POLE_POS:
            seam_pol = +1.0
        else:
            seam_pol = -1.0
        base_p0 = 0.50 + (self.b1_slot0_bias if (is_b1 and slot_id == 0) else 0.0)
        p0 = base_p0 + self.lam_bif_allo * (w_para - 0.50) + self.lam_seam_allo * seam_pol
        p0 = max(0.05, min(0.95, p0))
        return grp[0] if rng.random() < p0 else grp[1]

    def _choose_clean_p_calibrated(
        self,
        m: str,
        en: str,
        l1_prev: str,
        rng: random.Random,
        allow_qo: bool,
        bgo: str,
        p_group: int,
    ) -> str:
        is_b1 = m in self.b1_m_set
        m_ref = m if m in self.base.p_logp_by_m else self.default_m_cls[bgo]
        pl = self.base.p_logp_by_me.get((m_ref, en), self.base.p_logp_by_m[m_ref])
        hd = self.base.m_head.get(m_ref, w9.core_head_canon(re.sub(r"e+", "e", m)))
        temp = self.seam_temp if is_b1 else self.mid_p_temp
        if p_group == 0:
            pool = P_GROUP_0
        elif p_group == 1:
            pool = P_GROUP_1
        else:
            pool = w9.P_POOL_A

        scored: list[tuple[float, str]] = []
        for pr in pool:
            if not allow_qo and pr == "qo":
                continue
            if pr == "":
                fg = hd
                a_s = self.alpha_bare_seam
                b_adj = self.bare_boost
            else:
                fg = pr
                a_s = self.alpha_p_seam
                b_adj = 0.0
            sc = pl[pr] + b_adj + a_s * self.base.pmi_l1.get((l1_prev, fg), 0.0)
            scored.append((sc, pr))
        assert scored, f"Empty prefix pool for m={m} pg={p_group}"
        max_sc = max(sc for sc, _ in scored)
        wts = [math.exp(max(-20.0, (sc - max_sc) / temp)) for sc, _ in scored]
        r = rng.random() * sum(wts)
        acc = 0.0
        pr_pick = scored[-1][1]
        for (_, pr), wt in zip(scored, wts):
            acc += wt
            if r <= acc:
                pr_pick = pr
                break
        tok = pr_pick + m + en
        if tok in CLITIC_SET or not is_canon_a_clean(tok) or cached_pme(tok) != (pr_pick, m, en):
            for _, pr_fb in sorted(scored, reverse=True):
                t_fb = pr_fb + m + en
                if t_fb not in CLITIC_SET and is_canon_a_clean(t_fb) and cached_pme(t_fb) == (pr_fb, m, en):
                    return pr_fb
            raise AssertionError(f"No safe prefix in pool={pool} for m={m} en={en}")
        return pr_pick

    def _pick_addr_for_word(self, w: str, l1_prev: str, rng: random.Random) -> tuple[str, int, int, int, str]:
        if w not in self.w2multi_heads:
            return self.w2addr[w]
        opts = self.w2multi_heads[w]
        scores = []
        for idx, (m, c, pg, si, bgo, hd) in enumerate(opts):
            pmi_h = self.base.pmi_l1.get((l1_prev, hd), 0.0)
            prior = 0.45 if idx == 0 else 0.0
            scores.append(prior + self.beta_head_seam * pmi_h)
        mx = max(scores)
        wts = [math.exp(max(-15.0, s - mx)) for s in scores]
        r = rng.random() * sum(wts)
        acc = 0.0
        for (m, c, pg, si, bgo, _), wt in zip(opts, wts):
            acc += wt
            if r <= acc:
                return m, c, pg, si, bgo
        m, c, pg, si, bgo, _ = opts[-1]
        return m, c, pg, si, bgo

    def enc_para(
        self,
        raw_lines: list[list[str]],
        c_bits: list[int],
        w_para: float,
        seed: int,
    ) -> tuple[list[list[str]], int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln in raw_lines:
            row: list[str] = []
            l1_prev = "START"
            prev_e: str | None = None
            for w in ln:
                m, c, pg, si, bgo = self._pick_addr_for_word(w, l1_prev, rng)
                en = self._emit_ending(m, c, si, w_para, prev_e, rng)
                pr = self._choose_clean_p_calibrated(m, en, l1_prev, rng, allow_qo=(bgo == "G"), bgo=bgo, p_group=pg)
                tok = pr + m + en
                assert tok not in CLITIC_SET and cached_pme(tok) == (pr, m, en)
                row.append(tok)
                prev_e = en
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    cb = c_bits[ci % nc]
                    ci += 1
                    if cb == 1:
                        clit = CLITIC_BY_FE[fe]
                        row.append(clit)
                        prev_e = cached_pme(clit)[2]
                        l1_prev = f"{w9.fine_end(clit)}|{w12.bench_class(clit)}"
                    else:
                        l1_prev = f"{fe}|{w12.bench_class(tok)}"
                else:
                    l1_prev = f"{fe}|{w12.bench_class(tok)}"
            out.append(row)
        return out, ci

    def dec_para(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[int]]:
        """100% stateless, w-free, E_{t-1}-free exact decoder."""
        out: list[list[str]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                pr, m, en = cached_pme(tok)
                c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
                rev_tbl = REV_B1_HYBRID_E_MAP if (m in self.b1_m_set) else REV_ALLO2_E_MAP
                si = rev_tbl[c][en]
                pg = P_TO_GROUP[pr] if (m in self.prefix_paired_m) else -1
                row.append(self.addr2w[(m, pg, si)])
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    if i + 1 < L and ln[i + 1] in CLITIC_SET:
                        assert ln[i + 1] == CLITIC_BY_FE[fe]
                        cbits.append(1)
                        i += 2
                    else:
                        cbits.append(0)
                        i += 1
                else:
                    i += 1
            out.append(row)
        return out, cbits


class W27UnifiedLab:
    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
        lat_prose_corp: dict[str, list[list[list[str]]]],
        it3_corp: dict[str, list[list[list[str]]]],
        it3_meta: dict[str, dict[str, str]],
        cast3_corp: dict[str, list[list[list[str]]]],
        cast3_meta: dict[str, dict[str, str]],
    ) -> None:
        self.base = w15.W15PosSplitZeroHomLab(b_by_fol, meta_b, lat_by_tr, lat_prose_corp)
        self.b_by_fol = b_by_fol
        self.meta_b = meta_b
        self.it3_corp = it3_corp
        self.it3_meta = it3_meta
        self.cast3_corp = cast3_corp
        self.cast3_meta = cast3_meta
        self.w_para_it3 = w22.build_bifolio_smooth_para_weights(it3_corp, it3_meta, seed=SEED + 6666)
        self.w_para_cast3 = w22.build_bifolio_smooth_para_weights(cast3_corp, cast3_meta, seed=SEED + 7777)

        self.enc1 = UnifiedW27Wheel(
            "UNIFIED_1LEMMA_B1SEAM_ITAMED3SEC_LOSSLESS_RT",
            b_by_fol, self.base, it3_corp, self.w_para_it3, w25.italian_lemma_key,
            mode="1lemma_b1seam", n_b1=29, b1_max_forms=11, target_b1_tok_frac=0.70,
            n_multi_head=12, beta_head_seam=1.25, alpha_p_seam=1.42, alpha_bare_seam=0.68,
            seam_temp=0.90, mid_p_temp=0.74, bare_boost=0.05, lam_bif_allo=0.44, lam_seam_allo=0.28,
            b1_slot0_bias=0.22, p_clitic_one=0.11, seed=SEED + 11,
        )
        self.enc2 = UnifiedW27Wheel(
            "UNIFIED_1LEMMA_B1SEAM_COMPACT_LANG_LOSSLESS_RT",
            b_by_fol, self.base, cast3_corp, self.w_para_cast3, castilian_lemma_key,
            mode="1lemma_b1seam", n_b1=29, b1_max_forms=11, target_b1_tok_frac=0.70,
            n_multi_head=12, beta_head_seam=1.25, alpha_p_seam=1.42, alpha_bare_seam=0.68,
            seam_temp=0.90, mid_p_temp=0.74, bare_boost=0.05, lam_bif_allo=0.44, lam_seam_allo=0.28,
            b1_slot0_bias=0.22, p_clitic_one=0.11, seed=SEED + 22,
        )
        self.enc3 = UnifiedW27Wheel(
            "PREFIX_DISAMBIG_M1700_ITAMED3SEC_LOSSLESS_RT",
            b_by_fol, self.base, it3_corp, self.w_para_it3, w25.italian_lemma_key,
            mode="prefix_disambig", n_b1=29, b1_max_forms=11, target_b1_tok_frac=0.70,
            n_multi_head=12, beta_head_seam=1.25, target_hap_m=700, alpha_p_seam=1.42,
            alpha_bare_seam=0.68, seam_temp=0.90, mid_p_temp=0.74, bare_boost=0.05,
            lam_bif_allo=0.44, lam_seam_allo=0.28, b1_slot0_bias=0.22, p_clitic_one=0.11, seed=SEED + 33,
        )

    def _make_cbits(self, seed: int, n: int, p_one: float) -> list[int]:
        rng = random.Random(seed)
        return [1 if rng.random() < p_one else 0 for _ in range(n)]

    def _shrink_para(self, para_lines: list[list[str]], keep_frac: float) -> list[list[str]]:
        out: list[list[str]] = []
        for ln in para_lines:
            k = max(2, int(round(len(ln) * keep_frac))) if len(ln) >= 3 else len(ln)
            out.append(ln[:k])
        return out

    def _reorder_bg(self, lines: list[list[str]], cls_fn, seed: int, pair_frac: float = 0.34) -> list[list[str]]:
        cls_map = {w: cls_fn(w) for ln in lines for w in ln}
        out, _ = w18.W18StatefulSuffixLab.reorder_para_calibrated_bg(
            self, lines, cls_map, seed, pair_frac, 0.42, None
        )
        return out

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2 ROUND-TRIP VERIFICATION (200/200 EXACT RT EACH, 100% LOSSLESS, ZERO SAT) ===")
        line_shape = [8, 9, 7, 8, 6]
        n_tok = sum(line_shape)

        def make_para(stream: list[str], w0: int) -> list[list[str]]:
            chunk = stream[w0 : w0 + n_tok]
            para, pos = [], 0
            for L in line_shape:
                para.append(chunk[pos : pos + L])
                pos += L
            return para

        specs = (
            ("UNIFIED_1LEMMA_B1SEAM_ITAMED3SEC_LOSSLESS_RT", self.enc1, 100, "100% LOSSLESS ITAMED_3SEC; 1-lemma B2..B5 + 2-allo E + B1 2-3-head seam"),
            ("UNIFIED_1LEMMA_B1SEAM_COMPACT_LANG_LOSSLESS_RT", self.enc2, 400, "100% LOSSLESS CAST_ASTRO_3SEC; identical 1-lemma + B1 2-3-head seam"),
            ("PREFIX_DISAMBIG_M1700_ITAMED3SEC_LOSSLESS_RT", self.enc3, 700, "100% LOSSLESS ITAMED_3SEC; 2-lemma M via P_GROUP_0/1, free 2-allo E"),
        )
        for tag, enc, s_off, note in specs:
            ok, samp = 0, []
            stream = enc.all_words
            cfn = lambda w, e=enc: e.w2addr[w][4]
            for i in range(n_msg):
                w0 = (i * 53) % (len(stream) - n_tok - 1)
                rp = make_para(stream, w0)
                bg_p = self._reorder_bg(rp, cfn, SEED + s_off + i)
                cbs = self._make_cbits(SEED + s_off + 1000 + i, n_tok + 10, p_one=enc.p_clitic_one)
                wp = 0.05 + 0.90 * ((i % 20) / 19.0)
                ct, used_c = enc.enc_para(bg_p, cbs, wp, SEED + s_off + 2000 + i)
                if i == 0:
                    samp = [tok for ln in ct for tok in ln]
                for ln in ct:
                    for tok in ln:
                        assert is_canon_a_clean(tok), f"CANON_A leak {tag}: {tok}"
                dp, dcb = enc.dec_para(ct)
                if dp == bg_p and dcb == cbs[:used_c]:
                    ok += 1
            assert ok == n_msg, f"RT failed for {tag}: {ok}/{n_msg}"
            print(f"  {tag:<48}: {ok}/{n_msg} EXACT RT | 0% CANON_A leak | [{note}] | sample={samp[:5]}")

    def generate_corpora(self):
        names = (
            "UNIFIED_1LEMMA_B1SEAM_ITAMED3SEC_LOSSLESS_RT",
            "UNIFIED_1LEMMA_B1SEAM_COMPACT_LANG_LOSSLESS_RT",
            "PREFIX_DISAMBIG_M1700_ITAMED3SEC_LOSSLESS_RT",
        )
        corps = {nm: {} for nm in names}
        metas = {
            names[0]: self.it3_meta,
            names[1]: self.cast3_meta,
            names[2]: self.it3_meta,
        }

        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.it3_corp.keys(), key=w21.fol_codic_key):
            f1, f3 = [], []
            for pi, raw_p in enumerate(self.it3_corp[fol]):
                wp = self.w_para_it3[(fol, pi)]
                rp1 = self._shrink_para(raw_p, keep_frac=0.94)
                bg1 = self._reorder_bg(rp1, lambda w: self.enc1.w2addr[w][4], sc1 + 50000)
                cb1 = self._make_cbits(sc1 + 70000, sum(len(ln) for ln in bg1) + 10, p_one=self.enc1.p_clitic_one)
                c1, _ = self.enc1.enc_para(bg1, cb1, wp, sc1)
                f1.append(c1)

                rp3 = self._shrink_para(raw_p, keep_frac=0.94)
                bg3 = self._reorder_bg(rp3, lambda w: self.enc3.w2addr[w][4], sc3 + 50000)
                cb3 = self._make_cbits(sc3 + 70000, sum(len(ln) for ln in bg3) + 10, p_one=self.enc3.p_clitic_one)
                c3, _ = self.enc3.enc_para(bg3, cb3, wp, sc3)
                f3.append(c3)
                sc1 += 1
                sc3 += 1
            corps[names[0]][fol] = f1
            corps[names[2]][fol] = f3

        for fol in sorted(self.cast3_corp.keys(), key=w21.fol_codic_key):
            f2 = []
            for pi, raw_p in enumerate(self.cast3_corp[fol]):
                wp = self.w_para_cast3[(fol, pi)]
                rp2 = self._shrink_para(raw_p, keep_frac=0.85)
                bg2 = self._reorder_bg(rp2, lambda w: self.enc2.w2addr[w][4], sc2 + 50000)
                cb2 = self._make_cbits(sc2 + 70000, sum(len(ln) for ln in bg2) + 10, p_one=self.enc2.p_clitic_one)
                c2, _ = self.enc2.enc_para(bg2, cb2, wp, sc2)
                f2.append(c2)
                sc2 += 1
            corps[names[1]][fol] = f2

        stats: dict[str, dict[str, object]] = {}
        for nm, corp in corps.items():
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            mc = collections.Counter(cached_pme(w)[1] for w in all_ws)
            wc = collections.Counter(all_ws)
            top30_m = 100.0 * sum(v for _, v in mc.most_common(30)) / max(1, len(all_ws))
            hap_m = 100.0 * sum(1 for v in mc.values() if v == 1) / max(1, len(mc))
            clit_pct = 100.0 * sum(1 for w in all_ws if w in CLITIC_SET) / max(1, len(all_ws))
            bare_pct = 100.0 * sum(1 for w in all_ws if cached_pme(w)[0] == "") / max(1, len(all_ws))
            aa_p, aba_p = w12.aa_aba_rates(corp)
            w2bg = w14.build_bg_map(corp, "broad")
            cnt_b = collections.Counter(w2bg[w] for w in all_ws)
            tot = max(1, len(all_ws))
            stats[nm] = {
                "tokens": len(all_ws),
                "vocab_types": len(wc),
                "M_cores": len(mc),
                "top30_M_pct": round(top30_m, 2),
                "HapM_pct": round(hap_m, 1),
                "bare_P_pct": round(bare_pct, 1),
                "clitic_pct": round(clit_pct, 1),
                "B/G/O": f"{100.0*cnt_b['B']/tot:.1f}/{100.0*cnt_b['G']/tot:.1f}/{100.0*cnt_b['O']/tot:.1f}",
                "AA_pct": round(aa_p, 2),
                "ABA_pct": round(aba_p, 2),
            }
        return corps, metas, stats


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W27: LOW-LEMMA PERIOD SCREENING, CURRIER B Part 1B(P) & 3 UNIFIED/COMPACT/PREFIX-DISAMBIG LOSSLESS WHEELS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    it3_corp, it3_meta = w25.build_itamed_3sec_corpus(b_zl, meta_zl)
    cast3_corp, cast3_meta = build_cast_astro_3sec_corpus(b_zl, meta_zl)
    reglue_zl, _ = w16.apply_reglue_counterfactual(b_zl, "REGLUE_LRS")

    check_zero_h_artifacts(b_zl, "B_ZL")
    check_zero_h_artifacts(b_it, "B_IT")

    # ==================================================================================
    # PART 1: FULL data/period/ SCREENING & CURRIER B Part 1B(P) AUDIT
    # ==================================================================================
    run_part1_1_period_screening(b_zl, meta_zl, b_it, meta_it, it3_corp, it3_meta, cast3_corp, cast3_meta)
    run_part1_2_part1b_prefix_audit(b_zl, meta_zl, b_it, meta_it, reglue_zl, n_perm=30)
    print(f"  [Part 1 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 STRICTLY 100% LOSSLESS (200/200 RT, ZERO SAT) WHEELS
    # ==================================================================================
    lab = W27UnifiedLab(b_zl, meta_zl, lat_by_tr, lat_prose, it3_corp, it3_meta, cast3_corp, cast3_meta)
    print(
        f"\nPart 2 100% Lossless Banks (0 SAT, 0 LOSSY_ABBREV, 0 sh-split, 0 CLITIC overlap):\n"
        f"  Enc1 (ITAMED_3SEC, 1-lemma+B1seam):  {lab.enc1.n_b1_m} B1 ({lab.enc1.n_b1_words}w, {len(lab.enc1.w2multi_heads)} multi-hd) + {lab.enc1.n_single_m} 1-lemma tail M (tot={lab.enc1.n_tot_m})\n"
        f"  Enc2 (CAST_ASTRO,  1-lemma+B1seam):  {lab.enc2.n_b1_m} B1 ({lab.enc2.n_b1_words}w, {len(lab.enc2.w2multi_heads)} multi-hd) + {lab.enc2.n_single_m} 1-lemma tail M (tot={lab.enc2.n_tot_m})\n"
        f"  Enc3 (ITAMED_3SEC, P-disambig M1700):{lab.enc3.n_b1_m} B1 ({lab.enc3.n_b1_words}w, {len(lab.enc3.w2multi_heads)} multi-hd) + {lab.enc3.n_paired_m} P-paired M + {lab.enc3.n_single_m} 1-lemma/hap M (tot={lab.enc3.n_tot_m})",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_metas, syn_stats = lab.generate_corpora()
    enc_names = (
        "UNIFIED_1LEMMA_B1SEAM_ITAMED3SEC_LOSSLESS_RT",
        "UNIFIED_1LEMMA_B1SEAM_COMPACT_LANG_LOSSLESS_RT",
        "PREFIX_DISAMBIG_M1700_ITAMED3SEC_LOSSLESS_RT",
    )
    for nm in enc_names:
        check_zero_h_artifacts(syn_models[nm], nm)
        print(f"  Generated {nm:<48}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        (enc_names[0], syn_models[enc_names[0]], syn_metas[enc_names[0]]),
        (enc_names[1], syn_models[enc_names[1]], syn_metas[enc_names[1]]),
        (enc_names[2], syn_models[enc_names[2]], syn_metas[enc_names[2]]),
    )

    print("\n=== PART 2 B1xB1 core_Dir & BANDED M-CAPACITY CHECK FOR THE 3 W27 WHEELS ===", flush=True)
    for nm in enc_names:
        corp = syn_models[nm]
        w26.print_banded_m_capacity_profile(corp, nm)
        all_w = [w for ps in corp.values() for p in ps for ln in p for w in ln]
        pm_l = {w: cached_pme(w) for w in set(all_w)}
        mc_l = collections.Counter(pm_l[w][1] for w in all_w)
        b1_s = {m for m, c in mc_l.items() if c >= 100}
        if len(b1_s) < 10:
            b1_s = {m for m, _ in mc_l.most_common(30)}
        w_inf = {w: (pm_l[w][0], pm_l[w][1], re.sub(r"e+", "e", pm_l[w][1]), w9.core_head_canon(re.sub(r"e+", "e", pm_l[w][1])), w9.seam_state_8(w)) for w in set(all_w)}
        fp_b1, fp_all, fp_b1_hd, fp_b1_bhd = [], [], [], []
        n_b1_p = n_all_p = 0
        for f in sorted(corp):
            l_b1, l_all, l_hd, l_bhd = [], [], [], []
            for p in corp[f]:
                for ln in p:
                    for i in range(len(ln) - 1):
                        pr1, m1, mc1, _, e1 = w_inf[ln[i]]
                        pr2, m2, mc2, hd2, _ = w_inf[ln[i + 1]]
                        n_all_p += 1
                        l_all.append((mc1, mc2))
                        if m1 in b1_s and m2 in b1_s:
                            n_b1_p += 1
                            l_b1.append((mc1, mc2))
                            l_hd.append((e1, hd2))
                            if pr2 == "":
                                l_bhd.append((e1, hd2))
            fp_b1.append((f, l_b1))
            fp_all.append((f, l_all))
            fp_b1_hd.append((f, l_hd))
            fp_b1_bhd.append((f, l_bhd))
        r_b1 = w9.eval_odd_even_gain_1stage(fp_b1)
        r_all = w9.eval_odd_even_gain_1stage(fp_all)
        r_hd = w9.eval_odd_even_gain_1stage(fp_b1_hd)
        r_bhd = w9.eval_odd_even_gain_1stage(fp_b1_bhd)
        print(
            f"    [B1xB1] {nm:<48} | B1={len(b1_s)} B1xB1={n_b1_p}/{n_all_p} ({100*n_b1_p/max(1,n_all_p):.1f}%) | "
            f"B1xB1 core_Dir={r_b1['dH']:+.1f}mb (b={r_b1['beta']:.0f}) | ALL core_Dir={r_all['dH']:+.1f}mb (b={r_all['beta']:.0f}) | "
            f"B1xB1 hd|E8={r_hd['dH']:+.1f}mb | B1xB1 P==\"\" hd|E8={r_bhd['dH']:+.1f}mb",
            flush=True,
        )

    def canon_b_split(w: str) -> tuple[str, str]:
        _, m, e = cached_pme(w)
        return m, e

    def canon_b_m(w: str) -> str:
        return cached_pme(w)[1]

    def id_w(w: str) -> str:
        return w

    pmaps_zl = w19.build_paradigm_maps(b_zl, min_freq=20)
    pmaps_it = w19.build_paradigm_maps(b_it, min_freq=20)

    print("\n=== SCORECARD 0: TOP-30 M, BANDED PB(B2..B5), BANDED S4_M, I(M;E), N_eff(E|M), S1..S6 E-DRIFT ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        rw = w24.quick_banded_pb_summary(corp, meta, id_w, n_null=10, seed=SEED + 1500 + ci)
        rm = w24.quick_banded_pb_summary(corp, meta, canon_b_m, n_null=10, seed=SEED + 1600 + ci)
        bsets = w24.build_m_band_sets(corp)
        s4_b1, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B1_TOP30"])
        s4_b23, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B2..B3(10-99)"])
        s4_b45, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B4..B5(2-9)"])
        s4_all, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B2..B5(2-99)"])
        print(
            f"  [BANDED] {cname:<48} | Top30M={rm['top30_pct']:5.2f}% TypW={int(rw['n_typ']):5d} TypM={int(rm['n_typ']):4d} "
            f"HapW={rw['hap_pct']:4.1f}% HapM={rm['hap_pct']:4.1f}% | "
            f"PB_W(B2..B5 WF/WS)={rw['pb_wf']:.2f}x/{rw['pb_ws']:.2f}x PB_M={rm['pb_wf']:.2f}x/{rm['pb_ws']:.2f}x | "
            f"S4_M(B1/B23/B45/B25)={s4_b1:.2f}/{s4_b23:.2f}/{s4_b45:.2f}/{s4_all:.2f}x",
            flush=True,
        )
        w18.analyze_em_decomposition(corp, cname)
        w18.analyze_per_stem_distribution(w18.extract_stem_end_pairs_voynich(corp, False), cname)
        pm_c = pmaps_zl if cname == "REAL_CURRIER_B_ZL" else (pmaps_it if cname == "REAL_CURRIER_B_IT" else w19.build_paradigm_maps(corp, min_freq=20))
        elad = w20.compute_generic_e_ladder(
            corp, meta, canon_b_split, pm_c["stem_to_c"][4], pm_c["end_to_c"][4],
            body_only=True, n_null=6, seed=SEED + 2000 + ci * 13,
        )
        obs = elad["obs"]
        sm_s = "->".join(f"{obs['SAME_M'][i]:4.1f}" for i in range(6))
        dm_s = "->".join(f"{obs['DIFF_M_ANY'][i]:4.1f}" for i in range(6))
        bif_s = w22.quick_bifolio_s4_vs_adj_check(corp, meta)
        print(
            f"    -> {cname:<48} E|SAME_M={sm_s}% | E|DIFF_M={dm_s}% (S1-S6={obs['DIFF_M_ANY'][0]-obs['DIFF_M_ANY'][5]:+.2f}pp) "
            f"| S1>WFOL={elad['g_s1_wfol_dm']:+.2f}pp(z={elad['z_wfol_s1_dm']:+.1f},p={elad['p_wfol_s1_dm']}/10) | {bif_s}",
            flush=True,
        )
    print(f"  [Scorecard 0 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 1: 13 SCALAR WALLS, CRYPTANALYTIC & RAW/CENTERED BG_r(L1..L6) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=2)
        if cname != "REAL_CURRIER_B_IT":
            for mode in ("strict", "broad"):
                w2c = w14.build_bg_map(corp, mode)
                bg = w15.eval_lag16_with_shuffle_null(corp, w2c, body_only=True, compressed_bg=False, n_rep=2, seed=SEED + 800)
                raw_s = ",".join(f"{bg[k]['r_raw']:+.3f}" for k in LAGS)
                cen_s = ",".join(f"{bg[k]['net_cen']:+.3f}" for k in LAGS)
                print(f"    -> {cname:<48} [{mode.upper():6s}] BG_raw(1..6)={raw_s} | BG_netCen(1..6)={cen_s}")
        grad_b = w15.positional_bg_gradient(corp, w14.build_bg_map(corp, "broad"))
        grad_s = "/".join(f"{x:.1f}%" for x in grad_b)
        print(
            f"    -> {cname:<48} | dH(P|M-1)={res_s['dh_pm']:+5.1f}mb | AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}% | "
            f"P(B|BG) L->R={grad_s}",
            flush=True,
        )
    print(f"  [Scorecard 1 finished at {time.time() - t0:.1f}s]", flush=True)

    eval_main4 = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        (enc_names[0], syn_models[enc_names[0]], syn_metas[enc_names[0]]),
        (enc_names[1], syn_models[enc_names[1]], syn_metas[enc_names[1]]),
        (enc_names[2], syn_models[enc_names[2]], syn_metas[enc_names[2]]),
    )

    print("\n=== SCORECARD 2: em-seam-strict-first-glyph-wall & FWD/BWD ANATOMY ===", flush=True)
    for cname, corp, _ in eval_main4:
        w9.dissect_em_seam_anatomy(corp, cname, print_drivers=False)

    print("\n=== SCORECARD 3: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY ===", flush=True)
    for cname, corp, _ in eval_main4:
        w9.eval_pem_coupling(corp, cname)

    print("\n=== SCORECARD 4: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===", flush=True)
    pme_cache: dict[str, tuple] = {}
    for cname, corp, _ in eval_corpora:
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        pme_cache[cname] = (pm, vm, ks)
        if cname != "REAL_CURRIER_B_IT":
            w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, cname, n_perm=10)

    print("\n=== SCORECARD 5: PART 1B(E) & PART 1B(P) [V4_KEEP LAG>=3 vs 40x DIFF_PARA_SAME_FOL] ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        pm, vm, ks = pme_cache[cname]
        v4_wset = {w for w in pm if vm["V4_CORE_ONLY"][w] in ks["V4_CORE_ONLY"]}
        re_ = eval_part1b_axis_fast(corp, meta, pm, vm, v4_wset, axis="E", n_perm=40, seed=SEED + 900 + ci)
        rp = eval_part1b_axis_fast(corp, meta, pm, vm, v4_wset, axis="P", n_perm=40, seed=SEED + 950 + ci)
        print(
            f"    [Part 1B V4_KEEP] {cname:<48}: N={int(re_['n']):4d} | "
            f"E: {re_['obs']:5.1f}% vs {re_['null']:5.1f}% (d={re_['d']:+5.1f}pp, z={re_['z']:+5.2f}, p_lo={int(re_['plo'])}/40) | "
            f"P: {rp['obs']:5.1f}% vs {rp['null']:5.1f}% (d={rp['d']:+5.1f}pp, z={rp['z']:+5.2f}, p_lo={int(rp['plo'])}/40)",
            flush=True,
        )

    print("\n=== SCORECARD 6: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===", flush=True)
    for cname, corp, meta in eval_main4:
        pm, vm, ks = pme_cache[cname]
        w9.print_spatial_ladder(f"{cname} CANON_A", w9.compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))

    print("\n=== SCORECARD 7: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs CHAIN_WORDS) ===", flush=True)
    for cname, corp, _ in eval_main4:
        w9.eval_stress_a_split_ppmi_svd(corp, cname, n_chain=1)

    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
