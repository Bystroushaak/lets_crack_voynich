#!/usr/bin/env python3
"""
W15: Forensic Class Anatomy of Bench vs Gallows vs Other in Currier B (ZL & IT)
vs Authentic 15th-Century Latin Word Classes (Line-Mean-Centered Lag-1..6
Autocorrelation + Lexical/Topical/Seam Asymmetry), plus 3 Zero-Homophone
Reversible (200/200 RT, ZERO SAT) Two-Class Syntactic/Lexical-Split 15th-c
Latin Encoders on the Complete 19-Metric Currier B Scorecard.
"""

from __future__ import annotations

import collections
import importlib.util
import math
import random
import re
import sys
import time
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

W9_DIR = LAB / "runs" / "neon_astrolab" / "2027-01-01_em_seam_anatomy_and_chain_pme"
if str(W9_DIR) not in sys.path:
    sys.path.insert(0, str(W9_DIR))

import machine as w9

_W12_PATH = LAB / "runs" / "neon_astrolab" / "2027-01-01_residual_anatomy_and_abbrev_latin" / "machine.py"
_w12_spec = importlib.util.spec_from_file_location("w12_mod", str(_W12_PATH))
assert _w12_spec is not None and _w12_spec.loader is not None
w12 = importlib.util.module_from_spec(_w12_spec)
_w12_spec.loader.exec_module(w12)

_W14_PATH = LAB / "runs" / "neon_astrolab" / "2027-01-01_bench_gallows_oscillation_and_narrow_e" / "machine.py"
_w14_spec = importlib.util.spec_from_file_location("w14_mod", str(_W14_PATH))
assert _w14_spec is not None and _w14_spec.loader is not None
w14 = importlib.util.module_from_spec(_w14_spec)
_w14_spec.loader.exec_module(w14)

SEED = 20270101 + 1515
LAGS = (1, 2, 3, 4, 5, 6)

# Authentic folded17 15th-century Latin lexical class inventories
LAT_PREPS_VERBS: frozenset[str] = frozenset({
    "in", "de", "ad", "cum", "per", "es", "ut", "si", "non", "contra", "pro", "sub", "ab",
    "super", "circa", "sine", "post", "propter", "inter", "ante", "apud", "secundum",
    "est", "sunt", "sit", "sint", "esse", "fuit", "fuerit", "fuerint", "ualet", "abet",
    "abent", "abens", "fiat", "fit", "detur", "dicitur", "dicunt", "dicit", "dicimus",
    "accipe", "recipe", "ponatur", "ponitur", "poni", "debet", "debent", "uocant", "uocatur",
    "potest", "possunt", "facit", "fac", "facto", "factum", "faciunt", "facere", "fieri",
    "abere", "dato", "datur", "dantur", "addito", "superponatur", "superposita", "superpone",
    "conficiatur", "seruari", "seruatur", "reperitur", "inuenitur", "nascitur", "confortat",
    "prouocat", "sanat", "misce", "cocue", "bibat", "bibatur", "comedatur", "cocuatur",
    "teratur", "bulliat", "distemperetur", "inungatur", "apponatur", "lauetur", "sumatur",
    "utatur", "curat", "tollit", "purgat", "dissoluit", "reprimit", "restringit", "calefacit",
    "infrigidat", "mollificat", "mundificat", "lenit", "mitigat", "sedat", "prodest", "nocet",
    "solet", "solent", "uidetur", "uidentur", "oportet", "conuenit", "sufficit", "manet",
    "remanet", "crescit", "crescunt", "colligitur", "desiccat", "essiccat", "aperit",
    "claudit", "stringit", "soluit", "educit", "espellit", "inducit", "generat", "producit",
    "consumit", "remouet", "aufert", "impedit", "adiuuat", "iuuat",
})

LAT_CONJ_PRON_ADV: frozenset[str] = frozenset({
    "et", "uel", "aut", "eius", "cuod", "etiam", "alii", "autem", "cue", "cuia", "oc", "sed",
    "cui", "postea", "enim", "bene", "sic", "unde", "tamen", "uero", "idem", "nec", "siue",
    "cuius", "scilicet", "ec", "eam", "inde", "cuasi", "ipsius", "se", "ipsa", "eorum", "eo",
    "alia", "eis", "ita", "magis", "plus", "prius", "cuandocue", "cuedam", "sicut", "ea",
    "parum", "nam", "minus", "ne", "cuam", "cuidam", "alio", "cuo", "tali", "modo", "statim",
    "masime", "precipue", "alicuantulum", "tunc", "nunc", "dum", "ubi", "ibi", "ergo",
    "igitur", "ideo", "itacue", "atcue", "ac", "namcue", "cuocue", "uelut", "tancuam",
    "cuiusdam", "eorundem", "ipsorum", "ipse", "ipsum", "ipsi", "ipsas", "ipsos", "ille",
    "illa", "illud", "illi", "illis", "illius", "illum", "illam", "ic", "is", "ii", "iis",
    "eos", "eas", "eum", "ei", "suo", "sua", "suum", "suis", "suam", "suos", "suas", "sui",
    "nostro", "nostra", "nostrum", "omnibus", "omnis", "omne", "omnia",
})

LAT_FUNC_ALL: frozenset[str] = LAT_PREPS_VERBS | LAT_CONJ_PRON_ADV

LAT_VERB_SUFS: tuple[str, ...] = (
    "atur", "etur", "itur", "antur", "entur", "untur", "erunt",
    "abant", "ebant", "ibant", "are", "ere", "ire", "ari", "eri", "iri",
)

LAT_SHORT_ABBREV: frozenset[str] = frozenset({
    "iii", "iiii", "uii", "uiii", "dragm", "item", "nota", "but", "ana",
    "unc", "uncie", "lib", "libr", "manip", "dr", "gr", "sc", "etc", "cap",
})


def lat_class_ling(w: str) -> str:
    """
    Canonical linguistic 3-class partition of folded17 15th-century Latin:
      - 'B' (LAT_FUNC_VERB): prepositions, conjunctions, pronouns, adverbs, auxiliaries, verbs
      - 'G' (LAT_CONTENT_NOUN): content nouns, adjectives, botanical/medical terms
      - 'O' (LAT_SHORT_PART): ultra-short non-func particles, numerals, abbreviations
    """
    if (len(w) <= 2 and w not in LAT_FUNC_ALL) or w in LAT_SHORT_ABBREV:
        return "O"
    if w in LAT_FUNC_ALL or (len(w) >= 5 and w.endswith(LAT_VERB_SUFS)):
        return "B"
    return "G"


def lat_class_matched(w: str) -> str:
    """
    Currier-B-share-matched (~21% B / ~49% G / ~30% O) disjoint 3-class Latin partition:
      - 'B' (Func/Verb): prepositions, auxiliaries, recipe/conjugated verbs
      - 'G' (Content/Noun): core medical/botanical nouns & adjectives
      - 'O' (Short/Discourse/Misc): coordinating conjunctions, pronouns, adverbs, numerals, abbrevs
    """
    if w in LAT_CONJ_PRON_ADV or w in LAT_SHORT_ABBREV or (len(w) <= 3 and w not in LAT_PREPS_VERBS):
        return "O"
    if w in LAT_PREPS_VERBS or (len(w) >= 5 and w.endswith(LAT_VERB_SUFS)):
        return "B"
    return "G"


def build_authentic_latin_prose_corpus(
    b_by_fol: dict[str, list[list[list[str]]]],
    meta_b: dict[str, dict[str, str]],
    lat_by_tr: dict[str, list[str]],
) -> dict[str, list[list[list[str]]]]:
    """
    Maps authentic running 15th-century Latin prose (Egerton 747, Trotula, De Balneis;
    folded17, natural prose word order preserved inside every paragraph and line)
    onto Currier B's exact 83-folio bifolio/section/paragraph/line geometry.
    """
    sec_words = {
        "BALNEO": lat_by_tr["balneis"] + lat_by_tr["trotula"],
        "HERBAL_B": lat_by_tr["egerton"][:42000],
        "PHARMA_COSMO": lat_by_tr["egerton"][25000:45000],
        "STARS": lat_by_tr["egerton"][42000:] + lat_by_tr["trotula"],
        "OTHER": lat_by_tr["trotula"] + lat_by_tr["egerton"],
    }
    fols_ordered = sorted(
        b_by_fol.keys(),
        key=lambda f: (meta_b[f]["section"], meta_b[f]["bifolio"], meta_b[f]["leaf"], f),
    )
    sec_pos = {k: 0 for k in sec_words}
    out: dict[str, list[list[list[str]]]] = {}
    for fol in fols_ordered:
        sec = meta_b[fol]["section"]
        ws = sec_words[sec]
        nw = len(ws)
        f_ps: list[list[list[str]]] = []
        for p in b_by_fol[fol]:
            lens = [len(ln) for ln in p]
            nt = sum(lens)
            pos = sec_pos[sec]
            if pos + nt > nw:
                pos = 0
            chunk = list(ws[pos : pos + nt])
            sec_pos[sec] = pos + nt
            lines: list[list[str]] = []
            idx = 0
            for L in lens:
                lines.append(chunk[idx : idx + L])
                idx += L
            f_ps.append(lines)
        out[fol] = f_ps
    return out


