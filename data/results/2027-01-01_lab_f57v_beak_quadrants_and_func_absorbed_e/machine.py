#!/usr/bin/env python3
"""
W20:
  - Part 1A: Deep anatomy of the 4 drawn R2 beak quadrants Q0..Q3 (R2_BEAKS_V:
    65.2 / 155.0 / 235.5 / 329.8 deg) on f57v against 200x WIDTH_PRESERVED_DEALT
    & 200x KIND_STRATIFIED_DEALT (+ PLANT calibration):
      (1) R1 (n=19) vs R3 (n=12) phase alignment across all 4 quadrant rotations
          shift in {0, 90, 180, 270 deg} (cos_prob, cos_cnt, joint Q_MI for C4 & C3).
      (2) Orthogonal layers on the exact same fixed R2_BEAKS_V quadrants (ZERO phase
          tuning): head/BGO classes, prefix/head classes, R2 4x17 repetitions inside
          Q0..Q3, and all 9 centre inscriptions aligned to Q0..Q3.
      (3) Mapping of f57v Q0..Q3 vectors p_Q(C0..C3) / p_Q(E) onto Currier B folios,
          clean anchors (f66r, f85r1), sections (BALNEO, STARS, HERBAL_B, etc.), and
          hands (H2, H3) on BOTH ZL & IT vs 200x WIDTH & KIND DEALT wheels.
  - Part 1B: Natural spatial E|DIFF_M scale ladder S1..S6 (SAME_M, DIFF_M_SAME_C,
    DIFF_M_ANY, CEND_DIFF_M, S1>WFOL, S1..S4>WSEC, FolMarg%, ParaMarg%, 100x paired
    nulls) across 6 authentic historical corpora (LAT_EGERTON747 NAT, LAT_TROTULA NAT,
    LAT_3TR_COMB SUF2 & MORPH, ITAMED_CRESCENZI NAT, OLDCZ_HERBAR, HUNG_JOKAI) vs
    Currier B (ZL/IT) and REGLUE_LRS(B).
  - Part 2: 3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO core homophones,
    0% CANON_A leak) encoders over authentic 15th-c Latin evaluated on the full
    19-metric scorecard + I(M;E), I(tail;E), N_eff(E|M), S1..S6 (M, E|SAME_M, E|DIFF_M):
      1. PROD_LATIN_FLEX_SHARED_E_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin: rule-based
         medieval Latin stemmer/lemmatizer -> 1:1 M with tail(M)->C0..C3, grammatical
         inflection -> shared C0..C3 paradigm E, free L1-seam P + E-clitic + B<->G).
      2. FUNC_WORD_ABSORBED_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin: tachygraphic
         absorption of top-31 Latin function words (~28.1% of tokens) into shared
         tail-conditioned C0..C3 ending E of adjacent content word M; consecutive func
         words via deterministic M_FUNC_SOLO escape + E-clitic + calibrated B<->G).
      3. FUNC_WORD_ABSORBED_ABBREV_RT (LOSSY_ABBREV_BOUND on ~1,750 abbreviated Latin
         content stems + identical lossless FUNC_31 absorption into shared C0..C3 E
         + E-clitic + calibrated B<->G).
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
w19 = _load_mod("w19_mod", "runs/neon_astrolab/2027-01-01_f57v_sector_audit_and_folio_e_drift/machine.py")

SEED = 20270101 + 2020
LAGS = (1, 2, 3, 4, 5, 6)
CLITIC_SET = w17.CLITIC_SET
CLITIC_BY_FE = w17.CLITIC_BY_FE
PERIOD_DIR = Path("~/public/tmp/voynich/data/period").expanduser()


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


def pearson_corr(a: np.ndarray, b: np.ndarray) -> float:
    da = a - float(np.mean(a))
    db = b - float(np.mean(b))
    return cosine_sim(da, db)


# ======================================================================================
# PART 1A: DEEP ANATOMY OF THE 4 DRAWN R2 BEAK QUADRANTS (R2_BEAKS_V) ON f57v
# ======================================================================================

def prefix_head_bucket(txt: str, pr: str, m: str) -> int:
    """
    6-way head/prefix classification of a Voynich word:
      0: qo-
      1: o- (excluding qo-)
      2: d- (prefix d or bare d-head)
      3: ch/sh- (bare bench head)
      4: k/t/p/f- (bare gallows head)
      5: other (s-, l-, r-, y-, a-, etc.)
    """
    if pr == "qo" or txt.startswith("qo"):
        return 0
    if pr == "o" or txt.startswith("o"):
        return 1
    if pr == "d" or (pr == "" and m.startswith("d")):
        return 2
    if pr == "" and (m.startswith("ch") or m.startswith("sh")):
        return 3
    if pr == "" and m and m[0] in ("k", "t", "p", "f"):
        return 4
    return 5


PREF_HEAD_NAMES = ("qo-", "o-", "d-", "ch/sh-", "k/t/p/f-", "other")
BGO_TO_ID = {"B": 0, "G": 1, "O": 2}
BGO_NAMES = ("Bench", "Gallows", "Other")
P_CANON_TO_ID = {"": 0, "o": 1, "qo": 2, "d": 3, "s": 4, "l": 5, "r": 6, "y": 7}


def run_part1a_beak_quadrant_anatomy(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    pmaps_zl: dict[str, object],
    pmaps_it: dict[str, object],
    n_null: int = 200,
    seed: int = SEED,
) -> dict[str, object]:
    print("\n=== PART 1A: DEEP ANATOMY OF 4 DRAWN R2 BEAK QUADRANTS Q0..Q3 (R2_BEAKS_V) ON f57v ===")
    raw_wheel = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    rings, qdeg = w18.load_corrected_f57v_rings()
    r2_beaks = sorted(float(it["mid"]) for it in rings[2] if it["text"] == "v")
    assert len(r2_beaks) == 4
    q_ranges = [
        f"Q{qi}[{r2_beaks[qi]:.1f}..{r2_beaks[(qi + 1) % 4]:.1f})"
        for qi in range(4)
    ]
    print("  Fixed drawn R2_BEAKS_V boundaries (ZERO phase tuning): " + " | ".join(q_ranges))

    end_to_c3: dict[str, int] = pmaps_zl["end_to_c"][3]
    end_to_c4: dict[str, int] = pmaps_zl["end_to_c"][4]
    ends_list: list[str] = list(pmaps_zl["ends"])
    e2i = {e: i for i, e in enumerate(ends_list)}

    def parse_item(it: dict, require_valid_e: bool = True) -> dict[str, object] | None:
        txt = str(it["text"])
        if it.get("unwritten_in_b", False) or "@" in txt or "v" in txt or "x" in txt:
            return None
        pr, m, e = w9.canon_pme_split(txt, "CANON_A")
        if require_valid_e and (e == "" or e not in end_to_c3):
            return None
        bgo = w18.m_bgo_class(m) if m else "O"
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
            "C3": end_to_c3.get(e, -1),
            "C4": end_to_c4.get(e, -1),
            "BGO": BGO_TO_ID[bgo],
            "BGO_str": bgo,
            "PF": prefix_head_bucket(txt, pr, m),
            "P_id": P_CANON_TO_ID.get(pr, 7),
            "bare_P": 0 if pr == "" else 1,
        }

    def extract_ring_items(rdict: dict[int, list[dict]], rids: tuple[int, ...]) -> list[dict[str, object]]:
        out = []
        for r in rids:
            for it in rdict[r]:
                rec = parse_item(it, require_valid_e=True)
                if rec is not None:
                    out.append(rec)
        return out

    obs_r1 = extract_ring_items(rings, (1,))
    obs_r3 = extract_ring_items(rings, (3,))
    obs_r4 = extract_ring_items(rings, (4,))
    obs_r13 = obs_r1 + obs_r3
    obs_r134 = obs_r13 + obs_r4
    assert len(obs_r1) == 19 and len(obs_r3) == 12 and len(obs_r13) == 31 and len(obs_r4) == 4

    # Pre-generate 200x WIDTH_PRESERVED_DEALT & 200x KIND_STRATIFIED_DEALT rings once
    rng_w = random.Random(seed + 101)
    rng_k = random.Random(seed + 202)
    dealt_pools: dict[str, list[dict[int, list[dict]]]] = {"WIDTH": [], "KIND": []}
    for _ in range(n_null):
        dealt_pools["WIDTH"].append({r: w18.deal_ring_preserve_width(rings[r], rng_w) for r in (1, 3, 4)})
        dealt_pools["KIND"].append({r: w18.deal_ring_kind_stratified(rings[r], rng_k) for r in (1, 3, 4)})

    dealt_r1 = {nm: [extract_ring_items(d, (1,)) for d in dealt_pools[nm]] for nm in ("WIDTH", "KIND")}
    dealt_r3 = {nm: [extract_ring_items(d, (3,)) for d in dealt_pools[nm]] for nm in ("WIDTH", "KIND")}
    dealt_r13 = {nm: [a + b for a, b in zip(dealt_r1[nm], dealt_r3[nm])] for nm in ("WIDTH", "KIND")}
    dealt_r134 = {nm: [extract_ring_items(d, (1, 3, 4)) for d in dealt_pools[nm]] for nm in ("WIDTH", "KIND")}

    # ----------------------------------------------------------------------------------
    # 1A.1: R1 (n=19) vs R3 (n=12) DISTRIBUTION & PHASE ALIGNMENT IN Q0..Q3 (0/90/180/270)
    # ----------------------------------------------------------------------------------
    print("\n  [1A.1] Distribution of C0..C3 (PAR_K4), W18_K3 & main endings E across Q0..Q3 (R2_BEAKS_V):")
    for tag, items in (("R1 (n=19)", obs_r1), ("R3 (n=12)", obs_r3), ("R1+R3 (n=31)", obs_r13), ("R4 (n=4)", obs_r4)):
        angs = np.array([float(x["mid"]) for x in items], dtype=np.float64)
        qids = w19.quadrant_ids_from_bounds(angs, r2_beaks)
        print(f"    --- {tag} ---")
        for qi in range(4):
            sub = [items[i] for i in range(len(items)) if qids[i] == qi]
            c4c = collections.Counter(int(x["C4"]) for x in sub)
            c3c = collections.Counter(int(x["C3"]) for x in sub)
            ec = collections.Counter(str(x["E"]) for x in sub)
            c4_s = " ".join(f"C{c}:{c4c[c]}" for c in range(4))
            c3_s = " ".join(f"k{c}:{c3c[c]}" for c in range(3))
            e_s = ",".join(f"-{e}({n})" for e, n in ec.most_common(4))
            ws_s = ",".join(f"{x['text']}" for x in sub)
            print(f"      {q_ranges[qi]:<18} n={len(sub):2d} | C4[{c4_s}] | C3[{c3_s}] | E={e_s:<24} | {ws_s}")

    def phase_alignment_metrics(
        r1_its: list[dict[str, object]],
        r3_its: list[dict[str, object]],
        shift: int,
    ) -> dict[str, float]:
        a1 = np.array([float(x["mid"]) for x in r1_its], dtype=np.float64)
        a3 = np.array([float(x["mid"]) for x in r3_its], dtype=np.float64)
        q1 = w19.quadrant_ids_from_bounds(a1, r2_beaks)
        q3 = (w19.quadrant_ids_from_bounds(a3, r2_beaks) + shift) % 4

        c4_1 = np.array([int(x["C4"]) for x in r1_its], dtype=np.int64)
        c4_3 = np.array([int(x["C4"]) for x in r3_its], dtype=np.int64)
        c3_1 = np.array([int(x["C3"]) for x in r1_its], dtype=np.int64)
        c3_3 = np.array([int(x["C3"]) for x in r3_its], dtype=np.int64)

        m1 = np.zeros((4, 4), dtype=np.float64)
        m3 = np.zeros((4, 4), dtype=np.float64)
        for q, c in zip(q1, c4_1):
            m1[q, c] += 1.0
        for q, c in zip(q3, c4_3):
            m3[q, c] += 1.0

        # Row-normalized probability profile per quadrant
        p1 = m1 / np.maximum(m1.sum(axis=1, keepdims=True), 1.0)
        p3 = m3 / np.maximum(m3.sum(axis=1, keepdims=True), 1.0)
        # Per-quadrant cosine average over quadrants populated in both R1 and R3
        q_cos = []
        for qi in range(4):
            if m1[qi].sum() > 0 and m3[qi].sum() > 0:
                q_cos.append(cosine_sim(p1[qi], p3[qi]))
        cos_qmean = statistics.fmean(q_cos) if q_cos else 0.0
        cos_prob16 = cosine_sim(p1.ravel(), p3.ravel())
        cos_cnt16 = cosine_sim(m1.ravel(), m3.ravel())

        # Joint Q_MI when R3 is aligned onto R1 by shift
        q_joint = np.concatenate([q1, q3])
        c4_joint = np.concatenate([c4_1, c4_3])
        c3_joint = np.concatenate([c3_1, c3_3])
        qmi_c4 = 1000.0 * w19.mi_bits_arrays(c4_joint, q_joint, 4, 4)
        qmi_c3 = 1000.0 * w19.mi_bits_arrays(c3_joint, q_joint, 3, 4)
        return {
            "cos_qmean": cos_qmean,
            "cos_prob16": cos_prob16,
            "cos_cnt16": cos_cnt16,
            "qmi_c4": qmi_c4,
            "qmi_c3": qmi_c3,
        }

    # Build calibrated PLANT_ALIGNED_R1R3 (both R1 & R3 sorted by C4 starting at 65.2 deg)
    def build_aligned_plant() -> tuple[list[dict[str, object]], list[dict[str, object]]]:
        out_r = {}
        for r in (1, 3):
            its = list(rings[r])

            def kfn(it: dict) -> tuple[int, str]:
                p = parse_item(it, True)
                return (int(p["C4"]) if p is not None else 9, str(it["text"]))

            its.sort(key=kfn)
            sc = 360.0 / max(1e-9, sum(float(it["span"]) for it in its))
            cur = r2_beaks[0]
            built = []
            for it in its:
                rec = dict(it)
                w_sp = float(it["span"]) * sc
                rec["mid"] = (cur + 0.5 * w_sp) % 360.0
                built.append(rec)
                cur += w_sp
            out_r[r] = built
        return extract_ring_items(out_r, (1,)), extract_ring_items(out_r, (3,))

    pl_r1, pl_r3 = build_aligned_plant()

    print(f"\n  [1A.1b] R1 vs R3 Phase Rotation Test (shift in {{0,90,180,270 deg}}, {n_null}x WIDTH & KIND DEALT):")
    phase_obs: dict[int, dict[str, float]] = {}
    for sh in range(4):
        deg = sh * 90
        obs_m = phase_alignment_metrics(obs_r1, obs_r3, sh)
        phase_obs[sh] = obs_m
        pl_m = phase_alignment_metrics(pl_r1, pl_r3, sh)
        w_ms = [phase_alignment_metrics(a, b, sh) for a, b in zip(dealt_r1["WIDTH"], dealt_r3["WIDTH"])]
        k_ms = [phase_alignment_metrics(a, b, sh) for a, b in zip(dealt_r1["KIND"], dealt_r3["KIND"])]
        _, zw_cp, pw_cp = zp_stats(obs_m["cos_prob16"], [x["cos_prob16"] for x in w_ms])
        _, zk_cp, pk_cp = zp_stats(obs_m["cos_prob16"], [x["cos_prob16"] for x in k_ms])
        _, zw_q4, pw_q4 = zp_stats(obs_m["qmi_c4"], [x["qmi_c4"] for x in w_ms])
        _, zk_q4, pk_q4 = zp_stats(obs_m["qmi_c4"], [x["qmi_c4"] for x in k_ms])
        _, zw_q3, pw_q3 = zp_stats(obs_m["qmi_c3"], [x["qmi_c3"] for x in w_ms])
        _, zk_q3, pk_q3 = zp_stats(obs_m["qmi_c3"], [x["qmi_c3"] for x in k_ms])
        print(
            f"    shift={deg:3d}d: cos_q={obs_m['cos_qmean']:.3f} cos16={obs_m['cos_prob16']:.3f} "
            f"(W z={zw_cp:+.1f} p={pw_cp:3d}, K z={zk_cp:+.1f} p={pk_cp:3d}) | "
            f"Q_MI_C4={obs_m['qmi_c4']:5.1f}mb (W z={zw_q4:+.1f} p={pw_q4:3d}, K z={zk_q4:+.1f} p={pk_q4:3d}) | "
            f"Q_MI_C3={obs_m['qmi_c3']:5.1f}mb (W p={pw_q3:3d}, K p={pk_q3:3d}) | "
            f"[PLANT: cos16={pl_m['cos_prob16']:.3f}, C4={pl_m['qmi_c4']:.0f}mb]"
        )

    # Individual ring Q_BEAK_MI for R1 alone (n=19) and R3 alone (n=12)
    for rtag, rits, dp_dict in (("R1_only(n=19)", obs_r1, dealt_r1), ("R3_only(n=12)", obs_r3, dealt_r3)):
        angs = np.array([float(x["mid"]) for x in rits], dtype=np.float64)
        qids = w19.quadrant_ids_from_bounds(angs, r2_beaks)
        c4 = np.array([int(x["C4"]) for x in rits], dtype=np.int64)
        c3 = np.array([int(x["C3"]) for x in rits], dtype=np.int64)
        o_c4 = 1000.0 * w19.mi_bits_arrays(c4, qids, 4, 4)
        o_c3 = 1000.0 * w19.mi_bits_arrays(c3, qids, 3, 4)
        res_s = []
        for nm in ("WIDTH", "KIND"):
            d4 = [
                1000.0 * w19.mi_bits_arrays(
                    np.array([int(x["C4"]) for x in d], dtype=np.int64),
                    w19.quadrant_ids_from_bounds(np.array([float(x["mid"]) for x in d], dtype=np.float64), r2_beaks),
                    4, 4,
                )
                for d in dp_dict[nm]
            ]
            d3 = [
                1000.0 * w19.mi_bits_arrays(
                    np.array([int(x["C3"]) for x in d], dtype=np.int64),
                    w19.quadrant_ids_from_bounds(np.array([float(x["mid"]) for x in d], dtype=np.float64), r2_beaks),
                    3, 4,
                )
                for d in dp_dict[nm]
            ]
            _, z4, p4 = zp_stats(o_c4, d4)
            _, z3, p3 = zp_stats(o_c3, d3)
            res_s.append(f"{nm}: C4(z={z4:+.1f},p={p4}/{n_null}) C3(z={z3:+.1f},p={p3}/{n_null})")
        print(f"    Solo {rtag}: Q_BEAK_C4={o_c4:.1f}mb, Q_BEAK_C3={o_c3:.1f}mb | " + " | ".join(res_s))

    # ----------------------------------------------------------------------------------
    # 1A.2: OTHER LAYERS ON FIXED R2_BEAKS_V (BGO HEADS, PREFIXES, R2 4x17, CENTRE)
    # ----------------------------------------------------------------------------------
    print(f"\n  [1A.2] Orthogonal layers on FIXED R2_BEAKS_V quadrants (ZERO phase tuning, {n_null}x WIDTH & KIND DEALT):")
    layer_specs = (
        ("E_PAR_K4 (C0..C3)", "C4", 4),
        ("E_W18_K3 (C0..C2)", "C3", 3),
        ("HEAD_BGO {B,G,O}", "BGO", 3),
        ("PREF_HEAD_6 (qo/o/d/chsh/kt/oth)", "PF", 6),
        ("CANON_P_8 ('',o,qo,d,s,l,r,y)", "P_id", 8),
        ("BARE_VS_PREF_P (2)", "bare_P", 2),
    )
    for set_lbl, obs_its, dp_dict in (("R1+R3(n=31)", obs_r13, dealt_r13), ("R1+R3+R4(n=35)", obs_r134, dealt_r134)):
        print(f"    --- {set_lbl} ---")
        angs = np.array([float(x["mid"]) for x in obs_its], dtype=np.float64)
        qids = w19.quadrant_ids_from_bounds(angs, r2_beaks)
        for lname, akey, ncls in layer_specs:
            ca = np.array([int(x[akey]) for x in obs_its], dtype=np.int64)
            oq = 1000.0 * w19.mi_bits_arrays(ca, qids, ncls, 4)
            parts = []
            for nm in ("WIDTH", "KIND"):
                dq = [
                    1000.0 * w19.mi_bits_arrays(
                        np.array([int(x[akey]) for x in d], dtype=np.int64),
                        w19.quadrant_ids_from_bounds(np.array([float(x["mid"]) for x in d], dtype=np.float64), r2_beaks),
                        ncls, 4,
                    )
                    for d in dp_dict[nm]
                ]
                mu, z, p = zp_stats(oq, dq)
                parts.append(f"{nm}={mu:5.1f}mb(z={z:+4.1f},p={p:3d}/{n_null})")
            print(f"      {lname:<34}: Q_BEAK={oq:5.1f}mb | " + " | ".join(parts))

    # Print explicit BGO and PREF_HEAD contingency tables on R1+R3 (n=31)
    angs13 = np.array([float(x["mid"]) for x in obs_r13], dtype=np.float64)
    qids13 = w19.quadrant_ids_from_bounds(angs13, r2_beaks)
    print("    Contingency on R1+R3 (n=31) for BGO & PREF_HEAD across Q0..Q3:")
    for qi in range(4):
        sub = [obs_r13[i] for i in range(len(obs_r13)) if qids13[i] == qi]
        bc = collections.Counter(int(x["BGO"]) for x in sub)
        pc = collections.Counter(int(x["PF"]) for x in sub)
        b_s = " ".join(f"{BGO_NAMES[k][0]}:{bc[k]}" for k in range(3))
        p_s = " ".join(f"{PREF_HEAD_NAMES[k]}:{pc[k]}" for k in range(6) if pc[k] > 0)
        print(f"      {q_ranges[qi]:<18} (n={len(sub):2d}) | BGO[{b_s}] | PF[{p_s}]")

    # R2 4x17 repetitions inside Q0..Q3
    print("\n    [1A.2b] R2 4x17 alphabet repetitions vs R2_BEAKS_V quadrants Q0..Q3:")
    r2_items = rings[2]
    r2_angs = np.array([float(it["mid"]) for it in r2_items], dtype=np.float64)
    r2_qids = w19.quadrant_ids_from_bounds(r2_angs, r2_beaks)
    for qi in range(4):
        sub = [r2_items[i] for i in range(len(r2_items)) if r2_qids[i] == qi]
        seq = [str(it["text"]) for it in sub]
        has_f = "f" in seq
        has_p = "p" in seq
        # Also list which of the 4 canonical R2 quarters (0..16, 17..33, 34..50, 51..67) fall here
        r2_reps = sorted({int(it["place"]) // 17 for it in sub})
        print(
            f"      {q_ranges[qi]:<18} n={len(sub):2d} reps={r2_reps} f={int(has_f)} p={int(has_p)} | "
            + " ".join(seq)
        )
    # Note the exact f vs p asymmetry across the 4 repetitions of R2
    rep_seqs = [[str(r2_items[rep * 17 + k]["text"]) for k in range(17)] for rep in range(4)]
    diffs = [
        (k, [rep_seqs[r][k] for r in range(4)])
        for k in range(17)
        if len({rep_seqs[r][k] for r in range(4)}) > 1
    ]
    print(f"      R2 4x17 exact slot differences across the 4 reps (0..3): {diffs}")
    # Check alignment of R1+R3 C0/C3 paradigms with the two R2 halves: f-half (Q0+Q3) vs p-half (Q1+Q2)
    half_fp_13 = np.isin(qids13, [1, 2]).astype(np.int64)  # 0=f-half(Q0,Q3), 1=p-half(Q1,Q2)
    c4_13 = np.array([int(x["C4"]) for x in obs_r13], dtype=np.int64)
    c3_13 = np.array([int(x["C3"]) for x in obs_r13], dtype=np.int64)
    mi_fp_c4 = 1000.0 * w19.mi_bits_arrays(c4_13, half_fp_13, 4, 2)
    mi_fp_c3 = 1000.0 * w19.mi_bits_arrays(c3_13, half_fp_13, 3, 2)
    fp_parts = []
    for nm in ("WIDTH", "KIND"):
        d_c4, d_c3 = [], []
        for d in dealt_r13[nm]:
            qd = w19.quadrant_ids_from_bounds(np.array([float(x["mid"]) for x in d], dtype=np.float64), r2_beaks)
            hfp = np.isin(qd, [1, 2]).astype(np.int64)
            d_c4.append(1000.0 * w19.mi_bits_arrays(np.array([int(x["C4"]) for x in d], dtype=np.int64), hfp, 4, 2))
            d_c3.append(1000.0 * w19.mi_bits_arrays(np.array([int(x["C3"]) for x in d], dtype=np.int64), hfp, 3, 2))
        _, z4, p4 = zp_stats(mi_fp_c4, d_c4)
        _, z3, p3 = zp_stats(mi_fp_c3, d_c3)
        fp_parts.append(f"{nm}: C4(z={z4:+.1f},p={p4}/{n_null}) C3(z={z3:+.1f},p={p3}/{n_null})")
    print(f"      R2 f-half(Q0+Q3) vs p-half(Q1+Q2) on R1+R3: MI_C4={mi_fp_c4:.1f}mb, MI_C3={mi_fp_c3:.1f}mb | " + " | ".join(fp_parts))

    # Centre inscriptions vs Q0..Q3
    print("\n    [1A.2c] Centre inscriptions (9 items) aligned to R2_BEAKS_V quadrants Q0..Q3:")
    # Dominant C4 & C3 per quadrant on R1+R3
    dom_c4_q = {}
    dom_c3_q = {}
    for qi in range(4):
        sub = [obs_r13[i] for i in range(len(obs_r13)) if qids13[i] == qi]
        dom_c4_q[qi] = collections.Counter(int(x["C4"]) for x in sub).most_common(1)[0][0]
        dom_c3_q[qi] = collections.Counter(int(x["C3"]) for x in sub).most_common(1)[0][0]

    centre_items = raw_wheel["centre"]
    c_parsed = []
    match_c4 = match_c3 = 0
    for ci in centre_items:
        ang = float(ci["angle"])
        qi = int(w19.quadrant_ids_from_bounds(np.array([ang]), r2_beaks)[0])
        txt = str(ci["text"])
        pr, m, en = w9.canon_pme_split(txt, "CANON_A")
        c4 = end_to_c4.get(en, -1)
        c3 = end_to_c3.get(en, -1)
        m4 = int(c4 == dom_c4_q[qi])
        m3 = int(c3 == dom_c3_q[qi])
        match_c4 += m4
        match_c3 += m3
        c_parsed.append((qi, c4, c3))
        print(
            f"      centre[{ci['place']}] ang={ang:5.1f}d -> Q{qi} | {txt:<12} ({pr}|{m}|{en}) "
            f"C4=C{c4}(dom Q{qi}=C{dom_c4_q[qi]},hit={m4}) C3=C{c3}(dom Q{qi}=C{dom_c3_q[qi]},hit={m3})"
        )
    # Test centre C4 match across 4 rotations & 200x random quadrant assignment
    rng_c = random.Random(seed + 303)
    c_q = [x[0] for x in c_parsed]
    c_c4 = [x[1] for x in c_parsed]
    c_c3 = [x[2] for x in c_parsed]
    rot_hits_c4 = [sum(1 for q, c in zip(c_q, c_c4) if c == dom_c4_q[(q + s) % 4]) for s in range(4)]
    rot_hits_c3 = [sum(1 for q, c in zip(c_q, c_c3) if c == dom_c3_q[(q + s) % 4]) for s in range(4)]
    null_c4 = []
    null_c3 = []
    for _ in range(n_null):
        sh4 = list(c_c4)
        sh3 = list(c_c3)
        rng_c.shuffle(sh4)
        rng_c.shuffle(sh3)
        null_c4.append(sum(1 for q, c in zip(c_q, sh4) if c == dom_c4_q[q]))
        null_c3.append(sum(1 for q, c in zip(c_q, sh3) if c == dom_c3_q[q]))
    _, zc4, pc4 = zp_stats(float(match_c4), [float(x) for x in null_c4])
    _, zc3, pc3 = zp_stats(float(match_c3), [float(x) for x in null_c3])
    print(
        f"      Centre alignment to R1+R3 Q_dom: C4={match_c4}/9 (rot0..3={rot_hits_c4}, perm z={zc4:+.1f} p={pc4}/{n_null}) | "
        f"C3={match_c3}/9 (rot0..3={rot_hits_c3}, perm z={zc3:+.1f} p={pc3}/{n_null})"
    )

    # ----------------------------------------------------------------------------------
    # 1A.3: MAPPING Q0..Q3 OF f57v TO CURRIER B FOLIO / SECTION / ANCHOR PROFILES (ZL & IT)
    # ----------------------------------------------------------------------------------
    print(f"\n  [1A.3] Mapping f57v Q0..Q3 (R1+R3, n=31) to Currier B folio/section/anchor E-profiles (ZL & IT, {n_null}x DEALT):")

    def wheel_quad_profiles(items: list[dict[str, object]]) -> tuple[np.ndarray, np.ndarray]:
        angs = np.array([float(x["mid"]) for x in items], dtype=np.float64)
        qids = w19.quadrant_ids_from_bounds(angs, r2_beaks)
        p_c4 = np.zeros((4, 4), dtype=np.float64)
        p_e = np.zeros((4, len(ends_list)), dtype=np.float64)
        for idx, x in enumerate(items):
            qi = int(qids[idx])
            p_c4[qi, int(x["C4"])] += 1.0
            e = str(x["E"])
            if e in e2i:
                p_e[qi, e2i[e]] += 1.0
        p_c4 /= np.maximum(p_c4.sum(axis=1, keepdims=True), 1.0)
        p_e /= np.maximum(p_e.sum(axis=1, keepdims=True), 1.0)
        return p_c4, p_e

    obs_qc4, obs_qe = wheel_quad_profiles(obs_r13)
    dealt_q_profs = {
        nm: [wheel_quad_profiles(d) for d in dealt_r13[nm]]
        for nm in ("WIDTH", "KIND")
    }

    def words_profile(ws: list[str], e2c4: dict[str, int]) -> tuple[np.ndarray, np.ndarray]:
        vc = np.zeros(4, dtype=np.float64)
        ve = np.zeros(len(ends_list), dtype=np.float64)
        for w in ws:
            _, _, en = w9.canon_pme_split(w, "CANON_A")
            if en in e2c4:
                vc[e2c4[en]] += 1.0
            if en in e2i:
                ve[e2i[en]] += 1.0
        vc /= max(1.0, float(vc.sum()))
        ve /= max(1.0, float(ve.sum()))
        return vc, ve

    # Clean anchors f66r and f85r1
    anchor_words: dict[str, list[str]] = {}
    for pg in ("f66r", "f85r1"):
        lns = harness.load_clean(pg, min_words=3)
        anchor_words[pg] = [w for cl in lns for raw_w in cl.words for w in raw_w.split(",") if w]

    for tr_lbl, b_corp, b_meta, pm in (("B_ZL", b_zl, meta_zl, pmaps_zl), ("B_IT", b_it, meta_it, pmaps_it)):
        e2c4_tr: dict[str, int] = pm["end_to_c"][4]
        print(f"\n    === {tr_lbl} Section / Hand / Anchor vs f57v Q0..Q3 (cos_C4 / r_C4 | cos_E) ===")
        groups: list[tuple[str, list[str]]] = [
            ("ANCHOR_f66r", anchor_words["f66r"]),
            ("ANCHOR_f85r1", anchor_words["f85r1"]),
        ]
        for sec in ("BALNEO", "STARS", "HERBAL_B", "PHARMA", "ASTRO"):
            ws_s = [
                w for f, ps in b_corp.items() if b_meta[f]["section"] == sec
                for p in ps for ln in p for w in ln
            ]
            if len(ws_s) >= 200:
                groups.append((f"SEC_{sec}", ws_s))
        for hnd in ("H2", "H3"):
            ws_h = [
                w for f, ps in b_corp.items() if b_meta[f]["hand"] == hnd
                for p in ps for ln in p for w in ln
            ]
            if len(ws_h) >= 200:
                groups.append((f"HAND_{hnd}", ws_h))

        for gname, gws in groups:
            vc, ve = words_profile(gws, e2c4_tr)
            c4_sims = [cosine_sim(vc, obs_qc4[q]) for q in range(4)]
            c4_rs = [pearson_corr(vc, obs_qc4[q]) for q in range(4)]
            e_sims = [cosine_sim(ve, obs_qe[q]) for q in range(4)]
            best_c4 = int(np.argmax(c4_sims))
            best_e = int(np.argmax(e_sims))
            c4_s = " ".join(f"Q{q}:{c4_sims[q]:.3f}({c4_rs[q]:+.2f})" for q in range(4))
            e_s = " ".join(f"Q{q}:{e_sims[q]:.3f}" for q in range(4))
            prof_s = "/".join(f"{100*vc[c]:.0f}" for c in range(4))
            print(f"      {gname:<14} (n={len(gws):5d}, C0..3={prof_s:>11}) | C4[{c4_s}] ->Q{best_c4} | E[{e_s}] ->Q{best_e}")

        # Per-folio assignment across all Currier B folios (n>=80 tokens)
        fol_vecs_c4: list[tuple[str, str, np.ndarray, np.ndarray]] = []
        for f in sorted(b_corp):
            ws_f = [w for p in b_corp[f] for ln in p for w in ln]
            if len(ws_f) >= 80:
                vc, ve = words_profile(ws_f, e2c4_tr)
                fol_vecs_c4.append((f, b_meta[f]["section"], vc, ve))
        F_c4 = np.stack([x[2] for x in fol_vecs_c4], axis=0)  # (N_fol, 4)
        F_e = np.stack([x[3] for x in fol_vecs_c4], axis=0)   # (N_fol, 22)
        F_c4_u = F_c4 / np.maximum(np.linalg.norm(F_c4, axis=1, keepdims=True), 1e-12)
        F_e_u = F_e / np.maximum(np.linalg.norm(F_e, axis=1, keepdims=True), 1e-12)
        sec_names = sorted({x[1] for x in fol_vecs_c4})
        sec_ids = np.array([sec_names.index(x[1]) for x in fol_vecs_c4], dtype=np.int64)
        n_sec = len(sec_names)

        def eval_folio_match(qc4: np.ndarray, qe: np.ndarray) -> dict[str, float]:
            qc4_u = qc4 / np.maximum(np.linalg.norm(qc4, axis=1, keepdims=True), 1e-12)
            qe_u = qe / np.maximum(np.linalg.norm(qe, axis=1, keepdims=True), 1e-12)
            sc4 = F_c4_u @ qc4_u.T  # (N_fol, 4)
            se = F_e_u @ qe_u.T     # (N_fol, 4)
            best_q4 = np.argmax(sc4, axis=1)
            best_qe = np.argmax(se, axis=1)
            mean_max_c4 = float(np.max(sc4, axis=1).mean())
            mean_max_e = float(np.max(se, axis=1).mean())
            # Margin = best - second best (specificity of quadrant match)
            s4_sort = np.sort(sc4, axis=1)
            se_sort = np.sort(se, axis=1)
            marg_c4 = float((s4_sort[:, -1] - s4_sort[:, -2]).mean())
            marg_e = float((se_sort[:, -1] - se_sort[:, -2]).mean())
            # MI(best_q; section) across folios (do different sections map to different Q?)
            mi_sec_c4 = 1000.0 * w19.mi_bits_arrays(best_q4, sec_ids, 4, n_sec)
            mi_sec_e = 1000.0 * w19.mi_bits_arrays(best_qe, sec_ids, 4, n_sec)
            # Fraction of all 4 quadrants winning at least one folio
            q_used_c4 = len(set(best_q4.tolist()))
            return {
                "max_c4": mean_max_c4,
                "max_e": mean_max_e,
                "marg_c4": marg_c4,
                "marg_e": marg_e,
                "mi_sec_c4": mi_sec_c4,
                "mi_sec_e": mi_sec_e,
                "q_used_c4": float(q_used_c4),
                "best_q4": best_q4,
                "best_qe": best_qe,
            }

        obs_fm = eval_folio_match(obs_qc4, obs_qe)
        # Distribution of winning Q per section
        sec_q_str = []
        for s_i, sn in enumerate(sec_names):
            cnt_q = collections.Counter(int(obs_fm["best_q4"][i]) for i in range(len(fol_vecs_c4)) if sec_ids[i] == s_i)
            sec_q_str.append(f"{sn}:" + "/".join(f"Q{q}={cnt_q[q]}" for q in range(4) if cnt_q[q] > 0))
        print(f"      Folio argmax_Q (C4, N_fol={len(fol_vecs_c4)}): " + " | ".join(sec_q_str))
        for nm in ("WIDTH", "KIND"):
            ds = [eval_folio_match(qc, qe) for qc, qe in dealt_q_profs[nm]]
            _, z_mc4, p_mc4 = zp_stats(obs_fm["max_c4"], [x["max_c4"] for x in ds])
            _, z_me, p_me = zp_stats(obs_fm["max_e"], [x["max_e"] for x in ds])
            _, z_mg4, p_mg4 = zp_stats(obs_fm["marg_c4"], [x["marg_c4"] for x in ds])
            _, z_mi4, p_mi4 = zp_stats(obs_fm["mi_sec_c4"], [x["mi_sec_c4"] for x in ds])
            _, z_mie, p_mie = zp_stats(obs_fm["mi_sec_e"], [x["mi_sec_e"] for x in ds])
            print(
                f"      vs {nm:<5} DEALT: max_cosC4={obs_fm['max_c4']:.3f}(z={z_mc4:+.1f},p={p_mc4:3d}) "
                f"margC4={obs_fm['marg_c4']:.3f}(z={z_mg4:+.1f},p={p_mg4:3d}) "
                f"max_cosE={obs_fm['max_e']:.3f}(z={z_me:+.1f},p={p_me:3d}) | "
                f"MI(bestQ;sec): C4={obs_fm['mi_sec_c4']:.1f}mb(z={z_mi4:+.1f},p={p_mi4:3d}), "
                f"E={obs_fm['mi_sec_e']:.1f}mb(z={z_mie:+.1f},p={p_mie:3d})"
            )

    return {"r2_beaks": r2_beaks, "phase_obs": phase_obs}


# ======================================================================================
# RULE-BASED MEDIEVAL LATIN STEMMER/LEMMATIZER (100% LOSSLESS stem + suffix == word)
# ======================================================================================

# Ordered longest-first authentic medieval Latin inflectional endings (folded17-compatible:
# v->u, q->c, h dropped, x->s, ae->e/ae)
LATIN_MORPH_SUFFIXES: tuple[str, ...] = (
    # 5-6 char verb/noun endings
    "ationis", "ationem", "atione", "ationes", "atibus", "ionibus",
    "antur", "entur", "untur", "abant", "ebant", "erunt", "isset", "erint",
    "orum", "arum", "ibus", "ebat", "abat", "erat", "itur", "atur", "etur",
    "amus", "atis", "emus", "etis", "imus", "itis", "andi", "ando", "endi", "endo",
    "isse", "iste", "tate", "tatis", "tatem", "mine", "minis",
    # 3 char
    "ant", "ent", "unt", "tur", "mur", "ris", "tis", "mus", "bat", "bit", "rat", "rit",
    "ius", "ium", "iam", "iae", "iis", "ior", "iss", "rum", "bus", "tas", "tem", "tis",
    "nem", "nis", "num", "tor", "tri", "are", "ere", "ire", "ari", "eri", "iri",
    "ans", "ens", "nte", "nti", "nto", "nta",
    # 2 char
    "am", "as", "ae", "is", "us", "um", "os", "em", "es", "en", "ei", "er",
    "at", "et", "it", "nt", "ur", "re", "te", "to", "ta", "ti", "tu",
    "ia", "ie", "io", "iu", "os", "or", "al", "ar",
    # 1 char
    "a", "e", "i", "o", "u", "s", "t", "m",
)


def split_latin_morph_lossless(w: str) -> tuple[str, str]:
    """
    Deterministic 100% lossless rule-based medieval Latin inflectional splitter:
    returns (stem, suffix) such that stem + suffix == w identically.
    Requires len(stem) >= 3 (or >= 2 for short 4-char words with 2-char inflection).
    """
    n = len(w)
    if n <= 3:
        return w, ""
    for suf in LATIN_MORPH_SUFFIXES:
        ls = len(suf)
        if n > ls and w.endswith(suf):
            min_st = 3 if ls <= 2 else (3 if n >= 6 else 2)
            if n - ls >= min_st:
                return w[:-ls], suf
    return w, ""


def split_suf2_generic(w: str) -> tuple[str, str]:
    if len(w) >= 5:
        return w[:-2], w[-2:]
    if len(w) >= 4:
        return w[:-1], w[-1:]
    return w, ""


# ======================================================================================
# PART 1B: NATURAL SPATIAL E|DIFF_M SCALE LADDER S1..S6 IN 15th-c HISTORICAL CORPORA
# ======================================================================================

def build_generic_paradigm_maps(
    by_fol: dict[str, list[list[list[str]]]],
    splitter,
    min_freq: int = 10,
) -> tuple[dict[str, int], dict[str, int]]:
    by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    by_tail: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    e_glob: collections.Counter[str] = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    m, e = splitter(w)
                    by_m[m][e] += 1
                    tl = m[-1] if m else ""
                    by_tail[tl][e] += 1
                    e_glob[e] += 1

    ends = [e for e, _ in e_glob.most_common(64)]
    e2i = {e: i for i, e in enumerate(ends)}
    stems = sorted(
        (m for m, ec in by_m.items() if sum(ec.values()) >= min_freq),
        key=lambda m: (-sum(by_m[m].values()), m),
    )
    if len(stems) < 8:
        stems = sorted(by_m.keys(), key=lambda m: (-sum(by_m[m].values()), m))[: min(len(by_m), 100)]

    P = np.zeros((len(stems), len(ends)), dtype=np.float64)
    wts = np.zeros(len(stems), dtype=np.float64)
    for i, m in enumerate(stems):
        tot = sum(by_m[m].values())
        wts[i] = float(tot)
        for e, c in by_m[m].items():
            if e in e2i:
                P[i, e2i[e]] = c / max(1, tot)
    U = P / np.maximum(np.linalg.norm(P, axis=1, keepdims=True), 1e-12)
    labels, _ = w18.spherical_kmeans(U, 4, n_init=15, seed=SEED)

    cl_profs = np.zeros((4, len(ends)), dtype=np.float64)
    s2c_freq: dict[str, int] = {}
    for j in range(4):
        idxs = [i for i in range(len(stems)) if labels[i] == j]
        for i in idxs:
            cl_profs[j] += wts[i] * P[i]
            s2c_freq[stems[i]] = j
        cl_profs[j] /= max(1e-12, float(cl_profs[j].sum()))
    prof_u = cl_profs / np.maximum(np.linalg.norm(cl_profs, axis=1, keepdims=True), 1e-12)

    t2c: dict[str, int] = {}
    for tl, ec in by_tail.items():
        vec = np.zeros(len(ends), dtype=np.float64)
        tot = sum(ec.values())
        for e, c in ec.items():
            if e in e2i:
                vec[e2i[e]] = c / max(1, tot)
        nv = float(np.linalg.norm(vec))
        t2c[tl] = int(np.argmax(prof_u @ (vec / nv))) if nv > 1e-12 else 0

    stem_to_c4 = {m: (s2c_freq[m] if m in s2c_freq else t2c.get(m[-1] if m else "", 0)) for m in by_m}
    end_to_c4: dict[str, int] = {}
    for e in e_glob:
        if e in e2i:
            ei = e2i[e]
            end_to_c4[e] = max(range(4), key=lambda ci: float(cl_profs[ci, ei]))
        else:
            end_to_c4[e] = 0
    return stem_to_c4, end_to_c4


def compute_generic_e_ladder(
    by_fol: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    splitter,
    stem_to_c4: dict[str, int],
    end_to_c4: dict[str, int],
    body_only: bool = True,
    n_null: int = 100,
    seed: int = SEED,
) -> dict[str, object]:
    """
    Generalized version of W19's exact O(N) S1..S6 E-ladder (SAME_M, DIFF_M_SAME_C,
    DIFF_M_ANY, CEND_DIFF_M, 100x GLOB/WSEC/WFOL nulls + FolMarg/ParaMarg deconvolution)
    accepting any (m, e) = splitter(w) function.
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
                m, e = splitter(w)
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

    l12_a_l, l12_b_l = [], []
    for i in range(n_rec):
        pu = recs[i][5]
        if i + 1 < n_rec and recs[i + 1][5] == pu:
            l12_a_l.append(i)
            l12_b_l.append(i + 1)
        if i + 2 < n_rec and recs[i + 2][5] == pu:
            l12_a_l.append(i)
            l12_b_l.append(i + 2)
    l12_a = np.array(l12_a_l, dtype=np.int64)
    l12_b = np.array(l12_b_l, dtype=np.int64)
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

    g_list = (
        encode_group([r[5] for r in recs]),
        encode_group([r[4] for r in recs]),
        encode_group([r[6] for r in recs]),
        encode_group([r[7] for r in recs]),
        encode_group([r[8] for r in recs]),
        np.zeros(n_rec, dtype=np.int64),
    )

    def c2(arr: np.ndarray) -> int:
        if len(arr) < 2:
            return 0
        mx = int(arr.max())
        if mx < 65536:
            cnt = np.bincount(arr)
        else:
            _, cnt = np.unique(arr, return_counts=True)
        return int(np.sum(cnt * (cnt - 1) // 2))

    gm_dup_idx, gm_scaled, gm_c_scaled, gc_scaled, g_scaled_e, g_scaled_ce = [], [], [], [], [], []
    tot_all_g, tot_sm_g, tot_sc_g = [], [], []
    for g in g_list:
        tot_all_g.append(c2(g))
        gm = encode_group(list(zip(g.tolist(), m_arr.tolist())))
        gm_cnt = np.bincount(gm)
        tot_sm_g.append(int(np.sum(gm_cnt * (gm_cnt - 1) // 2)))
        d_idx = np.nonzero(gm_cnt[gm] >= 2)[0]
        gm_sub = encode_group(gm[d_idx].tolist()) if len(d_idx) > 0 else np.empty(0, dtype=np.int64)
        gm_dup_idx.append(d_idx)
        gm_scaled.append(gm_sub * n_e)
        gm_c_scaled.append(gm_sub * n_c)
        gc = g * n_c + cs_arr
        tot_sc_g.append(c2(gc))
        gc_scaled.append(gc * n_e)
        g_scaled_e.append(g * n_e)
        g_scaled_ce.append(g * n_c)

    def diff_levels(vals: list[int], sub_l12: int) -> list[int]:
        return [vals[0] - sub_l12, vals[1] - vals[0], vals[2] - vals[1], vals[3] - vals[2], vals[4] - vals[3], vals[5] - vals[4]]

    den_sm = diff_levels(tot_sm_g, int(l12_same_m.sum()))
    den_dm = diff_levels([a - m for a, m in zip(tot_all_g, tot_sm_g)], int(l12_diff_m.sum()))
    den_dm_sc = diff_levels([c - m for c, m in zip(tot_sc_g, tot_sm_g)], int(l12_diff_m_same_cs.sum()))

    def eval_e(e_arr: np.ndarray) -> dict[str, list[float]]:
        ce_arr = e_to_ce_arr[e_arr]
        l12_eq_e = e_arr[l12_a] == e_arr[l12_b]
        l12_eq_ce = ce_arr[l12_a] == ce_arr[l12_b]
        he_all_g = [c2(gs + e_arr) for gs in g_scaled_e]
        he_sm_g = [c2(gms + e_arr[didx]) for gms, didx in zip(gm_scaled, gm_dup_idx)]
        he_sc_g = [c2(gcs + e_arr) for gcs in gc_scaled]
        hce_all_g = [c2(gce + ce_arr) for gce in g_scaled_ce]
        hce_sm_g = [c2(gmcs + ce_arr[didx]) for gmcs, didx in zip(gm_c_scaled, gm_dup_idx)]

        num_sm = diff_levels(he_sm_g, int((l12_eq_e & l12_same_m).sum()))
        num_dm = diff_levels([a - m for a, m in zip(he_all_g, he_sm_g)], int((l12_eq_e & l12_diff_m).sum()))
        num_dm_sc = diff_levels([c - m for c, m in zip(he_sc_g, he_sm_g)], int((l12_eq_e & l12_diff_m_same_cs).sum()))
        num_ce_dm = diff_levels([a - m for a, m in zip(hce_all_g, hce_sm_g)], int((l12_eq_ce & l12_diff_m).sum()))
        return {
            "SAME_M": [100.0 * num_sm[i] / max(1, den_sm[i]) for i in range(6)],
            "DIFF_M_SAME_C": [100.0 * num_dm_sc[i] / max(1, den_dm_sc[i]) for i in range(6)],
            "DIFF_M_ANY": [100.0 * num_dm[i] / max(1, den_dm[i]) for i in range(6)],
            "CEND_DIFF_M": [100.0 * num_ce_dm[i] / max(1, den_dm[i]) for i in range(6)],
        }

    obs = eval_e(e_arr0)

    def build_groups(key_fn) -> list[np.ndarray]:
        d: dict = collections.defaultdict(list)
        for idx, r in enumerate(recs):
            d[key_fn(r)].append(idx)
        return [np.array(v, dtype=np.int64) for v in d.values() if len(v) >= 2]

    grp_wsec = build_groups(lambda r: (r[0], r[8]))
    grp_wfol = build_groups(lambda r: (r[0], r[4]))

    def run_null_perm(groups: list[np.ndarray], rseed: int) -> dict[str, np.ndarray]:
        rng = np.random.default_rng(rseed)
        res = {k: np.zeros((n_null, 6), dtype=np.float64) for k in ("SAME_M", "DIFF_M_SAME_C", "DIFF_M_ANY")}
        for rep in range(n_null):
            sh = e_arr0.copy()
            for idxs in groups:
                sh[idxs] = rng.permutation(sh[idxs])
            ev = eval_e(sh)
            for k in res:
                res[k][rep] = ev[k]
        return res

    n_wsec = run_null_perm(grp_wsec, seed + 1)
    n_wfol = run_null_perm(grp_wfol, seed + 2)

    # Marginal product deconvolution (only if n_e <= 120; collapse rare endings beyond top-64 into bucket 64 for fast CDF)
    e_cnt = np.bincount(e_arr0, minlength=n_e)
    top_e_idx = np.argsort(-e_cnt)[:64]
    e_remapped = np.full(n_e, len(top_e_idx), dtype=np.int64)
    for new_i, old_i in enumerate(top_e_idx):
        e_remapped[old_i] = new_i
    n_ec = len(top_e_idx) + 1 if n_e > len(top_e_idx) else n_e
    e_comp = e_remapped[e_arr0] if n_e > len(top_e_idx) else e_arr0

    sec_m_cnt: dict[tuple[str, int], np.ndarray] = {}
    sec_c_cnt: dict[tuple[str, int], np.ndarray] = {}
    fol_c_cnt: dict[tuple[str, int], np.ndarray] = {}
    par_c_cnt: dict[tuple[int, int], np.ndarray] = {}
    for idx, r in enumerate(recs):
        sec, fol, pu, mi, cs, ei = r[8], r[4], r[5], int(m_arr[idx]), r[2], int(e_comp[idx])
        for dct, key in ((sec_m_cnt, (sec, mi)), (sec_c_cnt, (sec, cs)), (fol_c_cnt, (fol, cs)), (par_c_cnt, (pu, cs))):
            if key not in dct:
                dct[key] = np.zeros(n_ec, dtype=np.float64)
            dct[key][ei] += 1.0

    def run_marg_sim(use_para: bool, rseed: int, n_rep: int = 30) -> dict[str, np.ndarray]:
        rng = np.random.default_rng(rseed)
        cdf_mat = np.empty((n_rec, n_ec), dtype=np.float64)
        q_cache: dict[tuple, np.ndarray] = {}
        for idx, r in enumerate(recs):
            u = r[5] if use_para else r[4]
            mi, sec, cs = int(m_arr[idx]), r[8], r[2]
            key = (u, mi, sec, cs)
            cdf = q_cache.get(key)
            if cdf is None:
                p_sm = sec_m_cnt[(sec, mi)] + 0.05
                p_sm /= p_sm.sum()
                p_sc = sec_c_cnt[(sec, cs)] + 0.5
                p_sc /= p_sc.sum()
                u_cnt = par_c_cnt[(u, cs)] if use_para else fol_c_cnt[(u, cs)]
                p_uc = u_cnt + 0.5 * p_sc
                p_uc /= p_uc.sum()
                q = p_sm * (p_uc / np.maximum(p_sc, 1e-9))
                q /= q.sum()
                cdf = np.cumsum(q)
                cdf[-1] = 1.0
                q_cache[key] = cdf
            cdf_mat[idx] = cdf
        res = {k: np.zeros((n_rep, 6), dtype=np.float64) for k in ("SAME_M", "DIFF_M_ANY")}
        # Evaluate on compressed E (exact when n_e <= 64, tiny floor diff otherwise)
        gs_c = [g * n_ec for g in g_list]
        gms_c = [(gm_s // n_e) * n_ec for gm_s in gm_scaled]
        for rep in range(n_rep):
            u_draw = rng.random((n_rec, 1))
            sim_e = np.sum(cdf_mat < u_draw, axis=1).astype(np.int64)
            l12_eq = sim_e[l12_a] == sim_e[l12_b]
            he_all = [c2(gs + sim_e) for gs in gs_c]
            he_sm = [c2(gms + sim_e[didx]) for gms, didx in zip(gms_c, gm_dup_idx)]
            nsm = diff_levels(he_sm, int((l12_eq & l12_same_m).sum()))
            ndm = diff_levels([a - m for a, m in zip(he_all, he_sm)], int((l12_eq & l12_diff_m).sum()))
            res["SAME_M"][rep] = [100.0 * nsm[i] / max(1, den_sm[i]) for i in range(6)]
            res["DIFF_M_ANY"][rep] = [100.0 * ndm[i] / max(1, den_dm[i]) for i in range(6)]
        return res

    mfol = run_marg_sim(False, seed + 3, n_rep=15)
    mpar = run_marg_sim(True, seed + 4, n_rep=15)

    def z_p_idx(metric: str, nd: dict[str, np.ndarray], idx: int) -> tuple[float, float, int]:
        xs = nd[metric][:, idx]
        mu = float(xs.mean())
        sd = float(xs.std(ddof=1)) if len(xs) > 1 else 1e-9
        op = obs[metric][idx]
        return mu, (op - mu) / max(1e-9, sd), int((xs >= op).sum())

    # Key summary stats
    wsec_s1_dm, z_wsec_s1_dm, p_wsec_s1_dm = z_p_idx("DIFF_M_ANY", n_wsec, 0)
    wfol_s1_dm, z_wfol_s1_dm, p_wfol_s1_dm = z_p_idx("DIFF_M_ANY", n_wfol, 0)
    wsec_s2_dm, z_wsec_s2_dm, _ = z_p_idx("DIFF_M_ANY", n_wsec, 1)
    wsec_s4_dm, z_wsec_s4_dm, _ = z_p_idx("DIFF_M_ANY", n_wsec, 3)

    wsec_s1_sm, z_wsec_s1_sm, _ = z_p_idx("SAME_M", n_wsec, 0)
    wfol_s1_sm, z_wfol_s1_sm, p_wfol_s1_sm = z_p_idx("SAME_M", n_wfol, 0)

    # FolMarg% (on S1..S4 mean over WSEC) and ParaMarg% (S1 over WFOL) for SAME_M & DIFF_M_ANY
    g_s1_wfol_sm = obs["SAME_M"][0] - wfol_s1_sm
    g_s1_wfol_dm = obs["DIFF_M_ANY"][0] - wfol_s1_dm
    d_para_sm = float(mpar["SAME_M"][:, 0].mean() - mfol["SAME_M"][:, 0].mean())
    d_para_dm = float(mpar["DIFF_M_ANY"][:, 0].mean() - mfol["DIFF_M_ANY"][:, 0].mean())
    pct_para_sm = (100.0 * d_para_sm / g_s1_wfol_sm) if abs(g_s1_wfol_sm) >= 0.05 else float("nan")
    pct_para_dm = (100.0 * d_para_dm / g_s1_wfol_dm) if abs(g_s1_wfol_dm) >= 0.05 else float("nan")

    g_s2_wsec_dm = obs["DIFF_M_ANY"][1] - wsec_s2_dm
    d_fol_s2_dm = float(mfol["DIFF_M_ANY"][:, 1].mean()) - wsec_s2_dm
    pct_fol_s2_dm = (100.0 * d_fol_s2_dm / g_s2_wsec_dm) if abs(g_s2_wsec_dm) >= 0.05 else float("nan")

    return {
        "n_rec": n_rec,
        "n_e": n_e,
        "obs": obs,
        "z_wsec_s1_sm": z_wsec_s1_sm,
        "z_wfol_s1_sm": z_wfol_s1_sm,
        "p_wfol_s1_sm": p_wfol_s1_sm,
        "g_s1_wfol_sm": g_s1_wfol_sm,
        "z_wsec_s1_dm": z_wsec_s1_dm,
        "z_wsec_s2_dm": z_wsec_s2_dm,
        "z_wsec_s4_dm": z_wsec_s4_dm,
        "z_wfol_s1_dm": z_wfol_s1_dm,
        "p_wfol_s1_dm": p_wfol_s1_dm,
        "g_s1_wfol_dm": g_s1_wfol_dm,
        "g_s1_wsec_dm": obs["DIFF_M_ANY"][0] - wsec_s1_dm,
        "g_s2_wsec_dm": g_s2_wsec_dm,
        "pct_fol_s2_dm": pct_fol_s2_dm,
        "pct_para_sm": pct_para_sm,
        "pct_para_dm": pct_para_dm,
    }


def run_part1b_historical_e_diffm(
    b_zl: dict[str, list[list[list[str]]]],
    meta_zl: dict[str, dict[str, str]],
    b_it: dict[str, list[list[list[str]]]],
    meta_it: dict[str, dict[str, str]],
    reglue_zl: dict[str, list[list[list[str]]]],
    reglue_it: dict[str, list[list[list[str]]]],
    lat_prose: dict[str, list[list[list[str]]]],
    pmaps_zl: dict[str, object],
    pmaps_it: dict[str, object],
    pmaps_rg_zl: dict[str, object],
    n_null: int = 100,
) -> list[dict[str, object]]:
    print(f"\n=== PART 1B: NATURAL SPATIAL E|DIFF_M S1..S6 LADDER IN 15th-c HISTORICAL CORPORA ({n_null}x PAIRED NULLS) ===")
    b_fols_sorted = sorted(b_zl)
    b_shape = [[[len(ln) for ln in p] for p in b_zl[f]] for f in b_fols_sorted]
    target_n = sum(L for fp in b_shape for p in fp for L in p)

    def make_meta_aligned(corp: dict[str, list[list[list[str]]]]) -> dict[str, dict[str, str]]:
        m_out: dict[str, dict[str, str]] = {}
        for i, f in enumerate(sorted(corp)):
            bf = b_fols_sorted[min(i, len(b_fols_sorted) - 1)]
            m_out[f] = dict(meta_zl[bf])
        return m_out

    def load_period_aligned(fn: str, force_fixed: bool) -> tuple[dict[str, list[list[list[str]]]], dict[str, dict[str, str]], str]:
        txt = (PERIOD_DIR / fn).read_text(encoding="utf-8", errors="replace")
        raw_paras = [w17.normalize_historical_words(pg) for pg in re.split(r"\n\s*\n", txt) if pg.strip()]
        raw_paras = [pg for pg in raw_paras if pg]
        corp, ptag = w17.build_aligned_corpus(raw_paras, b_shape, target_n, force_fixed=force_fixed)
        return corp, make_meta_aligned(corp), ptag

    def canon_b_split(w: str) -> tuple[str, str]:
        _, m, e = w9.canon_pme_split(w, "CANON_A")
        return m, e

    jobs: list[tuple[str, str, dict, dict, object, dict | None, dict | None]] = [
        ("CURRIER_B_ZL(CANON)", "B_REAL", b_zl, meta_zl, canon_b_split, pmaps_zl["stem_to_c"][4], pmaps_zl["end_to_c"][4]),
        ("CURRIER_B_IT(CANON)", "B_REAL", b_it, meta_it, canon_b_split, pmaps_it["stem_to_c"][4], pmaps_it["end_to_c"][4]),
        ("REGLUE_LRS_ZL(CANON)", "B_REAL", reglue_zl, meta_zl, canon_b_split, pmaps_rg_zl["stem_to_c"][4], pmaps_rg_zl["end_to_c"][4]),
        ("CURRIER_B_ZL(SUF2)", "B_REAL", b_zl, meta_zl, split_suf2_generic, None, None),
    ]

    for cname, fn, ffix, sp_tag, sp_fn in (
        ("LAT_EGERTON747(SUF2)", "latin_herbarium_egerton747.txt", False, None, split_suf2_generic),
        ("LAT_EGERTON747(MRPH)", "latin_herbarium_egerton747.txt", False, None, split_latin_morph_lossless),
        ("LAT_TROTULA(SUF2)", "latin_trotula.txt", False, None, split_suf2_generic),
        ("LAT_TROTULA(MRPH)", "latin_trotula.txt", False, None, split_latin_morph_lossless),
        ("ITAMED_CRESCEN(SUF2)", "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt", False, None, split_suf2_generic),
        ("OLDCZ_HERBAR(SUF2)", "oldczech_herbar_se_zdravovedou.txt", True, None, split_suf2_generic),
        ("HUNG_JOKAI(SUF2)", "hungarian_jokai_kodex.txt", True, None, split_suf2_generic),
    ):
        corp, meta_c, ptag = load_period_aligned(fn, ffix)
        jobs.append((cname, ptag, corp, meta_c, sp_fn, None, None))

    jobs.append(("LAT_3TR_COMB(SUF2)", "FIXED_PARA_LEN", lat_prose, meta_zl, split_suf2_generic, None, None))
    jobs.append(("LAT_3TR_COMB(MRPH)", "FIXED_PARA_LEN", lat_prose, meta_zl, split_latin_morph_lossless, None, None))

    print(
        f"  {'Corpus':<21} {'Para':<8} | {'SAME_M S1..S6 (%)':<31} {'S1>WF(z)':>11} | "
        f"{'DIFF_M_ANY S1..S6 (%)':<31} {'S1>WF(z,p)':>12} {'S1/S2/S4>WS z':>14} | {'FolS2%':>6} {'ParDM%':>6}"
    )
    print("  " + "-" * 154)
    results = []
    for ji, (cname, ptag, corp, meta_c, sp_fn, s2c, e2c) in enumerate(jobs):
        if s2c is None or e2c is None:
            s2c, e2c = build_generic_paradigm_maps(corp, sp_fn, min_freq=10)
        res = compute_generic_e_ladder(corp, meta_c, sp_fn, s2c, e2c, body_only=True, n_null=n_null, seed=SEED + 500 + ji * 11)
        obs = res["obs"]
        sm_s = "->".join(f"{obs['SAME_M'][i]:4.1f}" for i in range(6))
        dm_s = "->".join(f"{obs['DIFF_M_ANY'][i]:4.1f}" for i in range(6))
        dc_s = "->".join(f"{obs['DIFF_M_SAME_C'][i]:4.1f}" for i in range(6))
        fs2 = f"{res['pct_fol_s2_dm']:5.0f}%" if not math.isnan(res["pct_fol_s2_dm"]) else "   -- "
        pdm = f"{res['pct_para_dm']:5.0f}%" if not math.isnan(res["pct_para_dm"]) else "   -- "
        ptag_s = "NAT" if ptag == "NAT_PARA" else ("B_REAL" if ptag == "B_REAL" else "FIXED")
        print(
            f"  {cname:<21} {ptag_s:<8} | {sm_s:<31} {res['g_s1_wfol_sm']:+4.2f}({res['z_wfol_s1_sm']:+4.1f}) | "
            f"{dm_s:<31} {res['g_s1_wfol_dm']:+4.2f}({res['z_wfol_s1_dm']:+4.1f},{res['p_wfol_s1_dm']:2d}) "
            f"{res['z_wsec_s1_dm']:+4.1f}/{res['z_wsec_s2_dm']:+4.1f}/{res['z_wsec_s4_dm']:+4.1f} | {fs2:>6} {pdm:>6}"
        )
        print(f"    -> DIFF_M_SAME_C={dc_s} | S1>WSEC DIFF_M gain={res['g_s1_wsec_dm']:+.2f}pp (S1-S6={obs['DIFF_M_ANY'][0]-obs['DIFF_M_ANY'][5]:+.2f}pp)")
        results.append({"name": cname, "para": ptag_s, **res})
    return results


# ======================================================================================
# PART 2: 3 REVERSIBLE (200/200 RT, ZERO SAT, ZERO HOMOPHONES) ENCODERS OVER 15th-c LATIN
# ======================================================================================

# Top-31 authentic medieval Latin function words in folded17 (Egerton 747 + Trotula + Balneis = 28.06% of tokens!)
# Bank A (21 function words -> E slots 1..21; slot 0 = NONE; P freely drawn from {'', 'qo', 'o', 'd'} ~97.5% of tokens!)
FUNC_BANK_A: tuple[str, ...] = (
    "et", "in", "est", "cum", "de", "ad", "contra", "uel", "es", "eius",
    "cuod", "si", "per", "etiam", "non", "autem", "sunt", "ut", "cue", "cuia", "oc",
)
# Bank B (10 next function words -> E slots 0..9; P drawn from {'s', 'l', 'r', 'y'} ~2.5% of tokens!)
FUNC_BANK_B: tuple[str, ...] = (
    "sed", "cui", "enim", "super", "sic", "tamen", "uero", "item", "modo", "cuam",
)
FUNC_ALL_31: tuple[str, ...] = FUNC_BANK_A + FUNC_BANK_B
FUNC_SET_31: frozenset[str] = frozenset(FUNC_ALL_31)
FUNC_TO_BANK_SLOT: dict[str, tuple[int, int]] = {
    **{w: (0, i + 1) for i, w in enumerate(FUNC_BANK_A)},
    **{w: (1, i) for i, w in enumerate(FUNC_BANK_B)},
}
BANK_SLOT_TO_FUNC: dict[tuple[int, int], str | None] = {
    (0, 0): None,
    **{(0, i + 1): w for i, w in enumerate(FUNC_BANK_A)},
    **{(1, i): w for i, w in enumerate(FUNC_BANK_B)},
}
P_BANK_A: tuple[str, ...] = ("", "qo", "o", "d")
P_BANK_B: tuple[str, ...] = ("s", "l", "r", "y")


def build_tail_governed_core_banks_v2(
    b_by_fol: dict[str, list[list[list[str]]]],
    need_c: dict[int, int],
) -> dict[int, list[str]]:
    """
    Extended W19 tail-governed core bank builder supporting larger lossless vocabularies
    (up to ~12,000 distinct M cores, 0 homophones, 0 CLITIC overlap, 0% CANON_A leak
    across all 8 prefixes P_POOL_A and all 22 endings CANON_ENDS_STR).
    """
    probe_pe = (
        ("", "aiin"), ("qo", "edy"), ("o", "y"), ("d", "ar"),
        ("s", "ol"), ("l", "s"), ("r", "ar"), ("y", "dy"),
    )

    def safe_core(m: str, full_check: bool = False) -> bool:
        if not m or re.search(r"(ch|sh)c([ktpf])h", m) or m[-1] in "eodai":
            return False
        if m in CLITIC_SET:
            return False
        if not full_check and m[0] in ("q", "o", "y", "d", "l", "r", "s"):
            return False
        tl = w18.m_tail_canon(m)
        if tl not in w19.TAIL_TO_C_BANK:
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

    for m, _ in m_counts.most_common():
        if m in seen or not safe_core(m, full_check=True):
            continue
        c = w19.TAIL_TO_C_BANK[w18.m_tail_canon(m)]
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

    def fill_bank(c: int, heads: tuple[str, ...], mids: tuple[str, ...], tails: tuple[str, ...], req_bgo: str | None) -> None:
        # 1-mid
        for h in heads:
            for m1 in mids:
                if len(banks[c]) >= need_c[c]:
                    return
                for t in tails:
                    cand = h + m1 + t
                    if cand not in seen and safe_core(cand, False):
                        if w19.TAIL_TO_C_BANK[w18.m_tail_canon(cand)] == c and (req_bgo is None or w18.m_bgo_class(cand) == req_bgo):
                            banks[c].append(cand)
                            seen.add(cand)
                            if len(banks[c]) >= need_c[c]:
                                return
        # 2-mid
        for h in heads:
            for m1 in mids:
                for m2 in mids:
                    if len(banks[c]) >= need_c[c]:
                        return
                    for t in tails:
                        cand = h + m1 + m2 + t
                        if cand not in seen and safe_core(cand, False):
                            if w19.TAIL_TO_C_BANK[w18.m_tail_canon(cand)] == c and (req_bgo is None or w18.m_bgo_class(cand) == req_bgo):
                                banks[c].append(cand)
                                seen.add(cand)
                                if len(banks[c]) >= need_c[c]:
                                    return
        # 3-mid
        for h in heads:
            for m1 in mids[:12]:
                for m2 in mids[:12]:
                    for m3 in mids[:12]:
                        if len(banks[c]) >= need_c[c]:
                            return
                        for t in tails:
                            cand = h + m1 + m2 + m3 + t
                            if cand not in seen and safe_core(cand, False):
                                if w19.TAIL_TO_C_BANK[w18.m_tail_canon(cand)] == c and (req_bgo is None or w18.m_bgo_class(cand) == req_bgo):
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


def build_scaled_latin_prose_corpus(
    b_by_fol: dict[str, list[list[list[str]]]],
    meta_b: dict[str, dict[str, str]],
    lat_by_tr: dict[str, list[str]],
    scale: float = 1.25,
) -> dict[str, list[list[list[str]]]]:
    """
    Same folio/section treatise mapping as w15.build_authentic_latin_prose_corpus,
    with line lengths scaled by `scale` so that after ~25-28% function-word absorption
    + ~10% E-clitics the encoded corpus matches Currier B's ~23k token count.
    """
    scaled_b: dict[str, list[list[list[str]]]] = {}
    for fol, ps in b_by_fol.items():
        fps = []
        for p in ps:
            lns = []
            for ln in p:
                k = max(1, int(round(len(ln) * scale)))
                lns.append(["x"] * k)
            fps.append(lns)
        scaled_b[fol] = fps
    return w15.build_authentic_latin_prose_corpus(scaled_b, meta_b, lat_by_tr)


def absorb_func_words_in_line(line: list[str]) -> list[tuple[str, str | None]]:
    """
    Deterministic, 100% lossless proclitic absorption of FUNC_SET_31 into the
    immediately following content word:
      - fw followed by content word w_c -> (w_c, fw)
      - fw followed by another fw2 or end-of-line -> ("__SOLO_FW__", fw)
      - content word w_c without preceding fw -> (w_c, None)
    """
    out: list[tuple[str, str | None]] = []
    i = 0
    L = len(line)
    while i < L:
        w = line[i]
        if w in FUNC_SET_31:
            if i + 1 < L and line[i + 1] not in FUNC_SET_31:
                out.append((line[i + 1], w))
                i += 2
            else:
                out.append(("__SOLO_FW__", w))
                i += 1
        else:
            out.append((w, None))
            i += 1
    return out


def expand_absorbed_line(pairs: list[tuple[str, str | None]]) -> list[str]:
    out: list[str] = []
    for content_w, fw in pairs:
        if content_w == "__SOLO_FW__":
            assert fw is not None
            out.append(fw)
        else:
            if fw is not None:
                out.append(fw)
            out.append(content_w)
    return out


class W20ProdFlexAndFuncAbsorbedLab:
    """
    3 strictly reversible (200/200 EXACT RT, ZERO SAT, ZERO core homophones, 0% CANON_A leak)
    encoders over authentic 15th-c Latin:
      1. PROD_LATIN_FLEX_SHARED_E_LOSSLESS_RT (100% LOSSLESS raw 15th-c Latin)
      2. FUNC_WORD_ABSORBED_LOSSLESS_RT       (100% LOSSLESS raw 15th-c Latin, FUNC_31 in E)
      3. FUNC_WORD_ABSORBED_ABBREV_RT         (LOSSY_ABBREV_BOUND ~1,750 content stems, FUNC_31 in E)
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
        self.lat_by_tr = lat_by_tr
        self.lat_prose_corp = lat_prose_corp
        self.lat_prose_scaled = build_scaled_latin_prose_corpus(b_by_fol, meta_b, lat_by_tr, scale=1.22)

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

        # Build word -> abbreviated-content stream (preserving FUNC_SET_31 verbatim!)
        self.abbr_content_map: dict[str, str] = {}
        for w in self.base.lat_counts_105k:
            if w in FUNC_SET_31:
                self.abbr_content_map[w] = w
            else:
                self.abbr_content_map[w] = self.base.abbr_tok(w)

        self._build_enc1_prod_latin_flex()
        self._build_enc2_func_absorbed_lossless()
        self._build_enc3_func_absorbed_abbrev()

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
        allowed_p: tuple[str, ...] | None = None,
    ) -> str:
        if allowed_p is None:
            return w18.W18StatefulSuffixLab._choose_clean_p(self, m, en, l1_prev, rng, allow_qo, cls)
        p_ord = self._get_p_order(l1_prev, allow_qo=allow_qo)
        cands = [p for p in p_ord if p in allowed_p]
        # Prefer top-2 L1-seam prefixes inside the allowed bank with Voynich-calibrated bare weight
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
        # Strong L1-seam preference for best valid P (0.72 / 0.20 / 0.08)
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

    def reorder_para_calibrated_bg(
        self,
        para_lines: list[list],
        cls_of_item: dict,
        seed: int,
        pair_frac: float = 0.36,
        p_pair_ext: float = 0.45,
    ) -> list[list]:
        out, _ = w18.W18StatefulSuffixLab.reorder_para_calibrated_bg(
            self, para_lines, cls_of_item, seed, pair_frac, p_pair_ext, None
        )
        return out

    # --- Enc1: PROD_LATIN_FLEX_SHARED_E_LOSSLESS_RT ---
    def _build_enc1_prod_latin_flex(self) -> None:
        lat_wc = self.base.lat_counts_105k
        by_st: dict[str, set[str]] = collections.defaultdict(set)
        st_tok: collections.Counter[str] = collections.Counter()
        en_tok: collections.Counter[str] = collections.Counter()
        for w, cnt in lat_wc.items():
            st, suf = split_latin_morph_lossless(w)
            by_st[st].add(suf)
            st_tok[st] += cnt
            en_tok[suf] += cnt

        st_groups: list[tuple[str, str, list[str], int]] = []
        for st, sufs in by_st.items():
            sufs_s = sorted(sufs, key=lambda e: (-en_tok[e], e))
            for bi in range(0, len(sufs_s), 22):
                grp = sufs_s[bi : bi + 22]
                st_groups.append((st, f"{st}#{bi//22}", grp, st_tok[st]))
        st_groups.sort(key=lambda t: (-t[3], t[1]))

        by_c: dict[int, list[tuple[str, list[str]]]] = {0: [], 1: [], 2: [], 3: []}
        for idx, (st, _, grp, _) in enumerate(st_groups):
            bgo = w15.lat_class_matched(st + grp[0])
            by_c[self._assign_c_for_bgo(bgo, idx)].append((st, grp))

        banks = build_tail_governed_core_banks_v2(self.b_by_fol, {c: len(by_c[c]) for c in range(4)})
        en_rank = {e: i for i, (e, _) in enumerate(en_tok.most_common())}

        self.e1_se2me: dict[tuple[str, str], tuple[str, str]] = {}
        self.e1_me2se: dict[tuple[str, str], tuple[str, str]] = {}
        self.e1_m2bgo: dict[str, str] = {}
        self.e1_w2bgo: dict[str, str] = {}

        for c in range(4):
            p22 = self.p22_by_c[c]
            for (st, grp), m in zip(by_c[c], banks[c]):
                self.e1_m2bgo[m] = w18.m_bgo_class(m)
                used: set[int] = set()
                for suf in grp:
                    pref_slot = en_rank[suf] % 22
                    slot = pref_slot if pref_slot not in used else next(s for s in range(22) if s not in used)
                    used.add(slot)
                    ve = p22[slot]
                    self.e1_se2me[(st, suf)] = (m, ve)
                    self.e1_me2se[(m, ve)] = (st, suf)

        for w in lat_wc:
            st, suf = split_latin_morph_lossless(w)
            m, _ = self.e1_se2me[(st, suf)]
            self.e1_w2bgo[w] = self.e1_m2bgo[m]

    # --- Enc2: FUNC_WORD_ABSORBED_LOSSLESS_RT ---
    def _build_enc2_func_absorbed_lossless(self) -> None:
        lat_wc = self.base.lat_counts_105k
        content_words = [w for w, _ in lat_wc.most_common() if w not in FUNC_SET_31]
        by_c: dict[int, list[str]] = {0: [], 1: [], 2: ["__SOLO_FW__"], 3: []}
        for idx, w in enumerate(content_words):
            bgo = w15.lat_class_matched(w)
            by_c[self._assign_c_for_bgo(bgo, idx)].append(w)

        banks = build_tail_governed_core_banks_v2(self.b_by_fol, {c: len(by_c[c]) for c in range(4)})
        self.e2_w2m: dict[str, str] = {}
        self.e2_m2w: dict[str, str] = {}
        self.e2_m2c: dict[str, int] = {}
        self.e2_m2bgo: dict[str, str] = {}
        for c in range(4):
            for w, m in zip(by_c[c], banks[c]):
                self.e2_w2m[w] = m
                self.e2_m2w[m] = w
                self.e2_m2c[m] = c
                self.e2_m2bgo[m] = w18.m_bgo_class(m)

    # --- Enc3: FUNC_WORD_ABSORBED_ABBREV_RT (LOSSY_ABBREV_BOUND) ---
    def _build_enc3_func_absorbed_abbrev(self) -> None:
        abbr_cnt: collections.Counter[str] = collections.Counter()
        for w, cnt in self.base.lat_counts_105k.items():
            if w not in FUNC_SET_31:
                abbr_cnt[self.abbr_content_map[w]] += cnt

        by_c: dict[int, list[str]] = {0: [], 1: [], 2: ["__SOLO_FW__"], 3: []}
        for idx, (st, _) in enumerate(abbr_cnt.most_common()):
            bgo = self.base.abbr_stem_cls.get(st, w15.lat_class_matched(st))
            by_c[self._assign_c_for_bgo(bgo, idx)].append(st)

        banks = build_tail_governed_core_banks_v2(self.b_by_fol, {c: len(by_c[c]) for c in range(4)})
        self.e3_s2m: dict[str, str] = {}
        self.e3_m2s: dict[str, str] = {}
        self.e3_m2c: dict[str, int] = {}
        self.e3_m2bgo: dict[str, str] = {}
        for c in range(4):
            for st, m in zip(by_c[c], banks[c]):
                self.e3_s2m[st] = m
                self.e3_m2s[m] = st
                self.e3_m2c[m] = c
                self.e3_m2bgo[m] = w18.m_bgo_class(m)

    # --- Encode / Decode Enc1 ---
    def enc1_prod_flex(self, raw_para_lines: list[list[str]], c_bits: list[int], seed: int) -> tuple[list[list[str]], int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln in raw_para_lines:
            row: list[str] = []
            l1_prev = "START"
            for w in ln:
                st, suf = split_latin_morph_lossless(w)
                m, en = self.e1_se2me[(st, suf)]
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

    def dec1_prod_flex(self, para_lines: list[list[str]]) -> tuple[list[list[str]], list[int]]:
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
                st, suf = self.e1_me2se[(m, en)]
                row.append(st + suf)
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

    # --- Shared Encode / Decode for Enc2 (lossless) & Enc3 (abbrev) ---
    def _enc_func_absorbed(
        self,
        pair_lines: list[list[tuple[str, str | None]]],
        w2m: dict[str, str],
        m2c: dict[str, int],
        m2bgo: dict[str, str],
        c_bits: list[int],
        seed: int,
    ) -> tuple[list[list[str]], int]:
        rng = random.Random(seed)
        out: list[list[str]] = []
        ci = 0
        nc = len(c_bits)
        for ln in pair_lines:
            row: list[str] = []
            l1_prev = "START"
            for content_w, fw in ln:
                m = w2m[content_w]
                c = m2c[m]
                cls = m2bgo[m]
                if fw is None:
                    bank, slot = 0, 0
                else:
                    bank, slot = FUNC_TO_BANK_SLOT[fw]
                en = self.p22_by_c[c][slot]
                allowed_p = P_BANK_A if bank == 0 else P_BANK_B
                pr = self._choose_clean_p(m, en, l1_prev, rng, allow_qo=(cls == "G"), cls=cls, allowed_p=allowed_p)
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

    def _dec_func_absorbed(
        self,
        para_lines: list[list[str]],
        m2w: dict[str, str],
        m2c: dict[str, int],
    ) -> tuple[list[list[tuple[str, str | None]]], list[int]]:
        out: list[list[tuple[str, str | None]]] = []
        cbits: list[int] = []
        for ln in para_lines:
            row: list[tuple[str, str | None]] = []
            i = 0
            L = len(ln)
            while i < L:
                tok = ln[i]
                assert tok not in CLITIC_SET
                pr, m, en = w9.canon_pme_split(tok, "CANON_A")
                bank = 0 if pr in P_BANK_A else 1
                c = m2c[m]
                slot = self.p22_by_c[c].index(en)
                fw = BANK_SLOT_TO_FUNC[(bank, slot)]
                content_w = m2w[m]
                row.append((content_w, fw))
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

    def _reorder_pair_para(
        self,
        pair_lines: list[list[tuple[str, str | None]]],
        w2m: dict[str, str],
        m2bgo: dict[str, str],
        seed: int,
    ) -> list[list[tuple[str, str | None]]]:
        cls_map = {pair: m2bgo[w2m[pair[0]]] for ln in pair_lines for pair in ln}
        return self.reorder_para_calibrated_bg(pair_lines, cls_map, seed, pair_frac=0.36, p_pair_ext=0.45)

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

        # Enc1: PROD_LATIN_FLEX_SHARED_E_LOSSLESS_RT
        ok1, s1 = 0, []
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            bg_p = self.reorder_para_calibrated_bg(rp, self.e1_w2bgo, SEED + 100 + i)
            cbs = self._make_cbits(SEED + 200 + i, n_tok + 10, p_one=0.14)
            ct, used_c = self.enc1_prod_flex(bg_p, cbs, SEED + 300 + i)
            if i == 0:
                s1 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E1: {tok}"
            dp, dcb = self.dec1_prod_flex(ct)
            if dp == bg_p and dcb == cbs[:used_c]:
                ok1 += 1
        assert ok1 == n_msg
        print(
            f"  {'PROD_LATIN_FLEX_SHARED_E_RT':<30}: {ok1}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[100% LOSSLESS raw Latin; rule-based morph stem->M(tail->C0..C3), infl->E] | sample={s1[:7]}"
        )

        # Enc2: FUNC_WORD_ABSORBED_LOSSLESS_RT (verify BOTH raw unpermuted Latin AND B<->G reordered pairs!)
        ok2, s2 = 0, []
        tot_in2 = tot_out2 = tot_abs2 = tot_solo2 = 0
        for i in range(n_msg):
            w0 = (i * 53) % (len(self.base.all_lat_words) - n_tok - 1)
            rp = make_para(self.base.all_lat_words, w0)
            pairs_raw = [absorb_func_words_in_line(ln) for ln in rp]
            tot_in2 += sum(len(ln) for ln in rp)
            tot_abs2 += sum(1 for ln in pairs_raw for cw, fw in ln if cw != "__SOLO_FW__" and fw is not None)
            tot_solo2 += sum(1 for ln in pairs_raw for cw, _ in ln if cw == "__SOLO_FW__")
            cbs = self._make_cbits(SEED + 400 + i, n_tok + 10, p_one=0.14)
            ct_raw, used_raw = self._enc_func_absorbed(pairs_raw, self.e2_w2m, self.e2_m2c, self.e2_m2bgo, cbs, SEED + 500 + i)
            tot_out2 += sum(len(ln) for ln in ct_raw)
            if i == 0:
                s2 = [tok for ln in ct_raw for tok in ln]
            for ln in ct_raw:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E2: {tok}"
            dp_raw, dcb_raw = self._dec_func_absorbed(ct_raw, self.e2_m2w, self.e2_m2c)
            rec_rp = [expand_absorbed_line(ln) for ln in dp_raw]
            # Also verify B<->G reordered pairs RT
            pairs_bg = self._reorder_pair_para(pairs_raw, self.e2_w2m, self.e2_m2bgo, SEED + 600 + i)
            ct_bg, used_bg = self._enc_func_absorbed(pairs_bg, self.e2_w2m, self.e2_m2c, self.e2_m2bgo, cbs, SEED + 700 + i)
            dp_bg, dcb_bg = self._dec_func_absorbed(ct_bg, self.e2_m2w, self.e2_m2c)
            if rec_rp == rp and dcb_raw == cbs[:used_raw] and dp_bg == pairs_bg and dcb_bg == cbs[:used_bg]:
                ok2 += 1
        assert ok2 == n_msg
        print(
            f"  {'FUNC_WORD_ABSORBED_LOSSLESS_RT':<30}: {ok2}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[100% LOSSLESS raw Latin; absorbed={100*tot_abs2/tot_in2:.1f}%, solo_fw={100*tot_solo2/tot_in2:.1f}%, "
            f"ratio={tot_out2/tot_in2:.2f} B-tok/lat] | sample={s2[:7]}"
        )

        # Enc3: FUNC_WORD_ABSORBED_ABBREV_RT (LOSSY_ABBREV_BOUND)
        ok3, s3 = 0, []
        abbr_stream = [self.abbr_content_map[w] for w in self.base.all_lat_words]
        for i in range(n_msg):
            w0 = (i * 53) % (len(abbr_stream) - n_tok - 1)
            ap = make_para(abbr_stream, w0)
            pairs_raw = [absorb_func_words_in_line(ln) for ln in ap]
            pairs_bg = self._reorder_pair_para(pairs_raw, self.e3_s2m, self.e3_m2bgo, SEED + 800 + i)
            cbs = self._make_cbits(SEED + 900 + i, n_tok + 10, p_one=0.14)
            ct, used_c = self._enc_func_absorbed(pairs_bg, self.e3_s2m, self.e3_m2c, self.e3_m2bgo, cbs, SEED + 950 + i)
            if i == 0:
                s3 = [tok for ln in ct for tok in ln]
            for ln in ct:
                for tok in ln:
                    assert is_canon_a_clean(tok), f"CANON_A leak E3: {tok}"
            dp, dcb = self._dec_func_absorbed(ct, self.e3_m2s, self.e3_m2c)
            # Also check unpermuted round-trip back to abbreviated stream
            ct_u, used_u = self._enc_func_absorbed(pairs_raw, self.e3_s2m, self.e3_m2c, self.e3_m2bgo, cbs, SEED + 970 + i)
            dp_u, dcb_u = self._dec_func_absorbed(ct_u, self.e3_m2s, self.e3_m2c)
            if dp == pairs_bg and dcb == cbs[:used_c] and [expand_absorbed_line(ln) for ln in dp_u] == ap and dcb_u == cbs[:used_u]:
                ok3 += 1
        assert ok3 == n_msg
        print(
            f"  {'FUNC_WORD_ABSORBED_ABBREV_RT':<30}: {ok3}/{n_msg} EXACT RT | 0% CANON_A leak | "
            f"[LOSSY_ABBREV_BOUND; ~1,750 abbr content stems + FUNC_31 in E] | sample={s3[:7]}"
        )

    def _shrink_para(self, para_lines: list[list], keep_frac: float) -> list[list]:
        out: list[list] = []
        for ln in para_lines:
            k = max(2, int(round(len(ln) * keep_frac))) if len(ln) >= 3 else len(ln)
            out.append(ln[:k])
        return out

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, object]]]:
        corps: dict[str, dict[str, list[list[list[str]]]]] = {
            "PROD_LATIN_FLEX_SHARED_E_RT": {},
            "FUNC_WORD_ABSORBED_LOSSLESS_RT": {},
            "FUNC_WORD_ABSORBED_ABBREV_RT": {},
        }
        sc1, sc2, sc3 = SEED + 10000, SEED + 20000, SEED + 30000
        for fol in sorted(self.b_by_fol):
            f1, f2, f3 = [], [], []
            for pi in range(len(self.b_by_fol[fol])):
                # Enc1: 0.90 of lat_prose + ~10% E-clitic -> ~23k tokens
                rp1 = self._shrink_para(self.lat_prose_corp[fol][pi], keep_frac=0.90)
                bg1 = self.reorder_para_calibrated_bg(rp1, self.e1_w2bgo, sc1 + 50000)
                cb1 = self._make_cbits(sc1 + 70000, sum(len(ln) for ln in bg1) + 10, p_one=0.14)
                c1, _ = self.enc1_prod_flex(bg1, cb1, sc1)
                f1.append(c1)

                # Enc2: scaled 1.22x lat_prose -> absorb FUNC_31 -> B<->G -> + ~10% E-clitic -> ~23k tokens
                rp2 = self.lat_prose_scaled[fol][pi]
                pr2 = [absorb_func_words_in_line(ln) for ln in rp2]
                bg2 = self._reorder_pair_para(pr2, self.e2_w2m, self.e2_m2bgo, sc2 + 50000)
                cb2 = self._make_cbits(sc2 + 70000, sum(len(ln) for ln in bg2) + 10, p_one=0.14)
                c2, _ = self._enc_func_absorbed(bg2, self.e2_w2m, self.e2_m2c, self.e2_m2bgo, cb2, sc2)
                f2.append(c2)

                # Enc3: same scaled 1.22x lat_prose mapped to abbreviated content stems + verbatim FUNC_31
                ap3 = [[self.abbr_content_map[w] for w in ln] for ln in rp2]
                pr3 = [absorb_func_words_in_line(ln) for ln in ap3]
                bg3 = self._reorder_pair_para(pr3, self.e3_s2m, self.e3_m2bgo, sc3 + 50000)
                cb3 = self._make_cbits(sc3 + 70000, sum(len(ln) for ln in bg3) + 10, p_one=0.14)
                c3, _ = self._enc_func_absorbed(bg3, self.e3_s2m, self.e3_m2c, self.e3_m2bgo, cb3, sc3)
                f3.append(c3)

                sc1 += 1
                sc2 += 1
                sc3 += 1

            corps["PROD_LATIN_FLEX_SHARED_E_RT"][fol] = f1
            corps["FUNC_WORD_ABSORBED_LOSSLESS_RT"][fol] = f2
            corps["FUNC_WORD_ABSORBED_ABBREV_RT"][fol] = f3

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
    print("=== ASTROLAB LAB W20: f57v BEAK QUADRANTS, HISTORICAL E|DIFF_M & PROD-FLEX / FUNC-ABSORBED-E WHEELS ===")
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

    # ==================================================================================
    # PART 1A: DEEP ANATOMY OF THE 4 DRAWN R2 BEAK QUADRANTS (R2_BEAKS_V)
    # ==================================================================================
    run_part1a_beak_quadrant_anatomy(b_zl, meta_zl, b_it, meta_it, pmaps_zl, pmaps_it, n_null=200, seed=SEED + 10)
    print(f"  [Part 1A finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 1B: NATURAL SPATIAL E|DIFF_M S1..S6 LADDER IN 15th-c HISTORICAL CORPORA
    # ==================================================================================
    run_part1b_historical_e_diffm(
        b_zl, meta_zl, b_it, meta_it, reglue_zl, reglue_it, lat_prose,
        pmaps_zl, pmaps_it, pmaps_rg_zl, n_null=100,
    )
    print(f"  [Part 1B finished at {time.time() - t0:.1f}s]", flush=True)

    # ==================================================================================
    # PART 2: 3 REVERSIBLE (200/200 RT, ZERO SAT, ZERO HOMOPHONES) WHEELS
    # ==================================================================================
    lab = W20ProdFlexAndFuncAbsorbedLab(b_zl, meta_zl, lat_by_tr, lat_prose)
    print(
        f"\nPart 2 Tail-Governed Banks (0 homophones, 0 CLITIC overlap):\n"
        f"  Enc1 prod-flex M={len(lab.e1_m2bgo)} ({len(lab.e1_se2me)} (st,suf) pairs) | "
        f"Enc2 lossless content M={len(lab.e2_m2bgo)} (+31 func in E) | "
        f"Enc3 abbrev content M={len(lab.e3_m2bgo)} (+31 func in E)",
        flush=True,
    )
    lab.verify_rt(n_msg=200)
    syn_models, syn_stats = lab.generate_corpora()
    for nm in ("PROD_LATIN_FLEX_SHARED_E_RT", "FUNC_WORD_ABSORBED_LOSSLESS_RT", "FUNC_WORD_ABSORBED_ABBREV_RT"):
        print(f"  Generated {nm:<30}: {syn_stats[nm]}", flush=True)

    eval_corpora = (
        ("REAL_CURRIER_B_ZL", b_zl, meta_zl),
        ("REAL_CURRIER_B_IT", b_it, meta_it),
        ("PROD_LATIN_FLEX_SHARED_E_RT", syn_models["PROD_LATIN_FLEX_SHARED_E_RT"], meta_zl),
        ("FUNC_WORD_ABSORBED_LOSSLESS_RT", syn_models["FUNC_WORD_ABSORBED_LOSSLESS_RT"], meta_zl),
        ("FUNC_WORD_ABSORBED_ABBREV_RT", syn_models["FUNC_WORD_ABSORBED_ABBREV_RT"], meta_zl),
    )

    print("\n=== SCORECARD 0: I(M;E), I(tail;E), N_eff(E|M) & S1..S6 FOR E|SAME_M AND E|DIFF_M ===", flush=True)
    for cname, corp, meta in eval_corpora:
        w18.analyze_em_decomposition(corp, cname)
        w18.analyze_per_stem_distribution(w18.extract_stem_end_pairs_voynich(corp, False), cname)
        pm_c = pmaps_zl if cname == "REAL_CURRIER_B_ZL" else (pmaps_it if cname == "REAL_CURRIER_B_IT" else w19.build_paradigm_maps(corp, min_freq=20))
        lad = w19.compute_e_ladder_4way(
            corp, meta, pm_c["stem_to_c"][4], pm_c["end_to_c"][4],
            body_only=True, n_null=0, label="",
        )
        lvls = ("S1_SamePara_LAG3", "S2_SameFol_DiffPara", "S3_SameLeaf_rv", "S4_SameBif_DiffLeaf", "S5_DiffBif_SameSec", "S6_DiffSec")
        sm_s = "->".join(f"{lad[lv]['SAME_M']:.1f}" for lv in lvls)
        dm_s = "->".join(f"{lad[lv]['DIFF_M_SAME_C']:.1f}" for lv in lvls)
        da_s = "->".join(f"{lad[lv]['DIFF_M_ANY']:.1f}" for lv in lvls)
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
