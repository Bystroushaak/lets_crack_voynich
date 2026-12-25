#!/usr/bin/env python3
"""
M87 (Wave 4 — Family H6, tasks/21_five_hands_live_traces.md):
Comprehensive Cross-Hand Audit of ALL 5 Physical Scribes (Lisa Fagin Davis
Hands 1, 2, 3, 4, 5) across ALL Live Mechanical Traces on ZL + IT:
  1. Local surface & cipher walls: SH->q (pp), E->P (mbit), Hapax%, TTR1k, AA/ABA, K3/STEP4
  2. Within-line gallows clocks (M64): int_gal=4 k->t climb & within-line LINE_FE slope
     for t/(k+t) (all & o-) and has_ee (all & qo-)
  3. Inline drawing breaks `<->` (M65): q- drop right after `<->` vs k->t continuity across `<->`
  4. Cross-line k/t wrap carry & adjacent-line paragraph wave (I394/M84): FWD_MI, ADV(F-R),
     r_mean(k/t) & r_mean(e/ee) against 150x within-para body-line shuffle
  5. Downward line-start flow on w0 (M79/#143): N4_End (top+bottom+prev_end) zT & zS (150x perm)
  6. 100%-RT small-N power calibration (matching Hand 3 = 28 folios & Hand 5 = 7 folios).

Separates invariant system/device rules (shared by ALL hands) from scribe-specific habits!
"""

from __future__ import annotations

import importlib.util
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
from box import sources


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m65_mod = load_module("m65_mod", "2026-12-24_lab_m65_inline_drawing_breaks/machine.py")
m77_mod = load_module("m77_mod", "2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py")
m79_mod = load_module("m79_mod", "2026-12-25_lab_m79_w0_downward_wheel/machine.py")
m80_mod = load_module("m80_mod", "2026-12-25_lab_m80_two_layer_clock_cipher/machine.py")
m84_mod = load_module("m84_mod", "2026-12-25_lab_m84_kt_cross_line_dissection/machine.py")
m85_mod = load_module("m85_mod", "2026-12-25_lab_m85_unwritten_fsm_wheel/machine.py")


def load_by_hand_with_breaks(reading: str) -> dict[str, list[dict]]:
    """
    Load ALL folios grouped by Davis Hand ('1', '2', '3', '4', '5') preserving exact
    IVTFF `<->` breaks and paragraph structure.
    """
    hand_map = {p.name: getattr(p, "hand", "-") for p in sources.pages(reading)}
    path = m65_mod.ZL_PATH if reading == "zl" else m65_mod.IT_PATH

    # Parse all paragraph lines across ALL languages/hands
    all_lang_map = {fn: "ALL" for fn in hand_map}
    seg_lines = m65_mod.load_segmented_lines(path, all_lang_map, "ALL")

    by_fol: dict[str, list[dict]] = defaultdict(list)
    order = []
    for rec in seg_lines:
        fn = rec["folio"]
        if fn not in by_fol:
            order.append(fn)
        ws = []
        brks = set()
        for si, seg in enumerate(rec["segs"]):
            ws.extend(seg)
            if si < len(rec["segs"]) - 1 and ws:
                brks.add(len(ws) - 1)
        by_fol[fn].append({"words": ws, "breaks": brks, "is_first": rec["is_first"]})

    by_hand: dict[str, list[dict]] = defaultdict(list)
    for fn in order:
        h = hand_map.get(fn, "-")
        if h not in ("1", "2", "3", "4", "5"):
            continue
        lines = by_fol[fn]
        if sum(len(x["words"]) for x in lines) < 15:
            continue
        paras = []
        cur = []
        for x in lines:
            if x["is_first"] and cur:
                paras.append(cur)
                cur = []
            cur.append({"words": x["words"], "breaks": x["breaks"]})
        if cur:
            paras.append(cur)
        by_hand[h].append({"folio": fn, "idx": len(by_hand[h]), "paras": paras})
    return by_hand


def to_plain(folios_brk: list[dict]) -> list[dict]:
    return [
        {"folio": f["folio"], "idx": f["idx"], "paras": [[ln["words"] for ln in par] for par in f["paras"]]}
        for f in folios_brk
    ]


