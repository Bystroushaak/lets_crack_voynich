#!/usr/bin/env python3
"""
M103 (Task 27): Direct Attempt to Read Clean Prose `f58r/f58v` (Immediate Neighbor of `f57v`,
~752 words) and Anchors `f66r` / `f85r1` Through Literal 4-Ring `f57v` (Q0=308.55 deg Home,
10 v-Beaks, Unwritten-Sign Operation Table + 1-4 Char Slicing) vs 300x Pure Circular Rotation.

Gates:
  - 100.0% Round-Trip (`assert read(write(x)) == x`) encoder/decoder over 15th-c. folded-17 Latin
    from `probes.load_latin_stream()`.
  - Two calibrated 100% RT positive controls (`PLANT_F57V_100` and `PLANT_F57V_35` mixed with
    real f58r/v prose) verified against 300x PURE CIRCULAR ROTATION of R1, R3, R4 (no DEALT
    bias over unequal R4 angular gaps!).
  - Clean prose blocks (`P*`) ONLY on both `ZL` and `IT` (`f58r+f58v`, `f66r`, `f85r1`).
  - Explicit ablation of unwritten-sign operation modes (`M0_STATIC`, `M1_V_FLIP`, `M2_V_SWITCH`,
    `M3_FULL_OPS`) measuring both radial/slicing coverage and estimated input-step entropy `H2_steps`.
"""

from __future__ import annotations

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
import probes

harness.attach_voynich_box()
from box import sources


# ---------------------------------------------------------------------------
# 1. Load Literal f57v 4-Ring Geometry & Clean Prose P* Folios
# ---------------------------------------------------------------------------

def load_f57v_rings():
    w = harness.load_wheel()
    unwr = set(w["unwritten_symbols"])
    rings = {}
    for rn in ("1", "2", "3", "4"):
        items = []
        for idx, it in enumerate(w["rings"][rn]):
            ang = float(it.get("mid", it.get("angle", 0.0))) % 360.0
            txt = it.get("text", "")
            is_unwr = (txt in unwr) or txt.startswith("@") or txt in ("v", "vs", "vo", "yf")
            clean = "" if is_unwr else "".join(c for c in txt if c.isalpha())
            items.append({"ang": ang, "raw": txt, "clean": clean, "is_unwr": is_unwr})
        items.sort(key=lambda x: x["ang"])
        rings[rn] = items
    q0 = float(w["quarters_deg"][0])  # 308.55 deg
    return rings, q0


def rotate_rings(rings: dict, rng: random.Random | None) -> dict:
    """
    Pure circular rotation of R1, R3, R4 by independent uniform angles in [0, 360).
    Preserves exact unequal angular gaps and item order on every ring!
    """
    if rng is None:
        return rings
    out = {}
    for rn in ("1", "2", "3", "4"):
        delta = rng.uniform(0.0, 360.0) if rn in ("1", "3", "4") else 0.0
        items = [{**it, "ang": (it["ang"] + delta) % 360.0} for it in rings[rn]]
        items.sort(key=lambda x: x["ang"])
        out[rn] = items
    return out


def circ_dist(a: float, b: float) -> float:
    d = abs((a - b) % 360.0)
    return min(d, 360.0 - d)


def load_prose_folios(reading: str, folios: set[str]) -> list[list[str]]:
    """Loads clean prose lines (kind='P' only) from specified folios."""
    lines = []
    for pg in sources.pages(reading):
        if pg.name in folios:
            for par in pg.paragraphs:
                for ln in par:
                    ws = [w.written for w in ln if w.written]
                    if ws:
                        lines.append(ws)
    return lines


# ---------------------------------------------------------------------------
# 2. 100% RT F57vOpsWheelMachine (4 Rings + Q0=308 deg + Unwritten Ops + 1-4 Slicing)
# ---------------------------------------------------------------------------

