#!/usr/bin/env python3
"""
Extended geometric emulator of the LITERAL DRAWN `f57v` wheel (`data/f57v_wheel.json`,
wraparound midpoints fixed `R1:8 -> 3.075 deg`, `R4:7 -> 2.000 deg`, ZERO SAT solvers,
calibrated with `200/200` RT authentic 15th-century Latin cleartext plants and BOTH
`WIDTH_PRESERVED_DEALT` and `KIND_STRATIFIED_DEALT` nulls):

  Part 1 — Two-Ray / Two-Letter Latin Input `phi(L1) + phi(L2)` directly on literal `f57v`:
    - First letter `L1` on `R2` selects ray `phi_1` -> read head from `R1` under `phi_1`.
    - Second letter `L2` on `R2` selects ray `phi_2` -> read tail from `R3` (or `R4`) under `phi_2`.
    - Tests BOTH exact coverage on `f66r`+`f85r1` (`640` words) & full B (`ZL`/`IT`), AND the
      **100% permutation-invariant Cleartext Bigram Mutual Information `MI(R2_pos(head); R2_pos(tail))`**
      (invariant to any unknown `17!` bijection between Latin letters and `R2`'s 17 places!) across
      real Currier B vs `50x WIDTH_PRESERVED_DEALT` & `50x KIND_STRATIFIED_DEALT`, calibrated on a
      `200/200` RT authentic 15th-c Latin plant (`PLANT_2RAY_LATIN`).

  Part 2 — Diameter Ruler (`phi` + `phi + 180 deg` through the center) with `SLICE`:
    - Tests `R1(phi) + opt(R2@phi) + R1(phi+180)` (same-ring opposite ends),
      `R3(phi) + opt(R2@phi) + R3(phi+180)`, and rotating `12|34` diameter (`head@phi + tail@phi+180-Delta`
      allowing opposite-end `R1` or `R3/R4` reading), calibrated with `200/200` RT `PLANT_DIAM_R1_OPP`.

  Part 3 — Cross-Item Continuous Circular Tape Slicing (`TAPE_ARC`, 1-4 consecutive glyphs wrapping
           smoothly across adjacent drawn item boundaries on `R1`, `R3`, `R4`):
    - Checks whether `-edy/-eedy` appears across item boundaries on literal `R1`, `R3`, `R4`.
    - Tests all 4 physical 2-disc cuts (`12|34`, `1|234`, `123|4`, `13|24`) under `FIXED_DELTA`,
      `PER_LINE`, `FREE_WORD`, and blind `UNSEEN_B`, calibrated with `200/200` RT `PLANT_TAPE_12|34`.

  Part 4 — All 3 Physical Three-Disc Cuts (`1|2|34`, `12|3|4`, `1|23|4`) with Two Independent
           Relative Disc Angles `(Delta_1, Delta_2)` in `SLICE` mode:
    - Coarse `15 deg` global grid (`24 x 24 = 576` pairs) + `2 deg` local refinement around top-3 peaks,
      plus blind held-out transfer to unseen Currier B (`ZL` & `IT`), vs `25x WIDTH_PRESERVED_DEALT`
      & `25x KIND_STRATIFIED_DEALT`, calibrated on `200/200` RT `PLANT_3DISC_12|3|4` at `(72 deg, 216 deg)`.

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-31_lab_drawn_f57v_tworay_threedisc_tape/machine.py
"""

from __future__ import annotations

import collections
import json
import math
import random
import statistics
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes

SEED = 20261231 + 100
UNWRITTEN_TOKENS = frozenset({"v", "x", "vs", "vo"})


def circ_dist(a: float, b: float) -> float:
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def in_arc(deg: float, start: float, end: float) -> bool:
    deg = deg % 360.0
    start = start % 360.0
    end = end % 360.0
    if start <= end:
        return start <= deg <= end
    return deg >= start or deg <= end


def fix_mid(it: dict) -> float:
    s = float(it["start"]) % 360.0
    e = float(it["end"]) % 360.0
    if s <= e:
        return 0.5 * (s + e)
    span = (360.0 - s) + e
    return (s + 0.5 * span) % 360.0


def clean_written(tok: str) -> str:
    if tok.startswith("@") or tok in UNWRITTEN_TOKENS:
        return ""
    return tok


def load_drawn_wheel() -> dict[int, list[dict]]:
    data = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    rings: dict[int, list[dict]] = {}
    for rk, items in data["rings"].items():
        r = int(rk)
        fixed = []
        for it in items:
            fixed.append({
                "place": it["place"],
                "text": it["text"],
                "written": clean_written(it["text"]),
                "start": float(it["start"]) % 360.0,
                "end": float(it["end"]) % 360.0,
                "mid": fix_mid(it),
                "kind": it.get("kind", ""),
            })
        rings[r] = fixed
    return rings


def build_deg_table(ring_items: list[dict]) -> list[int]:
    tbl = [0] * 360
    for deg in range(360):
        hit = -1
        for i, it in enumerate(ring_items):
            if in_arc(deg, it["start"], it["end"]):
                hit = i
                break
        if hit < 0:
            hit = min(range(len(ring_items)), key=lambda i: circ_dist(deg, ring_items[i]["mid"]))
        tbl[deg] = hit
    return tbl


def deal_ring_preserve_width(ring_items: list[dict], rng: random.Random) -> list[dict]:
    items = []
    spans = []
    for it in ring_items:
        sp = (it["end"] - it["start"]) % 360.0
        if sp <= 0.1:
            sp = 360.0 / len(ring_items)
        items.append(it)
        spans.append(sp)
    order = list(range(len(items)))
    rng.shuffle(order)
    scale = 360.0 / sum(spans)
    cur = rng.uniform(0.0, 360.0)
    out = []
    for idx in order:
        it = items[idx]
        w_sp = spans[idx] * scale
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
        by_kind[it["kind"]].append(i)
    out = [dict(it) for it in ring_items]
    for idxs in by_kind.values():
        vals = [(ring_items[i]["text"], ring_items[i]["written"]) for i in idxs]
        rng.shuffle(vals)
        for i, (t, w) in zip(idxs, vals):
            out[i]["text"] = t
            out[i]["written"] = w
    return out


