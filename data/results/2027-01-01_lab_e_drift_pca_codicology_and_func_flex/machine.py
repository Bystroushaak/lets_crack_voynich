#!/usr/bin/env python3
"""
W21:
  - Part 1: Dimensionality (PCA/SVD), f57v f/p-axis bridge, and codicological
    folio & paragraph autocorrelation of the global E|DIFF_M drift in Currier B
    (BOTH ZL & IT, plus REGLUE_LRS and clean anchors f66r, f85r1):
      1.1 PCA / SVD of folio ending matrices p_fol(E) and paragraph matrices p_para(E)
          across ALL_B, pure BALNEO (H2), pure STARS (H3 / all STARS), and REGLUE_LRS
          against 100x MULTINOMIAL and 100x WITHIN_SEC_E|M permutation nulls;
          top +5 / -5 endings and C0..C3 paradigm loadings on PC1 & PC2.
      1.2 Direct bridge test to drawn f57v: cosine similarity & Spearman rho between
          PC1/PC2 (ALL_B, BALNEO, STARS) and f57v's R2-aligned f-half (Q0+Q3) vs
          p-half (Q1+Q2) contrast (both empirical R1+R3 contrast & binary f/p mask)
          against 200x random ending permutations.
      1.3 Codicological folio autocorrelation inside pure BALNEO (H2, quire M) and
          pure STARS (quire T / H3) in exact binding order:
            - lags 1, 2, 3, 4, 6, 10 folios: raw cos, centered cos, P(E1=E2|DIFF_M)
              vs 100x FOLIO_ORDER_SHUF null.
            - Disjoint structural contrast: SAME_LEAF (r vs v), SAME_BIF_DIFF_LEAF (S4,
              plus non-adjacent S4), ADJ_DIFF_BIF (|fol_idx|=1 & bif1!=bif2; plus
              ADJ_LEAF_DIFF_BIF), and DIST_GE4_DIFF_BIF (|fol_idx|>=4 & bif1!=bif2).
      1.4 Within-folio paragraph autocorrelation (STARS, BALNEO, ALL_B folios with >=4
          paragraphs): para_lag = 0 (S1), 1, 2, 3, 4+ for P(E1=E2|DIFF_M) and cosine
          vs 100x WITHIN_FOL_PARA_SHUF null.
      1.5 Clean anchor projections (f66r & f85r1, whole-page + per-paragraph breakdown)
          onto ALL_B / BALNEO / STARS PC1 & PC2 coordinates.

  - Part 2: 3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO core homophones,
    0% CANON_A leak) non-NONE encoders over authentic 15th-c Latin (Egerton 747 /
    Trotula / De Balneis) evaluated on the full 19-metric scorecard + I(M;E),
    I(tail;E), N_eff(E|M), S1..S6 (E|SAME_M & E|DIFF_M with S1>WFOL & S1..S4>WSEC):
      1. FUNC_PLUS_FLEX_ABBREV_RT   (LOSSY_ABBREV_BOUND, ~1,761 abbreviated stems):
         enclitic FUNC_31 absorption into shared tail(M)->C0..C3 E when followed by
         FUNC_31; otherwise authentic 10-class Latin grammatical suffix in the same
         E space (ZERO dominant NONE slot) + E-clitic + calibrated B<->G.
      2. FUNC_PLUS_FLEX_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin, 0 LOSSY_ABBREV_BOUND):
         rule-based lossless morph stems + lossless inflectional suffix in E when
         unaccompanied + enclitic FUNC_31 absorption on stem default forms + E-clitic
         + calibrated B<->G.
      3. SMOOTH_FP_DRIFT_E_ABBREV_RT (LOSSY_ABBREV_BOUND over FUNC_PLUS_FLEX_ABBREV_RT):
         adds a smooth, continuous (non-step) codicological folio + paragraph AR(1)
         allographic drift w_para in (0, 1) applied strictly to ~25% of occurrences
         via 100% reversibly decodable 2-variant f-half vs p-half E-allographs
         (read() needs NO knowledge of w_para) — decisive calibration test of whether
         25% smooth f/p drift reproduces E|DIFF_M (+2.2pp, S1>WFOL, no bifolio wall)
         while staying invisible to BOTH/LEFT/RIGHT PPMI-SVD, or trips PPMI-SVD.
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
from scipy.stats import spearmanr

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

SEED = 20270101 + 2121
LAGS = (1, 2, 3, 4, 5, 6)
CLITIC_SET = w17.CLITIC_SET
CLITIC_BY_FE = w17.CLITIC_BY_FE

# 23 canonical ending labels: "" (bare ending) + 22 non-empty CANON_ENDS_STR
ENDS_23: tuple[str, ...] = ("",) + tuple(w9.CANON_ENDS_STR)
ENDS_22: tuple[str, ...] = tuple(w9.CANON_ENDS_STR)
E23_IDX: dict[str, int] = {e: i for i, e in enumerate(ENDS_23)}
E22_IDX: dict[str, int] = {e: i for i, e in enumerate(ENDS_22)}


def elbl(e: str) -> str:
    return "<bare>" if e == "" else f"-{e}"


def fol_codic_key(f: str) -> tuple[int, int, int, str]:
    """
    Exact codicological binding order for Voynich folios (f26r < f26v < ... < f75r < ... < f116r).
    """
    m = re.match(r"^f(\d+)([rv])(\d*)$", f)
    if not m:
        return (9999, 0, 0, f)
    return (int(m.group(1)), 0 if m.group(2) == "r" else 1, int(m.group(3) or 0), f)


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


def cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
    na = float(np.linalg.norm(a))
    nb = float(np.linalg.norm(b))
    if na < 1e-12 or nb < 1e-12:
        return 0.0
    return float(np.dot(a, b) / (na * nb))


# ======================================================================================
# PART 1: PCA/SVD DIMENSIONALITY, f57v f/p BRIDGE, CODICOLOGICAL FOLIO & PARA AUTOCORR
# ======================================================================================

def get_f57v_fp_vectors() -> dict[str, object]:
    """
    Extract exact f-half (Q0+Q3) vs p-half (Q1+Q2) ending distributions from drawn f57v
    (R1+R3, n=31) using fixed drawn R2_BEAKS_V boundaries (ZERO phase tuning).
    """
    rings, _ = w18.load_corrected_f57v_rings()
    r2_beaks = sorted(float(it["mid"]) for it in rings[2] if it["text"] == "v")
    assert len(r2_beaks) == 4
    f_cnt = collections.Counter()
    p_cnt = collections.Counter()
    for r in (1, 3):
        for it in rings[r]:
            txt = str(it["text"])
            if it.get("unwritten_in_b", False) or "@" in txt or "v" in txt or "x" in txt:
                continue
            _, _, en = w9.canon_pme_split(txt, "CANON_A")
            if not en or en not in E22_IDX:
                continue
            qi = int(w19.quadrant_ids_from_bounds(np.array([float(it["mid"])]), r2_beaks)[0])
            if qi in (0, 3):
                f_cnt[en] += 1
            else:
                p_cnt[en] += 1
    tot_f = max(1, sum(f_cnt.values()))
    tot_p = max(1, sum(p_cnt.values()))

    # Vector 1: Empirical f57v R1+R3 difference p(e|f-half) - p(e|p-half) on 22 endings
    v_emp22 = np.zeros(len(ENDS_22), dtype=np.float64)
    present_idx: list[int] = []
    for i, e in enumerate(ENDS_22):
        df = f_cnt[e] / tot_f - p_cnt[e] / tot_p
        v_emp22[i] = df
        if f_cnt[e] + p_cnt[e] > 0:
            present_idx.append(i)

    # Vector 2: Empirical binary sign (+1 f-half, -1 p-half) restricted to endings present on f57v
    v_sgn_pres = np.array([1.0 if v_emp22[i] > 0 else (-1.0 if v_emp22[i] < 0 else 0.0) for i in present_idx], dtype=np.float64)

    # Vector 3: Binary contrast over W20 f57v f-half vs p-half ending families on all 22 endings:
    # f-half (Q0+Q3: -y, -ey, -dy, -s + B family -edy, -eey, -eedy, -ol) vs
    # p-half (Q1+Q2: -al, -ar, -aiin + B family -ain, -or, -am, -in, -iin)
    f_core = {"y", "ey", "dy", "s", "ol"}
    p_core = {"al", "ar", "aiin", "or", "am", "ody", "eey"}
    f_fam = {"y", "ey", "dy", "edy", "eey", "eedy", "s", "ol", "ody"}
    p_fam = {"al", "ar", "aiin", "ain", "or", "am", "iin", "in", "air", "l", "r", "m", "om"}
    v_bin_core22 = np.array([1.0 if e in f_core else (-1.0 if e in p_core else 0.0) for e in ENDS_22], dtype=np.float64)
    v_bin_fam22 = np.array([1.0 if e in f_fam else (-1.0 if e in p_fam else 0.0) for e in ENDS_22], dtype=np.float64)
    # 23-dim padded versions (slot 0 = "" -> 0.0)
    v_emp23 = np.concatenate([[0.0], v_emp22])
    v_bin_fam23 = np.concatenate([[0.0], v_bin_fam22])
    return {
        "f_cnt": f_cnt,
        "p_cnt": p_cnt,
        "present_idx22": present_idx,
        "present_idx23": [i + 1 for i in present_idx],
        "v_emp22": v_emp22,
        "v_emp23": v_emp23,
        "v_sgn_pres": v_sgn_pres,
        "v_bin_core22": v_bin_core22,
        "v_bin_fam22": v_bin_fam22,
        "v_bin_fam23": v_bin_fam23,
    }


def extract_unit_tokens(
    b_corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    subset: str,
    unit: str,
    min_tokens: int,
    body_only: bool = False,
) -> tuple[list[dict[str, object]], list[tuple[int, str, str, int]]]:
    """
    Build ordered list of folio or paragraph units and flat token records (unit_idx, M, sec, e23_idx).
    subset in {'ALL_B', 'BALNEO', 'STARS', 'STARS_H3'}.
    unit in {'folio', 'para'}.
    """
    fols = sorted(b_corp.keys(), key=fol_codic_key)
    sel_fols = []
    for f in fols:
        fm = meta[f]
        if subset == "ALL_B":
            sel_fols.append(f)
        elif subset == "BALNEO" and fm["section"] == "BALNEO":
            sel_fols.append(f)
        elif subset == "STARS" and fm["section"] == "STARS":
            sel_fols.append(f)
        elif subset == "STARS_H3" and fm["section"] == "STARS" and fm["hand"] == "H3":
            sel_fols.append(f)

    units: list[dict[str, object]] = []
    recs: list[tuple[int, str, str, int]] = []
    for f in sel_fols:
        fm = meta[f]
        ps = b_corp[f]
        if unit == "folio":
            ws = [
                w for p in ps
                for ln in (p[1:] if body_only and len(p) > 1 else p)
                for w in ln
            ]
            if len(ws) < min_tokens:
                continue
            uid = len(units)
            units.append({"id": f, "folio": f, "section": fm["section"], "hand": fm["hand"], "n": len(ws)})
            for w in ws:
                _, m, e = w9.canon_pme_split(w, "CANON_A")
                ei = E23_IDX.get(e, 0)
                recs.append((uid, m, fm["section"], ei))
        else:
            for pi, p in enumerate(ps):
                lns = p[1:] if body_only and len(p) > 1 else p
                ws = [w for ln in lns for w in ln]
                if len(ws) < min_tokens:
                    continue
                uid = len(units)
                units.append({"id": f"{f}#p{pi}", "folio": f, "section": fm["section"], "hand": fm["hand"], "n": len(ws)})
                for w in ws:
                    _, m, e = w9.canon_pme_split(w, "CANON_A")
                    ei = E23_IDX.get(e, 0)
                    recs.append((uid, m, fm["section"], ei))
    return units, recs


def pca_matrix_from_e_arr(
    u_arr: np.ndarray,
    e_arr: np.ndarray,
    n_u: int,
    n_e: int,
    drop_bare: bool = False,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Build row-normalized probability matrix P (n_u x d), center columns, compute SVD:
    returns (P, mean_p, var_exp_pct, Vt, scores).
    """
    idx = u_arr * n_e + e_arr
    C = np.bincount(idx, minlength=n_u * n_e).reshape(n_u, n_e).astype(np.float64)
    if drop_bare:
        C = C[:, 1:]
    row_s = np.maximum(C.sum(axis=1, keepdims=True), 1.0)
    P = C / row_s
    mu = P.mean(axis=0)
    X = P - mu
    U, s, Vt = np.linalg.svd(X, full_matrices=False)
    sv2 = s ** 2
    tot = max(1e-12, float(sv2.sum()))
    var_pct = 100.0 * sv2 / tot
    scores = U * s
    return P, mu, var_pct, Vt, scores


