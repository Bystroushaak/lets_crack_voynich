#!/usr/bin/env python3
"""
W24:
  - Part 1: Forensic anatomy of the 2 layers of stems M in Currier B (ZL & IT, REGLUE_LRS,
    clean anchors f66r & f85r1) and a 15-genre historical cleartext benchmark in data/period/:
      1.1 Top-30 M stem table in B_ZL (freq, share%, cum%, len, N_eff(E|M), H(E|M), top2 E,
          dominant paradigm C0..C3) + summary for B_IT, REGLUE_ZL, f66r, f85r1.
      1.2 Banded S4_M & full [I681] quire-depth guard (W22, 200x opp-half leaf perms,
          [1, d, d^2] OLS detrend) separately for:
            - ALL_M (calibration vs W22),
            - B1_TOP30 / B1_GE100 (freq >= 100, ~72% tokens),
            - B2_B3 (freq 10..99, ~140 types),
            - B4_B5 (freq 2..9, ~400 types),
            - B2_B5 (freq 2..99, non-top30 recurring content stems)
          inside BALNEO (H2), STARS (H3), and ALL_B across B_ZL, B_IT, and REGLUE_ZL.
      1.3 Length profile by frequency band (B1, B2..B3, B4..B5, Hapax) and compositional
          decomposition of long-tail M (Hapax freq==1 and B4..B5 freq 2..9, len>=3):
          exact M_a + M_b (both in top-30 M), 1-atom + top-30 M / top-30 M + 1-atom,
          and 1-char bridge M_a + {e,o,a} + M_b against 100x length-matched unigram
          character & atom nulls from M's alphabet (plus LAT_3TR comparison and clean
          anchors f66r, f85r1).
      1.4 15-genre period benchmark (12 core requested genres + 3 medieval recipe/herbal
          lists >= 8k tok from data/period/): unified top30_M_share%, TypW, TypM,
          Hapax_W/M%, PB_W_WFOL(B2..B5), PB_W_WSEC(B2..B5), PB_M_WFOL(B2..B5),
          PB_M_WSEC(B2..B5) vs B_ZL, B_IT, REGLUE_ZL, REGLUE_IT.

  - Part 2: 3 strictly 100% LOSSLESS (200/200 EXACT RT, ZERO SAT, ZERO LOSSY_ABBREV_BOUND,
    ZERO P-load, 0% CANON_A leak, stateless w-free read()) low-core / dictionary-free
    encoders over authentic 15th-c cleartext against the complete 19-metric scorecard
    + banded PB_W/M(B2..B5) + banded S4_M:
      1. SMALL_CORE_ZIPF_COMPOUND_LOSSLESS_RT (raw 15th-c Latin LAT_3TR: top ~864 words
         1:1 in a compact 48-core M x 18 C0..C3 E grid with top-30 M ~70% tok, natural
         N_eff(E|M)~4-5 & ~35% bifolio-smooth stateless E-drift; rare words rank>864
         encoded compositionally in long-tail M_a+M_b + C0..C3 E).
      2. NO_DICT_CHAR_BLOCK_1TO1_LOSSLESS_RT (raw 15th-c Latin LAT_3TR, ZERO Latin
         dictionary: pure prefix-free char-block -> M + 17-rule word-end -> C0..C3 E
         with ~35% bifolio-smooth stateless E-drift, 1-Latin-word -> 1-B-word).
      3. SMALL_CORE_HERBAL_GENRE_LOSSLESS_RT (architecture #1 on the best herbal/recipe
         corpus >= 15k tok from Part 1.4 with lowest PB_WFOL(B2..B5) — comparing directly
         against continuous LAT_3TR).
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
w23 = _load_mod("w23_mod", "runs/neon_astrolab/2027-01-01_internal_m_collapse_and_m_modifier_wheel/machine.py")

SEED = 20270101 + 2424
LAGS = (1, 2, 3, 4, 5, 6)
CLITIC_SET = w17.CLITIC_SET
CLITIC_BY_FE = w17.CLITIC_BY_FE
ENDS_23 = w21.ENDS_23
E23_IDX = w21.E23_IDX
PERIOD_DIR = Path("~/public/tmp/voynich/data/period").expanduser()
_BENCH_STATE_RE = re.compile(r"(ch|sh)c([ktpf])h")
_ATOM_RE = re.compile(r"ckh|cth|cph|cfh|ch|sh|.")


@functools.lru_cache(maxsize=65536)
def cached_pme(w: str) -> tuple[str, str, str]:
    return w9.canon_pme_split(w, "CANON_A")


def is_canon_a_clean(tok: str) -> bool:
    if not tok:
        return False
    pr, m, en = cached_pme(tok)
    return pr + m + en == w9.unpack_bench_state(tok)


def _ent(ctr: collections.Counter) -> float:
    s = float(sum(ctr.values()))
    if s <= 0.0:
        return 0.0
    return -sum((c / s) * math.log2(c / s) for c in ctr.values() if c > 0)


def split_m_atoms(m: str) -> list[str]:
    return _ATOM_RE.findall(m) if m else []


def check_zero_h_artifacts(corp: dict[str, list[list[list[str]]]], label: str) -> int:
    sh_split_bad = 0
    for ps in corp.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    pr, m, en = cached_pme(w)
                    if (pr.endswith("s") and m.startswith("h")) or "h" in pr or "h" in en:
                        sh_split_bad += 1
    print(f"    CANON_A sh-intact check [{label}]: sh_split_or_PE_h_artifacts={sh_split_bad}")
    assert sh_split_bad == 0, f"CANON_A sh-intact failed on {label}: {sh_split_bad}"
    return sh_split_bad


# ======================================================================================
# PART 1.1: TOP-30 M ANATOMY TABLE IN CURRIER B (ZL, IT, REGLUE, ANCHORS)
# ======================================================================================

def run_part1_1_top30_m_table(
    b_zl: dict[str, list[list[list[str]]]],
    b_it: dict[str, list[list[list[str]]]],
    reglue_zl: dict[str, list[list[list[str]]]],
) -> tuple[set[str], dict[str, int]]:
    print("\n  [1.1] Top-30 Stems M Anatomy Table in B_ZL (+ B_IT, REGLUE_ZL, Clean Anchors f66r/f85r1):")
    check_zero_h_artifacts(b_zl, "B_ZL")
    check_zero_h_artifacts(b_it, "B_IT")

    pmaps = w19.build_paradigm_maps(b_zl, min_freq=20)
    end_to_c4 = pmaps["end_to_c"][4]
    stem_to_c4 = pmaps["stem_to_c"][4]

    mc: collections.Counter[str] = collections.Counter()
    by_m_e: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    n_tot = 0
    for ps in b_zl.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    _, m, en = cached_pme(w)
                    mc[m] += 1
                    by_m_e[m][en] += 1
                    n_tot += 1

    print(
        f"    {'Rk':>2} {'M':<8} {'Freq':>5} {'Shr%':>5} {'Cum%':>6} {'Len':>3} {'Atm':>3} | "
        f"{'H(E|M)':>6} {'Neff':>5} | {'C_par':>5} {'DomC%':>6} {'TailC':>5} | Top-3 Endings"
    )
    print("    " + "-" * 96)
    cum = 0
    top30_set: set[str] = set()
    for rk, (m, cnt) in enumerate(mc.most_common(30), start=1):
        top30_set.add(m)
        cum += cnt
        ce = by_m_e[m]
        he = _ent(ce)
        neff = 2.0 ** he
        c_cnt: collections.Counter[int] = collections.Counter()
        for en, ec in ce.items():
            c_cnt[end_to_c4.get(en, 0)] += ec
        dom_c, dom_n = c_cnt.most_common(1)[0]
        dom_pct = 100.0 * dom_n / max(1, cnt)
        c_par = stem_to_c4.get(m, dom_c)
        tc = w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(m), -1)
        top3_s = ", ".join(f"{en or '<bare>'}:{100.0*ec/cnt:.0f}%" for en, ec in ce.most_common(3))
        print(
            f"    {rk:2d} {m or '<empty>':<8} {cnt:5d} {100.0*cnt/n_tot:5.2f} {100.0*cum/n_tot:6.2f} "
            f"{len(m):3d} {len(split_m_atoms(m)):3d} | {he:6.2f} {neff:5.2f} | "
            f"  C{c_par}  {dom_pct:5.1f}%   C{tc if tc>=0 else '?'}  | {top3_s}"
        )

    for nm, corp in (("B_ZL", b_zl), ("B_IT", b_it), ("REGLUE_ZL", reglue_zl)):
        ms = [cached_pme(w)[1] for ps in corp.values() for p in ps for ln in p for w in ln]
        c_m = collections.Counter(ms)
        tot = len(ms)
        t30 = sum(v for _, v in c_m.most_common(30))
        ge100_n = sum(1 for v in c_m.values() if v >= 100)
        ge100_t = sum(v for v in c_m.values() if v >= 100)
        b23_n = sum(1 for v in c_m.values() if 10 <= v <= 99)
        b23_t = sum(v for v in c_m.values() if 10 <= v <= 99)
        b45_n = sum(1 for v in c_m.values() if 2 <= v <= 9)
        b45_t = sum(v for v in c_m.values() if 2 <= v <= 9)
        hap_n = sum(1 for v in c_m.values() if v == 1)
        print(
            f"    Summary {nm:<10}: N={tot:5d} TypM={len(c_m):4d} | "
            f"top30={100*t30/tot:5.2f}% | B1(>=100): {ge100_n:2d} typ ({100*ge100_t/tot:5.2f}%) | "
            f"B2..B3(10..99): {b23_n:3d} typ ({100*b23_t/tot:5.2f}%) | "
            f"B4..B5(2..9): {b45_n:3d} typ ({100*b45_t/tot:5.2f}%) | "
            f"Hapax(1): {hap_n:4d} typ ({100*hap_n/len(c_m):5.1f}% typ, {100*hap_n/tot:4.2f}% tok)"
        )

    for pg in ("f66r", "f85r1"):
        cl_lines = harness.load_clean(pg, min_words=3)
        ws = [w for cl in cl_lines for raw_w in cl.words for w in raw_w.split(",") if w]
        ms = [cached_pme(w)[1] for w in ws]
        in_t30 = sum(1 for m in ms if m in top30_set)
        c_loc = collections.Counter(ms)
        hap_loc = sum(1 for v in c_loc.values() if v == 1)
        print(
            f"    Clean Anchor {pg:<5}: N={len(ms):3d} TypM={len(c_loc):3d} | "
            f"in_B_ZL_top30={in_t30}/{len(ms)} ({100*in_t30/max(1,len(ms)):.1f}%) | "
            f"local_HapM={hap_loc}/{len(c_loc)} ({100*hap_loc/max(1,len(c_loc)):.1f}%)"
        )
    return top30_set, dict(mc)


# ======================================================================================
# PART 1.2: BANDED S4_M & [I681] QUIRE-DEPTH GUARD BY M FREQUENCY BAND
# ======================================================================================

def compute_banded_s4_m_ratio(
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    keep_m: set[str],
    sec_filter: str | None = None,
    hand_filter: str | None = None,
) -> tuple[float, int, int]:
    fols = [
        f for f in sorted(corp.keys(), key=w21.fol_codic_key)
        if (sec_filter is None or meta[f]["section"] == sec_filter)
        and (hand_filter is None or meta[f]["hand"] == hand_filter)
    ]
    m2i: dict[str, int] = {}
    fol_vecs: list[collections.Counter[int]] = []
    fol_n: list[int] = []
    for f in fols:
        cnt: collections.Counter[int] = collections.Counter()
        tot = 0
        for p in corp[f]:
            lns = p[1:] if len(p) > 1 else p
            for ln in lns:
                for w in ln:
                    _, m, _ = cached_pme(w)
                    if m in keep_m:
                        mi = m2i.setdefault(m, len(m2i))
                        cnt[mi] += 1
                        tot += 1
        fol_vecs.append(cnt)
        fol_n.append(tot)

    s4_hit = s4_den = s5_hit = s5_den = 0.0
    n_tok_used = sum(fol_n)
    for i in range(len(fols)):
        ci, ni = fol_vecs[i], fol_n[i]
        if ni == 0:
            continue
        mi_m = meta[fols[i]]
        for j in range(i + 1, len(fols)):
            cj, nj = fol_vecs[j], fol_n[j]
            if nj == 0:
                continue
            mj_m = meta[fols[j]]
            if mi_m["section"] != mj_m["section"] or mi_m["leaf"] == mj_m["leaf"]:
                continue
            den = float(ni * nj)
            a, b = (cj, ci) if len(ci) > len(cj) else (ci, cj)
            hit = float(sum(v * b[k] for k, v in a.items() if k in b))
            if mi_m["bifolio"] == mj_m["bifolio"]:
                s4_hit += hit
                s4_den += den
            else:
                s5_hit += hit
                s5_den += den
    if s4_den <= 0.0 or s5_hit <= 0.0:
        return float("nan"), len(m2i), n_tok_used
    return (s4_hit / s4_den) / (s5_hit / s5_den), len(m2i), n_tok_used


def run_banded_i681_s4_m_block(
    label: str,
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    band_sets: dict[str, set[str]],
    sec_name: str,
    hand_filter: str | None = None,
    n_perm: int = 200,
    seed: int = SEED + 200,
) -> dict[str, dict[str, float]]:
    """
    Runs the exact W22 [I681] quire-depth guard (SAME_BIF_NONADJ vs FAKE_SYM_DDEPTH_1 &
    OPP_SIDE_DDEPTH_GE2, 200x opposite-half leaf permutations, [1, d, d^2] OLS detrending)
    independently for each stem frequency band (ALL_M, B1_TOP30, B2..B3, B4..B5, B2..B5).
    """
    fols = [
        f for f in sorted(corp.keys(), key=w21.fol_codic_key)
        if (sec_name == "ALL_B" or meta[f]["section"] == sec_name)
        and (hand_filter is None or meta[f]["hand"] == hand_filter)
    ]
    n_f = len(fols)
    d_out, d_cen, sides = w22.compute_quire_sides_and_depths(fols, meta)
    leaves = [meta[f]["leaf"] for f in fols]
    quires = [meta[f]["quire"] for f in fols]
    secs = [meta[f]["section"] for f in fols]

    # Build opposite-side pair categories within the SAME quire (essential for ALL_B!)
    prs_bif_na: list[tuple[int, int]] = []
    prs_fake1: list[tuple[int, int]] = []
    prs_opp2: list[tuple[int, int]] = []
    for i in range(n_f):
        for j in range(i + 1, n_f):
            if quires[i] != quires[j] or secs[i] != secs[j] or leaves[i] == leaves[j]:
                continue
            if sides[i] == sides[j]:
                continue
            dd = abs(d_cen[i] - d_cen[j])
            df = j - i
            if dd == 0 and df > 1:
                prs_bif_na.append((i, j))
            elif dd == 1:
                prs_fake1.append((i, j))
            elif dd >= 2:
                prs_opp2.append((i, j))

    # Build 200x opposite-half leaf permutations (permuting side-1 leaves WITHIN each quire!)
    leaf_to_fidxs: dict[str, list[int]] = collections.defaultdict(list)
    by_q_s1_leaves: dict[str, list[str]] = collections.defaultdict(list)
    for fi, lf in enumerate(leaves):
        if lf not in leaf_to_fidxs and sides[fi] == 1:
            by_q_s1_leaves[quires[fi]].append(lf)
        leaf_to_fidxs[lf].append(fi)

    rng = np.random.default_rng(seed)
    s1_perms: list[np.ndarray] = []
    for _ in range(n_perm):
        perm_f = np.arange(n_f, dtype=np.int64)
        for q, lfs in by_q_s1_leaves.items():
            if len(lfs) < 2:
                continue
            p_s1 = rng.permutation(len(lfs))
            for k_new, k_old in enumerate(p_s1):
                l_new = leaf_to_fidxs[lfs[k_new]]
                l_old = leaf_to_fidxs[lfs[k_old]]
                for a_idx, fi_new in enumerate(l_new):
                    perm_f[fi_new] = l_old[a_idx % len(l_old)]
        s1_perms.append(perm_f)
    perms_arr = np.stack(s1_perms, axis=0)  # (n_perm, n_f)

    # Pre-extract body_only stems per folio
    fol_ms: list[list[str]] = []
    for f in fols:
        ms = []
        for p in corp[f]:
            lns = p[1:] if len(p) > 1 else p
            for ln in lns:
                for w in ln:
                    ms.append(cached_pme(w)[1])
        fol_ms.append(ms)

    # Per-quire [1, d, d^2] OLS detrend helper
    q_groups: dict[str, list[int]] = collections.defaultdict(list)
    for fi, q in enumerate(quires):
        q_groups[q].append(fi)
    d_arr = np.array(d_cen, dtype=np.float64)

    ia_b = np.array([p[0] for p in prs_bif_na], dtype=np.int64)
    ja_b = np.array([p[1] for p in prs_bif_na], dtype=np.int64)
    ia_f = np.array([p[0] for p in prs_fake1], dtype=np.int64)
    ja_f = np.array([p[1] for p in prs_fake1], dtype=np.int64)
    ia_o = np.array([p[0] for p in prs_opp2], dtype=np.int64)
    ja_o = np.array([p[1] for p in prs_opp2], dtype=np.int64)

    print(
        f"\n    --- [I681] Banded S4_M Guard: {label} (N_fol={n_f}, pairs BIF_NA={len(prs_bif_na)}, "
        f"FAKE_dD1={len(prs_fake1)}, OPP_dD>=2={len(prs_opp2)}, {n_perm}x opp-half perms) ---"
    )
    print(
        f"      {'Band':<12} {'Typ':>4} {'Tok':>5} {'S4_rat':>6} | "
        f"{'cenCos(B/F1/O2)':>18} {'d_cc(p)':>12} | "
        f"{'detCos(B/F1/O2)':>18} {'d_det(p)':>12} | "
        f"{'Jacc(B/F1)':>13} {'d_J(p)':>11} | {'P_coin(B/F1) dP(p)':>20}"
    )

    out_res: dict[str, dict[str, float]] = {}
    for bnm, keep_m in band_sets.items():
        s4_r, n_typ_b, n_tok_b = compute_banded_s4_m_ratio(
            corp, meta, keep_m,
            sec_filter=None if sec_name == "ALL_B" else sec_name,
            hand_filter=hand_filter,
        )
        m2i: dict[str, int] = {}
        for ms in fol_ms:
            for m in ms:
                if m in keep_m and m not in m2i:
                    m2i[m] = len(m2i)
        V = len(m2i)
        if V < 2 or not prs_bif_na or not prs_fake1:
            print(f"      {bnm:<12} {V:4d} {n_tok_b:5d}    --  | insufficient data")
            continue

        C = np.zeros((n_f, V), dtype=np.float64)
        B = np.zeros((n_f, V), dtype=np.float64)
        for fi, ms in enumerate(fol_ms):
            for m in ms:
                mi = m2i.get(m)
                if mi is not None:
                    C[fi, mi] += 1.0
                    B[fi, mi] = 1.0
        row_sums = C.sum(axis=1)
        P = C / np.maximum(row_sums[:, None], 1.0)

        # Centered cosine (global within subset, matching W22)
        Xm = P - P.mean(axis=0)
        Xm_u = Xm / np.maximum(np.linalg.norm(Xm, axis=1, keepdims=True), 1e-12)
        sim_cc = Xm_u @ Xm_u.T

        # [1, d, d^2] detrended cosine (within each quire)
        Xdet = np.zeros_like(P)
        for q, idxs in q_groups.items():
            idx_a = np.array(idxs, dtype=np.int64)
            Pq = P[idx_a]
            if len(idxs) >= 4 and len(set(d_arr[idx_a].tolist())) >= 3:
                Zq = np.column_stack([np.ones(len(idxs)), d_arr[idx_a], d_arr[idx_a] ** 2])
                Xdet[idx_a] = Pq - Zq @ np.linalg.lstsq(Zq, Pq, rcond=None)[0]
            else:
                Xdet[idx_a] = Pq - Pq.mean(axis=0)
        Xdet_u = Xdet / np.maximum(np.linalg.norm(Xdet, axis=1, keepdims=True), 1e-12)
        sim_det = Xdet_u @ Xdet_u.T

        # Jaccard
        inter = B @ B.T
        sz = B.sum(axis=1)
        sim_j = inter / np.maximum(sz[:, None] + sz[None, :] - inter, 1.0)

        # Exact coincidence probability matrix (P_i . P_j) weighted or unweighted per folio pair
        sim_coin = (P @ P.T) * 100.0

        def eval_mat_contrast(M: np.ndarray) -> tuple[float, float, float, float, int]:
            vb = float(M[ia_b, ja_b].mean())
            vf = float(M[ia_f, ja_f].mean())
            vo = float(M[ia_o, ja_o].mean()) if len(ia_o) else float("nan")
            diff = vb - vf
            # Vectorized permutation contrast across all n_perm opp-half perms!
            mb_p = M[perms_arr[:, ia_b], perms_arr[:, ja_b]].mean(axis=1)
            mf_p = M[perms_arr[:, ia_f], perms_arr[:, ja_f]].mean(axis=1)
            p_hi = int(np.sum((mb_p - mf_p) >= diff))
            return vb, vf, vo, diff, p_hi

        cc_b, cc_f, cc_o, d_cc, p_cc = eval_mat_contrast(sim_cc)
        dt_b, dt_f, dt_o, d_dt, p_dt = eval_mat_contrast(sim_det)
        jc_b, jc_f, _, d_jc, p_jc = eval_mat_contrast(sim_j)
        co_b, co_f, _, d_co, p_co = eval_mat_contrast(sim_coin)

        print(
            f"      {bnm:<12} {V:4d} {n_tok_b:5d} {s4_r:5.2f}x | "
            f"{cc_b:+.2f}/{cc_f:+.2f}/{cc_o:+.2f} {d_cc:+.3f}(p={p_cc:3d}) | "
            f"{dt_b:+.2f}/{dt_f:+.2f}/{dt_o:+.2f} {d_dt:+.3f}(p={p_dt:3d}) | "
            f"{jc_b:.3f}/{jc_f:.3f} {d_jc:+.3f}({p_jc:3d}) | "
            f"{co_b:5.2f}/{co_f:5.2f} {d_co:+5.2f}({p_co:3d})"
        )
        out_res[bnm] = {
            "s4_ratio": s4_r, "n_typ": float(V), "n_tok": float(n_tok_b),
            "d_cc": d_cc, "p_cc": float(p_cc),
            "d_det": d_dt, "p_det": float(p_dt),
            "d_jacc": d_jc, "p_jacc": float(p_jc),
            "d_coin": d_co, "p_coin": float(p_co),
        }
    return out_res


def build_m_band_sets(corp: dict[str, list[list[list[str]]]]) -> dict[str, set[str]]:
    mc = collections.Counter(
        cached_pme(w)[1] for ps in corp.values() for p in ps for ln in p for w in ln
    )
    top30 = {m for m, _ in mc.most_common(30)}
    return {
        "ALL_M": set(mc.keys()),
        "B1_TOP30": top30,
        "B1_GE100": {m for m, c in mc.items() if c >= 100},
        "B2..B3(10-99)": {m for m, c in mc.items() if 10 <= c <= 99},
        "B4..B5(2-9)": {m for m, c in mc.items() if 2 <= c <= 9},
        "B2..B5(2-99)": {m for m, c in mc.items() if m not in top30 and c >= 2},
    }


def run_part1_2_banded_s4_m_i681(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    reglue_zl: dict[str, list[list[list[str]]]],
) -> None:
    print("\n  [1.2] Banded S4_M & [I681] Quire-Depth Guard (200x opp-half perms, [1,d,d^2] detrend):")
    for idx, (tr_lbl, corp, meta) in enumerate((
        ("B_ZL", b_zl, meta_zl),
        ("B_IT", b_it, meta_it),
        ("REGLUE_ZL", reglue_zl, meta_zl),
    )):
        bsets = build_m_band_sets(corp)
        run_banded_i681_s4_m_block(f"{tr_lbl} BALNEO(H2)", corp, meta, bsets, "BALNEO", "H2", n_perm=200, seed=SEED + 210 + idx)
        run_banded_i681_s4_m_block(f"{tr_lbl} STARS(H3)", corp, meta, bsets, "STARS", "H3", n_perm=200, seed=SEED + 220 + idx)
        run_banded_i681_s4_m_block(f"{tr_lbl} ALL_B(within-Q)", corp, meta, bsets, "ALL_B", None, n_perm=200, seed=SEED + 230 + idx)


# ======================================================================================
# PART 1.3: COMPOSITIONAL ANATOMY OF LONG-TAIL M VS 100x LENGTH-MATCHED UNIGRAM NULLS
# ======================================================================================

def _decompose_m_flags(
    m: str,
    top30_ne: set[str],
    atoms_set: set[str],
    chars_set: set[str],
) -> tuple[bool, bool, bool, bool, str]:
    L = len(m)
    is_2t30 = False
    is_at30 = False
    is_ch30 = False
    is_bridge = False
    ex_str = ""
    for i in range(1, L):
        a, b = m[:i], m[i:]
        if a in top30_ne and b in top30_ne:
            is_2t30 = True
            ex_str = f"{a}+{b}"
            break
    for i in range(1, L):
        a, b = m[:i], m[i:]
        if (a in atoms_set and b in top30_ne) or (a in top30_ne and b in atoms_set):
            is_at30 = True
            if not ex_str:
                ex_str = f"{a}+{b}"
            break
    for i in range(1, L):
        a, b = m[:i], m[i:]
        if (a in chars_set and b in top30_ne) or (a in top30_ne and b in chars_set):
            is_ch30 = True
            break
    if L >= 3:
        for i in range(1, L - 1):
            if m[i] in ("e", "o", "a"):
                a, b = m[:i], m[i + 1 :]
                if a in top30_ne and b in top30_ne:
                    is_bridge = True
                    if not ex_str:
                        ex_str = f"{a}+{m[i]}+{b}"
                    break
    return is_2t30, is_at30, is_ch30, is_bridge, ex_str


def eval_compositional_tail(
    label: str,
    mc: collections.Counter[str],
    is_voynich: bool = True,
    n_null: int = 100,
    seed: int = SEED + 300,
) -> dict[str, object]:
    top30_ne = {m for m, _ in mc.most_common(30) if m}
    # Length stats across bands
    bands_def = (
        ("B1_TOP30", [m for m in mc if m in top30_ne]),
        ("B2..B3(10-99)", [m for m, c in mc.items() if m not in top30_ne and 10 <= c <= 99]),
        ("B4..B5(2-9)", [m for m, c in mc.items() if m not in top30_ne and 2 <= c <= 9]),
        ("HAPAX(1)", [m for m, c in mc.items() if c == 1]),
    )
    print(f"\n    --- Compositional Tail Anatomy: {label} (TypM={len(mc)}, top30_nonempty={len(top30_ne)}) ---")
    len_parts = []
    for bnm, ms in bands_def:
        if not ms:
            continue
        ml_c = statistics.fmean(len(m) for m in ms)
        ml_a = statistics.fmean(len(split_m_atoms(m)) for m in ms) if is_voynich else ml_c
        len_parts.append(f"{bnm}: n={len(ms):4d} lenC={ml_c:.2f} lenA={ml_a:.2f}")
    print("      Mean M length: " + " | ".join(len_parts))

    # Build empirical character & atom distributions from ALL M types (type-weighted & token-weighted -> use type-weighted of target alphabet + also report token-weighted)
    char_ctr_typ: collections.Counter[str] = collections.Counter()
    atom_ctr_typ: collections.Counter[str] = collections.Counter()
    char_ctr_tok: collections.Counter[str] = collections.Counter()
    for m, c in mc.items():
        if not m:
            continue
        char_ctr_typ.update(m)
        for ch in m:
            char_ctr_tok[ch] += c
        if is_voynich:
            atom_ctr_typ.update(split_m_atoms(m))
        else:
            atom_ctr_typ.update(m)

    chars_list = list(char_ctr_typ.keys())
    chars_w_typ = np.array([char_ctr_typ[x] for x in chars_list], dtype=np.float64)
    chars_w_typ /= chars_w_typ.sum()
    chars_w_tok = np.array([char_ctr_tok[x] for x in chars_list], dtype=np.float64)
    chars_w_tok /= chars_w_tok.sum()

    atoms_list = list(atom_ctr_typ.keys())
    atoms_w_typ = np.array([atom_ctr_typ[x] for x in atoms_list], dtype=np.float64)
    atoms_w_typ /= atoms_w_typ.sum()

    atoms_set = set(atoms_list)
    chars_set = set(chars_list)
    rng = np.random.default_rng(seed)

    def eval_list(target_ms: list[str], bnm: str) -> None:
        ms3 = [m for m in target_ms if len(m) >= 3]
        N = len(ms3)
        if N < 10:
            return
        obs_2t = obs_at = obs_ch = obs_un = obs_br = 0
        examples = []
        for m in ms3:
            f2, fa, fc, fb, ex = _decompose_m_flags(m, top30_ne, atoms_set, chars_set)
            obs_2t += int(f2)
            obs_at += int(fa)
            obs_ch += int(fc)
            obs_un += int(f2 or fa)
            obs_br += int(f2 or fb)
            if f2 and len(examples) < 8:
                examples.append(f"{m}={ex}")

        lens_c = [len(m) for m in ms3]
        lens_a = [len(split_m_atoms(m)) for m in ms3] if is_voynich else lens_c
        # Length-matched nulls: (A) Type-weighted Char Unigram, (B) Token-weighted Char Unigram, (C) Type-weighted Atom Unigram
        def run_null(syms: list[str], probs: np.ndarray, lengths: list[int], tag: str):
            r2, ra, rc, ru, rb = [], [], [], [], []
            tot_len = sum(lengths)
            for _ in range(n_null):
                draws = rng.choice(len(syms), size=tot_len, p=probs)
                pos = 0
                c2 = ca = cc = cu = cb = 0
                for L in lengths:
                    s = "".join(syms[int(idx)] for idx in draws[pos : pos + L])
                    pos += L
                    f2, fa, fc, fb, _ = _decompose_m_flags(s, top30_ne, atoms_set, chars_set)
                    c2 += int(f2)
                    ca += int(fa)
                    cc += int(fc)
                    cu += int(f2 or fa)
                    cb += int(f2 or fb)
                r2.append(100.0 * c2 / N)
                ra.append(100.0 * ca / N)
                rc.append(100.0 * cc / N)
                ru.append(100.0 * cu / N)
                rb.append(100.0 * cb / N)

            def fmt_stat(ov: float, arr: list[float]) -> str:
                mu = statistics.fmean(arr)
                sd = statistics.stdev(arr) if len(arr) > 1 else 1e-9
                z = (ov - mu) / max(1e-9, sd)
                p = sum(1 for x in arr if x >= ov)
                return f"{ov:5.1f}% vs {mu:5.1f}% (z={z:+5.1f},p={p:3d})"

            print(
                f"        {bnm:<13} [{tag:<12}] (N={N:4d}): "
                f"2xTOP30={fmt_stat(100*obs_2t/N, r2)} | "
                f"1ATM+T30={fmt_stat(100*obs_at/N, ra)} | "
                f"2T30|1ATM={fmt_stat(100*obs_un/N, ru)} | "
                f"2T30|BR={fmt_stat(100*obs_br/N, rb)}"
            )

        run_null(chars_list, chars_w_typ, lens_c, "CHAR_UNI_TYP")
        run_null(chars_list, chars_w_tok, lens_c, "CHAR_UNI_TOK")
        if is_voynich:
            run_null(atoms_list, atoms_w_typ, lens_a, "ATOM_UNI_TYP")
        if examples:
            print(f"        {bnm:<13} 2xTOP30 examples: {', '.join(examples)}")

    for bnm, ms in bands_def[1:]:
        eval_list(ms, bnm)
    return {"top30_ne": top30_ne, "atoms_set": atoms_set, "chars_set": chars_set}


def run_part1_3_compositional_tail(
    b_zl: dict[str, list[list[list[str]]]],
    b_it: dict[str, list[list[list[str]]]],
    reglue_zl: dict[str, list[list[list[str]]]],
    lat_prose: dict[str, list[list[list[str]]]],
) -> None:
    print("\n  [1.3] Compositional Decomposition of Long-Tail M (len>=3) vs 100x Length-Matched Unigram Nulls:")
    mc_zl = collections.Counter(cached_pme(w)[1] for ps in b_zl.values() for p in ps for ln in p for w in ln)
    mc_it = collections.Counter(cached_pme(w)[1] for ps in b_it.values() for p in ps for ln in p for w in ln)
    mc_rg = collections.Counter(cached_pme(w)[1] for ps in reglue_zl.values() for p in ps for ln in p for w in ln)
    mc_lat = collections.Counter(w20.split_latin_morph_lossless(w)[0] for ps in lat_prose.values() for p in ps for ln in p for w in ln)

    info_zl = eval_compositional_tail("B_ZL", mc_zl, is_voynich=True, n_null=100, seed=SEED + 310)
    eval_compositional_tail("B_IT", mc_it, is_voynich=True, n_null=100, seed=SEED + 320)
    eval_compositional_tail("REGLUE_ZL", mc_rg, is_voynich=True, n_null=100, seed=SEED + 330)
    eval_compositional_tail("LAT_3TR (MRPH)", mc_lat, is_voynich=False, n_null=100, seed=SEED + 340)

    # Clean anchors f66r & f85r1 checked against global B_ZL top30_ne
    top30_ne = info_zl["top30_ne"]
    atoms_set = info_zl["atoms_set"]
    chars_set = info_zl["chars_set"]
    print("\n    --- Clean Anchors (f66r & f85r1) Long-Tail M (not in B_ZL top-30, len>=3) ---")
    for pg in ("f66r", "f85r1"):
        cl_lines = harness.load_clean(pg, min_words=3)
        ws = [w for cl in cl_lines for raw_w in cl.words for w in raw_w.split(",") if w]
        ms_loc = collections.Counter(cached_pme(w)[1] for w in ws)
        tail_all = [m for m in ms_loc if m not in top30_ne and len(m) >= 3]
        tail_hap = [m for m, c in ms_loc.items() if c == 1 and m not in top30_ne and len(m) >= 3]
        for tag, lst in (("NON_TOP30", tail_all), ("LOC_HAPAX", tail_hap)):
            n = len(lst)
            c2 = ca = cu = cb = 0
            exs = []
            for m in lst:
                f2, fa, _, fb, ex = _decompose_m_flags(m, top30_ne, atoms_set, chars_set)
                c2 += int(f2)
                ca += int(fa)
                cu += int(f2 or fa)
                cb += int(f2 or fb)
                if (f2 or fa) and len(exs) < 8:
                    exs.append(f"{m}={ex}")
            print(
                f"      {pg:<5} {tag:<9} (N={n:3d}): 2xTOP30={c2:2d}({100*c2/max(1,n):4.1f}%) | "
                f"1ATM+T30={ca:2d}({100*ca/max(1,n):4.1f}%) | UNION={cu:2d}({100*cu/max(1,n):4.1f}%) | "
                f"2T30|BR={cb:2d}({100*cb/max(1,n):4.1f}%) | ex: {', '.join(exs[:6])}"
            )


# ======================================================================================
# PART 1.4: 15-GENRE HISTORICAL CLEARTEXT BENCHMARK (ZIPF CORE M & BANDED PB B2..B5)
# ======================================================================================

def load_period_aligned(
    filename: str,
    b_shape: list[list[list[int]]],
    b_fols_sorted: list[str],
    meta_zl: dict[str, dict[str, str]],
    target_n: int,
    force_fixed: bool = False,
) -> tuple[dict[str, list[list[list[str]]]], dict[str, dict[str, str]], str]:
    txt = (PERIOD_DIR / filename).read_text(encoding="utf-8", errors="replace")
    raw_paras = [w17.normalize_historical_words(pg) for pg in re.split(r"\n\s*\n", txt) if pg.strip()]
    raw_paras = [pg for pg in raw_paras if pg]
    corp, ptag = w17.build_aligned_corpus(raw_paras, b_shape, target_n, force_fixed=force_fixed)
    m_out: dict[str, dict[str, str]] = {}
    for i, f in enumerate(sorted(corp.keys())):
        bf = b_fols_sorted[min(i, len(b_fols_sorted) - 1)]
        m_out[f] = dict(meta_zl[bf])
    return corp, m_out, ptag


def quick_banded_pb_summary(
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    extract_fn,
    n_null: int = 50,
    seed: int = SEED + 400,
) -> dict[str, float]:
    """Silent vectorized frequency-banded LAG>=3 PB (B2..B5 freq 2..99) against WFOL & WSEC."""
    raw_fols = sorted(corp.keys())
    counts: collections.Counter[str] = collections.Counter()
    fol_paras_str: list[tuple[str, str, list[list[str]]]] = []
    for f in raw_fols:
        sec = meta[f]["section"]
        ps_out = [[extract_fn(w) for ln in p for w in ln] for p in corp[f]]
        for seq in ps_out:
            counts.update(seq)
        fol_paras_str.append((f, sec, ps_out))

    n_tok = sum(counts.values())
    n_typ = len(counts)
    top30_sh = 100.0 * sum(c for _, c in counts.most_common(30)) / max(1, n_tok)
    hap_pct = 100.0 * sum(1 for c in counts.values() if c == 1) / max(1, n_typ)

    tok2id: dict[str, int] = {}
    band_l: list[int] = []
    for tok, c in counts.items():
        tok2id[tok] = len(tok2id)
        band_l.append(w23._freq_band_idx(c))
    n_vocab = len(tok2id)
    band_of_id = np.array(band_l, dtype=np.int64)

    tok_arr_l: list[int] = []
    para_arr_l: list[int] = []
    fol_spans: list[tuple[int, int, bool]] = []
    sec_fol_idx: dict[str, list[int]] = collections.defaultdict(list)
    pid = 0
    for fi, (_, sec, ps) in enumerate(fol_paras_str):
        start = len(tok_arr_l)
        ok_f = len(ps) >= 2
        for seq in ps:
            for t in seq:
                tok_arr_l.append(tok2id[t])
                para_arr_l.append(pid if ok_f else -1)
            pid += 1
        end = len(tok_arr_l)
        fol_spans.append((start, end, ok_f))
        sec_fol_idx[sec].append(fi)

    tok_obs = np.array(tok_arr_l, dtype=np.int64)
    para_arr = np.array(para_arr_l, dtype=np.int64)
    valid_idx = np.nonzero(para_arr >= 0)[0]
    para_v = para_arr[valid_idx]
    V_shift = n_vocab + 1
    para_v_shift = para_v * V_shift
    same_p1 = (para_v[:-1] == para_v[1:])
    same_p2 = (para_v[:-2] == para_v[2:])
    sec_indices = [
        np.concatenate([np.arange(fol_spans[fi][0], fol_spans[fi][1], dtype=np.int64) for fi in fis])
        for fis in sec_fol_idx.values()
    ]

    def eval_lag3_bands(arr_full: np.ndarray) -> np.ndarray:
        tv = arr_full[valid_idx]
        keys = para_v_shift + tv
        keys.sort()
        diffs = np.nonzero(keys[1:] != keys[:-1])[0] + 1
        starts = np.empty(len(diffs) + 1, dtype=np.int64)
        starts[0] = 0
        starts[1:] = diffs
        ends = np.empty(len(diffs) + 1, dtype=np.int64)
        ends[:-1] = diffs
        ends[-1] = len(keys)
        cnts = ends - starts
        dup = cnts >= 2
        if np.any(dup):
            c_d = cnts[dup]
            t_d = keys[starts[dup]] % V_shift
            b_d = band_of_id[t_d]
            prs = (c_d * (c_d - 1)) >> 1
            all_b = np.bincount(b_d, weights=prs, minlength=6)[:5].astype(np.int64)
        else:
            all_b = np.zeros(5, dtype=np.int64)
        m1 = same_p1 & (tv[:-1] == tv[1:])
        m2 = same_p2 & (tv[:-2] == tv[2:])
        sub1 = np.bincount(band_of_id[tv[:-1][m1]], minlength=6)[:5] if np.any(m1) else 0
        sub2 = np.bincount(band_of_id[tv[:-2][m2]], minlength=6)[:5] if np.any(m2) else 0
        return all_b - sub1 - sub2

    obs_l3 = eval_lag3_bands(tok_obs)
    rng = np.random.default_rng(seed)
    wf_l3 = np.zeros((n_null, 5), dtype=np.int64)
    ws_l3 = np.zeros((n_null, 5), dtype=np.int64)
    sh = tok_obs.copy()
    active_spans = [(s, e) for s, e, ok in fol_spans if ok]
    for r in range(n_null):
        for s, e in active_spans:
            rng.shuffle(sh[s:e])
        wf_l3[r] = eval_lag3_bands(sh)
    sh_s = tok_obs.copy()
    sec_vals = [tok_obs[idx].copy() for idx in sec_indices]
    for r in range(n_null):
        for idx, vals in zip(sec_indices, sec_vals):
            rng.shuffle(vals)
            sh_s[idx] = vals
        ws_l3[r] = eval_lag3_bands(sh_s)

    o_c = int(obs_l3[1:5].sum())
    mf = float(wf_l3[:, 1:5].sum(axis=1).mean())
    ms = float(ws_l3[:, 1:5].sum(axis=1).mean())
    per_b_wf = [float(obs_l3[bi]) / max(1.0, float(wf_l3[:, bi].mean())) for bi in range(1, 5)]
    return {
        "n_tok": float(n_tok),
        "n_typ": float(n_typ),
        "top30_pct": top30_sh,
        "hap_pct": hap_pct,
        "pb_wf": o_c / max(1.0, mf),
        "pb_ws": o_c / max(1.0, ms),
        "b2_wf": per_b_wf[0],
        "b3_wf": per_b_wf[1],
        "b4_wf": per_b_wf[2],
        "b5_wf": per_b_wf[3],
    }


def run_part1_4_period_genre_benchmark(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    reglue_zl: dict[str, list[list[list[str]]]],
    reglue_it: dict[str, list[list[list[str]]]],
    lat_prose: dict[str, list[list[list[str]]]],
) -> tuple[str, dict[str, list[list[list[str]]]], dict[str, dict[str, str]], list[dict[str, object]]]:
    print("\n  [1.4] 15-Genre Period Cleartext Benchmark: Zipf Top-30 M Core & Banded PB (B2..B5, LAG>=3, 50x WFOL/WSEC):")
    b_fols_sorted = sorted(b_zl.keys())
    b_shape = [[[len(ln) for ln in p] for p in b_zl[f]] for f in b_fols_sorted]
    target_n = sum(L for fp in b_shape for p in fp for L in p)

    def b_m(w: str) -> str:
        return cached_pme(w)[1]

    def lat_m(w: str) -> str:
        return w20.split_latin_morph_lossless(w)[0]

    def suf2_m(w: str) -> str:
        return w20.split_suf2_generic(w)[0]

    def id_w(w: str) -> str:
        return w

    period_specs = (
        ("LAT_ALPHITA", "latin_alphita.txt", "glossary", lat_m, True),
        ("LAT_EGERTON747", "latin_herbarium_egerton747.txt", "herbal_lat", lat_m, True),
        ("LAT_TROTULA", "latin_trotula.txt", "med_lat", lat_m, True),
        ("LAT_PLATEARIUS", "latin_platearius_practica.txt", "recipe_lat", lat_m, True),
        ("LAT_MACER", "latin_macer_floridus.txt", "verse_herb", lat_m, True),
        ("ITAMED_CRESCENZI", "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt", "herbal_ita", suf2_m, False),
        ("ITAMED_COLORI", "italianmed_libro_dei_colori_sec15.txt", "recipe_ita", suf2_m, False),
        ("ENHG_WUNDARZNEI", "enhg_feldbuch_der_wundarznei.txt", "surg_de", suf2_m, False),
        ("OLDCZ_HERBAR", "oldczech_herbar_se_zdravovedou.txt", "herbal_cz", suf2_m, False),
        ("HUNG_JOKAI", "hungarian_jokai_kodex.txt", "prose_hu", suf2_m, False),
        ("ARABIC_BAYTAR", "arabic_ibn_baytar_jami.txt", "herbal_ar", suf2_m, False),
        ("HEBREW_ALBO", "hebrew_albo_ikkarim.txt", "prose_he", suf2_m, False),
        ("GREEK_DIOSCORID", "greek_dioscorides_materia_medica.txt", "herbal_gr", suf2_m, False),
        ("OCC_FLAMENCA", "occitan_flamenca.txt", "verse_oc", suf2_m, False),
    )

    print(
        f"    {'Corpus':<18} {'Genre':<10} {'Para':<8} {'N_tok':>5} | "
        f"{'Top30M%':>7} {'TypW':>5} {'TypM':>5} {'HapW%':>5} {'HapM%':>5} | "
        f"{'PB_W(WF/WS)':>13} {'PB_M(WF/WS)':>13} | {'PB_M B2/B3/B4/B5':>21}"
    )
    print("    " + "-" * 124)

    rows_out: list[dict[str, object]] = []
    loaded_corps: dict[str, tuple[dict[str, list[list[list[str]]]], dict[str, dict[str, str]]]] = {}

    # 1. Real Currier B references + LAT_3TR_COMB
    refs = (
        ("B_ZL", "voynich", "NAT_B", b_zl, meta_zl, b_m, False),
        ("B_IT", "voynich", "NAT_B", b_it, meta_it, b_m, False),
        ("REGLUE_ZL", "voy_rgl", "NAT_B", reglue_zl, meta_zl, b_m, False),
        ("REGLUE_IT", "voy_rgl", "NAT_B", reglue_it, meta_it, b_m, False),
        ("LAT_3TR_COMB", "3tr_lat", "ALIGNED", lat_prose, meta_zl, lat_m, True),
    )
    for idx, (nm, gnr, ptag, corp, meta, mfn, is_lat) in enumerate(refs):
        rw = quick_banded_pb_summary(corp, meta, id_w, n_null=50, seed=SEED + 410 + idx)
        rm = quick_banded_pb_summary(corp, meta, mfn, n_null=50, seed=SEED + 450 + idx)
        print(
            f"    {nm:<18} {gnr:<10} {ptag:<8} {int(rw['n_tok']):5d} | "
            f"{rm['top30_pct']:6.2f}% {int(rw['n_typ']):5d} {int(rm['n_typ']):5d} {rw['hap_pct']:5.1f} {rm['hap_pct']:5.1f} | "
            f"{rw['pb_wf']:5.2f}x/{rw['pb_ws']:5.2f}x {rm['pb_wf']:5.2f}x/{rm['pb_ws']:5.2f}x | "
            f"{rm['b2_wf']:4.2f}/{rm['b3_wf']:4.2f}/{rm['b4_wf']:4.2f}/{rm['b5_wf']:4.2f}"
        )
        rows_out.append({"name": nm, "genre": gnr, "ptag": ptag, "is_lat": is_lat, "rw": rw, "rm": rm})

    # 2. 14 Period corpora
    for idx, (nm, fn, gnr, mfn, is_lat) in enumerate(period_specs):
        corp, meta, ptag = load_period_aligned(fn, b_shape, b_fols_sorted, meta_zl, target_n, force_fixed=False)
        loaded_corps[nm] = (corp, meta)
        rw = quick_banded_pb_summary(corp, meta, id_w, n_null=50, seed=SEED + 500 + idx)
        rm = quick_banded_pb_summary(corp, meta, mfn, n_null=50, seed=SEED + 550 + idx)
        pt_short = "NAT_PARA" if ptag == "NAT_PARA" else "FIX_PARA"
        print(
            f"    {nm:<18} {gnr:<10} {pt_short:<8} {int(rw['n_tok']):5d} | "
            f"{rm['top30_pct']:6.2f}% {int(rw['n_typ']):5d} {int(rm['n_typ']):5d} {rw['hap_pct']:5.1f} {rm['hap_pct']:5.1f} | "
            f"{rw['pb_wf']:5.2f}x/{rw['pb_ws']:5.2f}x {rm['pb_wf']:5.2f}x/{rm['pb_ws']:5.2f}x | "
            f"{rm['b2_wf']:4.2f}/{rm['b3_wf']:4.2f}/{rm['b4_wf']:4.2f}/{rm['b5_wf']:4.2f}"
        )
        rows_out.append({"name": nm, "genre": gnr, "ptag": pt_short, "is_lat": is_lat, "rw": rw, "rm": rm})

    # Select best 15th-c herbal/recipe >=15k corpus with natural paragraphs (full ~23k length-fair
    # comparison vs LAT_3TR & B_ZL), while also reporting the lowest overall including FIX_PARA.
    cands_all = [
        r for r in rows_out
        if r["name"] in loaded_corps
        and r["rw"]["n_tok"] >= 15000
        and any(k in str(r["genre"]) for k in ("herbal", "recipe", "med", "glossary"))
    ]
    cands_all.sort(key=lambda r: (r["rw"]["pb_wf"] + r["rm"]["pb_wf"]))
    cands_nat = [r for r in cands_all if r["ptag"] == "NAT_PARA" and r["rw"]["n_tok"] >= 20000]
    best_row = cands_nat[0] if cands_nat else (cands_all[0] if cands_all else None)
    best_name = str(best_row["name"]) if best_row else "LAT_EGERTON747"
    best_corp, best_meta = loaded_corps[best_name]
    print(
        f"    -> Lowest overall herbal/recipe >=15k PB_WFOL: {cands_all[0]['name']} "
        f"({cands_all[0]['ptag']}, N={int(cands_all[0]['rw']['n_tok'])}, PB_W_WF={cands_all[0]['rw']['pb_wf']:.2f}x, PB_M_WF={cands_all[0]['rm']['pb_wf']:.2f}x)"
    )
    print(
        f"    -> Selected length-fair NAT_PARA >=20k 15th-c recipe/herbal for Enc3: {best_name} "
        f"(N={int(best_row['rw']['n_tok'])}, PB_W_WF={best_row['rw']['pb_wf']:.2f}x, PB_M_WF={best_row['rm']['pb_wf']:.2f}x)"
    )
    return best_name, best_corp, best_meta, rows_out


# ======================================================================================
# PART 2: 3 STRICTLY 100% LOSSLESS (200/200 RT, ZERO SAT, ZERO P-LOAD) WHEELS
# ======================================================================================

# 4 tail(M)-shared paradigms C0..C3, each partitioning ALL 23 ENDS_23 into 18 DISJOINT slots:
#   - Slots 0..4: 2-allograph stateless f/p pairs (f-pole chosen with prob w_para, p-pole with 1-w_para)
#   - Slots 5..17: 13 singleton endings (exact 1:1)
# Reader recovers slot_id in 0..17 purely from (c = TAIL_TO_C_BANK[tail(M)], E) — 100% w-free!
PARADIGM_18_SLOTS: dict[int, tuple[tuple[str, ...], ...]] = {
    0: (
        ("ain", "aiin"), ("air", "ar"), ("ol", "al"), ("edy", "or"), ("ey", "eey"),
        ("",), ("eedy",), ("y",), ("dy",), ("in",), ("iin",), ("am",), ("om",),
        ("ody",), ("s",), ("r",), ("l",), ("m",),
    ),
    1: (
        ("edy", "eedy"), ("ey", "eey"), ("dy", "y"), ("ain", "aiin"), ("air", "ar"),
        ("",), ("al",), ("ol",), ("or",), ("in",), ("iin",), ("am",), ("om",),
        ("ody",), ("s",), ("r",), ("l",), ("m",),
    ),
    2: (
        ("y", "ody"), ("or", "ar"), ("in", "iin"), ("edy", "eedy"), ("ain", "aiin"),
        ("",), ("ey",), ("eey",), ("dy",), ("al",), ("ol",), ("air",), ("am",),
        ("om",), ("s",), ("r",), ("l",), ("m",),
    ),
    3: (
        ("ol", "al"), ("s", "r"), ("om", "am"), ("edy", "ey"), ("ain", "aiin"),
        ("",), ("eedy",), ("eey",), ("dy",), ("y",), ("ody",), ("ar",), ("air",),
        ("or",), ("in",), ("iin",), ("l",), ("m",),
    ),
}

REV_SLOT_E_MAP: dict[int, dict[str, int]] = {}
for _c, _slots in PARADIGM_18_SLOTS.items():
    assert len(_slots) == 18
    _rev: dict[str, int] = {}
    for _si, _grp in enumerate(_slots):
        for _e in _grp:
            assert _e not in _rev, f"Duplicate ending {_e} in C{_c}"
            _rev[_e] = _si
    assert set(_rev.keys()) == set(ENDS_23), f"C{_c} does not partition ENDS_23!"
    REV_SLOT_E_MAP[_c] = _rev


def emit_paradigm_ending(c: int, slot_id: int, w_para: float, rng: random.Random) -> str:
    grp = PARADIGM_18_SLOTS[c][slot_id]
    if len(grp) == 1:
        return grp[0]
    return grp[0] if rng.random() < w_para else grp[1]


def _is_fully_safe_core_m(m: str) -> bool:
    if not m or m in CLITIC_SET or _BENCH_STATE_RE.search(m):
        return False
    if m[0] in ("q", "o", "y", "d", "l", "r", "s") or m[-1] in "eodai":
        return False
    if w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(m), -1) < 0:
        return False
    for en in ("", "edy", "aiin", "y", "ol", "ar", "s", "m", "r", "l"):
        w0 = m + en
        if w0 in CLITIC_SET or cached_pme(w0) != ("", m, en):
            return False
    for pr in ("qo", "o", "d", "l", "r", "s", "y"):
        tok = pr + m + "edy"
        if tok in CLITIC_SET or cached_pme(tok) != (pr, m, "edy"):
            return False
    return True


def build_small_core_and_compound_m_banks(
    b_by_fol: dict[str, list[list[list[str]]]],
    n_core: int = 48,
    need_tail_by_c: dict[int, int] | None = None,
) -> tuple[list[str], dict[int, list[str]]]:
    """
    1. Picks `n_core` real Currier B safe M cores (highest frequency in B, balanced across C0..C3
       so top-30 M naturally mimic Currier B's core stems).
    2. Builds compositional long-tail M stems strictly as M_a + M_b (concatenation of 2 short
       safe atoms/cores, disjoint from the `n_core` base cores, 100% CANON_A safe) grouped by C0..C3.
    """
    mc = collections.Counter(
        cached_pme(w)[1] for ps in b_by_fol.values() for p in ps for ln in p for w in ln
    )
    core_ms: list[str] = []
    used: set[str] = set()
    for m, _ in mc.most_common():
        if _is_fully_safe_core_m(m):
            core_ms.append(m)
            used.add(m)
            if len(core_ms) >= n_core:
                break
    assert len(core_ms) == n_core

    need = need_tail_by_c or {0: 1500, 1: 1500, 2: 1500, 3: 1500}
    tail_by_c: dict[int, list[str]] = {0: [], 1: [], 2: [], 3: []}

    # Compositional building blocks drawn directly from top Currier B cores + safe atoms
    left_blocks = [m for m in core_ms[:32] if len(m) <= 3] + [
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
        # 2-piece compositional M = M_a + M_b
        for a in left_blocks:
            if len(tail_by_c[c]) >= need[c]:
                break
            for b in rbs:
                if len(tail_by_c[c]) >= need[c]:
                    break
                cand = a + b
                if cand in used:
                    continue
                if w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(cand), -1) != c:
                    continue
                if _is_fully_safe_core_m(cand):
                    used.add(cand)
                    tail_by_c[c].append(cand)
        # 3-piece fallback if a corpus has >3000 rare stems in one bank
        if len(tail_by_c[c]) < need[c]:
            mids = ("e", "o", "a", "k", "t", "ch", "sh", "l", "r")
            for a in left_blocks[:24]:
                if len(tail_by_c[c]) >= need[c]:
                    break
                for md in mids:
                    if len(tail_by_c[c]) >= need[c]:
                        break
                    for b in rbs:
                        if len(tail_by_c[c]) >= need[c]:
                            break
                        cand = a + md + b
                        if cand in used:
                            continue
                        if w19.TAIL_TO_C_BANK.get(w18.m_tail_canon(cand), -1) != c:
                            continue
                        if _is_fully_safe_core_m(cand):
                            used.add(cand)
                            tail_by_c[c].append(cand)
        assert len(tail_by_c[c]) >= need[c], f"Tail bank C{c} short: {len(tail_by_c[c])} < {need[c]}"
    return core_ms, tail_by_c


class SmallCoreZipfCompoundWheel:
    """
    100% LOSSLESS (200/200 RT, ZERO SAT, ZERO P-load, stateless w-free read()) wheel:
      - Top `n_core * 18` (~864) most frequent words -> compact `n_core` (48) core M x 18 C0..C3 E slots,
        packed in balanced frequency tiers so top-30 M carry ~68-72% tokens and every core M has
        naturally wide N_eff(E|M) ~ 4-6 with tail(M)-shared paradigms + ~35% bifolio-smooth E drift.
      - Rare words (`rank >= n_core * 18`) -> morphologically grouped by stem into compositional
        long-tail M = M_a + M_b + 18 C0..C3 E slots (100% lossless, zero homophones).
    """

    def __init__(
        self,
        name: str,
        b_by_fol: dict[str, list[list[list[str]]]],
        base_lab: w15.W15PosSplitZeroHomLab,
        source_corp: dict[str, list[list[list[str]]]],
        w_para_map: dict[tuple[str, int], float],
        stem_split_fn,
        n_core: int = 48,
    ) -> None:
        self.name = name
        self.base = base_lab
        self.source_corp = source_corp
        self.w_para_map = w_para_map
        self.stem_split_fn = stem_split_fn
        self.n_core = n_core
        self.default_m_cls = {
            "B": base_lab.bench_cores[0],
            "G": base_lab.gallows_cores[0],
            "O": base_lab.other_cores[0],
        }

        all_words = [w for ps in source_corp.values() for p in ps for ln in p for w in ln]
        wc = collections.Counter(all_words)
        ranked = [w for w, _ in wc.most_common()]
        n_grid = min(len(ranked), n_core * 18)
        top_words = ranked[:n_grid]
        rare_words = ranked[n_grid:]

        # Group rare words by morphological stem (chunks of <= 18 suffixes per compositional M)
        rare_by_st: dict[str, list[tuple[str, int]]] = collections.defaultdict(list)
        for w in rare_words:
            st, _ = stem_split_fn(w)
            rare_by_st[st].append((w, wc[w]))
        rare_groups: list[tuple[int, str, list[str]]] = []
        for st in sorted(rare_by_st.keys()):
            ws_s = [w for w, _ in sorted(rare_by_st[st], key=lambda kv: (-kv[1], kv[0]))]
            for bi in range(0, len(ws_s), 18):
                grp = ws_s[bi : bi + 18]
                rare_groups.append((sum(wc[w] for w in grp), st, grp))
        rare_groups.sort(key=lambda x: (-x[0], x[1]))

        # Assign each rare group to a C bank matching its B/G/O class
        rare_by_c: dict[int, list[list[str]]] = {0: [], 1: [], 2: [], 3: []}
        for idx, (_, st, grp) in enumerate(rare_groups):
            bgo = w15.lat_class_matched(st)
            if bgo == "B":
                c = 1
            elif bgo == "O":
                c = 2 if (idx % 3 != 0) else 3
            else:
                c = 0 if (idx % 4 != 0) else 3
            rare_by_c[c].append(grp)

        need_c = {c: len(rare_by_c[c]) for c in range(4)}
        core_ms, tail_by_c = build_small_core_and_compound_m_banks(b_by_fol, n_core=n_core, need_tail_by_c=need_c)

        # Zipf-column packing of top_words into core_ms:
        #   - Top 30 cores receive top-540 words striped by slot (slot 0 = rank 0..29, slot 1 = rank 30..59, ...),
        #     so every core M has a natural Zipfian ending distribution (N_eff(E|M) ~ 4-7, top2 ~ 45-65%)
        #     concentrated in its tail(M)-shared paradigm C0..C3, while top-30 M + clitics carry ~68-72% tokens!
        #   - Next 18 cores (30..47) receive ranks 540..863 similarly striped by slot.
        self.w2me_slot: dict[str, tuple[str, int, int, str]] = {}  # w -> (m, c, slot_id, bgo)
        self.me_slot2w: dict[tuple[str, int], str] = {}

        tiers = (
            (0, 30),        # top 30 cores <- top 540 words (slot 0 = rank 0..29, ..., slot 17 = rank 510..539)
            (30, n_core),   # remaining 18 cores <- next 324 words
        )
        w_pos = 0
        for lo_m, hi_m in tiers:
            span = hi_m - lo_m
            if span <= 0 or w_pos >= len(top_words):
                break
            chunk = top_words[w_pos : w_pos + span * 18]
            w_pos += len(chunk)
            slot_fill = [0] * span
            for k_idx, w in enumerate(chunk):
                col_i = k_idx % span
                m = core_ms[lo_m + col_i]
                si = slot_fill[col_i]
                slot_fill[col_i] += 1
                c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
                bgo = w18.m_bgo_class(m)
                self.w2me_slot[w] = (m, c, si, bgo)
                self.me_slot2w[(m, si)] = w

        # Assign compositional M = M_a + M_b for rare word groups
        for c in range(4):
            for grp, m_comp in zip(rare_by_c[c], tail_by_c[c]):
                bgo = w18.m_bgo_class(m_comp)
                for si, w in enumerate(grp):
                    self.w2me_slot[w] = (m_comp, c, si, bgo)
                    self.me_slot2w[(m_comp, si)] = w

        assert len(self.w2me_slot) == len(wc), f"{name}: missing words in lossless map"
        assert len(self.me_slot2w) == len(wc), f"{name}: collision in lossless map"
        self.all_words = all_words
        self.n_core_words = len(top_words)
        self.n_rare_m = sum(len(rare_by_c[c]) for c in range(4))

    def _choose_clean_p_free(self, m: str, en: str, l1_prev: str, rng: random.Random, allow_qo: bool, bgo: str) -> str:
        m_ref = m if m in self.base.p_logp_by_m else self.default_m_cls[bgo]
        pr = self.base._choose_p_l1_seam(m_ref, en, l1_prev, rng, allow_qo=allow_qo)
        tok = pr + m + en
        if tok in CLITIC_SET or not is_canon_a_clean(tok) or cached_pme(tok) != (pr, m, en):
            return ""
        return pr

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
            for w in ln:
                m, c, si, bgo = self.w2me_slot[w]
                en = emit_paradigm_ending(c, si, w_para, rng)
                pr = self._choose_clean_p_free(m, en, l1_prev, rng, allow_qo=(bgo == "G"), bgo=bgo)
                tok = pr + m + en
                assert tok not in CLITIC_SET and cached_pme(tok) == (pr, m, en)
                row.append(tok)
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    cb = c_bits[ci % nc]
                    ci += 1
                    if cb == 1:
                        clit = CLITIC_BY_FE[fe]
                        row.append(clit)
                        l1_prev = f"{w9.fine_end(clit)}|{w12.bench_class(clit)}"
                    else:
                        l1_prev = f"{fe}|{w12.bench_class(tok)}"
                else:
                    l1_prev = f"{fe}|{w12.bench_class(tok)}"
            out.append(row)
        return out, ci

    def dec_para(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[int]]:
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
                si = REV_SLOT_E_MAP[c][en]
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


# ======================================================================================
# MACHINE 2: NO_DICT_CHAR_BLOCK_1TO1_LOSSLESS_RT (ZERO LATIN DICTIONARY, 100% LOSSLESS)
# ======================================================================================

# Fixed 17-rule Latin ending table -> 18 disjoint E-slots in C0..C3 (ZERO dictionary!)
# Slots 0..11: 12 common 2-char Latin endings; Slots 12..16: 5 common 1-char endings; Slot 17: raw in M.
NODICT_END2_RULES: tuple[str, ...] = ("us", "um", "is", "em", "am", "es", "as", "os", "ae", "it", "at", "et")
NODICT_END1_RULES: tuple[str, ...] = ("a", "e", "i", "o", "s")
NODICT_END2_MAP: dict[str, int] = {s: i for i, s in enumerate(NODICT_END2_RULES)}
NODICT_END1_MAP: dict[str, int] = {s: 12 + i for i, s in enumerate(NODICT_END1_RULES)}
NODICT_SLOT_TO_END: tuple[str, ...] = NODICT_END2_RULES + NODICT_END1_RULES + ("",)

# Prefix-free 26-letter -> Voynich M-atom table (ZERO dictionary, 30/30 CANON_A verified safe!)
# Ordered by medieval Latin letter frequency so the 6 most common letters take 1-atom codes.
_NODICT_LAT_ORDER = "eiatrnusocmldpqbgvfhxyzjkw"
_NODICT_SAFE_CODES = (
    "k", "t", "ch", "sh", "p", "f",
    "ek", "et", "ech", "esh", "ep", "ef",
    "eek", "eet", "eech", "eesh", "eep", "eef",
    "ak", "at", "ach", "ash", "ap", "af",
    "eok", "eot",
)
NODICT_EMPTY_M_CODE = "eof"  # 27th code strictly reserved for empty stem_part (e.g. "et", "a")
NODICT_CHAR2CODE: dict[str, str] = dict(zip(_NODICT_LAT_ORDER, _NODICT_SAFE_CODES))
NODICT_CODE2CHAR: dict[str, str] = {v: k for k, v in NODICT_CHAR2CODE.items()}
_NODICT_TOKEN_RE = re.compile(r"(?:ee|eo|[ea])?(?:ch|sh|[ktpf])")


def nodict_encode_word_me(w: str) -> tuple[str, int, int, str]:
    """
    Purely character-compositional, ZERO-dictionary 1-Latin-word -> (M, C_bank, E_slot, bgo).
    Reversible for ANY lowercase ASCII word [a-z]+ (even unseen words!).
    """
    if len(w) >= 2 and w[-2:] in NODICT_END2_MAP:
        stem, si = w[:-2], NODICT_END2_MAP[w[-2:]]
    elif len(w) >= 1 and w[-1:] in NODICT_END1_MAP:
        stem, si = w[:-1], NODICT_END1_MAP[w[-1:]]
    else:
        stem, si = w, 17

    if not stem:
        m = NODICT_EMPTY_M_CODE
    else:
        m = "".join(NODICT_CHAR2CODE[ch] for ch in stem)
    c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
    bgo = w18.m_bgo_class(m)
    return m, c, si, bgo


def nodict_decode_me_word(m: str, en: str) -> str:
    c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
    si = REV_SLOT_E_MAP[c][en]
    end_s = NODICT_SLOT_TO_END[si]
    if m == NODICT_EMPTY_M_CODE:
        stem_s = ""
    else:
        parts = _NODICT_TOKEN_RE.findall(m)
        assert "".join(parts) == m, f"Corrupt nodict M: {m}"
        stem_s = "".join(NODICT_CODE2CHAR[p] for p in parts)
    return stem_s + end_s


class NoDictCharBlockWheel:
    """
    100% LOSSLESS, ZERO-DICTIONARY (200/200 RT, ZERO SAT, ZERO P-load, stateless w-free read())
    1-Latin-word -> 1-Voynich-word character-compositional encoder.
    """

    def __init__(
        self,
        base_lab: w15.W15PosSplitZeroHomLab,
        lat_prose_corp: dict[str, list[list[list[str]]]],
        w_para_map: dict[tuple[str, int], float],
    ) -> None:
        self.base = base_lab
        self.source_corp = lat_prose_corp
        self.w_para_map = w_para_map
        self.default_m_cls = {
            "B": base_lab.bench_cores[0],
            "G": base_lab.gallows_cores[0],
            "O": base_lab.other_cores[0],
        }
        self.all_words = [w for ps in lat_prose_corp.values() for p in ps for ln in p for w in ln]

    def _choose_clean_p_free(self, m: str, en: str, l1_prev: str, rng: random.Random, allow_qo: bool, bgo: str) -> str:
        m_ref = m if m in self.base.p_logp_by_m else self.default_m_cls[bgo]
        pr = self.base._choose_p_l1_seam(m_ref, en, l1_prev, rng, allow_qo=allow_qo)
        tok = pr + m + en
        if tok in CLITIC_SET or not is_canon_a_clean(tok) or cached_pme(tok) != (pr, m, en):
            return ""
        return pr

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
            for w in ln:
                m, c, si, bgo = nodict_encode_word_me(w)
                en = emit_paradigm_ending(c, si, w_para, rng)
                pr = self._choose_clean_p_free(m, en, l1_prev, rng, allow_qo=(bgo == "G"), bgo=bgo)
                tok = pr + m + en
                assert tok not in CLITIC_SET and cached_pme(tok) == (pr, m, en)
                row.append(tok)
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    cb = c_bits[ci % nc]
                    ci += 1
                    if cb == 1:
                        clit = CLITIC_BY_FE[fe]
                        row.append(clit)
                        l1_prev = f"{w9.fine_end(clit)}|{w12.bench_class(clit)}"
                    else:
                        l1_prev = f"{fe}|{w12.bench_class(tok)}"
                else:
                    l1_prev = f"{fe}|{w12.bench_class(tok)}"
            out.append(row)
        return out, ci

    def dec_para(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[int]]:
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
                row.append(nodict_decode_me_word(m, en))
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


class W24LosslessLab:
    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
        lat_prose_corp: dict[str, list[list[list[str]]]],
        herbal_name: str,
        herbal_corp: dict[str, list[list[list[str]]]],
        herbal_meta: dict[str, dict[str, str]],
    ) -> None:
        self.base = w15.W15PosSplitZeroHomLab(b_by_fol, meta_b, lat_by_tr, lat_prose_corp)
        self.b_by_fol = b_by_fol
        self.meta_b = meta_b
        self.lat_prose_corp = lat_prose_corp
        self.herbal_name = herbal_name
        self.herbal_corp = herbal_corp
        self.herbal_meta = herbal_meta
        self.w_para_map = w22.build_bifolio_smooth_para_weights(b_by_fol, meta_b, seed=SEED + 5555)
        self.w_para_herb = w22.build_bifolio_smooth_para_weights(herbal_corp, herbal_meta, seed=SEED + 6666)

        self.enc1 = SmallCoreZipfCompoundWheel(
            "SMALL_CORE_ZIPF_COMPOUND_LOSSLESS_RT",
            b_by_fol, self.base, lat_prose_corp, self.w_para_map,
            w20.split_latin_morph_lossless, n_core=48,
        )
        self.enc2 = NoDictCharBlockWheel(self.base, lat_prose_corp, self.w_para_map)
        herb_split = w20.split_latin_morph_lossless if herbal_name.startswith("LAT_") else w20.split_suf2_generic
        self.enc3 = SmallCoreZipfCompoundWheel(
            "SMALL_CORE_HERBAL_GENRE_LOSSLESS_RT",
            b_by_fol, self.base, herbal_corp, self.w_para_herb,
            herb_split, n_core=48,
        )

    def _make_cbits(self, seed: int, n: int, p_one: float = 0.14) -> list[int]:
        rng = random.Random(seed)
        return [1 if rng.random() < p_one else 0 for _ in range(n)]

    def _shrink_para(self, para_lines: list[list[str]], keep_frac: float = 0.90) -> list[list[str]]:
        out: list[list[str]] = []
        for ln in para_lines:
            k = max(2, int(round(len(ln) * keep_frac))) if len(ln) >= 3 else len(ln)
            out.append(ln[:k])
        return out

    def _reorder_bg(self, lines: list[list[str]], cls_fn, seed: int) -> list[list[str]]:
        cls_map = {w: cls_fn(w) for ln in lines for w in ln}
        out, _ = w18.W18StatefulSuffixLab.reorder_para_calibrated_bg(
            self, lines, cls_map, seed, 0.36, 0.45, None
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
            ("SMALL_CORE_ZIPF_COMPOUND_LOSSLESS_RT", self.enc1, lambda w: self.enc1.w2me_slot[w][3], 100, "100% LOSSLESS LAT_3TR; 48 core M + M_a+M_b"),
            ("NO_DICT_CHAR_BLOCK_1TO1_LOSSLESS_RT", self.enc2, lambda w: nodict_encode_word_me(w)[3], 400, "100% LOSSLESS LAT_3TR; ZERO dictionary"),
            ("SMALL_CORE_HERBAL_GENRE_LOSSLESS_RT", self.enc3, lambda w: self.enc3.w2me_slot[w][3], 700, f"100% LOSSLESS {self.herbal_name}; 48 core M + M_a+M_b"),
        )
        for tag, enc, cfn, s_off, note in specs:
            ok, samp = 0, []
            stream = enc.all_words
            for i in range(n_msg):
                w0 = (i * 53) % (len(stream) - n_tok - 1)
                rp = make_para(stream, w0)
                bg_p = self._reorder_bg(rp, cfn, SEED + s_off + i)
                cbs = self._make_cbits(SEED + s_off + 1000 + i, n_tok + 10, p_one=0.14)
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
            print(f"  {tag:<38}: {ok}/{n_msg} EXACT RT | 0% CANON_A leak | [{note}] | sample={samp[:5]}")

        # Extra unseen-word RT proof for ZERO-dictionary Enc2
        unseen = ["quintessentia", "alchimia", "zodiacus", "a", "e", "x", "bzqw", "calendula", "pharmacopoeia"]
        ct_u, _ = self.enc2.enc_para([unseen], [0] * 20, 0.5, SEED + 9999)
        dp_u, _ = self.enc2.dec_para(ct_u)
        assert dp_u == [unseen], f"Unseen RT failed: {dp_u} != {[unseen]}"
        print(f"  NO_DICT_CHAR_BLOCK unseen-word RT     : {len(unseen)}/{len(unseen)} EXACT RT | sample={ct_u[0][:5]}")

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, dict[str, str]]], dict[str, dict[str, object]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "SMALL_CORE_ZIPF_COMPOUND_LOSSLESS_RT": {},
            "NO_DICT_CHAR_BLOCK_1TO1_LOSSLESS_RT": {},
            "SMALL_CORE_HERBAL_GENRE_LOSSLESS_RT": {},
        }
        metas: dict[str, dict[str, dict[str, str]]] = {
            "SMALL_CORE_ZIPF_COMPOUND_LOSSLESS_RT": self.meta_b,
            "NO_DICT_CHAR_BLOCK_1TO1_LOSSLESS_RT": self.meta_b,
            "SMALL_CORE_HERBAL_GENRE_LOSSLESS_RT": self.herbal_meta,
        }

        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.b_by_fol.keys(), key=w21.fol_codic_key):
            f1, f2 = [], []
            for pi in range(len(self.b_by_fol[fol])):
                rp = self._shrink_para(self.lat_prose_corp[fol][pi], keep_frac=0.90)
                wp = self.w_para_map[(fol, pi)]

                bg1 = self._reorder_bg(rp, lambda w: self.enc1.w2me_slot[w][3], sc1 + 50000)
                cb1 = self._make_cbits(sc1 + 70000, sum(len(ln) for ln in bg1) + 10, p_one=0.18)
                c1, _ = self.enc1.enc_para(bg1, cb1, wp, sc1)
                f1.append(c1)

                bg2 = self._reorder_bg(rp, lambda w: nodict_encode_word_me(w)[3], sc2 + 50000)
                cb2 = self._make_cbits(sc2 + 70000, sum(len(ln) for ln in bg2) + 10, p_one=0.18)
                c2, _ = self.enc2.enc_para(bg2, cb2, wp, sc2)
                f2.append(c2)

                sc1 += 1
                sc2 += 1
            corps["SMALL_CORE_ZIPF_COMPOUND_LOSSLESS_RT"][fol] = f1
            corps["NO_DICT_CHAR_BLOCK_1TO1_LOSSLESS_RT"][fol] = f2

        for fol in sorted(self.herbal_corp.keys()):
            f3 = []
            for pi, raw_p in enumerate(self.herbal_corp[fol]):
                rp = self._shrink_para(raw_p, keep_frac=0.90)
                wp = self.w_para_herb[(fol, pi)]
                bg3 = self._reorder_bg(rp, lambda w: self.enc3.w2me_slot[w][3], sc3 + 50000)
                cb3 = self._make_cbits(sc3 + 70000, sum(len(ln) for ln in bg3) + 10, p_one=0.18)
                c3, _ = self.enc3.enc_para(bg3, cb3, wp, sc3)
                f3.append(c3)
                sc3 += 1
            corps["SMALL_CORE_HERBAL_GENRE_LOSSLESS_RT"][fol] = f3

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
    print("=== ASTROLAB LAB W24: TOP-30 M vs HAPAX-M ANATOMY, BANDED I681 S4_M, 15-GENRE BENCHMARK & 3 LOSSLESS WHEELS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    reglue_zl, _ = w16.apply_reglue_counterfactual(b_zl, "REGLUE_LRS")
    reglue_it, _ = w16.apply_reglue_counterfactual(b_it, "REGLUE_LRS")

    # ==================================================================================
    # PART 1: TOP-30 M ANATOMY, BANDED I681 S4_M, COMPOSITIONAL TAIL & 15-GENRE BENCHMARK
    # ==================================================================================
    print("\n=== PART 1: FORENSIC ANATOMY OF THE 2 LAYERS OF M IN CURRIER B & 15-GENRE BENCHMARK ===", flush=True)
    run_part1_1_top30_m_table(b_zl, b_it, reglue_zl)
    print(f"  [Part 1.1 finished at {time.time() - t0:.1f}s]", flush=True)

    run_part1_2_banded_s4_m_i681(b_zl, meta_zl, b_it, meta_it, reglue_zl)
    print(f"  [Part 1.2 finished at {time.time() - t0:.1f}s]", flush=True)

    run_part1_3_compositional_tail(b_zl, b_it, reglue_zl, lat_prose)
    print(f"  [Part 1.3 finished at {time.time() - t0:.1f}s]", flush=True)

    best_herb_name, best_herb_corp, best_herb_meta, _ = run_part1_4_period_genre_benchmark(
        b_zl, meta_zl, b_it, meta_it, reglue_zl, reglue_it, lat_prose,
    )
    print(f"  [Part 1.4 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 STRICTLY 100% LOSSLESS (200/200 RT, ZERO SAT) WHEELS vs 19-METRIC CARD
    # ==================================================================================
    lab = W24LosslessLab(b_zl, meta_zl, lat_by_tr, lat_prose, best_herb_name, best_herb_corp, best_herb_meta)
    print(
        f"\nPart 2 100% Lossless Banks (0 SAT, 0 LOSSY_ABBREV, 0 P-load, 0 CLITIC overlap):\n"
        f"  Enc1 (LAT_3TR): 48 core M ({lab.enc1.n_core_words} top words) + {lab.enc1.n_rare_m} compositional M_a+M_b\n"
        f"  Enc2 (LAT_3TR): ZERO dictionary (26 prefix-free char->M rules + 17 end->E rules)\n"
        f"  Enc3 ({best_herb_name}): 48 core M ({lab.enc3.n_core_words} top words) + {lab.enc3.n_rare_m} compositional M_a+M_b",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_metas, syn_stats = lab.generate_corpora()
    for nm in (
        "SMALL_CORE_ZIPF_COMPOUND_LOSSLESS_RT",
        "NO_DICT_CHAR_BLOCK_1TO1_LOSSLESS_RT",
        "SMALL_CORE_HERBAL_GENRE_LOSSLESS_RT",
    ):
        check_zero_h_artifacts(syn_models[nm], nm)
        print(f"  Generated {nm:<38}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("SMALL_CORE_ZIPF_COMPOUND_LOSSLESS_RT", syn_models["SMALL_CORE_ZIPF_COMPOUND_LOSSLESS_RT"], syn_metas["SMALL_CORE_ZIPF_COMPOUND_LOSSLESS_RT"]),
        ("NO_DICT_CHAR_BLOCK_1TO1_LOSSLESS_RT", syn_models["NO_DICT_CHAR_BLOCK_1TO1_LOSSLESS_RT"], syn_metas["NO_DICT_CHAR_BLOCK_1TO1_LOSSLESS_RT"]),
        ("SMALL_CORE_HERBAL_GENRE_LOSSLESS_RT", syn_models["SMALL_CORE_HERBAL_GENRE_LOSSLESS_RT"], syn_metas["SMALL_CORE_HERBAL_GENRE_LOSSLESS_RT"]),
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

    print("\n=== SCORECARD 0: TOP-30 M, BANDED PB(B2..B5), BANDED S4_M, I(M;E), I(tail;E), N_eff(E|M), S1..S6 E|SAME_M & E|DIFF_M ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        rw = quick_banded_pb_summary(corp, meta, id_w, n_null=30, seed=SEED + 1500 + ci)
        rm = quick_banded_pb_summary(corp, meta, canon_b_m, n_null=30, seed=SEED + 1600 + ci)
        bsets = build_m_band_sets(corp)
        s4_b1, _, _ = compute_banded_s4_m_ratio(corp, meta, bsets["B1_TOP30"])
        s4_b23, _, _ = compute_banded_s4_m_ratio(corp, meta, bsets["B2..B3(10-99)"])
        s4_b45, _, _ = compute_banded_s4_m_ratio(corp, meta, bsets["B4..B5(2-9)"])
        s4_all, _, _ = compute_banded_s4_m_ratio(corp, meta, bsets["B2..B5(2-99)"])
        print(
            f"  [BANDED] {cname:<38} | Top30M={rm['top30_pct']:5.2f}% TypW={int(rw['n_typ']):5d} TypM={int(rm['n_typ']):4d} "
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
            f"    -> {cname:<38} E|SAME_M={sm_s}% | E|DIFF_M={dm_s}% (S1-S6={obs['DIFF_M_ANY'][0]-obs['DIFF_M_ANY'][5]:+.2f}pp) "
            f"| S1>WFOL={elad['g_s1_wfol_dm']:+.2f}pp(z={elad['z_wfol_s1_dm']:+.1f},p={elad['p_wfol_s1_dm']}/10) | {bif_s}",
            flush=True,
        )
    print(f"  [Scorecard 0 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 1: 13 SCALAR WALLS, CRYPTANALYTIC & RAW/CENTERED BG_r(L1..L6) ===", flush=True)
    for ci, (cname, corp, _) in enumerate(eval_corpora):
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=2)
        for mode in ("strict", "broad"):
            w2c = w14.build_bg_map(corp, mode)
            bg = w15.eval_lag16_with_shuffle_null(corp, w2c, body_only=True, compressed_bg=False, n_rep=6, seed=SEED + 800)
            raw_s = ",".join(f"{bg[k]['r_raw']:+.3f}" for k in LAGS)
            cen_s = ",".join(f"{bg[k]['net_cen']:+.3f}" for k in LAGS)
            print(f"    -> {cname:<38} [{mode.upper():6s}] BG_raw(1..6)={raw_s} | BG_netCen(1..6)={cen_s}")
        grad_b = w15.positional_bg_gradient(corp, w14.build_bg_map(corp, "broad"))
        grad_s = "/".join(f"{x:.1f}%" for x in grad_b)
        print(
            f"    -> {cname:<38} | dH(P|M-1)={res_s['dh_pm']:+5.1f}mb | AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}% | "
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
