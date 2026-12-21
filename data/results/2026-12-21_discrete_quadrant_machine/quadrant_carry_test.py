"""
Part 2 of I640: Zero-parameter physical f57v quadrant (QUAD4) and Ring-1 beak
half (BEAK2) cross-word transition test against PAGE_SHUF, END_MATCH_SHUF,
DEALT_MATCHED, and DEALT_POOLED_MATCHED.

Follows blind pre-registered plan.md (commit 56785e0b) with zero parameter
deviations. Directly calls box.sources.wheel.glyphs,
box.wheel.dealt_items.dealt_rings, box.wheel.knife.SPECIAL, and
box.sources.pages.
"""

import csv
import math
import os
import random
import sys
import time
import zlib
from collections import Counter, defaultdict

import numpy as np

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(OUT_DIR, "..", "..", ".."))
if os.path.join(ROOT, "scripts") not in sys.path:
    sys.path.insert(0, os.path.join(ROOT, "scripts"))

from box import sources
from box.sources import wheel as wdata
from box.wheel import dealt_items, knife

SEED = 20261221
N_NULL = 200
EXCLUDED_PAGES = {"f57v", "f66r", "f49v", "f76r"}
PARTITIONS = ("QUAD4", "BEAK2")
SCOPES = ("Currier_B", "Currier_A", "f58rv")
NULL_NAMES = ("PAGE_SHUF", "END_MATCH_SHUF", "DEALT_MATCHED", "DEALT_POOLED_MATCHED")


def det_seed(*parts):
    """
    Deterministic seed derived from master SEED.
    """
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def end_bucket(w):
    """
    Canonical ending bucket for END_MATCH_SHUF: {-dy, -y, -n, -l, -r, oth}.
    """
    if w.endswith("dy"):
        return "dy"
    c = w[-1]
    if c in ("y", "n", "l", "r"):
        return c
    return "oth"


def get_sector_fn(partition):
    """
    Return angle -> discrete sector id function for QUAD4 or BEAK2.
    """
    if partition == "QUAD4":
        r2 = wdata.glyphs(2)
        s0, s1, s2, s3 = [r2[q * 17].start for q in range(4)]
        b1 = (s1 - s0) % 360.0
        b2 = (s2 - s0) % 360.0
        b3 = (s3 - s0) % 360.0

        def fn(ang):
            a = (ang - s0) % 360.0
            if a < b1:
                return 0
            if a < b2:
                return 1
            if a < b3:
                return 2
            return 3

        return fn, 4

    if partition == "BEAK2":
        r1 = wdata.glyphs(1)
        b0 = r1[0].start   # 308.2 deg (v)
        b1 = r1[35].start  # 195.5 deg (v)
        split = (b1 - b0) % 360.0

        def fn(ang):
            a = (ang - b0) % 360.0
            return 0 if a < split else 1

        return fn, 2

    raise ValueError(partition)


def build_wheel_sector_maps(rings_dict, partition):
    """
    Given rings_dict {1: items, 3: items, 4: items}, build zero-parameter
    longest-left-cut S_head(w) and longest-right-cut S_tail(w) lookup tables.
    """
    sec_fn, _ = get_sector_fn(partition)
    pref_secs = defaultdict(set)
    suff_secs = defaultdict(set)
    max_len = 0

    for r in (1, 3, 4):
        for it in rings_dict[r]:
            if dealt_items.holds_mark(it, knife.SPECIAL) or "@" in it.text:
                continue
            t = it.text
            if len(t) < 2:
                continue
            mid = (it.start + ((it.end - it.start) % 360.0) / 2.0) % 360.0
            s = sec_fn(mid)
            if len(t) > max_len:
                max_len = len(t)
            for k in range(2, len(t) + 1):
                pref_secs[t[:k]].add(s)
                suff_secs[t[-k:]].add(s)

    def map_words(vocab):
        head_map = {}
        tail_map = {}
        for w in vocab:
            lw = len(w)
            lim = min(lw, max_len)
            hs = None
            for k in range(lim, 1, -1):
                p = w[:k]
                if p in pref_secs:
                    secs = pref_secs[p]
                    hs = next(iter(secs)) if len(secs) == 1 else None
                    break
            ts = None
            for k in range(lim, 1, -1):
                sf = w[-k:]
                if sf in suff_secs:
                    secs = suff_secs[sf]
                    ts = next(iter(secs)) if len(secs) == 1 else None
                    break
            head_map[w] = hs
            tail_map[w] = ts
        return head_map, tail_map

    return map_words


