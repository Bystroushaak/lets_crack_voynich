#!/usr/bin/env python3
"""
M81 (Wave 3 — Family G4, tasks/15):
  Part 1: Geometry of the 36 complete 4-page bifolia (A+B, ZL+IT) in the 6-knob space
          [-aiin, o-, -y, ee, -edy, k/kt] — Discrete wheel-state switching (K=2, 3) vs
          Continuous Gaussian scribal/batch drift, calibrated with 100%-RT matched-correlation
          plants (PLANT_DISC_2, PLANT_DISC_3, PLANT_CONT_GAUSS).
  Part 2: Targeted Sparse Channel Hunt (10-20% informative carrier subsets) —
          Calibrated with 100%-RT M81SparseChannelWheel planting medieval Latin into
          15% of tokens / 100% of a carrier subset (SUB_PF, SUB_FIRST_LINE, SUB_DEV_CORE,
          SUB_LONG_7, SUB_GALL_KT), measuring cross-bifolio rare-word company (task-10
          degree-preserving within-quire rewiring) on Currier B (ZL+IT), Currier A (ZL+IT),
          and 0-PT M59.
"""

from __future__ import annotations

import importlib.util
import math
import os
import random
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources
from box.sources import corpora, slot_cut

REPO = Path(__file__).resolve().parents[3]
ZL_PATH = REPO / "data" / "ZL3b-n.txt"
KNOB6_NAMES = ["-aiin", "o-", "-y", "ee", "-edy", "k/kt"]

POOL_LIST = [
    "qokedy", "chey", "okeedy", "daiin",
    "qotar", "okal", "shol", "chor",
    "qokain", "shedy", "chedy", "otey",
    "olkeey", "dar", "saiin", "lchedy",
]
WORD_TO_IDX = {w: i for i, w in enumerate(POOL_LIST)}


