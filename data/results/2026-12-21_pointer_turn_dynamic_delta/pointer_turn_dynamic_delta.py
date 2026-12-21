"""
Dynamic two-disc (12|34) relative rotation (Delta changed per folio, per paragraph,
and per line) in reversible pink-pointer reading on physical f57v (I625).

Follows pre-registered plan.md (commit 7e4a9fc6) with zero parameter deviations.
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
N_NULL = 50
N_SHUF = 20
N_WORKERS = 6

CONFIGS = [
    ("R1_R3_alt", (0, 2), (1, 3)),
    ("R1_R3_pair", (0, 1), (2, 3)),
]
SCHEDULES = [(g, o) for g in ("fixed", "follow") for o in range(4)]


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def build_ring_geom_from_items(items_signs, middles_items):
    signs = tuple(s for w in items_signs for s in w)
    mid = np.array([v for m in middles_items for v in m], dtype=np.int64)
    near = np.argmin(np.abs((CELLS[:, None] - mid + A // 2) % A - A // 2), axis=1).astype(np.int32)
    N = len(signs)
    p2 = [tuple(signs[(j + t) % N] for t in range(2)) for j in range(N)]
    p3 = [tuple(signs[(j + t) % N] for t in range(3)) for j in range(N)]
    return {"signs": signs, "mid": mid, "near": near, "N": N, "p2": p2, "p3": p3}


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


def precompute_ring_contacts_and_dist(geom, M):
    rel = (CELLS[:, None, None] - M[None, :, :]) % A
    contacts = geom["near"][rel]  # (3600, 4, 17)
    dist = {}
    for L, wk in ((2, "p2"), (3, "p3")):
        pieces = geom[wk]
        umap = {}
        ids = np.empty(geom["N"], dtype=np.int32)
        for j, tup in enumerate(pieces):
            ids[j] = umap.setdefault(tup, len(umap))
        out = np.empty((4, A), dtype=np.int32)
        for k in range(4):
            arr = np.sort(ids[contacts[:, k, :]], axis=1)
            out[k] = 1 + np.count_nonzero(np.diff(arr, axis=1), axis=1)
        dist[L] = out
    return contacts, dist


def extract_half_tables_by_sched(geom, contacts, dist_L, arms, ptrs, L):
    """
    For each schedule idx s_i in 0..7, extract unique reversible 2-pointer half-tables.
    Returns:
      total_n_rev: int
      by_sched: list of 8 dicts:
        {
          "sched": (g, o),
          "n_rev": int,
          "tables": list of (sorted_tuple_a, sorted_tuple_b),
          "reps": list of h (int),
          "ordered": list of (ordered_tuple_a, ordered_tuple_b) [only needed for plant; kept lightweight or on demand]
        }
    """
    pA, pB = ptrs
    pieces = geom["p2"] if L == 2 else geom["p3"]
    by_sched = []
    tot = 0
    for g, o in SCHEDULES:
        kA = (o + (pA if g == "follow" else 0)) % 4
        kB = (o + (pB if g == "follow" else 0)) % 4
        ok = (np.roll(dist_L[kA], -arms[pA]) == 17) & (np.roll(dist_L[kB], -arms[pB]) == 17)
        hs = np.flatnonzero(ok)
        tot += len(hs)
        seen = {}
        tabs = []
        reps = []
        for h in hs.tolist():
            hA = (h + arms[pA]) % A
            hB = (h + arms[pB]) % A
            rowA = tuple(pieces[int(j)] for j in contacts[hA, kA])
            rowB = tuple(pieces[int(j)] for j in contacts[hB, kB])
            key = (tuple(sorted(rowA)), tuple(sorted(rowB)))
            if key not in seen:
                seen[key] = len(tabs)
                tabs.append(key)
                reps.append(h)
        by_sched.append({"sched": (g, o), "n_rev": len(hs), "tables": tabs, "reps": reps})
    return tot, by_sched


def get_ordered_half_table(geom, contacts, arms, ptrs, L, g, o, h):
    pA, pB = ptrs
    pieces = geom["p2"] if L == 2 else geom["p3"]
    kA = (o + (pA if g == "follow" else 0)) % 4
    kB = (o + (pB if g == "follow" else 0)) % 4
    hA = (h + arms[pA]) % A
    hB = (h + arms[pB]) % A
    rowA = tuple(pieces[int(j)] for j in contacts[hA, kA])
    rowB = tuple(pieces[int(j)] for j in contacts[hB, kB])
    return rowA, rowB


def tok_word(w):
    return tuple(SPLIT.findall(re.sub(r"c([ktpf])h", r"\1ch", w)))


def load_currier_b_structured(tr_name):
    """
    Returns odd_folios, even_folios where each folio is:
      {"name": p.name, "runs": list of word-lists, "paragraphs": list of list of word-lists}
    Every clean run matches I620-I624 identically (splits at uncertain/empty words).
    """
    odd_folios = []
    even_folios = []
    for p in sources.pages(tr_name, language="B"):
        if p.name in ("f57v", "f66r"):
            continue
        m = re.match(r"f(\d+)", p.name)
        if not m:
            continue
        is_odd = (int(m.group(1)) % 2 == 1)
        f_runs = []
        f_paras = []
        for para in p.paragraphs:
            p_runs = []
            for ln in para:
                cur = []
                for w in ln:
                    if w.uncertain or not w.written:
                        if cur:
                            p_runs.append(cur)
                            f_runs.append(cur)
                            cur = []
                        continue
                    t = tok_word(w.written)
                    if t:
                        cur.append(t)
                if cur:
                    p_runs.append(cur)
                    f_runs.append(cur)
            if p_runs:
                f_paras.append(p_runs)
        if f_runs:
            rec = {"name": p.name, "runs": f_runs, "paragraphs": f_paras}
            if is_odd:
                odd_folios.append(rec)
            else:
                even_folios.append(rec)
    return odd_folios, even_folios


def runs_to_pairs_concat(runs):
    ps = []
    for r in runs:
        for i in range(len(r) - 1):
            ps.append(r[i] + r[i + 1])
    return ps


def run_to_concat(r):
    return tuple(u for w in r for u in w)


def seq_blocks_by_ptr(seq, L, d):
    """
    For a token tuple `seq` with len(seq) % L == 0 and direction d in {+1, -1}:
    returns tuple of 4 entries (one per p0 in 0..3), where entry p0 is a tuple of 4 frozensets:
    req[p] = unique L-tuples required at pointer p.
    """
    m = len(seq) // L
    blocks = [seq[i * L : (i + 1) * L] for i in range(m)]
    out = []
    for p0 in range(4):
        req = [set(), set(), set(), set()]
        p = p0
        for b in blocks:
            req[p].add(b)
            p = (p + d) % 4
        out.append(tuple(frozenset(s) for s in req))
    return tuple(out)


def build_seq_reqs(unique_seqs, L):
    """
    Precompute reqs[d][seq_id][p0][ptr] = frozenset of L-tuples.
    """
    return {d: [seq_blocks_by_ptr(s, L, d) for s in unique_seqs] for d in (1, -1)}


def eval_half_tables_4bit(tables, reqs_d, ptrs):
    """
    For `tables` (list of (setA, setB)) and `reqs_d` (list of length n_seq of 4x4 frozensets):
    returns uint8 array of shape (len(tables), n_seq) where bit p0 (0..3) is 1 iff
    table satisfies reqs_d[seq_id][p0][ptrs[0]] <= setA and reqs_d[seq_id][p0][ptrs[1]] <= setB.
    Uses 64-table uint64 bitpacking for speed.
    """
    n_t = len(tables)
    n_s = len(reqs_d)
    pA, pB = ptrs
    out = np.zeros((n_t, n_s), dtype=np.uint8)
    if n_t == 0 or n_s == 0:
        return out

    for b0 in range(0, n_t, 64):
        chunk = tables[b0 : b0 + 64]
        B = len(chunk)
        full_mask = (1 << B) - 1
        mA = defaultdict(int)
        mB = defaultdict(int)
        for bi, (sA, sB) in enumerate(chunk):
            bit = 1 << bi
            for pc in sA:
                mA[pc] |= bit
            for pc in sB:
                mB[pc] |= bit

        # Collect 4 masks per seq -> unpack into uint8 (B, n_s)
        for p0 in range(4):
            bit_val = np.uint8(1 << p0)
            masks = np.zeros(n_s, dtype=np.uint64)
            for si, r_s in enumerate(reqs_d):
                r4 = r_s[p0]
                m = full_mask
                for pc in r4[pA]:
                    m &= mA.get(pc, 0)
                    if m == 0:
                        break
                if m:
                    for pc in r4[pB]:
                        m &= mB.get(pc, 0)
                        if m == 0:
                            break
                masks[si] = m
            # Unpack bits into (n_s, B) -> transpose (B, n_s)
            bv = masks.view(np.uint8).reshape(n_s, 8)
            bits = np.unpackbits(bv, axis=1, bitorder="little")[:, :B].T  # (B, n_s)
            out[b0 : b0 + B] |= bits * bit_val
    return out


def eval_any_in_4bit(in_tables, reqs_d, in_ptrs):
    """
    Returns uint8 array of shape (n_seq,) where bit p0 (0..3) is 1 iff
    AT LEAST ONE table in `in_tables` satisfies reqs_d[seq_id][p0] on `in_ptrs`.
    Exact algebraic collapse of inner disc for per-line dynamic Delta!
    """
    n_s = len(reqs_d)
    if not in_tables or n_s == 0:
        return np.zeros(n_s, dtype=np.uint8)
    pA, pB = in_ptrs
    any_bits = np.zeros(n_s, dtype=np.uint8)
    for b0 in range(0, len(in_tables), 64):
        chunk = in_tables[b0 : b0 + 64]
        B = len(chunk)
        full_mask = (1 << B) - 1
        mA = defaultdict(int)
        mB = defaultdict(int)
        for bi, (sA, sB) in enumerate(chunk):
            bit = 1 << bi
            for pc in sA:
                mA[pc] |= bit
            for pc in sB:
                mB[pc] |= bit
        for p0 in range(4):
            bv = np.uint8(1 << p0)
            for si, r_s in enumerate(reqs_d):
                if any_bits[si] & bv:
                    continue
                r4 = r_s[p0]
                m = full_mask
                for pc in r4[pA]:
                    m &= mA.get(pc, 0)
                    if m == 0:
                        break
                if m:
                    for pc in r4[pB]:
                        m &= mB.get(pc, 0)
                        if m == 0:
                            break
                if m:
                    any_bits[si] |= bv
    return any_bits


def _unpack64_dot(masks_u64, mat_f32, n_bits):
    bv = np.ascontiguousarray(masks_u64).view(np.uint8).reshape(len(masks_u64), 8)
    bits = np.unpackbits(bv, axis=1, bitorder="little")[:, :n_bits]
    return np.rint(bits.T.astype(np.float32) @ mat_f32).astype(np.int64)


def score_out_against_any_in(out_tables, reqs_d, out_ptrs, any_in_bits, w_mat):
    """
    Exact 64-table bitpacked scorer for per-line dynamic Delta:
    counts sum of w_mat[si, col] over seqs where exists p0: (any_in_bits[si] & (1<<p0)) AND out_ok(si, p0).
    Returns int64 array of shape (len(out_tables), w_mat.shape[1]).
    """
    n_t = len(out_tables)
    n_s = len(reqs_d)
    n_c = w_mat.shape[1]
    res = np.zeros((n_t, n_c), dtype=np.int64)
    if n_t == 0 or n_s == 0:
        return res

    # Only evaluate seqs where any_in_bits != 0! Huge speedup!
    active_idx = np.flatnonzero(any_in_bits)
    if len(active_idx) == 0:
        return res
    sub_reqs = [reqs_d[int(i)] for i in active_idx]
    sub_in = any_in_bits[active_idx]
    sub_w = w_mat[active_idx]
    n_a = len(active_idx)
    pA, pB = out_ptrs

    for b0 in range(0, n_t, 64):
        chunk = out_tables[b0 : b0 + 64]
        B = len(chunk)
        full_mask = (1 << B) - 1
        mA = defaultdict(int)
        mB = defaultdict(int)
        for bi, (sA, sB) in enumerate(chunk):
            bit = 1 << bi
            for pc in sA:
                mA[pc] |= bit
            for pc in sB:
                mB[pc] |= bit
        tot_masks = np.zeros(n_a, dtype=np.uint64)
        for si in range(n_a):
            ib = int(sub_in[si])
            r_s = sub_reqs[si]
            tm = 0
            for p0 in range(4):
                if not (ib & (1 << p0)):
                    continue
                r4 = r_s[p0]
                m = full_mask & (~tm)
                if m == 0:
                    break
                for pc in r4[pA]:
                    m &= mA.get(pc, 0)
                    if m == 0:
                        break
                if m:
                    for pc in r4[pB]:
                        m &= mB.get(pc, 0)
                        if m == 0:
                            break
                tm |= m
            tot_masks[si] = tm
        res[b0 : b0 + B] = _unpack64_dot(tot_masks, sub_w, B)
    return res


def build_unit_bundle(zl_odd_f, zl_even_f, it_odd_f, it_even_f, unit_kind="folio"):
    """
    Build within-unit A/B split pair indices (len % 2 == 0) for Part 1 (L = 2).
    unit_kind: 'folio' or 'paragraph' (paragraphs with >= 2 clean runs).
    """
    pair_to_id = {}
    id_to_pair = []

    def pid(p):
        idx = pair_to_id.get(p)
        if idx is None:
            idx = len(id_to_pair)
            pair_to_id[p] = idx
            id_to_pair.append(p)
        return idx

    def extract_units(folios):
        units = []
        for f in folios:
            if unit_kind == "folio":
                u_lists = [f["runs"]] if len(f["runs"]) >= 2 else []
            else:
                u_lists = [pr for pr in f["paragraphs"] if len(pr) >= 2]
            for run_list in u_lists:
                runs_A = run_list[0::2]
                runs_B = run_list[1::2]
                cA = Counter(pid(p) for p in runs_to_pairs_concat(runs_A) if len(p) % 2 == 0)
                cB = Counter(pid(p) for p in runs_to_pairs_concat(runs_B) if len(p) % 2 == 0)
                # Total pairs in B (including odd-length for reporting %)
                tot_B_all = len(runs_to_pairs_concat(runs_B))
                a_ids = np.array(list(cA.keys()), dtype=np.int32)
                a_w = np.array(list(cA.values()), dtype=np.int64)
                b_ids = np.array(list(cB.keys()), dtype=np.int32)
                b_w = np.array(list(cB.values()), dtype=np.int64)
                units.append((a_ids, a_w, b_ids, b_w, tot_B_all))
        return units

    zl_ou = extract_units(zl_odd_f)
    zl_eu = extract_units(zl_even_f)
    it_ou = extract_units(it_odd_f)
    it_eu = extract_units(it_even_f)
    reqs = build_seq_reqs(id_to_pair, 2)
    return {
        "id_to_pair": id_to_pair,
        "reqs": reqs,
        "zl_odd": zl_ou,
        "zl_even": zl_eu,
        "it_odd": it_ou,
        "it_even": it_eu,
        "zl_even_B_total": sum(u[4] for u in zl_eu),
        "it_even_B_total": sum(u[4] for u in it_eu),
    }


def eval_part1_for_wheel(out_by_sched, in_by_sched, out_ptrs, in_ptrs, ubundle, do_shuf=False, seed_prefix=""):
    """
    For one wheel (real or null), globally select best (sched_i, out_idx, d) on odd units
    maximizing sum_{u in odd} score_B(u | Delta_u*(A)), then evaluate on even units (ZL and IT).
    """
    reqs = ubundle["reqs"]
    best = {"zl": (-1, None), "it": (-1, None)}
    cached_even = {}

    for s_i in range(8):
        otabs = out_by_sched[s_i]["tables"]
        itabs = in_by_sched[s_i]["tables"]
        if not otabs or not itabs:
            continue
        n_out = len(otabs)
        n_in = len(itabs)
        for d in (1, -1):
            O_mat = eval_half_tables_4bit(otabs, reqs[d], out_ptrs)  # (n_out, n_pair)
            I_mat = eval_half_tables_4bit(itabs, reqs[d], in_ptrs)  # (n_in, n_pair)

            for corpus, o_units, e_units in (
                ("zl", ubundle["zl_odd"], ubundle["zl_even"]),
                ("it", ubundle["it_odd"], ubundle["it_even"]),
            ):
                tot_odd_B = np.zeros(n_out, dtype=np.int64)
                for a_ids, a_w, b_ids, b_w, _ in o_units:
                    if len(b_ids) == 0:
                        continue
                    if len(a_ids) == 0:
                        best_hin = np.zeros(n_out, dtype=np.int32)
                    else:
                        OA = O_mat[:, a_ids]  # (n_out, mA)
                        IA = I_mat[:, a_ids]  # (n_in, mA)
                        best_sc = np.full(n_out, -1, dtype=np.int64)
                        best_hin = np.zeros(n_out, dtype=np.int32)
                        for hi in range(n_in):
                            sc = ((OA & IA[hi]) != 0) @ a_w
                            better = sc > best_sc
                            if np.any(better):
                                best_sc[better] = sc[better]
                                best_hin[better] = hi
                    OB = O_mat[:, b_ids]
                    IB = I_mat[best_hin][:, b_ids]
                    tot_odd_B += ((OB & IB) != 0) @ b_w

                oi = int(np.argmax(tot_odd_B))
                sc_odd = int(tot_odd_B[oi])
                if sc_odd > best[corpus][0]:
                    # Evaluate chosen (s_i, oi, d) on even units
                    O_row = O_mat[oi]
                    even_B_total = 0
                    chosen_hins = []
                    for a_ids, a_w, b_ids, b_w, _ in e_units:
                        if len(a_ids) == 0:
                            hi_star = 0
                        else:
                            OA_r = O_row[a_ids]
                            IA = I_mat[:, a_ids]
                            scs = ((IA & OA_r) != 0) @ a_w
                            hi_star = int(np.argmax(scs))
                        chosen_hins.append(hi_star)
                        if len(b_ids) > 0:
                            even_B_total += int((((O_row[b_ids] & I_mat[hi_star, b_ids]) != 0) @ b_w))

                    rec = {
                        "sched_i": s_i,
                        "sched": out_by_sched[s_i]["sched"],
                        "out_idx": oi,
                        "out_h": out_by_sched[s_i]["reps"][oi],
                        "out_table": otabs[oi],
                        "d": d,
                        "odd_B": sc_odd,
                        "even_B": even_B_total,
                        "n_in_sched": n_in,
                        "n_distinct_delta": len(set(chosen_hins)),
                        "shuf_mean": float("nan"),
                        "gt_shuf": 0,
                    }
                    if do_shuf:
                        rng = random.Random(det_seed("unit_delta_shuf", seed_prefix, corpus))
                        sh_vals = []
                        n_u = len(e_units)
                        for _ in range(N_SHUF):
                            perm = list(chosen_hins)
                            rng.shuffle(perm)
                            s_val = 0
                            for ui, (_, _, b_ids, b_w, _) in enumerate(e_units):
                                if len(b_ids) > 0:
                                    s_val += int((((O_row[b_ids] & I_mat[perm[ui], b_ids]) != 0) @ b_w))
                            sh_vals.append(s_val)
                        rec["shuf_mean"] = float(np.mean(sh_vals))
                        rec["gt_shuf"] = sum(1 for v in sh_vals if even_B_total > v)
                    best[corpus] = (sc_odd, rec)

    for corpus in ("zl", "it"):
        if best[corpus][1] is None:
            best[corpus] = (
                0,
                {
                    "sched_i": -1,
                    "sched": ("none", 0),
                    "out_idx": -1,
                    "out_h": 0,
                    "out_table": None,
                    "d": 1,
                    "odd_B": 0,
                    "even_B": 0,
                    "n_in_sched": 0,
                    "n_distinct_delta": 0,
                    "shuf_mean": 0.0,
                    "gt_shuf": 0,
                },
            )
    return best["zl"][1], best["it"][1]


def build_line_bundle(zl_odd_f, zl_even_f, it_odd_f, it_even_f, L):
    """
    Build unique whole-run and 2-word-pair sequences (len % L == 0) for Part 2 (per-line dynamic Delta).
    """
    zl_o_runs = [r for f in zl_odd_f for r in f["runs"]]
    zl_e_runs = [r for f in zl_even_f for r in f["runs"]]
    it_o_runs = [r for f in it_odd_f for r in f["runs"]]
    it_e_runs = [r for f in it_even_f for r in f["runs"]]

    def index_seqs(lists_4):
        s2i = {}
        i2s = []
        cnts = []
        for lst in lists_4:
            c = Counter()
            for s in lst:
                if len(s) % L != 0:
                    continue
                idx = s2i.get(s)
                if idx is None:
                    idx = len(i2s)
                    s2i[s] = idx
                    i2s.append(s)
                c[idx] += 1
            cnts.append(c)
        mat = np.zeros((len(i2s), 4), dtype=np.float32)
        for col, c in enumerate(cnts):
            for idx, v in c.items():
                mat[idx, col] = float(v)
        return i2s, mat, build_seq_reqs(i2s, L)

    r_seqs, r_mat, r_reqs = index_seqs(
        [
            [run_to_concat(r) for r in zl_o_runs],
            [run_to_concat(r) for r in zl_e_runs],
            [run_to_concat(r) for r in it_o_runs],
            [run_to_concat(r) for r in it_e_runs],
        ]
    )
    p_seqs, p_mat, p_reqs = index_seqs(
        [
            runs_to_pairs_concat(zl_o_runs),
            runs_to_pairs_concat(zl_e_runs),
            runs_to_pairs_concat(it_o_runs),
            runs_to_pairs_concat(it_e_runs),
        ]
    )
    return {
        "L": L,
        "r_seqs": r_seqs,
        "r_mat": r_mat,
        "r_reqs": r_reqs,
        "p_seqs": p_seqs,
        "p_mat": p_mat,
        "p_reqs": p_reqs,
        "zl_e_runs": zl_e_runs,
        "it_e_runs": it_e_runs,
        "n_zl_e_runs": len(zl_e_runs),
        "n_it_e_runs": len(it_e_runs),
    }


def eval_part2_for_wheel(out_by_sched, in_by_sched, out_ptrs, in_ptrs, lbundle, do_ord=False, seed_prefix=""):
    """
    Exact per-line dynamic Delta over all 103,680,000 settings:
    selects global best (sched, h_out, d) maximizing (odd_run_any_delta, odd_2w_any_delta).
    """
    L = lbundle["L"]
    r_reqs = lbundle["r_reqs"]
    r_mat = lbundle["r_mat"]
    p_reqs = lbundle["p_reqs"]
    p_mat = lbundle["p_mat"]

    best = {"zl": ((-1, -1), None), "it": ((-1, -1), None)}

    for s_i in range(8):
        otabs = out_by_sched[s_i]["tables"]
        itabs = in_by_sched[s_i]["tables"]
        if not otabs or not itabs:
            continue
        for d in (1, -1):
            any_in_r = eval_any_in_4bit(itabs, r_reqs[d], in_ptrs)
            r_sc = score_out_against_any_in(otabs, r_reqs[d], out_ptrs, any_in_r, r_mat)  # (n_out, 4)
            any_in_p = eval_any_in_4bit(itabs, p_reqs[d], in_ptrs)
            p_sc = score_out_against_any_in(otabs, p_reqs[d], out_ptrs, any_in_p, p_mat)  # (n_out, 4)

            for corpus, o_col, e_col in (("zl", 0, 1), ("it", 2, 3)):
                or_v = r_sc[:, o_col]
                op_v = p_sc[:, o_col]
                mx_r = int(or_v.max())
                idxs = np.flatnonzero(or_v == mx_r)
                best_sub = int(idxs[int(np.argmax(op_v[idxs]))])
                key = (mx_r, int(op_v[best_sub]))
                if key > best[corpus][0]:
                    best[corpus] = (
                        key,
                        {
                            "sched_i": s_i,
                            "sched": out_by_sched[s_i]["sched"],
                            "out_idx": best_sub,
                            "out_h": out_by_sched[s_i]["reps"][best_sub],
                            "out_table": otabs[best_sub],
                            "in_tables": itabs,
                            "d": d,
                            "odd_run": mx_r,
                            "odd_2w": int(op_v[best_sub]),
                            "even_run": int(r_sc[best_sub, e_col]),
                            "even_2w": int(p_sc[best_sub, e_col]),
                            "n_in_sched": len(itabs),
                            "ord_mean": float("nan"),
                            "gt_ord": 0,
                        },
                    )

    for corpus, e_runs in (("zl", lbundle["zl_e_runs"]), ("it", lbundle["it_e_runs"])):
        rec = best[corpus][1]
        if rec is None:
            best[corpus] = (
                (0, 0),
                {
                    "sched_i": -1,
                    "sched": ("none", 0),
                    "out_idx": -1,
                    "out_h": 0,
                    "out_table": None,
                    "d": 1,
                    "odd_run": 0,
                    "odd_2w": 0,
                    "even_run": 0,
                    "even_2w": 0,
                    "n_in_sched": 0,
                    "ord_mean": 0.0,
                    "gt_ord": 0,
                },
            )
            continue
        if do_ord:
            rng = random.Random(det_seed("line_ord_shuf", seed_prefix, corpus))
            d_b = rec["d"]
            otab = rec["out_table"]
            itabs = rec["in_tables"]
            # Build fast sets for out and in
            oA, oB = set(otab[0]), set(otab[1])
            i_sets = [(set(a), set(b)) for a, b in itabs]
            pOA, pOB = out_ptrs
            pIA, pIB = in_ptrs

            def score_runs_exact(r_list):
                hits = 0
                for r in r_list:
                    seq = run_to_concat(r)
                    if len(seq) % L != 0:
                        continue
                    r4_all = seq_blocks_by_ptr(seq, L, d_b)
                    ok_run = False
                    for p0 in range(4):
                        r4 = r4_all[p0]
                        if not (r4[pOA] <= oA and r4[pOB] <= oB):
                            continue
                        rIA, rIB = r4[pIA], r4[pIB]
                        for sA, sB in i_sets:
                            if rIA <= sA and rIB <= sB:
                                ok_run = True
                                break
                        if ok_run:
                            break
                    if ok_run:
                        hits += 1
                return hits

            real_check = score_runs_exact(e_runs)
            assert real_check == rec["even_run"], f"Line ord exact mismatch: {real_check} vs {rec['even_run']}"
            sh_vals = []
            for _ in range(N_SHUF):
                sh_r = []
                for r in e_runs:
                    c = list(r)
                    rng.shuffle(c)
                    sh_r.append(c)
                sh_vals.append(score_runs_exact(sh_r))
            rec["ord_mean"] = float(np.mean(sh_vals))
            rec["gt_ord"] = sum(1 for v in sh_vals if rec["even_run"] > v)
        # Drop large in_tables list before returning across processes
        rec.pop("in_tables", None)
    return best["zl"][1], best["it"][1]


# --- Multiprocessing workers ---
_G = {}


def _worker_null_all(args):
    kind, draw_idx = args
    rings_raw = _G["rings_raw"]
    M = _G["M"]
    if kind == "dealt":
        rng = random.Random(det_seed("null_dealt", draw_idx))
        arms = _G["PINK"]
        geoms = {r: deal_matched_ring_geom(rings_raw[r], rng) for r in (1, 3)}
        contacts = {}
        dists = {}
        for r in (1, 3):
            c, d = precompute_ring_contacts_and_dist(geoms[r], M)
            contacts[r] = c
            dists[r] = d
    else:
        rng = random.Random(det_seed("null_pert", draw_idx))
        arms = tuple(rng.randrange(A) for _ in range(4))
        geoms = _G["geoms_real"]
        contacts = _G["contacts_real"]
        dists = _G["dists_real"]

    # Extract half tables for L=2 and L=3 on both configs
    part1_out = {}
    part2_out = {}
    spot_ord = {}

    for cname, out_ptrs, in_ptrs in CONFIGS:
        _, out2 = extract_half_tables_by_sched(geoms[1], contacts[1], dists[1][2], arms, out_ptrs, 2)
        _, in2 = extract_half_tables_by_sched(geoms[3], contacts[3], dists[3][2], arms, in_ptrs, 2)
        _, out3 = extract_half_tables_by_sched(geoms[1], contacts[1], dists[1][3], arms, out_ptrs, 3)
        _, in3 = extract_half_tables_by_sched(geoms[3], contacts[3], dists[3][3], arms, in_ptrs, 3)

        # Part 1: folio & paragraph (L=2)
        for ukind in ("folio", "paragraph"):
            zr, ir = eval_part1_for_wheel(out2, in2, out_ptrs, in_ptrs, _G[f"ub_{ukind}"], do_shuf=False)
            part1_out[(cname, ukind)] = (zr["even_B"], ir["even_B"])

        # Part 2: per-line L=2 and L=3
        do_o = (kind == "pert" and draw_idx < 5)
        for L, ot, it in ((2, out2, in2), (3, out3, in3)):
            zr, ir = eval_part2_for_wheel(
                ot, it, out_ptrs, in_ptrs, _G[f"lb_{L}"], do_ord=do_o, seed_prefix=f"pert_{draw_idx}_{cname}_L{L}"
            )
            part2_out[(cname, L)] = (zr["even_run"], ir["even_run"])
            if do_o:
                spot_ord[(cname, L)] = (zr["even_run"], zr["ord_mean"], zr["gt_ord"])

    return kind, draw_idx, part1_out, part2_out, spot_ord


def _worker_plant_null(args):
    kind, draw_idx = args
    rings_raw = _G["rings_raw"]
    M = _G["M"]
    out_ptrs, in_ptrs = (0, 2), (1, 3)  # R1_R3_alt
    if kind == "dealt":
        rng = random.Random(det_seed("plant_dealt", draw_idx))
        arms = _G["PINK"]
        geoms = {r: deal_matched_ring_geom(rings_raw[r], rng) for r in (1, 3)}
        contacts = {}
        dists = {}
        for r in (1, 3):
            c, d = precompute_ring_contacts_and_dist(geoms[r], M)
            contacts[r] = c
            dists[r] = d
    else:
        rng = random.Random(det_seed("plant_pert", draw_idx))
        arms = tuple(rng.randrange(A) for _ in range(4))
        geoms = _G["geoms_real"]
        contacts = _G["contacts_real"]
        dists = _G["dists_real"]

    _, out2 = extract_half_tables_by_sched(geoms[1], contacts[1], dists[1][2], arms, out_ptrs, 2)
    _, in2 = extract_half_tables_by_sched(geoms[3], contacts[3], dists[3][2], arms, in_ptrs, 2)
    _, out3 = extract_half_tables_by_sched(geoms[1], contacts[1], dists[1][3], arms, out_ptrs, 3)
    _, in3 = extract_half_tables_by_sched(geoms[3], contacts[3], dists[3][3], arms, in_ptrs, 3)

    pf_r, _ = eval_part1_for_wheel(out2, in2, out_ptrs, in_ptrs, _G["plant_ub_folio"], do_shuf=False)
    pl2_r, _ = eval_part2_for_wheel(out2, in2, out_ptrs, in_ptrs, _G["plant_lb_2"], do_ord=False)
    pl3_r, _ = eval_part2_for_wheel(out3, in3, out_ptrs, in_ptrs, _G["plant_lb_3"], do_ord=False)
    return kind, pf_r["even_B"], pl2_r["even_run"], pl3_r["even_run"]


def gen_wheel_line(out_ord, in_ord, out_ptrs, in_ptrs, rng, n_turns_range=(7, 10), n_words_range=(3, 5)):
    # Build 4-pointer ordered table for R1_R3_alt (0,2)->out, (1,3)->in
    t4 = [None] * 4
    t4[out_ptrs[0]], t4[out_ptrs[1]] = out_ord
    t4[in_ptrs[0]], t4[in_ptrs[1]] = in_ord
    n_turns = rng.randint(*n_turns_range)
    n_words = rng.randint(*n_words_range)
    cuts = sorted(rng.sample(range(1, n_turns), n_words - 1))
    bounds = [0] + cuts + [n_turns]
    p = rng.randrange(4)
    ws = []
    for a, b in zip(bounds[:-1], bounds[1:]):
        toks = []
        for _ in range(b - a):
            x = rng.randrange(17)
            toks.extend(t4[p][x])
            p = (p + 1) % 4
        ws.append(tuple(toks))
    return ws


def main():
    t0 = time.time()
    rings_raw = angle.load()
    M = np.array(rings_raw[2].middles, dtype=np.int64).reshape(4, 17)
    pink = tuple(int(m[0]) for t, m in zip(rings_raw[2].texts, rings_raw[2].middles) if t == "v")
    assert pink == (3297, 651, 1550, 2355)

    geoms_real = {r: build_ring_geom(rings_raw[r]) for r in (1, 3)}
    contacts_real = {}
    dists_real = {}
    for r in (1, 3):
        c, d = precompute_ring_contacts_and_dist(geoms_real[r], M)
        contacts_real[r] = c
        dists_real[r] = d

    # 1. Built-in sanity check: exact I621 L=2 and I622 L=3 half counts
    n_r1_02_l2, out2_alt = extract_half_tables_by_sched(geoms_real[1], contacts_real[1], dists_real[1][2], pink, (0, 2), 2)
    n_r3_13_l2, in2_alt = extract_half_tables_by_sched(geoms_real[3], contacts_real[3], dists_real[3][2], pink, (1, 3), 2)
    n_r1_01_l2, out2_pair = extract_half_tables_by_sched(geoms_real[1], contacts_real[1], dists_real[1][2], pink, (0, 1), 2)
    n_r3_23_l2, in2_pair = extract_half_tables_by_sched(geoms_real[3], contacts_real[3], dists_real[3][2], pink, (2, 3), 2)
    n_r1_02_l3, out3_alt = extract_half_tables_by_sched(geoms_real[1], contacts_real[1], dists_real[1][3], pink, (0, 2), 3)
    n_r3_13_l3, in3_alt = extract_half_tables_by_sched(geoms_real[3], contacts_real[3], dists_real[3][3], pink, (1, 3), 3)
    n_r1_01_l3, out3_pair = extract_half_tables_by_sched(geoms_real[1], contacts_real[1], dists_real[1][3], pink, (0, 1), 3)
    n_r3_23_l3, in3_pair = extract_half_tables_by_sched(geoms_real[3], contacts_real[3], dists_real[3][3], pink, (2, 3), 3)

    print(
        f"[Sanity I621 L=2] Half_R1_02={n_r1_02_l2} (exp 168), Half_R3_13={n_r3_13_l2} (exp 155), "
        f"Half_R1_01={n_r1_01_l2} (exp 173), Half_R3_23={n_r3_23_l2} (exp 62)",
        flush=True,
    )
    print(
        f"[Sanity I622 L=3] Half_R1_02={n_r1_02_l3} (exp 10351), Half_R3_13={n_r3_13_l3} (exp 1134)",
        flush=True,
    )
    assert (n_r1_02_l2, n_r3_13_l2, n_r1_01_l2, n_r3_23_l2) == (168, 155, 173, 62)
    assert (n_r1_02_l3, n_r3_13_l3) == (10351, 1134)

    # Load Currier B corpora
    zl_odd_f, zl_even_f = load_currier_b_structured("zl")
    it_odd_f, it_even_f = load_currier_b_structured("it")
    ub_folio = build_unit_bundle(zl_odd_f, zl_even_f, it_odd_f, it_even_f, "folio")
    ub_para = build_unit_bundle(zl_odd_f, zl_even_f, it_odd_f, it_even_f, "paragraph")
    lb_2 = build_line_bundle(zl_odd_f, zl_even_f, it_odd_f, it_even_f, 2)
    lb_3 = build_line_bundle(zl_odd_f, zl_even_f, it_odd_f, it_even_f, 3)

    print(
        f"Loaded B: ZL folios odd={len(ub_folio['zl_odd'])} even={len(ub_folio['zl_even'])} (even_B_2w={ub_folio['zl_even_B_total']}) "
        f"| paras odd={len(ub_para['zl_odd'])} even={len(ub_para['zl_even'])} (even_B_2w={ub_para['zl_even_B_total']}) "
        f"| even_runs ZL={lb_2['n_zl_e_runs']} IT={lb_2['n_it_e_runs']}",
        flush=True,
    )

    # 2. Built-in sanity check: verify exact factorization out_ok & any_in_ok vs explicit unfactored loop on 200 lines
    test_runs = [r for f in zl_odd_f for r in f["runs"]][:200]
    test_seqs = [run_to_concat(r) for r in test_runs if len(run_to_concat(r)) % 2 == 0]
    test_reqs = build_seq_reqs(test_seqs, 2)
    test_w = np.ones((len(test_seqs), 1), dtype=np.float32)
    # Pick first schedule with both out and in tables
    s_chk = next(i for i in range(8) if out2_alt[i]["tables"] and in2_alt[i]["tables"])
    ot_chk = out2_alt[s_chk]["tables"]
    it_chk = in2_alt[s_chk]["tables"]
    any_in_chk = eval_any_in_4bit(it_chk, test_reqs[1], (1, 3))
    fac_sc = score_out_against_any_in(ot_chk, test_reqs[1], (0, 2), any_in_chk, test_w)[:, 0]
    # Explicit unfactored loop over every (out_tab, in_tab)
    in_sets_chk = [(set(a), set(b)) for a, b in it_chk]
    for oi, (oa, ob) in enumerate(ot_chk):
        sOA, sOB = set(oa), set(ob)
        cnt_exp = 0
        for r4_all in test_reqs[1]:
            hit = False
            for sIA, sIB in in_sets_chk:
                for p0 in range(4):
                    r4 = r4_all[p0]
                    if r4[0] <= sOA and r4[2] <= sOB and r4[1] <= sIA and r4[3] <= sIB:
                        hit = True
                        break
                if hit:
                    break
            if hit:
                cnt_exp += 1
        assert cnt_exp == int(fac_sc[oi]), f"Factorization mismatch at oi={oi}: {cnt_exp} vs {fac_sc[oi]}"
    print(
        f"[Sanity Factorization] 100% exact match vs explicit (h_out, h_in) loop on {len(test_seqs)} even-len lines "
        f"({len(ot_chk)} out x {len(it_chk)} in tables, max={int(fac_sc.max())}).",
        flush=True,
    )

    # Evaluate real f57v on Part 1 & Part 2
    real_halves = {
        ("R1_R3_alt", 2): (out2_alt, in2_alt),
        ("R1_R3_pair", 2): (out2_pair, in2_pair),
        ("R1_R3_alt", 3): (out3_alt, in3_alt),
        ("R1_R3_pair", 3): (out3_pair, in3_pair),
    }

    real_p1 = {}
    for cname, out_ptrs, in_ptrs in CONFIGS:
        ot, it = real_halves[(cname, 2)]
        for ukind, ub in (("folio", ub_folio), ("paragraph", ub_para)):
            zr, ir = eval_part1_for_wheel(ot, it, out_ptrs, in_ptrs, ub, do_shuf=True, seed_prefix=f"real_{cname}_{ukind}")
            real_p1[(cname, ukind)] = (zr, ir)

    real_p2 = {}
    for cname, out_ptrs, in_ptrs in CONFIGS:
        for L, lb in ((2, lb_2), (3, lb_3)):
            ot, it = real_halves[(cname, L)]
            zr, ir = eval_part2_for_wheel(ot, it, out_ptrs, in_ptrs, lb, do_ord=True, seed_prefix=f"real_{cname}_L{L}")
            real_p2[(cname, L)] = (zr, ir)

    # Set multiprocessing globals
    _G["rings_raw"] = rings_raw
    _G["M"] = M
    _G["PINK"] = pink
    _G["geoms_real"] = geoms_real
    _G["contacts_real"] = contacts_real
    _G["dists_real"] = dists_real
    _G["ub_folio"] = ub_folio
    _G["ub_paragraph"] = ub_para
    _G["lb_2"] = lb_2
    _G["lb_3"] = lb_3

    tN = time.time()
    jobs = [("dealt", i) for i in range(N_NULL)] + [("pert", i) for i in range(N_NULL)]
    ctx = mp.get_context("fork")
    with ctx.Pool(N_WORKERS) as pool:
        null_res = pool.map(_worker_null_all, jobs)

    dealt_p1 = [x[2] for x in null_res if x[0] == "dealt"]
    pert_p1 = [x[2] for x in null_res if x[0] == "pert"]
    dealt_p2 = [x[3] for x in null_res if x[0] == "dealt"]
    pert_p2 = [x[3] for x in null_res if x[0] == "pert"]
    spot5_ord = defaultdict(list)
    for kind, di, _, _, so in null_res:
        if kind == "pert" and di < 5:
            for k, v in so.items():
                spot5_ord[k].append(v)

    print(f"\n=== PART 1: PER-FOLIO & PER-PARAGRAPH DYNAMIC DELTA (L=2, {N_NULL}x NULLS, {time.time()-tN:.1f}s) ===", flush=True)
    unit_rows = []
    for cname, _, _ in CONFIGS:
        for ukind, ub in (("folio", ub_folio), ("paragraph", ub_para)):
            zr, ir = real_p1[(cname, ukind)]
            dz = [d[(cname, ukind)][0] for d in dealt_p1]
            di = [d[(cname, ukind)][1] for d in dealt_p1]
            pz = [p[(cname, ukind)][0] for p in pert_p1]
            pi = [p[(cname, ukind)][1] for p in pert_p1]

            gt_dz = sum(1 for v in dz if zr["even_B"] > v)
            gt_pz = sum(1 for v in pz if zr["even_B"] > v)
            gt_di = sum(1 for v in di if ir["even_B"] > v)
            gt_pi = sum(1 for v in pi if ir["even_B"] > v)
            z_pct = 100.0 * zr["even_B"] / ub["zl_even_B_total"]
            i_pct = 100.0 * ir["even_B"] / ub["it_even_B_total"]
            z_sel = f"{zr['sched'][0]}/{zr['sched'][1]}/d={zr['d']}/h={zr['out_h']/10:.1f}"
            i_sel = f"{ir['sched'][0]}/{ir['sched'][1]}/d={ir['d']}/h={ir['out_h']/10:.1f}"

            print(
                f"  {cname:10s} {ukind:9s} | sel={z_sel:18s} (n_in={zr['n_in_sched']:2d}, used={zr['n_distinct_delta']:2d}) | "
                f"ZL B_2w={zr['even_B']:4d}/{ub['zl_even_B_total']} ({z_pct:5.2f}%, shuf {zr['gt_shuf']:2d}/20 vs {zr['shuf_mean']:5.1f}) "
                f"dealt={gt_dz:2d}/50({np.mean(dz):5.1f}) pert={gt_pz:2d}/50({np.mean(pz):5.1f}) | "
                f"IT B_2w={ir['even_B']:4d} shuf={ir['gt_shuf']:2d}/20 d={gt_di:2d}/50 p={gt_pi:2d}/50",
                flush=True,
            )
            unit_rows.append(
                {
                    "config": cname,
                    "unit": ukind,
                    "zl_sel": z_sel,
                    "n_in_sched": zr["n_in_sched"],
                    "zl_distinct_delta": zr["n_distinct_delta"],
                    "zl_even_B_2w": zr["even_B"],
                    "zl_even_B_total": ub["zl_even_B_total"],
                    "zl_even_B_pct": f"{z_pct:.2f}",
                    "zl_shuf_mean": f"{zr['shuf_mean']:.1f}",
                    "zl_gt_shuf": f"{zr['gt_shuf']}/20",
                    "dealt_zl_mean": f"{np.mean(dz):.1f}",
                    "gt_dealt_zl": f"{gt_dz}/50",
                    "pert_zl_mean": f"{np.mean(pz):.1f}",
                    "gt_pert_zl": f"{gt_pz}/50",
                    "it_sel": i_sel,
                    "it_even_B_2w": ir["even_B"],
                    "it_even_B_pct": f"{i_pct:.2f}",
                    "it_shuf_mean": f"{ir['shuf_mean']:.1f}",
                    "it_gt_shuf": f"{ir['gt_shuf']}/20",
                    "gt_dealt_it": f"{gt_di}/50",
                    "gt_pert_it": f"{gt_pi}/50",
                }
            )

    print(f"\n=== PART 2: PER-LINE DYNAMIC DELTA WHOLE-RUN DECODING (L=2 & L=3, ALL 103.68M SETTINGS) ===", flush=True)
    line_rows = []
    for cname, _, _ in CONFIGS:
        for L, lb in ((2, lb_2), (3, lb_3)):
            zr, ir = real_p2[(cname, L)]
            dz = [d[(cname, L)][0] for d in dealt_p2]
            di = [d[(cname, L)][1] for d in dealt_p2]
            pz = [p[(cname, L)][0] for p in pert_p2]
            pi = [p[(cname, L)][1] for p in pert_p2]

            gt_dz = sum(1 for v in dz if zr["even_run"] > v)
            gt_pz = sum(1 for v in pz if zr["even_run"] > v)
            gt_di = sum(1 for v in di if ir["even_run"] > v)
            gt_pi = sum(1 for v in pi if ir["even_run"] > v)
            z_sel = f"{zr['sched'][0]}/{zr['sched'][1]}/d={zr['d']}/h={zr['out_h']/10:.1f}"
            i_sel = f"{ir['sched'][0]}/{ir['sched'][1]}/d={ir['d']}/h={ir['out_h']/10:.1f}"
            s5 = "; ".join(f"{r}/{m:.1f}({g}/20)" for r, m, g in spot5_ord[(cname, L)])

            print(
                f"  {cname:10s} L={L} | sel={z_sel:18s} (n_in={zr['n_in_sched']:3d}) | "
                f"ZL run={zr['even_run']:3d}/{lb['n_zl_e_runs']} (2w={zr['even_2w']:4d}, ord {zr['gt_ord']:2d}/20 vs {zr['ord_mean']:4.1f}) "
                f"dealt={gt_dz:2d}/50({np.mean(dz):4.1f}) pert={gt_pz:2d}/50({np.mean(pz):4.1f}) | "
                f"IT run={ir['even_run']:3d} ord={ir['gt_ord']:2d}/20 d={gt_di:2d}/50 p={gt_pi:2d}/50",
                flush=True,
            )
            print(f"      spot-5 PERT ord: {s5}", flush=True)
            line_rows.append(
                {
                    "config": cname,
                    "L": L,
                    "zl_sel": z_sel,
                    "n_in_sched": zr["n_in_sched"],
                    "zl_even_run": zr["even_run"],
                    "zl_even_2w": zr["even_2w"],
                    "zl_ord_mean": f"{zr['ord_mean']:.1f}",
                    "zl_gt_ord": f"{zr['gt_ord']}/20",
                    "dealt_zl_run_mean": f"{np.mean(dz):.1f}",
                    "gt_dealt_zl": f"{gt_dz}/50",
                    "pert_zl_run_mean": f"{np.mean(pz):.1f}",
                    "gt_pert_zl": f"{gt_pz}/50",
                    "it_sel": i_sel,
                    "it_even_run": ir["even_run"],
                    "it_even_2w": ir["even_2w"],
                    "it_ord_mean": f"{ir['ord_mean']:.1f}",
                    "it_gt_ord": f"{ir['gt_ord']}/20",
                    "gt_dealt_it": f"{gt_di}/50",
                    "gt_pert_it": f"{gt_pi}/50",
                    "pert_spot5_ord": s5,
                }
            )

    # === PART 3: Calibrated Positive Planted Controls ===
    tP = time.time()
    oov_pool = [r for f in zl_odd_f for r in f["runs"]]
    # Pick first schedule on R1_R3_alt with >=1 out and >=8 in tables at L=2
    s_p2 = next(i for i in range(8) if len(out2_alt[i]["tables"]) >= 1 and len(in2_alt[i]["tables"]) >= 8)
    g2, o2 = SCHEDULES[s_p2]
    h_out2 = out2_alt[s_p2]["reps"][0]
    out_ord2 = get_ordered_half_table(geoms_real[1], contacts_real[1], pink, (0, 2), 2, g2, o2, h_out2)
    in_ords2 = [
        get_ordered_half_table(geoms_real[3], contacts_real[3], pink, (1, 3), 2, g2, o2, h)
        for h in in2_alt[s_p2]["reps"]
    ]

    # Pick first schedule on R1_R3_alt with >=1 out and >=8 in tables at L=3
    s_p3 = next(i for i in range(8) if len(out3_alt[i]["tables"]) >= 1 and len(in3_alt[i]["tables"]) >= 8)
    g3, o3 = SCHEDULES[s_p3]
    h_out3 = out3_alt[s_p3]["reps"][0]
    out_ord3 = get_ordered_half_table(geoms_real[1], contacts_real[1], pink, (0, 2), 3, g3, o3, h_out3)
    in_ords3 = [
        get_ordered_half_table(geoms_real[3], contacts_real[3], pink, (1, 3), 3, g3, o3, h)
        for h in in3_alt[s_p3]["reps"]
    ]

    # 3A. PLANT_FOLIO_DELTA (L=2): 30 odd + 30 even folios, 10 lines/folio (7 wheel with per-folio Delta_f + 3 OOV)
    rng_pf = random.Random(det_seed("plant_folio_delta"))

    def make_plant_folios(n_f):
        fs = []
        for fi in range(n_f):
            in_tab = rng_pf.choice(in_ords2)
            runs = []
            for li in range(10):
                if li < 7:
                    runs.append(gen_wheel_line(out_ord2, in_tab, (0, 2), (1, 3), rng_pf))
                else:
                    runs.append(list(rng_pf.choice(oov_pool)))
            rng_pf.shuffle(runs)
            fs.append({"name": f"pf{fi}", "runs": runs, "paragraphs": [runs]})
        return fs

    pf_odd = make_plant_folios(30)
    pf_even = make_plant_folios(30)
    plant_ub_folio = build_unit_bundle(pf_odd, pf_even, pf_odd[:2], pf_even[:2], "folio")

    # 3B. PLANT_LINE_DELTA_L2 and L3: 500 odd + 500 even lines (70% wheel with per-line Delta_line + 30% OOV)
    def make_plant_lines(out_o, in_os, seed_tag):
        rng_pl = random.Random(det_seed("plant_line_delta", seed_tag))

        def mk(n_l):
            runs = []
            for li in range(n_l):
                if li < int(n_l * 0.7):
                    in_tab = rng_pl.choice(in_os)
                    runs.append(gen_wheel_line(out_o, in_tab, (0, 2), (1, 3), rng_pl))
                else:
                    runs.append(list(rng_pl.choice(oov_pool)))
            rng_pl.shuffle(runs)
            return [{"name": "pl", "runs": runs, "paragraphs": [runs]}]

        return mk(500), mk(500)

    pl2_odd, pl2_even = make_plant_lines(out_ord2, in_ords2, "L2")
    pl3_odd, pl3_even = make_plant_lines(out_ord3, in_ords3, "L3")
    plant_lb_2 = build_line_bundle(pl2_odd, pl2_even, pl2_odd, pl2_even, 2)
    plant_lb_3 = build_line_bundle(pl3_odd, pl3_even, pl3_odd, pl3_even, 3)

    real_pf, _ = eval_part1_for_wheel(out2_alt, in2_alt, (0, 2), (1, 3), plant_ub_folio, do_shuf=True, seed_prefix="plant_folio")
    real_pl2, _ = eval_part2_for_wheel(out2_alt, in2_alt, (0, 2), (1, 3), plant_lb_2, do_ord=True, seed_prefix="plant_L2")
    real_pl3, _ = eval_part2_for_wheel(out3_alt, in3_alt, (0, 2), (1, 3), plant_lb_3, do_ord=True, seed_prefix="plant_L3")

    pf_exact = (real_pf["out_table"] == out2_alt[s_p2]["tables"][0]) and (real_pf["d"] == 1)
    pl2_exact = (real_pl2["out_table"] == out2_alt[s_p2]["tables"][0]) and (real_pl2["d"] == 1)
    pl3_exact = (real_pl3["out_table"] == out3_alt[s_p3]["tables"][0]) and (real_pl3["d"] == 1)

    _G["plant_ub_folio"] = plant_ub_folio
    _G["plant_lb_2"] = plant_lb_2
    _G["plant_lb_3"] = plant_lb_3

    with ctx.Pool(N_WORKERS) as pool:
        p_nulls = pool.map(_worker_plant_null, jobs)

    pd = [x for x in p_nulls if x[0] == "dealt"]
    pp = [x for x in p_nulls if x[0] == "pert"]

    gt_pf_d = sum(1 for x in pd if real_pf["even_B"] > x[1])
    gt_pf_p = sum(1 for x in pp if real_pf["even_B"] > x[1])
    gt_pl2_d = sum(1 for x in pd if real_pl2["even_run"] > x[2])
    gt_pl2_p = sum(1 for x in pp if real_pl2["even_run"] > x[2])
    gt_pl3_d = sum(1 for x in pd if real_pl3["even_run"] > x[3])
    gt_pl3_p = sum(1 for x in pp if real_pl3["even_run"] > x[3])

    print(f"\n=== PART 3: CALIBRATED POSITIVE CONTROLS ({time.time()-tP:.1f}s) ===", flush=True)
    print(
        f"  PLANT_FOLIO_DELTA (L=2, R1_R3_alt, planted {g2}/{o2}/d=1/h={h_out2/10:.1f}) | "
        f"rec={real_pf['sched'][0]}/{real_pf['sched'][1]}/d={real_pf['d']}/h={real_pf['out_h']/10:.1f} exact={pf_exact} | "
        f"even_B_2w={real_pf['even_B']}/{plant_ub_folio['zl_even_B_total']} (shuf {real_pf['gt_shuf']}/20 vs {real_pf['shuf_mean']:.1f}) "
        f"dealt={gt_pf_d}/50({np.mean([x[1] for x in pd]):.1f}) pert={gt_pf_p}/50({np.mean([x[1] for x in pp]):.1f})",
        flush=True,
    )
    print(
        f"  PLANT_LINE_DELTA_L2 (planted {g2}/{o2}/d=1/h={h_out2/10:.1f}) | "
        f"rec={real_pl2['sched'][0]}/{real_pl2['sched'][1]}/d={real_pl2['d']}/h={real_pl2['out_h']/10:.1f} exact={pl2_exact} | "
        f"even_run={real_pl2['even_run']}/500 (ord {real_pl2['gt_ord']}/20 vs {real_pl2['ord_mean']:.1f}) "
        f"dealt={gt_pl2_d}/50({np.mean([x[2] for x in pd]):.1f}) pert={gt_pl2_p}/50({np.mean([x[2] for x in pp]):.1f})",
        flush=True,
    )
    print(
        f"  PLANT_LINE_DELTA_L3 (planted {g3}/{o3}/d=1/h={h_out3/10:.1f}) | "
        f"rec={real_pl3['sched'][0]}/{real_pl3['sched'][1]}/d={real_pl3['d']}/h={real_pl3['out_h']/10:.1f} exact={pl3_exact} | "
        f"even_run={real_pl3['even_run']}/500 (ord {real_pl3['gt_ord']}/20 vs {real_pl3['ord_mean']:.1f}) "
        f"dealt={gt_pl3_d}/50({np.mean([x[3] for x in pd]):.1f}) pert={gt_pl3_p}/50({np.mean([x[3] for x in pp]):.1f})",
        flush=True,
    )

    unit_rows.append(
        {
            "config": "PLANT_FOLIO_DELTA(R1_R3_alt)",
            "unit": "folio",
            "zl_sel": f"{real_pf['sched'][0]}/{real_pf['sched'][1]}/d={real_pf['d']}/h={real_pf['out_h']/10:.1f}|exact={pf_exact}",
            "n_in_sched": real_pf["n_in_sched"],
            "zl_distinct_delta": real_pf["n_distinct_delta"],
            "zl_even_B_2w": real_pf["even_B"],
            "zl_even_B_total": plant_ub_folio["zl_even_B_total"],
            "zl_even_B_pct": f"{100.0 * real_pf['even_B'] / plant_ub_folio['zl_even_B_total']:.2f}",
            "zl_shuf_mean": f"{real_pf['shuf_mean']:.1f}",
            "zl_gt_shuf": f"{real_pf['gt_shuf']}/20",
            "dealt_zl_mean": f"{np.mean([x[1] for x in pd]):.1f}",
            "gt_dealt_zl": f"{gt_pf_d}/50",
            "pert_zl_mean": f"{np.mean([x[1] for x in pp]):.1f}",
            "gt_pert_zl": f"{gt_pf_p}/50",
            "it_sel": "-",
            "it_even_B_2w": "-",
            "it_even_B_pct": "-",
            "it_shuf_mean": "-",
            "it_gt_shuf": "-",
            "gt_dealt_it": "-",
            "gt_pert_it": "-",
        }
    )

    for tag, L, rec, ex, gd, gp, md, mp_v in (
        ("PLANT_LINE_DELTA_L2", 2, real_pl2, pl2_exact, gt_pl2_d, gt_pl2_p, np.mean([x[2] for x in pd]), np.mean([x[2] for x in pp])),
        ("PLANT_LINE_DELTA_L3", 3, real_pl3, pl3_exact, gt_pl3_d, gt_pl3_p, np.mean([x[3] for x in pd]), np.mean([x[3] for x in pp])),
    ):
        line_rows.append(
            {
                "config": tag,
                "L": L,
                "zl_sel": f"{rec['sched'][0]}/{rec['sched'][1]}/d={rec['d']}/h={rec['out_h']/10:.1f}|exact={ex}",
                "n_in_sched": rec["n_in_sched"],
                "zl_even_run": rec["even_run"],
                "zl_even_2w": rec["even_2w"],
                "zl_ord_mean": f"{rec['ord_mean']:.1f}",
                "zl_gt_ord": f"{rec['gt_ord']}/20",
                "dealt_zl_run_mean": f"{md:.1f}",
                "gt_dealt_zl": f"{gd}/50",
                "pert_zl_run_mean": f"{mp_v:.1f}",
                "gt_pert_zl": f"{gp}/50",
                "it_sel": "-",
                "it_even_run": "-",
                "it_even_2w": "-",
                "it_ord_mean": "-",
                "it_gt_ord": "-",
                "gt_dealt_it": "-",
                "gt_pert_it": "-",
                "pert_spot5_ord": "",
            }
        )

    with open(os.path.join(OUT_DIR, "dynamic_delta_unit.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(unit_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(unit_rows)

    with open(os.path.join(OUT_DIR, "dynamic_delta_line.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(line_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(line_rows)

    print(f"\nDone in {time.time()-t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
