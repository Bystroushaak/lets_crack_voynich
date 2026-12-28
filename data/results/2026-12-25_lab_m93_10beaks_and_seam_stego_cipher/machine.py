#!/usr/bin/env python3
"""
M93 (Wave 5):
Part 1 — Exact Physical Geometry of All 10 `v`-Beaks + `4x @169;v` + 4 Red Marks (`vs, ar, yf, vo`)
         across ALL 4 Rings of `f57v` (`data/f57v_wheel.json`):
         - Home-alignment permutation test around Quarter 0 (`308.55 deg`) where R1[0]=v (`309.15`)
           and R4[1]=v (`307.13`) sit 2.0 deg apart next to R3[30]=v (`293.98`).
         - Cross-ring coincidence test (`<= 5 deg` and `<= 2 deg`) of all 9 unwritten marks on
           R1/R3/R4 against the 20 unwritten marks on R2 (`10,000x` independent ring rotations).
         - Radial inventory under all 10 `v`-beaks at home (`0 deg`) + vernier schedule.

Part 2 & 3 — 100%-RT Seam-Compatible Wheel Ciphers (`M89 x M91`, the untouched cipher class!):
         Every previous cipher (`M28-M90`) fought the 5 local Currier B walls (`K4_SD`, `SH->q`,
         `Hapax 68%`, `TTR1k 0.50`, `AA<ABA`) and broke. Here we test seam-compatible wheels where
         local B structure holds BY CONSTRUCTION (trained strictly on ODD folios), encoding real
         15th-century Latin (`Egerton747`, 23,084 tokens, 100.0% verified Round-Trip):
           - SC0_FREE_HAND     : 0-plaintext paired seam-compatible free hand (with smooth folio weather)
           - SC1_10BEAK_PHYS   : 10-beak multi-ring physical seam cipher (4 R2 quarters + 6 asymmetric
                                 R1/R3/R4 beak triggers from literal f57v)
           - SC2A_STATIC_17    : 17 probability-balanced seam-compatible buckets (4.09 b/w, static)
           - SC2B_10FSM_17     : 17 probability-balanced seam-compatible buckets + 10-beak FSM mask
           - SC3A_STATIC_2BIT  : Low-rate 2-bit/word seam-compatible stego-wheel (static)
           - SC3B_10FSM_2BIT   : Low-rate 2-bit/word seam-compatible stego-wheel + 10-beak FSM mask
         Evaluated on ALL 10 classical walls + 4 NEW Seam-Residual Detectors on blind EVEN folios
         (ZL + IT): D1_RESID_MI, D2_RANK_LZMA, D3_SEAM_COST, D4_RANK_AUTOCORR.
"""

from __future__ import annotations

import importlib.util
import lzma
import math
import os
import random
import sys
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m68_mod = load_module("m68_mod", "2026-12-24_lab_m68_zipf_two_speed_detector/machine.py")
m70_mod = load_module("m70_mod", "2026-12-24_lab_m70_two_speed_cryptanalysis/machine.py")
m77_mod = load_module("m77_mod", "2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py")
m85_mod = load_module("m85_mod", "2026-12-25_lab_m85_unwritten_fsm_wheel/machine.py")
m89_mod = load_module("m89_mod", "2026-12-25_lab_m89_f57v_four_beaks_moves/machine.py")


# ---------------------------------------------------------------------------
# PART 1: Exact Physical Geometry of All 10 `v`-Beaks & Unwritten Marks on f57v
# ---------------------------------------------------------------------------

def circ_dist(a: float, b: float) -> float:
    d = abs((a - b) % 360.0)
    return min(d, 360.0 - d)


def circ_span3(a: float, b: float, c: float) -> float:
    """Smallest arc length covering 3 angles on a circle."""
    xs = sorted([a % 360.0, b % 360.0, c % 360.0])
    gaps = [xs[1] - xs[0], xs[2] - xs[1], 360.0 - (xs[2] - xs[0])]
    return 360.0 - max(gaps)