def run_pca_block(
    label: str,
    b_corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    end_to_c4: dict[str, int],
    fp_info: dict[str, object],
    subset: str,
    unit: str,
    min_tokens: int,
    n_null: int = 100,
    seed: int = SEED,
    return_model: bool = False,
) -> dict[str, object]:
    units, recs = extract_unit_tokens(b_corp, meta, subset, unit, min_tokens=min_tokens, body_only=False)
    n_u = len(units)
    n_e = len(ENDS_23)
    u_arr = np.array([r[0] for r in recs], dtype=np.int64)
    e_arr = np.array([r[3] for r in recs], dtype=np.int64)
    u_lens = np.bincount(u_arr, minlength=n_u)

    P, mu, var_pct, Vt, scores = pca_matrix_from_e_arr(u_arr, e_arr, n_u, n_e, drop_bare=False)
    # Orient PC1 so that -y / -edy loading has positive sign (consistent across subsets/ZL/IT)
    y_i = E23_IDX["y"]
    edy_i = E23_IDX["edy"]
    if Vt[0, y_i] + Vt[0, edy_i] < 0:
        Vt[0] = -Vt[0]
        scores[:, 0] = -scores[:, 0]
    if Vt.shape[0] > 1 and Vt[1, E23_IDX["aiin"]] + Vt[1, E23_IDX["ain"]] < 0:
        Vt[1] = -Vt[1]
        scores[:, 1] = -scores[:, 1]

    # Null 1: 100x MULTINOMIAL (exact unit lengths drawn from global ending distribution)
    rng = np.random.default_rng(seed)
    p_glob = np.bincount(e_arr, minlength=n_e).astype(np.float64)
    p_glob /= max(1.0, float(p_glob.sum()))
    null_mult = np.zeros((n_null, 3), dtype=np.float64)
    null_mult_totvar = np.zeros(n_null, dtype=np.float64)
    obs_totvar = float(np.sum((P - mu) ** 2) / max(1, n_u))
    for rep in range(n_null):
        C_sim = rng.multinomial(u_lens, p_glob).astype(np.float64)
        P_s = C_sim / np.maximum(C_sim.sum(axis=1, keepdims=True), 1.0)
        X_s = P_s - P_s.mean(axis=0)
        null_mult_totvar[rep] = float(np.sum(X_s ** 2) / max(1, n_u))
        s_s = np.linalg.svd(X_s, compute_uv=False)
        sv2 = s_s ** 2
        vp = 100.0 * sv2 / max(1e-12, float(sv2.sum()))
        null_mult[rep, : min(3, len(vp))] = vp[:3]

    # Null 2: 100x WITHIN_SEC_E|M permutation (shuffle E inside (M, section), preserving exact M composition!)
    grp_d: dict[tuple[str, str], list[int]] = collections.defaultdict(list)
    for idx, r in enumerate(recs):
        grp_d[(r[1], r[2])].append(idx)
    grps = [np.array(v, dtype=np.int64) for v in grp_d.values() if len(v) >= 2]
    null_wsec = np.zeros((n_null, 3), dtype=np.float64)
    null_wsec_totvar = np.zeros(n_null, dtype=np.float64)
    for rep in range(n_null):
        sh = e_arr.copy()
        for idxs in grps:
            sh[idxs] = rng.permutation(sh[idxs])
        P_s, mu_s, vp_s, _, _ = pca_matrix_from_e_arr(u_arr, sh, n_u, n_e, drop_bare=False)
        null_wsec_totvar[rep] = float(np.sum((P_s - mu_s) ** 2) / max(1, n_u))
        null_wsec[rep, : min(3, len(vp_s))] = vp_s[:3]

    # Print variance summary
    parts = []
    for k in range(3):
        v = float(var_pct[k]) if k < len(var_pct) else 0.0
        mm, zm, pm = zp_stats(v, null_mult[:, k].tolist())
        mw, zw, pw = zp_stats(v, null_wsec[:, k].tolist())
        parts.append(f"PC{k+1}={v:4.1f}%(M:{mm:4.1f} z={zm:+4.1f} p={pm:2d} | WS:{mw:4.1f} z={zw:+4.1f} p={pw:2d})")
    var_ratio_m = obs_totvar / max(1e-12, float(null_mult_totvar.mean()))
    var_ratio_w = obs_totvar / max(1e-12, float(null_wsec_totvar.mean()))
    print(f"  {label:<24} (U={n_u:3d}, N={len(recs):5d}, totVar={var_ratio_m:4.1f}xM/{var_ratio_w:4.1f}xWS): " + " | ".join(parts))

    # Top +5 / -5 endings and C0..C3 summed loadings on PC1 & PC2
    for pc_i in (0, 1):
        vec = Vt[pc_i]
        ord_i = np.argsort(vec)
        pos5 = " ".join(f"{elbl(ENDS_23[i])}({vec[i]:+.2f})" for i in ord_i[-5:][::-1])
        neg5 = " ".join(f"{elbl(ENDS_23[i])}({vec[i]:+.2f})" for i in ord_i[:5])
        c4_sum = [0.0, 0.0, 0.0, 0.0]
        for i, e in enumerate(ENDS_23):
            if e in end_to_c4:
                c4_sum[end_to_c4[e]] += float(vec[i])
        c4_s = " ".join(f"C{c}:{c4_sum[c]:+.2f}" for c in range(4))
        print(f"      PC{pc_i+1} +5: {pos5:<56} | -5: {neg5:<56} | C4[{c4_s}]")

    # Direct f57v f-half vs p-half bridge test on 22 non-empty endings (200x ending permutations)
    bridge_res: dict[str, object] = {}
    if unit == "folio" and subset in ("ALL_B", "BALNEO", "STARS"):
        _, _, _, Vt22, _ = pca_matrix_from_e_arr(u_arr, e_arr, n_u, n_e, drop_bare=True)
        # Align Vt22 signs with Vt
        if cosine_sim(Vt22[0], Vt[0, 1:]) < 0:
            Vt22[0] = -Vt22[0]
        if Vt22.shape[0] > 1 and cosine_sim(Vt22[1], Vt[1, 1:]) < 0:
            Vt22[1] = -Vt22[1]
        pres_i = fp_info["present_idx22"]
        rng_b = np.random.default_rng(seed + 777)
        n_bp = 200
        tests = (
            ("f57v_EMP_12", fp_info["v_emp22"][pres_i], pres_i),
            ("f57v_SGN_12", fp_info["v_sgn_pres"], pres_i),
            ("f57v_EMP_22", fp_info["v_emp22"], list(range(22))),
            ("f57v_FAM_22", fp_info["v_bin_fam22"], list(range(22))),
        )
        b_strs = []
        for tname, v_ref, idxs in tests:
            pc1_sub = Vt22[0, idxs]
            pc2_sub = Vt22[1, idxs]
            c1 = cosine_sim(pc1_sub, v_ref)
            c2 = cosine_sim(pc2_sub, v_ref)
            r1 = float(spearmanr(pc1_sub, v_ref).statistic)
            r2 = float(spearmanr(pc2_sub, v_ref).statistic)
            c1_null, r1_null, c2_null = [], [], []
            for _ in range(n_bp):
                vp = rng_b.permutation(v_ref)
                c1_null.append(abs(cosine_sim(pc1_sub, vp)))
                c2_null.append(abs(cosine_sim(pc2_sub, vp)))
                r1_null.append(abs(float(spearmanr(pc1_sub, vp).statistic)))
            _, zc1, pc1_p = zp_stats(abs(c1), c1_null)
            _, zr1, pr1_p = zp_stats(abs(r1), r1_null)
            _, _, pc2_p = zp_stats(abs(c2), c2_null)
            bridge_res[tname] = {"cos1": c1, "p_cos1": pc1_p, "rho1": r1, "p_rho1": pr1_p, "cos2": c2, "p_cos2": pc2_p}
            b_strs.append(
                f"{tname}: PC1 cos={c1:+.3f}(p={pc1_p:3d}/200) rho={r1:+.3f}(p={pr1_p:3d}/200) | PC2 cos={c2:+.3f}(p={pc2_p:3d})"
            )
        print("      f57v f/p bridge -> " + " ; ".join(b_strs[:2]))
        print("                      -> " + " ; ".join(b_strs[2:]))

    res = {
        "n_u": n_u,
        "var_pct": var_pct[:3].tolist(),
        "bridge": bridge_res,
    }
    if return_model:
        res.update({"units": units, "P": P, "mu": mu, "Vt": Vt, "scores": scores})
    return res


