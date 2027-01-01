#!/usr/bin/env python3
"""
Direct physical map of all proven 2D Currier B axes onto the rings (`R1, R3, R4`),
180-deg `R2` halves (`f`-half `Q0+Q1` vs `p`-half `Q2+Q3`), and circular angles of `f57v`
(`data/f57v_wheel.json`):
  1. Reversible `wheel_vm` card (200/200 RT) + calibrated plants (`PLANT_HALF_SPLIT`,
     `PLANT_RAYLEIGH_ARC`, `PLANT_RING_SPEC`) on `f57v`'s exact item angles.
  2. Test A — `R2` 180-deg half split (`Q0+Q1` [f-half: 308.55..135.2 deg] vs `Q2+Q3`
     [p-half: 135.2..308.55 deg]) across 13 features (`has_sh`, `has_ch`, `has_ee`, `has_k`,
     `has_t`, `has_pf`, `end_y`, `end_ol`, `end_al`, `end_ar`, `end_am`, `is_word`,
     `unwritten_in_b`, `start_s`, `start_od`) via 5000x within-ring permutations.
  3. Test B — Free-angle circular Rayleigh clustering (`R1_bar` unimodal & `R2_bar` 180-deg
     bimodal/diametric pairs) on `R1`, `R3`, `R4`, and `ALL` via 5000x exact position perms.
  4. Test C — Ring specialization (`R1` vs `R3` vs `R4`) across the same features via
     5000x cross-ring permutations (chi2/range statistic).
  5. Complete item dump by ring and quadrant so every concrete anomaly on `f57v` is visible.

Run from lab root:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-29_lab_f57v_2d_axes_map/machine.py
"""

from __future__ import annotations

import collections
import json
import math
import random
import sys
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB_ROOT) not in sys.path:
    sys.path.insert(0, str(LAB_ROOT))

import wheel_vm


def build_card() -> wheel_vm.OperationCard:
    w_f = ("rkedam", "okees")
    w_p = ("daram", "qokar")

    def step(wh: wheel_vm.PhysicalWheel, st: wheel_vm.WheelState, inp: int) -> tuple[str, wheel_vm.WheelState]:
        nm = 1 - st.mode
        w = w_f[inp] if st.mode == 0 else w_p[inp]
        return w, wheel_vm.WheelState(place=inp, mode=nm)

    return wheel_vm.OperationCard(
        id="f57v-2d-axes-map",
        description="Reversible 2-half card mapping f57v physical rings and 180-deg f/p halves.",
        n_inputs=2,
        step=step,
        max_steps_per_word=1,
    )


def in_arc(deg: float, start: float, end: float) -> bool:
    d = deg % 360.0
    s = start % 360.0
    e = end % 360.0
    if s <= e:
        return s <= d < e
    return d >= s or d < e


def quadrant_of(deg: float, qdeg: list[float]) -> int:
    for q in range(4):
        if in_arc(deg, qdeg[q], qdeg[(q + 1) % 4]):
            return q
    return 0


def item_feats(it: dict) -> dict[str, int]:
    t = it["text"]
    is_w = 1 if it["kind"] == "word" else 0
    return {
        "is_word": is_w,
        "unwritten": 1 if it.get("unwritten_in_b") else 0,
        "has_sh": 1 if "sh" in t else 0,
        "has_ch": 1 if "ch" in t else 0,
        "has_ee": 1 if "ee" in t else 0,
        "has_k": 1 if "k" in t else 0,
        "has_t": 1 if "t" in t else 0,
        "has_pf": 1 if ("p" in t or "f" in t) else 0,
        "end_y": 1 if t.endswith("y") else 0,
        "end_ol": 1 if t.endswith("ol") else 0,
        "end_al": 1 if t.endswith("al") else 0,
        "end_ar": 1 if t.endswith("ar") else 0,
        "end_am": 1 if t.endswith("am") else 0,
        "start_s": 1 if (t.startswith("s") and not t.startswith("sh")) else 0,
        "start_od": 1 if t.startswith(("o", "d")) else 0,
        "len_ge4": 1 if len(t) >= 4 else 0,
    }