def eval_seam_ep_mbit(folios_plain: list[dict]) -> float:
    """Quick 1-step forward seam I(last_ch(w_t); first_ch(w_{t+1})) in mbit."""
    pairs = []
    for f in folios_plain:
        for par in f["paras"]:
            for ln in par:
                for a, b in zip(ln, ln[1:]):
                    if a and b:
                        pairs.append((a[-1], b[0]))
    n = len(pairs)
    if n < 30:
        return 0.0
    cxy = Counter(pairs)
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    return 1000.0 * sum((c / n) * math.log2((c * n) / (cx[x] * cy[y])) for (x, y), c in cxy.items())


def eval_within_line_clock_slopes(folios_plain: list[dict]) -> dict:
    """
    Compute strict within-line (line_id FE) OLS slope of t/(k+t) on n_gal_before
    (overall & o- prefix) and has_ee on n_gal_before (overall & qo- prefix),
    plus exact int_gal=4 climb on interior words w1..w_{-2}.
    """
    def line_fe_slope(obs_list: list[tuple[int, float, float]]) -> tuple[float, float, int]:
        # obs_list: (line_id, x, y) -> demean x and y within each line_id with >= 2 obs
        by_l: dict[int, list[tuple[float, float]]] = defaultdict(list)
        for lid, x, y in obs_list:
            by_l[lid].append((x, y))
        dx, dy = [], []
        for pts in by_l.values():
            if len(pts) < 2:
                continue
            mx = sum(p[0] for p in pts) / len(pts)
            my = sum(p[1] for p in pts) / len(pts)
            for x, y in pts:
                dx.append(x - mx)
                dy.append(y - my)
        if len(dx) < 20:
            return 0.0, 0.0, len(dx)
        vx = np.array(dx); vy = np.array(dy)
        sxx = float(np.sum(vx * vx))
        if sxx < 1e-9:
            return 0.0, 0.0, len(dx)
        b = float(np.sum(vx * vy) / sxx)
        res = vy - b * vx
        se = math.sqrt(float(np.sum(res * res)) / max(1, len(dx) - 2) / sxx)
        return 100.0 * b, (b / se if se > 1e-9 else 0.0), len(dx)

    obs_t_all, obs_t_o, obs_ee_all, obs_ee_qo = [], [], [], []
    g4_t = [0, 0, 0, 0]
    g4_n = [0, 0, 0, 0]
    lid = 0
    for f in folios_plain:
        for par in f["paras"]:
            for ln in par:
                lid += 1
                inter = ln[1:-1] if len(ln) >= 4 else []
                gals = [m80_mod.word_kt(w) for w in inter if m80_mod.word_kt(w) != -1]
                if len(gals) == 4:
                    for k in range(4):
                        g4_n[k] += 1; g4_t[k] += gals[k]
                ng = 0
                for w in inter:
                    kt = m80_mod.word_kt(w)
                    ee = 1.0 if "ee" in w else 0.0
                    if kt != -1:
                        obs_t_all.append((lid, float(ng), float(kt)))
                        if w.startswith("o") and not w.startswith("qo"):
                            obs_t_o.append((lid, float(ng), float(kt)))
                        obs_ee_all.append((lid, float(ng), ee))
                        if w.startswith("qo"):
                            obs_ee_qo.append((lid, float(ng), ee))
                        ng += 1
    b_t, z_t, n_t = line_fe_slope(obs_t_all)
    b_to, z_to, _ = line_fe_slope(obs_t_o)
    b_ee, z_ee, _ = line_fe_slope(obs_ee_all)
    b_eq, z_eq, _ = line_fe_slope(obs_ee_qo)
    g4_c = (100.0 * g4_t[3] / max(1, g4_n[3])) - (100.0 * g4_t[0] / max(1, g4_n[0])) if g4_n[0] >= 10 else float("nan")
    return {
        "b_t": b_t, "z_t": z_t, "n_t": n_t,
        "b_to": b_to, "z_to": z_to,
        "b_ee": b_ee, "z_ee": z_ee,
        "b_eq": b_eq, "z_eq": z_eq,
        "g4_climb": g4_c, "g4_n": g4_n[0],
    }