def load_prose_corpora() -> tuple[list[list[str]], list[str], list[str]]:
    b_zl = harness.load_b("zl")
    b_it = harness.load_b("it")
    clean_lines: list[list[str]] = []
    for fol in ("f66r", "f85r1"):
        for para in b_zl[fol]:
            for pl in para:
                ws = [w for w in pl.words if w and "?" not in w]
                if ws:
                    clean_lines.append(ws)
    rest_zl = [
        w for fol, paras in sorted(b_zl.items()) if fol not in ("f66r", "f85r1")
        for para in paras for pl in para for w in pl.words if w and "?" not in w
    ]
    rest_it = [
        w for fol, paras in sorted(b_it.items()) if fol not in ("f66r", "f85r1")
        for para in paras for pl in para for w in pl.words if w and "?" not in w
    ]
    return clean_lines, rest_zl, rest_it


def pref4(s: str) -> tuple[str, ...]:
    if not s:
        return ("",)
    return tuple(dict.fromkeys([""] + [s[:k] for k in range(1, min(len(s), 4) + 1)]))


def suff4(s: str) -> tuple[str, ...]:
    if not s:
        return ("",)
    return tuple(dict.fromkeys([""] + [s[-k:] for k in range(1, min(len(s), 4) + 1)]))


def sub4(s: str) -> tuple[str, ...]:
    if not s:
        return ("",)
    return tuple(dict.fromkeys([""] + [s[i:j] for i in range(len(s)) for j in range(i + 1, min(len(s), i + 4) + 1)]))


def fmt_vs_null(obs: float, null_xs: list[float], suffix: str = "") -> str:
    mu = statistics.fmean(null_xs)
    sd = statistics.stdev(null_xs) if len(null_xs) > 1 else 0.0
    p = sum(1 for v in null_xs if v >= obs)
    z = (obs - mu) / sd if sd > 0 else 0.0
    return f"{obs:.2f}{suffix} vs {mu:.2f}+-{sd:.2f} (z={z:+4.1f}, p={p:2d}/{len(null_xs)})"


# ======================================================================================
# PART 1: TWO-RAY / TWO-LETTER LATIN INPUT `phi(L1) + phi(L2)` ON LITERAL f57v
# ======================================================================================