FEATS = [
    "is_word", "unwritten", "len_ge4",
    "has_sh", "has_ch", "has_ee", "has_k", "has_t", "has_pf",
    "end_y", "end_ol", "end_al", "end_ar", "end_am",
    "start_s", "start_od",
]


def load_wheel_items() -> tuple[list[float], list[dict]]:
    data = json.loads((LAB_ROOT / "data" / "f57v_wheel.json").read_text())
    qdeg = [float(x) for x in data["quarters_deg"]]
    items = []
    for rk in ("1", "3", "4"):
        for it in data["rings"][rk]:
            txt = it["text"]
            if "@" in txt or txt in ("v", "vs", "vo"):
                continue
            mid = float(it["mid"])
            q = quadrant_of(mid, qdeg)
            half = 0 if q in (0, 1) else 1  # 0 = R2 f-half (Q0/Q1), 1 = R2 p-half (Q2/Q3)
            items.append({
                "ring": rk,
                "place": it["place"],
                "text": txt,
                "kind": it["kind"],
                "mid": mid,
                "rad": math.radians(mid),
                "q": q,
                "half": half,
                "feats": item_feats(it),
            })
    return qdeg, items


def rayleigh_r(rads: list[float], vals: list[int], harmonic: int = 1) -> tuple[float, float]:
    n1 = sum(vals)
    if n1 == 0:
        return 0.0, 0.0
    cx = sum(math.cos(harmonic * r) for r, v in zip(rads, vals) if v) / n1
    sy = sum(math.sin(harmonic * r) for r, v in zip(rads, vals) if v) / n1
    R = math.hypot(cx, sy)
    ang = (math.degrees(math.atan2(sy, cx)) / harmonic) % (360.0 / harmonic)
    return R, ang


def make_plant(items: list[dict], mode: str, seed: int = 42) -> list[dict]:
    rng = random.Random(seed)
    out = []
    for it in items:
        f = dict(it["feats"])
        if mode == "PLANT_HALF_SPLIT":
            # Force has_ee into f-half (0) and end_y into p-half (1)
            f["has_ee"] = 1 if (it["half"] == 0 and rng.random() < 0.65) else (1 if rng.random() < 0.05 else 0)
            f["end_y"] = 1 if (it["half"] == 1 and rng.random() < 0.65) else (1 if rng.random() < 0.05 else 0)
        elif mode == "PLANT_RING_SPEC":
            f["end_y"] = 1 if (it["ring"] == "1" and rng.random() < 0.70) else (1 if rng.random() < 0.08 else 0)
            f["has_ee"] = 1 if (it["ring"] == "3" and rng.random() < 0.70) else (1 if rng.random() < 0.08 else 0)
        out.append({**it, "feats": f})
    return out


