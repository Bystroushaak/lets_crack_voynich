#!/usr/bin/env python3
"""
W22:
  - Part 1: Forensic decomposition of M-drift vs E|DIFF_M-drift in Currier B
    (BOTH ZL & IT, REGLUE_LRS, pure BALNEO H2, pure STARS H3 / all STARS, + clean anchors f66r, f85r1):
      1.1 Orthogonality of folio similarity sim_M(f_i, f_j) vs sim_E_diffM(f_i, f_j)
          (200x Mantel permutations, Pearson & Spearman):
            - centered cosine & Jaccard of pure stem profiles p_fol(M) (no P, no E)
              vs centered cosine of p_fol(E) and exact P(E_1=E_2 | DIFF_M).
            - Raw & PARTIAL Mantel after OLS residualization on SAME_LEAF, SAME_BIF,
              SAME_QUIRE (in ALL_B), and |depth_i - depth_j| inside quire.
            - Same test on WITHIN-FOLIO paragraph scale (STARS, BALNEO, ALL_B) controlling
              for folio_id and para_lag (200x within-folio paragraph permutations).
      1.2 Quire-depth guard ([I681] test) for the bifolio lock in BOTH E|DIFF_M and M
          inside BALNEO (H2, Q13/M) and STARS (H3 & all, Q20/T):
            - Compare true opposite-side bifolio partners SAME_BIF_NONADJ (depth_1==depth_2,
              |df|>1) vs FAKE_SYM_DDEPTH_1 (opposite side of quire center, |depth_1-depth_2|=1)
              and OPP_SIDE_DDEPTH_GE2 (200x opposite-half leaf permutations).
            - Mirror gradient r(PC1_E, depth_from_center) and r(PC1_M, depth_from_center)
              + per-depth side0 vs side1 profile + DEPTH_DETRENDED (linear+quadratic)
              residual test of SAME_BIF_NONADJ vs FAKE_SYM_DDEPTH_1.
      1.3 Inverse allographic collapse directly on real Currier B (ZL & IT + anchors f66r, f85r1):
            - Step 1: deterministic merge of main PC1 suffix allograph pairs
              (-eedy->-edy, -eey->-ey, -ain->-aiin).
            - Step 2a: wider PC1 C0/C1 pair merge (+ -dy->-edy, -air->-ar, -in->-iin,
              -am->-om, -ody->-y).
            - Step 2b: broad 4-paradigm PC1 collapse (C1->-edy, C0->-aiin, C2->-y, C3->-ol).
            - Track exact shift in PB_ex, PB_bd, TTR1k, Hapax%, OOV, H(E), I(M;E),
              N_eff(E|M), E|DIFF_M, LAG>=3 (V0 vs V4, EX vs DE) & Part 1B vs 15th-c Latin gap.

  - Part 2: 3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO core homophones M,
    ZERO FUNC_31, ZERO load on P, 0% CANON_A leak) compact wheels with bifolio-locked +
    within-folio continuous AR(1) ~35-40% allographic E-drift (read() needs NO w) over
    authentic 15th-c Latin (Egerton 747 / Trotula / De Balneis):
      1. COMPACT_BIFOLIO_SMOOTH_ALLO_ABBREV_RT  (LOSSY_ABBREV_BOUND, W17 ~1,750 abbr stems,
         0 P-load, E-clitic, calibrated B<->G, 2- to 3-variant stateless f/p E-allographs
         on ~38% of tokens via bifolio-locked + AR(1) para weight w(bif, para)).
      2. COMPACT_TAIL4_ALLO_ABBREV_RT           (LOSSY_ABBREV_BOUND, 0 P-load, 4 strictly
         shared 5-ending paradigms C0..C3 chosen purely by tail(M) + 35-40% bifolio-smooth
         stateless allographic drift in E, ZERO 1:1 stem->unique-ending lock).
      3. COMPACT_BIFOLIO_SMOOTH_ALLO_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin, ZERO
         LOSSY_ABBREV_BOUND, 0 P-load, lossless stem->M tail->C0..C3, infl->E with 35-40%
         bifolio-smooth stateless f/p allographs + E-clitic + calibrated B<->G).
"""

from __future__ import annotations

import collections
import importlib.util
import math
import random
import re
import statistics
import sys
import time
from pathlib import Path

import numpy as np
from scipy.stats import pearsonr, spearmanr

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

SEED = 20270101 + 2222
LAGS = (1, 2, 3, 4, 5, 6)
CLITIC_SET = w17.CLITIC_SET
CLITIC_BY_FE = w17.CLITIC_BY_FE
ENDS_23 = w21.ENDS_23
E23_IDX = w21.E23_IDX


def is_canon_a_clean(tok: str) -> bool:
    if not tok:
        return False
    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
    return pr + m + en == w9.unpack_bench_state(tok)


def zp_stats(obs_v: float, dist: list[float], lower: bool = False) -> tuple[float, float, int]:
    mu = statistics.fmean(dist)
    sd = statistics.stdev(dist) if len(dist) > 1 else 1e-9
    z = ((mu - obs_v) if lower else (obs_v - mu)) / max(1e-9, sd)
    p = sum(1 for x in dist if (x <= obs_v if lower else x >= obs_v))
    return mu, z, p


def parse_bif_depth(meta_f: dict[str, str]) -> tuple[str, int]:
    q = meta_f.get("quire", "?")
    bif = meta_f.get("bifolio", "")
    if ":" in bif:
        try:
            return q, int(bif.split(":")[1])
        except ValueError:
            return q, 0
    return q, 0


def compute_quire_sides_and_depths(
    fols: list[str],
    meta: dict[str, dict[str, str]],
) -> tuple[list[int], list[int], list[int]]:
    """
    For an ordered list of folios (binding order), returns:
      - depths_outer: 1-based bifolio depth from outer sheet (1=outermost, max_d=innermost)
      - depths_center: 0-based distance from quire center (0=innermost, max_d-1=outermost)
      - sides: 0 for first half of quire (first leaf of its bifolio), 1 for second half
    """
    by_q_max: dict[str, int] = collections.defaultdict(int)
    by_bif_first_leaf: dict[str, str] = {}
    for f in fols:
        q, d = parse_bif_depth(meta[f])
        if d > by_q_max[q]:
            by_q_max[q] = d
        bif = meta[f]["bifolio"]
        if bif not in by_bif_first_leaf:
            by_bif_first_leaf[bif] = meta[f]["leaf"]

    d_out, d_cen, sides = [], [], []
    for f in fols:
        q, d = parse_bif_depth(meta[f])
        d_out.append(d)
        d_cen.append(max(0, by_q_max[q] - d))
        bif = meta[f]["bifolio"]
        sides.append(0 if meta[f]["leaf"] == by_bif_first_leaf[bif] else 1)
    return d_out, d_cen, sides


def ols_residual(y: np.ndarray, X: np.ndarray) -> np.ndarray:
    """OLS residual y - X @ beta (X includes intercept column)."""
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    return y - X @ coef


def safe_pearson(a: np.ndarray, b: np.ndarray) -> float:
    sa = float(np.std(a))
    sb = float(np.std(b))
    if sa < 1e-12 or sb < 1e-12:
        return 0.0
    return float(np.corrcoef(a, b)[0, 1])


def safe_spearman(a: np.ndarray, b: np.ndarray) -> float:
    if len(a) < 3 or float(np.std(a)) < 1e-12 or float(np.std(b)) < 1e-12:
        return 0.0
    val = float(spearmanr(a, b).statistic)
    return 0.0 if math.isnan(val) else val


def build_unit_m_and_e_matrices(
    unit_recs: list[list[tuple[int, int]]],
    n_m: int,
    n_e: int,
    top_m_exclude: set[int] | None = None,
) -> dict[str, np.ndarray]:
    """
    Given per-unit token lists of (m_idx, e23_idx), computes exact U x U similarity matrices:
      - sim_M_cenCos: centered cosine of p_u(M)
      - sim_M_jacc:   Jaccard of set_u(M) (all stems, no P or E)
      - sim_M_jacc_nt: Jaccard excluding top-20 stems (content-stem overlap)
      - sim_E_cenCos: centered cosine of p_u(E)
      - sim_E_diffM:  exact P(E_1 == E_2 | M_1 != M_2)
      - P_M, P_E:     row-normalized frequency matrices
    """
    U = len(unit_recs)
    C_m = np.zeros((U, n_m), dtype=np.float64)
    C_e = np.zeros((U, n_e), dtype=np.float64)
    B_m = np.zeros((U, n_m), dtype=np.float64)
    B_nt = np.zeros((U, n_m), dtype=np.float64)
    excl = top_m_exclude or set()
    for ui, rlist in enumerate(unit_recs):
        for mi, ei in rlist:
            C_m[ui, mi] += 1.0
            C_e[ui, ei] += 1.0
            B_m[ui, mi] = 1.0
            if mi not in excl:
                B_nt[ui, mi] = 1.0

    P_m = C_m / np.maximum(C_m.sum(axis=1, keepdims=True), 1.0)
    Xm = P_m - P_m.mean(axis=0)
    Xm_u = Xm / np.maximum(np.linalg.norm(Xm, axis=1, keepdims=True), 1e-12)
    sim_M_cenCos = Xm_u @ Xm_u.T

    inter = B_m @ B_m.T
    sz = B_m.sum(axis=1)
    union = sz[:, None] + sz[None, :] - inter
    sim_M_jacc = inter / np.maximum(union, 1.0)

    inter_nt = B_nt @ B_nt.T
    sz_nt = B_nt.sum(axis=1)
    union_nt = sz_nt[:, None] + sz_nt[None, :] - inter_nt
    sim_M_jacc_nt = inter_nt / np.maximum(union_nt, 1.0)

    P_e = C_e / np.maximum(C_e.sum(axis=1, keepdims=True), 1.0)
    Xe = P_e - P_e.mean(axis=0)
    Xe_u = Xe / np.maximum(np.linalg.norm(Xe, axis=1, keepdims=True), 1e-12)
    sim_E_cenCos = Xe_u @ Xe_u.T

    num, den = w21.pairwise_diff_m_prob_matrix(unit_recs, n_e)
    sim_E_diffM = np.divide(num, np.maximum(den, 1.0))

    return {
        "sim_M_cenCos": sim_M_cenCos,
        "sim_M_jacc": sim_M_jacc,
        "sim_M_jacc_nt": sim_M_jacc_nt,
        "sim_E_cenCos": sim_E_cenCos,
        "sim_E_diffM": sim_E_diffM,
        "num_E_diffM": num,
        "den_E_diffM": den,
        "P_M": P_m,
        "P_E": P_e,
    }


# ======================================================================================
# PART 1.1: FOLIO & WITHIN-FOLIO PARAGRAPH ORTHOGONALITY (MANTEL + PARTIAL MANTEL)
# ======================================================================================

