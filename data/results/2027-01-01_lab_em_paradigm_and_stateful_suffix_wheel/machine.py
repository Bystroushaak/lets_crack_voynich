#!/usr/bin/env python3
"""
W18:
  - Part 1: Forensic anatomy of E|M in real Currier B (ZL & IT, raw B and REGLUE_LRS(B),
    plus clean anchors f66r & f85r1, and direct f57v wheel test):
      1.1 Hierarchical decomposition of I(M;E) = I(cls;E) + I(M;E|cls) across {B,G,O},
          head(M), and (head(M),tail(M)); per-stem N_eff(M), |supp(E|M)|, H(E|M), top-2/top-3
          coverage for freq>=10/20/50 vs authentic 15th-c Latin and HUNG_JOKAI; paradigm
          sharing via pairwise cosine similarity of p(E|M), SVD spectrum, spherical k-means
          clusters (K=2..4), and clean-anchor (f66r, f85r1) audit.
      1.2 6-level spatial scale ladder S1..S6 for P(E1=E2 | same M) on ZL & IT (BODY_ONLY,
          ALL M and V4_KEEP M) with 100x paired nulls (GLOBAL_E|M, WITHIN_SEC_E|M,
          WITHIN_FOL_E|M) + BALNEO vs STARS and H2 vs H3 breakdowns.
      1.3 Direct f57v drawn-wheel test (corrected R1:8=3.075 deg & R4:7=2.000 deg) against
          200x WIDTH_PRESERVED_DEALT + 200x KIND_STRATIFIED_DEALT + PLANT_WHEEL_SECTOR
          calibration: (F1) co-stem ending pair angular proximity, (F2) paradigm Rayleigh R
          & quadrant MI, (F3) stem-paradigm cosine similarity within +-30/+-45 deg.
  - Part 2: 3 strictly reversible (200/200 RT, ZERO SAT, ZERO core homophones, 0% CANON_A leak)
    shared-paradigm stateful/rotated-E Latin wheels evaluated on the complete 19-metric scorecard:
      1. STATEFUL_E_SPLIT_ABBREV_RT (LOSSY_ABBREV_BOUND on raw Latin; 1:1 M for ~1,750 abbr
         stems + shared class paradigm K=4 rotated by q_t = (q_{t-1} + step(E_{t-1})) mod 4
         + 2-bit Latin inflection + E-only independent clitic + calibrated B<->G).
      2. CROSS_WORD_ROT_E_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin; 1:1 M per productive
         stem + shared 22-end class paradigm with cross-word W_rot=4 suffix-disc rotation
         q_t = (q_{t-1} + step(E_{t-1})) mod 4 + E-only independent clitic + calibrated B<->G).
      3. PAYLOAD_2CH_PME_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin; compact ~845 B-sized M
         alphabet encoding abbreviated stem bucket + collision disambiguation & inflection
         losslessly encoded in L1-seam-ordered P + rotated shared-paradigm E + E-clitic + BG).
"""

from __future__ import annotations

import collections
import importlib.util
import json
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

SEED = 20270101 + 1818
LAGS = (1, 2, 3, 4, 5, 6)
CLITIC_SET = w17.CLITIC_SET
CLITIC_BY_FE = w17.CLITIC_BY_FE

# Deterministic non-zero suffix-disc step per ending (mod 4: odd/coprime steps keep full period)
STEP_BY_END: dict[str, int] = {
    e: (1 if (i % 3 != 0) else 3)
    for i, e in enumerate(w9.CANON_ENDS_STR)
}


def is_canon_a_clean(tok: str) -> bool:
    if not tok:
        return False
    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
    return pr + m + en == w9.unpack_bench_state(tok)


def m_bgo_class(m: str) -> str:
    """
    Pure function of core M (so I(M;E) = I(cls(M);E) + I(M;E|cls(M)) holds identically).
    Matches broad B/G/O taxonomy: Bench (contains ch/sh without gallows or bench-headed),
    Gallows (contains k/t/p/f), Other (neither).
    """
    has_g = any(c in m for c in "ktpf")
    has_b = ("ch" in m) or ("sh" in m)
    if has_b and not has_g:
        return "B"
    if has_g:
        return "G"
    return "O"


def m_tail_canon(m: str) -> str:
    if not m:
        return "<EMPTY>"
    toks = w9.tokenize_canon(m)
    return toks[-1] if toks else m[-1]


def entropy_bits(counts: collections.Counter) -> float:
    n = sum(counts.values())
    if n <= 0:
        return 0.0
    return -sum((c / n) * math.log2(c / n) for c in counts.values() if c > 0)


def cond_entropy_bits(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n <= 0:
        return 0.0
    by_x: dict[object, collections.Counter] = collections.defaultdict(collections.Counter)
    for x, y in pairs:
        by_x[x][y] += 1
    return sum((sum(cnt.values()) / n) * entropy_bits(cnt) for cnt in by_x.values())


def quantile_iqr(xs: list[float]) -> tuple[float, float, float]:
    if not xs:
        return 0.0, 0.0, 0.0
    arr = np.sort(np.asarray(xs, dtype=np.float64))
    return (
        float(np.percentile(arr, 50)),
        float(np.percentile(arr, 25)),
        float(np.percentile(arr, 75)),
    )


# ======================================================================================
# PART 1.1: FORENSIC H(E|M) DECOMPOSITION, PER-STEM N_eff & PARADIGM SHARING
# ======================================================================================

def extract_stem_end_pairs_voynich(
    corp: dict[str, list[list[list[str]]]],
    collapse_e: bool = False,
) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for ps in corp.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    _, m, e = w9.canon_pme_split(w, "CANON_A")
                    if collapse_e:
                        m = re.sub(r"e+", "e", m)
                    out.append((m, e))
    return out


def analyze_em_decomposition(
    corp: dict[str, list[list[list[str]]]],
    label: str,
) -> dict[str, object]:
    pairs = extract_stem_end_pairs_voynich(corp, collapse_e=False)
    pairs_c = extract_stem_end_pairs_voynich(corp, collapse_e=True)
    n = len(pairs)
    ec = collections.Counter(e for _, e in pairs)
    h_e = entropy_bits(ec)
    h_e_m = cond_entropy_bits(pairs)
    i_me = (h_e - h_e_m) * 1000.0
    h_e_mc = cond_entropy_bits(pairs_c)
    i_mce = (h_e - h_e_mc) * 1000.0

    # Chain-rule decompositions: I(M;E) = I(Z(M);E) + I(M;E|Z(M))
    h_e_cls = cond_entropy_bits([(m_bgo_class(m), e) for m, e in pairs])
    i_cls = (h_e - h_e_cls) * 1000.0
    i_m_given_cls = (h_e_cls - h_e_m) * 1000.0

    h_e_hd = cond_entropy_bits([(w9.core_head_canon(m), e) for m, e in pairs])
    i_hd = (h_e - h_e_hd) * 1000.0
    i_m_given_hd = (h_e_hd - h_e_m) * 1000.0

    h_e_tl = cond_entropy_bits([(m_tail_canon(m), e) for m, e in pairs])
    i_tl = (h_e - h_e_tl) * 1000.0
    i_m_given_tl = (h_e_tl - h_e_m) * 1000.0

    h_e_ht = cond_entropy_bits([((w9.core_head_canon(m), m_tail_canon(m)), e) for m, e in pairs])
    i_ht = (h_e - h_e_ht) * 1000.0
    i_m_given_ht = (h_e_ht - h_e_m) * 1000.0

    assert abs((i_cls + i_m_given_cls) - i_me) < 0.05
    assert abs((i_hd + i_m_given_hd) - i_me) < 0.05

    print(
        f"  {label:<18} | N={n:5d} H(E)={h_e:.3f}b H(E|M)={h_e_m:.3f}b I(M;E)={i_me:6.1f}mb (Mc:{i_mce:6.1f}mb)\n"
        f"    -> BGO cls  : I(cls;E)={i_cls:5.1f}mb ({100*i_cls/max(1e-9,i_me):4.1f}%) + I(M;E|cls)={i_m_given_cls:6.1f}mb\n"
        f"    -> head(M)  : I(hd;E) ={i_hd:5.1f}mb ({100*i_hd/max(1e-9,i_me):4.1f}%) + I(M;E|hd) ={i_m_given_hd:6.1f}mb\n"
        f"    -> tail(M)  : I(tl;E) ={i_tl:5.1f}mb ({100*i_tl/max(1e-9,i_me):4.1f}%) + I(M;E|tl) ={i_m_given_tl:6.1f}mb\n"
        f"    -> (hd,tl)  : I(ht;E) ={i_ht:5.1f}mb ({100*i_ht/max(1e-9,i_me):4.1f}%) + I(M;E|ht) ={i_m_given_ht:6.1f}mb"
    )
    return {
        "n": n,
        "h_e": h_e,
        "h_e_m": h_e_m,
        "i_me": i_me,
        "i_mce": i_mce,
        "i_cls": i_cls,
        "i_m_given_cls": i_m_given_cls,
        "i_hd": i_hd,
        "i_m_given_hd": i_m_given_hd,
        "i_tl": i_tl,
        "i_m_given_tl": i_m_given_tl,
        "i_ht": i_ht,
        "i_m_given_ht": i_m_given_ht,
    }


def analyze_per_stem_distribution(
    pairs: list[tuple[str, str]],
    label: str,
) -> dict[int, dict[str, float]]:
    n_tot = len(pairs)
    by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for m, e in pairs:
        by_m[m][e] += 1

    res: dict[int, dict[str, float]] = {}
    for thr in (10, 20, 50):
        neffs, supps, hs, t1s, t2s, t3s = [], [], [], [], [], []
        tok_cov = 0
        for m, ec in by_m.items():
            cnt = sum(ec.values())
            if cnt < thr:
                continue
            tok_cov += cnt
            ps = sorted((c / cnt for c in ec.values()), reverse=True)
            neff = 1.0 / sum(p * p for p in ps)
            neffs.append(neff)
            supps.append(float(len(ps)))
            hs.append(entropy_bits(ec))
            t1s.append(ps[0])
            t2s.append(sum(ps[:2]))
            t3s.append(sum(ps[:3]))
        nm, n25, n75 = quantile_iqr(neffs)
        sm, s25, s75 = quantile_iqr(supps)
        hm, h25, h75 = quantile_iqr(hs)
        p2m, p2_25, p2_75 = quantile_iqr(t2s)
        p3m, p3_25, p3_75 = quantile_iqr(t3s)
        p1m, _, _ = quantile_iqr(t1s)
        print(
            f"  {label:<16} freq>={thr:<2d} | stems={len(neffs):3d} ({100*tok_cov/max(1,n_tot):4.1f}% tok) | "
            f"N_eff={nm:.2f} [{n25:.2f}..{n75:.2f}] | supp={sm:4.1f} [{s25:.1f}..{s75:.1f}] | "
            f"H={hm:.2f}b [{h25:.2f}..{h75:.2f}] | top1={100*p1m:4.1f}% top2={100*p2m:4.1f}% [{100*p2_25:.0f}..{100*p2_75:.0f}] "
            f"top3={100*p3m:4.1f}%"
        )
        res[thr] = {
            "n_stems": float(len(neffs)),
            "tok_pct": 100.0 * tok_cov / max(1, n_tot),
            "neff_med": nm,
            "neff_q25": n25,
            "neff_q75": n75,
            "supp_med": sm,
            "h_med": hm,
            "top2_med": 100.0 * p2m,
            "top3_med": 100.0 * p3m,
        }
    return res


def spherical_kmeans(X_unit: np.ndarray, k: int, n_init: int = 20, seed: int = SEED) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed + k * 97)
    n, d = X_unit.shape
    best_obj = -1e18
    best_labels = np.zeros(n, dtype=np.int64)
    best_cent = np.zeros((k, d), dtype=np.float64)
    for _ in range(n_init):
        idx = rng.choice(n, size=k, replace=False)
        C = X_unit[idx].copy()
        for _it in range(30):
            sims = X_unit @ C.T
            labels = np.argmax(sims, axis=1)
            new_C = np.zeros_like(C)
            for j in range(k):
                mask = labels == j
                if np.any(mask):
                    v = X_unit[mask].sum(axis=0)
                    nv = np.linalg.norm(v)
                    new_C[j] = v / nv if nv > 1e-12 else C[j]
                else:
                    new_C[j] = X_unit[int(rng.integers(0, n))]
            if np.allclose(new_C, C, atol=1e-6):
                C = new_C
                break
            C = new_C
        obj = float(np.sum(np.max(X_unit @ C.T, axis=1)))
        if obj > best_obj:
            best_obj = obj
            best_labels = labels.copy()
            best_cent = C.copy()
    return best_labels, best_cent


