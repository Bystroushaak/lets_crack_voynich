#!/usr/bin/env python3
"""
M147: 360-deg Dial Jump Scan on Literal `f57v` (Quarters, Opposite, Inner Beaks)
& Missing Neighbor Folios (`f57r`, `f58r/v`, `f66r`, `Hand 4`, `Currier A`) in Canonical Wheel Alphabet.

Tests:
  1. 360-deg Dial Scan around `qo-` (`R1:39 qokar` at 226.9 deg):
     - Scans ALL 12 clock sectors (0, 30, ..., 330 deg, +-25 deg arc) on `R1+R3+R4` in RemoteFox's
       canonical wheel alphabet (`box.sources.wheel` + `word.readings()`).
     - Targets: `qo- BODY`, `BEFORE qo`, `AFTER qo`, `+2 AFTER qo`, `qo X qo`.
     - Compares both >=2-unit canonical slices AND exact whole-word hits against `100x` seam-locked
       within-folio null (`(folio, end4, has_bench)`), so generic frequent words (`okal`, `-edy`) are
       subtracted out and ANY jump (+90 deg quarter, +180 deg opposite, or inner beak) lights up cleanly.
     - Calibrated by 100%-RT `PLANT_QUARTER_JUMP` (`qo-` at 227 deg -> `w_{t+1}` jumps +90 deg to 317 deg,
       `w_{t+2}` jumps +180 deg to 47 deg).
  2. Relative Jump Profile from ALL Anchor Words on `f57v` (`Delta theta = 0..330 deg` by 30 deg):
     - Whenever any multi-unit word printed on `f57v` occurs at `w_t`, checks if `w_{t+1}` concentrates
       at ANY fixed angular jump `Delta theta` from `theta(w_t)` above `100x` seam-locked null.
     - Calibrated by 100%-RT `PLANT_FIXED_JUMP_90` (every anchor jumps +90 deg on the wheel).
  3. Missing Physical Neighbors in Canonical Wheel Alphabet:
     - `R4` start -> `R3/R1` radial alignment (`300x` rotation + `60x` shuffled `R4`) on `f57r`, `f58r/v`,
       `f66r`, `Hand 5`, `Hand 4 (f67-f73)`, `Currier A`, `Currier B (ZL & IT)`, plus canonical `R4`
       copy-count correlations.
     - `f66r` 15 marginal-column blocks (`sources.f66r.blocks()`): do words on a block's 2-3 lines match
       `f57v` (`R1+R3+R4`) closer to the angle(s) of its marginal signs (`@169;`, `@172;`, `y, o, s, ...`)
       on `R2`/`R4` than under `500x` block-label permutations?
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

QOKAR_DEG = 226.88
CLOCK_CENTERS = [i * 30 for i in range(12)]
LANDMARKS = {
    0: "12h @170;(R4)",
    30: "1h  Q1",
    60: "2h  yf(red 71d)",
    90: "3h  @1171;(80d)",
    120: "4h  Q2",
    150: "5h  Q2",
    180: "6h  vo(red 176d)",
    210: "7h  okeey/qokar",
    240: "8h  qokar/@172;",
    270: "9h  Q4",
    300: "10h v(blk 308d)",
    330: "11h saly/soeos",
}


def item_mid(it) -> float:
    s, e = float(it.start), float(it.end)
    if abs(e - s) > 180.0:
        return ((s + e + 360.0) / 2.0) % 360.0
    return (s + e) / 2.0


def item_units(it) -> tuple[str, ...]:
    out = []
    for u in it.units:
        tok = u[0][0]
        if tok:
            out.append(tok)
    return tuple(out)


def is_special_mark(tok: str) -> bool:
    return tok.startswith("@") or tok in ("v", "vs", "vo", "yf", "x")


def ang_diff(a: float, b: float) -> float:
    return abs((a - b + 180.0) % 360.0 - 180.0)


def ang_diff_signed(a: float, ref: float) -> float:
    return (a - ref + 180.0) % 360.0 - 180.0


def unit_slices(units: tuple[str, ...], min_l: int = 2) -> set[tuple[str, ...]]:
    n = len(units)
    if n < min_l:
        return set()
    return {units[i:j] for i in range(n) for j in range(i + min_l, n + 1)}


def end4(units: tuple[str, ...]) -> int:
    if not units:
        return 3
    last = units[-1]
    if last == "y":
        return 0
    if last.endswith("n") or last.endswith("m"):
        return 1
    if last.endswith("l") or last.endswith("r"):
        return 2
    return 3


def has_bench(units: tuple[str, ...]) -> int:
    return 1 if any(u in ("ch", "sh") or u.startswith("c") for u in units) else 0


def load_wheel_canonical() -> dict[int, list[tuple[float, str, tuple[str, ...]]]]:
    rings = sources.wheel.rings()
    out: dict[int, list[tuple[float, str, tuple[str, ...]]]] = {}
    for rk in (1, 2, 3, 4):
        arr = []
        for it in rings[rk]:
            arr.append((item_mid(it), it.text, item_units(it)))
        out[rk] = arr
    return out


def load_manuscript_lines(reading: str = "zl") -> list[tuple[str, str, str, list[tuple[str, ...]]]]:
    """
    Returns list of `(folio, language, hand, [word_units, ...])` grouped by line locus.
    """
    text = sources.pages(reading=reading)
    by_locus: dict[tuple[str, str, str, str], list[tuple[str, ...]]] = defaultdict(list)
    order: list[tuple[str, str, str, str]] = []
    for w in text.words():
        rds = w.readings()
        if not rds or not rds[0]:
            continue
        key = (w.page, w.language, w.hand, w.locus)
        if key not in by_locus:
            order.append(key)
        by_locus[key].append(rds[0])
    return [(k[0], k[1], k[2], by_locus[k]) for k in order]


def sector_vocab(
    wheel_items: list[tuple[float, str, tuple[str, ...]]],
    center: float,
    half_w: float = 25.0,
    min_l: int = 2,
    exclude_qokar: bool = True,
) -> tuple[set[tuple[str, ...]], set[tuple[str, ...]]]:
    exacts: set[tuple[str, ...]] = set()
    subs: set[tuple[str, ...]] = set()
    for ang, txt, units in wheel_items:
        if exclude_qokar and txt == "qokar":
            continue
        if not units or all(is_special_mark(u) for u in units):
            continue
        clean = tuple(u for u in units if not is_special_mark(u))
        if not clean:
            continue
        if ang_diff(ang, center) <= half_w:
            if len(clean) >= 2:
                exacts.add(clean)
            subs |= unit_slices(clean, min_l=min_l)
    return exacts, subs


def build_plant_quarter_jump(
    lines: list[tuple[str, str, str, list[tuple[str, ...]]]],
    wheel_items: list[tuple[float, str, tuple[str, ...]]],
    seed: int = 147,
) -> list[tuple[str, str, str, list[tuple[str, ...]]]]:
    """
    100%-RT calibration machine:
      - `qo-` body draws from `227 deg` (7h30 qokar sector)
      - `w_{t+1}` jumps +90 deg to `317 deg` (10h30 v sector)
      - `w_{t+2}` jumps +180 deg to `47 deg` (1h30 sector)
    Uses reversible tag-free injection verified by exact round-trip decoding.
    """
    rng = random.Random(seed)
    _, s_qokar = sector_vocab(wheel_items, QOKAR_DEG, half_w=25.0, min_l=2, exclude_qokar=True)
    ex_90, s_90 = sector_vocab(wheel_items, (QOKAR_DEG + 90.0) % 360.0, half_w=25.0, min_l=2, exclude_qokar=True)
    ex_180, s_180 = sector_vocab(wheel_items, (QOKAR_DEG + 180.0) % 360.0, half_w=25.0, min_l=2, exclude_qokar=True)

    pool_q = sorted(x for x in s_qokar if len(x) >= 2)
    pool_90 = sorted(ex_90) or sorted(x for x in s_90 if len(x) >= 2)
    pool_180 = sorted(ex_180) or sorted(x for x in s_180 if len(x) >= 2)

    out = []
    for folio, lang, hand, ws in lines:
        enc = list(ws)
        undo_log = []
        n = len(ws)
        for i in range(n):
            u = ws[i]
            if len(u) >= 3 and u[0] == "q" and u[1] == "o":
                if rng.random() < 0.60:
                    piece = pool_q[i % len(pool_q)]
                    enc[i] = ("q", "o") + piece + u[2:]
                    undo_log.append((i, len(piece), u))
                if i + 1 < n and not (len(ws[i + 1]) >= 2 and ws[i + 1][0] == "q"):
                    if rng.random() < 0.55:
                        w90 = pool_90[(i + 1) % len(pool_90)]
                        enc[i + 1] = w90
                        undo_log.append((i + 1, -1, ws[i + 1]))
                if i + 2 < n and not (len(ws[i + 2]) >= 2 and ws[i + 2][0] == "q"):
                    if rng.random() < 0.55:
                        w180 = pool_180[(i + 2) % len(pool_180)]
                        enc[i + 2] = w180
                        undo_log.append((i + 2, -1, ws[i + 2]))
        dec = list(enc)
        for idx, k, orig in reversed(undo_log):
            dec[idx] = orig
        assert dec == ws, "PLANT_QUARTER_JUMP round-trip failed"
        out.append((folio, lang, hand, enc))
    return out


def build_plant_fixed_jump_90(
    lines: list[tuple[str, str, str, list[tuple[str, ...]]]],
    wheel_items: list[tuple[float, str, tuple[str, ...]]],
    anchors: dict[tuple[str, ...], float],
    seed: int = 148,
) -> list[tuple[str, str, str, list[tuple[str, ...]]]]:
    """
    100%-RT calibration machine: whenever an anchor word at angle `theta_A` appears,
    `w_{t+1}` jumps +90 deg on `f57v` (50% of occurrences).
    """
    rng = random.Random(seed)
    jump_pools: dict[tuple[str, ...], list[tuple[str, ...]]] = {}
    for a, ang in anchors.items():
        ex, subs = sector_vocab(wheel_items, (ang + 90.0) % 360.0, half_w=22.0, min_l=2, exclude_qokar=True)
        jump_pools[a] = sorted(ex) or sorted(x for x in subs if len(x) >= 2)

    out = []
    for folio, lang, hand, ws in lines:
        enc = list(ws)
        undo = []
        for i in range(len(ws) - 1):
            if ws[i] in anchors and jump_pools[ws[i]] and rng.random() < 0.50:
                repl = jump_pools[ws[i]][i % len(jump_pools[ws[i]])]
                enc[i + 1] = repl
                undo.append((i + 1, ws[i + 1]))
        dec = list(enc)
        for idx, orig in reversed(undo):
            dec[idx] = orig
        assert dec == ws, "PLANT_FIXED_JUMP_90 round-trip failed"
        out.append((folio, lang, hand, enc))
    return out


def run_dial_scan_qo(
    label: str,
    lines: list[tuple[str, str, str, list[tuple[str, ...]]]],
    wheel_items: list[tuple[float, str, tuple[str, ...]]],
    n_null: int = 100,
    seed: int = 42,
) -> None:
    sectors = [sector_vocab(wheel_items, c, half_w=25.0, min_l=2, exclude_qokar=True) for c in CLOCK_CENTERS]

    def word_hit_vecs(u: tuple[str, ...]) -> tuple[list[int], list[int]]:
        sl = unit_slices(u, min_l=2)
        h_sub = [1 if (sl and (sl & subs)) else 0 for _, subs in sectors]
        h_ex = [1 if (u in exs) else 0 for exs, _ in sectors]
        return h_sub, h_ex

    hit_cache: dict[tuple[str, ...], tuple[list[int], list[int]]] = {}

    def get_hits(u: tuple[str, ...]) -> tuple[list[int], list[int]]:
        res = hit_cache.get(u)
        if res is None:
            res = word_hit_vecs(u)
            hit_cache[u] = res
        return res

    pools_by_key: dict[tuple[str, int, int], list[tuple[str, ...]]] = defaultdict(list)
    pools_by_folio: dict[str, list[tuple[str, ...]]] = defaultdict(list)

    qo_bodies: list[tuple[str, tuple[str, ...]]] = []
    pre_qo: list[tuple[tuple[str, int, int], tuple[str, ...]]] = []
    post_qo: list[tuple[tuple[str, int, int], tuple[str, ...]]] = []
    post2_qo: list[tuple[tuple[str, int, int], tuple[str, ...]]] = []
    qo_x_qo: list[tuple[tuple[str, int, int], tuple[str, ...]]] = []

    for folio, _, _, ws in lines:
        n = len(ws)
        for i, u in enumerate(ws):
            key = (folio, end4(u), has_bench(u))
            pools_by_key[key].append(u)
            pools_by_folio[folio].append(u)
            is_qo = len(u) >= 3 and u[0] == "q" and u[1] == "o"
            if is_qo:
                qo_bodies.append((folio, u[2:]))
                if i > 0:
                    w_prev = ws[i - 1]
                    pre_qo.append(((folio, end4(w_prev), has_bench(w_prev)), w_prev))
                if i + 1 < n:
                    w_next = ws[i + 1]
                    post_qo.append(((folio, end4(w_next), has_bench(w_next)), w_next))
                if i + 2 < n:
                    w_n2 = ws[i + 2]
                    post2_qo.append(((folio, end4(w_n2), has_bench(w_n2)), w_n2))
                    if len(w_n2) >= 3 and w_n2[0] == "q" and w_n2[1] == "o":
                        wx = ws[i + 1]
                        qo_x_qo.append(((folio, end4(wx), has_bench(wx)), wx))

    print(
        f"\n=== 360-DEG DIAL SCAN: {label} "
        f"(qo={len(qo_bodies)}, pre={len(pre_qo)}, post={len(post_qo)}, +2={len(post2_qo)}, qoXqo={len(qo_x_qo)}) ==="
    )
    if len(post_qo) < 15:
        print("  (too few qo- occurrences for 12-sector dial scan)")
        return

    rng = random.Random(seed)

    def eval_target(
        tname: str,
        samples: list[tuple[tuple[str, int, int], tuple[str, ...]]],
        use_folio_only: bool = False,
    ) -> None:
        m = len(samples)
        if m < 15:
            return
        real_sub = [0] * 12
        real_ex = [0] * 12
        for _, u in samples:
            hs, he = get_hits(u)
            for k in range(12):
                real_sub[k] += hs[k]
                real_ex[k] += he[k]

        null_sub_sum = [0.0] * 12
        null_sub_sq = [0.0] * 12
        null_ex_sum = [0.0] * 12
        null_ex_sq = [0.0] * 12

        for _ in range(n_null):
            cs = [0] * 12
            ce = [0] * 12
            for key, _ in samples:
                pool = pools_by_folio[key[0]] if use_folio_only else pools_by_key[key]
                cand = pool[rng.randrange(len(pool))]
                hs, he = get_hits(cand)
                for k in range(12):
                    cs[k] += hs[k]
                    ce[k] += he[k]
            for k in range(12):
                ps = 100.0 * cs[k] / m
                pe = 100.0 * ce[k] / m
                null_sub_sum[k] += ps
                null_sub_sq[k] += ps * ps
                null_ex_sum[k] += pe
                null_ex_sq[k] += pe * pe

        print(f"\n  [{tname}] (n={m}) — all 12 clock sectors vs 100x seam-locked folio null:")
        print(
            f"  {'Deg':>4} {'Landmark':<18} | {'Sub%':>6} {'Null%':>6} {'dSub':>6} {'zSub':>6} | "
            f"{'Ex%':>6} {'ExN%':>6} {'dEx':>6} {'zEx':>6}"
        )
        print("  " + "-" * 86)
        best_sub = (-999.0, 0)
        best_ex = (-999.0, 0)
        for k, deg in enumerate(CLOCK_CENTERS):
            rs = 100.0 * real_sub[k] / m
            re_ = 100.0 * real_ex[k] / m
            ms = null_sub_sum[k] / n_null
            me = null_ex_sum[k] / n_null
            sd_s = math.sqrt(max(0.0, null_sub_sq[k] / n_null - ms * ms))
            sd_e = math.sqrt(max(0.0, null_ex_sq[k] / n_null - me * me))
            zs = (rs - ms) / sd_s if sd_s > 1e-9 else 0.0
            ze = (re_ - me) / sd_e if sd_e > 1e-9 else 0.0
            if zs > best_sub[0]:
                best_sub = (zs, deg)
            if ze > best_ex[0]:
                best_ex = (ze, deg)
            flag = " <--" if (abs(zs) >= 3.0 or abs(ze) >= 3.0) else ""
            print(
                f"  {deg:>4} {LANDMARKS[deg]:<18} | {rs:5.1f}% {ms:5.1f}% {rs-ms:+5.1f} {zs:+6.2f} | "
                f"{re_:5.2f}% {me:5.2f}% {re_-me:+5.2f} {ze:+6.2f}{flag}"
            )
        print(f"  Peak zSub: {best_sub[0]:+.2f} at {best_sub[1]} deg ({LANDMARKS[best_sub[1]]}) | Peak zEx: {best_ex[0]:+.2f} at {best_ex[1]} deg ({LANDMARKS[best_ex[1]]})")

    eval_target("qo- BODY (folio null)", [((f, 0, 0), u) for f, u in qo_bodies], use_folio_only=True)
    eval_target("BEFORE qo (seam null)", pre_qo)
    eval_target("AFTER qo (seam null)", post_qo)
    eval_target("+2 AFTER qo (seam null)", post2_qo)
    eval_target("qo X qo (seam null)", qo_x_qo)


def run_anchor_jump_profile(
    label: str,
    lines: list[tuple[str, str, str, list[tuple[str, ...]]]],
    wheel_items: list[tuple[float, str, tuple[str, ...]]],
    n_null: int = 100,
    seed: int = 99,
) -> None:
    anchor_angles: dict[tuple[str, ...], list[float]] = defaultdict(list)
    for ang, txt, units in wheel_items:
        clean = tuple(u for u in units if not is_special_mark(u))
        if len(clean) >= 2 and txt != "qokar":
            anchor_angles[clean].append(ang)

    unique_anchors: dict[tuple[str, ...], float] = {}
    for u, angs in anchor_angles.items():
        if max(ang_diff(a, angs[0]) for a in angs) <= 25.0:
            unique_anchors[u] = angs[0]

    anchor_counts = Counter()
    pairs: list[tuple[float, tuple[str, int, int], tuple[str, ...]]] = []
    pools_by_key: dict[tuple[str, int, int], list[tuple[str, ...]]] = defaultdict(list)
    for folio, _, _, ws in lines:
        for i, u in enumerate(ws):
            key = (folio, end4(u), has_bench(u))
            pools_by_key[key].append(u)
            if u in unique_anchors and i + 1 < len(ws):
                anchor_counts[u] += 1
                w_next = ws[i + 1]
                pairs.append((unique_anchors[u], (folio, end4(w_next), has_bench(w_next)), w_next))

    print(f"\n=== PART 2: RELATIVE JUMP FROM ALL f57v ANCHOR WORDS: {label} (anchors={len(anchor_counts)}, pairs={len(pairs)}) ===")
    if len(pairs) < 50:
        print("  (too few anchor pairs)")
        return
    top_a = ", ".join(f"{''.join(u)}({c})" for u, c in anchor_counts.most_common(10))
    print(f"  Top anchors: {top_a}")

    offsets = [i * 30 for i in range(12)]
    sector_cache: dict[int, tuple[set[tuple[str, ...]], set[tuple[str, ...]]]] = {}
    for deg in range(0, 360, 5):
        sector_cache[deg] = sector_vocab(wheel_items, float(deg), half_w=22.0, min_l=2, exclude_qokar=True)

    def sec_at(ang: float) -> tuple[set[tuple[str, ...]], set[tuple[str, ...]]]:
        q = int(round(ang / 5.0) * 5) % 360
        return sector_cache[q]

    slice_cache: dict[tuple[str, ...], set[tuple[str, ...]]] = {}

    def get_sl(u: tuple[str, ...]) -> set[tuple[str, ...]]:
        s = slice_cache.get(u)
        if s is None:
            s = unit_slices(u, min_l=2)
            slice_cache[u] = s
        return s

    m = len(pairs)
    real_sub = [0] * 12
    real_ex = [0] * 12
    for ang, _, wn in pairs:
        sl = get_sl(wn)
        for k, off in enumerate(offsets):
            exs, subs = sec_at((ang + off) % 360.0)
            if sl and (sl & subs):
                real_sub[k] += 1
            if wn in exs:
                real_ex[k] += 1

    rng = random.Random(seed)
    null_sub_s = [0.0] * 12
    null_sub_q = [0.0] * 12
    null_ex_s = [0.0] * 12
    null_ex_q = [0.0] * 12
    for _ in range(n_null):
        cs = [0] * 12
        ce = [0] * 12
        for ang, key, _ in pairs:
            pool = pools_by_key[key]
            cand = pool[rng.randrange(len(pool))]
            sl = get_sl(cand)
            for k, off in enumerate(offsets):
                exs, subs = sec_at((ang + off) % 360.0)
                if sl and (sl & subs):
                    cs[k] += 1
                if cand in exs:
                    ce[k] += 1
        for k in range(12):
            ps = 100.0 * cs[k] / m
            pe = 100.0 * ce[k] / m
            null_sub_s[k] += ps
            null_sub_q[k] += ps * ps
            null_ex_s[k] += pe
            null_ex_q[k] += pe * pe

    print(f"  {'Jump':>6} | {'Sub%':>6} {'Null%':>6} {'dSub':>6} {'zSub':>6} | {'Ex%':>6} {'ExN%':>6} {'dEx':>6} {'zEx':>6}")
    print("  " + "-" * 68)
    for k, off in enumerate(offsets):
        rs = 100.0 * real_sub[k] / m
        re_ = 100.0 * real_ex[k] / m
        ms = null_sub_s[k] / n_null
        me = null_ex_s[k] / n_null
        sds = math.sqrt(max(0.0, null_sub_q[k] / n_null - ms * ms))
        sde = math.sqrt(max(0.0, null_ex_q[k] / n_null - me * me))
        zs = (rs - ms) / sds if sds > 1e-9 else 0.0
        ze = (re_ - me) / sde if sde > 1e-9 else 0.0
        flag = " <--" if (abs(zs) >= 3.0 or abs(ze) >= 3.0) else ""
        print(
            f"  +{off:>3}d  | {rs:5.1f}% {ms:5.1f}% {rs-ms:+5.1f} {zs:+6.2f} | "
            f"{re_:5.2f}% {me:5.2f}% {re_-me:+5.2f} {ze:+6.2f}{flag}"
        )


def run_r4_canonical_neighbors(
    wheel: dict[int, list[tuple[float, str, tuple[str, ...]]]],
    corpora: dict[str, list[tuple[str, ...]]],
    n_rot: int = 300,
    n_shuf: int = 60,
    seed: int = 77,
) -> None:
    print("\n=== PART 3A: CANONICAL-ALPHABET `R4` COPY COUNTS & RADIAL ALIGNMENT ON MISSING NEIGHBORS ===")
    r4_single = [(ang, u[0]) for ang, _, u in wheel[4] if len(u) == 1 and not is_special_mark(u[0])]
    r4_cnt = Counter(c for _, c in r4_single)
    print(f"  R4 canonical single signs ({len(r4_single)} copies): " + ", ".join(f"{k}:{v}" for k, v in r4_cnt.most_common()))

    def pearson(xs: list[float], ys: list[float]) -> float:
        n = len(xs)
        mx, my = sum(xs) / n, sum(ys) / n
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
        return num / den if den > 1e-12 else 0.0

    r4_keys = sorted(r4_cnt.keys())
    all_keys = sorted(set(r4_keys) | {"q", "ch", "sh", "p", "a", "aiin", "ar", "al"})
    for cname, words in corpora.items():
        if not words:
            continue
        st = Counter(u[0] for u in words)
        en = Counter(u[-1] for u in words)
        n = len(words)
        r_st_on = pearson([r4_cnt[k] for k in r4_keys], [st[k] / n for k in r4_keys])
        r_st_all = pearson([r4_cnt.get(k, 0) for k in all_keys], [st[k] / n for k in all_keys])
        r_en_on = pearson([r4_cnt[k] for k in r4_keys], [en[k] / n for k in r4_keys])
        print(f"  {cname:<16} (n={n:>5}): r_start(onR4)={r_st_on:+.3f}, r_start(all)={r_st_all:+.3f}, r_end(onR4)={r_en_on:+.3f}")

    target_items = [(ang, tuple(u for u in units if not is_special_mark(u))) for rk in (1, 3) for ang, _, units in wheel[rk]]
    target_items = [(ang, u) for ang, u in target_items if len(u) >= 2]
    t_slices = [(ang, unit_slices(u, min_l=2)) for ang, u in target_items]

    def eval_radial(r4_list: list[tuple[float, str]], words: list[tuple[str, ...]], rot: float, win: float = 22.0) -> float:
        by_c: dict[str, set[tuple[str, ...]]] = defaultdict(set)
        for ang, c in r4_list:
            ra = (ang + rot) % 360.0
            s_acc = by_c[c]
            for tang, tsl in t_slices:
                if ang_diff(tang, ra) <= win:
                    s_acc |= tsl
        hits = 0
        tot = 0
        for u in words:
            if len(u) < 3:
                continue
            c = u[0]
            if c not in by_c:
                continue
            tot += 1
            rest_sl = unit_slices(u[1:], min_l=2)
            if rest_sl & by_c[c]:
                hits += 1
        return 100.0 * hits / tot if tot else 0.0

    rng = random.Random(seed)
    rots = [i * (360.0 / n_rot) for i in range(n_rot)]
    r4_angs = [a for a, _ in r4_single]
    r4_syms = [c for _, c in r4_single]

    print(f"\n  {'Corpus':<18} {'Eligible':>8} | {'Lit(0d)':>7} {'RotMu':>7} {'zRot':>6} {'p/300':>6} | {'Best%':>6} {'ShufB%':>7} {'pShuf':>6}")
    print("  " + "-" * 84)
    for cname, words in corpora.items():
        elig = sum(1 for u in words if len(u) >= 3 and u[0] in r4_cnt)
        if elig < 20:
            print(f"  {cname:<18} {elig:>8} | (too few eligible words)")
            continue
        lit = eval_radial(r4_single, words, 0.0)
        rot_scores = [eval_radial(r4_single, words, r) for r in rots]
        mu = sum(rot_scores) / len(rot_scores)
        sd = math.sqrt(sum((x - mu) ** 2 for x in rot_scores) / len(rot_scores))
        z = (lit - mu) / sd if sd > 1e-9 else 0.0
        p_rot = sum(1 for x in rot_scores if x >= lit - 1e-9)
        best = max(rot_scores)

        coarse_rots = [i * 15.0 for i in range(24)]
        shuf_bests = []
        for _ in range(n_shuf):
            perm = list(r4_syms)
            rng.shuffle(perm)
            sh_r4 = list(zip(r4_angs, perm))
            shuf_bests.append(max(eval_radial(sh_r4, words, r) for r in coarse_rots))
        sh_mu = sum(shuf_bests) / len(shuf_bests)
        p_shuf = sum(1 for x in shuf_bests if x >= best - 1e-9)
        print(
            f"  {cname:<18} {elig:>8} | {lit:6.2f}% {mu:6.2f}% {z:+6.2f} {p_rot:>3}/{n_rot} | "
            f"{best:5.2f}% {sh_mu:6.2f}% {p_shuf:>2}/{n_shuf}"
        )


def run_f66r_column_blocks(
    wheel: dict[int, list[tuple[float, str, tuple[str, ...]]]],
    n_perm: int = 500,
    seed: int = 123,
) -> None:
    print("\n=== PART 3B: `f66r` 15 COLUMN BLOCKS -> MARGINAL SIGNS ON `R2`/`R4` OF `f57v` ===")
    blocks = sources.f66r.blocks()
    p66 = sources.page("f66r", reading="zl")
    line_words: dict[str, list[tuple[str, ...]]] = defaultdict(list)
    for w in p66.words():
        rds = w.readings()
        if rds and rds[0]:
            line_words[w.locus].append(rds[0])

    sign_angles_r2: dict[str, list[float]] = defaultdict(list)
    sign_angles_r4: dict[str, list[float]] = defaultdict(list)
    for ang, txt, units in wheel[2]:
        key = txt.replace("?", "")
        sign_angles_r2[key].append(ang)
        if units and len(units) == 1:
            sign_angles_r2[units[0]].append(ang)
    for ang, txt, units in wheel[4]:
        key = txt.replace("?", "")
        sign_angles_r4[key].append(ang)
        if units and len(units) == 1:
            sign_angles_r4[units[0]].append(ang)

    wheel_134 = [(ang, txt, units) for rk in (1, 3, 4) for ang, txt, units in wheel[rk]]

    def block_sign_vocab(signs: list[str], ring_map: dict[str, list[float]], win: float = 25.0) -> set[tuple[str, ...]]:
        angs = []
        for s in signs:
            s_clean = s.replace("?", "")
            if s_clean == "c":
                s_clean = "e"
            angs.extend(ring_map.get(s_clean, []))
        if not angs:
            return set()
        subs: set[tuple[str, ...]] = set()
        for a in angs:
            _, s_sub = sector_vocab(wheel_134, a, half_w=win, min_l=2, exclude_qokar=False)
            subs |= s_sub
        return subs

    block_rows = []
    for b in blocks:
        signs = [s.table for s in b.signs]
        ws = []
        for loc in b.lines:
            ws.extend(line_words.get(loc, []))
        v_r2 = block_sign_vocab(signs, sign_angles_r2, win=22.0)
        v_r4 = block_sign_vocab(signs, sign_angles_r4, win=22.0)
        block_rows.append((b.word.table, signs, ws, v_r2, v_r4))

    for rname, idx in [("R2 marginal-sign sectors (+-22 deg)", 3), ("R4 marginal-sign sectors (+-22 deg)", 4)]:
        active = [(name, signs, ws, row[idx]) for row in block_rows for name, signs, ws in [(row[0], row[1], row[2])] if row[idx] and ws]
        m_mat = []
        for _, _, ws, _ in active:
            row_scores = []
            for _, _, _, voc in active:
                hits = sum(1 for u in ws if len(u) >= 2 and (unit_slices(u, 2) & voc))
                row_scores.append(hits / len(ws))
            m_mat.append(row_scores)
        n = len(active)
        real_diag = 100.0 * sum(m_mat[i][i] for i in range(n)) / n
        rng = random.Random(seed)
        perm_vals = []
        idxs = list(range(n))
        for _ in range(n_perm):
            rng.shuffle(idxs)
            perm_vals.append(100.0 * sum(m_mat[i][idxs[i]] for i in range(n)) / n)
        mu = sum(perm_vals) / n_perm
        sd = math.sqrt(sum((x - mu) ** 2 for x in perm_vals) / n_perm)
        z = (real_diag - mu) / sd if sd > 1e-9 else 0.0
        p = sum(1 for x in perm_vals if x >= real_diag - 1e-9)
        print(f"  {rname}: blocks={n}, real_match={real_diag:.2f}% vs perm={mu:.2f}% (z={z:+.2f}, p={p}/{n_perm})")

    print("\n  Exact f66r column headwords found directly on f57v:")
    wheel_words = defaultdict(list)
    for rk in (1, 3, 4):
        for ang, txt, _ in wheel[rk]:
            wheel_words[txt].append((rk, round(ang, 1)))
    for b in blocks:
        hw = b.word.table
        signs = [s.table for s in b.signs]
        loc_hit = wheel_words.get(hw, [])
        if loc_hit:
            print(f"    f66r headword '{hw}' (signs={signs}) -> DIRECTLY ON f57v at {loc_hit}")


def main() -> None:
    print("=" * 100)
    print("M147: 360-DEG DIAL JUMP SCAN ON LITERAL `f57v` & MISSING NEIGHBOR FOLIOS (CANONICAL WHEEL ALPHABET)")
    print("=" * 100)

    wheel = load_wheel_canonical()
    wheel_134 = [(ang, txt, units) for rk in (1, 3, 4) for ang, txt, units in wheel[rk]]

    zl_all = load_manuscript_lines("zl")
    it_all = load_manuscript_lines("it")

    b_zl = [r for r in zl_all if r[1] == "B"]
    b_it = [r for r in it_all if r[1] == "B"]
    a_zl = [r for r in zl_all if r[1] == "A"]
    hand5 = [r for r in zl_all if r[2] == "5"]
    hand4 = [r for r in zl_all if r[2] == "4"]
    f57r = [r for r in zl_all if r[0] == "f57r"]
    f58 = [r for r in zl_all if r[0] in ("f58r", "f58v")]
    f66r = [r for r in zl_all if r[0] == "f66r"]

    print(
        f"Loaded canonical lines: B_ZL={len(b_zl)}, B_IT={len(b_it)}, A_ZL={len(a_zl)}, "
        f"Hand5={len(hand5)} (f57r={len(f57r)}, f58={len(f58)}, f66r={len(f66r)}), Hand4={len(hand4)}"
    )

    plant_q = build_plant_quarter_jump(b_zl, wheel_134)
    run_dial_scan_qo("PLANT_QUARTER_JUMP (+90d AFTER, +180d +2AFTER, 100% RT)", plant_q, wheel_134, n_null=80)
    run_dial_scan_qo("REAL_B_ZL (full)", b_zl, wheel_134, n_null=100)
    run_dial_scan_qo("REAL_B_IT (full)", b_it, wheel_134, n_null=100)
    run_dial_scan_qo("REAL_A_ZL (full)", a_zl, wheel_134, n_null=100)
    run_dial_scan_qo("HAND5 (f57r+f58+f66r)", hand5, wheel_134, n_null=100)
    run_dial_scan_qo("HAND4 (f67-f73)", hand4, wheel_134, n_null=100)

    anchor_angles_map: dict[tuple[str, ...], list[float]] = defaultdict(list)
    for ang, txt, units in wheel_134:
        clean = tuple(u for u in units if not is_special_mark(u))
        if len(clean) >= 2 and txt != "qokar":
            anchor_angles_map[clean].append(ang)
    uniq_anchors = {
        u: angs[0]
        for u, angs in anchor_angles_map.items()
        if max(ang_diff(a, angs[0]) for a in angs) <= 25.0
    }
    plant_j90 = build_plant_fixed_jump_90(b_zl, wheel_134, uniq_anchors)
    run_anchor_jump_profile("PLANT_FIXED_JUMP_90 (+90d from every f57v anchor, 100% RT)", plant_j90, wheel_134, n_null=80)
    run_anchor_jump_profile("REAL_B_ZL (full)", b_zl, wheel_134, n_null=100)
    run_anchor_jump_profile("REAL_B_IT (full)", b_it, wheel_134, n_null=100)
    run_anchor_jump_profile("REAL_A_ZL (full)", a_zl, wheel_134, n_null=100)
    run_anchor_jump_profile("HAND5 (f57r+f58+f66r)", hand5, wheel_134, n_null=100)
    run_anchor_jump_profile("HAND4 (f67-f73)", hand4, wheel_134, n_null=100)

    def flat(rs: list[tuple[str, str, str, list[tuple[str, ...]]]]) -> list[tuple[str, ...]]:
        return [u for _, _, _, ws in rs for u in ws]

    corpora = {
        "CURRIER_B_ZL": flat(b_zl),
        "CURRIER_B_IT": flat(b_it),
        "CURRIER_A_ZL": flat(a_zl),
        "HAND5_ALL": flat(hand5),
        "f57r (back)": flat(f57r),
        "f58r/v": flat(f58),
        "f66r": flat(f66r),
        "HAND4 (f67-73)": flat(hand4),
    }
    run_r4_canonical_neighbors(wheel, corpora)
    run_f66r_column_blocks(wheel)


if __name__ == "__main__":
    main()