def run_part1_f57v_10beak_geometry():
    print("=" * 118)
    print("PART 1: EXACT PHYSICAL GEOMETRY OF ALL 10 v-BEAKS + 4x @169;v + RED MARKS ON LITERAL f57v")
    print("=" * 118)

    w = harness.load_wheel()
    q_deg = w["quarters_deg"]
    print(f"Quarter boundaries (deg): {q_deg}")

    rings = {}
    for rn in ("1", "2", "3", "4"):
        items = []
        for it in w["rings"][rn]:
            items.append({
                "ring": int(rn),
                "place": it.get("place"),
                "text": it.get("text", ""),
                "kind": it.get("kind", ""),
                "red": bool(it.get("red", False)),
                "mid": float(it.get("mid", it.get("angle", 0.0))) % 360.0,
            })
        items.sort(key=lambda x: x["mid"])
        rings[rn] = items

    def nearest(rn: str, deg: float):
        return min(rings[rn], key=lambda it: circ_dist(it["mid"], deg))

    # Extract all 10 v-beaks (bare v, red vs, red vo) and all 29 unwritten marks/signs
    unwr = w["unwritten_marks_and_signs"]
    v_beaks = [it for it in unwr if it["text"] in ("v", "vs", "vo")]
    r2_unwr = [it for it in unwr if it["ring"] == 2]
    r134_unwr = [it for it in unwr if it["ring"] in (1, 3, 4)]

    print(f"\nInventory of all {len(v_beaks)} v-beaks across R1-R4 (+ 4x @169;v on R2; total unwritten marks = {len(unwr)}):")
    print(f"{'Ring':>4s} {'Pl':>3s} {'Text':>6s} {'Red':>3s} {'Angle':>7s} | {'R1_rad':>12s} {'R2_rad':>8s} {'R3_rad':>12s} {'R4_rad':>10s} | {'dQ0':>6s}")
    print("-" * 92)
    for it in sorted(v_beaks, key=lambda x: (x["ring"], x["place"])):
        ang = float(it["mid"]) % 360.0
        n1 = nearest("1", ang)
        n2 = nearest("2", ang)
        n3 = nearest("3", ang)
        n4 = nearest("4", ang)
        dq0 = circ_dist(ang, q_deg[0])
        print(
            f"  R{it['ring']} {it['place']:3d} {it['text']:>6s} {'YES' if it['red'] else 'no':>3s} {ang:7.2f} | "
            f"{n1['text']:>12s} {n2['text']:>8s} {n3['text']:>12s} {n4['text']:>10s} | {dq0:5.1f}d"
        )

    # Exact radial pairs between R1/R3/R4 unwritten marks and R2 unwritten marks
    print("\nClosest cross-ring unwritten-mark alignments (R1/R3/R4 vs R2, within <= 8.0 deg):")
    obs_pairs_5 = 0
    obs_pairs_2 = 0
    for a in r134_unwr:
        best_b = min(r2_unwr, key=lambda b: circ_dist(a["mid"], b["mid"]))
        d = circ_dist(a["mid"], best_b["mid"])
        if d <= 5.0:
            obs_pairs_5 += 1
        if d <= 2.0:
            obs_pairs_2 += 1
        if d <= 8.0:
            print(
                f"  R{a['ring']}:{a['place']:2d} {a['text']:>6s} ({'RED' if a['red'] else 'blk'} {a['mid']:6.2f}d) "
                f"<-> R2:{best_b['place']:2d} {best_b['text']:>6s} ({best_b['mid']:6.2f}d) | delta = {d:4.2f} deg"
            )

    # Circular-rotation null: 10,000 random independent rotations of R1, R3, R4 relative to R2
    r1_v_angs = [it["mid"] for it in v_beaks if it["ring"] == 1 and not it["red"]]  # 2 bare v
    r3_v_angs = [it["mid"] for it in v_beaks if it["ring"] == 3 and not it["red"]]  # 1 bare v
    r4_v_angs = [it["mid"] for it in v_beaks if it["ring"] == 4 and not it["red"]]  # 1 bare v

    obs_r14_dist = min(circ_dist(a, b) for a in r1_v_angs for b in r4_v_angs)
    obs_span134 = min(circ_span3(a, b, c) for a in r1_v_angs for b in r3_v_angs for c in r4_v_angs)
    obs_q0_max = min(
        max(circ_dist(a, q_deg[0]), circ_dist(b, q_deg[0]), circ_dist(c, q_deg[0]))
        for a in r1_v_angs for b in r3_v_angs for c in r4_v_angs
    )
    obs_qany_max = min(
        max(circ_dist(a, q), circ_dist(b, q), circ_dist(c, q))
        for q in q_deg for a in r1_v_angs for b in r3_v_angs for c in r4_v_angs
    )

    rng = np.random.default_rng(9301)
    n_perm = 10000
    rot1 = rng.uniform(0.0, 360.0, n_perm)
    rot3 = rng.uniform(0.0, 360.0, n_perm)
    rot4 = rng.uniform(0.0, 360.0, n_perm)

    cnt_r14 = cnt_span = cnt_q0 = cnt_qany = cnt_p5 = cnt_p2 = 0
    r2_u_angs = [it["mid"] for it in r2_unwr]
    r1_u = [it["mid"] for it in r134_unwr if it["ring"] == 1]
    r3_u = [it["mid"] for it in r134_unwr if it["ring"] == 3]
    r4_u = [it["mid"] for it in r134_unwr if it["ring"] == 4]

    null_p5 = []
    null_p2 = []
    for i in range(n_perm):
        d1, d3, d4 = float(rot1[i]), float(rot3[i]), float(rot4[i])
        a1 = [(x + d1) % 360.0 for x in r1_v_angs]
        a3 = [(x + d3) % 360.0 for x in r3_v_angs]
        a4 = [(x + d4) % 360.0 for x in r4_v_angs]

        if min(circ_dist(x, y) for x in a1 for y in a4) <= obs_r14_dist + 1e-9:
            cnt_r14 += 1
        if min(circ_span3(x, y, z) for x in a1 for y in a3 for z in a4) <= obs_span134 + 1e-9:
            cnt_span += 1
        if min(max(circ_dist(x, q_deg[0]), circ_dist(y, q_deg[0]), circ_dist(z, q_deg[0]))
               for x in a1 for y in a3 for z in a4) <= obs_q0_max + 1e-9:
            cnt_q0 += 1
        if min(max(circ_dist(x, q), circ_dist(y, q), circ_dist(z, q))
               for q in q_deg for x in a1 for y in a3 for z in a4) <= obs_qany_max + 1e-9:
            cnt_qany += 1

        p5 = p2 = 0
        for x in r1_u:
            md = min(circ_dist((x + d1) % 360.0, y) for y in r2_u_angs)
            if md <= 5.0: p5 += 1
            if md <= 2.0: p2 += 1
        for x in r3_u:
            md = min(circ_dist((x + d3) % 360.0, y) for y in r2_u_angs)
            if md <= 5.0: p5 += 1
            if md <= 2.0: p2 += 1
        for x in r4_u:
            md = min(circ_dist((x + d4) % 360.0, y) for y in r2_u_angs)
            if md <= 5.0: p5 += 1
            if md <= 2.0: p2 += 1
        null_p5.append(p5)
        null_p2.append(p2)
        if p5 >= obs_pairs_5: cnt_p5 += 1
        if p2 >= obs_pairs_2: cnt_p2 += 1

    print("\n--- Circular-Rotation Permutation Tests (10,000x random independent rotations of R1, R3, R4) ---")
    print(f"  1) Bare-v pair |R1 - R4| <= {obs_r14_dist:5.2f} deg : p = {cnt_r14}/{n_perm} ({100*cnt_r14/n_perm:.2f}%)")
    print(f"  2) Bare-v triple span(R1,R3,R4) <= {obs_span134:5.2f} deg : p = {cnt_span}/{n_perm} ({100*cnt_span/n_perm:.2f}%)")
    print(f"  3a) Bare-v triple anchored to Q0 (308.55d, max <= {obs_q0_max:5.2f}d): p = {cnt_q0}/{n_perm} ({100*cnt_q0/n_perm:.2f}%)")
    print(f"  3b) Bare-v triple anchored to ANY R2 quarter start (4x corrected): p = {cnt_qany}/{n_perm} ({100*cnt_qany/n_perm:.2f}%)")
    print(f"  4) Unwritten marks R1/R3/R4 matching R2 unwritten (<=5.0d): obs = {obs_pairs_5}/9 vs null {np.mean(null_p5):.2f}/9, p = {cnt_p5}/{n_perm} ({100*cnt_p5/n_perm:.2f}%)")
    print(f"  5) Unwritten marks R1/R3/R4 matching R2 unwritten (<=2.0d): obs = {obs_pairs_2}/9 vs null {np.mean(null_p2):.2f}/9, p = {cnt_p2}/{n_perm} ({100*cnt_p2/n_perm:.2f}%)")

    # Vernier check: when R1 rotates 0..359 deg against fixed R2, how many bare/red v-beak hits <= 5 deg?
    r2_v_angs = [it["mid"] for it in v_beaks if it["ring"] == 2]
    r1_all_v = [it["mid"] for it in v_beaks if it["ring"] == 1]  # 3 v-marks (2 bare + red vs)
    hit_dist = Counter()
    for deg in range(360):
        hits = sum(
            1 for a in r1_all_v
            if min(circ_dist((a + deg) % 360.0, b) for b in r2_v_angs) <= 5.0
        )
        hit_dist[hits] += 1
    print(
        f"  6) Vernier schedule (R1's 3 v-marks vs R2's 4 v-beaks, <=5d over 360 steps): "
        + ", ".join(f"{k} hits: {hit_dist[k]}d ({100*hit_dist[k]/360:.1f}%)" for k in sorted(hit_dist))
    )

    return v_beaks, rings