def load_scope_pages(reading, scope):
    """
    Return list of (page_name, list_of_lines) where each line is a list of
    certain written words (excluding f57v, f66r, f49v, f76r).
    """
    out = []
    for p in sources.pages(reading, kind="P"):
        if p.name in EXCLUDED_PAGES:
            continue
        if scope == "Currier_B" and p.language != "B":
            continue
        if scope == "Currier_A" and p.language != "A":
            continue
        if scope == "f58rv" and p.name not in ("f58r", "f58v"):
            continue
        lines = []
        for ln in p.lines():
            ws = [w.written for w in ln if not w.uncertain and w.written]
            if len(ws) >= 3:
                lines.append(ws)
        if lines:
            out.append((p.name, lines))
    return out


def compute_mi_and_same(pairs, k_sec):
    """
    Plug-in mutual information (bits) and excess same-sector rate (pp) over
    non-None integer sector pairs (a, b) in 0..k_sec-1.
    """
    n = len(pairs)
    if n == 0:
        return 0.0, 0.0, 0
    mat = np.zeros((k_sec, k_sec), dtype=np.float64)
    for a, b in pairs:
        mat[a, b] += 1.0
    p_ab = mat / n
    p_a = p_ab.sum(axis=1)
    p_b = p_ab.sum(axis=0)
    mi = 0.0
    for i in range(k_sec):
        for j in range(k_sec):
            if p_ab[i, j] > 0.0:
                mi += p_ab[i, j] * math.log2(p_ab[i, j] / (p_a[i] * p_b[j]))
    same_obs = float(np.trace(p_ab))
    same_exp = float(np.dot(p_a, p_b))
    same_ex = (same_obs - same_exp) * 100.0
    return mi, same_ex, n


def eval_corpus(pages_lines, head_map, tail_map, k_sec):
    """
    Evaluate I_HH, SAME_HH, and I_TH over interior adjacent pairs (j >= 1).
    """
    hh_pairs = []
    th_pairs = []
    tot_pairs = 0
    for _, lines in pages_lines:
        for ln in lines:
            for j in range(1, len(ln) - 1):
                tot_pairs += 1
                w1, w2 = ln[j], ln[j + 1]
                h1, h2 = head_map.get(w1), head_map.get(w2)
                t1 = tail_map.get(w1)
                if h1 is not None and h2 is not None:
                    hh_pairs.append((h1, h2))
                if t1 is not None and h2 is not None:
                    th_pairs.append((t1, h2))
    i_hh, same_hh, n_hh = compute_mi_and_same(hh_pairs, k_sec)
    i_th, _, n_th = compute_mi_and_same(th_pairs, k_sec)
    return {
        "tot_pairs": tot_pairs,
        "n_hh": n_hh,
        "n_th": n_th,
        "I_HH": i_hh,
        "I_TH": i_th,
        "SAME_HH": same_hh,
    }


def shuffle_pages(pages_lines, rng, match_end=False):
    """
    Within-page shuffle of interior words (j >= 1). If match_end=True, shuffle
    strictly within identical ending buckets {-dy, -y, -n, -l, -r, oth}.
    """
    out = []
    for pname, lines in pages_lines:
        if not match_end:
            pool = [w for ln in lines for w in ln[1:]]
            rng.shuffle(pool)
            idx = 0
            new_lines = []
            for ln in lines:
                k = len(ln) - 1
                new_lines.append([ln[0]] + pool[idx : idx + k])
                idx += k
            out.append((pname, new_lines))
        else:
            buckets = defaultdict(list)
            for ln in lines:
                for w in ln[1:]:
                    buckets[end_bucket(w)].append(w)
            for b in buckets.values():
                rng.shuffle(b)
            ptrs = {eb: 0 for eb in buckets}
            new_lines = []
            for ln in lines:
                nl = [ln[0]]
                for w in ln[1:]:
                    eb = end_bucket(w)
                    nl.append(buckets[eb][ptrs[eb]])
                    ptrs[eb] += 1
                new_lines.append(nl)
            out.append((pname, new_lines))
    return out


