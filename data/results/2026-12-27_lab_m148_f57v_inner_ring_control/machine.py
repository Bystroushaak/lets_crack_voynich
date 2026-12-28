#!/usr/bin/env python3
"""
M148: Testing Both Inner-Ring Control Modes on Literal `f57v` (Canonical Wheel Alphabet):
  - Part 0: Side-by-side anatomy of the 4 quarters of `f57v` (`R2` 4x17 rows, `R3` 4 beaks, `R4`, `R1`).
  - Part 1 (Mode A — Inner sign under finger re-aims the wheel):
      A1: Copy-jump rule (if anchor `A` sits over sign `g` on `R4`/`R2`, does `w_{t+1}` land near
          another copy of `g` on `R4`/`R2`?).
      A2: Beak-alignment rule (physically turning `R4`/`R2` so sign `g` under `A` aligns with black
          beak `v` at 308.5 deg — does `w_{t+1}` hit the newly aligned `R1+R3` sector?).
      A3: Rule-free general detector — does each `f57v` anchor word `A` steer `w_{t+1}` toward its
          OWN distinct clock sector (12 sectors / 4 quarters) MORE than `100x` **anchor-end-locked
          folio null** (matching exact `(folio, last_unit(w_t), has_bench(w_t))`, subtracting the
          known seam cleanly)?
      Calibrated by 100%-RT `PLANT_INNER_REAIM_A`.
  - Part 2 (Mode B — Inner rings hold a persistent 4-quarter mode across multiple words):
      Measures quarter-stickiness (autocorrelation of `f57v` quarter affinity at lags 1, 2, 3, 4
      both in continuous affinity and strict unique-quarter labels) on BOTH `R2`-row quarters and
      `R3`-beak quarters, against `100x` **within-line shuffle** AND **seam-locked folio null**.
      Also checks whether beak-adjacent words trigger quarter switches more often than normal words.
      Calibrated by 100%-RT `PLANT_QUARTER_RUNS_B` (holds one `f57v` quarter for 3-6 words, then switches).
"""

from __future__ import annotations

import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

VOYNICH_SCRIPTS = Path(__file__).resolve().parents[3] / "scripts"
if str(VOYNICH_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(VOYNICH_SCRIPTS))

from box import sources

BEAK_V_DEG = 308.55
# Exact 4-quarter boundaries from R2's four 17-item rows (`R2:0=309.3, R2:17=47.2, R2:34=136.3, R2:51=220.8`)
R2_Q_BOUNDS = [
    ("Q0 (R2r1 309-45d, blk v)", 306.0, 44.5),
    ("Q1 (R2r2 45-134d, red yf*)", 44.5, 134.0),
    ("Q2 (R2r3 134-219d, red vo*)", 134.0, 219.0),
    ("Q3 (R2r4 219-306d, qokar/@172)", 219.0, 306.0),
]
# Exact 4-quarter boundaries from R3's 4 beaks (`v=294, yf*=71, vo*=176, @172;=235`)
R3_Q_BOUNDS = [
    ("B0 (v 294d -> yf* 71d)", 294.0, 71.0),
    ("B1 (yf* 71d -> vo* 176d)", 71.0, 176.0),
    ("B2 (vo* 176d -> @172; 235d)", 176.0, 235.0),
    ("B3 (@172; 235d -> v 294d)", 235.0, 294.0),
]


def item_mid(it) -> float:
    s, e = float(it.start), float(it.end)
    if abs(e - s) > 180.0:
        return ((s + e + 360.0) / 2.0) % 360.0
    return (s + e) / 2.0


def item_units(it) -> tuple[str, ...]:
    return tuple(u[0][0] for u in it.units if u and u[0] and u[0][0])


def is_special(tok: str) -> bool:
    return tok.startswith("@") or tok in ("v", "vs", "vo", "yf", "x")


def ang_diff(a: float, b: float) -> float:
    return abs((a - b + 180.0) % 360.0 - 180.0)