# ---------------------------------------------------------------------------
# PART 2: ODD-Trained Seam-Compatible Word Distribution & 100%-RT Stego-Wheels
# ---------------------------------------------------------------------------

def build_odd_seam_model(odd_folios: list[dict]):
    """
    Build a clean, ODD-only seam-conditioned word distribution `P_odd(w | e_cls)`
    + smooth folio-weather word scores (q-bias, aiin-bias) so that sampling freely
    from it reproduces ALL 5 local Currier B walls (SH->q, K4_SD, Hapax, TTR1k, AA<ABA)
    AND E->P >> P->E asymmetry!
    """
    _, e_cls_fn = m68_mod.build_zipf_odd_tables(odd_folios)
    ctx_counts: dict[tuple[str, int], Counter] = defaultdict(Counter)
    global_counts = Counter()

    for f in odd_folios:
        for par in f["paras"]:
            for ln in par:
                for i, w in enumerate(ln):
                    ec = "START" if i == 0 else e_cls_fn(ln[i - 1])
                    is_start = 1 if i == 0 else 0
                    ctx_counts[(ec, is_start)][w] += 1
                    global_counts[w] += 1

    # Also build a fallback pool per e_cls smoothed with global_counts so every bucket is well-populated
    # Include all ODD words plus mild hapax tail from ODD (no EVEN leakage!)
    vocab = [w for w, _ in global_counts.most_common()]
    vocab_set = set(vocab)

    ctx_probs: dict[tuple[str, int], list[tuple[str, float]]] = {}
    ctx_rank_map: dict[tuple[str, int], dict[str, int]] = {}
    ctx_prob_map: dict[tuple[str, int], dict[str, float]] = {}

    alpha = 0.04  # mild backoff to global ODD frequencies
    g_tot = sum(global_counts.values())
    g_p = {w: c / g_tot for w, c in global_counts.items()}

    all_keys = sorted(ctx_counts.keys())
    for key in all_keys:
        cc = ctx_counts[key]
        c_tot = sum(cc.values())
        items = []
        for w in vocab:
            p = (1.0 - alpha) * (cc[w] / max(1, c_tot)) + alpha * g_p[w]
            items.append((w, p))
        items.sort(key=lambda x: (-x[1], x[0]))
        ctx_probs[key] = items
        ctx_rank_map[key] = {w: idx for idx, (w, _) in enumerate(items)}
        ctx_prob_map[key] = {w: p for w, p in items}

    return {
        "e_cls": e_cls_fn,
        "vocab": vocab,
        "vocab_set": vocab_set,
        "ctx_probs": ctx_probs,
        "ctx_rank_map": ctx_rank_map,
        "ctx_prob_map": ctx_prob_map,
        "global_counts": global_counts,
    }


def make_balanced_buckets(
    items: list[tuple[str, float]],
    n_buckets: int,
) -> tuple[list[list[tuple[str, float]]], dict[str, int]]:
    """
    Partition seam-ranked `(word, prob)` list into `n_buckets` probability-balanced
    buckets using greedy min-load assignment (preserves exact Zipf + seam distribution
    in every bucket, with disjoint word ownership -> 100% deterministic decode!).
    """
    buckets: list[list[tuple[str, float]]] = [[] for _ in range(n_buckets)]
    loads = [0.0] * n_buckets
    w2b: dict[str, int] = {}
    for w, p in items:
        b = min(range(n_buckets), key=lambda i: (loads[i], i))
        buckets[b].append((w, p))
        loads[b] += p
        w2b[w] = b
    return buckets, w2b


def sample_from_pool(
    pool: list[tuple[str, float]],
    prev_w: str,
    prev2_w: str,
    z_q: float,
    z_ai: float,
    rng: random.Random,
    top_k: int = 0,
) -> str:
    """
    Sample a word from a seam-compatible bucket with:
      - mild smooth folio weather (z_q for q-, z_ai for -aiin/-ain) -> matches K4_SD ~ 1.7x
      - anti-AA avoidance (x0.22) and mild ABA echo (x2.0)
      - preserves exact ODD Hapax/TTR/SH->q profile!
    """
    cand = pool if top_k <= 0 else pool[:top_k]
    weights = []
    tot = 0.0
    for w, p in cand:
        wt = p
        if w == prev_w:
            wt *= 0.20
        elif w == prev2_w:
            wt *= 1.80
        if w.startswith("q"):
            wt *= math.exp(0.45 * z_q)
        if w.endswith("aiin") or w.endswith("ain"):
            wt *= math.exp(0.45 * z_ai)
        weights.append(wt)
        tot += wt
    r = rng.random() * tot
    acc = 0.0
    for (w, _), wt in zip(cand, weights):
        acc += wt
        if acc >= r:
            return w
    return cand[-1][0]