def run_tests(label: str, items: list[dict], n_perm: int = 5000, seed: int = 17, only_feats: list[str] | None = None) -> None:
    rng = random.Random(seed)
    flist = only_feats or FEATS
    print("\n=== %s (items=%d: R1=%d R3=%d R4=%d) ===" % (
        label, len(items),
        sum(1 for x in items if x["ring"] == "1"),
        sum(1 for x in items if x["ring"] == "3"),
        sum(1 for x in items if x["ring"] == "4"),
    ))

    # A. 180-deg f-half (Q0+Q1) vs p-half (Q2+Q3) within-ring perm
    print("  [A. R2 180-deg f-HALF(Q0+Q1) vs p-HALF(Q2+Q3), %dx within-ring perm]:" % n_perm)
    by_r = {rk: [x for x in items if x["ring"] == rk] for rk in ("1", "3", "4")}
    for fk in flist:
        tot1 = sum(x["feats"][fk] for x in items)
        if tot1 < 2 or tot1 > len(items) - 2:
            continue
        f_cnt = sum(x["feats"][fk] for x in items if x["half"] == 0)
        p_cnt = sum(x["feats"][fk] for x in items if x["half"] == 1)
        nf = sum(1 for x in items if x["half"] == 0)
        np_ = sum(1 for x in items if x["half"] == 1)
        obs = (f_cnt / nf) - (p_cnt / np_)

        # Within-ring perm preserves ring counts!
        r_vals = {rk: [x["feats"][fk] for x in by_r[rk]] for rk in ("1", "3", "4")}
        r_half = {rk: [x["half"] for x in by_r[rk]] for rk in ("1", "3", "4")}
        hi = lo = 0
        for _ in range(n_perm):
            fc = pc = 0
            for rk in ("1", "3", "4"):
                vs = r_vals[rk]
                rng.shuffle(vs)
                for h, v in zip(r_half[rk], vs):
                    if v:
                        if h == 0:
                            fc += 1
                        else:
                            pc += 1
            sc = (fc / nf) - (pc / np_)
            if sc >= obs - 1e-12:
                hi += 1
            if sc <= obs + 1e-12:
                lo += 1
        p2 = 2 * min(hi, lo)
        flag = " <-- SIG" if p2 <= int(0.02 * n_perm) else (" <-- hint" if p2 <= int(0.06 * n_perm) else "")
        print("    %-10s: f-half=%2d/%2d (%.2f) vs p-half=%2d/%2d (%.2f) | diff=%+.3f | p_2s=%4d/%d%s" % (
            fk, f_cnt, nf, f_cnt / nf, p_cnt, np_, p_cnt / np_, obs, min(n_perm, p2), n_perm, flag
        ))

    # B. Circular Rayleigh R1 (unimodal) & R2 (180-deg opposite pair) on ALL (within-ring perm) and R1-only
    print("  [B. FREE-ANGLE CIRCULAR RAYLEIGH R1 (unimodal) & R2 (180-deg pairs), %dx within-ring perm]:" % n_perm)
    for fk in flist:
        tot1 = sum(x["feats"][fk] for x in items)
        if tot1 < 2 or tot1 > len(items) - 2:
            continue
        rads = [x["rad"] for x in items]
        vals = [x["feats"][fk] for x in items]
        obs_r1, ang1 = rayleigh_r(rads, vals, harmonic=1)
        obs_r2, ang2 = rayleigh_r(rads, vals, harmonic=2)

        r_rads = {rk: [x["rad"] for x in by_r[rk]] for rk in ("1", "3", "4")}
        r_vals = {rk: [x["feats"][fk] for x in by_r[rk]] for rk in ("1", "3", "4")}
        p1 = p2 = 0
        for _ in range(n_perm):
            cx1 = sy1 = cx2 = sy2 = 0.0
            for rk in ("1", "3", "4"):
                vs = r_vals[rk]
                rng.shuffle(vs)
                for rd, v in zip(r_rads[rk], vs):
                    if v:
                        cx1 += math.cos(rd)
                        sy1 += math.sin(rd)
                        cx2 += math.cos(2.0 * rd)
                        sy2 += math.sin(2.0 * rd)
            sr1 = math.hypot(cx1, sy1) / tot1
            sr2 = math.hypot(cx2, sy2) / tot1
            if sr1 >= obs_r1 - 1e-12:
                p1 += 1
            if sr2 >= obs_r2 - 1e-12:
                p2 += 1
        fl1 = " <-- SIG_R1" if p1 <= int(0.01 * n_perm) else (" <-- hint" if p1 <= int(0.05 * n_perm) else "")
        fl2 = " <-- SIG_180" if p2 <= int(0.01 * n_perm) else (" <-- hint180" if p2 <= int(0.05 * n_perm) else "")
        print("    %-10s (n=%2d): R1=%.3f @%5.1fd (p=%4d) | R2_180=%.3f @%5.1fd (p=%4d)%s%s" % (
            fk, tot1, obs_r1, ang1, p1, obs_r2, ang2, p2, fl1, fl2
        ))

    # C. Ring specialization (R1 vs R3 vs R4) across all items (and WORDS-ONLY)
    for scope, sub in (("ALL ITEMS", items), ("WORDS ONLY", [x for x in items if x["kind"] == "word"])):
        print("  [C. RING SPECIALIZATION R1 vs R3 vs R4 (%s, n=%d), %dx cross-ring perm]:" % (scope, len(sub), n_perm))
        r_idx = [x["ring"] for x in sub]
        nr = {rk: sum(1 for r in r_idx if r == rk) for rk in ("1", "3", "4")}
        if min(nr.values()) == 0:
            continue
        for fk in flist:
            if scope == "WORDS ONLY" and fk == "is_word":
                continue
            vals = [x["feats"][fk] for x in sub]
            tot1 = sum(vals)
            if tot1 < 3 or tot1 > len(sub) - 3:
                continue

            def chi2_stat(vs: list[int]) -> tuple[float, dict[str, int]]:
                c = {"1": 0, "3": 0, "4": 0}
                for r, v in zip(r_idx, vs):
                    if v:
                        c[r] += 1
                p0 = tot1 / len(sub)
                st = sum(((c[rk] - nr[rk] * p0) ** 2) / max(1e-9, nr[rk] * p0 * (1.0 - p0)) for rk in ("1", "3", "4"))
                return st, c

            obs_c2, obs_c = chi2_stat(vals)
            work = list(vals)
            p_hi = 0
            for _ in range(n_perm):
                rng.shuffle(work)
                st, _ = chi2_stat(work)
                if st >= obs_c2 - 1e-12:
                    p_hi += 1
            flag = " <-- SIG" if p_hi <= int(0.01 * n_perm) else (" <-- hint" if p_hi <= int(0.05 * n_perm) else "")
            if p_hi <= int(0.15 * n_perm) or only_feats is not None or fk in ("is_word", "unwritten", "len_ge4", "has_sh", "has_ch", "has_ee", "end_y", "end_ar", "end_al"):
                print("    %-10s: R1=%2d/%2d(%.2f) R3=%2d/%2d(%.2f) R4=%2d/%2d(%.2f) | chi2=%5.2f p=%4d/%d%s" % (
                    fk,
                    obs_c["1"], nr["1"], obs_c["1"] / nr["1"],
                    obs_c["3"], nr["3"], obs_c["3"] / nr["3"],
                    obs_c["4"], nr["4"], obs_c["4"] / nr["4"],
                    obs_c2, p_hi, n_perm, flag,
                ))