# ======================================================================================
# PART 1A: RAW & LINE-MEAN-CENTERED LAG-1..6 AUTOCORRELATION (200x WITHIN-LINE NULL)
# ======================================================================================

def extract_class_lines(
    corp: dict[str, list[list[list[str]]]],
    w2cls: dict[str, str],
    body_only: bool = True,
    compressed_bg: bool = False,
) -> list[list[int]]:
    """
    Encodes each line's class sequence as ints: B -> +1, G -> -1, O -> 0.
    """
    enc = {"B": 1, "G": -1, "O": 0}
    lines: list[list[int]] = []
    for fol in sorted(corp):
        for p in corp[fol]:
            for ln in p:
                seq = ln[1:-1] if (body_only and len(ln) > 2) else ([] if body_only else ln)
                if not seq:
                    continue
                cs = [enc[w2cls[w]] for w in seq]
                if compressed_bg:
                    cs = [c for c in cs if c != 0]
                if len(cs) >= 2:
                    lines.append(cs)
    return lines


def compute_lag16_raw_and_centered(
    lines: list[list[int]],
    lags: tuple[int, ...] = LAGS,
) -> dict[int, tuple[float, float, int]]:
    """
    Computes BOTH raw binary correlation r_raw(lag) and within-line demeaned
    (line-mean-centered) correlation r_cent(lag) across lags 1..6.
    """
    bb = [0] * 7
    bg = [0] * 7
    gb = [0] * 7
    gg = [0] * 7
    c_num = [0.0] * 7
    c_d1 = [0.0] * 7
    c_d2 = [0.0] * 7

    for cs in lines:
        L = len(cs)
        s_bg = 0
        n_bg = 0
        for c in cs:
            if c != 0:
                s_bg += c
                n_bg += 1
        if n_bg < 2:
            continue
        mu = s_bg / n_bg
        zs = [0.0 if c == 0 else (c - mu) for c in cs]
        for k in lags:
            if L <= k:
                continue
            lim = L - k
            cn = 0.0
            d1 = 0.0
            d2 = 0.0
            k_bb = k_bg = k_gb = k_gg = 0
            for i in range(lim):
                a = cs[i]
                if a == 0:
                    continue
                b = cs[i + k]
                if b == 0:
                    continue
                if a == 1:
                    if b == 1:
                        k_bb += 1
                    else:
                        k_bg += 1
                else:
                    if b == 1:
                        k_gb += 1
                    else:
                        k_gg += 1
                za = zs[i]
                zb = zs[i + k]
                cn += za * zb
                d1 += za * za
                d2 += zb * zb
            bb[k] += k_bb
            bg[k] += k_bg
            gb[k] += k_gb
            gg[k] += k_gg
            c_num[k] += cn
            c_d1[k] += d1
            c_d2[k] += d2

    out: dict[int, tuple[float, float, int]] = {}
    for k in lags:
        n = bb[k] + bg[k] + gb[k] + gg[k]
        if n < 10:
            out[k] = (0.0, 0.0, n)
            continue
        p1 = (bb[k] + bg[k]) / n
        p2 = (bb[k] + gb[k]) / n
        cov = (bb[k] / n) - p1 * p2
        den = math.sqrt(max(1e-12, p1 * (1.0 - p1) * p2 * (1.0 - p2)))
        r_raw = cov / den
        cden = math.sqrt(max(1e-12, c_d1[k] * c_d2[k]))
        r_cen = c_num[k] / cden if cden > 1e-12 else 0.0
        out[k] = (r_raw, r_cen, n)
    return out


def eval_lag16_with_shuffle_null(
    corp: dict[str, list[list[list[str]]]],
    w2cls: dict[str, str],
    body_only: bool = True,
    compressed_bg: bool = False,
    n_rep: int = 200,
    seed: int = SEED + 10,
) -> dict[int, dict[str, float]]:
    lines = extract_class_lines(corp, w2cls, body_only=body_only, compressed_bg=compressed_bg)
    obs = compute_lag16_raw_and_centered(lines)
    # Keep only lines with n_bg >= 2 (identical filter to compute_lag16_raw_and_centered)
    valid_lines = [cs for cs in lines if sum(1 for c in cs if c != 0) >= 2]
    if not valid_lines:
        return {
            k: {
                "r_raw": 0.0, "sh_raw": 0.0, "net_raw": 0.0,
                "r_cen": 0.0, "sh_cen": 0.0, "net_cen": 0.0,
                "z_cen": 0.0, "p_ext": float(n_rep), "n": 0.0,
            }
            for k in LAGS
        }

    N = len(valid_lines)
    max_L = max(len(cs) for cs in valid_lines)
    arr = np.zeros((N, max_L), dtype=np.int8)
    lens = np.empty(N, dtype=np.int32)
    mu = np.empty(N, dtype=np.float64)
    for i, cs in enumerate(valid_lines):
        L = len(cs)
        lens[i] = L
        arr[i, :L] = cs
        s_bg = sum(c for c in cs if c != 0)
        n_bg = sum(1 for c in cs if c != 0)
        mu[i] = s_bg / n_bg

    col_idx = np.arange(max_L, dtype=np.int32)[None, :]
    pad_mask = col_idx >= lens[:, None]
    rng_np = np.random.default_rng(seed)

    sh_raw: dict[int, list[float]] = {k: [] for k in LAGS}
    sh_cen: dict[int, list[float]] = {k: [] for k in LAGS}
    mu_col = mu[:, None]

    for _ in range(n_rep):
        u = rng_np.random((N, max_L))
        u[pad_mask] = 2.0
        order = np.argsort(u, axis=1)
        sh = np.take_along_axis(arr, order, axis=1)
        nz = sh != 0
        z = np.where(nz, sh - mu_col, 0.0)
        for k in LAGS:
            if max_L <= k:
                sh_raw[k].append(0.0)
                sh_cen[k].append(0.0)
                continue
            a = sh[:, :-k]
            b = sh[:, k:]
            v = nz[:, :-k] & nz[:, k:]
            n = int(v.sum())
            if n < 10:
                sh_raw[k].append(0.0)
                sh_cen[k].append(0.0)
                continue
            a_pos = (a == 1) & v
            b_pos = (b == 1) & v
            bb = int((a_pos & b_pos).sum())
            p1 = float(a_pos.sum()) / n
            p2 = float(b_pos.sum()) / n
            cov = (bb / n) - p1 * p2
            den = math.sqrt(max(1e-12, p1 * (1.0 - p1) * p2 * (1.0 - p2)))
            sh_raw[k].append(cov / den)

            za = z[:, :-k][v]
            zb = z[:, k:][v]
            cden = math.sqrt(max(1e-12, float(np.dot(za, za)) * float(np.dot(zb, zb))))
            sh_cen[k].append(float(np.dot(za, zb)) / cden if cden > 1e-12 else 0.0)

    res: dict[int, dict[str, float]] = {}
    for k in LAGS:
        rr, rc, n = obs[k]
        sr_m = sum(sh_raw[k]) / n_rep
        sc_m = sum(sh_cen[k]) / n_rep
        sc_sd = math.sqrt(max(1e-12, sum((x - sc_m) ** 2 for x in sh_cen[k]) / n_rep))
        net_r = rr - sr_m
        net_c = rc - sc_m
        z_c = net_c / sc_sd
        p_ext = sum(1 for x in sh_cen[k] if abs(x - sc_m) >= abs(net_c))
        res[k] = {
            "r_raw": rr,
            "sh_raw": sr_m,
            "net_raw": net_r,
            "r_cen": rc,
            "sh_cen": sc_m,
            "net_cen": net_c,
            "z_cen": z_c,
            "p_ext": float(p_ext),
            "n": float(n),
        }
    return res