def in_arc(ang: float, lo: float, hi: float) -> bool:
    a = ang % 360.0
    if lo < hi:
        return lo <= a < hi
    return a >= lo or a < hi


def unit_slices(units: tuple[str, ...], min_l: int = 2) -> set[tuple[str, ...]]:
    n = len(units)
    if n < min_l:
        return set()
    return {units[i:j] for i in range(n) for j in range(i + min_l, n + 1)}


def has_bench(units: tuple[str, ...]) -> int:
    return 1 if any(u in ("ch", "sh") or u.startswith("c") for u in units) else 0


def last_unit_cls(units: tuple[str, ...]) -> str:
    if not units:
        return ""
    u = units[-1]
    if u in ("y", "l", "r", "m", "s", "d", "o"):
        return u
    if u.endswith("n"):
        return "n"
    if u.endswith("l"):
        return "al"
    if u.endswith("r"):
        return "ar"
    return u[-1]


def load_wheel():
    rings = sources.wheel.rings()
    out = {}
    for rk in (1, 2, 3, 4):
        out[rk] = [(item_mid(it), it.text, item_units(it), bool(it.red), it.place) for it in rings[rk]]
    return out


def load_lines(reading: str = "zl") -> list[tuple[str, str, str, list[tuple[str, ...]]]]:
    text = sources.pages(reading=reading)
    by_loc: dict[tuple[str, str, str, str], list[tuple[str, ...]]] = defaultdict(list)
    order: list[tuple[str, str, str, str]] = []
    for w in text.words():
        rds = w.readings()
        if not rds or not rds[0]:
            continue
        k = (w.page, w.language, w.hand, w.locus)
        if k not in by_loc:
            order.append(k)
        by_loc[k].append(rds[0])
    return [(k[0], k[1], k[2], by_loc[k]) for k in order]


def print_part0_anatomy(wheel) -> None:
    print("\n=== PART 0: SIDE-BY-SIDE ANATOMY OF THE 4 QUARTERS OF `f57v` ===")
    print("  Four 17-item rows of R2 (comparing slot 0..16 across rows 1..4):")
    rows = [wheel[2][i * 17:(i + 1) * 17] for i in range(4)]
    diffs = []
    for pos in range(17):
        vals = [rows[r][pos][1] for r in range(4)]
        same = len(set(v.replace("?", "") for v in vals)) == 1
        mark = "  " if same else "!!"
        if not same:
            diffs.append((pos, vals))
        print(f"    slot {pos:2d}:  r1={vals[0]:<8} r2={vals[1]:<8} r3={vals[2]:<8} r4={vals[3]:<8} {mark}")
    print(f"  Summary: {17 - len(diffs)}/17 slots identical across all 4 R2 rows; differences at slots {[d[0] for d in diffs]}.")

    print("\n  Content of R1, R3, R4 inside each R2-row quarter:")
    for qname, lo, hi in R2_Q_BOUNDS:
        r1 = [t for a, t, _, _, _ in wheel[1] if in_arc(a, lo, hi)]
        r3 = [t + ("*" if red else "") for a, t, _, red, _ in wheel[3] if in_arc(a, lo, hi)]
        r4 = [t for a, t, _, _, _ in wheel[4] if in_arc(a, lo, hi)]
        print(f"  [{qname}]")
        print(f"    R1 ({len(r1):2d}): {' '.join(r1)}")
        print(f"    R3 ({len(r3):2d}): {' '.join(r3)}")
        print(f"    R4 ({len(r4):2d}): {' '.join(r4)}")


def build_sector_vocabs(wheel_134, centers: list[float], half_w: float = 25.0):
    res = []
    for c in centers:
        ex, sub = set(), set()
        for ang, txt, units, _, _ in wheel_134:
            if txt == "qokar":
                continue
            clean = tuple(u for u in units if not is_special(u))
            if len(clean) >= 2 and ang_diff(ang, c) <= half_w:
                ex.add(clean)
                sub |= unit_slices(clean, 2)
        res.append((ex, sub))
    return res