class SeamCompatibleCipher:
    """
    Unified 100%-RT Seam-Compatible Wheel Cipher supporting:
      - SC0_FREE_HAND   : 0-plaintext paired seam-compatible wheel
      - SC1_10BEAK_PHYS : 10-beak physical multi-ring wheel (17 letters x 10 beaks per letter,
                          selecting the most seam-compatible beak, with 6 asymmetric R1/R3/R4
                          beak triggers updating direction/offset!)
      - SC2A_STATIC_17  : 17 probability-balanced seam-compatible buckets (4.09 b/w, static)
      - SC2B_10FSM_17   : 17 probability-balanced seam-compatible buckets + 10-beak FSM mask
      - SC3A_STATIC_2BIT: 4 probability-balanced seam-compatible buckets (2.00 b/w, static)
      - SC3B_10FSM_2BIT : 4 probability-balanced seam-compatible buckets + 10-beak FSM mask
    """

    def __init__(self, model: dict, mode: str, seed: int = 9311):
        self.model = model
        self.mode = mode
        self.e_cls = model["e_cls"]
        self.seed = seed

        if mode in ("SC2A_STATIC_17", "SC2B_10FSM_17"):
            self.n_buckets = 17
        elif mode in ("SC3A_STATIC_2BIT", "SC3B_10FSM_2BIT"):
            self.n_buckets = 4
        elif mode == "SC1_10BEAK_PHYS":
            self.n_buckets = 17
        else:
            self.n_buckets = 1

        self.buckets: dict[tuple[str, int], list[list[tuple[str, float]]]] = {}
        self.w2b: dict[tuple[str, int], dict[str, int]] = {}
        self.default_key = next(iter(model["ctx_prob_map"]))

        if mode == "SC1_10BEAK_PHYS":
            # Physical 10-beak multi-ring layout: each of the 17 letters owns 10 disjoint words
            # across the 4 rings (4 symmetric R2 quarter copies + 6 asymmetric R1/R3/R4 copies)
            # = 170 words total (close to literal f57v's ~180 items!), stratified across prefixes
            # so every letter has q-, ch/sh-, o/d-, and other-beak choices for seam matching!
            vocab = model["vocab"]
            q_w = [w for w in vocab if w.startswith("q")]
            b_w = [w for w in vocab if (w.startswith("ch") or w.startswith("sh"))]
            od_w = [w for w in vocab if (w.startswith("o") or w.startswith("d")) and not w.startswith("q")]
            ot_w = [w for w in vocab if w not in set(q_w) and w not in set(b_w) and w not in set(od_w)]
            # Interleave prefix classes into 170 words so every letter gets 10 diverse beaks
            # (beaks 0..3 = R2 quarters; beaks 4..9 = 6 asymmetric R1/R3/R4 v-beaks!)
            self.beak10_table: list[list[str]] = [[] for _ in range(17)]
            self.beak10_inv: dict[str, tuple[int, int]] = {}  # word -> (letter_slot, beak_id 0..9)
            streams = [q_w, b_w, od_w, ot_w]
            ptrs = [0, 0, 0, 0]
            used_w = set()
            for beak_id in range(10):
                s_idx = beak_id % 4
                for letter in range(17):
                    while ptrs[s_idx] < len(streams[s_idx]) and streams[s_idx][ptrs[s_idx]] in used_w:
                        ptrs[s_idx] += 1
                    w = streams[s_idx][ptrs[s_idx]]
                    ptrs[s_idx] += 1
                    used_w.add(w)
                    self.beak10_table[letter].append(w)
                    self.beak10_inv[w] = (letter, beak_id)
        else:
            for key, items in model["ctx_probs"].items():
                bks, inv = make_balanced_buckets(items, self.n_buckets)
                self.buckets[key] = bks
                self.w2b[key] = inv

    def _ctx(self, i: int, prev_w: str) -> tuple[str, int]:
        ec = "START" if i == 0 else self.e_cls(prev_w)
        key = (ec, 1 if i == 0 else 0)
        return key if key in self.model["ctx_prob_map"] else self.default_key

    def _fsm_step(self, st: list[int], w: str, beak_id: int = -1):
        """
        10-beak asymmetric FSM state update (strictly deterministic from emitted word w):
          st = [pos (0..16), direction (+1/-1), swap (0/1), step (1/2)]
        Triggered when w carries f57v-like asymmetric beak/mark classes (sh/ch/o/r/l/p/f or beak_id >= 4).
        """
        pos, direc, swap, step = st
        if self.mode == "SC1_10BEAK_PHYS":
            # Asymmetric R1/R3/R4 beaks (beak_id 4..9) act as literal physical switches!
            if beak_id in (4, 5):
                direc = -direc
            elif beak_id in (6, 7):
                swap ^= 1
            elif beak_id in (8, 9):
                step = 2 if step == 1 else 1
            pos = (pos + direc * step + (3 if swap else 0)) % 17
        else:
            # Word-driven 10-beak trigger classes (deterministic from w alone -> 100% RT!)
            if "sh" in w or "ch" in w:
                direc = -direc
            if w.endswith("y") or w.endswith("m"):
                swap ^= 1
            if w.startswith("o") or w.startswith("d"):
                step = 2 if step == 1 else 1
            pos = (pos + direc * step + (5 if swap else 1)) % 17
        st[0], st[1], st[2], st[3] = pos, direc, swap, step

    def encode_folio(self, folio_tmpl: dict, symbols: list[int], folio_idx: int) -> tuple[dict, int]:
        rng = random.Random(self.seed + 1009 * folio_idx)
        z_q = rng.gauss(0.0, 0.85)
        z_ai = rng.gauss(0.0, 0.85)
        st = [folio_idx % 17, 1, 0, 1]  # [pos, dir, swap, step]

        out_paras = []
        ptr = 0
        for par in folio_tmpl["paras"]:
            out_par = []
            for ln in par:
                out_ln = []
                prev_w = ""
                prev2_w = ""
                for i in range(len(ln)):
                    sym = symbols[ptr] if ptr < len(symbols) else 0
                    ptr += 1
                    ctx = self._ctx(i, prev_w)

                    if self.mode == "SC0_FREE_HAND":
                        pool = self.buckets[ctx][0]
                        w = sample_from_pool(pool, prev_w, prev2_w, z_q, z_ai, rng)
                    elif self.mode == "SC1_10BEAK_PHYS":
                        # Plaintext letter `sym` (0..16) shifted by FSM pos -> 10 candidate beaks!
                        slot = (sym + st[0]) % 17
                        cands = self.beak10_table[slot]
                        pmap = self.model["ctx_prob_map"][ctx]
                        # Scribe picks the most seam-compatible beak among the 10 (greedy + mild weather)
                        scored = []
                        for bid, cw in enumerate(cands):
                            sc = pmap.get(cw, 1e-6)
                            if cw == prev_w:
                                sc *= 0.15
                            elif cw == prev2_w:
                                sc *= 1.80
                            if cw.startswith("q"):
                                sc *= math.exp(0.55 * z_q)
                            if cw.endswith("aiin") or cw.endswith("ain"):
                                sc *= math.exp(0.55 * z_ai)
                            scored.append((cw, bid, sc))
                        # Pick best seam-compatible beak (softmax T=0.5 or weighted sample for realistic variety)
                        tot_s = sum(x[2] for x in scored)
                        r = rng.random() * tot_s
                        acc = 0.0
                        w, chosen_bid = scored[-1][0], scored[-1][1]
                        for cw, bid, sc in scored:
                            acc += sc
                            if acc >= r:
                                w, chosen_bid = cw, bid
                                break
                        self._fsm_step(st, w, chosen_bid)
                    elif self.mode in ("SC2A_STATIC_17", "SC3A_STATIC_2BIT"):
                        b = sym % self.n_buckets
                        pool = self.buckets[ctx][b]
                        w = sample_from_pool(pool, prev_w, prev2_w, z_q, z_ai, rng)
                    elif self.mode in ("SC2B_10FSM_17", "SC3B_10FSM_2BIT"):
                        mask = st[0] % self.n_buckets
                        b = (sym + mask) % self.n_buckets
                        pool = self.buckets[ctx][b]
                        w = sample_from_pool(pool, prev_w, prev2_w, z_q, z_ai, rng)
                        self._fsm_step(st, w)
                    else:
                        raise ValueError(self.mode)

                    out_ln.append(w)
                    prev2_w = prev_w
                    prev_w = w
                out_par.append(out_ln)
            out_paras.append(out_par)
        return {"folio": folio_tmpl["folio"], "idx": folio_tmpl["idx"], "paras": out_paras}, ptr

    def decode_folio(self, enc_folio: dict, folio_idx: int) -> list[int]:
        if self.mode == "SC0_FREE_HAND":
            return []
        st = [folio_idx % 17, 1, 0, 1]
        out: list[int] = []
        for par in enc_folio["paras"]:
            for ln in par:
                prev_w = ""
                for i, w in enumerate(ln):
                    ctx = self._ctx(i, prev_w)
                    if self.mode == "SC1_10BEAK_PHYS":
                        slot, bid = self.beak10_inv[w]
                        sym = (slot - st[0]) % 17
                        out.append(sym)
                        self._fsm_step(st, w, bid)
                    elif self.mode in ("SC2A_STATIC_17", "SC3A_STATIC_2BIT"):
                        out.append(self.w2b[ctx][w])
                    elif self.mode in ("SC2B_10FSM_17", "SC3B_10FSM_2BIT"):
                        mask = st[0] % self.n_buckets
                        b = self.w2b[ctx][w]
                        out.append((b - mask) % self.n_buckets)
                        self._fsm_step(st, w)
                    prev_w = w
        return out


