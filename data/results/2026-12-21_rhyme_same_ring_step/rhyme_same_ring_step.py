"""
Same-ring angular stepping of 1-substitution rhyming neighbors on physical f57v
(testing the 1 Nov same-ring variant of rym_stridani_prstencu) (I633).

Follows pre-registered plan.md (commit dcd2792d) with zero parameter deviations.
Directly loads glyph angles from box.sources.wheel.glyphs and verifies against box.wheel.arcs.
"""

import csv
import math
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
UNIT_RE = re.compile(r"c[ktpf]h|ch|sh|.")
CANONICAL_STEPS = (90, 270, 180)
TOL_PRIMARY = 10.0
TOL_TIGHT = 5.0


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def arc_span(lo, hi):
    return (hi - lo) % 360.0


def arc_dist_ref(a1, a2):
    lo1, hi1 = a1
    lo2, hi2 = a2
    arc1 = arcs.arc(lo1, hi1)
    arc2 = arcs.arc(lo2, hi2)
    if arcs.meet(arc1, arc2) is not None:
        return 0.0
    return float(arcs.gap(arc1, arc2))


def arc_dist(a1, a2):
    lo1, hi1 = a1
    lo2, hi2 = a2
    s1 = (hi1 - lo1) % 360.0
    s2 = (hi2 - lo2) % 360.0
    if ((lo2 - lo1) % 360.0) <= s1 + 1e-9 or ((lo1 - lo2) % 360.0) <= s2 + 1e-9:
        return 0.0
    g1 = (lo2 - hi1) % 360.0
    g2 = (lo1 - hi2) % 360.0
    return g1 if g1 < g2 else g2


def add_step_interval(diff_arr, a1, a2, tol=10.0):
    """
    Exact O(1) difference-array accumulation for integer S in 0..359 such that
    arc_dist(shifted(a1, S), a2) <= tol (i.e. a2 lies +S deg clockwise from a1).
    Equivalent to S in [lo2 - hi1 - tol, hi2 - lo1 + tol] (mod 360).
    """
    lo1, hi1 = a1
    lo2, hi2 = a2
    span1 = (hi1 - lo1) % 360.0
    span2 = (hi2 - lo2) % 360.0
    total_span = span1 + span2 + 2.0 * tol
    if total_span >= 360.0 - 1e-9:
        diff_arr[0] += 1.0
        return
    start = (lo2 - hi1 - tol) % 360.0
    end = start + total_span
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


def extract_ring_items(rings=(1, 3, 4)):
    ring_items = {}
    for r in rings:
        items_out = []
        for gi in wheel_src.glyphs(r):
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


def deal_ring_items(ring_items, rng, rings_to_deal=(1, 3, 4)):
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


def build_piece_index_by_ring(ring_items, rings=(1, 3, 4)):
    """
    piece_by_ring[r][piece_tuple] -> list of (lo, hi) arcs on ring r (len >= 2 units).
    """
    out = {}
    for r in rings:
        p_map = defaultdict(list)
        for it in ring_items[r]:
            us = it["units"]
            m = len(us)
            for i in range(m):
                for j in range(i + 2, m + 1):
                    p_key = tuple(us[k][0] for k in range(i, j))
                    p_arc = (us[i][1][0], us[j - 1][1][1])
                    p_map[p_key].append(p_arc)
        out[r] = p_map
    return out


def load_rhyme_pages(tr_name, lang):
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

        tok_pos = [(l_i, j_i, w) for l_i, ln in enumerate(lines) for j_i, w in enumerate(ln)]
        by_len = defaultdict(list)
        for l_i, j_i, w in tok_pos:
            u = word_units[w]
            if len(u) >= 2:
                by_len[len(u)].append((l_i, j_i, w, u))

        non_adj = []
        for length, items_l in by_len.items():
            by_tpl = defaultdict(list)
            for l_i, j_i, w, u in items_l:
                for k in range(length):
                    by_tpl[(k, u[:k], u[k + 1 :])].append((l_i, j_i, w, u))
            for (k, _, _), grp in by_tpl.items():
                if len(grp) < 2:
                    continue
                ng = len(grp)
                for i1 in range(ng):
                    l1, j1, w1, u1 = grp[i1]
                    for i2 in range(i1 + 1, ng):
                        l2, j2, w2, u2 = grp[i2]
                        if w1 == w2:
                            continue
                        if l1 == l2 and abs(j1 - j2) <= 1:
                            continue
                        # Preserve reading order (earlier word -> later word) for directional fairness
                        if (l1, j1) < (l2, j2):
                            non_adj.append((w1, w2, u1, u2, k, u1[k], u2[k]))
                        else:
                            non_adj.append((w2, w1, u2, u1, k, u2[k], u1[k]))

        pages_out.append({"name": p.name, "adj": adj, "non_adj": non_adj})
    return pages_out


