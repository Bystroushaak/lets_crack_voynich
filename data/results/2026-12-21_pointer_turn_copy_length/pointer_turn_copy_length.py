"""
Copy-length reversibility curve (L=2,3,4, to-item-end, min prefix-free length),
Ring-1 collision forensics (+ okal|okal ablation), and 3-sign reversible
pointer-turn Currier B evaluation on physical f57v (box.wheel.angle_rings) (I622).

Follows pre-registered plan.md (commit 0140717f) with zero parameter deviations.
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
CELLS = np.arange(A)
SPLIT = re.compile("ch|sh|.")
N_NULL_A = 100
N_NULL_B = 50
N_ORD_SHUF = 20
N_WORKERS = 6

CONFIGS_4P = [
    ("R1x4", (1, 1, 1, 1)),
    ("R3x4", (3, 3, 3, 3)),
    ("R1_R3_alt", (1, 3, 1, 3)),
    ("R1_R1_R3_R4", (1, 1, 3, 4)),
]
HALVES_2P = [
    ("Half_R1_02", 1, (0, 2)),
    ("Half_R3_13", 3, (1, 3)),
]
SCHEDULES = [(g, o) for g in ("fixed", "follow") for o in range(4)]
CORE_WORDS = ("qokee", "qokeedy", "shedy", "chedy", "qokaiin", "daiin")


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def build_ring_geom_from_items(items_signs, middles_items):
    signs = []
    pos_in_item = []
    item_len = []
    to_end = []
    for w in items_signs:
        L = len(w)
        for pos in range(L):
            signs.append(w[pos])
            pos_in_item.append(pos)
            item_len.append(L)
            to_end.append(tuple(w[pos:]))
    signs = tuple(signs)
    mid = np.array([v for m in middles_items for v in m], dtype=np.int64)
    near = np.argmin(np.abs((CELLS[:, None] - mid + A // 2) % A - A // 2), axis=1).astype(np.int32)
    N = len(signs)
    p2 = [tuple(signs[(j + t) % N] for t in range(2)) for j in range(N)]
    p3 = [tuple(signs[(j + t) % N] for t in range(3)) for j in range(N)]
    p4 = [tuple(signs[(j + t) % N] for t in range(4)) for j in range(N)]
    return {
        "signs": signs,
        "pos_in_item": pos_in_item,
        "item_len": item_len,
        "mid": mid,
        "near": near,
        "N": N,
        "p2": p2,
        "p3": p3,
        "p4": p4,
        "to_end": to_end,
    }


def build_ring_geom(ring_obj):
    return build_ring_geom_from_items(ring_obj.signs, ring_obj.middles)


def deal_matched_ring_geom(ring_obj, rng):
    items_signs = list(ring_obj.signs)
    by_len = defaultdict(list)
    for idx, s in enumerate(items_signs):
        by_len[len(s)].append(idx)
    new_items = list(items_signs)
    for _, idxs in by_len.items():
        perm = list(idxs)
        rng.shuffle(perm)
        for dst, src in zip(idxs, perm):
            new_items[dst] = items_signs[src]
    return build_ring_geom_from_items(new_items, ring_obj.middles)


def build_r1_swap_okal(ring1_obj):
    items = [tuple(s) for s in ring1_obj.signs]
    mids = ring1_obj.middles
    # Find adjacent ('o', 'k', 'a', 'l') pair
    adj_idx = None
    for i in range(len(items)):
        j = (i + 1) % len(items)
        if items[i] == ("o", "k", "a", "l") and items[j] == ("o", "k", "a", "l"):
            adj_idx = i
            break
    assert adj_idx is not None, "Adjacent okal|okal not found on Ring 1"
    ang_okal = float(np.mean(mids[adj_idx]))
    # Find antipodal 4-sign item (not okal)
    best_far = None
    for i, it in enumerate(items):
        if len(it) == 4 and it != ("o", "k", "a", "l"):
            ang_i = float(np.mean(mids[i]))
            d_ang = abs((ang_i - ang_okal + A // 2) % A - A // 2)
            if best_far is None or d_ang > best_far[0]:
                best_far = (d_ang, i, it)
    assert best_far is not None
    d_ang, far_idx, far_item = best_far
    swapped = list(items)
    swapped[adj_idx], swapped[far_idx] = swapped[far_idx], swapped[adj_idx]
    info = f"swapped R1[{adj_idx}]={'okal'} ({ang_okal/10:.1f} deg) <-> R1[{far_idx}]={''.join(far_item)} ({np.mean(mids[far_idx])/10:.1f} deg, dist={d_ang/10:.1f} deg)"
    return build_ring_geom_from_items(swapped, mids), info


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


def precompute_ring_pf_len(geom, M):
    # For each quarter k and offset h (4, 3600): sum of minimal disambiguating prefix length (1..4)
    # across the 17 contacted p4 pieces; 9999 if p4 itself has a collision (<17 distinct)
    rel = (CELLS[:, None, None] - M[None, :, :]) % A
    contacts = geom["near"][rel]  # (3600, 4, 17)
    N = geom["N"]
    # Encode prefixes of length 1, 2, 3, 4 as int32 IDs
    p_ids = {}
    for L in (1, 2, 3, 4):
        umap = {}
        arr = np.empty(N, dtype=np.int32)
        for j in range(N):
            tup = tuple(geom["signs"][(j + t) % N] for t in range(L))
            arr[j] = umap.setdefault(tup, len(umap))
        p_ids[L] = arr

    out = np.full((4, A), 9999, dtype=np.int32)
    for k in range(4):
        c_k = contacts[:, k, :]  # (3600, 17)
        # Check uniqueness at each length L=1,2,3,4
        uniq_by_L = {}
        for L in (1, 2, 3, 4):
            vals = p_ids[L][c_k]  # (3600, 17)
            # Pairwise equality (3600, 17, 17) -> count == 1 means unique!
            eq_cnt = (vals[:, :, None] == vals[:, None, :]).sum(axis=2)
            uniq_by_L[L] = (eq_cnt == 1)
        # Valid rows have all 17 unique at L=4
        valid = uniq_by_L[4].all(axis=1)
        if np.any(valid):
            # Minimal k in {1,2,3,4} = 4 - (u1 + u2 + u3) since u1 => u2 => u3 => u4
            min_k = 4 - (
                uniq_by_L[1][valid].astype(np.int32)
                + uniq_by_L[2][valid].astype(np.int32)
                + uniq_by_L[3][valid].astype(np.int32)
            )
            out[k, valid] = min_k.sum(axis=1)
    return out


def count_rev_4p(dist_map, arms, arm_rings):
    tot = 0
    for g, o in SCHEDULES:
        ok = np.ones(A, dtype=bool)
        for p in range(4):
            k = (o + (p if g == "follow" else 0)) % 4
            ok &= (np.roll(dist_map[arm_rings[p]][k], -arms[p]) == 17)
        tot += int(ok.sum())
    return tot


def count_rev_2p(dist_arr, arms, ps):
    pA, pB = ps
    tot = 0
    for g, o in SCHEDULES:
        kA = (o + (pA if g == "follow" else 0)) % 4
        kB = (o + (pB if g == "follow" else 0)) % 4
        ok = (np.roll(dist_arr[kA], -arms[pA]) == 17) & (np.roll(dist_arr[kB], -arms[pB]) == 17)
        tot += int(ok.sum())
    return tot


def min_pf_len_4p(pf_map, arms, arm_rings):
    best = 999999
    for g, o in SCHEDULES:
        tot = np.zeros(A, dtype=np.int32)
        for p in range(4):
            k = (o + (p if g == "follow" else 0)) % 4
            tot += np.roll(pf_map[arm_rings[p]][k], -arms[p])
        m = int(tot.min())
        if m < best:
            best = m
    return (best / 68.0) if best < 9999 else float("nan")


def ring_collision_attribution(geom, M, width_key="p2"):
    # Across all 4 quarters x 3,600 offsets = 14,400 single-pointer sweeps on Ring 1:
    # count colliding input pairs C(cnt, 2) per exact string, plus item-initial vs internal vs cross-item
    rel = (CELLS[:, None, None] - M[None, :, :]) % A
    contacts = geom["near"][rel]  # (3600, 4, 17)
    pieces = geom[width_key]
    L_w = 2 if width_key == "p2" else 3
    pos_arr = geom["pos_in_item"]
    len_arr = geom["item_len"]
    # Classify each contact j as 'init' (pos==0 & fits in item), 'internal' (pos>0 & fits in item), or 'cross' (crosses item boundary)
    j_kind = []
    for j in range(geom["N"]):
        if pos_arr[j] + L_w > len_arr[j]:
            j_kind.append("cross")
        elif pos_arr[j] == 0:
            j_kind.append("init")
        else:
            j_kind.append("internal")

    umap = {}
    id_to_str = []
    ids = np.empty(geom["N"], dtype=np.int32)
    for j, tup in enumerate(pieces):
        s = "".join(tup)
        if s not in umap:
            umap[s] = len(id_to_str)
            id_to_str.append(s)
        ids[j] = umap[s]

    n_str = len(id_to_str)
    pair_counts = np.zeros(n_str, dtype=np.int64)
    kind_counts = Counter()  # (both_init, any_init, cross_involved, all_internal)
    total_pairs = 0

    # Fast bincount per (k, h)
    for k in range(4):
        c_k = contacts[:, k, :]  # (3600, 17)
        v_k = ids[c_k]  # (3600, 17)
        # Find rows that have at least one duplicate
        sv = np.sort(v_k, axis=1)
        has_dup = np.any(np.diff(sv, axis=1) == 0, axis=1)
        dup_rows = np.nonzero(has_dup)[0]
        for h_idx in dup_rows:
            row_v = v_k[h_idx]
            row_j = c_k[h_idx]
            by_id = defaultdict(list)
            for x in range(17):
                by_id[int(row_v[x])].append(int(row_j[x]))
            for sid, jlist in by_id.items():
                m_c = len(jlist)
                if m_c >= 2:
                    npairs = m_c * (m_c - 1) // 2
                    pair_counts[sid] += npairs
                    total_pairs += npairs
                    for a in range(m_c):
                        for b in range(a + 1, m_c):
                            ka, kb = j_kind[jlist[a]], j_kind[jlist[b]]
                            if ka == "init" and kb == "init":
                                kind_counts["both_init"] += 1
                            elif ka == "cross" or kb == "cross":
                                kind_counts["cross_involved"] += 1
                            elif ka == "init" or kb == "init":
                                kind_counts["init_plus_internal"] += 1
                            else:
                                kind_counts["both_internal"] += 1
    by_str = {id_to_str[i]: int(pair_counts[i]) for i in range(n_str) if pair_counts[i] > 0}
    return total_pairs, by_str, kind_counts


# === PART B: EXACT VECTORIZED 3-SIGN REVERSIBLE TABLE EVALUATOR ===

def find_rev3_unique_tables(ring_geoms, dist_p3, M, arms, arm_rings):
    seen = {}
    uniq_list = []
    uniq_meta = []
    raw_count = 0
    for g, o in SCHEDULES:
        ok = np.ones(A, dtype=bool)
        ks = [(o + (p if g == "follow" else 0)) % 4 for p in range(4)]
        for p in range(4):
            ok &= (np.roll(dist_p3[arm_rings[p]][ks[p]], -arms[p]) == 17)
        hs = np.nonzero(ok)[0]
        raw_count += len(hs)
        if len(hs) == 0:
            continue
        for h_val in hs:
            h = int(h_val)
            fsets = []
            for p in range(4):
                geom = ring_geoms[arm_rings[p]]
                near = geom["near"]
                p3 = geom["p3"]
                arm = arms[p]
                Mk = M[ks[p]]
                fsets.append(frozenset(p3[int(near[(h + arm - int(Mk[x])) % A])] for x in range(17)))
            ft = tuple(fsets)
            if ft not in seen:
                seen[ft] = len(uniq_list)
                uniq_list.append(ft)
                uniq_meta.append((g, o, h))
    return raw_count, uniq_list, uniq_meta


def build_rev3_table_dict(ring_geoms, M, arms, arm_rings, g, o, h):
    tables = []
    for p in range(4):
        k = (o + (p if g == "follow" else 0)) % 4
        geom = ring_geoms[arm_rings[p]]
        near = geom["near"]
        p3 = geom["p3"]
        arm = arms[p]
        Mk = M[k]
        d = {}
        for x in range(17):
            j = int(near[(h + arm - int(Mk[x])) % A])
            d[p3[j]] = x
        tables.append(d)
    return tables


def factor_admissible_three_ref(fsets, d_step, seq):
    L = len(seq)
    step = 1 if d_step == 1 else 3
    pref1 = [frozenset(t[:1] for t in s) for s in fsets]
    pref2 = [frozenset(t[:2] for t in s) for s in fsets]
    suff1 = [frozenset(t[2:] for t in s) for s in fsets]
    suff2 = [frozenset(t[1:] for t in s) for s in fsets]
    mid1 = [frozenset(t[1:2] for t in s) for s in fsets]
    for p0 in range(4):
        for ph in (0, 1, 2):
            p = p0
            i = 0
            if ph == 1:
                if L == 1:
                    if seq[0:1] in mid1[p]:
                        return True
                    continue
                if seq[0:2] not in suff2[p]:
                    continue
                p = (p + step) & 3
                i = 2
            elif ph == 2:
                if seq[0:1] not in suff1[p]:
                    continue
                p = (p + step) & 3
                i = 1
            ok = True
            while i + 3 <= L:
                if seq[i:i + 3] not in fsets[p]:
                    ok = False
                    break
                p = (p + step) & 3
                i += 3
            if not ok:
                continue
            rem = L - i
            if rem == 0:
                return True
            if rem == 1 and seq[i:i + 1] in pref1[p]:
                return True
            if rem == 2 and seq[i:i + 2] in pref2[p]:
                return True
    return False


def eval_exact_aligned3(fsets, d_step, seq_counts, min_len=3):
    step = 1 if d_step == 1 else 3
    hits = 0
    for seq, cnt in seq_counts.items():
        L = len(seq)
        if L < min_len or (L % 3 != 0):
            continue
        for p0 in (0, 1, 2, 3):
            p = p0
            ok = True
            for i in range(0, L, 3):
                if seq[i:i + 3] not in fsets[p]:
                    ok = False
                    break
                p = (p + step) & 3
            if ok:
                hits += cnt
                break
    return hits


def eval_factor3_counts(fsets, d_step, seq_counts):
    pref1 = tuple(frozenset(t[:1] for t in s) for s in fsets)
    pref2 = tuple(frozenset(t[:2] for t in s) for s in fsets)
    suff1 = tuple(frozenset(t[2:] for t in s) for s in fsets)
    suff2 = tuple(frozenset(t[1:] for t in s) for s in fsets)
    mid1 = tuple(frozenset(t[1:2] for t in s) for s in fsets)
    step = 1 if d_step == 1 else 3
    hits = 0
    for seq, cnt in seq_counts.items():
        L = len(seq)
        matched = False
        for p0 in (0, 1, 2, 3):
            for ph in (0, 1, 2):
                p = p0
                i = 0
                if ph == 1:
                    if L == 1:
                        if seq[0:1] in mid1[p]:
                            matched = True
                            break
                        continue
                    if seq[0:2] not in suff2[p]:
                        continue
                    p = (p + step) & 3
                    i = 2
                elif ph == 2:
                    if seq[0:1] not in suff1[p]:
                        continue
                    p = (p + step) & 3
                    i = 1
                ok = True
                while i + 3 <= L:
                    if seq[i:i + 3] not in fsets[p]:
                        ok = False
                        break
                    p = (p + step) & 3
                    i += 3
                if not ok:
                    continue
                rem = L - i
                if rem == 0 or (rem == 1 and seq[i:i + 1] in pref1[p]) or (rem == 2 and seq[i:i + 2] in pref2[p]):
                    matched = True
                    break
            if matched:
                break
        if matched:
            hits += cnt
    return hits


def compile_3sign_seqs_multi(seq_counts_list):
    all_seqs = set()
    for sc in seq_counts_list:
        all_seqs.update(sc.keys())
    seqs = list(all_seqs)
    n_s = len(seqs)
    w_mat = np.zeros((n_s, len(seq_counts_list)), dtype=np.float32)
    for col, sc in enumerate(seq_counts_list):
        for r, s in enumerate(seqs):
            if s in sc:
                w_mat[r, col] = float(sc[s])
    v1 = {None: 0}
    v2 = {None: 0}
    v3 = {None: 0}
    for seq in seqs:
        L = len(seq)
        for i in range(L):
            v1.setdefault(seq[i:i + 1], len(v1))
        for i in range(L - 1):
            v2.setdefault(seq[i:i + 2], len(v2))
        for i in range(L - 2):
            v3.setdefault(seq[i:i + 3], len(v3))

    by_d = {}
    for d_step in (1, -1):
        step = 1 if d_step == 1 else 3
        alns = []
        for p0 in range(4):
            for ph in (0, 1, 2):
                tri_lists = [[[] for _ in range(n_s)] for _ in range(4)]
                s1 = [np.zeros(n_s, dtype=np.int32) for _ in range(4)]
                s2 = [np.zeros(n_s, dtype=np.int32) for _ in range(4)]
                f1 = [np.zeros(n_s, dtype=np.int32) for _ in range(4)]
                f2 = [np.zeros(n_s, dtype=np.int32) for _ in range(4)]
                max_k = [0, 0, 0, 0]
                for idx, seq in enumerate(seqs):
                    L = len(seq)
                    assert L >= 2, "Expected 2-word sequences of length >= 2"
                    p = p0
                    i = 0
                    if ph == 1:
                        s2[p][idx] = v2[seq[0:2]]
                        p = (p + step) & 3
                        i = 2
                    elif ph == 2:
                        s1[p][idx] = v1[seq[0:1]]
                        p = (p + step) & 3
                        i = 1
                    while i + 3 <= L:
                        tri_lists[p][idx].append(v3[seq[i:i + 3]])
                        if len(tri_lists[p][idx]) > max_k[p]:
                            max_k[p] = len(tri_lists[p][idx])
                        p = (p + step) & 3
                        i += 3
                    rem = L - i
                    if rem == 1:
                        f1[p][idx] = v1[seq[i:i + 1]]
                    elif rem == 2:
                        f2[p][idx] = v2[seq[i:i + 2]]
                ops = []
                for p in range(4):
                    if np.any(s1[p]):
                        ops.append(("s1", p, s1[p]))
                    if np.any(s2[p]):
                        ops.append(("s2", p, s2[p]))
                    if np.any(f1[p]):
                        ops.append(("f1", p, f1[p]))
                    if np.any(f2[p]):
                        ops.append(("f2", p, f2[p]))
                    for col in range(max_k[p]):
                        col_arr = np.zeros(n_s, dtype=np.int32)
                        for r in range(n_s):
                            if col < len(tri_lists[p][r]):
                                col_arr[r] = tri_lists[p][r][col]
                        ops.append(("t", p, col_arr))
                alns.append(ops)
        by_d[d_step] = alns
    return {"seqs": seqs, "w_mat": w_mat, "n_s": n_s, "v1": v1, "v2": v2, "v3": v3, "by_d": by_d}


def score_rev3_tables_bitpacked(uniq_list, uniq_meta, compiled, odd_runs_list, odd_words_list):
    n_ds = len(odd_runs_list)
    if not uniq_list:
        return [(-1, -1, -1, None, None, None, None, None) for _ in range(n_ds)]
    v1, v2, v3 = compiled["v1"], compiled["v2"], compiled["v3"]
    w_mat = compiled["w_mat"]
    n_s = compiled["n_s"]
    n1, n2, n3 = len(v1), len(v2), len(v3)
    n_tot = len(uniq_list)
    best = [(-1, -1, -1, None, None, None, None, None) for _ in range(n_ds)]
    u64_one = np.uint64(1)

    for start in range(0, n_tot, 64):
        end = min(start + 64, n_tot)
        m = end - start
        all_mask = np.uint64((1 << m) - 1)
        ht = [np.zeros(n3, dtype=np.uint64) for _ in range(4)]
        hs1 = [np.zeros(n1, dtype=np.uint64) for _ in range(4)]
        hs2 = [np.zeros(n2, dtype=np.uint64) for _ in range(4)]
        hf1 = [np.zeros(n1, dtype=np.uint64) for _ in range(4)]
        hf2 = [np.zeros(n2, dtype=np.uint64) for _ in range(4)]
        for p in range(4):
            ht[p][0] = all_mask
            hs1[p][0] = all_mask
            hs2[p][0] = all_mask
            hf1[p][0] = all_mask
            hf2[p][0] = all_mask
        for i_loc, fsets in enumerate(uniq_list[start:end]):
            bit = u64_one << np.uint64(i_loc)
            for p in range(4):
                htp, hs1p, hs2p, hf1p, hf2p = ht[p], hs1[p], hs2[p], hf1[p], hf2[p]
                for tri in fsets[p]:
                    tid = v3.get(tri)
                    if tid is not None:
                        htp[tid] |= bit
                    id_f1 = v1.get(tri[:1])
                    if id_f1 is not None:
                        hf1p[id_f1] |= bit
                    id_f2 = v2.get(tri[:2])
                    if id_f2 is not None:
                        hf2p[id_f2] |= bit
                    id_s1 = v1.get(tri[2:])
                    if id_s1 is not None:
                        hs1p[id_s1] |= bit
                    id_s2 = v2.get(tri[1:])
                    if id_s2 is not None:
                        hs2p[id_s2] |= bit
        tbl_map = {"t": ht, "s1": hs1, "s2": hs2, "f1": hf1, "f2": hf2}

        for d_step in (1, -1):
            any_ok = np.zeros(n_s, dtype=np.uint64)
            for ops in compiled["by_d"][d_step]:
                kind0, p0, idx0 = ops[0]
                ok = tbl_map[kind0][p0][idx0].copy()
                for kind, p, idx_arr in ops[1:]:
                    ok &= tbl_map[kind][p][idx_arr]
                any_ok |= ok
            # Unpack n_s uint64 -> (n_s, 64) float32 -> (m, n_ds) exact scores via BLAS
            bits = np.unpackbits(any_ok.view(np.uint8), bitorder="little").reshape(n_s, 64)[:, :m]
            scores_mat = (bits.T.astype(np.float32) @ w_mat).round().astype(np.int64)
            for ds_i in range(n_ds):
                sc_col = scores_mat[:, ds_i]
                if int(sc_col.max()) >= best[ds_i][0]:
                    cands = np.nonzero(sc_col >= best[ds_i][0])[0]
                    for i_loc in cands:
                        sc_2w = int(sc_col[i_loc])
                        if sc_2w < best[ds_i][0]:
                            continue
                        g_idx = start + int(i_loc)
                        fs = uniq_list[g_idx]
                        sc_run = eval_exact_aligned3(fs, d_step, odd_runs_list[ds_i], 3)
                        sc_w6 = eval_exact_aligned3(fs, d_step, odd_words_list[ds_i], 6)
                        if (sc_2w, sc_run, sc_w6) > best[ds_i][:3]:
                            g, o, h = uniq_meta[g_idx]
                            best[ds_i] = (sc_2w, sc_run, sc_w6, g, o, d_step, h, fs)
    return best


def eval_rev3_on_even(sel, ds, n_ord_shuf=0, rng=None):
    if sel[3] is None:
        return 0, 0, 0, 0, 0, float("nan")
    _, _, _, g, o, d_step, h, fs = sel
    e2w = eval_factor3_counts(fs, d_step, ds["even_2w"])
    erun = eval_exact_aligned3(fs, d_step, ds["even_run"], 3)
    ew6 = eval_exact_aligned3(fs, d_step, ds["even_word"], 6)
    ew_fac = eval_factor3_counts(fs, d_step, ds["even_word"])
    if n_ord_shuf > 0 and ds.get("even_run_lists"):
        shufs = []
        for _ in range(n_ord_shuf):
            sh_c = Counter()
            for wl in ds["even_run_lists"]:
                c = list(wl)
                rng.shuffle(c)
                for a, b in zip(c, c[1:]):
                    sh_c[a + b] += 1
            shufs.append(eval_factor3_counts(fs, d_step, sh_c))
        gt_ord = sum(1 for x in shufs if e2w > x)
        return e2w, erun, ew6, ew_fac, gt_ord, float(np.mean(shufs))
    return e2w, erun, ew6, ew_fac, -1, float("nan")


def load_currier_b_samples(reading):
    odd_words, even_words = Counter(), Counter()
    odd_runs, even_runs = Counter(), Counter()
    odd_2w, even_2w = Counter(), Counter()
    even_run_lists = []
    for p in sources.pages(reading, language="B"):
        if p.name in ("f57v", "f66r"):
            continue
        m = re.match(r"f(\d+)", p.name)
        if not m:
            continue
        is_odd = (int(m.group(1)) % 2 == 1)
        w_cnt = odd_words if is_odd else even_words
        r_cnt = odd_runs if is_odd else even_runs
        p2_cnt = odd_2w if is_odd else even_2w
        for ln in p.lines():
            cur_words = []
            for w in ln:
                if w.uncertain or not w.written:
                    if cur_words:
                        r_cnt[tuple(u for tok in cur_words for u in tok)] += 1
                        for a, b in zip(cur_words, cur_words[1:]):
                            p2_cnt[a + b] += 1
                        if not is_odd and len(cur_words) >= 2:
                            even_run_lists.append(list(cur_words))
                        cur_words = []
                    continue
                txt = re.sub(r"c([ktpf])h", r"\1ch", w.written)
                units = tuple(SPLIT.findall(txt))
                w_cnt[units] += 1
                cur_words.append(units)
            if cur_words:
                r_cnt[tuple(u for tok in cur_words for u in tok)] += 1
                for a, b in zip(cur_words, cur_words[1:]):
                    p2_cnt[a + b] += 1
                if not is_odd and len(cur_words) >= 2:
                    even_run_lists.append(list(cur_words))
    return {
        "odd_word": odd_words, "even_word": even_words,
        "odd_run": odd_runs, "even_run": even_runs,
        "odd_2w": odd_2w, "even_2w": even_2w,
        "even_run_lists": even_run_lists,
    }


def build_planted_three_control(ring_geoms, dist_p3, M, pink, zlb):
    arm_rings = (1, 3, 1, 3)
    _, uniq_list, uniq_meta = find_rev3_unique_tables(ring_geoms, dist_p3, M, pink, arm_rings)
    assert uniq_meta, "No reversible 3-sign setting found on R1_R3_alt"
    g, o, h = uniq_meta[0]
    tables = build_rev3_table_dict(ring_geoms, M, pink, arm_rings, g, o, h)
    inv_tables = [{x: out_t for out_t, x in tbl.items()} for tbl in tables]
    rng = random.Random(det_seed("PLANT_THREE_REV"))
    plain = [rng.randrange(17) for _ in range(1000)]
    rt_ok = 0
    for start in range(4):
        for d_step in (1, -1):
            written = [s for j, x in enumerate(plain) for s in inv_tables[(start + d_step * j) % 4][x]]
            dec = [tables[(start + d_step * j) % 4][tuple(written[3 * j:3 * j + 3])] for j in range(len(plain))]
            rt_ok += int(dec == plain)
    assert rt_ok == 8, f"PLANT_THREE_REV RT failed: {rt_ok}/8"

    oov_lists = zlb["even_run_lists"]

    def gen_split(n_lines):
        w_cnt, r_cnt, p2_cnt = Counter(), Counter(), Counter()
        run_lists = []
        for _ in range(n_lines):
            if rng.random() < 0.70:
                p = rng.randrange(4)
                n_turns = rng.randint(4, 6)  # 12-18 signs
                seq = []
                for _ in range(n_turns):
                    seq.extend(inv_tables[p][rng.randrange(17)])
                    p = (p + 1) % 4
                seq_t = tuple(seq)
                wl = []
                pos = 0
                L = len(seq_t)
                while pos < L:
                    rem = L - pos
                    if rem <= 5:
                        wl.append(seq_t[pos:])
                        pos = L
                    else:
                        step_w = rng.randint(3, min(5, rem - 2))
                        wl.append(seq_t[pos:pos + step_w])
                        pos += step_w
                r_cnt[seq_t] += 1
                for tok in wl:
                    w_cnt[tok] += 1
                for a, b in zip(wl, wl[1:]):
                    p2_cnt[a + b] += 1
                if len(wl) >= 2:
                    run_lists.append(wl)
            else:
                wl = list(rng.choice(oov_lists))
                r_cnt[tuple(u for tok in wl for u in tok)] += 1
                for tok in wl:
                    w_cnt[tok] += 1
                for a, b in zip(wl, wl[1:]):
                    p2_cnt[a + b] += 1
                run_lists.append(wl)
        return w_cnt, r_cnt, p2_cnt, run_lists

    ow, orun, o2w, _ = gen_split(500)
    ew, erun, e2w, erlists = gen_split(500)
    return {
        "g": g, "o": o, "d": 1, "h": h, "rt": f"{rt_ok}x1000",
        "ds": {
            "odd_word": ow, "even_word": ew,
            "odd_run": orun, "even_run": erun,
            "odd_2w": o2w, "even_2w": e2w,
            "even_run_lists": erlists,
        },
    }


def write_tsv(path, rows):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


_G = {}


def _worker_partA_dealt(idx):
    dg = _G["dealt_geoms"][idx]
    M = _G["M"]
    pink = _G["pink"]
    res = {}
    for wk in ("p2", "p3", "p4", "to_end"):
        dm = {r: precompute_ring_distinct(dg[r], M, wk) for r in (1, 3, 4)}
        for cname, ar in CONFIGS_4P:
            res[(cname, wk)] = count_rev_4p(dm, pink, ar)
        for hname, r, ps in HALVES_2P:
            res[(hname, wk)] = count_rev_2p(dm[r], pink, ps)
    pf_m = {r: precompute_ring_pf_len(dg[r], M) for r in (1, 3)}
    res[("R1x4", "min_pf")] = min_pf_len_4p(pf_m, pink, (1, 1, 1, 1))
    res[("R3x4", "min_pf")] = min_pf_len_4p(pf_m, pink, (3, 3, 3, 3))
    c2_tot, c2_str, _ = ring_collision_attribution(dg[1], M, "p2")
    c3_tot, c3_str, _ = ring_collision_attribution(dg[1], M, "p3")
    return res, c2_tot, c2_str, c3_tot, c3_str


def _worker_partA_pert(idx):
    arms = _G["pert_arms"][idx]
    dm_all = _G["real_dist_all"]
    pf_m = _G["real_pf_map"]
    res = {}
    for wk in ("p2", "p3", "p4", "to_end"):
        dm = dm_all[wk]
        for cname, ar in CONFIGS_4P:
            res[(cname, wk)] = count_rev_4p(dm, arms, ar)
        for hname, r, ps in HALVES_2P:
            res[(hname, wk)] = count_rev_2p(dm[r], arms, ps)
    res[("R1x4", "min_pf")] = min_pf_len_4p(pf_m, arms, (1, 1, 1, 1))
    res[("R3x4", "min_pf")] = min_pf_len_4p(pf_m, arms, (3, 3, 3, 3))
    return res


def _worker_partB_null(args):
    kind, idx, arm_rings, is_plant = args
    if kind == "dealt":
        rg = _G["dealt_geoms"][idx]
        dp3 = _G["dealt_dist_p3"][idx]
        arms = _G["pink"]
    else:
        rg = _G["real_geoms"]
        dp3 = _G["real_dist_all"]["p3"]
        arms = _G["pert_arms"][idx]
    _, ulist, umeta = find_rev3_unique_tables(rg, dp3, _G["M"], arms, arm_rings)
    if is_plant:
        pds = _G["plant_ds"]
        (sel,) = score_rev3_tables_bitpacked(ulist, umeta, _G["plant_comp"], [pds["odd_run"]], [pds["odd_word"]])
        e2w, erun, _, _, _, _ = eval_rev3_on_even(sel, pds, 0)
        return e2w, erun
    else:
        sel_zl, sel_it = score_rev3_tables_bitpacked(
            ulist, umeta, _G["comp_pair"],
            [_G["zlb"]["odd_run"], _G["itb"]["odd_run"]],
            [_G["zlb"]["odd_word"], _G["itb"]["odd_word"]],
        )
        z_2w, z_run, _, _, z_gt_o, z_sh = eval_rev3_on_even(
            sel_zl, _G["zlb"],
            N_ORD_SHUF if (kind == "pert" and idx < 5 and arm_rings in ((1, 1, 1, 1), (1, 3, 1, 3))) else 0,
            random.Random(det_seed("PERT_ORD", idx, arm_rings)),
        )
        i_2w, i_run, _, _, _, _ = eval_rev3_on_even(sel_it, _G["itb"], 0)
        return z_2w, z_run, i_2w, i_run, z_gt_o, z_sh


def main():
    t0 = time.time()
    rings = angle.load()
    M = np.array(rings[2].middles, dtype=np.int64).reshape(4, 17)
    pink = tuple(int(m[0]) for t, m in zip(rings[2].texts, rings[2].middles) if t == "v")
    assert pink == (3297, 651, 1550, 2355)

    real_geoms = {r: build_ring_geom(rings[r]) for r in (1, 3, 4)}
    real_dist_all = {
        wk: {r: precompute_ring_distinct(real_geoms[r], M, wk) for r in (1, 3, 4)}
        for wk in ("p2", "p3", "p4", "to_end")
    }
    real_pf_map = {r: precompute_ring_pf_len(real_geoms[r], M) for r in (1, 3)}

    # Built-in I620 sanity checks (L=2 and L=3)
    s_l2 = {cname: count_rev_4p(real_dist_all["p2"], pink, ar) for cname, ar in CONFIGS_4P}
    s_l3 = {cname: count_rev_4p(real_dist_all["p3"], pink, ar) for cname, ar in CONFIGS_4P}
    print(f"[Sanity I620 L=2] {s_l2}", flush=True)
    print(f"[Sanity I620 L=3] {s_l3}", flush=True)
    assert s_l2 == {"R1x4": 5, "R3x4": 0, "R1_R3_alt": 1, "R1_R1_R3_R4": 0}
    assert s_l3 == {"R1x4": 4336, "R3x4": 62, "R1_R3_alt": 475, "R1_R1_R3_R4": 15}

    # Precompute 100x DEALT_MATCHED and 100x PERTURBED_CROSS
    rng_null = random.Random(det_seed("NULL_WHEELS_I622"))
    dealt_geoms_list = [{r: deal_matched_ring_geom(rings[r], rng_null) for r in (1, 3, 4)} for _ in range(N_NULL_A)]
    pert_arms_list = [tuple(sorted(rng_null.randrange(A) for _ in range(4))) for _ in range(N_NULL_A)]

    # Precompute R1_SWAP_OKAL ablation
    r1_swap_geom, swap_info = build_r1_swap_okal(rings[1])
    swap_dist = {wk: precompute_ring_distinct(r1_swap_geom, M, wk) for wk in ("p2", "p3", "p4", "to_end")}
    swap_pf = precompute_ring_pf_len(r1_swap_geom, M)
    print(f"[Ablation R1_SWAP_OKAL] {swap_info}", flush=True)

    # === PART A ===
    print("\n=== PART A: COPY-LENGTH REVERSIBILITY CURVE (100x DEALT & 100x PERT) ===", flush=True)
    _G.update({
        "M": M, "pink": pink, "real_geoms": real_geoms,
        "real_dist_all": real_dist_all, "real_pf_map": real_pf_map,
        "dealt_geoms": dealt_geoms_list, "pert_arms": pert_arms_list,
    })
    ctx = mp.get_context("fork")
    with ctx.Pool(N_WORKERS) as pool:
        dealt_A_raw = pool.map(_worker_partA_dealt, range(N_NULL_A))
        pert_A_list = pool.map(_worker_partA_pert, range(N_NULL_A))

    dealt_A_list = [x[0] for x in dealt_A_raw]
    dealt_c2_tots = [x[1] for x in dealt_A_raw]
    dealt_c2_strs = [x[2] for x in dealt_A_raw]
    dealt_c3_tots = [x[3] for x in dealt_A_raw]
    dealt_c3_strs = [x[4] for x in dealt_A_raw]

    curve_rows = []
    for cname, ar in CONFIGS_4P:
        for wk in ("p2", "p3", "p4", "to_end"):
            rv = count_rev_4p(real_dist_all[wk], pink, ar)
            dv = [d[(cname, wk)] for d in dealt_A_list]
            pv = [d[(cname, wk)] for d in pert_A_list]
            d_gt = sum(1 for x in dv if x > rv)
            d_eq = sum(1 for x in dv if x == rv)
            p_gt = sum(1 for x in pv if x > rv)
            swap_v = ""
            if cname == "R1x4":
                swap_v = str(count_rev_4p({1: swap_dist[wk]}, pink, (1, 1, 1, 1)))
            curve_rows.append({
                "config": cname, "copy_mode": wk, "real": rv, "r1_swap_okal": swap_v,
                "dealt_gt_real": f"{d_gt}/{N_NULL_A}", "dealt_eq_real": d_eq,
                "dealt_mean": f"{np.mean(dv):.1f}", "dealt_med": f"{np.median(dv):.1f}",
                "dealt_range": f"{min(dv)}-{max(dv)}",
                "pert_gt_real": f"{p_gt}/{N_NULL_A}", "pert_mean": f"{np.mean(pv):.1f}",
            })
            print(
                f"  {cname:12s} {wk:6s} | real={rv:5d} (swap={swap_v:>5s}) | dealt>real={d_gt:3d}/100 (eq={d_eq:2d}, m={np.mean(dv):7.1f}, med={np.median(dv):7.1f}, {min(dv)}-{max(dv)}) "
                f"| pert>real={p_gt:3d}/100 (m={np.mean(pv):7.1f})",
                flush=True,
            )
    for hname, r, ps in HALVES_2P:
        for wk in ("p2", "p3", "p4", "to_end"):
            rv = count_rev_2p(real_dist_all[wk][r], pink, ps)
            dv = [d[(hname, wk)] for d in dealt_A_list]
            pv = [d[(hname, wk)] for d in pert_A_list]
            d_gt = sum(1 for x in dv if x > rv)
            d_eq = sum(1 for x in dv if x == rv)
            p_gt = sum(1 for x in pv if x > rv)
            swap_v = str(count_rev_2p(swap_dist[wk], pink, ps)) if r == 1 else ""
            curve_rows.append({
                "config": hname, "copy_mode": wk, "real": rv, "r1_swap_okal": swap_v,
                "dealt_gt_real": f"{d_gt}/{N_NULL_A}", "dealt_eq_real": d_eq,
                "dealt_mean": f"{np.mean(dv):.1f}", "dealt_med": f"{np.median(dv):.1f}",
                "dealt_range": f"{min(dv)}-{max(dv)}",
                "pert_gt_real": f"{p_gt}/{N_NULL_A}", "pert_mean": f"{np.mean(pv):.1f}",
            })
            print(
                f"  {hname:12s} {wk:6s} | real={rv:5d} (swap={swap_v:>5s}) | dealt>real={d_gt:3d}/100 (m={np.mean(dv):7.1f}, med={np.median(dv):7.1f}) "
                f"| pert>real={p_gt:3d}/100 (m={np.mean(pv):7.1f})",
                flush=True,
            )

    # Prefix-free minimum disambiguating length
    for cname, ar in (("R1x4", (1, 1, 1, 1)), ("R3x4", (3, 3, 3, 3))):
        rv = min_pf_len_4p(real_pf_map, pink, ar)
        dv = [d[(cname, "min_pf")] for d in dealt_A_list if not np.isnan(d[(cname, "min_pf")])]
        pv = [d[(cname, "min_pf")] for d in pert_A_list if not np.isnan(d[(cname, "min_pf")])]
        swap_v = f"{min_pf_len_4p({1: swap_pf}, pink, (1,1,1,1)):.3f}" if cname == "R1x4" else ""
        # Lower min_pf_len is better (shorter piece needed); count how many dealt are BETTER (< real)
        d_lt = sum(1 for x in dv if x < rv)
        p_lt = sum(1 for x in pv if x < rv)
        curve_rows.append({
            "config": cname, "copy_mode": "min_pf_len", "real": f"{rv:.3f}", "r1_swap_okal": swap_v,
            "dealt_gt_real": f"shorter:{d_lt}/{len(dv)}", "dealt_eq_real": 0,
            "dealt_mean": f"{np.mean(dv):.3f}", "dealt_med": f"{np.median(dv):.3f}",
            "dealt_range": f"{min(dv):.3f}-{max(dv):.3f}",
            "pert_gt_real": f"shorter:{p_lt}/{len(pv)}", "pert_mean": f"{np.mean(pv):.3f}",
        })
        print(
            f"  {cname:12s} min_pf | real={rv:.3f} (swap={swap_v:>5s}) | dealt shorter={d_lt}/{len(dv)} (m={np.mean(dv):.3f}, med={np.median(dv):.3f}) "
            f"| pert shorter={p_lt}/{len(pv)} (m={np.mean(pv):.3f})",
            flush=True,
        )
    write_tsv(os.path.join(OUT_DIR, "copy_length_curve.tsv"), curve_rows)

    # Ring-1 collision attribution (L=2 and L=3)
    print("\n=== PART A2: RING-1 COLLISION ATTRIBUTION (REAL vs 100x DEALT_MATCHED) ===", flush=True)
    r1_c2_tot, r1_c2_str, r1_c2_kinds = ring_collision_attribution(real_geoms[1], M, "p2")
    r1_c3_tot, r1_c3_str, r1_c3_kinds = ring_collision_attribution(real_geoms[1], M, "p3")
    sw_c2_tot, _, _ = ring_collision_attribution(r1_swap_geom, M, "p2")
    sw_c3_tot, _, _ = ring_collision_attribution(r1_swap_geom, M, "p3")
    print(
        f"  R1 L=2 total colliding pairs: real={r1_c2_tot} (swap_okal={sw_c2_tot}) vs dealt mean={np.mean(dealt_c2_tots):.1f} "
        f"(dealt<real={sum(1 for x in dealt_c2_tots if x < r1_c2_tot)}/100) | kinds={dict(r1_c2_kinds)}",
        flush=True,
    )
    print(
        f"  R1 L=3 total colliding pairs: real={r1_c3_tot} (swap_okal={sw_c3_tot}) vs dealt mean={np.mean(dealt_c3_tots):.1f} "
        f"(dealt<real={sum(1 for x in dealt_c3_tots if x < r1_c3_tot)}/100) | kinds={dict(r1_c3_kinds)}",
        flush=True,
    )
    coll_rows = []
    for width_lbl, real_d, dealt_ds in (("L2", r1_c2_str, dealt_c2_strs), ("L3", r1_c3_str, dealt_c3_strs)):
        all_keys = set(real_d.keys())
        for dd in dealt_ds:
            all_keys.update(dd.keys())
        scored = []
        for s in all_keys:
            rv = real_d.get(s, 0)
            dv = [dd.get(s, 0) for dd in dealt_ds]
            dm = float(np.mean(dv))
            scored.append((rv - dm, rv, dm, sum(1 for x in dv if x < rv), s))
        scored.sort(reverse=True)
        print(f"  Top 12 excess colliding strings on R1 ({width_lbl}):", flush=True)
        for ex, rv, dm, lt, s in scored[:12]:
            print(f"    {s:6s}: real={rv:5d} vs dealt_mean={dm:6.1f} (excess={ex:+7.1f}, dealt<real={lt:3d}/100)", flush=True)
        for ex, rv, dm, lt, s in scored[:25]:
            coll_rows.append({
                "width": width_lbl, "piece": s, "real_pairs": rv,
                "dealt_mean": f"{dm:.1f}", "excess": f"{ex:+.1f}", "dealt_lt_real": f"{lt}/{N_NULL_A}",
            })
    write_tsv(os.path.join(OUT_DIR, "r1_collision_pairs.tsv"), coll_rows)

    # === PART B: 3-SIGN REVERSIBLE CURRIER B EVALUATION ===
    print("\n=== PART B: 3-SIGN REVERSIBLE POINTER-TURN ON CURRIER B (50x DEALT & 50x PERT) ===", flush=True)
    zlb = load_currier_b_samples("zl")
    itb = load_currier_b_samples("it")
    comp_pair = compile_3sign_seqs_multi([zlb["odd_2w"], itb["odd_2w"]])

    # Verify bitpacked L=3 scorer == unfactored reference on 500 ZL 2-word pairs across 70 tables (2 chunks)
    test_s = dict(list(zlb["even_2w"].items())[:500])
    comp_t = compile_3sign_seqs_multi([test_s])
    _, u_t, m_t = find_rev3_unique_tables(real_geoms, real_dist_all["p3"], M, pink, (1, 3, 1, 3))
    (res_v,) = score_rev3_tables_bitpacked(u_t[:70], m_t[:70], comp_t, [{}], [{}])
    best_ref = max(
        sum(c for sq, c in test_s.items() if factor_admissible_three_ref(fs, d_s, sq))
        for fs in u_t[:70] for d_s in (1, -1)
    )
    assert res_v[0] == best_ref, f"L=3 bitpacked scorer mismatch: {res_v[0]} != {best_ref}"
    print(f"[Sanity L=3 Bitpacked Scorer] 100% exact match with reference on 500 pairs x 70 tables (best={best_ref}).", flush=True)

    dealt_dist_p3_list = [{r: precompute_ring_distinct(dealt_geoms_list[i][r], M, "p3") for r in (1, 3, 4)} for i in range(N_NULL_B)]
    plant3 = build_planted_three_control(real_geoms, real_dist_all["p3"], M, pink, zlb)
    plant_comp = compile_3sign_seqs_multi([plant3["ds"]["odd_2w"]])
    print(
        f"[Control Setup] PLANT_THREE_REV: R1_R3_alt {plant3['g']}/{plant3['o']}/d={plant3['d']}/h={plant3['h']/10:.1f} deg, RT={plant3['rt']}",
        flush=True,
    )

    _G.update({
        "dealt_dist_p3": dealt_dist_p3_list,
        "comp_pair": comp_pair,
        "zlb": zlb, "itb": itb,
        "plant_ds": plant3["ds"], "plant_comp": plant_comp,
    })

    rng_ord = random.Random(det_seed("ORD_SHUF_I622"))
    b_rows = []
    core_units = {w: tuple(SPLIT.findall(w)) for w in CORE_WORDS}

    with ctx.Pool(N_WORKERS) as pool:
        for cname, ar in CONFIGS_4P:
            t_c = time.time()
            n_raw, ulist, umeta = find_rev3_unique_tables(real_geoms, real_dist_all["p3"], M, pink, ar)
            sel_zl, sel_it = score_rev3_tables_bitpacked(
                ulist, umeta, comp_pair, [zlb["odd_run"], itb["odd_run"]], [zlb["odd_word"], itb["odd_word"]],
            )
            z_2w, z_run, z_w6, z_wf, z_gt_o, z_sh = eval_rev3_on_even(sel_zl, zlb, N_ORD_SHUF, rng_ord)
            i_2w, i_run, i_w6, i_wf, i_gt_o, i_sh = eval_rev3_on_even(sel_it, itb, N_ORD_SHUF, rng_ord)

            core_hits = [w for w, u in core_units.items() if sel_zl[7] is not None and factor_admissible_three_ref(sel_zl[7], sel_zl[5], u)]

            d_res = pool.map(_worker_partB_null, [("dealt", i, ar, False) for i in range(N_NULL_B)])
            p_res = pool.map(_worker_partB_null, [("pert", i, ar, False) for i in range(N_NULL_B)])
            d_z2w = [x[0] for x in d_res]
            d_i2w = [x[2] for x in d_res]
            p_z2w = [x[0] for x in p_res]
            p_i2w = [x[2] for x in p_res]

            pert_ord_str = ""
            if ar in ((1, 1, 1, 1), (1, 3, 1, 3)):
                spot = [(p_res[i][0], p_res[i][5], p_res[i][4]) for i in range(5)]
                pert_ord_str = "; ".join(f"{ev}/{sh:.0f}({gt}/20)" for ev, sh, gt in spot)

            def fsel(s):
                return "none" if s[3] is None else f"{s[3]}/{s[4]}/d={s[5]}/h={s[6]/10:.1f}"

            row = {
                "config": cname, "arm_rings": ",".join(map(str, ar)),
                "n_rev3": n_raw, "n_rev3_uniq": len(ulist),
                "zl_sel": fsel(sel_zl),
                "zl_even_2w": z_2w, "zl_even_2w_pct": f"{100 * z_2w / zlb['even_2w'].total():.2f}",
                "zl_ord_shuf_mean": f"{z_sh:.1f}" if not np.isnan(z_sh) else "",
                "zl_gt_ord": f"{z_gt_o}/{N_ORD_SHUF}",
                "zl_even_run": z_run, "zl_even_w6": z_w6, "zl_even_w_fac": z_wf,
                "dealt_zl_2w_mean": f"{np.mean(d_z2w):.1f}",
                "gt_dealt_zl_2w": f"{sum(1 for x in d_z2w if z_2w > x)}/{N_NULL_B}",
                "pert_zl_2w_mean": f"{np.mean(p_z2w):.1f}",
                "gt_pert_zl_2w": f"{sum(1 for x in p_z2w if z_2w > x)}/{N_NULL_B}",
                "it_sel": fsel(sel_it),
                "it_even_2w": i_2w, "it_ord_shuf_mean": f"{i_sh:.1f}" if not np.isnan(i_sh) else "",
                "it_gt_ord": f"{i_gt_o}/{N_ORD_SHUF}",
                "it_even_run": i_run,
                "gt_dealt_it_2w": f"{sum(1 for x in d_i2w if i_2w > x)}/{N_NULL_B}",
                "gt_pert_it_2w": f"{sum(1 for x in p_i2w if i_2w > x)}/{N_NULL_B}",
                "core_admit_zl_sel": ",".join(core_hits),
                "pert_spot5_ord": pert_ord_str,
            }
            b_rows.append(row)
            print(
                f"  {cname:12s} ({time.time() - t_c:4.1f}s) | rev3={n_raw:4d} (u={len(ulist):4d}) "
                f"| ZL 2w={z_2w:4d} ({row['zl_even_2w_pct']}%, ord {z_gt_o}/20 vs {row['zl_ord_shuf_mean']}, run={z_run}, w_fac={z_wf}) "
                f"dealt={row['gt_dealt_zl_2w']}({row['dealt_zl_2w_mean']}) pert={row['gt_pert_zl_2w']}({row['pert_zl_2w_mean']}) "
                f"| IT 2w={i_2w:4d} ord={i_gt_o}/20 dealt={row['gt_dealt_it_2w']} pert={row['gt_pert_it_2w']}",
                flush=True,
            )
            if pert_ord_str:
                print(f"    spot-5 PERT ord ({cname}): {pert_ord_str}", flush=True)

        # Positive control PLANT_THREE_REV
        t_p = time.time()
        pds = plant3["ds"]
        _, ulist_p, umeta_p = find_rev3_unique_tables(real_geoms, real_dist_all["p3"], M, pink, (1, 3, 1, 3))
        p_sel = score_rev3_tables_bitpacked(ulist_p, umeta_p, plant_comp, [pds["odd_run"]], [pds["odd_word"]])[0]
        p_2w, p_run, p_w6, p_wf, p_gt_o, p_sh = eval_rev3_on_even(p_sel, pds, N_ORD_SHUF, rng_ord)
        pd_res = pool.map(_worker_partB_null, [("dealt", i, (1, 3, 1, 3), True) for i in range(N_NULL_B)])
        pp_res = pool.map(_worker_partB_null, [("pert", i, (1, 3, 1, 3), True) for i in range(N_NULL_B)])
        pd_2w = [x[0] for x in pd_res]
        pd_run = [x[1] for x in pd_res]
        pp_2w = [x[0] for x in pp_res]
        pp_run = [x[1] for x in pp_res]
        b_rows.append({
            "config": f"PLANT_THREE_REV(RT={plant3['rt']})", "arm_rings": "1,3,1,3",
            "n_rev3": len(ulist_p), "n_rev3_uniq": len(ulist_p),
            "zl_sel": f"{p_sel[3]}/{p_sel[4]}/d={p_sel[5]}/h={p_sel[6]/10:.1f}",
            "zl_even_2w": p_2w, "zl_even_2w_pct": f"{100 * p_2w / pds['even_2w'].total():.2f}",
            "zl_ord_shuf_mean": f"{p_sh:.1f}", "zl_gt_ord": f"{p_gt_o}/{N_ORD_SHUF}",
            "zl_even_run": p_run, "zl_even_w6": p_w6, "zl_even_w_fac": p_wf,
            "dealt_zl_2w_mean": f"{np.mean(pd_2w):.1f}",
            "gt_dealt_zl_2w": f"{sum(1 for x in pd_2w if p_2w > x)}/{N_NULL_B}",
            "pert_zl_2w_mean": f"{np.mean(pp_2w):.1f}",
            "gt_pert_zl_2w": f"{sum(1 for x in pp_2w if p_2w > x)}/{N_NULL_B}",
            "it_sel": f"dealt_run={sum(1 for x in pd_run if p_run > x)}/{N_NULL_B}(m={np.mean(pd_run):.1f})",
            "it_even_2w": p_2w,
            "it_ord_shuf_mean": f"pert_run={sum(1 for x in pp_run if p_run > x)}/{N_NULL_B}(m={np.mean(pp_run):.1f})",
            "it_gt_ord": f"{p_gt_o}/{N_ORD_SHUF}", "it_even_run": p_run,
            "gt_dealt_it_2w": f"{sum(1 for x in pd_2w if p_2w > x)}/{N_NULL_B}",
            "gt_pert_it_2w": f"{sum(1 for x in pp_2w if p_2w > x)}/{N_NULL_B}",
            "core_admit_zl_sel": "", "pert_spot5_ord": "",
        })
        print(
            f"  PLANT_THREE ({time.time() - t_p:4.1f}s) | rec={p_sel[3]}/{p_sel[4]}/d={p_sel[5]}/h={p_sel[6]/10:.1f} "
            f"| 2w={p_2w}/{pds['even_2w'].total()} ({100*p_2w/pds['even_2w'].total():.1f}%, ord {p_gt_o}/20 vs {p_sh:.1f}) "
            f"dealt={sum(1 for x in pd_2w if p_2w > x)}/{N_NULL_B}({np.mean(pd_2w):.1f}) pert={sum(1 for x in pp_2w if p_2w > x)}/{N_NULL_B}({np.mean(pp_2w):.1f}) "
            f"| run={p_run}/500 dealt={sum(1 for x in pd_run if p_run > x)}/{N_NULL_B} pert={sum(1 for x in pp_run if p_run > x)}/{N_NULL_B}",
            flush=True,
        )

    write_tsv(os.path.join(OUT_DIR, "three_sign_currier_b.tsv"), b_rows)
    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
