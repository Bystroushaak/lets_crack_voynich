"""
Radial ring-switching of 1-substitution rhyming neighbors on physical f57v
(testing open theory rym_stridani_prstencu) (I632).

Follows pre-registered plan.md (commit e111fde5) with zero parameter deviations.
Directly loads glyph angles from box.sources.wheel.glyphs and uses box.wheel.arcs.
"""

import csv
import math
import multiprocessing as mp
import os
import random
import re
import sys
import time
import zlib
from collections import Counter, defaultdict

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from box import sources
from box.sources import wheel as wheel_src
from box.wheel import arcs

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261221
N_NULL = 200
N_WORKERS = 6
UNIT_RE = re.compile(r"c[ktpf]h|ch|sh|.")
GRID_D = np.arange(360, dtype=np.float64)


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def arc_span(lo, hi):
    return (hi - lo) % 360.0


def arc_dist_ref(a1, a2):
    """
    Reference shortest circular angular gap using box.wheel.arcs.
    """
    lo1, hi1 = a1
    lo2, hi2 = a2
    arc1 = arcs.arc(lo1, hi1)
    arc2 = arcs.arc(lo2, hi2)
    if arcs.meet(arc1, arc2) is not None:
        return 0.0
    return float(arcs.gap(arc1, arc2))


def arc_dist(a1, a2):
    """
    Fast exact shortest circular angular gap in degrees between two arcs (lo, hi); 0.0 if overlapping.
    """
    lo1, hi1 = a1
    lo2, hi2 = a2
    s1 = (hi1 - lo1) % 360.0
    s2 = (hi2 - lo2) % 360.0
    # Overlap if lo2 is inside [lo1, hi1] or lo1 is inside [lo2, hi2]
    if ((lo2 - lo1) % 360.0) <= s1 + 1e-9 or ((lo1 - lo2) % 360.0) <= s2 + 1e-9:
        return 0.0
    g1 = (lo2 - hi1) % 360.0
    g2 = (lo1 - hi2) % 360.0
    return g1 if g1 < g2 else g2


def delta_hit_mask(a1, a2, tol=5.0):
    """
    Exact uint8[360] mask of integer Delta in 0..359 such that arc_dist(a1, shifted(a2, Delta)) <= tol.
    shifted(a2, Delta) = (lo2 + Delta, hi2 + Delta) meets a1 within tol iff
    Delta in [lo1 - hi2 - tol, hi1 - lo2 + tol] (mod 360).
    """
    lo1, hi1 = a1
    lo2, hi2 = a2
    span1 = (hi1 - lo1) % 360.0
    span2 = (hi2 - lo2) % 360.0
    total_span = span1 + span2 + 2.0 * tol
    if total_span >= 360.0 - 1e-9:
        return np.ones(360, dtype=np.uint8)
    start = (lo1 - hi2 - tol) % 360.0
    hit = ((GRID_D - start) % 360.0) <= (total_span + 1e-9)
    return hit.astype(np.uint8)


def extract_ring_items(rings=(1, 2, 3, 4)):
    """
    Load exact glyph-level items from box.sources.wheel.glyphs(ring) and parse each item
    into EVA units (c[ktpf]h|ch|sh|.) with exact continuous angular intervals [start, end].
    Numbered signs (@...;) are skipped from EVA unit matching.
    """
    ring_items = {}
    for r in rings:
        items_out = []
        for gi in wheel_src.glyphs(r):
            # Build clean glyph sequence excluding numbered signs
            clean_glyphs = [g for g in gi.glyphs if not g.text.startswith("@")]
            raw_str = "".join(g.text for g in clean_glyphs)
            if not raw_str:
                items_out.append(
                    {
                        "ring": r,
                        "place": gi.place,
                        "text": gi.text,
                        "start": gi.glyphs[0].start,
                        "end": gi.glyphs[-1].end,
                        "units": [],
                    }
                )
                continue
            # Map each char in raw_str to its glyph index
            char_to_g = []
            for idx_g, g in enumerate(clean_glyphs):
                for _ in g.text:
                    char_to_g.append(idx_g)
            u_list = []
            pos_c = 0
            for u in UNIT_RE.findall(raw_str):
                g0 = clean_glyphs[char_to_g[pos_c]]
                g1 = clean_glyphs[char_to_g[pos_c + len(u) - 1]]
                u_list.append((u, (g0.start, g1.end)))
                pos_c += len(u)
            items_out.append(
                {
                    "ring": r,
                    "place": gi.place,
                    "text": gi.text,
                    "start": gi.glyphs[0].start,
                    "end": gi.glyphs[-1].end,
                    "units": u_list,
                }
            )
        ring_items[r] = items_out
    return ring_items


def rotate_ring_items(ring_items, rng, rings_to_rot):
    out = {}
    for r, items in ring_items.items():
        if r not in rings_to_rot:
            out[r] = items
            continue
        shift = rng.random() * 360.0
        new_items = []
        for it in items:
            new_u = [(u, ((lo + shift) % 360.0, (hi + shift) % 360.0)) for u, (lo, hi) in it["units"]]
            new_items.append(
                {
                    "ring": r,
                    "place": it["place"],
                    "text": it["text"],
                    "start": (it["start"] + shift) % 360.0,
                    "end": (it["end"] + shift) % 360.0,
                    "units": new_u,
                }
            )
        out[r] = new_items
    return out


def deal_ring_items(ring_items, rng, rings_to_deal):
    """
    DEALT_MATCHED null: shuffle circular order of whole items on each ring,
    preserving exact item spans and internal glyph offsets, packing around 360 deg
    with the ring's drawn inter-item gaps shuffled alongside.
    """
    out = {}
    for r, items in ring_items.items():
        if r not in rings_to_deal:
            out[r] = items
            continue
        n = len(items)
        spans = [arc_span(it["start"], it["end"]) for it in items]
        gaps = [arc_span(items[i]["end"], items[(i + 1) % n]["start"]) for i in range(n)]
        total_used = sum(spans) + sum(gaps)
        scale = 360.0 / total_used if total_used > 0 else 1.0

        order = list(range(n))
        rng.shuffle(order)
        gap_order = list(gaps)
        rng.shuffle(gap_order)

        cur = rng.random() * 360.0
        new_items = []
        for idx_o, orig_i in enumerate(order):
            it = items[orig_i]
            orig_start = it["start"]
            new_u = []
            for u, (lo, hi) in it["units"]:
                off_lo = arc_span(orig_start, lo) * scale
                off_hi = off_lo + arc_span(lo, hi) * scale
                new_u.append((u, ((cur + off_lo) % 360.0, (cur + off_hi) % 360.0)))
            it_span = spans[orig_i] * scale
            new_items.append(
                {
                    "ring": r,
                    "place": idx_o,
                    "text": it["text"],
                    "start": cur % 360.0,
                    "end": (cur + it_span) % 360.0,
                    "units": new_u,
                }
            )
            cur = (cur + it_span + gap_order[idx_o] * scale) % 360.0
        out[r] = new_items
    return out