def sample_non_adj_dataset(pages, rng):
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


def same_ring_curve(pairs, p_by_ring, scope_rings, tol=10.0):
    """
    Exact float64[360] directed same-ring density curve for S in 0..359.
    """
    type_counts = Counter((u1, u2, di) for _, _, u1, u2, di, _, _ in pairs)
    pp_cache = {}
    curve = np.zeros(360, dtype=np.float64)
    n_elig = 0

    for (u1, u2, di), cnt in type_counts.items():
        n = len(u1)
        tot = 0
        diff_tot = np.zeros(361, dtype=np.float64)
        for s in range(0, di + 1):
            for e in range(max(di + 1, s + 2), n + 1):
                p1 = u1[s:e]
                p2 = u2[s:e]
                for r in scope_rings:
                    pr = p_by_ring[r]
                    if p1 not in pr or p2 not in pr:
                        continue
                    key = (r, p1, p2)
                    if key not in pp_cache:
                        t_pp = 0
                        d_pp = np.zeros(361, dtype=np.float64)
                        for a1 in pr[p1]:
                            for a2 in pr[p2]:
                                t_pp += 1
                                add_step_interval(d_pp, a1, a2, tol)
                        pp_cache[key] = (t_pp, d_pp)
                    t_pp, d_pp = pp_cache[key]
                    tot += t_pp
                    diff_tot += d_pp
        if tot == 0:
            continue
        curve += (np.cumsum(diff_tot[:360]) / tot) * cnt
        n_elig += cnt

    return (curve / n_elig if n_elig else curve), n_elig


def precompute_same_ring_type_curves(unique_types, p_by_ring, scope_rings, tol=10.0):
    pp_cache = {}
    curves = {}
    for u1, u2, di in unique_types:
        n = len(u1)
        tot = 0
        diff_tot = np.zeros(361, dtype=np.float64)
        for s in range(0, di + 1):
            for e in range(max(di + 1, s + 2), n + 1):
                p1 = u1[s:e]
                p2 = u2[s:e]
                for r in scope_rings:
                    pr = p_by_ring[r]
                    if p1 not in pr or p2 not in pr:
                        continue
                    key = (r, p1, p2)
                    if key not in pp_cache:
                        t_pp = 0
                        d_pp = np.zeros(361, dtype=np.float64)
                        for a1 in pr[p1]:
                            for a2 in pr[p2]:
                                t_pp += 1
                                add_step_interval(d_pp, a1, a2, tol)
                        pp_cache[key] = (t_pp, d_pp)
                    t_pp, d_pp = pp_cache[key]
                    tot += t_pp
                    diff_tot += d_pp
        if tot > 0:
            curves[(u1, u2, di)] = np.cumsum(diff_tot[:360]) / tot
    return curves


def eval_curve_from_cache(pairs, curves):
    curve = np.zeros(360, dtype=np.float64)
    n_elig = 0
    for key, cnt in Counter((u1, u2, di) for _, _, u1, u2, di, _, _ in pairs).items():
        c = curves.get(key)
        if c is not None:
            curve += c * cnt
            n_elig += cnt
    return (curve / n_elig if n_elig else curve), n_elig


def undirected_curve(c_dir):
    """
    Symmetric curve for |S| in 1..180: average of +S and (360-S)%360 (at 180 just c_dir[180]).
    """
    out = np.zeros(181, dtype=np.float64)
    out[0] = c_dir[0]
    for s in range(1, 180):
        out[s] = 0.5 * (c_dir[s] + c_dir[360 - s])
    out[180] = c_dir[180]
    return out


