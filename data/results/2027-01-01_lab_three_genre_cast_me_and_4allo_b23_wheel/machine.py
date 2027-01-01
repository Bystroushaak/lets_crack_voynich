#!/usr/bin/env python3
"""
W28:
  - Part 1:
      1.1 Forensic dissection of HapM = 67.5% (1,164 / 1,725 M in B_ZL; 1,158 / 1,718 M in B_IT)
          across:
            - manuscript section (BALNEO, HERBAL_B, STARS, PHARMA_COSMO)
            - paragraph & line position (para_first vs body_lines x line_first / line_interior / line_last)
            - rare glyphs & top-gallows (p, f, cph, cfh, g, x, v) and core length (len<=3, 4..5, >=6)
            - clean scan-verified anchors f66r and f85r1 (global B_ZL HapM status + examples)
      1.2 Construction and raw metric benchmark of two authentic 3-genre compact 14th-16th c.
          European corpora (~23.2k tokens aligned on Currier B's 83-folio / 3-section geometry):
            - CAST_3GENRE: 3 distinct Castilian technical genres (Lapidario + Macer Herbolario +
              Libros del Saber de Astronomia), benchmarked alongside Cocina+Macer+Saber and
              Saber+Macer+Cocina, CAST_ASTRO_3SEC, ITAMED_3SEC, and B_ZL/IT
            - ME_3GENRE: 3 distinct Middle English genres (Two Cookery Books + Pecock Book of Faith
              + Chaucer Treatise on the Astrolabe; benchmarked alongside Lanfrank/Arderne variants)
              with a clean deterministic Middle English lemma key.

  - Part 2: 3 strictly 100% LOSSLESS (200/200 EXACT RT, ZERO SAT, ZERO LOSSY_ABBREV_BOUND,
    0% CANON_A leak, 0 sh-split, stateless w-free & E_{t-1}-free read()) wheels testing the
    3 residual fixes over W27's UNIFIED_1LEMMA_B1SEAM_COMPACT_LANG_LOSSLESS_RT across the complete
    19-metric scorecard + Part 1B(E), Part 1B(P), B1xB1 core_Dir, BOTH/LEFT/RIGHT PPMI-SVD,
    PB_W/M(B2..B5), banded N_eff(>=10/>=20/>=50), E|DIFF_M S1-S6:
      1. UNIFIED_4ALLO_B23_CAST3GENRE_LOSSLESS_RT (CAST_3GENRE, strict 1 lemma = 1 M in B2..B5):
         4-8 statelessly reversible seam/drift allographs E in B2..B3 (4-5 in B4, 2 in B5/Hapax,
         4/3/2 hybrid in B1) inside C0..C3 driven by 2-bit E_{t-1} seam polarity + 2D section/bifolio
         smooth E-drift; calibrated EP ~ 230-270 (bare_P ~ 48-54%, P=='' hd|E ~ +220-250 mb,
         dH_w7(bg) <= 0); non-collocational 2-head B1 routing fixing LEFT PPMI-SVD (< +0.010).
      2. UNIFIED_4ALLO_B23_CAST_ASTRO_LOSSLESS_RT (CAST_ASTRO_3SEC): exact same architecture #1
         over W27's CAST_ASTRO_3SEC as a pure ablation of the 4-allograph B2..B3 + EP/PPMI fixes.
      3. UNIFIED_4ALLO_B23_ME3GENRE_LOSSLESS_RT (ME_3GENRE): exact same architecture #1 over an
         independent analytic 14th-15th c. European language (Middle English).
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
from pathlib import Path

LAB = Path(__file__).resolve().parents[3]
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


w27 = _load_mod("w27_mod", "runs/neon_astrolab/2027-01-01_analytic_corpora_and_1lemma_b1seam_wheel/machine.py")
w26 = w27.w26
w25 = w27.w25
w24 = w27.w24
w22 = w27.w22
w21 = w27.w21
w20 = w27.w20
w19 = w27.w19
w18 = w27.w18
w17 = w27.w17
w16 = w27.w16
w15 = w27.w15
w14 = w27.w14
w12 = w27.w12

SEED = 20270101 + 2828
LAGS = (1, 2, 3, 4, 5, 6)
CLITIC_SET = w17.CLITIC_SET
CLITIC_BY_FE = w17.CLITIC_BY_FE
ENDS_23 = w21.ENDS_23
PARADIGM_12_ALLO2_SLOTS = w25.PARADIGM_12_ALLO2_SLOTS
REV_ALLO2_E_MAP = w25.REV_ALLO2_E_MAP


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
# DETERMINISTIC MIDDLE ENGLISH LEMMA KEY (100% LOSSLESS KEYING)
# ======================================================================================

_ME_FUNC_GROUPS: dict[str, str] = {}
for _gk, _ws in (
    ("_M_THE", ("the", "ye", "tho", "this", "thise", "that", "thos", "those", "these", "thilke")),
    ("_M_OF", ("of", "off", "fro", "from")),
    ("_M_AND", ("and", "ant", "or", "nor", "but", "bot", "yf", "if", "thogh", "though", "for", "by", "bi", "wyth", "with", "withoute", "without")),
    ("_M_TO", ("to", "unto", "into", "in", "on", "up", "upon", "at", "atte", "out", "oute", "over", "under", "aboute")),
    ("_M_A", ("a", "an", "o", "one", "oon", "any", "eny", "sum", "som", "some", "eche", "ech", "every", "all", "al", "alle")),
    ("_M_BE", ("be", "ben", "bene", "been", "is", "ys", "es", "are", "arn", "art", "was", "were", "weren", "beeth", "beth", "bith")),
    ("_M_HAVE", ("have", "han", "hath", "has", "had", "hadde", "hadden", "hast", "havynge")),
    ("_M_DO", ("do", "don", "done", "doth", "dide", "did", "dyde", "dost", "doon")),
    ("_M_SHAL", ("shal", "schal", "shall", "shul", "shulen", "shuld", "shulde", "schuld", "schulde", "wol", "wil", "wille", "wolde", "wold", "may", "mow", "mowe", "myght", "myghte", "might", "can", "kan", "coude", "most", "must", "moste")),
    ("_M_PRON", ("i", "y", "ich", "me", "my", "myn", "mine", "we", "us", "our", "oure", "thou", "thow", "thee", "thy", "thyn", "you", "yow", "your", "youre", "he", "him", "hym", "his", "hys", "she", "sche", "hir", "hire", "her", "here", "it", "yt", "hit", "hyt", "they", "thei", "hem", "them", "their", "thar", "there", "whiche", "which", "who", "whom", "what", "whan", "when", "where", "how", "so", "as", "also", "than", "then", "not", "nat", "no", "non", "noon", "ne", "never")),
    ("_M_TAKE", ("take", "tak", "takyth", "taketh", "tok", "took", "taken", "toke", "put", "putte", "putt", "make", "maketh", "made", "mak", "set", "sette", "boyle", "boile", "seethe", "sethe")),
):
    for _w in _ws:
        _ME_FUNC_GROUPS.setdefault(_w, _gk)

_ME_SUFS: tuple[str, ...] = (
    "ynge", "inge", "yng", "ing", "eth", "ith", "yth", "est", "ist",
    "nes", "nesse", "ment", "tion", "sion", "ly", "liche",
    "ed", "id", "yd", "es", "is", "ys", "en", "er", "e", "s", "n",
)


@functools.lru_cache(maxsize=65536)
def me_lemma_key(w: str) -> str:
    if w in _ME_FUNC_GROUPS:
        return _ME_FUNC_GROUPS[w]
    if len(w) <= 3:
        return w
    for sf in _ME_SUFS:
        if w.endswith(sf) and len(w) - len(sf) >= 3:
            return w[: -len(sf)]
    return w


# ======================================================================================
# PART 1.1: FORENSIC DISSECTION OF HapM = 67.5% IN CURRIER B (ZL, IT, f66r, f85r1)
# ======================================================================================

def _dissect_hapm_corpus(
    label: str,
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
) -> set[str]:
    pm = {w: cached_pme(w) for ps in corp.values() for p in ps for ln in p for w in ln}
    mc: collections.Counter[str] = collections.Counter()
    wc: collections.Counter[str] = collections.Counter()
    for ps in corp.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    wc[w] += 1
                    mc[pm[w][1]] += 1
    n_tok = sum(mc.values())
    hap_set = {m for m, c in mc.items() if c == 1}
    rep_set = {m for m, c in mc.items() if c >= 2}
    print(
        f"\n  --- {label}: N_tok={n_tok}, TypW={len(wc)}, TypM={len(mc)}, "
        f"HapM={len(hap_set)} ({100.0*len(hap_set)/len(mc):.1f}% types, {100.0*len(hap_set)/n_tok:.2f}% tok), "
        f"RepM(>=2)={len(rep_set)} ---",
        flush=True,
    )

    # (A) By section
    sec_tok: collections.Counter[str] = collections.Counter()
    sec_ghap: collections.Counter[str] = collections.Counter()
    sec_mc: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for f, ps in corp.items():
        sec = meta[f]["section"]
        if sec not in ("BALNEO", "HERBAL_B", "STARS"):
            sec = "PHARMA/COSMO"
        for p in ps:
            for ln in p:
                for w in ln:
                    m = pm[w][1]
                    sec_tok[sec] += 1
                    sec_mc[sec][m] += 1
                    if m in hap_set:
                        sec_ghap[sec] += 1
    print("    [A] By Section:")
    print(f"      {'Section':<14} {'Tok':>6} {'%Tok':>6} | {'GlobHapM':>8} {'%AllHap':>7} {'Hap/Tok':>7} | {'SecTypM':>7} {'SecHap%':>7}")
    for sec in ("BALNEO", "HERBAL_B", "STARS", "PHARMA/COSMO"):
        t = sec_tok[sec]
        if t == 0:
            continue
        gh = sec_ghap[sec]
        st = len(sec_mc[sec])
        sh = sum(1 for c in sec_mc[sec].values() if c == 1)
        print(
            f"      {sec:<14} {t:6d} {100.0*t/n_tok:5.1f}% | "
            f"{gh:8d} {100.0*gh/len(hap_set):6.1f}% {100.0*gh/t:6.2f}% | {st:7d} {100.0*sh/st:6.1f}%"
        )

    # (B) By paragraph & line position
    pos_tok: collections.Counter[str] = collections.Counter()
    pos_ghap: collections.Counter[str] = collections.Counter()
    pos_pf_glyph: collections.Counter[str] = collections.Counter()
    pos_mc: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    sub_pf: collections.Counter[str] = collections.Counter()
    sub_bd: collections.Counter[str] = collections.Counter()
    sub_bd_int: collections.Counter[str] = collections.Counter()
    sub_no_pf_glyph: collections.Counter[str] = collections.Counter()
    for f, ps in corp.items():
        for p in ps:
            for li, ln in enumerate(p):
                is_pf = li == 0
                L = len(ln)
                for wi, w in enumerate(ln):
                    m = pm[w][1]
                    has_pf = ("p" in m) or ("f" in m)
                    lp = "first" if wi == 0 else ("last" if wi == L - 1 else "mid")
                    k = ("PF_" if is_pf else "BD_") + lp
                    pos_tok[k] += 1
                    pos_mc[k][m] += 1
                    if m in hap_set:
                        pos_ghap[k] += 1
                        if has_pf:
                            pos_pf_glyph[k] += 1
                    if is_pf:
                        sub_pf[m] += 1
                    else:
                        sub_bd[m] += 1
                        if 0 < wi < L - 1:
                            sub_bd_int[m] += 1
                    if not has_pf:
                        sub_no_pf_glyph[m] += 1

    bd_mid_rate = pos_ghap["BD_mid"] / max(1, pos_tok["BD_mid"])
    print("    [B] By Paragraph x Line Position (PF = para_first line, BD = body lines):")
    print(
        f"      {'Position':<12} {'Tok':>6} {'%Tok':>6} | {'GlobHapM':>8} {'%AllHap':>7} "
        f"{'Hap/Tok':>7} {'vsBDmid':>7} {'p/f%Hap':>7} | {'SubTypM':>7} {'SubHap%':>7}"
    )
    for k in ("PF_first", "PF_mid", "PF_last", "BD_first", "BD_mid", "BD_last"):
        t = pos_tok[k]
        gh = pos_ghap[k]
        rate = gh / max(1, t)
        rel = rate / max(1e-9, bd_mid_rate)
        pf_pct = 100.0 * pos_pf_glyph[k] / max(1, gh)
        st = len(pos_mc[k])
        sh = sum(1 for c in pos_mc[k].values() if c == 1)
        print(
            f"      {k:<12} {t:6d} {100.0*t/n_tok:5.1f}% | "
            f"{gh:8d} {100.0*gh/len(hap_set):6.1f}% {100.0*rate:6.2f}% {rel:6.2f}x {pf_pct:6.1f}% | "
            f"{st:7d} {100.0*sh/st:6.1f}%"
        )
    pf_ghap = pos_ghap["PF_first"] + pos_ghap["PF_mid"] + pos_ghap["PF_last"]
    edge_ghap = len(hap_set) - pos_ghap["BD_mid"]
    print(
        f"      Summary: PF_all ({100.0*sum(sub_pf.values())/n_tok:.1f}% tok) holds {pf_ghap}/{len(hap_set)} "
        f"({100.0*pf_ghap/len(hap_set):.1f}%) of all HapM; ALL_EDGES (PF_all + BD_first + BD_last, "
        f"{100.0*(n_tok-pos_tok['BD_mid'])/n_tok:.1f}% tok) hold {edge_ghap}/{len(hap_set)} "
        f"({100.0*edge_ghap/len(hap_set):.1f}%) of all HapM!"
    )
    for snm, ctr in (
        ("PF_all", sub_pf),
        ("BD_all", sub_bd),
        ("BD_interior", sub_bd_int),
        ("NO_p_or_f_M", sub_no_pf_glyph),
    ):
        sh = sum(1 for c in ctr.values() if c == 1)
        print(f"      Subset {snm:<12}: tok={sum(ctr.values()):5d}, TypM={len(ctr):4d}, HapM={sh:4d} ({100.0*sh/len(ctr):.1f}%)")

    # (C) Rare glyphs / gallows & M length
    print("    [C] Rare Glyphs (p/f, cph/cfh, g/x/v) & Core Length len(M):")
    for gnm, mset in (("HapM (freq=1)", hap_set), ("RepM (freq>=2)", rep_set)):
        n = max(1, len(mset))
        n_pf = sum(1 for m in mset if ("p" in m or "f" in m))
        n_cph = sum(1 for m in mset if ("cph" in m or "cfh" in m))
        n_gxv = sum(1 for m in mset if any(ch in m for ch in "gxv"))
        n_rare = sum(1 for m in mset if any(ch in m for ch in "pfgxv"))
        l3 = sum(1 for m in mset if len(m) <= 3)
        l45 = sum(1 for m in mset if 4 <= len(m) <= 5)
        l6 = sum(1 for m in mset if len(m) >= 6)
        # Count edit-distance-1 neighbors among RepM
        mean_len = statistics.fmean(len(m) for m in mset)
        print(
            f"      {gnm:<15} (n={len(mset):4d}, mean_len={mean_len:.2f}): "
            f"p/f={100.0*n_pf/n:5.1f}% cph/cfh={100.0*n_cph/n:4.1f}% g/x/v={100.0*n_gxv/n:4.1f}% "
            f"any_rare={100.0*n_rare/n:5.1f}% | len<=3:{100.0*l3/n:4.1f}% 4..5:{100.0*l45/n:4.1f}% >=6:{100.0*l6/n:4.1f}%"
        )
    return hap_set


def run_part1_1_hapm_dissection(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
) -> None:
    print("\n=== PART 1.1: FORENSIC DISSECTION OF HapM = 67.5% IN CURRIER B (ZL, IT & CLEAN ANCHORS f66r, f85r1) ===", flush=True)
    hap_zl = _dissect_hapm_corpus("REAL_CURRIER_B_ZL", b_zl, meta_zl)
    _dissect_hapm_corpus("REAL_CURRIER_B_IT", b_it, meta_it)

    # Clean anchors f66r & f85r1
    print("\n  --- Clean Scan-Verified Anchors f66r & f85r1 (against global B_ZL HapM set) ---", flush=True)
    for pg in ("f66r", "f85r1"):
        cl_lines = harness.load_clean(pg, min_words=3)
        tot_w = 0
        pos_c = collections.Counter()
        pos_h = collections.Counter()
        pf_h = 0
        l6_h = 0
        loc_mc = collections.Counter()
        exs: list[str] = []
        for li, cl in enumerate(cl_lines):
            ws = [w for raw_w in cl.words for w in raw_w.split(",") if w]
            L = len(ws)
            for wi, w in enumerate(ws):
                tot_w += 1
                _, m, _ = cached_pme(w)
                loc_mc[m] += 1
                lp = "first" if wi == 0 else ("last" if wi == L - 1 else "mid")
                pos_c[lp] += 1
                if m in hap_zl:
                    pos_h[lp] += 1
                    if "p" in m or "f" in m:
                        pf_h += 1
                    if len(m) >= 6:
                        l6_h += 1
                    if len(exs) < 8:
                        exs.append(f"{cl.locus}:{w}(M={m},{lp})")
        tot_h = sum(pos_h.values())
        loc_hap = sum(1 for c in loc_mc.values() if c == 1)
        print(
            f"    {pg:<5}: tok={tot_w:3d}, local_TypM={len(loc_mc):3d} (local_HapM={100.0*loc_hap/len(loc_mc):.1f}%) | "
            f"glob_B_ZL_HapM={tot_h:2d} ({100.0*tot_h/max(1,tot_w):.2f}% tok) | "
            f"first={pos_h['first']}/{pos_c['first']} ({100.0*pos_h['first']/max(1,pos_c['first']):.1f}%) "
            f"mid={pos_h['mid']}/{pos_c['mid']} ({100.0*pos_h['mid']/max(1,pos_c['mid']):.1f}%) "
            f"last={pos_h['last']}/{pos_c['last']} ({100.0*pos_h['last']/max(1,pos_c['last']):.1f}%) | "
            f"p/f={pf_h}/{tot_h} len>=6={l6_h}/{tot_h}"
        )
        print("      examples:", " ; ".join(exs))


# ======================================================================================
# PART 1.2: 3-GENRE COMPACT 14th-16th c. CORPORA (CAST_3GENRE & ME_3GENRE)
# ======================================================================================

def build_3sec_period_corpus(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    f_bal: str,
    f_hrb: str,
    f_str: str,
    scale: float = 0.90,
) -> tuple[dict[str, list[list[list[str]]]], dict[str, dict[str, str]]]:
    p_bal = w25._load_italian_nat_paras(f_bal, min_w=12, max_w=135, split_chunk=80)
    p_hrb = w25._load_italian_nat_paras(f_hrb, min_w=12, max_w=125, split_chunk=75)
    p_str = w25._load_italian_nat_paras(f_str, min_w=10, max_w=58, split_chunk=36)

    pool_map = {"BALNEO": "BAL", "HERBAL_B": "HRB", "PHARMA_COSMO": "HRB", "OTHER": "HRB", "STARS": "STR"}
    pools = {"BAL": p_bal, "HRB": p_hrb, "STR": p_str}
    pos = {"BAL": 0, "HRB": 0, "STR": 0}
    fols_ord = sorted(b_zl.keys(), key=lambda f: (meta_zl[f]["section"], meta_zl[f]["bifolio"], meta_zl[f]["leaf"], f))

    corp: dict[str, list[list[list[str]]]] = {}
    for f in fols_ord:
        pk = pool_map[meta_zl[f]["section"]]
        pl = pools[pk]
        f_ps: list[list[list[str]]] = []
        for p in b_zl[f]:
            tlen = max(6, int(round(sum(len(ln) for ln in p) * scale)))
            if pos[pk] >= len(pl):
                pos[pk] = 0
            pw = pl[pos[pk]]
            pos[pk] += 1
            cap = int(round((88 if pk != "STR" else 34) * scale))
            if len(pw) > cap and len(pw) > int(tlen * 1.12):
                pw = pw[: max(min(tlen, cap + 8), cap)]
            avg_l = max(5, round(tlen / max(1, len(p))))
            lns = [pw[k : k + avg_l] for k in range(0, len(pw), avg_l)]
            f_ps.append(lns)
        corp[f] = f_ps
    return corp, meta_zl


def _raw_s6_ratio(
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    mfn,
) -> float:
    all_w = {w for ps in corp.values() for p in ps for ln in p for w in ln}
    pm_r = {w: ("", mfn(w), w[-2:] if len(w) >= 4 else "") for w in all_w}
    vm_r = {"V0_EXACT": {w: w for w in all_w}, "V4_CORE_ONLY": {w: mfn(w) for w in all_w}}
    c0 = collections.Counter(w for ps in corp.values() for p in ps for ln in p for w in ln)
    c4 = collections.Counter(mfn(w) for ps in corp.values() for p in ps for ln in p for w in ln)
    t30_0 = {k for k, _ in c0.most_common(30)}
    t30_4 = {k for k, _ in c4.most_common(30)}
    ks_r = {
        "V0_EXACT": {k for k, v in c0.items() if k not in t30_0 and v >= 2},
        "V4_CORE_ONLY": {k for k, v in c4.items() if k not in t30_4 and v >= 2},
    }
    lad = w9.compute_spatial_scale_ladder(corp, meta, pm_r, vm_r, ks_r, True)
    s5 = lad["S5_DIFF_BIF_SAME_SEC"]["V4_rate"]
    s6 = lad["S6_DIFF_SECTION"]["V4_rate"]
    return s6 / max(1e-9, s5)


def run_part1_2_three_genre_corpora(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    it3_corp: dict[str, list[list[list[str]]]],
    it3_meta: dict[str, dict[str, str]],
    cast_astro_corp: dict[str, list[list[list[str]]]],
    cast_astro_meta: dict[str, dict[str, str]],
) -> tuple[
    dict[str, list[list[list[str]]]], dict[str, dict[str, str]],
    dict[str, list[list[list[str]]]], dict[str, dict[str, str]],
]:
    print("\n=== PART 1.2: 3-GENRE COMPACT 14th-16th c. CORPORA (CAST_3GENRE & ME_3GENRE) vs REFERENCES ===", flush=True)

    # Candidate 3-genre Castilian & Middle English corpora (~23.2k tokens on B structure)
    cast_3g_lap, meta_c1 = build_3sec_period_corpus(
        b_zl, meta_zl,
        "castilian_lapidario_alfonso_x.txt",
        "castilian_macer_herbolario_1518.txt",
        "castilian_libros_saber_astronomia.txt",
        scale=0.86,
    )
    cast_3g_coc, meta_c2 = build_3sec_period_corpus(
        b_zl, meta_zl,
        "castilian_libro_cocina_nola_1525.txt",
        "castilian_macer_herbolario_1518.txt",
        "castilian_libros_saber_astronomia.txt",
        scale=0.86,
    )
    cast_3g_sab, meta_c3 = build_3sec_period_corpus(
        b_zl, meta_zl,
        "castilian_libros_saber_astronomia.txt",
        "castilian_macer_herbolario_1518.txt",
        "castilian_libro_cocina_nola_1525.txt",
        scale=0.86,
    )
    me_3g_pec, meta_m1 = build_3sec_period_corpus(
        b_zl, meta_zl,
        "me_two_cookery_books.txt",
        "me_pecock_book_of_faith.txt",
        "me_chaucer_astrolabe.txt",
        scale=0.85,
    )
    me_3g_lan, meta_m2 = build_3sec_period_corpus(
        b_zl, meta_zl,
        "me_two_cookery_books.txt",
        "me_lanfrank_science_of_cirurgie.txt",
        "me_chaucer_astrolabe.txt",
        scale=0.85,
    )
    me_3g_ard, meta_m3 = build_3sec_period_corpus(
        b_zl, meta_zl,
        "me_two_cookery_books.txt",
        "me_arderne_fistula.txt",
        "me_pecock_book_of_faith.txt",
        scale=0.85,
    )

    specs = (
        ("REAL_CURRIER_B_ZL (CANON_A M)", b_zl, meta_zl, lambda w: cached_pme(w)[1]),
        ("REAL_CURRIER_B_IT (CANON_A M)", b_it, meta_it, lambda w: cached_pme(w)[1]),
        ("ITAMED_3SEC (W25 3-sec Italian)", it3_corp, it3_meta, w25.italian_lemma_key),
        ("CAST_ASTRO_3SEC (W27 3-tr Cast Astro)", cast_astro_corp, cast_astro_meta, w27.castilian_lemma_key),
        ("CAST_3GENRE [Lapid+Macer+Saber] *", cast_3g_lap, meta_c1, w27.castilian_lemma_key),
        ("CAST_3GENRE_ALT1 [Cocina+Macer+Saber]", cast_3g_coc, meta_c2, w27.castilian_lemma_key),
        ("CAST_3GENRE_ALT2 [Saber+Macer+Cocina]", cast_3g_sab, meta_c3, w27.castilian_lemma_key),
        ("ME_3GENRE [Cookery+Pecock+Astrolabe] *", me_3g_pec, meta_m1, me_lemma_key),
        ("ME_3GENRE_ALT1 [Cookery+Lanfr+Astrol]", me_3g_lan, meta_m2, me_lemma_key),
        ("ME_3GENRE_ALT2 [Cookery+Arderne+Pec]", me_3g_ard, meta_m3, me_lemma_key),
    )

    hdr = (
        f"    {'Corpus':<40} {'N_tok':>5} {'TypW':>5} {'TypM':>5} | "
        f"{'T30M%':>6} {'HapM%':>5} {'OOV%':>5} {'TTR1k':>5} | "
        f"{'PB_W(WF/WS)':>11} {'PB_M(WF/WS)':>11} {'S6_M':>5}"
    )
    print(hdr)
    print("    " + "-" * 114)
    for idx, (nm, corp, meta, mfn) in enumerate(specs):
        all_w = [w for ps in corp.values() for p in ps for ln in p for w in ln]
        n = len(all_w)
        half = n // 2
        s1_w = set(all_w[:half])
        oov = 100.0 * sum(1 for w in all_w[half:] if w not in s1_w) / max(1, n - half)
        ttrs = [len(set(all_w[k : k + 1000])) / 1000.0 for k in range(0, n - 999, 1000)]
        ttr1k = statistics.fmean(ttrs) if ttrs else (len(set(all_w)) / max(1, n))
        rw = w24.quick_banded_pb_summary(corp, meta, lambda w: w, n_null=8, seed=SEED + 100 + idx)
        rm = w24.quick_banded_pb_summary(corp, meta, mfn, n_null=8, seed=SEED + 200 + idx)
        s6 = _raw_s6_ratio(corp, meta, mfn)
        print(
            f"    {nm:<40} {n:5d} {int(rw['n_typ']):5d} {int(rm['n_typ']):5d} | "
            f"{rm['top30_pct']:5.1f}% {rm['hap_pct']:4.1f}% {oov:4.1f}% {ttr1k:.3f} | "
            f"{rw['pb_wf']:4.2f}/{rw['pb_ws']:4.2f}x {rm['pb_wf']:4.2f}/{rm['pb_ws']:4.2f}x {s6:5.2f}"
        )

    for tag, corp, meta in (
        ("CAST_3GENRE (Lapidario+Macer+Saber)", cast_3g_lap, meta_c1),
        ("ME_3GENRE (Cookery+Pecock+Astrolabe)", me_3g_pec, meta_m1),
    ):
        sec_t = collections.Counter()
        sec_p = collections.Counter()
        for f, ps in corp.items():
            s = meta[f]["section"]
            sec_t[s] += sum(len(ln) for p in ps for ln in p)
            sec_p[s] += len(ps)
        nb = sec_t["BALNEO"]
        nh = sec_t["HERBAL_B"] + sec_t["PHARMA_COSMO"] + sec_t["OTHER"]
        ns = sec_t["STARS"]
        print(f"    Selected {tag}: BALNEO={nb} ({sec_p['BALNEO']}p) | HERBAL+PHARMA={nh} ({sec_p['HERBAL_B']+sec_p['PHARMA_COSMO']+sec_p['OTHER']}p) | STARS={ns} ({sec_p['STARS']}p) | TOT={nb+nh+ns}")

    return cast_3g_lap, meta_c1, me_3g_pec, meta_m1


# ======================================================================================
# PART 2: 4-ALLOGRAPH B2..B3 + EP/PPMI-FIXED 100% LOSSLESS (200/200 RT, ZERO SAT) WHEEL
# ======================================================================================

# Four phonotactic ending quadrants partitioning ENDS_23 for 2-bit local seam polarity & 2D drift
E_QUAD: dict[str, int] = {
    # Q0: -edy / -dy / -ey vowel-bench family (dominant in BALNEO / C1)
    "edy": 0, "eedy": 0, "dy": 0, "ody": 0, "ey": 0, "eey": 0,
    # Q1: -aiin / -in nasal family (dominant in STARS / C0)
    "aiin": 1, "ain": 1, "in": 1, "iin": 1,
    # Q2: -ol / -al / -am / -om liquid-labial family (dominant in C3 / BALNEO-HERBAL)
    "ol": 2, "al": 2, "l": 2, "am": 2, "om": 2, "m": 2,
    # Q3: -ar / -air / -or / -r / -s / -y / '' (dominant in HERBAL / STARS / C2)
    "ar": 3, "air": 3, "or": 3, "r": 3, "s": 3, "y": 3, "": 3,
}
assert set(E_QUAD.keys()) == set(ENDS_23)

# Currier B section-level ending preferences (aligned to real B section E-drift)
SEC_E_TILT: dict[str, dict[int, float]] = {
    "BALNEO":       {0: +1.15, 1: -0.55, 2: +0.50, 3: -0.75},
    "HERBAL_B":     {0: -0.35, 1: -0.15, 2: +0.35, 3: +0.85},
    "PHARMA_COSMO": {0: -0.25, 1: -0.10, 2: +0.35, 3: +0.75},
    "OTHER":        {0: -0.25, 1: -0.10, 2: +0.35, 3: +0.75},
    "STARS":        {0: -0.45, 1: +1.05, 2: -0.55, 3: +0.40},
}

# 1) B1 hybrid paradigm (19 slots = 4 2-allograph pairs + 15 singletons = 23 ENDS_23 per C0..C3)
#    Each of the 4 top B1 pairs pairs a bank-dominant ending with a cross-bank section-shared ending
#    so section/bifolio E-drift lifts E|DIFF_M (S1-S6) without inflating N_eff(>=50) or top-200 PPMI-SVD!
PARADIGM_B1_HYBRID4_SLOTS: dict[int, tuple[tuple[str, ...], ...]] = {
    0: (
        ("aiin", "edy"), ("ain", "ar"), ("ol", "y"), ("air", "al"),
        ("or",), ("ey",), ("eey",), ("dy",), ("in",), ("iin",), ("am",), ("om",),
        ("eedy",), ("ody",), ("s",), ("r",), ("l",), ("m",), ("",),
    ),
    1: (
        ("edy", "aiin"), ("eedy", "y"), ("ey", "ol"), ("dy", "ar"),
        ("eey",), ("ain",), ("air",), ("al",), ("or",), ("ody",), ("in",), ("iin",),
        ("am",), ("om",), ("s",), ("r",), ("l",), ("m",), ("",),
    ),
    2: (
        ("y", "edy"), ("or", "aiin"), ("ar", "ol"), ("ody", "in"),
        ("iin",), ("eedy",), ("ain",), ("ey",), ("eey",), ("al",), ("dy",), ("air",),
        ("am",), ("om",), ("s",), ("r",), ("l",), ("m",), ("",),
    ),
    3: (
        ("ol", "edy"), ("al", "aiin"), ("s", "y"), ("r", "ar"),
        ("om",), ("am",), ("ey",), ("ain",), ("eedy",), ("eey",), ("dy",), ("air",),
        ("or",), ("ody",), ("in",), ("iin",), ("l",), ("m",), ("",),
    ),
}

# 2) B2..B3 (<=5 forms) & B4 (<=5 forms) 4-5 allograph paradigm (5 slots = 5 + 5 + 5 + 4 + 4 = 23)
#    Slot 0 & Slot 1 each keep bank-dominant endings first while spanning all 4 E_QUAD families
#    so N_eff(>=10,>=20) lands cleanly at ~3.8-4.3 (supp 6-9), I(tail;E) ~ 62-68%, and E|DIFF_M S1-S6 rises!
PARADIGM_4ALLO_SLOTS: dict[int, tuple[tuple[str, ...], ...]] = {
    0: (
        ("aiin", "ain", "edy", "ol", "ar"),
        ("air", "al", "y", "eedy", "in"),
        ("or", "ey", "eey", "dy", "iin"),
        ("am", "om", "ody", "s"),
        ("r", "l", "m", ""),
    ),
    1: (
        ("edy", "eedy", "aiin", "ol", "y"),
        ("ey", "eey", "dy", "ain", "ar"),
        ("air", "al", "or", "ody", "in"),
        ("iin", "am", "om", "s"),
        ("r", "l", "m", ""),
    ),
    2: (
        ("y", "ody", "edy", "aiin", "ol"),
        ("or", "ar", "in", "iin", "eedy"),
        ("ain", "ey", "eey", "al", "dy"),
        ("air", "am", "om", "s"),
        ("r", "l", "m", ""),
    ),
    3: (
        ("ol", "al", "edy", "aiin", "ar"),
        ("s", "r", "om", "am", "y"),
        ("ey", "ain", "eedy", "eey", "dy"),
        ("air", "or", "ody", "in"),
        ("iin", "l", "m", ""),
    ),
}

# 3) B2..B3 extra-wide 6-allograph paradigm (4 slots = 6 + 6 + 6 + 5 = 23) used only for 1-form B2..B3 lemmas
PARADIGM_B23_WIDE_SLOTS: dict[int, tuple[tuple[str, ...], ...]] = {
    0: (
        ("aiin", "ain", "air", "ar", "edy", "ol"),
        ("al", "y", "eedy", "or", "ey", "in"),
        ("eey", "dy", "iin", "am", "om", "ody"),
        ("s", "r", "l", "m", ""),
    ),
    1: (
        ("edy", "eedy", "ey", "dy", "aiin", "ol"),
        ("eey", "y", "ain", "air", "ar", "al"),
        ("or", "ody", "in", "iin", "am", "om"),
        ("s", "r", "l", "m", ""),
    ),
    2: (
        ("y", "ody", "or", "ar", "edy", "aiin"),
        ("in", "iin", "ol", "eedy", "ain", "ey"),
        ("eey", "al", "dy", "air", "am", "om"),
        ("s", "r", "l", "m", ""),
    ),
    3: (
        ("ol", "al", "s", "r", "edy", "aiin"),
        ("om", "am", "y", "ar", "ey", "ain"),
        ("eedy", "eey", "dy", "air", "or", "ody"),
        ("in", "iin", "l", "m", ""),
    ),
}


def _build_rev_map(paradigm: dict[int, tuple[tuple[str, ...], ...]], tag: str) -> dict[int, dict[str, int]]:
    rev_all: dict[int, dict[str, int]] = {}
    for c, slots in paradigm.items():
        rev: dict[str, int] = {}
        for si, grp in enumerate(slots):
            for e in grp:
                assert e not in rev, f"Duplicate {e} in {tag} C{c}"
                rev[e] = si
        assert set(rev.keys()) == set(ENDS_23), f"{tag} C{c} does not partition ENDS_23!"
        rev_all[c] = rev
    return rev_all


REV_B1_HYBRID4_MAP = _build_rev_map(PARADIGM_B1_HYBRID4_SLOTS, "B1_HYBRID4")
REV_B23_WIDE_MAP = _build_rev_map(PARADIGM_B23_WIDE_SLOTS, "B23_WIDE")
REV_4ALLO_MAP = _build_rev_map(PARADIGM_4ALLO_SLOTS, "4ALLO")

PARADIGM_BY_MODE: dict[str, dict[int, tuple[tuple[str, ...], ...]]] = {
    "B1": PARADIGM_B1_HYBRID4_SLOTS,
    "W8": PARADIGM_B23_WIDE_SLOTS,
    "A4": PARADIGM_4ALLO_SLOTS,
    "A2": PARADIGM_12_ALLO2_SLOTS,
}
REV_BY_MODE: dict[str, dict[int, dict[str, int]]] = {
    "B1": REV_B1_HYBRID4_MAP,
    "W8": REV_B23_WIDE_MAP,
    "A4": REV_4ALLO_MAP,
    "A2": REV_ALLO2_E_MAP,
}


def build_bifolio_smooth_2d_weights(
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    seed: int = SEED + 4444,
) -> dict[tuple[str, int], tuple[float, float]]:
    """
    2D bifolio-smooth paragraph coordinates (w1, w2) in [0, 1]^2 correlating paragraphs within
    the same folio and across the same bifolio (zero within-folio sharp jump -> Part 1B(E) stays null!).
    """
    w1_map = w22.build_bifolio_smooth_para_weights(corp, meta, seed=seed)
    w2_map = w22.build_bifolio_smooth_para_weights(corp, meta, seed=seed + 1337)
    return {k: (w1_map[k], w2_map[k]) for k in w1_map}


class Unified4AlloB23Wheel:
    """
    100% LOSSLESS (200/200 EXACT RT, ZERO SAT, ZERO LOSSY_ABBREV_BOUND, stateless w-free & E_{t-1}-free read())
    fixing all 3 W27 residual cracks:
      1. 4-8 statelessly reversible E-allographs in B2..B3 (W8 for 1-3 form B2..B3 lemmas, A4 for
         4-5 form B2..B3 & B4 lemmas, A2 for B5/Hapax & >=6 form lemmas) + 4/3/2 hybrid in B1,
         driven by 2-bit E_{t-1} quadrant polarity + 2D section/bifolio smooth E-drift
         -> raises N_eff(>=10,>=20) to ~3.9-4.3 (supp 7-10) and E|DIFF_M (S1-S6) to ~+1.8..+2.5pp
         while keeping Part 1B(E) & Part 1B(P) null and I(M;E) ~ 1,500 mb.
      2. Calibrated EP ~ 230-270, bare_P ~ 49-54%, P=='' head|E ~ +220-250 mb, dH_w7(bg) <= 0.
      3. Non-collocational 2-head B1 routing (restricting multi-head B1 words strictly to B1 words
         with high left-neighbor entropy and max P(w_{t-1}|w) <= max_left_conc, avoiding fixed
         function bigrams like `de la / en el / of the`) -> clears LEFT PPMI-SVD (< +0.010) while
         holding B1xB1 core_Dir ~ +35..+60 mb.
    """

    def __init__(
        self,
        name: str,
        b_by_fol: dict[str, list[list[list[str]]]],
        base_lab: w15.W15PosSplitZeroHomLab,
        source_corp: dict[str, list[list[list[str]]]],
        source_meta: dict[str, dict[str, str]],
        w2d_para_map: dict[tuple[str, int], tuple[float, float]],
        lemma_fn,
        n_b1: int = 29,
        b1_max_forms: int = 11,
        target_b1_tok_frac: float = 0.70,
        n_multi_head: int = 8,
        max_heads_per_w: int = 2,
        max_left_conc: float = 0.22,
        beta_head_seam: float = 0.92,
        alpha_p_seam: float = 1.78,
        alpha_bare_seam: float = 0.50,
        seam_temp: float = 0.82,
        mid_p_temp: float = 0.70,
        bare_boost: float = -0.38,
        lam_sec_e: float = 0.72,
        lam_bif_e: float = 0.95,
        lam_seam_e: float = 0.30,
        bank_rank_decay: float = 0.24,
        b1_slot0_bias: float = 0.45,
        p_clitic_one: float = 0.11,
        seed: int = SEED,
    ) -> None:
        self.name = name
        self.base = base_lab
        self.source_corp = source_corp
        self.source_meta = source_meta
        self.w2d_para_map = w2d_para_map
        self.lemma_fn = lemma_fn
        self.alpha_p_seam = alpha_p_seam
        self.alpha_bare_seam = alpha_bare_seam
        self.seam_temp = seam_temp
        self.mid_p_temp = mid_p_temp
        self.bare_boost = bare_boost
        self.lam_sec_e = lam_sec_e
        self.lam_bif_e = lam_bif_e
        self.lam_seam_e = lam_seam_e
        self.bank_rank_decay = bank_rank_decay
        self.b1_slot0_bias = b1_slot0_bias
        self.beta_head_seam = beta_head_seam
        self.p_clitic_one = p_clitic_one
        self.max_mid_slots = 11
        self.max_b1_slots = 19  # 19 slots in PARADIGM_B1_HYBRID4_SLOTS
        self.default_m_cls = {
            "B": base_lab.bench_cores[0],
            "G": base_lab.gallows_cores[0],
            "O": base_lab.other_cores[0],
        }

        all_words = [w for ps in source_corp.values() for p in ps for ln in p for w in ln]
        wc = collections.Counter(all_words)
        n_tot = len(all_words)

        # Compute left-neighbor concentration max_P(w_{t-1} | w) to avoid deterministic bigrams in multi-head B1
        left_cnts: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        for ps in source_corp.values():
            for p in ps:
                for ln in p:
                    for i in range(1, len(ln)):
                        left_cnts[ln[i]][ln[i - 1]] += 1
        left_max_p: dict[str, float] = {}
        for w, lctr in left_cnts.items():
            tot_l = sum(lctr.values())
            left_max_p[w] = (lctr.most_common(1)[0][1] / max(1, tot_l)) if tot_l > 0 else 1.0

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

        # Strict 1 lemma = 1 M for ALL non-B1 lemmas; assign deterministic paradigm mode per M:
        #   - W8 (6+6+6+5 allographs): 1-form B2..B3 lemmas (ftot >= 15) so single-form stems reach supp 6 / N_eff~4
        #   - A4 (5+5+5+4+4 allographs): remaining B2..B3 lemmas (<= 5 forms) & B4 lemmas (ftot 6..9, <= 5 forms)
        #   - A2 (11x2+1 allographs): B4-low/B5/Hapax (ftot <= 5) OR >= 6-form lemmas
        tail_items_by_c: dict[int, list[tuple[str, list[str]]]] = {0: [], 1: [], 2: [], 3: []}
        mode_counts = collections.Counter()
        for idx, (ftot, lem, grp) in enumerate(rem_blocks):
            bgo = w15.lat_class_matched(lem)
            c = 1 if bgo == "B" else (2 if (bgo == "O" and idx % 3 != 0) else (0 if (bgo == "G" and idx % 4 != 0) else 3))
            nf = len(grp)
            if ftot >= 15 and nf == 1:
                pmode = "W8"
            elif ftot >= 6 and nf <= 5:
                pmode = "A4"
            else:
                pmode = "A2"
            tail_items_by_c[c].append((pmode, list(grp)))
            mode_counts[pmode] += 1

        need_tail = {c: len(tail_items_by_c[c]) for c in range(4)}
        b1_ms, tail_m_by_c = w27.build_safe_m_banks_w27(b_by_fol, n_b1, need_tail)

        self.b1_m_set: set[str] = set(b1_ms)
        self.m_to_pmode: dict[str, str] = {}
        # w -> (m, c, slot_id, bgo)
        self.w2addr: dict[str, tuple[str, int, int, str]] = {}
        self.w2multi_heads: dict[str, list[tuple[str, int, int, str, str]]] = {}
        # (m, slot_id) -> w
        self.addr2w: dict[tuple[str, int], str] = {}

        b1_used_slots: dict[str, int] = {}
        for m, grp in zip(b1_ms, b1_bins):
            c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
            bgo = w14.bg_class_broad(m + "edy")
            self.m_to_pmode[m] = "B1"
            for si, w in enumerate(grp):
                self.w2addr[w] = (m, c, si, bgo)
                self.addr2w[(m, si)] = w
            b1_used_slots[m] = len(grp)

        # Non-collocational statelessly reversible 2-head B1 routing (fixes LEFT PPMI-SVD!)
        if n_multi_head > 0:
            b1_by_head: dict[str, list[str]] = collections.defaultdict(list)
            for m in b1_ms:
                hd = w9.core_head_canon(re.sub(r"e+", "e", m))
                b1_by_head[hd].append(m)
            # Only allow B1 words whose left context is NOT dominated by a fixed collocation
            b1_cands = [
                w for grp in b1_bins for w in grp
                if left_max_p.get(w, 1.0) <= max_left_conc and wc[w] >= 40
            ]
            b1_cands.sort(key=lambda w: (-wc[w], w))
            b1_words_ranked = b1_cands[:n_multi_head]
            pref_heads = [hd for hd in ("ch", "sh", "k", "t", "p", "l", "d") if hd in b1_by_head]
            for w in b1_words_ranked:
                m0, c0, si0, bgo0 = self.w2addr[w]
                hd0 = w9.core_head_canon(re.sub(r"e+", "e", m0))
                opts: list[tuple[str, int, int, str, str]] = [(m0, c0, si0, bgo0, hd0)]
                seen_hd = {hd0}
                for hd in pref_heads:
                    if len(opts) >= max_heads_per_w:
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
                    assert (cand_m, si_alt) not in self.addr2w
                    self.addr2w[(cand_m, si_alt)] = w
                    opts.append((cand_m, c_alt, si_alt, bgo_alt, hd))
                    seen_hd.add(hd)
                if len(opts) >= 2:
                    self.w2multi_heads[w] = opts

        # Bind tail M cores
        for c in range(4):
            for (pmode, grp), m_t in zip(tail_items_by_c[c], tail_m_by_c[c]):
                bgo = w14.bg_class_broad(m_t + "edy")
                self.m_to_pmode[m_t] = pmode
                for si, w in enumerate(grp):
                    self.w2addr[w] = (m_t, c, si, bgo)
                    assert (m_t, si) not in self.addr2w
                    self.addr2w[(m_t, si)] = w

        assert len(self.w2addr) == len(wc), f"{name}: missing words ({len(self.w2addr)} != {len(wc)})"
        self.all_words = all_words
        self.n_b1_m = len(b1_ms)
        self.n_b1_words = sum(len(b) for b in b1_bins)
        self.mode_counts = dict(mode_counts)
        self.n_tot_m = self.n_b1_m + sum(mode_counts.values())

    def _emit_ending(
        self,
        m: str,
        c: int,
        slot_id: int,
        sec: str,
        w2d: tuple[float, float],
        prev_e: str | None,
        rng: random.Random,
    ) -> str:
        pmode = self.m_to_pmode[m]
        grp = PARADIGM_BY_MODE[pmode][c][slot_id]
        if len(grp) == 1:
            return grp[0]

        w1, w2 = w2d
        # 2D quadrant basis on [0,1]^2 centered at (0.5, 0.5)
        dx = 2.0 * (w1 - 0.50)
        dy = 2.0 * (w2 - 0.50)
        q_bif = (dx, -dx, dy, -dy)
        sec_t = SEC_E_TILT.get(sec, SEC_E_TILT["OTHER"])
        prev_q = E_QUAD.get(prev_e, -1) if prev_e is not None else -1

        scores: list[float] = []
        # Keep B1 seam-E gentle (prevents dH_w7(bg) > 0 and top-200 PPMI-SVD inflation) while
        # driving B2..B4 allographs with full 2-bit seam polarity + 2D section/bifolio drift
        seam_w = (0.25 * self.lam_seam_e) if pmode == "B1" else self.lam_seam_e
        for idx, e in enumerate(grp):
            q = E_QUAD[e]
            # Rank prior within bank slot keeps authentic Currier B top1~38-41% & I(tail;E)~65%
            if pmode == "B1" and slot_id == 0 and idx == 0:
                prior = self.b1_slot0_bias
            else:
                prior = -self.bank_rank_decay * idx
            # 2-bit local seam affinity (same quadrant mildly favored, opposite mildly disfavored)
            if prev_q >= 0:
                seam_s = +1.0 if q == prev_q else (-0.45 if (q ^ prev_q) == 1 else 0.0)
            else:
                seam_s = 0.0
            sc = prior + self.lam_sec_e * sec_t[q] + self.lam_bif_e * q_bif[q] + seam_w * seam_s
            scores.append(sc)
        mx = max(scores)
        wts = [math.exp(max(-15.0, s - mx)) for s in scores]
        r = rng.random() * sum(wts)
        acc = 0.0
        for e, wt in zip(grp, wts):
            acc += wt
            if r <= acc:
                return e
        return grp[-1]

    def _choose_clean_p_calibrated(
        self,
        m: str,
        en: str,
        l1_prev: str,
        rng: random.Random,
        allow_qo: bool,
        bgo: str,
    ) -> str:
        is_b1 = m in self.b1_m_set
        m_ref = m if m in self.base.p_logp_by_m else self.default_m_cls[bgo]
        pl = self.base.p_logp_by_me.get((m_ref, en), self.base.p_logp_by_m[m_ref])
        hd = self.base.m_head.get(m_ref, w9.core_head_canon(re.sub(r"e+", "e", m)))
        temp = self.seam_temp if is_b1 else self.mid_p_temp

        scored: list[tuple[float, str]] = []
        for pr in w9.P_POOL_A:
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
            raise AssertionError(f"No safe prefix for m={m} en={en}")
        return pr_pick

    def _pick_addr_for_word(self, w: str, l1_prev: str, rng: random.Random) -> tuple[str, int, int, str]:
        if w not in self.w2multi_heads:
            return self.w2addr[w]
        opts = self.w2multi_heads[w]
        scores = []
        for idx, (m, c, si, bgo, hd) in enumerate(opts):
            pmi_h = self.base.pmi_l1.get((l1_prev, hd), 0.0)
            prior = 0.35 if idx == 0 else 0.0
            scores.append(prior + self.beta_head_seam * pmi_h)
        mx = max(scores)
        wts = [math.exp(max(-15.0, s - mx)) for s in scores]
        r = rng.random() * sum(wts)
        acc = 0.0
        for (m, c, si, bgo, _), wt in zip(opts, wts):
            acc += wt
            if r <= acc:
                return m, c, si, bgo
        m, c, si, bgo, _ = opts[-1]
        return m, c, si, bgo

    def enc_para(
        self,
        raw_lines: list[list[str]],
        c_bits: list[int],
        sec: str,
        w2d: tuple[float, float],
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
                m, c, si, bgo = self._pick_addr_for_word(w, l1_prev, rng)
                en = self._emit_ending(m, c, si, sec, w2d, prev_e, rng)
                pr = self._choose_clean_p_calibrated(m, en, l1_prev, rng, allow_qo=(bgo == "G"), bgo=bgo)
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
        """100% stateless, w-free, section-free, E_{t-1}-free exact decoder."""
        out: list[list[str]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                _, m, en = cached_pme(tok)
                c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
                pmode = self.m_to_pmode[m]
                si = REV_BY_MODE[pmode][c][en]
                row.append(self.addr2w[(m, si)])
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


class W28UnifiedLab:
    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
        lat_prose_corp: dict[str, list[list[list[str]]]],
        cast3g_corp: dict[str, list[list[list[str]]]],
        cast3g_meta: dict[str, dict[str, str]],
        cast_astro_corp: dict[str, list[list[list[str]]]],
        cast_astro_meta: dict[str, dict[str, str]],
        me3g_corp: dict[str, list[list[list[str]]]],
        me3g_meta: dict[str, dict[str, str]],
    ) -> None:
        self.base = w15.W15PosSplitZeroHomLab(b_by_fol, meta_b, lat_by_tr, lat_prose_corp)
        self.cast3g_corp, self.cast3g_meta = cast3g_corp, cast3g_meta
        self.cast_astro_corp, self.cast_astro_meta = cast_astro_corp, cast_astro_meta
        self.me3g_corp, self.me3g_meta = me3g_corp, me3g_meta

        self.w2d_cast3g = build_bifolio_smooth_2d_weights(cast3g_corp, cast3g_meta, seed=SEED + 6100)
        self.w2d_cast_astro = build_bifolio_smooth_2d_weights(cast_astro_corp, cast_astro_meta, seed=SEED + 6200)
        self.w2d_me3g = build_bifolio_smooth_2d_weights(me3g_corp, me3g_meta, seed=SEED + 6300)

        common_kw = dict(
            n_b1=29,
            b1_max_forms=11,
            target_b1_tok_frac=0.70,
            n_multi_head=4,
            max_heads_per_w=2,
            max_left_conc=0.16,
            beta_head_seam=0.55,
            alpha_p_seam=1.88,
            alpha_bare_seam=0.12,
            seam_temp=0.84,
            mid_p_temp=0.70,
            bare_boost=-0.54,
            lam_sec_e=0.88,
            lam_bif_e=0.60,
            lam_seam_e=0.16,
            bank_rank_decay=0.44,
            b1_slot0_bias=0.60,
            p_clitic_one=0.11,
        )

        self.enc1 = Unified4AlloB23Wheel(
            "UNIFIED_4ALLO_B23_CAST3GENRE_LOSSLESS_RT",
            b_by_fol, self.base, cast3g_corp, cast3g_meta, self.w2d_cast3g,
            w27.castilian_lemma_key, seed=SEED + 11, **common_kw,
        )
        self.enc2 = Unified4AlloB23Wheel(
            "UNIFIED_4ALLO_B23_CAST_ASTRO_LOSSLESS_RT",
            b_by_fol, self.base, cast_astro_corp, cast_astro_meta, self.w2d_cast_astro,
            w27.castilian_lemma_key, seed=SEED + 22, **common_kw,
        )
        self.enc3 = Unified4AlloB23Wheel(
            "UNIFIED_4ALLO_B23_ME3GENRE_LOSSLESS_RT",
            b_by_fol, self.base, me3g_corp, me3g_meta, self.w2d_me3g,
            me_lemma_key, seed=SEED + 33, **common_kw,
        )

    def _make_cbits(self, seed: int, n: int, p_one: float) -> list[int]:
        rng = random.Random(seed)
        return [1 if rng.random() < p_one else 0 for _ in range(n)]

    def _shrink_para(self, para_lines: list[list[str]], keep_frac: float) -> list[list[str]]:
        if keep_frac >= 0.999:
            return para_lines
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

        secs = ("BALNEO", "HERBAL_B", "STARS", "PHARMA_COSMO")
        specs = (
            ("UNIFIED_4ALLO_B23_CAST3GENRE_LOSSLESS_RT", self.enc1, 100, "100% LOSSLESS CAST_3GENRE; 4-8 allo E in B2..B4 + EP/PPMI fix"),
            ("UNIFIED_4ALLO_B23_CAST_ASTRO_LOSSLESS_RT", self.enc2, 400, "100% LOSSLESS CAST_ASTRO_3SEC; pure ablation of 4-allo + EP/PPMI fix"),
            ("UNIFIED_4ALLO_B23_ME3GENRE_LOSSLESS_RT", self.enc3, 700, "100% LOSSLESS ME_3GENRE; identical architecture over Middle English"),
        )
        for tag, enc, s_off, note in specs:
            ok, samp = 0, []
            stream = enc.all_words
            cfn = lambda w, e=enc: e.w2addr[w][3]
            for i in range(n_msg):
                w0 = (i * 53) % (len(stream) - n_tok - 1)
                rp = make_para(stream, w0)
                bg_p = self._reorder_bg(rp, cfn, SEED + s_off + i)
                cbs = self._make_cbits(SEED + s_off + 1000 + i, n_tok + 10, p_one=enc.p_clitic_one)
                w2d = (0.05 + 0.90 * ((i % 20) / 19.0), 0.05 + 0.90 * (((i * 7) % 20) / 19.0))
                sec = secs[i % len(secs)]
                ct, used_c = enc.enc_para(bg_p, cbs, sec, w2d, SEED + s_off + 2000 + i)
                if i == 0:
                    samp = [tok for ln in ct for tok in ln]
                for ln in ct:
                    for tok in ln:
                        assert is_canon_a_clean(tok), f"CANON_A leak {tag}: {tok}"
                dp, dcb = enc.dec_para(ct)
                if dp == bg_p and dcb == cbs[:used_c]:
                    ok += 1
            assert ok == n_msg, f"RT failed for {tag}: {ok}/{n_msg}"
            print(f"  {tag:<44}: {ok}/{n_msg} EXACT RT | 0% CANON_A leak | [{note}] | sample={samp[:5]}")

    def generate_corpora(self):
        configs = (
            ("UNIFIED_4ALLO_B23_CAST3GENRE_LOSSLESS_RT", self.enc1, self.cast3g_corp, self.cast3g_meta, self.w2d_cast3g, 0.92, SEED + 10000),
            ("UNIFIED_4ALLO_B23_CAST_ASTRO_LOSSLESS_RT", self.enc2, self.cast_astro_corp, self.cast_astro_meta, self.w2d_cast_astro, 0.85, SEED + 20000),
            ("UNIFIED_4ALLO_B23_ME3GENRE_LOSSLESS_RT", self.enc3, self.me3g_corp, self.me3g_meta, self.w2d_me3g, 0.92, SEED + 30000),
        )
        corps: dict[str, dict[str, list[list[list[str]]]]] = {}
        metas: dict[str, dict[str, dict[str, str]]] = {}
        stats: dict[str, dict[str, object]] = {}

        for nm, enc, src_corp, src_meta, w2d_map, kfrac, sc0 in configs:
            corp_out: dict[str, list[list[list[str]]]] = {}
            sc = sc0
            for fol in sorted(src_corp.keys(), key=w21.fol_codic_key):
                sec = src_meta[fol]["section"]
                f_ps = []
                for pi, raw_p in enumerate(src_corp[fol]):
                    w2d = w2d_map[(fol, pi)]
                    rp = self._shrink_para(raw_p, keep_frac=kfrac)
                    bg = self._reorder_bg(rp, lambda w, e=enc: e.w2addr[w][3], sc + 50000)
                    cb = self._make_cbits(sc + 70000, sum(len(ln) for ln in bg) + 10, p_one=enc.p_clitic_one)
                    ct, _ = enc.enc_para(bg, cb, sec, w2d, sc)
                    f_ps.append(ct)
                    sc += 1
                corp_out[fol] = f_ps
            corps[nm] = corp_out
            metas[nm] = src_meta

            all_ws = [w for ps in corp_out.values() for p in ps for ln in p for w in ln]
            mc = collections.Counter(cached_pme(w)[1] for w in all_ws)
            wc = collections.Counter(all_ws)
            top30_m = 100.0 * sum(v for _, v in mc.most_common(30)) / max(1, len(all_ws))
            hap_m = 100.0 * sum(1 for v in mc.values() if v == 1) / max(1, len(mc))
            clit_pct = 100.0 * sum(1 for w in all_ws if w in CLITIC_SET) / max(1, len(all_ws))
            bare_pct = 100.0 * sum(1 for w in all_ws if cached_pme(w)[0] == "") / max(1, len(all_ws))
            aa_p, aba_p = w12.aa_aba_rates(corp_out)
            w2bg = w14.build_bg_map(corp_out, "broad")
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
    print("=== ASTROLAB LAB W28: CURRIER B HapM=67.5% DISSECTION, 3-GENRE CAST/ME CORPORA & 3 4-ALLOGRAPH-B23 LOSSLESS WHEELS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    it3_corp, it3_meta = w25.build_itamed_3sec_corpus(b_zl, meta_zl)
    cast_astro_corp, cast_astro_meta = w27.build_cast_astro_3sec_corpus(b_zl, meta_zl)

    check_zero_h_artifacts(b_zl, "B_ZL")
    check_zero_h_artifacts(b_it, "B_IT")

    # ==================================================================================
    # PART 1: HapM=67.5% FORENSIC DISSECTION & 3-GENRE COMPACT CORPORA
    # ==================================================================================
    run_part1_1_hapm_dissection(b_zl, meta_zl, b_it, meta_it)
    cast3g_corp, cast3g_meta, me3g_corp, me3g_meta = run_part1_2_three_genre_corpora(
        b_zl, meta_zl, b_it, meta_it, it3_corp, it3_meta, cast_astro_corp, cast_astro_meta
    )
    print(f"  [Part 1 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 STRICTLY 100% LOSSLESS (200/200 RT, ZERO SAT) 4-ALLOGRAPH-B23 WHEELS
    # ==================================================================================
    lab = W28UnifiedLab(
        b_zl, meta_zl, lat_by_tr, lat_prose,
        cast3g_corp, cast3g_meta, cast_astro_corp, cast_astro_meta, me3g_corp, me3g_meta,
    )
    print(
        f"\nPart 2 100% Lossless Banks (0 SAT, 0 LOSSY_ABBREV, 0 sh-split, 0 CLITIC overlap):\n"
        f"  Enc1 (CAST_3GENRE):     {lab.enc1.n_b1_m} B1 ({lab.enc1.n_b1_words}w, {len(lab.enc1.w2multi_heads)} non-colloc 2-hd) + tail {lab.enc1.mode_counts} (tot={lab.enc1.n_tot_m})\n"
        f"  Enc2 (CAST_ASTRO_3SEC): {lab.enc2.n_b1_m} B1 ({lab.enc2.n_b1_words}w, {len(lab.enc2.w2multi_heads)} non-colloc 2-hd) + tail {lab.enc2.mode_counts} (tot={lab.enc2.n_tot_m})\n"
        f"  Enc3 (ME_3GENRE):       {lab.enc3.n_b1_m} B1 ({lab.enc3.n_b1_words}w, {len(lab.enc3.w2multi_heads)} non-colloc 2-hd) + tail {lab.enc3.mode_counts} (tot={lab.enc3.n_tot_m})",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_metas, syn_stats = lab.generate_corpora()
    enc_names = (
        "UNIFIED_4ALLO_B23_CAST3GENRE_LOSSLESS_RT",
        "UNIFIED_4ALLO_B23_CAST_ASTRO_LOSSLESS_RT",
        "UNIFIED_4ALLO_B23_ME3GENRE_LOSSLESS_RT",
    )
    for nm in enc_names:
        check_zero_h_artifacts(syn_models[nm], nm)
        print(f"  Generated {nm:<44}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        (enc_names[0], syn_models[enc_names[0]], syn_metas[enc_names[0]]),
        (enc_names[1], syn_models[enc_names[1]], syn_metas[enc_names[1]]),
        (enc_names[2], syn_models[enc_names[2]], syn_metas[enc_names[2]]),
    )

    print("\n=== PART 2 B1xB1 core_Dir & BANDED M-CAPACITY CHECK FOR THE 3 W28 WHEELS ===", flush=True)
    for nm in enc_names:
        corp = syn_models[nm]
        w26.print_banded_m_capacity_profile(corp, nm)
        all_w = [w for ps in corp.values() for p in ps for ln in p for w in ln]
        pm_l = {w: cached_pme(w) for w in set(all_w)}
        mc_l = collections.Counter(pm_l[w][1] for w in all_w)
        b1_s = {m for m, c in mc_l.items() if c >= 100}
        if len(b1_s) < 10:
            b1_s = {m for m, _ in mc_l.most_common(30)}
        w_inf = {
            w: (pm_l[w][0], pm_l[w][1], re.sub(r"e+", "e", pm_l[w][1]), w9.core_head_canon(re.sub(r"e+", "e", pm_l[w][1])), w9.seam_state_8(w))
            for w in set(all_w)
        }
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
            f"    [B1xB1] {nm:<44} | B1={len(b1_s)} B1xB1={n_b1_p}/{n_all_p} ({100*n_b1_p/max(1,n_all_p):.1f}%) | "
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
            f"  [BANDED] {cname:<44} | Top30M={rm['top30_pct']:5.2f}% TypW={int(rw['n_typ']):5d} TypM={int(rm['n_typ']):4d} "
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
            f"    -> {cname:<44} E|SAME_M={sm_s}% | E|DIFF_M={dm_s}% (S1-S6={obs['DIFF_M_ANY'][0]-obs['DIFF_M_ANY'][5]:+.2f}pp) "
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
                print(f"    -> {cname:<44} [{mode.upper():6s}] BG_raw(1..6)={raw_s} | BG_netCen(1..6)={cen_s}")
        grad_b = w15.positional_bg_gradient(corp, w14.build_bg_map(corp, "broad"))
        grad_s = "/".join(f"{x:.1f}%" for x in grad_b)
        print(
            f"    -> {cname:<44} | dH(P|M-1)={res_s['dh_pm']:+5.1f}mb | AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}% | "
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
        re_ = w27.eval_part1b_axis_fast(corp, meta, pm, vm, v4_wset, axis="E", n_perm=40, seed=SEED + 900 + ci)
        rp = w27.eval_part1b_axis_fast(corp, meta, pm, vm, v4_wset, axis="P", n_perm=40, seed=SEED + 950 + ci)
        print(
            f"    [Part 1B V4_KEEP] {cname:<44}: N={int(re_['n']):4d} | "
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