# ---------------------------------------------------------------------------
# PART 3: Full 12-Wall Battery + NEW Seam-Residual Detectors (Blind EVEN!)
# ---------------------------------------------------------------------------

def eval_ep_asymmetry(folios: list[dict]) -> tuple[float, float, float]:
    """Forward E->P vs Backward P->E MI (mbit) and ratio (same definition as M89)."""
    def mi_pairs(pairs: list[tuple[str, str]]) -> float:
        n = len(pairs)
        if n == 0:
            return 0.0
        ca = Counter(a for a, _ in pairs)
        cb = Counter(b for _, b in pairs)
        cab = Counter(pairs)
        mi = 0.0
        for (a, b), c in cab.items():
            pab = c / n
            mi += pab * math.log2(pab / ((ca[a] / n) * (cb[b] / n)))
        return 1000.0 * mi

    ep_pairs = []
    pe_pairs = []
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    if not a or not b:
                        continue
                    ep_pairs.append((a[-1], b[0]))
                    pe_pairs.append((a[0], b[-1]))
    ep = mi_pairs(ep_pairs)
    pe = mi_pairs(pe_pairs)
    return ep, pe, ep / max(0.5, pe)


def eval_para_f5_rare(folios: list[dict]) -> float:
    """Within-paragraph vs diff-paragraph same-folio rare-word echo (percentage points)."""
    all_w = [w for f in folios for par in f["paras"] for ln in par for w in ln]
    wc = Counter(all_w)
    rare = {w for w, c in wc.items() if 2 <= c <= 20}
    same_h = same_t = diff_h = diff_t = 0
    for f in folios:
        p_sets = []
        for par in f["paras"]:
            ws = [w for ln in par for w in ln if w in rare]
            if len(ws) >= 4:
                p_sets.append(ws)
        for pi, ws in enumerate(p_sets):
            # Split para in half to avoid trivial self-match
            mid = len(ws) // 2
            s1, s2 = set(ws[:mid]), set(ws[mid:])
            same_h += len(s1 & s2)
            same_t += max(1, len(s1))
        for i in range(len(p_sets)):
            for j in range(i + 1, len(p_sets)):
                s1, s2 = set(p_sets[i]), set(p_sets[j])
                diff_h += len(s1 & s2)
                diff_t += max(1, len(s1))
    return 100.0 * (same_h / max(1, same_t) - diff_h / max(1, diff_t))