def build_plant_same_ring_90(zl_pages, p_by_ring):
    """
    50% genuine same-ring 1-sub contextual piece pairs (len >= 2) with p2 sitting
    +90 deg (+-10 deg) clockwise from p1 on the same ring r in {1,3,4};
    50% ZL_B non-adjacent same-page rhymes.
    """
    pool_90 = []
    for r in (1, 3, 4):
        pr = p_by_ring[r]
        by_len = defaultdict(list)
        for p in pr:
            by_len[len(p)].append(p)
        for length, plist in by_len.items():
            by_tpl = defaultdict(list)
            for p in plist:
                for k in range(length):
                    by_tpl[(k, p[:k], p[k + 1 :])].append(p)
            for (k, _, _), grp in by_tpl.items():
                if len(grp) < 2:
                    continue
                for p1 in grp:
                    for p2 in grp:
                        if p1 == p2:
                            continue
                        for a1 in pr[p1]:
                            a1_sh = ((a1[0] + 90.0) % 360.0, (a1[1] + 90.0) % 360.0)
                            for a2 in pr[p2]:
                                if arc_dist(a1_sh, a2) <= 10.0:
                                    pool_90.append((r, p1, p2, k))

    assert pool_90, "Empty +90 deg same-ring plant pool"
    rng = random.Random(det_seed("PLANT_SAME_RING_90"))
    out = []
    for pg in zl_pages:
        k_n = len(pg["adj"])
        na = pg["non_adj"]
        new_adj = []
        for _ in range(k_n):
            if rng.random() < 0.50:
                _, p1, p2, di = rng.choice(pool_90)
                new_adj.append(("".join(p1), "".join(p2), p1, p2, di, p1[di], p2[di]))
            else:
                new_adj.append(rng.choice(na) if na else rng.choice(pg["adj"]))
        out.append({"name": pg["name"], "adj": new_adj, "non_adj": na})
    by_r_cnt = Counter(x[0] for x in pool_90)
    return out, len(pool_90), dict(sorted(by_r_cnt.items()))