def build_unit_and_piece_index(ring_items, rings_use):
    """
    Build lookup dicts:
      unit_occs[u] -> list of (ring, (lo, hi))
      piece_occs[piece_tuple] -> list of (ring, (lo, hi)) for all contiguous unit runs len >= 2
    """
    unit_occs = defaultdict(list)
    piece_occs = defaultdict(list)
    for r in rings_use:
        for it in ring_items[r]:
            us = it["units"]
            m = len(us)
            for i in range(m):
                u_str, a_i = us[i]
                unit_occs[u_str].append((r, a_i))
                for j in range(i + 2, m + 1):
                    p_key = tuple(us[k][0] for k in range(i, j))
                    p_arc = (us[i][1][0], us[j - 1][1][1])
                    piece_occs[p_key].append((r, p_arc))
    return unit_occs, piece_occs


def load_rhyme_pages(tr_name, lang):
    """
    Load pages and extract:
      - adj_rhymes: list of (w1, w2, u1, u2, diff_idx, a, b) per page
      - non_adj_pool: list of non-adjacent 1-sub rhymes on the same page
    """
    pages_out = []
    for p in sources.pages(tr_name, language=lang):
        if p.name in ("f57v", "f66r"):
            continue
        lines = []
        for para in p.paragraphs:
            for ln in para:
                ws = [w.written for w in ln if (not w.uncertain and w.written)]
                if ws:
                    lines.append(ws)
        if not lines:
            continue

        # Pre-tokenize words on page
        word_units = {}
        for ln in lines:
            for w in ln:
                if w not in word_units:
                    word_units[w] = tuple(UNIT_RE.findall(w))

        adj = []
        for ln in lines:
            for j in range(len(ln) - 1):
                w1, w2 = ln[j], ln[j + 1]
                if w1 == w2:
                    continue
                u1, u2 = word_units[w1], word_units[w2]
                if len(u1) != len(u2) or len(u1) < 2:
                    continue
                diffs = [k for k in range(len(u1)) if u1[k] != u2[k]]
                if len(diffs) == 1:
                    di = diffs[0]
                    adj.append((w1, w2, u1, u2, di, u1[di], u2[di]))

        # Non-adjacent pool on the same page (same line |j2-j1|>=2 or different lines)
        tok_pos = [(l_i, j_i, w) for l_i, ln in enumerate(lines) for j_i, w in enumerate(ln)]
        by_len = defaultdict(list)
        for idx_t, (l_i, j_i, w) in enumerate(tok_pos):
            u = word_units[w]
            if len(u) >= 2:
                by_len[len(u)].append((l_i, j_i, w, u))

        non_adj = []
        for length, items_l in by_len.items():
            # Group by masked template to find 1-sub pairs in O(N * L) instead of O(N^2)
            by_tpl = defaultdict(list)
            for idx_item, (l_i, j_i, w, u) in enumerate(items_l):
                for k in range(length):
                    tpl = (k, u[:k], u[k + 1 :])
                    by_tpl[tpl].append((l_i, j_i, w, u))
            for (k, _, _), grp in by_tpl.items():
                if len(grp) < 2:
                    continue
                # Cap extremely large template buckets with deterministic subsampling if huge
                ng = len(grp)
                for i1 in range(ng):
                    l1, j1, w1, u1 = grp[i1]
                    for i2 in range(i1 + 1, ng):
                        l2, j2, w2, u2 = grp[i2]
                        if w1 == w2:
                            continue
                        if l1 == l2 and abs(j1 - j2) <= 1:
                            continue
                        non_adj.append((w1, w2, u1, u2, k, u1[k], u2[k]))

        pages_out.append({"name": p.name, "adj": adj, "non_adj": non_adj})
    return pages_out


def sample_non_adj_dataset(pages, rng):
    """
    Sample exact same count of 1-sub rhymes per page from non_adj pool (preserving page weights).
    """
    out = []
    for pg in pages:
        k = len(pg["adj"])
        pool = pg["non_adj"]
        if k == 0 or not pool:
            continue
        if len(pool) >= k:
            out.extend(rng.sample(pool, k))
        else:
            out.extend(rng.choices(pool, k=k))
    return out


def eval_track_a(pairs, unit_occs, tol=5.0):
    """
    Track A: single-unit radial ring switch (a on r1, b on r2 != r1).
    Returns dict with n_elig, density, any_hit_5, any_hit_0, any_hit_10, kt_density, kt_n.
    """
    pair_counts = Counter((a, b) for _, _, _, _, _, a, b in pairs)
    dens_sum = 0.0
    any5_sum = 0
    any0_sum = 0
    any10_sum = 0
    n_elig = 0
    kt_dens = 0.0
    kt_n = 0

    for (a, b), cnt in pair_counts.items():
        oa = unit_occs.get(a)
        ob = unit_occs.get(b)
        if not oa or not ob:
            continue
        tot_cross = 0
        hit5 = 0
        hit0 = 0
        hit10 = 0
        for r1, a1 in oa:
            for r2, a2 in ob:
                if r1 == r2:
                    continue
                tot_cross += 1
                d = arc_dist(a1, a2)
                if d <= 10.0:
                    hit10 += 1
                    if d <= tol:
                        hit5 += 1
                        if d <= 1e-9:
                            hit0 += 1
        if tot_cross == 0:
            continue
        dens = hit5 / tot_cross
        dens_sum += dens * cnt
        if hit5 > 0:
            any5_sum += cnt
        if hit0 > 0:
            any0_sum += cnt
        if hit10 > 0:
            any10_sum += cnt
        n_elig += cnt
        if {a, b} == {"k", "t"}:
            kt_dens += dens * cnt
            kt_n += cnt

    return {
        "n_elig": n_elig,
        "density": dens_sum / n_elig if n_elig else 0.0,
        "any5": any5_sum / n_elig if n_elig else 0.0,
        "any0": any0_sum / n_elig if n_elig else 0.0,
        "any10": any10_sum / n_elig if n_elig else 0.0,
        "kt_density": kt_dens / kt_n if kt_n else 0.0,
        "kt_n": kt_n,
    }