def eval_seam_residual_detectors(
    folios: list[dict],
    odd_model: dict,
    n_perm: int = 40,
    seed: int = 9355,
) -> dict:
    """
    NEW Seam-Residual Cryptanalytic Detectors evaluated strictly on BLIND EVEN FOLIOS
    (using the ODD-only seam model):
      1) D1_RESID_MI   : Residual bigram MI I(w_t; w_{t+1} | E_t) excess (mbit) over
                         within-folio E_t-preserving shuffle (catches static seam-bucket Latin!)
      2) D2_RANK_LZMA  : LZMA compression gain (mbit/word) of the seam-conditioned rank byte
                         stream vs within-folio (E_{t-1}, is_start)-preserving shuffle!
                         Catches ANY sequential structure hidden in free seam choices!
      3) D3_SEAM_COST  : Mean ODD seam surprisal H(w_t | E_{t-1}) in bits/word (blind EVEN).
      4) D4_RANK_AC    : Lag-1 & Lag-2 rank autocorrelation excess over seam-preserving shuffle.
    """
    e_cls = odd_model["e_cls"]
    rmap = odd_model["ctx_rank_map"]
    pmap = odd_model["ctx_prob_map"]
    default_key = next(iter(rmap))

    even_folios = [f for f in folios if f["idx"] % 2 == 0]
    rng = random.Random(seed)

    # Extract per-folio seam-conditioned tokens: (ctx_key, word, rank_bucket_0_255, surprisal)
    # Also collect (e_cls(w_t), w_t, w_{t+1}) per folio for D1_RESID_MI
    folio_streams = []
    folio_bg = []
    surprisals = []

    for f in even_folios:
        seq = []
        bg = []
        for par in f["paras"]:
            for ln in par:
                prev_w = ""
                for i, w in enumerate(ln):
                    if not w:
                        continue
                    ec = "START" if i == 0 or not prev_w else e_cls(prev_w)
                    key = (ec, 1 if i == 0 else 0)
                    if key not in rmap:
                        key = default_key
                    rk = rmap[key].get(w, 255)
                    rk_byte = min(255, rk)
                    p = pmap[key].get(w, 1e-5)
                    surprisals.append(-math.log2(max(p, 1e-7)))
                    seq.append((key, w, rk_byte))
                    if i > 0 and prev_w:
                        bg.append((e_cls(prev_w), prev_w, w))
                    prev_w = w
        folio_streams.append(seq)
        folio_bg.append(bg)

    # --- D1: Residual Conditional MI I(w_t; w_{t+1} | E_cls(w_t)) (binned to top-40 words per E_cls) ---
    # Compute excess over within-folio shuffle of w_{t+1} within identical E_cls(w_t)
    def cond_mi_bg(bg_by_folio: list[list[tuple[str, str, str]]]) -> float:
        by_ec: dict[str, list[tuple[str, str]]] = defaultdict(list)
        for bg in bg_by_folio:
            for ec, a, b in bg:
                by_ec[ec].append((a, b))
        tot_n = sum(len(v) for v in by_ec.values())
        if tot_n == 0:
            return 0.0
        # Coarse-bin rare words so finite-sample bias is identical between obs & within-folio shuf
        tot_mi = 0.0
        for ec, pairs in by_ec.items():
            n = len(pairs)
            ca = Counter(a for a, _ in pairs)
            cb = Counter(b for _, b in pairs)
            top_a = {w for w, _ in ca.most_common(32)}
            top_b = {w for w, _ in cb.most_common(32)}
            p2 = [(a if a in top_a else "_R", b if b in top_b else "_R") for a, b in pairs]
            ca2 = Counter(a for a, _ in p2)
            cb2 = Counter(b for _, b in p2)
            cab2 = Counter(p2)
            mi = 0.0
            for (a, b), c in cab2.items():
                pab = c / n
                mi += pab * math.log2(pab / ((ca2[a] / n) * (cb2[b] / n)))
            tot_mi += (n / tot_n) * mi
        return 1000.0 * tot_mi

    obs_mi = cond_mi_bg(folio_bg)
    null_mis = []
    for _ in range(n_perm):
        shuf_bg_f = []
        for bg in folio_bg:
            by_ec = defaultdict(list)
            for idx, (ec, a, b) in enumerate(bg):
                by_ec[ec].append(b)
            for ec in by_ec:
                rng.shuffle(by_ec[ec])
            ptrs = defaultdict(int)
            new_bg = []
            for ec, a, _ in bg:
                nb = by_ec[ec][ptrs[ec]]
                ptrs[ec] += 1
                new_bg.append((ec, a, nb))
            shuf_bg_f.append(new_bg)
        null_mis.append(cond_mi_bg(shuf_bg_f))
    d1_ex = obs_mi - float(np.mean(null_mis))
    d1_p = int(np.sum(np.array(null_mis) >= obs_mi))

    # --- D2: LZMA Compressibility of Seam-Rank Stream (quantized to 17 quantiles & raw 256 bytes) ---
    # vs within-folio (ctx_key)-preserving shuffle!
    def stream_stats(streams: list[list[int]]) -> tuple[float, float]:
        flat = bytearray()
        xs = []
        ys = []
        for seq in streams:
            # Quantize rank into 32 log-bins so LZMA focuses on sequential predictability, not exact tail noise
            qseq = [min(31, int(math.log2(r + 1) * 4.0)) for r in seq]
            flat.extend(qseq)
            flat.append(255)
            for j in range(len(qseq) - 1):
                xs.append(qseq[j])
                ys.append(qseq[j + 1])
        n_tok = max(1, sum(len(s) for s in streams))
        comp_bits = 8.0 * len(lzma.compress(bytes(flat), preset=3)) / n_tok
        ac1 = float(np.corrcoef(xs, ys)[0, 1]) if len(xs) > 10 else 0.0
        return comp_bits, ac1

    obs_streams = [[rk for _, _, rk in seq] for seq in folio_streams]
    obs_lz, obs_ac1 = stream_stats(obs_streams)

    null_lzs = []
    null_acs = []
    for _ in range(n_perm):
        shuf_streams = []
        for seq in folio_streams:
            by_k = defaultdict(list)
            for k, _, rk in seq:
                by_k[k].append(rk)
            for k in by_k:
                rng.shuffle(by_k[k])
            ptrs = defaultdict(int)
            s_out = []
            for k, _, _ in seq:
                s_out.append(by_k[k][ptrs[k]])
                ptrs[k] += 1
            shuf_streams.append(s_out)
        lz_v, ac_v = stream_stats(shuf_streams)
        null_lzs.append(lz_v)
        null_acs.append(ac_v)

    # Positive gain = obs compresses MORE (fewer bits/word) than seam-preserving shuffle!
    d2_gain_mbit = 1000.0 * (float(np.mean(null_lzs)) - obs_lz)
    d2_p = int(np.sum(np.array(null_lzs) <= obs_lz))
    d4_ac_ex = obs_ac1 - float(np.mean(null_acs))
    d4_p = int(np.sum(np.array(null_acs) >= obs_ac1))

    return {
        "d1_mi_ex": d1_ex,
        "d1_p": d1_p,
        "d2_lz_mbit": d2_gain_mbit,
        "d2_p": d2_p,
        "d3_surp": float(np.mean(surprisals)),
        "d4_ac1_ex": d4_ac_ex,
        "d4_p": d4_p,
    }