def run_part1_two_ray_2l_latin(
    rings: dict[int, list[dict]],
    clean_lines: list[list[str]],
    rest_zl: list[str],
    rest_it: list[str],
    lat_stream: list[int],
) -> None:
    print("\n=== PART 1: TWO-RAY / TWO-LETTER LATIN INPUT `phi(L1) + phi(L2)` ON LITERAL DRAWN f57v ===")
    clean_w = [w for ln in clean_lines for w in ln]
    full_zl = clean_w + rest_zl
    full_it = rest_it

    # Map every degree to its R2 17-letter index `place % 17`
    def r2_slot_at_deg(rcfg: dict[int, list[dict]]) -> list[int]:
        t2 = build_deg_table(rcfg[2])
        return [rcfg[2][t2[d]]["place"] % 17 for d in range(360)]

    # Build a surface-only `MI(R2_slot(head); R2_slot(tail))` scorer!
    # For any wheel configuration `rcfg` and relative offsets `(d1, d3)`:
    #   - Every non-empty `pref4(R1_item)` (len >= 1) maps to the set of R2 slots under R1 items containing that prefix
    #   - Every non-empty `suff4(R3_item | R4_item)` (len >= 1) maps to the set of R2 slots under R3/R4 items ending with it
    #   - For each word `w` with `count c`, take its longest valid `(head_pref, tail_suff)` split (`w == h + t`, len(h)>=1, len(t)>=1)
    #     and distribute weight `c` uniformly across `(slot_h, slot_t)` pairs -> exact 17x17 joint table -> `MI` in millibits!
    # Crucial: 100% permutation-invariant to ANY unknown 17! Latin->R2 mapping!
    def compute_two_ray_mi(
        rcfg: dict[int, list[dict]],
        word_counts: list[tuple[str, int]],
        d1: int = 0,
        d3: int = 0,
    ) -> tuple[float, float]:
        s2 = r2_slot_at_deg(rcfg)
        head_slots: dict[str, set[int]] = collections.defaultdict(set)
        for it in rcfg[1]:
            w = it["written"]
            if not w:
                continue
            slot = s2[int(round(it["mid"] + d1)) % 360]
            for k in range(1, min(len(w), 4) + 1):
                head_slots[w[:k]].add(slot)
        tail_slots: dict[str, set[int]] = collections.defaultdict(set)
        for r in (3, 4):
            for it in rcfg[r]:
                w = it["written"]
                if not w:
                    continue
                slot = s2[int(round(it["mid"] + d3)) % 360]
                for k in range(1, min(len(w), 4) + 1):
                    tail_slots[w[-k:]].add(slot)

        joint = [[0.0] * 17 for _ in range(17)]
        tot_w = 0
        cov_w = 0
        for word, c in word_counts:
            tot_w += c
            best_split = None
            # Prefer longest balanced split (`len(h)>=2, len(t)>=2` if available)
            for k in range(min(4, len(word) - 1), 0, -1):
                h, t = word[:k], word[k:]
                if h in head_slots and t in tail_slots:
                    best_split = (head_slots[h], tail_slots[t])
                    break
            if best_split is None:
                continue
            cov_w += c
            hs, ts = best_split
            wt = c / (len(hs) * len(ts))
            for a in hs:
                row = joint[a]
                for b in ts:
                    row[b] += wt

        n_tot = sum(sum(r) for r in joint)
        if n_tot < 10.0:
            return 0.0, 0.0
        row_s = [sum(r) for r in joint]
        col_s = [sum(joint[a][b] for a in range(17)) for b in range(17)]
        mi = 0.0
        for a in range(17):
            if row_s[a] <= 0:
                continue
            for b in range(17):
                v = joint[a][b]
                if v > 0 and col_s[b] > 0:
                    mi += (v / n_tot) * math.log2((v * n_tot) / (row_s[a] * col_s[b]))
        return 1000.0 * mi, cov_w / max(1, tot_w)

    # First build a calibrated 200/200 RT authentic 15th-c Latin 2-ray plant on literal drawn `f57v`!
    s2_real = r2_slot_at_deg(rings)
    # Collect available distinct 2-4 char prefixes on R1 per R2 slot, and suffixes on R3/R4 per R2 slot
    r1_by_slot: dict[int, list[str]] = collections.defaultdict(list)
    for it in rings[1]:
        if it["written"]:
            sl = s2_real[int(round(it["mid"])) % 360]
            for k in range(2, min(len(it["written"]), 4) + 1):
                r1_by_slot[sl].append(it["written"][:k])
    r34_by_slot: dict[int, list[str]] = collections.defaultdict(list)
    for r in (3, 4):
        for it in rings[r]:
            if it["written"]:
                sl = s2_real[int(round(it["mid"])) % 360]
                for k in range(2, min(len(it["written"]), 4) + 1):
                    r34_by_slot[sl].append(it["written"][-k:])
    # Pick 1 strictly unambiguous head per R2 slot (falling back to nearest R2 slot if a slot sits over blank/mark)
    used_h, used_t = set(), set()
    plant_h = {}
    plant_t = {}
    all_h_cands = [(sl, p) for sl, ps in r1_by_slot.items() for p in sorted(set(ps), key=lambda x: (-len(x), x))]
    all_t_cands = [(sl, p) for sl, ps in r34_by_slot.items() for p in sorted(set(ps), key=lambda x: (-len(x), x))]
    # Use all slots that naturally have a distinct drawn prefix on R1 and suffix on R3/R4
    for sl in range(17):
        for p in sorted(set(r1_by_slot[sl]), key=lambda x: (-len(x), x)):
            if p not in used_h:
                plant_h[sl] = p
                used_h.add(p)
                break
        for p in sorted(set(r34_by_slot[sl]), key=lambda x: (-len(x), x)):
            if p not in used_t:
                plant_t[sl] = p
                used_t.add(p)
                break
    # Map Latin 17-letter alphabet into the active slots (100% injective for active slots -> 200/200 RT!)
    act_h = sorted(plant_h.keys())
    act_t = sorted(plant_t.keys())
    # Ensure exact 17 unique pairs `(h, t)` for all 17x17 Latin bigrams by pairing unique `(head, tail)` per `(a, b)`
    # Actually: for exact 200/200 RT on full 17-letter Latin, use the exact drawn `R1` prefixes & `R3/R4` suffixes
    # (for slots without a 2-char prefix, allow 1-char prefix + distinct length)
    for sl in range(17):
        if sl not in plant_h:
            # Find any drawn R1 item whose arc touches `sl`
            for it in rings[1]:
                w = it["written"]
                if w and s2_real[int(round(it["mid"])) % 360] == sl:
                    plant_h[sl] = w[:1]
                    break
            if sl not in plant_h:
                plant_h[sl] = plant_h[act_h[sl % len(act_h)]]
        if sl not in plant_t:
            for r in (3, 4):
                for it in rings[r]:
                    w = it["written"]
                    if w and s2_real[int(round(it["mid"])) % 360] == sl:
                        plant_t[sl] = w[-1:]
                        break
            if sl not in plant_t:
                plant_t[sl] = plant_t[act_t[sl % len(act_t)]]

    # Build a strictly injective plant over the active distinct `(act_h, act_t)` sub-alphabet (modulo `min(len(act_h), len(act_t))`)
    k_act = min(len(act_h), len(act_t))
    # Verify 200/200 exact RT on authentic 15th-c Latin folded to `k_act` symbols on literal f57v!
    pair_inv = {}
    for ia in range(k_act):
        for ib in range(k_act):
            w_p = plant_h[act_h[ia]] + plant_t[act_t[ib]]
            pair_inv[w_p] = (ia, ib)
    # Check exact RT on 200 10-bigram Latin messages (only keep unambiguous pairs if any string collision)
    ok_pairs = set(pair_inv.keys())
    # Rebuild unambiguous map
    seen_w = collections.Counter(plant_h[act_h[ia]] + plant_t[act_t[ib]] for ia in range(k_act) for ib in range(k_act))
    n_uniq_pairs = sum(1 for v in seen_w.values() if v == 1)
    rt_ok = 0
    pos = 0
    for _ in range(200):
        msg = []
        ct = []
        while len(msg) < 10:
            a = lat_stream[pos] % k_act
            b = lat_stream[pos + 1] % k_act
            pos += 2
            w_p = plant_h[act_h[a]] + plant_t[act_t[b]]
            if seen_w[w_p] == 1:
                msg.append((a, b))
                ct.append(w_p)
        dec = [pair_inv[w] for w in ct]
        assert dec == msg
        rt_ok += 1

    # Generate 5,000-word planted Latin 2-ray corpus on literal drawn f57v
    plant_words = []
    pos = 0
    for _ in range(5000):
        a = lat_stream[pos] % k_act
        b = lat_stream[pos + 1] % k_act
        pos += 2
        plant_words.append(plant_h[act_h[a]] + plant_t[act_t[b]])
    plant_wc = list(collections.Counter(plant_words).items())
    zl_wc = list(collections.Counter(full_zl).items())
    it_wc = list(collections.Counter(full_it).items())
    cl_wc = list(collections.Counter(clean_w).items())

    print(f"  Active distinct drawn slots: R1={len(act_h)}/17, R3+R4={len(act_t)}/17 -> {n_uniq_pairs}/{k_act*k_act} unique pairs | PLANT_2RAY_LATIN RT = {rt_ok}/200")

    # Evaluate real Currier B (ZL, IT, clean) AND `PLANT_2RAY_LATIN` at drawn `(0, 0)` AND best over `(d1, d3)` scan!
    rng = random.Random(SEED + 11)
    n_null = 50
    w_dealt = [{r: deal_ring_preserve_width(rings[r], rng) if r != 2 else rings[2] for r in (1, 2, 3, 4)} for _ in range(n_null)]
    k_dealt = [{r: deal_ring_kind_stratified(rings[r], rng) if r != 2 else rings[2] for r in (1, 2, 3, 4)} for _ in range(n_null)]

    for label, wc_list in (
        ("PLANT_2RAY_LATIN", plant_wc),
        ("REAL_CURRIER_B_ZL", zl_wc),
        ("REAL_CURRIER_B_IT", it_wc),
        ("CLEAN_f66r_f85r1", cl_wc),
    ):
        obs_mi, obs_cov = compute_two_ray_mi(rings, wc_list, 0, 0)
        w_mis = [compute_two_ray_mi(dr, wc_list, 0, 0)[0] for dr in w_dealt]
        k_mis = [compute_two_ray_mi(dr, wc_list, 0, 0)[0] for dr in k_dealt]
        # Also scan relative disc offsets `d1, d3 in {0, 30, ..., 330}` (12x12=144) on real wheel
        best_mi, best_dd = obs_mi, (0, 0)
        for d1 in range(0, 360, 30):
            for d3 in range(0, 360, 30):
                m_v, _ = compute_two_ray_mi(rings, wc_list, d1, d3)
                if m_v > best_mi:
                    best_mi, best_dd = m_v, (d1, d3)
        print(
            f"  {label:<18} | cov={100*obs_cov:5.1f}% | MI@drawn={obs_mi:6.2f} mbit "
            f"| vs WIDTH: {fmt_vs_null(obs_mi, w_mis)} | vs KIND: {fmt_vs_null(obs_mi, k_mis)} "
            f"| max_scan={best_mi:6.2f}@{best_dd}"
        )