def positional_bg_gradient(
    corp: dict[str, list[list[list[str]]]],
    w2cls: dict[str, str],
) -> list[float]:
    """
    Fraction P(B | B or G) across 5 within-line body position quintiles (0=left .. 4=right).
    """
    b_cnt = [0] * 5
    tot = [0] * 5
    for ps in corp.values():
        for p in ps:
            for ln in p:
                seq = ln[1:-1] if len(ln) > 2 else []
                L = len(seq)
                if L < 5:
                    continue
                for i, w in enumerate(seq):
                    c = w2cls[w]
                    if c in ("B", "G"):
                        q = min(4, (5 * i) // L)
                        tot[q] += 1
                        if c == "B":
                            b_cnt[q] += 1
    return [100.0 * b_cnt[q] / max(1, tot[q]) for q in range(5)]


# ======================================================================================
# PART 1B: PER-CLASS LEXICAL, TOPICAL & SEAM ANATOMY (CURRIER B vs 15th-c LATIN)
# ======================================================================================

def compute_class_spatial_and_paraburst(
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    w2cls: dict[str, str],
    target_cls: str,
    v4_keep: set[str] | None,
    w2m: dict[str, str] | None,
    n_perm_pb: int = 12,
    seed: int = SEED + 77,
) -> dict[str, float]:
    """
    Computes class-restricted within-folio ParaBurst (PB_ex, PB_V4) and 6-level spatial
    scale ladder S1..S6 (normalized to S5=1.000x) for BOTH ALL_W (exact words in class)
    and V4 (V4_KEEP rare/medium cores in class, or non-top-40 words for Latin).
    """
    # Build per-folio, per-para, per-line token lists keeping only target_cls in line body
    # (or all line tokens when line len<=2 -> standard body_only=True to match S1..S6)
    fols = sorted(corp)
    para_records: list[tuple[str, str, str, str, int, list[list[str]]]] = []
    for fol in fols:
        m = meta[fol]
        sec, bif, leaf = m["section"], m["bifolio"], m["leaf"]
        for pi, p in enumerate(corp[fol]):
            lines_c: list[list[str]] = []
            for ln in p:
                seq = ln[1:-1] if len(ln) > 2 else []
                lines_c.append([w for w in seq if w2cls[w] == target_cls])
            para_records.append((fol, sec, bif, leaf, pi, lines_c))

    # For Latin (v4_keep is None), define rare/medium set as non-top-40 words in full corpus
    all_freq = collections.Counter(w for ps in corp.values() for p in ps for ln in p for w in ln)
    top40 = {w for w, _ in all_freq.most_common(40)}

    def v4_key(w: str) -> str | None:
        if v4_keep is not None and w2m is not None:
            mc = w2m[w]
            return mc if mc in v4_keep else None
        return None if w in top40 else w

    # 1. Exact S1..S6 pair counts
    lvl_names = (
        "S1_SAME_PARA_LAG3",
        "S2_SAME_FOL_DIFF_PARA",
        "S3_SAME_LEAF_RV",
        "S4_SAME_BIFOLIO_DIFF_LEAF",
        "S5_DIFF_BIF_SAME_SEC",
        "S6_DIFF_SECTION",
    )
    tot_p = {lv: 0.0 for lv in lvl_names}
    allw_p = {lv: 0.0 for lv in lvl_names}
    v4_p = {lv: 0.0 for lv in lvl_names}

    # S1: same para, line lag >= 3
    for _, _, _, _, _, lines_c in para_records:
        nL = len(lines_c)
        for i in range(nL):
            wi = lines_c[i]
            if not wi:
                continue
            ci = collections.Counter(wi)
            vi = collections.Counter(k for w in wi if (k := v4_key(w)) is not None)
            ni = len(wi)
            for j in range(i + 3, nL):
                wj = lines_c[j]
                if not wj:
                    continue
                tot_p["S1_SAME_PARA_LAG3"] += ni * len(wj)
                cj = collections.Counter(wj)
                for w, ca in ci.items():
                    cb = cj.get(w)
                    if cb:
                        allw_p["S1_SAME_PARA_LAG3"] += ca * cb
                vj = collections.Counter(k for w in wj if (k := v4_key(w)) is not None)
                for k, ca in vi.items():
                    cb = vj.get(k)
                    if cb:
                        v4_p["S1_SAME_PARA_LAG3"] += ca * cb

    # Pre-aggregate per-para word & v4 counters for S2..S6
    p_info = []
    for fol, sec, bif, leaf, pi, lines_c in para_records:
        flat = [w for ln in lines_c for w in ln]
        if not flat:
            continue
        cw = collections.Counter(flat)
        cv = collections.Counter(k for w in flat if (k := v4_key(w)) is not None)
        p_info.append((fol, sec, bif, leaf, len(flat), cw, cv))

    np_ = len(p_info)
    for a in range(np_):
        fa, sa, ba, la, na, cwa, cva = p_info[a]
        for b in range(a + 1, np_):
            fb, sb, bb_, lb, nb, cwb, cvb = p_info[b]
            if fa == fb:
                lv = "S2_SAME_FOL_DIFF_PARA"
            elif la == lb and sa == sb:
                lv = "S3_SAME_LEAF_RV"
            elif ba == bb_ and sa == sb:
                lv = "S4_SAME_BIFOLIO_DIFF_LEAF"
            elif sa == sb:
                lv = "S5_DIFF_BIF_SAME_SEC"
            else:
                lv = "S6_DIFF_SECTION"
            tot_p[lv] += na * nb
            if len(cwa) <= len(cwb):
                s_w = sum(ca * cwb[w] for w, ca in cwa.items() if w in cwb)
            else:
                s_w = sum(cb * cwa[w] for w, cb in cwb.items() if w in cwa)
            allw_p[lv] += s_w
            if cva and cvb:
                if len(cva) <= len(cvb):
                    s_v = sum(ca * cvb[k] for k, ca in cva.items() if k in cvb)
                else:
                    s_v = sum(cb * cva[k] for k, cb in cvb.items() if k in cva)
                v4_p[lv] += s_v

    def norm_ladder(hits: dict[str, float]) -> dict[str, float]:
        r5 = hits["S5_DIFF_BIF_SAME_SEC"] / max(1.0, tot_p["S5_DIFF_BIF_SAME_SEC"])
        if hits["S5_DIFF_BIF_SAME_SEC"] < 15 or r5 <= 1e-12:
            return {lv: float("nan") for lv in lvl_names}
        return {lv: (hits[lv] / max(1.0, tot_p[lv])) / r5 for lv in lvl_names}

    lad_w = norm_ladder(allw_p)
    lad_v4 = norm_ladder(v4_p)

    # 2. Within-folio ParaBurst (same-para pairs vs within-folio para-shuffled null)
    by_fol_paras: dict[str, list[list[str]]] = collections.defaultdict(list)
    for fol, _, _, _, _, lines_c in para_records:
        flat = [w for ln in lines_c for w in ln]
        if flat:
            by_fol_paras[fol].append(flat)

    def same_para_pairs(fol_map: dict[str, list[list[str]]]) -> tuple[float, float]:
        ex = 0.0
        v4 = 0.0
        for ps in fol_map.values():
            if len(ps) < 2:
                continue
            for flat in ps:
                cw = collections.Counter(flat)
                ex += sum(v * (v - 1) / 2.0 for v in cw.values())
                cv = collections.Counter(k for w in flat if (k := v4_key(w)) is not None)
                v4 += sum(v * (v - 1) / 2.0 for v in cv.values())
        return ex, v4

    obs_ex, obs_v4 = same_para_pairs(by_fol_paras)
    rng = random.Random(seed)
    null_ex = 0.0
    null_v4 = 0.0
    for _ in range(n_perm_pb):
        sh_map: dict[str, list[list[str]]] = {}
        for fol, ps in by_fol_paras.items():
            if len(ps) < 2:
                continue
            lens = [len(p) for p in ps]
            bag = [w for p in ps for w in p]
            rng.shuffle(bag)
            out_ps = []
            idx = 0
            for L in lens:
                out_ps.append(bag[idx : idx + L])
                idx += L
            sh_map[fol] = out_ps
        ne, nv = same_para_pairs(sh_map)
        null_ex += ne / n_perm_pb
        null_v4 += nv / n_perm_pb

    pb_ex = obs_ex / max(1.0, null_ex) if null_ex >= 5.0 else float("nan")
    pb_v4 = obs_v4 / max(1.0, null_v4) if null_v4 >= 5.0 else float("nan")

    return {
        "PB_ex": pb_ex,
        "PB_V4": pb_v4,
        "S1_W": lad_w["S1_SAME_PARA_LAG3"],
        "S2_W": lad_w["S2_SAME_FOL_DIFF_PARA"],
        "S3_W": lad_w["S3_SAME_LEAF_RV"],
        "S4_W": lad_w["S4_SAME_BIFOLIO_DIFF_LEAF"],
        "S6_W": lad_w["S6_DIFF_SECTION"],
        "S1_V4": lad_v4["S1_SAME_PARA_LAG3"],
        "S2_V4": lad_v4["S2_SAME_FOL_DIFF_PARA"],
        "S3_V4": lad_v4["S3_SAME_LEAF_RV"],
        "S4_V4": lad_v4["S4_SAME_BIFOLIO_DIFF_LEAF"],
        "S6_V4": lad_v4["S6_DIFF_SECTION"],
    }


def compute_class_seam_metrics(
    corp: dict[str, list[list[list[str]]]],
    w2cls: dict[str, str],
    target_cls: str,
) -> dict[str, float]:
    """
    Computes BWD E|M (dH(E_{t-1} | M_t)), P=='' head|E (dH(head(M_t) | E_{t-1})),
    FWD M|E (dH(M_t | E_{t-1})), and bare_P% strictly on transitions landing on target_cls.
    """
    vocab = {w for ps in corp.values() for p in ps for ln in p for w in ln}
    winfo = {}
    for w in vocab:
        pr, m, _ = w9.canon_pme_split(w, "CANON_A")
        mc = re.sub(r"e+", "e", m)
        winfo[w] = (pr, mc, w9.core_head_canon(mc), w9.seam_state_8(w))

    fol_bwd_em: list[tuple[str, list[tuple[str, str]]]] = []
    fol_fwd_me: list[tuple[str, list[tuple[str, str]]]] = []
    fol_bare_hd: list[tuple[str, list[tuple[str, str]]]] = []
    n_tot = 0
    n_bare = 0
    for fol in sorted(corp):
        p_bwd: list[tuple[str, str]] = []
        p_fwd: list[tuple[str, str]] = []
        p_bhd: list[tuple[str, str]] = []
        for p in corp[fol]:
            for ln in p:
                for i in range(1, len(ln)):
                    w_prev, w_cur = ln[i - 1], ln[i]
                    if w2cls[w_cur] != target_cls:
                        continue
                    pr, mc, hd, _ = winfo[w_cur]
                    e_prev = winfo[w_prev][3]
                    n_tot += 1
                    p_bwd.append((mc, e_prev))
                    p_fwd.append((e_prev, mc))
                    if pr == "":
                        n_bare += 1
                        p_bhd.append((e_prev, hd))
        fol_bwd_em.append((fol, p_bwd))
        fol_fwd_me.append((fol, p_fwd))
        fol_bare_hd.append((fol, p_bhd))

    def safe_gain(pairs: list[tuple[str, list[tuple[str, str]]]]) -> float:
        tot = sum(len(xs) for _, xs in pairs)
        if tot < 100:
            return float("nan")
        r = w9.eval_odd_even_gain_1stage(pairs)
        return float(r.get("dH", float("nan")))

    return {
        "bare_P_pct": 100.0 * n_bare / max(1, n_tot),
        "bwd_em": safe_gain(fol_bwd_em),
        "fwd_me": safe_gain(fol_fwd_me),
        "bare_hd_e": safe_gain(fol_bare_hd),
    }


def report_class_anatomy(
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    w2cls: dict[str, str],
    label: str,
    is_currier: bool = True,
) -> dict[str, dict[str, float]]:
    print(f"\n  --- PART 1B PER-CLASS ANATOMY: {label} ---")
    if is_currier:
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        v4_keep = set(ks["V4_CORE_ONLY"])
        w2m = {w: w9.core_canon(w) for ps in corp.values() for p in ps for ln in p for w in ln}
    else:
        v4_keep = None
        w2m = None

    total_toks = sum(len(ln) for ps in corp.values() for p in ps for ln in p)
    fols = sorted(corp)
    out: dict[str, dict[str, float]] = {}

    for cls, cname in (("B", "Bench/Func"), ("G", "Gall/Cont "), ("O", "Other/Part")):
        ws = [w for fol in fols for p in corp[fol] for ln in p for w in ln if w2cls[w] == cls]
        n = len(ws)
        c = collections.Counter(ws)
        ttrs = [len(set(ws[i : i + 1000])) / 1000.0 for i in range(0, n - 999, 1000)]
        ttr1k = sum(ttrs) / len(ttrs) if ttrs else (len(c) / max(1, n))
        hap = 100.0 * sum(1 for v in c.values() if v == 1) / max(1, len(c))
        odd_v = {w for idx, f in enumerate(fols) if idx % 2 == 1 for p in corp[f] for ln in p for w in ln if w2cls[w] == cls}
        ev_t = [w for idx, f in enumerate(fols) if idx % 2 == 0 for p in corp[f] for ln in p for w in ln if w2cls[w] == cls]
        oov = 100.0 * sum(1 for w in ev_t if w not in odd_v) / max(1, len(ev_t))
        hw = -sum((v / n) * math.log2(v / n) for v in c.values()) if n else 0.0

        if is_currier:
            es = [w9.canon_pme_split(w, "CANON_A")[2] for w in ws]
            ms = [w9.canon_pme_split(w, "CANON_A")[1] for w in ws]
            ce = collections.Counter(es)
            cm = collections.Counter(ms)
            cme = collections.Counter(zip(ms, es))
            n_m = len(cm)
            he = -sum((v / n) * math.log2(v / n) for v in ce.values()) if n else 0.0
            ime = 1000.0 * sum((v / n) * math.log2((v * n) / (cm[m] * ce[e])) for (m, e), v in cme.items()) if n else 0.0
        else:
            ms = [w12.strip_latin_root(w, k=4) for w in ws]
            n_m = len(set(ms))
            he = float("nan")
            ime = float("nan")

        sp = compute_class_spatial_and_paraburst(corp, meta, w2cls, cls, v4_keep, w2m)
        sm = compute_class_seam_metrics(corp, w2cls, cls) if is_currier else {}

        def fmt(x: float, spec: str = ".2f") -> str:
            return "  -- " if math.isnan(x) else format(x, spec)

        he_s = fmt(he, "4.2f")
        ime_s = fmt(ime, "6.1f")
        print(
            f"    {cls} ({cname}): tok={n:5d} ({100.0*n/max(1,total_toks):4.1f}%) | typ={len(c):4d} M={n_m:4d} | "
            f"TTR1k={ttr1k:.3f} Hap={hap:4.1f}% OOV={oov:4.1f}% | H(W)={hw:5.2f} H(E)={he_s} I(M;E)={ime_s}"
        )
        print(
            f"       PB_ex={fmt(sp['PB_ex'], '4.2f')}x PB_V4={fmt(sp['PB_V4'], '4.2f')}x | "
            f"ALL_W S1={fmt(sp['S1_W'])} S2={fmt(sp['S2_W'])} S3={fmt(sp['S3_W'])} S4={fmt(sp['S4_W'])} S6={fmt(sp['S6_W'])} | "
            f"V4/V0 S1={fmt(sp['S1_V4'])} S2={fmt(sp['S2_V4'])} S3={fmt(sp['S3_V4'])} S4={fmt(sp['S4_V4'])} S6={fmt(sp['S6_V4'])}"
        )
        if is_currier:
            print(
                f"       Seam(w_t in {cls}): bare_P={sm['bare_P_pct']:4.1f}% | BWD E|M={fmt(sm['bwd_em'], '+6.1f')}mb | "
                f"P=='' head|E={fmt(sm['bare_hd_e'], '+6.1f')}mb | FWD M|E={fmt(sm['fwd_me'], '+6.1f')}mb"
            )
        out[cls] = {
            "tok_pct": 100.0 * n / max(1, total_toks),
            "types": float(len(c)),
            "M": float(n_m),
            "TTR1k": ttr1k,
            "Hap": hap,
            "OOV": oov,
            "HW": hw,
            "HE": he,
            "IME": ime,
            **sp,
            **sm,
        }
    return out


# ======================================================================================
# PART 2: 3 ZERO-HOMOPHONE, REVERSIBLE (200/200 RT, ZERO SAT) TWO-CLASS POS-SPLIT
#         15th-CENTURY LATIN ENCODERS
# ======================================================================================

class W15PosSplitZeroHomLab:
    """
    3 strictly zero-homophone, 200/200 EXACT RT, ZERO SAT, 0% CANON_A leak encoders
    mapping authentic 15th-century Latin (Egerton 747, Trotula, De Balneis; folded17)
    disjointly onto Currier B's empirical Bench (96 clean cores), Gallows (568 clean
    cores), and Other (297 clean cores) morphological banks:
      1. POS_SPLIT_BG_PROSE_RT (LOSSLESS 200/200 RT on RAW authentic 15th-c Latin prose,
         ZERO homophones): direct 1:1 (M, E) mapping of all 13,130 raw words in natural
         running prose order onto disjoint B/G/O banks + active L1 seam on valid P slots.
      2. POS_SPLIT_BG_ABBREV_2K (LOSSY_ABBREV_BOUND on raw Latin; 200/200 RT on ~1,750
         abbreviated stems + 1-bit K_E=2 E|M, ZERO core homophones): disjoint 3-class
         mapping of running abbreviated prose matching exact empirical B/G/O token shares
         + 1-bit independent 2nd-half-folio E|M + active L1 seam.
      3. POS_SPLIT_BG_BAG_ALT_RT (LOSSY_ABBREV_BOUND on raw Latin; 200/200 RT on ~1,750
         abbreviated stems in alternating [Bench, Gallows] clause-template order within
         each paragraph + 1-bit K_E=2 E|M, ZERO core homophones): preserves exact
         folio/bifolio/paragraph topical stem bags while ordering each paragraph into
         alternating [B, G] pairs with natural Other insertions + active L1 seam.
    """

    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
        lat_prose_corp: dict[str, list[list[list[str]]]],
    ) -> None:
        self.b_by_fol = b_by_fol
        self.meta_b = meta_b
        self.lat_by_tr = lat_by_tr
        self.lat_prose_corp = lat_prose_corp
        self.all_lat_words = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
        self.lat_counts_105k = collections.Counter(self.all_lat_words)

        self._fit_b_tables(b_by_fol)
        self._build_abbreviated_streams()
        self._build_enc1_prose_codebook()
        self._build_enc23_abbrev_codebook()

    def _fit_b_tables(self, b_by_fol: dict[str, list[list[list[str]]]]) -> None:
        p_glob: collections.Counter[str] = collections.Counter()
        e_glob: collections.Counter[str] = collections.Counter()
        p_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        p_by_me: dict[tuple[str, str], collections.Counter[str]] = collections.defaultdict(collections.Counter)
        e_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        m_counts: collections.Counter[str] = collections.Counter()

        fg_c: collections.Counter[str] = collections.Counter()
        s8_fg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        fe_fg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        l1_fg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        s8_tot: collections.Counter[str] = collections.Counter()
        fe_tot: collections.Counter[str] = collections.Counter()
        l1_tot: collections.Counter[str] = collections.Counter()
        fe_to_s8: dict[str, str] = {"START": "START"}
        tot_tr = 0

        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    s8 = fe = l1 = "START"
                    for w in ln:
                        pr, m, en = w9.canon_pme_split(w, "CANON_A")
                        if m:
                            m_counts[m] += 1
                        if pr in w9.P_POOL_A:
                            p_glob[pr] += 1
                            p_by_m[m][pr] += 1
                            if en in w9.CANON_ENDS_STR:
                                p_by_me[(m, en)][pr] += 1
                        if en in w9.CANON_ENDS_STR:
                            e_glob[en] += 1
                            e_by_m[m][en] += 1
                        fg = pr if pr != "" else w9.core_head_canon(m)
                        fg_c[fg] += 1
                        s8_fg[s8][fg] += 1
                        fe_fg[fe][fg] += 1
                        l1_fg[l1][fg] += 1
                        s8_tot[s8] += 1
                        fe_tot[fe] += 1
                        l1_tot[l1] += 1
                        tot_tr += 1
                        s8 = w9.seam_state_8(w)
                        fe = w9.fine_end(w)
                        fe_to_s8[fe] = s8
                        l1 = f"{fe}|{w12.bench_class(w)}"

        self.b_m_counts = m_counts
        p_tot = float(sum(p_glob.values()))
        e_tot = float(sum(e_glob.values()))
        self.p_glob_prob = {pr: (p_glob[pr] + 1.0) / (p_tot + len(w9.P_POOL_A)) for pr in w9.P_POOL_A}
        self.e_glob_prob = {en: (e_glob[en] + 1.0) / (e_tot + len(w9.CANON_ENDS_STR)) for en in w9.CANON_ENDS_STR}

        self.p_logp_by_m: dict[str, dict[str, float]] = {}
        self.p_logp_by_me: dict[tuple[str, str], dict[str, float]] = {}
        self.e_ord_by_m: dict[str, tuple[str, ...]] = {}
        self.m_head: dict[str, str] = {}

        for m in m_counts:
            self.m_head[m] = w9.core_head_canon(m)
            mc_p = p_by_m[m]
            nt_p = float(sum(mc_p.values()))
            pm_prob = {
                pr: (mc_p[pr] + 0.35 * self.p_glob_prob[pr]) / (nt_p + 0.35)
                for pr in w9.P_POOL_A
            }
            self.p_logp_by_m[m] = {pr: math.log(pm_prob[pr]) for pr in w9.P_POOL_A}
            mc_e = e_by_m[m]
            nt_e = float(sum(mc_e.values()))
            ep = {
                en: (mc_e[en] + 0.25 * self.e_glob_prob[en]) / (nt_e + 0.25)
                for en in w9.CANON_ENDS_STR
            }
            self.e_ord_by_m[m] = tuple(
                sorted(w9.CANON_ENDS_STR, key=lambda en: (-ep[en], w9.CANON_ENDS_STR.index(en)))
            )
            for en in w9.CANON_ENDS_STR:
                mc_pe = p_by_me.get((m, en))
                if mc_pe:
                    nt_pe = float(sum(mc_pe.values()))
                    self.p_logp_by_me[(m, en)] = {
                        pr: math.log((mc_pe[pr] + 1.0 * pm_prob[pr]) / (nt_pe + 1.0))
                        for pr in w9.P_POOL_A
                    }

        all_fgs = tuple(fg_c.keys())
        n_fg = max(1, len(all_fgs))
        p_fg = {fg: (fg_c[fg] + 0.5) / (tot_tr + 0.5 * n_fg) for fg in all_fgs}
        p_s8 = {
            st: {fg: (s8_fg[st][fg] + 1.0 * p_fg[fg]) / (float(s8_tot[st]) + 1.0) for fg in all_fgs}
            for st in set(s8_tot.keys()) | {"START"}
        }
        p_fe = {}
        for fe in set(fe_tot.keys()) | {"START"}:
            par = p_s8.get(fe_to_s8.get(fe, "START"), p_fg)
            nt = float(fe_tot[fe])
            p_fe[fe] = {fg: (fe_fg[fe][fg] + 4.0 * par[fg]) / (nt + 4.0) for fg in all_fgs}

        self.pmi_l1: dict[tuple[str, str], float] = {}
        for l1 in set(l1_tot.keys()) | {"START"}:
            fe_p = l1.split("|", 1)[0] if "|" in l1 else "START"
            par = p_fe.get(fe_p, p_fg)
            nt = float(l1_tot[l1])
            for fg in all_fgs:
                p_cond = (l1_fg[l1][fg] + 6.0 * par[fg]) / (nt + 6.0)
                self.pmi_l1[(l1, fg)] = max(-2.8, min(2.8, math.log(p_cond / max(1e-12, p_fg[fg]))))

        clean_all = w9.build_clean_canon_m_pool(b_by_fol, 2000)
        self.real_clean_pool: list[str] = [m for m in clean_all if m in m_counts]
        self.bench_cores: list[str] = [
            m for m in self.real_clean_pool if m.startswith(("ch", "sh")) and not any(g in m for g in "ktpf")
        ]
        self.gallows_cores: list[str] = [
            m for m in self.real_clean_pool if any(g in m for g in "kt")
        ]
        b_set, g_set = set(self.bench_cores), set(self.gallows_cores)
        self.other_cores: list[str] = [
            m for m in self.real_clean_pool if m not in b_set and m not in g_set
        ]
        # Ensure ch, sh lead bench_cores and k, t lead gallows_cores
        for lead, bank in ((["ch", "sh"], self.bench_cores), (["k", "t"], self.gallows_cores)):
            for m in reversed(lead):
                if m in bank:
                    bank.remove(m)
                    bank.insert(0, m)
        assert len(self.bench_cores) >= 96 and len(self.gallows_cores) >= 568 and len(self.other_cores) >= 297

    @staticmethod
    def _bit1_from_lat(w: str) -> int:
        return len(w) % 2

    def _build_abbreviated_streams(self) -> None:
        top40 = {w for w, _ in self.lat_counts_105k.most_common(40)}
        k4_counts = collections.Counter(
            w12.strip_latin_root(w, k=4) for w in self.all_lat_words if w not in top40
        )
        top_k4 = {s for s, _ in k4_counts.most_common(1350)}

        def abbr_tok(w: str) -> str:
            if w in top40:
                return w
            s4 = w12.strip_latin_root(w, k=4)
            return s4 if s4 in top_k4 else ("3_" + w12.strip_latin_root(w, k=3))

        self.abbr_tok = abbr_tok
        # Assign each abbreviated stem to a SINGLE deterministic matched class (majority raw class)
        stem_cls_votes: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        for w, cnt in self.lat_counts_105k.items():
            stem_cls_votes[abbr_tok(w)][lat_class_matched(w)] += cnt
        self.abbr_stem_cls: dict[str, str] = {
            st: vc.most_common(1)[0][0] for st, vc in stem_cls_votes.items()
        }
        self.abbrev_all_stream = [abbr_tok(w) for w in self.all_lat_words]
        self.abbr_counts_105k = collections.Counter(self.abbrev_all_stream)

        # Build aligned abbreviated prose + opposite-half-section 1-bit Stream 2
        sec_words = {
            "BALNEO": self.lat_by_tr["balneis"] + self.lat_by_tr["trotula"],
            "HERBAL_B": self.lat_by_tr["egerton"][:42000],
            "PHARMA_COSMO": self.lat_by_tr["egerton"][25000:45000],
            "STARS": self.lat_by_tr["egerton"][42000:] + self.lat_by_tr["trotula"],
            "OTHER": self.lat_by_tr["trotula"] + self.lat_by_tr["egerton"],
        }
        fols_ordered = sorted(
            self.b_by_fol.keys(),
            key=lambda f: (self.meta_b[f]["section"], self.meta_b[f]["bifolio"], self.meta_b[f]["leaf"], f),
        )
        sec_pos = {k: 0 for k in sec_words}
        self.abbr_prose_by_fol: dict[str, list[list[list[str]]]] = {}
        self.bit2_by_fol: dict[str, list[list[int]]] = {}
        abbr_23k: list[str] = []

        for fol in fols_ordered:
            sec = self.meta_b[fol]["section"]
            ws = sec_words[sec]
            nw = len(ws)
            f_ap, f_b2 = [], []
            for p_raw in self.lat_prose_corp[fol]:
                nt = sum(len(ln) for ln in p_raw)
                pos = sec_pos[sec]
                if pos + nt > nw:
                    pos = 0
                sec_pos[sec] = pos + nt
                m_start = (pos + nw // 2) % nw
                s2_ws = [ws[(m_start + k) % nw] for k in range(nt + 64)]
                f_b2.append([self._bit1_from_lat(w) for w in s2_ws])
                ap_lines = [[abbr_tok(w) for w in ln] for ln in p_raw]
                abbr_23k.extend(st for ln in ap_lines for st in ln)
                f_ap.append(ap_lines)
            self.abbr_prose_by_fol[fol] = f_ap
            self.bit2_by_fol[fol] = f_b2
        self.abbr_types_23k = len(set(abbr_23k))

    def _pack_disjoint_bank_1to1(
        self,
        words: list[str],
        cores: list[str],
        head_cores_n: int,
        head_slots_per_core: int,
    ) -> tuple[dict[str, tuple[str, str]], dict[tuple[str, str], str]]:
        """
        Deterministic 1-to-1 ZERO-homophone mapping of words -> unique (M, E) slots inside
        a single disjoint Currier B core bank, filling empirical top E|M ranks first.
        """
        w2me: dict[str, tuple[str, str]] = {}
        me2w: dict[tuple[str, str], str] = {}
        idx = 0
        # Populate lead cores (e.g. ch/sh or k/t) across top empirical E|M ranks
        for e_rank in range(head_slots_per_core):
            for ci in range(min(head_cores_n, len(cores))):
                if idx >= len(words):
                    break
                m = cores[ci]
                en = self.e_ord_by_m[m][e_rank]
                w = words[idx]
                w2me[w] = (m, en)
                me2w[(m, en)] = w
                idx += 1
        # Fill remaining bank cores round-robin by E|M rank so frequent words take top E
        rem_cores = cores[head_cores_n:]
        n_end = len(w9.CANON_ENDS_STR)
        for e_rank in range(n_end):
            for m in rem_cores:
                if idx >= len(words):
                    break
                en = self.e_ord_by_m[m][e_rank]
                w = words[idx]
                w2me[w] = (m, en)
                me2w[(m, en)] = w
                idx += 1
        # Overflow into remaining E ranks of head cores if needed
        for e_rank in range(head_slots_per_core, n_end):
            for ci in range(min(head_cores_n, len(cores))):
                if idx >= len(words):
                    break
                m = cores[ci]
                en = self.e_ord_by_m[m][e_rank]
                w = words[idx]
                w2me[w] = (m, en)
                me2w[(m, en)] = w
                idx += 1
        assert idx == len(words), f"Bank overflow: {idx} < {len(words)} (cores={len(cores)})"
        return w2me, me2w

    def _build_enc1_prose_codebook(self) -> None:
        """
        Encoder 1 (POS_SPLIT_BG_PROSE_RT): LOSSLESS 1:1 (M, E) mapping of ALL 13,130 raw
        authentic 15th-century Latin words onto disjoint Bench (LAT_FUNC_VERB),
        Gallows (LAT_CONTENT_NOUN), and Other (LAT_SHORT_PART) banks. ZERO homophones.
        """
        by_cls: dict[str, list[str]] = {"B": [], "G": [], "O": []}
        for w, _ in self.lat_counts_105k.most_common():
            by_cls[lat_class_ling(w)].append(w)

        b_w2me, b_me2w = self._pack_disjoint_bank_1to1(by_cls["B"], self.bench_cores, 2, 6)
        g_w2me, g_me2w = self._pack_disjoint_bank_1to1(by_cls["G"], self.gallows_cores, 2, 12)
        o_w2me, o_me2w = self._pack_disjoint_bank_1to1(by_cls["O"], self.other_cores, 0, 0)

        self.e1_w2me = {**b_w2me, **g_w2me, **o_w2me}
        self.e1_me2w = {**b_me2w, **g_me2w, **o_me2w}
        assert len(self.e1_w2me) == len(self.lat_counts_105k)
        assert len(self.e1_me2w) == len(self.lat_counts_105k)

    def _pack_disjoint_bank_2bit(
        self,
        stems: list[str],
        cores: list[str],
        head_cores_n: int,
        head_slots_per_core: int,
    ) -> tuple[dict[str, tuple[str, int, int]], dict[tuple[str, int], str]]:
        """
        Deterministic ZERO-core-homophone mapping of abbreviated stems -> unique (M, slot, stride)
        with exact 1-bit K_E=2 independent E|M per stem (e_idx = slot + stride * bit < 22).
        """
        n_end = len(w9.CANON_ENDS_STR)
        max_slots = n_end // 2  # 11 stems/core max with K_E=2
        c_list: dict[str, list[str]] = {m: [] for m in cores}
        idx = 0
        for _ in range(head_slots_per_core):
            for ci in range(min(head_cores_n, len(cores))):
                if idx < len(stems):
                    c_list[cores[ci]].append(stems[idx])
                    idx += 1
        rem_cores = cores[head_cores_n:]
        # Assign remaining stems round-robin across remaining cores
        r_i = 0
        while idx < len(stems):
            m = rem_cores[r_i % len(rem_cores)]
            assert len(c_list[m]) < max_slots, f"2-bit bank overflow on {m}"
            c_list[m].append(stems[idx])
            idx += 1
            r_i += 1

        s2ms: dict[str, tuple[str, int, int]] = {}
        ms2s: dict[tuple[str, int], str] = {}
        self.e23_core_stride: dict[str, int] = getattr(self, "e23_core_stride", {})
        for m, slist in c_list.items():
            if not slist:
                continue
            stride = len(slist)
            assert stride * 2 <= n_end
            self.e23_core_stride[m] = stride
            for slot, st in enumerate(slist):
                s2ms[st] = (m, slot, stride)
                ms2s[(m, slot)] = st
        return s2ms, ms2s

    def _build_enc23_abbrev_codebook(self) -> None:
        """
        Shared ZERO-core-homophone codebook for Enc2 (POS_SPLIT_BG_ABBREV_2K) and Enc3
        (POS_SPLIT_BG_BAG_ALT_RT): disjoint 3-class mapping of all abbreviated stems
        matching Currier B's empirical B/G/O token shares + 1-bit K_E=2 independent E|M.
        """
        self.e23_core_stride = {}
        by_cls: dict[str, list[str]] = {"B": [], "G": [], "O": []}
        for st, _ in self.abbr_counts_105k.most_common():
            by_cls[self.abbr_stem_cls[st]].append(st)

        b_s2, b_m2 = self._pack_disjoint_bank_2bit(by_cls["B"], self.bench_cores, 2, 4)
        g_s2, g_m2 = self._pack_disjoint_bank_2bit(by_cls["G"], self.gallows_cores, 2, 6)
        o_s2, o_m2 = self._pack_disjoint_bank_2bit(by_cls["O"], self.other_cores, 0, 0)

        self.e23_s2ms = {**b_s2, **g_s2, **o_s2}
        self.e23_ms2s = {**b_m2, **g_m2, **o_m2}
        self.e23_bank_sizes = {k: len(v) for k, v in by_cls.items()}
        assert len(self.e23_s2ms) == len(self.abbr_counts_105k)

    def _choose_p_l1_seam(
        self,
        m: str,
        en: str,
        l1_prev: str,
        rng: random.Random,
        allow_qo: bool = True,
        alpha_seam: float = 2.0,
        temp: float = 0.72,
    ) -> str:
        pl = self.p_logp_by_me.get((m, en), self.p_logp_by_m[m])
        hd = self.m_head[m]
        scored: list[tuple[float, str]] = []
        for pr in w9.P_POOL_A:
            if not allow_qo and pr == "qo":
                continue
            fg = pr if pr != "" else hd
            sc = pl[pr] + alpha_seam * self.pmi_l1.get((l1_prev, fg), 0.0)
            scored.append((sc, pr))
        max_sc = max(sc for sc, _ in scored)
        wts = [math.exp(max(-20.0, (sc - max_sc) / temp)) for sc, _ in scored]
        r = rng.random() * sum(wts)
        acc = 0.0
        for (_, pr), wt in zip(scored, wts):
            acc += wt
            if r <= acc:
                return pr
        return scored[-1][1]

    # --- Encoder 1: POS_SPLIT_BG_PROSE_RT ---
    def enc_prose(self, raw_para_lines: list[list[str]], seed: int) -> list[list[str]]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        for ln in raw_para_lines:
            row: list[str] = []
            l1_prev = "START"
            for w in ln:
                m, en = self.e1_w2me[w]
                allow_qo = lat_class_ling(w) == "G"
                pr = self._choose_p_l1_seam(m, en, l1_prev, rng, allow_qo=allow_qo)
                tok = pr + m + en
                row.append(tok)
                l1_prev = f"{w9.fine_end(tok)}|{w12.bench_class(tok)}"
            out.append(row)
        return out

    def dec_prose(self, para_lines: list[list[str]]) -> list[list[str]]:
        out: list[list[str]] = []
        for ln in para_lines:
            row: list[str] = []
            for tok in ln:
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                row.append(self.e1_me2w[(m, en)])
            out.append(row)
        return out

    # --- Encoder 2 & 3 shared core encoder/decoder ---
    def enc_abbrev_lines(
        self,
        abbr_para_lines: list[list[str]],
        bits2: list[int],
        seed: int,
    ) -> list[list[str]]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        bi = 0
        nb = len(bits2)
        for ln in abbr_para_lines:
            row: list[str] = []
            l1_prev = "START"
            for st in ln:
                bit = bits2[bi % nb]
                bi += 1
                m, slot, stride = self.e23_s2ms[st]
                en = self.e_ord_by_m[m][slot + stride * bit]
                allow_qo = self.abbr_stem_cls[st] == "G"
                pr = self._choose_p_l1_seam(m, en, l1_prev, rng, allow_qo=allow_qo)
                tok = pr + m + en
                row.append(tok)
                l1_prev = f"{w9.fine_end(tok)}|{w12.bench_class(tok)}"
            out.append(row)
        return out

    def dec_abbrev_lines(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[int]]:
        out: list[list[str]] = []
        bits_out: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            for tok in ln:
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                e_idx = self.e_ord_by_m[m].index(en)
                stride = self.e23_core_stride[m]
                slot = e_idx % stride
                bit = e_idx // stride
                row.append(self.e23_ms2s[(m, slot)])
                bits_out.append(bit)
            out.append(row)
        return out, bits_out

    def reorder_para_alternating_bag(
        self,
        abbr_para_lines: list[list[str]],
        seed: int,
        p_alt: float = 0.70,
    ) -> list[list[str]]:
        """
        Preserves the EXACT paragraph multiset of abbreviated stems while ordering each
        line into alternating [Bench (Func/Verb), Gallows (Content/Noun)] clause-template
        slots (with alternation fidelity p_alt=0.70 calibrated to Currier B's empirical
        |BG_r| ~ 0.15 oscillation amplitude) and natural Other (Short/Discourse) insertions.
        """
        rng = random.Random(seed)
        pool_b: list[str] = []
        pool_g: list[str] = []
        pool_o: list[str] = []
        for ln in abbr_para_lines:
            for st in ln:
                c = self.abbr_stem_cls[st]
                if c == "B":
                    pool_b.append(st)
                elif c == "G":
                    pool_g.append(st)
                else:
                    pool_o.append(st)
        rng.shuffle(pool_b)
        rng.shuffle(pool_g)
        rng.shuffle(pool_o)

        out: list[list[str]] = []
        for ln in abbr_para_lines:
            L = len(ln)
            row: list[str] = []
            phase = rng.randint(0, 1)
            for pos in range(L):
                nb, ng, no = len(pool_b), len(pool_g), len(pool_o)
                rem = nb + ng + no
                if no > 0 and (nb + ng == 0 or rng.random() < (no / rem)):
                    row.append(pool_o.pop())
                else:
                    if rng.random() < p_alt:
                        want_b = ((pos + phase) % 2 == 0)
                    else:
                        want_b = rng.random() < (nb / max(1, nb + ng))
                    if want_b:
                        if nb > 0:
                            row.append(pool_b.pop())
                        elif ng > 0:
                            row.append(pool_g.pop())
                        else:
                            row.append(pool_o.pop())
                    else:
                        if ng > 0:
                            row.append(pool_g.pop())
                        elif nb > 0:
                            row.append(pool_b.pop())
                        else:
                            row.append(pool_o.pop())
            out.append(row)
        assert not pool_b and not pool_g and not pool_o
        orig_c = collections.Counter(st for ln in abbr_para_lines for st in ln)
        new_c = collections.Counter(st for ln in out for st in ln)
        assert orig_c == new_c
        return out

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2 ROUND-TRIP VERIFICATION (200/200 SAMPLES EACH, ZERO HOMOPHONES, 0% CANON_A LEAK) ===")
        line_shape = [8, 9, 7, 8, 6]
        n_tok = sum(line_shape)

        def make_para(stream: list[str], w0: int) -> list[list[str]]:
            chunk = stream[w0 : w0 + n_tok]
            para, pos = [], 0
            for L in line_shape:
                para.append(chunk[pos : pos + L])
                pos += L
            return para

        raw_msgs = [
            make_para(self.all_lat_words, (i * 53) % (len(self.all_lat_words) - n_tok - 1))
            for i in range(n_msg)
        ]
        abbr_msgs = [
            make_para(self.abbrev_all_stream, (i * 53) % (len(self.abbrev_all_stream) - n_tok - 1))
            for i in range(n_msg)
        ]
        bits_msgs = [
            [self._bit1_from_lat(self.all_lat_words[(i * 71 + k) % len(self.all_lat_words)]) for k in range(n_tok)]
            for i in range(n_msg)
        ]

        # Enc1: POS_SPLIT_BG_PROSE_RT (LOSSLESS RAW LATIN)
        ok1 = 0
        s1: list[str] = []
        for i, p in enumerate(raw_msgs):
            ct = self.enc_prose(p, SEED + 100 + i)
            if i == 0:
                s1 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                    assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak E1: {tok}"
            if self.dec_prose(ct) == p:
                ok1 += 1
        assert ok1 == n_msg
        print(
            f"  {'POS_SPLIT_BG_PROSE_RT':<28}: {ok1}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSLESS RAW 15th-c Latin prose, 0 homophones] | sample={s1[:5]}"
        )

        # Enc2: POS_SPLIT_BG_ABBREV_2K (LOSSY_ABBREV_BOUND on raw; 200/200 RT on abbrev + 1-bit E)
        ok2 = 0
        s2: list[str] = []
        for i, (p, bs) in enumerate(zip(abbr_msgs, bits_msgs)):
            ct = self.enc_abbrev_lines(p, bs, SEED + 200 + i)
            if i == 0:
                s2 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                    assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak E2: {tok}"
            dp, db = self.dec_abbrev_lines(ct)
            if dp == p and db == bs:
                ok2 += 1
        assert ok2 == n_msg
        print(
            f"  {'POS_SPLIT_BG_ABBREV_2K':<28}: {ok2}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND on raw; RT on ~1,750 stems + 1-bit E, 0 homophones] | sample={s2[:5]}"
        )

        # Enc3: POS_SPLIT_BG_BAG_ALT_RT (LOSSY_ABBREV_BOUND on raw; 200/200 RT on alternating-bag stems + 1-bit E)
        ok3 = 0
        s3: list[str] = []
        for i, (p, bs) in enumerate(zip(abbr_msgs, bits_msgs)):
            alt_p = self.reorder_para_alternating_bag(p, SEED + 300 + i)
            ct = self.enc_abbrev_lines(alt_p, bs, SEED + 400 + i)
            if i == 0:
                s3 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                    assert pr + m + en == w9.unpack_bench_state(tok), f"CANON_A leak E3: {tok}"
            dp, db = self.dec_abbrev_lines(ct)
            if dp == alt_p and db == bs:
                ok3 += 1
        assert ok3 == n_msg
        print(
            f"  {'POS_SPLIT_BG_BAG_ALT_RT':<28}: {ok3}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND on raw; RT on alt-[B,G] para stems + 1-bit E, 0 homophones] | sample={s3[:5]}"
        )

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, float]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "POS_SPLIT_BG_PROSE_RT": {},
            "POS_SPLIT_BG_ABBREV_2K": {},
            "POS_SPLIT_BG_BAG_ALT_RT": {},
        }
        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.b_by_fol):
            f1, f2, f3 = [], [], []
            for pi in range(len(self.b_by_fol[fol])):
                rp = self.lat_prose_corp[fol][pi]
                ap = self.abbr_prose_by_fol[fol][pi]
                b2 = self.bit2_by_fol[fol][pi]
                alt_ap = self.reorder_para_alternating_bag(ap, sc3 + 50000)

                f1.append(self.enc_prose(rp, sc1))
                f2.append(self.enc_abbrev_lines(ap, b2, sc2))
                f3.append(self.enc_abbrev_lines(alt_ap, b2, sc3))
                sc1 += 1
                sc2 += 1
                sc3 += 1
            corps["POS_SPLIT_BG_PROSE_RT"][fol] = f1
            corps["POS_SPLIT_BG_ABBREV_2K"][fol] = f2
            corps["POS_SPLIT_BG_BAG_ALT_RT"][fol] = f3

        stats: dict[str, dict[str, float]] = {}
        for nm, corp in corps.items():
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {w9.core_canon(w) for w in all_ws}
            bare_pct = 100.0 * sum(1 for w in all_ws if w9.canon_pme_split(w, "CANON_A")[0] == "") / max(1, len(all_ws))
            aa_p, aba_p = w12.aa_aba_rates(corp)
            w2bg_b = w14.build_bg_map(corp, "broad")
            cnt_b = collections.Counter(w2bg_b[w] for w in all_ws)
            tot = max(1, len(all_ws))
            stats[nm] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_cores": len(all_ms),
                "bare_P_pct": round(bare_pct, 1),
                "B_pct": round(100.0 * cnt_b["B"] / tot, 1),
                "G_pct": round(100.0 * cnt_b["G"] / tot, 1),
                "O_pct": round(100.0 * cnt_b["O"] / tot, 1),
                "AA_pct": round(aa_p, 2),
                "ABA_pct": round(aba_p, 2),
            }
        return corps, stats