def build_quarter_vocabs(wheel_134, bounds: list[tuple[str, float, float]]):
    res = []
    for _, lo, hi in bounds:
        ex, sub = set(), set()
        for ang, txt, units, _, _ in wheel_134:
            if txt == "qokar":
                continue
            clean = tuple(u for u in units if not is_special(u))
            if len(clean) >= 2 and in_arc(ang, lo, hi):
                ex.add(clean)
                sub |= unit_slices(clean, 2)
        res.append((ex, sub))
    return res


def get_unique_anchors(wheel_134) -> dict[tuple[str, ...], float]:
    by_u: dict[tuple[str, ...], list[float]] = defaultdict(list)
    for ang, txt, units, _, _ in wheel_134:
        clean = tuple(u for u in units if not is_special(u))
        if len(clean) >= 2:
            by_u[clean].append(ang)
    return {
        u: angs[0]
        for u, angs in by_u.items()
        if max(ang_diff(a, angs[0]) for a in angs) <= 25.0
    }


def build_plant_reaim_a(lines, wheel, wheel_134, anchors, seed: int = 1481):
    """
    100%-RT Mode A calibration:
      When an anchor word `A` appears at angle `ang`, look directly under it on `R4` (nearest sign `g`).
      Jump to another copy of `g` on `R4` (or if `g` is unique, align `g` to black beak `v` at 308.5d),
      and draw `w_{t+1}` from `R1+R3` around that target angle (50% of anchor occurrences).
    """
    rng = random.Random(seed)
    r4_items = [(ang, txt.replace("?", "")) for ang, txt, _, _, _ in wheel[4]]
    r4_by_sym: dict[str, list[float]] = defaultdict(list)
    for ang, sym in r4_items:
        r4_by_sym[sym].append(ang)

    target_pools: dict[tuple[str, ...], list[tuple[str, ...]]] = {}
    for a, ang in anchors.items():
        g_ang, g_sym = min(r4_items, key=lambda x: ang_diff(x[0], ang))
        others = [x for x in r4_by_sym[g_sym] if ang_diff(x, g_ang) > 20.0]
        if others:
            tgt = others[0]
        else:
            tgt = (BEAK_V_DEG + (ang - g_ang)) % 360.0
        ex, sub = build_sector_vocabs(wheel_134, [tgt], half_w=22.0)[0]
        target_pools[a] = sorted(ex) or sorted(sub)

    out = []
    for folio, lang, hand, ws in lines:
        enc = list(ws)
        undo = []
        for i in range(len(ws) - 1):
            a = ws[i]
            if a in target_pools and target_pools[a] and rng.random() < 0.50:
                repl = target_pools[a][i % len(target_pools[a])]
                enc[i + 1] = repl
                undo.append((i + 1, ws[i + 1]))
        dec = list(enc)
        for idx, orig in reversed(undo):
            dec[idx] = orig
        assert dec == ws, "PLANT_INNER_REAIM_A round-trip failed"
        out.append((folio, lang, hand, enc))
    return out