def analyze_paradigm_sharing(
    corp: dict[str, list[list[list[str]]]],
    label: str,
    min_freq: int = 20,
) -> dict[str, object]:
    pairs = extract_stem_end_pairs_voynich(corp, collapse_e=False)
    by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for m, e in pairs:
        by_m[m][e] += 1

    ends = list(w9.CANON_ENDS_STR)
    e2i = {e: i for i, e in enumerate(ends)}
    stems = sorted(
        (m for m, ec in by_m.items() if sum(ec.values()) >= min_freq),
        key=lambda m: (-sum(by_m[m].values()), m),
    )
    P = np.zeros((len(stems), len(ends)), dtype=np.float64)
    wts = np.zeros(len(stems), dtype=np.float64)
    for i, m in enumerate(stems):
        tot = sum(by_m[m].values())
        wts[i] = float(tot)
        for e, c in by_m[m].items():
            if e in e2i:
                P[i, e2i[e]] = c / tot
    norms = np.linalg.norm(P, axis=1, keepdims=True)
    U = P / np.maximum(norms, 1e-12)
    cos_mat = U @ U.T
    cls_list = [m_bgo_class(m) for m in stems]

    all_c, same_c, diff_c = [], [], []
    by_pair_cls: dict[tuple[str, str], list[float]] = collections.defaultdict(list)
    ns = len(stems)
    for i in range(ns):
        for j in range(i + 1, ns):
            v = float(cos_mat[i, j])
            all_c.append(v)
            ca, cb = cls_list[i], cls_list[j]
            key = (ca, cb) if ca <= cb else (cb, ca)
            by_pair_cls[key].append(v)
            if ca == cb:
                same_c.append(v)
            else:
                diff_c.append(v)

    # SVD of P(E|M)
    _, svals, _ = np.linalg.svd(P, full_matrices=False)
    e_cum = np.cumsum(svals ** 2) / max(1e-12, float(np.sum(svals ** 2)))
    print(f"\n  --- Paradigm sharing ({label}, freq>={min_freq}, n_stems={ns}) ---")
    print(
        f"    Pairwise cos(p(E|M1), p(E|M2)): ALL med={quantile_iqr(all_c)[0]:.3f} mean={statistics.fmean(all_c):.3f} | "
        f"SAME_BGO mean={statistics.fmean(same_c):.3f} vs DIFF_BGO mean={statistics.fmean(diff_c):.3f}"
    )
    cls_str = ", ".join(
        f"{a}-{b}:{statistics.fmean(vs):.3f}(n={len(vs)})"
        for (a, b), vs in sorted(by_pair_cls.items())
    )
    print(f"    By BGO pair: {cls_str}")
    print(
        f"    SVD P(E|M) energy cumsum (top 1..5): "
        + ", ".join(f"r{k}={100*e_cum[k-1]:.1f}%" for k in range(1, min(6, len(e_cum) + 1)))
    )

    k_clusters: dict[int, dict[str, object]] = {}
    for k in (2, 3, 4):
        labels, cents = spherical_kmeans(U, k, n_init=25, seed=SEED)
        intra, inter = [], []
        for i in range(ns):
            for j in range(i + 1, ns):
                if labels[i] == labels[j]:
                    intra.append(float(cos_mat[i, j]))
                else:
                    inter.append(float(cos_mat[i, j]))
        # Weighted average ending profile per cluster
        cl_info = []
        for j in range(k):
            idxs = [i for i in range(ns) if labels[i] == j]
            tok_sum = sum(int(wts[i]) for i in idxs)
            prof = np.zeros(len(ends), dtype=np.float64)
            for i in idxs:
                prof += wts[i] * P[i]
            prof /= max(1e-12, float(prof.sum()))
            top_e = sorted(
                ((prof[ei], ends[ei]) for ei in range(len(ends))),
                reverse=True,
            )[:5]
            top_m = [stems[i] for i in idxs[:6]]
            bgo_cnt = collections.Counter(cls_list[i] for i in idxs)
            cl_info.append({
                "cid": j,
                "n_stems": len(idxs),
                "tok_sum": tok_sum,
                "bgo": dict(bgo_cnt),
                "top_e": [(e, round(100 * p, 1)) for p, e in top_e],
                "top_m": top_m,
                "prof": prof,
            })
        cl_info.sort(key=lambda x: -int(x["tok_sum"]))
        print(
            f"    K={k} spherical k-means: intra_cos={statistics.fmean(intra):.3f} vs inter_cos={statistics.fmean(inter):.3f} "
            f"(gap={statistics.fmean(intra)-statistics.fmean(inter):+.3f})"
        )
        if k == 3 or k == 4:
            for ci, inf in enumerate(cl_info):
                es_s = " ".join(f"{e}:{p:.0f}%" for e, p in inf["top_e"][:4])
                print(
                    f"      C{ci} (stems={inf['n_stems']:2d}, tok={inf['tok_sum']:5d}, BGO={inf['bgo']}): "
                    f"[{es_s}] | ex M={inf['top_m'][:6]}"
                )
        k_clusters[k] = {
            "intra": statistics.fmean(intra),
            "inter": statistics.fmean(inter),
            "clusters": cl_info,
            "stems": stems,
            "labels": labels,
            "P": P,
        }

    # Build ending -> dominant cluster map (for K=3 and K=4) + co-stem ending pair weights
    co_end: dict[tuple[str, str], float] = collections.defaultdict(float)
    for m, ec in by_m.items():
        tot = sum(ec.values())
        if tot < 5:
            continue
        items = list(ec.items())
        for a in range(len(items)):
            ea, ca = items[a]
            for b in range(a + 1, len(items)):
                eb, cb = items[b]
                key = (ea, eb) if ea < eb else (eb, ea)
                co_end[key] += tot * (ca / tot) * (cb / tot)

    stem_prof_map = {stems[i]: P[i] for i in range(ns)}
    return {
        "stems": stems,
        "ends": ends,
        "P": P,
        "U": U,
        "stem_prof_map": stem_prof_map,
        "k_clusters": k_clusters,
        "co_end": dict(co_end),
        "all_cos_mean": statistics.fmean(all_c),
        "same_bgo_cos": statistics.fmean(same_c),
        "diff_bgo_cos": statistics.fmean(diff_c),
        "svd_cum": [float(x) for x in e_cum[:6]],
    }


def audit_paradigms_on_clean_anchors(paradigm_info: dict[str, object]) -> None:
    print("\n  --- Clean Anchors Paradigm Audit (f66r & f85r1) ---")
    k3 = paradigm_info["k_clusters"][3]["clusters"]
    ends = paradigm_info["ends"]
    end_to_c3: dict[str, int] = {}
    for ei, e in enumerate(ends):
        best_c = max(range(len(k3)), key=lambda ci: float(k3[ci]["prof"][ei]))
        end_to_c3[e] = best_c

    for page in ("f66r", "f85r1"):
        lines = harness.load_clean(page, min_words=3)
        by_m: dict[str, list[tuple[str, str, str]]] = collections.defaultdict(list)
        c3_cnt: collections.Counter[int] = collections.Counter()
        n_w = 0
        for cl in lines:
            for raw_w in cl.words:
                for w in [x for x in raw_w.split(",") if x]:
                    n_w += 1
                    _, m, e = w9.canon_pme_split(w, "CANON_A")
                    c3_cnt[end_to_c3.get(e, -1)] += 1
                    by_m[m].append((cl.locus, w, e))
        multi = sorted(
            ((len(v), len({e for _, _, e in v}), m, v) for m, v in by_m.items() if len(v) >= 4),
            reverse=True,
        )
        ex_str = []
        for cnt, ne, m, vs in multi[:6]:
            ec = collections.Counter(e for _, _, e in vs).most_common(4)
            c_dist = collections.Counter(end_to_c3.get(e, -1) for _, _, e in vs)
            dom_c, dom_n = c_dist.most_common(1)[0]
            loci = ",".join(sorted({lc for lc, _, _ in vs})[:3])
            ex_str.append(
                f"M='{m}'({cnt}x, {ne}E, C{dom_c}:{dom_n}/{cnt}): "
                + "/".join(f"-{e}:{c}" for e, c in ec)
                + f" [{loci}]"
            )
        print(f"    {page} (n={n_w}, K3_mix={dict(sorted(c3_cnt.items()))}):")
        for s in ex_str:
            print(f"      {s}")


# ======================================================================================
# PART 1.2: 6-LEVEL SPATIAL SCALE LADDER S1..S6 FOR P(E1=E2 | SAME M) + 100x NULLS
# ======================================================================================

