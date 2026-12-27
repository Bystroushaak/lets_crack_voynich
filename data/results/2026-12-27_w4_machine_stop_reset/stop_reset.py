"""
W4.MACHINE.02: minimal stop-reset wheel procedure against the stop effects I679, I685, I686.

Question: can a minimal wheel procedure reproduce (a) the line-end/before-drawing/paragraph-end loss of
run-of-e and core words (I685, I686) and (b) the reset of the -y -> q- seam across an inline drawing (I679),
under plant and shuffled-wheel controls?

Procedure family StopSetting(p, k) (pre-registered in ledger/logs/W4.MACHINE.02/prereg.json):
  wheel f57v as drawn, layout 12|34 (rings 1+2 stand, rings 3+4 turn), canonical wheel alphabet,
  front thread only.  A setting (p, k) puts the thread at the middle angle theta_p of row place p
  (p = 0..67) and turns the inner disc by delta_k = k * 360 / 68 degrees.  At a stop the scribe sets
  the wheel to ONE fixed setting and writes the stop word by copying 1 or 2 unit pieces that the
  thread cuts out of rings 1-4 (box.wheel.compose, rule UNIT/BOTH).  Inside a line the state goes on;
  across an inline drawing the seam state is reset.

Tests (all written before the run, see prereg):
  T1 HOME    stop words (primary last-in-line) vs inside words spellable at H0 = (thread at drawn zero
             ROW_ZERO 308.55 deg, wheel drawn k=0); within-page x length permutation null.
  T2 SCAN    scan 68 turns k at ROW_ZERO, and 68 row places p at the drawn wheel, for stop-word
             coverage; shuffled-wheel null (piece readings shuffled among equal disc/length slots);
             plant gate at turns 0,8,17,29,34,51 and places 0,17,34 before the manuscript scan.
  T3 PROFILE core share and run-of-e share of the home/best inventories vs observed stop words.
  T4 SEAM    inside-line vs across-drawing -y -> q- seam; synthetic reset/continuous/no-seam plants.

Run from the repo root:
  PYTHONPATH=scripts .venv/bin/python3 data/results/2026-12-27_w4_machine_stop_reset/stop_reset.py
or from data/:
  PYTHONPATH=../scripts ../.venv/bin/python3 results/2026-12-27_w4_machine_stop_reset/stop_reset.py
Uses only box.sources, box.wheel and the canon alphabet (no raw files).
"""
from __future__ import annotations

import dataclasses
import math
import random
import statistics
import time
from collections import Counter, defaultdict

import canon_alphabet as ca
from box import sources
from box.wheel import compose, disc, thread

SEED_PERM = 20261227
SEED_WHEEL = 20261228
SEED_PLANT = 20261229
DRAWS_PERM = 2000
DRAWS_WHEEL = 100
TURNS = 68
ROW_ZERO = thread.ROW_ZERO  # 308.55 deg, the drawn zero line of ring 2
CORE_UNITS = set(ca.GALLOWS) | set(ca.BENCH_GALLOWS) | {"ch", "sh"}
E_SUFFIXES = (("e", "d", "y"), ("e", "e", "d", "y"), ("e", "y"), ("e", "e", "y"))
PLANT_TURNS = (0, 8, 17, 29, 34, 51)
PLANT_PLACES = (0, 17, 34)


def in_arc(angle: float, arc: tuple[float, float] | None) -> bool:
    """Is the angle in the arc (lo, hi) (hi may exceed 360); None = the whole circle."""
    if arc is None:
        return True
    return (angle - arc[0]) % 360.0 <= (arc[1] - arc[0]) + 1e-9


def fast_pairs(readings: tuple[tuple[str, ...], ...], by_letters: dict[tuple[str, ...], list[tuple]]) -> list[tuple]:
    """
    Exact 1-2 piece arc pairs (arc0, arc1) of compose.placements for readings, front side only.
    by_letters maps a reading (tuple of units) to (disc, ring, place, arc) pieces.
    Mirrors compose.spelled / compose.narrowed: pieces of different items, arcs meet per disc.
    """
    out: set[tuple] = set()
    for r in dict.fromkeys(readings):
        n = len(r)
        for length in range(1, n + 1):
            first_key = r[:length]
            if first_key not in by_letters:
                continue
            if length == n:
                for d, _ring, _place, arc in by_letters[first_key]:
                    out.add((arc if d == 0 else None, arc if d == 1 else None))
                continue
            rest_key = r[length:]
            if rest_key not in by_letters:
                continue
            for d1, r1, p1, a1 in by_letters[first_key]:
                for d2, r2, p2, a2 in by_letters[rest_key]:
                    if (r1, p1) == (r2, p2):
                        continue
                    if d1 == d2:
                        cur = None
                        for shift in (-360.0, 0.0, 360.0):
                            lo, hi = max(a1[0], a2[0] + shift), min(a1[1], a2[1] + shift)
                            if lo < hi:
                                cur = (lo, hi)
                                break
                        if cur is None:
                            continue
                        out.add((cur if d1 == 0 else None, cur if d1 == 1 else None))
                    else:
                        out.add((a1 if d1 == 0 else a2, a1 if d1 == 1 else a2))
    return sorted(out, key=lambda x: (x[0] is None, x[0] or (0, 0), x[1] is None, x[1] or (0, 0)))


