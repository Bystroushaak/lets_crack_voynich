"""
Multi-ring extension of Astra's I583 reversible 17-input turn-and-read-next-pink-pointer
machine to Rings 1, 3, and 4 on physical f57v (box.wheel.angle_rings) (I620).

Follows pre-registered plan.md (commit 90dd8e45) with zero parameter deviations.
Calls box.wheel.angle_rings.load() directly.
"""

import csv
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
from box.wheel import angle_rings as angle

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261221
A = angle.CELLS
FULL = (1 << A) - 1
CELLS = np.arange(A)
SPLIT = re.compile("ch|sh|.")
N_WORKERS = 6

CONFIGS = [
    ("R1x4", (1, 1, 1, 1)),
    ("R3x4", (3, 3, 3, 3)),
    ("R4x4", (4, 4, 4, 4)),
    ("R1_R3_alt", (1, 3, 1, 3)),
    ("R1_R4_alt", (1, 4, 1, 4)),
    ("R1_R3_R4_R3", (1, 3, 4, 3)),
    ("R1_R1_R3_R4", (1, 1, 3, 4)),
]
SCHEDULES = [(g, o) for g in ("fixed", "follow") for o in range(4)]
CORE_WORDS = ("qokee", "qokeedy", "shedy", "chedy", "qokaiin", "daiin")
N_NULL = 50


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def build_ring_geom(ring_obj):
    signs = tuple(s for word in ring_obj.signs for s in word)
    mid = np.array([v for m in ring_obj.middles for v in m], dtype=np.int64)
    near = np.argmin(np.abs((CELLS[:, None] - mid + A // 2) % A - A // 2), axis=1).astype(np.int32)
    N = len(signs)
    p2 = [(signs[j], signs[(j + 1) % N]) for j in range(N)]
    p3 = [(signs[j], signs[(j + 1) % N], signs[(j + 2) % N]) for j in range(N)]
    fwd = [
        (
            (signs[j],),
            (signs[j], signs[(j + 1) % N]),
            (signs[j], signs[(j + 1) % N], signs[(j + 2) % N]),
        )
        for j in range(N)
    ]
    return {"signs": signs, "mid": mid, "near": near, "N": N, "p2": p2, "p3": p3, "fwd": fwd}


def deal_matched_ring_geom(ring_obj, rng):
    items_signs = list(ring_obj.signs)
    by_len = defaultdict(list)
    for idx, s in enumerate(items_signs):
        by_len[len(s)].append(idx)
    new_signs_items = list(items_signs)
    for L, idxs in by_len.items():
        perm = list(idxs)
        rng.shuffle(perm)
        for dst, src in zip(idxs, perm):
            new_signs_items[dst] = items_signs[src]
    signs = tuple(s for word in new_signs_items for s in word)
    mid = np.array([v for m in ring_obj.middles for v in m], dtype=np.int64)
    near = np.argmin(np.abs((CELLS[:, None] - mid + A // 2) % A - A // 2), axis=1).astype(np.int32)
    N = len(signs)
    p2 = [(signs[j], signs[(j + 1) % N]) for j in range(N)]
    p3 = [(signs[j], signs[(j + 1) % N], signs[(j + 2) % N]) for j in range(N)]
    fwd = [
        (
            (signs[j],),
            (signs[j], signs[(j + 1) % N]),
            (signs[j], signs[(j + 1) % N], signs[(j + 2) % N]),
        )
        for j in range(N)
    ]
    return {"signs": signs, "mid": mid, "near": near, "N": N, "p2": p2, "p3": p3, "fwd": fwd}


def precompute_ring_distinct(geom, M, width_key):
    rel = (CELLS[:, None, None] - M[None, :, :]) % A
    contacts = geom["near"][rel]
    pieces = geom[width_key]
    uniq_map = {}
    ids = np.empty(geom["N"], dtype=np.int32)
    for j, tup in enumerate(pieces):
        ids[j] = uniq_map.setdefault(tup, len(uniq_map))
    out = np.empty((4, A), dtype=np.int32)
    for k in range(4):
        arr = np.sort(ids[contacts[:, k, :]], axis=1)
        out[k] = 1 + np.count_nonzero(np.diff(arr, axis=1), axis=1)
    return out


def find_reversible_settings(ring_geoms, M, arms, arm_rings, width_key="p2", dist_cache=None):
    if dist_cache is None:
        dist_cache = {r: precompute_ring_distinct(ring_geoms[r], M, width_key) for r in set(arm_rings)}
    found = []
    max_min_distinct = 0
    for g, o in SCHEDULES:
        phases = np.empty((4, A), dtype=np.int32)
        for p in range(4):
            k = (o + (p if g == "follow" else 0)) % 4
            phases[p] = np.roll(dist_cache[arm_rings[p]][k], -arms[p])
        mins = phases.min(axis=0)
        mval = int(mins.max())
        if mval > max_min_distinct:
            max_min_distinct = mval
        if mval == 17:
            hs = np.nonzero(mins == 17)[0]
            for h in hs:
                found.append((g, o, int(h)))
    return found, max_min_distinct


def build_rev_table(ring_geoms, M, arms, arm_rings, g, o, h, width_key="p2"):
    tables = []
    for p in range(4):
        k = (o + (p if g == "follow" else 0)) % 4
        geom = ring_geoms[arm_rings[p]]
        near = geom["near"]
        pieces = geom[width_key]
        arm = arms[p]
        Mk = M[k]
        d = {}
        for x in range(17):
            j = int(near[(h + arm - int(Mk[x])) % A])
            d[pieces[j]] = x
        tables.append(d)
    return tables


def build_rev_fsets(ring_geoms, M, arms, arm_rings, g, o, h, width_key="p2"):
    fsets = []
    for p in range(4):
        k = (o + (p if g == "follow" else 0)) % 4
        geom = ring_geoms[arm_rings[p]]
        near = geom["near"]
        pieces = geom[width_key]
        arm = arms[p]
        Mk = M[k]
        fsets.append(frozenset(pieces[int(near[(h + arm - int(Mk[x])) % A])] for x in range(17)))
    return tuple(fsets)


def prep_free_phase_words(seq_counts):
    out = []
    for seq, cnt in seq_counts.items():
        L = len(seq)
        pairs0 = tuple(seq[i:i + 2] for i in range(0, L - 1, 2))
        tail0 = seq[-1] if (L & 1) else None
        head1 = seq[0]
        pairs1 = tuple(seq[i:i + 2] for i in range(1, L - 1, 2))
        tail1 = seq[-1] if ((L & 1) == 0) else None
        out.append((cnt, pairs0, tail0, head1, pairs1, tail1))
    return out


def prep_exact_runs(seq_counts, width=2):
    out = []
    for seq, cnt in seq_counts.items():
        L = len(seq)
        if L % width != 0:
            continue
        pairs = tuple(seq[i:i + width] for i in range(0, L, width))
        out.append((cnt, pairs))
    return out


def factor_admissible_two_fast(fsets, first_sets, second_sets, d_step, pairs0, tail0, head1, pairs1, tail1):
    step = 1 if d_step == 1 else 3
    for p0 in (0, 1, 2, 3):
        p = p0
        ok = True
        for pr in pairs0:
            if pr not in fsets[p]:
                ok = False
                break
            p = (p + step) & 3
        if ok and (tail0 is None or tail0 in first_sets[p]):
            return True
    for p0 in (0, 1, 2, 3):
        if head1 not in second_sets[p0]:
            continue
        p = (p0 + step) & 3
        ok = True
        for pr in pairs1:
            if pr not in fsets[p]:
                ok = False
                break
            p = (p + step) & 3
        if ok and (tail1 is None or tail1 in first_sets[p]):
            return True
    return False


def eval_rev_exact_fast(fsets, d_step, prepped_runs):
    step = 1 if d_step == 1 else 3
    hits = 0
    for cnt, pairs in prepped_runs:
        for p0 in (0, 1, 2, 3):
            p = p0
            ok = True
            for pr in pairs:
                if pr not in fsets[p]:
                    ok = False
                    break
                p = (p + step) & 3
            if ok:
                hits += cnt
                break
    return hits


def eval_rev_free_phase_fast(fsets, d_step, prepped_words):
    first_sets = tuple(frozenset(t[0] for t in fs) for fs in fsets)
    second_sets = tuple(frozenset(t[1] for t in fs) for fs in fsets)
    step = 1 if d_step == 1 else 3
    hits = 0
    for cnt, pairs0, tail0, head1, pairs1, tail1 in prepped_words:
        matched = False
        for p0 in (0, 1, 2, 3):
            p = p0
            ok = True
            for pr in pairs0:
                if pr not in fsets[p]:
                    ok = False
                    break
                p = (p + step) & 3
            if ok and (tail0 is None or tail0 in first_sets[p]):
                matched = True
                break
        if not matched:
            for p0 in (0, 1, 2, 3):
                if head1 not in second_sets[p0]:
                    continue
                p = (p0 + step) & 3
                ok = True
                for pr in pairs1:
                    if pr not in fsets[p]:
                        ok = False
                        break
                    p = (p + step) & 3
                if ok and (tail1 is None or tail1 in first_sets[p]):
                    matched = True
                    break
        if matched:
            hits += cnt
    return hits


def load_currier_b_samples(reading, bench_mode="Xch"):
    odd_words, even_words = Counter(), Counter()
    odd_runs, even_runs = Counter(), Counter()
    even_run_word_lists = []
    for p in sources.pages(reading, language="B"):
        if p.name in ("f57v", "f66r"):
            continue
        m = re.match(r"f(\d+)", p.name)
        if not m:
            continue
        is_odd = (int(m.group(1)) % 2 == 1)
        w_cnt = odd_words if is_odd else even_words
        r_cnt = odd_runs if is_odd else even_runs
        for ln in p.lines():
            cur_words = []
            for w in ln:
                if w.uncertain or not w.written:
                    if cur_words:
                        seq = tuple(u for tok in cur_words for u in tok)
                        r_cnt[seq] += 1
                        if not is_odd and len(cur_words) >= 2:
                            even_run_word_lists.append(list(cur_words))
                        cur_words = []
                    continue
                txt = w.written
                if bench_mode == "Xch":
                    txt = re.sub(r"c([ktpf])h", r"\1ch", txt)
                units = tuple(SPLIT.findall(txt))
                w_cnt[units] += 1
                cur_words.append(units)
            if cur_words:
                seq = tuple(u for tok in cur_words for u in tok)
                r_cnt[seq] += 1
                if not is_odd and len(cur_words) >= 2:
                    even_run_word_lists.append(list(cur_words))
    return {
        "odd_word": odd_words,
        "even_word": even_words,
        "odd_run": odd_runs,
        "even_run": even_runs,
        "even_run_lists": even_run_word_lists,
    }


def precompute_direct_fwd(geom):
    base = defaultdict(int)
    fwd = geom["fwd"]
    for i, j in enumerate(geom["near"]):
        bit = 1 << i
        for piece in fwd[int(j)]:
            base[piece] |= bit
    return base


def build_arm_quarter_bits(direct_base, M, k, arm):
    res = {}
    shifts = [int((arm - int(m)) % A) for m in M[k]]
    for piece, bits in direct_base.items():
        y = 0
        for sh in shifts:
            if sh == 0:
                y |= bits
            else:
                y |= ((bits >> sh) | (bits << (A - sh))) & FULL
        res[piece] = y
    return res


def prep_run_ngrams(seqs):
    out = {}
    for seq in seqs:
        L = len(seq)
        steps = []
        for i in range(1, L + 1):
            p1 = seq[i - 1:i]
            p2 = seq[i - 2:i] if i >= 2 else None
            p3 = seq[i - 3:i] if i >= 3 else None
            steps.append((p1, p2, p3))
        out[seq] = steps
    return out


def reach_fwd_all_h_pos(t0, t1, t2, t3, steps):
    t0g, t1g, t2g, t3g = t0.get, t1.get, t2.get, t3.get
    a0 = a1 = a2 = a3 = FULL
    b0 = b1 = b2 = b3 = 0
    c0 = c1 = c2 = c3 = 0
    for p1, p2, p3 in steps:
        n0 = n1 = n2 = n3 = 0
        if a0:
            m = t0g(p1, 0)
            if m:
                n1 |= a0 & m
        if a1:
            m = t1g(p1, 0)
            if m:
                n2 |= a1 & m
        if a2:
            m = t2g(p1, 0)
            if m:
                n3 |= a2 & m
        if a3:
            m = t3g(p1, 0)
            if m:
                n0 |= a3 & m
        if p2 is not None:
            if b0:
                m = t0g(p2, 0)
                if m:
                    n1 |= b0 & m
            if b1:
                m = t1g(p2, 0)
                if m:
                    n2 |= b1 & m
            if b2:
                m = t2g(p2, 0)
                if m:
                    n3 |= b2 & m
            if b3:
                m = t3g(p2, 0)
                if m:
                    n0 |= b3 & m
        if p3 is not None:
            if c0:
                m = t0g(p3, 0)
                if m:
                    n1 |= c0 & m
            if c1:
                m = t1g(p3, 0)
                if m:
                    n2 |= c1 & m
            if c2:
                m = t2g(p3, 0)
                if m:
                    n3 |= c2 & m
            if c3:
                m = t3g(p3, 0)
                if m:
                    n0 |= c3 & m
        c0, c1, c2, c3 = b0, b1, b2, b3
        b0, b1, b2, b3 = a0, a1, a2, a3
        a0, a1, a2, a3 = n0, n1, n2, n3
        if not (a0 | a1 | a2 | a3 | b0 | b1 | b2 | b3 | c0 | c1 | c2 | c3):
            return 0
    return a0 | a1 | a2 | a3


def reach_fwd_all_h_neg(t0, t1, t2, t3, steps):
    t0g, t1g, t2g, t3g = t0.get, t1.get, t2.get, t3.get
    a0 = a1 = a2 = a3 = FULL
    b0 = b1 = b2 = b3 = 0
    c0 = c1 = c2 = c3 = 0
    for p1, p2, p3 in steps:
        n0 = n1 = n2 = n3 = 0
        if a0:
            m = t0g(p1, 0)
            if m:
                n3 |= a0 & m
        if a1:
            m = t1g(p1, 0)
            if m:
                n0 |= a1 & m
        if a2:
            m = t2g(p1, 0)
            if m:
                n1 |= a2 & m
        if a3:
            m = t3g(p1, 0)
            if m:
                n2 |= a3 & m
        if p2 is not None:
            if b0:
                m = t0g(p2, 0)
                if m:
                    n3 |= b0 & m
            if b1:
                m = t1g(p2, 0)
                if m:
                    n0 |= b1 & m
            if b2:
                m = t2g(p2, 0)
                if m:
                    n1 |= b2 & m
            if b3:
                m = t3g(p2, 0)
                if m:
                    n2 |= b3 & m
        if p3 is not None:
            if c0:
                m = t0g(p3, 0)
                if m:
                    n3 |= c0 & m
            if c1:
                m = t1g(p3, 0)
                if m:
                    n0 |= c1 & m
            if c2:
                m = t2g(p3, 0)
                if m:
                    n1 |= c2 & m
            if c3:
                m = t3g(p3, 0)
                if m:
                    n2 |= c3 & m
        c0, c1, c2, c3 = b0, b1, b2, b3
        b0, b1, b2, b3 = a0, a1, a2, a3
        a0, a1, a2, a3 = n0, n1, n2, n3
        if not (a0 | a1 | a2 | a3 | b0 | b1 | b2 | b3 | c0 | c1 | c2 | c3):
            return 0
    return a0 | a1 | a2 | a3


def reach_fwd_single_h(piece_sets, d_step, text):
    L = len(text)
    a = 15
    b = 0
    c = 0
    s0, s1, s2, s3 = piece_sets
    if d_step == 1:
        for i in range(1, L + 1):
            nxt = 0
            p1 = text[i - 1:i]
            if a:
                if (a & 1) and (p1 in s0):
                    nxt |= 2
                if (a & 2) and (p1 in s1):
                    nxt |= 4
                if (a & 4) and (p1 in s2):
                    nxt |= 8
                if (a & 8) and (p1 in s3):
                    nxt |= 1
            if i >= 2 and b:
                p2 = text[i - 2:i]
                if (b & 1) and (p2 in s0):
                    nxt |= 2
                if (b & 2) and (p2 in s1):
                    nxt |= 4
                if (b & 4) and (p2 in s2):
                    nxt |= 8
                if (b & 8) and (p2 in s3):
                    nxt |= 1
            if i >= 3 and c:
                p3 = text[i - 3:i]
                if (c & 1) and (p3 in s0):
                    nxt |= 2
                if (c & 2) and (p3 in s1):
                    nxt |= 4
                if (c & 4) and (p3 in s2):
                    nxt |= 8
                if (c & 8) and (p3 in s3):
                    nxt |= 1
            c, b, a = b, a, nxt
            if not (a | b | c):
                return False
    else:
        for i in range(1, L + 1):
            nxt = 0
            p1 = text[i - 1:i]
            if a:
                if (a & 1) and (p1 in s0):
                    nxt |= 8
                if (a & 2) and (p1 in s1):
                    nxt |= 1
                if (a & 4) and (p1 in s2):
                    nxt |= 2
                if (a & 8) and (p1 in s3):
                    nxt |= 4
            if i >= 2 and b:
                p2 = text[i - 2:i]
                if (b & 1) and (p2 in s0):
                    nxt |= 8
                if (b & 2) and (p2 in s1):
                    nxt |= 1
                if (b & 4) and (p2 in s2):
                    nxt |= 2
                if (b & 8) and (p2 in s3):
                    nxt |= 4
            if i >= 3 and c:
                p3 = text[i - 3:i]
                if (c & 1) and (p3 in s0):
                    nxt |= 8
                if (c & 2) and (p3 in s1):
                    nxt |= 1
                if (c & 4) and (p3 in s2):
                    nxt |= 2
                if (c & 8) and (p3 in s3):
                    nxt |= 4
            c, b, a = b, a, nxt
            if not (a | b | c):
                return False
    return bool(a)


def extract_single_h_sets(ring_geoms, M, arms, arm_rings, g, o, h):
    sets = []
    for p in range(4):
        k = (o + (p if g == "follow" else 0)) % 4
        geom = ring_geoms[arm_rings[p]]
        near = geom["near"]
        fwd = geom["fwd"]
        arm = arms[p]
        Mk = M[k]
        s = set()
        for x in range(17):
            j = int(near[(h + arm - int(Mk[x])) % A])
            s.update(fwd[j])
        sets.append(s)
    return sets


def score_fwd_best_on_odd(ring_geoms, M, arms, arm_rings, odd_runs_list, odd_words_list, run_ngrams, direct_cache=None):
    if direct_cache is None:
        direct_cache = {r: precompute_direct_fwd(ring_geoms[r]) for r in set(arm_rings)}
    aq_cache = {}
    for p in range(4):
        r = arm_rings[p]
        arm = arms[p]
        for k in range(4):
            aq_cache[(p, k)] = build_arm_quarter_bits(direct_cache[r], M, k, arm)

    n_ds = len(odd_runs_list)
    best = [(-1, -1, None, None, None, None) for _ in range(n_ds)]

    for g, o in SCHEDULES:
        t0, t1, t2, t3 = [aq_cache[(p, (o + (p if g == "follow" else 0)) % 4)] for p in range(4)]
        for d_step, fn in ((1, reach_fwd_all_h_pos), (-1, reach_fwd_all_h_neg)):
            mask_cache = {}
            for seq, steps in run_ngrams.items():
                mask_cache[seq] = fn(t0, t1, t2, t3, steps)
            for idx in range(n_ds):
                scores = np.zeros(A, dtype=np.int64)
                m_agg = Counter()
                for seq, c in odd_runs_list[idx].items():
                    m = mask_cache[seq]
                    if m:
                        m_agg[m] += c
                for m, c in m_agg.items():
                    bits = np.unpackbits(
                        np.frombuffer(m.to_bytes(A // 8, "little"), dtype=np.uint8),
                        bitorder="little",
                    )
                    scores += c * bits
                top_r = int(scores.max())
                if top_r >= best[idx][0]:
                    cand_hs = np.nonzero(scores == top_r)[0]
                    for h_val in cand_hs[:8]:
                        h_int = int(h_val)
                        psets = extract_single_h_sets(ring_geoms, M, arms, arm_rings, g, o, h_int)
                        ow = sum(c for w, c in odd_words_list[idx].items() if reach_fwd_single_h(psets, d_step, w))
                        cand = (top_r, ow, g, o, d_step, h_int)
                        if cand[:2] > best[idx][:2]:
                            best[idx] = cand
    return best


def eval_fwd_selected(ring_geoms, M, arms, arm_rings, sel, ds, n_order_shuf=0, rng=None):
    _, _, g, o, d_step, h = sel
    psets = extract_single_h_sets(ring_geoms, M, arms, arm_rings, g, o, h)
    ev_run = sum(c for seq, c in ds["even_run"].items() if reach_fwd_single_h(psets, d_step, seq))
    ev_word = sum(c for w, c in ds["even_word"].items() if reach_fwd_single_h(psets, d_step, w))
    shuf_mean = float("nan")
    if n_order_shuf > 0 and ds.get("even_run_lists"):
        real_ml = sum(1 for wl in ds["even_run_lists"] if reach_fwd_single_h(psets, d_step, tuple(u for tok in wl for u in tok)))
        shufs = []
        for _ in range(n_order_shuf):
            hits = 0
            for wl in ds["even_run_lists"]:
                c = list(wl)
                rng.shuffle(c)
                if reach_fwd_single_h(psets, d_step, tuple(u for tok in c for u in tok)):
                    hits += 1
            shufs.append(hits)
        shuf_mean = float(np.mean(shufs))
        return ev_run, ev_word, real_ml, shuf_mean
    return ev_run, ev_word, -1, shuf_mean


def eval_rev_wheel_null(ring_geoms, dist_p2, M, arms, arm_rings, prepped_core_qokee, prep_oz_r, prep_oz_w, prep_ez_w, prep_oi_r, prep_oi_w, prep_ei_w):
    rev_list, _ = find_reversible_settings(ring_geoms, M, arms, arm_rings, "p2", dist_p2)
    n_rev = len(rev_list)
    if not rev_list:
        return n_rev, 0, 0, 0
    seen = {}
    for g, o, h in rev_list:
        fs = build_rev_fsets(ring_geoms, M, arms, arm_rings, g, o, h, "p2")
        if fs not in seen:
            seen[fs] = (g, o, h)
    bz = (-1, -1, None, None)
    bi = (-1, -1, None, None)
    q_hit = False
    _, q_p0, q_t0, q_h1, q_p1, q_t1 = prepped_core_qokee
    for fs in seen:
        first_sets = tuple(frozenset(t[0] for t in s) for s in fs)
        second_sets = tuple(frozenset(t[1] for t in s) for s in fs)
        for d_step in (1, -1):
            if not q_hit and factor_admissible_two_fast(fs, first_sets, second_sets, d_step, q_p0, q_t0, q_h1, q_p1, q_t1):
                q_hit = True
            oz_r = eval_rev_exact_fast(fs, d_step, prep_oz_r)
            oz_w = eval_rev_free_phase_fast(fs, d_step, prep_oz_w)
            if (oz_r, oz_w) > bz[:2]:
                bz = (oz_r, oz_w, fs, d_step)
            oi_r = eval_rev_exact_fast(fs, d_step, prep_oi_r)
            oi_w = eval_rev_free_phase_fast(fs, d_step, prep_oi_w)
            if (oi_r, oi_w) > bi[:2]:
                bi = (oi_r, oi_w, fs, d_step)
    ez_w = eval_rev_free_phase_fast(bz[2], bz[3], prep_ez_w)
    ei_w = eval_rev_free_phase_fast(bi[2], bi[3], prep_ei_w)
    return n_rev, int(q_hit), ez_w, ei_w


def build_planted_controls(ring_geoms, M, pink, rev_seed_cfg, zlb_ds):
    rng = random.Random(det_seed("PLANT_CONTROLS"))
    oov_runs = list(zlb_ds["even_run"].keys())
    oov_words = list(zlb_ds["even_word"].keys())

    cfg_name, arm_rings, g, o, h = rev_seed_cfg
    tables = build_rev_table(ring_geoms, M, pink, arm_rings, g, o, h, "p2")
    inv_tables = [{x: out_t for out_t, x in tbl.items()} for tbl in tables]
    rt_ok = rt_tot = 0
    plain = [rng.randrange(17) for _ in range(1000)]
    for start in range(4):
        for d_step in (1, -1):
            written = [s for j, x in enumerate(plain) for s in inv_tables[(start + d_step * j) % 4][x]]
            dec = [tables[(start + d_step * j) % 4][tuple(written[2 * j:2 * j + 2])] for j in range(len(plain))]
            rt_ok += int(dec == plain)
            rt_tot += 1
    assert rt_ok == rt_tot == 8, "PLANT_TWO_REV round-trip failed"

    def gen_rev_split(n_lines):
        runs_c = Counter()
        words_c = Counter()
        for _ in range(n_lines):
            if rng.random() < 0.70:
                p = rng.randrange(4)
                n_turns = rng.randint(6, 8)
                seq = []
                for _ in range(n_turns):
                    piece = inv_tables[p][rng.randrange(17)]
                    seq.extend(piece)
                    p = (p + 1) % 4
                seq_t = tuple(seq)
                runs_c[seq_t] += 1
                for i in range(0, len(seq_t), 4):
                    if i + 4 <= len(seq_t):
                        words_c[seq_t[i:i + 4]] += 1
            else:
                runs_c[rng.choice(oov_runs)] += 1
                words_c[rng.choice(oov_words)] += 1
        return runs_c, words_c

    r_or, r_ow = gen_rev_split(500)
    r_er, r_ew = gen_rev_split(500)
    plant_rev = {
        "cfg_name": cfg_name, "arm_rings": arm_rings, "g": g, "o": o, "h": h,
        "rt": f"{rt_ok}x1000",
        "ds": {"odd_run": r_or, "odd_word": r_ow, "even_run": r_er, "even_word": r_ew, "even_run_lists": []},
    }

    fwd_rings = (1, 3, 1, 3)
    fg, fo, fh, fd = "follow", 1, 1234, 1
    psets = [sorted(s) for s in extract_single_h_sets(ring_geoms, M, pink, fwd_rings, fg, fo, fh)]

    def gen_fwd_split(n_lines):
        runs_c = Counter()
        words_c = Counter()
        for _ in range(n_lines):
            if rng.random() < 0.70:
                p = rng.randrange(4)
                n_turns = rng.randint(6, 9)
                seq = []
                for _ in range(n_turns):
                    piece = rng.choice(psets[p])
                    seq.extend(piece)
                    p = (p + fd) % 4
                seq_t = tuple(seq)
                runs_c[seq_t] += 1
                words_c[seq_t[:min(6, len(seq_t))]] += 1
            else:
                runs_c[rng.choice(oov_runs)] += 1
                words_c[rng.choice(oov_words)] += 1
        return runs_c, words_c

    f_or, f_ow = gen_fwd_split(500)
    f_er, f_ew = gen_fwd_split(500)
    plant_fwd = {
        "cfg_name": "R1_R3_alt", "arm_rings": fwd_rings, "g": fg, "o": fo, "h": fh, "d": fd,
        "ds": {"odd_run": f_or, "odd_word": f_ow, "even_run": f_er, "even_word": f_ew, "even_run_lists": []},
    }
    return plant_rev, plant_fwd


def write_tsv(path, rows):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


# Global read-only state shared via fork for parallel null draws
_G = {}


def _worker_mode1_null(args):
    kind, idx, arm_rings = args
    if kind == "dealt":
        rg = _G["dealt_geoms"][idx]
        dp2 = _G["dealt_dist_p2"][idx]
        arms = _G["pink"]
    else:
        rg = _G["real_geoms"]
        dp2 = _G["real_dist_p2"]
        arms = _G["pert_arms"][idx]
    return eval_rev_wheel_null(
        rg, dp2, _G["M"], arms, arm_rings,
        _G["qokee_prep"], _G["prep_oz_r"], _G["prep_oz_w"], _G["prep_ez_w"],
        _G["prep_oi_r"], _G["prep_oi_w"], _G["prep_ei_w"],
    )


def _worker_mode2_null(args):
    kind, idx, arm_rings = args
    if kind == "dealt":
        rg = _G["dealt_geoms"][idx]
        dc = _G["dealt_dir_caches"][idx]
        arms = _G["pink"]
    else:
        rg = _G["real_geoms"]
        dc = _G["real_dir_cache"]
        arms = _G["pert_arms"][idx]
    ds_zl, ds_it = score_fwd_best_on_odd(
        rg, _G["M"], arms, arm_rings,
        _G["odd_runs_pair"], _G["odd_words_pair"], _G["odd_ngrams"], dc,
    )
    dz_r, dz_w, _, _ = eval_fwd_selected(rg, _G["M"], arms, arm_rings, ds_zl, _G["zlb"], 0)
    di_r, _, _, _ = eval_fwd_selected(rg, _G["M"], arms, arm_rings, ds_it, _G["itb"], 0)
    return dz_r, di_r, dz_w


def _worker_plant_fwd_null(args):
    kind, idx, arm_rings = args
    if kind == "dealt":
        rg = _G["dealt_geoms"][idx]
        dc = _G["dealt_dir_caches"][idx]
        arms = _G["pink"]
    else:
        rg = _G["real_geoms"]
        dc = _G["real_dir_cache"]
        arms = _G["pert_arms"][idx]
    pf_ds = _G["pf_ds"]
    (sel,) = score_fwd_best_on_odd(
        rg, _G["M"], arms, arm_rings,
        [pf_ds["odd_run"]], [pf_ds["odd_word"]], _G["pf_ngrams"], dc,
    )
    er, _, _, _ = eval_fwd_selected(rg, _G["M"], arms, arm_rings, sel, pf_ds, 0)
    return er


def main():
    t0 = time.time()
    rings = angle.load()
    M = np.array(rings[2].middles, dtype=np.int64).reshape(4, 17)
    pink = tuple(int(m[0]) for t, m in zip(rings[2].texts, rings[2].middles) if t == "v")
    assert pink == (3297, 651, 1550, 2355)

    real_geoms = {r: build_ring_geom(rings[r]) for r in (1, 3, 4)}
    real_dist_p2 = {r: precompute_ring_distinct(real_geoms[r], M, "p2") for r in (1, 3, 4)}
    real_dist_p3 = {r: precompute_ring_distinct(real_geoms[r], M, "p3") for r in (1, 3, 4)}

    r1_rev, r1_max = find_reversible_settings(real_geoms, M, pink, (1, 1, 1, 1), "p2", real_dist_p2)
    print(f"[Sanity I583 R1x4] reversible 2-sign settings = {len(r1_rev)} (expected 5): {r1_rev}", flush=True)
    assert len(r1_rev) == 5, f"Expected 5 reversible settings on R1x4 (I583), got {len(r1_rev)}"

    zlb = load_currier_b_samples("zl", "Xch")
    itb = load_currier_b_samples("it", "Xch")
    zlb_lit = load_currier_b_samples("zl", "literal")
    itb_lit = load_currier_b_samples("it", "literal")
    print(
        f"Loaded B (Xch, excl f57v/f66r): ZL odd_run={zlb['odd_run'].total()} even_run={zlb['even_run'].total()} even_word={zlb['even_word'].total()} | "
        f"IT even_run={itb['even_run'].total()} even_word={itb['even_word'].total()}",
        flush=True,
    )

    prep_oz_r = prep_exact_runs(zlb["odd_run"], 2)
    prep_ez_r = prep_exact_runs(zlb["even_run"], 2)
    prep_oz_w = prep_free_phase_words(zlb["odd_word"])
    prep_ez_w = prep_free_phase_words(zlb["even_word"])
    prep_oi_r = prep_exact_runs(itb["odd_run"], 2)
    prep_ei_r = prep_exact_runs(itb["even_run"], 2)
    prep_oi_w = prep_free_phase_words(itb["odd_word"])
    prep_ei_w = prep_free_phase_words(itb["even_word"])
    core_preps = {w: prep_free_phase_words({tuple(SPLIT.findall(w)): 1})[0] for w in CORE_WORDS}

    rng_null = random.Random(det_seed("NULL_WHEELS"))
    dealt_geoms_list = []
    dealt_dist_p2_list = []
    for _ in range(N_NULL):
        dg = {r: deal_matched_ring_geom(rings[r], rng_null) for r in (1, 3, 4)}
        dealt_geoms_list.append(dg)
        dealt_dist_p2_list.append({r: precompute_ring_distinct(dg[r], M, "p2") for r in (1, 3, 4)})
    pert_arms_list = [tuple(sorted(rng_null.randrange(A) for _ in range(4))) for _ in range(N_NULL)]

    real_dir_cache = {r: precompute_direct_fwd(real_geoms[r]) for r in (1, 3, 4)}
    dealt_dir_caches = [{r: precompute_direct_fwd(dealt_geoms_list[i][r]) for r in (1, 3, 4)} for i in range(N_NULL)]

    all_odd_runs = set(zlb["odd_run"].keys()) | set(itb["odd_run"].keys())
    odd_ngrams = prep_run_ngrams(all_odd_runs)

    _G.update({
        "M": M, "pink": pink,
        "real_geoms": real_geoms, "real_dist_p2": real_dist_p2,
        "dealt_geoms": dealt_geoms_list, "dealt_dist_p2": dealt_dist_p2_list,
        "pert_arms": pert_arms_list,
        "qokee_prep": core_preps["qokee"],
        "prep_oz_r": prep_oz_r, "prep_oz_w": prep_oz_w, "prep_ez_w": prep_ez_w,
        "prep_oi_r": prep_oi_r, "prep_oi_w": prep_oi_w, "prep_ei_w": prep_ei_w,
        "real_dir_cache": real_dir_cache, "dealt_dir_caches": dealt_dir_caches,
        "odd_runs_pair": [zlb["odd_run"], itb["odd_run"]],
        "odd_words_pair": [zlb["odd_word"], itb["odd_word"]],
        "odd_ngrams": odd_ngrams,
        "zlb": zlb, "itb": itb,
    })

    ctx = mp.get_context("fork")

    # === MODE 1: EXACT REVERSIBLE 17-INPUT TABLES (2-SIGN AND 3-SIGN) ===
    print("\n=== MODE 1: REVERSIBLE 17-INPUT TABLES (28,800 SETTINGS PER CONFIG) ===", flush=True)
    rev_rows = []
    chosen_plant_seed = None

    with ctx.Pool(N_WORKERS) as pool:
        for cfg_name, arm_rings in CONFIGS:
            t_cfg = time.time()
            rev2, max2 = find_reversible_settings(real_geoms, M, pink, arm_rings, "p2", real_dist_p2)
            rev3, max3 = find_reversible_settings(real_geoms, M, pink, arm_rings, "p3", real_dist_p3)
            if rev2 and cfg_name != "R1x4" and chosen_plant_seed is None:
                g0, o0, h0 = rev2[0]
                chosen_plant_seed = (cfg_name, arm_rings, g0, o0, h0)

            core_admit = {w: 0 for w in CORE_WORDS}
            best_zl = (-1, -1, None, None)
            best_it = (-1, -1, None, None)
            cache_fs = {}
            for g, o, h in rev2:
                fs = build_rev_fsets(real_geoms, M, pink, arm_rings, g, o, h, "p2")
                if fs not in cache_fs:
                    first_sets = tuple(frozenset(t[0] for t in s) for s in fs)
                    second_sets = tuple(frozenset(t[1] for t in s) for s in fs)
                    res_d = {}
                    for d_step in (1, -1):
                        cw = {
                            w: factor_admissible_two_fast(fs, first_sets, second_sets, d_step, *core_preps[w][1:])
                            for w in CORE_WORDS
                        }
                        oz_r = eval_rev_exact_fast(fs, d_step, prep_oz_r)
                        oz_w = eval_rev_free_phase_fast(fs, d_step, prep_oz_w)
                        oi_r = eval_rev_exact_fast(fs, d_step, prep_oi_r)
                        oi_w = eval_rev_free_phase_fast(fs, d_step, prep_oi_w)
                        res_d[d_step] = (cw, oz_r, oz_w, oi_r, oi_w)
                    cache_fs[fs] = res_d
                for d_step in (1, -1):
                    cw, oz_r, oz_w, oi_r, oi_w = cache_fs[fs][d_step]
                    for w in CORE_WORDS:
                        if cw[w]:
                            core_admit[w] += 1
                    if (oz_r, oz_w) > best_zl[:2]:
                        best_zl = (oz_r, oz_w, fs, d_step)
                    if (oi_r, oi_w) > best_it[:2]:
                        best_it = (oi_r, oi_w, fs, d_step)

            ev_zl_r = ev_zl_w = ev_it_r = ev_it_w = 0
            if rev2:
                ev_zl_r = eval_rev_exact_fast(best_zl[2], best_zl[3], prep_ez_r)
                ev_zl_w = eval_rev_free_phase_fast(best_zl[2], best_zl[3], prep_ez_w)
                ev_it_r = eval_rev_exact_fast(best_it[2], best_it[3], prep_ei_r)
                ev_it_w = eval_rev_free_phase_fast(best_it[2], best_it[3], prep_ei_w)

            dealt_res = pool.map(_worker_mode1_null, [("dealt", i, arm_rings) for i in range(N_NULL)])
            pert_res = pool.map(_worker_mode1_null, [("pert", i, arm_rings) for i in range(N_NULL)])

            dealt_nrev = [x[0] for x in dealt_res]
            dealt_qokee = sum(x[1] for x in dealt_res)
            dealt_zlw = [x[2] for x in dealt_res]
            dealt_itw = [x[3] for x in dealt_res]
            pert_nrev = [x[0] for x in pert_res]
            pert_qokee = sum(x[1] for x in pert_res)
            pert_zlw = [x[2] for x in pert_res]
            pert_itw = [x[3] for x in pert_res]

            row = {
                "config": cfg_name,
                "arm_rings": ",".join(map(str, arm_rings)),
                "n_rev_two": len(rev2),
                "n_rev_two_uniq_tbl": len(cache_fs),
                "max_min_dist_two": max2,
                "n_rev_three": len(rev3),
                "max_min_dist_three": max3,
                "admit_qokee": core_admit["qokee"],
                "admit_qokeedy": core_admit["qokeedy"],
                "admit_shedy": core_admit["shedy"],
                "admit_chedy": core_admit["chedy"],
                "admit_qokaiin": core_admit["qokaiin"],
                "admit_daiin": core_admit["daiin"],
                "zl_even_run_exact": ev_zl_r,
                "zl_even_word_fac": ev_zl_w,
                "it_even_run_exact": ev_it_r,
                "it_even_word_fac": ev_it_w,
                "dealt_nrev_mean": f"{np.mean(dealt_nrev):.1f}",
                "dealt_zlw_mean": f"{np.mean(dealt_zlw):.1f}",
                "gt_dealt_zlw": f"{sum(1 for x in dealt_zlw if ev_zl_w > x)}/{N_NULL}",
                "gt_dealt_itw": f"{sum(1 for x in dealt_itw if ev_it_w > x)}/{N_NULL}",
                "pert_nrev_mean": f"{np.mean(pert_nrev):.1f}",
                "pert_zlw_mean": f"{np.mean(pert_zlw):.1f}",
                "gt_pert_zlw": f"{sum(1 for x in pert_zlw if ev_zl_w > x)}/{N_NULL}",
                "gt_pert_itw": f"{sum(1 for x in pert_itw if ev_it_w > x)}/{N_NULL}",
                "dealt_draws_with_qokee": f"{dealt_qokee}/{N_NULL}",
                "pert_draws_with_qokee": f"{pert_qokee}/{N_NULL}",
            }
            rev_rows.append(row)
            print(
                f"  {cfg_name:12s} ({time.time() - t_cfg:4.1f}s) | rev2={len(rev2):4d} (uniq={len(cache_fs):3d}, max={max2}) rev3={len(rev3):5d} "
                f"| qokee={core_admit['qokee']:3d} qokeedy={core_admit['qokeedy']:3d} shedy={core_admit['shedy']:3d} chedy={core_admit['chedy']:3d} "
                f"| ZL_w={ev_zl_w:4d} (dealt {row['gt_dealt_zlw']} m={row['dealt_zlw_mean']}, pert {row['gt_pert_zlw']} m={row['pert_zlw_mean']}) "
                f"IT_w={ev_it_w:4d} (dealt {row['gt_dealt_itw']}, pert {row['gt_pert_itw']})",
                flush=True,
            )

    if chosen_plant_seed is None:
        g0, o0, h0 = r1_rev[0]
        chosen_plant_seed = ("R1x4", (1, 1, 1, 1), g0, o0, h0)

    plant_rev, plant_fwd = build_planted_controls(real_geoms, M, pink, chosen_plant_seed, zlb)

    # Evaluate PLANT_TWO_REV on real vs 50x dealt & 50x pert (zero cap, full dedup)
    p_rings = plant_rev["arm_rings"]
    p_ds = plant_rev["ds"]
    p_prep_or = prep_exact_runs(p_ds["odd_run"], 2)
    p_prep_er = prep_exact_runs(p_ds["even_run"], 2)
    p_prep_ow = prep_free_phase_words(p_ds["odd_word"])
    p_prep_ew = prep_free_phase_words(p_ds["even_word"])

    p_rev_real, _ = find_reversible_settings(real_geoms, M, pink, p_rings, "p2", real_dist_p2)
    seen_p = set()
    pb = (-1, -1, None, None)
    for g, o, h in p_rev_real:
        fs = build_rev_fsets(real_geoms, M, pink, p_rings, g, o, h, "p2")
        if fs in seen_p:
            continue
        seen_p.add(fs)
        for d_step in (1, -1):
            rr = eval_rev_exact_fast(fs, d_step, p_prep_or)
            rw = eval_rev_free_phase_fast(fs, d_step, p_prep_ow)
            if (rr, rw) > pb[:2]:
                pb = (rr, rw, fs, d_step)
    p_ev_r = eval_rev_exact_fast(pb[2], pb[3], p_prep_er)
    p_ev_w = eval_rev_free_phase_fast(pb[2], pb[3], p_prep_ew)

    pd_r, pp_r = [], []
    for i in range(N_NULL):
        dr, _ = find_reversible_settings(dealt_geoms_list[i], M, pink, p_rings, "p2", dealt_dist_p2_list[i])
        seen_d = set()
        best_dr = 0
        for g, o, h in dr:
            fs = build_rev_fsets(dealt_geoms_list[i], M, pink, p_rings, g, o, h, "p2")
            if fs in seen_d:
                continue
            seen_d.add(fs)
            for d_step in (1, -1):
                v = eval_rev_exact_fast(fs, d_step, p_prep_er)
                if v > best_dr:
                    best_dr = v
        pd_r.append(best_dr)

        pr, _ = find_reversible_settings(real_geoms, M, pert_arms_list[i], p_rings, "p2", real_dist_p2)
        seen_pr = set()
        best_pr = 0
        for g, o, h in pr:
            fs = build_rev_fsets(real_geoms, M, pert_arms_list[i], p_rings, g, o, h, "p2")
            if fs in seen_pr:
                continue
            seen_pr.add(fs)
            for d_step in (1, -1):
                v = eval_rev_exact_fast(fs, d_step, p_prep_er)
                if v > best_pr:
                    best_pr = v
        pp_r.append(best_pr)

    rev_rows.append({
        "config": f"PLANT_TWO_REV({plant_rev['cfg_name']})",
        "arm_rings": ",".join(map(str, p_rings)),
        "n_rev_two": len(p_rev_real),
        "n_rev_two_uniq_tbl": len(seen_p),
        "max_min_dist_two": 17,
        "n_rev_three": 0,
        "max_min_dist_three": 0,
        "admit_qokee": 0, "admit_qokeedy": 0, "admit_shedy": 0, "admit_chedy": 0, "admit_qokaiin": 0, "admit_daiin": 0,
        "zl_even_run_exact": p_ev_r,
        "zl_even_word_fac": p_ev_w,
        "it_even_run_exact": p_ev_r,
        "it_even_word_fac": p_ev_w,
        "dealt_nrev_mean": plant_rev["rt"],
        "dealt_zlw_mean": f"{np.mean(pd_r):.1f}",
        "gt_dealt_zlw": f"{sum(1 for x in pd_r if p_ev_r > x)}/{N_NULL}",
        "gt_dealt_itw": f"{sum(1 for x in pd_r if p_ev_r > x)}/{N_NULL}",
        "pert_nrev_mean": "",
        "pert_zlw_mean": f"{np.mean(pp_r):.1f}",
        "gt_pert_zlw": f"{sum(1 for x in pp_r if p_ev_r > x)}/{N_NULL}",
        "gt_pert_itw": f"{sum(1 for x in pp_r if p_ev_r > x)}/{N_NULL}",
        "dealt_draws_with_qokee": "",
        "pert_draws_with_qokee": "",
    })
    print(
        f"  PLANT_TWO_REV ({plant_rev['cfg_name']}, RT={plant_rev['rt']}) | even_run={p_ev_r}/500 "
        f"| dealt={sum(1 for x in pd_r if p_ev_r > x)}/{N_NULL} (mean {np.mean(pd_r):.1f}) "
        f"| pert={sum(1 for x in pp_r if p_ev_r > x)}/{N_NULL} (mean {np.mean(pp_r):.1f})",
        flush=True,
    )
    write_tsv(os.path.join(OUT_DIR, "reversible_multiring.tsv"), rev_rows)

    # === MODE 2: FLEXIBLE FORWARD (1-3 CLOCKWISE SIGNS PER TURN) ===
    print("\n=== MODE 2: FLEXIBLE FORWARD (1-3 CLOCKWISE) vs 50x DEALT & 50x PERT ===", flush=True)
    pf_ds = plant_fwd["ds"]
    _G["pf_ds"] = pf_ds
    _G["pf_ngrams"] = prep_run_ngrams(set(pf_ds["odd_run"].keys()))

    fwd_rows = []
    rng_ord = random.Random(det_seed("ORDER_SHUF"))

    with ctx.Pool(N_WORKERS) as pool:
        for cfg_name, arm_rings in CONFIGS:
            t_cfg = time.time()
            sel_zl, sel_it = score_fwd_best_on_odd(
                real_geoms, M, pink, arm_rings,
                [zlb["odd_run"], itb["odd_run"]], [zlb["odd_word"], itb["odd_word"]],
                odd_ngrams, real_dir_cache,
            )
            ez_r, ez_w, ez_ml, ez_shuf = eval_fwd_selected(real_geoms, M, pink, arm_rings, sel_zl, zlb, 20, rng_ord)
            ei_r, ei_w, ei_ml, ei_shuf = eval_fwd_selected(real_geoms, M, pink, arm_rings, sel_it, itb, 20, rng_ord)
            ez_lit_r, ez_lit_w, _, _ = eval_fwd_selected(real_geoms, M, pink, arm_rings, sel_zl, zlb_lit, 0)
            ei_lit_r, ei_lit_w, _, _ = eval_fwd_selected(real_geoms, M, pink, arm_rings, sel_it, itb_lit, 0)

            dealt_res = pool.map(_worker_mode2_null, [("dealt", i, arm_rings) for i in range(N_NULL)])
            pert_res = pool.map(_worker_mode2_null, [("pert", i, arm_rings) for i in range(N_NULL)])

            dealt_zr = [x[0] for x in dealt_res]
            dealt_ir = [x[1] for x in dealt_res]
            pert_zr = [x[0] for x in pert_res]
            pert_ir = [x[1] for x in pert_res]

            row = {
                "config": cfg_name,
                "arm_rings": ",".join(map(str, arm_rings)),
                "zl_sel": f"{sel_zl[2]}/{sel_zl[3]}/d={sel_zl[4]}/h={sel_zl[5]/10:.1f}",
                "zl_even_run": ez_r,
                "zl_even_run_tot": zlb["even_run"].total(),
                "zl_even_word": ez_w,
                "zl_even_word_tot": zlb["even_word"].total(),
                "zl_lit_even_run": ez_lit_r,
                "zl_order_real_vs_shuf": f"{ez_ml}/{ez_shuf:.1f}",
                "dealt_zl_run_mean": f"{np.mean(dealt_zr):.1f}",
                "gt_dealt_zl_run": f"{sum(1 for x in dealt_zr if ez_r > x)}/{N_NULL}",
                "pert_zl_run_mean": f"{np.mean(pert_zr):.1f}",
                "gt_pert_zl_run": f"{sum(1 for x in pert_zr if ez_r > x)}/{N_NULL}",
                "it_sel": f"{sel_it[2]}/{sel_it[3]}/d={sel_it[4]}/h={sel_it[5]/10:.1f}",
                "it_even_run": ei_r,
                "it_even_run_tot": itb["even_run"].total(),
                "it_even_word": ei_w,
                "it_lit_even_run": ei_lit_r,
                "it_order_real_vs_shuf": f"{ei_ml}/{ei_shuf:.1f}",
                "dealt_it_run_mean": f"{np.mean(dealt_ir):.1f}",
                "gt_dealt_it_run": f"{sum(1 for x in dealt_ir if ei_r > x)}/{N_NULL}",
                "pert_it_run_mean": f"{np.mean(pert_ir):.1f}",
                "gt_pert_it_run": f"{sum(1 for x in pert_ir if ei_r > x)}/{N_NULL}",
            }
            fwd_rows.append(row)
            print(
                f"  {cfg_name:12s} ({time.time() - t_cfg:4.1f}s) | ZL run={ez_r:4d}/{zlb['even_run'].total()} (lit {ez_lit_r}, ord {ez_ml}/{ez_shuf:.1f}) "
                f"dealt={row['gt_dealt_zl_run']}({np.mean(dealt_zr):.0f}) pert={row['gt_pert_zl_run']}({np.mean(pert_zr):.0f}) "
                f"| IT run={ei_r:4d} dealt={row['gt_dealt_it_run']} pert={row['gt_pert_it_run']}",
                flush=True,
            )

        # Planted control PLANT_FWD_70
        pf_rings = plant_fwd["arm_rings"]
        (pf_sel,) = score_fwd_best_on_odd(
            real_geoms, M, pink, pf_rings,
            [pf_ds["odd_run"]], [pf_ds["odd_word"]], _G["pf_ngrams"], real_dir_cache,
        )
        pf_er, pf_ew, _, _ = eval_fwd_selected(real_geoms, M, pink, pf_rings, pf_sel, pf_ds, 0)
        pf_dr = pool.map(_worker_plant_fwd_null, [("dealt", i, pf_rings) for i in range(N_NULL)])
        pf_pr = pool.map(_worker_plant_fwd_null, [("pert", i, pf_rings) for i in range(N_NULL)])

    fwd_rows.append({
        "config": "PLANT_FWD_70(R1_R3_alt)",
        "arm_rings": ",".join(map(str, pf_rings)),
        "zl_sel": f"{pf_sel[2]}/{pf_sel[3]}/d={pf_sel[4]}/h={pf_sel[5]/10:.1f}",
        "zl_even_run": pf_er,
        "zl_even_run_tot": pf_ds["even_run"].total(),
        "zl_even_word": pf_ew,
        "zl_even_word_tot": pf_ds["even_word"].total(),
        "zl_lit_even_run": pf_er,
        "zl_order_real_vs_shuf": "",
        "dealt_zl_run_mean": f"{np.mean(pf_dr):.1f}",
        "gt_dealt_zl_run": f"{sum(1 for x in pf_dr if pf_er > x)}/{N_NULL}",
        "pert_zl_run_mean": f"{np.mean(pf_pr):.1f}",
        "gt_pert_zl_run": f"{sum(1 for x in pf_pr if pf_er > x)}/{N_NULL}",
        "it_sel": "", "it_even_run": pf_er, "it_even_run_tot": pf_ds["even_run"].total(),
        "it_even_word": pf_ew, "it_lit_even_run": pf_er, "it_order_real_vs_shuf": "",
        "dealt_it_run_mean": f"{np.mean(pf_dr):.1f}",
        "gt_dealt_it_run": f"{sum(1 for x in pf_dr if pf_er > x)}/{N_NULL}",
        "pert_it_run_mean": f"{np.mean(pf_pr):.1f}",
        "gt_pert_it_run": f"{sum(1 for x in pf_pr if pf_er > x)}/{N_NULL}",
    })
    print(
        f"  PLANT_FWD_70 (R1_R3_alt) | even_run={pf_er}/500 (sel {pf_sel[2]}/{pf_sel[3]}/h={pf_sel[5]/10:.1f}) "
        f"| dealt={sum(1 for x in pf_dr if pf_er > x)}/{N_NULL} (mean {np.mean(pf_dr):.1f}) "
        f"| pert={sum(1 for x in pf_pr if pf_er > x)}/{N_NULL} (mean {np.mean(pf_pr):.1f})",
        flush=True,
    )
    write_tsv(os.path.join(OUT_DIR, "forward_multiring.tsv"), fwd_rows)
    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