def eval_strict_body_residual(
    folios: list[dict],
    odd_model: dict,
    n_perm: int = 40,
    seed: int = 9377,
) -> dict:
    """
    Strict confounder-controlled residual check on BLIND EVEN FOLIOS, BODY lines ONLY
    (line_in_para >= 1, col >= 1), controlling simultaneously for:
      - exact last char of prev_w + whether prev_w contains sh/ch (fine_ctx)
      - within-PARAGRAPH shuffling (kills FIRST_LINE vs BODY and paragraph-level topic drift!)
    Tests whether D1_ResMI, D2_LZMA, and D4_AC1 survive M66-level local seam & para weather!
    """
    rmap = odd_model["ctx_rank_map"]
    e_cls = odd_model["e_cls"]
    default_key = next(iter(rmap))
    even_folios = [f for f in folios if f["idx"] % 2 == 0]
    rng = random.Random(seed)

    def fine_ctx(prev_w: str) -> str:
        b = "B" if ("sh" in prev_w or "ch" in prev_w) else "N"
        end2 = prev_w[-2:] if prev_w.endswith(("dy", "in", "ol", "or", "al", "ar", "am", "ey")) else prev_w[-1:]
        return f"{b}:{end2}"

    para_seqs = []
    para_bgs = []
    for f in even_folios:
        for par in f["paras"]:
            seq = []
            bg = []
            for li, ln in enumerate(par):
                if li == 0:
                    continue  # strictly BODY lines only!
                for i in range(1, len(ln)):
                    prev_w, w = ln[i - 1], ln[i]
                    if not prev_w or not w:
                        continue
                    fc = fine_ctx(prev_w)
                    ck = (e_cls(prev_w), 0)
                    if ck not in rmap:
                        ck = default_key
                    rk = min(255, rmap[ck].get(w, 255))
                    seq.append((fc, rk))
                    bg.append((fc, prev_w, w))
            if len(seq) >= 6:
                para_seqs.append(seq)
                para_bgs.append(bg)

    def cond_mi(bgs):
        by_fc = defaultdict(list)
        for bg in bgs:
            for fc, a, b in bg:
                by_fc[fc].append((a, b))
        tot_n = sum(len(v) for v in by_fc.values())
        if tot_n == 0:
            return 0.0
        tot_mi = 0.0
        for fc, pairs in by_fc.items():
            n = len(pairs)
            if n < 20:
                continue
            ca = Counter(a for a, _ in pairs)
            cb = Counter(b for _, b in pairs)
            top_a = {w for w, _ in ca.most_common(24)}
            top_b = {w for w, _ in cb.most_common(24)}
            p2 = [(a if a in top_a else "_R", b if b in top_b else "_R") for a, b in pairs]
            ca2 = Counter(a for a, _ in p2)
            cb2 = Counter(b for _, b in p2)
            cab2 = Counter(p2)
            mi = 0.0
            for (a, b), c in cab2.items():
                pab = c / n
                mi += pab * math.log2(pab / ((ca2[a] / n) * (cb2[b] / n)))
            tot_mi += (n / tot_n) * mi
        return 1000.0 * tot_mi

    def seq_stats(seqs):
        flat = bytearray()
        xs, ys = [], []
        for s in seqs:
            qs = [min(31, int(math.log2(r + 1) * 4.0)) for r in s]
            flat.extend(qs)
            flat.append(255)
            for j in range(len(qs) - 1):
                xs.append(qs[j])
                ys.append(qs[j + 1])
        n_tok = max(1, sum(len(s) for s in seqs))
        lz = 8.0 * len(lzma.compress(bytes(flat), preset=3)) / n_tok
        ac1 = float(np.corrcoef(xs, ys)[0, 1]) if len(xs) > 10 else 0.0
        return lz, ac1

    obs_mi = cond_mi(para_bgs)
    obs_lz, obs_ac = seq_stats([[rk for _, rk in s] for s in para_seqs])

    null_mi, null_lz, null_ac = [], [], []
    for _ in range(n_perm):
        s_bgs = []
        for bg in para_bgs:
            by_fc = defaultdict(list)
            for fc, a, b in bg:
                by_fc[fc].append(b)
            for fc in by_fc:
                rng.shuffle(by_fc[fc])
            ptrs = defaultdict(int)
            out_bg = []
            for fc, a, _ in bg:
                out_bg.append((fc, a, by_fc[fc][ptrs[fc]]))
                ptrs[fc] += 1
            s_bgs.append(out_bg)
        null_mi.append(cond_mi(s_bgs))

        s_seqs = []
        for s in para_seqs:
            by_fc = defaultdict(list)
            for fc, rk in s:
                by_fc[fc].append(rk)
            for fc in by_fc:
                rng.shuffle(by_fc[fc])
            ptrs = defaultdict(int)
            out_s = []
            for fc, _ in s:
                out_s.append(by_fc[fc][ptrs[fc]])
                ptrs[fc] += 1
            s_seqs.append(out_s)
        lz_v, ac_v = seq_stats(s_seqs)
        null_lz.append(lz_v)
        null_ac.append(ac_v)

    return {
        "mi_ex": obs_mi - float(np.mean(null_mi)),
        "mi_p": int(np.sum(np.array(null_mi) >= obs_mi)),
        "lz_ex": 1000.0 * (float(np.mean(null_lz)) - obs_lz),
        "lz_p": int(np.sum(np.array(null_lz) <= obs_lz)),
        "ac_ex": obs_ac - float(np.mean(null_ac)),
        "ac_p": int(np.sum(np.array(null_ac) >= obs_ac)),
    }