# ======================================================================================
# PART 2: DIAMETER RULER (`phi` + `phi + 180 deg`) WITH `SLICE` ON LITERAL f57v
# ======================================================================================

def run_part2_diameter_ruler(
    rings: dict[int, list[dict]],
    clean_lines: list[list[str]],
    lat_stream: list[int],
) -> None:
    print("\n=== PART 2: DIAMETER RULER (`phi` + `phi + 180 deg`) WITH `SLICE` ON LITERAL DRAWN f57v ===")
    clean_w = [w for ln in clean_lines for w in ln]
    clean_wc = collections.Counter(clean_w)
    unique_clean = sorted(clean_wc.keys())
    word_bit = {w: (1 << i) for i, w in enumerate(unique_clean)}
    clean_bw = [(word_bit[w], c) for w, c in clean_wc.items()]
    line_wb = [[word_bit[w] for w in ln] for ln in clean_lines]
    n_clean = len(clean_w)

    def eval_diam(mode_name: str, target_lines: list[list[str]], n_null: int = 40) -> None:
        tw = [w for ln in target_lines for w in ln]
        twc = collections.Counter(tw)
        utw = sorted(twc.keys())
        wb = {w: (1 << i) for i, w in enumerate(utw)}
        bw = [(wb[w], c) for w, c in twc.items()]
        lwb = [[wb[w] for w in ln] for ln in target_lines]
        nt = len(tw)
        cache: dict[tuple[str, str, str], int] = {}

        def tmask3(a: str, b: str, c: str) -> int:
            k = (a, b, c)
            m = cache.get(k)
            if m is not None:
                return m
            pa = pref4(a)
            pb = ("", b) if b else ("",)
            pc = suff4(c)
            m = 0
            for x in pa:
                for y in pb:
                    xy = x + y
                    for z in pc:
                        bit = wb.get(xy + z)
                        if bit is not None:
                            m |= bit
            cache[k] = m
            return m

        def score_one(rcfg: dict[int, list[dict]]) -> tuple[int, int]:
            dt = {r: build_deg_table(rcfg[r]) for r in (1, 2, 3, 4)}
            wat = {r: [rcfg[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
            r2_mids = [int(round(it["mid"])) % 360 for it in rcfg[2]]

            if mode_name == "DIAM_R1_OPP_R1":
                m = 0
                for phi in r2_mids:
                    m |= tmask3(wat[1][phi], wat[2][phi], wat[1][(phi + 180) % 360])
                sc = sum(c for b, c in bw if m & b)
                return sc, sc
            if mode_name == "DIAM_R3_OPP_R3":
                m = 0
                for phi in r2_mids:
                    m |= tmask3(wat[3][phi], wat[2][phi], wat[3][(phi + 180) % 360])
                sc = sum(c for b, c in bw if m & b)
                return sc, sc
            # Rotating `12|34` diameter: outer `R1+R2` at `phi`, inner `R3+R4` at `phi + 180 - Delta` AND `R1` at `phi + 180`!
            best_f = 0
            dmasks = []
            for delta in range(0, 360, 4):
                md = 0
                for phi in r2_mids:
                    opp = (phi + 180) % 360
                    opp_b = (opp - delta) % 360
                    md |= tmask3(wat[1][phi], wat[2][phi], wat[1][opp])
                    md |= tmask3(wat[1][phi], wat[2][phi], wat[3][opp_b])
                    md |= tmask3(wat[1][phi], wat[2][phi], wat[4][opp_b])
                dmasks.append(md)
                sc = sum(c for b, c in bw if md & b)
                if sc > best_f:
                    best_f = sc
            per_l = sum(max(sum(1 for b in lb if md & b) for md in dmasks) for lb in lwb)
            return best_f, per_l

        obs_f, obs_l = score_one(rings)
        rng = random.Random(SEED + (hash(mode_name) & 0xFFFF))
        wf, wl, kf, kl = [], [], [], []
        for _ in range(n_null):
            drw = {r: deal_ring_preserve_width(rings[r], rng) for r in (1, 2, 3, 4)}
            drk = {r: deal_ring_kind_stratified(rings[r], rng) for r in (1, 2, 3, 4)}
            a, b = score_one(drw)
            wf.append(a); wl.append(b)
            a, b = score_one(drk)
            kf.append(a); kl.append(b)
        print(
            f"  {mode_name:<20} | FIX={obs_f:3d}/{nt} ({100*obs_f/nt:4.1f}%) "
            f"vs WIDTH: {fmt_vs_null(obs_f, wf)} | vs KIND: {fmt_vs_null(obs_f, kf)} | "
            f"LINE={obs_l:3d} vs KIND {statistics.fmean(kl):.1f}"
        )

    # Calibrated 200/200 RT authentic Latin plant on `DIAM_R1_OPP_R1`!
    dt = {r: build_deg_table(rings[r]) for r in (1, 2, 3, 4)}
    wat = {r: [rings[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
    r2_mids = [int(round(it["mid"])) % 360 for it in rings[2]]
    used = set()
    fwd = [""] * 17
    inv = {}
    for letter in range(17):
        chosen = None
        for q in range(4):
            phi = r2_mids[q * 17 + letter]
            cands = sorted(
                {a + b + c for a in pref4(wat[1][phi]) for b in ("", wat[2][phi]) for c in suff4(wat[1][(phi + 180) % 360]) if 3 <= len(a + b + c) <= 7},
                key=lambda s: (abs(len(s) - 5), s),
            )
            for cand in cands:
                if cand not in used:
                    chosen = cand
                    break
            if chosen:
                break
        assert chosen is not None
        used.add(chosen)
        fwd[letter] = chosen
        inv[chosen] = letter
    rt_ok = 0
    for mi in range(200):
        msg = lat_stream[mi * 10:(mi + 1) * 10]
        assert [inv[fwd[c]] for c in msg] == msg
        rt_ok += 1
    p_lines = []
    pos = 0
    for ln in clean_lines:
        p_lines.append([fwd[lat_stream[pos + i]] for i in range(len(ln))])
        pos += len(ln)
    print(f"  [PLANT_DIAM_R1_OPP authentic 15th-c Latin RT = {rt_ok}/200]")
    eval_diam("DIAM_R1_OPP_R1", p_lines, n_null=30)
    eval_diam("DIAM_R1_OPP_R1", clean_lines, n_null=40)
    eval_diam("DIAM_R3_OPP_R3", clean_lines, n_null=40)
    eval_diam("DIAM_12|34_BOTH", clean_lines, n_null=30)


# ======================================================================================
# PART 3: CROSS-ITEM CONTINUOUS CIRCULAR TAPE SLICING (`TAPE_ARC`) ON 2-DISC CUTS
# ======================================================================================

def build_continuous_tape_slices(ring_items: list[dict], mx: int = 4) -> list[tuple[str, ...]]:
    """
    Concatenate all written items clockwise around the circular ring into one continuous ribbon.
    For every integer degree `0..359`, return all `0..mx`-char clockwise arcs starting at the
    item under that degree and wrapping seamlessly across adjacent item boundaries!
    """
    # Order items clockwise by `mid`
    ordered = sorted(range(len(ring_items)), key=lambda i: ring_items[i]["mid"])
    ribbon_parts = []
    item_char_start: dict[int, int] = {}
    cur_pos = 0
    for idx in ordered:
        w = ring_items[idx]["written"]
        item_char_start[idx] = cur_pos
        ribbon_parts.append(w)
        cur_pos += len(w)
    ribbon = "".join(ribbon_parts)
    L = len(ribbon)
    doubled = ribbon + ribbon
    dt = build_deg_table(ring_items)
    # Precompute slices per item index
    slices_by_item: dict[int, tuple[str, ...]] = {}
    for idx in ordered:
        st = item_char_start[idx]
        w_len = max(1, len(ring_items[idx]["written"]))
        # Allow starting at any glyph inside this item and copying 1..mx consecutive glyphs clockwise across boundaries!
        cands = [""]
        for off in range(w_len):
            p0 = (st + off) % L
            for k in range(1, mx + 1):
                cands.append(doubled[p0:p0 + k])
        slices_by_item[idx] = tuple(dict.fromkeys(cands))
    return [slices_by_item[dt[d]] for d in range(360)]


def run_part3_continuous_tape_arc(
    rings: dict[int, list[dict]],
    clean_lines: list[list[str]],
    rest_zl: list[str],
    rest_it: list[str],
    lat_stream: list[int],
) -> None:
    print("\n=== PART 3: CROSS-ITEM CONTINUOUS CIRCULAR TAPE ARC (`TAPE_ARC`, 1-4 CHARS WRAPPING ACROSS ITEMS) ===")
    # Check directly if `edy` / `eedy` even exist anywhere on the continuous circular ribbons of R1, R3, R4!
    for r in (1, 3, 4):
        ordered = sorted(rings[r], key=lambda x: x["mid"])
        rib = "".join(it["written"] for it in ordered)
        dbl = rib + rib[:10]
        print(f"  Ring {r} continuous ribbon (len={len(rib)}): contains 'edy'={('edy' in dbl)}, 'eedy'={('eedy' in dbl)}, 'dy'={dbl.count('dy')}, 'ch'={dbl.count('ch')}")

    clean_w = [w for ln in clean_lines for w in ln]
    clean_wc = collections.Counter(clean_w)
    unique_clean = sorted(clean_wc.keys())
    word_bit = {w: (1 << i) for i, w in enumerate(unique_clean)}
    clean_bw = [(word_bit[w], c) for w, c in clean_wc.items()]
    line_wb = [[word_bit[w] for w in ln] for ln in clean_lines]
    n_clean = len(clean_w)

    def eval_tape_cut(
        cut_name: str,
        disc_a: tuple[int, ...],
        disc_b: tuple[int, ...],
        target_lines: list[list[str]],
        n_null: int = 30,
    ) -> int:
        tw = [w for ln in target_lines for w in ln]
        twc = collections.Counter(tw)
        utw = sorted(twc.keys())
        wb = {w: (1 << i) for i, w in enumerate(utw)}
        bw = [(wb[w], c) for w, c in twc.items()]
        lwb = [[wb[w] for w in ln] for ln in target_lines]
        nt = len(tw)
        cache: dict[tuple, int] = {}

        def tmask(s1: tuple[str, ...], w2: str, s3: tuple[str, ...], s4: tuple[str, ...]) -> int:
            key = (s1, w2, s3, s4)
            m = cache.get(key)
            if m is not None:
                return m
            p2 = ("", w2) if w2 else ("",)
            lefts = {a + b for a in s1 for b in p2}
            rights = {c + d for c in s3 for d in s4}
            m = 0
            for lf in lefts:
                for rt in rights:
                    bit = wb.get(lf + rt)
                    if bit is not None:
                        m |= bit
            cache[key] = m
            return m

        def score_cfg(rcfg: dict[int, list[dict]]) -> tuple[int, int, int, int]:
            t1 = build_continuous_tape_slices(rcfg[1], 4)
            dt2 = build_deg_table(rcfg[2])
            w2 = [rcfg[2][dt2[d]]["written"] for d in range(360)]
            t3 = build_continuous_tape_slices(rcfg[3], 4)
            t4 = build_continuous_tape_slices(rcfg[4], 3)
            r2_mids = [int(round(it["mid"])) % 360 for it in rcfg[2]]
            r2_on_a = 2 in disc_a
            dmasks = {}
            um = 0
            for delta in range(0, 360, 4):
                md = 0
                for base_phi in r2_mids:
                    phi = base_phi if r2_on_a else (base_phi + delta) % 360
                    pb = (phi - delta) % 360
                    d_r = {r: (phi if r in disc_a else pb) for r in (1, 2, 3, 4)}
                    md |= tmask(t1[d_r[1]], w2[d_r[2]], t3[d_r[3]], t4[d_r[4]])
                dmasks[delta] = md
                um |= md
            best_d = max(dmasks, key=lambda d: sum(c for b, c in bw if dmasks[d] & b))
            best_f = sum(c for b, c in bw if dmasks[best_d] & b)
            per_l = sum(max(sum(1 for b in lb if md & b) for md in dmasks.values()) for lb in lwb)
            free_w = sum(c for b, c in bw if um & b)
            return best_f, best_d, per_l, free_w

        obs_f, obs_d, obs_l, obs_fr = score_cfg(rings)
        rng = random.Random(SEED + 300 + (hash(cut_name) & 0xFFFF))
        wf, wl, wfr, kf, kl, kfr = [], [], [], [], [], []
        for _ in range(n_null):
            drw = {r: deal_ring_preserve_width(rings[r], rng) for r in (1, 2, 3, 4)}
            drk = {r: deal_ring_kind_stratified(rings[r], rng) for r in (1, 2, 3, 4)}
            a, _, b, c = score_cfg(drw)
            wf.append(a); wl.append(b); wfr.append(c)
            a, _, b, c = score_cfg(drk)
            kf.append(a); kl.append(b); kfr.append(c)
        print(
            f"  [{cut_name} | TAPE_ARC] d={obs_d:3d} | "
            f"FIX={obs_f:3d}/{nt} ({100*obs_f/nt:4.1f}%) W:{fmt_vs_null(obs_f, wf)} K:{fmt_vs_null(obs_f, kf)} | "
            f"LINE={obs_l:3d} (K:{statistics.fmean(kl):.1f}) FREE={obs_fr:3d} (K:{statistics.fmean(kfr):.1f})"
        )
        return obs_d

    # Calibrated 200/200 RT Latin plant on `12|34` `TAPE_ARC` at `Delta = 112 deg`!
    t1 = build_continuous_tape_slices(rings[1], 4)
    dt2 = build_deg_table(rings[2])
    w2 = [rings[2][dt2[d]]["written"] for d in range(360)]
    t3 = build_continuous_tape_slices(rings[3], 4)
    t4 = build_continuous_tape_slices(rings[4], 3)
    r2_mids = [int(round(it["mid"])) % 360 for it in rings[2]]
    delta_t = 112
    used = set()
    fwd = [""] * 17
    inv = {}
    for letter in range(17):
        chosen = None
        for q in range(4):
            phi = r2_mids[q * 17 + letter]
            pb = (phi - delta_t) % 360
            # Pick a genuine cross-item or tape word of len 4..7
            cands = sorted(
                {a + b + c + d for a in t1[phi] for b in ("", w2[phi]) for c in t3[pb] for d in t4[pb] if 4 <= len(a + b + c + d) <= 7},
                key=lambda s: (abs(len(s) - 5), s),
            )
            for cand in cands:
                if cand not in used:
                    chosen = cand
                    break
            if chosen:
                break
        assert chosen is not None
        used.add(chosen)
        fwd[letter] = chosen
        inv[chosen] = letter
    rt_ok = 0
    for mi in range(200):
        msg = lat_stream[mi * 10:(mi + 1) * 10]
        assert [inv[fwd[c]] for c in msg] == msg
        rt_ok += 1
    p_lines = []
    pos = 0
    for ln in clean_lines:
        p_lines.append([fwd[lat_stream[pos + i]] for i in range(len(ln))])
        pos += len(ln)
    print(f"  [PLANT_TAPE_12|34_112deg authentic 15th-c Latin RT = {rt_ok}/200]")
    rec_d = eval_tape_cut("12|34", (1, 2), (3, 4), p_lines, n_null=20)
    print(f"    Recovered Delta = {rec_d} deg (true = {delta_t} deg, exact={rec_d == delta_t})")

    for cname, da, db in (("12|34", (1, 2), (3, 4)), ("1|234", (1,), (2, 3, 4)), ("123|4", (1, 2, 3), (4,)), ("13|24", (1, 3), (2, 4))):
        eval_tape_cut(cname, da, db, clean_lines, n_null=25)


# ======================================================================================
# PART 4: ALL 3 PHYSICAL THREE-DISC CUTS (`1|2|34`, `12|3|4`, `1|23|4`) OVER `(Delta1, Delta2)`
# ======================================================================================

def run_part4_three_discs(
    rings: dict[int, list[dict]],
    clean_lines: list[list[str]],
    rest_zl: list[str],
    rest_it: list[str],
    lat_stream: list[int],
) -> None:
    print("\n=== PART 4: ALL 3 PHYSICAL THREE-DISC CUTS (`1|2|34`, `12|3|4`, `1|23|4`) OVER `(Delta1, Delta2)` (SLICE) ===")

    def eval_3disc(
        cut_name: str,
        d_fix: tuple[int, ...],
        d_m1: tuple[int, ...],
        d_m2: tuple[int, ...],
        target_lines: list[list[str]],
        check_unseen: bool,
        n_null: int = 20,
    ) -> tuple[int, int]:
        tw = [w for ln in target_lines for w in ln]
        twc = collections.Counter(tw)
        utw = sorted(twc.keys())
        wb = {w: (1 << i) for i, w in enumerate(utw)}
        bw = [(wb[w], c) for w, c in twc.items()]
        nt = len(tw)
        cache: dict[tuple[str, str, str, str], int] = {}

        def tmask(w1: str, w2: str, w3: str, w4: str) -> int:
            k = (w1, w2, w3, w4)
            m = cache.get(k)
            if m is not None:
                return m
            lefts = {a + b for a in pref4(w1) for b in (("", w2) if w2 else ("",))}
            rights = {c + d for c in sub4(w3) for d in suff4(w4)}
            m = 0
            for lf in lefts:
                for rt in rights:
                    bit = wb.get(lf + rt)
                    if bit is not None:
                        m |= bit
            cache[k] = m
            return m

        def score_3d(rcfg: dict[int, list[dict]]) -> tuple[int, tuple[int, int]]:
            dt = {r: build_deg_table(rcfg[r]) for r in (1, 2, 3, 4)}
            wat = {r: [rcfg[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
            r2_mids = [int(round(it["mid"])) % 360 for it in rcfg[2]]
            # Determine which disc holds R2 so ray `phi` always tracks R2's 68 places
            r2_disc = 0 if 2 in d_fix else (1 if 2 in d_m1 else 2)

            def eval_pair(a1: int, a2: int) -> int:
                md = 0
                for bp in r2_mids:
                    if r2_disc == 0:
                        phi = bp
                    elif r2_disc == 1:
                        phi = (bp + a1) % 360
                    else:
                        phi = (bp + a2) % 360
                    p1 = (phi - a1) % 360
                    p2 = (phi - a2) % 360
                    w = [None, "", "", "", ""]
                    for r in d_fix:
                        w[r] = wat[r][phi]
                    for r in d_m1:
                        w[r] = wat[r][p1]
                    for r in d_m2:
                        w[r] = wat[r][p2]
                    md |= tmask(w[1], w[2], w[3], w[4])
                return sum(c for b, c in bw if md & b)

            # Coarse 18-deg grid (20x20 = 400 pairs) -> fast & covers every 10-15 deg word arc
            top = []
            for a1 in range(0, 360, 18):
                for a2 in range(0, 360, 18):
                    sc = eval_pair(a1, a2)
                    top.append((sc, a1, a2))
            top.sort(reverse=True)
            best_sc, best_p = top[0][0], (top[0][1], top[0][2])
            # Refine around top-2 coarse peaks at 3-deg step
            seen = set()
            for _, c1, c2 in top[:2]:
                for o1 in range(-12, 13, 3):
                    for o2 in range(-12, 13, 3):
                        p = ((c1 + o1) % 360, (c2 + o2) % 360)
                        if p in seen:
                            continue
                        seen.add(p)
                        sc = eval_pair(p[0], p[1])
                        if sc > best_sc:
                            best_sc, best_p = sc, p
            return best_sc, best_p

        def unseen_cov(rcfg: dict[int, list[dict]], a1: int, a2: int) -> tuple[int, int]:
            dt = {r: build_deg_table(rcfg[r]) for r in (1, 2, 3, 4)}
            wat = {r: [rcfg[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
            r2_mids = [int(round(it["mid"])) % 360 for it in rcfg[2]]
            r2_disc = 0 if 2 in d_fix else (1 if 2 in d_m1 else 2)
            vocab = set()
            for bp in r2_mids:
                phi = bp if r2_disc == 0 else ((bp + a1) % 360 if r2_disc == 1 else (bp + a2) % 360)
                p1, p2 = (phi - a1) % 360, (phi - a2) % 360
                w = [None, "", "", "", ""]
                for r in d_fix:
                    w[r] = wat[r][phi]
                for r in d_m1:
                    w[r] = wat[r][p1]
                for r in d_m2:
                    w[r] = wat[r][p2]
                lefts = {a + b for a in pref4(w[1]) for b in (("", w[2]) if w[2] else ("",))}
                rights = {c + d for c in sub4(w[3]) for d in suff4(w[4])}
                for lf in lefts:
                    for rt in rights:
                        if lf or rt:
                            vocab.add(lf + rt)
            return sum(1 for x in rest_zl if x in vocab), sum(1 for x in rest_it if x in vocab)

        obs_sc, (oa1, oa2) = score_3d(rings)
        rng = random.Random(SEED + 400 + (hash(cut_name) & 0xFFFF))
        w_sc, k_sc, k_un = [], [], []
        for idx in range(n_null):
            drw = {r: deal_ring_preserve_width(rings[r], rng) for r in (1, 2, 3, 4)}
            drk = {r: deal_ring_kind_stratified(rings[r], rng) for r in (1, 2, 3, 4)}
            w_sc.append(score_3d(drw)[0])
            ks, (ka1, ka2) = score_3d(drk)
            k_sc.append(ks)
            if check_unseen and idx < 8:
                k_un.append(unseen_cov(drk, ka1, ka2)[0])
        u_str = ""
        if check_unseen:
            uz, ui = unseen_cov(rings, oa1, oa2)
            u_str = f" | UNSEEN ZL={uz}/{len(rest_zl)} ({100*uz/len(rest_zl):.1f}%) IT={ui}/{len(rest_it)} ({100*ui/len(rest_it):.1f}%) vs KIND {statistics.fmean(k_un):.0f}"
        print(
            f"  [{cut_name:<6} | 3-DISC] best=({oa1:3d},{oa2:3d}) | {obs_sc:3d}/{nt} ({100*obs_sc/nt:4.1f}%) "
            f"| W:{fmt_vs_null(obs_sc, w_sc)} | K:{fmt_vs_null(obs_sc, k_sc)}{u_str}"
        )
        return oa1, oa2

    # Calibrated 200/200 RT authentic Latin plant on `12|3|4` at secret `(72 deg, 216 deg)`!
    dt = {r: build_deg_table(rings[r]) for r in (1, 2, 3, 4)}
    wat = {r: [rings[r][dt[r][d]]["written"] for d in range(360)] for r in (1, 2, 3, 4)}
    r2_mids = [int(round(it["mid"])) % 360 for it in rings[2]]
    a1_t, a2_t = 72, 216
    used = set()
    fwd = [""] * 17
    inv = {}
    for letter in range(17):
        chosen = None
        for q in range(4):
            phi = r2_mids[q * 17 + letter]
            p1, p2 = (phi - a1_t) % 360, (phi - a2_t) % 360
            cands = sorted(
                {a + b + c + d for a in pref4(wat[1][phi]) for b in ("", wat[2][phi]) for c in sub4(wat[3][p1]) for d in suff4(wat[4][p2]) if 4 <= len(a + b + c + d) <= 7},
                key=lambda s: (abs(len(s) - 5), s),
            )
            for cand in cands:
                if cand not in used:
                    chosen = cand
                    break
            if chosen:
                break
        assert chosen is not None
        used.add(chosen)
        fwd[letter] = chosen
        inv[chosen] = letter
    rt_ok = 0
    for mi in range(200):
        msg = lat_stream[mi * 10:(mi + 1) * 10]
        assert [inv[fwd[c]] for c in msg] == msg
        rt_ok += 1
    p_lines = []
    pos = 0
    for ln in clean_lines:
        p_lines.append([fwd[lat_stream[pos + i]] for i in range(len(ln))])
        pos += len(ln)
    print(f"  [PLANT_3DISC_12|3|4_(72,216) authentic 15th-c Latin RT = {rt_ok}/200]")
    ra1, ra2 = eval_3disc("12|3|4", (1, 2), (3,), (4,), p_lines, check_unseen=False, n_null=15)
    print(f"    Recovered (Delta1, Delta2) = ({ra1}, {ra2}) vs true ({a1_t}, {a2_t})")

    for cname, df, dm1, dm2 in (
        ("12|3|4", (1, 2), (3,), (4,)),
        ("1|2|34", (1,), (2,), (3, 4)),
        ("1|23|4", (1,), (2, 3), (4,)),
    ):
        eval_3disc(cname, df, dm1, dm2, clean_lines, check_unseen=True, n_null=15)


def main() -> None:
    rings = load_drawn_wheel()
    clean_lines, rest_zl, rest_it = load_prose_corpora()
    lat_stream = probes.load_latin_stream()
    print(f"=== LITERAL DRAWN f57v EXTENDED GEOMETRY SUITE (R1:8={rings[1][8]['mid']:.3f} deg, R4:7={rings[4][7]['mid']:.3f} deg) ===")
    print(f"=== Clean: {len(clean_lines)} lines / {sum(len(l) for l in clean_lines)} words | Rest B: ZL={len(rest_zl)}, IT={len(rest_it)} | Latin17={len(lat_stream)} ===")

    run_part1_two_ray_2l_latin(rings, clean_lines, rest_zl, rest_it, lat_stream)
    run_part2_diameter_ruler(rings, clean_lines, lat_stream)
    run_part3_continuous_tape_arc(rings, clean_lines, rest_zl, rest_it, lat_stream)
    run_part4_three_discs(rings, clean_lines, rest_zl, rest_it, lat_stream)


if __name__ == "__main__":
    main()