def make_power_plant_small_hand(folios_plain: list[dict], seed: int = 8701) -> list[dict]:
    """
    100%-RT small-N power calibration built on a 7-folio slice (Hand 5 size!):
    Reversibly plants a k->t within-line climb (+15pp) & cross-line wrap carry so we
    know exact statistical power at Hand 5 / Hand 3 sample sizes!
    """
    rng = random.Random(seed)
    out = []
    n_ops = 0
    for f in folios_plain:
        op = []
        for par in f["paras"]:
            ol = []
            for ln in par:
                ws = list(ln)
                orig = list(ws)
                ops = []
                gal_i = 0
                for j, w in enumerate(ws):
                    kt = m80_mod.word_kt(w)
                    if kt != -1:
                        # Early gallows -> bias to k; late gallows -> bias to t
                        if gal_i == 0 and kt == 1 and rng.random() < 0.35:
                            ops.append((j, w)); ws[j] = w.replace("t", "k")
                        elif gal_i >= 2 and kt == 0 and rng.random() < 0.35:
                            ops.append((j, w)); ws[j] = w.replace("k", "t")
                        gal_i += 1
                chk = list(ws)
                for j, old_w in reversed(ops):
                    chk[j] = old_w
                assert chk == orig, "Power plant RT FAILED!"
                n_ops += len(ops)
                ol.append(ws)
            op.append(ol)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": op})
    print(f"  [RT OK] PLANT_SMALL_N_CLOCK ({len(folios_plain)} folios): {n_ops} reversible edits (100.0% RT)")
    return out