def run_part1_mode_a(label: str, lines, wheel, wheel_134, anchors, n_null: int = 100, seed: int = 42) -> None:
    print(f"\n=== PART 1 (MODE A — INNER SIGN RE-AIMS WHEEL): {label} ===")
    r4_items = [(ang, txt.replace("?", "")) for ang, txt, _, _, _ in wheel[4]]
    r2_items = [(ang, txt.replace("?", "")) for ang, txt, _, _, _ in wheel[2]]
    r4_by_sym = defaultdict(list)
    for ang, sym in r4_items:
        r4_by_sym[sym].append(ang)
    r2_by_sym = defaultdict(list)
    for ang, sym in r2_items:
        r2_by_sym[sym].append(ang)

    # Precompute rule-target slice vocabs per anchor
    a1_r4_voc: dict[tuple[str, ...], set[tuple[str, ...]]] = {}
    a1_r2_voc: dict[tuple[str, ...], set[tuple[str, ...]]] = {}
    a2_v_voc: dict[tuple[str, ...], set[tuple[str, ...]]] = {}

    for a, ang in anchors.items():
        g4_ang, g4 = min(r4_items, key=lambda x: ang_diff(x[0], ang))
        oth4 = [x for x in r4_by_sym[g4] if ang_diff(x, g4_ang) > 20.0]
        if oth4:
            voc = set()
            for oang in oth4:
                _, s = build_sector_vocabs(wheel_134, [oang], half_w=22.0)[0]
                voc |= s
            a1_r4_voc[a] = voc

        g2_ang, g2 = min(r2_items, key=lambda x: ang_diff(x[0], ang))
        oth2 = [x for x in r2_by_sym[g2] if ang_diff(x, g2_ang) > 20.0]
        if oth2:
            voc = set()
            for oang in oth2:
                _, s = build_sector_vocabs(wheel_134, [oang], half_w=20.0)[0]
                voc |= s
            a1_r2_voc[a] = voc

        # A2: physically rotate inner ring so g4 aligns with black beak v (308.5d),
        # read R1+R3 at the shifted position of v relative to g4 (`(2*BEAK_V_DEG - g4_ang) % 360`)
        shifted_ang = (2.0 * BEAK_V_DEG - g4_ang) % 360.0
        _, s_v = build_sector_vocabs(wheel_134, [shifted_ang], half_w=22.0)[0]
        a2_v_voc[a] = s_v

    # Build anchor-end-locked pools: `(folio, last_unit_cls(w_t), has_bench(w_t)) -> list of actual w_{t+1}`
    next_by_prev_key: dict[tuple[str, str, int], list[tuple[str, ...]]] = defaultdict(list)
    anchor_pairs: list[tuple[tuple[str, ...], tuple[str, str, int], tuple[str, ...]]] = []
    anchor_cnt = Counter()

    for folio, _, _, ws in lines:
        for i in range(len(ws) - 1):
            wt, wn = ws[i], ws[i + 1]
            pk = (folio, last_unit_cls(wt), has_bench(wt))
            next_by_prev_key[pk].append(wn)
            if wt in anchors:
                anchor_cnt[wt] += 1
                anchor_pairs.append((wt, pk, wn))

    if len(anchor_pairs) < 40:
        print(f"  (too few anchor pairs: {len(anchor_pairs)})")
        return

    sl_cache: dict[tuple[str, ...], set[tuple[str, ...]]] = {}

    def get_sl(u: tuple[str, ...]) -> set[tuple[str, ...]]:
        s = sl_cache.get(u)
        if s is None:
            s = unit_slices(u, 2)
            sl_cache[u] = s
        return s

    rng = random.Random(seed)

    def eval_rule(rname: str, voc_map: dict[tuple[str, ...], set[tuple[str, ...]]]) -> None:
        sub_pairs = [(a, pk, wn) for a, pk, wn in anchor_pairs if a in voc_map and voc_map[a]]
        if len(sub_pairs) < 30:
            print(f"  {rname:<38}: too few pairs ({len(sub_pairs)})")
            return
        m = len(sub_pairs)
        real_h = 100.0 * sum(1 for a, _, wn in sub_pairs if get_sl(wn) & voc_map[a]) / m
        nulls = []
        for _ in range(n_null):
            h = 0
            for a, pk, _ in sub_pairs:
                pool = next_by_prev_key[pk]
                cand = pool[rng.randrange(len(pool))]
                if get_sl(cand) & voc_map[a]:
                    h += 1
            nulls.append(100.0 * h / m)
        mu = sum(nulls) / n_null
        sd = math.sqrt(sum((x - mu) ** 2 for x in nulls) / n_null)
        z = (real_h - mu) / sd if sd > 1e-9 else 0.0
        p = sum(1 for x in nulls if x >= real_h - 1e-9)
        print(f"  {rname:<38} (n={m:4d}): real={real_h:5.2f}% vs null={mu:5.2f}% (d={real_h-mu:+5.2f}, z={z:+6.2f}, p={p:3d}/{n_null})")

    eval_rule("A1a: R4 copy-jump under anchor", a1_r4_voc)
    eval_rule("A1b: R2 copy-jump under anchor", a1_r2_voc)
    eval_rule("A2 : R4 sign aligned to beak v", a2_v_voc)

    # A3: Rule-free general test — MI / chi2 between anchor identity (top anchors n>=15) and 12 clock sectors of w_{t+1}
    top_anchors = [a for a, c in anchor_cnt.most_common(20) if c >= 12]
    a_idx = {a: i for i, a in enumerate(top_anchors)}
    sub_a3 = [(a_idx[a], pk, wn) for a, pk, wn in anchor_pairs if a in a_idx]
    if len(top_anchors) < 4 or len(sub_a3) < 60:
        print(f"  A3  rule-free anchor->sector MI       : too few top anchors ({len(top_anchors)})")
        return

    clock_vocs = build_sector_vocabs(wheel_134, [i * 30.0 for i in range(12)], half_w=25.0)
    q_vocs = build_quarter_vocabs(wheel_134, R2_Q_BOUNDS)
    clk_cache: dict[tuple[str, ...], list[int]] = {}
    q_cache: dict[tuple[str, ...], list[int]] = {}

    def get_clk(u: tuple[str, ...]) -> list[int]:
        v = clk_cache.get(u)
        if v is None:
            sl = get_sl(u)
            v = [1 if (sl & sub) else 0 for _, sub in clock_vocs]
            clk_cache[u] = v
        return v

    def get_qv(u: tuple[str, ...]) -> list[int]:
        v = q_cache.get(u)
        if v is None:
            sl = get_sl(u)
            v = [1 if (sl & sub) else 0 for _, sub in q_vocs]
            q_cache[u] = v
        return v

    k_a = len(top_anchors)

    def calc_chi2_stat(items_list, vec_fn, n_bins: int) -> float:
        # Sum over bins of chi-squared heterogeneity across anchors
        a_tot = [0] * k_a
        mat = [[0] * n_bins for _ in range(k_a)]
        bin_tot = [0] * n_bins
        tot = len(items_list)
        for ai, u in items_list:
            a_tot[ai] += 1
            vec = vec_fn(u)
            for b in range(n_bins):
                if vec[b]:
                    mat[ai][b] += 1
                    bin_tot[b] += 1
        chi2 = 0.0
        for b in range(n_bins):
            p_b = bin_tot[b] / tot
            if p_b <= 0.0 or p_b >= 1.0:
                continue
            for ai in range(k_a):
                if a_tot[ai] == 0:
                    continue
                exp = a_tot[ai] * p_b
                var = exp * (1.0 - p_b)
                if var > 1e-9:
                    chi2 += (mat[ai][b] - exp) ** 2 / var
        return chi2

    for tname, vfn, nb in [("A3a: Rule-free anchor -> 12 sectors", get_clk, 12), ("A3b: Rule-free anchor -> 4 quarters", get_qv, 4)]:
        real_stat = calc_chi2_stat([(ai, wn) for ai, _, wn in sub_a3], vfn, nb)
        null_stats = []
        for _ in range(n_null):
            sim = []
            for ai, pk, _ in sub_a3:
                pool = next_by_prev_key[pk]
                sim.append((ai, pool[rng.randrange(len(pool))]))
            null_stats.append(calc_chi2_stat(sim, vfn, nb))
        mu = sum(null_stats) / n_null
        sd = math.sqrt(sum((x - mu) ** 2 for x in null_stats) / n_null)
        z = (real_stat - mu) / sd if sd > 1e-9 else 0.0
        p = sum(1 for x in null_stats if x >= real_stat - 1e-9)
        print(
            f"  {tname:<38} (A={k_a:2d}, n={len(sub_a3):4d}): "
            f"chi2={real_stat:7.1f} vs seam-null={mu:7.1f} (z={z:+6.2f}, p={p:3d}/{n_null})"
        )