def by_letters_of(pieces) -> dict[tuple[str, ...], list[tuple]]:
    out = defaultdict(list)
    for p in pieces:
        for reading in set(p.readings):
            out[reading].append((p.disc, p.ring, p.place, p.arcs[0] if len(p.arcs) == 1 else p.arcs))
    # split multi-arc pieces into one entry per arc
    out2 = defaultdict(list)
    for p in pieces:
        for reading in set(p.readings):
            for arc in p.arcs:
                out2[reading].append((p.disc, p.ring, p.place, arc))
    return out2


def masks_of(pairs, thetas, deltas, theta_thread=ROW_ZERO):
    """68-bit masks: places at the drawn wheel (delta=0) and turns at thread theta_thread."""
    eps = 1e-9
    pm = 0
    for p, th in enumerate(thetas):
        for a0, a1 in pairs:
            if a0 is not None and (th - a0[0]) % 360.0 > a0[1] - a0[0] + eps:
                continue
            if a1 is not None and (th - a1[0]) % 360.0 > a1[1] - a1[0] + eps:
                continue
            pm |= 1 << p
            break
    tm = 0
    for k, d in enumerate(deltas):
        psi = theta_thread - d
        for a0, a1 in pairs:
            if a0 is not None and (theta_thread - a0[0]) % 360.0 > a0[1] - a0[0] + eps:
                continue
            if a1 is not None and (psi - a1[0]) % 360.0 > a1[1] - a1[0] + eps:
                continue
            tm |= 1 << k
            break
    return pm, tm


def bit_count(x: int) -> int:
    return x.bit_count()


def shuffled_pieces(pieces, rng: random.Random):
    """Shuffle piece readings among pieces of equal (disc, tuple of reading lengths); arcs stay in place."""
    groups = defaultdict(list)
    for i, p in enumerate(pieces):
        groups[(p.disc, tuple(len(r) for r in p.readings))].append(i)
    out = list(pieces)
    for key, idxs in groups.items():
        readings = [pieces[i].readings for i in idxs]
        rng.shuffle(readings)
        for i, r in zip(idxs, readings):
            out[i] = dataclasses.replace(pieces[i], readings=r)
    return out, len(groups), min(len(v) for v in groups.values()), max(len(v) for v in groups.values())


def core_of(units: tuple[str, ...]) -> bool:
    return any(u in CORE_UNITS for u in units)


def erun_of(units: tuple[str, ...]) -> bool:
    return any(tuple(units[-len(s):]) == s for s in E_SUFFIXES if len(units) >= len(s))


def pct(a: int, b: int) -> float:
    return 100.0 * a / b if b else float("nan")


def z_prop(c1: int, n1: int, c2: int, n2: int) -> float:
    if n1 == 0 or n2 == 0:
        return float("nan")
    p = (c1 + c2) / (n1 + n2)
    se = math.sqrt(max(p * (1 - p) * (1 / n1 + 1 / n2), 1e-12))
    return (c1 / n1 - c2 / n2) / se


def classify_seam(d_in: float, d_ac: float) -> str:
    """Pre-registered classification of the seam in pp."""
    if abs(d_in) < 8 and abs(d_ac) < 8:
        return "no seam"
    if d_in >= 8 and abs(d_ac) <= 5:
        return "reset"
    if d_in >= 8 and d_ac >= 0.5 * d_in and abs(d_ac - d_in) <= 8:
        return "continued"
    return "other"