def run_folio_mantel_block(
    label: str,
    b_corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    subset: str,
    n_perm: int = 200,
    seed: int = SEED,
) -> dict[str, object]:
    """
    Computes raw & partial Mantel correlations (Pearson r & Spearman rho, 200x matrix
    node permutations) between pure stem similarity sim_M and ending similarity sim_E_diffM /
    sim_E_cenCos across all folio pairs (f_i, f_j) inside subset.
    Controls in partial Mantel: SAME_LEAF, SAME_BIF, SAME_QUIRE (if multi-quire),
    |depth_i - depth_j| within quire (and |fol_idx_i - fol_idx_j|).
    """
    fols_all = sorted(b_corp.keys(), key=w21.fol_codic_key)
    sel_fols = []
    for f in fols_all:
        fm = meta[f]
        if subset == "ALL_B":
            sel_fols.append(f)
        elif subset == "BALNEO" and fm["section"] == "BALNEO" and fm["hand"] == "H2":
            sel_fols.append(f)
        elif subset == "STARS_H3" and fm["section"] == "STARS" and fm["hand"] == "H3":
            sel_fols.append(f)
        elif subset == "STARS_ALL" and fm["section"] == "STARS":
            sel_fols.append(f)

    # Extract body_only tokens (same protocol as W21 1.3)
    m2i: dict[str, int] = {}
    m_tot: collections.Counter[int] = collections.Counter()
    unit_recs: list[list[tuple[int, int]]] = []
    kept_fols: list[str] = []
    for f in sel_fols:
        rlist = []
        for p in b_corp[f]:
            lns = p[1:] if len(p) > 1 else p
            for ln in lns:
                for w in ln:
                    _, m, e = w9.canon_pme_split(w, "CANON_A")
                    mi = m2i.setdefault(m, len(m2i))
                    ei = E23_IDX.get(e, 0)
                    rlist.append((mi, ei))
                    m_tot[mi] += 1
        if len(rlist) >= 20:
            kept_fols.append(f)
            unit_recs.append(rlist)

    U = len(kept_fols)
    top20_m = {mi for mi, _ in m_tot.most_common(20)}
    mats = build_unit_m_and_e_matrices(unit_recs, len(m2i), len(ENDS_23), top_m_exclude=top20_m)
    d_out, d_cen, _ = compute_quire_sides_and_depths(kept_fols, meta)

    iu, ju = np.triu_indices(U, k=1)
    n_pairs = len(iu)
    same_leaf = np.array([1.0 if meta[kept_fols[i]]["leaf"] == meta[kept_fols[j]]["leaf"] else 0.0 for i, j in zip(iu, ju)])
    same_bif = np.array([1.0 if meta[kept_fols[i]]["bifolio"] == meta[kept_fols[j]]["bifolio"] else 0.0 for i, j in zip(iu, ju)])
    same_q = np.array([1.0 if meta[kept_fols[i]]["quire"] == meta[kept_fols[j]]["quire"] else 0.0 for i, j in zip(iu, ju)])
    same_sec = np.array([1.0 if meta[kept_fols[i]]["section"] == meta[kept_fols[j]]["section"] else 0.0 for i, j in zip(iu, ju)])
    d_depth = np.array([
        abs(d_cen[i] - d_cen[j]) if meta[kept_fols[i]]["quire"] == meta[kept_fols[j]]["quire"] else 0.0
        for i, j in zip(iu, ju)
    ], dtype=np.float64)
    # Build design matrix Z (structural covariates)
    cols = [np.ones(n_pairs), same_leaf, same_bif, d_depth]
    if float(np.std(same_q)) > 1e-9:
        cols.append(same_q)
    Z_struct = np.column_stack(cols)
    Z_with_sec = np.column_stack(cols + ([same_sec] if float(np.std(same_sec)) > 1e-9 else []))

    rng = np.random.default_rng(seed)
    perms = np.array([rng.permutation(U) for _ in range(n_perm)], dtype=np.int64)

    def _fast_ranks(arr: np.ndarray) -> np.ndarray:
        order = np.argsort(arr, kind="mergesort")
        ranks = np.empty_like(order, dtype=np.float64)
        ranks[order] = np.arange(len(arr), dtype=np.float64)
        return ranks

    def _qr_basis(Z: np.ndarray | None) -> np.ndarray | None:
        if Z is None:
            return None
        Q, _ = np.linalg.qr(Z)
        return Q

    Q_struct = _qr_basis(Z_struct)
    Q_with_sec = _qr_basis(Z_with_sec)

    def _res_q(v: np.ndarray, Q: np.ndarray | None) -> np.ndarray:
        if Q is None:
            return v
        return v - Q @ (Q.T @ v)

    def mantel_test(mat_x: np.ndarray, mat_y: np.ndarray, Q: np.ndarray | None) -> tuple[float, int, float, int]:
        vx = mat_x[iu, ju]
        vy = mat_y[iu, ju]
        if Q is not None:
            vx_use = _res_q(vx, Q)
            vy_use = _res_q(vy, Q)
            R_y = np.zeros((U, U), dtype=np.float64)
            R_y[iu, ju] = vy_use
            R_y[ju, iu] = vy_use
        else:
            vx_use = vx
            vy_use = vy
            R_y = mat_y

        r_obs = safe_pearson(vx_use, vy_use)
        rho_obs = safe_spearman(vx_use, vy_use)

        # Vectorized across all n_perm permutations at once!
        vx_c = vx_use - vx_use.mean()
        vx_n = vx_c / max(1e-12, float(np.linalg.norm(vx_c)))
        rx_c = _fast_ranks(vx_use)
        rx_c -= rx_c.mean()
        rx_n = rx_c / max(1e-12, float(np.linalg.norm(rx_c)))

        # Build (n_perm, n_pairs) permuted matrix
        Y_p = R_y[perms[:, iu], perms[:, ju]]
        if Q is not None:
            Y_p = Y_p - (Y_p @ Q) @ Q.T
        Y_c = Y_p - Y_p.mean(axis=1, keepdims=True)
        Y_norm = np.maximum(np.linalg.norm(Y_c, axis=1), 1e-12)
        r_null = (Y_c @ vx_n) / Y_norm

        # Fast rank correlation across rows
        ord_p = np.argsort(Y_p, axis=1, kind="mergesort")
        R_p = np.empty_like(Y_p)
        row_idx = np.arange(n_perm)[:, None]
        R_p[row_idx, ord_p] = np.arange(n_pairs, dtype=np.float64)
        R_c = R_p - R_p.mean(axis=1, keepdims=True)
        R_norm = np.maximum(np.linalg.norm(R_c, axis=1), 1e-12)
        rho_null = (R_c @ rx_n) / R_norm

        p_r = int(np.sum(r_null >= r_obs))
        p_rho = int(np.sum(rho_null >= rho_obs))
        return r_obs, p_r, rho_obs, p_rho

    print(f"\n  [1.1] Folio Mantel M vs E|DIFF_M — {label} (U={U}, pairs={n_pairs}, {n_perm}x node perms):")
    pairs_spec = (
        ("M_cenCos vs E_cenCos", mats["sim_M_cenCos"], mats["sim_E_cenCos"]),
        ("M_cenCos vs E_diffM", mats["sim_M_cenCos"], mats["sim_E_diffM"]),
        ("M_jacc   vs E_diffM", mats["sim_M_jacc"], mats["sim_E_diffM"]),
        ("M_jaccNT vs E_diffM", mats["sim_M_jacc_nt"], mats["sim_E_diffM"]),
    )
    out: dict[str, object] = {}
    for pname, mx, my in pairs_spec:
        r0, pr0, rh0, prh0 = mantel_test(mx, my, None)
        r1, pr1, rh1, prh1 = mantel_test(mx, my, Q_struct)
        extra = ""
        if subset == "ALL_B":
            r2, pr2, rh2, prh2 = mantel_test(mx, my, Q_with_sec)
            extra = f" | +SEC: r={r2:+.3f}(p={pr2:3d}) rho={rh2:+.3f}(p={prh2:3d})"
            out[pname + "_sec"] = (r2, pr2, rh2, prh2)
        out[pname] = (r0, pr0, rh0, prh0, r1, pr1, rh1, prh1)
        print(
            f"    {pname:<22} | RAW: r={r0:+.3f}(p={pr0:3d}/200) rho={rh0:+.3f}(p={prh0:3d}) "
            f"| PARTIAL(leaf+bif+dDepth): r={r1:+.3f}(p={pr1:3d}/200) rho={rh1:+.3f}(p={prh1:3d}){extra}"
        )
    return out


def run_within_folio_para_orthogonality(
    label: str,
    b_corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    sec_filter: str | None,
    min_paras: int = 4,
    min_para_tok: int = 12,
    n_perm: int = 200,
    seed: int = SEED,
) -> dict[str, object]:
    """
    Within-folio paragraph scale: tests whether two paragraphs on the SAME folio that share
    more stems M also share more endings E|DIFF_M (controlling for folio_id and para_lag)
    against 200x within-folio paragraph-node permutations.
    """
    fol_blocks = []
    for f in sorted(b_corp.keys(), key=w21.fol_codic_key):
        if sec_filter is not None and meta[f]["section"] != sec_filter:
            continue
        p_raw = []
        for p in b_corp[f]:
            lns = p[1:] if len(p) > 1 else p
            ws = [w for ln in lns for w in ln]
            if len(ws) >= min_para_tok:
                p_raw.append(ws)
        if len(p_raw) < min_paras:
            continue
        m2i: dict[str, int] = {}
        m_tot: collections.Counter[int] = collections.Counter()
        unit_recs = []
        for ws in p_raw:
            rlist = []
            for w in ws:
                _, m, e = w9.canon_pme_split(w, "CANON_A")
                mi = m2i.setdefault(m, len(m2i))
                ei = E23_IDX.get(e, 0)
                rlist.append((mi, ei))
                m_tot[mi] += 1
            unit_recs.append(rlist)
        top10 = {mi for mi, _ in m_tot.most_common(10)}
        mats = build_unit_m_and_e_matrices(unit_recs, len(m2i), len(ENDS_23), top_m_exclude=top10)
        fol_blocks.append((f, len(unit_recs), mats))

    # Build pooled within-folio pair vectors & per-folio residualized matrices
    vx_mc, vx_mj, vy_ec, vy_ed = [], [], [], []
    fol_id_list, lag_list = [], []
    for fi, (_, U, mats) in enumerate(fol_blocks):
        iu, ju = np.triu_indices(U, k=1)
        # Demean within each folio so cross-folio baseline never leaks!
        for arr, dst in (
            (mats["sim_M_cenCos"][iu, ju], vx_mc),
            (mats["sim_M_jacc"][iu, ju], vx_mj),
            (mats["sim_E_cenCos"][iu, ju], vy_ec),
            (mats["sim_E_diffM"][iu, ju], vy_ed),
        ):
            dst.append(arr - float(np.mean(arr)))
        fol_id_list.append(np.full(len(iu), fi, dtype=np.int64))
        lag_list.append((ju - iu).astype(np.float64))

    v_mc = np.concatenate(vx_mc)
    v_mj = np.concatenate(vx_mj)
    v_ec = np.concatenate(vy_ec)
    v_ed = np.concatenate(vy_ed)
    lags = np.concatenate(lag_list)
    # Lag covariates: intercept, lag==1, lag==2, lag==3, log(lag)
    Z_lag = np.column_stack([
        np.ones(len(lags)),
        (lags == 1).astype(np.float64),
        (lags == 2).astype(np.float64),
        (lags == 3).astype(np.float64),
        np.log(lags),
    ])

    Q_lag, _ = np.linalg.qr(Z_lag)
    v_mc_r = v_mc - Q_lag @ (Q_lag.T @ v_mc)
    v_mj_r = v_mj - Q_lag @ (Q_lag.T @ v_mj)
    v_ec_r = v_ec - Q_lag @ (Q_lag.T @ v_ec)
    v_ed_r = v_ed - Q_lag @ (Q_lag.T @ v_ed)

    rng = np.random.default_rng(seed)
    all_perms = [[rng.permutation(U) for _, U, _ in fol_blocks] for _ in range(n_perm)]
    n_pairs_w = len(v_mc)

    def eval_pair_perm(x_key: str, y_key: str, v_x: np.ndarray, v_y: np.ndarray, v_xr: np.ndarray, v_yr: np.ndarray):
        r0 = safe_pearson(v_x, v_y)
        rh0 = safe_spearman(v_x, v_y)
        r1 = safe_pearson(v_xr, v_yr)
        rh1 = safe_spearman(v_xr, v_yr)
        vx_c = v_xr - v_xr.mean()
        vx_n = vx_c / max(1e-12, float(np.linalg.norm(vx_c)))
        ox = np.argsort(v_xr, kind="mergesort")
        rx = np.empty_like(v_xr)
        rx[ox] = np.arange(n_pairs_w, dtype=np.float64)
        rx -= rx.mean()
        rx_n = rx / max(1e-12, float(np.linalg.norm(rx)))

        Y_p = np.empty((n_perm, n_pairs_w), dtype=np.float64)
        for pi_idx, pset in enumerate(all_perms):
            pos = 0
            for (_, U, mats), pm in zip(fol_blocks, pset):
                iu_f, ju_f = np.triu_indices(U, k=1)
                arr = mats[y_key][pm[iu_f], pm[ju_f]]
                L_f = len(arr)
                Y_p[pi_idx, pos : pos + L_f] = arr - float(np.mean(arr))
                pos += L_f
        Y_p = Y_p - (Y_p @ Q_lag) @ Q_lag.T
        Y_c = Y_p - Y_p.mean(axis=1, keepdims=True)
        r1_null = (Y_c @ vx_n) / np.maximum(np.linalg.norm(Y_c, axis=1), 1e-12)
        ord_p = np.argsort(Y_p, axis=1, kind="mergesort")
        R_p = np.empty_like(Y_p)
        R_p[np.arange(n_perm)[:, None], ord_p] = np.arange(n_pairs_w, dtype=np.float64)
        R_c = R_p - R_p.mean(axis=1, keepdims=True)
        rh1_null = (R_c @ rx_n) / np.maximum(np.linalg.norm(R_c, axis=1), 1e-12)
        pr1 = int(np.sum(r1_null >= r1))
        prh1 = int(np.sum(rh1_null >= rh1))
        return r0, rh0, r1, pr1, rh1, prh1

    n_p_tot = sum(U for _, U, _ in fol_blocks)
    print(f"\n  [1.1b] Within-folio paragraph M vs E|DIFF_M — {label} (fols={len(fol_blocks)}, paras={n_p_tot}, pairs={len(v_mc)}, {n_perm}x perms):")
    for pname, xk, yk, vx, vy, vxr, vyr in (
        ("M_cenCos vs E_cenCos", "sim_M_cenCos", "sim_E_cenCos", v_mc, v_ec, v_mc_r, v_ec_r),
        ("M_cenCos vs E_diffM", "sim_M_cenCos", "sim_E_diffM", v_mc, v_ed, v_mc_r, v_ed_r),
        ("M_jacc   vs E_diffM", "sim_M_jacc", "sim_E_diffM", v_mj, v_ed, v_mj_r, v_ed_r),
    ):
        r0, rh0, r1, pr1, rh1, prh1 = eval_pair_perm(xk, yk, vx, vy, vxr, vyr)
        print(
            f"    {pname:<22} | WFOL_RAW: r={r0:+.3f} rho={rh0:+.3f} "
            f"| PARTIAL(+para_lag): r={r1:+.3f}(p={pr1:3d}/200) rho={rh1:+.3f}(p={prh1:3d}/200)"
        )
    return {"n_fols": len(fol_blocks), "n_pairs": len(v_mc)}