def build_plant_quarter_runs_b(lines, wheel_134, bounds, seed: int = 1482):
    """
    100%-RT Mode B calibration:
      Inner ring holds one of the 4 `f57v` quarters `q` for a run of 3..6 words,
      injecting a slice/word from quarter `q` into 55% of words during that run, then switches quarter.
    """
    rng = random.Random(seed)
    q_vocs = build_quarter_vocabs(wheel_134, bounds)
    # Prefer slices unique to each quarter so calibration clearly reflects quarter state
    all_subs = [sub for _, sub in q_vocs]
    uniq_pools = []
    for q in range(4):
        other = set().union(*(all_subs[j] for j in range(4) if j != q))
        ex = sorted(q_vocs[q][0])
        unq = sorted(all_subs[q] - other)
        uniq_pools.append(ex + unq[:40])

    out = []
    for folio, lang, hand, ws in lines:
        enc = list(ws)
        undo = []
        q = rng.randrange(4)
        rem = rng.randint(3, 6)
        for i, u in enumerate(ws):
            if rem <= 0:
                q = (q + rng.randint(1, 3)) % 4
                rem = rng.randint(3, 6)
            rem -= 1
            if uniq_pools[q] and rng.random() < 0.55:
                piece = uniq_pools[q][i % len(uniq_pools[q])]
                enc[i] = piece
                undo.append((i, u))
        dec = list(enc)
        for idx, orig in reversed(undo):
            dec[idx] = orig
        assert dec == ws, "PLANT_QUARTER_RUNS_B round-trip failed"
        out.append((folio, lang, hand, enc))
    return out