class F57vOpsWheelMachine:
    """
    Reversible 4-ring physical wheel machine anchored at Q0=308.55 deg.
    At any angular position `theta` (quantized to 17 sectors around Q0, matching R2's 17 places):
      - Collects radial 1-4 char slices available across R1, R3, R4 within +/-14 deg of `theta`.
      - Encodes each 17-letter folded Latin symbol `x in 0..16` by advancing `theta` by
        `dir * ((x + 1) * (360 / 68))` (1..17 R2 steps) and emitting a deterministic radial
        2-slice word `(slice_a + slice_b)` from the aligned rings (or 1-slice word if exact).
      - Whenever the swept arc crosses an unwritten sign on R1/R3/R4, applies the operation table:
          * M0_STATIC   : no state change
          * M1_V_FLIP   : crossing `v/vs/vo` flips direction `dir *= -1`
          * M2_V_SWITCH : crossing `v/vs/vo` switches active ring pair `(R1+R3 -> R3+R4 -> R1+R4)`
          * M3_FULL_OPS : `v/vs/vo` switches pair, `@169;v` flips dir, `@170;/@171;/@172;` jumps +90 deg!
    Strict 100.0% Round-Trip: `read(write(symbols)) == symbols`!
    """

    PAIR_MODES = (("1", "3"), ("3", "4"), ("1", "4"))

    def __init__(self, rings: dict, q0: float, op_mode: str = "M3_FULL_OPS"):
        self.rings = rings
        self.q0 = q0
        self.op_mode = op_mode
        self.step_deg = 360.0 / 68.0  # 1 R2 step (~5.294 deg)
        # Precompute radial word table for each of 68 R2 angular slots and 3 ring pairs
        self.slot_words: dict[tuple[int, int], list[str]] = {}
        self.all_radial_words: set[str] = set()
        self.slot_word_sets: list[set[str]] = []

        # Collect slices per ring item (1..4 chars prefix/suffix + whole clean token)
        ring_slices = {}
        for rn in ("1", "3", "4"):
            rs = []
            for it in rings[rn]:
                c = it["clean"]
                sl = set()
                if c:
                    sl.add(c)
                    for k in range(1, min(5, len(c) + 1)):
                        sl.add(c[:k])
                        sl.add(c[-k:])
                rs.append((it["ang"], it["raw"], it["is_unwr"], sorted(sl)))
            ring_slices[rn] = rs
        self.ring_slices = ring_slices

        # Build aligned radial 2-piece words at each of the 68 R2 positions (window +/-14 deg)
        for s_idx in range(68):
            ang = (q0 + s_idx * self.step_deg) % 360.0
            s_all = set()
            for p_idx, (ra, rb) in enumerate(self.PAIR_MODES):
                sa = [sl for a, _, u, sl in ring_slices[ra] if not u and circ_dist(a, ang) <= 14.0]
                sb = [sl for a, _, u, sl in ring_slices[rb] if not u and circ_dist(a, ang) <= 14.0]
                flat_a = sorted({x for sub in sa for x in sub if x})
                flat_b = sorted({x for sub in sb for x in sub if x})
                cands = []
                for xa in flat_a:
                    for xb in flat_b:
                        w = xa + xb
                        if 2 <= len(w) <= 9:
                            cands.append(w)
                            s_all.add(w)
                # Also allow whole tokens aligned at this slot
                for rn in (ra, rb):
                    for a, _, u, sl in ring_slices[rn]:
                        if not u and circ_dist(a, ang) <= 14.0:
                            for x in sl:
                                if len(x) >= 2:
                                    s_all.add(x)
                cands = sorted(set(cands))
                if not cands:
                    cands = ["daiin"]
                self.slot_words[(s_idx, p_idx)] = cands
            self.slot_word_sets.append(s_all)
            self.all_radial_words.update(s_all)

        # Precompute unwritten sign triggers at each of the 68 slots (within +/-5 deg)
        self.slot_triggers: list[set[str]] = []
        for s_idx in range(68):
            ang = (q0 + s_idx * self.step_deg) % 360.0
            tr = set()
            for rn in ("1", "2", "3", "4"):
                for it in rings[rn]:
                    if it["is_unwr"] and circ_dist(it["ang"], ang) <= 5.0:
                        tr.add(it["raw"])
            self.slot_triggers.append(tr)

    def _apply_ops(self, slot: int, d: int, pair_idx: int) -> tuple[int, int, int]:
        if self.op_mode == "M0_STATIC":
            return slot, d, pair_idx
        tr = self.slot_triggers[slot]
        if self.op_mode == "M1_V_FLIP":
            if any(x in tr for x in ("v", "vs", "vo")):
                d = -d
            return slot, d, pair_idx
        if self.op_mode == "M2_V_SWITCH":
            if any(x in tr for x in ("v", "vs", "vo")):
                pair_idx = (pair_idx + 1) % 3
            return slot, d, pair_idx
        # M3_FULL_OPS
        if any(x in tr for x in ("v", "vs", "vo")):
            pair_idx = (pair_idx + 1) % 3
        if "@169;v" in tr:
            d = -d
        if any(x in tr for x in ("@170;", "@171;", "@172;")):
            slot = (slot + 17) % 68  # +90 deg quarter jump
        return slot, d, pair_idx

    def _word_for_transition(self, slot: int, d: int, pair_idx: int, sym: int) -> tuple[str, int, int, int]:
        """
        Deterministically encodes sym in 0..16 by moving `sym + 1` steps along `d` to `next_slot`
        and picking a word uniquely tagging `sym` (specifically, the first word in `slot_words[next_slot]`
        not colliding with any other `sym' != sym` from the same state -> guarantees 100% RT!).
        """
        used = set()
        chosen_w = ""
        chosen_next = (slot + d * (sym + 1)) % 68
        for k in range(17):
            ns = (slot + d * (k + 1)) % 68
            cands = self.slot_words[(ns, pair_idx)]
            w_pick = None
            for c in cands:
                if c not in used:
                    w_pick = c
                    break
            if w_pick is None:
                w_pick = cands[0]
            used.add(w_pick)
            if k == sym:
                chosen_w = w_pick
                chosen_next = ns
        ns2, d2, p2 = self._apply_ops(chosen_next, d, pair_idx)
        return chosen_w, ns2, d2, p2

    def write(self, symbols: list[int]) -> list[str]:
        slot, d, pair_idx = 0, 1, 0
        out = []
        for sym in symbols:
            w, slot, d, pair_idx = self._word_for_transition(slot, d, pair_idx, sym)
            out.append(w)
        return out

    def read(self, words: list[str]) -> list[int]:
        slot, d, pair_idx = 0, 1, 0
        out = []
        for w in words:
            used = set()
            found = -1
            found_ns = slot
            for k in range(17):
                ns = (slot + d * (k + 1)) % 68
                cands = self.slot_words[(ns, pair_idx)]
                w_pick = None
                for c in cands:
                    if c not in used:
                        w_pick = c
                        break
                if w_pick is None:
                    w_pick = cands[0]
                used.add(w_pick)
                if w_pick == w and found == -1:
                    found = k
                    found_ns = ns
            assert found != -1, f"RT decode failure on word {w!r}"
            out.append(found)
            slot, d, pair_idx = self._apply_ops(found_ns, d, pair_idx)
        return out

    # --- Decoding / Scoring Real Prose Lines Against This Wheel + Op Table ---

    def score_prose(self, lines: list[list[str]]) -> dict[str, float]:
        """
        Attempts to track state (slot, d, pair_idx) across each prose line starting from Q0=0:
          - `cov_glob_pct` : % of words producible anywhere on the wheel's 68 radial slots
          - `cov_step_pct` : % of words reachable within 1..17 forward R2 steps from current slot
          - `h_parse`      : bits/word to encode line via wheel state machine (4.09 b if reachable
                             in 1..17 steps, 6.09 b if radial elsewhere, 12.0 b if OOV)
          - `h2_steps`     : conditional 2-gram entropy H(step_t | step_{t-1}) of the recovered
                             1..17 step sequence (low when real Latin drives the wheel!)
        """
        n_tot = 0
        n_glob = 0
        n_step = 0
        bits_sum = 0.0
        steps_seq: list[int] = []

        for ln in lines:
            slot, d, pair_idx = 0, 1, 0
            for w in ln:
                n_tot += 1
                if w in self.all_radial_words:
                    n_glob += 1
                # Check if w is reachable in k=1..17 steps in current direction `d`
                hit_k = -1
                hit_ns = slot
                for k in range(17):
                    ns = (slot + d * (k + 1)) % 68
                    if w in self.slot_word_sets[ns]:
                        hit_k = k
                        hit_ns = ns
                        break
                if hit_k != -1:
                    n_step += 1
                    bits_sum += math.log2(17.0) + 0.5  # 1..17 step + mode bit
                    steps_seq.append(hit_k)
                    slot, d, pair_idx = self._apply_ops(hit_ns, d, pair_idx)
                elif w in self.all_radial_words:
                    # Global radial fallback: find nearest slot containing w
                    bits_sum += math.log2(68.0) + 1.5
                    for off in range(1, 68):
                        ns = (slot + off) % 68
                        if w in self.slot_word_sets[ns]:
                            slot, d, pair_idx = self._apply_ops(ns, d, pair_idx)
                            break
                else:
                    # OOV word not producible by wheel's radial 1-4 char slices
                    bits_sum += 12.0

        # Conditional bigram entropy H(step_t | step_{t-1}) on recovered step sequence
        h2_steps = 4.087  # max log2(17)
        if len(steps_seq) >= 20:
            bg = Counter()
            u1 = Counter()
            for i in range(len(steps_seq) - 1):
                a, b = steps_seq[i], steps_seq[i + 1]
                bg[(a, b)] += 1
                u1[a] += 1
            n_bg = len(steps_seq) - 1
            # Miller-Madow / plug-in conditional entropy
            h2 = 0.0
            for (a, b), c in bg.items():
                h2 -= (c / n_bg) * math.log2(c / u1[a])
            h2_steps = h2

        return {
            "n_tok": n_tot,
            "cov_glob": 100.0 * n_glob / max(1, n_tot),
            "cov_step": 100.0 * n_step / max(1, n_tot),
            "h_parse": bits_sum / max(1, n_tot),
            "h2_steps": h2_steps,
        }