def main() -> None:
    t0 = time.time()
    text = sources.pages(hands="123")
    print(sources.banner(text))
    print("brick W4.MACHINE.02 | minimal stop-reset wheel procedure | seed %d" % SEED_PERM)
    print("corpus: box.sources.pages(hands='123') default REVA; stops from page/paragraph/line structure")
    print()

    wheel = disc.Wheel("12|34")
    pieces = compose.pieces(wheel, sides=("front",), rule=compose.RULE)
    row = list(sources.wheel.row())
    thetas = [r.middle for r in row]
    deltas = [k * 360.0 / TURNS for k in range(TURNS)]
    print(f"wheel: layout 12|34, front thread, rule UNIT/BOTH, {len(pieces)} pieces of rings 1-4")
    print(f"pointer angles theta_p: 68 row places, p=0 {row[0].text!r} at {thetas[0]:.2f} deg; "
          f"drawn zero ROW_ZERO={ROW_ZERO:.2f} deg; turns delta_k = k*360/68 = {360 / TURNS:.4f} deg each")
    print()

    # ---------------- tokens and stop groups ----------------
    toks = []
    pairs_in = []
    for pg in text:
        for para in pg.paragraphs:
            for li, line in enumerate(para):
                L = len(line)
                for j, w in enumerate(line):
                    units = w.readings()[0]
                    tags = set()
                    if j == L - 1:
                        tags.add("last_line")
                    if j == 0:
                        tags.add("first_line")
                    if li == len(para) - 1 and j == L - 1:
                        tags.add("last_para")
                    if j < L - 1 and line[j + 1].before == "/":
                        tags.add("before_draw")
                    if w.before == "/":
                        tags.add("after_draw")
                    if not tags:
                        tags.add("inside")
                    toks.append({"w": w, "written": w.written, "page": pg.name, "len": len(w.written),
                                 "units": units, "tags": tags, "hand": w.hand, "lang": w.language})
                    if j < L - 1:
                        nxt = line[j + 1]
                        kind = "across" if nxt.before == "/" else ("inside" if nxt.before in (" ", ",") else None)
                        if kind:
                            pairs_in.append((kind, units[-1] == "y", nxt.readings()[0][0] == "q",
                                             w.language))
    groups = {g: [t for t in toks if g in t["tags"]] for g in
              ("inside", "last_line", "first_line", "last_para", "before_draw", "after_draw")}
    print("tokens and stop groups (hands 1-3, REVA):")
    for g, ts in groups.items():
        core = sum(core_of(t["units"]) for t in ts)
        er = sum(erun_of(t["units"]) for t in ts)
        print(f"  {g:12} n={len(ts):5d}  core={pct(core, len(ts)):5.1f}%  run-of-e={pct(er, len(ts)):5.1f}%")
    print()

    # ---------------- word types and placements on the drawn wheel ----------------
    types: dict[str, list] = {}
    for t in toks:
        if t["written"] not in types:
            types[t["written"]] = [t["w"], t["units"], 0]
        types[t["written"]][2] += 1
    type_readings = {k: v[0].readings() for k, v in types.items()}
    type_freq = {k: v[2] for k, v in types.items()}
    type_units = {k: v[1] for k, v in types.items()}
    print(f"types: {len(types)} distinct written forms in hands 1-3")
    by_letters = by_letters_of(pieces)
    t1 = time.time()
    type_pairs = {k: fast_pairs(type_readings[k], by_letters) for k in types}
    # cross-check fast_pairs against compose.placements on a sample
    check_keys = sorted(types)[:40] + ["daiin", "qokeedy", "chedy", "aiin", "ar"] if "daiin" in types else []
    mism = 0
    for k in dict.fromkeys(check_keys):
        if k not in types:
            continue
        ref = {(pl.arc(0), pl.arc(1)) for pl in compose.placements(type_readings[k], pieces, most=2)}
        got = set(type_pairs[k])
        # compose returns (lo,hi) possibly with hi>360; compare via canonical in_arc-equivalence on 0.1 deg grid
        def sig(s):
            return frozenset((int(round(((a0[0] if a0 else 0) % 360) * 10)) if a0 is None else
                              (round(a0[0] % 360, 4), round(a0[1] % 360, 4) if a0[1] - a0[0] < 360 else 360.0),
                              None if a1 is None else (round(a1[0] % 360, 4), round(a1[1] % 360, 4) if a1[1] - a1[0] < 360 else 360.0)) for a0, a1 in s)
        # simpler: compare memberships on a fine grid of angles
        for s_ref, s_got in ((ref, got),):
            for ang in range(0, 360, 1):
                r_ok = any(in_arc(ang, a0) and in_arc(ang, a1) for a0, a1 in s_ref)
                g_ok = any(in_arc(ang, a0) and in_arc(ang, a1) for a0, a1 in s_got)
                if r_ok != g_ok:
                    mism += 1
                    break
    print(f"placements: fast 1-2 piece arc pairs for {len(types)} types in {time.time() - t1:.1f} s; "
          f"cross-check vs box.wheel.compose.placements on {len(list(dict.fromkeys(check_keys)))} types: {mism} mismatches")
    place_mask = {}
    turn_mask = {}
    t2 = time.time()
    for k in types:
        place_mask[k], turn_mask[k] = masks_of(type_pairs[k], thetas, deltas)
    print(f"masks: 68 pointer places + 68 turns at ROW_ZERO in {time.time() - t2:.1f} s")
    print()

    # ---------------- T1: home setting ----------------
    print("=" * 100)
    print("T1 HOME SETTING H0 = thread at drawn zero ROW_ZERO, wheel drawn (k=0)")
    print("=" * 100)
    def home_bit(t):
        return 1 if (turn_mask.get(t["written"], 0) & 1) else 0
    def diff_and_perm(stop_group):
        stop = groups[stop_group]
        ins = groups["inside"]
        hs = sum(home_bit(t) for t in stop)
        hi = sum(home_bit(t) for t in ins)
        obs = 100.0 * (hs / len(stop) - hi / len(ins))
        strata = defaultdict(list)
        for t in stop:
            strata[(t["page"], t["len"])].append(home_bit(t))
        for t in ins:
            strata[(t["page"], t["len"])].append(home_bit(t))
        # stop counts per stratum: number of stop tokens in that stratum (stop tokens only)
        m_by = Counter((t["page"], t["len"]) for t in stop)
        n_stop, n_in = len(stop), len(ins)
        total_home = hs + hi
        rng = random.Random(SEED_PERM)
        diffs = []
        fixed = sum(sum(bits) for key, bits in strata.items() if m_by[key] >= len(bits))
        keys = [(key, bits, m_by[key]) for key, bits in strata.items() if 0 < m_by[key] < len(bits)]
        for _ in range(DRAWS_PERM):
            h_stop = fixed
            for key, bits, m in keys:
                h_stop += sum(rng.sample(bits, m))
            h_in = total_home - h_stop
            diffs.append(100.0 * (h_stop / n_stop - h_in / n_in))
        mu = statistics.mean(diffs)
        sd = statistics.stdev(diffs) if len(diffs) > 1 else 0.0
        z = (obs - mu) / sd if sd > 0 else float("nan")
        p = (1 + sum(1 for x in diffs if x >= obs)) / (len(diffs) + 1)
        return obs, hs, len(stop), hi, len(ins), mu, sd, z, p
    t1_rows = {}
    for g in ("last_line", "last_para", "before_draw", "first_line", "after_draw"):
        obs, hs, ns, hi, ni, mu, sd, z, p = diff_and_perm(g)
        t1_rows[g] = (obs, z, p)
        print(f"  {g:12}: stop home {hs}/{ns} = {pct(hs, ns):5.2f}% | inside {hi}/{ni} = {pct(hi, ni):5.2f}% | "
              f"diff {obs:+5.2f} pp | null {mu:+.2f} +- {sd:.2f} | z {z:+.2f} | p {p:.4f}")
    # home plant
    home_types = sorted(k for k in types if turn_mask.get(k, 0) & 1)
    plant_slots = groups["last_line"]
    planted_stop = [home_types[i % len(home_types)] for i in range(len(plant_slots))] if home_types else []
    if planted_stop:
        hs = len(planted_stop)
        hi = sum(home_bit(t) for t in groups["inside"])
        obs_p = 100.0 * (hs / len(planted_stop) - hi / len(groups["inside"]))
        # permutation with planted home bits = 1 for stop tokens, strata from original slots
        strata = defaultdict(list)
        for i, t in enumerate(plant_slots):
            strata[(t["page"], t["len"])].append(1)
        for t in groups["inside"]:
            strata[(t["page"], t["len"])].append(home_bit(t))
        m_by = Counter((t["page"], t["len"]) for t in plant_slots)
        total_home = hs + hi
        rng = random.Random(SEED_PERM)
        diffs = []
        fixed = sum(sum(bits) for key, bits in strata.items() if m_by[key] >= len(bits))
        keys = [(key, bits, m_by[key]) for key, bits in strata.items() if 0 < m_by[key] < len(bits)]
        for _ in range(DRAWS_PERM):
            h_stop = fixed + sum(sum(rng.sample(bits, m)) for key, bits, m in keys)
            diffs.append(100.0 * (h_stop / len(planted_stop) - (total_home - h_stop) / len(groups["inside"])))
        mu, sd = statistics.mean(diffs), statistics.stdev(diffs) if len(diffs) > 1 else 0.0
        z_p = (obs_p - mu) / sd if sd > 0 else float("nan")
        p_p = (1 + sum(1 for x in diffs if x >= obs_p)) / (len(diffs) + 1)
        print(f"  PLANT home (stop slots replaced by the {len(home_types)} home words): diff {obs_p:+.2f} pp, "
              f"null {mu:+.2f} +- {sd:.2f}, z {z_p:+.2f}, p {p_p:.4f} -> "
              f"{'PASS' if (obs_p >= 50 and p_p <= 0.001) else 'FAIL'}")
        t1_plant_ok = (obs_p >= 50 and p_p <= 0.001)
    else:
        t1_plant_ok = False
        print("  PLANT home: no home inventory -> FAIL")
    print()

    # ---------------- T2: scans and shuffled-wheel null ----------------
    print("=" * 100)
    print("T2 SCANS: 68 turns at ROW_ZERO and 68 row pointer places at the drawn wheel")
    print("=" * 100)
    def coverage_bits(token_list, mask_by_type, bit):
        w = sum(type_freq.get(t["written"], 0) if False else 1 for t in token_list)
        hit = sum(1 for t in token_list if (mask_by_type.get(t["written"], 0) >> bit) & 1)
        return 100.0 * hit / len(token_list), hit
    stop_tokens = groups["last_line"]
    inside_tokens = groups["inside"]
    obs_turn = [sum(1 for t in stop_tokens if (turn_mask.get(t["written"], 0) >> k) & 1) for k in range(TURNS)]
    obs_turn_cov = [pct(c, len(stop_tokens)) for c in obs_turn]
    ins_turn_cov = [pct(sum(1 for t in inside_tokens if (turn_mask.get(t["written"], 0) >> k) & 1), len(inside_tokens))
                    for k in range(TURNS)]
    obs_place = [sum(1 for t in stop_tokens if (place_mask.get(t["written"], 0) >> p) & 1) for p in range(TURNS)]
    obs_place_cov = [pct(c, len(stop_tokens)) for c in obs_place]
    ins_place_cov = [pct(sum(1 for t in inside_tokens if (place_mask.get(t["written"], 0) >> p) & 1), len(inside_tokens))
                     for p in range(TURNS)]

    def top5(cov, label):
        order = sorted(range(TURNS), key=lambda i: -cov[i])[:5]
        print(f"  {label}: " + " | ".join(f"{i}: {cov[i]:.2f}%" for i in order))
    # (manuscript scan numbers are computed here but PRINTED only after the plant gate passes)

    # shuffled-wheel null
    stop_types = sorted({t["written"] for t in stop_tokens})
    stop_freq = Counter(t["written"] for t in stop_tokens)
    n_stop_tokens = len(stop_tokens)
    print(f"shuffled-wheel null: {DRAWS_WHEEL} draws, piece readings shuffled among equal (disc, reading-length) slots; "
          f"{len(stop_types)} stop types rescored each draw")
    rng_w = random.Random(SEED_WHEEL)
    null_max_turn, null_max_place, null_turn_at_k, null_stats_groups = [], [], [], []
    t3 = time.time()
    for d in range(DRAWS_WHEEL):
        sp, ngroups, gmin, gmax = shuffled_pieces(pieces, rng_w)
        bl = by_letters_of(sp)
        max_t = 0.0
        max_p = 0.0
        # accumulate token-weighted coverage per setting
        cov_t = [0] * TURNS
        cov_p = [0] * TURNS
        for k in stop_types:
            pairs = fast_pairs(type_readings[k], bl)
            pm, tm = masks_of(pairs, thetas, deltas)
            f = stop_freq[k]
            mm = tm
            while mm:
                low = mm & -mm
                idx = low.bit_length() - 1
                cov_t[idx] += f
                mm ^= low
            mm = pm
            while mm:
                low = mm & -mm
                idx = low.bit_length() - 1
                cov_p[idx] += f
                mm ^= low
        mt = max(cov_t) / n_stop_tokens * 100.0
        mp = max(cov_p) / n_stop_tokens * 100.0
        null_max_turn.append(mt)
        null_max_place.append(mp)
        if d == 0:
            print(f"  shuffle groups: {ngroups}, sizes {gmin}..{gmax}")
    print(f"  null done in {time.time() - t3:.1f} s")
    obs_max_turn = max(obs_turn_cov)
    obs_max_place = max(obs_place_cov)
    p_turn = (1 + sum(1 for x in null_max_turn if x >= obs_max_turn)) / (len(null_max_turn) + 1)
    p_place = (1 + sum(1 for x in null_max_place if x >= obs_max_place)) / (len(null_max_place) + 1)
    q95_turn = sorted(null_max_turn)[int(0.95 * len(null_max_turn)) - 1]
    q95_place = sorted(null_max_place)[int(0.95 * len(null_max_place)) - 1]
    print(f"  turn scan max: observed {obs_max_turn:.2f}% | null mean {statistics.mean(null_max_turn):.2f} "
          f"+- {statistics.stdev(null_max_turn):.2f}, 95th pct {q95_turn:.2f}, max {max(null_max_turn):.2f} | p {p_turn:.4f}")
    print(f"  place scan max: observed {obs_max_place:.2f}% | null mean {statistics.mean(null_max_place):.2f} "
          f"+- {statistics.stdev(null_max_place):.2f}, 95th pct {q95_place:.2f}, max {max(null_max_place):.2f} | p {p_place:.4f}")
    print()

    # plant gate
    print("PLANT GATE (before the manuscript scan is accepted):")
    plant_turn_ok = 0
    for kstar in PLANT_TURNS:
        inv = sorted((k for k in types if (turn_mask.get(k, 0) >> kstar) & 1),
                     key=lambda k: (bit_count(turn_mask.get(k, 0)), k))
        if not inv:
            print(f"  turn k*={kstar:2d}: empty inventory -> FAIL")
            continue
        planted = [inv[i % len(inv)] for i in range(len(stop_tokens))]
        cov = [pct(sum(1 for k in planted if (turn_mask.get(k, 0) >> kk) & 1), len(planted)) for kk in range(TURNS)]
        best = max(range(TURNS), key=lambda kk: cov[kk])
        ties = sum(1 for c in cov if c == cov[best])
        pv = (1 + sum(1 for x in null_max_turn if x >= cov[kstar])) / (len(null_max_turn) + 1)
        top_hit = (cov[kstar] == cov[best])
        unique_ok = (ties == 1) if kstar != 0 else True
        ok = (top_hit and unique_ok and cov[kstar] > q95_turn and pv <= 0.05)
        plant_turn_ok += ok
        print(f"  turn k*={kstar:2d}: inventory {len(inv):4d} types; planted coverage at k* {cov[kstar]:5.1f}%; "
              f"best k={best} (ties {ties}); p vs null max {pv:.4f}; {'PASS' if ok else 'FAIL'}")
    print(f"  turn plant gate: {plant_turn_ok}/{len(PLANT_TURNS)} passed (needs all)")
    plant_place_ok = 0
    for pstar in PLANT_PLACES:
        inv = sorted((k for k in types if (place_mask.get(k, 0) >> pstar) & 1),
                     key=lambda k: (bit_count(place_mask.get(k, 0)), k))
        if not inv:
            print(f"  place p*={pstar:2d}: empty inventory -> FAIL")
            continue
        planted = [inv[i % len(inv)] for i in range(len(stop_tokens))]
        cov = [pct(sum(1 for k in planted if (place_mask.get(k, 0) >> pp) & 1), len(planted)) for pp in range(TURNS)]
        best = max(range(TURNS), key=lambda pp: cov[pp])
        ties = sum(1 for c in cov if c == cov[best])
        pv = (1 + sum(1 for x in null_max_place if x >= cov[pstar])) / (len(null_max_place) + 1)
        top_hit = (cov[pstar] == cov[best])
        unique_ok = (ties == 1) if pstar != 0 else True
        ok = (top_hit and unique_ok and cov[pstar] > q95_place and pv <= 0.05)
        plant_place_ok += ok
        print(f"  place p*={pstar:2d}: inventory {len(inv):4d} types; planted coverage at p* {cov[pstar]:5.1f}%; "
              f"best p={best} (ties {ties}); p vs null max {pv:.4f}; {'PASS' if ok else 'FAIL'}")
    print(f"  place plant gate: {plant_place_ok}/{len(PLANT_PLACES)} passed (needs all)")
    print()

    # manuscript scan printed only after the plant gate
    print("MANUSCRIPT, primary stop group last_line (n=%d tokens):" % len(stop_tokens))
    if plant_turn_ok == len(PLANT_TURNS):
        print(f"  turn scan at ROW_ZERO: k=0 home {obs_turn_cov[0]:.2f}% (inside {ins_turn_cov[0]:.2f}%); "
              f"best k={max(range(TURNS), key=lambda k: obs_turn_cov[k])} {max(obs_turn_cov):.2f}% "
              f"(inside at best {ins_turn_cov[max(range(TURNS), key=lambda k: obs_turn_cov[k])]:.2f}%)")
        top5(obs_turn_cov, "top turns")
    else:
        print("  turn scan: CONTROL FAILED (plant gate) - manuscript turn scan is not a verdict")
    if plant_place_ok == len(PLANT_PLACES):
        print(f"  pointer scan at drawn wheel: p=0 home {obs_place_cov[0]:.2f}% (inside {ins_place_cov[0]:.2f}%); "
              f"best p={max(range(TURNS), key=lambda p: obs_place_cov[p])} {max(obs_place_cov):.2f}% "
              f"(inside at best {ins_place_cov[max(range(TURNS), key=lambda p: obs_place_cov[p])]:.2f}%)")
        top5(obs_place_cov, "top places")
    else:
        print("  pointer scan: CONTROL FAILED (plant gate) - manuscript pointer scan is not a verdict")
    print("  exploratory enrichment stop-minus-inside at best settings: "
          f"turn k={max(range(TURNS), key=lambda k: obs_turn_cov[k] - ins_turn_cov[k])} "
          f"{max(obs_turn_cov[k] - ins_turn_cov[k] for k in range(TURNS)):+.2f} pp; "
          f"place p={max(range(TURNS), key=lambda p: obs_place_cov[p] - ins_place_cov[p])} "
          f"{max(obs_place_cov[p] - ins_place_cov[p] for p in range(TURNS)):+.2f} pp")
    print()

    # ---------------- T3: inventory profile vs observed shares ----------------
    print("=" * 100)
    print("T3 PROFILE: core and run-of-e shares of the setting inventories vs observed stop words")
    print("=" * 100)
    def profile(name, keys):
        n = len(keys)
        if not n:
            print(f"  {name:28}: empty inventory")
            return (float("nan"), float("nan"), 0)
        c = sum(core_of(type_units[k]) for k in keys)
        e = sum(erun_of(type_units[k]) for k in keys)
        wt = sum(type_freq[k] for k in keys)
        cw = sum(type_freq[k] for k in keys if core_of(type_units[k]))
        ew = sum(type_freq[k] for k in keys if erun_of(type_units[k]))
        print(f"  {name:28}: {n:4d} types (token weight {wt:6d})  core {pct(c, n):5.1f}% / weighted {pct(cw, wt):5.1f}%"
              f"  run-of-e {pct(e, n):5.1f}% / weighted {pct(ew, wt):5.1f}%")
        return (pct(c, n), pct(e, n), n)
    kbest = max(range(TURNS), key=lambda k: obs_turn_cov[k])
    pbest = max(range(TURNS), key=lambda p: obs_place_cov[p])
    prof_home = profile("H0 inventory (turn 0)", home_types)
    prof_kbest = profile(f"best turn k={kbest} inventory", sorted(k for k in types if (turn_mask.get(k, 0) >> kbest) & 1))
    prof_pbest = profile(f"best place p={pbest} inventory", sorted(k for k in types if (place_mask.get(k, 0) >> pbest) & 1))
    print("  home inventory words (H0, turn 0): " + " ".join(home_types))
    print("  observed shares:")
    for g in ("inside", "last_line", "last_para", "before_draw", "first_line", "after_draw"):
        ts = groups[g]
        c = sum(core_of(t["units"]) for t in ts)
        e = sum(erun_of(t["units"]) for t in ts)
        print(f"    {g:12} n={len(ts):5d}  core {pct(c, len(ts)):5.1f}%  run-of-e {pct(e, len(ts)):5.1f}%")
    # length-matched inside reference (300 deals, same page if possible else global)
    inside_by_len = defaultdict(list)
    inside_by_page_len = defaultdict(list)
    for t in groups["inside"]:
        inside_by_len[t["len"]].append(t)
        inside_by_page_len[(t["page"], t["len"])].append(t)
    rng_l = random.Random(SEED_PLANT)
    print("  length-matched inside reference (300 deals; same page+length if present else same length, global):")
    for g in ("last_line", "last_para", "before_draw"):
        ts = [t for t in groups[g] if t["len"] in inside_by_len]
        if not ts:
            continue
        obs_c = pct(sum(core_of(t["units"]) for t in ts), len(ts))
        obs_e = pct(sum(erun_of(t["units"]) for t in ts), len(ts))
        cs, es = [], []
        for _ in range(300):
            draw = []
            for t in ts:
                pool = inside_by_page_len.get((t["page"], t["len"])) or inside_by_len[t["len"]]
                draw.append(pool[rng_l.randrange(len(pool))])
            cs.append(pct(sum(core_of(x["units"]) for x in draw), len(draw)))
            es.append(pct(sum(erun_of(x["units"]) for x in draw), len(draw)))
        mc, sc = statistics.mean(cs), statistics.stdev(cs)
        me, se = statistics.mean(es), statistics.stdev(es)
        print(f"    {g:12} n={len(ts):5d}: core {obs_c:5.1f}% vs {mc:5.1f} +- {sc:.1f} (z {(obs_c - mc) / sc:+.1f}); "
              f"run-of-e {obs_e:5.1f}% vs {me:5.1f} +- {se:.1f} (z {(obs_e - me) / se:+.1f})")
    stop_core = pct(sum(core_of(t["units"]) for t in stop_tokens), len(stop_tokens))
    stop_er = pct(sum(erun_of(t["units"]) for t in stop_tokens), len(stop_tokens))
    t3_match = (all(math.isfinite(x) for x in (prof_home[0], prof_home[1], prof_kbest[0], prof_kbest[1]))
                and ((abs(prof_home[0] - stop_core) <= 5 and abs(prof_home[1] - stop_er) <= 5)
                     or (abs(prof_kbest[0] - stop_core) <= 5 and abs(prof_kbest[1] - stop_er) <= 5)))
    print(f"  T3 match with last_line stop shares (core {stop_core:.1f}%, run-of-e {stop_er:.1f}%) within 5 pp: "
          f"{'YES' if t3_match else 'NO'}")
    print()

    # ---------------- T4: seam reset ----------------
    print("=" * 100)
    print("T4 SEAM RESET: -y -> q- inside a line vs across an inline drawing")
    print("=" * 100)
    def seam_table(subset):
        tab = {"inside": {True: [0, 0], False: [0, 0]}, "across": {True: [0, 0], False: [0, 0]}}
        for kind, y, q, lang in pairs_in:
            if subset and lang != subset:
                continue
            tab[kind][y][0] += 1
            tab[kind][y][1] += int(q)
        return tab
    def report_seam(label, tab):
        out = {}
        for kind in ("inside", "across"):
            ny, cy = tab[kind][True]
            no, co = tab[kind][False]
            ry, ro = cy / ny if ny else float("nan"), co / no if no else float("nan")
            d = 100.0 * (ry - ro)
            z = z_prop(cy, ny, co, no)
            out[kind] = (ny, cy, no, co, d, z)
            print(f"  {label:8} {kind:6}: -y {cy}/{ny} = {pct(cy, ny):5.1f}% | not -y {co}/{no} = {pct(co, no):5.1f}% | "
                  f"excess {d:+5.1f} pp | z {z:+.1f}")
        return out
    seams = {}
    for label, subset in (("all", None), ("B", "B"), ("A", "A")):
        tab = seam_table(subset)
        seams[label] = report_seam(label, tab)
    after_q = [0, 0]
    line_q = [0, 0]
    for t in toks:
        if "after_draw" in t["tags"]:
            after_q[0] += 1
            after_q[1] += int(t["units"][0] == "q")
        if "first_line" in t["tags"]:
            line_q[0] += 1
            line_q[1] += int(t["units"][0] == "q")
    after_rate = pct(after_q[1], after_q[0])
    line_rate = pct(line_q[1], line_q[0])
    print(f"  baselines: after-drawing q-rate {after_q[1]}/{after_q[0]} = {after_rate:.1f}%; "
          f"first-word-of-line q-rate {line_q[1]}/{line_q[0]} = {line_rate:.1f}%")
    d_in = seams["all"]["inside"][4]
    d_ac = seams["all"]["across"][4]
    ac_rate = pct(seams["all"]["across"][1], seams["all"]["across"][0])
    print(f"  across-drawing q-rate after -y = {ac_rate:.1f}% vs after-drawing baseline {after_rate:.1f}% vs "
          f"inside continuation {pct(seams['all']['inside'][1], seams['all']['inside'][0]):.1f}%")
    # plant simulations
    nyi, cyi = seams["all"]["inside"][0], seams["all"]["inside"][1]
    noi, coi = seams["all"]["inside"][2], seams["all"]["inside"][3]
    nya, cya = seams["all"]["across"][0], seams["all"]["across"][1]
    noa, coa = seams["all"]["across"][2], seams["all"]["across"][3]
    p_oi, p_oa = coi / noi, coa / noa
    rng_p = random.Random(SEED_PLANT)
    def sim_plant(p_y_in, p_y_ac, n=1000):
        ok = 0
        for _ in range(n):
            c1 = sum(rng_p.random() < p_oi for _ in range(noi))
            c2 = sum(rng_p.random() < p_y_in for _ in range(nyi))
            c3 = sum(rng_p.random() < p_oa for _ in range(noa))
            c4 = sum(rng_p.random() < p_y_ac for _ in range(nya))
            di = 100.0 * (c2 / nyi - c1 / noi)
            da = 100.0 * (c4 / nya - c3 / noa)
            ok += classify_seam(di, da) == target
        return ok / n
    target = "reset"
    acc_reset = sim_plant(p_oi + 0.20, p_oa)
    target = "continued"
    acc_cont = sim_plant(p_oi + 0.20, p_oa + 0.20)
    target = "no seam"
    acc_null = sim_plant(p_oi, p_oa)
    print(f"  PLANT simulations (1000 draws): reset plant acc {acc_reset:.3f} (target 'reset'); "
          f"continuous plant acc {acc_cont:.3f} (target 'continued'); no-seam null acc {acc_null:.3f} (target 'no seam')")
    t4_controls_ok = (acc_reset >= 0.95 and acc_cont >= 0.95 and acc_null >= 0.95)
    cls_all = classify_seam(d_in, d_ac)
    cls_B = classify_seam(seams["B"]["inside"][4], seams["B"]["across"][4])
    cls_A = classify_seam(seams["A"]["inside"][4], seams["A"]["across"][4])
    print(f"  manuscript classification: all={cls_all!r}, B={cls_B!r}, A={cls_A!r}")
    print()

    # ---------------- verdict ----------------
    print("=" * 100)
    print("VERDICT (pre-registered rule)")
    print("=" * 100)
    controls_ok = (plant_turn_ok == len(PLANT_TURNS)) and (plant_place_ok == len(PLANT_PLACES)) and t1_plant_ok and t4_controls_ok
    t1_signal = (t1_rows["last_line"][0] >= 5.0 and t1_rows["last_line"][1] >= 3.0)
    t2_signal = (p_turn <= 0.01) or (p_place <= 0.01)
    t4_reset = (cls_all == "reset")
    print(f"  controls_ok={controls_ok} (turn plants {plant_turn_ok}/{len(PLANT_TURNS)}, places {plant_place_ok}/{len(PLANT_PLACES)}, "
          f"T1 home plant {t1_plant_ok}, T4 plants {t4_controls_ok})")
    print(f"  T1_signal={t1_signal} (last_line home diff {t1_rows['last_line'][0]:+.2f} pp, z {t1_rows['last_line'][1]:+.2f})")
    print(f"  T2_signal={t2_signal} (turn-scan p {p_turn:.4f}, pointer-scan p {p_place:.4f})")
    print(f"  T3_match={t3_match} (home inventory core {prof_home[0]:.1f}% / e-run {prof_home[1]:.1f}% vs "
          f"observed {stop_core:.1f}% / {stop_er:.1f}%)")
    print(f"  T4_reset={t4_reset} (classification {cls_all!r}; across excess {d_ac:+.1f} pp vs inside {d_in:+.1f} pp)")
    stop_part = (t1_signal or t2_signal) and t3_match
    if not controls_ok:
        verdict = "CONTROL FAILED"
    elif t4_reset and stop_part:
        verdict = "YES"
    elif t4_reset != stop_part:
        verdict = "PARTLY"
    else:
        verdict = "NO"
    print(f"  VERDICT: {verdict}")
    print(f"  (interpretation: the seam reset part {'holds' if t4_reset else 'does not hold'}; the fixed stop-setting "
          f"procedure for the stop loss {'holds' if stop_part else 'is not supported'})")
    print(f"  runtime {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