def main():
    # Part 1: Literal f57v 10-beak geometry
    run_part1_f57v_10beak_geometry()

    print("\n" + "=" * 118)
    print("PART 2 & 3: 100%-RT SEAM-COMPATIBLE WHEEL CIPHERS (M89 x M91) + NEW SEAM-RESIDUAL DETECTORS")
    print("=" * 118)

    b_zl = m68_mod.load_b_structure("zl")
    b_it = m68_mod.load_b_structure("it")
    odd_zl = [f for f in b_zl if f["idx"] % 2 == 1]
    odd_model = build_odd_seam_model(odd_zl)

    # Real 15th-century Latin streams (17-letter symbols & 2-bit chunks of folded17 Latin!)
    lat17 = m68_mod.load_latin_stream(40000)
    lat2bit = []
    for c in lat17:
        # 5 bits -> split into two 2-bit chunks (lossless for 16 letters; map 16 -> 15 for exact 4-bit Latin)
        v = min(15, c)
        lat2bit.append((v >> 2) & 3)
        lat2bit.append(v & 3)

    def build_and_verify(mode: str, sym_stream: list[int], seed: int):
        cipher = SeamCompatibleCipher(odd_model, mode=mode, seed=seed)
        enc_folios = []
        ptr = 0
        for fi, f in enumerate(b_zl):
            n_u = sum(len(ln) for par in f["paras"] for ln in par)
            chunk = sym_stream[ptr : ptr + n_u]
            ef, used = cipher.encode_folio(f, chunk, fi)
            assert used == n_u
            if mode != "SC0_FREE_HAND":
                dec = cipher.decode_folio(ef, fi)
                assert dec == chunk, f"RT FAILED for {mode} on {f['folio']}"
            enc_folios.append(ef)
            ptr += n_u
        rt_lbl = "0-PT NULL" if mode == "SC0_FREE_HAND" else f"100.0% RT ({ptr} syms)"
        print(f"  [OK] {mode:18s}: {rt_lbl}")
        return enc_folios

    print("\n--- 2. Round-Trip Verification (All 83 Folios, 23,084 Words) ---")
    corpora = [
        ("SC0_FREE_HAND",    build_and_verify("SC0_FREE_HAND",    lat17,   9310)),
        ("SC1_10BEAK_PHYS",  build_and_verify("SC1_10BEAK_PHYS",  lat17,   9311)),
        ("SC2A_STATIC_17",   build_and_verify("SC2A_STATIC_17",   lat17,   9312)),
        ("SC2B_10FSM_17",    build_and_verify("SC2B_10FSM_17",    lat17,   9313)),
        ("SC3A_STATIC_2BIT", build_and_verify("SC3A_STATIC_2BIT", lat2bit, 9314)),
        ("SC3B_10FSM_2BIT",  build_and_verify("SC3B_10FSM_2BIT",  lat2bit, 9315)),
        ("M66_0PT_CODEX",    m77_mod.build_m66_codex_as_folios(9366)),
        ("CURRIER_B_ZL",     b_zl),
        ("CURRIER_B_IT",     b_it),
    ]

    print("\n--- 3A. Classical 10-Wall Scorecard (5 Local B Walls + E->P/P->E + K3/STEP4 + ParaF5) ---")
    hdr_a = (
        f"{'Corpus':18s} | {'K4_SD':>5s} {'SH->q':>6s} {'Hap%':>5s} {'TTR1k':>5s} {'AA/ABA':>11s} | "
        f"{'E->P/P->E':>10s} | {'K3':>5s} {'S4':>6s} {'PF5':>6s}"
    )
    print(hdr_a)
    print("-" * len(hdr_a))
    for name, corp in corpora:
        lw = m85_mod.eval_local_walls(corp)
        ep, pe, ratio = eval_ep_asymmetry(corp)
        rk = m77_mod.eval_k3_and_step4(corp)
        pf5 = eval_para_f5_rare(corp)
        s4 = f"{rk['s4_h']}/{rk['s4_t']}"
        aa_str = f"{lw['aa']:.2f}/{lw['aba']:.2f}"
        ep_str = f"{ratio:4.1f}x"
        print(
            f"{name:18s} | {lw['k4_sd']:4.2f}x {lw['sh_q']:+5.1f}p {lw['hap']:4.1f}% {lw['ttr']:.3f} {aa_str:>11s} | "
            f"{ep:4.0f}/{pe:3.0f} ({ep_str:>5s}) | {rk['sync']:4.2f}x {s4:>6s} {pf5:+5.2f}p"
        )

    print("\n--- 3B. NEW Seam-Residual Cryptanalytic Detectors (Strict Blind EVEN Folios, 40x within-folio seam shuffle) ---")
    hdr_b = (
        f"{'Corpus':18s} | {'D1_ResMI':>9s} {'p1':>5s} | {'D2_LZMA':>9s} {'p2':>5s} | "
        f"{'D3_Surp':>7s} | {'D4_AC1':>7s} {'p4':>5s}"
    )
    print(hdr_b)
    print("-" * len(hdr_b))
    for name, corp in corpora:
        res = eval_seam_residual_detectors(corp, odd_model, n_perm=40, seed=9355)
        print(
            f"{name:18s} | {res['d1_mi_ex']:+7.1f}mb {res['d1_p']:2d}/40 | "
            f"{res['d2_lz_mbit']:+7.1f}mb {res['d2_p']:2d}/40 | "
            f"{res['d3_surp']:6.2f}b | {res['d4_ac1_ex']:+7.4f} {res['d4_p']:2d}/40"
        )


    print("\n--- 3C. Strict BODY-Only Confounder-Controlled Residual (within-PARA + exact_prev_E + sh/ch bench, 40x) ---")
    hdr_c = f"{'Corpus':18s} | {'B_ResMI':>9s} {'p1':>5s} | {'B_LZMA':>9s} {'p2':>5s} | {'B_AC1':>7s} {'p4':>5s}"
    print(hdr_c)
    print("-" * len(hdr_c))
    for name, corp in corpora:
        rs = eval_strict_body_residual(corp, odd_model, n_perm=40, seed=9377)
        print(
            f"{name:18s} | {rs['mi_ex']:+7.1f}mb {rs['mi_p']:2d}/40 | "
            f"{rs['lz_ex']:+7.1f}mb {rs['lz_p']:2d}/40 | {rs['ac_ex']:+7.4f} {rs['ac_p']:2d}/40"
        )


if __name__ == "__main__":
    main()