def extract_contextual_piece_pairs(u1, u2, di, piece_occs):
    """
    All aligned contextual piece pairs (p1, p2) covering diff_idx di with len >= 2
    that both exist in piece_occs.
    """
    n = len(u1)
    out = []
    for s in range(0, di + 1):
        for e in range(max(di + 1, s + 2), n + 1):
            p1 = u1[s:e]
            p2 = u2[s:e]
            if p1 in piece_occs and p2 in piece_occs:
                out.append((p1, p2))
    return out


def eval_track_b(pairs, piece_occs, tol=5.0):
    """
    Track B: contextual piece radial ring switch (len >= 2, r1 != r2).
    """
    # Group identical (u1, u2, di) for speed
    type_counts = Counter((u1, u2, di) for _, _, u1, u2, di, _, _ in pairs)
    # Cache piece-pair stats
    pp_cache = {}
    dens_sum = 0.0
    any5_sum = 0
    any0_sum = 0
    any10_sum = 0
    n_elig = 0

    for (u1, u2, di), cnt in type_counts.items():
        pps = extract_contextual_piece_pairs(u1, u2, di, piece_occs)
        if not pps:
            continue
        tot_cross = 0
        hit5 = 0
        hit0 = 0
        hit10 = 0
        for p1, p2 in pps:
            key = (p1, p2)
            if key not in pp_cache:
                tc = h5 = h0 = h10 = 0
                for r1, a1 in piece_occs[p1]:
                    for r2, a2 in piece_occs[p2]:
                        if r1 == r2:
                            continue
                        tc += 1
                        d = arc_dist(a1, a2)
                        if d <= 10.0:
                            h10 += 1
                            if d <= tol:
                                h5 += 1
                                if d <= 1e-9:
                                    h0 += 1
                pp_cache[key] = (tc, h5, h0, h10)
            tc, h5, h0, h10 = pp_cache[key]
            tot_cross += tc
            hit5 += h5
            hit0 += h0
            hit10 += h10
        if tot_cross == 0:
            continue
        dens_sum += (hit5 / tot_cross) * cnt
        if hit5 > 0:
            any5_sum += cnt
        if hit0 > 0:
            any0_sum += cnt
        if hit10 > 0:
            any10_sum += cnt
        n_elig += cnt

    return {
        "n_elig": n_elig,
        "density": dens_sum / n_elig if n_elig else 0.0,
        "any5": any5_sum / n_elig if n_elig else 0.0,
        "any0": any0_sum / n_elig if n_elig else 0.0,
        "any10": any10_sum / n_elig if n_elig else 0.0,
    }


def eval_track_a_precomputed(pairs, pair_stats):
    dens_sum = 0.0
    any5_sum = 0
    any0_sum = 0
    any10_sum = 0
    n_elig = 0
    kt_dens = 0.0
    kt_n = 0
    for (a, b), cnt in Counter((a, b) for _, _, _, _, _, a, b in pairs).items():
        st = pair_stats.get((a, b))
        if st is None:
            continue
        dens, h5, h0, h10 = st
        dens_sum += dens * cnt
        if h5:
            any5_sum += cnt
        if h0:
            any0_sum += cnt
        if h10:
            any10_sum += cnt
        n_elig += cnt
        if {a, b} == {"k", "t"}:
            kt_dens += dens * cnt
            kt_n += cnt
    return {
        "n_elig": n_elig,
        "density": dens_sum / n_elig if n_elig else 0.0,
        "any5": any5_sum / n_elig if n_elig else 0.0,
        "any0": any0_sum / n_elig if n_elig else 0.0,
        "any10": any10_sum / n_elig if n_elig else 0.0,
        "kt_density": kt_dens / kt_n if kt_n else 0.0,
        "kt_n": kt_n,
    }


def precompute_track_a_stats(unique_ab, unit_occs, tol=5.0):
    stats = {}
    for a, b in unique_ab:
        oa = unit_occs.get(a)
        ob = unit_occs.get(b)
        if not oa or not ob:
            continue
        tot_cross = hit5 = hit0 = hit10 = 0
        for r1, a1 in oa:
            for r2, a2 in ob:
                if r1 == r2:
                    continue
                tot_cross += 1
                d = arc_dist(a1, a2)
                if d <= 10.0:
                    hit10 += 1
                    if d <= tol:
                        hit5 += 1
                        if d <= 1e-9:
                            hit0 += 1
        if tot_cross > 0:
            stats[(a, b)] = (hit5 / tot_cross, hit5 > 0, hit0 > 0, hit10 > 0)
    return stats


def precompute_track_b_type_stats(unique_types, piece_occs, tol=5.0):
    pp_cache = {}
    t_stats = {}
    for u1, u2, di in unique_types:
        pps = extract_contextual_piece_pairs(u1, u2, di, piece_occs)
        if not pps:
            continue
        tot_cross = hit5 = hit0 = hit10 = 0
        for p1, p2 in pps:
            key = (p1, p2)
            if key not in pp_cache:
                tc = h5 = h0 = h10 = 0
                for r1, a1 in piece_occs[p1]:
                    for r2, a2 in piece_occs[p2]:
                        if r1 == r2:
                            continue
                        tc += 1
                        d = arc_dist(a1, a2)
                        if d <= 10.0:
                            h10 += 1
                            if d <= tol:
                                h5 += 1
                                if d <= 1e-9:
                                    h0 += 1
                pp_cache[key] = (tc, h5, h0, h10)
            tc, h5, h0, h10 = pp_cache[key]
            tot_cross += tc
            hit5 += h5
            hit0 += h0
            hit10 += h10
        if tot_cross > 0:
            t_stats[(u1, u2, di)] = (hit5 / tot_cross, hit5 > 0, hit0 > 0, hit10 > 0)
    return t_stats