def run_part2_mode_b(label: str, lines, wheel, wheel_134, bounds_name: str, bounds, n_null: int = 100, seed: int = 55) -> None:
    q_vocs = build_quarter_vocabs(wheel_134, bounds)
    all_subs = [sub for _, sub in q_vocs]
    uniq_subs = [all_subs[q] - set().union(*(all_subs[j] for j in range(4) if j != q)) for q in range(4)]

    # Classify each word:
    #   - vec4: 4-bit vector of whether word hits UNIQUE slices of quarter q (eliminates trivial all-quarter overlap!)
    #   - dom_q: single quarter index 0..3 if word hits exactly ONE quarter's unique slices, else -1
    dom_cache: dict[tuple[str, ...], int] = {}
    vec_cache: dict[tuple[str, ...], tuple[int, int, int, int]] = {}

    def classify(u: tuple[str, ...]) -> tuple[int, tuple[int, int, int, int]]:
        d = dom_cache.get(u)
        if d is not None:
            return d, vec_cache[u]
        sl = unit_slices(u, 2)
        v = (
            1 if (sl & uniq_subs[0]) else 0,
            1 if (sl & uniq_subs[1]) else 0,
            1 if (sl & uniq_subs[2]) else 0,
            1 if (sl & uniq_subs[3]) else 0,
        )
        s = sum(v)
        d = v.index(1) if s == 1 else -1
        dom_cache[u] = d
        vec_cache[u] = v
        return d, v

    # Beak-adjacent words on f57v (`v 294/308, yf* 71, vo* 176, @172; 235`, +-12 deg)
    beak_angs = [294.0, 308.5, 70.9, 176.3, 235.2]
    beak_words = set()
    for ang, txt, units, _, _ in wheel_134:
        clean = tuple(u for u in units if not is_special(u))
        if len(clean) >= 2 and any(ang_diff(ang, ba) <= 15.0 for ba in beak_angs):
            beak_words.add(clean)

    line_seqs = []
    q_counts = Counter()
    # Seam-locked within-folio pools by `(folio, last_unit_cls(prev), has_bench(prev))` and `(folio, last_unit_cls(w), has_bench(w))`
    pool_by_self: dict[tuple[str, str, int], list[int]] = defaultdict(list)
    for folio, _, _, ws in lines:
        if len(ws) < 3:
            continue
        seq = []
        for u in ws:
            d, _ = classify(u)
            if d >= 0:
                q_counts[d] += 1
            pool_by_self[(folio, last_unit_cls(u), has_bench(u))].append(d)
            seq.append((d, (folio, last_unit_cls(u), has_bench(u)), u in beak_words))
        line_seqs.append(seq)

    tot_labeled = sum(q_counts.values())
    print(f"\n=== PART 2 (MODE B — PERSISTENT 4-QUARTER STATE [{bounds_name}]): {label} (lines={len(line_seqs)}, unique-Q words={tot_labeled}) ===")
    if tot_labeled < 80:
        print("  (too few quarter-labeled words)")
        return
    q_dist = ", ".join(f"Q{q}:{100.0*q_counts[q]/tot_labeled:.1f}%" for q in range(4))
    print(f"  Unique-quarter word shares: {q_dist}")

    def lag_same_rate(seqs, lag: int) -> tuple[float, int]:
        same = 0
        tot = 0
        for seq in seqs:
            n = len(seq)
            for i in range(n - lag):
                a, b = seq[i][0], seq[i + lag][0]
                if a >= 0 and b >= 0:
                    tot += 1
                    if a == b:
                        same += 1
        return (100.0 * same / tot if tot else 0.0), tot

    rng = random.Random(seed)
    print(f"  {'Lag':<6} {'Pairs':>6} | {'Real%':>6} | {'InLineShuf%':>11} {'zShuf':>7} {'pShuf':>7} | {'SeamNull%':>9} {'zSeam':>7} {'pSeam':>7}")
    print("  " + "-" * 78)
    for lag in (1, 2, 3, 4):
        real_r, n_pairs = lag_same_rate(line_seqs, lag)
        if n_pairs < 30:
            continue
        shuf_vals = []
        seam_vals = []
        for _ in range(n_null):
            # Null 1: within-line shuffle (preserves exact line composition & folio topic)
            sh_same = 0
            sh_tot = 0
            for seq in line_seqs:
                ds = [x[0] for x in seq]
                rng.shuffle(ds)
                for i in range(len(ds) - lag):
                    a, b = ds[i], ds[i + lag]
                    if a >= 0 and b >= 0:
                        sh_tot += 1
                        if a == b:
                            sh_same += 1
            shuf_vals.append(100.0 * sh_same / sh_tot if sh_tot else 0.0)

            # Null 2: seam-locked within-folio replacement (preserves folio + word ending/bench class at each slot)
            sm_same = 0
            sm_tot = 0
            for seq in line_seqs:
                sim_d = [pool_by_self[x[1]][rng.randrange(len(pool_by_self[x[1]]))] for x in seq]
                for i in range(len(sim_d) - lag):
                    a, b = sim_d[i], sim_d[i + lag]
                    if a >= 0 and b >= 0:
                        sm_tot += 1
                        if a == b:
                            sm_same += 1
            seam_vals.append(100.0 * sm_same / sm_tot if sm_tot else 0.0)

        mu1 = sum(shuf_vals) / n_null
        sd1 = math.sqrt(sum((x - mu1) ** 2 for x in shuf_vals) / n_null)
        z1 = (real_r - mu1) / sd1 if sd1 > 1e-9 else 0.0
        p1 = sum(1 for x in shuf_vals if x >= real_r - 1e-9)

        mu2 = sum(seam_vals) / n_null
        sd2 = math.sqrt(sum((x - mu2) ** 2 for x in seam_vals) / n_null)
        z2 = (real_r - mu2) / sd2 if sd2 > 1e-9 else 0.0
        p2 = sum(1 for x in seam_vals if x >= real_r - 1e-9)
        print(
            f"  lag {lag:<2} {n_pairs:>6} | {real_r:5.2f}% | {mu1:10.2f}% {z1:+7.2f} {p1:>3}/{n_null} | "
            f"{mu2:8.2f}% {z2:+7.2f} {p2:>3}/{n_null}"
        )

    # Check if beak-adjacent words trigger quarter switch between w_{t-1} and w_{t+1}
    sw_beak, tot_beak = 0, 0
    sw_norm, tot_norm = 0, 0
    for seq in line_seqs:
        for i in range(1, len(seq) - 1):
            ql, qr = seq[i - 1][0], seq[i + 1][0]
            if ql < 0 or qr < 0:
                continue
            if seq[i][2]:
                tot_beak += 1
                if ql != qr:
                    sw_beak += 1
            else:
                tot_norm += 1
                if ql != qr:
                    sw_norm += 1
    if tot_beak >= 15 and tot_norm >= 30:
        pb = 100.0 * sw_beak / tot_beak
        pn = 100.0 * sw_norm / tot_norm
        print(f"  Quarter-switch rate across beak-word vs normal word: beak={pb:.1f}% (n={tot_beak}) vs normal={pn:.1f}% (n={tot_norm})")