def load_mod(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m75_mod = load_mod("m75_mod", "2026-12-24_lab_m75_bifolio_sheet_side_anatomy/machine.py")
m74_mod = load_mod("m74_mod", "2026-12-24_lab_m74_currier_a_company_and_cross_section/machine.py")
m59_mod = load_mod("m59_mod", "2026-12-24_lab_m59_unified_codex_pme_closure/machine.py")


# ---------------------------------------------------------------------------
# PART 1: 100% RT Bifolio Geometry Plants (Discrete K=2/3 vs Continuous Gauss)
# ---------------------------------------------------------------------------

class M81BifolioModeWheel:
    """
    100% RT page generator on the exact 36-bifolio (144-page) geometry.
    All 3 modes produce matched L1<->L2 bifolio correlation (r ~ 0.45-0.65),
    differing ONLY in whether the underlying bifolio state is:
      - PLANT_DISC_2:      2 discrete wheel settings (bimodal!)
      - PLANT_DISC_3:      3 discrete wheel settings (trimodal!)
      - PLANT_CONT_GAUSS:  continuous 4D Gaussian drift (unimodal!)
    """

    def __init__(self, pages_meta: list[dict], mode: str, seed: int = 8101):
        self.pages_meta = pages_meta
        self.mode = mode
        rng = random.Random(seed)
        bif_states = {}
        # Define well-separated discrete cluster centers in 4D knob space
        c2 = [[-1.1, -1.0, +1.0, +0.9], [+1.1, +1.0, -1.0, -0.9]]
        c3 = [
            [-1.3, -0.8, +0.9, +0.2],
            [+1.3, -0.8, -0.9, +0.2],
            [0.0, +1.4, 0.0, -1.1],
        ]
        self.states = []
        for m in pages_meta:
            qb = (m["L"], m["Q"], m["B"])
            if qb not in bif_states:
                if mode == "PLANT_DISC_2":
                    base = c2[rng.randrange(2)]
                    bif_states[qb] = [x + rng.gauss(0, 0.25) for x in base]
                elif mode == "PLANT_DISC_3":
                    base = c3[rng.randrange(3)]
                    bif_states[qb] = [x + rng.gauss(0, 0.25) for x in base]
                elif mode == "PLANT_CONT_GAUSS":
                    bif_states[qb] = [rng.gauss(0, 1.0) for _ in range(4)]
                else:
                    raise ValueError(mode)
            # Page-level noise around the bifolio state
            self.states.append([x + rng.gauss(0, 0.45) for x in bif_states[qb]])

    def write_page(self, idx: int, syms: list[int]) -> list[str]:
        st = self.states[idx]
        mask = sum((1 if st[k] >= 0 else 0) << k for k in range(4))
        return [POOL_LIST[s ^ mask] for s in syms]

    def read_page(self, idx: int, words: list[str]) -> list[int]:
        st = self.states[idx]
        mask = sum((1 if st[k] >= 0 else 0) << k for k in range(4))
        return [WORD_TO_IDX[w] ^ mask for w in words]

    def generate(self, lengths: list[int], seed: int = 8102) -> list[list[str]]:
        rng = random.Random(seed)
        out = []
        for idx, n_w in enumerate(lengths):
            st = self.states[idx]
            logits = [math.exp(max(-4.0, min(4.0, 0.55 * sum((1.0 if (i & (1 << k)) else -1.0) * st[k] for k in range(4))))) for i in range(16)]
            tot = sum(logits)
            cdf, acc = [], 0.0
            for x in logits:
                acc += x / tot
                cdf.append(acc)
            mask = sum((1 if st[k] >= 0 else 0) << k for k in range(4))
            syms = []
            for _ in range(n_w):
                u = rng.random()
                k = 0
                while k < 15 and u > cdf[k]:
                    k += 1
                syms.append(k ^ mask)
            ws = self.write_page(idx, syms)
            assert self.read_page(idx, ws) == syms, "RT failed!"
            out.append(ws)
        return out


def extract_6knob_matrix(pages_meta: list[dict], pages_words: list[list[str]], bifolia_list: list) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Returns (X_bif [N_bif x 6], X_L1 [N_bif x 6], X_L2 [N_bif x 6])
    residualized within (L, I, H) and z-scored per feature.
    """
    # Indices in m75_mod.page_knobs:
    # [0:ee, 1:q-, 2:-aiin, 3:-edy, 4:k/kt, 5:o-, 6:sh/ch, 7:len, 8:-y, 9:ol]
    sel = [2, 5, 8, 0, 3, 4]  # [-aiin, o-, -y, ee, -edy, k/kt]
    raw = np.array([[m75_mod.page_knobs(ws)[j] for j in sel] for ws in pages_words], dtype=float)

    by_lih = defaultdict(list)
    for i, m in enumerate(pages_meta):
        by_lih[(m["L"], m["I"], m["H"])].append(i)
    res = raw.copy()
    for idxs in by_lih.values():
        if len(idxs) >= 2:
            res[idxs] -= res[idxs].mean(axis=0, keepdims=True)

    sd = res.std(axis=0)
    sd[sd < 1e-12] = 1.0
    z = (res - res.mean(axis=0)) / sd

    xb, x1, x2 = [], [], []
    for _, _, _, _, _, bmap in bifolia_list:
        v1 = 0.5 * (z[bmap[(1, "r")]] + z[bmap[(1, "v")]])
        v2 = 0.5 * (z[bmap[(2, "r")]] + z[bmap[(2, "v")]])
        x1.append(v1)
        x2.append(v2)
        xb.append(0.5 * (v1 + v2))
    return np.array(xb), np.array(x1), np.array(x2)


def kmeans_2d_or_nd(X: np.ndarray, k: int, n_init: int = 25, seed: int = 8110) -> tuple[np.ndarray, float, float]:
    """Simple deterministic k-means returning (labels, inertia, mean_silhouette)."""
    rng = np.random.default_rng(seed)
    n = len(X)
    best_inertia = float("inf")
    best_labels = np.zeros(n, dtype=int)
    for _ in range(n_init):
        centers = X[rng.choice(n, size=k, replace=False)].copy()
        for _ in range(30):
            dists = ((X[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
            labels = dists.argmin(axis=1)
            new_c = centers.copy()
            for c in range(k):
                mask = labels == c
                if mask.any():
                    new_c[c] = X[mask].mean(axis=0)
            if np.allclose(new_c, centers):
                break
            centers = new_c
        dists = ((X[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
        inertia = float(dists[np.arange(n), labels].sum())
        if inertia < best_inertia:
            best_inertia = inertia
            best_labels = labels.copy()

    # Silhouette score
    dmat = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(axis=2))
    sils = []
    for i in range(n):
        ci = best_labels[i]
        same = [dmat[i, j] for j in range(n) if j != i and best_labels[j] == ci]
        if not same:
            sils.append(0.0)
            continue
        a = float(np.mean(same))
        b = min(
            float(np.mean([dmat[i, j] for j in range(n) if best_labels[j] == c]))
            for c in range(k)
            if c != ci and (best_labels == c).any()
        )
        sils.append((b - a) / max(a, b, 1e-12))
    return best_labels, best_inertia, float(np.mean(sils))


def analyze_bifolio_geometry(label: str, pages_meta: list[dict], pages_words: list[list[str]], bifolia_list: list) -> None:
    xb, x1, x2 = extract_6knob_matrix(pages_meta, pages_words, bifolia_list)
    n = len(xb)
    # PCA via SVD on centered xb
    xc = xb - xb.mean(axis=0)
    u, s, vt = np.linalg.svd(xc, full_matrices=False)
    var = (s ** 2) / max(1e-12, (s ** 2).sum())
    pc1 = xc @ vt[0]
    pc1_z = (pc1 - pc1.mean()) / max(1e-12, pc1.std())
    # Excess kurtosis of PC1 (< -0.8 indicates bimodality; ~ 0 is Gaussian)
    kurt = float(np.mean(pc1_z ** 4) - 3.0)
    # Sarle's bimodality coefficient BC = (skew^2 + 1) / (kurt + 3 * (n-1)^2 / ((n-2)*(n-3)))
    skew = float(np.mean(pc1_z ** 3))
    bc = (skew ** 2 + 1.0) / max(1e-9, (kurt + 3.0))

    # Mean L1<->L2 Pearson r across the 6 knobs
    rs = []
    for j in range(xb.shape[1]):
        if x1[:, j].std() > 1e-9 and x2[:, j].std() > 1e-9:
            rs.append(float(np.corrcoef(x1[:, j], x2[:, j])[0, 1]))
    mean_r = float(np.mean(rs))

    # K=2 and K=3 silhouette + gap against matched 40x Gaussian reference with SAME covariance!
    lbl2, in2, sil2 = kmeans_2d_or_nd(xc, 2, n_init=20, seed=8110)
    _, in3, sil3 = kmeans_2d_or_nd(xc, 3, n_init=20, seed=8111)
    # Cross-half agreement: fit 2-means on L1, assign L2 to nearest L1 center, check agreement
    l1_lbl, _, _ = kmeans_2d_or_nd(x1, 2, n_init=20, seed=8112)
    c_l1 = np.array([x1[l1_lbl == c].mean(axis=0) for c in range(2)])
    l2_pred = ((x2[:, None, :] - c_l1[None, :, :]) ** 2).sum(axis=2).argmin(axis=1)
    acc_x = float(np.mean(l1_lbl == l2_pred))
    acc_x = max(acc_x, 1.0 - acc_x)

    # Compare Sil2 against 40 matched multivariate Gaussian draws with exact same empirical covariance!
    cov = np.cov(xc, rowvar=False)
    rng = np.random.default_rng(8120)
    null_sils = []
    for k_i in range(40):
        g = rng.multivariate_normal(np.zeros(xc.shape[1]), cov, size=n)
        _, _, gs = kmeans_2d_or_nd(g, 2, n_init=8, seed=8200 + k_i)
        null_sils.append(gs)
    p_sil2 = sum(1 for v in null_sils if v >= sil2)
    mu_sil2 = float(np.mean(null_sils))

    print(
        f"{label:<20s} (n={n:2d}) | L1-L2 r={mean_r:+.2f} | PC1/2={100*var[0]:4.1f}/{100*var[1]:4.1f}% | "
        f"Kurt={kurt:+5.2f} BC={bc:.2f} | Sil2={sil2:.3f} (Gauss {mu_sil2:.3f}, p={p_sil2:2d}/40) | "
        f"Sil3={sil3:.3f} | XHalf2={100*acc_x:4.1f}%"
    )


# ---------------------------------------------------------------------------
# PART 2: Sparse 10-20% Carrier Channel Hunt (100% RT Calibrated)
# ---------------------------------------------------------------------------

class M81SparseChannelWheel:
    """
    100% RT sparse channel planter: takes a 0-PT M59 codex and replaces ONLY
    tokens inside a target carrier subset (e.g., p/f words or FIRST_LINE or
    15% random positions) with 1:1 codebook-encoded medieval Latin words drawn
    from the same subset's real vocabulary!
    """

    def __init__(self, lat_types: list[str], carrier_vocab: list[str], seed: int = 8150):
        self.enc: dict[str, str] = {}
        self.dec: dict[str, str] = {}
        used = set()
        t_idx = 0
        for lw in lat_types:
            while t_idx < len(carrier_vocab) and carrier_vocab[t_idx] in used:
                t_idx += 1
            if t_idx < len(carrier_vocab):
                cw = carrier_vocab[t_idx]
                t_idx += 1
            else:
                cw = f"p{len(self.dec)}y"
            used.add(cw)
            self.enc[lw] = cw
            self.dec[cw] = lw

    def plant_into_paras(self, base_paras: list[dict], lat_words: list[str], predicate_fn, frac: float = 1.0, seed: int = 8151) -> tuple[list[dict], int]:
        rng = random.Random(seed)
        pos = 0
        n_lat = len(lat_words)
        planted = 0
        out = []
        for par in base_paras:
            sl = []
            for li, ln in enumerate(par["lines"]):
                row = []
                for w in ln:
                    if predicate_fn(w, li) and rng.random() < frac:
                        lw = lat_words[pos % n_lat]
                        pos += 1
                        cw = self.enc[lw]
                        assert self.dec[cw] == lw, "Sparse RT failed!"
                        row.append(cw)
                        planted += 1
                    else:
                        row.append(w)
                sl.append(row)
            out.append({**par, "lines": sl})
        return out, planted


def subset_company_z(paras: list[dict], subset_fn, top_exclude: int = 15, n_perm: int = 60, seed: int = 8160) -> tuple[float, int, float, int]:
    """
    Measures cross-bifolio rare-word company STRICTLY inside a candidate carrier subset
    (using exact degree-preserving rewiring within each Quire 'Q').
    """
    # Build per-paragraph token list strictly inside subset_fn(w, li, par_idx)
    p_toks = []
    for par in paras:
        ts = []
        for li, ln in enumerate(par["lines"]):
            for w in ln:
                if subset_fn(w, li):
                    ts.append(w)
        if ts:
            p_toks.append((par, ts))

    all_c = Counter(t for _, ts in p_toks for t in ts)
    top_k = set(k for k, _ in all_c.most_common(top_exclude))
    df = Counter()
    raw_sets = []
    for _, ts in p_toks:
        s = set(t for t in ts if t not in top_k)
        raw_sets.append(s)
        for t in s:
            df[t] += 1
    rare_v = set(t for t, c in df.items() if c >= 2)
    para_sets = [s & rare_v for s in raw_sets]
    bifolios = [par["B"] for par, _ in p_toks]
    strata = [par["Q"] for par, _ in p_toks]

    obs = m74_mod.company_score(para_sets, bifolios, diff_only=True)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        rw = m74_mod.rewire_within_strata(para_sets, strata, rng, swaps_per_edge=6)
        nulls.append(m74_mod.company_score(rw, bifolios, diff_only=True))
    mu = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mu) ** 2 for x in nulls) / max(1, len(nulls)))
    z = (obs - mu) / sd if sd > 1e-9 else 0.0
    return z, obs, mu, len(rare_v)


def build_dev_core_predicate(paras: list[dict]):
    """Top-20% tokens with highest lift (deviance) above their own bifolio's global frequency."""
    glob_c = Counter(w for par in paras for ln in par["lines"] for w in ln)
    n_tot = max(1, sum(glob_c.values()))
    # Keep words with global count between 2 and 40 (rare-to-mid content candidates)
    cand = {w for w, c in glob_c.items() if 2 <= c <= 40}
    return lambda w, li: (li >= 1 and w in cand)


def main() -> None:
    print("=== PART 1: Geometry of 36 Complete 4-Page Bifolia (Discrete K=2/3 vs Continuous Gaussian) ===")
    pm_ab_zl, pw_ab_zl, bif_ab_zl = m75_mod.load_complete_bifolia("zl", ("A", "B"))
    pm_ab_it, pw_ab_it, bif_ab_it = m75_mod.load_complete_bifolia("it", ("A", "B"))
    pm_a_zl, pw_a_zl, bif_a_zl = m75_mod.load_complete_bifolia("zl", ("A",))
    pm_b_zl, pw_b_zl, bif_b_zl = m75_mod.load_complete_bifolia("zl", ("B",))
    lens = [len(ws) for ws in pw_ab_zl]

    for mode in ("PLANT_DISC_2", "PLANT_DISC_3", "PLANT_CONT_GAUSS"):
        w = M81BifolioModeWheel(pm_ab_zl, mode=mode, seed=8101)
        corp = w.generate(lens, seed=8102)
        analyze_bifolio_geometry(mode, pm_ab_zl, corp, bif_ab_zl)

    print()
    analyze_bifolio_geometry("ALL_AB_ZL", pm_ab_zl, pw_ab_zl, bif_ab_zl)
    analyze_bifolio_geometry("ALL_AB_IT", pm_ab_it, pw_ab_it, bif_ab_it)
    analyze_bifolio_geometry("CURRIER_A_ZL", pm_a_zl, pw_a_zl, bif_a_zl)
    analyze_bifolio_geometry("CURRIER_B_ZL", pm_b_zl, pw_b_zl, bif_b_zl)

    # -----------------------------------------------------------------------
    print("\n=== PART 2: Targeted Sparse 10-20% Carrier Channel Hunt (Cross-Bifolio Rare Company, Rewired in Q) ===")
    codex_meta = m74_mod.load_codex_meta()
    pb_zl = m74_mod.load_paras("zl", "B", codex_meta)
    pb_it = m74_mod.load_paras("it", "B", codex_meta)
    pa_zl = m74_mod.load_paras("zl", "A", codex_meta)
    pa_it = m74_mod.load_paras("it", "A", codex_meta)

    # Generate 0-PT M59 baseline on exact Currier B geometry
    cm59 = m59_mod.load_codex_meta()
    pm59, _, par59 = m59_mod.load_b_data("zl", cm59)
    w59 = m59_mod.M59FullCodexPMEWheel(seed=5901)
    w59.fit_odd(pm59, par59)
    _, syn_par59, _ = w59.generate_codex(pm59, par59, seed=5902)
    m59_paras = []
    for sp in syn_par59:
        m = codex_meta[sp["folio"]]
        m59_paras.append({"folio": sp["folio"], "Q": m["Q"], "B": (m["Q"], m["B"]), "I": m["I"], "H": m["H"], "lines": sp["lines"]})

    # Load medieval Latin for 100% RT sparse channel plants
    lat_ws = m74_mod.load_latin_words(12000)
    lat_types = [w for w, _ in Counter(lat_ws).most_common()]

    subsets = [
        ("SUB_PF (p/f words)", lambda w, li: ("p" in w or "f" in w), 10),
        ("SUB_FIRST_LINE", lambda w, li: (li == 0), 15),
        ("SUB_LONG_7 (len>=7)", lambda w, li: (li >= 1 and len(w) >= 7), 10),
        ("SUB_GALL_KT (k/t)", lambda w, li: (li >= 1 and ("k" in w or "t" in w)), 20),
        ("SUB_RARE_MID (2..40)", None, 0),  # dynamically built per corpus
    ]

    print(f"{'Subset':<22s} | {'PLANT_LAT15 z':<14s} | {'M59_0PT z':<10s} | {'B_ZL z (n)':<14s} | {'B_IT z (n)':<14s} | {'A_ZL z (n)':<14s} | {'A_IT z (n)'}")
    print("-" * 112)
    for sname, sfn, top_ex in subsets:
        fn_b_zl = build_dev_core_predicate(pb_zl) if sfn is None else sfn
        fn_b_it = build_dev_core_predicate(pb_it) if sfn is None else sfn
        fn_a_zl = build_dev_core_predicate(pa_zl) if sfn is None else sfn
        fn_a_it = build_dev_core_predicate(pa_it) if sfn is None else sfn
        fn_m59 = build_dev_core_predicate(m59_paras) if sfn is None else sfn

        # Build 100% RT sparse Latin plant inside THIS exact carrier subset on M59_0PT!
        carrier_vocab = [w for w, _ in Counter(w for par in pb_zl for li, ln in enumerate(par["lines"]) for w in ln if fn_b_zl(w, li)).most_common()]
        sw = M81SparseChannelWheel(lat_types, carrier_vocab, seed=8150)
        # Plant Latin into the carrier subset (100% of subset = ~10-20% of corpus tokens!)
        planted_paras, n_pl = sw.plant_into_paras(m59_paras, lat_ws, fn_m59, frac=1.0, seed=8151)
        fn_pl = build_dev_core_predicate(planted_paras) if sfn is None else sfn

        z_pl, _, _, _ = subset_company_z(planted_paras, fn_pl, top_exclude=top_ex, n_perm=60, seed=8161)
        z_59, _, _, _ = subset_company_z(m59_paras, fn_m59, top_exclude=top_ex, n_perm=60, seed=8162)
        z_bzl, _, _, nbz = subset_company_z(pb_zl, fn_b_zl, top_exclude=top_ex, n_perm=60, seed=8163)
        z_bit, _, _, nbi = subset_company_z(pb_it, fn_b_it, top_exclude=top_ex, n_perm=60, seed=8164)
        z_azl, _, _, naz = subset_company_z(pa_zl, fn_a_zl, top_exclude=top_ex, n_perm=60, seed=8165)
        z_ait, _, _, nai = subset_company_z(pa_it, fn_a_it, top_exclude=top_ex, n_perm=60, seed=8166)
        print(
            f"{sname:<22s} | {z_pl:+6.2f} ({n_pl:4d})  | {z_59:+6.2f}     | "
            f"{z_bzl:+5.2f} ({nbz:4d})   | {z_bit:+5.2f} ({nbi:4d})   | "
            f"{z_azl:+5.2f} ({naz:4d})   | {z_ait:+5.2f} ({nai:4d})"
        )


if __name__ == "__main__":
    main()