def eval_track_b_precomputed(pairs, t_stats):
    dens_sum = 0.0
    any5_sum = any0_sum = any10_sum = n_elig = 0
    for key, cnt in Counter((u1, u2, di) for _, _, u1, u2, di, _, _ in pairs).items():
        st = t_stats.get(key)
        if st is None:
            continue
        dens, h5, h0, h10 = st
        dens_sum += dens * cnt
        if h5:
            any5_sum += cnt
        if h0:
            any0_sum += cnt
        if h10:
            any10_sum += cnt
        n_elig += cnt
    return {
        "n_elig": n_elig,
        "density": dens_sum / n_elig if n_elig else 0.0,
        "any5": any5_sum / n_elig if n_elig else 0.0,
        "any0": any0_sum / n_elig if n_elig else 0.0,
        "any10": any10_sum / n_elig if n_elig else 0.0,
    }


def precompute_track_c_type_curves(unique_keys, idx_map, mode, outer_rings, inner_rings, tol=5.0):
    """
    Precompute exact float64[360] curve per unique pair key (a,b) or (u1,u2,di) on a fixed wheel.
    """
    curves = {}
    if mode == "GLYPH":
        for a, b in unique_keys:
            oa = idx_map.get(a)
            ob = idx_map.get(b)
            if not oa or not ob:
                continue
            tot = 0
            acc = np.zeros(360, dtype=np.float64)
            for r1, a1 in oa:
                for r2, a2 in ob:
                    if r1 in outer_rings and r2 in inner_rings:
                        tot += 1
                        acc += delta_hit_mask(a1, a2, tol)
                    elif r2 in outer_rings and r1 in inner_rings:
                        tot += 1
                        acc += delta_hit_mask(a2, a1, tol)
            if tot > 0:
                curves[(a, b)] = acc / tot
    else:
        pp_cache = {}
        for u1, u2, di in unique_keys:
            pps = extract_contextual_piece_pairs(u1, u2, di, idx_map)
            if not pps:
                continue
            tot = 0
            acc = np.zeros(360, dtype=np.float64)
            for p1, p2 in pps:
                k = (p1, p2)
                if k not in pp_cache:
                    t_pp = 0
                    a_pp = np.zeros(360, dtype=np.float64)
                    for r1, a1 in idx_map[p1]:
                        for r2, a2 in idx_map[p2]:
                            if r1 in outer_rings and r2 in inner_rings:
                                t_pp += 1
                                a_pp += delta_hit_mask(a1, a2, tol)
                            elif r2 in outer_rings and r1 in inner_rings:
                                t_pp += 1
                                a_pp += delta_hit_mask(a2, a1, tol)
                    pp_cache[k] = (t_pp, a_pp)
                t_pp, a_pp = pp_cache[k]
                tot += t_pp
                acc += a_pp
            if tot > 0:
                curves[(u1, u2, di)] = acc / tot
    return curves


def eval_track_c_from_curves(pairs, curves, mode):
    curve = np.zeros(360, dtype=np.float64)
    n_elig = 0
    if mode == "GLYPH":
        cnts = Counter((a, b) for _, _, _, _, _, a, b in pairs)
    else:
        cnts = Counter((u1, u2, di) for _, _, u1, u2, di, _, _ in pairs)
    for k, cnt in cnts.items():
        c = curves.get(k)
        if c is not None:
            curve += c * cnt
            n_elig += cnt
    return (curve / n_elig if n_elig else curve), n_elig


def add_delta_interval(diff_arr, a1, a2, tol=5.0):
    """
    Exact O(1) difference-array accumulation equivalent to adding delta_hit_mask(a1, a2, tol)
    onto integer grid 0..359. Call np.cumsum(diff_arr[:360]) after accumulating all intervals.
    """
    lo1, hi1 = a1
    lo2, hi2 = a2
    span1 = (hi1 - lo1) % 360.0
    span2 = (hi2 - lo2) % 360.0
    total_span = span1 + span2 + 2.0 * tol
    if total_span >= 360.0 - 1e-9:
        diff_arr[0] += 1.0
        return
    start = (lo1 - hi2 - tol) % 360.0
    end = start + total_span
    # Integers d in 0..359 with ((d - start) % 360) <= total_span + 1e-9
    d0 = math.ceil(start - 1e-9)
    d1 = math.floor(end + 1e-9)
    if d1 < d0:
        return
    if d1 - d0 + 1 >= 360:
        diff_arr[0] += 1.0
        return
    s0 = d0 % 360
    s1 = d1 % 360
    if s0 <= s1:
        diff_arr[s0] += 1.0
        diff_arr[s1 + 1] -= 1.0
    else:
        diff_arr[s0] += 1.0
        diff_arr[360] -= 1.0
        diff_arr[0] += 1.0
        diff_arr[s1 + 1] -= 1.0


def track_c_curve_glyph(pairs, unit_occs, outer_rings, inner_rings, tol=5.0):
    """
    Exact 360-deg curve of glyph_density(Delta) when inner_rings are rotated by +Delta
    relative to outer_rings. Both directions (a on outer, b on inner) and (a on inner, b on outer).
    """
    pair_counts = Counter((a, b) for _, _, _, _, _, a, b in pairs)
    curve = np.zeros(360, dtype=np.float64)
    n_elig = 0
    for (a, b), cnt in pair_counts.items():
        oa = unit_occs.get(a)
        ob = unit_occs.get(b)
        if not oa or not ob:
            continue
        tot = 0
        diff_arr = np.zeros(361, dtype=np.float64)
        for r1, a1 in oa:
            for r2, a2 in ob:
                if r1 in outer_rings and r2 in inner_rings:
                    tot += 1
                    add_delta_interval(diff_arr, a1, a2, tol)
                elif r2 in outer_rings and r1 in inner_rings:
                    tot += 1
                    add_delta_interval(diff_arr, a2, a1, tol)
        if tot == 0:
            continue
        curve += (np.cumsum(diff_arr[:360]) / tot) * cnt
        n_elig += cnt
    return (curve / n_elig if n_elig else curve), n_elig