# ======================================================================================
# PART 1.2: QUIRE-DEPTH GUARD ([I681]) FOR BIFOLIO LOCK IN BOTH E|DIFF_M AND M
# ======================================================================================

def run_quire_depth_guard_i681(
    label: str,
    b_corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    sec_name: str,
    hand_filter: str | None = None,
    n_perm: int = 200,
    seed: int = SEED,
) -> dict[str, object]:
    """
    Definitive [I681] guard inside pure BALNEO (H2, Q13/M) and STARS (H3 / all, Q20/T):
      - Tests BOTH E|DIFF_M (cenCos_E, P(E=E|DIFF_M)) AND pure stems M (cenCos_M, Jaccard_M).
      - Compares true opposite-side bifolio partners SAME_BIF_NONADJ (dDepth=0, |df|>1)
        against FAKE_SYM_DDEPTH_1 (opposite side of quire center, |depth_1 - depth_2|=1)
        and OPP_SIDE_DDEPTH_GE2 (|depth_1 - depth_2|>=2).
      - Measures mirror gradient r(PC1_E, depth_from_center) & r(PC1_M, depth_from_center),
        prints per-depth side0 vs side1 profile, and repeats SAME_BIF_NONADJ vs
        FAKE_SYM_DDEPTH_1 after OLS detrending P_E and P_M on [1, depth, depth^2]!
    """
    fols = [
        f for f in sorted(b_corp.keys(), key=w21.fol_codic_key)
        if meta[f]["section"] == sec_name and (hand_filter is None or meta[f]["hand"] == hand_filter)
    ]
    n_f = len(fols)
    m2i: dict[str, int] = {}
    unit_recs: list[list[tuple[int, int]]] = []
    for f in fols:
        rlist = []
        for p in b_corp[f]:
            lns = p[1:] if len(p) > 1 else p
            for ln in lns:
                for w in ln:
                    _, m, e = w9.canon_pme_split(w, "CANON_A")
                    mi = m2i.setdefault(m, len(m2i))
                    ei = E23_IDX.get(e, 0)
                    rlist.append((mi, ei))
        unit_recs.append(rlist)

    mats = build_unit_m_and_e_matrices(unit_recs, len(m2i), len(ENDS_23))
    d_out, d_cen, sides = compute_quire_sides_and_depths(fols, meta)
    leaves = [meta[f]["leaf"] for f in fols]
    bifs = [meta[f]["bifolio"] for f in fols]

    # PC1 of P_E and P_M (oriented so outer/y-edy is consistent)
    P_e = mats["P_E"]
    Xe = P_e - P_e.mean(axis=0)
    Ue, se, Vte = np.linalg.svd(Xe, full_matrices=False)
    pc1_e = Ue[:, 0] * se[0]
    if Vte[0, E23_IDX["edy"]] + Vte[0, E23_IDX["y"]] < 0:
        pc1_e = -pc1_e

    P_m = mats["P_M"]
    Xm = P_m - P_m.mean(axis=0)
    Um, sm, _ = np.linalg.svd(Xm, full_matrices=False)
    pc1_m = Um[:, 0] * sm[0]

    # Detrended (linear + quadratic in depth_from_center) P_E and P_M residual cosine matrices
    d_arr = np.array(d_cen, dtype=np.float64)
    Z_dep = np.column_stack([np.ones(n_f), d_arr, d_arr ** 2])
    Xe_det = P_e - Z_dep @ np.linalg.lstsq(Z_dep, P_e, rcond=None)[0]
    Xe_det_u = Xe_det / np.maximum(np.linalg.norm(Xe_det, axis=1, keepdims=True), 1e-12)
    sim_E_det = Xe_det_u @ Xe_det_u.T

    Xm_det = P_m - Z_dep @ np.linalg.lstsq(Z_dep, P_m, rcond=None)[0]
    Xm_det_u = Xm_det / np.maximum(np.linalg.norm(Xm_det, axis=1, keepdims=True), 1e-12)
    sim_M_det = Xm_det_u @ Xm_det_u.T

    # Mirror gradient r(PC1, depth_from_center) with 200x leaf-preserving permutations
    uniq_leaves = []
    leaf_to_fidxs: dict[str, list[int]] = collections.defaultdict(list)
    for fi, lf in enumerate(leaves):
        if lf not in leaf_to_fidxs:
            uniq_leaves.append(lf)
        leaf_to_fidxs[lf].append(fi)
    rng = np.random.default_rng(seed)

    r_pe_d = safe_pearson(pc1_e, d_arr)
    rho_pe_d = safe_spearman(pc1_e, d_arr)
    r_pm_d = safe_pearson(pc1_m, d_arr)
    rho_pm_d = safe_spearman(pc1_m, d_arr)
    null_r_pe, null_r_pm = [], []
    for _ in range(n_perm):
        lp = rng.permutation(len(uniq_leaves))
        dp = np.zeros(n_f, dtype=np.float64)
        for idx_new, idx_old in enumerate(lp):
            lf_new = uniq_leaves[idx_new]
            lf_old = uniq_leaves[idx_old]
            d_val = d_arr[leaf_to_fidxs[lf_old][0]]
            for fi in leaf_to_fidxs[lf_new]:
                dp[fi] = d_val
        null_r_pe.append(abs(safe_pearson(pc1_e, dp)))
        null_r_pm.append(abs(safe_pearson(pc1_m, dp)))
    p_pe_d = sum(1 for x in null_r_pe if x >= abs(r_pe_d))
    p_pm_d = sum(1 for x in null_r_pm if x >= abs(r_pm_d))

    # Build opposite-side pair categories by |depth_i - depth_j|
    cats: dict[str, list[tuple[int, int]]] = {
        "SAME_LEAF": [],
        "SAME_BIF_OPP_ALL(dD=0)": [],
        "SAME_BIF_NONADJ(dD=0,|df|>1)": [],
        "FAKE_SYM_DDEPTH_1(opp,dD=1)": [],
        "FAKE_SYM_DDEPTH_1_NONADJ": [],
        "OPP_SIDE_DDEPTH_GE2": [],
        "SAME_SIDE_DDEPTH_1": [],
        "SAME_SIDE_DDEPTH_GE2": [],
    }
    for i in range(n_f):
        for j in range(i + 1, n_f):
            dd = abs(d_cen[i] - d_cen[j])
            df = j - i
            if leaves[i] == leaves[j]:
                cats["SAME_LEAF"].append((i, j))
            elif sides[i] != sides[j]:
                if dd == 0:
                    cats["SAME_BIF_OPP_ALL(dD=0)"].append((i, j))
                    if df > 1:
                        cats["SAME_BIF_NONADJ(dD=0,|df|>1)"].append((i, j))
                elif dd == 1:
                    cats["FAKE_SYM_DDEPTH_1(opp,dD=1)"].append((i, j))
                    if df > 1:
                        cats["FAKE_SYM_DDEPTH_1_NONADJ"].append((i, j))
                else:
                    cats["OPP_SIDE_DDEPTH_GE2"].append((i, j))
            else:
                if dd == 1:
                    cats["SAME_SIDE_DDEPTH_1"].append((i, j))
                elif dd >= 2:
                    cats["SAME_SIDE_DDEPTH_GE2"].append((i, j))

    # Build opposite-half leaf permutations (permute side-1 leaves among themselves!)
    side1_leaves = [lf for lf in uniq_leaves if sides[leaf_to_fidxs[lf][0]] == 1]
    s1_perms: list[list[int]] = []
    for _ in range(n_perm):
        perm_f = list(range(n_f))
        p_s1 = rng.permutation(len(side1_leaves))
        for k_new, k_old in enumerate(p_s1):
            l_new = leaf_to_fidxs[side1_leaves[k_new]]
            l_old = leaf_to_fidxs[side1_leaves[k_old]]
            for a_idx, fi_new in enumerate(l_new):
                perm_f[fi_new] = l_old[a_idx % len(l_old)]
        s1_perms.append(perm_f)

    # Also build full-quire leaf permutations (permutes all leaves keeping r-v intact)
    full_perms: list[list[int]] = []
    for _ in range(n_perm):
        perm_f = list(range(n_f))
        p_all = rng.permutation(len(uniq_leaves))
        for k_new, k_old in enumerate(p_all):
            l_new = leaf_to_fidxs[uniq_leaves[k_new]]
            l_old = leaf_to_fidxs[uniq_leaves[k_old]]
            for a_idx, fi_new in enumerate(l_new):
                perm_f[fi_new] = l_old[a_idx % len(l_old)]
        full_perms.append(perm_f)

    def eval_cat(prs: list[tuple[int, int]], pm: list[int] | None = None) -> dict[str, float]:
        if not prs:
            return {k: float("nan") for k in ("e_cc", "e_p", "e_det", "m_cc", "m_j", "m_det")}
        ecc = edet = mcc = mj = mdet = num_s = den_s = 0.0
        for i, j in prs:
            pi = pm[i] if pm is not None else i
            pj = pm[j] if pm is not None else j
            ecc += float(mats["sim_E_cenCos"][pi, pj])
            edet += float(sim_E_det[pi, pj])
            mcc += float(mats["sim_M_cenCos"][pi, pj])
            mj += float(mats["sim_M_jacc"][pi, pj])
            mdet += float(sim_M_det[pi, pj])
            num_s += float(mats["num_E_diffM"][pi, pj])
            den_s += float(mats["den_E_diffM"][pi, pj])
        k = float(len(prs))
        return {
            "e_cc": ecc / k,
            "e_p": 100.0 * num_s / max(1.0, den_s),
            "e_det": edet / k,
            "m_cc": mcc / k,
            "m_j": mj / k,
            "m_det": mdet / k,
        }

    print(f"\n  [1.2] [I681] Quire-Depth Guard — {label} (N_fol={n_f}, N_leaves={len(uniq_leaves)}, {n_perm}x perms):")
    print(
        f"    Mirror gradient vs depth_from_center: "
        f"E_PC1 r={r_pe_d:+.3f} rho={rho_pe_d:+.3f} (2-sided p={p_pe_d:3d}/200) | "
        f"M_PC1 r={r_pm_d:+.3f} rho={rho_pm_d:+.3f} (2-sided p={p_pm_d:3d}/200)"
    )

    # Print per-depth side0 vs side1 profile for PC1_E and PC1_M
    by_d_s: dict[tuple[int, int], list[int]] = collections.defaultdict(list)
    for fi in range(n_f):
        by_d_s[(d_out[fi], sides[fi])].append(fi)
    prof_e, prof_m = [], []
    s0_e, s1_e, s0_m, s1_m = [], [], [], []
    for d in sorted(set(d_out)):
        i0 = by_d_s.get((d, 0), [])
        i1 = by_d_s.get((d, 1), [])
        if i0 and i1:
            ve0 = float(np.mean(pc1_e[i0]))
            ve1 = float(np.mean(pc1_e[i1]))
            vm0 = float(np.mean(pc1_m[i0]))
            vm1 = float(np.mean(pc1_m[i1]))
            s0_e.append(ve0)
            s1_e.append(ve1)
            s0_m.append(vm0)
            s1_m.append(vm1)
            prof_e.append(f"d{d}({ve0:+.2f}~{ve1:+.2f})")
            prof_m.append(f"d{d}({vm0:+.2f}~{vm1:+.2f})")
    r_mir_e = safe_pearson(np.array(s0_e), np.array(s1_e))
    r_mir_m = safe_pearson(np.array(s0_m), np.array(s1_m))
    print(f"    Per-bifolio PC1_E (outer->inner, side0~side1): {' '.join(prof_e)} | r(side0,side1)={r_mir_e:+.3f}")
    print(f"    Per-bifolio PC1_M (outer->inner, side0~side1): {' '.join(prof_m)} | r(side0,side1)={r_mir_m:+.3f}")

    print(
        f"    {'Category':<30} {'n':>3} | {'E_cenCos':>8} {'E|dM%':>6} {'E_detCos':>8} | "
        f"{'M_cenCos':>8} {'M_Jacc':>6} {'M_detCos':>8}"
    )
    obs_c = {}
    for cn, prs in cats.items():
        v = eval_cat(prs)
        obs_c[cn] = v
        print(
            f"    {cn:<30} {len(prs):3d} | {v['e_cc']:+8.3f} {v['e_p']:6.2f} {v['e_det']:+8.3f} | "
            f"{v['m_cc']:+8.3f} {v['m_j']:6.3f} {v['m_det']:+8.3f}"
        )

    # Key [I681] contrasts against BOTH opposite-half leaf perms (s1_perms) & full-quire leaf perms (full_perms)
    contrasts = (
        ("SAME_BIF_NONADJ(dD=0,|df|>1)", "FAKE_SYM_DDEPTH_1(opp,dD=1)"),
        ("SAME_BIF_NONADJ(dD=0,|df|>1)", "FAKE_SYM_DDEPTH_1_NONADJ"),
        ("SAME_BIF_NONADJ(dD=0,|df|>1)", "OPP_SIDE_DDEPTH_GE2"),
        ("FAKE_SYM_DDEPTH_1(opp,dD=1)", "OPP_SIDE_DDEPTH_GE2"),
    )
    out_con = {}
    for ca, cb in contrasts:
        pa, pb = cats[ca], cats[cb]
        va, vb = obs_c[ca], obs_c[cb]
        de_cc = va["e_cc"] - vb["e_cc"]
        de_p = va["e_p"] - vb["e_p"]
        de_det = va["e_det"] - vb["e_det"]
        dm_cc = va["m_cc"] - vb["m_cc"]
        dm_j = va["m_j"] - vb["m_j"]
        dm_det = va["m_det"] - vb["m_det"]

        # Opposite-half leaf permutation null
        ns1_ecc, ns1_ep, ns1_edet, ns1_mcc, ns1_mdet = [], [], [], [], []
        for pm in s1_perms:
            ea = eval_cat(pa, pm)
            eb = eval_cat(pb, pm)
            ns1_ecc.append(ea["e_cc"] - eb["e_cc"])
            ns1_ep.append(ea["e_p"] - eb["e_p"])
            ns1_edet.append(ea["e_det"] - eb["e_det"])
            ns1_mcc.append(ea["m_cc"] - eb["m_cc"])
            ns1_mdet.append(ea["m_det"] - eb["m_det"])
        _, ze_cc, pe_cc = zp_stats(de_cc, ns1_ecc)
        _, ze_p, pe_p = zp_stats(de_p, ns1_ep)
        _, ze_det, pe_det = zp_stats(de_det, ns1_edet)
        _, zm_cc, pm_cc = zp_stats(dm_cc, ns1_mcc)
        _, zm_det, pm_det = zp_stats(dm_det, ns1_mdet)
        out_con[(ca, cb)] = {
            "de_cc": de_cc, "pe_cc": pe_cc, "de_p": de_p, "pe_p": pe_p,
            "de_det": de_det, "pe_det": pe_det, "dm_cc": dm_cc, "pm_cc": pm_cc,
            "dm_det": dm_det, "pm_det": pm_det,
        }
        short_a = ca.split("(")[0]
        short_b = cb.split("(")[0]
        print(
            f"    Contrast {short_a} - {short_b} [200x opp-half leaf perm]:\n"
            f"      E: dCenCos={de_cc:+.3f}(z={ze_cc:+4.1f},p={pe_cc:3d}) dP={de_p:+.2f}pp(z={ze_p:+4.1f},p={pe_p:3d}) "
            f"dDetCos={de_det:+.3f}(z={ze_det:+4.1f},p={pe_det:3d})\n"
            f"      M: dCenCos={dm_cc:+.3f}(z={zm_cc:+4.1f},p={pm_cc:3d}) dJacc={dm_j:+.3f} "
            f"dDetCos={dm_det:+.3f}(z={zm_det:+4.1f},p={pm_det:3d})"
        )
    return {"r_pe_d": r_pe_d, "p_pe_d": p_pe_d, "r_pm_d": r_pm_d, "p_pm_d": p_pm_d, "contrasts": out_con}