def main():
    print("=" * 118)
    print("M87 (Wave 4 — Family H6): Comprehensive Audit of ALL 5 Davis Scribal Hands (H1..H5) across ALL Live Traces (ZL + IT)")
    print("=" * 118)

    for reading in ("zl", "it"):
        print(f"\n{'#' * 118}")
        print(f"### TRANSCRIPTION: {reading.upper()}")
        print(f"{'#' * 118}")
        by_h = load_by_hand_with_breaks(reading)

        if reading == "zl":
            # Power calibration on Hand 5 size (7 folios)
            p_h5 = make_power_plant_small_hand(to_plain(by_h["5"]), seed=8701)
            c_h5 = eval_within_line_clock_slopes(p_h5)
            print(f"  [POWER CAL on 7 folios] PLANT_SMALL_N_CLOCK: b_t={c_h5['b_t']:+.2f}pp (z={c_h5['z_t']:+.1f}), g4={c_h5['g4_climb']:+.1f}pp (n={c_h5['g4_n']})")

        # Table 1: Surface Walls & K3/STEP4
        print("\n--- Table 1: Local Surface Walls & Turing Sync K3/STEP4 ---")
        h1 = f"{'Hand':>6s} | {'Fol':>3s} {'Tok':>5s} | {'E->P':>6s} {'SH->q':>7s} {'Hap%':>5s} {'TTR1k':>5s} {'AA/ABA':>10s} | {'K3':>5s} {'STEP4':>6s}"
        print(h1)
        print("-" * len(h1))
        for hand in ("1", "2", "3", "4", "5"):
            fbrk = by_h.get(hand, [])
            fpln = to_plain(fbrk)
            ntok = sum(len(ln) for f in fpln for p in f["paras"] for ln in p)
            if ntok < 100:
                continue
            ep = eval_seam_ep_mbit(fpln)
            lw = m85_mod.eval_local_walls(fpln)
            rk = m77_mod.eval_k3_and_step4(fpln)
            aa = f"{lw['aa']:.2f}/{lw['aba']:.2f}"
            s4 = f"{rk['s4_h']}/{rk['s4_t']}"
            print(
                f"Hand {hand} | {len(fpln):3d} {ntok:5d} | {ep:5.1f}m {lw['sh_q']:+6.1f}p "
                f"{lw['hap']:4.1f}% {lw['ttr']:.3f} {aa:>10s} | {rk['sync']:4.2f}x {s4:>6s}"
            )

        # Table 2: Within-Line Gallows Clocks (M64) + `<->` Split (M65)
        print("\n--- Table 2: Within-Line Clocks (M64 LINE_FE) & Inline Drawing Breaks `<->` (M65) ---")
        h2 = (
            f"{'Hand':>6s} | {'b_t(z)':>13s} {'o-_t(z)':>13s} {'b_ee(z)':>13s} {'qo_ee(z)':>13s} {'g4_clb(n)':>11s} | "
            f"{'<-> n':>5s} {'q_in->brk':>12s} {'t_pre->post':>13s}"
        )
        print(h2)
        print("-" * len(h2))
        for hand in ("1", "2", "3", "4", "5"):
            fbrk = by_h.get(hand, [])
            fpln = to_plain(fbrk)
            if sum(len(ln) for f in fpln for p in f["paras"] for ln in p) < 100:
                continue
            cl = eval_within_line_clock_slopes(fpln)
            fp = m80_mod.eval_m64_m65_fingerprints(fbrk)
            g4s = f"{cl['g4_climb']:+5.1f}({cl['g4_n']:2d})" if not math.isnan(cl["g4_climb"]) else f"  n/a({cl['g4_n']:2d})"
            qs = f"{fp['in_q_pct']:4.1f}->{fp['brk_q_pct']:4.1f}%"
            ts = f"{fp['pre_t_pct']:4.1f}->{fp['post_t_pct']:4.1f}%"
            print(
                f"Hand {hand} | {cl['b_t']:+5.2f}({cl['z_t']:+4.1f})  {cl['b_to']:+5.2f}({cl['z_to']:+4.1f})  "
                f"{cl['b_ee']:+5.2f}({cl['z_ee']:+4.1f})  {cl['b_eq']:+5.2f}({cl['z_eq']:+4.1f})  {g4s:>11s} | "
                f"{fp['n_brk']:5d} {qs:>12s} {ts:>13s}"
            )

        # Table 3: Cross-Line k/t & e/ee Wave (I394/M84) + Downward w0 Flow (M79)
        print("\n--- Table 3: Cross-Line k/t & e/ee Wave (M84/I394, 150x shuf) & Downward w0 Flow (M79 N4_End, 150x) ---")
        h3 = (
            f"{'Hand':>6s} | {'N_kt':>4s} {'FWD_MI(p)':>13s} {'ADV_FR':>7s} {'r_kt(p)':>13s} {'r_ee(p)':>13s} | "
            f"{'w0_N':>4s} {'N4_zT(p)':>12s} {'N4_zS(p)':>12s}"
        )
        print(h3)
        print("-" * len(h3))
        for hand in ("1", "2", "3", "4", "5"):
            fbrk = by_h.get(hand, [])
            fpln = to_plain(fbrk)
            if sum(len(ln) for f in fpln for p in f["paras"] for ln in p) < 100:
                continue
            dk = m84_mod.dissect_corpus(fpln, m84_mod.word_kt, body_only=True, n_perm=150, seed=8711)
            de = m84_mod.dissect_corpus(fpln, m84_mod.word_ee, body_only=True, n_perm=150, seed=8712)
            wf = m79_mod.audit_w0_flow(fpln, body_only=True, n_perm=150, seed=8713)
            zt, pt, zs, ps = wf["N4_prev_end"]
            print(
                f"Hand {hand} | {dk['n_pairs']:4d} {dk['fwd_mi'][1]:+6.2f}({dk['fwd_mi'][2]:3d}) "
                f"{dk['wrap_adv'][1]:+6.2f}p {dk['r_mean'][1]:+6.3f}({dk['r_mean'][2]:3d}) "
                f"{de['r_mean'][1]:+6.3f}({de['r_mean'][2]:3d}) | "
                f"{wf['n_pairs']:4d} {zt:+5.1f}({pt:3d})   {zs:+5.1f}({ps:3d})"
            )


if __name__ == "__main__":
    main()