def main():
    t0 = time.time()
    ring_items = extract_ring_items((1, 3, 4))

    # Sanity 1: Inspect k and t positions on Ring 4 (1 Nov note in teorie.toml)
    r4_k = [(it["text"], a[0], a[1]) for it in ring_items[4] for u, a in it["units"] if u == "k"]
    r4_t = [(it["text"], a[0], a[1]) for it in ring_items[4] for u, a in it["units"] if u == "t"]
    k_str = ", ".join(f"{t}@{lo:.1f}" for t, lo, _ in r4_k[:5])
    t_str = ", ".join(f"{t}@{lo:.1f}" for t, lo, _ in r4_t[:5])
    print(f"[Sanity 1 Ring 4 k & t] k({len(r4_k)}): {k_str} | t({len(r4_t)}): {t_str}", flush=True)

    # Sanity 2: Verify add_step_interval vs direct box.wheel.arcs on 500 random arc pairs
    rng_s2 = random.Random(SEED + 13)
    for _ in range(500):
        a1 = (rng_s2.random() * 360.0, rng_s2.random() * 360.0)
        a2 = (rng_s2.random() * 360.0, rng_s2.random() * 360.0)
        d_arr = np.zeros(361, dtype=np.float64)
        add_step_interval(d_arr, a1, a2, TOL_PRIMARY)
        fast_m = np.cumsum(d_arr[:360]).astype(np.uint8)
        for s_chk in (0, 1, 90, 180, 270, 359):
            a1_s = ((a1[0] + s_chk) % 360.0, (a1[1] + s_chk) % 360.0)
            ref_hit = 1 if arc_dist_ref(a1_s, a2) <= TOL_PRIMARY + 1e-9 else 0
            assert int(fast_m[s_chk]) == ref_hit, f"Mismatch at S={s_chk}: {fast_m[s_chk]} vs {ref_hit}"
    print("[Sanity 2 Prefix-Sum Step] 100% exact against box.wheel.arcs on 500 random arc pairs x 6 angles.", flush=True)

    p_real = build_piece_index_by_ring(ring_items, (1, 3, 4))
    rng_deal = random.Random(det_seed("NULL_DEALT_MATCHED"))
    deal_indices = [build_piece_index_by_ring(deal_ring_items(ring_items, rng_deal, (1, 3, 4)), (1, 3, 4)) for _ in range(N_NULL)]
    print(f"Prebuilt {N_NULL} DEALT_MATCHED ring ensembles in {time.time() - t0:.1f}s.", flush=True)

    corpora = {}
    for cname, tr, lang in (("ZL_B", "zl", "B"), ("IT_B", "it", "B"), ("ZL_A", "zl", "A"), ("IT_A", "it", "A")):
        pgs = load_rhyme_pages(tr, lang)
        adj_all = [x for p in pgs for x in p["adj"]]
        tk = sum(1 for x in adj_all if x[5] == "t" and x[6] == "k")
        kt = sum(1 for x in adj_all if x[5] == "k" and x[6] == "t")
        print(f"Loaded {cname}: pages={len(pgs)}, adj_1sub={len(adj_all)}, t->k={tk} vs k->t={kt}", flush=True)
        corpora[cname] = pgs

    pl_90, n_p90, by_r_90 = build_plant_same_ring_90(corpora["ZL_B"], p_real)
    print(f"[Plant Setup] PLANT_SAME_RING_90 (+90+-10 deg pool={n_p90}, by_ring={by_r_90})", flush=True)
    corpora["PLANT_SR_90"] = pl_90

    scopes = [
        ("SAME_RING_134", (1, 3, 4)),
        ("R1", (1,)),
        ("R3", (3,)),
        ("R4", (4,)),
    ]

    t1_rows = []
    t2_rows = []

    print("\n=== TRACK 1: BLIND FULL-CIRCLE SAME-RING STEP (odd -> even, tol=10 deg, 200x nulls) ===", flush=True)
    for cname in ("ZL_B", "IT_B", "ZL_A", "IT_A", "PLANT_SR_90"):
        pgs = corpora[cname]
        odd_pgs = [p for i, p in enumerate(pgs) if i % 2 == 0]
        even_pgs = [p for i, p in enumerate(pgs) if i % 2 == 1]
        odd_adj = [x for p in odd_pgs for x in p["adj"]]
        even_adj = [x for p in even_pgs for x in p["adj"]]

        rng_na = random.Random(det_seed("NA_T1", cname))
        na_oe = [(sample_non_adj_dataset(odd_pgs, rng_na), sample_non_adj_dataset(even_pgs, rng_na)) for _ in range(N_NULL)]
        na_keys = {(u1, u2, di) for no, ne in na_oe for _, _, u1, u2, di, _, _ in no + ne}

        for sname, srings in scopes:
            c_odd, n_o = same_ring_curve(odd_adj, p_real, srings, TOL_PRIMARY)
            c_even, n_e = same_ring_curve(even_adj, p_real, srings, TOL_PRIMARY)
            if n_o < 10 or n_e < 20:
                print(f"  T1 {sname:13s} {cname:11s} | skipped (low n_o={n_o}, n_e={n_e})", flush=True)
                continue

            # Directed S* in 1..359
            s_star = int(np.argmax(c_odd[1:])) + 1
            ev_obs = float(c_even[s_star])

            # Undirected |S*| in 1..180
            u_odd = undirected_curve(c_odd)
            u_even = undirected_curve(c_even)
            us_star = int(np.argmax(u_odd[1:])) + 1
            u_ev_obs = float(u_even[us_star])

            deal_dir, deal_und = [], []
            for di_idx in deal_indices:
                co, _ = same_ring_curve(odd_adj, di_idx, srings, TOL_PRIMARY)
                ce, _ = same_ring_curve(even_adj, di_idx, srings, TOL_PRIMARY)
                ds = int(np.argmax(co[1:])) + 1
                deal_dir.append(float(ce[ds]))
                uo, ue = undirected_curve(co), undirected_curve(ce)
                uds = int(np.argmax(uo[1:])) + 1
                deal_und.append(float(ue[uds]))

            na_cache = precompute_same_ring_type_curves(na_keys, p_real, srings, TOL_PRIMARY)
            na_dir, na_und = [], []
            for no, ne in na_oe:
                co, _ = eval_curve_from_cache(no, na_cache)
                ce, _ = eval_curve_from_cache(ne, na_cache)
                ds = int(np.argmax(co[1:])) + 1
                na_dir.append(float(ce[ds]))
                uo, ue = undirected_curve(co), undirected_curve(ce)
                uds = int(np.argmax(uo[1:])) + 1
                na_und.append(float(ue[uds]))

            gt_deal = sum(1 for x in deal_dir if ev_obs > x)
            gt_na = sum(1 for x in na_dir if ev_obs > x)
            gt_deal_u = sum(1 for x in deal_und if u_ev_obs > x)
            gt_na_u = sum(1 for x in na_und if u_ev_obs > x)

            print(
                f"  T1 {sname:13s} {cname:11s} | n_e={n_e:3d} | dir S*={s_star:3d} even={100*ev_obs:5.2f}% "
                f"(DEAL:{gt_deal:3d}[{100*np.mean(deal_dir):5.2f}] NA:{gt_na:3d}[{100*np.mean(na_dir):5.2f}]) | "
                f"undir |S*|={us_star:3d} even={100*u_ev_obs:5.2f}% (DEAL:{gt_deal_u:3d} NA:{gt_na_u:3d})",
                flush=True,
            )
            t1_rows.append(
                {
                    "scope": sname,
                    "corpus": cname,
                    "n_odd": n_o,
                    "n_even": n_e,
                    "dir_s_star": s_star,
                    "dir_odd_pct": f"{100*float(c_odd[s_star]):.2f}",
                    "dir_even_pct": f"{100*ev_obs:.2f}",
                    "deal_mean_pct": f"{100*np.mean(deal_dir):.2f}",
                    "gt_deal": f"{gt_deal}/{N_NULL}",
                    "na_mean_pct": f"{100*np.mean(na_dir):.2f}",
                    "gt_na": f"{gt_na}/{N_NULL}",
                    "undir_s_star": us_star,
                    "undir_even_pct": f"{100*u_ev_obs:.2f}",
                    "gt_deal_undir": f"{gt_deal_u}/{N_NULL}",
                    "gt_na_undir": f"{gt_na_u}/{N_NULL}",
                }
            )

    print("\n=== TRACK 2: CANONICAL QUARTER/HALF STEPS (+90, -90 [270], 180 deg; tol=10 & 5 deg) ===", flush=True)
    for cname in ("ZL_B", "IT_B", "ZL_A", "IT_A", "PLANT_SR_90"):
        pgs = corpora[cname]
        adj_all = [x for p in pgs for x in p["adj"]]
        rng_na2 = random.Random(det_seed("NA_T2", cname))
        na_draws = [sample_non_adj_dataset(pgs, rng_na2) for _ in range(N_NULL)]
        na_keys_all = {(u1, u2, di) for dr in na_draws for _, _, u1, u2, di, _, _ in dr}

        rng_sw = random.Random(det_seed("SWAP_T2", cname))
        swap_draws = []
        for _ in range(N_NULL):
            dr = []
            for w1, w2, u1, u2, di, a, b in adj_all:
                if rng_sw.random() < 0.5:
                    dr.append((w2, w1, u2, u1, di, b, a))
                else:
                    dr.append((w1, w2, u1, u2, di, a, b))
            swap_draws.append(dr)
        swap_keys = {(u1, u2, di) for dr in swap_draws for _, _, u1, u2, di, _, _ in dr}

        for tol_v in (TOL_PRIMARY, TOL_TIGHT):
            for sname, srings in scopes:
                c_obs, n_all = same_ring_curve(adj_all, p_real, srings, tol_v)
                if n_all < 30:
                    continue
                deal_cs = [same_ring_curve(adj_all, di_idx, srings, tol_v)[0] for di_idx in deal_indices]
                na_cache = precompute_same_ring_type_curves(na_keys_all, p_real, srings, tol_v)
                na_cs = [eval_curve_from_cache(dr, na_cache)[0] for dr in na_draws]
                sw_cache = precompute_same_ring_type_curves(swap_keys, p_real, srings, tol_v)
                sw_cs = [eval_curve_from_cache(dr, sw_cache)[0] for dr in swap_draws]

                for stp in CANONICAL_STEPS:
                    obs_v = float(c_obs[stp])
                    d_vals = [float(c[stp]) for c in deal_cs]
                    n_vals = [float(c[stp]) for c in na_cs]
                    s_vals = [float(c[stp]) for c in sw_cs]
                    gt_d = sum(1 for x in d_vals if obs_v > x)
                    gt_n = sum(1 for x in n_vals if obs_v > x)
                    gt_s = sum(1 for x in s_vals if obs_v > x)
                    if tol_v == TOL_PRIMARY and sname == "SAME_RING_134":
                        print(
                            f"  T2 tol={tol_v:4.1f} {sname:13s} {cname:11s} S={stp:3d} (n={n_all:3d}) | "
                            f"obs={100*obs_v:5.2f}% | DEAL:{gt_d:3d}[{100*np.mean(d_vals):5.2f}] "
                            f"NA:{gt_n:3d}[{100*np.mean(n_vals):5.2f}] SWAP:{gt_s:3d}[{100*np.mean(s_vals):5.2f}]",
                            flush=True,
                        )
                    t2_rows.append(
                        {
                            "tol_deg": f"{tol_v:.1f}",
                            "scope": sname,
                            "corpus": cname,
                            "step_deg": stp,
                            "n_elig": n_all,
                            "obs_pct": f"{100*obs_v:.2f}",
                            "deal_mean_pct": f"{100*np.mean(d_vals):.2f}",
                            "gt_deal": f"{gt_d}/{N_NULL}",
                            "na_mean_pct": f"{100*np.mean(n_vals):.2f}",
                            "gt_na": f"{gt_n}/{N_NULL}",
                            "swap_mean_pct": f"{100*np.mean(s_vals):.2f}",
                            "gt_swap": f"{gt_s}/{N_NULL}",
                        }
                    )

    with open(os.path.join(OUT_DIR, "same_ring_track1.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(t1_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(t1_rows)

    with open(os.path.join(OUT_DIR, "same_ring_track2.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(t2_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(t2_rows)

    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