def print_lag16_block(
    label: str,
    corp: dict[str, list[list[list[str]]]],
    w2cls: dict[str, str],
    n_rep: int = 200,
    seed: int = SEED + 10,
) -> None:
    grad = positional_bg_gradient(corp, w2cls)
    grad_s = "/".join(f"{x:.1f}%" for x in grad)
    print(f"\n  [{label}] P(B|B/G) body quintiles L->R: {grad_s}")
    for sc_lbl, comp in (("BODY_ONLY   ", False), ("BODY_BG_COMP", True)):
        res = eval_lag16_with_shuffle_null(
            corp, w2cls, body_only=True, compressed_bg=comp, n_rep=n_rep, seed=seed + (100 if comp else 0)
        )
        print(f"    {sc_lbl} ({n_rep}x within-line shuffle null):")
        for k in LAGS:
            r = res[k]
            print(
                f"      L{k}: raw={r['r_raw']:+.4f} (sh={r['sh_raw']:+.4f} net={r['net_raw']:+.4f}) | "
                f"cen={r['r_cen']:+.4f} (sh={r['sh_cen']:+.4f} netCen={r['net_cen']:+.4f}, "
                f"z={r['z_cen']:+5.2f}, p={int(r['p_ext']):3d}/{n_rep}) | n={int(r['n'])}"
            )


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W15: BENCH/GALLOWS CLASS ANATOMY & ZERO-HOMOPHONE POS-SPLIT LATIN ENCODERS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_all = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
    lat_prose = build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    print(
        f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, "
        f"authentic 15th-c Latin={len(lat_all)} words (23k prose slice={sum(len(ln) for ps in lat_prose.values() for p in ps for ln in p)})",
        flush=True,
    )

    # ==================================================================================
    # PART 1A: RAW & LINE-MEAN-CENTERED LAG-1..6 AUTOCORRELATION (200x NULL)
    # ==================================================================================
    print("\n=== PART 1A: RAW & LINE-MEAN-CENTERED LAG-1..6 AUTOCORRELATION (CURRIER B vs 15th-c LATIN) ===", flush=True)
    w2bg_zl_s = w14.build_bg_map(b_zl, "strict")
    w2bg_zl_b = w14.build_bg_map(b_zl, "broad")
    w2bg_it_s = w14.build_bg_map(b_it, "strict")
    w2bg_it_b = w14.build_bg_map(b_it, "broad")
    lat_vocab = {w for ps in lat_prose.values() for p in ps for ln in p for w in ln}
    w2lat_ling = {w: lat_class_ling(w) for w in lat_vocab}
    w2lat_match = {w: lat_class_matched(w) for w in lat_vocab}

    print_lag16_block("CURRIER B ZL — STRICT (ch/sh vs k/t/qo)", b_zl, w2bg_zl_s, n_rep=200, seed=SEED + 10)
    print_lag16_block("CURRIER B IT — STRICT (ch/sh vs k/t/qo)", b_it, w2bg_it_s, n_rep=200, seed=SEED + 20)
    print_lag16_block("CURRIER B ZL — BROAD (all Bench vs all Gallows)", b_zl, w2bg_zl_b, n_rep=200, seed=SEED + 30)
    print_lag16_block("CURRIER B IT — BROAD (all Bench vs all Gallows)", b_it, w2bg_it_b, n_rep=200, seed=SEED + 40)
    print_lag16_block("LATIN 15th-c PROSE — LAT_LING (Func/Verb vs Content/Noun)", lat_prose, w2lat_ling, n_rep=200, seed=SEED + 50)
    print_lag16_block("LATIN 15th-c PROSE — LAT_MATCHED (21% Func/Verb vs 49% Content)", lat_prose, w2lat_match, n_rep=200, seed=SEED + 60)
    print(f"  [Part 1A finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 1B: DIRECT LEXICAL, TOPICAL & SEAM ASYMMETRY (BENCH vs GALLOWS vs OTHER vs LATIN)
    # ==================================================================================
    print("\n=== PART 1B: LEXICAL, TOPICAL & SEAM ANATOMY (BENCH vs GALLOWS vs OTHER vs 15th-c LATIN) ===", flush=True)
    report_class_anatomy(b_zl, meta_zl, w2bg_zl_s, "CURRIER B ZL (STRICT: ch/sh vs k/t/qo vs Other)", is_currier=True)
    report_class_anatomy(b_it, meta_it, w2bg_it_s, "CURRIER B IT (STRICT: ch/sh vs k/t/qo vs Other)", is_currier=True)
    report_class_anatomy(b_zl, meta_zl, w2bg_zl_b, "CURRIER B ZL (BROAD: all Bench vs all Gallows vs Other)", is_currier=True)
    report_class_anatomy(b_it, meta_it, w2bg_it_b, "CURRIER B IT (BROAD: all Bench vs all Gallows vs Other)", is_currier=True)
    report_class_anatomy(lat_prose, meta_zl, w2lat_ling, "LATIN 15th-c PROSE (LAT_LING: Func/Verb vs Content vs Short)", is_currier=False)
    report_class_anatomy(lat_prose, meta_zl, w2lat_match, "LATIN 15th-c PROSE (LAT_MATCHED: 21% Func/Verb vs 49% Content vs 30% Short)", is_currier=False)
    print(f"  [Part 1B finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 ZERO-HOMOPHONE REVERSIBLE TWO-CLASS POS-SPLIT 15th-c LATIN ENCODERS
    # ==================================================================================
    lab = W15PosSplitZeroHomLab(b_zl, meta_zl, lat_by_tr, lat_prose)
    print(
        f"\nPart 2 Zero-Homophone Inventories & Disjoint Banks:\n"
        f"  Clean real B cores={len(lab.real_clean_pool)} (Bench={len(lab.bench_cores)}, "
        f"Gallows={len(lab.gallows_cores)}, Other={len(lab.other_cores)})\n"
        f"  Enc1 RAW 105k types={len(lab.e1_w2me)} (0 homophones) | "
        f"Enc2/3 ABBREV 105k stems={len(lab.e23_s2ms)} (23k={lab.abbr_types_23k}, banks={lab.e23_bank_sizes}, K_E=2, 0 homophones)",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in ("POS_SPLIT_BG_PROSE_RT", "POS_SPLIT_BG_ABBREV_2K", "POS_SPLIT_BG_BAG_ALT_RT"):
        print(f"  Generated {nm:<26}: {syn_stats[nm]}", flush=True)

    syn_eval = (
        ("POS_SPLIT_BG_PROSE_RT", syn_models["POS_SPLIT_BG_PROSE_RT"], meta_zl),
        ("POS_SPLIT_BG_ABBREV_2K", syn_models["POS_SPLIT_BG_ABBREV_2K"], meta_zl),
        ("POS_SPLIT_BG_BAG_ALT_RT", syn_models["POS_SPLIT_BG_BAG_ALT_RT"], meta_zl),
    )
    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
    ) + syn_eval

    print("\n=== PART 2.1: 13 SCALAR WALLS, CRYPTANALYTIC & RAW/CENTERED BG_r(L1..L6) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=5)
        for mode in ("strict", "broad"):
            w2c = w14.build_bg_map(corp, mode)
            bg = eval_lag16_with_shuffle_null(corp, w2c, body_only=True, compressed_bg=False, n_rep=60, seed=SEED + 800)
            raw_s = ",".join(f"{bg[k]['r_raw']:+.3f}" for k in LAGS)
            cen_s = ",".join(f"{bg[k]['net_cen']:+.3f}" for k in LAGS)
            print(f"    -> {cname:<24} [{mode.upper():6s}] BG_raw(1..6)={raw_s} | BG_netCen(1..6)={cen_s}")
        print(
            f"    -> {cname:<24} | dH(P_t | M_{{t-1}})={res_s['dh_pm']:+5.1f}mb | AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}%",
            flush=True,
        )
    print(f"  [Part 2.1 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.2: em-seam-strict-first-glyph-wall & FWD/BWD ANATOMY ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.dissect_em_seam_anatomy(corp, cname, print_drivers=False)
    print(f"  [Part 2.2 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.3: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.eval_pem_coupling(corp, cname)

    print("\n=== PART 2.4: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===", flush=True)
    pme_cache: dict[str, tuple] = {}
    for cname, corp, _ in eval_corpora:
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        pme_cache[cname] = (pm, vm, ks)
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, cname, n_perm=25)
    print(f"  [Part 2.4 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.5: PART 1B P(E_a==E_b) vs DIFF_PARA_SAME_FOL (200x CROSS-PARA NULL) ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        w12.dissect_v4_keep_lag3_active_avoidance(corp, meta, cname, n_perm=200, seed=SEED + 900 + ci)
    print(f"  [Part 2.5 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.6: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===", flush=True)
    for cname, corp, meta in eval_corpora:
        pm, vm, ks = pme_cache[cname]
        w9.print_spatial_ladder(f"{cname} CANON_A", w9.compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))
    print(f"  [Part 2.6 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== PART 2.7: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs CHAIN_WORDS) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.eval_stress_a_split_ppmi_svd(corp, cname, n_chain=2)
    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