def pairwise_diff_m_prob_matrix(
    unit_recs: list[list[tuple[int, int]]],
    n_e: int,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Exact O(U^2 * E) matrix of P(E_1 == E_2 | M_1 != M_2) across all pairs of units (i, j), i != j:
      num(i, j) = sum_e C_u(i, e) * C_u(j, e) - sum_{m, e} C_{u,m}(i, e) * C_{u,m}(j, e)
      den(i, j) = N_i * N_j - sum_m C_m(i) * C_m(j)
    Returns (num_mat, den_mat) of shape (U, U).
    """
    U = len(unit_recs)
    C_e = np.zeros((U, n_e), dtype=np.float64)
    N_u = np.zeros(U, dtype=np.float64)
    by_m: dict[int, list[tuple[int, int]]] = collections.defaultdict(list)
    by_me: dict[tuple[int, int], list[tuple[int, int]]] = collections.defaultdict(list)
    for ui, rlist in enumerate(unit_recs):
        N_u[ui] = float(len(rlist))
        mc: collections.Counter[int] = collections.Counter()
        mec: collections.Counter[tuple[int, int]] = collections.Counter()
        for mi, ei in rlist:
            C_e[ui, ei] += 1.0
            mc[mi] += 1
            mec[(mi, ei)] += 1
        for mi, c in mc.items():
            by_m[mi].append((ui, c))
        for key, c in mec.items():
            by_me[key].append((ui, c))

    num = C_e @ C_e.T
    den = np.outer(N_u, N_u)
    for lst in by_m.values():
        if len(lst) < 2:
            continue
        for a in range(len(lst)):
            ua, ca = lst[a]
            for b in range(a + 1, len(lst)):
                ub, cb = lst[b]
                v = float(ca * cb)
                den[ua, ub] -= v
                den[ub, ua] -= v
    for lst in by_me.values():
        if len(lst) < 2:
            continue
        for a in range(len(lst)):
            ua, ca = lst[a]
            for b in range(a + 1, len(lst)):
                ub, cb = lst[b]
                v = float(ca * cb)
                num[ua, ub] -= v
                num[ub, ua] -= v
    return num, den


def run_codicological_folio_autocorr(
    tr_lbl: str,
    b_corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    sec_name: str,
    hand_filter: str | None = None,
    n_null: int = 100,
    seed: int = SEED,
) -> dict[str, object]:
    """
    Inside pure BALNEO (H2) or STARS (H3/all) in exact codicological binding order:
      - Measure raw cos, centered cos, and P(E1=E2|DIFF_M) at folio lags 1, 2, 3, 4, 6, 10
        vs 100x FOLIO_ORDER_SHUF null.
      - Contrast SAME_LEAF vs SAME_BIF_DIFF_LEAF (S4, plus non-adjacent S4) vs
        ADJ_DIFF_BIF (|fol_idx|=1, diff bifolio; plus ADJ_LEAF_DIFF_BIF) vs DIST_GE4_DIFF_BIF.
    """
    fols = [
        f for f in sorted(b_corp.keys(), key=fol_codic_key)
        if meta[f]["section"] == sec_name and (hand_filter is None or meta[f]["hand"] == hand_filter)
    ]
    n_f = len(fols)
    m2i: dict[str, int] = {}
    unit_recs: list[list[tuple[int, int]]] = []
    P = np.zeros((n_f, len(ENDS_23)), dtype=np.float64)
    for fi, f in enumerate(fols):
        rlist: list[tuple[int, int]] = []
        for p in b_corp[f]:
            lns = p[1:] if len(p) > 1 else p
            for ln in lns:
                for w in ln:
                    _, m, e = w9.canon_pme_split(w, "CANON_A")
                    mi = m2i.setdefault(m, len(m2i))
                    ei = E23_IDX.get(e, 0)
                    rlist.append((mi, ei))
                    P[fi, ei] += 1.0
        P[fi] /= max(1.0, float(P[fi].sum()))
        unit_recs.append(rlist)

    # Precompute pairwise similarity matrices (n_f x n_f)
    P_u = P / np.maximum(np.linalg.norm(P, axis=1, keepdims=True), 1e-12)
    raw_cos_mat = P_u @ P_u.T
    Xc = P - P.mean(axis=0)
    Xc_u = Xc / np.maximum(np.linalg.norm(Xc, axis=1, keepdims=True), 1e-12)
    cen_cos_mat = Xc_u @ Xc_u.T
    num_mat, den_mat = pairwise_diff_m_prob_matrix(unit_recs, len(ENDS_23))

    # Build leaf index & bifolio arrays
    leaves = [meta[f]["leaf"] for f in fols]
    uniq_leaves = []
    for lf in leaves:
        if lf not in uniq_leaves:
            uniq_leaves.append(lf)
    leaf_idx = [uniq_leaves.index(lf) for lf in leaves]
    bifs = [meta[f]["bifolio"] for f in fols]

    def eval_pairs(pairs: list[tuple[int, int]], perm: np.ndarray | None = None) -> tuple[float, float, float]:
        if not pairs:
            return float("nan"), float("nan"), float("nan")
        rc_s = cc_s = num_s = den_s = 0.0
        for i, j in pairs:
            pi = int(perm[i]) if perm is not None else i
            pj = int(perm[j]) if perm is not None else j
            rc_s += float(raw_cos_mat[pi, pj])
            cc_s += float(cen_cos_mat[pi, pj])
            num_s += float(num_mat[pi, pj])
            den_s += float(den_mat[pi, pj])
        k = float(len(pairs))
        return rc_s / k, cc_s / k, 100.0 * num_s / max(1.0, den_s)

    rng = np.random.default_rng(seed)
    perms = [rng.permutation(n_f) for _ in range(n_null)]

    tag = f"{tr_lbl} {sec_name}" + (f"({hand_filter})" if hand_filter else "")
    print(f"\n  [1.3] Codicological folio autocorrelation — {tag} (N_fol={n_f}, N_leaves={len(uniq_leaves)}, {n_null}x FOLIO_ORDER_SHUF):")
    lags_f = (1, 2, 3, 4, 6, 10)
    lag_res = {}
    for lg in lags_f:
        prs = [(i, i + lg) for i in range(n_f - lg)]
        prs_db = [(i, i + lg) for i in range(n_f - lg) if bifs[i] != bifs[i + lg]]
        rc, cc, pdm = eval_pairs(prs)
        rc_db, cc_db, pdm_db = eval_pairs(prs_db)
        null_cc = [eval_pairs(prs, p)[1] for p in perms]
        null_dm = [eval_pairs(prs, p)[2] for p in perms]
        _, zc, pc = zp_stats(cc, null_cc)
        _, zd, pd = zp_stats(pdm, null_dm)
        null_dm_db = [eval_pairs(prs_db, p)[2] for p in perms]
        _, zdb, pdb = zp_stats(pdm_db, null_dm_db)
        lag_res[lg] = {"rc": rc, "cc": cc, "pdm": pdm, "z_dm": zd, "p_dm": pd, "pdm_db": pdm_db, "z_db": zdb, "p_db": pdb}
        print(
            f"    lag={lg:2d} (n={len(prs):2d}, db={len(prs_db):2d}): rawCos={rc:.3f} cenCos={cc:+.3f}(z={zc:+4.1f},p={pc:2d}) "
            f"| P(E=E|DIFF_M)={pdm:5.2f}%(z={zd:+4.1f},p={pd:2d}) | DIFF_BIF_only: cenCos={cc_db:+.3f} P={pdm_db:5.2f}%(z={zdb:+4.1f},p={pdb:2d})"
        )

    # Disjoint structural categories
    cat_pairs: dict[str, list[tuple[int, int]]] = {
        "SAME_LEAF(r-v)": [],
        "SAME_BIF_DIFF_LEAF(S4)": [],
        "SAME_BIF_NONADJ(S4!)": [],
        "ADJ_FOL_DIFF_BIF(|df|=1)": [],
        "ADJ_LEAF_DIFF_BIF(|dl|=1)": [],
        "MID_DIFF_BIF(2<=|df|<=3)": [],
        "DIST_GE4_DIFF_BIF(|df|>=4)": [],
    }
    for i in range(n_f):
        for j in range(i + 1, n_f):
            df = j - i
            dl = abs(leaf_idx[j] - leaf_idx[i])
            if leaves[i] == leaves[j]:
                cat_pairs["SAME_LEAF(r-v)"].append((i, j))
            elif bifs[i] == bifs[j]:
                cat_pairs["SAME_BIF_DIFF_LEAF(S4)"].append((i, j))
                if df > 1:
                    cat_pairs["SAME_BIF_NONADJ(S4!)"].append((i, j))
            else:
                if df == 1:
                    cat_pairs["ADJ_FOL_DIFF_BIF(|df|=1)"].append((i, j))
                if dl == 1:
                    cat_pairs["ADJ_LEAF_DIFF_BIF(|dl|=1)"].append((i, j))
                if 2 <= df <= 3:
                    cat_pairs["MID_DIFF_BIF(2<=|df|<=3)"].append((i, j))
                if df >= 4:
                    cat_pairs["DIST_GE4_DIFF_BIF(|df|>=4)"].append((i, j))

    print("    --- Structural Disentanglement (SAME_LEAF vs SAME_BIF vs ADJ_DIFF_BIF vs DIST>=4) ---")
    cat_obs: dict[str, tuple[float, float, float]] = {}
    for cname, prs in cat_pairs.items():
        rc, cc, pdm = eval_pairs(prs)
        cat_obs[cname] = (rc, cc, pdm)
        null_cc = [eval_pairs(prs, p)[1] for p in perms]
        null_dm = [eval_pairs(prs, p)[2] for p in perms]
        _, zc, pc = zp_stats(cc, null_cc)
        _, zd, pd = zp_stats(pdm, null_dm)
        print(
            f"      {cname:<28} (n={len(prs):3d}): rawCos={rc:.3f} cenCos={cc:+.3f}(z={zc:+4.1f},p={pc:2d}) "
            f"| P(E=E|DIFF_M)={pdm:5.2f}%(z={zd:+4.1f},p={pd:2d})"
        )

    # Direct contrast z-scores against FOLIO_ORDER_SHUF
    for ca, cb in (
        ("SAME_BIF_DIFF_LEAF(S4)", "DIST_GE4_DIFF_BIF(|df|>=4)"),
        ("SAME_BIF_NONADJ(S4!)", "DIST_GE4_DIFF_BIF(|df|>=4)"),
        ("ADJ_FOL_DIFF_BIF(|df|=1)", "DIST_GE4_DIFF_BIF(|df|>=4)"),
        ("ADJ_LEAF_DIFF_BIF(|dl|=1)", "DIST_GE4_DIFF_BIF(|df|>=4)"),
        ("SAME_BIF_DIFF_LEAF(S4)", "ADJ_LEAF_DIFF_BIF(|dl|=1)"),
    ):
        diff_dm = cat_obs[ca][2] - cat_obs[cb][2]
        diff_cc = cat_obs[ca][1] - cat_obs[cb][1]
        null_d = [eval_pairs(cat_pairs[ca], p)[2] - eval_pairs(cat_pairs[cb], p)[2] for p in perms]
        null_c = [eval_pairs(cat_pairs[ca], p)[1] - eval_pairs(cat_pairs[cb], p)[1] for p in perms]
        _, zd, pd = zp_stats(diff_dm, null_d)
        _, zc, pc = zp_stats(diff_cc, null_c)
        print(
            f"      Contrast {ca} - {cb}: dP={diff_dm:+.2f}pp (z={zd:+4.1f}, p={pd:2d}/100) | dCenCos={diff_cc:+.3f} (z={zc:+4.1f}, p={pc:2d}/100)"
        )
    return {"lags": lag_res, "cats": cat_obs}


def run_within_folio_para_autocorr(
    tr_lbl: str,
    b_corp: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    sec_filter: str | None,
    min_paras: int = 4,
    min_para_tok: int = 12,
    n_null: int = 100,
    seed: int = SEED,
) -> dict[str, object]:
    """
    Within-folio paragraph autocorrelation for folios with >= min_paras qualifying paragraphs:
    para_lag = 0 (within same para LAG>=3), 1, 2, 3, 4+ against 100x WITHIN_FOL_PARA_SHUF.
    """
    fol_data = []
    m2i: dict[str, int] = {}
    for f in sorted(b_corp.keys(), key=fol_codic_key):
        if sec_filter is not None and meta[f]["section"] != sec_filter:
            continue
        p_recs: list[list[tuple[int, int]]] = []
        p_vecs: list[np.ndarray] = []
        for p in b_corp[f]:
            lns = p[1:] if len(p) > 1 else p
            ws = [w for ln in lns for w in ln]
            if len(ws) < min_para_tok:
                continue
            rlist = []
            vec = np.zeros(len(ENDS_23), dtype=np.float64)
            for w in ws:
                _, m, e = w9.canon_pme_split(w, "CANON_A")
                mi = m2i.setdefault(m, len(m2i))
                ei = E23_IDX.get(e, 0)
                rlist.append((mi, ei))
                vec[ei] += 1.0
            vec /= max(1.0, float(vec.sum()))
            p_recs.append(rlist)
            p_vecs.append(vec)
        if len(p_recs) < min_paras:
            continue
        P = np.stack(p_vecs, axis=0)
        P_u = P / np.maximum(np.linalg.norm(P, axis=1, keepdims=True), 1e-12)
        rc_m = P_u @ P_u.T
        Xc = P - P.mean(axis=0)
        Xc_u = Xc / np.maximum(np.linalg.norm(Xc, axis=1, keepdims=True), 1e-12)
        cc_m = Xc_u @ Xc_u.T
        num_m, den_m = pairwise_diff_m_prob_matrix(p_recs, len(ENDS_23))
        # Also compute exact lag=0 (S1 within-para LAG>=3 DIFF_M)
        s1_num = s1_den = 0
        for rlist in p_recs:
            L = len(rlist)
            for a in range(L):
                ma, ea = rlist[a]
                for b in range(a + 3, L):
                    mb, eb = rlist[b]
                    if ma != mb:
                        s1_den += 1
                        if ea == eb:
                            s1_num += 1
        fol_data.append((f, len(p_recs), rc_m, cc_m, num_m, den_m, s1_num, s1_den))

    # Aggregate over all qualifying folios
    s1_tot_num = sum(x[6] for x in fol_data)
    s1_tot_den = sum(x[7] for x in fol_data)
    s1_p = 100.0 * s1_tot_num / max(1, s1_tot_den)
    bins = ("1", "2", "3", "4+")

    def eval_all(perms: list[np.ndarray] | None) -> dict[str, tuple[float, float, float, int]]:
        rc_acc = {b: 0.0 for b in bins}
        cc_acc = {b: 0.0 for b in bins}
        cnt_acc = {b: 0 for b in bins}
        num_acc = {b: 0.0 for b in bins}
        den_acc = {b: 0.0 for b in bins}
        for fi, (_, npa, rc_m, cc_m, num_m, den_m, _, _) in enumerate(fol_data):
            pm = perms[fi] if perms is not None else None
            for i in range(npa):
                for j in range(i + 1, npa):
                    d = j - i
                    bk = str(d) if d <= 3 else "4+"
                    pi = int(pm[i]) if pm is not None else i
                    pj = int(pm[j]) if pm is not None else j
                    rc_acc[bk] += float(rc_m[pi, pj])
                    cc_acc[bk] += float(cc_m[pi, pj])
                    cnt_acc[bk] += 1
                    num_acc[bk] += float(num_m[pi, pj])
                    den_acc[bk] += float(den_m[pi, pj])
        return {
            b: (
                rc_acc[b] / max(1, cnt_acc[b]),
                cc_acc[b] / max(1, cnt_acc[b]),
                100.0 * num_acc[b] / max(1.0, den_acc[b]),
                cnt_acc[b],
            )
            for b in bins
        }

    obs = eval_all(None)
    rng = np.random.default_rng(seed)
    null_dm: dict[str, list[float]] = {b: [] for b in bins}
    null_cc: dict[str, list[float]] = {b: [] for b in bins}
    null_d14_dm: list[float] = []
    null_d14_cc: list[float] = []
    for _ in range(n_null):
        ps = [rng.permutation(x[1]) for x in fol_data]
        ev = eval_all(ps)
        for b in bins:
            null_dm[b].append(ev[b][2])
            null_cc[b].append(ev[b][1])
        null_d14_dm.append(ev["1"][2] - ev["4+"][2])
        null_d14_cc.append(ev["1"][1] - ev["4+"][1])

    lbl = f"{tr_lbl} {sec_filter or 'ALL_B'}"
    n_tot_p = sum(x[1] for x in fol_data)
    print(f"\n  [1.4] Within-folio paragraph autocorrelation — {lbl} (fols={len(fol_data)}, paras={n_tot_p}, S1[lag=0]={s1_p:.2f}%):")
    for b in bins:
        rc, cc, pdm, cnt = obs[b]
        _, zc, pc = zp_stats(cc, null_cc[b])
        _, zd, pd = zp_stats(pdm, null_dm[b])
        print(
            f"    para_lag={b:<2} (n_pairs={cnt:4d}): rawCos={rc:.3f} cenCos={cc:+.3f}(z={zc:+4.1f},p={pc:2d}) "
            f"| P(E=E|DIFF_M)={pdm:5.2f}%(z={zd:+4.1f},p={pd:2d})"
        )
    d14_dm = obs["1"][2] - obs["4+"][2]
    d14_cc = obs["1"][1] - obs["4+"][1]
    _, zd14, pd14 = zp_stats(d14_dm, null_d14_dm)
    _, zc14, pc14 = zp_stats(d14_cc, null_d14_cc)
    print(
        f"    Contrast lag1 - lag4+: dP={d14_dm:+.2f}pp (z={zd14:+4.1f}, p={pd14:2d}/100) | dCenCos={d14_cc:+.3f} (z={zc14:+4.1f}, p={pc14:2d}/100)"
    )
    return {"s1": s1_p, "obs": obs, "d14_dm": d14_dm, "z_d14_dm": zd14, "p_d14_dm": pd14}


def project_clean_anchors(
    pca_all: dict[str, object],
    pca_bal: dict[str, object],
    pca_sta: dict[str, object],
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
) -> None:
    print("\n  [1.5] Clean anchors f66r & f85r1 (whole-page & per-paragraph) projected onto Currier B ZL PC1 / PC2:")
    # Print section mean PC1/PC2 in ALL_B space for reference
    mu_a, Vt_a = pca_all["mu"], pca_all["Vt"]
    mu_b, Vt_b = pca_bal["mu"], pca_bal["Vt"]
    mu_s, Vt_s = pca_sta["mu"], pca_sta["Vt"]
    sec_sc: dict[str, list[tuple[float, float]]] = collections.defaultdict(list)
    for u, sc in zip(pca_all["units"], pca_all["scores"]):
        sec_sc[str(u["section"])].append((float(sc[0]), float(sc[1])))
    ref_s = " | ".join(
        f"{s}: PC1={statistics.fmean(x[0] for x in v):+.3f} PC2={statistics.fmean(x[1] for x in v):+.3f}"
        for s, v in sorted(sec_sc.items())
        if len(v) >= 4
    )
    print(f"    ALL_B section means: {ref_s}")

    def vec_from_words(ws: list[str]) -> np.ndarray:
        v = np.zeros(len(ENDS_23), dtype=np.float64)
        for w in ws:
            _, _, e = w9.canon_pme_split(w, "CANON_A")
            v[E23_IDX.get(e, 0)] += 1.0
        return v / max(1.0, float(v.sum()))

    for pg in ("f66r", "f85r1"):
        cl_lines = harness.load_clean(pg, min_words=3)
        by_p: dict[int, list[str]] = collections.defaultdict(list)
        all_ws: list[str] = []
        for cl in cl_lines:
            ws = [w for raw_w in cl.words for w in raw_w.split(",") if w]
            by_p[cl.para_idx].extend(ws)
            all_ws.extend(ws)
        v_pg = vec_from_words(all_ws)
        pc1_a = float((v_pg - mu_a) @ Vt_a[0])
        pc2_a = float((v_pg - mu_a) @ Vt_a[1])
        pc1_b = float((v_pg - mu_b) @ Vt_b[0])
        pc1_s = float((v_pg - mu_s) @ Vt_s[0])
        ec = collections.Counter(w9.canon_pme_split(w, "CANON_A")[2] for w in all_ws)
        top_e = ",".join(f"{elbl(e)}:{100*n/len(all_ws):.0f}%" for e, n in ec.most_common(4))
        print(
            f"    CLEAN {pg:<5} (n={len(all_ws):3d}, {meta_zl[pg]['section']}/{meta_zl[pg]['hand']}): "
            f"ALL_B(PC1={pc1_a:+.3f}, PC2={pc2_a:+.3f}) | BAL_PC1={pc1_b:+.3f} STA_PC1={pc1_s:+.3f} | topE={top_e}"
        )
        for pid in sorted(by_p):
            pws = by_p[pid]
            if len(pws) < 10:
                continue
            vp = vec_from_words(pws)
            p1 = float((vp - mu_a) @ Vt_a[0])
            p2 = float((vp - mu_a) @ Vt_a[1])
            pec = collections.Counter(w9.canon_pme_split(w, "CANON_A")[2] for w in pws)
            ptop = ",".join(f"{elbl(e)}:{100*n/len(pws):.0f}%" for e, n in pec.most_common(3))
            print(f"      {pg}.P{pid:<2d} (n={len(pws):3d}): ALL_B(PC1={p1:+.3f}, PC2={p2:+.3f}) | topE={ptop}")


def run_part1(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    reglue_zl: dict[str, list[list[list[str]]]],
    reglue_it: dict[str, list[list[list[str]]]],
    pmaps_zl: dict[str, object],
    pmaps_it: dict[str, object],
    pmaps_rg_zl: dict[str, object],
    pmaps_rg_it: dict[str, object],
) -> None:
    print("\n=== PART 1: PCA/SVD DIMENSIONALITY, f57v f/p BRIDGE & CODICOLOGICAL E|DIFF_M AUTOCORRELATION ===")
    fp_info = get_f57v_fp_vectors()
    print(
        f"  Drawn f57v R1+R3 (n=31) f-half(Q0+Q3)={dict(fp_info['f_cnt'])} | p-half(Q1+Q2)={dict(fp_info['p_cnt'])}"
    )

    print("\n  [1.1 & 1.2] PCA/SVD of p_fol(E) & p_para(E) (100x MULTINOMIAL & 100x WITHIN_SEC_E|M nulls) + f57v f/p bridge:")
    pca_all_zl = run_pca_block("B_ZL ALL_B folio", b_zl, meta_zl, pmaps_zl["end_to_c"][4], fp_info, "ALL_B", "folio", 40, 100, SEED + 1, return_model=True)
    pca_bal_zl = run_pca_block("B_ZL BALNEO(H2) folio", b_zl, meta_zl, pmaps_zl["end_to_c"][4], fp_info, "BALNEO", "folio", 40, 100, SEED + 2, return_model=True)
    pca_sta_zl = run_pca_block("B_ZL STARS folio", b_zl, meta_zl, pmaps_zl["end_to_c"][4], fp_info, "STARS", "folio", 40, 100, SEED + 3, return_model=True)
    run_pca_block("B_ZL REGLUE_LRS folio", reglue_zl, meta_zl, pmaps_rg_zl["end_to_c"][4], fp_info, "ALL_B", "folio", 40, 100, SEED + 4)

    run_pca_block("B_IT ALL_B folio", b_it, meta_it, pmaps_it["end_to_c"][4], fp_info, "ALL_B", "folio", 40, 100, SEED + 11)
    run_pca_block("B_IT BALNEO(H2) folio", b_it, meta_it, pmaps_it["end_to_c"][4], fp_info, "BALNEO", "folio", 40, 100, SEED + 12)
    run_pca_block("B_IT STARS folio", b_it, meta_it, pmaps_it["end_to_c"][4], fp_info, "STARS", "folio", 40, 100, SEED + 13)
    run_pca_block("B_IT REGLUE_LRS folio", reglue_it, meta_it, pmaps_rg_it["end_to_c"][4], fp_info, "ALL_B", "folio", 40, 100, SEED + 14)

    print("\n  [1.1b] Paragraph-level PCA/SVD of p_para(E) (min 20 tokens/para):")
    run_pca_block("B_ZL ALL_B para", b_zl, meta_zl, pmaps_zl["end_to_c"][4], fp_info, "ALL_B", "para", 20, 100, SEED + 21)
    run_pca_block("B_ZL BALNEO(H2) para", b_zl, meta_zl, pmaps_zl["end_to_c"][4], fp_info, "BALNEO", "para", 20, 100, SEED + 22)
    run_pca_block("B_ZL STARS para", b_zl, meta_zl, pmaps_zl["end_to_c"][4], fp_info, "STARS", "para", 20, 100, SEED + 23)
    run_pca_block("B_IT ALL_B para", b_it, meta_it, pmaps_it["end_to_c"][4], fp_info, "ALL_B", "para", 20, 100, SEED + 24)
    run_pca_block("B_IT BALNEO(H2) para", b_it, meta_it, pmaps_it["end_to_c"][4], fp_info, "BALNEO", "para", 20, 100, SEED + 25)
    run_pca_block("B_IT STARS para", b_it, meta_it, pmaps_it["end_to_c"][4], fp_info, "STARS", "para", 20, 100, SEED + 26)

    # 1.3 Codicological folio autocorrelation (ZL & IT)
    run_codicological_folio_autocorr("B_ZL", b_zl, meta_zl, "BALNEO", "H2", n_null=100, seed=SEED + 41)
    run_codicological_folio_autocorr("B_ZL", b_zl, meta_zl, "STARS", None, n_null=100, seed=SEED + 42)
    run_codicological_folio_autocorr("B_ZL", b_zl, meta_zl, "STARS", "H3", n_null=100, seed=SEED + 43)
    run_codicological_folio_autocorr("B_IT", b_it, meta_it, "BALNEO", "H2", n_null=100, seed=SEED + 44)
    run_codicological_folio_autocorr("B_IT", b_it, meta_it, "STARS", None, n_null=100, seed=SEED + 45)

    # 1.4 Within-folio paragraph autocorrelation (ZL & IT)
    run_within_folio_para_autocorr("B_ZL", b_zl, meta_zl, "STARS", min_paras=4, n_null=100, seed=SEED + 51)
    run_within_folio_para_autocorr("B_ZL", b_zl, meta_zl, "BALNEO", min_paras=4, n_null=100, seed=SEED + 52)
    run_within_folio_para_autocorr("B_ZL", b_zl, meta_zl, None, min_paras=4, n_null=100, seed=SEED + 53)
    run_within_folio_para_autocorr("B_IT", b_it, meta_it, "STARS", min_paras=4, n_null=100, seed=SEED + 54)
    run_within_folio_para_autocorr("B_IT", b_it, meta_it, "BALNEO", min_paras=4, n_null=100, seed=SEED + 55)

    # 1.5 Clean anchor projections
    project_clean_anchors(pca_all_zl, pca_bal_zl, pca_sta_zl, b_zl, meta_zl)


# ======================================================================================
# PART 2: 3 REVERSIBLE NON-NONE FUNC_PLUS_FLEX & 25% SMOOTH f/p DRIFT WHEELS
# ======================================================================================

FUNC_ALL_31: tuple[str, ...] = w20.FUNC_ALL_31
FUNC_SET_31: frozenset[str] = w20.FUNC_SET_31
P_BANK_A: tuple[str, ...] = w20.P_BANK_A
P_BANK_B: tuple[str, ...] = w20.P_BANK_B

# 10 authentic Latin grammatical suffix classes for Enc1 (FUNC_PLUS_FLEX_ABBREV_RT)
TOP9_LAT_SUFS: tuple[str, ...] = ("a", "e", "", "um", "i", "o", "is", "es", "us")
TOP9_SUF_TO_ID: dict[str, int] = {s: i for i, s in enumerate(TOP9_LAT_SUFS)}

# 8 authentic Latin grammatical suffix classes for Enc3 (SMOOTH_FP_DRIFT_E_ABBREV_RT)
# Groups top-10 endings into 6 static classes (0..5), leaving 2 drift classes (6=verbal,
# 7=nominal other) covering ~25% of output tokens!
ENC3_STATIC_SUF_CLS: dict[str, int] = {
    "a": 0, "am": 0,
    "e": 1, "es": 1,
    "": 2,
    "um": 3, "us": 3,
    "i": 4, "is": 4,
    "o": 5,
}
OTHER_VERBAL_SUFS: frozenset[str] = frozenset({
    "t", "ta", "te", "ti", "to", "tu", "at", "et", "it", "nt", "ur", "re",
    "ant", "ent", "unt", "tur", "mur", "bat", "bit", "rat", "rit",
    "atur", "etur", "itur", "abat", "ebat", "erat", "antur", "entur", "untur",
    "are", "ere", "ire", "ari", "eri", "iri", "ans", "ens", "nte", "nti", "nto", "nta",
})


def lat_flex_cls10(w: str) -> int:
    _, suf = w20.split_latin_morph_lossless(w)
    return TOP9_SUF_TO_ID.get(suf, 9)


def lat_flex_cls8(w: str) -> int:
    _, suf = w20.split_latin_morph_lossless(w)
    if suf in ENC3_STATIC_SUF_CLS:
        return ENC3_STATIC_SUF_CLS[suf]
    return 6 if suf in OTHER_VERBAL_SUFS else 7


def absorb_enclitic_line(
    items: list[tuple[str, object]],
    default_val_of_stem: dict[str, object],
) -> list[tuple[str, str, object]]:
    """
    Deterministic, 100% lossless enclitic absorption of FUNC_31 into the immediately
    preceding content word when that content word bears its default inflection:
      - input item is ("FW", fw) or ("CW", (stem, flex_val))
      - if item[i] is CW with flex_val == default_val_of_stem[stem] AND item[i+1] is ("FW", fw):
          emit (stem, "FUNC", fw), advance 2
      - elif item[i] is CW:
          emit (stem, "FLEX", flex_val), advance 1
      - else (unabsorbed FW):
          emit ("__SOLO_FW__", "FUNC", fw), advance 1
    """
    out: list[tuple[str, str, object]] = []
    i = 0
    L = len(items)
    while i < L:
        kind, payload = items[i]
        if kind == "CW":
            st, fval = payload
            if (
                i + 1 < L
                and items[i + 1][0] == "FW"
                and fval == default_val_of_stem[st]
            ):
                out.append((st, "FUNC", items[i + 1][1]))
                i += 2
            else:
                out.append((st, "FLEX", fval))
                i += 1
        else:
            out.append(("__SOLO_FW__", "FUNC", payload))
            i += 1
    return out


def expand_enclitic_line(
    triples: list[tuple[str, str, object]],
    default_val_of_stem: dict[str, object],
) -> list[tuple[str, object]]:
    out: list[tuple[str, object]] = []
    for st, ekind, eval_ in triples:
        if st == "__SOLO_FW__":
            assert ekind == "FUNC"
            out.append(("FW", eval_))
        elif ekind == "FUNC":
            out.append(("CW", (st, default_val_of_stem[st])))
            out.append(("FW", eval_))
        else:
            assert ekind == "FLEX"
            out.append(("CW", (st, eval_)))
    return out


def build_smooth_codic_para_weights(
    b_by_fol: dict[str, list[list[list[str]]]],
    seed: int = SEED + 4444,
    rho_fol: float = 0.84,
    rho_para: float = 0.50,
    amp_fol: float = 1.75,
    amp_para: float = 0.95,
) -> dict[tuple[str, int], float]:
    """
    Smooth, continuous (non-step, NO bifolio wall) codicological AR(1) folio drift +
    smooth AR(1) within-folio paragraph drift, mapped through sigmoid into (0, 1).
    """
    rng = random.Random(seed)
    fols = sorted(b_by_fol.keys(), key=fol_codic_key)
    z_f = 0.0
    zf_raw: list[float] = []
    sd_f = math.sqrt(max(1e-6, 1.0 - rho_fol ** 2))
    for _ in fols:
        z_f = rho_fol * z_f + sd_f * rng.gauss(0.0, 1.0)
        zf_raw.append(z_f)
    mu_f = statistics.fmean(zf_raw)
    st_f = statistics.stdev(zf_raw) if len(zf_raw) > 1 else 1.0
    zf_norm = [(x - mu_f) / max(1e-6, st_f) for x in zf_raw]

    sd_p = math.sqrt(max(1e-6, 1.0 - rho_para ** 2))
    w_map: dict[tuple[str, int], float] = {}
    for fi, fol in enumerate(fols):
        n_p = len(b_by_fol[fol])
        zp = 0.0
        for pi in range(n_p):
            zp = rho_para * zp + sd_p * rng.gauss(0.0, 1.0)
            eta = amp_fol * zf_norm[fi] + amp_para * zp
            w_map[(fol, pi)] = 1.0 / (1.0 + math.exp(-eta))
    return w_map


class W21NonNoneFuncPlusFlexLab:
    """
    3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO core homophones, 0% CANON_A leak)
    non-NONE encoders over authentic 15th-c Latin:
      1. FUNC_PLUS_FLEX_ABBREV_RT    (LOSSY_ABBREV_BOUND, ~1,761 abbr stems + 10 flex + 31 func)
      2. FUNC_PLUS_FLEX_LOSSLESS_RT  (100% LOSSLESS raw 15th-c Latin, morph stems + lossless flex + 31 func)
      3. SMOOTH_FP_DRIFT_E_ABBREV_RT (LOSSY_ABBREV_BOUND + ~25% smooth continuous f/p allograph drift)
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
        self.lat_prose_scaled = w20.build_scaled_latin_prose_corpus(b_by_fol, meta_b, lat_by_tr, scale=1.12)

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

        self.default_m_cls = {
            "B": self.base.bench_cores[0],
            "G": self.base.gallows_cores[0],
            "O": self.base.other_cores[0],
        }
        w18.W18StatefulSuffixLab._fit_p_seam_orders(self)

        self.abbr_of_w: dict[str, str] = {
            w: (w if w in FUNC_SET_31 else self.base.abbr_tok(w))
            for w in self.base.lat_counts_105k
        }
        self._build_enc1_func_plus_flex_abbrev()
        self._build_enc2_func_plus_flex_lossless()
        self._build_enc3_smooth_fp_drift_abbrev()
        self.w_para_map = build_smooth_codic_para_weights(b_by_fol, seed=SEED + 4444)

    def _get_p_order(self, l1_prev: str, allow_qo: bool) -> tuple[str, ...]:
        return w18.W18StatefulSuffixLab._get_p_order(self, l1_prev, allow_qo)

    def _choose_clean_p(
        self,
        m: str,
        en: str,
        l1_prev: str,
        rng: random.Random,
        allow_qo: bool,
        allowed_p: tuple[str, ...],
    ) -> str:
        p_ord = self._get_p_order(l1_prev, allow_qo=allow_qo)
        cands = [p for p in p_ord if p in allowed_p]
        valid = []
        for p in cands:
            tok = p + m + en
            if tok not in CLITIC_SET and w9.canon_pme_split(tok, "CANON_A") == (p, m, en):
                valid.append(p)
        if not valid:
            for p in allowed_p:
                tok = p + m + en
                if tok not in CLITIC_SET and w9.canon_pme_split(tok, "CANON_A") == (p, m, en):
                    valid.append(p)
        assert valid, f"No clean P in {allowed_p} for {m}+{en}"
        if len(valid) == 1:
            return valid[0]
        r = rng.random()
        if r < 0.72:
            return valid[0]
        if r < 0.92 or len(valid) == 2:
            return valid[1]
        return valid[2]

    def _assign_c_for_bgo(self, bgo: str, idx: int) -> int:
        if bgo == "B":
            return 1
        if bgo == "O":
            return 2 if (idx % 3 != 0) else 3
        return 0 if (idx % 4 != 0) else 3

    def _make_cbits(self, seed: int, n: int, p_one: float = 0.14) -> list[int]:
        return w18.W18StatefulSuffixLab._make_cbits(self, seed, n, p_one)

    def _reorder_triples_para(
        self,
        triple_lines: list[list[tuple[str, str, object]]],
        s2m: dict[str, str],
        m2bgo: dict[str, str],
        seed: int,
    ) -> list[list[tuple[str, str, object]]]:
        cls_map = {t: m2bgo[s2m[t[0]]] for ln in triple_lines for t in ln}
        out, _ = w18.W18StatefulSuffixLab.reorder_para_calibrated_bg(
            self, triple_lines, cls_map, seed, 0.36, 0.45, None
        )
        return out

    # --- Enc1: FUNC_PLUS_FLEX_ABBREV_RT (LOSSY_ABBREV_BOUND) ---
    def _build_enc1_func_plus_flex_abbrev(self) -> None:
        ab_cnt: collections.Counter[str] = collections.Counter()
        ab_flex_cnt: dict[str, collections.Counter[int]] = collections.defaultdict(collections.Counter)
        meaning_freq: collections.Counter[tuple[str, object]] = collections.Counter()
        for w, cnt in self.base.lat_counts_105k.items():
            if w in FUNC_SET_31:
                meaning_freq[("FUNC", w)] += cnt
            else:
                ab = self.abbr_of_w[w]
                fc = lat_flex_cls10(w)
                ab_cnt[ab] += cnt
                ab_flex_cnt[ab][fc] += cnt
                meaning_freq[("FLEX", fc)] += cnt

        self.e1_def_flex: dict[str, int] = {
            ab: ctr.most_common(1)[0][0] for ab, ctr in ab_flex_cnt.items()
        }
        # Interleave 10 FLEX classes + 12 top FUNC words by frequency into Bank A (22 slots);
        # remaining 19 FUNC words into Bank B (19 slots). ZERO NONE slot!
        func_top12 = list(FUNC_ALL_31[:12])
        func_next19 = list(FUNC_ALL_31[12:])
        bank_a_items = [("FLEX", i) for i in range(10)] + [("FUNC", fw) for fw in func_top12]
        bank_a_items.sort(key=lambda it: (-meaning_freq[it], it[0], str(it[1])))
        assert len(bank_a_items) == 22

        self.e1_meaning2bs: dict[tuple[str, object], tuple[int, int]] = {}
        self.e1_bs2meaning: dict[tuple[int, int], tuple[str, object]] = {}
        for slot, it in enumerate(bank_a_items):
            self.e1_meaning2bs[it] = (0, slot)
            self.e1_bs2meaning[(0, slot)] = it
        for slot, fw in enumerate(func_next19):
            self.e1_meaning2bs[("FUNC", fw)] = (1, slot)
            self.e1_bs2meaning[(1, slot)] = ("FUNC", fw)

        by_c: dict[int, list[str]] = {0: [], 1: [], 2: ["__SOLO_FW__"], 3: []}
        for idx, (st, _) in enumerate(ab_cnt.most_common()):
            bgo = self.base.abbr_stem_cls.get(st, w15.lat_class_matched(st))
            by_c[self._assign_c_for_bgo(bgo, idx)].append(st)

        banks = w20.build_tail_governed_core_banks_v2(self.b_by_fol, {c: len(by_c[c]) for c in range(4)})
        self.e1_s2m: dict[str, str] = {}
        self.e1_m2s: dict[str, str] = {}
        self.e1_m2c: dict[str, int] = {}
        self.e1_m2bgo: dict[str, str] = {}
        for c in range(4):
            for st, m in zip(by_c[c], banks[c]):
                self.e1_s2m[st] = m
                self.e1_m2s[m] = st
                self.e1_m2c[m] = c
                self.e1_m2bgo[m] = w18.m_bgo_class(m)

    # --- Enc2: FUNC_PLUS_FLEX_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin) ---
    def _build_enc2_func_plus_flex_lossless(self) -> None:
        by_st: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        st_tok: collections.Counter[str] = collections.Counter()
        suf_tok: collections.Counter[str] = collections.Counter()
        fw_tok: collections.Counter[str] = collections.Counter()
        for w, cnt in self.base.lat_counts_105k.items():
            if w in FUNC_SET_31:
                fw_tok[w] += cnt
            else:
                st, suf = w20.split_latin_morph_lossless(w)
                by_st[st][suf] += cnt
                st_tok[st] += cnt
                suf_tok[suf] += cnt

        # Partition any rare stem with >10 distinct exact suffixes into sub-stems (max 10 sufs each)
        # so every sub-stem fits losslessly inside the 10 FLEX slots of Bank A!
        self.e2_word2stkey: dict[str, tuple[str, str]] = {}
        stkey_sufs: dict[str, list[str]] = {}
        stkey_tok: dict[str, int] = {}
        self.e2_def_suf: dict[str, str] = {}
        for st, ctr in by_st.items():
            sufs_s = [s for s, _ in sorted(ctr.items(), key=lambda kv: (-kv[1], kv[0]))]
            for bi in range(0, len(sufs_s), 10):
                grp = sufs_s[bi : bi + 10]
                sk = st if bi == 0 else f"{st}#{bi // 10}"
                stkey_sufs[sk] = grp
                stkey_tok[sk] = sum(ctr[s] for s in grp)
                self.e2_def_suf[sk] = grp[0]
                for s in grp:
                    self.e2_word2stkey[st + s] = (sk, s)

        # Interleave 10 FLEX rank-slots + 12 top FUNC words in Bank A (22 slots)
        func_top12 = list(FUNC_ALL_31[:12])
        func_next19 = list(FUNC_ALL_31[12:])
        suf_rank = {s: i for i, (s, _) in enumerate(suf_tok.most_common())}
        # Estimate total token weight of each of the 10 flex buckets
        flex_w = [0] * 10
        for s, c in suf_tok.items():
            flex_w[suf_rank[s] % 10] += c
        bank_a_items = [("FLEX", i) for i in range(10)] + [("FUNC", fw) for fw in func_top12]
        bank_a_items.sort(
            key=lambda it: (-(flex_w[it[1]] if it[0] == "FLEX" else fw_tok[it[1]]), it[0], str(it[1]))
        )
        self.e2_flex_slot_pos: list[int] = [i for i, it in enumerate(bank_a_items) if it[0] == "FLEX"]
        self.e2_func2bs: dict[str, tuple[int, int]] = {}
        self.e2_bs2kind: dict[tuple[int, int], tuple[str, object]] = {}
        for pos, it in enumerate(bank_a_items):
            self.e2_bs2kind[(0, pos)] = it
            if it[0] == "FUNC":
                self.e2_func2bs[str(it[1])] = (0, pos)
        for pos, fw in enumerate(func_next19):
            self.e2_func2bs[fw] = (1, pos)
            self.e2_bs2kind[(1, pos)] = ("FUNC", fw)

        # Assign unique tail-governed M cores to all sub-stems + __SOLO_FW__
        stkeys_sorted = sorted(stkey_sufs.keys(), key=lambda k: (-stkey_tok[k], k))
        by_c: dict[int, list[str]] = {0: [], 1: [], 2: ["__SOLO_FW__"], 3: []}
        for idx, sk in enumerate(stkeys_sorted):
            raw_st = sk.split("#", 1)[0]
            bgo = w15.lat_class_matched(raw_st + stkey_sufs[sk][0])
            by_c[self._assign_c_for_bgo(bgo, idx)].append(sk)

        banks = w20.build_tail_governed_core_banks_v2(self.b_by_fol, {c: len(by_c[c]) for c in range(4)})
        self.e2_sk2m: dict[str, str] = {}
        self.e2_m2sk: dict[str, str] = {}
        self.e2_m2c: dict[str, int] = {}
        self.e2_m2bgo: dict[str, str] = {}
        self.e2_sk_suf2slot: dict[tuple[str, str], int] = {}
        self.e2_m_slot2suf: dict[tuple[str, int], str] = {}
        for c in range(4):
            for sk, m in zip(by_c[c], banks[c]):
                self.e2_sk2m[sk] = m
                self.e2_m2sk[m] = sk
                self.e2_m2c[m] = c
                self.e2_m2bgo[m] = w18.m_bgo_class(m)
                if sk == "__SOLO_FW__":
                    continue
                used: set[int] = set()
                for suf in stkey_sufs[sk]:
                    pref = suf_rank[suf] % 10
                    bkt = pref if pref not in used else next(k for k in range(10) if k not in used)
                    used.add(bkt)
                    pos = self.e2_flex_slot_pos[bkt]
                    self.e2_sk_suf2slot[(sk, suf)] = pos
                    self.e2_m_slot2suf[(m, pos)] = suf

    # --- Enc3: SMOOTH_FP_DRIFT_E_ABBREV_RT (LOSSY_ABBREV_BOUND + ~25% smooth f/p allographs) ---
    def _build_enc3_smooth_fp_drift_abbrev(self) -> None:
        ab_cnt: collections.Counter[str] = collections.Counter()
        ab_flex_cnt: dict[str, collections.Counter[int]] = collections.defaultdict(collections.Counter)
        meaning_freq: collections.Counter[tuple[str, object]] = collections.Counter()
        for w, cnt in self.base.lat_counts_105k.items():
            if w in FUNC_SET_31:
                meaning_freq[("FUNC", w)] += cnt
            else:
                ab = self.abbr_of_w[w]
                fc = lat_flex_cls8(w)
                ab_cnt[ab] += cnt
                ab_flex_cnt[ab][fc] += cnt
                meaning_freq[("FLEX", fc)] += cnt

        self.e3_def_flex: dict[str, int] = {
            ab: ctr.most_common(1)[0][0] for ab, ctr in ab_flex_cnt.items()
        }
        # Reserve 2 globally shared f-half vs p-half allograph pairs across ALL C0..C3:
        #   Pair 0: ("FLEX", 7) [nominal other, ~15% of tokens] -> ('y', 'aiin')
        #   Pair 1: ("FLEX", 6) [verbal other,  ~11% of tokens] -> ('ey', 'ar')
        # Combined drift-active fraction is ~25-26% of output tokens!
        # Remaining 18 endings in Bank A encode 6 FLEX classes (0..5) + 12 top FUNC words (= 18);
        # Bank B encodes remaining 19 FUNC words. 100% collision-free, read() needs NO w_para!
        self.e3_drift_pairs: dict[tuple[str, object], tuple[str, str]] = {
            ("FLEX", 7): ("y", "aiin"),
            ("FLEX", 6): ("ey", "ar"),
        }
        reserved_e = {"y", "aiin", "ey", "ar"}
        self.e3_p18_by_c: dict[int, tuple[str, ...]] = {
            c: tuple(e for e in self.p22_by_c[c] if e not in reserved_e)
            for c in range(4)
        }
        for c in range(4):
            assert len(self.e3_p18_by_c[c]) == 18

        func_top12 = list(FUNC_ALL_31[:12])
        func_next19 = list(FUNC_ALL_31[12:])
        bank_a_static = [("FLEX", i) for i in range(6)] + [("FUNC", fw) for fw in func_top12]
        bank_a_static.sort(key=lambda it: (-meaning_freq[it], it[0], str(it[1])))
        assert len(bank_a_static) == 18

        self.e3_static_meaning2bs: dict[tuple[str, object], tuple[int, int]] = {}
        self.e3_static_bs2meaning: dict[tuple[int, int], tuple[str, object]] = {}
        for slot, it in enumerate(bank_a_static):
            self.e3_static_meaning2bs[it] = (0, slot)
            self.e3_static_bs2meaning[(0, slot)] = it
        for slot, fw in enumerate(func_next19):
            self.e3_static_meaning2bs[("FUNC", fw)] = (1, slot)
            self.e3_static_bs2meaning[(1, slot)] = ("FUNC", fw)

        self.e3_drift_e2meaning: dict[str, tuple[str, object]] = {}
        for it, (ef, ep) in self.e3_drift_pairs.items():
            self.e3_drift_e2meaning[ef] = it
            self.e3_drift_e2meaning[ep] = it

        # Reuse exact same stem-to-M assignment as Enc1 (same abbreviated stems, 0 homophones)
        self.e3_s2m = self.e1_s2m
        self.e3_m2s = self.e1_m2s
        self.e3_m2c = self.e1_m2c
        self.e3_m2bgo = self.e1_m2bgo

    # --- Encode / Decode Enc1 ---
    def _to_items_enc1(self, raw_line: list[str]) -> list[tuple[str, object]]:
        return [
            ("FW", w) if w in FUNC_SET_31 else ("CW", (self.abbr_of_w[w], lat_flex_cls10(w)))
            for w in raw_line
        ]

    def enc1_para(self, triple_lines: list[list[tuple[str, str, object]]], c_bits: list[int], seed: int) -> tuple[list[list[str]], int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln in triple_lines:
            row: list[str] = []
            l1_prev = "START"
            for st, ekind, eval_ in ln:
                m = self.e1_s2m[st]
                c = self.e1_m2c[m]
                cls = self.e1_m2bgo[m]
                bank, slot = self.e1_meaning2bs[(ekind, eval_)]
                en = self.p22_by_c[c][slot]
                allowed_p = P_BANK_A if bank == 0 else P_BANK_B
                pr = self._choose_clean_p(m, en, l1_prev, rng, allow_qo=(cls == "G"), allowed_p=allowed_p)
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
        return out, ci

    def dec1_para(self, para_lines: list[list[str]]) -> tuple[list[list[tuple[str, str, object]]], list[int]]:
        out: list[list[tuple[str, str, object]]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[tuple[str, str, object]] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                bank = 0 if pr in P_BANK_A else 1
                c = self.e1_m2c[m]
                slot = self.p22_by_c[c].index(en)
                ekind, eval_ = self.e1_bs2meaning[(bank, slot)]
                row.append((self.e1_m2s[m], ekind, eval_))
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

    # --- Encode / Decode Enc2 (100% LOSSLESS raw 15th-c Latin) ---
    def _to_items_enc2(self, raw_line: list[str]) -> list[tuple[str, object]]:
        return [
            ("FW", w) if w in FUNC_SET_31 else ("CW", self.e2_word2stkey[w])
            for w in raw_line
        ]

    def _from_items_enc2(self, items: list[tuple[str, object]]) -> list[str]:
        out: list[str] = []
        for kind, payload in items:
            if kind == "FW":
                out.append(str(payload))
            else:
                sk, suf = payload
                out.append(str(sk).split("#", 1)[0] + str(suf))
        return out

    def enc2_para(self, triple_lines: list[list[tuple[str, str, object]]], c_bits: list[int], seed: int) -> tuple[list[list[str]], int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln in triple_lines:
            row: list[str] = []
            l1_prev = "START"
            for sk, ekind, eval_ in ln:
                m = self.e2_sk2m[sk]
                c = self.e2_m2c[m]
                cls = self.e2_m2bgo[m]
                if ekind == "FUNC":
                    bank, slot = self.e2_func2bs[str(eval_)]
                else:
                    bank = 0
                    slot = self.e2_sk_suf2slot[(sk, str(eval_))]
                en = self.p22_by_c[c][slot]
                allowed_p = P_BANK_A if bank == 0 else P_BANK_B
                pr = self._choose_clean_p(m, en, l1_prev, rng, allow_qo=(cls == "G"), allowed_p=allowed_p)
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
        return out, ci

    def dec2_para(self, para_lines: list[list[str]]) -> tuple[list[list[tuple[str, str, object]]], list[int]]:
        out: list[list[tuple[str, str, object]]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[tuple[str, str, object]] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                bank = 0 if pr in P_BANK_A else 1
                c = self.e2_m2c[m]
                slot = self.p22_by_c[c].index(en)
                sk = self.e2_m2sk[m]
                kind_tag, payload = self.e2_bs2kind[(bank, slot)]
                if kind_tag == "FUNC":
                    row.append((sk, "FUNC", payload))
                else:
                    row.append((sk, "FLEX", self.e2_m_slot2suf[(m, slot)]))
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

    # --- Encode / Decode Enc3 (SMOOTH_FP_DRIFT_E_ABBREV_RT) ---
    def _to_items_enc3(self, raw_line: list[str]) -> list[tuple[str, object]]:
        return [
            ("FW", w) if w in FUNC_SET_31 else ("CW", (self.abbr_of_w[w], lat_flex_cls8(w)))
            for w in raw_line
        ]

    def enc3_para(
        self,
        triple_lines: list[list[tuple[str, str, object]]],
        c_bits: list[int],
        w_para: float,
        seed: int,
    ) -> tuple[list[list[str]], int, int, int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        n_drift = 0
        n_content = 0
        for ln in triple_lines:
            row: list[str] = []
            l1_prev = "START"
            for st, ekind, eval_ in ln:
                m = self.e3_s2m[st]
                c = self.e3_m2c[m]
                cls = self.e3_m2bgo[m]
                key = (ekind, eval_)
                n_content += 1
                if key in self.e3_drift_pairs:
                    ef, ep = self.e3_drift_pairs[key]
                    en = ef if rng.random() < w_para else ep
                    allowed_p = P_BANK_A
                    n_drift += 1
                else:
                    bank, slot = self.e3_static_meaning2bs[key]
                    if bank == 0:
                        en = self.e3_p18_by_c[c][slot]
                        allowed_p = P_BANK_A
                    else:
                        en = self.p22_by_c[c][slot]
                        allowed_p = P_BANK_B
                pr = self._choose_clean_p(m, en, l1_prev, rng, allow_qo=(cls == "G"), allowed_p=allowed_p)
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
        return out, ci, n_drift, n_content

    def dec3_para(self, para_lines: list[list[str]]) -> tuple[list[list[tuple[str, str, object]]], list[int]]:
        """
        100% deterministic decoder — requires ZERO knowledge of w_para!
        """
        out: list[list[tuple[str, str, object]]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[tuple[str, str, object]] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                bank = 0 if pr in P_BANK_A else 1
                c = self.e3_m2c[m]
                if bank == 0 and en in self.e3_drift_e2meaning:
                    ekind, eval_ = self.e3_drift_e2meaning[en]
                elif bank == 0:
                    slot = self.e3_p18_by_c[c].index(en)
                    ekind, eval_ = self.e3_static_bs2meaning[(0, slot)]
                else:
                    slot = self.p22_by_c[c].index(en)
                    ekind, eval_ = self.e3_static_bs2meaning[(1, slot)]
                row.append((self.e3_m2s[m], ekind, eval_))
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

        # Enc1: FUNC_PLUS_FLEX_ABBREV_RT
        ok1, s1 = 0, []
        abs1 = tot1 = 0
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            items_in = [self._to_items_enc1(ln) for ln in rp]
            tr_raw = [absorb_enclitic_line(ln, self.e1_def_flex) for ln in items_in]
            tot1 += sum(len(ln) for ln in items_in)
            abs1 += sum(1 for ln in tr_raw for st, ek, _ in ln if st != "__SOLO_FW__" and ek == "FUNC")
            cbs = self._make_cbits(SEED + 100 + i, n_tok + 10, p_one=0.14)
            ct_u, used_u = self.enc1_para(tr_raw, cbs, SEED + 200 + i)
            if i == 0:
                s1 = [tok for ln in ct_u for tok in ln]
            for ln in ct_u:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E1: {tok}"
            dp_u, dcb_u = self.dec1_para(ct_u)
            rec_items = [expand_enclitic_line(ln, self.e1_def_flex) for ln in dp_u]
            tr_bg = self._reorder_triples_para(tr_raw, self.e1_s2m, self.e1_m2bgo, SEED + 300 + i)
            ct_bg, used_bg = self.enc1_para(tr_bg, cbs, SEED + 400 + i)
            dp_bg, dcb_bg = self.dec1_para(ct_bg)
            if rec_items == items_in and dcb_u == cbs[:used_u] and dp_bg == tr_bg and dcb_bg == cbs[:used_bg]:
                ok1 += 1
        assert ok1 == n_msg
        print(
            f"  {'FUNC_PLUS_FLEX_ABBREV_RT':<30}: {ok1}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND; absorbed={100*abs1/tot1:.1f}%] | sample={s1[:7]}"
        )

        # Enc2: FUNC_PLUS_FLEX_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin!)
        ok2, s2 = 0, []
        abs2 = tot2 = 0
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            items_in = [self._to_items_enc2(ln) for ln in rp]
            tr_raw = [absorb_enclitic_line(ln, self.e2_def_suf) for ln in items_in]
            tot2 += sum(len(ln) for ln in items_in)
            abs2 += sum(1 for ln in tr_raw for st, ek, _ in ln if st != "__SOLO_FW__" and ek == "FUNC")
            cbs = self._make_cbits(SEED + 500 + i, n_tok + 10, p_one=0.14)
            ct_u, used_u = self.enc2_para(tr_raw, cbs, SEED + 600 + i)
            if i == 0:
                s2 = [tok for ln in ct_u for tok in ln]
            for ln in ct_u:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E2: {tok}"
            dp_u, dcb_u = self.dec2_para(ct_u)
            rec_rp = [self._from_items_enc2(expand_enclitic_line(ln, self.e2_def_suf)) for ln in dp_u]
            tr_bg = self._reorder_triples_para(tr_raw, self.e2_sk2m, self.e2_m2bgo, SEED + 700 + i)
            ct_bg, used_bg = self.enc2_para(tr_bg, cbs, SEED + 800 + i)
            dp_bg, dcb_bg = self.dec2_para(ct_bg)
            if rec_rp == rp and dcb_u == cbs[:used_u] and dp_bg == tr_bg and dcb_bg == cbs[:used_bg]:
                ok2 += 1
        assert ok2 == n_msg
        print(
            f"  {'FUNC_PLUS_FLEX_LOSSLESS_RT':<30}: {ok2}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[100% LOSSLESS raw Latin; absorbed={100*abs2/tot2:.1f}%] | sample={s2[:7]}"
        )

        # Enc3: SMOOTH_FP_DRIFT_E_ABBREV_RT (varying w_para across [0.05..0.95], read() knows NO w_para!)
        ok3, s3 = 0, []
        nd3 = nc3 = 0
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            items_in = [self._to_items_enc3(ln) for ln in rp]
            tr_raw = [absorb_enclitic_line(ln, self.e3_def_flex) for ln in items_in]
            cbs = self._make_cbits(SEED + 900 + i, n_tok + 10, p_one=0.14)
            wp = 0.05 + 0.90 * ((i % 20) / 19.0)
            ct_u, used_u, nd, nc = self.enc3_para(tr_raw, cbs, wp, SEED + 1000 + i)
            nd3 += nd
            nc3 += nc
            if i == 0:
                s3 = [tok for ln in ct_u for tok in ln]
            for ln in ct_u:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E3: {tok}"
            dp_u, dcb_u = self.dec3_para(ct_u)
            rec_items = [expand_enclitic_line(ln, self.e3_def_flex) for ln in dp_u]
            tr_bg = self._reorder_triples_para(tr_raw, self.e3_s2m, self.e3_m2bgo, SEED + 1100 + i)
            ct_bg, used_bg, _, _ = self.enc3_para(tr_bg, cbs, wp, SEED + 1200 + i)
            dp_bg, dcb_bg = self.dec3_para(ct_bg)
            if rec_items == items_in and dcb_u == cbs[:used_u] and dp_bg == tr_bg and dcb_bg == cbs[:used_bg]:
                ok3 += 1
        assert ok3 == n_msg
        print(
            f"  {'SMOOTH_FP_DRIFT_E_ABBREV_RT':<30}: {ok3}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND; smooth f/p drift active={100*nd3/max(1,nc3):.1f}% content tok, read() w-free] | sample={s3[:7]}"
        )

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, object]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "FUNC_PLUS_FLEX_ABBREV_RT": {},
            "FUNC_PLUS_FLEX_LOSSLESS_RT": {},
            "SMOOTH_FP_DRIFT_E_ABBREV_RT": {},
        }
        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        tot_nd3 = tot_nc3 = 0
        for fol in sorted(self.b_by_fol.keys(), key=fol_codic_key):
            f1, f2, f3 = [], [], []
            for pi in range(len(self.b_by_fol[fol])):
                rp = self.lat_prose_scaled[fol][pi]

                # Enc1
                it1 = [self._to_items_enc1(ln) for ln in rp]
                tr1 = [absorb_enclitic_line(ln, self.e1_def_flex) for ln in it1]
                bg1 = self._reorder_triples_para(tr1, self.e1_s2m, self.e1_m2bgo, sc1 + 50000)
                cb1 = self._make_cbits(sc1 + 70000, sum(len(ln) for ln in bg1) + 10, p_one=0.14)
                c1, _ = self.enc1_para(bg1, cb1, sc1)
                f1.append(c1)

                # Enc2
                it2 = [self._to_items_enc2(ln) for ln in rp]
                tr2 = [absorb_enclitic_line(ln, self.e2_def_suf) for ln in it2]
                bg2 = self._reorder_triples_para(tr2, self.e2_sk2m, self.e2_m2bgo, sc2 + 50000)
                cb2 = self._make_cbits(sc2 + 70000, sum(len(ln) for ln in bg2) + 10, p_one=0.14)
                c2, _ = self.enc2_para(bg2, cb2, sc2)
                f2.append(c2)

                # Enc3 (smooth continuous codicological + paragraph AR(1) w_para)
                it3 = [self._to_items_enc3(ln) for ln in rp]
                tr3 = [absorb_enclitic_line(ln, self.e3_def_flex) for ln in it3]
                bg3 = self._reorder_triples_para(tr3, self.e3_s2m, self.e3_m2bgo, sc3 + 50000)
                cb3 = self._make_cbits(sc3 + 70000, sum(len(ln) for ln in bg3) + 10, p_one=0.14)
                wp = self.w_para_map[(fol, pi)]
                c3, _, nd, nc = self.enc3_para(bg3, cb3, wp, sc3)
                tot_nd3 += nd
                tot_nc3 += nc
                f3.append(c3)

                sc1 += 1
                sc2 += 1
                sc3 += 1

            corps["FUNC_PLUS_FLEX_ABBREV_RT"][fol] = f1
            corps["FUNC_PLUS_FLEX_LOSSLESS_RT"][fol] = f2
            corps["SMOOTH_FP_DRIFT_E_ABBREV_RT"][fol] = f3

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
            st_d: dict[str, object] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_cores": len(all_ms),
                "bare_P_pct": round(bare_pct, 1),
                "clitic_pct": round(clit_pct, 1),
                "B/G/O": f"{100.0*cnt_b['B']/tot:.1f}/{100.0*cnt_b['G']/tot:.1f}/{100.0*cnt_b['O']/tot:.1f}",
                "AA_pct": round(aa_p, 2),
                "ABA_pct": round(aba_p, 2),
            }
            if nm == "SMOOTH_FP_DRIFT_E_ABBREV_RT":
                st_d["drift_active_pct_all"] = round(100.0 * tot_nd3 / max(1, len(all_ws)), 1)
                st_d["drift_active_pct_content"] = round(100.0 * tot_nd3 / max(1, tot_nc3), 1)
            stats[nm] = st_d
        return corps, stats


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W21: E|DIFF_M PCA & CODICOLOGICAL DRIFT + NON-NONE FUNC_PLUS_FLEX & 25% SMOOTH f/p DRIFT ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    reglue_zl, _ = w16.apply_reglue_counterfactual(b_zl, "REGLUE_LRS")
    reglue_it, _ = w16.apply_reglue_counterfactual(b_it, "REGLUE_LRS")

    pmaps_zl = w19.build_paradigm_maps(b_zl, min_freq=20)
    pmaps_it = w19.build_paradigm_maps(b_it, min_freq=20)
    pmaps_rg_zl = w19.build_paradigm_maps(reglue_zl, min_freq=20)
    pmaps_rg_it = w19.build_paradigm_maps(reglue_it, min_freq=20)

    # ==================================================================================
    # PART 1: PCA/SVD, f57v f/p BRIDGE, CODICOLOGICAL FOLIO & PARA AUTOCORRELATION
    # ==================================================================================
    run_part1(
        b_zl, meta_zl, b_it, meta_it, reglue_zl, reglue_it,
        pmaps_zl, pmaps_it, pmaps_rg_zl, pmaps_rg_it,
    )
    print(f"  [Part 1 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 REVERSIBLE (200/200 RT, ZERO SAT, ZERO HOMOPHONES) NON-NONE WHEELS
    # ==================================================================================
    lab = W21NonNoneFuncPlusFlexLab(b_zl, meta_zl, lat_by_tr, lat_prose)
    print(
        f"\nPart 2 Tail-Governed Banks (0 homophones, 0 CLITIC overlap, ZERO NONE-slot):\n"
        f"  Enc1 abbrev M={len(lab.e1_m2bgo)} (10 FLEX + 31 FUNC) | "
        f"Enc2 lossless morph M={len(lab.e2_m2bgo)} (lossless FLEX + 31 FUNC) | "
        f"Enc3 smooth f/p drift M={len(lab.e3_m2bgo)} (2 shared f/p pairs + 6 FLEX + 31 FUNC)",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in ("FUNC_PLUS_FLEX_ABBREV_RT", "FUNC_PLUS_FLEX_LOSSLESS_RT", "SMOOTH_FP_DRIFT_E_ABBREV_RT"):
        print(f"  Generated {nm:<30}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("FUNC_PLUS_FLEX_ABBREV_RT", syn_models["FUNC_PLUS_FLEX_ABBREV_RT"], meta_zl),
        ("FUNC_PLUS_FLEX_LOSSLESS_RT", syn_models["FUNC_PLUS_FLEX_LOSSLESS_RT"], meta_zl),
        ("SMOOTH_FP_DRIFT_E_ABBREV_RT", syn_models["SMOOTH_FP_DRIFT_E_ABBREV_RT"], meta_zl),
    )

    def canon_b_split(w: str) -> tuple[str, str]:
        _, m, e = w9.canon_pme_split(w, "CANON_A")
        return m, e

    print("\n=== SCORECARD 0: I(M;E), I(tail;E), N_eff(E|M) & S1..S6 E|SAME_M / E|DIFF_M (+ S1>WFOL, S1..S4>WSEC) ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        w18.analyze_em_decomposition(corp, cname)
        w18.analyze_per_stem_distribution(w18.extract_stem_end_pairs_voynich(corp, False), cname)
        pm_c = pmaps_zl if cname == "REAL_CURRIER_B_ZL" else (pmaps_it if cname == "REAL_CURRIER_B_IT" else w19.build_paradigm_maps(corp, min_freq=20))
        elad = w20.compute_generic_e_ladder(
            corp, meta, canon_b_split, pm_c["stem_to_c"][4], pm_c["end_to_c"][4],
            body_only=True, n_null=50, seed=SEED + 2000 + ci * 13,
        )
        obs = elad["obs"]
        sm_s = "->".join(f"{obs['SAME_M'][i]:4.1f}" for i in range(6))
        dm_s = "->".join(f"{obs['DIFF_M_ANY'][i]:4.1f}" for i in range(6))
        dc_s = "->".join(f"{obs['DIFF_M_SAME_C'][i]:4.1f}" for i in range(6))
        print(
            f"    -> {cname:<30} E|SAME_M={sm_s}% | E|DIFF_M={dm_s}% (S1-S6={obs['DIFF_M_ANY'][0]-obs['DIFF_M_ANY'][5]:+.2f}pp) "
            f"| S1>WFOL={elad['g_s1_wfol_dm']:+.2f}pp(z={elad['z_wfol_s1_dm']:+.1f},p={elad['p_wfol_s1_dm']}/50) "
            f"| S1/S2/S4>WSEC z={elad['z_wsec_s1_dm']:+.1f}/{elad['z_wsec_s2_dm']:+.1f}/{elad['z_wsec_s4_dm']:+.1f}",
            flush=True,
        )
        print(f"       E|DIFF_M_SC={dc_s}%", flush=True)
    print(f"  [Scorecard 0 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 1: 13 SCALAR WALLS, CRYPTANALYTIC & RAW/CENTERED BG_r(L1..L6) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        res_s = w12.compute_part1a_quick_metrics(corp, cname, n_perm_9w=3)
        for mode in ("strict", "broad"):
            w2c = w14.build_bg_map(corp, mode)
            bg = w15.eval_lag16_with_shuffle_null(corp, w2c, body_only=True, compressed_bg=False, n_rep=25, seed=SEED + 800)
            raw_s = ",".join(f"{bg[k]['r_raw']:+.3f}" for k in LAGS)
            cen_s = ",".join(f"{bg[k]['net_cen']:+.3f}" for k in LAGS)
            print(f"    -> {cname:<30} [{mode.upper():6s}] BG_raw(1..6)={raw_s} | BG_netCen(1..6)={cen_s}")
        grad_b = w15.positional_bg_gradient(corp, w14.build_bg_map(corp, "broad"))
        grad_s = "/".join(f"{x:.1f}%" for x in grad_b)
        print(
            f"    -> {cname:<30} | dH(P|M-1)={res_s['dh_pm']:+5.1f}mb | AA={res_s['aa']:.2f}% ABA={res_s['aba']:.2f}% | "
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
        w12.dissect_v4_keep_lag3_active_avoidance(corp, meta, cname, n_perm=100, seed=SEED + 900 + ci)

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