# ======================================================================================
# PART 1.3: INVERSE ALLOGRAPHIC COLLAPSE DIRECTLY ON REAL CURRIER B (ZL & IT + ANCHORS)
# ======================================================================================

COLLAPSE_MAPS: dict[str, dict[str, str]] = {
    "RAW_B": {},
    "STEP1_PC1_3PAIRS": {
        "eedy": "edy",
        "eey": "ey",
        "ain": "aiin",
    },
    "STEP2A_PC1_C0C1_PAIRS": {
        "eedy": "edy",
        "dy": "edy",
        "eey": "ey",
        "ain": "aiin",
        "air": "ar",
        "in": "iin",
        "am": "om",
        "ody": "y",
    },
    "STEP2B_BROAD_4PARADIGM": {
        # C1 -> edy
        "eedy": "edy", "ey": "edy", "eey": "edy", "dy": "edy",
        # C0 -> aiin
        "ain": "aiin", "ar": "aiin", "al": "aiin", "air": "aiin", "r": "aiin", "l": "aiin",
        # C2 -> y
        "or": "y", "in": "y", "iin": "y", "ody": "y",
        # C3 -> ol
        "s": "ol", "am": "ol", "om": "ol", "m": "ol", "an": "ol", "on": "ol", "n": "ol",
    },
}


def apply_ending_collapse(
    corp: dict[str, list[list[list[str]]]],
    emap: dict[str, str],
) -> tuple[dict[str, list[list[list[str]]]], float]:
    if not emap:
        return corp, 0.0
    out: dict[str, list[list[list[str]]]] = {}
    n_tot = n_chg = 0
    for f, ps in corp.items():
        fps = []
        for p in ps:
            plns = []
            for ln in p:
                row = []
                for w in ln:
                    n_tot += 1
                    pr, m, en = w9.canon_pme_split(w, "CANON_A")
                    if en in emap:
                        en_new = emap[en]
                        w_new = pr + m + en_new
                        # Preserve clean CANON_A split; only rewrite if clean
                        if w9.canon_pme_split(w_new, "CANON_A") == (pr, m, en_new):
                            row.append(w_new)
                            n_chg += 1
                            continue
                    row.append(w)
                plns.append(row)
            fps.append(plns)
        out[f] = fps
    return out, 100.0 * n_chg / max(1, n_tot)


