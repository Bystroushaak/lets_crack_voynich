#!/usr/bin/env python3
"""
W26:
  - Part 1: Forensic Currier B (B_ZL, B_IT, REGLUE_ZL + clean anchors f66r & f85r1)
      1.1 Banded M-capacity filling profile across all 6 stem frequency bands
          (B1 >=100, B2 30..99, B3 10..29, B4 4..9, B5 2..3, Hapax 1):
          TypM, Tok%, TypW, TypW/TypM, %M with |supp(W|M)|>=2, median |supp(E|M)|,
          and median N_eff(E|M) — establishing the exact Currier B target curve.
      1.2 2x2 pair-matrix dissection (B1xB1, B1xnonB1, nonB1xB1, nonB1xnonB1) of
          core_Dir_opt (+38.5/+33.8 mb) and P=='' head|E (+230/+207 mb), plus
          exact global-beta contribution and E_{t-1} -> head(M_t) screening share
          including clean anchors f66r & f85r1.

  - Part 2: 3 strictly 100% LOSSLESS (200/200 EXACT RT, ZERO SAT, ZERO LOSSY_ABBREV_BOUND,
    ZERO P-load, 0% CANON_A leak, 0 sh-split, stateless w-free & E_{t-1}-free read())
    balanced ~1,700-M seam-allograph wheels evaluated against the complete 19-metric
    Currier B scorecard + banded M-capacity & 2x2 core_Dir dissection:
      1. BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT (ITAMED_3SEC): balanced ~1,700 M packing
         (capped Zipf-weighted B1 so N_eff(>=50)~4.3, 2-4 deterministic lemmas per shared
         compositional M_a+M_b in B2..B5, ~1,150 true Hapax M), softer calibrated P-seam
         (P=='' head|E ~ +230 mb, dH_w7(sm) ~ +75 mb), and stateless 2-allograph E in C0..C3.
      2. BALANCED_M1700_LAT3TR_LOSSLESS_RT (LAT_3TR): exact same balanced ~1,700 M +
         seam-allograph E architecture over 3-section 15th-c Latin for direct IT vs LAT test.
      3. BALANCED_M1700_CORE_SEAM_ITAMED_RT (ITAMED_3SEC): adds direct statelessly reversible
         1-glyph head-seam routing in B1 (2-3 disjoint B1 (M_h, slot) addresses per top B1
         function word chosen by E_{t-1} seam PMI + extended soft border clitic a-fam/ol)
         targeting core_Dir_opt ~ +30-40 mb while keeping M|M,E-E ~ 0, dH_w7(bg) <= 0,
         P=='' head|E ~ +230 mb, and ZERO BOTH/LEFT/RIGHT PPMI-SVD.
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


w12 = _load_mod("w12_mod", "runs/neon_astrolab/2027-01-01_residual_anatomy_and_abbrev_latin/machine.py")
w14 = _load_mod("w14_mod", "runs/neon_astrolab/2027-01-01_bench_gallows_oscillation_and_narrow_e/machine.py")
w15 = _load_mod("w15_mod", "runs/neon_astrolab/2027-01-01_bench_gallows_pos_classes/machine.py")
w16 = _load_mod("w16_mod", "runs/neon_astrolab/2027-01-01_bare_other_seam_and_resegmentation/machine.py")
w17 = _load_mod("w17_mod", "runs/neon_astrolab/2027-01-01_hard_seam_multilang_and_indep_clitic/machine.py")
w18 = _load_mod("w18_mod", "runs/neon_astrolab/2027-01-01_em_paradigm_and_stateful_suffix_wheel/machine.py")
w19 = _load_mod("w19_mod", "runs/neon_astrolab/2027-01-01_f57v_sector_audit_and_folio_e_drift/machine.py")
w20 = _load_mod("w20_mod", "runs/neon_astrolab/2027-01-01_f57v_beak_quadrants_and_func_absorbed_e/machine.py")
w21 = _load_mod("w21_mod", "runs/neon_astrolab/2027-01-01_e_drift_pca_codicology_and_func_flex/machine.py")
w22 = _load_mod("w22_mod", "runs/neon_astrolab/2027-01-01_bifolio_me_orthogonality_and_compact_smooth_e/machine.py")
w24 = _load_mod("w24_mod", "runs/neon_astrolab/2027-01-01_small_core_m_anatomy_and_compositional_wheel/machine.py")
w25 = _load_mod("w25_mod", "runs/neon_astrolab/2027-01-01_core160_lemma_grouped_and_3sec_italian/machine.py")

SEED = 20270101 + 2626
LAGS = (1, 2, 3, 4, 5, 6)
CLITIC_SET = w17.CLITIC_SET
CLITIC_BY_FE = w17.CLITIC_BY_FE
ENDS_23 = w21.ENDS_23
PARADIGM_12_ALLO2_SLOTS = w25.PARADIGM_12_ALLO2_SLOTS
REV_ALLO2_E_MAP = w25.REV_ALLO2_E_MAP
SEAM_POLE_POS = w25.SEAM_POLE_POS
SEAM_POLE_NEG = w25.SEAM_POLE_NEG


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
# PART 1.1: BANDED M-CAPACITY PROFILE (B1 >=100 .. Hapax 1) IN CURRIER B
# ======================================================================================

SIX_BANDS: tuple[tuple[str, object], ...] = (
    ("B1(>=100)", lambda c: c >= 100),
    ("B2(30..99)", lambda c: 30 <= c <= 99),
    ("B3(10..29)", lambda c: 10 <= c <= 29),
    ("B4(4..9)", lambda c: 4 <= c <= 9),
    ("B5(2..3)", lambda c: 2 <= c <= 3),
    ("Hapax(1)", lambda c: c == 1),
)


def print_banded_m_capacity_profile(
    corp: dict[str, list[list[list[str]]]],
    label: str,
    m_fn=None,
    e_fn=None,
) -> dict[str, dict[str, float]]:
    all_w = [w for ps in corp.values() for p in ps for ln in p for w in ln]
    if m_fn is None:
        m_map = {w: cached_pme(w)[1] for w in set(all_w)}
        e_map = {w: cached_pme(w)[2] for w in set(all_w)}
    else:
        m_map = {w: m_fn(w) for w in set(all_w)}
        e_map = {w: (e_fn(w) if e_fn is not None else (w[len(m_map[w]):] if w.startswith(m_map[w]) else w[-2:])) for w in set(all_w)}

    mc = collections.Counter(m_map[w] for w in all_w)
    w_by_m: dict[str, set[str]] = collections.defaultdict(set)
    e_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for w in all_w:
        m = m_map[w]
        w_by_m[m].add(w)
        e_by_m[m][e_map[w]] += 1

    n_tok = len(all_w)
    n_typm = len(mc)
    n_typw = len(set(all_w))
    print(f"\n    --- {label} (N_tok={n_tok}, TypM={n_typm}, TypW={n_typw}, W/M={n_typw/max(1,n_typm):.2f}) ---")
    print(
        f"      {'Band':<11} | {'TypM':>4} {'%M':>5} {'Tok%':>6} {'TypW':>4} {'W/M':>6} | "
        f"{'suppW>=2':>8} | {'med_suppE [IQR]':>17} | {'med_Neff [IQR]':>17}"
    )
    print("      " + "-" * 94)
    out: dict[str, dict[str, float]] = {}
    for bnm, pred in SIX_BANDS:
        ms = [m for m, c in mc.items() if pred(c)]
        if not ms:
            print(f"      {bnm:<11} |    0  0.0%  0.00%    0   0.00 |     0.0% |        --         |        --        ")
            out[bnm] = {"typ_m": 0.0, "typ_w": 0.0, "wm": 0.0, "neff": 0.0}
            continue
        toks = sum(mc[m] for m in ms)
        typw = sum(len(w_by_m[m]) for m in ms)
        ge2_w = 100.0 * sum(1 for m in ms if len(w_by_m[m]) >= 2) / len(ms)
        supps = [float(len(e_by_m[m])) for m in ms]
        neffs = []
        for m in ms:
            ec = e_by_m[m]
            tot = sum(ec.values())
            neffs.append(1.0 / sum((v / tot) ** 2 for v in ec.values()))
        sm, s25, s75 = w18.quantile_iqr(supps)
        nm, n25, n75 = w18.quantile_iqr(neffs)
        print(
            f"      {bnm:<11} | {len(ms):4d} {100*len(ms)/n_typm:4.1f}% {100*toks/n_tok:5.2f}% "
            f"{typw:4d} {typw/len(ms):6.2f} | {ge2_w:7.1f}% | "
            f"{sm:4.1f} [{s25:4.1f}..{s75:4.1f}] | {nm:4.2f} [{n25:4.2f}..{n75:4.2f}]"
        )
        out[bnm] = {
            "typ_m": float(len(ms)),
            "tok_pct": 100.0 * toks / n_tok,
            "typ_w": float(typw),
            "wm": typw / len(ms),
            "ge2_w": ge2_w,
            "supp_med": sm,
            "neff_med": nm,
        }
    return out


# ======================================================================================
# PART 1.2: 2x2 MATRIX DISSECTION OF core_Dir_opt & P=='' head|E IN CURRIER B
# ======================================================================================

def _eval_global_beta_cell_contributions(
    fol_pairs_tagged: list[tuple[str, list[tuple[str, str, str]]]],
    beta_global: float,
) -> dict[str, dict[str, float]]:
    """
    Fits the SINGLE global Dirichlet model (at `beta_global`) on ODD folios and evaluates
    the exact additive per-cell contribution to global `core_Dir_opt` on EVEN folios.
    """
    tr_fols = [ps for idx, (_, ps) in enumerate(fol_pairs_tagged) if idx % 2 == 1]
    te_fols = [ps for idx, (_, ps) in enumerate(fol_pairs_tagged) if idx % 2 == 0]

    uni: collections.Counter[str] = collections.Counter()
    bg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    bt_c: collections.Counter[str] = collections.Counter()
    for ps in tr_fols:
        for _, x, y in ps:
            uni[y] += 1
            bg[x][y] += 1
            bt_c[x] += 1

    ev = [p for ps in te_fols for p in ps]
    n_ev = max(1, len(ev))
    n_tr = float(sum(uni.values()))
    v_tr = max(1, len(uni))
    n_oov = max(1, len({y for _, _, y in ev} - set(uni.keys())))
    denom = n_tr + v_tr
    p_unk = (v_tr / denom) / n_oov

    by_cell_sum: collections.Counter[str] = collections.Counter()
    by_cell_n: collections.Counter[str] = collections.Counter()
    tot_gain = 0.0
    for cell, x, y in ev:
        cu = uni.get(y, 0)
        pu = (cu / denom) if cu > 0 else p_unk
        bt = bt_c.get(x, 0)
        c_xy = bg[x].get(y, 0) if bt > 0 else 0
        pb = (c_xy + beta_global * pu) / (bt + beta_global)
        g = math.log2(pb) - math.log2(pu)
        by_cell_sum[cell] += g
        by_cell_n[cell] += 1
        tot_gain += g

    res: dict[str, dict[str, float]] = {}
    tot_mb = 1000.0 * tot_gain / n_ev
    for cell in ("B1xB1", "B1xnonB1", "nonB1xB1", "nonB1xnonB1"):
        n_c = by_cell_n[cell]
        contrib_mb = 1000.0 * by_cell_sum[cell] / n_ev
        local_mb = 1000.0 * by_cell_sum[cell] / max(1, n_c)
        share_pct = 100.0 * contrib_mb / tot_mb if abs(tot_mb) > 1e-6 else 0.0
        res[cell] = {
            "n_ev": float(n_c),
            "contrib_mb": contrib_mb,
            "local_mb": local_mb,
            "share_pct": share_pct,
        }
    res["ALL"] = {"n_ev": float(n_ev), "contrib_mb": tot_mb, "local_mb": tot_mb, "share_pct": 100.0}
    return res


def dissect_core_dir_and_head_2x2(
    corp: dict[str, list[list[list[str]]]],
    label: str,
) -> dict[str, dict[str, float]]:
    all_w = [w for ps in corp.values() for p in ps for ln in p for w in ln]
    pm = {w: cached_pme(w) for w in set(all_w)}
    mc = collections.Counter(pm[w][1] for w in all_w)
    b1_set = {m for m, c in mc.items() if c >= 100}
    if len(b1_set) < 10:
        b1_set = {m for m, _ in mc.most_common(30)}

    w_info = {}
    for w in set(all_w):
        pr, m, en = pm[w]
        mc_c = re.sub(r"e+", "e", m)
        hd = w9.core_head_canon(mc_c)
        w_info[w] = (pr, m, mc_c, hd, w9.seam_state_8(w))

    fols = sorted(corp)
    cells = ("B1xB1", "B1xnonB1", "nonB1xB1", "nonB1xnonB1", "ALL")
    fp_mm = {c: [] for c in cells}
    fp_me = {c: [] for c in cells}
    fp_mme = {c: [] for c in cells}
    fp_ehd_all = {c: [] for c in cells}
    fp_bare_hd = {c: [] for c in cells}
    fp_mm_tagged = []
    fp_bare_hd_tagged = []
    cnts: collections.Counter[str] = collections.Counter()
    cnts_bare: collections.Counter[str] = collections.Counter()

    for f in fols:
        loc_mm = {c: [] for c in cells}
        loc_me = {c: [] for c in cells}
        loc_mme = {c: [] for c in cells}
        loc_ehd = {c: [] for c in cells}
        loc_bhd = {c: [] for c in cells}
        loc_mm_tag = []
        loc_bhd_tag = []
        for p in corp[f]:
            for ln in p:
                for i in range(len(ln) - 1):
                    pr1, m1, mc1, hd1, e1 = w_info[ln[i]]
                    pr2, m2, mc2, hd2, e2 = w_info[ln[i + 1]]
                    k1 = "B1" if m1 in b1_set else "nonB1"
                    k2 = "B1" if m2 in b1_set else "nonB1"
                    ck = f"{k1}x{k2}"
                    loc_mm_tag.append((ck, mc1, mc2))
                    if pr2 == "":
                        loc_bhd_tag.append((ck, e1, hd2))
                    for tgt in (ck, "ALL"):
                        cnts[tgt] += 1
                        loc_mm[tgt].append((mc1, mc2))
                        loc_me[tgt].append((e1, mc2))
                        loc_mme[tgt].append((e1, mc1, mc2))
                        loc_ehd[tgt].append((e1, hd2))
                        if pr2 == "":
                            cnts_bare[tgt] += 1
                            loc_bhd[tgt].append((e1, hd2))
        fp_mm_tagged.append((f, loc_mm_tag))
        fp_bare_hd_tagged.append((f, loc_bhd_tag))
        for c in cells:
            fp_mm[c].append((f, loc_mm[c]))
            fp_me[c].append((f, loc_me[c]))
            fp_mme[c].append((f, loc_mme[c]))
            fp_ehd_all[c].append((f, loc_ehd[c]))
            fp_bare_hd[c].append((f, loc_bhd[c]))

    r_all_mm = w9.eval_odd_even_gain_1stage(fp_mm["ALL"])
    r_all_bhd = w9.eval_odd_even_gain_1stage(fp_bare_hd["ALL"])
    contrib_mm = _eval_global_beta_cell_contributions(fp_mm_tagged, r_all_mm["beta"])
    contrib_bhd = _eval_global_beta_cell_contributions(fp_bare_hd_tagged, r_all_bhd["beta"])

    print(f"\n    --- {label} 2x2 MATRIX (B1={len(b1_set)} stems >=100; global core_Dir beta={r_all_mm['beta']:.0f}, bare hd|E beta={r_all_bhd['beta']:.0f}) ---")
    print(
        f"      {'Cell':<12} | {'N_pair':>6} {'%':>5} | {'core_Dir':>8} {'(b)':>5} {'glob_add':>14} | "
        f"{'M|E8':>7} {'M|M,E-E':>7} {'hd|E8':>7} | {'P=\"\"':>5} {'hd|E8':>7} {'bhd_add':>13}"
    )
    print("      " + "-" * 116)
    n_all = max(1, cnts["ALL"])
    out: dict[str, dict[str, float]] = {}
    for c in cells:
        r_mm = r_all_mm if c == "ALL" else w9.eval_odd_even_gain_1stage(fp_mm[c])
        r_me = w9.eval_odd_even_gain_1stage(fp_me[c])
        r_mme = w9.eval_odd_even_gain_2stage(fp_mme[c])
        r_ehd = w9.eval_odd_even_gain_1stage(fp_ehd_all[c])
        r_bhd = r_all_bhd if c == "ALL" else w9.eval_odd_even_gain_1stage(fp_bare_hd[c])
        cm = contrib_mm[c]
        cb = contrib_bhd[c]
        b_s = f"{r_mm['beta']:5.0f}" if r_mm["beta"] < 1e6 else "  inf"
        print(
            f"      {c:<12} | {cnts[c]:6d} {100*cnts[c]/n_all:4.1f}% | {r_mm['dH']:+7.1f}m {b_s} "
            f"{cm['contrib_mb']:+6.1f}m({cm['share_pct']:5.1f}%) | "
            f"{r_me['dH']:+6.1f}m {r_mme['dH_x_given_z']:+6.1f}m {r_ehd['dH']:+6.1f}m | "
            f"{cnts_bare[c]:5d} {r_bhd['dH']:+6.1f}m {cb['contrib_mb']:+6.1f}m({cb['share_pct']:4.1f}%)"
        )
        out[c] = {
            "n": float(cnts[c]),
            "core_dir": r_mm["dH"],
            "glob_contrib": cm["contrib_mb"],
            "glob_share": cm["share_pct"],
            "me8": r_me["dH"],
            "mme_inc": r_mme["dH_x_given_z"],
            "ehd": r_ehd["dH"],
            "bhd": r_bhd["dH"],
            "bhd_share": cb["share_pct"],
        }
    return out


def run_part1_clean_anchors(b_zl: dict[str, list[list[list[str]]]]) -> None:
    all_b = [w for ps in b_zl.values() for p in ps for ln in p for w in ln]
    mc_b = collections.Counter(cached_pme(w)[1] for w in all_b)
    b1_set = {m for m, c in mc_b.items() if c >= 100}

    print("\n    --- Clean Anchors f66r & f85r1: Banded M Filling & 2x2 Adjacent Pair Matrix ---")
    for pg in ("f66r", "f85r1"):
        cl_lines = harness.load_clean(pg, min_words=3)
        ws_all: list[str] = []
        cell_c: collections.Counter[str] = collections.Counter()
        bare_cell_c: collections.Counter[str] = collections.Counter()
        b1b1_exs: list[str] = []
        for cl in cl_lines:
            ws = [w for raw_w in cl.words for w in raw_w.split(",") if w]
            ws_all.extend(ws)
            for i in range(len(ws) - 1):
                pr1, m1, e1 = cached_pme(ws[i])
                pr2, m2, e2 = cached_pme(ws[i + 1])
                k1 = "B1" if m1 in b1_set else "nonB1"
                k2 = "B1" if m2 in b1_set else "nonB1"
                ck = f"{k1}x{k2}"
                cell_c[ck] += 1
                if pr2 == "":
                    bare_cell_c[ck] += 1
                    if ck == "B1xB1" and len(b1b1_exs) < 8:
                        b1b1_exs.append(f"{cl.locus}:{ws[i]}->{ws[i+1]} [{e1}->{w9.core_head_canon(re.sub(r'e+','e',m2))}]")
        mc_p = collections.Counter(cached_pme(w)[1] for w in ws_all)
        w_by_m = collections.defaultdict(set)
        for w in ws_all:
            w_by_m[cached_pme(w)[1]].add(w)
        n_b1_tok = sum(1 for w in ws_all if cached_pme(w)[1] in b1_set)
        n_pairs = sum(cell_c.values())
        print(
            f"      {pg:<5}: N_tok={len(ws_all)} TypM={len(mc_p)} TypW={len(set(ws_all))} W/M={len(set(ws_all))/max(1,len(mc_p)):.2f} "
            f"| B1_tok={100*n_b1_tok/len(ws_all):.1f}% | 2x2 pairs (N={n_pairs}): "
            f"B1xB1={cell_c['B1xB1']}({100*cell_c['B1xB1']/n_pairs:.1f}%, bare={bare_cell_c['B1xB1']}) "
            f"B1xnonB1={cell_c['B1xnonB1']}({100*cell_c['B1xnonB1']/n_pairs:.1f}%) "
            f"nonB1xB1={cell_c['nonB1xB1']}({100*cell_c['nonB1xB1']/n_pairs:.1f}%) "
            f"nonB1xnonB1={cell_c['nonB1xnonB1']}({100*cell_c['nonB1xnonB1']/n_pairs:.1f}%)"
        )
        print("        B1xB1 bare-P seam examples:", " ; ".join(b1b1_exs[:6]))


# ======================================================================================
# PART 2: 3 STRICTLY 100% LOSSLESS (200/200 RT, ZERO SAT) BALANCED ~1,700-M WHEELS
# ======================================================================================

def build_balanced_m_banks(
    b_by_fol: dict[str, list[list[list[str]]]],
    n_b1: int,
    need_mid_by_c: dict[int, int],
    need_hap_by_c: dict[int, int],
) -> tuple[list[str], dict[int, list[str]], dict[int, list[str]]]:
    """
    Constructs strictly disjoint CANON_A-safe M banks:
      - `n_b1` real Currier B B1 cores (balanced across B/G/O heads, including `ch`/`sh`)
      - compositional `M_a + M_b` stems for B2..B5 (mid) and Hapax (rare) per C0..C3 bank.
    """
    mc = collections.Counter(
        cached_pme(w)[1] for ps in b_by_fol.values() for p in ps for ln in p for w in ln
    )
    safe_all = [m for m, _ in mc.most_common() if w25._is_safe_m_ext(m)]
    assert len(safe_all) >= n_b1 + 120

    by_bgo: dict[str, list[str]] = {"B": [], "G": [], "O": []}
    for m in safe_all:
        by_bgo[w14.bg_class_broad(m + "edy")].append(m)

    b1_ms: list[str] = []
    used: set[str] = set()
    # Balanced B/G/O ratios matching Currier B (~32% B, ~46% G, ~22% O)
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

    # Prefer real Currier B safe B2..B3 stems first for mid-band C0..C3, then compositional M_a + M_b
    need_tot = {c: need_mid_by_c[c] + need_hap_by_c[c] for c in range(4)}
    pool_by_c: dict[int, list[str]] = {0: [], 1: [], 2: [], 3: []}
    for m in safe_all:
        if m in used:
            continue
        c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
        if len(pool_by_c[c]) < need_tot[c]:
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
            if len(pool_by_c[c]) >= need_tot[c]:
                break
            for b in rbs:
                if len(pool_by_c[c]) >= need_tot[c]:
                    break
                cand = a + b
                if cand in used:
                    continue
                if w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(cand), -1) != c:
                    continue
                if w25._is_safe_m_ext(cand):
                    used.add(cand)
                    pool_by_c[c].append(cand)
        if len(pool_by_c[c]) < need_tot[c]:
            mids = ("e", "o", "a", "k", "t", "ch", "sh", "l", "r", "eo", "ee")
            for a in left_blocks:
                if len(pool_by_c[c]) >= need_tot[c]:
                    break
                for md in mids:
                    if len(pool_by_c[c]) >= need_tot[c]:
                        break
                    for b in rbs:
                        if len(pool_by_c[c]) >= need_tot[c]:
                            break
                        cand = a + md + b
                        if cand in used:
                            continue
                        if w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(cand), -1) != c:
                            continue
                        if w25._is_safe_m_ext(cand):
                            used.add(cand)
                            pool_by_c[c].append(cand)
        assert len(pool_by_c[c]) >= need_tot[c], f"Bank C{c} short: {len(pool_by_c[c])} < {need_tot[c]}"

    mid_by_c = {c: pool_by_c[c][: need_mid_by_c[c]] for c in range(4)}
    hap_by_c = {c: pool_by_c[c][need_mid_by_c[c] : need_tot[c]] for c in range(4)}
    return b1_ms, mid_by_c, hap_by_c


# Hybrid B1 paradigm (19 slots partitioning ALL 23 ENDS_23 per C0..C3 bank):
# Slots 0..3 (4 dominant words per B1 core) each get a statelessly reversible 2-allograph pair
# (8 endings total), while slots 4..18 (15 secondary words) get 1 ending each -> up to 19 forms/B1
# core while keeping top-1 ~ 38-42%, supp(E|M) ~ 14-16, and N_eff(>=50) ~ 4.2-4.6 (flat with B!).
PARADIGM_B1_HYBRID_SLOTS: dict[int, tuple[tuple[str, ...], ...]] = {}
REV_B1_HYBRID_E_MAP: dict[int, dict[str, int]] = {}
for _c, _slots12 in PARADIGM_12_ALLO2_SLOTS.items():
    _hyb: list[tuple[str, ...]] = list(_slots12[:4])
    for _grp in _slots12[4:]:
        for _e in _grp:
            _hyb.append((_e,))
    _rev_h: dict[str, int] = {}
    for _si, _grp in enumerate(_hyb):
        for _e in _grp:
            assert _e not in _rev_h
            _rev_h[_e] = _si
    assert set(_rev_h.keys()) == set(ENDS_23)
    PARADIGM_B1_HYBRID_SLOTS[_c] = tuple(_hyb)
    REV_B1_HYBRID_E_MAP[_c] = _rev_h


class BalancedM1700Wheel:
    """
    100% LOSSLESS (200/200 EXACT RT, ZERO SAT, ZERO P-load, stateless w-free & E_{t-1}-free read())
    balanced ~1,700-M wheel matching Currier B's 6-band M-capacity curve:
      - B1 (~22-23 non-clitic B1 cores + ~7-8 clitic cores = ~29-30 top M carrying ~70-73% tok):
          Hybrid ENDS_23 paradigm (slots 0..3 are 2-allograph pairs; slots 4..18 are singletons,
          up to 16 forms/core) with Zipf-anchored top-1 dominance -> Top30M ~ 70-73%,
          supp(E|M) ~ 14, and flat N_eff(>=50) ~ 4.1-4.6!
      - B2..B3 (~135 cores, matching Currier B's 44 B2 + 87 B3 = 131 cores):
          Pure 1-lemma-per-M (top ~85 mid content lemmas) + 2-lemma shared M (~50 cores) with full
          PARADIGM_12_ALLO2_SLOTS (2-allograph E driven by E_{t-1} + bifolio slope) -> preserves
          N_eff(>=10,>=20) ~ 3.8-4.4, LAG>=3 DE > EX, and Part 1B ~ 42% (d ~ 0)!
      - B4..B5 (~390 shared compositional M_a + M_b cores, matching Currier B's 152 B4 + 249 B5 = 401):
          2-4 deterministic rare lemmas packed WHOLE-LEMMA per shared M (2-allograph E in C0..C3)
          -> trims TypM from ~3,012 to ~1,700, lowers TypW & OOV, and softens PB_M(B2..B5).
      - Hapax (~1,150 true rare hapax words):
          1 word = 1 unique compositional M_a + M_b -> HapM ~ 65-68% of TypM ~ 1,700.
      - Optional `core_head_seam=True` (Enc3):
          Top `n_multi_head` B1 function words receive 2-3 disjoint statelessly reversible B1
          `(M_h, slot_h)` addresses with distinct 1-glyph heads (G vs B vs O); writer picks
          among the word's 2-3 heads purely by E_{t-1} seam PMI (unconditional 1-glyph seam!)
          while reader decodes `(M_h, slot_h) -> w` statelessly with 0 ambiguity.
    """

    def __init__(
        self,
        name: str,
        b_by_fol: dict[str, list[list[list[str]]]],
        base_lab: w15.W15PosSplitZeroHomLab,
        source_corp: dict[str, list[list[list[str]]]],
        w_para_map: dict[tuple[str, int], float],
        lemma_fn,
        n_b1: int = 23,
        b1_max_forms: int = 16,
        target_b1_tok_frac: float = 0.725,
        n_b23_pure: int = 85,
        n_b23_pair: int = 50,
        target_hap_m: int = 1150,
        n_b45_bins: int = 390,
        alpha_p_seam: float = 1.32,
        alpha_bare_seam: float = 0.72,
        seam_temp: float = 0.92,
        mid_p_temp: float = 0.68,
        bare_boost: float = 0.22,
        lam_bif_allo: float = 0.44,
        lam_seam_allo: float = 0.28,
        b1_slot0_bias: float = 0.26,
        core_head_seam: bool = False,
        n_multi_head: int = 14,
        beta_head_seam: float = 1.15,
        p_clitic_one: float = 0.11,
        seed: int = SEED,
    ) -> None:
        self.name = name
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
        self.core_head_seam = core_head_seam
        self.beta_head_seam = beta_head_seam
        self.p_clitic_one = p_clitic_one
        self.max_mid_slots = 11  # 11 2-allograph slots (0..10) in PARADIGM_12_ALLO2_SLOTS
        self.max_b1_slots = 19   # 4 2-allograph slots + 15 singleton slots = 19 in PARADIGM_B1_HYBRID_SLOTS
        self.default_m_cls = {
            "B": base_lab.bench_cores[0],
            "G": base_lab.gallows_cores[0],
            "O": base_lab.other_cores[0],
        }

        all_words = [w for ps in source_corp.values() for p in ps for ln in p for w in ln]
        wc = collections.Counter(all_words)
        n_tot = len(all_words)

        # Group ALL corpus words by morphological lemma (split >10-form mega-lemmas into <=9 chunks)
        by_lem: dict[str, list[tuple[str, int]]] = collections.defaultdict(list)
        for w, cnt in wc.items():
            by_lem[lemma_fn(w)].append((w, cnt))

        lem_blocks: list[tuple[int, str, list[str]]] = []
        for lem in sorted(by_lem.keys()):
            ws_s = [w for w, _ in sorted(by_lem[lem], key=lambda kv: (-kv[1], kv[0]))]
            for bi in range(0, len(ws_s), 9):
                grp = ws_s[bi : bi + 9]
                lem_blocks.append((sum(wc[w] for w in grp), lem, grp))
        lem_blocks.sort(key=lambda x: (-x[0], x[1]))

        # --- Layer 1: Zipf-anchored B1 packing (23 cores, <= b1_max_forms forms/core) ---
        # Seed each B1 core with ONE top dominant lemma block (preserving steep Zipf head!).
        b1_bins: list[list[str]] = [[] for _ in range(n_b1)]
        b1_toks = [0] * n_b1
        b1_used_idx: set[int] = set()
        for bi in range(min(n_b1, len(lem_blocks))):
            ftot, _, grp = lem_blocks[bi]
            b1_bins[bi].extend(grp)
            b1_toks[bi] += ftot
            b1_used_idx.add(bi)

        eff_b1_cap = (b1_max_forms - 2) if core_head_seam else b1_max_forms
        for idx in range(n_b1, len(lem_blocks)):
            if sum(b1_toks) >= int(target_b1_tok_frac * n_tot):
                break
            ftot, _, grp = lem_blocks[idx]
            if ftot < 5:
                break
            best_bi = -1
            best_score = -1e18
            for bi in range(n_b1):
                if len(b1_bins[bi]) + len(grp) > eff_b1_cap:
                    continue
                top1_w = wc[b1_bins[bi][0]]
                new_tot = b1_toks[bi] + ftot
                top1_share = top1_w / max(1, new_tot)
                # Keep top-1 share around 0.36..0.52 so N_eff(>=50) stays flat ~4.1-4.6!
                sc = -abs(top1_share - 0.44) - 0.00012 * b1_toks[bi]
                if top1_share < 0.25:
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

        # --- Layer 2: B2..B3 (pure 1-lemma + 2-lemma paired M) & B4..B5 (2-4 rare lemmas per M) ---
        rem_blocks = [blk for idx, blk in enumerate(lem_blocks) if idx not in b1_used_idx]
        hap_singles = [blk for blk in rem_blocks if blk[0] == 1 and len(blk[2]) == 1]
        non_hap_blocks = [blk for blk in rem_blocks if not (blk[0] == 1 and len(blk[2]) == 1)]

        # Reserve `target_hap_m` rarest/longest single-occurrence words as strict 1-word = 1-M Hapax
        hap_singles.sort(key=lambda x: (-len(x[2][0]), x[2][0]))
        n_keep_hap = min(target_hap_m, len(hap_singles))
        true_hap_blocks = hap_singles[:n_keep_hap]
        spill_hap_blocks = hap_singles[n_keep_hap:]

        non_hap_blocks.sort(key=lambda x: (-x[0], x[1]))

        # Layer 2a: Top `n_b23_pure` content lemmas stay strictly 1-lemma = 1-M (protects V4_KEEP Part 1B & N_eff!)
        mid_bins: list[list[str]] = []
        pure_end = min(n_b23_pure, len(non_hap_blocks))
        for blk in non_hap_blocks[:pure_end]:
            mid_bins.append(list(blk[2]))

        # Layer 2b: Next `2 * n_b23_pair` mid lemmas paired 2-per-M (deterministic cross-topic pairing)
        pair_slice = non_hap_blocks[pure_end : pure_end + 2 * n_b23_pair]
        rng_pack = random.Random(seed + 777)
        pair_idx = list(range(len(pair_slice)))
        # Pair higher-freq with lower-freq deterministically so top-1 stays dominant (N_eff ~ 3.6-4.2!)
        half = len(pair_idx) // 2
        left_p = pair_idx[:half]
        right_p = pair_idx[half:]
        rng_pack.shuffle(right_p)
        for i_l, i_r in zip(left_p, right_p):
            g_comb = list(pair_slice[i_l][2]) + list(pair_slice[i_r][2])
            if len(g_comb) <= self.max_mid_slots:
                mid_bins.append(g_comb)
            else:
                mid_bins.append(list(pair_slice[i_l][2]))
                mid_bins.append(list(pair_slice[i_r][2]))
        if len(right_p) > len(left_p):
            mid_bins.append(list(pair_slice[right_p[-1]][2]))

        # Layer 2c: Remaining rare non-hapax lemmas + spill hapaxes packed 2-4 per shared M into `n_b45_bins` (~390)
        b45_pool = list(non_hap_blocks[pure_end + 2 * n_b23_pair :]) + list(spill_hap_blocks)
        rng_pack.shuffle(b45_pool)
        # Split into B4 (~150 bins, max 5 forms) and B5 (~240 bins, max 3 forms)
        n_b4_t = min(155, max(50, int(round(n_b45_bins * 0.39))))
        n_b5_t = max(80, n_b45_bins - n_b4_t)
        b45_bins: list[list[str]] = [[] for _ in range(n_b4_t + n_b5_t)]
        b45_toks = [0] * (n_b4_t + n_b5_t)
        b45_caps = [6] * n_b4_t + [3] * n_b5_t

        # Place multi-occurrence rare lemmas first across B4..B5, then spill hapaxes
        b45_pool.sort(key=lambda x: (-x[0], x[1]))
        # Shuffle within equal-frequency groups for cross-topic dilution of PB_M
        grouped_b45: list[tuple[int, str, list[str]]] = []
        i_g = 0
        while i_g < len(b45_pool):
            j_g = i_g + 1
            while j_g < len(b45_pool) and b45_pool[j_g][0] == b45_pool[i_g][0]:
                j_g += 1
            chunk = b45_pool[i_g:j_g]
            rng_pack.shuffle(chunk)
            grouped_b45.extend(chunk)
            i_g = j_g

        leftover_b45: list[list[str]] = []
        for ftot, _, grp in grouped_b45:
            best_bi = -1
            best_load = 10**12
            # Multi-occurrence lemmas prefer B4 (0..n_b4_t), small/hapax fill B5 & B4
            start_b = 0 if ftot >= 3 else n_b4_t
            end_b = n_b4_t if ftot >= 4 else (n_b4_t + n_b5_t)
            for bi in range(start_b, end_b):
                if len(b45_bins[bi]) + len(grp) <= b45_caps[bi] and b45_toks[bi] < best_load:
                    best_load = b45_toks[bi]
                    best_bi = bi
            if best_bi < 0:
                # Fallback across all B4..B5 bins up to max_mid_slots
                for bi in range(len(b45_bins)):
                    if len(b45_bins[bi]) + len(grp) <= self.max_mid_slots and b45_toks[bi] < best_load:
                        best_load = b45_toks[bi]
                        best_bi = bi
            if best_bi >= 0:
                b45_bins[best_bi].extend(grp)
                b45_toks[best_bi] += ftot
            else:
                leftover_b45.append(list(grp))

        for tb in b45_bins:
            if tb:
                mid_bins.append(tb)
        for tb in leftover_b45:
            mid_bins.append(tb)

        for tb in mid_bins:
            tb.sort(key=lambda w: (-wc[w], w))

        # Assign mid_bins and true_hap_blocks to C0..C3 banks using B/G/O class of lead word
        mid_by_c: dict[int, list[list[str]]] = {0: [], 1: [], 2: [], 3: []}
        for idx, grp in enumerate(mid_bins):
            bgo = w15.lat_class_matched(lemma_fn(grp[0]))
            c = 1 if bgo == "B" else (2 if (bgo == "O" and idx % 3 != 0) else (0 if (bgo == "G" and idx % 4 != 0) else 3))
            mid_by_c[c].append(grp)

        hap_by_c: dict[int, list[list[str]]] = {0: [], 1: [], 2: [], 3: []}
        for idx, (_, lem, grp) in enumerate(true_hap_blocks):
            bgo = w15.lat_class_matched(lem)
            c = 1 if bgo == "B" else (2 if (bgo == "O" and idx % 3 != 0) else (0 if (bgo == "G" and idx % 4 != 0) else 3))
            hap_by_c[c].append(grp)

        need_mid = {c: len(mid_by_c[c]) for c in range(4)}
        need_hap = {c: len(hap_by_c[c]) for c in range(4)}
        b1_ms, mid_m_by_c, hap_m_by_c = build_balanced_m_banks(b_by_fol, n_b1, need_mid, need_hap)

        self.b1_m_set: set[str] = set(b1_ms)
        self.w2me_slot: dict[str, tuple[str, int, int, str]] = {}
        self.w2multi_heads: dict[str, list[tuple[str, int, int, str, str]]] = {}
        self.me_slot2w: dict[tuple[str, int], str] = {}

        # Bind B1 cores (using PARADIGM_B1_HYBRID_SLOTS, up to 19 slots!)
        b1_used_slots: dict[str, int] = {}
        for m, grp in zip(b1_ms, b1_bins):
            c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
            bgo = w14.bg_class_broad(m + "edy")
            for si, w in enumerate(grp):
                self.w2me_slot[w] = (m, c, si, bgo)
                self.me_slot2w[(m, si)] = w
            b1_used_slots[m] = len(grp)

        # Optional Enc3: give top `n_multi_head` B1 words 2-3 disjoint statelessly reversible B1
        # `(M_h, slot_h)` addresses with distinct 1-glyph heads (`ch`/`sh` vs `k`/`t` vs `p`/`l`/`d`)
        # so E_{t-1} directly selects `head(M_t)` (unconditionally!) with 100% stateless read().
        if core_head_seam:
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
                m0, c0, si0, bgo0 = self.w2me_slot[w]
                hd0 = w9.core_head_canon(re.sub(r"e+", "e", m0))
                opts: list[tuple[str, int, int, str, str]] = [(m0, c0, si0, bgo0, hd0)]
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
                    assert (cand_m, si_alt) not in self.me_slot2w
                    self.me_slot2w[(cand_m, si_alt)] = w
                    opts.append((cand_m, c_alt, si_alt, bgo_alt, hd))
                    seen_hd.add(hd)
                if len(opts) >= 2:
                    self.w2multi_heads[w] = opts

        # Bind B2..B5 shared compositional M cores (PARADIGM_12_ALLO2_SLOTS)
        for c in range(4):
            for grp, m_mid in zip(mid_by_c[c], mid_m_by_c[c]):
                bgo = w14.bg_class_broad(m_mid + "edy")
                for si, w in enumerate(grp):
                    self.w2me_slot[w] = (m_mid, c, si, bgo)
                    self.me_slot2w[(m_mid, si)] = w

        # Bind true Hapax M cores (PARADIGM_12_ALLO2_SLOTS)
        for c in range(4):
            for grp, m_hap in zip(hap_by_c[c], hap_m_by_c[c]):
                bgo = w14.bg_class_broad(m_hap + "edy")
                for si, w in enumerate(grp):
                    self.w2me_slot[w] = (m_hap, c, si, bgo)
                    self.me_slot2w[(m_hap, si)] = w

        assert len(self.w2me_slot) == len(wc), f"{name}: missing words ({len(self.w2me_slot)} != {len(wc)})"
        self.all_words = all_words
        self.n_b1_m = len(b1_ms)
        self.n_b1_words = sum(len(b) for b in b1_bins)
        self.n_mid_m = sum(len(mid_by_c[c]) for c in range(4))
        self.n_mid_words = sum(len(g) for c in range(4) for g in mid_by_c[c])
        self.n_hap_m = sum(len(hap_by_c[c]) for c in range(4))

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
            return ""
        return pr_pick

    def _pick_slot_for_word(self, w: str, l1_prev: str, rng: random.Random) -> tuple[str, int, int, str]:
        if not self.core_head_seam or w not in self.w2multi_heads:
            return self.w2me_slot[w]
        opts = self.w2multi_heads[w]
        scores = []
        for idx, (m, c, si, bgo, hd) in enumerate(opts):
            pmi_h = self.base.pmi_l1.get((l1_prev, hd), 0.0)
            prior = 0.45 if idx == 0 else 0.0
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
                m, c, si, bgo = self._pick_slot_for_word(w, l1_prev, rng)
                en = self._emit_ending(m, c, si, w_para, prev_e, rng)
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
                _, m, en = cached_pme(tok)
                c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
                rev_tbl = REV_B1_HYBRID_E_MAP if (m in self.b1_m_set) else REV_ALLO2_E_MAP
                si = rev_tbl[c][en]
                row.append(self.me_slot2w[(m, si)])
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


class W26BalancedM1700Lab:
    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
        lat_prose_corp: dict[str, list[list[list[str]]]],
        it3_corp: dict[str, list[list[list[str]]]],
        it3_meta: dict[str, dict[str, str]],
    ) -> None:
        self.base = w15.W15PosSplitZeroHomLab(b_by_fol, meta_b, lat_by_tr, lat_prose_corp)
        self.b_by_fol = b_by_fol
        self.meta_b = meta_b
        self.lat_prose_corp = lat_prose_corp
        self.it3_corp = it3_corp
        self.it3_meta = it3_meta
        self.w_para_b = w22.build_bifolio_smooth_para_weights(b_by_fol, meta_b, seed=SEED + 5555)
        self.w_para_it3 = w22.build_bifolio_smooth_para_weights(it3_corp, it3_meta, seed=SEED + 6666)

        self.enc1 = BalancedM1700Wheel(
            "BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT",
            b_by_fol, self.base, it3_corp, self.w_para_it3, w25.italian_lemma_key,
            n_b1=23, b1_max_forms=16, target_b1_tok_frac=0.725, n_b23_pure=85, n_b23_pair=50,
            target_hap_m=1150, n_b45_bins=390, alpha_p_seam=1.32, alpha_bare_seam=0.72,
            seam_temp=0.92, mid_p_temp=0.68, bare_boost=0.22, lam_bif_allo=0.44, lam_seam_allo=0.28,
            b1_slot0_bias=0.26, core_head_seam=False, p_clitic_one=0.11, seed=SEED + 11,
        )
        self.enc2 = BalancedM1700Wheel(
            "BALANCED_M1700_LAT3TR_LOSSLESS_RT",
            b_by_fol, self.base, lat_prose_corp, self.w_para_b, w25.latin_lemma_key,
            n_b1=23, b1_max_forms=16, target_b1_tok_frac=0.725, n_b23_pure=85, n_b23_pair=50,
            target_hap_m=1150, n_b45_bins=390, alpha_p_seam=1.32, alpha_bare_seam=0.72,
            seam_temp=0.92, mid_p_temp=0.68, bare_boost=0.22, lam_bif_allo=0.44, lam_seam_allo=0.28,
            b1_slot0_bias=0.26, core_head_seam=False, p_clitic_one=0.11, seed=SEED + 22,
        )
        self.enc3 = BalancedM1700Wheel(
            "BALANCED_M1700_CORE_SEAM_ITAMED_RT",
            b_by_fol, self.base, it3_corp, self.w_para_it3, w25.italian_lemma_key,
            n_b1=23, b1_max_forms=16, target_b1_tok_frac=0.725, n_b23_pure=85, n_b23_pair=50,
            target_hap_m=1150, n_b45_bins=390, alpha_p_seam=1.28, alpha_bare_seam=0.62,
            seam_temp=0.94, mid_p_temp=0.68, bare_boost=0.10, lam_bif_allo=0.44, lam_seam_allo=0.28,
            b1_slot0_bias=0.26, core_head_seam=True, n_multi_head=16, beta_head_seam=1.18,
            p_clitic_one=0.14, seed=SEED + 33,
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
        print("\n=== PART 2 ROUND-TRIP VERIFICATION (200/200 EXACT RT EACH, 100% LOSSLESS, ZERO SAT, ZERO P-LOAD) ===")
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
            ("BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT", self.enc1, 100, "100% LOSSLESS ITAMED_3SEC; balanced ~1700 M + 2-allo E + soft P-seam"),
            ("BALANCED_M1700_LAT3TR_LOSSLESS_RT", self.enc2, 400, "100% LOSSLESS LAT_3TR; identical balanced ~1700 M + 2-allo E control"),
            ("BALANCED_M1700_CORE_SEAM_ITAMED_RT", self.enc3, 700, "100% LOSSLESS ITAMED_3SEC; balanced ~1700 M + 2-3-head B1 E_{t-1} seam + clitic"),
        )
        for tag, enc, s_off, note in specs:
            ok, samp = 0, []
            stream = enc.all_words
            cfn = lambda w, e=enc: e.w2me_slot[w][3]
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
            print(f"  {tag:<40}: {ok}/{n_msg} EXACT RT | 0% CANON_A leak | [{note}] | sample={samp[:5]}")

    def generate_corpora(self):
        corps = {
            "BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT": {},
            "BALANCED_M1700_LAT3TR_LOSSLESS_RT": {},
            "BALANCED_M1700_CORE_SEAM_ITAMED_RT": {},
        }
        metas = {
            "BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT": self.it3_meta,
            "BALANCED_M1700_LAT3TR_LOSSLESS_RT": self.meta_b,
            "BALANCED_M1700_CORE_SEAM_ITAMED_RT": self.it3_meta,
        }

        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.it3_corp.keys(), key=w21.fol_codic_key):
            f1, f3 = [], []
            for pi, raw_p in enumerate(self.it3_corp[fol]):
                wp = self.w_para_it3[(fol, pi)]

                rp1 = self._shrink_para(raw_p, keep_frac=0.94)
                bg1 = self._reorder_bg(rp1, lambda w: self.enc1.w2me_slot[w][3], sc1 + 50000)
                cb1 = self._make_cbits(sc1 + 70000, sum(len(ln) for ln in bg1) + 10, p_one=self.enc1.p_clitic_one)
                c1, _ = self.enc1.enc_para(bg1, cb1, wp, sc1)
                f1.append(c1)

                rp3 = self._shrink_para(raw_p, keep_frac=0.92)
                bg3 = self._reorder_bg(rp3, lambda w: self.enc3.w2me_slot[w][3], sc3 + 50000)
                cb3 = self._make_cbits(sc3 + 70000, sum(len(ln) for ln in bg3) + 10, p_one=self.enc3.p_clitic_one)
                c3, _ = self.enc3.enc_para(bg3, cb3, wp, sc3)
                f3.append(c3)

                sc1 += 1
                sc3 += 1
            corps["BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT"][fol] = f1
            corps["BALANCED_M1700_CORE_SEAM_ITAMED_RT"][fol] = f3

        for fol in sorted(self.b_by_fol.keys(), key=w21.fol_codic_key):
            f2 = []
            for pi in range(len(self.b_by_fol[fol])):
                rp2 = self._shrink_para(self.lat_prose_corp[fol][pi], keep_frac=0.94)
                wp = self.w_para_b[(fol, pi)]
                bg2 = self._reorder_bg(rp2, lambda w: self.enc2.w2me_slot[w][3], sc2 + 50000)
                cb2 = self._make_cbits(sc2 + 70000, sum(len(ln) for ln in bg2) + 10, p_one=self.enc2.p_clitic_one)
                c2, _ = self.enc2.enc_para(bg2, cb2, wp, sc2)
                f2.append(c2)
                sc2 += 1
            corps["BALANCED_M1700_LAT3TR_LOSSLESS_RT"][fol] = f2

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
    print("=== ASTROLAB LAB W26: BANDED M-CAPACITY PROFILE, 2x2 core_Dir/head|E ANATOMY & 3 BALANCED ~1700-M LOSSLESS WHEELS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    it3_corp, it3_meta = w25.build_itamed_3sec_corpus(b_zl, meta_zl)
    reglue_zl, _ = w16.apply_reglue_counterfactual(b_zl, "REGLUE_LRS")

    check_zero_h_artifacts(b_zl, "B_ZL")
    check_zero_h_artifacts(b_it, "B_IT")

    # ==================================================================================
    # PART 1: FORENSIC M-CAPACITY PROFILE & 2x2 core_Dir / head|E ANATOMY IN CURRIER B
    # ==================================================================================
    print("\n=== PART 1.1: BANDED M-CAPACITY PROFILE (B1 >=100 .. Hapax 1) IN CURRIER B (ZL, IT, REGLUE_ZL) ===", flush=True)
    print_banded_m_capacity_profile(b_zl, "B_ZL")
    print_banded_m_capacity_profile(b_it, "B_IT")
    print_banded_m_capacity_profile(reglue_zl, "REGLUE_ZL")

    print("\n=== PART 1.2: 2x2 PAIR MATRIX (B1xB1 .. nonB1xnonB1) OF core_Dir_opt & P=='' head|E IN CURRIER B ===", flush=True)
    dissect_core_dir_and_head_2x2(b_zl, "B_ZL")
    dissect_core_dir_and_head_2x2(b_it, "B_IT")
    dissect_core_dir_and_head_2x2(reglue_zl, "REGLUE_ZL")
    run_part1_clean_anchors(b_zl)
    print(f"  [Part 1 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 STRICTLY 100% LOSSLESS (200/200 RT, ZERO SAT) BALANCED ~1,700-M WHEELS
    # ==================================================================================
    lab = W26BalancedM1700Lab(b_zl, meta_zl, lat_by_tr, lat_prose, it3_corp, it3_meta)
    print(
        f"\nPart 2 100% Lossless Balanced ~1,700-M Banks (0 SAT, 0 LOSSY_ABBREV, 0 P-load, 0 CLITIC overlap):\n"
        f"  Enc1 (ITAMED_3SEC): {lab.enc1.n_b1_m} B1 ({lab.enc1.n_b1_words} w) + {lab.enc1.n_mid_m} B2..B5 shared M ({lab.enc1.n_mid_words} w) + {lab.enc1.n_hap_m} Hapax M\n"
        f"  Enc2 (LAT_3TR):     {lab.enc2.n_b1_m} B1 ({lab.enc2.n_b1_words} w) + {lab.enc2.n_mid_m} B2..B5 shared M ({lab.enc2.n_mid_words} w) + {lab.enc2.n_hap_m} Hapax M\n"
        f"  Enc3 (ITAMED_3SEC): {lab.enc3.n_b1_m} B1 ({lab.enc3.n_b1_words} w, {len(lab.enc3.w2multi_heads)} multi-head E_{{t-1}}-routed) + {lab.enc3.n_mid_m} B2..B5 shared M + {lab.enc3.n_hap_m} Hapax M",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_metas, syn_stats = lab.generate_corpora()
    for nm in (
        "BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT",
        "BALANCED_M1700_LAT3TR_LOSSLESS_RT",
        "BALANCED_M1700_CORE_SEAM_ITAMED_RT",
    ):
        check_zero_h_artifacts(syn_models[nm], nm)
        print(f"  Generated {nm:<40}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT", syn_models["BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT"], syn_metas["BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT"]),
        ("BALANCED_M1700_LAT3TR_LOSSLESS_RT", syn_models["BALANCED_M1700_LAT3TR_LOSSLESS_RT"], syn_metas["BALANCED_M1700_LAT3TR_LOSSLESS_RT"]),
        ("BALANCED_M1700_CORE_SEAM_ITAMED_RT", syn_models["BALANCED_M1700_CORE_SEAM_ITAMED_RT"], syn_metas["BALANCED_M1700_CORE_SEAM_ITAMED_RT"]),
    )

    print("\n=== PART 2 BANDED M-CAPACITY & 2x2 core_Dir CHECK FOR THE 3 BALANCED WHEELS ===", flush=True)
    for nm in (
        "BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT",
        "BALANCED_M1700_LAT3TR_LOSSLESS_RT",
        "BALANCED_M1700_CORE_SEAM_ITAMED_RT",
    ):
        print_banded_m_capacity_profile(syn_models[nm], nm)
        dissect_core_dir_and_head_2x2(syn_models[nm], nm)

    def canon_b_split(w: str) -> tuple[str, str]:
        _, m, e = cached_pme(w)
        return m, e

    def canon_b_m(w: str) -> str:
        return cached_pme(w)[1]

    def id_w(w: str) -> str:
        return w

    pmaps_zl = w19.build_paradigm_maps(b_zl, min_freq=20)
    pmaps_it = w19.build_paradigm_maps(b_it, min_freq=20)

    print("\n=== SCORECARD 0: TOP-30 M, BANDED PB(B2..B5), BANDED S4_M, I(M;E), I(tail;E), N_eff(E|M), S1..S6 E|SAME_M & E|DIFF_M ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        rw = w24.quick_banded_pb_summary(corp, meta, id_w, n_null=30, seed=SEED + 1500 + ci)
        rm = w24.quick_banded_pb_summary(corp, meta, canon_b_m, n_null=30, seed=SEED + 1600 + ci)
        bsets = w24.build_m_band_sets(corp)
        s4_b1, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B1_TOP30"])
        s4_b23, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B2..B3(10-99)"])
        s4_b45, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B4..B5(2-9)"])
        s4_all, _, _ = w24.compute_banded_s4_m_ratio(corp, meta, bsets["B2..B5(2-99)"])
        print(
            f"  [BANDED] {cname:<40} | Top30M={rm['top30_pct']:5.2f}% TypW={int(rw['n_typ']):5d} TypM={int(rm['n_typ']):4d} "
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
            body_only=True, n_null=10, seed=SEED + 2000 + ci * 13,
        )
        obs = elad["obs"]
        sm_s = "->".join(f"{obs['SAME_M'][i]:4.1f}" for i in range(6))
        dm_s = "->".join(f"{obs['DIFF_M_ANY'][i]:4.1f}" for i in range(6))
        bif_s = w22.quick_bifolio_s4_vs_adj_check(corp, meta)
        print(
            f"    -> {cname:<40} E|SAME_M={sm_s}% | E|DIFF_M={dm_s}% (S1-S6={obs['DIFF_M_ANY'][0]-obs['DIFF_M_ANY'][5]:+.2f}pp) "
            f"| S1>WFOL={elad['g_s1_wfol_dm']:+.2f}pp(z={elad['z_wfol_s1_dm']:+.1f},p={elad['p_wfol_s1_dm']}/10) | {bif_s}",
            flush=True,
        )
    print(f"  [Scorecard 0 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 1: 13 SCALAR WALLS, CRYPTANALYTIC & RAW/CENTERED BG_r(L1..L6) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=2)
        for mode in ("strict", "broad"):
            w2c = w14.build_bg_map(corp, mode)
            bg = w15.eval_lag16_with_shuffle_null(corp, w2c, body_only=True, compressed_bg=False, n_rep=6, seed=SEED + 800)
            raw_s = ",".join(f"{bg[k]['r_raw']:+.3f}" for k in LAGS)
            cen_s = ",".join(f"{bg[k]['net_cen']:+.3f}" for k in LAGS)
            print(f"    -> {cname:<40} [{mode.upper():6s}] BG_raw(1..6)={raw_s} | BG_netCen(1..6)={cen_s}")
        grad_b = w15.positional_bg_gradient(corp, w14.build_bg_map(corp, "broad"))
        grad_s = "/".join(f"{x:.1f}%" for x in grad_b)
        print(
            f"    -> {cname:<40} | dH(P|M-1)={res_s['dh_pm']:+5.1f}mb | AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}% | "
            f"P(B|BG) L->R={grad_s}",
            flush=True,
        )
    print(f"  [Scorecard 1 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 2: em-seam-strict-first-glyph-wall & FWD/BWD ANATOMY ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.dissect_em_seam_anatomy(corp, cname, print_drivers=False)

    print("\n=== SCORECARD 3: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.eval_pem_coupling(corp, cname)

    print("\n=== SCORECARD 4: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===", flush=True)
    pme_cache: dict[str, tuple] = {}
    for cname, corp, _ in eval_corpora:
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        pme_cache[cname] = (pm, vm, ks)
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, cname, n_perm=15)

    print("\n=== SCORECARD 5: PART 1B P(E_a==E_b) vs DIFF_PARA_SAME_FOL (CROSS-PARA NULL) ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        w12.dissect_v4_keep_lag3_active_avoidance(corp, meta, cname, n_perm=40, seed=SEED + 900 + ci)

    print("\n=== SCORECARD 6: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===", flush=True)
    for cname, corp, meta in eval_corpora:
        pm, vm, ks = pme_cache[cname]
        w9.print_spatial_ladder(f"{cname} CANON_A", w9.compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))

    print("\n=== SCORECARD 7: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs CHAIN_WORDS) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.eval_stress_a_split_ppmi_svd(corp, cname, n_chain=2)

    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