def dump_f57v_map(qdeg: list[float], items: list[dict]) -> None:
    print("\n=== 4. CONCRETE ANATOMY OF f57v RINGS BY QUADRANT (Q0/Q1=f-half, Q2/Q3=p-half) ===")
    print("  quarters_deg: Q0=%.1f..%.1f | Q1=%.1f..%.1f | Q2=%.1f..%.1f | Q3=%.1f..%.1f" % (
        qdeg[0], qdeg[1], qdeg[1], qdeg[2], qdeg[2], qdeg[3], qdeg[3], qdeg[0]
    ))
    for rk in ("1", "3", "4"):
        print("  RING %s:" % rk)
        for q in range(4):
            sub = [x for x in items if x["ring"] == rk and x["q"] == q]
            txts = " ".join(f"{x['text']}({x['mid']:.0f})" for x in sub)
            htag = "f" if q < 2 else "p"
            print("    Q%d(%s) [%2d]: %s" % (q, htag, len(sub), txts))


def main() -> None:
    print("=== 1. REVERSIBLE wheel_vm CARD CHECK ===")
    wh = wheel_vm.PhysicalWheel()
    card = build_card()
    vm = wheel_vm.WheelVM(wh, card)
    ok, nt = vm.verify_round_trip(
        [wheel_vm.WheelState(place=0, mode=0)], n_messages=200, words_per_msg=6, max_word_steps=1, seed=42
    )
    print("  card=%s: %d/%d unique RT" % (card.id, ok, nt))

    qdeg, items = load_wheel_items()

    print("\n=== 2. CALIBRATED PLANTS ON EXACT f57v GEOMETRY ===")
    run_tests("PLANT_HALF_SPLIT (ee in f-half, end_y in p-half)", make_plant(items, "PLANT_HALF_SPLIT", 11), n_perm=2000, only_feats=["has_ee", "end_y"])
    run_tests("PLANT_RING_SPEC (end_y in R1, ee in R3)", make_plant(items, "PLANT_RING_SPEC", 22), n_perm=2000, only_feats=["has_ee", "end_y"])

    print("\n=== 3. REAL PHYSICAL WHEEL f57v ===")
    run_tests("REAL f57v (R1+R3+R4, written items)", items, n_perm=5000)

    dump_f57v_map(qdeg, items)


if __name__ == "__main__":
    main()