def build_planted_corpus(real_pages, head_map, tail_map, k_sec, mode, signal_frac, seed):
    """
    Exact real-density planted control on real_pages structure:
    keeps exact line lengths and exact mapped/unmapped positions, replacing
    mapped words with real Voynich words drawn from drawn f57v's sector pools
    so signal_frac of transitions follow cyclic HH carry or TH carry.
    """
    rng = random.Random(seed)
    by_head = defaultdict(list)
    by_tail = defaultdict(list)
    by_ht = defaultdict(list)
    unmapped_h = []
    for _, lines in real_pages:
        for ln in lines:
            for w in ln[1:]:
                h, t = head_map.get(w), tail_map.get(w)
                if h is not None:
                    by_head[h].append(w)
                    if t is not None:
                        by_ht[(h, t)].append(w)
                else:
                    unmapped_h.append(w)
                if t is not None:
                    by_tail[t].append(w)

    all_mapped_h = [w for lst in by_head.values() for w in lst]
    out = []
    for pname, lines in real_pages:
        new_lines = []
        for ln in lines:
            nl = [ln[0]]
            prev_h = None
            prev_t = None
            for w in ln[1:]:
                h_real = head_map.get(w)
                if h_real is None:
                    nl.append(w)
                    prev_h = None
                    prev_t = tail_map.get(w)
                    continue
                if mode == "HH":
                    if prev_h is not None and rng.random() < signal_frac:
                        target_h = (prev_h + 1) % k_sec
                        chosen = rng.choice(by_head[target_h]) if by_head[target_h] else rng.choice(all_mapped_h)
                    else:
                        chosen = rng.choice(all_mapped_h)
                elif mode == "TH":
                    if prev_t is not None and rng.random() < signal_frac:
                        target_h = prev_t
                        chosen = rng.choice(by_head[target_h]) if by_head[target_h] else rng.choice(all_mapped_h)
                    else:
                        chosen = rng.choice(all_mapped_h)
                else:
                    raise ValueError(mode)
                nl.append(chosen)
                prev_h = head_map.get(chosen)
                prev_t = tail_map.get(chosen)
            new_lines.append(nl)
        out.append((pname, new_lines))
    return out


def verify_sanity(drawn_rings, zl_b_pages):
    """
    Run Startup Sanity Checks 2 & 3 from plan.md.
    """
    # Check 2a: PAGE_SHUF preserves exact per-page interior word multisets
    rng = random.Random(det_seed("SANITY_SHUF"))
    sh_p = shuffle_pages(zl_b_pages, rng, match_end=False)
    for (p1, l1), (p2, l2) in zip(zl_b_pages, sh_p):
        assert p1 == p2
        assert Counter(w for ln in l1 for w in ln[1:]) == Counter(w for ln in l2 for w in ln[1:])

    # Check 2b: END_MATCH_SHUF preserves exact per-position ending buckets
    sh_e = shuffle_pages(zl_b_pages, rng, match_end=True)
    for (_, l1), (_, l2) in zip(zl_b_pages, sh_e):
        for ln1, ln2 in zip(l1, l2):
            assert [end_bucket(w) for w in ln1[1:]] == [end_bucket(w) for w in ln2[1:]]

    # Check 2c: DEALT_MATCHED & DEALT_POOLED_MATCHED preserve knife.SPECIAL
    for pooled in (False, True):
        dr = dealt_items.dealt_rings(drawn_rings, random.Random(12345), kept=knife.SPECIAL, pooled=pooled, matched=True)
        for r in (1, 3, 4):
            for a, b in zip(drawn_rings[r], dr[r]):
                if dealt_items.holds_mark(a, knife.SPECIAL):
                    assert a.text == b.text and abs(a.start - b.start) < 1e-9

    # Check 3: MI non-negativity & exact identity on toy pairs
    toy = [(0, 1), (1, 2), (2, 3), (3, 0)] * 25
    mi, sm, n = compute_mi_and_same(toy, 4)
    assert abs(mi - 2.0) < 1e-12 and abs(sm - (-25.0)) < 1e-12 and n == 100
    print("[SANITY 2 & 3 OK] PAGE_SHUF, END_MATCH_SHUF, DEALT invariants & MI exact identity verified", flush=True)