def track_c_curve_piece(pairs, piece_occs, outer_rings, inner_rings, tol=5.0):
    """
    Exact 360-deg curve of piece_density(Delta) when inner_rings are rotated by +Delta
    relative to outer_rings.
    """
    type_counts = Counter((u1, u2, di) for _, _, u1, u2, di, _, _ in pairs)
    pp_cache = {}
    curve = np.zeros(360, dtype=np.float64)
    n_elig = 0
    for (u1, u2, di), cnt in type_counts.items():
        pps = extract_contextual_piece_pairs(u1, u2, di, piece_occs)
        if not pps:
            continue
        tot = 0
        diff_tot = np.zeros(361, dtype=np.float64)
        for p1, p2 in pps:
            key = (p1, p2)
            if key not in pp_cache:
                t_pp = 0
                d_pp = np.zeros(361, dtype=np.float64)
                for r1, a1 in piece_occs[p1]:
                    for r2, a2 in piece_occs[p2]:
                        if r1 in outer_rings and r2 in inner_rings:
                            t_pp += 1
                            add_delta_interval(d_pp, a1, a2, tol)
                        elif r2 in outer_rings and r1 in inner_rings:
                            t_pp += 1
                            add_delta_interval(d_pp, a2, a1, tol)
                pp_cache[key] = (t_pp, d_pp)
            t_pp, d_pp = pp_cache[key]
            tot += t_pp
            diff_tot += d_pp
        if tot == 0:
            continue
        curve += (np.cumsum(diff_tot[:360]) / tot) * cnt
        n_elig += cnt
    return (curve / n_elig if n_elig else curve), n_elig


def build_planted_controls(zl_pages, unit_occs_134, piece_occs_134):
    """
    Build 3 calibrated positive controls (50% wheel radial rhyme / 50% ZL_B non-adjacent noise)
    on exact ZL_B per-page rhyme counts:
      1. PLANT_RADIAL_GLYPH_0: 50% true <=5 deg cross-ring (a, b) pairs on {1,3,4}
      2. PLANT_RADIAL_PIECE_0: 50% true <=5 deg cross-ring 1-sub contextual piece pairs on {1,3,4}
      3. PLANT_RADIAL_PIECE_90: 50% true <=5 deg (R1, R4) 1-sub contextual piece pairs at Delta=+90 deg
    """
    # Collect true aligned unit pairs on {1,3,4} at Delta=0
    units_list = sorted(unit_occs_134.keys())
    aligned_glyphs = []
    for i, a in enumerate(units_list):
        for b in units_list[i + 1 :]:
            for r1, a1 in unit_occs_134[a]:
                for r2, a2 in unit_occs_134[b]:
                    if r1 != r2 and arc_dist(a1, a2) <= 5.0:
                        aligned_glyphs.append((a, b))
                        aligned_glyphs.append((b, a))

    # Collect true aligned 1-sub contextual piece pairs (len >= 2) on {1,3,4} at Delta=0
    pieces_by_len = defaultdict(list)
    for p_key in piece_occs_134:
        pieces_by_len[len(p_key)].append(p_key)

    aligned_pieces_0 = []
    aligned_pieces_90_r1r4 = []
    for length, plist in pieces_by_len.items():
        by_tpl = defaultdict(list)
        for p in plist:
            for k in range(length):
                by_tpl[(k, p[:k], p[k + 1 :])].append(p)
        for (k, _, _), grp in by_tpl.items():
            if len(grp) < 2:
                continue
            for i1 in range(len(grp)):
                p1 = grp[i1]
                for i2 in range(i1 + 1, len(grp)):
                    p2 = grp[i2]
                    for r1, a1 in piece_occs_134[p1]:
                        for r2, a2 in piece_occs_134[p2]:
                            if r1 == r2:
                                continue
                            if arc_dist(a1, a2) <= 5.0:
                                aligned_pieces_0.append((p1, p2, k))
                                aligned_pieces_0.append((p2, p1, k))
                            # For Delta=+90 deg on R4 relative to R1
                            if r1 == 1 and r2 == 4:
                                a2_90 = ((a2[0] + 90.0) % 360.0, (a2[1] + 90.0) % 360.0)
                                if arc_dist(a1, a2_90) <= 5.0:
                                    aligned_pieces_90_r1r4.append((p1, p2, k))
                            elif r1 == 4 and r2 == 1:
                                a1_90 = ((a1[0] + 90.0) % 360.0, (a1[1] + 90.0) % 360.0)
                                if arc_dist(a2, a1_90) <= 5.0:
                                    aligned_pieces_90_r1r4.append((p2, p1, k))

    assert aligned_glyphs and aligned_pieces_0 and aligned_pieces_90_r1r4, (
        f"Empty plant pools: g={len(aligned_glyphs)}, p0={len(aligned_pieces_0)}, p90={len(aligned_pieces_90_r1r4)}"
    )

    def make_plant_pages(seed_tag, kind):
        rng = random.Random(det_seed(seed_tag))
        out = []
        for pg in zl_pages:
            k = len(pg["adj"])
            na = pg["non_adj"]
            new_adj = []
            for _ in range(k):
                if rng.random() < 0.50:
                    if kind == "glyph0":
                        a, b = rng.choice(aligned_glyphs)
                        u1 = ("o", a, "r")
                        u2 = ("o", b, "r")
                        new_adj.append(("".join(u1), "".join(u2), u1, u2, 1, a, b))
                    elif kind == "piece0":
                        p1, p2, di = rng.choice(aligned_pieces_0)
                        new_adj.append(("".join(p1), "".join(p2), p1, p2, di, p1[di], p2[di]))
                    elif kind == "piece90":
                        p1, p2, di = rng.choice(aligned_pieces_90_r1r4)
                        new_adj.append(("".join(p1), "".join(p2), p1, p2, di, p1[di], p2[di]))
                else:
                    if na:
                        new_adj.append(rng.choice(na))
                    else:
                        new_adj.append(rng.choice(pg["adj"]))
            out.append({"name": pg["name"], "adj": new_adj, "non_adj": na})
        return out

    return (
        make_plant_pages("PLANT_RADIAL_GLYPH_0", "glyph0"),
        make_plant_pages("PLANT_RADIAL_PIECE_0", "piece0"),
        make_plant_pages("PLANT_RADIAL_PIECE_90", "piece90"),
        (len(aligned_glyphs), len(aligned_pieces_0), len(aligned_pieces_90_r1r4)),
    )


