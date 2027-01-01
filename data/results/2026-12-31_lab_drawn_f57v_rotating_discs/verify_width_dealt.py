#!/usr/bin/env python3
"""
Width-preserving / kind-stratified DEALT_F57V check for `2026-12-31_drawn_f57v_rotating_discs`:
  In `machine.py`, naive `deal_ring_items` shuffled long multi-char words (which sit in wide 10-15 deg
  arcs on f57v and span 2-3 R2 rays) into narrow 3-5 deg mark arcs, inflating `SLICE` z-scores to +1.5..+2.0.
  Here we test the exact SAME 4 cuts (`12|34`, `1|234`, `123|4`, `13|24`) in `SLICE` mode against
  WIDTH-PRESERVING dealing (each item keeps its OWN physical angular span when placed around the 360 deg
  ring in a random order, preserving exact word-arc coverage across R2 rays, AND kind-stratified dealing).

Run:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-31_lab_drawn_f57v_rotating_discs/verify_width_dealt.py
"""

from __future__ import annotations

import collections
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[2]
for p in (str(LAB), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)

import machine as M

SEED = 20261231 + 555


def deal_ring_preserve_width(ring_items: list[dict], rng: random.Random) -> list[dict]:
    """
    Permute items around the 360-deg circle while KEEPING each item's own physical angular width
    (and scaling/packing smoothly to 360 deg starting at a random phase), so long words still occupy
    wide arcs and 1-char marks still occupy narrow arcs — destroying ONLY inter-ring angular alignment!
    """
    items = []
    spans = []
    for it in ring_items:
        s, e = it["start"], it["end"]
        sp = (e - s) % 360.0
        if sp <= 0.1:
            sp = 360.0 / len(ring_items)
        items.append(it)
        spans.append(sp)
    order = list(range(len(items)))
    rng.shuffle(order)
    tot_span = sum(spans)
    scale = 360.0 / tot_span
    cur = rng.uniform(0.0, 360.0)
    out = []
    for idx in order:
        it = items[idx]
        w_sp = spans[idx] * scale
        st = cur % 360.0
        en = (cur + w_sp) % 360.0
        mid = (cur + 0.5 * w_sp) % 360.0
        rec = dict(it)
        rec["start"] = st
        rec["end"] = en
        rec["mid"] = mid
        out.append(rec)
        cur += w_sp
    return out


def deal_ring_kind_stratified(ring_items: list[dict], rng: random.Random) -> list[dict]:
    """Shuffle words ONLY among word slots and marks/signs ONLY among mark/sign slots (exact drawn arcs)."""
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