def compute_same_e_given_m_ladder(
    by_fol: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    keep_m: set[str] | None = None,
    body_only: bool = True,
    n_null: int = 100,
    seed: int = SEED,
    label: str = "",
) -> dict[str, dict[str, float]]:
    """
    Computes exact P(E1 == E2 | M1 == M2) across all 6 spatial levels:
      S1 Same-Para LAG>=3, S2 Same-Fol Diff-Para, S3 Same-Leaf r/v,
      S4 Same-Bifolio Diff-Leaf, S5 Diff-Bif Same-Sec, S6 Diff-Sec
    plus 100x paired nulls:
      (A) GLOBAL_E|M     (shuffle E within each M globally -> tests total spatial memory)
      (B) WITHIN_SEC_E|M (shuffle E within (M, section) -> tests local memory beyond section)
      (C) WITHIN_FOL_E|M (shuffle E within (M, folio) -> tests S1 within-para vs S2 same-fol)
    """
    # Extract flat token table: (m, e, fol, para_uid, leaf, bif, sec, pos_in_para)
    recs: list[tuple[str, str, str, int, str, str, str, int]] = []
    para_uid = 0
    for fol in sorted(by_fol):
        fm = meta[fol]
        raw_ps = by_fol[fol]
        ps = [p[1:] for p in raw_ps if len(p) > 1] if body_only else raw_ps
        for p in ps:
            if not p:
                continue
            ws = [w for ln in p for w in ln]
            for pos, w in enumerate(ws):
                _, m, e = w9.canon_pme_split(w, "CANON_A")
                if keep_m is not None and m not in keep_m:
                    continue
                recs.append((m, e, fol, para_uid, fm["leaf"], fm["bifolio"], fm["section"], pos))
            para_uid += 1

    # Pre-index by M and build compact integer IDs for O(N) vectorized NumPy bincount
    m_vocab = sorted({r[0] for r in recs})
    e_vocab = sorted({r[1] for r in recs})
    m2i = {m: i for i, m in enumerate(m_vocab)}
    e2i = {e: i for i, e in enumerate(e_vocab)}
    n_e = max(1, len(e_vocab))

    by_m_idx: dict[int, list[int]] = collections.defaultdict(list)
    for idx, r in enumerate(recs):
        by_m_idx[m2i[r[0]]].append(idx)

    # Precompute static S1 LAG>=3 index pairs (NumPy arrays)
    s1_ia_list: list[int] = []
    s1_ib_list: list[int] = []
    for mi, idxs in by_m_idx.items():
        if len(idxs) < 2:
            continue
        by_p: dict[int, list[tuple[int, int]]] = collections.defaultdict(list)
        for idx in idxs:
            by_p[recs[idx][3]].append((recs[idx][7], idx))
        for items in by_p.values():
            if len(items) < 2:
                continue
            for a in range(len(items)):
                pa, ia = items[a]
                for b in range(a + 1, len(items)):
                    pb, ib = items[b]
                    if abs(pb - pa) >= 3:
                        s1_ia_list.append(ia)
                        s1_ib_list.append(ib)
    s1_ia = np.asarray(s1_ia_list, dtype=np.int64)
    s1_ib = np.asarray(s1_ib_list, dtype=np.int64)
    s1_tot = int(len(s1_ia))

    def compact_group_ids(keys: list[tuple]) -> tuple[np.ndarray, int]:
        k2i: dict[tuple, int] = {}
        arr = np.empty(len(keys), dtype=np.int64)
        for idx, k in enumerate(keys):
            v = k2i.get(k)
            if v is None:
                v = len(k2i)
                k2i[k] = v
            arr[idx] = v
        cnt = np.bincount(arr)
        tot_pairs = int(np.sum(cnt * (cnt - 1) // 2))
        return arr * n_e, tot_pairs

    gm_p, tot_p = compact_group_ids([(r[0], r[3]) for r in recs])
    gm_f, tot_f = compact_group_ids([(r[0], r[2]) for r in recs])
    gm_l, tot_l = compact_group_ids([(r[0], r[4]) for r in recs])
    gm_b, tot_b = compact_group_ids([(r[0], r[5]) for r in recs])
    gm_s, tot_s = compact_group_ids([(r[0], r[6]) for r in recs])
    gm_a, tot_a = compact_group_ids([(r[0],) for r in recs])

    denom_map = {
        "S1_SamePara_LAG3": s1_tot,
        "S2_SameFol_DiffPara": tot_f - tot_p,
        "S3_SameLeaf_rv": tot_l - tot_f,
        "S4_SameBif_DiffLeaf": tot_b - tot_l,
        "S5_DiffBif_SameSec": tot_s - tot_b,
        "S6_DiffSec": tot_a - tot_s,
    }
    lvls = list(denom_map.keys())

    def c2_hits(gm_scaled: np.ndarray, e_arr: np.ndarray) -> int:
        if len(e_arr) < 2:
            return 0
        cnt = np.bincount(gm_scaled + e_arr)
        return int(np.sum(cnt * (cnt - 1) // 2))

    def eval_e_array(e_arr: np.ndarray) -> dict[str, tuple[int, int]]:
        s1_hit = int(np.sum(e_arr[s1_ia] == e_arr[s1_ib])) if s1_tot > 0 else 0
        hp = c2_hits(gm_p, e_arr)
        hf = c2_hits(gm_f, e_arr)
        hl = c2_hits(gm_l, e_arr)
        hb = c2_hits(gm_b, e_arr)
        hs = c2_hits(gm_s, e_arr)
        ha = c2_hits(gm_a, e_arr)
        return {
            "S1_SamePara_LAG3": (s1_hit, denom_map["S1_SamePara_LAG3"]),
            "S2_SameFol_DiffPara": (hf - hp, denom_map["S2_SameFol_DiffPara"]),
            "S3_SameLeaf_rv": (hl - hf, denom_map["S3_SameLeaf_rv"]),
            "S4_SameBif_DiffLeaf": (hb - hl, denom_map["S4_SameBif_DiffLeaf"]),
            "S5_DiffBif_SameSec": (hs - hb, denom_map["S5_DiffBif_SameSec"]),
            "S6_DiffSec": (ha - hs, denom_map["S6_DiffSec"]),
        }

    base_e = np.asarray([e2i[r[1]] for r in recs], dtype=np.int64)
    obs = eval_e_array(base_e)

    # Precompute shuffle index buckets for Null A (global M), Null B (M, sec), Null C (M, fol)
    grp_glob = [np.asarray(idxs, dtype=np.int64) for idxs in by_m_idx.values() if len(idxs) >= 2]
    by_ms: dict[tuple[str, str], list[int]] = collections.defaultdict(list)
    by_mf: dict[tuple[str, str], list[int]] = collections.defaultdict(list)
    for idx, r in enumerate(recs):
        by_ms[(r[0], r[6])].append(idx)
        by_mf[(r[0], r[2])].append(idx)
    grp_sec = [np.asarray(idxs, dtype=np.int64) for idxs in by_ms.values() if len(idxs) >= 2]
    grp_fol = [np.asarray(idxs, dtype=np.int64) for idxs in by_mf.values() if len(idxs) >= 2]

    def run_null(groups: list[np.ndarray], rseed: int) -> dict[str, list[float]]:
        rng = np.random.default_rng(rseed)
        dist = {lv: [] for lv in lvls}
        for _ in range(n_null):
            sh_e = base_e.copy()
            for idxs in groups:
                sh_e[idxs] = rng.permutation(sh_e[idxs])
            st = eval_e_array(sh_e)
            for lv in lvls:
                h, t = st[lv]
                dist[lv].append(100.0 * h / max(1, t))
        return dist

    null_glob = run_null(grp_glob, seed + 11)
    null_sec = run_null(grp_sec, seed + 22)
    null_fol = run_null(grp_fol, seed + 33)

    print(f"\n  --- Spatial Ladder S1..S6 for P(E1==E2 | same M) [{label}, {n_null}x nulls] ---")
    print(
        f"    {'Level':<20} | {'N_pairs':>8} | {'Obs%':>6} | "
        f"{'Null_GLOB (z, p)':>22} | {'Null_WSEC (z, p)':>22} | {'Null_WFOL (z, p)':>22}"
    )
    print("    " + "-" * 108)
    out: dict[str, dict[str, float]] = {}
    for lv in lvls:
        h, t = obs[lv]
        if t == 0:
            continue
        op = 100.0 * h / t

        def fmt_n(xs: list[float]) -> tuple[str, float, float]:
            mu = statistics.fmean(xs)
            sd = statistics.stdev(xs) if len(xs) > 1 else 1e-9
            z = (op - mu) / max(1e-9, sd)
            p_hi = sum(1 for x in xs if x >= op)
            return f"{mu:5.2f}% (z={z:+5.1f},p={p_hi:3d})", mu, z

        s_g, mu_g, z_g = fmt_n(null_glob[lv])
        s_s, mu_s, z_s = fmt_n(null_sec[lv])
        s_f, mu_f, z_f = fmt_n(null_fol[lv])
        print(f"    {lv:<20} | {t:8d} | {op:5.2f}% | {s_g:>22} | {s_s:>22} | {s_f:>22}")
        out[lv] = {
            "n_pairs": float(t),
            "obs_pct": op,
            "glob_mu": mu_g,
            "glob_z": z_g,
            "wsec_mu": mu_s,
            "wsec_z": z_s,
            "wfol_mu": mu_f,
            "wfol_z": z_f,
        }
    return out


# ======================================================================================
# PART 1.3: DIRECT f57v WHEEL TEST (WIDTH_PRESERVED_DEALT + KIND_STRATIFIED_DEALT, 200x)
# ======================================================================================

def load_corrected_f57v_rings() -> tuple[dict[int, list[dict]], list[float]]:
    d = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    qdeg = list(d["quarters_deg"])
    rings: dict[int, list[dict]] = {}
    for r_str in ("1", "2", "3", "4"):
        r_int = int(r_str)
        items = []
        for it in d["rings"][r_str]:
            rec = dict(it)
            st = float(rec["start"])
            en = float(rec["end"])
            span = (en - st) % 360.0
            if span <= 0.1:
                span = 360.0 / len(d["rings"][r_str])
            rec["span"] = span
            rec["mid"] = (st + 0.5 * span) % 360.0
            items.append(rec)
        rings[r_int] = items
    return rings, qdeg


def deal_ring_preserve_width(ring_items: list[dict], rng: random.Random) -> list[dict]:
    order = list(range(len(ring_items)))
    rng.shuffle(order)
    tot_span = sum(float(it["span"]) for it in ring_items)
    scale = 360.0 / max(1e-9, tot_span)
    cur = rng.uniform(0.0, 360.0)
    out = []
    for idx in order:
        it = ring_items[idx]
        w_sp = float(it["span"]) * scale
        rec = dict(it)
        rec["start"] = cur % 360.0
        rec["end"] = (cur + w_sp) % 360.0
        rec["mid"] = (cur + 0.5 * w_sp) % 360.0
        out.append(rec)
        cur += w_sp
    return out


def deal_ring_kind_stratified(ring_items: list[dict], rng: random.Random) -> list[dict]:
    by_kind: dict[str, list[int]] = collections.defaultdict(list)
    for i, it in enumerate(ring_items):
        by_kind[str(it["kind"])].append(i)
    out = [dict(it) for it in ring_items]
    for idxs in by_kind.values():
        vals = [
            (ring_items[i]["text"], ring_items[i].get("unwritten_in_b", False))
            for i in idxs
        ]
        rng.shuffle(vals)
        for i, (t, unw) in zip(idxs, vals):
            out[i]["text"] = t
            out[i]["unwritten_in_b"] = unw
    return out


def circ_dist_deg(a: float, b: float) -> float:
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def angle_quadrant(ang: float, qdeg: list[float]) -> int:
    # Quarters sorted cyclically from qdeg[0] = 308.55
    rel = (ang - qdeg[0]) % 360.0
    bounds = [((q - qdeg[0]) % 360.0) for q in qdeg] + [360.0]
    for qi in range(4):
        if bounds[qi] <= rel < bounds[qi + 1]:
            return qi
    return 3


def run_f57v_paradigm_alignment_test(
    paradigm_info: dict[str, object],
    n_null: int = 200,
    seed: int = SEED,
) -> dict[str, object]:
    print(f"\n=== PART 1.3: DIRECT f57v SECTOR / ANGULAR TEST FOR E|M PARADIGMS ({n_null}x WIDTH & KIND DEALT) ===")
    rings, qdeg = load_corrected_f57v_rings()
    k3 = paradigm_info["k_clusters"][3]["clusters"]
    ends = paradigm_info["ends"]
    co_end: dict[tuple[str, str], float] = paradigm_info["co_end"]
    stem_prof_map: dict[str, np.ndarray] = paradigm_info["stem_prof_map"]

    end_to_c3: dict[str, int] = {}
    for ei, e in enumerate(ends):
        end_to_c3[e] = max(range(len(k3)), key=lambda ci: float(k3[ci]["prof"][ei]))

    def item_parse(it: dict) -> tuple[str, str, int | None]:
        txt = str(it["text"])
        if it.get("unwritten_in_b", False) or "@" in txt or "v" in txt or "x" in txt:
            return "", "", None
        _, m, e = w9.canon_pme_split(txt, "CANON_A")
        if e not in end_to_c3:
            return m, "", None
        return m, e, end_to_c3[e]

    def eval_ring_set(items: list[dict]) -> dict[str, float]:
        parsed = [(float(it["mid"]), *item_parse(it)) for it in items]
        valid = [(ang, m, e, c3) for ang, m, e, c3 in parsed if e != "" and c3 is not None]
        # F1: co-stem ending pair weighted mean angular distance (e1 != e2)
        num_d = 0.0
        den_w = 0.0
        for i in range(len(valid)):
            ai, _, ei, _ = valid[i]
            for j in range(i + 1, len(valid)):
                aj, _, ej, _ = valid[j]
                if ei == ej:
                    continue
                key = (ei, ej) if ei < ej else (ej, ei)
                w = co_end.get(key, 0.0)
                if w > 0.0:
                    num_d += w * circ_dist_deg(ai, aj)
                    den_w += w
        f1_dist = num_d / max(1e-9, den_w)

        # F2a: Weighted Rayleigh R_bar across K=3 paradigm clusters
        by_c: dict[int, list[float]] = collections.defaultdict(list)
        q_pairs: list[tuple[int, int]] = []
        for ang, _, _, c3 in valid:
            assert c3 is not None
            by_c[c3].append(math.radians(ang))
            q_pairs.append((c3, angle_quadrant(ang, qdeg)))
        r_num = 0.0
        r_den = 0
        for angs in by_c.values():
            if len(angs) >= 2:
                cx = sum(math.cos(a) for a in angs)
                sy = sum(math.sin(a) for a in angs)
                r_num += math.hypot(cx, sy)
                r_den += len(angs)
        f2_rayleigh = r_num / max(1, r_den)
        f2_qmi = 1000.0 * w9.mi_bits(q_pairs) if len(q_pairs) >= 6 else 0.0

        # F3: Mean cosine similarity of p(E|M) for stems within +-45 deg on wheel
        m_items = [(ang, stem_prof_map[m]) for ang, m, _, _ in valid if m in stem_prof_map]
        cos_near: list[float] = []
        for i in range(len(m_items)):
            ai, pi = m_items[i]
            ni = float(np.linalg.norm(pi))
            if ni < 1e-12:
                continue
            for j in range(i + 1, len(m_items)):
                aj, pj = m_items[j]
                if circ_dist_deg(ai, aj) <= 45.0:
                    nj = float(np.linalg.norm(pj))
                    if nj > 1e-12:
                        cos_near.append(float(np.dot(pi, pj) / (ni * nj)))
        f3_cos45 = statistics.fmean(cos_near) if cos_near else 0.0
        return {
            "n_valid": float(len(valid)),
            "f1_dist": f1_dist,
            "f2_rayleigh": f2_rayleigh,
            "f2_qmi": f2_qmi,
            "f3_cos45": f3_cos45,
        }

    # Build PLANT_WHEEL_SECTOR calibration control: group R1+R3+R4 items by K=3 paradigm into contiguous sectors
    def build_plant_rings(src_rings: dict[int, list[dict]]) -> dict[int, list[dict]]:
        planted: dict[int, list[dict]] = {}
        for r in (1, 3, 4):
            its = list(src_rings[r])
            # Sort items by paradigm cluster C0, C1, C2, None preserving each item's physical span
            its.sort(key=lambda it: (item_parse(it)[2] if item_parse(it)[2] is not None else 9, str(it["text"])))
            tot_sp = sum(float(it["span"]) for it in its)
            sc = 360.0 / max(1e-9, tot_sp)
            cur = 308.55
            out = []
            for it in its:
                rec = dict(it)
                w_sp = float(it["span"]) * sc
                rec["start"] = cur % 360.0
                rec["end"] = (cur + w_sp) % 360.0
                rec["mid"] = (cur + 0.5 * w_sp) % 360.0
                out.append(rec)
                cur += w_sp
            planted[r] = out
        return planted

    plant_rings = build_plant_rings(rings)

    ring_sets = (
        ("R1", (1,), rings),
        ("R3", (3,), rings),
        ("R4", (4,), rings),
        ("R1+R3", (1, 3), rings),
        ("R1+R3+R4", (1, 3, 4), rings),
        ("PLANT_SECTOR(R1+R3+R4)", (1, 3, 4), plant_rings),
    )

    # Audit exact valid items on R1/R3/R4 so F1/F2 signal is 100% transparent
    for r in (1, 3, 4):
        v_its = [
            f"{it['text']}@{it['mid']:.0f}d(-{item_parse(it)[1]}/C{item_parse(it)[2]})"
            for it in rings[r]
            if item_parse(it)[1] != "" and item_parse(it)[2] is not None
        ]
        print(f"    Ring {r} valid items ({len(v_its)}): " + ", ".join(v_its[:12]) + (" ..." if len(v_its) > 12 else ""))

    summary: dict[str, object] = {}
    for name, rids, rsrc in ring_sets:
        comb_items = [it for r in rids for it in rsrc[r]]
        obs = eval_ring_set(comb_items)
        print(
            f"  [{name:<22}] n_valid={int(obs['n_valid']):2d} | "
            f"F1_coEndDist={obs['f1_dist']:5.1f}deg (lower=closer) | "
            f"F2_Rayleigh={obs['f2_rayleigh']:.3f} Q_MI={obs['f2_qmi']:5.1f}mb | "
            f"F3_cos45={obs['f3_cos45']:.3f}"
        )
        rng = random.Random(seed + sum(rids) * 31 + (1000 if name.startswith("PLANT") else 0))
        for nname, dfn in (
            ("WIDTH_PRESERVED_DEALT", deal_ring_preserve_width),
            ("KIND_STRATIFIED_DEALT", deal_ring_kind_stratified),
        ):
            d_f1, d_r, d_q, d_c = [], [], [], []
            for _ in range(n_null):
                di = [it for r in rids for it in dfn(rsrc[r], rng)]
                st = eval_ring_set(di)
                d_f1.append(st["f1_dist"])
                d_r.append(st["f2_rayleigh"])
                d_q.append(st["f2_qmi"])
                d_c.append(st["f3_cos45"])

            def zp(val: float, xs: list[float], lower_is_better: bool = False) -> str:
                mu = statistics.fmean(xs)
                sd = statistics.stdev(xs) if len(xs) > 1 else 1e-9
                z = ((mu - val) if lower_is_better else (val - mu)) / max(1e-9, sd)
                p = sum(1 for x in xs if (x <= val if lower_is_better else x >= val))
                return f"null={mu:.3f} z={z:+4.1f} p={p:3d}/{len(xs)}"

            print(
                f"    vs {nname:<21}: F1({zp(obs['f1_dist'], d_f1, True)}) | "
                f"R({zp(obs['f2_rayleigh'], d_r)}) | QMI({zp(obs['f2_qmi'], d_q)}) | "
                f"cos45({zp(obs['f3_cos45'], d_c)})"
            )
            if name == "R1+R3+R4":
                summary[nname] = {
                    "obs": obs,
                    "f1_p": sum(1 for x in d_f1 if x <= obs["f1_dist"]),
                    "r_p": sum(1 for x in d_r if x >= obs["f2_rayleigh"]),
                    "q_p": sum(1 for x in d_q if x >= obs["f2_qmi"]),
                    "c_p": sum(1 for x in d_c if x >= obs["f3_cos45"]),
                }
    return summary


# ======================================================================================
# PART 2: 3 STRICTLY REVERSIBLE (200/200 RT, ZERO SAT, ZERO HOMOPHONES)
#         SHARED-PARADIGM STATEFUL/ROTATED-E WHEELS AGAINST COMPLETE 19-METRIC SCORECARD
# ======================================================================================

def latin_infl_2bit(w: str) -> int:
    """
    Deterministic 2-bit inflection class directly extracted from the authentic 15th-c Latin word
    (zero random bits: reflects real Latin case/number/verb ending distribution).
    """
    _, suf = w17.split_latin_productive(w)
    if suf in ("", "a", "ae", "e", "re"):
        return 0
    if suf in ("i", "is", "o", "or", "ur", "ibus", "onis", "ione"):
        return 1
    if suf in ("um", "am", "em", "orum", "arum", "emus", "imus", "amus"):
        return 2
    return 3


def build_clean_bgo_core_banks(
    b_by_fol: dict[str, list[list[list[str]]]],
    need_b: int,
    need_g: int,
    need_o: int,
) -> tuple[list[str], list[str], list[str]]:
    """
    Builds disjoint, 100% CANON_A-clean, CLITIC_SET-free core banks (B, G, O) of requested sizes,
    prioritizing real Currier B cores by frequency so >90% of running tokens use real B cores.
    """
    def safe_core(m: str) -> bool:
        if not m or re.search(r"(ch|sh)c([ktpf])h", m) or m[-1] in "eodai":
            return False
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
                if tok in CLITIC_SET:
                    return False
                if w9.canon_pme_split(tok, "CANON_A") != (pr, m, en):
                    return False
        return True

    m_counts: collections.Counter[str] = collections.Counter()
    for ps in b_by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    _, m, _ = w9.canon_pme_split(w, "CANON_A")
                    if m:
                        m_counts[m] += 1

    banks: dict[str, list[str]] = {"B": [], "G": [], "O": []}
    seen: set[str] = set()
    needs = {"B": need_b, "G": need_g, "O": need_o}

    for m, _ in m_counts.most_common():
        if m in seen:
            continue
        cls = m_bgo_class(m)
        if len(banks[cls]) < needs[cls] and safe_core(m):
            banks[cls].append(m)
            seen.add(m)

    # Expand deterministically with Voynich-like clean cores for rare stems
    # B: ch/sh + mid + ch/sh (no gallows)
    b_heads = ("ch", "sh")
    b_mids = ("e", "o", "ee", "eo", "a", "ol", "al", "or", "ar", "eeo", "eoe", "ch", "sh", "l", "r", "d", "s")
    b_tails = ("ch", "sh")
    for h in b_heads:
        for t in b_tails:
            for m1 in b_mids:
                if len(banks["B"]) >= need_b:
                    break
                c = h + m1 + t
                if c not in seen and m_bgo_class(c) == "B" and safe_core(c):
                    banks["B"].append(c)
                    seen.add(c)
            for m1 in b_mids:
                if len(banks["B"]) >= need_b:
                    break
                for m2 in b_mids:
                    if len(banks["B"]) >= need_b:
                        break
                    c = h + m1 + m2 + t
                    if c not in seen and m_bgo_class(c) == "B" and safe_core(c):
                        banks["B"].append(c)
                        seen.add(c)

    # G: k/t/p/f/ckh/cth + mids + k/t/p/f
    g_heads = ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh")
    g_mids = ("e", "o", "ee", "eo", "ke", "te", "ko", "to", "a", "ol", "al", "or", "ar", "ch", "sh", "k", "t", "l", "r", "d")
    g_tails = ("k", "t", "p", "f")
    for h in g_heads:
        for m1 in g_mids:
            if len(banks["G"]) >= need_g:
                break
            for t in g_tails:
                c = h + m1 + t
                if c not in seen and m_bgo_class(c) == "G" and safe_core(c):
                    banks["G"].append(c)
                    seen.add(c)
    for h in g_heads:
        for m1 in g_mids:
            if len(banks["G"]) >= need_g:
                break
            for m2 in g_mids:
                if len(banks["G"]) >= need_g:
                    break
                for t in g_tails:
                    if len(banks["G"]) >= need_g:
                        break
                    c = h + m1 + m2 + t
                    if c not in seen and m_bgo_class(c) == "G" and safe_core(c):
                        banks["G"].append(c)
                        seen.add(c)

    # O: no ch/sh/k/t/p/f; heads not in P_POOL_A prefixes? safe_core checks all P_POOL_A!
    # Notice P_POOL_A = ('', 'qo', 'o', 'y', 'd', 'l', 'r', 's'), so clean O cores cannot start with those!
    # Wait: real B Other cores start with 'q', 'a', 'e', 'i', 'c', 'm', 'n', or 'o' only if not split.
    # Let's generate clean O cores starting with 'a', 'e', 'i', 'c', 'm', 'n' + mids + ('l','r','s','n','m','c')!
    o_heads = ("a", "e", "c", "m", "n", "i")
    o_mids = ("o", "e", "a", "l", "r", "s", "d", "n", "m", "ee", "eo", "ol", "al", "or", "ar", "od", "ed", "ai")
    o_tails = ("c", "l", "r", "s", "n", "m")
    for h in o_heads:
        for m1 in o_mids:
            if len(banks["O"]) >= need_o:
                break
            for t in o_tails:
                c = h + m1 + t
                if c not in seen and m_bgo_class(c) == "O" and safe_core(c):
                    banks["O"].append(c)
                    seen.add(c)
    for h in o_heads:
        for m1 in o_mids:
            if len(banks["O"]) >= need_o:
                break
            for m2 in o_mids:
                if len(banks["O"]) >= need_o:
                    break
                for t in o_tails:
                    if len(banks["O"]) >= need_o:
                        break
                    c = h + m1 + m2 + t
                    if c not in seen and m_bgo_class(c) == "O" and safe_core(c):
                        banks["O"].append(c)
                        seen.add(c)

    assert len(banks["B"]) >= need_b, f"B bank short: {len(banks['B'])} < {need_b}"
    assert len(banks["G"]) >= need_g, f"G bank short: {len(banks['G'])} < {need_g}"
    assert len(banks["O"]) >= need_o, f"O bank short: {len(banks['O'])} < {need_o}"
    return banks["B"][:need_b], banks["G"][:need_g], banks["O"][:need_o]


class W18StatefulSuffixLab:
    """
    3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO core homophones, 0% CANON_A leak)
    shared-paradigm stateful/rotated-E encoders over authentic 15th-c Latin:
      1. STATEFUL_E_SPLIT_ABBREV_RT   (LOSSY_ABBREV_BOUND; 1:1 M for ~1,750 abbr stems +
                                       shared 4-end class paradigms rotated by q_t + 2-bit Latin infl)
      2. CROSS_WORD_ROT_E_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin; 1:1 M per productive stem +
                                       shared 22-end class paradigm with cross-word W_rot=4 rotation)
      3. PAYLOAD_2CH_PME_LOSSLESS_RT  (100% LOSSLESS raw 15th-c Latin; compact ~845 B-sized M +
                                       L1-seam-ordered P collision channel + rotated shared-paradigm E)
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

        # Build calibrated shared class paradigms matching B's H(E)~4.0b and I(M;E)~1500mb:
        # 8 distinct 4-ending primary paradigms covering B's full ending spectrum (22 endings total),
        # each extended deterministically to all 22 endings for lossless overflow in Enc2/Enc3.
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

        # 8 shared paradigms across B/G/O tuned to Currier B's empirical class profiles:
        # Bench prefers -edy/-ey/-y/-eey & -ol/-ar; Gallows prefers -edy/-aiin/-y/-ain/-eedy/-ar/-al;
        # Other prefers -aiin/-ol/-ar/-al/-or/-am/-r/-l/-in/-air/-s.
        # Overlap keeps H(E)~4.0b while keeping per-paradigm width K=4 -> H(E|M)~2.0-2.5b, I(M;E)~1400-1650mb!
        self.paradigms_4: dict[str, list[tuple[str, str, str, str]]] = {
            "B": [
                ("edy", "ey", "y", "eey"),
                ("edy", "dy", "ol", "ar"),
                ("ey", "eedy", "al", "or"),
            ],
            "G": [
                ("edy", "eedy", "y", "ey"),
                ("aiin", "ain", "ar", "al"),
                ("y", "dy", "eey", "ody"),
                ("ol", "or", "ar", "air"),
                ("in", "iin", "am", "r"),
            ],
            "O": [
                ("aiin", "ain", "al", "ar"),
                ("ol", "or", "l", "r"),
                ("am", "om", "m", "s"),
                ("in", "iin", "air", "y"),
            ],
        }
        self.paradigms_22: dict[tuple[str, int], tuple[str, ...]] = {}
        for cls, plist in self.paradigms_4.items():
            for pi, p4 in enumerate(plist):
                rest = [e for e in self.ranked_ends if e not in p4]
                self.paradigms_22[(cls, pi)] = tuple(list(p4) + rest)

        # Fit L1-seam P preference ordering for Enc3 (100% deterministic from l1_prev!)
        self._fit_p_seam_orders()

        # Default real-B cores per class for L1-seam P fallback on rare synthetic cores
        self.default_m_cls = {
            "B": self.base.bench_cores[0],
            "G": self.base.gallows_cores[0],
            "O": self.base.other_cores[0],
        }

        # Build clean B/G/O banks large enough for 1:1 M in Enc1 (abbr stems) and Enc2 (productive stems)
        self._build_enc1_stateful_abbrev()
        self._build_enc2_lossless_rot()
        self._build_enc3_lossless_2ch_pme()

    def _fit_p_seam_orders(self) -> None:
        # Count (l1_prev, P) in real B for deterministic seam-ordered prefix lookup
        p_given_l1: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        p_glob: collections.Counter[str] = collections.Counter()
        for ps in self.b_by_fol.values():
            for p in ps:
                for ln in p:
                    l1_prev = "START"
                    for w in ln:
                        pr, _, _ = w9.canon_pme_split(w, "CANON_A")
                        if pr in w9.P_POOL_A:
                            p_given_l1[l1_prev][pr] += 1
                            p_glob[pr] += 1
                        l1_prev = f"{w9.fine_end(w)}|{w12.bench_class(w)}"

        self.p_order_by_l1_g: dict[str, tuple[str, ...]] = {}
        self.p_order_by_l1_nog: dict[str, tuple[str, ...]] = {}
        all_p = list(w9.P_POOL_A)
        nog_p = [p for p in all_p if p != "qo"]

        def make_ord(pool: list[str], cnt: collections.Counter[str]) -> tuple[str, ...]:
            return tuple(sorted(pool, key=lambda pr: (-cnt.get(pr, 0), -p_glob.get(pr, 0), pr)))

        self.p_default_g = make_ord(all_p, p_glob)
        self.p_default_nog = make_ord(nog_p, p_glob)
        for k, cnt in p_given_l1.items():
            self.p_order_by_l1_g[k] = make_ord(all_p, cnt)
            self.p_order_by_l1_nog[k] = make_ord(nog_p, cnt)

    def _get_p_order(self, l1_prev: str, allow_qo: bool) -> tuple[str, ...]:
        if allow_qo:
            return self.p_order_by_l1_g.get(l1_prev, self.p_default_g)
        return self.p_order_by_l1_nog.get(l1_prev, self.p_default_nog)

    def _choose_clean_p(
        self,
        m: str,
        en: str,
        l1_prev: str,
        rng: random.Random,
        allow_qo: bool,
        cls: str = "G",
    ) -> str:
        m_lookup = m if m in self.base.p_logp_by_m else self.default_m_cls[cls]
        pr = self.base._choose_p_l1_seam(m_lookup, en, l1_prev, rng, allow_qo=allow_qo)
        tok = pr + m + en
        if tok in CLITIC_SET or not is_canon_a_clean(tok):
            return ""
        if w9.canon_pme_split(tok, "CANON_A") != (pr, m, en):
            return ""
        return pr

    def _build_enc1_stateful_abbrev(self) -> None:
        """
        Enc1: 1:1 clean M per abbreviated Latin stem (0 homophones, 0 slot packing!) +
        shared class paradigm (K=4). Paradigm index assigned evenly by frequency rank
        within each B/G/O class so H(E)~4.0b and I(M;E)~1450-1650mb.
        """
        by_cls: dict[str, list[str]] = {"B": [], "G": [], "O": []}
        for st, _ in self.base.abbr_counts_105k.most_common():
            by_cls[self.base.abbr_stem_cls[st]].append(st)

        # We also build productive stem banks at the same time in _build_enc2, so size here for Enc1 first
        b1, g1, o1 = build_clean_bgo_core_banks(
            self.b_by_fol,
            len(by_cls["B"]),
            len(by_cls["G"]),
            len(by_cls["O"]),
        )
        bmap = {"B": b1, "G": g1, "O": o1}
        self.e1_s2m: dict[str, str] = {}
        self.e1_m2s: dict[str, str] = {}
        self.e1_m2p: dict[str, tuple[str, str, str, str]] = {}
        self.e1_m2cls: dict[str, str] = {}

        for cls in ("B", "G", "O"):
            plist = self.paradigms_4[cls]
            np_ = len(plist)
            for idx, (st, m) in enumerate(zip(by_cls[cls], bmap[cls])):
                self.e1_s2m[st] = m
                self.e1_m2s[m] = st
                self.e1_m2cls[m] = cls
                self.e1_m2p[m] = plist[idx % np_]

        assert len(self.e1_s2m) == len(self.base.abbr_counts_105k)
        assert len(self.e1_m2s) == len(self.base.abbr_counts_105k)

        # Precompute 2-bit Latin inflection stream aligned 1:1 with abbr_prose_by_fol and abbrev_all_stream
        self.infl2_by_fol: dict[str, list[list[list[int]]]] = {}
        for fol in sorted(self.lat_prose_corp):
            fp = []
            for p in self.lat_prose_corp[fol]:
                fp.append([[latin_infl_2bit(w) for w in ln] for ln in p])
            self.infl2_by_fol[fol] = fp
        self.infl2_all_stream = [latin_infl_2bit(w) for w in self.base.all_lat_words]

    def _build_enc2_lossless_rot(self) -> None:
        """
        Enc2 (100% LOSSLESS raw 15th-c Latin):
        Every raw Latin word w is bijectively decomposed into (stem_id, infl_idx) via
        split_latin_productive(w). Every stem_id gets a unique 1:1 CANON_A core M in its
        B/G/O class (0 core homophones), sharing a 22-ending class paradigm with cross-word
        W_rot=4 suffix-disc rotation.
        """
        lat_wc = self.base.lat_counts_105k
        by_stem: dict[str, list[str]] = collections.defaultdict(list)
        for w in lat_wc:
            st, _ = w17.split_latin_productive(w)
            by_stem[st].append(w)

        # Assign each stem a single consistent B/G/O class (from its most frequent surface form)
        stem_cls: dict[str, str] = {}
        by_cls_stems: dict[str, list[str]] = {"B": [], "G": [], "O": []}
        stem_tot = {st: sum(lat_wc[w] for w in ws) for st, ws in by_stem.items()}
        for st in sorted(by_stem.keys(), key=lambda s: (-stem_tot[s], s)):
            forms = sorted(by_stem[st], key=lambda w: (-lat_wc[w], w))
            c = w15.lat_class_matched(forms[0])
            stem_cls[st] = c
            by_cls_stems[c].append(st)

        b2, g2, o2 = build_clean_bgo_core_banks(
            self.b_by_fol,
            len(by_cls_stems["B"]),
            len(by_cls_stems["G"]),
            len(by_cls_stems["O"]),
        )
        bmap = {"B": b2, "G": g2, "O": o2}

        self.e2_w2mi: dict[str, tuple[str, int]] = {}
        self.e2_mi2w: dict[tuple[str, int], str] = {}
        self.e2_m2p22: dict[str, tuple[str, ...]] = {}
        self.e2_m2cls: dict[str, str] = {}
        self.e2_w2cls: dict[str, str] = {}

        for cls in ("B", "G", "O"):
            np_ = len(self.paradigms_4[cls])
            for idx, (st, m) in enumerate(zip(by_cls_stems[cls], bmap[cls])):
                p22 = self.paradigms_22[(cls, idx % np_)]
                self.e2_m2p22[m] = p22
                self.e2_m2cls[m] = cls
                forms = sorted(by_stem[st], key=lambda w: (-lat_wc[w], w))
                assert len(forms) <= len(p22), f"Stem {st} has {len(forms)} > 22 forms"
                for ii, w in enumerate(forms):
                    self.e2_w2mi[w] = (m, ii)
                    self.e2_mi2w[(m, ii)] = w
                    self.e2_w2cls[w] = cls

        assert len(self.e2_w2mi) == len(lat_wc)
        assert len(self.e2_mi2w) == len(lat_wc)

    def _build_enc3_lossless_2ch_pme(self) -> None:
        """
        Enc3 (100% LOSSLESS raw 15th-c Latin, 2-channel M + (P, E) decomposition):
        Uses a compact Currier-B-sized M bank (~845 real B cores: 85 B + 520 G + 240 O).
        M encodes an abbreviated stem bucket (grouping Latin words sharing a short root key);
        the remaining lexical identity (collision disambiguation + inflection) is encoded
        100% losslessly in (P, E), where P is ordered by the L1 seam (so top-4 words per core
        always take p_idx=0 = optimal seam P) and E rotates over the shared W_rot=4 paradigm!
        """
        b3, g3, o3 = build_clean_bgo_core_banks(self.b_by_fol, 85, 520, 240)
        bmap = {"B": b3, "G": g3, "O": o3}

        lat_wc = self.base.lat_counts_105k
        # Group raw words by short abbreviated stem (same root key as Enc1) -> map buckets to compact M
        by_cls_words: dict[str, list[str]] = {"B": [], "G": [], "O": []}
        self.e3_w2cls: dict[str, str] = {}
        for w, _ in lat_wc.most_common():
            c = w15.lat_class_matched(w)
            self.e3_w2cls[w] = c
            by_cls_words[c].append(w)

        self.e3_w2mu: dict[str, tuple[str, int]] = {}
        self.e3_mu2w: dict[tuple[str, int], str] = {}
        self.e3_m2p22: dict[str, tuple[str, ...]] = {}
        self.e3_m2cls: dict[str, str] = {}

        for cls in ("B", "G", "O"):
            cores = bmap[cls]
            np_ = len(self.paradigms_4[cls])
            max_p = 8 if cls == "G" else 7
            cap_per_m = max_p * len(w9.CANON_ENDS_STR)

            # Group by short 3-char root so related Latin inflections share the SAME core M!
            root_groups: dict[str, list[str]] = collections.defaultdict(list)
            for w in by_cls_words[cls]:
                rk = w[:3] if len(w) >= 3 else w
                root_groups[rk].append(w)

            # Order roots by total token frequency and pack into cores round-robin by load
            roots_sorted = sorted(
                root_groups.keys(),
                key=lambda r: (-sum(lat_wc[w] for w in root_groups[r]), r),
            )
            buckets: list[list[str]] = [[] for _ in range(len(cores))]
            for ri, rk in enumerate(roots_sorted):
                ws = sorted(root_groups[rk], key=lambda w: (-lat_wc[w], w))
                if ri < len(cores):
                    ci = ri
                else:
                    # Pick least-loaded core
                    ci = min(range(len(cores)), key=lambda i: len(buckets[i]))
                for w in ws:
                    if len(buckets[ci]) >= cap_per_m:
                        ci = min(range(len(cores)), key=lambda i: len(buckets[i]))
                    assert len(buckets[ci]) < cap_per_m, f"Enc3 bucket overflow in {cls}"
                    buckets[ci].append(w)

            for ci, m in enumerate(cores):
                self.e3_m2cls[m] = cls
                self.e3_m2p22[m] = self.paradigms_22[(cls, ci % np_)]
                # Sort words inside bucket by descending frequency so top-4 ALWAYS take p_idx=0 (optimal seam)!
                ws = sorted(buckets[ci], key=lambda w: (-lat_wc[w], w))
                for u, w in enumerate(ws):
                    self.e3_w2mu[w] = (m, u)
                    self.e3_mu2w[(m, u)] = w

        assert len(self.e3_w2mu) == len(lat_wc)
        assert len(self.e3_mu2w) == len(lat_wc)

    # --- Reusable calibrated B<->G paragraph ordering (exact W17 pair_frac=0.36) ---
    def reorder_para_calibrated_bg(
        self,
        para_lines: list[list[str]],
        cls_of_item: dict[str, str],
        seed: int,
        pair_frac: float = 0.36,
        p_pair_ext: float = 0.45,
        paired_payload: list[list[int]] | None = None,
    ) -> tuple[list[list[str]], list[list[int]] | None]:
        """
        Preserves the exact paragraph multiset (and aligned payload if supplied) while pairing
        ~36% of Bench items into [B,G]/[B,G,B,G] phrases + mild L->R gradient.
        """
        rng = random.Random(seed)
        pool_b, pool_g, pool_o = [], [], []
        for li, ln in enumerate(para_lines):
            for wi, item in enumerate(ln):
                pay = paired_payload[li][wi] if paired_payload is not None else 0
                c = cls_of_item[item]
                if c == "B":
                    pool_b.append((item, pay))
                elif c == "G":
                    pool_g.append((item, pay))
                else:
                    pool_o.append((item, pay))
        rng.shuffle(pool_b)
        rng.shuffle(pool_g)
        rng.shuffle(pool_o)

        n_pair_target = int(round(len(pool_b) * pair_frac))
        bg_chunks: list[list[tuple[str, int]]] = []
        sp_chunks: list[list[tuple[str, int]]] = []
        paired = 0
        while paired < n_pair_target and pool_b and pool_g:
            if (
                paired + 2 <= n_pair_target
                and len(pool_b) >= 2
                and len(pool_g) >= 2
                and rng.random() < p_pair_ext
            ):
                bg_chunks.append([pool_b.pop(), pool_g.pop(), pool_b.pop(), pool_g.pop()])
                paired += 2
            else:
                bg_chunks.append([pool_b.pop(), pool_g.pop()])
                paired += 1

        for x in pool_b:
            sp_chunks.append([x])
        for x in pool_g:
            sp_chunks.append([x])
        for x in pool_o:
            sp_chunks.append([x])
        rng.shuffle(bg_chunks)
        rng.shuffle(sp_chunks)

        out_w: list[list[str]] = []
        out_p: list[list[int]] = []
        for ln in para_lines:
            L = len(ln)
            row: list[tuple[str, int]] = []
            while len(row) < L:
                rem = L - len(row)
                frac = len(row) / max(1, L)
                want_bg = bool(bg_chunks) and (
                    not sp_chunks or rng.random() < max(0.10, min(0.55, 0.42 - 0.30 * frac))
                )
                picked: list[tuple[str, int]] | None = None
                if want_bg:
                    for ci, ch in enumerate(bg_chunks):
                        if len(ch) <= rem:
                            picked = bg_chunks.pop(ci)
                            break
                if picked is None and sp_chunks:
                    picked = sp_chunks.pop()
                if picked is None and bg_chunks:
                    ch = bg_chunks.pop()
                    picked = ch[:rem]
                    if len(ch) > rem:
                        bg_chunks.append(ch[rem:])
                assert picked is not None
                row.extend(picked)
            out_w.append([a for a, _ in row])
            out_p.append([b for _, b in row])
        assert not bg_chunks and not sp_chunks
        return out_w, (out_p if paired_payload is not None else None)

    def _make_cbits(self, seed: int, n: int, p_one: float = 0.14) -> list[int]:
        rng = random.Random(seed)
        return [1 if rng.random() < p_one else 0 for _ in range(n)]

    # --- Enc1: STATEFUL_E_SPLIT_ABBREV_RT ---
    def enc1_stateful_abbrev(
        self,
        abbr_para_lines: list[list[str]],
        infl2_lines: list[list[int]],
        c_bits: list[int],
        seed: int,
    ) -> tuple[list[list[str]], int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln, iln in zip(abbr_para_lines, infl2_lines):
            row: list[str] = []
            l1_prev = "START"
            q = 0
            for st, inf in zip(ln, iln):
                m = self.e1_s2m[st]
                p4 = self.e1_m2p[m]
                en = p4[(inf + q) % 4]
                cls = self.e1_m2cls[m]
                pr = self._choose_clean_p(m, en, l1_prev, rng, allow_qo=(cls == "G"), cls=cls)
                tok = pr + m + en
                assert tok not in CLITIC_SET
                row.append(tok)
                q = (q + STEP_BY_END[en]) % 4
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

    def dec1_stateful_abbrev(
        self,
        para_lines: list[list[str]],
    ) -> tuple[list[list[str]], list[list[int]], list[int]]:
        out_s: list[list[str]] = []
        out_i: list[list[int]] = []
        cbits: list[int] = []
        for ln in para_lines:
            rs: list[str] = []
            ri: list[int] = []
            q = 0
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                p4 = self.e1_m2p[m]
                pos = p4.index(en)
                inf = (pos - q) % 4
                rs.append(self.e1_m2s[m])
                ri.append(inf)
                q = (q + STEP_BY_END[en]) % 4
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
            out_s.append(rs)
            out_i.append(ri)
        return out_s, out_i, cbits

    # --- Enc2: CROSS_WORD_ROT_E_LOSSLESS_RT ---
    def enc2_lossless_rot(
        self,
        raw_para_lines: list[list[str]],
        c_bits: list[int],
        seed: int,
        w_rot: int = 4,
    ) -> tuple[list[list[str]], int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln in raw_para_lines:
            row: list[str] = []
            l1_prev = "START"
            q = 0
            for w in ln:
                m, ii = self.e2_w2mi[w]
                p22 = self.e2_m2p22[m]
                pos = ((ii + q) % w_rot) if ii < w_rot else ii
                en = p22[pos]
                cls = self.e2_m2cls[m]
                pr = self._choose_clean_p(m, en, l1_prev, rng, allow_qo=(cls == "G"), cls=cls)
                tok = pr + m + en
                assert tok not in CLITIC_SET
                row.append(tok)
                q = (q + STEP_BY_END[en]) % w_rot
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

    def dec2_lossless_rot(
        self,
        para_lines: list[list[str]],
        w_rot: int = 4,
    ) -> tuple[list[list[str]], list[int]]:
        out: list[list[str]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            q = 0
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                p22 = self.e2_m2p22[m]
                pos = p22.index(en)
                ii = ((pos - q) % w_rot) if pos < w_rot else pos
                row.append(self.e2_mi2w[(m, ii)])
                q = (q + STEP_BY_END[en]) % w_rot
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

    # --- Enc3: PAYLOAD_2CH_PME_LOSSLESS_RT ---
    def enc3_lossless_2ch_pme(
        self,
        raw_para_lines: list[list[str]],
        c_bits: list[int],
        w_rot: int = 4,
    ) -> tuple[list[list[str]], int]:
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        rem_e = len(w9.CANON_ENDS_STR) - w_rot  # 18
        for ln in raw_para_lines:
            row: list[str] = []
            l1_prev = "START"
            q = 0
            for w in ln:
                m, u = self.e3_w2mu[w]
                cls = self.e3_m2cls[m]
                p_ord = self._get_p_order(l1_prev, allow_qo=(cls == "G"))
                n_p = len(p_ord)
                p22 = self.e3_m2p22[m]
                tier1_cap = n_p * w_rot
                if u < tier1_cap:
                    p_idx = u // w_rot
                    e_slot = u % w_rot
                    pos = (e_slot + q) % w_rot
                else:
                    ov = u - tier1_cap
                    p_idx = ov // rem_e
                    pos = w_rot + (ov % rem_e)
                pr = p_ord[p_idx]
                en = p22[pos]
                tok = pr + m + en
                assert tok not in CLITIC_SET
                row.append(tok)
                q = (q + STEP_BY_END[en]) % w_rot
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

    def dec3_lossless_2ch_pme(
        self,
        para_lines: list[list[str]],
        w_rot: int = 4,
    ) -> tuple[list[list[str]], list[int]]:
        out: list[list[str]] = []
        cbits: list[int] = []
        rem_e = len(w9.CANON_ENDS_STR) - w_rot
        for ln in para_lines:
            row: list[str] = []
            l1_prev = "START"
            q = 0
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                cls = self.e3_m2cls[m]
                p_ord = self._get_p_order(l1_prev, allow_qo=(cls == "G"))
                n_p = len(p_ord)
                p22 = self.e3_m2p22[m]
                p_idx = p_ord.index(pr)
                pos = p22.index(en)
                if pos < w_rot:
                    e_slot = (pos - q) % w_rot
                    u = p_idx * w_rot + e_slot
                else:
                    u = n_p * w_rot + p_idx * rem_e + (pos - w_rot)
                row.append(self.e3_mu2w[(m, u)])
                q = (q + STEP_BY_END[en]) % w_rot
                fe = w9.fine_end(tok)
                if fe in CLITIC_BY_FE:
                    if i + 1 < L and ln[i + 1] in CLITIC_SET:
                        clit = ln[i + 1]
                        assert clit == CLITIC_BY_FE[fe]
                        cbits.append(1)
                        l1_prev = f"{w9.fine_end(clit)}|{w12.bench_class(clit)}"
                        i += 2
                    else:
                        cbits.append(0)
                        l1_prev = f"{fe}|{w12.bench_class(tok)}"
                        i += 1
                else:
                    l1_prev = f"{fe}|{w12.bench_class(tok)}"
                    i += 1
            out.append(row)
        return out, cbits

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2 ROUND-TRIP VERIFICATION (200/200 SAMPLES EACH, ZERO HOMOPHONES, 0% CANON_A LEAK) ===")
        line_shape = [8, 9, 7, 8, 6]
        n_tok = sum(line_shape)

        def make_para(stream: list, w0: int) -> list[list]:
            chunk = stream[w0 : w0 + n_tok]
            para, pos = [], 0
            for L in line_shape:
                para.append(chunk[pos : pos + L])
                pos += L
            return para

        # Enc1: STATEFUL_E_SPLIT_ABBREV_RT
        ok1 = 0
        s1: list[str] = []
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.abbrev_all_stream) - n_tok - 1)
            ap = make_para(self.base.abbrev_all_stream, w0)
            ip = make_para(self.infl2_all_stream, w0)
            bg_p, bg_i = self.reorder_para_calibrated_bg(ap, self.base.abbr_stem_cls, SEED + 100 + i, paired_payload=ip)
            assert bg_i is not None
            cbs = self._make_cbits(SEED + 200 + i, n_tok + 10, p_one=0.14)
            ct, used_c = self.enc1_stateful_abbrev(bg_p, bg_i, cbs, SEED + 300 + i)
            if i == 0:
                s1 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E1: {tok}"
            dp, di, dcb = self.dec1_stateful_abbrev(ct)
            if dp == bg_p and di == bg_i and dcb == cbs[:used_c]:
                ok1 += 1
        assert ok1 == n_msg
        print(
            f"  {'STATEFUL_E_SPLIT_ABBREV_RT':<30}: {ok1}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND on raw; 1:1 M + shared K=4 paradigm rot + 2-bit Latin infl] | sample={s1[:7]}"
        )

        # Enc2: CROSS_WORD_ROT_E_LOSSLESS_RT
        ok2 = 0
        s2: list[str] = []
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            bg_p, _ = self.reorder_para_calibrated_bg(rp, self.e2_w2cls, SEED + 400 + i)
            cbs = self._make_cbits(SEED + 500 + i, n_tok + 10, p_one=0.14)
            ct, used_c = self.enc2_lossless_rot(bg_p, cbs, SEED + 600 + i)
            if i == 0:
                s2 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E2: {tok}"
            dp, dcb = self.dec2_lossless_rot(ct)
            if dp == bg_p and dcb == cbs[:used_c]:
                ok2 += 1
        assert ok2 == n_msg
        print(
            f"  {'CROSS_WORD_ROT_E_LOSSLESS_RT':<30}: {ok2}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[100% LOSSLESS raw 15th-c Latin; 1:1 M per stem + W_rot=4 suffix disc] | sample={s2[:7]}"
        )

        # Enc3: PAYLOAD_2CH_PME_LOSSLESS_RT
        ok3 = 0
        s3: list[str] = []
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            bg_p, _ = self.reorder_para_calibrated_bg(rp, self.e3_w2cls, SEED + 700 + i)
            cbs = self._make_cbits(SEED + 800 + i, n_tok + 10, p_one=0.14)
            ct, used_c = self.enc3_lossless_2ch_pme(bg_p, cbs)
            if i == 0:
                s3 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E3: {tok}"
            dp, dcb = self.dec3_lossless_2ch_pme(ct)
            if dp == bg_p and dcb == cbs[:used_c]:
                ok3 += 1
        assert ok3 == n_msg
        print(
            f"  {'PAYLOAD_2CH_PME_LOSSLESS_RT':<30}: {ok3}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[100% LOSSLESS raw 15th-c Latin; compact 845 M + L1-seam P + rot-E] | sample={s3[:7]}"
        )

    def _shrink_para(self, para_lines: list[list], keep_frac: float = 0.90) -> list[list]:
        out: list[list] = []
        for ln in para_lines:
            k = max(2, int(round(len(ln) * keep_frac))) if len(ln) >= 3 else len(ln)
            out.append(ln[:k])
        return out

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, object]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "STATEFUL_E_SPLIT_ABBREV_RT": {},
            "CROSS_WORD_ROT_E_LOSSLESS_RT": {},
            "PAYLOAD_2CH_PME_LOSSLESS_RT": {},
        }
        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.b_by_fol):
            f1, f2, f3 = [], [], []
            for pi in range(len(self.b_by_fol[fol])):
                ap = self._shrink_para(self.base.abbr_prose_by_fol[fol][pi], keep_frac=0.90)
                ip = self._shrink_para(self.infl2_by_fol[fol][pi], keep_frac=0.90)
                rp = self._shrink_para(self.lat_prose_corp[fol][pi], keep_frac=0.90)

                bg1, bi1 = self.reorder_para_calibrated_bg(ap, self.base.abbr_stem_cls, sc1 + 50000, paired_payload=ip)
                assert bi1 is not None
                cb1 = self._make_cbits(sc1 + 70000, sum(len(ln) for ln in bg1) + 10, p_one=0.14)
                c1, _ = self.enc1_stateful_abbrev(bg1, bi1, cb1, sc1)
                f1.append(c1)

                bg2, _ = self.reorder_para_calibrated_bg(rp, self.e2_w2cls, sc2 + 50000)
                cb2 = self._make_cbits(sc2 + 70000, sum(len(ln) for ln in bg2) + 10, p_one=0.14)
                c2, _ = self.enc2_lossless_rot(bg2, cb2, sc2)
                f2.append(c2)

                bg3, _ = self.reorder_para_calibrated_bg(rp, self.e3_w2cls, sc3 + 50000)
                cb3 = self._make_cbits(sc3 + 70000, sum(len(ln) for ln in bg3) + 10, p_one=0.14)
                c3, _ = self.enc3_lossless_2ch_pme(bg3, cb3)
                f3.append(c3)

                sc1 += 1
                sc2 += 1
                sc3 += 1

            corps["STATEFUL_E_SPLIT_ABBREV_RT"][fol] = f1
            corps["CROSS_WORD_ROT_E_LOSSLESS_RT"][fol] = f2
            corps["PAYLOAD_2CH_PME_LOSSLESS_RT"][fol] = f3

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
            stats[nm] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_cores": len(all_ms),
                "bare_P_pct": round(bare_pct, 1),
                "clitic_pct": round(clit_pct, 1),
                "B/G/O": f"{100.0*cnt_b['B']/tot:.1f}/{100.0*cnt_b['G']/tot:.1f}/{100.0*cnt_b['O']/tot:.1f}",
                "AA_pct": round(aa_p, 2),
                "ABA_pct": round(aba_p, 2),
            }
        return corps, stats


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W18: E|M PARADIGM ANATOMY, S1..S6 P(E=E|M), f57v SECTORS & STATEFUL SUFFIX WHEELS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    reglue_zl, _ = w16.apply_reglue_counterfactual(b_zl, "REGLUE_LRS")
    reglue_it, _ = w16.apply_reglue_counterfactual(b_it, "REGLUE_LRS")

    # ==================================================================================
    # PART 1.1: H(E|M) DECOMPOSITION, PER-STEM N_eff & PARADIGM SHARING
    # ==================================================================================
    print("\n=== PART 1.1: HIERARCHICAL I(M;E) DECOMPOSITION & PER-STEM E|M ANATOMY (ZL & IT) ===", flush=True)
    for lbl, corp in (
        ("CURRIER_B_ZL", b_zl),
        ("CURRIER_B_IT", b_it),
        ("REGLUE_LRS_ZL", reglue_zl),
        ("REGLUE_LRS_IT", reglue_it),
    ):
        analyze_em_decomposition(corp, lbl)

    print("\n  --- Per-stem E|M distributions (freq >= 10 / 20 / 50): Currier B vs 15th-c Latin & HUNG_JOKAI ---")
    for lbl, corp in (
        ("CURRIER_B_ZL", b_zl),
        ("CURRIER_B_IT", b_it),
        ("REGLUE_LRS_ZL", reglue_zl),
        ("REGLUE_LRS_IT", reglue_it),
    ):
        analyze_per_stem_distribution(extract_stem_end_pairs_voynich(corp, False), lbl)

    # 15th-c Latin stem->ending comparison
    lat_words = [w for ps in lat_prose.values() for p in ps for ln in p for w in ln]
    lat_pairs = [w17.split_latin_productive(w) for w in lat_words]
    h_e_lat = entropy_bits(collections.Counter(e for _, e in lat_pairs))
    h_em_lat = cond_entropy_bits(lat_pairs)
    print(f"  LAT_3TR_COMB       | N={len(lat_pairs):5d} H(E)={h_e_lat:.3f}b H(E|M)={h_em_lat:.3f}b I(M;E)={(h_e_lat-h_em_lat)*1000:6.1f}mb")
    analyze_per_stem_distribution(lat_pairs, "LAT_3TR_COMB")

    # 15th-c Hungarian HUNG_JOKAI stem->ending comparison
    hung_path = w17.PERIOD_DIR / "hungarian_jokai_kodex.txt"
    hung_ws = w17.normalize_historical_words(hung_path.read_text(encoding="utf-8", errors="replace"))[: len(lat_words)]
    hung_sufs = w17.learn_top_suffixes(hung_ws, k=36)
    hung_pairs = [w17.split_generic_productive(w, hung_sufs) for w in hung_ws]
    h_e_hu = entropy_bits(collections.Counter(e for _, e in hung_pairs))
    h_em_hu = cond_entropy_bits(hung_pairs)
    print(f"  HUNG_JOKAI         | N={len(hung_pairs):5d} H(E)={h_e_hu:.3f}b H(E|M)={h_em_hu:.3f}b I(M;E)={(h_e_hu-h_em_hu)*1000:6.1f}mb")
    analyze_per_stem_distribution(hung_pairs, "HUNG_JOKAI")

    par_zl = analyze_paradigm_sharing(b_zl, "CURRIER_B_ZL", min_freq=20)
    analyze_paradigm_sharing(b_it, "CURRIER_B_IT", min_freq=20)
    analyze_paradigm_sharing(reglue_zl, "REGLUE_LRS_ZL", min_freq=20)
    audit_paradigms_on_clean_anchors(par_zl)
    print(f"  [Part 1.1 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 1.2: SPATIAL SCALE LADDER S1..S6 FOR P(E1=E2 | SAME M) (ZL & IT, 100x NULLS)
    # ==================================================================================
    print("\n=== PART 1.2: SPATIAL SCALE LADDER S1..S6 FOR P(E1==E2 | SAME M) (ZL & IT, 100x PAIRED NULLS) ===", flush=True)
    _, _, ks_zl = w9.build_pme_and_keep_sets(b_zl)
    _, _, ks_it = w9.build_pme_and_keep_sets(b_it)
    # Build exact uncollapsed V4_KEEP set (keep_sets["V4_CORE_ONLY"] uses e-collapsed cores)
    keep_m_zl = {
        w9.canon_pme_split(w, "CANON_A")[1]
        for ps in b_zl.values() for p in ps for ln in p for w in ln
        if re.sub(r"e+", "e", w9.canon_pme_split(w, "CANON_A")[1]) in ks_zl["V4_CORE_ONLY"]
    }
    keep_m_it = {
        w9.canon_pme_split(w, "CANON_A")[1]
        for ps in b_it.values() for p in ps for ln in p for w in ln
        if re.sub(r"e+", "e", w9.canon_pme_split(w, "CANON_A")[1]) in ks_it["V4_CORE_ONLY"]
    }

    compute_same_e_given_m_ladder(b_zl, meta_zl, keep_m=None, body_only=True, n_null=100, seed=SEED + 10, label="B_ZL ALL_M")
    compute_same_e_given_m_ladder(b_it, meta_it, keep_m=None, body_only=True, n_null=100, seed=SEED + 20, label="B_IT ALL_M")
    compute_same_e_given_m_ladder(b_zl, meta_zl, keep_m=keep_m_zl, body_only=True, n_null=100, seed=SEED + 30, label="B_ZL V4_KEEP")
    compute_same_e_given_m_ladder(b_it, meta_it, keep_m=keep_m_it, body_only=True, n_null=100, seed=SEED + 40, label="B_IT V4_KEEP")

    # Section & Hand subsets (BALNEO vs STARS, H2 vs H3)
    for tag, pred in (
        ("B_ZL BALNEO", lambda m: m["section"] == "BALNEO"),
        ("B_ZL STARS", lambda m: m["section"] == "STARS"),
        ("B_ZL HAND_H2", lambda m: m["hand"] == "H2"),
        ("B_ZL HAND_H3", lambda m: m["hand"] == "H3"),
        ("B_IT BALNEO", lambda m: m["section"] == "BALNEO"),
        ("B_IT STARS", lambda m: m["section"] == "STARS"),
        ("B_IT HAND_H2", lambda m: m["hand"] == "H2"),
        ("B_IT HAND_H3", lambda m: m["hand"] == "H3"),
    ):
        src_b, src_m = (b_zl, meta_zl) if tag.startswith("B_ZL") else (b_it, meta_it)
        sub_b = {f: ps for f, ps in src_b.items() if pred(src_m[f])}
        compute_same_e_given_m_ladder(sub_b, src_m, keep_m=None, body_only=True, n_null=100, seed=SEED + 50, label=tag)
    print(f"  [Part 1.2 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 1.3: DIRECT f57v WHEEL TEST (200x WIDTH_PRESERVED_DEALT & KIND_STRATIFIED_DEALT)
    # ==================================================================================
    run_f57v_paradigm_alignment_test(par_zl, n_null=200, seed=SEED + 60)
    print(f"  [Part 1.3 finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 STRICTLY REVERSIBLE (200/200 RT, ZERO SAT, ZERO HOMOPHONES)
    #         SHARED-PARADIGM STATEFUL/ROTATED-E WHEELS VS 19-METRIC SCORECARD
    # ==================================================================================
    lab = W18StatefulSuffixLab(b_zl, meta_zl, lat_by_tr, lat_prose)
    print(
        f"\nPart 2 Shared-Paradigm Stateful/Rotated-E Banks (0 homophones, 0 CLITIC overlap):\n"
        f"  Enc1 1:1 abbr stems->M = {len(lab.e1_s2m)} | Enc2 1:1 prod stems->M = {len(lab.e2_m2cls)} "
        f"({len(lab.e2_w2mi)} lossless words) | Enc3 compact M = {len(lab.e3_m2cls)} ({len(lab.e3_w2mu)} lossless words)",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in ("STATEFUL_E_SPLIT_ABBREV_RT", "CROSS_WORD_ROT_E_LOSSLESS_RT", "PAYLOAD_2CH_PME_LOSSLESS_RT"):
        print(f"  Generated {nm:<30}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("REGLUE_LRS_ZL", reglue_zl, meta_zl),
        ("STATEFUL_E_SPLIT_ABBREV_RT", syn_models["STATEFUL_E_SPLIT_ABBREV_RT"], meta_zl),
        ("CROSS_WORD_ROT_E_LOSSLESS_RT", syn_models["CROSS_WORD_ROT_E_LOSSLESS_RT"], meta_zl),
        ("PAYLOAD_2CH_PME_LOSSLESS_RT", syn_models["PAYLOAD_2CH_PME_LOSSLESS_RT"], meta_zl),
    )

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
    print(f"  [Scorecard 2 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 3: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.eval_pem_coupling(corp, cname)

    print("\n=== SCORECARD 4: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===", flush=True)
    pme_cache: dict[str, tuple] = {}
    for cname, corp, _ in eval_corpora:
        pm, vm, ks = w9.build_pme_and_keep_sets(corp)
        pme_cache[cname] = (pm, vm, ks)
        w9.eval_canon_v0_v4_lag3(corp, pm, vm, ks, cname, n_perm=20)
    print(f"  [Scorecard 4 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 5: PART 1B P(E_a==E_b) vs DIFF_PARA_SAME_FOL (CROSS-PARA NULL) ===", flush=True)
    for ci, (cname, corp, meta) in enumerate(eval_corpora):
        n_p = 100 if cname.startswith("REGLUE_") else 150
        w12.dissect_v4_keep_lag3_active_avoidance(corp, meta, cname, n_perm=n_p, seed=SEED + 900 + ci)
    print(f"  [Scorecard 5 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 6: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===", flush=True)
    for cname, corp, meta in eval_corpora:
        pm, vm, ks = pme_cache[cname]
        w9.print_spatial_ladder(f"{cname} CANON_A", w9.compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))
    print(f"  [Scorecard 6 finished at {time.time() - t0:.1f}s]", flush=True)

    print("\n=== SCORECARD 7: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs CHAIN_WORDS) ===", flush=True)
    for cname, corp, _ in eval_corpora:
        w9.eval_stress_a_split_ppmi_svd(corp, cname, n_chain=2)
    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