def main():
    t0 = time.time()
    ring_items = extract_ring_items((1, 2, 3, 4))

    # Sanity 1: Verify the 3 radial examples cited in docs/teorie/teorie.toml (rym_stridani_prstencu)
    def find_item(r, text_sub):
        for it in ring_items[r]:
            if it["text"] == text_sub:
                return it
        raise ValueError(f"Item {text_sub} not found on ring {r}")

    kar = find_item(1, "karody")
    tch = find_item(3, "tchor")
    teo = find_item(4, "teodar")
    ked = find_item(3, "kedar")
    oto = find_item(4, "otodal")
    dka = find_item(1, "dkals")
    che = find_item(3, "chety")
    print(
        f"[Sanity 1 teorie.toml examples] "
        f"karody(R1:{kar['start']:.1f}-{kar['end']:.1f}) vs tchor(R3:{tch['start']:.1f}-{tch['end']:.1f}) gap={arc_dist((kar['start'],kar['end']),(tch['start'],tch['end'])):.2f} deg, "
        f"vs teodar(R4:{teo['start']:.1f}-{teo['end']:.1f}) gap={arc_dist((kar['start'],kar['end']),(teo['start'],teo['end'])):.2f} deg; "
        f"kedar(R3:{ked['start']:.1f}-{ked['end']:.1f}) vs otodal(R4:{oto['start']:.1f}-{oto['end']:.1f}) gap={arc_dist((ked['start'],ked['end']),(oto['start'],oto['end'])):.2f} deg; "
        f"dkals(R1:{dka['start']:.1f}-{dka['end']:.1f}) vs chety(R3:{che['start']:.1f}-{che['end']:.1f}) gap={arc_dist((dka['start'],dka['end']),(che['start'],che['end'])):.2f} deg.",
        flush=True,
    )

    # Sanity 2: Verify RING_ROT preserves item counts and widths + arc_dist_fast == arc_dist_ref
    rot_chk = rotate_ring_items(ring_items, random.Random(SEED), (1, 2, 3, 4))
    for r in (1, 2, 3, 4):
        assert len(rot_chk[r]) == len(ring_items[r])
        for a, b in zip(ring_items[r], rot_chk[r]):
            assert abs(arc_span(a["start"], a["end"]) - arc_span(b["start"], b["end"])) < 1e-6
    rng_ad = random.Random(SEED + 7)
    for _ in range(500):
        a1 = (rng_ad.random() * 360.0, rng_ad.random() * 360.0)
        a2 = (rng_ad.random() * 360.0, rng_ad.random() * 360.0)
        assert abs(arc_dist(a1, a2) - arc_dist_ref(a1, a2)) < 1e-7
        d_arr = np.zeros(361, dtype=np.float64)
        add_delta_interval(d_arr, a1, a2, 5.0)
        assert np.array_equal(np.cumsum(d_arr[:360]).astype(np.uint8), delta_hit_mask(a1, a2, 5.0))
    print("[Sanity 2 RING_ROT, Fast Arc Dist & Prefix-Sum Delta] 100% exact on 500 random arc pairs.", flush=True)

    # Pre-build 200 RING_ROT and 200 DEALT_MATCHED wheel ensembles (shared across corpora for exact comparability)
    u_134_real, p_134_real = build_unit_and_piece_index(ring_items, (1, 3, 4))
    u_1234_real, _ = build_unit_and_piece_index(ring_items, (1, 2, 3, 4))

    rng_rot = random.Random(det_seed("NULL_RING_ROT"))
    rot_wheels_134 = []
    rot_wheels_1234 = []
    for _ in range(N_NULL):
        rw = rotate_ring_items(ring_items, rng_rot, (1, 2, 3, 4))
        rot_wheels_134.append(build_unit_and_piece_index(rw, (1, 3, 4)))
        rot_wheels_1234.append(build_unit_and_piece_index(rw, (1, 2, 3, 4))[0])

    rng_deal = random.Random(det_seed("NULL_DEALT_MATCHED"))
    deal_wheels_134 = []
    deal_wheels_1234 = []
    for _ in range(N_NULL):
        dw = deal_ring_items(ring_items, rng_deal, (1, 3, 4))
        deal_wheels_134.append(build_unit_and_piece_index(dw, (1, 3, 4)))
        deal_wheels_1234.append(build_unit_and_piece_index(dw, (1, 2, 3, 4))[0])
    print(f"Prebuilt {N_NULL} RING_ROT and {N_NULL} DEALT_MATCHED wheel ensembles in {time.time() - t0:.1f}s.", flush=True)

    # Load corpora
    corpora = {}
    for cname, tr, lang in (
        ("ZL_B", "zl", "B"),
        ("IT_B", "it", "B"),
        ("ZL_A", "zl", "A"),
        ("IT_A", "it", "A"),
    ):
        pgs = load_rhyme_pages(tr, lang)
        n_adj = sum(len(p["adj"]) for p in pgs)
        n_na = sum(len(p["non_adj"]) for p in pgs)
        print(f"Loaded {cname}: pages={len(pgs)}, adj_1sub={n_adj}, non_adj_pool={n_na}", flush=True)
        corpora[cname] = pgs

    pl_g0, pl_p0, pl_p90, pool_sz = build_planted_controls(corpora["ZL_B"], u_134_real, p_134_real)
    print(f"[Plant Setup] Aligned pools: glyphs_0={pool_sz[0]}, pieces_0={pool_sz[1]}, pieces_90_R1R4={pool_sz[2]}", flush=True)
    corpora["PLANT_GLYPH_0"] = pl_g0
    corpora["PLANT_PIECE_0"] = pl_p0
    corpora["PLANT_PIECE_90"] = pl_p90

    # === TRACK A & TRACK B (Delta = 0 deg) ===
    print("\n=== TRACK A (GLYPH) & TRACK B (PIECE) AT DRAWN ALIGNMENT (Delta=0, 200x nulls) ===", flush=True)
    ab_rows = []
    for cname in ("ZL_B", "IT_B", "ZL_A", "IT_A", "PLANT_GLYPH_0", "PLANT_PIECE_0"):
        pgs = corpora[cname]
        adj_pairs = [x for p in pgs for x in p["adj"]]
        rng_na = random.Random(det_seed("NA_AB", cname))
        na_draws = [sample_non_adj_dataset(pgs, rng_na) for _ in range(N_NULL)]

        # Track A: {1,3,4} and {1,2,3,4}
        all_ab_na = {(a, b) for dr in na_draws for _, _, _, _, _, a, b in dr}
        for rlabel, u_real, rot_us, deal_us in (
            ("R134", u_134_real, [x[0] for x in rot_wheels_134], [x[0] for x in deal_wheels_134]),
            ("R1234", u_1234_real, rot_wheels_1234, deal_wheels_1234),
        ):
            obs = eval_track_a(adj_pairs, u_real)
            rot_r = [eval_track_a(adj_pairs, u) for u in rot_us]
            deal_r = [eval_track_a(adj_pairs, u) for u in deal_us]
            na_stats = precompute_track_a_stats(all_ab_na, u_real)
            na_r = [eval_track_a_precomputed(dr, na_stats) for dr in na_draws]

            gt_rot = sum(1 for x in rot_r if obs["density"] > x["density"])
            gt_deal = sum(1 for x in deal_r if obs["density"] > x["density"])
            gt_na = sum(1 for x in na_r if obs["density"] > x["density"])
            gt_rot_a5 = sum(1 for x in rot_r if obs["any5"] > x["any5"])
            gt_deal_a5 = sum(1 for x in deal_r if obs["any5"] > x["any5"])
            gt_na_a5 = sum(1 for x in na_r if obs["any5"] > x["any5"])
            kt_rot = sum(1 for x in rot_r if obs["kt_density"] > x["kt_density"])
            kt_deal = sum(1 for x in deal_r if obs["kt_density"] > x["kt_density"])
            print(
                f"  TA_{rlabel:5s} {cname:13s} | n={obs['n_elig']:4d} | dens={100*obs['density']:5.2f}% "
                f"(ROT:{gt_rot:3d}[{100*np.mean([x['density'] for x in rot_r]):5.2f}] "
                f"DEAL:{gt_deal:3d}[{100*np.mean([x['density'] for x in deal_r]):5.2f}] "
                f"NA:{gt_na:3d}[{100*np.mean([x['density'] for x in na_r]):5.2f}]) | "
                f"any5={100*obs['any5']:5.2f}% ({gt_rot_a5}/{gt_deal_a5}/{gt_na_a5}) | "
                f"kt(n={obs['kt_n']}):{100*obs['kt_density']:5.2f}% ({kt_rot}/{kt_deal})",
                flush=True,
            )
            ab_rows.append(
                {
                    "track": f"A_{rlabel}",
                    "corpus": cname,
                    "n_elig": obs["n_elig"],
                    "density_pct": f"{100*obs['density']:.2f}",
                    "rot_dens_mean": f"{100*np.mean([x['density'] for x in rot_r]):.2f}",
                    "gt_rot_dens": f"{gt_rot}/{N_NULL}",
                    "deal_dens_mean": f"{100*np.mean([x['density'] for x in deal_r]):.2f}",
                    "gt_deal_dens": f"{gt_deal}/{N_NULL}",
                    "na_dens_mean": f"{100*np.mean([x['density'] for x in na_r]):.2f}",
                    "gt_na_dens": f"{gt_na}/{N_NULL}",
                    "any5_pct": f"{100*obs['any5']:.2f}",
                    "gt_rot_any5": f"{gt_rot_a5}/{N_NULL}",
                    "gt_deal_any5": f"{gt_deal_a5}/{N_NULL}",
                    "gt_na_any5": f"{gt_na_a5}/{N_NULL}",
                    "any0_pct": f"{100*obs['any0']:.2f}",
                    "any10_pct": f"{100*obs['any10']:.2f}",
                    "extra": f"kt_n={obs['kt_n']};kt_dens={100*obs['kt_density']:.2f}%;kt_rot={kt_rot}/{N_NULL};kt_deal={kt_deal}/{N_NULL}",
                }
            )

        # Track B: contextual pieces len >= 2 on {1,3,4}
        obs_b = eval_track_b(adj_pairs, p_134_real)
        rot_b = [eval_track_b(adj_pairs, x[1]) for x in rot_wheels_134]
        deal_b = [eval_track_b(adj_pairs, x[1]) for x in deal_wheels_134]
        all_t_na = {(u1, u2, di) for dr in na_draws for _, _, u1, u2, di, _, _ in dr}
        na_b_stats = precompute_track_b_type_stats(all_t_na, p_134_real)
        na_b = [eval_track_b_precomputed(dr, na_b_stats) for dr in na_draws]

        gt_rot_d = sum(1 for x in rot_b if obs_b["density"] > x["density"])
        gt_deal_d = sum(1 for x in deal_b if obs_b["density"] > x["density"])
        gt_na_d = sum(1 for x in na_b if obs_b["density"] > x["density"])
        gt_rot_a = sum(1 for x in rot_b if obs_b["any5"] > x["any5"])
        gt_deal_a = sum(1 for x in deal_b if obs_b["any5"] > x["any5"])
        gt_na_a = sum(1 for x in na_b if obs_b["any5"] > x["any5"])
        print(
            f"  TB_PIECE {cname:13s} | n={obs_b['n_elig']:4d} | dens={100*obs_b['density']:5.2f}% "
            f"(ROT:{gt_rot_d:3d}[{100*np.mean([x['density'] for x in rot_b]):5.2f}] "
            f"DEAL:{gt_deal_d:3d}[{100*np.mean([x['density'] for x in deal_b]):5.2f}] "
            f"NA:{gt_na_d:3d}[{100*np.mean([x['density'] for x in na_b]):5.2f}]) | "
            f"any5={100*obs_b['any5']:5.2f}% "
            f"(ROT:{gt_rot_a:3d}[{100*np.mean([x['any5'] for x in rot_b]):5.2f}] "
            f"DEAL:{gt_deal_a:3d}[{100*np.mean([x['any5'] for x in deal_b]):5.2f}] "
            f"NA:{gt_na_a:3d}[{100*np.mean([x['any5'] for x in na_b]):5.2f}])",
            flush=True,
        )
        ab_rows.append(
            {
                "track": "B_PIECE_R134",
                "corpus": cname,
                "n_elig": obs_b["n_elig"],
                "density_pct": f"{100*obs_b['density']:.2f}",
                "rot_dens_mean": f"{100*np.mean([x['density'] for x in rot_b]):.2f}",
                "gt_rot_dens": f"{gt_rot_d}/{N_NULL}",
                "deal_dens_mean": f"{100*np.mean([x['density'] for x in deal_b]):.2f}",
                "gt_deal_dens": f"{gt_deal_d}/{N_NULL}",
                "na_dens_mean": f"{100*np.mean([x['density'] for x in na_b]):.2f}",
                "gt_na_dens": f"{gt_na_d}/{N_NULL}",
                "any5_pct": f"{100*obs_b['any5']:.2f}",
                "gt_rot_any5": f"{gt_rot_a}/{N_NULL}",
                "gt_deal_any5": f"{gt_deal_a}/{N_NULL}",
                "gt_na_any5": f"{gt_na_a}/{N_NULL}",
                "any0_pct": f"{100*obs_b['any0']:.2f}",
                "any10_pct": f"{100*obs_b['any10']:.2f}",
                "extra": f"rot_a5={100*np.mean([x['any5'] for x in rot_b]):.2f}%;deal_a5={100*np.mean([x['any5'] for x in deal_b]):.2f}%;na_a5={100*np.mean([x['any5'] for x in na_b]):.2f}%",
            }
        )

    # === TRACK C: FIXED RELATIVE ROTATION Delta* (odd -> even, 200x nulls) ===
    print("\n=== TRACK C: FIXED RELATIVE ROTATION Delta* (odd -> even, 200x nulls) ===", flush=True)
    c_rows = []
    ring_pairs_c = [
        ("R1_R3", {1}, {3}, False),
        ("R1_R4", {1}, {4}, False),
        ("R3_R4", {3}, {4}, False),
        ("D12_34", {1}, {3, 4}, True),
    ]
    for cname in ("ZL_B", "IT_B", "ZL_A", "IT_A", "PLANT_PIECE_90"):
        pgs = corpora[cname]
        odd_pgs = [p for i, p in enumerate(pgs) if i % 2 == 0]
        even_pgs = [p for i, p in enumerate(pgs) if i % 2 == 1]
        odd_adj = [x for p in odd_pgs for x in p["adj"]]
        even_adj = [x for p in even_pgs for x in p["adj"]]

        rng_na_c = random.Random(det_seed("NA_C", cname))
        na_odd_even = [(sample_non_adj_dataset(odd_pgs, rng_na_c), sample_non_adj_dataset(even_pgs, rng_na_c)) for _ in range(N_NULL)]

        for rname, out_r, in_r, rot_meaningful in ring_pairs_c:
            # Skip non-R1_R4 for PLANT_PIECE_90 except R1_R4 and D12_34
            if cname == "PLANT_PIECE_90" and rname not in ("R1_R4", "D12_34"):
                continue
            for mode in ("PIECE", "GLYPH"):
                if cname == "PLANT_PIECE_90" and mode == "GLYPH":
                    continue
                fn = track_c_curve_piece if mode == "PIECE" else track_c_curve_glyph
                idx_real = p_134_real if mode == "PIECE" else u_134_real
                idx_slot = 1 if mode == "PIECE" else 0

                c_odd, n_o = fn(odd_adj, idx_real, out_r, in_r)
                c_even, n_e = fn(even_adj, idx_real, out_r, in_r)
                d_star = int(np.argmax(c_odd))
                ev_obs = float(c_even[d_star])

                # Null 1: RING_ROT (only non-trivial for 3-ring D12_34; exact 2-ring rotation-invariant otherwise)
                if rot_meaningful:
                    rot_vals = []
                    for rw in rot_wheels_134:
                        co, _ = fn(odd_adj, rw[idx_slot], out_r, in_r)
                        ce, _ = fn(even_adj, rw[idx_slot], out_r, in_r)
                        rot_vals.append(float(ce[int(np.argmax(co))]))
                    gt_rot_s = f"{sum(1 for x in rot_vals if ev_obs > x)}/{N_NULL}"
                    rot_m_s = f"{100*np.mean(rot_vals):.2f}"
                else:
                    gt_rot_s = "N/A_2RING_INV"
                    rot_m_s = "N/A"

                # Null 2: DEALT_MATCHED
                deal_vals = []
                for dw in deal_wheels_134:
                    co, _ = fn(odd_adj, dw[idx_slot], out_r, in_r)
                    ce, _ = fn(even_adj, dw[idx_slot], out_r, in_r)
                    deal_vals.append(float(ce[int(np.argmax(co))]))
                gt_deal = sum(1 for x in deal_vals if ev_obs > x)

                # Null 3: NON_ADJ_SAME_PAGE (precompute curves once on real wheel!)
                if mode == "GLYPH":
                    na_keys = {(a, b) for no_p, ne_p in na_odd_even for _, _, _, _, _, a, b in no_p + ne_p}
                else:
                    na_keys = {(u1, u2, di) for no_p, ne_p in na_odd_even for _, _, u1, u2, di, _, _ in no_p + ne_p}
                na_curves = precompute_track_c_type_curves(na_keys, idx_real, mode, out_r, in_r)
                na_vals = []
                for no_p, ne_p in na_odd_even:
                    co, _ = eval_track_c_from_curves(no_p, na_curves, mode)
                    ce, _ = eval_track_c_from_curves(ne_p, na_curves, mode)
                    na_vals.append(float(ce[int(np.argmax(co))]))
                gt_na = sum(1 for x in na_vals if ev_obs > x)

                print(
                    f"  TC_{mode:5s} {rname:6s} {cname:14s} | n_e={n_e:4d} | D*={d_star:3d} deg "
                    f"even={100*ev_obs:5.2f}% | ROT:{gt_rot_s:13s} "
                    f"DEAL:{gt_deal:3d}[{100*np.mean(deal_vals):5.2f}] "
                    f"NA:{gt_na:3d}[{100*np.mean(na_vals):5.2f}]",
                    flush=True,
                )
                c_rows.append(
                    {
                        "mode": mode,
                        "rings": rname,
                        "corpus": cname,
                        "n_odd": n_o,
                        "n_even": n_e,
                        "delta_star_odd": d_star,
                        "odd_pct": f"{100*float(c_odd[d_star]):.2f}",
                        "even_pct": f"{100*ev_obs:.2f}",
                        "rot_mean": rot_m_s,
                        "gt_rot": gt_rot_s,
                        "deal_mean": f"{100*np.mean(deal_vals):.2f}",
                        "gt_deal": f"{gt_deal}/{N_NULL}",
                        "na_mean": f"{100*np.mean(na_vals):.2f}",
                        "gt_na": f"{gt_na}/{N_NULL}",
                    }
                )

    with open(os.path.join(OUT_DIR, "rhyme_radial_tracks_ab.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ab_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(ab_rows)

    with open(os.path.join(OUT_DIR, "rhyme_radial_track_c.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(c_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(c_rows)

    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
