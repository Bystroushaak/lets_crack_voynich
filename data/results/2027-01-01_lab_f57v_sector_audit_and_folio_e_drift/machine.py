#!/usr/bin/env python3
"""
W19:
  - Part 1A: Forensic, jackknife (L1O & L2O), and look-elsewhere phase audit of the W18 f57v
    R1+R3+R4 sector signal (n=35, Q_MI=444.8mb) under 200x WIDTH_PRESERVED_DEALT & 200x
    KIND_STRATIFIED_DEALT + PLANT_SECTOR calibration:
      (1) Complete 35-item table (ring, place, angle, text, CANON_A (P,M,E), K=3 & K=4 paradigm,
          tail(M), nearest beak v, nearest centre label).
      (2) Exact L1O (all 31/35 items) & L2O (all C(n,2) pairs + paired 200x nulls on top
          influential removals) for Q_MI and F1_coEndDist.
      (3) Look-elsewhere angular phase scan phi in [0, 87] step 3 deg (max_phi Q_MI(phi) vs
          max_phi distribution over 200x WIDTH & KIND DEALT) + fixed drawn quadrants (R2 starts,
          4 R2 beaks v, centre 4A, centre 4B — zero phase tuning).
      (4) Both classification axes on f57v: W18 K=3 (C0..C2), K=4 (C0..C3), and orthogonal
          stem-only tail(M) / tail-paradigm, each calibrated against PLANT_SECTOR.
  - Part 1B: Spatial scale ladder S1..S6 decomposition for E (ZL & IT, raw B & REGLUE_LRS(B),
    plus BALNEO/STARS/H2/H3 & clean anchors f66r, f85r1):
      (1) Side-by-side S1..S6 for P(E1=E2 | SAME_M), P(E1=E2 | DIFF_M, SAME_C),
          P(E1=E2 | DIFF_M, ANY), P(C_end1=C_end2 | DIFF_M), and P(C_stem1=C_stem2 | DIFF_M)
          vs 100x paired nulls (GLOBAL_E|M, WSEC_E|M, WFOL_E|M).
      (2) Deconvolution of global folio/paragraph marginal E-drift vs stem-specific (M,E)
          coupling via (a) exact 100x WFOL_PERM_E_WITHIN_C & WPARA_PERM_E_WITHIN_C nulls,
          (b) stem-excess Delta_M = P(E=E|SAME_M) - P(E=E|DIFF_M,SAME_C), and (c) marginal-
          reweighted independent stem x folio / stem x para product expectation models.
      (3) Concrete folio/paragraph E-drift examples on clean anchors f66r & f85r1 vs B mean.
  - Part 2: 3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO core homophones, 0% CANON_A
    leak) encoders over authentic 15th-c Latin evaluated against the complete 19-metric scorecard
    + I(M;E), I(tail;E), N_eff(E|M), and S1..S6 for M, E|SAME_M, E|DIFF_M:
      1. FOLIO_DRIFT_E_ABBREV_RT (LOSSY_ABBREV_BOUND on ~1,750 abbr stems; slow bifolio shift
         s_fol = bif_idx mod 4 across 4 shared C0..C3 paradigms + E-clitic + calibrated B<->G).
      2. SUBWORD_SYLL_PME_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin; syllabic 1-3 piece split
         ~1.6 B-words/Latin word, 1:1 subword core M with tail(M)->C0..C3 paradigm, (rem,cont)->E,
         free L1-seam P + E-clitic + word-preserving calibrated B<->G).
      3. TAIL_SHARED_MORPH_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin; 1:1 word + ~10% E-clitic,
         deterministic (onset/prefix -> L1-seam-ordered P, stem -> 1:1 M with tail(M)->C0..C3,
         inflection/end -> shared C0..C3 paradigm E), zero line rotator q_t + calibrated B<->G).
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
w18 = _load_mod("w18_mod", "runs/neon_astrolab/2027-01-01_em_paradigm_and_stateful_suffix_wheel/machine.py")

SEED = 20270101 + 1919
LAGS = (1, 2, 3, 4, 5, 6)
CLITIC_SET = w17.CLITIC_SET
CLITIC_BY_FE = w17.CLITIC_BY_FE
VOWELS = set("aeiouy")


def is_canon_a_clean(tok: str) -> bool:
    if not tok:
        return False
    pr, m, en = w9.canon_pme_split(tok, "CANON_A")
    return pr + m + en == w9.unpack_bench_state(tok)


def mi_bits_arrays(x: np.ndarray, y: np.ndarray, nx: int, ny: int) -> float:
    n = len(x)
    if n <= 0:
        return 0.0
    joint = np.bincount(x * ny + y, minlength=nx * ny).reshape(nx, ny).astype(np.float64)
    px = joint.sum(axis=1, keepdims=True)
    py = joint.sum(axis=0, keepdims=True)
    mask = joint > 0
    num = joint[mask] * n
    den = (px * py)[mask]
    return float(np.sum((joint[mask] / n) * np.log2(num / den)))


def quadrant_ids_from_bounds(angles: np.ndarray, bounds: list[float]) -> np.ndarray:
    q0 = bounds[0]
    rel = (angles - q0) % 360.0
    b = [((q - q0) % 360.0) for q in bounds]
    b_sorted = sorted(b)
    q = np.zeros(len(angles), dtype=np.int64)
    for qi in range(1, 4):
        q += (rel >= b_sorted[qi]).astype(np.int64)
    return q


def build_paradigm_maps(
    b_by_fol: dict[str, list[list[list[str]]]],
    min_freq: int = 20,
) -> dict[str, object]:
    """
    Quietly computes exact W18 K=3 & K=4 spherical k-means paradigms, ending->cluster maps,
    leak-free stem->C4 maps (via K=4 k-means for freq>=20 and tail(M) centroid fallback for
    rare stems), co-ending pair weights, and tail(M)->C4 paradigm mapping.
    """
    pairs = w18.extract_stem_end_pairs_voynich(b_by_fol, collapse_e=False)
    by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    by_tail: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for m, e in pairs:
        by_m[m][e] += 1
        by_tail[w18.m_tail_canon(m)][e] += 1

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

    clusters_by_k: dict[int, list[dict[str, object]]] = {}
    stem_to_c: dict[int, dict[str, int]] = {}
    end_to_c: dict[int, dict[str, int]] = {}
    tail_to_c: dict[int, dict[str, int]] = {}

    for k in (3, 4):
        labels, _ = w18.spherical_kmeans(U, k, n_init=25, seed=w18.SEED)
        cl_info = []
        for j in range(k):
            idxs = [i for i in range(len(stems)) if labels[i] == j]
            tok_sum = sum(int(wts[i]) for i in idxs)
            prof = np.zeros(len(ends), dtype=np.float64)
            for i in idxs:
                prof += wts[i] * P[i]
            prof /= max(1e-12, float(prof.sum()))
            cl_info.append({"orig_cid": j, "idxs": idxs, "tok_sum": tok_sum, "prof": prof})
        cl_info.sort(key=lambda x: -int(x["tok_sum"]))
        clusters_by_k[k] = cl_info

        # Map sorted cluster indices
        s2c: dict[str, int] = {}
        prof_mat = np.zeros((k, len(ends)), dtype=np.float64)
        for new_ci, inf in enumerate(cl_info):
            prof_mat[new_ci] = inf["prof"]
            for i in inf["idxs"]:
                s2c[stems[i]] = new_ci
        prof_u = prof_mat / np.maximum(np.linalg.norm(prof_mat, axis=1, keepdims=True), 1e-12)

        # Tail -> C via cosine similarity of global p(E|tail) to cluster centroids
        t2c: dict[str, int] = {}
        for tl, ec in by_tail.items():
            vec = np.zeros(len(ends), dtype=np.float64)
            tot = sum(ec.values())
            for e, c in ec.items():
                if e in e2i:
                    vec[e2i[e]] = c / max(1, tot)
            nv = float(np.linalg.norm(vec))
            if nv > 1e-12:
                t2c[tl] = int(np.argmax(prof_u @ (vec / nv)))
            else:
                t2c[tl] = 0
        tail_to_c[k] = t2c

        # Leak-free full stem->C map: freq>=20 uses k-means cluster; rare stems use tail(M)->C
        full_s2c: dict[str, int] = {}
        for m in by_m:
            if m in s2c:
                full_s2c[m] = s2c[m]
            else:
                full_s2c[m] = t2c.get(w18.m_tail_canon(m), 0)
        stem_to_c[k] = full_s2c

        e2c: dict[str, int] = {}
        for ei, e in enumerate(ends):
            e2c[e] = max(range(k), key=lambda ci: float(cl_info[ci]["prof"][ei]))
        end_to_c[k] = e2c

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

    # Tail co-occurrence matrix: cosine similarity of p(E|tail1) and p(E|tail2)
    tail_profs: dict[str, np.ndarray] = {}
    for tl, ec in by_tail.items():
        vec = np.zeros(len(ends), dtype=np.float64)
        tot = sum(ec.values())
        for e, c in ec.items():
            if e in e2i:
                vec[e2i[e]] = c / max(1, tot)
        nv = float(np.linalg.norm(vec))
        if nv > 1e-12:
            tail_profs[tl] = vec / nv

    return {
        "ends": ends,
        "clusters_by_k": clusters_by_k,
        "stem_to_c": stem_to_c,
        "end_to_c": end_to_c,
        "tail_to_c": tail_to_c,
        "co_end": dict(co_end),
        "tail_profs": tail_profs,
        "by_tail": by_tail,
    }


# ======================================================================================
# PART 1A: HARD FORENSIC, JACKKNIFE (L1O/L2O) & LOOK-ELSEWHERE AUDIT OF f57v SECTORS
# ======================================================================================

def run_part1a_f57v_audit(pmaps: dict[str, object], n_null: int = 200, seed: int = SEED) -> dict[str, object]:
    print("\n=== PART 1A: HARD FORENSIC, JACKKNIFE & LOOK-ELSEWHERE AUDIT OF f57v SECTORS ===")
    raw_wheel = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    rings, qdeg = w18.load_corrected_f57v_rings()
    centre_items = raw_wheel["centre"]
    r2_beaks = [float(it["mid"]) for it in rings[2] if it["text"] == "v"]
    all_v_beaks = [
        (int(r), int(it["place"]), str(it["text"]), float(it["mid"]))
        for r in (1, 2, 3, 4)
        for it in rings[r]
        if "v" in str(it["text"])
    ]

    # Fixed drawn quadrant boundary sets (zero phase tuning)
    fixed_quads: dict[str, list[float]] = {
        "DRAWN_Q_R2START": list(qdeg),
        "DRAWN_R2_BEAKS_V": sorted(r2_beaks),
        "DRAWN_CENTRE_4A": [43.0, 124.0, 196.0, 255.0],
        "DRAWN_CENTRE_4B": [57.0, 135.0, 224.0, 334.0],
    }

    end_to_c3: dict[str, int] = pmaps["end_to_c"][3]
    end_to_c4: dict[str, int] = pmaps["end_to_c"][4]
    tail_to_c4: dict[str, int] = pmaps["tail_to_c"][4]
    co_end: dict[tuple[str, str], float] = pmaps["co_end"]
    tail_profs: dict[str, np.ndarray] = pmaps["tail_profs"]

    def parse_item(it: dict) -> dict[str, object] | None:
        txt = str(it["text"])
        if it.get("unwritten_in_b", False) or "@" in txt or "v" in txt or "x" in txt:
            return None
        pr, m, e = w9.canon_pme_split(txt, "CANON_A")
        if e == "" or e not in end_to_c3:
            return None
        tl = w18.m_tail_canon(m)
        return {
            "ring": int(it["ring"]),
            "place": int(it["place"]),
            "mid": float(it["mid"]),
            "span": float(it["span"]),
            "text": txt,
            "kind": str(it["kind"]),
            "P": pr,
            "M": m,
            "E": e,
            "C3": end_to_c3[e],
            "C4": end_to_c4[e],
            "tail": tl,
            "tail_C4": tail_to_c4.get(tl, -1),
        }

    # 1. Full 35-item table for R1+R3+R4
    valid_all: list[dict[str, object]] = []
    for r in (1, 3, 4):
        for it in rings[r]:
            rec = parse_item(it)
            if rec is not None:
                valid_all.append(rec)
    assert len(valid_all) == 35, f"Expected 35 valid R1+R3+R4 items, got {len(valid_all)}"
    valid_r13 = [x for x in valid_all if x["ring"] in (1, 3)]
    assert len(valid_r13) == 31, f"Expected 31 valid R1+R3 items, got {len(valid_r13)}"

    print("\n  [1A.1] Complete 35-item forensic table for R1+R3+R4 (sorted by ring, place):")
    print(
        f"    {'#':>2} {'Rng':>3} {'Pl':>2} {'Angle':>6} {'Text':<10} {'Kind':<4} "
        f"{'(P|M|E)':<14} {'C3':>2} {'C4':>2} {'tail':<5} {'tC4':>3} {'Q_R2':>4} "
        f"{'NearBeak(dist)':<18} {'NearCentre(dist)':<18}"
    )
    print("    " + "-" * 116)
    for idx, rec in enumerate(valid_all):
        ang = float(rec["mid"])
        q_idx = int(quadrant_ids_from_bounds(np.array([ang]), qdeg)[0])
        nb = min(all_v_beaks, key=lambda b: w18.circ_dist_deg(ang, b[3]))
        nb_d = w18.circ_dist_deg(ang, nb[3])
        nc = min(centre_items, key=lambda c: w18.circ_dist_deg(ang, float(c["angle"])))
        nc_d = w18.circ_dist_deg(ang, float(nc["angle"]))
        pme_s = f"{rec['P']}|{rec['M']}|{rec['E']}"
        print(
            f"    {idx:2d} R{rec['ring']:1d}  {int(rec['place']):2d} {ang:6.1f} {str(rec['text']):<10} {str(rec['kind']):<4} "
            f"{pme_s:<14} C{rec['C3']} C{rec['C4']} {str(rec['tail']):<5} tC{rec['tail_C4']}   Q{q_idx} "
            f"R{nb[0]}:{nb[1]}({nb[2]},{nb_d:4.1f}d)   {nc['text']}({nc_d:4.1f}d)"
        )

    # Vectorized evaluator for arbitrary subset of parsed items & arbitrary class axis
    def eval_axis(
        items: list[dict[str, object]],
        axis_key: str,
        n_cls: int,
        quad_bounds: list[float],
        use_tail_f1: bool = False,
        do_phase_scan: bool = False,
        do_f1: bool = True,
    ) -> dict[str, float]:
        n = len(items)
        if n < 4:
            return {"f1": 90.0, "rayleigh": 0.0, "qmi": 0.0, "max_phi_qmi": 0.0, "best_phi": 0.0}
        angs = np.array([float(x["mid"]) for x in items], dtype=np.float64)
        cls_arr = np.array([int(x[axis_key]) for x in items], dtype=np.int64)

        f1 = 90.0
        if do_f1:
            diff = np.abs(angs[:, None] - angs[None, :]) % 360.0
            cdist = np.minimum(diff, 360.0 - diff)
            wmat = np.zeros((n, n), dtype=np.float64)
            if not use_tail_f1:
                es = [str(x["E"]) for x in items]
                for i in range(n):
                    ei = es[i]
                    for j in range(i + 1, n):
                        ej = es[j]
                        if ei != ej:
                            key = (ei, ej) if ei < ej else (ej, ei)
                            w = co_end.get(key, 0.0)
                            if w > 0.0:
                                wmat[i, j] = w
            else:
                tls = [str(x["tail"]) for x in items]
                for i in range(n):
                    pi = tail_profs.get(tls[i])
                    if pi is None:
                        continue
                    for j in range(i + 1, n):
                        if tls[i] == tls[j]:
                            continue
                        pj = tail_profs.get(tls[j])
                        if pj is not None:
                            cs = float(np.dot(pi, pj))
                            if cs > 0.5:
                                wmat[i, j] = cs
            den = float(wmat.sum())
            f1 = float((wmat * cdist).sum() / den) if den > 1e-9 else 90.0

        # Rayleigh R across classes
        r_num = 0.0
        r_den = 0
        rads = np.radians(angs)
        for c in range(n_cls):
            mask = cls_arr == c
            cnt = int(mask.sum())
            if cnt >= 2:
                r_num += float(math.hypot(float(np.cos(rads[mask]).sum()), float(np.sin(rads[mask]).sum())))
                r_den += cnt
        ray = r_num / max(1, r_den)

        # Fixed quadrant MI
        qids = quadrant_ids_from_bounds(angs, quad_bounds)
        qmi = 1000.0 * mi_bits_arrays(cls_arr, qids, n_cls, 4)

        best_q = -1.0
        best_p = 0.0
        if do_phase_scan:
            for phi in range(0, 90, 3):
                q_phi = (((angs - phi) % 360.0) // 90.0).astype(np.int64)
                v = 1000.0 * mi_bits_arrays(cls_arr, q_phi, n_cls, 4)
                if v > best_q:
                    best_q = v
                    best_p = float(phi)

        return {"f1": f1, "rayleigh": ray, "qmi": qmi, "max_phi_qmi": best_q, "best_phi": best_p}

    # Pre-generate 200x WIDTH_PRESERVED_DEALT & 200x KIND_STRATIFIED_DEALT rings once
    rng_w = random.Random(seed + 101)
    rng_k = random.Random(seed + 202)
    dealt_pools: dict[str, list[dict[int, list[dict]]]] = {"WIDTH": [], "KIND": []}
    for _ in range(n_null):
        dw = {r: w18.deal_ring_preserve_width(rings[r], rng_w) for r in (1, 3, 4)}
        dk = {r: w18.deal_ring_kind_stratified(rings[r], rng_k) for r in (1, 3, 4)}
        dealt_pools["WIDTH"].append(dw)
        dealt_pools["KIND"].append(dk)

    # Pre-parse dealt pools into item dicts keyed by (ring, place) / text for fast L1O & L2O
    def parse_ring_subset(rdict: dict[int, list[dict]], rids: tuple[int, ...]) -> list[dict[str, object]]:
        out = []
        for r in rids:
            for it in rdict[r]:
                rec = parse_item(it)
                if rec is not None:
                    out.append(rec)
        return out

    dealt_parsed: dict[tuple[str, tuple[int, ...]], list[list[dict[str, object]]]] = {}
    for nname in ("WIDTH", "KIND"):
        for rids in ((1, 3), (1, 3, 4)):
            dealt_parsed[(nname, rids)] = [parse_ring_subset(d, rids) for d in dealt_pools[nname]]

    # Build PLANT_SECTOR calibration rings for BOTH axes: C4 (ending paradigm) and tail_C4 (stem tail)
    def build_plant_axis(axis_key: str) -> dict[int, list[dict]]:
        planted: dict[int, list[dict]] = {}
        for r in (1, 3, 4):
            its = list(rings[r])

            def key_fn(it: dict) -> tuple[int, str]:
                p = parse_item(it)
                return (int(p[axis_key]) if p is not None else 9, str(it["text"]))

            its.sort(key=key_fn)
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

    plant_c3 = build_plant_axis("C3")
    plant_c4 = build_plant_axis("C4")
    plant_t4 = build_plant_axis("tail_C4")

    def zp_stats(obs_v: float, dist: list[float], lower: bool = False) -> tuple[float, float, int]:
        mu = statistics.fmean(dist)
        sd = statistics.stdev(dist) if len(dist) > 1 else 1e-9
        z = ((mu - obs_v) if lower else (obs_v - mu)) / max(1e-9, sd)
        p = sum(1 for x in dist if (x <= obs_v if lower else x >= obs_v))
        return mu, z, p

    # 2. Look-elsewhere phase scan + fixed drawn quadrants across C3 (W18), C4 (4-paradigm), and tail_C4 (orthogonal)
    print(f"\n  [1A.2] Fixed drawn quadrants & look-elsewhere max_phi Q_MI (phi=0..87 step 3, {n_null}x WIDTH & KIND DEALT):")
    audit_summary: dict[str, object] = {}
    for axis_lbl, axis_key, n_cls, use_tf1, plant_src in (
        ("W18_K3(C0..C2)", "C3", 3, False, plant_c3),
        ("PAR_K4(C0..C3)", "C4", 4, False, plant_c4),
        ("TAIL_M(tC0..tC3)", "tail_C4", 4, True, plant_t4),
    ):
        print(f"\n    === Axis: {axis_lbl} ===")
        for set_name, rids, src_rings in (
            ("R1+R3(n=31)", (1, 3), rings),
            ("R1+R3+R4(n=35)", (1, 3, 4), rings),
            ("PLANT_SECTOR(n=35)", (1, 3, 4), plant_src),
        ):
            obs_items = parse_ring_subset(src_rings, rids)
            is_plant = set_name.startswith("PLANT")
            # Evaluate on all 4 fixed quadrant sets + look-elsewhere max_phi + F1 + Rayleigh
            obs_base = eval_axis(obs_items, axis_key, n_cls, qdeg, use_tail_f1=use_tf1, do_phase_scan=True)
            obs_q_fixed: dict[str, float] = {}
            for qn, qb in fixed_quads.items():
                angs = np.array([float(x["mid"]) for x in obs_items], dtype=np.float64)
                ca = np.array([int(x[axis_key]) for x in obs_items], dtype=np.int64)
                obs_q_fixed[qn] = 1000.0 * mi_bits_arrays(ca, quadrant_ids_from_bounds(angs, qb), n_cls, 4)

            print(
                f"      [{set_name:<18}] F1={obs_base['f1']:5.1f}d R={obs_base['rayleigh']:.3f} | "
                f"Q_R2={obs_q_fixed['DRAWN_Q_R2START']:5.1f} Q_BEAK={obs_q_fixed['DRAWN_R2_BEAKS_V']:5.1f} "
                f"Q_C4A={obs_q_fixed['DRAWN_CENTRE_4A']:5.1f} Q_C4B={obs_q_fixed['DRAWN_CENTRE_4B']:5.1f} | "
                f"max_phi={obs_base['max_phi_qmi']:5.1f}mb@{obs_base['best_phi']:.0f}d"
            )
            for nname in ("WIDTH", "KIND"):
                dp = dealt_parsed[(nname, rids)]
                d_f1, d_r, d_maxp = [], [], []
                d_qf: dict[str, list[float]] = {qn: [] for qn in fixed_quads}
                for items_d in dp:
                    st = eval_axis(items_d, axis_key, n_cls, qdeg, use_tail_f1=use_tf1, do_phase_scan=True)
                    d_f1.append(st["f1"])
                    d_r.append(st["rayleigh"])
                    d_maxp.append(st["max_phi_qmi"])
                    angs_d = np.array([float(x["mid"]) for x in items_d], dtype=np.float64)
                    ca_d = np.array([int(x[axis_key]) for x in items_d], dtype=np.int64)
                    for qn, qb in fixed_quads.items():
                        d_qf[qn].append(1000.0 * mi_bits_arrays(ca_d, quadrant_ids_from_bounds(angs_d, qb), n_cls, 4))

                m_f1, z_f1, p_f1 = zp_stats(obs_base["f1"], d_f1, True)
                m_r, z_r, p_r = zp_stats(obs_base["rayleigh"], d_r, False)
                m_mp, z_mp, p_mp = zp_stats(obs_base["max_phi_qmi"], d_maxp, False)
                qf_strs = []
                for qn in ("DRAWN_Q_R2START", "DRAWN_R2_BEAKS_V", "DRAWN_CENTRE_4A", "DRAWN_CENTRE_4B"):
                    _, zq, pq = zp_stats(obs_q_fixed[qn], d_qf[qn], False)
                    short = qn.replace("DRAWN_", "")
                    qf_strs.append(f"{short}(z={zq:+.1f},p={pq}/{n_null})")
                print(
                    f"        vs {nname:<5}: F1({m_f1:4.1f},z={z_f1:+.1f},p={p_f1:3d}) "
                    f"R(z={z_r:+.1f},p={p_r:3d}) max_phi({m_mp:5.1f},z={z_mp:+.1f},p={p_mp:3d}) | "
                    + " ".join(qf_strs)
                )
                if not is_plant:
                    audit_summary[(axis_lbl, set_name, nname)] = {
                        "f1": obs_base["f1"],
                        "f1_p": p_f1,
                        "f1_z": z_f1,
                        "q_r2": obs_q_fixed["DRAWN_Q_R2START"],
                        "q_r2_p": zp_stats(obs_q_fixed["DRAWN_Q_R2START"], d_qf["DRAWN_Q_R2START"])[2],
                        "q_beak": obs_q_fixed["DRAWN_R2_BEAKS_V"],
                        "q_beak_p": zp_stats(obs_q_fixed["DRAWN_R2_BEAKS_V"], d_qf["DRAWN_R2_BEAKS_V"])[2],
                        "max_phi": obs_base["max_phi_qmi"],
                        "max_phi_p": p_mp,
                        "max_phi_z": z_mp,
                    }

    # Also test raw tail(M) directly (top-5 frequent tails + OTHER) on R1+R3+R4
    tl_cnt = collections.Counter(str(x["tail"]) for x in valid_all)
    top_tls = [t for t, _ in tl_cnt.most_common(4)]
    tl_map = {t: i for i, t in enumerate(top_tls)}
    for rdict_list in ([valid_r13, valid_all],):
        for x in valid_all:
            x["raw_tail_cls"] = tl_map.get(str(x["tail"]), 4)
    for nname in ("WIDTH", "KIND"):
        for rids in ((1, 3), (1, 3, 4)):
            for items_d in dealt_parsed[(nname, rids)]:
                for x in items_d:
                    x["raw_tail_cls"] = tl_map.get(str(x["tail"]), 4)
    obs_rt35 = eval_axis(valid_all, "raw_tail_cls", 5, qdeg, use_tail_f1=True, do_phase_scan=True)
    d_rt_w = [eval_axis(itd, "raw_tail_cls", 5, qdeg, use_tail_f1=True, do_phase_scan=True) for itd in dealt_parsed[("WIDTH", (1, 3, 4))]]
    d_rt_k = [eval_axis(itd, "raw_tail_cls", 5, qdeg, use_tail_f1=True, do_phase_scan=True) for itd in dealt_parsed[("KIND", (1, 3, 4))]]
    _, z_rw, p_rw = zp_stats(obs_rt35["qmi"], [d["qmi"] for d in d_rt_w])
    _, z_rk, p_rk = zp_stats(obs_rt35["qmi"], [d["qmi"] for d in d_rt_k])
    _, z_mpw, p_mpw = zp_stats(obs_rt35["max_phi_qmi"], [d["max_phi_qmi"] for d in d_rt_w])
    _, z_mpk, p_mpk = zp_stats(obs_rt35["max_phi_qmi"], [d["max_phi_qmi"] for d in d_rt_k])
    print(
        f"\n    Raw top-4 tail(M)+OTHER ({top_tls}) on R1+R3+R4: Q_R2={obs_rt35['qmi']:.1f}mb "
        f"(WIDTH z={z_rw:+.1f} p={p_rw}/{n_null}, KIND z={z_rk:+.1f} p={p_rk}/{n_null}) | "
        f"max_phi={obs_rt35['max_phi_qmi']:.1f}mb (WIDTH z={z_mpw:+.1f} p={p_mpw}/{n_null}, KIND z={z_mpk:+.1f} p={p_mpk}/{n_null})"
    )

    # 3. Leave-1-out and Leave-2-out jackknife on R1+R3 (n=31) and R1+R3+R4 (n=35) for BOTH W18 K=3 and K=4
    print(f"\n  [1A.3] Leave-1-out (all items) & Leave-2-out (all pairs + 200x nulls on worst/median) jackknife:")

    def precompute_deal_mats(items: list[dict[str, object]], axis_key: str) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, list[tuple[int, str]]]:
        n = len(items)
        angs = np.array([float(x["mid"]) for x in items], dtype=np.float64)
        cls_arr = np.array([int(x[axis_key]) for x in items], dtype=np.int64)
        qids = quadrant_ids_from_bounds(angs, qdeg)
        diff = np.abs(angs[:, None] - angs[None, :]) % 360.0
        cdist = np.minimum(diff, 360.0 - diff)
        wmat = np.zeros((n, n), dtype=np.float64)
        es = [str(x["E"]) for x in items]
        for i in range(n):
            ei = es[i]
            for j in range(i + 1, n):
                ej = es[j]
                if ei != ej:
                    key = (ei, ej) if ei < ej else (ej, ei)
                    w = co_end.get(key, 0.0)
                    if w > 0.0:
                        wmat[i, j] = w
                        wmat[j, i] = w
        keys = [(int(x["ring"]), str(x["text"])) for x in items]
        return cls_arr, qids, wmat, wmat * cdist, keys

    def eval_drop_fast(
        cls_arr: np.ndarray,
        qids: np.ndarray,
        wmat: np.ndarray,
        wdmat: np.ndarray,
        drop_idxs: tuple[int, ...],
        n_cls: int,
    ) -> tuple[float, float]:
        n = len(cls_arr)
        keep = np.ones(n, dtype=bool)
        for di in drop_idxs:
            keep[di] = False
        qmi = 1000.0 * mi_bits_arrays(cls_arr[keep], qids[keep], n_cls, 4)
        den = float(wmat[np.ix_(keep, keep)].sum())
        num = float(wdmat[np.ix_(keep, keep)].sum())
        f1 = (num / den) if den > 1e-9 else 90.0
        return qmi, f1

    for axis_lbl, axis_key, n_cls in (("W18_K3(C0..C2)", "C3", 3), ("PAR_K4(C0..C3)", "C4", 4)):
        for set_name, rids, obs_items in (("R1+R3(n=31)", (1, 3), valid_r13), ("R1+R3+R4(n=35)", (1, 3, 4), valid_all)):
            n = len(obs_items)
            obs_c, obs_q, obs_w, obs_wd, obs_keys = precompute_deal_mats(obs_items, axis_key)
            full_qmi, full_f1 = eval_drop_fast(obs_c, obs_q, obs_w, obs_wd, (), n_cls)
            pre_nulls = {
                nname: [precompute_deal_mats(itd, axis_key) for itd in dealt_parsed[(nname, rids)]]
                for nname in ("WIDTH", "KIND")
            }

            l1_rows = []
            for i in range(n):
                drop_key = obs_keys[i]
                qmi_i, f1_i = eval_drop_fast(obs_c, obs_q, obs_w, obs_wd, (i,), n_cls)
                pw_q, pk_q, pw_f1, pk_f1 = 0, 0, 0, 0
                for nname in ("WIDTH", "KIND"):
                    pq, pf = 0, 0
                    for dc, dq, dw, dwd, dkeys in pre_nulls[nname]:
                        d_idx = dkeys.index(drop_key)
                        dqm, df1 = eval_drop_fast(dc, dq, dw, dwd, (d_idx,), n_cls)
                        if dqm >= qmi_i:
                            pq += 1
                        if df1 <= f1_i:
                            pf += 1
                    if nname == "WIDTH":
                        pw_q, pw_f1 = pq, pf
                    else:
                        pk_q, pk_f1 = pq, pf
                l1_rows.append({
                    "idx": i,
                    "tag": f"R{obs_items[i]['ring']}:{obs_items[i]['place']}({obs_items[i]['text']}/-{obs_items[i]['E']}/C{obs_items[i][axis_key]})",
                    "qmi": qmi_i,
                    "f1": f1_i,
                    "pw_q": pw_q,
                    "pk_q": pk_q,
                    "pw_f1": pw_f1,
                    "pk_f1": pk_f1,
                })

            q_vals = [r["qmi"] for r in l1_rows]
            f1_vals = [r["f1"] for r in l1_rows]
            pwq_vals = [r["pw_q"] for r in l1_rows]
            pkq_vals = [r["pk_q"] for r in l1_rows]
            pwf_vals = [r["pw_f1"] for r in l1_rows]
            pkf_vals = [r["pk_f1"] for r in l1_rows]

            print(f"\n    [{axis_lbl} | {set_name}] Full: Q_MI={full_qmi:.1f}mb, F1={full_f1:.1f}deg")
            print(
                f"      L1O Q_MI : min={min(q_vals):.1f} med={statistics.median(q_vals):.1f} max={max(q_vals):.1f}mb | "
                f"p_WIDTH min/med/max={min(pwq_vals)}/{int(statistics.median(pwq_vals))}/{max(pwq_vals)}/{n_null} | "
                f"p_KIND={min(pkq_vals)}/{int(statistics.median(pkq_vals))}/{max(pkq_vals)}/{n_null} "
                f"(p<=0.05 in {sum(1 for v in pwq_vals if v<=10)}/{n} W, {sum(1 for v in pkq_vals if v<=10)}/{n} K)"
            )
            worst_q = sorted(l1_rows, key=lambda r: r["qmi"])[:4]
            print("        Top-4 Q_MI-dropping L1O: " + "; ".join(f"{r['tag']}->{r['qmi']:.1f}(p={r['pw_q']}/{r['pk_q']})" for r in worst_q))
            print(
                f"      L1O F1   : min={min(f1_vals):.1f} med={statistics.median(f1_vals):.1f} max={max(f1_vals):.1f}deg | "
                f"p_WIDTH min/med/max={min(pwf_vals)}/{int(statistics.median(pwf_vals))}/{max(pwf_vals)}/{n_null} | "
                f"p_KIND={min(pkf_vals)}/{int(statistics.median(pkf_vals))}/{max(pkf_vals)}/{n_null} "
                f"(p<=0.05 in {sum(1 for v in pwf_vals if v<=10)}/{n} W, {sum(1 for v in pkf_vals if v<=10)}/{n} K)"
            )
            worst_f1 = sorted(l1_rows, key=lambda r: -r["f1"])[:4]
            print("        Top-4 F1-worsening L1O : " + "; ".join(f"{r['tag']}->{r['f1']:.1f}d(p={r['pw_f1']}/{r['pk_f1']})" for r in worst_f1))

            # Exhaustive L2O across all C(n,2) pairs (fast), then exact 200x nulls on worst + median pair
            l2_q: list[tuple[float, int, int]] = []
            l2_f1: list[tuple[float, int, int]] = []
            for i in range(n):
                for j in range(i + 1, n):
                    qm, ff = eval_drop_fast(obs_c, obs_q, obs_w, obs_wd, (i, j), n_cls)
                    l2_q.append((qm, i, j))
                    l2_f1.append((ff, i, j))
            l2_q.sort(key=lambda t: t[0])
            l2_f1.sort(key=lambda t: -t[0])

            def eval_l2_nulls(pair_i: int, pair_j: int, obs_qv: float, obs_fv: float) -> tuple[int, int, int, int]:
                ki = obs_keys[pair_i]
                kj = obs_keys[pair_j]
                res_p = []
                for nname in ("WIDTH", "KIND"):
                    pq, pf = 0, 0
                    for dc, dq, dw, dwd, dkeys in pre_nulls[nname]:
                        idx1 = dkeys.index(ki)
                        idx2 = next(k for k, dk in enumerate(dkeys) if dk == kj and k != idx1)
                        dqm, df1 = eval_drop_fast(dc, dq, dw, dwd, (idx1, idx2), n_cls)
                        if dqm >= obs_qv:
                            pq += 1
                        if df1 <= obs_fv:
                            pf += 1
                    res_p.extend([pq, pf])
                return res_p[0], res_p[2], res_p[1], res_p[3]

            q_min, qi1, qi2 = l2_q[0]
            q_med, qm1, qm2 = l2_q[len(l2_q) // 2]
            q_max = l2_q[-1][0]
            pw_qmin, pk_qmin, _, _ = eval_l2_nulls(qi1, qi2, q_min, 0.0)
            pw_qmed, pk_qmed, _, _ = eval_l2_nulls(qm1, qm2, q_med, 0.0)

            f_max, fi1, fi2 = l2_f1[0]
            f_med, fm1, fm2 = l2_f1[len(l2_f1) // 2]
            f_min = l2_f1[-1][0]
            _, _, pw_fmax, pk_fmax = eval_l2_nulls(fi1, fi2, 0.0, f_max)
            _, _, pw_fmed, pk_fmed = eval_l2_nulls(fm1, fm2, 0.0, f_med)

            print(
                f"      L2O Q_MI ({len(l2_q)} pairs): min={q_min:.1f}(p={pw_qmin}/{pk_qmin}) "
                f"med={q_med:.1f}(p={pw_qmed}/{pk_qmed}) max={q_max:.1f}mb | "
                f"worst pair=({obs_items[qi1]['text']},{obs_items[qi2]['text']})"
            )
            print(
                f"      L2O F1   ({len(l2_f1)} pairs): min={f_min:.1f} med={f_med:.1f}(p={pw_fmed}/{pk_fmed}) "
                f"max={f_max:.1f}d(p={pw_fmax}/{pk_fmax}) | "
                f"worst pair=({obs_items[fi1]['text']},{obs_items[fi2]['text']})"
            )

    return audit_summary


# ======================================================================================
# PART 1B: S1..S6 E-LADDER DECOMPOSITION (SAME_M vs DIFF_M & FOLIO MARGINAL DECONVOLUTION)
# ======================================================================================

def compute_e_ladder_4way(
    by_fol: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    stem_to_c4: dict[str, int],
    end_to_c4: dict[str, int],
    body_only: bool = True,
    n_null: int = 100,
    seed: int = SEED,
    label: str = "",
    run_deconv: bool = False,
    verify_exact: bool = False,
) -> dict[str, dict[str, float]]:
    """
    O(N) vectorized exact S1..S6 spatial scale ladder for 5 ending/paradigm agreement curves:
      (1) SAME_M:        P(E1==E2 | M1==M2)
      (2) DIFF_M_SAME_C: P(E1==E2 | M1!=M2, C_stem(M1)==C_stem(M2))
      (3) DIFF_M_ANY:    P(E1==E2 | M1!=M2)
      (4) CEND_DIFF_M:   P(C_end(E1)==C_end(E2) | M1!=M2)
      (5) CSTEM_DIFF_M:  P(C_stem(M1)==C_stem(M2) | M1!=M2)
    paired against 100x GLOBAL_E|M, WSEC_E|M, and WFOL_E|M nulls (fixed M positions).
    When run_deconv=True, also runs exact deconvolution of folio/para marginal E-drift vs
    stem-specific (M,E) coupling via WFOL_PERM_E_WITHIN_C, WPARA_PERM_E_WITHIN_C, and
    marginal-reweighted independent stem x folio / stem x para product models.
    """
    recs: list[tuple[str, str, int, int, str, int, str, str, str, int]] = []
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
                cs = stem_to_c4.get(m, 0)
                ce = end_to_c4.get(e, 0)
                recs.append((m, e, cs, ce, fol, para_uid, fm["leaf"], fm["bifolio"], fm["section"], pos))
            para_uid += 1

    n_rec = len(recs)
    m_vocab = sorted({r[0] for r in recs})
    e_vocab = sorted({r[1] for r in recs})
    m2i = {m: i for i, m in enumerate(m_vocab)}
    e2i = {e: i for i, e in enumerate(e_vocab)}
    n_e = max(1, len(e_vocab))
    n_c = 4

    m_arr = np.array([m2i[r[0]] for r in recs], dtype=np.int64)
    e_arr0 = np.array([e2i[r[1]] for r in recs], dtype=np.int64)
    cs_arr = np.array([r[2] for r in recs], dtype=np.int64)
    e_to_ce_arr = np.array([end_to_c4.get(e, 0) for e in e_vocab], dtype=np.int64)

    # Precompute static lag=1 and lag=2 adjacent pairs inside paragraphs (to subtract from para totals for S1 LAG>=3)
    lag12_a_list: list[int] = []
    lag12_b_list: list[int] = []
    for i in range(n_rec):
        pu = recs[i][5]
        if i + 1 < n_rec and recs[i + 1][5] == pu:
            lag12_a_list.append(i)
            lag12_b_list.append(i + 1)
        if i + 2 < n_rec and recs[i + 2][5] == pu:
            lag12_a_list.append(i)
            lag12_b_list.append(i + 2)
    l12_a = np.array(lag12_a_list, dtype=np.int64)
    l12_b = np.array(lag12_b_list, dtype=np.int64)
    l12_same_m = m_arr[l12_a] == m_arr[l12_b]
    l12_diff_m = ~l12_same_m
    l12_same_cs = cs_arr[l12_a] == cs_arr[l12_b]
    l12_diff_m_same_cs = l12_diff_m & l12_same_cs

    def encode_group(keys: list) -> np.ndarray:
        k2i: dict = {}
        arr = np.empty(len(keys), dtype=np.int64)
        for idx, k in enumerate(keys):
            v = k2i.get(k)
            if v is None:
                v = len(k2i)
                k2i[k] = v
            arr[idx] = v
        return arr

    g_p = encode_group([r[5] for r in recs])
    g_f = encode_group([r[4] for r in recs])
    g_l = encode_group([r[6] for r in recs])
    g_b = encode_group([r[7] for r in recs])
    g_s = encode_group([r[8] for r in recs])
    g_a = np.zeros(n_rec, dtype=np.int64)

    g_names = ("p", "f", "l", "b", "s", "a")
    g_list = (g_p, g_f, g_l, g_b, g_s, g_a)

    def c2(arr: np.ndarray) -> int:
        if len(arr) < 2:
            return 0
        cnt = np.bincount(arr)
        return int(np.sum(cnt * (cnt - 1) // 2))

    # Precompute compact scaled group keys for (G), (G, M), (G, C_stem)
    # Drop singleton (G, M) buckets (count == 1) since they can never form a pair -> 5x faster bincount!
    gm_dup_idx: list[np.ndarray] = []
    gm_scaled: list[np.ndarray] = []
    gm_c_scaled: list[np.ndarray] = []
    gc_scaled: list[np.ndarray] = []
    g_scaled_e: list[np.ndarray] = []
    g_scaled_ce: list[np.ndarray] = []
    tot_all_g: list[int] = []
    tot_sm_g: list[int] = []
    tot_sc_g: list[int] = []

    for g in g_list:
        tot_all_g.append(c2(g))
        gm = encode_group(list(zip(g.tolist(), m_arr.tolist())))
        gm_cnt = np.bincount(gm)
        tot_sm_g.append(int(np.sum(gm_cnt * (gm_cnt - 1) // 2)))
        dup_mask = gm_cnt[gm] >= 2
        d_idx = np.nonzero(dup_mask)[0]
        gm_sub = encode_group(gm[d_idx].tolist()) if len(d_idx) > 0 else np.empty(0, dtype=np.int64)
        gm_dup_idx.append(d_idx)
        gm_scaled.append(gm_sub * n_e)
        gm_c_scaled.append(gm_sub * n_c)

        gc = g * n_c + cs_arr
        tot_sc_g.append(c2(gc))
        gc_scaled.append(gc * n_e)

        g_scaled_e.append(g * n_e)
        g_scaled_ce.append(g * n_c)

    # Static denominators per spatial level S1..S6
    lvls = (
        "S1_SamePara_LAG3",
        "S2_SameFol_DiffPara",
        "S3_SameLeaf_rv",
        "S4_SameBif_DiffLeaf",
        "S5_DiffBif_SameSec",
        "S6_DiffSec",
    )

    l12_n_all = int(len(l12_a))
    l12_n_sm = int(l12_same_m.sum())
    l12_n_dm = l12_n_all - l12_n_sm
    l12_n_dm_sc = int(l12_diff_m_same_cs.sum())

    def diff_levels(vals: list[int], sub_l12: int) -> list[int]:
        return [
            vals[0] - sub_l12,
            vals[1] - vals[0],
            vals[2] - vals[1],
            vals[3] - vals[2],
            vals[4] - vals[3],
            vals[5] - vals[4],
        ]

    den_sm = diff_levels(tot_sm_g, l12_n_sm)
    den_dm = diff_levels([a - m for a, m in zip(tot_all_g, tot_sm_g)], l12_n_dm)
    den_dm_sc = diff_levels([c - m for c, m in zip(tot_sc_g, tot_sm_g)], l12_n_dm_sc)

    def eval_e(e_arr: np.ndarray) -> dict[str, list[float]]:
        ce_arr = e_to_ce_arr[e_arr]
        l12_eq_e = e_arr[l12_a] == e_arr[l12_b]
        l12_eq_ce = ce_arr[l12_a] == ce_arr[l12_b]

        l12_he_sm = int((l12_eq_e & l12_same_m).sum())
        l12_he_dm = int((l12_eq_e & l12_diff_m).sum())
        l12_he_dm_sc = int((l12_eq_e & l12_diff_m_same_cs).sum())
        l12_hce_dm = int((l12_eq_ce & l12_diff_m).sum())

        he_all_g = [c2(gs + e_arr) for gs in g_scaled_e]
        he_sm_g = [c2(gms + e_arr[didx]) for gms, didx in zip(gm_scaled, gm_dup_idx)]
        he_sc_g = [c2(gcs + e_arr) for gcs in gc_scaled]
        hce_all_g = [c2(gce + ce_arr) for gce in g_scaled_ce]

        # For C_end | DIFF_M: subtract pairs with SAME_M and same C_end
        hce_sm_g = [c2(gmcs + ce_arr[didx]) for gmcs, didx in zip(gm_c_scaled, gm_dup_idx)]

        num_sm = diff_levels(he_sm_g, l12_he_sm)
        num_dm = diff_levels([a - m for a, m in zip(he_all_g, he_sm_g)], l12_he_dm)
        num_dm_sc = diff_levels([c - m for c, m in zip(he_sc_g, he_sm_g)], l12_he_dm_sc)
        num_ce_dm = diff_levels([a - m for a, m in zip(hce_all_g, hce_sm_g)], l12_hce_dm)

        return {
            "SAME_M": [100.0 * num_sm[i] / max(1, den_sm[i]) for i in range(6)],
            "DIFF_M_SAME_C": [100.0 * num_dm_sc[i] / max(1, den_dm_sc[i]) for i in range(6)],
            "DIFF_M_ANY": [100.0 * num_dm[i] / max(1, den_dm[i]) for i in range(6)],
            "CEND_DIFF_M": [100.0 * num_ce_dm[i] / max(1, den_dm[i]) for i in range(6)],
            "CSTEM_DIFF_M": [100.0 * den_dm_sc[i] / max(1, den_dm[i]) for i in range(6)],
        }

    if verify_exact:
        # Cross-check O(N) bincount against naive O(N^2) on first 4 folios
        sub_fols = sorted(by_fol)[:4]
        sub_b = {f: by_fol[f] for f in sub_fols}
        chk = compute_e_ladder_4way(sub_b, meta, stem_to_c4, end_to_c4, body_only=body_only, n_null=0, label="")
        # Naive O(N^2)
        srecs = []
        pu = 0
        for f in sub_fols:
            fm = meta[f]
            ps = [p[1:] for p in sub_b[f] if len(p) > 1] if body_only else sub_b[f]
            for p in ps:
                if not p:
                    continue
                ws = [w for ln in p for w in ln]
                for pos, w in enumerate(ws):
                    _, m, e = w9.canon_pme_split(w, "CANON_A")
                    srecs.append((m, e, stem_to_c4.get(m, 0), end_to_c4.get(e, 0), f, pu, fm["leaf"], fm["bifolio"], fm["section"], pos))
                pu += 1
        hits = {k: [0] * 6 for k in ("sm", "dm_sc", "dm", "ce_dm")}
        tots = {k: [0] * 6 for k in ("sm", "dm_sc", "dm", "ce_dm")}
        for i in range(len(srecs)):
            ri = srecs[i]
            for j in range(i + 1, len(srecs)):
                rj = srecs[j]
                if ri[5] == rj[5]:
                    if abs(ri[9] - rj[9]) < 3:
                        continue
                    lv = 0
                elif ri[4] == rj[4]:
                    lv = 1
                elif ri[6] == rj[6]:
                    lv = 2
                elif ri[7] == rj[7]:
                    lv = 3
                elif ri[8] == rj[8]:
                    lv = 4
                else:
                    lv = 5
                eq_e = int(ri[1] == rj[1])
                eq_ce = int(ri[3] == rj[3])
                if ri[0] == rj[0]:
                    tots["sm"][lv] += 1
                    hits["sm"][lv] += eq_e
                else:
                    tots["dm"][lv] += 1
                    hits["dm"][lv] += eq_e
                    tots["ce_dm"][lv] += 1
                    hits["ce_dm"][lv] += eq_ce
                    if ri[2] == rj[2]:
                        tots["dm_sc"][lv] += 1
                        hits["dm_sc"][lv] += eq_e
        for lv_i, lv_name in enumerate(lvls):
            if tots["sm"][lv_i] > 0:
                assert abs(chk[lv_name]["SAME_M"] - 100.0 * hits["sm"][lv_i] / tots["sm"][lv_i]) < 1e-6
            if tots["dm_sc"][lv_i] > 0:
                assert abs(chk[lv_name]["DIFF_M_SAME_C"] - 100.0 * hits["dm_sc"][lv_i] / tots["dm_sc"][lv_i]) < 1e-6
            if tots["dm"][lv_i] > 0:
                assert abs(chk[lv_name]["DIFF_M_ANY"] - 100.0 * hits["dm"][lv_i] / tots["dm"][lv_i]) < 1e-6
                assert abs(chk[lv_name]["CEND_DIFF_M"] - 100.0 * hits["ce_dm"][lv_i] / tots["ce_dm"][lv_i]) < 1e-6

    obs = eval_e(e_arr0)
    out: dict[str, dict[str, float]] = {}
    for i, lv in enumerate(lvls):
        out[lv] = {
            "n_sm": float(den_sm[i]),
            "n_dm_sc": float(den_dm_sc[i]),
            "n_dm": float(den_dm[i]),
            "SAME_M": obs["SAME_M"][i],
            "DIFF_M_SAME_C": obs["DIFF_M_SAME_C"][i],
            "DIFF_M_ANY": obs["DIFF_M_ANY"][i],
            "CEND_DIFF_M": obs["CEND_DIFF_M"][i],
            "CSTEM_DIFF_M": obs["CSTEM_DIFF_M"][i],
        }
    if n_null <= 0:
        return out

    # Build shuffle groups for GLOBAL_E|M, WSEC_E|M, WFOL_E|M
    def build_groups(key_fn) -> list[np.ndarray]:
        d: dict = collections.defaultdict(list)
        for idx, r in enumerate(recs):
            d[key_fn(r)].append(idx)
        return [np.array(v, dtype=np.int64) for v in d.values() if len(v) >= 2]

    grp_glob = build_groups(lambda r: r[0])
    grp_wsec = build_groups(lambda r: (r[0], r[8]))
    grp_wfol = build_groups(lambda r: (r[0], r[4]))

    def run_null_perm(groups: list[np.ndarray], rseed: int) -> dict[str, np.ndarray]:
        rng = np.random.default_rng(rseed)
        res = {k: np.zeros((n_null, 6), dtype=np.float64) for k in ("SAME_M", "DIFF_M_SAME_C", "DIFF_M_ANY", "CEND_DIFF_M")}
        for rep in range(n_null):
            sh = e_arr0.copy()
            for idxs in groups:
                sh[idxs] = rng.permutation(sh[idxs])
            ev = eval_e(sh)
            for k in res:
                res[k][rep] = ev[k]
        return res

    n_glob = run_null_perm(grp_glob, seed + 1)
    n_wsec = run_null_perm(grp_wsec, seed + 2)
    n_wfol = run_null_perm(grp_wfol, seed + 3)

    if label:
        print(f"\n  --- 4-Way S1..S6 E-Ladder [{label}, {n_null}x nulls] ---")
        for metric in ("SAME_M", "DIFF_M_SAME_C", "DIFF_M_ANY", "CEND_DIFF_M"):
            print(f"    [{metric}]")
            for i, lv in enumerate(lvls):
                den = den_sm[i] if metric == "SAME_M" else (den_dm_sc[i] if metric == "DIFF_M_SAME_C" else den_dm[i])
                if den == 0:
                    continue
                op = obs[metric][i]
                parts = []
                for tag, nd in (("GLOB", n_glob), ("WSEC", n_wsec), ("WFOL", n_wfol)):
                    xs = nd[metric][:, i]
                    mu = float(xs.mean())
                    sd = float(xs.std(ddof=1)) if len(xs) > 1 else 1e-9
                    z = (op - mu) / max(1e-9, sd)
                    p = int((xs >= op).sum())
                    parts.append(f"{tag}={mu:5.2f}%(z={z:+5.1f},p={p:3d})")
                    out[lv][f"{metric}_{tag}_mu"] = mu
                    out[lv][f"{metric}_{tag}_z"] = z
                    out[lv][f"{metric}_{tag}_p"] = float(p)
                print(f"      {lv:<20} n={den:7d} | Obs={op:5.2f}% | " + " | ".join(parts))
        # Also print C_stem(M1)==C_stem(M2)|DIFF_M
        cs_str = " -> ".join(f"S{i+1}:{obs['CSTEM_DIFF_M'][i]:.2f}%" for i in range(6) if den_dm[i] > 0)
        print(f"    [CSTEM_DIFF_M] {cs_str}")

    if run_deconv:
        # Deconvolution of folio/para marginal E-drift vs stem-specific (M,E) coupling:
        # (A) Exact WFOL_PERM_E_WITHIN_C & WPARA_PERM_E_WITHIN_C (shuffles E across stems within (fol, C) / (para, C))
        grp_fc = build_groups(lambda r: (r[4], r[2]))
        grp_pc = build_groups(lambda r: (r[5], r[2]))
        n_fc = run_null_perm(grp_fc, seed + 4)
        n_pc = run_null_perm(grp_pc, seed + 5)

        # (B) Marginal-reweighted independent stem x folio & stem x para product model:
        #     q(e | m, unit) proportional to p_sec(e | m) * (p_unit(e | C) / p_sec(e | C)),
        #     preserving BOTH per-stem ending specificity AND exact folio/para marginal profile!
        sec_m_cnt: dict[tuple[str, int], np.ndarray] = {}
        sec_c_cnt: dict[tuple[str, int], np.ndarray] = {}
        fol_c_cnt: dict[tuple[str, int], np.ndarray] = {}
        par_c_cnt: dict[tuple[int, int], np.ndarray] = {}
        for idx, r in enumerate(recs):
            sec, fol, pu, mi, cs, ei = r[8], r[4], r[5], int(m_arr[idx]), r[2], int(e_arr0[idx])
            for dct, key in (
                (sec_m_cnt, (sec, mi)),
                (sec_c_cnt, (sec, cs)),
                (fol_c_cnt, (fol, cs)),
                (par_c_cnt, (pu, cs)),
            ):
                if key not in dct:
                    dct[key] = np.zeros(n_e, dtype=np.float64)
                dct[key][ei] += 1.0

        def run_marginal_product_null(use_para: bool, rseed: int) -> dict[str, np.ndarray]:
            rng = np.random.default_rng(rseed)
            cdf_mat = np.empty((n_rec, n_e), dtype=np.float64)
            q_cache: dict[tuple, np.ndarray] = {}
            for idx, r in enumerate(recs):
                u = r[5] if use_para else r[4]
                mi = int(m_arr[idx])
                sec, cs = r[8], r[2]
                key = (u, mi, sec, cs)
                cdf = q_cache.get(key)
                if cdf is None:
                    p_sm = sec_m_cnt[(sec, mi)] + 0.05
                    p_sm = p_sm / p_sm.sum()
                    p_sc = sec_c_cnt[(sec, cs)] + 0.5
                    p_sc = p_sc / p_sc.sum()
                    u_cnt = par_c_cnt[(u, cs)] if use_para else fol_c_cnt[(u, cs)]
                    p_uc = u_cnt + 0.5 * p_sc
                    p_uc = p_uc / p_uc.sum()
                    q = p_sm * (p_uc / np.maximum(p_sc, 1e-9))
                    q /= q.sum()
                    cdf = np.cumsum(q)
                    cdf[-1] = 1.0
                    q_cache[key] = cdf
                cdf_mat[idx] = cdf

            res = {k: np.zeros((n_null, 6), dtype=np.float64) for k in ("SAME_M", "DIFF_M_SAME_C", "DIFF_M_ANY")}
            for rep in range(n_null):
                u_draw = rng.random((n_rec, 1))
                sim_e = np.sum(cdf_mat < u_draw, axis=1).astype(np.int64)
                ev = eval_e(sim_e)
                for k in res:
                    res[k][rep] = ev[k]
            return res

        n_mfol = run_marginal_product_null(use_para=False, rseed=seed + 6)
        n_mpar = run_marginal_product_null(use_para=True, rseed=seed + 7)

        print(f"\n  --- Deconvolution of Global Folio/Para Marginal E-Drift vs Stem-Specific (M,E) [{label}] ---")
        print(
            f"    {'Level':<20} | {'Obs_SM':>6} {'WSEC':>6} {'Gain':>6} | "
            f"{'DiffM_SC_Gn':>11} {'Excess_DM':>9} | "
            f"{'FolMargPred':>11} (%exp) | {'ParaMargPred':>12} (%exp) | {'PermE|fC':>8} {'PermE|pC':>8}"
        )
        print("    " + "-" * 118)
        for i in range(4):
            lv = lvls[i]
            obs_sm = obs["SAME_M"][i]
            wsec_sm = float(n_wsec["SAME_M"][:, i].mean())
            gain_sm = obs_sm - wsec_sm

            obs_dmsc = obs["DIFF_M_SAME_C"][i]
            wsec_dmsc = float(n_wsec["DIFF_M_SAME_C"][:, i].mean())
            gain_dmsc = obs_dmsc - wsec_dmsc
            excess_m = gain_sm - gain_dmsc

            mfol_sm = float(n_mfol["SAME_M"][:, i].mean())
            mpar_sm = float(n_mpar["SAME_M"][:, i].mean())
            pct_fol = 100.0 * (mfol_sm - wsec_sm) / max(1e-6, gain_sm)
            pct_par = 100.0 * (mpar_sm - wsec_sm) / max(1e-6, gain_sm)

            pfc = float(n_fc["SAME_M"][:, i].mean())
            ppc = float(n_pc["SAME_M"][:, i].mean())
            print(
                f"    {lv:<20} | {obs_sm:5.2f}% {wsec_sm:5.2f}% {gain_sm:+5.2f}pp | "
                f"{gain_dmsc:+10.2f}pp {excess_m:+8.2f}pp | "
                f"{mfol_sm:5.2f}% ({pct_fol:5.1f}%) | {mpar_sm:6.2f}% ({pct_par:5.1f}%) | "
                f"{pfc:7.2f}% {ppc:7.2f}%"
            )
            out[lv]["gain_wsec_sm"] = gain_sm
            out[lv]["gain_wsec_dmsc"] = gain_dmsc
            out[lv]["excess_m_over_dmsc"] = excess_m
            out[lv]["pct_explained_fol_marg"] = pct_fol
            out[lv]["pct_explained_para_marg"] = pct_par

        # Also S1 over WFOL explicitly
        obs_s1 = obs["SAME_M"][0]
        wfol_s1 = float(n_wfol["SAME_M"][:, 0].mean())
        g_s1_wfol = obs_s1 - wfol_s1
        g_dmsc_s1_wfol = obs["DIFF_M_SAME_C"][0] - float(n_wfol["DIFF_M_SAME_C"][:, 0].mean())
        mpar_s1 = float(n_mpar["SAME_M"][:, 0].mean())
        mfol_s1 = float(n_mfol["SAME_M"][:, 0].mean())
        pct_s1_para = 100.0 * (mpar_s1 - mfol_s1) / max(1e-6, g_s1_wfol)
        print(
            f"    S1 over WFOL         | Obs={obs_s1:5.2f}% WFOL={wfol_s1:5.2f}% Gain={g_s1_wfol:+5.2f}pp | "
            f"DIFF_M_SC Gain={g_dmsc_s1_wfol:+5.2f}pp | ParaMarg(over FolMarg)={mpar_s1-mfol_s1:+5.2f}pp ({pct_s1_para:.1f}%)"
        )
        out["S1_OVER_WFOL"] = {
            "gain_sm": g_s1_wfol,
            "gain_dmsc": g_dmsc_s1_wfol,
            "para_marg_delta": mpar_s1 - mfol_s1,
            "pct_para_marg": pct_s1_para,
        }

    return out


def audit_clean_anchors_e_drift(
    b_zl: dict[str, list[list[list[str]]]],
    pmaps: dict[str, object],
) -> None:
    print("\n  --- Clean Anchors Folio & Paragraph E-Drift Audit (f66r vs f85r1 vs Currier B mean) ---")
    end_to_c4: dict[str, int] = pmaps["end_to_c"][4]
    b_ec = collections.Counter()
    b_c4 = collections.Counter()
    b_tot = 0
    for ps in b_zl.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    _, _, e = w9.canon_pme_split(w, "CANON_A")
                    b_ec[e] += 1
                    b_c4[end_to_c4.get(e, 0)] += 1
                    b_tot += 1
    top8_e = [e for e, _ in b_ec.most_common(8)]
    b_c4_s = " ".join(f"C{c}:{100*b_c4[c]/b_tot:.1f}%" for c in range(4))
    b_e_s = " ".join(f"-{e}:{100*b_ec[e]/b_tot:.1f}%" for e in top8_e)
    print(f"    B_ZL mean (n={b_tot:5d}) | {b_c4_s} | {b_e_s}")

    for page in ("f66r", "f85r1"):
        lines = harness.load_clean(page, min_words=3)
        ec = collections.Counter()
        c4 = collections.Counter()
        by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        tot = 0
        # Split into early/mid/late line chunks (~3 paragraph blocks)
        blocks: list[list[str]] = [[], [], []]
        n_l = len(lines)
        for li, cl in enumerate(lines):
            bi = min(2, (li * 3) // max(1, n_l))
            for raw_w in cl.words:
                for w in [x for x in raw_w.split(",") if x]:
                    _, m, e = w9.canon_pme_split(w, "CANON_A")
                    ec[e] += 1
                    c4[end_to_c4.get(e, 0)] += 1
                    by_m[m][e] += 1
                    blocks[bi].append(e)
                    tot += 1
        c4_s = " ".join(f"C{c}:{100*c4[c]/max(1,tot):.1f}%" for c in range(4))
        e_s = " ".join(f"-{e}:{100*ec[e]/max(1,tot):.1f}%" for e in top8_e)
        print(f"    {page:<9} (n={tot:5d}) | {c4_s} | {e_s}")
        for bi, bes in enumerate(blocks):
            bc = collections.Counter(bes)
            bt = max(1, len(bes))
            b_c4_blk = collections.Counter(end_to_c4.get(e, 0) for e in bes)
            print(
                f"      {page} blk{bi} (n={bt:3d}): "
                + " ".join(f"C{c}:{100*b_c4_blk[c]/bt:.0f}%" for c in range(4))
                + " | topE="
                + " ".join(f"-{e}:{100*c/bt:.0f}%" for e, c in bc.most_common(4))
            )
        # Concrete stem contrasts on anchor
        stem_ex = []
        for m in ("ch", "sh", "k", "t", "d", "she", "che"):
            if sum(by_m[m].values()) >= 4:
                mc = by_m[m]
                stem_ex.append(f"{m}({sum(mc.values())}):" + "/".join(f"-{e}:{c}" for e, c in mc.most_common(3)))
        print(f"      {page} key stems: " + " | ".join(stem_ex))


# ======================================================================================
# PART 2: 3 STRICTLY REVERSIBLE (200/200 RT, ZERO SAT, ZERO HOMOPHONES) ENCODERS
# ======================================================================================

# Tail-governed 4-paradigm partition matching Currier B's C0..C3:
#   C0: tail in {'k', 't'}             (Gallows) -> aiin, ar, ain, al, ...
#   C1: tail in {'ch', 'sh'}           (Bench)   -> edy, ey, dy, eey, ...
#   C2: tail in {'l', 'r', 'n'}        (Other)   -> y, dy, al, or, ...
#   C3: tail in {'p', 'f', 's', 'm', 'c'} (G/O)  -> ol, ody, s, or, ...
TAIL_TO_C_BANK: dict[str, int] = {
    "k": 0, "t": 0,
    "ch": 1, "sh": 1,
    "l": 2, "r": 2, "n": 2,
    "p": 3, "f": 3, "s": 3, "m": 3, "c": 3,
}

PARADIGM_C4_PRIMARY: dict[int, tuple[str, str, str, str]] = {
    0: ("aiin", "ar", "ain", "al"),
    1: ("edy", "ey", "dy", "eey"),
    2: ("y", "eedy", "or", "in"),
    3: ("ol", "ody", "s", "am"),
}


def build_tail_governed_core_banks(
    b_by_fol: dict[str, list[list[list[str]]]],
    need_c: dict[int, int],
) -> dict[int, list[str]]:
    """
    Builds 4 disjoint, 100% CANON_A-clean, CLITIC_SET-free core banks indexed by C in {0,1,2,3}
    such that every core M in bank C has tail(M) in TAIL_TO_C_BANK -> C deterministically
    (and C1 is 100% Bench, C0 is 100% Gallows, C2 is 100% Other, C3 is G/O mix).
    """
    probe_pe = (("", "aiin"), ("qo", "edy"), ("o", "y"), ("d", "ar"), ("s", "ol"), ("l", "s"))

    def safe_core_fast(m: str, full_check: bool = False) -> bool:
        if not m or re.search(r"(ch|sh)c([ktpf])h", m) or m[-1] in "eodai":
            return False
        if m in CLITIC_SET:
            return False
        # Avoid ambiguous prefix-stripping heads for synthetic cores
        if not full_check and m[0] in ("q", "o", "y", "d", "l", "r", "s"):
            return False
        tl = w18.m_tail_canon(m)
        if tl not in TAIL_TO_C_BANK:
            return False
        if full_check:
            for en in w9.CANON_ENDS_STR:
                w0 = m + en
                if w0 in CLITIC_SET or w9.canon_pme_split(w0, "CANON_A") != ("", m, en):
                    return False
                for pr in w9.P_POOL_A:
                    tok = pr + w0
                    if tok in CLITIC_SET or w9.canon_pme_split(tok, "CANON_A") != (pr, m, en):
                        return False
            return True
        for pr, en in probe_pe:
            tok = pr + m + en
            if tok in CLITIC_SET or w9.canon_pme_split(tok, "CANON_A") != (pr, m, en):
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

    banks: dict[int, list[str]] = {0: [], 1: [], 2: [], 3: []}
    seen: set[str] = set()

    # Prefer real Currier B cores first (full check)
    for m, _ in m_counts.most_common():
        if m in seen or not safe_core_fast(m, full_check=True):
            continue
        c = TAIL_TO_C_BANK[w18.m_tail_canon(m)]
        bgo = w18.m_bgo_class(m)
        if c == 1 and bgo != "B":
            continue
        if c == 0 and bgo != "G":
            continue
        if c == 2 and bgo != "O":
            continue
        if len(banks[c]) < need_c[c]:
            banks[c].append(m)
            seen.add(m)

    # Deterministic expansion per C bank (2-mid and 3-mid when needed)
    def fill_bank(c: int, heads: tuple[str, ...], mids: tuple[str, ...], tails: tuple[str, ...], req_bgo: str | None) -> None:
        for h in heads:
            for m1 in mids:
                if len(banks[c]) >= need_c[c]:
                    return
                for t in tails:
                    cand = h + m1 + t
                    if cand not in seen and safe_core_fast(cand, full_check=False):
                        if TAIL_TO_C_BANK[w18.m_tail_canon(cand)] == c and (req_bgo is None or w18.m_bgo_class(cand) == req_bgo):
                            banks[c].append(cand)
                            seen.add(cand)
                            if len(banks[c]) >= need_c[c]:
                                return
        for h in heads:
            for m1 in mids:
                for m2 in mids:
                    if len(banks[c]) >= need_c[c]:
                        return
                    for t in tails:
                        cand = h + m1 + m2 + t
                        if cand not in seen and safe_core_fast(cand, full_check=False):
                            if TAIL_TO_C_BANK[w18.m_tail_canon(cand)] == c and (req_bgo is None or w18.m_bgo_class(cand) == req_bgo):
                                banks[c].append(cand)
                                seen.add(cand)
                                if len(banks[c]) >= need_c[c]:
                                    return
        for h in heads:
            for m1 in mids[:10]:
                for m2 in mids[:10]:
                    for m3 in mids[:10]:
                        if len(banks[c]) >= need_c[c]:
                            return
                        for t in tails:
                            cand = h + m1 + m2 + m3 + t
                            if cand not in seen and safe_core_fast(cand, full_check=False):
                                if TAIL_TO_C_BANK[w18.m_tail_canon(cand)] == c and (req_bgo is None or w18.m_bgo_class(cand) == req_bgo):
                                    banks[c].append(cand)
                                    seen.add(cand)
                                    if len(banks[c]) >= need_c[c]:
                                        return

    fill_bank(
        0,
        ("k", "t", "ckh", "cth", "p", "f", "cph", "cfh"),
        ("e", "o", "ee", "eo", "a", "ol", "al", "or", "ar", "ke", "te", "ko", "to", "ch", "sh", "l", "r", "d"),
        ("k", "t"),
        "G",
    )
    fill_bank(
        1,
        ("ch", "sh"),
        ("e", "o", "ee", "eo", "a", "ol", "al", "or", "ar", "eeo", "eoe", "ch", "sh", "l", "r", "d", "s"),
        ("ch", "sh"),
        "B",
    )
    fill_bank(
        2,
        ("a", "e", "c", "m", "n", "i"),
        ("o", "e", "a", "l", "r", "s", "d", "n", "m", "ee", "eo", "ol", "al", "or", "ar", "od", "ed", "ai"),
        ("l", "r", "n"),
        "O",
    )
    fill_bank(
        3,
        ("k", "t", "p", "f", "ckh", "cth", "a", "e", "c", "m", "n"),
        ("e", "o", "ee", "eo", "a", "ol", "al", "or", "ar", "ke", "te", "ch", "sh", "l", "r", "d", "s"),
        ("p", "f", "s", "m", "c"),
        None,
    )

    for c in range(4):
        assert len(banks[c]) >= need_c[c], f"Bank C{c} short: {len(banks[c])} < {need_c[c]}"
        banks[c] = banks[c][: need_c[c]]
    return banks


def split_latin_syllables_lossless(w: str) -> list[str]:
    """
    Deterministic 100% lossless syllabic split of a raw Latin word into 1-3 pieces:
      len <= 5 -> 1 piece
      6..9     -> 2 pieces (at vowel-consonant boundary nearest midpoint)
      len >=10 -> 3 pieces (at vowel-consonant boundaries nearest 1/3, 2/3)
    Joining the pieces recovers w identically.
    """
    n = len(w)
    if n <= 5:
        return [w]
    cuts = [i for i in range(2, n - 1) if w[i - 1] in VOWELS and w[i] not in VOWELS]
    if n <= 9:
        c = min(cuts, key=lambda x: abs(x - n / 2.0)) if cuts else n // 2
        return [w[:c], w[c:]]
    t1, t2 = n / 3.0, 2.0 * n / 3.0
    if len(cuts) >= 2:
        c1_pool = [c for c in cuts if c <= n - 4] or [n // 3]
        c1 = min(c1_pool, key=lambda x: abs(x - t1))
        c2_pool = [c for c in cuts if c >= c1 + 2]
        c2 = min(c2_pool, key=lambda x: abs(x - t2)) if c2_pool else max(c1 + 2, (2 * n) // 3)
        if c2 < n - 1:
            return [w[:c1], w[c1:c2], w[c2:]]
    c1, c2 = n // 3, (2 * n) // 3
    return [w[:c1], w[c1:c2], w[c2:]]


class W19FolioDriftAndLosslessSubwordLab:
    """
    3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO core homophones, 0% CANON_A leak)
    encoders over authentic 15th-c Latin:
      1. FOLIO_DRIFT_E_ABBREV_RT       (LOSSY_ABBREV_BOUND on ~1,750 abbr stems; slow bifolio
                                        shift s_fol = bif_idx % 4 across 4 shared C0..C3 paradigms)
      2. SUBWORD_SYLL_PME_LOSSLESS_RT  (100% LOSSLESS raw Latin; 1-3 syllabic chunks/word,
                                        1:1 M with tail(M)->C0..C3, (rem,cont)->E, free L1-seam P)
      3. TAIL_SHARED_MORPH_LOSSLESS_RT (100% LOSSLESS raw Latin; 1:1 word + ~10% E-clitic,
                                        (onset/pref -> L1-seam P, stem -> 1:1 M tail->C0..C3,
                                         end -> shared C0..C3 paradigm E), zero line rotator)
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

        # Lightweight ranked ends & L1-seam prefix orderings (without building W18's 3 banks)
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
            p4 = PARADIGM_C4_PRIMARY[c]
            rest = [e for e in self.ranked_ends if e not in p4]
            self.p22_by_c[c] = tuple(list(p4) + rest)

        self.default_m_cls = {
            "B": self.base.bench_cores[0],
            "G": self.base.gallows_cores[0],
            "O": self.base.other_cores[0],
        }
        w18.W18StatefulSuffixLab._fit_p_seam_orders(self)

        self.infl2_by_fol: dict[str, list[list[list[int]]]] = {}
        for fol in sorted(lat_prose_corp):
            self.infl2_by_fol[fol] = [
                [[w18.latin_infl_2bit(w) for w in ln] for ln in p]
                for p in lat_prose_corp[fol]
            ]
        self.infl2_all_stream = [w18.latin_infl_2bit(w) for w in self.base.all_lat_words]

        # Ordered bifolio index per folio (deterministic, known to reader from folio id)
        bifs_seen: list[str] = []
        self.fol_to_bif_idx: dict[str, int] = {}
        for fol in sorted(b_by_fol):
            bf = meta_b[fol]["bifolio"]
            if bf not in bifs_seen:
                bifs_seen.append(bf)
            self.fol_to_bif_idx[fol] = bifs_seen.index(bf)

        self._build_enc1_folio_drift()
        self._build_enc2_subword_syll()
        self._build_enc3_tail_shared_morph()

    def _get_p_order(self, l1_prev: str, allow_qo: bool) -> tuple[str, ...]:
        return w18.W18StatefulSuffixLab._get_p_order(self, l1_prev, allow_qo)

    def _choose_clean_p(
        self,
        m: str,
        en: str,
        l1_prev: str,
        rng: random.Random,
        allow_qo: bool,
        cls: str = "G",
    ) -> str:
        return w18.W18StatefulSuffixLab._choose_clean_p(self, m, en, l1_prev, rng, allow_qo, cls)

    def reorder_para_calibrated_bg(
        self,
        para_lines: list[list[str]],
        cls_of_item: dict[str, str],
        seed: int,
        pair_frac: float = 0.36,
        p_pair_ext: float = 0.45,
        paired_payload: list[list[int]] | None = None,
    ) -> tuple[list[list[str]], list[list[int]] | None]:
        return w18.W18StatefulSuffixLab.reorder_para_calibrated_bg(
            self, para_lines, cls_of_item, seed, pair_frac, p_pair_ext, paired_payload
        )

    def _make_cbits(self, seed: int, n: int, p_one: float = 0.14) -> list[int]:
        return w18.W18StatefulSuffixLab._make_cbits(self, seed, n, p_one)

    def _assign_c_for_bgo(self, bgo: str, idx: int) -> int:
        if bgo == "B":
            return 1
        if bgo == "O":
            return 2 if (idx % 3 != 0) else 3
        return 0 if (idx % 4 != 0) else 3

    def _build_enc1_folio_drift(self) -> None:
        by_c: dict[int, list[str]] = {0: [], 1: [], 2: [], 3: []}
        for idx, (st, _) in enumerate(self.base.abbr_counts_105k.most_common()):
            bgo = self.base.abbr_stem_cls[st]
            by_c[self._assign_c_for_bgo(bgo, idx)].append(st)

        banks = build_tail_governed_core_banks(self.b_by_fol, {c: len(by_c[c]) for c in range(4)})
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
        assert len(self.e1_s2m) == len(self.base.abbr_counts_105k)

    def _build_enc2_subword_syll(self) -> None:
        """
        100% LOSSLESS syllabic subword encoder: every raw Latin word splits into 1-3 chunks
        (chunk, cont). Each chunk decomposes into (base_sm = chunk[:3 if len>=4 else 2], rem).
        Any base_sm with >22 distinct (rem, cont) pairs is deterministically split into
        numbered sub-stems base_sm#0, base_sm#1, ... so every M has <=22 endings and 0 homophones.
        """
        all_ws = self.base.all_lat_words
        chunk_cnt: collections.Counter[tuple[str, int]] = collections.Counter()
        for w in all_ws:
            ps = split_latin_syllables_lossless(w)
            for i, p in enumerate(ps):
                chunk_cnt[(p, 1 if i < len(ps) - 1 else 0)] += 1

        by_base_sm: dict[str, list[tuple[str, int]]] = collections.defaultdict(list)
        for ch, cont in chunk_cnt:
            sm = ch[:3] if len(ch) >= 4 else (ch[:2] if len(ch) == 3 else ch)
            by_base_sm[sm].append((ch, cont))

        # Split any base_sm with >22 (ch, cont) pairs deterministically into chunks of <=22
        sub_stems: list[tuple[str, list[tuple[str, int]], int]] = []
        for sm, items in by_base_sm.items():
            items_s = sorted(items, key=lambda kv: (-chunk_cnt[kv], kv[0], kv[1]))
            for bi in range(0, len(items_s), 22):
                grp = items_s[bi : bi + 22]
                tot = sum(chunk_cnt[x] for x in grp)
                sub_stems.append((f"{sm}#{bi//22}", grp, tot))
        sub_stems.sort(key=lambda t: (-t[2], t[0]))

        # Assign sub-stems to C0..C3 preserving B/G/O balance (~30% B, ~45% G, ~25% O)
        by_c: dict[int, list[tuple[str, list[tuple[str, int]]]]] = {0: [], 1: [], 2: [], 3: []}
        for idx, (sk, grp, _) in enumerate(sub_stems):
            # Consistent class from most frequent chunk text
            bgo = w15.lat_class_matched(grp[0][0])
            c = self._assign_c_for_bgo(bgo, idx)
            by_c[c].append((sk, grp))

        banks = build_tail_governed_core_banks(self.b_by_fol, {c: len(by_c[c]) for c in range(4)})

        # Global (rem, cont) ranking so different stems with the same remainder share the same E slot!
        rem_cnt: collections.Counter[tuple[str, int]] = collections.Counter()
        for (ch, cont), cnt in chunk_cnt.items():
            sm = ch[:3] if len(ch) >= 4 else (ch[:2] if len(ch) == 3 else ch)
            rem_cnt[(ch[len(sm):], cont)] += cnt
        rem_rank = {rc: i for i, (rc, _) in enumerate(rem_cnt.most_common())}

        self.e2_cc2me: dict[tuple[str, int], tuple[str, str]] = {}
        self.e2_me2cc: dict[tuple[str, str], tuple[str, int]] = {}
        self.e2_m2bgo: dict[str, str] = {}
        self.e2_w2bgo: dict[str, str] = {}

        for c in range(4):
            p22 = self.p22_by_c[c]
            for (_, grp), m in zip(by_c[c], banks[c]):
                self.e2_m2bgo[m] = w18.m_bgo_class(m)
                # Assign E slots preferring global rem_rank to maximize paradigm sharing across M
                used_slots: set[int] = set()
                grp_sorted = sorted(grp, key=lambda kv: (-chunk_cnt[kv], kv[0], kv[1]))
                for ch, cont in grp_sorted:
                    sm = ch[:3] if len(ch) >= 4 else (ch[:2] if len(ch) == 3 else ch)
                    rc = (ch[len(sm):], cont)
                    pref_slot = rem_rank[rc] % 22
                    if pref_slot not in used_slots:
                        slot = pref_slot
                    else:
                        slot = next(s for s in range(22) if s not in used_slots)
                    used_slots.add(slot)
                    en = p22[slot]
                    self.e2_cc2me[(ch, cont)] = (m, en)
                    self.e2_me2cc[(m, en)] = (ch, cont)

        for w in set(all_ws):
            p0 = split_latin_syllables_lossless(w)[0]
            cont0 = 1 if len(split_latin_syllables_lossless(w)) > 1 else 0
            m0 = self.e2_cc2me[(p0, cont0)][0]
            self.e2_w2bgo[w] = self.e2_m2bgo[m0]

    def _build_enc3_tail_shared_morph(self) -> None:
        """
        100% LOSSLESS 3-slot (onset/prefix -> L1-seam-ordered P, stem -> 1:1 M with tail(M)->C0..C3,
        inflection/end -> shared C0..C3 paradigm E), zero line rotator q_t.
        """
        all_ws = self.base.all_lat_words
        lat_wc = self.base.lat_counts_105k
        # 6 frequent Latin prefixes/onsets (+ "" = index 0 -> optimal L1 seam P for ~68% of tokens!)
        self.e3_prefs = ("", "in", "con", "de", "re", "ad", "ex")
        self.e3_p2idx = {p: i for i, p in enumerate(self.e3_prefs)}

        def split_pse(w: str) -> tuple[str, str, str]:
            pref = ""
            rest = w
            for pf in self.e3_prefs[1:]:
                if len(w) >= len(pf) + 3 and w.startswith(pf):
                    pref = pf
                    rest = w[len(pf):]
                    break
            st, en = w17.split_latin_productive(rest)
            # If productive split leaves long stem with empty suffix, split last 2 chars to widen E|M
            if en == "" and len(st) >= 5:
                st, en = st[:-2], st[-2:]
            return pref, st, en

        self._e3_split_pse = split_pse
        by_st: dict[str, set[str]] = collections.defaultdict(set)
        st_tok: collections.Counter[str] = collections.Counter()
        en_tok: collections.Counter[str] = collections.Counter()
        for w, cnt in lat_wc.items():
            _, st, en = split_pse(w)
            by_st[st].add(en)
            st_tok[st] += cnt
            en_tok[en] += cnt

        # Split any stem with >22 distinct ends into numbered sub-stems
        st_groups: list[tuple[str, str, list[str], int]] = []
        for st, ens in by_st.items():
            ens_s = sorted(ens, key=lambda e: (-en_tok[e], e))
            for bi in range(0, len(ens_s), 22):
                grp = ens_s[bi : bi + 22]
                st_groups.append((st, f"{st}#{bi//22}", grp, st_tok[st]))
        st_groups.sort(key=lambda t: (-t[3], t[1]))

        by_c: dict[int, list[tuple[str, list[str]]]] = {0: [], 1: [], 2: [], 3: []}
        for idx, (st, sk, grp, _) in enumerate(st_groups):
            bgo = w15.lat_class_matched(st + grp[0])
            c = self._assign_c_for_bgo(bgo, idx)
            by_c[c].append((st, grp))

        banks = build_tail_governed_core_banks(self.b_by_fol, {c: len(by_c[c]) for c in range(4)})

        # Global Latin ending rank -> shared slot preference across all stems in C0..C3
        en_rank = {e: i for i, (e, _) in enumerate(en_tok.most_common())}

        self.e3_se2me: dict[tuple[str, str], tuple[str, str]] = {}
        self.e3_me2se: dict[tuple[str, str], tuple[str, str]] = {}
        self.e3_m2bgo: dict[str, str] = {}
        self.e3_w2bgo: dict[str, str] = {}

        for c in range(4):
            p22 = self.p22_by_c[c]
            for (st, grp), m in zip(by_c[c], banks[c]):
                self.e3_m2bgo[m] = w18.m_bgo_class(m)
                used: set[int] = set()
                # Shared global slot assignment (top-4 Latin endings map to primary C0..C3 slots!)
                for en in grp:
                    pref_slot = en_rank[en] % 22
                    if pref_slot not in used:
                        slot = pref_slot
                    else:
                        slot = next(s for s in range(22) if s not in used)
                    used.add(slot)
                    ve = p22[slot]
                    self.e3_se2me[(st, en)] = (m, ve)
                    self.e3_me2se[(m, ve)] = (st, en)

        for w in lat_wc:
            _, st, en = split_pse(w)
            m, _ = self.e3_se2me[(st, en)]
            self.e3_w2bgo[w] = self.e3_m2bgo[m]

    # --- Enc1: FOLIO_DRIFT_E_ABBREV_RT ---
    def enc1_folio_drift(
        self,
        abbr_para_lines: list[list[str]],
        infl2_lines: list[list[int]],
        bif_idx: int,
        c_bits: list[int],
        seed: int,
    ) -> tuple[list[list[str]], int]:
        rng = random.Random(seed)
        s_fol = bif_idx % 4
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln, iln in zip(abbr_para_lines, infl2_lines):
            row: list[str] = []
            l1_prev = "START"
            for st, inf in zip(ln, iln):
                m = self.e1_s2m[st]
                c = self.e1_m2c[m]
                p4 = PARADIGM_C4_PRIMARY[c]
                en = p4[(inf + s_fol) % 4]
                cls = self.e1_m2bgo[m]
                pr = self._choose_clean_p(m, en, l1_prev, rng, allow_qo=(cls == "G"), cls=cls)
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

    def dec1_folio_drift(
        self,
        para_lines: list[list[str]],
        bif_idx: int,
    ) -> tuple[list[list[str]], list[list[int]], list[int]]:
        s_fol = bif_idx % 4
        out_s: list[list[str]] = []
        out_i: list[list[int]] = []
        cbits: list[int] = []
        for ln in para_lines:
            rs: list[str] = []
            ri: list[int] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                c = self.e1_m2c[m]
                pos = PARADIGM_C4_PRIMARY[c].index(en)
                inf = (pos - s_fol) % 4
                rs.append(self.e1_m2s[m])
                ri.append(inf)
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

    # --- Enc2: SUBWORD_SYLL_PME_LOSSLESS_RT ---
    def enc2_subword_syll(
        self,
        raw_para_lines: list[list[str]],
        c_bits: list[int],
        seed: int,
    ) -> tuple[list[list[str]], int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln in raw_para_lines:
            row: list[str] = []
            l1_prev = "START"
            for w in ln:
                pieces = split_latin_syllables_lossless(w)
                for pi, ch in enumerate(pieces):
                    cont = 1 if pi < len(pieces) - 1 else 0
                    m, en = self.e2_cc2me[(ch, cont)]
                    cls = self.e2_m2bgo[m]
                    pr = self._choose_clean_p(m, en, l1_prev, rng, allow_qo=(cls == "G"), cls=cls)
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

    def dec2_subword_syll(
        self,
        para_lines: list[list[str]],
    ) -> tuple[list[list[str]], list[int]]:
        out: list[list[str]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            buf: list[str] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                _, m, en = w9.canon_pme_split(tok, "CANON_A")
                ch, cont = self.e2_me2cc[(m, en)]
                buf.append(ch)
                if cont == 0:
                    row.append("".join(buf))
                    buf = []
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
            assert not buf, f"Dangling subword buffer: {buf}"
            out.append(row)
        return out, cbits

    # --- Enc3: TAIL_SHARED_MORPH_LOSSLESS_RT ---
    def enc3_tail_shared_morph(
        self,
        raw_para_lines: list[list[str]],
        c_bits: list[int],
    ) -> tuple[list[list[str]], int]:
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln in raw_para_lines:
            row: list[str] = []
            l1_prev = "START"
            for w in ln:
                pref, st, end_lat = self._e3_split_pse(w)
                m, en = self.e3_se2me[(st, end_lat)]
                cls = self.e3_m2bgo[m]
                p_ord = self._get_p_order(l1_prev, allow_qo=(cls == "G"))
                pr = p_ord[self.e3_p2idx[pref]]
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

    def dec3_tail_shared_morph(
        self,
        para_lines: list[list[str]],
    ) -> tuple[list[list[str]], list[int]]:
        out: list[list[str]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[str] = []
            l1_prev = "START"
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                cls = self.e3_m2bgo[m]
                p_ord = self._get_p_order(l1_prev, allow_qo=(cls == "G"))
                pref = self.e3_prefs[p_ord.index(pr)]
                st, end_lat = self.e3_me2se[(m, en)]
                row.append(pref + st + end_lat)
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

        # Enc1
        ok1, s1 = 0, []
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.abbrev_all_stream) - n_tok - 1)
            ap = make_para(self.base.abbrev_all_stream, w0)
            ip = make_para(self.infl2_all_stream, w0)
            bg_p, bg_i = self.reorder_para_calibrated_bg(ap, self.base.abbr_stem_cls, SEED + 100 + i, paired_payload=ip)
            assert bg_i is not None
            cbs = self._make_cbits(SEED + 200 + i, n_tok + 10, p_one=0.14)
            bif_idx = i % 16
            ct, used_c = self.enc1_folio_drift(bg_p, bg_i, bif_idx, cbs, SEED + 300 + i)
            if i == 0:
                s1 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E1: {tok}"
            dp, di, dcb = self.dec1_folio_drift(ct, bif_idx)
            if dp == bg_p and di == bg_i and dcb == cbs[:used_c]:
                ok1 += 1
        assert ok1 == n_msg
        print(
            f"  {'FOLIO_DRIFT_E_ABBREV_RT':<30}: {ok1}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND; slow bifolio s_fol=bif%4 in C0..C3] | sample={s1[:7]}"
        )

        # Enc2
        ok2, s2 = 0, []
        tot_lat, tot_sub = 0, 0
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            bg_p, _ = self.reorder_para_calibrated_bg(rp, self.e2_w2bgo, SEED + 400 + i)
            cbs = self._make_cbits(SEED + 500 + i, n_tok * 3 + 10, p_one=0.10)
            ct, used_c = self.enc2_subword_syll(bg_p, cbs, SEED + 600 + i)
            tot_lat += sum(len(ln) for ln in bg_p)
            tot_sub += sum(len(ln) for ln in ct)
            if i == 0:
                s2 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E2: {tok}"
            dp, dcb = self.dec2_subword_syll(ct)
            if dp == bg_p and dcb == cbs[:used_c]:
                ok2 += 1
        assert ok2 == n_msg
        print(
            f"  {'SUBWORD_SYLL_PME_LOSSLESS_RT':<30}: {ok2}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[100% LOSSLESS raw Latin; {tot_sub/max(1,tot_lat):.2f} B-tok/lat-word] | sample={s2[:7]}"
        )

        # Enc3
        ok3, s3 = 0, []
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            bg_p, _ = self.reorder_para_calibrated_bg(rp, self.e3_w2bgo, SEED + 700 + i)
            cbs = self._make_cbits(SEED + 800 + i, n_tok + 10, p_one=0.14)
            ct, used_c = self.enc3_tail_shared_morph(bg_p, cbs)
            if i == 0:
                s3 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E3: {tok}"
            dp, dcb = self.dec3_tail_shared_morph(ct)
            if dp == bg_p and dcb == cbs[:used_c]:
                ok3 += 1
        assert ok3 == n_msg
        print(
            f"  {'TAIL_SHARED_MORPH_LOSSLESS_RT':<30}: {ok3}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[100% LOSSLESS raw Latin; 3-slot P|M(tail->C)|E, 0 rotator] | sample={s3[:7]}"
        )

    def _shrink_para(self, para_lines: list[list], keep_frac: float) -> list[list]:
        out: list[list] = []
        for ln in para_lines:
            k = max(2, int(round(len(ln) * keep_frac))) if len(ln) >= 3 else len(ln)
            out.append(ln[:k])
        return out

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, object]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "FOLIO_DRIFT_E_ABBREV_RT": {},
            "SUBWORD_SYLL_PME_LOSSLESS_RT": {},
            "TAIL_SHARED_MORPH_LOSSLESS_RT": {},
        }
        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.b_by_fol):
            bif_idx = self.fol_to_bif_idx[fol]
            f1, f2, f3 = [], [], []
            for pi in range(len(self.b_by_fol[fol])):
                ap = self._shrink_para(self.base.abbr_prose_by_fol[fol][pi], keep_frac=0.90)
                ip = self._shrink_para(self.infl2_by_fol[fol][pi], keep_frac=0.90)
                rp_sub = self._shrink_para(self.lat_prose_corp[fol][pi], keep_frac=0.58)
                rp_full = self._shrink_para(self.lat_prose_corp[fol][pi], keep_frac=0.90)

                bg1, bi1 = self.reorder_para_calibrated_bg(ap, self.base.abbr_stem_cls, sc1 + 50000, paired_payload=ip)
                assert bi1 is not None
                cb1 = self._make_cbits(sc1 + 70000, sum(len(ln) for ln in bg1) + 10, p_one=0.14)
                c1, _ = self.enc1_folio_drift(bg1, bi1, bif_idx, cb1, sc1)
                f1.append(c1)

                bg2, _ = self.reorder_para_calibrated_bg(rp_sub, self.e2_w2bgo, sc2 + 50000)
                cb2 = self._make_cbits(sc2 + 70000, sum(len(ln) for ln in bg2) * 3 + 10, p_one=0.08)
                c2, _ = self.enc2_subword_syll(bg2, cb2, sc2)
                f2.append(c2)

                bg3, _ = self.reorder_para_calibrated_bg(rp_full, self.e3_w2bgo, sc3 + 50000)
                cb3 = self._make_cbits(sc3 + 70000, sum(len(ln) for ln in bg3) + 10, p_one=0.14)
                c3, _ = self.enc3_tail_shared_morph(bg3, cb3)
                f3.append(c3)

                sc1 += 1
                sc2 += 1
                sc3 += 1

            corps["FOLIO_DRIFT_E_ABBREV_RT"][fol] = f1
            corps["SUBWORD_SYLL_PME_LOSSLESS_RT"][fol] = f2
            corps["TAIL_SHARED_MORPH_LOSSLESS_RT"][fol] = f3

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
    print("=== ASTROLAB LAB W19: f57v SECTOR AUDIT, S1..S6 E-DECONVOLUTION & FOLIO-DRIFT / LOSSLESS SUBWORD WHEELS ===")
    w9.run_canonical_unit_tests()

    b_zl, meta_zl = w9.load_b_paras_and_meta("zl")
    b_it, meta_it = w9.load_b_paras_and_meta("it")
    lat_by_tr = w9.load_authentic_latin_by_treatise()
    lat_prose = w15.build_authentic_latin_prose_corpus(b_zl, meta_zl, lat_by_tr)
    reglue_zl, _ = w16.apply_reglue_counterfactual(b_zl, "REGLUE_LRS")
    reglue_it, _ = w16.apply_reglue_counterfactual(b_it, "REGLUE_LRS")

    pmaps_zl = build_paradigm_maps(b_zl, min_freq=20)
    pmaps_it = build_paradigm_maps(b_it, min_freq=20)
    pmaps_rg_zl = build_paradigm_maps(reglue_zl, min_freq=20)
    pmaps_rg_it = build_paradigm_maps(reglue_it, min_freq=20)

    # ==================================================================================
    # PART 1A: HARD FORENSIC, JACKKNIFE & LOOK-ELSEWHERE AUDIT OF f57v SECTORS
    # ==================================================================================
    run_part1a_f57v_audit(pmaps_zl, n_null=200, seed=SEED + 10)
    print(f"  [Part 1A finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 1B: S1..S6 E-LADDER DECOMPOSITION (SAME_M vs DIFF_M & FOLIO DECONVOLUTION)
    # ==================================================================================
    print("\n=== PART 1B: S1..S6 E-LADDER DECOMPOSITION (SAME_M vs DIFF_M) & FOLIO/PARA DECONVOLUTION ===", flush=True)
    compute_e_ladder_4way(
        b_zl, meta_zl, pmaps_zl["stem_to_c"][4], pmaps_zl["end_to_c"][4],
        body_only=True, n_null=100, seed=SEED + 20, label="B_ZL ALL_M", run_deconv=True, verify_exact=True,
    )
    compute_e_ladder_4way(
        b_it, meta_it, pmaps_it["stem_to_c"][4], pmaps_it["end_to_c"][4],
        body_only=True, n_null=100, seed=SEED + 30, label="B_IT ALL_M", run_deconv=True,
    )
    compute_e_ladder_4way(
        reglue_zl, meta_zl, pmaps_rg_zl["stem_to_c"][4], pmaps_rg_zl["end_to_c"][4],
        body_only=True, n_null=100, seed=SEED + 40, label="REGLUE_LRS_ZL", run_deconv=True,
    )
    compute_e_ladder_4way(
        reglue_it, meta_it, pmaps_rg_it["stem_to_c"][4], pmaps_rg_it["end_to_c"][4],
        body_only=True, n_null=100, seed=SEED + 50, label="REGLUE_LRS_IT", run_deconv=True,
    )

    for tag, pred, is_zl in (
        ("B_ZL BALNEO", lambda m: m["section"] == "BALNEO", True),
        ("B_ZL STARS", lambda m: m["section"] == "STARS", True),
        ("B_ZL HAND_H2", lambda m: m["hand"] == "H2", True),
        ("B_ZL HAND_H3", lambda m: m["hand"] == "H3", True),
        ("B_IT BALNEO", lambda m: m["section"] == "BALNEO", False),
        ("B_IT STARS", lambda m: m["section"] == "STARS", False),
        ("B_IT HAND_H2", lambda m: m["hand"] == "H2", False),
        ("B_IT HAND_H3", lambda m: m["hand"] == "H3", False),
    ):
        sb, sm, pm = (b_zl, meta_zl, pmaps_zl) if is_zl else (b_it, meta_it, pmaps_it)
        sub_b = {f: ps for f, ps in sb.items() if pred(sm[f])}
        compute_e_ladder_4way(
            sub_b, sm, pm["stem_to_c"][4], pm["end_to_c"][4],
            body_only=True, n_null=100, seed=SEED + 60, label=tag, run_deconv=False,
        )

    audit_clean_anchors_e_drift(b_zl, pmaps_zl)
    print(f"  [Part 1B finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 STRICTLY REVERSIBLE (200/200 RT, ZERO SAT, ZERO HOMOPHONES) WHEELS
    # ==================================================================================
    lab = W19FolioDriftAndLosslessSubwordLab(b_zl, meta_zl, lat_by_tr, lat_prose)
    print(
        f"\nPart 2 Tail-Governed Banks (0 homophones, 0 CLITIC overlap):\n"
        f"  Enc1 abbr stems->M = {len(lab.e1_s2m)} | Enc2 subword chunks={len(lab.e2_cc2me)} M={len(lab.e2_m2bgo)} | "
        f"Enc3 morph stems->M={len(lab.e3_m2bgo)} ({len(lab.e3_se2me)} (st,end) pairs)",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in ("FOLIO_DRIFT_E_ABBREV_RT", "SUBWORD_SYLL_PME_LOSSLESS_RT", "TAIL_SHARED_MORPH_LOSSLESS_RT"):
        print(f"  Generated {nm:<30}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("FOLIO_DRIFT_E_ABBREV_RT", syn_models["FOLIO_DRIFT_E_ABBREV_RT"], meta_zl),
        ("SUBWORD_SYLL_PME_LOSSLESS_RT", syn_models["SUBWORD_SYLL_PME_LOSSLESS_RT"], meta_zl),
        ("TAIL_SHARED_MORPH_LOSSLESS_RT", syn_models["TAIL_SHARED_MORPH_LOSSLESS_RT"], meta_zl),
    )

    print("\n=== SCORECARD 0: I(M;E), I(tail;E), N_eff(E|M) & S1..S6 FOR E|SAME_M AND E|DIFF_M ===", flush=True)
    for cname, corp, meta in eval_corpora:
        w18.analyze_em_decomposition(corp, cname)
        w18.analyze_per_stem_distribution(w18.extract_stem_end_pairs_voynich(corp, False), cname)
        pm_c = pmaps_zl if cname == "REAL_CURRIER_B_ZL" else (pmaps_it if cname == "REAL_CURRIER_B_IT" else build_paradigm_maps(corp, min_freq=20))
        lad = compute_e_ladder_4way(
            corp, meta, pm_c["stem_to_c"][4], pm_c["end_to_c"][4],
            body_only=True, n_null=0, label="",
        )
        sm_s = "->".join(f"{lad[lv]['SAME_M']:.1f}" for lv in ("S1_SamePara_LAG3", "S2_SameFol_DiffPara", "S3_SameLeaf_rv", "S4_SameBif_DiffLeaf", "S5_DiffBif_SameSec", "S6_DiffSec"))
        dm_s = "->".join(f"{lad[lv]['DIFF_M_SAME_C']:.1f}" for lv in ("S1_SamePara_LAG3", "S2_SameFol_DiffPara", "S3_SameLeaf_rv", "S4_SameBif_DiffLeaf", "S5_DiffBif_SameSec", "S6_DiffSec"))
        da_s = "->".join(f"{lad[lv]['DIFF_M_ANY']:.1f}" for lv in ("S1_SamePara_LAG3", "S2_SameFol_DiffPara", "S3_SameLeaf_rv", "S4_SameBif_DiffLeaf", "S5_DiffBif_SameSec", "S6_DiffSec"))
        print(f"    -> {cname:<30} S1..S6 E|SAME_M={sm_s}% | E|DIFF_M_SC={dm_s}% | E|DIFF_M={da_s}%", flush=True)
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