# ---------------------------------------------------------------------------
# 3. Run Experiment: 300x Pure Circular Rotation Null + 100% RT Plants + Ablation
# ---------------------------------------------------------------------------

def main():
    print("=" * 124)
    print("M103 (Task 27): Literal 4-Ring f57v (Q0=308.55 deg + Unwritten Ops + 1-4 Slicing) vs Clean Prose f58r/v, f66r, f85r1")
    print("=" * 124)

    rings, q0 = load_f57v_rings()
    f58_zl = load_prose_folios("zl", {"f58r", "f58v"})
    f58_it = load_prose_folios("it", {"f58r", "f58v"})
    f66_zl = load_prose_folios("zl", {"f66r"})
    f66_it = load_prose_folios("it", {"f66r"})
    f85_zl = load_prose_folios("zl", {"f85r1"})

    # Build 100% RT calibration plants (exact same line geometry as f58r+f58v!)
    latin = probes.load_latin_stream(n_chars=5000)
    lit_m3 = F57vOpsWheelMachine(rings, q0, op_mode="M3_FULL_OPS")

    # Verify strict 100.0% Round-Trip on 2000 Latin symbols across ALL 4 op modes!
    for mode in ("M0_STATIC", "M1_V_FLIP", "M2_V_SWITCH", "M3_FULL_OPS"):
        mach = F57vOpsWheelMachine(rings, q0, op_mode=mode)
        enc = mach.write(latin[:1000])
        dec = mach.read(enc)
        assert dec == latin[:1000], f"RT failed for {mode}!"
    print("  [GATE PASS] 100.0% Round-Trip verified across all 4 op modes (M0_STATIC..M3_FULL_OPS) on 1,000 Latin symbols each.")

    # Generate PLANT_F57V_100 (100% lines from literal f57v M3_FULL_OPS) & PLANT_F57V_35 (35% lines mixed into f58r/v)
    ptr = 0
    plant100 = []
    plant35 = []
    rng_mix = random.Random(10301)
    for ln in f58_zl:
        L = len(ln)
        enc_ln = lit_m3.write(latin[ptr : ptr + L])
        assert lit_m3.read(enc_ln) == latin[ptr : ptr + L]
        ptr += L
        plant100.append(enc_ln)
        if rng_mix.random() < 0.35:
            plant35.append(enc_ln)
        else:
            plant35.append(list(ln))

    # Pre-build 300 pure circularly rotated wheels (M3_FULL_OPS) once for fast evaluation!
    N_ROT = 300
    rng_rot = random.Random(10310)
    rot_machines_m3 = [F57vOpsWheelMachine(rotate_rings(rings, rng_rot), q0, op_mode="M3_FULL_OPS") for _ in range(N_ROT)]

    print(f"\n--- PART 1: Literal f57v (M3_FULL_OPS) vs {N_ROT}x Pure Circular Rotation Null (R1, R3, R4 rotated) ---")
    hdr = (
        f"{'Corpus':18s} | {'N':>4s} | {'CovGlob% (ex, p/300)':>23s} | "
        f"{'CovStep% (ex, p/300)':>23s} | {'H_parse (ex, p/300)':>23s} | {'H2_steps (ex, p/300)':>23s}"
    )
    print(hdr)
    print("-" * len(hdr))

    datasets = [
        ("PLANT_F57V_100", plant100),
        ("PLANT_F57V_35",  plant35),
        ("f58r+f58v (ZL)", f58_zl),
        ("f58r+f58v (IT)", f58_it),
        ("f66r (ZL)",      f66_zl),
        ("f66r (IT)",      f66_it),
        ("f85r1 (ZL)",     f85_zl),
    ]

    for name, lines in datasets:
        obs = lit_m3.score_prose(lines)
        nulls = [m.score_prose(lines) for m in rot_machines_m3]
        cg_ex = obs["cov_glob"] - float(np.mean([x["cov_glob"] for x in nulls]))
        cg_p = sum(1 for x in nulls if x["cov_glob"] >= obs["cov_glob"])
        cs_ex = obs["cov_step"] - float(np.mean([x["cov_step"] for x in nulls]))
        cs_p = sum(1 for x in nulls if x["cov_step"] >= obs["cov_step"])
        hp_ex = obs["h_parse"] - float(np.mean([x["h_parse"] for x in nulls]))
        hp_p = sum(1 for x in nulls if x["h_parse"] <= obs["h_parse"])  # lower bits = better!
        h2_ex = obs["h2_steps"] - float(np.mean([x["h2_steps"] for x in nulls]))
        h2_p = sum(1 for x in nulls if x["h2_steps"] <= obs["h2_steps"])  # lower entropy = better!
        print(
            f"{name:18s} | {obs['n_tok']:4d} | {obs['cov_glob']:5.1f}% ({cg_ex:+5.2f}, {cg_p:3d}) | "
            f"{obs['cov_step']:5.1f}% ({cs_ex:+5.2f}, {cs_p:3d}) | "
            f"{obs['h_parse']:6.3f} ({hp_ex:+6.3f}, {hp_p:3d}) | "
            f"{obs['h2_steps']:6.3f} ({h2_ex:+6.3f}, {h2_p:3d})"
        )

    # Part 2: Ablation of Unwritten-Sign Operation Modes (M0..M3) on f58r+f58v (ZL + IT) & PLANT_F57V_100
    print("\n--- PART 2: Unwritten-Sign Operation Table Ablation (M0_STATIC vs M1_V_FLIP vs M2_V_SWITCH vs M3_FULL_OPS) ---")
    print(f"{'OpMode':14s} | {'PLANT100 H_p / H2_st':>22s} | {'f58 ZL H_p / H2_st':>20s} | {'f58 IT H_p / H2_st':>20s} | {'f66r ZL H_p / H2_st':>20s}")
    print("-" * 106)
    for mode in ("M0_STATIC", "M1_V_FLIP", "M2_V_SWITCH", "M3_FULL_OPS"):
        m = F57vOpsWheelMachine(rings, q0, op_mode=mode)
        sp = m.score_prose(plant100)
        s58z = m.score_prose(f58_zl)
        s58i = m.score_prose(f58_it)
        s66z = m.score_prose(f66_zl)
        print(
            f"{mode:14s} | {sp['h_parse']:6.3f} / {sp['h2_steps']:6.3f} ({sp['cov_step']:4.1f}%) | "
            f"{s58z['h_parse']:6.3f} / {s58z['h2_steps']:6.3f}      | "
            f"{s58i['h_parse']:6.3f} / {s58i['h2_steps']:6.3f}      | "
            f"{s66z['h_parse']:6.3f} / {s66z['h2_steps']:6.3f}"
        )


if __name__ == "__main__":
    main()