def eval_collapse_row(
    name: str,
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    chg_pct: float,
    seed: int = SEED,
) -> dict[str, float]:
    """
    Fast, exact inverse-allograph metrics:
      Types, TTR1k, Hapax%, OOV_50/50%, PB_ex, PB_bd, H(E), I(M;E), tail(M)%,
      N_eff(E|M), N_eff_50, LAG>=3 (V0, V4, d=V4-V0, EX, DE), Part 1B (obs, d_pp),
      and E|DIFF_M (S1-S6).
    """
    rng = random.Random(seed + 77)
    all_w = [w for ps in corp.values() for p in ps for ln in p for w in ln]
    n_tot = len(all_w)
    wc = collections.Counter(all_w)
    n_typ = len(wc)
    ttr_chunks = [len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, n_tot - 1000, 1000)]
    ttr1k = statistics.fmean(ttr_chunks) if ttr_chunks else (n_typ / max(1, n_tot))
    hapax_pct = 100.0 * sum(1 for c in wc.values() if c == 1) / max(1, n_typ)

    # ODD->EVEN OOV%
    fols_s = sorted(corp)
    tr_vocab = {w for i, f in enumerate(fols_s) if i % 2 == 1 for p in corp[f] for ln in p for w in ln}
    te_ws = [w for i, f in enumerate(fols_s) if i % 2 == 0 for p in corp[f] for ln in p for w in ln]
    oov_pct = 100.0 * sum(1 for w in te_ws if w not in tr_vocab) / max(1, len(te_ws))

    # PB_ex & PB_bd (5x within-folio shuffle)
    bmap = {w: w9.body_key_canon(w) for w in wc}
    top30_w = {w for w, _ in wc.most_common(30)}
    body_c = collections.Counter(bmap[w] for w in all_w)
    top30_b = {b for b, _ in body_c.most_common(30)}

    def count_pb(fp_d):
        px = pb = 0
        for ps in fp_d.values():
            if len(ps) < 2:
                continue
            for p in ps:
                ws = [w for ln in p for w in ln]
                ce = collections.Counter(w for w in ws if w not in top30_w)
                px += sum(c * (c - 1) // 2 for c in ce.values() if c >= 2)
                cb = collections.Counter(bmap[w] for w in ws if bmap[w] not in top30_b)
                pb += sum(c * (c - 1) // 2 for c in cb.values() if c >= 2)
        return px, pb

    obs_px, obs_pb = count_pb(corp)
    nx_l, nb_l = [], []
    for _ in range(5):
        sh_f = {}
        for fol, ps in corp.items():
            fw = [w for p in ps for ln in p for w in ln]
            rng.shuffle(fw)
            pos = 0
            nps = []
            for p in ps:
                L = sum(len(ln) for ln in p)
                nps.append([fw[pos : pos + L]])
                pos += L
            sh_f[fol] = nps
        a, b = count_pb(sh_f)
        nx_l.append(a)
        nb_l.append(b)
    pb_ex_r = obs_px / max(1.0, statistics.fmean(nx_l))
    pb_bd_r = obs_pb / max(1.0, statistics.fmean(nb_l))

    pairs = w18.extract_stem_end_pairs_voynich(corp, False)
    n_tot = len(pairs)
    e_c: collections.Counter[str] = collections.Counter()
    m_c: collections.Counter[str] = collections.Counter()
    me_c: collections.Counter[tuple[str, str]] = collections.Counter()
    t_c: collections.Counter[str] = collections.Counter()
    te_c: collections.Counter[tuple[str, str]] = collections.Counter()
    by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for m, e in pairs:
        e_c[e] += 1
        m_c[m] += 1
        me_c[(m, e)] += 1
        tl = w18.m_tail_canon(m)
        t_c[tl] += 1
        te_c[(tl, e)] += 1
        by_m[m][e] += 1

    def ent(ctr: collections.Counter) -> float:
        s = float(sum(ctr.values()))
        return -sum((c / s) * math.log2(c / s) for c in ctr.values() if c > 0)

    H_e = ent(e_c)
    H_m = ent(m_c)
    H_me = ent(me_c)
    I_me = 1000.0 * (H_m + H_e - H_me)
    I_te = 1000.0 * (ent(t_c) + H_e - ent(te_c))
    tail_pct = 100.0 * I_te / max(1e-9, I_me)

    neff_all = []
    neff_50 = []
    for m, ec in by_m.items():
        tot_m = sum(ec.values())
        if tot_m >= 10:
            hm = ent(ec)
            neff_all.append(2.0 ** hm)
            if tot_m >= 50:
                neff_50.append(2.0 ** hm)
    neff_m = statistics.fmean(neff_all) if neff_all else 0.0
    neff_m50 = statistics.fmean(neff_50) if neff_50 else 0.0

    # LAG>=3 V0 vs V4 & EX vs DE (exact O(L) = all pairs minus lag 1 & 2, w9 canonical filter)
    pm, vm, ks = w9.build_pme_and_keep_sets(corp)
    keep_v0 = ks["V0_EXACT"]
    keep_m = ks["V4_CORE_ONLY"]

    def count_lag3_fast(ws: list[str]) -> tuple[int, int, int, int]:
        L = len(ws)
        if L < 4:
            return 0, 0, 0, 0
        c_v0: collections.Counter[str] = collections.Counter()
        c_m: collections.Counter[str] = collections.Counter()
        c_me: collections.Counter[tuple[str, str]] = collections.Counter()
        for w in ws:
            if w in keep_v0:
                c_v0[w] += 1
            _, m, e = pm[w]
            if m in keep_m:
                c_m[m] += 1
                c_me[(m, e)] += 1
        v0 = sum(c * (c - 1) // 2 for c in c_v0.values() if c >= 2)
        v4 = sum(c * (c - 1) // 2 for c in c_m.values() if c >= 2)
        ex = sum(c * (c - 1) // 2 for c in c_me.values() if c >= 2)
        # Subtract lag == 1 and lag == 2 pairs
        for d in (1, 2):
            for a in range(L - d):
                wa, wb = ws[a], ws[a + d]
                if wa == wb and wa in keep_v0:
                    v0 -= 1
                _, ma, ea = pm[wa]
                _, mb, eb = pm[wb]
                if ma == mb and ma in keep_m:
                    v4 -= 1
                    if ea == eb:
                        ex -= 1
        return v0, v4, ex, v4 - ex

    obs_v0 = obs_v4 = obs_ex = obs_de = 0
    for ps in corp.values():
        for p in ps:
            lns = p[1:] if len(p) > 1 else p
            a0, a4, ax, ad = count_lag3_fast([w for ln in lns for w in ln])
            obs_v0 += a0
            obs_v4 += a4
            obs_ex += ax
            obs_de += ad
    n_v0, n_v4, n_ex, n_de = [], [], [], []
    for _ in range(15):
        v0s = v4s = exs = des = 0
        for ps in corp.values():
            fw = [w for p in ps for ln in (p[1:] if len(p) > 1 else p) for w in ln]
            rng.shuffle(fw)
            pos = 0
            for p in ps:
                lns = p[1:] if len(p) > 1 else p
                L = sum(len(ln) for ln in lns)
                a0, a4, ax, ad = count_lag3_fast(fw[pos : pos + L])
                pos += L
                v0s += a0
                v4s += a4
                exs += ax
                des += ad
        n_v0.append(v0s)
        n_v4.append(v4s)
        n_ex.append(exs)
        n_de.append(des)
    v0_r = obs_v0 / max(1.0, statistics.fmean(n_v0))
    v4_r = obs_v4 / max(1.0, statistics.fmean(n_v4))
    ex_r = obs_ex / max(1.0, statistics.fmean(n_ex))
    de_r = obs_de / max(1.0, statistics.fmean(n_de))

    # Part 1B P(E_a==E_b | same V4_KEEP M, lag>=3) vs DIFF_PARA_SAME_FOL
    p_same_e_obs = 100.0 * obs_ex / max(1, obs_ex + obs_de)
    dp_num = dp_den = 0
    for ps in corp.values():
        if len(ps) < 2:
            continue
        p_by_m = []
        for p in ps:
            lns = p[1:] if len(p) > 1 else p
            dm_p: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
            for ln in lns:
                for w in ln:
                    _, m, e = pm[w]
                    if m in keep_m:
                        dm_p[m][e] += 1
            p_by_m.append(dm_p)
        for i in range(len(p_by_m)):
            for j in range(i + 1, len(p_by_m)):
                d1, d2 = p_by_m[i], p_by_m[j]
                for m in d1.keys() & d2.keys():
                    c1, c2 = d1[m], d2[m]
                    dp_den += sum(c1.values()) * sum(c2.values())
                    for e in c1.keys() & c2.keys():
                        dp_num += c1[e] * c2[e]
    p_same_e_dp = 100.0 * dp_num / max(1, dp_den)
    part1b_d = p_same_e_obs - p_same_e_dp

    # E|DIFF_M S1->S6 (fast, n_null=1)
    pm_c = w19.build_paradigm_maps(corp, min_freq=20)
    elad = w20.compute_generic_e_ladder(
        corp, meta, lambda w: (w9.canon_pme_split(w, "CANON_A")[1], w9.canon_pme_split(w, "CANON_A")[2]),
        pm_c["stem_to_c"][4], pm_c["end_to_c"][4], body_only=True, n_null=1, seed=seed + 31,
    )
    dm = elad["obs"]["DIFF_M_ANY"]
    dm_s16 = dm[0] - dm[5]

    print(
        f"    {name:<26} (chg={chg_pct:4.1f}%) | Typ={n_typ:4d} TTR={ttr1k:.3f} "
        f"Hap={hapax_pct:4.1f}% OOV={oov_pct:4.1f}% | "
        f"PB_ex={pb_ex_r:.2f}x PB_bd={pb_bd_r:.2f}x | "
        f"H(E)={H_e:.2f}b I(M;E)={I_me:6.1f}({tail_pct:4.1f}%) Neff={neff_m:.2f}(50:{neff_m50:.2f}) | "
        f"V0={v0_r:.2f} V4={v4_r:.2f}(d={v4_r-v0_r:+.2f}) EX/DE={ex_r:.2f}/{de_r:.2f} "
        f"P1B={p_same_e_obs:4.1f}%({part1b_d:+.1f}pp) | dE_dM={dm_s16:+.2f}pp"
    )
    return {
        "types": float(n_typ), "ttr": ttr1k, "hap": hapax_pct,
        "oov": oov_pct, "pb_ex": pb_ex_r, "pb_bd": pb_bd_r,
        "H_e": H_e, "I_me": I_me, "tail_pct": tail_pct, "neff": neff_m,
        "v0": v0_r, "v4": v4_r, "ex": ex_r, "de": de_r, "p1b_d": part1b_d, "dm_s16": dm_s16,
    }


def run_inverse_allograph_collapse(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    lat_prose: dict[str, list[list[list[str]]]],
) -> None:
    print("\n  [1.3] Inverse Allographic Collapse Directly on Real Currier B (ZL & IT + Clean Anchors vs 15th-c Latin):")
    for tr_lbl, corp, meta in (("B_ZL", b_zl, meta_zl), ("B_IT", b_it, meta_it)):
        print(f"    --- {tr_lbl} ---")
        for step_nm, emap in COLLAPSE_MAPS.items():
            c_col, chg = apply_ending_collapse(corp, emap)
            eval_collapse_row(f"{tr_lbl}_{step_nm}", c_col, meta, chg, seed=SEED + 300)

    # Reference 15th-c Latin row
    r_lat = w17.eval_lang_benchmark_row(lat_prose, "REF_LAT_3TR", "FIXED", use_canon_b=False, n_perm=5, seed=SEED + 399)
    print(
        f"    REF_LAT_3TR (15th-c raw)   (chg= 0.0%) | Typ={int(r_lat['types']):4d} TTR={float(r_lat['ttr1k']):.3f} "
        f"Hap={float(r_lat['hapax']):4.1f}% OOV={float(r_lat['oov']):4.1f}% | "
        f"PB_ex={float(r_lat['pb_ex']):.2f}x PB_bd={float(r_lat['pb_bd']):.2f}x"
    )

    # Clean anchors f66r & f85r1 check
    print("    --- Clean Anchors (f66r & f85r1) under Inverse Allograph Collapse ---")
    for pg in ("f66r", "f85r1"):
        cl_lines = harness.load_clean(pg, min_words=3)
        ws0 = [w for cl in cl_lines for raw_w in cl.words for w in raw_w.split(",") if w]
        parts = []
        for step_nm, emap in COLLAPSE_MAPS.items():
            ws = []
            chg = 0
            for w in ws0:
                pr, m, en = w9.canon_pme_split(w, "CANON_A")
                if en in emap:
                    wn = pr + m + emap[en]
                    if w9.canon_pme_split(wn, "CANON_A") == (pr, m, emap[en]):
                        ws.append(wn)
                        chg += 1
                        continue
                ws.append(w)
            wc = collections.Counter(ws)
            ec = collections.Counter(w9.canon_pme_split(w, "CANON_A")[2] for w in ws)
            he = -sum((c / len(ws)) * math.log2(c / len(ws)) for c in ec.values())
            hap = 100.0 * sum(1 for c in wc.values() if c == 1) / max(1, len(wc))
            parts.append(f"{step_nm.split('_')[0]}:Typ={len(wc)},Hap={hap:.0f}%,H(E)={he:.2f}b(chg={100*chg/len(ws):.0f}%)")
        print(f"      CLEAN {pg:<5} (N={len(ws0):3d}): " + " | ".join(parts))


def run_part1(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    reglue_zl: dict[str, list[list[list[str]]]],
    reglue_it: dict[str, list[list[list[str]]]],
    lat_prose: dict[str, list[list[list[str]]]],
) -> None:
    print("\n=== PART 1: M vs E|DIFF_M ORTHOGONALITY (MANTEL), [I681] QUIRE-DEPTH GUARD & INVERSE ALLOGRAPH COLLAPSE ===")

    # 1.1 Folio Mantel orthogonality
    for tr_lbl, corp, meta in (
        ("B_ZL", b_zl, meta_zl),
        ("B_IT", b_it, meta_it),
        ("REGLUE_ZL", reglue_zl, meta_zl),
        ("REGLUE_IT", reglue_it, meta_it),
    ):
        for sub in ("ALL_B", "BALNEO", "STARS_H3"):
            run_folio_mantel_block(f"{tr_lbl} {sub}", corp, meta, sub, n_perm=200, seed=SEED + 10)
    run_folio_mantel_block("B_ZL STARS_ALL", b_zl, meta_zl, "STARS_ALL", n_perm=200, seed=SEED + 19)

    # 1.1b Within-folio paragraph orthogonality
    for tr_lbl, corp, meta in (("B_ZL", b_zl, meta_zl), ("B_IT", b_it, meta_it)):
        for sf in ("STARS", "BALNEO", None):
            run_within_folio_para_orthogonality(
                f"{tr_lbl} {sf or 'ALL_B'}", corp, meta, sf, min_paras=4, min_para_tok=12, n_perm=200, seed=SEED + 50
            )

    # 1.2 [I681] Quire-depth guard
    run_quire_depth_guard_i681("B_ZL BALNEO(H2,Q13)", b_zl, meta_zl, "BALNEO", "H2", n_perm=200, seed=SEED + 101)
    run_quire_depth_guard_i681("B_IT BALNEO(H2,Q13)", b_it, meta_it, "BALNEO", "H2", n_perm=200, seed=SEED + 102)
    run_quire_depth_guard_i681("B_ZL STARS(H3,Q20)", b_zl, meta_zl, "STARS", "H3", n_perm=200, seed=SEED + 103)
    run_quire_depth_guard_i681("B_IT STARS(H3,Q20)", b_it, meta_it, "STARS", "H3", n_perm=200, seed=SEED + 104)
    run_quire_depth_guard_i681("B_ZL STARS(ALL,Q20)", b_zl, meta_zl, "STARS", None, n_perm=200, seed=SEED + 105)
    run_quire_depth_guard_i681("REGLUE_ZL BALNEO(H2)", reglue_zl, meta_zl, "BALNEO", "H2", n_perm=200, seed=SEED + 106)
    run_quire_depth_guard_i681("REGLUE_ZL STARS(H3)", reglue_zl, meta_zl, "STARS", "H3", n_perm=200, seed=SEED + 107)

    # 1.3 Inverse allographic collapse on real B
    run_inverse_allograph_collapse(b_zl, meta_zl, b_it, meta_it, lat_prose)


# ======================================================================================
# PART 2: 3 COMPACT NON-FUNC REVERSIBLE (200/200 RT, ZERO P-LOAD) BIFOLIO-SMOOTH WHEELS
# ======================================================================================

def build_bifolio_smooth_para_weights(
    b_by_fol: dict[str, list[list[list[str]]]],
    meta_b: dict[str, dict[str, str]],
    seed: int = SEED + 5555,
    amp_bif: float = 1.90,
    amp_leaf: float = 0.45,
    rho_para: float = 0.55,
    amp_para: float = 0.90,
) -> dict[tuple[str, int], float]:
    """
    Exact W21 codicological shape:
      - Primary physical bifolio-locked latent z_bif ~ N(0, 1) (shared across opposite
        leaves of the same bifolio, independent across different bifolia -> S4 >> ADJ_DIFF_BIF).
      - Secondary leaf offset z_leaf ~ N(0, 1) (-> SAME_LEAF > SAME_BIF_NONADJ).
      - Smooth within-folio AR(1) paragraph drift z_para (-> S1 > WFOL, para lag1 > lag4+).
    Mapped through sigmoid into (0, 1). read() needs ZERO knowledge of w_para!
    """
    rng = random.Random(seed)
    fols = sorted(b_by_fol.keys(), key=w21.fol_codic_key)
    z_bif: dict[str, float] = {}
    z_leaf: dict[str, float] = {}
    for f in fols:
        bif = meta_b[f]["bifolio"]
        lf = meta_b[f]["leaf"]
        if bif not in z_bif:
            z_bif[bif] = rng.gauss(0.0, 1.0)
        if lf not in z_leaf:
            z_leaf[lf] = rng.gauss(0.0, 1.0)

    sd_p = math.sqrt(max(1e-6, 1.0 - rho_para ** 2))
    w_map: dict[tuple[str, int], float] = {}
    for f in fols:
        zb = z_bif[meta_b[f]["bifolio"]]
        zl = z_leaf[meta_b[f]["leaf"]]
        zp = 0.0
        for pi in range(len(b_by_fol[f])):
            zp = rho_para * zp + sd_p * rng.gauss(0.0, 1.0)
            eta = amp_bif * zb + amp_leaf * zl + amp_para * zp
            w_map[(f, pi)] = 1.0 / (1.0 + math.exp(-eta))
    return w_map


def lat_flex_cls3(w: str) -> int:
    """
    3 authentic 15th-c Latin inflectional classes for Enc2 (COMPACT_TAIL4_ALLO_ABBREV_RT):
      0 (~39% of content tokens): bare / nom-acc-sg (-a, -am, -us, '') -> bifolio-smooth 3-allograph drift
      1 (~29% of content tokens): oblique/plural nominal (-e, -es, -i, -is, -o, -os, -as, -um, -em)
      2 (~32% of content tokens): verbal & other complex inflections (-t, -nt, -ur, -re, -ibus, ...)
    """
    _, suf = w20.split_latin_morph_lossless(w)
    if suf in ("", "a", "am", "us"):
        return 0
    if suf in ("e", "es", "i", "is", "o", "os", "as", "um", "em"):
        return 1
    return 2


def pick_3var_allograph(ef: str, em: str, ep: str, w: float, rng: random.Random) -> str:
    """Smooth 3-variant simplex: w near 1 -> ef, w near 0.5 -> em, w near 0 -> ep."""
    u = rng.random()
    pf = w * w
    pm = 2.0 * w * (1.0 - w)
    if u < pf:
        return ef
    if u < pf + pm:
        return em
    return ep


class W22CompactBifolioSmoothAlloLab:
    """
    3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO core homophones M, ZERO FUNC_31,
    ZERO load on P, 0% CANON_A leak) compact encoders over authentic 15th-c Latin:
      1. COMPACT_BIFOLIO_SMOOTH_ALLO_ABBREV_RT   (LOSSY_ABBREV_BOUND, W17 compact ~1,750 abbr stems)
      2. COMPACT_TAIL4_ALLO_ABBREV_RT            (LOSSY_ABBREV_BOUND, 4 strictly tail-shared 5-end pools)
      3. COMPACT_BIFOLIO_SMOOTH_ALLO_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin, ZERO LOSSY_ABBREV_BOUND)
    """

    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
        lat_prose_corp: dict[str, list[list[list[str]]]],
    ) -> None:
        self.base = w15.W15PosSplitZeroHomLab(b_by_fol, meta_b, lat_by_tr, lat_prose_corp)
        self.b_by_fol = b_by_fol
        self.meta_b = meta_b
        self.lat_prose_corp = lat_prose_corp
        self.w_para_map = build_bifolio_smooth_para_weights(b_by_fol, meta_b, seed=SEED + 5555)

        # Global B ending frequency rank (for natural H(E) & clitic-eligible ends)
        b_ec = collections.Counter(
            w9.canon_pme_split(w, "CANON_A")[2]
            for ps in b_by_fol.values()
            for p in ps
            for ln in p
            for w in ln
        )
        ranked_e = [e for e, _ in sorted(b_ec.items(), key=lambda kv: (-kv[1], kv[0])) if e in w9.CANON_ENDS_STR]
        for e in w9.CANON_ENDS_STR:
            if e not in ranked_e:
                ranked_e.append(e)
        self.ranked_ends = tuple(ranked_e)
        self.p22_by_c: dict[int, tuple[str, ...]] = {}
        for c in range(4):
            p4 = w19.PARADIGM_C4_PRIMARY[c]
            rest = [e for e in self.ranked_ends if e not in p4]
            self.p22_by_c[c] = tuple(list(p4) + rest)

        self._build_clean_w17_banks()
        self.default_m_cls = {
            "B": self.b_cores[0],
            "G": self.g_cores[0],
            "O": self.o_cores[0],
        }
        self._build_enc1_compact_bifolio_abbrev()
        self._build_enc2_compact_tail4_abbrev()
        self._build_enc3_compact_bifolio_lossless()

    def _build_clean_w17_banks(self) -> None:
        def safe_core(m: str) -> bool:
            if m in CLITIC_SET:
                return False
            for en in w9.CANON_ENDS_STR:
                w0 = m + en
                if w0 in CLITIC_SET:
                    return False
                if w9.canon_pme_split(w0, "CANON_A") != ("", m, en):
                    return False
                for pr in w9.P_POOL_A:
                    tok = pr + w0
                    if tok in CLITIC_SET or w9.canon_pme_split(tok, "CANON_A") != (pr, m, en):
                        return False
            return True

        self.b_cores = [m for m in self.base.bench_cores if safe_core(m)]
        self.g_cores = [m for m in self.base.gallows_cores if safe_core(m)]
        self.o_cores = [m for m in self.base.other_cores if safe_core(m)]
        assert len(self.b_cores) >= 85 and len(self.g_cores) >= 520 and len(self.o_cores) >= 240

    def _choose_clean_p_free(
        self,
        m: str,
        en: str,
        l1_prev: str,
        rng: random.Random,
        allow_qo: bool,
        bgo: str = "G",
    ) -> str:
        """100% FREE L1-seam P selection (ZERO load on P, exact W17 seam fidelity)."""
        m_ref = m if m in self.base.p_logp_by_m else self.default_m_cls[bgo]
        pr = self.base._choose_p_l1_seam(m_ref, en, l1_prev, rng, allow_qo=allow_qo)
        tok = pr + m + en
        if tok in CLITIC_SET or not is_canon_a_clean(tok):
            return ""
        if w9.canon_pme_split(tok, "CANON_A") != (pr, m, en):
            return ""
        return pr

    def _make_cbits(self, seed: int, n: int, p_one: float = 0.14) -> list[int]:
        rng = random.Random(seed)
        return [1 if rng.random() < p_one else 0 for _ in range(n)]

    def _shrink_para(self, para_lines: list[list[str]], keep_frac: float = 0.90) -> list[list[str]]:
        out: list[list[str]] = []
        for ln in para_lines:
            k = max(2, int(round(len(ln) * keep_frac))) if len(ln) >= 3 else len(ln)
            out.append(ln[:k])
        return out

    def _assign_c_for_bgo(self, bgo: str, idx: int) -> int:
        if bgo == "B":
            return 1
        if bgo == "O":
            return 2 if (idx % 3 != 0) else 3
        return 0 if (idx % 4 != 0) else 3

    # --- Enc1: COMPACT_BIFOLIO_SMOOTH_ALLO_ABBREV_RT (LOSSY_ABBREV_BOUND, W17 base) ---
    def _build_enc1_compact_bifolio_abbrev(self) -> None:
        """
        Clean W17 abbreviated-stem base (~1,750 stems packed into ~845 clean M cores,
        0 homophones for M, ZERO load on P):
          - Each stem carries a 1-bit authentic Latin inflection flag eb in {0, 1}:
              * eb == 1 (~40% of content tokens): 2- or 3-variant stateless f/p allograph
                driven by bifolio-locked + smooth AR(1) para weight w(bif, para).
                Every active stem shares the SAME global f-half vs p-half polarity
                (F_POOL vs P_POOL) so E|DIFF_M climbs smoothly across bifolia & paragraphs!
              * eb == 0 (~60% of content tokens): 1 static B-weighted ending.
          - All endings assigned to different (stem, eb) inside the same M are strictly
            disjoint, so read() recovers (stem, eb) 100% deterministically WITHOUT w!
        """
        f_pool = ("edy", "y", "ey", "eedy", "dy", "eey", "ody", "ol")
        p_pool = ("aiin", "ar", "ain", "al", "or", "am", "air", "in")
        mid_pool = ("ol", "in", "ody", "r", "l", "s", "iin", "om")
        stat_pool = self.ranked_ends
        assert set(f_pool) <= set(w9.CANON_ENDS_STR)
        assert set(p_pool) <= set(w9.CANON_ENDS_STR)
        assert set(mid_pool) <= set(w9.CANON_ENDS_STR)

        by_cls: dict[str, list[str]] = {"B": [], "G": [], "O": []}
        for st, _ in self.base.abbr_counts_105k.most_common():
            by_cls[self.base.abbr_stem_cls[st]].append(st)

        # Pack stems into W17 clean cores (2-5 stems/core; top stems get 3-variant drift, rest 2-variant)
        self.e1_s2spec: dict[str, tuple[str, str, tuple[str, ...]]] = {}
        self.e1_me2se: dict[tuple[str, str], tuple[str, int]] = {}
        self.e1_s2bgo: dict[str, str] = {}

        def pack_cls(stems: list[str], cores: list[str], head_n: int, head_slots: int, bgo: str) -> None:
            c_list: dict[str, list[str]] = {m: [] for m in cores}
            idx = 0
            for _ in range(head_slots):
                for ci in range(min(head_n, len(cores))):
                    if idx < len(stems):
                        c_list[cores[ci]].append(stems[idx])
                        idx += 1
            rem = cores[head_n:]
            ri = 0
            while idx < len(stems):
                m = rem[ri % len(rem)]
                c_list[m].append(stems[idx])
                idx += 1
                ri += 1

            for ci, m in enumerate(cores):
                slist = c_list[m]
                if not slist:
                    continue
                used: set[str] = set()
                # Pass 1: allocate aligned f/p drift tuples first (guaranteed non-empty pools!)
                drifts: list[tuple[str, ...]] = []
                for si, _ in enumerate(slist):
                    ef = next(
                        (f_pool[(si + (ci % 2) + k) % len(f_pool)] for k in range(len(f_pool))
                         if f_pool[(si + (ci % 2) + k) % len(f_pool)] not in used),
                        next(e for e in stat_pool if e not in used),
                    )
                    used.add(ef)
                    ep = next(
                        (p_pool[(si + (ci % 2) + k) % len(p_pool)] for k in range(len(p_pool))
                         if p_pool[(si + (ci % 2) + k) % len(p_pool)] not in used),
                        next(e for e in stat_pool if e not in used),
                    )
                    used.add(ep)
                    if si == 0 and len(slist) <= 5:
                        em = next(
                            (mid_pool[(ci + k) % len(mid_pool)] for k in range(len(mid_pool))
                             if mid_pool[(ci + k) % len(mid_pool)] not in used),
                            next(e for e in stat_pool if e not in used),
                        )
                        used.add(em)
                        drifts.append((ef, em, ep))
                    else:
                        drifts.append((ef, ep))
                # Pass 2: allocate static endings from remaining unused endings
                for si, (st, drift_t) in enumerate(zip(slist, drifts)):
                    est = next(e for k in range(len(stat_pool)) if (e := stat_pool[(ci + 3 * si + k) % len(stat_pool)]) not in used)
                    used.add(est)
                    self.e1_s2spec[st] = (m, est, drift_t)
                    self.e1_s2bgo[st] = bgo
                    self.e1_me2se[(m, est)] = (st, 0)
                    for de in drift_t:
                        self.e1_me2se[(m, de)] = (st, 1)

        pack_cls(by_cls["B"], self.b_cores, 2, 4, "B")
        pack_cls(by_cls["G"], self.g_cores, 2, 4, "G")
        pack_cls(by_cls["O"], self.o_cores, 0, 0, "O")
        assert len(self.e1_s2spec) == len(self.base.abbr_counts_105k)

    def _lat_ebit_enc1(self, raw_w: str) -> int:
        """Deterministic ~40%-ones Latin inflection bit (nom/acc bare/a/am/us -> 1 [drift], else 0)."""
        return 1 if lat_flex_cls3(raw_w) == 0 else 0

    def enc1_para(
        self,
        pair_lines: list[list[tuple[str, int]]],
        c_bits: list[int],
        w_para: float,
        seed: int,
    ) -> tuple[list[list[str]], int, int, int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        nd = ntot = 0
        for ln in pair_lines:
            row: list[str] = []
            l1_prev = "START"
            for st, eb in ln:
                m, est, drift_t = self.e1_s2spec[st]
                ntot += 1
                if eb == 1:
                    nd += 1
                    if len(drift_t) == 3:
                        en = pick_3var_allograph(drift_t[0], drift_t[1], drift_t[2], w_para, rng)
                    else:
                        en = drift_t[0] if rng.random() < w_para else drift_t[1]
                else:
                    en = est
                pr = self._choose_clean_p_free(m, en, l1_prev, rng, allow_qo=(self.e1_s2bgo[st] == "G"))
                tok = pr + m + en
                assert tok not in CLITIC_SET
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
        return out, ci, nd, ntot

    def dec1_para(self, para_lines: list[list[str]]) -> tuple[list[list[tuple[str, int]]], list[int]]:
        out: list[list[tuple[str, int]]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[tuple[str, int]] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                row.append(self.e1_me2se[(m, en)])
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

    # --- Enc2: COMPACT_TAIL4_ALLO_ABBREV_RT (LOSSY_ABBREV_BOUND, 4 tail-shared 5-end pools) ---
    def _build_enc2_compact_tail4_abbrev(self) -> None:
        """
        ZERO load on P, ZERO 1:1 stem->unique-ending lock!
        Every abbreviated Latin stem maps 1:1 to a unique tail-governed M core (C0..C3).
        All stems in paradigm c = TAIL_TO_C_BANK[tail(M)] share the EXACT SAME 5-ending pool:
          - flex_cls == 0 (~39% of content tokens): 3-variant stateless f/p allograph (ef, em, ep)
            driven by w(bif, para).
          - flex_cls == 1 (~29%): static ending e1[c]
          - flex_cls == 2 (~32%): static ending e2[c]
        read() infers c purely from tail(M) and decodes flex_cls3 WITHOUT w!
        """
        self.e2_pools: dict[int, tuple[tuple[str, str, str], str, str]] = {
            0: (("edy", "al", "aiin"), "ar", "ain"),
            1: (("edy", "ey", "aiin"), "dy", "eey"),
            2: (("y", "eedy", "or"), "in", "r"),
            3: (("y", "ol", "ar"), "ody", "s"),
        }
        self.e2_ce2flex: dict[tuple[int, str], int] = {}
        for c, ((ef, em, ep), e1, e2) in self.e2_pools.items():
            assert len({ef, em, ep, e1, e2}) == 5
            for de in (ef, em, ep):
                self.e2_ce2flex[(c, de)] = 0
            self.e2_ce2flex[(c, e1)] = 1
            self.e2_ce2flex[(c, e2)] = 2

        by_c: dict[int, list[str]] = {0: [], 1: [], 2: [], 3: []}
        for idx, (st, _) in enumerate(self.base.abbr_counts_105k.most_common()):
            bgo = self.base.abbr_stem_cls[st]
            by_c[self._assign_c_for_bgo(bgo, idx)].append(st)

        banks = w20.build_tail_governed_core_banks_v2(self.b_by_fol, {c: len(by_c[c]) for c in range(4)})
        self.e2_s2m: dict[str, str] = {}
        self.e2_m2s: dict[str, str] = {}
        self.e2_m2bgo: dict[str, str] = {}
        for c in range(4):
            for st, m in zip(by_c[c], banks[c]):
                assert w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)] == c
                self.e2_s2m[st] = m
                self.e2_m2s[m] = st
                self.e2_m2bgo[m] = w18.m_bgo_class(m)

    def enc2_para(
        self,
        pair_lines: list[list[tuple[str, int]]],
        c_bits: list[int],
        w_para: float,
        seed: int,
    ) -> tuple[list[list[str]], int, int, int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        nd = ntot = 0
        for ln in pair_lines:
            row: list[str] = []
            l1_prev = "START"
            for st, fcls in ln:
                m = self.e2_s2m[st]
                c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
                (ef, em, ep), e1, e2 = self.e2_pools[c]
                ntot += 1
                if fcls == 0:
                    nd += 1
                    en = pick_3var_allograph(ef, em, ep, w_para, rng)
                elif fcls == 1:
                    en = e1
                else:
                    en = e2
                pr = self._choose_clean_p_free(m, en, l1_prev, rng, allow_qo=(self.e2_m2bgo[m] == "G"), bgo=self.e2_m2bgo[m])
                tok = pr + m + en
                assert tok not in CLITIC_SET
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
        return out, ci, nd, ntot

    def dec2_para(self, para_lines: list[list[str]]) -> tuple[list[list[tuple[str, int]]], list[int]]:
        out: list[list[tuple[str, int]]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[tuple[str, int]] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
                row.append((self.e2_m2s[m], self.e2_ce2flex[(c, en)]))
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

    # --- Enc3: COMPACT_BIFOLIO_SMOOTH_ALLO_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin!) ---
    def _build_enc3_compact_bifolio_lossless(self) -> None:
        """
        100% LOSSLESS raw 15th-c Latin (ZERO LOSSY_ABBREV_BOUND, ZERO FUNC_31, ZERO P-load):
          - Deterministic lossless morph split: w -> (stem, suf), stem + suf == w.
          - Top-3 Latin suffixes ('', 'a', 'e' = ~40.9% of all Latin tokens!) each get a
            stateless 2-variant f/p allograph pair (ef, ep) inside paradigm C0..C3 (6 ends);
          - Remaining 16 endings in C0..C3 encode every other exact Latin suffix of that
            stem losslessly (stems with >16 other suffixes split cleanly into sub-stems).
          - read() recovers exact raw Latin word w deterministically WITHOUT w_para!
        """
        self.e3_drift_sufs: tuple[str, str, str] = ("", "a", "e")
        self.e3_drift_pairs: dict[int, dict[str, tuple[str, str]]] = {
            0: {"": ("edy", "aiin"), "a": ("ey", "ar"), "e": ("dy", "ain")},
            1: {"": ("edy", "aiin"), "a": ("ey", "ar"), "e": ("dy", "ain")},
            2: {"": ("y", "or"), "a": ("eedy", "al"), "e": ("ol", "am")},
            3: {"": ("y", "or"), "a": ("eedy", "al"), "e": ("ol", "am")},
        }
        self.e3_drift_e2suf: dict[int, dict[str, str]] = {}
        self.e3_stat16_by_c: dict[int, tuple[str, ...]] = {}
        for c in range(4):
            res_e: set[str] = set()
            d_inv: dict[str, str] = {}
            for s, (ef, ep) in self.e3_drift_pairs[c].items():
                res_e.add(ef)
                res_e.add(ep)
                d_inv[ef] = s
                d_inv[ep] = s
            assert len(res_e) == 6
            self.e3_drift_e2suf[c] = d_inv
            st16 = tuple(e for e in self.p22_by_c[c] if e not in res_e)
            assert len(st16) == 16
            self.e3_stat16_by_c[c] = st16

        # Build lossless vocabulary over ALL words in lat_counts_105k
        by_st_other: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        st_tok: collections.Counter[str] = collections.Counter()
        suf_tok: collections.Counter[str] = collections.Counter()
        all_stems: set[str] = set()
        for w, cnt in self.base.lat_counts_105k.items():
            st, suf = w20.split_latin_morph_lossless(w)
            all_stems.add(st)
            st_tok[st] += cnt
            suf_tok[suf] += cnt
            if suf not in self.e3_drift_sufs:
                by_st_other[st][suf] += cnt

        suf_rank = {s: i for i, (s, _) in enumerate(suf_tok.most_common())}
        self.e3_w2sk: dict[str, tuple[str, str]] = {}
        sk_other_sufs: dict[str, list[str]] = {}
        sk_tok: dict[str, int] = {}

        for st in sorted(all_stems):
            others = [s for s, _ in sorted(by_st_other[st].items(), key=lambda kv: (-kv[1], kv[0]))]
            if not others:
                sk_other_sufs[st] = []
                sk_tok[st] = st_tok[st]
                for ds in self.e3_drift_sufs:
                    if (st + ds) in self.base.lat_counts_105k:
                        self.e3_w2sk[st + ds] = (st, ds)
            else:
                for bi in range(0, len(others), 16):
                    grp = others[bi : bi + 16]
                    sk = st if bi == 0 else f"{st}#{bi // 16}"
                    sk_other_sufs[sk] = grp
                    sk_tok[sk] = sum(by_st_other[st][s] for s in grp) + (st_tok[st] if bi == 0 else 0)
                    for s in grp:
                        self.e3_w2sk[st + s] = (sk, s)
                    if bi == 0:
                        for ds in self.e3_drift_sufs:
                            if (st + ds) in self.base.lat_counts_105k:
                                self.e3_w2sk[st + ds] = (sk, ds)

        assert len(self.e3_w2sk) == len(self.base.lat_counts_105k)
        sk_sorted = sorted(sk_other_sufs.keys(), key=lambda k: (-sk_tok[k], k))
        by_c: dict[int, list[str]] = {0: [], 1: [], 2: [], 3: []}
        for idx, sk in enumerate(sk_sorted):
            raw_st = sk.split("#", 1)[0]
            bgo = w15.lat_class_matched(raw_st)
            by_c[self._assign_c_for_bgo(bgo, idx)].append(sk)

        banks = w20.build_tail_governed_core_banks_v2(self.b_by_fol, {c: len(by_c[c]) for c in range(4)})
        self.e3_sk2m: dict[str, str] = {}
        self.e3_m2sk: dict[str, str] = {}
        self.e3_m2bgo: dict[str, str] = {}
        self.e3_sk_suf2e: dict[tuple[str, str], str] = {}
        self.e3_m_e2suf: dict[tuple[str, str], str] = {}
        for c in range(4):
            st16 = self.e3_stat16_by_c[c]
            for sk, m in zip(by_c[c], banks[c]):
                assert w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)] == c
                self.e3_sk2m[sk] = m
                self.e3_m2sk[m] = sk
                self.e3_m2bgo[m] = w18.m_bgo_class(m)
                used: set[int] = set()
                for suf in sk_other_sufs[sk]:
                    pref = suf_rank[suf] % 16
                    slot = pref if pref not in used else next(k for k in range(16) if k not in used)
                    used.add(slot)
                    en = st16[slot]
                    self.e3_sk_suf2e[(sk, suf)] = en
                    self.e3_m_e2suf[(m, en)] = suf

    def enc3_para(
        self,
        raw_lines: list[list[str]],
        c_bits: list[int],
        w_para: float,
        seed: int,
    ) -> tuple[list[list[str]], int, int, int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        nd = ntot = 0
        for ln in raw_lines:
            row: list[str] = []
            l1_prev = "START"
            for w in ln:
                sk, suf = self.e3_w2sk[w]
                m = self.e3_sk2m[sk]
                c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
                ntot += 1
                if suf in self.e3_drift_pairs[c]:
                    nd += 1
                    ef, ep = self.e3_drift_pairs[c][suf]
                    en = ef if rng.random() < w_para else ep
                else:
                    en = self.e3_sk_suf2e[(sk, suf)]
                pr = self._choose_clean_p_free(m, en, l1_prev, rng, allow_qo=(self.e3_m2bgo[m] == "G"), bgo=self.e3_m2bgo[m])
                tok = pr + m + en
                assert tok not in CLITIC_SET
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
        return out, ci, nd, ntot

    def dec3_para(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[int]]:
        """100% lossless raw Latin decoder — ZERO knowledge of w_para!"""
        out: list[list[str]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
                sk = self.e3_m2sk[m]
                raw_st = sk.split("#", 1)[0]
                if en in self.e3_drift_e2suf[c]:
                    suf = self.e3_drift_e2suf[c][en]
                else:
                    suf = self.e3_m_e2suf[(m, en)]
                row.append(raw_st + suf)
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

    def _reorder_pairs_para(
        self,
        lines: list[list[object]],
        cls_fn,
        seed: int,
    ) -> list[list[object]]:
        cls_map = {item: cls_fn(item) for ln in lines for item in ln}
        out, _ = w18.W18StatefulSuffixLab.reorder_para_calibrated_bg(
            self, lines, cls_map, seed, 0.36, 0.45, None
        )
        return out

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2 ROUND-TRIP VERIFICATION (200/200 SAMPLES EACH, ZERO HOMOPHONES, ZERO P-LOAD, 0% CANON_A LEAK) ===")
        line_shape = [8, 9, 7, 8, 6]
        n_tok = sum(line_shape)

        def make_para(stream: list[str], w0: int) -> list[list[str]]:
            chunk = stream[w0 : w0 + n_tok]
            para, pos = [], 0
            for L in line_shape:
                para.append(chunk[pos : pos + L])
                pos += L
            return para

        # Enc1
        ok1, s1, nd1, nt1 = 0, [], 0, 0
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            in_p = [[(self.base.abbr_tok(w), self._lat_ebit_enc1(w)) for w in ln] for ln in rp]
            bg_p = self._reorder_pairs_para(in_p, lambda it: self.e1_s2bgo[it[0]], SEED + 100 + i)
            cbs = self._make_cbits(SEED + 200 + i, n_tok + 10, p_one=0.14)
            wp = 0.05 + 0.90 * ((i % 20) / 19.0)
            ct, used_c, nd, nt = self.enc1_para(bg_p, cbs, wp, SEED + 300 + i)
            nd1 += nd
            nt1 += nt
            if i == 0:
                s1 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E1: {tok}"
            dp, dcb = self.dec1_para(ct)
            if dp == bg_p and dcb == cbs[:used_c]:
                ok1 += 1
        assert ok1 == n_msg
        print(
            f"  {'COMPACT_BIFOLIO_SMOOTH_ALLO_ABBREV_RT':<40}: {ok1}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND; drift={100*nd1/nt1:.1f}% content, read() w-free] | sample={s1[:6]}"
        )

        # Enc2
        ok2, s2, nd2, nt2 = 0, [], 0, 0
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            in_p = [[(self.base.abbr_tok(w), lat_flex_cls3(w)) for w in ln] for ln in rp]
            bg_p = self._reorder_pairs_para(in_p, lambda it: self.e2_m2bgo[self.e2_s2m[it[0]]], SEED + 400 + i)
            cbs = self._make_cbits(SEED + 500 + i, n_tok + 10, p_one=0.14)
            wp = 0.05 + 0.90 * ((i % 20) / 19.0)
            ct, used_c, nd, nt = self.enc2_para(bg_p, cbs, wp, SEED + 600 + i)
            nd2 += nd
            nt2 += nt
            if i == 0:
                s2 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E2: {tok}"
            dp, dcb = self.dec2_para(ct)
            if dp == bg_p and dcb == cbs[:used_c]:
                ok2 += 1
        assert ok2 == n_msg
        print(
            f"  {'COMPACT_TAIL4_ALLO_ABBREV_RT':<40}: {ok2}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND; 4 tail pools, drift={100*nd2/nt2:.1f}% content, read() w-free] | sample={s2[:6]}"
        )

        # Enc3 (100% LOSSLESS raw 15th-c Latin!)
        ok3, s3, nd3, nt3 = 0, [], 0, 0
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            bg_p = self._reorder_pairs_para(rp, lambda w: self.e3_m2bgo[self.e3_sk2m[self.e3_w2sk[w][0]]], SEED + 700 + i)
            cbs = self._make_cbits(SEED + 800 + i, n_tok + 10, p_one=0.14)
            wp = 0.05 + 0.90 * ((i % 20) / 19.0)
            ct, used_c, nd, nt = self.enc3_para(bg_p, cbs, wp, SEED + 900 + i)
            nd3 += nd
            nt3 += nt
            if i == 0:
                s3 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E3: {tok}"
            dp, dcb = self.dec3_para(ct)
            if dp == bg_p and dcb == cbs[:used_c]:
                ok3 += 1
        assert ok3 == n_msg
        print(
            f"  {'COMPACT_BIFOLIO_SMOOTH_ALLO_LOSSLESS_RT':<40}: {ok3}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[100% LOSSLESS raw Latin; drift={100*nd3/nt3:.1f}% content, read() w-free] | sample={s3[:6]}"
        )

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, object]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "COMPACT_BIFOLIO_SMOOTH_ALLO_ABBREV_RT": {},
            "COMPACT_TAIL4_ALLO_ABBREV_RT": {},
            "COMPACT_BIFOLIO_SMOOTH_ALLO_LOSSLESS_RT": {},
        }
        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        d_acc = {k: [0, 0] for k in corps}
        for fol in sorted(self.b_by_fol.keys(), key=w21.fol_codic_key):
            f1, f2, f3 = [], [], []
            for pi in range(len(self.b_by_fol[fol])):
                rp = self._shrink_para(self.lat_prose_corp[fol][pi], keep_frac=0.90)
                wp = self.w_para_map[(fol, pi)]

                # Enc1
                in1 = [[(self.base.abbr_tok(w), self._lat_ebit_enc1(w)) for w in ln] for ln in rp]
                bg1 = self._reorder_pairs_para(in1, lambda it: self.e1_s2bgo[it[0]], sc1 + 50000)
                cb1 = self._make_cbits(sc1 + 70000, sum(len(ln) for ln in bg1) + 10, p_one=0.14)
                c1, _, nd, nt = self.enc1_para(bg1, cb1, wp, sc1)
                d_acc["COMPACT_BIFOLIO_SMOOTH_ALLO_ABBREV_RT"][0] += nd
                d_acc["COMPACT_BIFOLIO_SMOOTH_ALLO_ABBREV_RT"][1] += nt
                f1.append(c1)

                # Enc2
                in2 = [[(self.base.abbr_tok(w), lat_flex_cls3(w)) for w in ln] for ln in rp]
                bg2 = self._reorder_pairs_para(in2, lambda it: self.e2_m2bgo[self.e2_s2m[it[0]]], sc2 + 50000)
                cb2 = self._make_cbits(sc2 + 70000, sum(len(ln) for ln in bg2) + 10, p_one=0.14)
                c2, _, nd, nt = self.enc2_para(bg2, cb2, wp, sc2)
                d_acc["COMPACT_TAIL4_ALLO_ABBREV_RT"][0] += nd
                d_acc["COMPACT_TAIL4_ALLO_ABBREV_RT"][1] += nt
                f2.append(c2)

                # Enc3 (100% LOSSLESS raw Latin)
                bg3 = self._reorder_pairs_para(rp, lambda w: self.e3_m2bgo[self.e3_sk2m[self.e3_w2sk[w][0]]], sc3 + 50000)
                cb3 = self._make_cbits(sc3 + 70000, sum(len(ln) for ln in bg3) + 10, p_one=0.14)
                c3, _, nd, nt = self.enc3_para(bg3, cb3, wp, sc3)
                d_acc["COMPACT_BIFOLIO_SMOOTH_ALLO_LOSSLESS_RT"][0] += nd
                d_acc["COMPACT_BIFOLIO_SMOOTH_ALLO_LOSSLESS_RT"][1] += nt
                f3.append(c3)

                sc1 += 1
                sc2 += 1
                sc3 += 1

            corps["COMPACT_BIFOLIO_SMOOTH_ALLO_ABBREV_RT"][fol] = f1
            corps["COMPACT_TAIL4_ALLO_ABBREV_RT"][fol] = f2
            corps["COMPACT_BIFOLIO_SMOOTH_ALLO_LOSSLESS_RT"][fol] = f3

        stats: dict[str, dict[str, object]] = {}
        for nm, corp in corps.items():
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {w9.core_canon(w) for w in all_ws}
            clit_pct = 100.0 * sum(1 for w in all_ws if w in CLITIC_SET) / max(1, len(all_ws))
            bare_pct = 100.0 * sum(1 for w in all_ws if w9.canon_pme_split(w, "CANON_A")[0] == "") / max(1, len(all_ws))
            aa_p, aba_p = w12.aa_aba_rates(corp)
            w2bg = w14.build_bg_map(corp, "broad")
            cnt_b = collections.Counter(w2bg[w] for w in all_ws)
            tot = max(1, len(all_ws))
            nd, nt = d_acc[nm]
            stats[nm] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_cores": len(all_ms),
                "bare_P_pct": round(bare_pct, 1),
                "clitic_pct": round(clit_pct, 1),
                "B/G/O": f"{100.0*cnt_b['B']/tot:.1f}/{100.0*cnt_b['G']/tot:.1f}/{100.0*cnt_b['O']/tot:.1f}",
                "AA_pct": round(aa_p, 2),
                "ABA_pct": round(aba_p, 2),
                "drift_pct_all": round(100.0 * nd / max(1, len(all_ws)), 1),
                "drift_pct_content": round(100.0 * nd / max(1, nt), 1),
            }
        return corps, stats


def quick_bifolio_s4_vs_adj_check(
    corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
) -> str:
    """Quick SAME_BIF_NONADJ vs ADJ_DIFF_BIF check on E|DIFF_M inside BALNEO + STARS."""
    out_parts = []
    for sec in ("BALNEO", "STARS"):
        fols = [f for f in sorted(corp.keys(), key=w21.fol_codic_key) if meta[f]["section"] == sec]
        m2i: dict[str, int] = {}
        recs = []
        for f in fols:
            rlist = []
            for p in corp[f]:
                for ln in (p[1:] if len(p) > 1 else p):
                    for w in ln:
                        _, m, e = w9.canon_pme_split(w, "CANON_A")
                        rlist.append((m2i.setdefault(m, len(m2i)), E23_IDX.get(e, 0)))
            recs.append(rlist)
        num, den = w21.pairwise_diff_m_prob_matrix(recs, len(ENDS_23))
        bifs = [meta[f]["bifolio"] for f in fols]
        leaves = [meta[f]["leaf"] for f in fols]
        s4_n = s4_d = adj_n = adj_d = 0.0
        for i in range(len(fols)):
            for j in range(i + 1, len(fols)):
                if leaves[i] == leaves[j]:
                    continue
                if bifs[i] == bifs[j] and (j - i) > 1:
                    s4_n += float(num[i, j])
                    s4_d += float(den[i, j])
                elif bifs[i] != bifs[j] and (j - i) == 1:
                    adj_n += float(num[i, j])
                    adj_d += float(den[i, j])
        p_s4 = 100.0 * s4_n / max(1.0, s4_d)
        p_adj = 100.0 * adj_n / max(1.0, adj_d)
        out_parts.append(f"{sec[:3]}:S4_na={p_s4:.2f}% vs ADJ={p_adj:.2f}%(d={p_s4-p_adj:+.2f}pp)")
    return " | ".join(out_parts)


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W22: M vs E|DIFF_M ORTHOGONALITY, [I681] QUIRE-DEPTH GUARD, INVERSE ALLOGRAPH & 3 COMPACT NON-FUNC WHEELS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    reglue_zl, _ = w16.apply_reglue_counterfactual(b_zl, "REGLUE_LRS")
    reglue_it, _ = w16.apply_reglue_counterfactual(b_it, "REGLUE_LRS")

    # ==================================================================================
    # PART 1: MANTEL ORTHOGONALITY, [I681] QUIRE-DEPTH GUARD, INVERSE ALLOGRAPH COLLAPSE
    # ==================================================================================
    run_part1(b_zl, meta_zl, b_it, meta_it, reglue_zl, reglue_it, lat_prose)
    print(f"  [Part 1 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 COMPACT NON-FUNC BIFOLIO-SMOOTH ALLOGRAPHIC WHEELS (200/200 RT, 0 P-LOAD)
    # ==================================================================================
    lab = W22CompactBifolioSmoothAlloLab(b_zl, meta_zl, lat_by_tr, lat_prose)
    print(
        f"\nPart 2 Compact Non-FUNC Banks (0 homophones M, 0 P-load, 0 CLITIC overlap):\n"
        f"  Enc1 W17-abbr={len(lab.e1_s2spec)} stems ({len(lab.b_cores)+len(lab.g_cores)+len(lab.o_cores)} M) | "
        f"Enc2 tail4-abbr={len(lab.e2_s2m)} M (4 shared 5-end pools) | "
        f"Enc3 lossless raw Latin={len(lab.e3_sk2m)} M ({len(lab.e3_w2sk)} raw words)",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in (
        "COMPACT_BIFOLIO_SMOOTH_ALLO_ABBREV_RT",
        "COMPACT_TAIL4_ALLO_ABBREV_RT",
        "COMPACT_BIFOLIO_SMOOTH_ALLO_LOSSLESS_RT",
    ):
        print(f"  Generated {nm:<40}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("COMPACT_BIFOLIO_SMOOTH_ALLO_ABBREV_RT", syn_models["COMPACT_BIFOLIO_SMOOTH_ALLO_ABBREV_RT"], meta_zl),
        ("COMPACT_TAIL4_ALLO_ABBREV_RT", syn_models["COMPACT_TAIL4_ALLO_ABBREV_RT"], meta_zl),
        ("COMPACT_BIFOLIO_SMOOTH_ALLO_LOSSLESS_RT", syn_models["COMPACT_BIFOLIO_SMOOTH_ALLO_LOSSLESS_RT"], meta_zl),
    )

    def canon_b_split(w: str) -> tuple[str, str]:
        _, m, e = w9.canon_pme_split(w, "CANON_A")
        return m, e

    pmaps_zl = w19.build_paradigm_maps(b_zl, min_freq=20)
    pmaps_it = w19.build_paradigm_maps(b_it, min_freq=20)

    print("\n=== SCORECARD 0: I(M;E), I(tail;E), N_eff(E|M), S1..S6 E|SAME_M & E|DIFF_M (+ S4_NONADJ vs ADJ_DIFF_BIF) ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        w18.analyze_em_decomposition(corp, cname)
        w18.analyze_per_stem_distribution(w18.extract_stem_end_pairs_voynich(corp, False), cname)
        pm_c = pmaps_zl if cname == "REAL_CURRIER_B_ZL" else (pmaps_it if cname == "REAL_CURRIER_B_IT" else w19.build_paradigm_maps(corp, min_freq=20))
        elad = w20.compute_generic_e_ladder(
            corp, meta, canon_b_split, pm_c["stem_to_c"][4], pm_c["end_to_c"][4],
            body_only=True, n_null=25, seed=SEED + 2000 + ci * 13,
        )
        obs = elad["obs"]
        sm_s = "->".join(f"{obs['SAME_M'][i]:4.1f}" for i in range(6))
        dm_s = "->".join(f"{obs['DIFF_M_ANY'][i]:4.1f}" for i in range(6))
        dc_s = "->".join(f"{obs['DIFF_M_SAME_C'][i]:4.1f}" for i in range(6))
        bif_s = quick_bifolio_s4_vs_adj_check(corp, meta)
        print(
            f"    -> {cname:<40} E|SAME_M={sm_s}% | E|DIFF_M={dm_s}% (S1-S6={obs['DIFF_M_ANY'][0]-obs['DIFF_M_ANY'][5]:+.2f}pp) "
            f"| S1>WFOL={elad['g_s1_wfol_dm']:+.2f}pp(z={elad['z_wfol_s1_dm']:+.1f},p={elad['p_wfol_s1_dm']}/25) "
            f"| S1/S2/S4>WSEC z={elad['z_wsec_s1_dm']:+.1f}/{elad['z_wsec_s2_dm']:+.1f}/{elad['z_wsec_s4_dm']:+.1f}",
            flush=True,
        )
        print(f"       E|DIFF_M_SC={dc_s}% | {bif_s}", flush=True)
    print(f"  [Scorecard 0 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 1: 13 SCALAR WALLS, CRYPTANALYTIC & RAW/CENTERED BG_r(L1..L6) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=3)
        for mode in ("strict", "broad"):
            w2c = w14.build_bg_map(corp, mode)
            bg = w15.eval_lag16_with_shuffle_null(corp, w2c, body_only=True, compressed_bg=False, n_rep=15, seed=SEED + 800)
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
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, cname, n_perm=20)

    print("\n=== SCORECARD 5: PART 1B P(E_a==E_b) vs DIFF_PARA_SAME_FOL (CROSS-PARA NULL) ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        w12.dissect_v4_keep_lag3_active_avoidance(corp, meta, cname, n_perm=60, seed=SEED + 900 + ci)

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