def main():
    t0 = time.time()
    drawn_rings = {r: tuple(wdata.glyphs(r)) for r in (1, 3, 4)}

    # Pre-generate 200 DEALT_MATCHED and 200 DEALT_POOLED_MATCHED ring dicts
    dealt_m = [
        dealt_items.dealt_rings(drawn_rings, random.Random(det_seed("DM", i)), kept=knife.SPECIAL, pooled=False, matched=True)
        for i in range(N_NULL)
    ]
    dealt_p = [
        dealt_items.dealt_rings(drawn_rings, random.Random(det_seed("DP", i)), kept=knife.SPECIAL, pooled=True, matched=True)
        for i in range(N_NULL)
    ]

    # Load all corpus scopes (ZL & IT)
    corpora = {}
    vocab = set()
    for reading in ("zl", "it"):
        for scope in SCOPES:
            pl = load_scope_pages(reading, scope)
            corpora[(reading.upper(), scope)] = pl
            for _, lines in pl:
                for ln in lines:
                    vocab.update(ln)

    verify_sanity(drawn_rings, corpora[("ZL", "Currier_B")])
    print(f"Loaded corpora (vocab={len(vocab)} words) and {N_NULL}x2 dealt wheels in {time.time() - t0:.1f}s", flush=True)

    rows_out = []
    for part in PARTITIONS:
        _, k_sec = get_sector_fn(part)
        drawn_h, drawn_t = build_wheel_sector_maps(drawn_rings, part)(vocab)
        dm_maps = [build_wheel_sector_maps(dr, part)(vocab) for dr in dealt_m]
        dp_maps = [build_wheel_sector_maps(dr, part)(vocab) for dr in dealt_p]

        # Build exact real-density planted controls on ZL Currier_B
        zl_b = corpora[("ZL", "Currier_B")]
        planted_sets = [
            ("PLANT_HH_100", "Currier_B", build_planted_corpus(zl_b, drawn_h, drawn_t, k_sec, "HH", 1.0, det_seed("PHH100", part))),
            ("PLANT_HH_50", "Currier_B", build_planted_corpus(zl_b, drawn_h, drawn_t, k_sec, "HH", 0.5, det_seed("PHH50", part))),
            ("PLANT_TH_100", "Currier_B", build_planted_corpus(zl_b, drawn_h, drawn_t, k_sec, "TH", 1.0, det_seed("PTH100", part))),
            ("PLANT_TH_50", "Currier_B", build_planted_corpus(zl_b, drawn_h, drawn_t, k_sec, "TH", 0.5, det_seed("PTH50", part))),
        ]

        datasets = list(planted_sets)
        for scope in SCOPES:
            datasets.append(("ZL", scope, corpora[("ZL", scope)]))
            datasets.append(("IT", scope, corpora[("IT", scope)]))

        for ds_name, scope, pl in datasets:
            real_m = eval_corpus(pl, drawn_h, drawn_t, k_sec)
            # Null 1: PAGE_SHUF
            rng_p = random.Random(det_seed("PS", part, ds_name, scope))
            ps_res = [eval_corpus(shuffle_pages(pl, rng_p, match_end=False), drawn_h, drawn_t, k_sec) for _ in range(N_NULL)]
            # Null 2: END_MATCH_SHUF
            rng_e = random.Random(det_seed("ES", part, ds_name, scope))
            es_res = [eval_corpus(shuffle_pages(pl, rng_e, match_end=True), drawn_h, drawn_t, k_sec) for _ in range(N_NULL)]
            # Null 3: DEALT_MATCHED
            dm_res = [eval_corpus(pl, hm, tm, k_sec) for hm, tm in dm_maps]
            # Null 4: DEALT_POOLED_MATCHED
            dp_res = [eval_corpus(pl, hm, tm, k_sec) for hm, tm in dp_maps]

            for null_name, nlist in (
                ("PAGE_SHUF", ps_res),
                ("END_MATCH_SHUF", es_res),
                ("DEALT_MATCHED", dm_res),
                ("DEALT_POOLED_MATCHED", dp_res),
            ):
                row = {
                    "partition": part,
                    "scope": scope,
                    "dataset": ds_name,
                    "null": null_name,
                    "tot_pairs": real_m["tot_pairs"],
                    "n_hh": real_m["n_hh"],
                    "n_th": real_m["n_th"],
                    "I_HH": f"{real_m['I_HH']:.6f}",
                    "null_mean_I_HH": f"{np.mean([x['I_HH'] for x in nlist]):.6f}",
                    "wins_I_HH": sum(1 for x in nlist if x["I_HH"] < real_m["I_HH"]),
                    "I_TH": f"{real_m['I_TH']:.6f}",
                    "null_mean_I_TH": f"{np.mean([x['I_TH'] for x in nlist]):.6f}",
                    "wins_I_TH": sum(1 for x in nlist if x["I_TH"] < real_m["I_TH"]),
                    "SAME_HH": f"{real_m['SAME_HH']:.3f}",
                    "null_mean_SAME_HH": f"{np.mean([x['SAME_HH'] for x in nlist]):.3f}",
                    "wins_SAME_HH": sum(1 for x in nlist if x["SAME_HH"] < real_m["SAME_HH"]),
                }
                rows_out.append(row)

    out_path = os.path.join(OUT_DIR, "quadrant_carry_results.tsv")
    with open(out_path, "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows_out[0].keys()), delimiter="\t")
        wr.writeheader()
        wr.writerows(rows_out)

    print(f"\nDONE in {time.time() - t0:.1f}s -> wrote {out_path}", flush=True)

    # Concise summary print
    for part in PARTITIONS:
        print(f"\n================ {part} ================")
        for ds in ("PLANT_HH_100", "PLANT_HH_50", "PLANT_TH_100", "PLANT_TH_50"):
            rs = {r["null"]: r for r in rows_out if r["partition"] == part and r["dataset"] == ds}
            r0 = rs["PAGE_SHUF"]
            s = " | ".join(
                f"{tag}:{rs[nm]['wins_I_HH']}/{rs[nm]['wins_I_TH']}"
                for tag, nm in (("PS", "PAGE_SHUF"), ("ES", "END_MATCH_SHUF"), ("DM", "DEALT_MATCHED"), ("DP", "DEALT_POOLED_MATCHED"))
            )
            print(f"  {ds:14s} (I_HH={r0['I_HH']}, I_TH={r0['I_TH']}) -> {s}")
        for scope in SCOPES:
            for ds in ("ZL", "IT"):
                rs = {r["null"]: r for r in rows_out if r["partition"] == part and r["scope"] == scope and r["dataset"] == ds}
                r0 = rs["PAGE_SHUF"]
                s = " | ".join(
                    f"{tag}:{rs[nm]['wins_I_HH']}/{rs[nm]['wins_I_TH']}(sm:{rs[nm]['wins_SAME_HH']})"
                    for tag, nm in (("PS", "PAGE_SHUF"), ("ES", "END_MATCH_SHUF"), ("DM", "DEALT_MATCHED"), ("DP", "DEALT_POOLED_MATCHED"))
                )
                print(
                    f"  {scope:10s} {ds} nHH={r0['n_hh']:5d} nTH={r0['n_th']:5d} "
                    f"I_HH={r0['I_HH']} I_TH={r0['I_TH']} sm={r0['SAME_HH']:>6s} -> {s}"
                )


if __name__ == "__main__":
    main()