def check_cut_width_dealt(
    rings: dict[int, list[dict]],
    beaks: dict[int, list[float]],
    cut_name: str,
    disc_a: tuple[int, ...],
    disc_b: tuple[int, ...],
    clean_lines: list[list[str]],
    n_dealt: int = 60,
) -> None:
    clean_w = [w for ln in clean_lines for w in ln]
    clean_wc = collections.Counter(clean_w)
    unique_clean = sorted(clean_wc.keys())
    word_bit = {w: (1 << i) for i, w in enumerate(unique_clean)}
    line_word_bits = [[(word_bit[w], 1) for w in ln] for ln in clean_lines]
    clean_bits_weights = [(word_bit[w], c) for w, c in clean_wc.items()]
    n_clean = len(clean_w)

    beaks_a = [ang for r in disc_a for ang in beaks[r]]
    beaks_b = [ang for r in disc_b for ang in beaks[r]]
    beak_deltas = set()
    for aa in beaks_a:
        for bb in beaks_b:
            d_grid = int(round(((aa - bb) % 360.0) / 2.0) * 2) % 360
            beak_deltas.update({d_grid, (d_grid + 2) % 360, (d_grid - 2) % 360})

    cache: dict[tuple[str, str, str, str], int] = {}

    def tuple_mask(w1: str, w2: str, w3: str, w4: str) -> int:
        key = (w1, w2, w3, w4)
        m = cache.get(key)
        if m is not None:
            return m
        p1 = M.item_pieces_pref4(w1)
        p2 = M.item_pieces_whole(w2)
        p3 = M.item_pieces_sub4(w3)
        p4 = M.item_pieces_suff4(w4)
        lefts = {a + b for a in p1 for b in p2}
        rights = {c + d for c in p3 for d in p4}
        mask = 0
        for lf in lefts:
            for rt in rights:
                b = word_bit.get(lf + rt)
                if b is not None:
                    mask |= b
        cache[key] = mask
        return mask

    def score_wheel(rcfg: dict[int, list[dict]]) -> tuple[int, int, int, int]:
        deg_tbl = {r: M.build_deg_table(rcfg[r]) for r in (1, 2, 3, 4)}
        written_at = {r: [rcfg[r][deg_tbl[r][deg]]["written"] for deg in range(360)] for r in (1, 2, 3, 4)}
        r2_mids = [int(round(it["mid"])) % 360 for it in rcfg[2]]
        r2_on_a = 2 in disc_a
        delta_masks = {}
        union_m = 0
        for delta in range(0, 360, 2):
            m_d = 0
            for base_phi in r2_mids:
                phi = base_phi if r2_on_a else (base_phi + delta) % 360
                phi_b = (phi - delta) % 360
                w = [None, "", "", "", ""]
                for r in disc_a:
                    w[r] = written_at[r][phi]
                for r in disc_b:
                    w[r] = written_at[r][phi_b]
                m_d |= tuple_mask(w[1], w[2], w[3], w[4])
            delta_masks[delta] = m_d
            union_m |= m_d

        def sc(m: int) -> int:
            return sum(c for b, c in clean_bits_weights if m & b)

        best_fix = max(sc(m) for m in delta_masks.values())
        best_beak = max(sc(delta_masks[d]) for d in beak_deltas)
        per_line = sum(max(sum(1 for b, _ in lb if m & b) for m in delta_masks.values()) for lb in line_word_bits)
        free_w = sc(union_m)
        return best_fix, per_line, best_beak, free_w

    obs_fix, obs_line, obs_beak, obs_free = score_wheel(rings)
    rng = random.Random(SEED + (hash(cut_name) & 0xFFFF))
    for null_name, deal_fn in (
        ("WIDTH_PRESERVED_DEALT", deal_ring_preserve_width),
        ("KIND_STRATIFIED_DEALT", deal_ring_kind_stratified),
    ):
        nf, nl, nb, nfr = [], [], [], []
        for _ in range(n_dealt):
            dr = {r: deal_fn(rings[r], rng) for r in (1, 2, 3, 4)}
            # Keep R2 intact when testing width-preserving alignment? Shuffle R1, R3, R4 (and R2)!
            a, b, c, d = score_wheel(dr)
            nf.append(a); nl.append(b); nb.append(c); nfr.append(d)

        def fmt(obs, xs):
            mu, sd = statistics.fmean(xs), statistics.stdev(xs)
            p = sum(1 for v in xs if v >= obs)
            z = (obs - mu) / sd if sd > 0 else 0.0
            return f"{obs:3d} vs {mu:5.1f}+-{sd:4.1f} (z={z:+4.1f}, p={p:2d}/{len(xs)})"

        print(
            f"  [{cut_name} | {null_name:<21}] "
            f"FIX: {fmt(obs_fix, nf)} | LINE: {fmt(obs_line, nl)} | BEAK: {fmt(obs_beak, nb)} | FREE: {fmt(obs_free, nfr)}"
        )


def main() -> None:
    rings, beaks = M.load_drawn_wheel()
    clean_lines, _, _ = M.load_prose_corpora()
    print("\n=== PART 2B: WIDTH-PRESERVING & KIND-STRATIFIED DEALT_F57V CONTROL FOR `SLICE` ===")
    for cname, da, db in (
        ("12|34", (1, 2), (3, 4)),
        ("1|234", (1,), (2, 3, 4)),
        ("123|4", (1, 2, 3), (4,)),
        ("13|24", (1, 3), (2, 4)),
    ):
        check_cut_width_dealt(rings, beaks, cname, da, db, clean_lines, n_dealt=60)


if __name__ == "__main__":
    main()