def main() -> None:
    print("=" * 100)
    print("M148: BOTH INNER-RING CONTROL MODES ON LITERAL `f57v` (A: SIGN-UNDER-FINGER RE-AIM, B: 4-QUARTER STATE)")
    print("=" * 100)

    wheel = load_wheel()
    wheel_134 = [x for rk in (1, 3, 4) for x in wheel[rk]]
    print_part0_anatomy(wheel)

    zl = load_lines("zl")
    it = load_lines("it")
    b_zl = [r for r in zl if r[1] == "B"]
    b_it = [r for r in it if r[1] == "B"]
    a_zl = [r for r in zl if r[1] == "A"]
    hand5 = [r for r in zl if r[2] == "5"]
    hand4 = [r for r in zl if r[2] == "4"]

    anchors = get_unique_anchors(wheel_134)
    print(f"\nLoaded unique f57v anchors: {len(anchors)}")

    # PART 1: Mode A
    plant_a = build_plant_reaim_a(b_zl, wheel, wheel_134, anchors)
    run_part1_mode_a("PLANT_INNER_REAIM_A (100% RT calibration)", plant_a, wheel, wheel_134, anchors, n_null=80)
    run_part1_mode_a("REAL_B_ZL (full)", b_zl, wheel, wheel_134, anchors, n_null=100)
    run_part1_mode_a("REAL_B_IT (full)", b_it, wheel, wheel_134, anchors, n_null=100)
    run_part1_mode_a("REAL_A_ZL (full)", a_zl, wheel, wheel_134, anchors, n_null=100)

    # PART 2: Mode B (R2-row quarters + R3-beak quarters)
    plant_b = build_plant_quarter_runs_b(b_zl, wheel_134, R2_Q_BOUNDS)
    run_part2_mode_b("PLANT_QUARTER_RUNS_B (3-6w runs, 100% RT)", plant_b, wheel, wheel_134, "R2_ROWS", R2_Q_BOUNDS, n_null=80)
    run_part2_mode_b("REAL_B_ZL (full)", b_zl, wheel, wheel_134, "R2_ROWS", R2_Q_BOUNDS, n_null=100)
    run_part2_mode_b("REAL_B_IT (full)", b_it, wheel, wheel_134, "R2_ROWS", R2_Q_BOUNDS, n_null=100)
    run_part2_mode_b("REAL_A_ZL (full)", a_zl, wheel, wheel_134, "R2_ROWS", R2_Q_BOUNDS, n_null=100)
    run_part2_mode_b("HAND5 (f57r+f58+f66r)", hand5, wheel, wheel_134, "R2_ROWS", R2_Q_BOUNDS, n_null=100)
    run_part2_mode_b("HAND4 (f67-f73)", hand4, wheel, wheel_134, "R2_ROWS", R2_Q_BOUNDS, n_null=100)

    run_part2_mode_b("REAL_B_ZL (full)", b_zl, wheel, wheel_134, "R3_BEAKS", R3_Q_BOUNDS, n_null=100)
    run_part2_mode_b("REAL_B_IT (full)", b_it, wheel, wheel_134, "R3_BEAKS", R3_Q_BOUNDS, n_null=100)
    run_part2_mode_b("REAL_A_ZL (full)", a_zl, wheel, wheel_134, "R3_BEAKS", R3_Q_BOUNDS, n_null=100)


if __name__ == "__main__":
    main()
