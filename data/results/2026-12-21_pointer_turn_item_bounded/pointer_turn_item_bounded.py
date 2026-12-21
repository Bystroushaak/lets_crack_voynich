"""
Item-bounded (to_end, from_start, head_tail) reversible pink-pointer machine
on physical f57v (box.wheel.angle_rings.load()) (I624).

Follows pre-registered plan.md (commit bb6eef1a) with zero parameter deviations.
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

CONFIGS = [
    ("Half_R1_02", (1, 1), (0, 2)),
    ("Half_R3_13", (3, 3), (1, 3)),
    ("Half_R1_R3_01", (1, 3), (0, 1)),
    ("Half_R1_R3_02", (1, 3), (0, 2)),
    ("R1x4", (1, 1, 1, 1), (0, 1, 2, 3)),
    ("R1_R3_alt", (1, 3, 1, 3), (0, 1, 2, 3)),
]
MODES = ("to_end", "from_start", "head_tail")
SCHEDULES = [(g, o) for g in ("fixed", "follow") for o in range(4)]
CORE_WORDS = ("qokee", "qokeedy", "shedy", "chedy", "qokaiin", "daiin")


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def slot_modes_for(K, mode):
    if mode == "to_end":
        return ("to_end",) * K
    if mode == "from_start":
        return ("from_start",) * K
    if mode == "head_tail":
        return tuple("from_start" if (i % 2 == 0) else "to_end" for i in range(K))
    raise ValueError(mode)


def build_ring_geom_from_items(items_signs, middles_items):
    signs = []
    to_end = []
    from_start = []
    for w in items_signs:
        L = len(w)
        for pos in range(L):
            signs.append(w[pos])
            to_end.append(tuple(w[pos:]))
            from_start.append(tuple(w[: pos + 1]))
    mid = np.array([v for m in middles_items for v in m], dtype=np.int64)
    near = np.argmin(np.abs((CELLS[:, None] - mid + A // 2) % A - A // 2), axis=1).astype(np.int32)
    return {
        "signs": tuple(signs),
        "mid": mid,
        "near": near,
        "N": len(signs),
        "to_end": to_end,
        "from_start": from_start,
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


def precompute_ring_distinct_and_contacts(geom, M):
    rel = (CELLS[:, None, None] - M[None, :, :]) % A
    contacts = geom["near"][rel]  # (3600, 4, 17)
    dist = {}
    for smode in ("to_end", "from_start"):
        pieces = geom[smode]
        umap = {}
        ids = np.empty(geom["N"], dtype=np.int32)
        for j, tup in enumerate(pieces):
            ids[j] = umap.setdefault(tup, len(umap))
        out = np.empty((4, A), dtype=np.int32)
        for k in range(4):
            arr = np.sort(ids[contacts[:, k, :]], axis=1)
            out[k] = 1 + np.count_nonzero(np.diff(arr, axis=1), axis=1)
        dist[smode] = out
    return contacts, dist


def count_rev_cfg(dist_by_ring, arms, arm_rings, ptr_idxs, mode):
    K = len(arm_rings)
    smodes = slot_modes_for(K, mode)
    tot = 0
    for g, o in SCHEDULES:
        ok = np.ones(A, dtype=bool)
        for r_id, p_idx, sm in zip(arm_rings, ptr_idxs, smodes):
            k = (o + (p_idx if g == "follow" else 0)) % 4
            ok &= (np.roll(dist_by_ring[r_id][sm][k], -arms[p_idx]) == 17)
        tot += int(ok.sum())
    return tot


def extract_unique_tables(geoms, contacts_by_ring, dist_by_ring, arms, arm_rings, ptr_idxs, mode):
    """
    Returns (n_rev_total, unique_tables, reps, ordered_first_table).
    Each entry in unique_tables is tuple of K tuples of 17 distinct token-tuples (sorted per slot).
    reps[i] = (g, o, h) of first setting yielding unique_tables[i].
    ordered_first_table = tuple of K tuples of 17 token-tuples in Ring-2 input order 0..16 for first valid setting.
    """
    K = len(arm_rings)
    smodes = slot_modes_for(K, mode)
    seen = {}
    unique_tables = []
    reps = []
    n_rev = 0
    ordered_first = None

    for g, o in SCHEDULES:
        ok = np.ones(A, dtype=bool)
        ks = []
        for r_id, p_idx, sm in zip(arm_rings, ptr_idxs, smodes):
            k = (o + (p_idx if g == "follow" else 0)) % 4
            ks.append(k)
            ok &= (np.roll(dist_by_ring[r_id][sm][k], -arms[p_idx]) == 17)
        hs = np.flatnonzero(ok)
        n_rev += len(hs)
        if len(hs) == 0:
            continue
        for h in hs.tolist():
            slots_sorted = []
            slots_ordered = []
            for r_id, p_idx, sm, k in zip(arm_rings, ptr_idxs, smodes, ks):
                h_eff = (h + arms[p_idx]) % A
                c_idx = contacts_by_ring[r_id][h_eff, k]
                pcs = geoms[r_id][sm]
                row = tuple(pcs[int(j)] for j in c_idx)
                slots_ordered.append(row)
                slots_sorted.append(tuple(sorted(row)))
            key = tuple(slots_sorted)
            if ordered_first is None:
                ordered_first = ((g, o, h), tuple(slots_ordered))
            if key not in seen:
                seen[key] = len(unique_tables)
                unique_tables.append(key)
                reps.append((g, o, h))
    return n_rev, unique_tables, reps, ordered_first


def expand_xch(w):
    return re.sub(r"c([ktpf])h", r"\1ch", w)


def tok_word(w):
    return tuple(SPLIT.findall(expand_xch(w)))


def load_currier_b(tr_name):
    odd_runs = []
    even_runs = []
    for p in sources.pages(tr_name, language="B"):
        if p.name in ("f57v", "f66r"):
            continue
        m = re.match(r"f(\d+)", p.name)
        if not m:
            continue
        is_odd = (int(m.group(1)) % 2 == 1)
        dst = odd_runs if is_odd else even_runs
        for ln in p.lines():
            cur_words = []
            for w in ln:
                if w.uncertain or not w.written:
                    if cur_words:
                        dst.append(cur_words)
                        cur_words = []
                    continue
                t = tok_word(w.written)
                if t:
                    cur_words.append(t)
            if cur_words:
                dst.append(cur_words)
    return odd_runs, even_runs


def lines_to_pairs_and_words(lines):
    pairs = []
    words = []
    for ln in lines:
        for w in ln:
            words.append(w)
        for i in range(len(ln) - 1):
            pairs.append((ln[i], ln[i + 1]))
    return pairs, words


def build_corpus_bundle(zl_odd, zl_even, it_odd, it_even):
    """
    Build unified vocabulary + pair indices for simultaneous fast ZL+IT scoring.
    """
    zl_odd_p, zl_odd_w = lines_to_pairs_and_words(zl_odd)
    zl_even_p, zl_even_w = lines_to_pairs_and_words(zl_even)
    it_odd_p, it_odd_w = lines_to_pairs_and_words(it_odd)
    it_even_p, it_even_w = lines_to_pairs_and_words(it_even)

    w_to_id = {}
    id_to_w = []

    def wid(w):
        idx = w_to_id.get(w)
        if idx is None:
            idx = len(id_to_w)
            w_to_id[w] = idx
            id_to_w.append(w)
        return idx

    def count_words(ws):
        c = Counter()
        for w in ws:
            c[wid(w)] += 1
        return c

    def count_pairs(ps):
        c = Counter()
        for w1, w2 in ps:
            c[(wid(w1), wid(w2))] += 1
        return c

    c_zl_ow = count_words(zl_odd_w)
    c_zl_ew = count_words(zl_even_w)
    c_it_ow = count_words(it_odd_w)
    c_it_ew = count_words(it_even_w)

    c_zl_op = count_pairs(zl_odd_p)
    c_zl_ep = count_pairs(zl_even_p)
    c_it_op = count_pairs(it_odd_p)
    c_it_ep = count_pairs(it_even_p)

    n_w = len(id_to_w)
    w_mat = np.zeros((n_w, 4), dtype=np.float32)
    for col, c in enumerate((c_zl_ow, c_zl_ew, c_it_ow, c_it_ew)):
        for idx, cnt in c.items():
            w_mat[idx, col] = float(cnt)

    all_pairs = sorted(set(c_zl_op) | set(c_zl_ep) | set(c_it_op) | set(c_it_ep))
    p_w1 = np.array([a for a, _ in all_pairs], dtype=np.int32)
    p_w2 = np.array([b for _, b in all_pairs], dtype=np.int32)
    p_mat = np.zeros((len(all_pairs), 4), dtype=np.float32)
    for row_i, pair in enumerate(all_pairs):
        p_mat[row_i, 0] = float(c_zl_op.get(pair, 0))
        p_mat[row_i, 1] = float(c_zl_ep.get(pair, 0))
        p_mat[row_i, 2] = float(c_it_op.get(pair, 0))
        p_mat[row_i, 3] = float(c_it_ep.get(pair, 0))

    return {
        "id_to_w": id_to_w,
        "w_to_id": w_to_id,
        "w_mat": w_mat,
        "p_w1": p_w1,
        "p_w2": p_w2,
        "p_mat": p_mat,
        "zl_odd_lines": zl_odd,
        "zl_even_lines": zl_even,
        "it_odd_lines": it_odd,
        "it_even_lines": it_even,
        "n_zl_odd_p": len(zl_odd_p),
        "n_zl_even_p": len(zl_even_p),
        "n_zl_even_w": len(zl_even_w),
        "n_it_even_p": len(it_even_p),
        "n_it_even_w": len(it_even_w),
    }


def scalar_word_ways(table, K, d, word):
    """
    Exact scalar DP returning ways[p_in][p_next] capped at 2 for one word.
    """
    sets = [set(table[p]) for p in range(K)]
    max_ls = [max(len(s) for s in sets[p]) for p in range(K)]
    L = len(word)
    out = [[0] * K for _ in range(K)]
    for p_in in range(K):
        dp = [[0] * K for _ in range(L + 1)]
        dp[0][p_in] = 1
        for pos in range(L):
            row = dp[pos]
            for p in range(K):
                cnt = row[p]
                if cnt == 0:
                    continue
                nxt = (p + d) % K
                sp = sets[p]
                lim = min(max_ls[p], L - pos)
                for ell in range(1, lim + 1):
                    if word[pos : pos + ell] in sp:
                        v = dp[pos + ell][nxt] + cnt
                        dp[pos + ell][nxt] = 2 if v >= 2 else v
        out[p_in] = dp[L]
    return out


def scalar_eval_table_lines(table, K, d, lines, fixed_p0=None):
    """
    Exact scalar evaluator on lines for (runs_adm, runs_uniq, pairs_adm, pairs_uniq, words_adm, words_uniq).
    If fixed_p0 is None: free start per item/line/pair.
    If fixed_p0 is int: every word/line starts at fixed_p0.
    """
    cache = {}

    def get_w(w):
        res = cache.get(w)
        if res is None:
            res = scalar_word_ways(table, K, d, w)
            cache[w] = res
        return res

    runs_adm = runs_uniq = 0
    pairs_adm = pairs_uniq = 0
    words_adm = words_uniq = 0

    for ln in lines:
        # Whole run
        if fixed_p0 is None:
            state = [1] * K
        else:
            state = [1 if p == fixed_p0 else 0 for p in range(K)]
        for w in ln:
            wm = get_w(w)
            nstate = [0] * K
            for p_in in range(K):
                s = state[p_in]
                if s == 0:
                    continue
                wrow = wm[p_in]
                for p_nx in range(K):
                    if wrow[p_nx]:
                        v = nstate[p_nx] + s * wrow[p_nx]
                        nstate[p_nx] = 2 if v >= 2 else v
            state = nstate
        tot = sum(state)
        if tot >= 1:
            runs_adm += 1
        if tot == 1:
            runs_uniq += 1

        # Words
        for w in ln:
            wm = get_w(w)
            if fixed_p0 is None:
                tot_w = sum(wm[p_in][p_nx] for p_in in range(K) for p_nx in range(K))
            else:
                tot_w = sum(wm[fixed_p0][p_nx] for p_nx in range(K))
            if tot_w >= 1:
                words_adm += 1
            if tot_w == 1:
                words_uniq += 1

        # 2-word pairs
        for i in range(len(ln) - 1):
            wm1 = get_w(ln[i])
            wm2 = get_w(ln[i + 1])
            tot_p = 0
            for p_mid in range(K):
                if fixed_p0 is None:
                    lcnt = sum(wm1[p0][p_mid] for p0 in range(K))
                else:
                    lcnt = wm1[fixed_p0][p_mid]
                rcnt = sum(wm2[p_mid][p2] for p2 in range(K))
                tot_p += lcnt * rcnt
                if tot_p >= 2:
                    break
            if tot_p >= 1:
                pairs_adm += 1
            if tot_p == 1:
                pairs_uniq += 1

    return {
        "runs_adm": runs_adm,
        "runs_uniq": runs_uniq,
        "pairs_adm": pairs_adm,
        "pairs_uniq": pairs_uniq,
        "words_adm": words_adm,
        "words_uniq": words_uniq,
    }


def _unpack64_dot(masks_u64, mat_f32, n_bits):
    """
    masks_u64: shape (N,) dtype uint64
    mat_f32: shape (N, C) dtype float32
    Returns int64 array of shape (n_bits, C) where entry [b, c] = sum_{i: bit b of masks[i]} mat[i, c].
    """
    bytes_view = np.ascontiguousarray(masks_u64).view(np.uint8).reshape(len(masks_u64), 8)
    bits = np.unpackbits(bytes_view, axis=1, bitorder="little")[:, :n_bits]  # (N, n_bits)
    res = bits.T.astype(np.float32) @ mat_f32  # (n_bits, C)
    return np.rint(res).astype(np.int64)


def score_tables_bitpacked(tables, K, d, bundle):
    """
    Exact 64-table uint64 bitpacked (seen1, seen2) DP scoring for all tables in `tables` at direction `d`.
    Returns dict of arrays of shape (len(tables), 4) for columns [ZL_odd, ZL_even, IT_odd, IT_even]:
      - pair_adm, pair_uniq
      - reset_adm[p0], reset_uniq[p0] for p0 in 0..K-1
    """
    n_t = len(tables)
    id_to_w = bundle["id_to_w"]
    n_w = len(id_to_w)
    w_mat = bundle["w_mat"]
    p_w1 = bundle["p_w1"]
    p_w2 = bundle["p_w2"]
    p_mat = bundle["p_mat"]
    n_p = len(p_w1)

    pair_adm = np.zeros((n_t, 4), dtype=np.int64)
    pair_uniq = np.zeros((n_t, 4), dtype=np.int64)
    reset_adm = np.zeros((K, n_t, 4), dtype=np.int64)
    reset_uniq = np.zeros((K, n_t, 4), dtype=np.int64)

    for b0 in range(0, n_t, 64):
        chunk = tables[b0 : b0 + 64]
        B = len(chunk)
        full_mask = (1 << B) - 1

        # Build piece masks per pointer slot p
        pmasks = [defaultdict(int) for _ in range(K)]
        max_ls = [0] * K
        for bit_i, tab in enumerate(chunk):
            bit = 1 << bit_i
            for p in range(K):
                pm = pmasks[p]
                ml = max_ls[p]
                for pc in tab[p]:
                    pm[pc] |= bit
                    if len(pc) > ml:
                        ml = len(pc)
                max_ls[p] = ml

        # Word transitions W1, W2: shape (n_w, K, K) as Python ints -> convert to uint64 arrays
        # Actually storing L1, L2 (sum over p_in), R1, R2 (sum over p_next) directly saves memory and time!
        L1 = np.zeros((n_w, K), dtype=np.uint64)
        L2 = np.zeros((n_w, K), dtype=np.uint64)
        R1 = np.zeros((n_w, K), dtype=np.uint64)
        R2 = np.zeros((n_w, K), dtype=np.uint64)

        for wi, word in enumerate(id_to_w):
            Lw = len(word)
            # Track sums across p_in for L1/L2
            l1_row = [0] * K
            l2_row = [0] * K
            for p_in in range(K):
                dp1 = [[0] * K for _ in range(Lw + 1)]
                dp2 = [[0] * K for _ in range(Lw + 1)]
                dp1[0][p_in] = full_mask
                for pos in range(Lw):
                    r1 = dp1[pos]
                    r2 = dp2[pos]
                    for p in range(K):
                        m1 = r1[p]
                        if m1 == 0:
                            continue
                        m2 = r2[p]
                        nxt = (p + d) % K
                        pm = pmasks[p]
                        lim = max_ls[p]
                        rem = Lw - pos
                        if lim > rem:
                            lim = rem
                        for ell in range(1, lim + 1):
                            em = pm.get(word[pos : pos + ell], 0)
                            if em == 0:
                                continue
                            inc1 = m1 & em
                            if inc1 == 0:
                                continue
                            inc2 = m2 & em
                            dst = pos + ell
                            c1 = dp1[dst][nxt]
                            dp2[dst][nxt] |= inc2 | (c1 & inc1)
                            dp1[dst][nxt] = c1 | inc1
                end1 = dp1[Lw]
                end2 = dp2[Lw]
                # R1/R2[wi, p_in] = sum over p_next of (end1[p_next], end2[p_next])
                acc1 = 0
                acc2 = 0
                for p_nx in range(K):
                    v1 = end1[p_nx]
                    if v1:
                        v2 = end2[p_nx]
                        acc2 |= v2 | (acc1 & v1)
                        acc1 |= v1
                        c1 = l1_row[p_nx]
                        l2_row[p_nx] |= v2 | (c1 & v1)
                        l1_row[p_nx] = c1 | v1
                R1[wi, p_in] = acc1
                R2[wi, p_in] = acc2
            for p_nx in range(K):
                L1[wi, p_nx] = l1_row[p_nx]
                L2[wi, p_nx] = l2_row[p_nx]

        # Word-reset scoring per p0
        for p0 in range(K):
            adm_m = R1[:, p0]
            uniq_m = adm_m & (~R2[:, p0])
            reset_adm[p0, b0 : b0 + B] = _unpack64_dot(adm_m, w_mat, B)
            reset_uniq[p0, b0 : b0 + B] = _unpack64_dot(uniq_m, w_mat, B)

        # Continuous 2-word pair scoring (vectorized uint64 over unique pairs)
        if n_p > 0:
            tot1 = np.zeros(n_p, dtype=np.uint64)
            tot2 = np.zeros(n_p, dtype=np.uint64)
            for p_mid in range(K):
                a1 = L1[p_w1, p_mid]
                a2 = L2[p_w1, p_mid]
                b1 = R1[p_w2, p_mid]
                b2 = R2[p_w2, p_mid]
                c1 = a1 & b1
                c2 = (a2 & b1) | (a1 & b2)
                tot2 |= c2 | (tot1 & c1)
                tot1 |= c1
            p_uniq_m = tot1 & (~tot2)
            pair_adm[b0 : b0 + B] = _unpack64_dot(tot1, p_mat, B)
            pair_uniq[b0 : b0 + B] = _unpack64_dot(p_uniq_m, p_mat, B)

    return {
        "pair_adm": pair_adm,
        "pair_uniq": pair_uniq,
        "reset_adm": reset_adm,
        "reset_uniq": reset_uniq,
    }


def select_best_for_wheel(tables, reps, K, bundle, need_runs=False):
    """
    Global exact selection on odd folios for ZL (cols 0/1) and IT (cols 2/3):
      - Continuous: best (table_idx, d) maximizing (odd_2w_adm, odd_2w_uniq) [+ tie-break on odd_run_wb, odd_word_wb]
      - Reset: best (table_idx, p0, d) maximizing (odd_w_reset_adm, odd_w_reset_uniq)
    """
    dirs = (1,) if K == 2 else (1, -1)
    if not tables:
        empty_c = {"sel": None, "even_2w": 0, "even_2w_uniq": 0, "even_run": 0, "even_run_uniq": 0, "odd_2w": 0}
        empty_r = {"sel": None, "even_w": 0, "even_w_uniq": 0, "odd_w": 0}
        return {"zl_cont": empty_c, "it_cont": empty_c, "zl_reset": empty_r, "it_reset": empty_r}

    scores_by_d = {d: score_tables_bitpacked(tables, K, d, bundle) for d in dirs}

    out = {}
    for corpus, o_col, e_col, o_lines, e_lines in (
        ("zl", 0, 1, bundle["zl_odd_lines"], bundle["zl_even_lines"]),
        ("it", 2, 3, bundle["it_odd_lines"], bundle["it_even_lines"]),
    ):
        # 1. Continuous selection
        best_key = (-1, -1)
        cands = []
        for d in dirs:
            sc = scores_by_d[d]
            oa = sc["pair_adm"][:, o_col]
            ou = sc["pair_uniq"][:, o_col]
            mx_a = int(oa.max())
            idxs = np.flatnonzero(oa == mx_a)
            mx_u = int(ou[idxs].max())
            key = (mx_a, mx_u)
            if key > best_key:
                best_key = key
                cands = [(int(i), d) for i in idxs if int(ou[i]) == mx_u]
            elif key == best_key:
                cands.extend((int(i), d) for i in idxs if int(ou[i]) == mx_u)

        if len(cands) > 1 and need_runs:
            best_tb = None
            chosen = cands[0]
            for ti, d in cands:
                ev_o = scalar_eval_table_lines(tables[ti], K, d, o_lines)
                tb = (ev_o["runs_adm"], ev_o["words_adm"])
                if best_tb is None or tb > best_tb:
                    best_tb = tb
                    chosen = (ti, d)
        else:
            chosen = cands[0]

        ti, d_best = chosen
        sc = scores_by_d[d_best]
        res_c = {
            "table_idx": ti,
            "d": d_best,
            "rep": reps[ti],
            "sel": f"{reps[ti][0]}/{reps[ti][1]}/d={d_best}/h={reps[ti][2]/10:.1f}",
            "odd_2w": int(sc["pair_adm"][ti, o_col]),
            "odd_2w_uniq": int(sc["pair_uniq"][ti, o_col]),
            "even_2w": int(sc["pair_adm"][ti, e_col]),
            "even_2w_uniq": int(sc["pair_uniq"][ti, e_col]),
            "even_run": 0,
            "even_run_uniq": 0,
        }
        if need_runs:
            ev_e = scalar_eval_table_lines(tables[ti], K, d_best, e_lines)
            assert ev_e["pairs_adm"] == res_c["even_2w"], f"Pair adm mismatch: {ev_e['pairs_adm']} vs {res_c['even_2w']}"
            assert ev_e["pairs_uniq"] == res_c["even_2w_uniq"], f"Pair uniq mismatch: {ev_e['pairs_uniq']} vs {res_c['even_2w_uniq']}"
            res_c["even_run"] = ev_e["runs_adm"]
            res_c["even_run_uniq"] = ev_e["runs_uniq"]
        out[f"{corpus}_cont"] = res_c

        # 2. Reset selection
        best_r_key = (-1, -1)
        chosen_r = (0, 0, dirs[0])
        for d in dirs:
            sc = scores_by_d[d]
            for p0 in range(K):
                oa = sc["reset_adm"][p0, :, o_col]
                ou = sc["reset_uniq"][p0, :, o_col]
                mx_a = int(oa.max())
                idxs = np.flatnonzero(oa == mx_a)
                mx_u = int(ou[idxs].max())
                key = (mx_a, mx_u)
                if key > best_r_key:
                    best_r_key = key
                    best_i = int(idxs[int(np.argmax(ou[idxs]))])
                    chosen_r = (best_i, p0, d)
        ti_r, p0_r, d_r = chosen_r
        sc_r = scores_by_d[d_r]
        out[f"{corpus}_reset"] = {
            "table_idx": ti_r,
            "p0": p0_r,
            "d": d_r,
            "rep": reps[ti_r],
            "sel": f"{reps[ti_r][0]}/{reps[ti_r][1]}/p0={p0_r}/d={d_r}/h={reps[ti_r][2]/10:.1f}",
            "odd_w": int(sc_r["reset_adm"][p0_r, ti_r, o_col]),
            "odd_w_uniq": int(sc_r["reset_uniq"][p0_r, ti_r, o_col]),
            "even_w": int(sc_r["reset_adm"][p0_r, ti_r, e_col]),
            "even_w_uniq": int(sc_r["reset_uniq"][p0_r, ti_r, e_col]),
        }
    return out


def eval_word_order_shuffles(table, K, d, lines, seed_key, n_shuf=N_ORD_SHUF):
    rng = random.Random(det_seed("ord_shuf", seed_key))
    # Precompute word matrices once for all words in lines
    cache = {}
    for ln in lines:
        for w in ln:
            if w not in cache:
                cache[w] = scalar_word_ways(table, K, d, w)

    def score_lines(lns):
        adm = 0
        for ln in lns:
            for i in range(len(ln) - 1):
                wm1 = cache[ln[i]]
                wm2 = cache[ln[i + 1]]
                ok = False
                for p_mid in range(K):
                    if any(wm1[p0][p_mid] for p0 in range(K)) and any(wm2[p_mid][p2] for p2 in range(K)):
                        ok = True
                        break
                if ok:
                    adm += 1
        return adm

    real_s = score_lines(lines)
    shufs = []
    for _ in range(n_shuf):
        shuf_lns = []
        for ln in lines:
            c = list(ln)
            rng.shuffle(c)
            shuf_lns.append(c)
        shufs.append(score_lines(shuf_lns))
    gt = sum(1 for v in shufs if real_s > v)
    return real_s, float(np.mean(shufs)), gt


def check_core_words(table, K, d, p0=None):
    admitted = []
    for cw in CORE_WORDS:
        tw = tok_word(cw)
        wm = scalar_word_ways(table, K, d, tw)
        if p0 is None:
            ok = any(wm[p_in][p_nx] > 0 for p_in in range(K) for p_nx in range(K))
        else:
            ok = any(wm[p0][p_nx] > 0 for p_nx in range(K))
        if ok:
            admitted.append(cw)
    return admitted


# --- Multiprocessing globals (fork) ---
_G = {}


def _worker_part_a_dealt(draw_idx):
    rings_raw = _G["rings_raw"]
    M = _G["M"]
    arms = _G["PINK"]
    rng = random.Random(det_seed("partA_dealt", draw_idx))
    geoms = {r: deal_matched_ring_geom(rings_raw[r], rng) for r in (1, 3)}
    dist_by_ring = {r: precompute_ring_distinct_and_contacts(geoms[r], M)[1] for r in (1, 3)}
    counts = {}
    for cname, arm_rings, ptr_idxs in CONFIGS:
        for mode in MODES:
            counts[(cname, mode)] = count_rev_cfg(dist_by_ring, arms, arm_rings, ptr_idxs, mode)
    return counts


def _worker_part_a_pert(draw_idx):
    dist_real = _G["dist_real"]
    rng = random.Random(det_seed("partA_pert", draw_idx))
    arms = tuple(rng.randrange(A) for _ in range(4))
    counts = {}
    for cname, arm_rings, ptr_idxs in CONFIGS:
        for mode in MODES:
            counts[(cname, mode)] = count_rev_cfg(dist_real, arms, arm_rings, ptr_idxs, mode)
    return counts


def _worker_part_b_dealt(draw_idx):
    rings_raw = _G["rings_raw"]
    M = _G["M"]
    arms = _G["PINK"]
    bundle = _G["bundle"]
    active_pairs = _G["active_pairs"]
    rng = random.Random(det_seed("partB_dealt", draw_idx))
    geoms = {r: deal_matched_ring_geom(rings_raw[r], rng) for r in (1, 3)}
    contacts_by_ring = {}
    dist_by_ring = {}
    for r in (1, 3):
        c, d = precompute_ring_distinct_and_contacts(geoms[r], M)
        contacts_by_ring[r] = c
        dist_by_ring[r] = d
    res = {}
    for cname, arm_rings, ptr_idxs, mode in active_pairs:
        K = len(arm_rings)
        _, tables, reps, _ = extract_unique_tables(geoms, contacts_by_ring, dist_by_ring, arms, arm_rings, ptr_idxs, mode)
        sel = select_best_for_wheel(tables, reps, K, bundle, need_runs=False)
        res[(cname, mode)] = (
            sel["zl_cont"]["even_2w"],
            sel["it_cont"]["even_2w"],
            sel["zl_reset"]["even_w"],
            sel["it_reset"]["even_w"],
        )
    return res


def _worker_part_b_pert(draw_idx):
    geoms = _G["geoms_real"]
    contacts_by_ring = _G["contacts_real"]
    dist_by_ring = _G["dist_real"]
    bundle = _G["bundle"]
    active_pairs = _G["active_pairs"]
    rng = random.Random(det_seed("partB_pert", draw_idx))
    arms = tuple(rng.randrange(A) for _ in range(4))
    res = {}
    spot_ord = {}
    for cname, arm_rings, ptr_idxs, mode in active_pairs:
        K = len(arm_rings)
        _, tables, reps, _ = extract_unique_tables(geoms, contacts_by_ring, dist_by_ring, arms, arm_rings, ptr_idxs, mode)
        sel = select_best_for_wheel(tables, reps, K, bundle, need_runs=False)
        res[(cname, mode)] = (
            sel["zl_cont"]["even_2w"],
            sel["it_cont"]["even_2w"],
            sel["zl_reset"]["even_w"],
            sel["it_reset"]["even_w"],
        )
        if draw_idx < 5 and sel["zl_cont"]["sel"] is not None:
            ti = sel["zl_cont"]["table_idx"]
            d_b = sel["zl_cont"]["d"]
            r_s, m_s, gt_s = eval_word_order_shuffles(
                tables[ti], K, d_b, bundle["zl_even_lines"], f"pert_{draw_idx}_{cname}_{mode}"
            )
            spot_ord[(cname, mode)] = (r_s, m_s, gt_s)
    return res, spot_ord


def _worker_plant_null(args):
    kind, draw_idx = args
    rings_raw = _G["rings_raw"]
    M = _G["M"]
    arm_rings = _G["plant_arm_rings"]
    ptr_idxs = _G["plant_ptr_idxs"]
    mode = _G["plant_mode"]
    K = len(arm_rings)
    bundle_cont = _G["plant_bundle_cont"]
    bundle_reset = _G["plant_bundle_reset"]

    if kind == "dealt":
        rng = random.Random(det_seed("plant_dealt", draw_idx))
        arms = _G["PINK"]
        geoms = {r: deal_matched_ring_geom(rings_raw[r], rng) for r in (1, 3)}
        contacts_by_ring = {}
        dist_by_ring = {}
        for r in (1, 3):
            c, d = precompute_ring_distinct_and_contacts(geoms[r], M)
            contacts_by_ring[r] = c
            dist_by_ring[r] = d
    else:
        rng = random.Random(det_seed("plant_pert", draw_idx))
        arms = tuple(rng.randrange(A) for _ in range(4))
        geoms = _G["geoms_real"]
        contacts_by_ring = _G["contacts_real"]
        dist_by_ring = _G["dist_real"]

    _, tables, reps, _ = extract_unique_tables(geoms, contacts_by_ring, dist_by_ring, arms, arm_rings, ptr_idxs, mode)
    sel_c = select_best_for_wheel(tables, reps, K, bundle_cont, need_runs=True)["zl_cont"]
    sel_r = select_best_for_wheel(tables, reps, K, bundle_reset, need_runs=False)["zl_reset"]
    return (
        kind,
        sel_c["even_2w"],
        sel_c["even_2w_uniq"],
        sel_c["even_run"],
        sel_r["even_w"],
        sel_r["even_w_uniq"],
    )


def generate_plant_cont(ordered_table, K, oov_lines, seed_key):
    rng = random.Random(det_seed("plant_gen_cont", seed_key))

    def make_split(n_lines):
        lines = []
        wheel_lines_with_p0 = []
        for i in range(n_lines):
            if i < int(n_lines * 0.7):
                n_turns = rng.randint(7, 10)
                n_words = rng.randint(3, 5)
                # Partition n_turns into n_words positive integers
                cuts = sorted(rng.sample(range(1, n_turns), n_words - 1))
                bounds = [0] + cuts + [n_turns]
                p0 = rng.randrange(K)
                p = p0
                ws = []
                for a, b in zip(bounds[:-1], bounds[1:]):
                    toks = []
                    for _ in range(b - a):
                        x = rng.randrange(17)
                        toks.extend(ordered_table[p][x])
                        p = (p + 1) % K
                    ws.append(tuple(toks))
                lines.append(ws)
                wheel_lines_with_p0.append((ws, p0))
            else:
                lines.append(list(rng.choice(oov_lines)))
        rng.shuffle(lines)
        return lines, wheel_lines_with_p0

    odd_lns, w_odd = make_split(500)
    even_lns, w_even = make_split(500)
    return odd_lns, even_lns, w_odd + w_even


def generate_plant_reset(ordered_table, K, oov_lines, seed_key):
    rng = random.Random(det_seed("plant_gen_reset", seed_key))

    def make_split(n_lines):
        lines = []
        for i in range(n_lines):
            if i < int(n_lines * 0.7):
                n_words = rng.randint(3, 5)
                ws = []
                for _ in range(n_words):
                    n_turns = rng.randint(2, 3)
                    p = 0
                    toks = []
                    for _ in range(n_turns):
                        x = rng.randrange(17)
                        toks.extend(ordered_table[p][x])
                        p = (p + 1) % K
                    ws.append(tuple(toks))
                lines.append(ws)
            else:
                lines.append(list(rng.choice(oov_lines)))
        rng.shuffle(lines)
        return lines

    return make_split(500), make_split(500)


def main():
    t0 = time.time()
    rings_raw = angle.load()
    M = np.array(rings_raw[2].middles, dtype=np.int64).reshape(4, 17)
    pink = tuple(int(m[0]) for t, m in zip(rings_raw[2].texts, rings_raw[2].middles) if t == "v")
    assert pink == (3297, 651, 1550, 2355)
    geoms_real = {r: build_ring_geom(rings_raw[r]) for r in (1, 3)}
    contacts_real = {}
    dist_real = {}
    for r in (1, 3):
        c, d = precompute_ring_distinct_and_contacts(geoms_real[r], M)
        contacts_real[r] = c
        dist_real[r] = d

    # 1. Built-in sanity check: reproduce I622 to_end counts exactly
    n_half_r1_to_end = count_rev_cfg(dist_real, pink, (1, 1), (0, 2), "to_end")
    n_r1x4_to_end = count_rev_cfg(dist_real, pink, (1, 1, 1, 1), (0, 1, 2, 3), "to_end")
    print(f"[Sanity I622 to_end] Half_R1_02={n_half_r1_to_end} (expected 211), R1x4={n_r1x4_to_end} (expected 1)", flush=True)
    assert n_half_r1_to_end == 211, f"Expected 211, got {n_half_r1_to_end}"
    assert n_r1x4_to_end == 1, f"Expected 1, got {n_r1x4_to_end}"

    # Load Currier B corpora
    zl_odd, zl_even = load_currier_b("zl")
    it_odd, it_even = load_currier_b("it")
    bundle = build_corpus_bundle(zl_odd, zl_even, it_odd, it_even)
    print(
        f"Loaded B (Xch, excl f57v/f66r): ZL odd_2w={bundle['n_zl_odd_p']} even_2w={bundle['n_zl_even_p']} "
        f"even_w={bundle['n_zl_even_w']} even_run={len(zl_even)} | IT even_2w={bundle['n_it_even_p']} "
        f"even_w={bundle['n_it_even_w']} even_run={len(it_even)}",
        flush=True,
    )

    # 2. Built-in sanity check: verify 64-table uint64 bitpacked (seen1, seen2) DP vs scalar DP on 500 pairs x 70 tables
    _, test_tabs, _, _ = extract_unique_tables(geoms_real, contacts_real, dist_real, pink, (1, 1), (0, 2), "to_end")
    sub_tabs = test_tabs[:70]
    sub_lines = zl_odd[:80]
    sub_pairs, sub_words = lines_to_pairs_and_words(sub_lines)
    # Trim to exact 500 pairs if longer
    sub_lines_500 = []
    acc_p = 0
    for ln in zl_odd:
        sub_lines_500.append(ln)
        acc_p += max(0, len(ln) - 1)
        if acc_p >= 500:
            break
    sub_bundle = build_corpus_bundle(sub_lines_500, sub_lines_500[:10], sub_lines_500[:10], sub_lines_500[:10])
    sc_bp = score_tables_bitpacked(sub_tabs, 2, 1, sub_bundle)
    best_p_adm = 0
    for ti, tab in enumerate(sub_tabs):
        ev = scalar_eval_table_lines(tab, 2, 1, sub_lines_500)
        assert ev["pairs_adm"] == int(sc_bp["pair_adm"][ti, 0]), f"Bitpack pair_adm mismatch on t={ti}"
        assert ev["pairs_uniq"] == int(sc_bp["pair_uniq"][ti, 0]), f"Bitpack pair_uniq mismatch on t={ti}"
        if ev["pairs_adm"] > best_p_adm:
            best_p_adm = ev["pairs_adm"]
        for p0 in range(2):
            ev_r = scalar_eval_table_lines(tab, 2, 1, sub_lines_500, fixed_p0=p0)
            assert ev_r["words_adm"] == int(sc_bp["reset_adm"][p0, ti, 0]), f"Bitpack reset_adm mismatch t={ti} p0={p0}"
            assert ev_r["words_uniq"] == int(sc_bp["reset_uniq"][p0, ti, 0]), f"Bitpack reset_uniq mismatch t={ti} p0={p0}"
    print(
        f"[Sanity Bitpacked (seen1,seen2) DP] 100% exact match with scalar DP on {sub_bundle['n_zl_odd_p']} pairs x {len(sub_tabs)} tables "
        f"(both adm & uniq, continuous & word-reset; best_pair_adm={best_p_adm}).",
        flush=True,
    )

    # Set multiprocessing globals
    _G["rings_raw"] = rings_raw
    _G["M"] = M
    _G["PINK"] = pink
    _G["geoms_real"] = geoms_real
    _G["contacts_real"] = contacts_real
    _G["dist_real"] = dist_real
    _G["bundle"] = bundle

    # === PART A: Item-Bounded Reversibility Geometry (100x nulls) ===
    tA = time.time()
    real_counts = {}
    real_tables = {}
    for cname, arm_rings, ptr_idxs in CONFIGS:
        for mode in MODES:
            n_rev, tabs, reps, first_ord = extract_unique_tables(
                geoms_real, contacts_real, dist_real, pink, arm_rings, ptr_idxs, mode
            )
            real_counts[(cname, mode)] = n_rev
            real_tables[(cname, mode)] = (n_rev, tabs, reps, first_ord)

    ctx = mp.get_context("fork")
    with ctx.Pool(N_WORKERS) as pool:
        dealt_a = pool.map(_worker_part_a_dealt, range(N_NULL_A))
        pert_a = pool.map(_worker_part_a_pert, range(N_NULL_A))

    print(f"\n=== PART A: ITEM-BOUNDED REVERSIBILITY GEOMETRY ({N_NULL_A}x NULLS, {time.time()-tA:.1f}s) ===", flush=True)
    geom_rows = []
    for cname, arm_rings, ptr_idxs in CONFIGS:
        for mode in MODES:
            r_val = real_counts[(cname, mode)]
            u_val = len(real_tables[(cname, mode)][1])
            d_vals = [d[(cname, mode)] for d in dealt_a]
            p_vals = [p[(cname, mode)] for p in pert_a]
            d_gt = sum(1 for v in d_vals if v > r_val)
            d_eq = sum(1 for v in d_vals if v == r_val)
            p_gt = sum(1 for v in p_vals if v > r_val)
            d_mean = float(np.mean(d_vals))
            d_med = float(np.median(d_vals))
            p_mean = float(np.mean(p_vals))
            p_med = float(np.median(p_vals))
            print(
                f"  {cname:13s} {mode:10s} | real={r_val:4d} (u={u_val:4d}) | "
                f"DEALT>real {d_gt:3d}/100 (eq={d_eq:2d}, mean={d_mean:6.1f}, med={d_med:6.1f}, max={max(d_vals):4d}) | "
                f"PERT>real {p_gt:3d}/100 (mean={p_mean:6.1f}, med={p_med:6.1f})",
                flush=True,
            )
            geom_rows.append(
                {
                    "config": cname,
                    "arm_rings": ",".join(map(str, arm_rings)),
                    "ptr_idxs": ",".join(map(str, ptr_idxs)),
                    "mode": mode,
                    "real_n_rev": r_val,
                    "real_n_uniq": u_val,
                    "dealt_gt_real": d_gt,
                    "dealt_eq_real": d_eq,
                    "dealt_mean": f"{d_mean:.1f}",
                    "dealt_med": f"{d_med:.1f}",
                    "dealt_min": min(d_vals),
                    "dealt_max": max(d_vals),
                    "pert_gt_real": p_gt,
                    "pert_mean": f"{p_mean:.1f}",
                    "pert_med": f"{p_med:.1f}",
                    "pert_min": min(p_vals),
                    "pert_max": max(p_vals),
                }
            )

    geom_tsv = os.path.join(OUT_DIR, "item_bounded_geometry.tsv")
    with open(geom_tsv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(geom_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(geom_rows)

    # === PART B: Out-of-Sample Currier B Evaluation (50x nulls) ===
    tB = time.time()
    active_pairs = []
    for cname, arm_rings, ptr_idxs in CONFIGS:
        for mode in MODES:
            if real_counts[(cname, mode)] > 0:
                active_pairs.append((cname, arm_rings, ptr_idxs, mode))
    _G["active_pairs"] = active_pairs

    real_b = {}
    real_ord = {}
    real_core = {}
    for cname, arm_rings, ptr_idxs, mode in active_pairs:
        K = len(arm_rings)
        _, tabs, reps, _ = real_tables[(cname, mode)]
        sel = select_best_for_wheel(tabs, reps, K, bundle, need_runs=True)
        real_b[(cname, mode)] = sel
        # Word-order shuffles on ZL and IT
        z_ti = sel["zl_cont"]["table_idx"]
        z_d = sel["zl_cont"]["d"]
        i_ti = sel["it_cont"]["table_idx"]
        i_d = sel["it_cont"]["d"]
        real_ord[(cname, mode)] = (
            eval_word_order_shuffles(tabs[z_ti], K, z_d, bundle["zl_even_lines"], f"real_zl_{cname}_{mode}"),
            eval_word_order_shuffles(tabs[i_ti], K, i_d, bundle["it_even_lines"], f"real_it_{cname}_{mode}"),
        )
        # Core words admitted under reset selection
        zr_ti = sel["zl_reset"]["table_idx"]
        zr_p0 = sel["zl_reset"]["p0"]
        zr_d = sel["zl_reset"]["d"]
        real_core[(cname, mode)] = check_core_words(tabs[zr_ti], K, zr_d, p0=zr_p0)

    with ctx.Pool(N_WORKERS) as pool:
        dealt_b = pool.map(_worker_part_b_dealt, range(N_NULL_B))
        pert_b_all = pool.map(_worker_part_b_pert, range(N_NULL_B))

    pert_b = [x[0] for x in pert_b_all]
    spot5_ord = defaultdict(list)
    for _, sord in pert_b_all[:5]:
        for key, tup in sord.items():
            spot5_ord[key].append(tup)

    print(f"\n=== PART B: ITEM-BOUNDED CURRIER B EVALUATION ({N_NULL_B}x NULLS, {time.time()-tB:.1f}s) ===", flush=True)
    currier_rows = []
    for cname, arm_rings, ptr_idxs in CONFIGS:
        for mode in MODES:
            n_rev, tabs, reps, _ = real_tables[(cname, mode)]
            if n_rev == 0:
                print(f"  {cname:13s} {mode:10s} | n_rev=0 (skipped)", flush=True)
                currier_rows.append(
                    {
                        "config": cname,
                        "mode": mode,
                        "n_rev": 0,
                        "n_uniq": 0,
                        "zl_cont_sel": "NONE",
                        "zl_even_2w": 0,
                        "zl_even_2w_pct": "0.00",
                        "zl_even_2w_uniq": 0,
                        "zl_even_run": 0,
                        "zl_ord_shuf": "0.0",
                        "zl_gt_ord": "0/20",
                        "dealt_zl_2w_mean": "-",
                        "gt_dealt_zl_2w": "-",
                        "pert_zl_2w_mean": "-",
                        "gt_pert_zl_2w": "-",
                        "it_even_2w": 0,
                        "it_gt_ord": "0/20",
                        "gt_dealt_it_2w": "-",
                        "gt_pert_it_2w": "-",
                        "zl_reset_sel": "NONE",
                        "zl_even_reset": 0,
                        "zl_even_reset_pct": "0.00",
                        "zl_even_reset_uniq": 0,
                        "dealt_zl_reset_mean": "-",
                        "gt_dealt_zl_reset": "-",
                        "pert_zl_reset_mean": "-",
                        "gt_pert_zl_reset": "-",
                        "it_even_reset": 0,
                        "gt_dealt_it_reset": "-",
                        "gt_pert_it_reset": "-",
                        "core_reset_zl": "",
                        "pert_spot5_ord": "",
                    }
                )
                continue

            sel = real_b[(cname, mode)]
            zc, ic = sel["zl_cont"], sel["it_cont"]
            zr, ir = sel["zl_reset"], sel["it_reset"]
            (z_os, z_om, z_ogt), (i_os, i_om, i_ogt) = real_ord[(cname, mode)]
            assert z_os == zc["even_2w"] and i_os == ic["even_2w"]

            d_z2 = [d[(cname, mode)][0] for d in dealt_b]
            d_i2 = [d[(cname, mode)][1] for d in dealt_b]
            d_zr = [d[(cname, mode)][2] for d in dealt_b]
            d_ir = [d[(cname, mode)][3] for d in dealt_b]

            p_z2 = [p[(cname, mode)][0] for p in pert_b]
            p_i2 = [p[(cname, mode)][1] for p in pert_b]
            p_zr = [p[(cname, mode)][2] for p in pert_b]
            p_ir = [p[(cname, mode)][3] for p in pert_b]

            gt_dz2 = sum(1 for v in d_z2 if zc["even_2w"] > v)
            gt_pz2 = sum(1 for v in p_z2 if zc["even_2w"] > v)
            gt_di2 = sum(1 for v in d_i2 if ic["even_2w"] > v)
            gt_pi2 = sum(1 for v in p_i2 if ic["even_2w"] > v)

            gt_dzr = sum(1 for v in d_zr if zr["even_w"] > v)
            gt_pzr = sum(1 for v in p_zr if zr["even_w"] > v)
            gt_dir = sum(1 for v in d_ir if ir["even_w"] > v)
            gt_pir = sum(1 for v in p_ir if ir["even_w"] > v)

            s5_str = "; ".join(f"{r}/{m:.0f}({g}/20)" for r, m, g in spot5_ord[(cname, mode)])
            z2_pct = 100.0 * zc["even_2w"] / bundle["n_zl_even_p"]
            zr_pct = 100.0 * zr["even_w"] / bundle["n_zl_even_w"]

            print(
                f"  {cname:13s} {mode:10s} | n={n_rev:4d}(u={len(tabs):4d}) | "
                f"CONT ZL 2w={zc['even_2w']:4d}({z2_pct:5.2f}%, u={zc['even_2w_uniq']:4d}, run={zc['even_run']:2d}, "
                f"ord {z_ogt:2d}/20 vs {z_om:6.1f}) dealt={gt_dz2:2d}/50({np.mean(d_z2):6.1f}) pert={gt_pz2:2d}/50({np.mean(p_z2):6.1f}) | "
                f"IT 2w={ic['even_2w']:4d} d={gt_di2:2d} p={gt_pi2:2d} | "
                f"RESET ZL w={zr['even_w']:4d}({zr_pct:5.2f}%, u={zr['even_w_uniq']:4d}) "
                f"d={gt_dzr:2d}/50({np.mean(d_zr):6.1f}) p={gt_pzr:2d}/50({np.mean(p_zr):6.1f}) | "
                f"IT w={ir['even_w']:4d} d={gt_dir:2d} p={gt_pir:2d}",
                flush=True,
            )
            if s5_str:
                print(f"      spot-5 PERT ord: {s5_str}", flush=True)

            currier_rows.append(
                {
                    "config": cname,
                    "mode": mode,
                    "n_rev": n_rev,
                    "n_uniq": len(tabs),
                    "zl_cont_sel": zc["sel"],
                    "zl_even_2w": zc["even_2w"],
                    "zl_even_2w_pct": f"{z2_pct:.2f}",
                    "zl_even_2w_uniq": zc["even_2w_uniq"],
                    "zl_even_run": zc["even_run"],
                    "zl_ord_shuf": f"{z_om:.1f}",
                    "zl_gt_ord": f"{z_ogt}/20",
                    "dealt_zl_2w_mean": f"{np.mean(d_z2):.1f}",
                    "gt_dealt_zl_2w": f"{gt_dz2}/50",
                    "pert_zl_2w_mean": f"{np.mean(p_z2):.1f}",
                    "gt_pert_zl_2w": f"{gt_pz2}/50",
                    "it_even_2w": ic["even_2w"],
                    "it_gt_ord": f"{i_ogt}/20",
                    "gt_dealt_it_2w": f"{gt_di2}/50",
                    "gt_pert_it_2w": f"{gt_pi2}/50",
                    "zl_reset_sel": zr["sel"],
                    "zl_even_reset": zr["even_w"],
                    "zl_even_reset_pct": f"{zr_pct:.2f}",
                    "zl_even_reset_uniq": zr["even_w_uniq"],
                    "dealt_zl_reset_mean": f"{np.mean(d_zr):.1f}",
                    "gt_dealt_zl_reset": f"{gt_dzr}/50",
                    "pert_zl_reset_mean": f"{np.mean(p_zr):.1f}",
                    "gt_pert_zl_reset": f"{gt_pzr}/50",
                    "it_even_reset": ir["even_w"],
                    "gt_dealt_it_reset": f"{gt_dir}/50",
                    "gt_pert_it_reset": f"{gt_pir}/50",
                    "core_reset_zl": ",".join(real_core[(cname, mode)]),
                    "pert_spot5_ord": s5_str,
                }
            )

    # === PART C: Calibrated Positive Planted Controls ===
    tP = time.time()
    plant_choice = None
    for cand_cfg, cand_mode in (
        ("Half_R1_R3_02", "head_tail"),
        ("Half_R1_02", "head_tail"),
        ("Half_R1_02", "to_end"),
    ):
        if real_counts[(cand_cfg, cand_mode)] > 0:
            plant_choice = (cand_cfg, cand_mode)
            break
    assert plant_choice is not None, "No valid plant config found"
    p_cname, p_mode = plant_choice
    p_arm_rings, p_ptr_idxs = [(ar, pi) for cn, ar, pi in CONFIGS if cn == p_cname][0]
    p_K = len(p_arm_rings)
    _, p_tabs, p_reps, p_first_ord = real_tables[plant_choice]
    p_rep, p_ordered_table = p_first_ord
    p_sorted_key = tuple(tuple(sorted(slot)) for slot in p_ordered_table)

    p_cont_odd, p_cont_even, w_lines_p0 = generate_plant_cont(p_ordered_table, p_K, zl_odd, f"{p_cname}_{p_mode}")
    p_reset_odd, p_reset_even = generate_plant_reset(p_ordered_table, p_K, zl_odd, f"{p_cname}_{p_mode}")

    # Measure exact unique_parse rate on 700 generated wheel lines given p0
    uniq_ok = 0
    for ws, p0 in w_lines_p0:
        ev = scalar_eval_table_lines(p_sorted_key, p_K, 1, [ws], fixed_p0=p0)
        if ev["runs_uniq"] == 1:
            uniq_ok += 1
    up_rate = 100.0 * uniq_ok / len(w_lines_p0)
    print(
        f"\n[Plant Setup] {p_cname}/{p_mode} rep={p_rep[0]}/{p_rep[1]}/h={p_rep[2]/10:.1f} deg | "
        f"unique_parse given p0: {uniq_ok}/{len(w_lines_p0)} ({up_rate:.2f}%)",
        flush=True,
    )

    p_bundle_cont = build_corpus_bundle(p_cont_odd, p_cont_even, p_cont_odd[:5], p_cont_even[:5])
    p_bundle_reset = build_corpus_bundle(p_reset_odd, p_reset_even, p_reset_odd[:5], p_reset_even[:5])

    real_pc = select_best_for_wheel(p_tabs, p_reps, p_K, p_bundle_cont, need_runs=True)["zl_cont"]
    real_pr = select_best_for_wheel(p_tabs, p_reps, p_K, p_bundle_reset, need_runs=False)["zl_reset"]
    pc_rec_exact = (p_tabs[real_pc["table_idx"]] == p_sorted_key)
    pr_rec_exact = (p_tabs[real_pr["table_idx"]] == p_sorted_key) and (real_pr["p0"] == 0)
    pc_os, pc_om, pc_ogt = eval_word_order_shuffles(
        p_tabs[real_pc["table_idx"]], p_K, real_pc["d"], p_cont_even, "plant_cont_ord"
    )

    _G["plant_arm_rings"] = p_arm_rings
    _G["plant_ptr_idxs"] = p_ptr_idxs
    _G["plant_mode"] = p_mode
    _G["plant_bundle_cont"] = p_bundle_cont
    _G["plant_bundle_reset"] = p_bundle_reset

    jobs = [("dealt", i) for i in range(N_NULL_B)] + [("pert", i) for i in range(N_NULL_B)]
    with ctx.Pool(N_WORKERS) as pool:
        p_nulls = pool.map(_worker_plant_null, jobs)

    pd_c = [x for x in p_nulls if x[0] == "dealt"]
    pp_c = [x for x in p_nulls if x[0] == "pert"]

    gt_pd_2w = sum(1 for x in pd_c if real_pc["even_2w"] > x[1])
    gt_pp_2w = sum(1 for x in pp_c if real_pc["even_2w"] > x[1])
    gt_pd_2u = sum(1 for x in pd_c if real_pc["even_2w_uniq"] > x[2])
    gt_pp_2u = sum(1 for x in pp_c if real_pc["even_2w_uniq"] > x[2])
    gt_pd_rn = sum(1 for x in pd_c if real_pc["even_run"] > x[3])
    gt_pp_rn = sum(1 for x in pp_c if real_pc["even_run"] > x[3])

    gt_pd_rw = sum(1 for x in pd_c if real_pr["even_w"] > x[4])
    gt_pp_rw = sum(1 for x in pp_c if real_pr["even_w"] > x[4])
    gt_pd_ru = sum(1 for x in pd_c if real_pr["even_w_uniq"] > x[5])
    gt_pp_ru = sum(1 for x in pp_c if real_pr["even_w_uniq"] > x[5])

    print(
        f"  PLANT_IB_CONT ({time.time()-tP:.1f}s) | rec={real_pc['sel']} exact={pc_rec_exact} | "
        f"2w={real_pc['even_2w']}/{p_bundle_cont['n_zl_even_p']} (u={real_pc['even_2w_uniq']}, ord {pc_ogt}/20 vs {pc_om:.1f}) "
        f"dealt={gt_pd_2w}/50({np.mean([x[1] for x in pd_c]):.1f}) pert={gt_pp_2w}/50({np.mean([x[1] for x in pp_c]):.1f}) | "
        f"uniq d={gt_pd_2u}/50 p={gt_pp_2u}/50 | run={real_pc['even_run']}/500 "
        f"d={gt_pd_rn}/50({np.mean([x[3] for x in pd_c]):.1f}) p={gt_pp_rn}/50({np.mean([x[3] for x in pp_c]):.1f})",
        flush=True,
    )
    print(
        f"  PLANT_IB_RESET | rec={real_pr['sel']} exact={pr_rec_exact} | "
        f"w={real_pr['even_w']}/{p_bundle_reset['n_zl_even_w']} (u={real_pr['even_w_uniq']}) "
        f"dealt={gt_pd_rw}/50({np.mean([x[4] for x in pd_c]):.1f}) pert={gt_pp_rw}/50({np.mean([x[4] for x in pp_c]):.1f}) | "
        f"uniq d={gt_pd_ru}/50 p={gt_pp_ru}/50",
        flush=True,
    )

    currier_rows.append(
        {
            "config": f"PLANT_IB_CONT({p_cname})",
            "mode": f"{p_mode}|up={up_rate:.1f}%",
            "n_rev": real_counts[plant_choice],
            "n_uniq": len(p_tabs),
            "zl_cont_sel": f"{real_pc['sel']}|exact={pc_rec_exact}",
            "zl_even_2w": real_pc["even_2w"],
            "zl_even_2w_pct": f"{100.0 * real_pc['even_2w'] / p_bundle_cont['n_zl_even_p']:.2f}",
            "zl_even_2w_uniq": real_pc["even_2w_uniq"],
            "zl_even_run": real_pc["even_run"],
            "zl_ord_shuf": f"{pc_om:.1f}",
            "zl_gt_ord": f"{pc_ogt}/20",
            "dealt_zl_2w_mean": f"{np.mean([x[1] for x in pd_c]):.1f}",
            "gt_dealt_zl_2w": f"{gt_pd_2w}/50",
            "pert_zl_2w_mean": f"{np.mean([x[1] for x in pp_c]):.1f}",
            "gt_pert_zl_2w": f"{gt_pp_2w}/50",
            "it_even_2w": real_pc["even_2w_uniq"],
            "it_gt_ord": f"run_d={gt_pd_rn}/50,p={gt_pp_rn}/50",
            "gt_dealt_it_2w": f"u:{gt_pd_2u}/50",
            "gt_pert_it_2w": f"u:{gt_pp_2u}/50",
            "zl_reset_sel": f"{real_pr['sel']}|exact={pr_rec_exact}",
            "zl_even_reset": real_pr["even_w"],
            "zl_even_reset_pct": f"{100.0 * real_pr['even_w'] / p_bundle_reset['n_zl_even_w']:.2f}",
            "zl_even_reset_uniq": real_pr["even_w_uniq"],
            "dealt_zl_reset_mean": f"{np.mean([x[4] for x in pd_c]):.1f}",
            "gt_dealt_zl_reset": f"{gt_pd_rw}/50",
            "pert_zl_reset_mean": f"{np.mean([x[4] for x in pp_c]):.1f}",
            "gt_pert_zl_reset": f"{gt_pp_rw}/50",
            "it_even_reset": real_pr["even_w_uniq"],
            "gt_dealt_it_reset": f"u:{gt_pd_ru}/50",
            "gt_pert_it_reset": f"u:{gt_pp_ru}/50",
            "core_reset_zl": "",
            "pert_spot5_ord": "",
        }
    )

    cur_tsv = os.path.join(OUT_DIR, "item_bounded_currier_b.tsv")
    with open(cur_tsv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(currier_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(currier_rows)

    print(f"\nDone in {time.time()-t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
