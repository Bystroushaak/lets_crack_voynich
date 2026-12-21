"""
Simultaneous radial two-disc (12|34) ray composition (R1+R4 and R1+R3)
on exact 0.1-deg Ring-2 rays across all 3,600 relative rotations Delta (I627).

Follows pre-registered plan.md (commit a5065363) with zero parameter deviations.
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

PAIRS = [
    ("R1_R4", 4),
    ("R1_R3", 3),
]
MODES = ("c1_c1", "c2_c1", "c1_c2", "head_tail_ray")
CORE_WORDS = ("qokee", "qokeedy", "shedy", "chedy", "qokaiin", "daiin")


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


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
    signs = tuple(signs)
    mid = np.array([v for m in middles_items for v in m], dtype=np.int64)
    near = np.argmin(np.abs((CELLS[:, None] - mid + A // 2) % A - A // 2), axis=1).astype(np.int32)
    N = len(signs)
    p1 = [(signs[j],) for j in range(N)]
    p2 = [tuple(signs[(j + t) % N] for t in range(2)) for j in range(N)]
    return {
        "signs": signs,
        "mid": mid,
        "near": near,
        "N": N,
        "p1": p1,
        "p2": p2,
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


def mode_piece_keys(mode):
    if mode == "c1_c1":
        return "p1", "p1"
    if mode == "c2_c1":
        return "p2", "p1"
    if mode == "c1_c2":
        return "p1", "p2"
    if mode == "head_tail_ray":
        return "from_start", "to_end"
    raise ValueError(mode)


def precompute_twodisc_dist(geom_out, geom_in, M, mode):
    """
    Outer disc 12 fixed at Delta_out = 0: out_contacts[q, x] = near_out[M[q, x]] (4, 17).
    Inner disc 34 rotates by Delta in 0..3599: in_contacts[Delta, q, x] = near_in[(M[q, x] + Delta) % A] (3600, 4, 17).
    Returns:
      out_c: (4, 17)
      in_c: (3600, 4, 17)
      dist: (4, 3600) int32 number of distinct concatenated outputs in quadrant q at inner shift Delta.
    """
    ok_key, ik_key = mode_piece_keys(mode)
    out_c = geom_out["near"][M]  # (4, 17)
    rel_in = (CELLS[:, None, None] + M[None, :, :]) % A
    in_c = geom_in["near"][rel_in]  # (3600, 4, 17)

    # Note: two concatenated tuples (a1 + b1) and (a2 + b2) can be identical even if (a1, b1) != (a2, b2)
    # when mode == 'head_tail_ray' (variable lengths)!
    # For fixed-width modes (c1_c1, c2_c1, c1_c2), (a1 + b1) == (a2 + b2) iff a1 == a2 and b1 == b2.
    out_pcs = geom_out[ok_key]
    in_pcs = geom_in[ik_key]

    if mode != "head_tail_ray":
        um_o = {}
        o_ids = np.array([um_o.setdefault(t, len(um_o)) for t in out_pcs], dtype=np.int32)
        um_i = {}
        i_ids = np.array([um_i.setdefault(t, len(um_i)) for t in in_pcs], dtype=np.int32)
        K_i = len(um_i) + 1
        dist = np.empty((4, A), dtype=np.int32)
        for q in range(4):
            comb = o_ids[out_c[q]][None, :] * K_i + i_ids[in_c[:, q, :]]  # (3600, 17)
            s = np.sort(comb, axis=1)
            dist[q] = 1 + np.count_nonzero(np.diff(s, axis=1), axis=1)
        return out_c, in_c, dist

    # For head_tail_ray: map every possible concatenated string (o_j + i_k) to an integer ID!
    # Distinct outer pieces per quadrant is <= 17, distinct inner pieces <= N_in (60 or 125).
    # Build (N_out_used, N_in) ID matrix directly!
    dist = np.empty((4, A), dtype=np.int32)
    for q in range(4):
        oc_q = out_c[q]  # (17,)
        ic_q = in_c[:, q, :]  # (3600, 17)
        umap = {}
        pair_id = np.empty((17, geom_in["N"]), dtype=np.int32)
        for x in range(17):
            op = out_pcs[int(oc_q[x])]
            for j in range(geom_in["N"]):
                pair_id[x, j] = umap.setdefault(op + in_pcs[j], len(umap))
        comb = pair_id[np.arange(17)[None, :], ic_q]  # (3600, 17)
        s = np.sort(comb, axis=1)
        dist[q] = 1 + np.count_nonzero(np.diff(s, axis=1), axis=1)
    return out_c, in_c, dist


def extract_unique_ray_tables(geom_out, geom_in, out_c, in_c, dist, shifts, mode):
    """
    Extract all unique reversible 4-quadrant tables across Delta in 0..3599.
    Returns (n_rev, miss0, miss2deg, unique_tables, reps, ordered_first).
    """
    ok = np.ones(A, dtype=bool)
    miss = np.zeros(A, dtype=np.int32)
    for q in range(4):
        d_arr = np.roll(dist[q], -shifts[q])
        ok &= (d_arr == 17)
        miss += (17 - d_arr)
    miss0 = int(miss[0])
    win_idx = np.concatenate([np.arange(0, 21), np.arange(A - 20, A)])
    miss2 = int(miss[win_idx].min())

    deltas = np.flatnonzero(ok)
    n_rev = len(deltas)
    if n_rev == 0:
        return 0, miss0, miss2, [], [], None

    ok_key, ik_key = mode_piece_keys(mode)
    out_pcs = geom_out[ok_key]
    in_pcs = geom_in[ik_key]

    seen = {}
    unique_tables = []
    reps = []
    ordered_first = None

    for dl in deltas.tolist():
        slots_sorted = []
        slots_ordered = []
        for q in range(4):
            d_eff = (dl + shifts[q]) % A
            oc_q = out_c[q]
            ic_q = in_c[d_eff, q]
            row = tuple(out_pcs[int(oc_q[x])] + in_pcs[int(ic_q[x])] for x in range(17))
            slots_ordered.append(row)
            slots_sorted.append(tuple(sorted(row)))
        key = tuple(slots_sorted)
        if ordered_first is None:
            ordered_first = (dl, tuple(slots_ordered))
        if key not in seen:
            seen[key] = len(unique_tables)
            unique_tables.append(key)
            reps.append(dl)
    return n_rev, miss0, miss2, unique_tables, reps, ordered_first


def tok_word(w):
    return tuple(SPLIT.findall(re.sub(r"c([ktpf])h", r"\1ch", w)))


def load_currier_b_runs(tr_name):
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
            cur = []
            for w in ln:
                if w.uncertain or not w.written:
                    if cur:
                        dst.append(cur)
                        cur = []
                    continue
                t = tok_word(w.written)
                if t:
                    cur.append(t)
            if cur:
                dst.append(cur)
    return odd_runs, even_runs


def build_bundles(zl_odd, zl_even, it_odd, it_even):
    """
    Build both fixed-width concat bundles AND word-boundary-aligned bundles for head_tail_ray.
    """
    def extract_pw(runs):
        p_cat = []
        p_tup = []
        ws = []
        for r in runs:
            for w in r:
                ws.append(w)
            for i in range(len(r) - 1):
                p_cat.append(r[i] + r[i + 1])
                p_tup.append((r[i], r[i + 1]))
        return p_cat, p_tup, ws

    zop_c, zop_t, zow = extract_pw(zl_odd)
    zep_c, zep_t, zew = extract_pw(zl_even)
    iop_c, iop_t, iow = extract_pw(it_odd)
    iep_c, iep_t, iew = extract_pw(it_even)

    def idx4(lists_4):
        s2i = {}
        i2s = []
        cnts = []
        for lst in lists_4:
            c = Counter()
            for s in lst:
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
        return i2s, mat

    p_seqs, p_mat = idx4([zop_c, zep_c, iop_c, iep_c])
    r_seqs, r_mat = idx4(
        [
            [tuple(u for w in r for u in w) for r in zl_odd],
            [tuple(u for w in r for u in w) for r in zl_even],
            [tuple(u for w in r for u in w) for r in it_odd],
            [tuple(u for w in r for u in w) for r in it_even],
        ]
    )
    w_seqs, w_mat = idx4([zow, zew, iow, iew])
    w_to_id = {w: i for i, w in enumerate(w_seqs)}

    # Word-boundary pair index (w1_id, w2_id)
    wb_pairs_4 = [
        Counter((w_to_id[a], w_to_id[b]) for a, b in lst)
        for lst in (zop_t, zep_t, iop_t, iep_t)
    ]
    all_wb_p = sorted(set().union(*wb_pairs_4))
    wb_w1 = np.array([a for a, _ in all_wb_p], dtype=np.int32)
    wb_w2 = np.array([b for _, b in all_wb_p], dtype=np.int32)
    wb_p_mat = np.zeros((len(all_wb_p), 4), dtype=np.float32)
    for col, c in enumerate(wb_pairs_4):
        for ri, pair in enumerate(all_wb_p):
            v = c.get(pair, 0)
            if v:
                wb_p_mat[ri, col] = float(v)

    return {
        "p_seqs": p_seqs,
        "p_mat": p_mat,
        "r_seqs": r_seqs,
        "r_mat": r_mat,
        "w_seqs": w_seqs,
        "w_mat": w_mat,
        "wb_w1": wb_w1,
        "wb_w2": wb_w2,
        "wb_p_mat": wb_p_mat,
        "zl_odd_runs": zl_odd,
        "zl_even_runs": zl_even,
        "it_odd_runs": it_odd,
        "it_even_runs": it_even,
        "n_zl_odd_p": len(zop_c),
        "n_zl_even_p": len(zep_c),
        "n_zl_even_w": len(zew),
        "n_zl_even_r": len(zl_even),
        "n_it_even_p": len(iep_c),
        "n_it_even_w": len(iew),
        "n_it_even_r": len(it_even),
    }


def _unpack64_dot(masks_u64, mat_f32, n_bits):
    bv = np.ascontiguousarray(masks_u64).view(np.uint8).reshape(len(masks_u64), 8)
    bits = np.unpackbits(bv, axis=1, bitorder="little")[:, :n_bits]
    return np.rint(bits.T.astype(np.float32) @ mat_f32).astype(np.int64)


# --- Fixed-width (L=2 or L=3) exact bitpacked & scalar scorers ---
def scalar_decode_fixed(table, d, seq, L):
    if len(seq) % L != 0:
        return False
    sets = [set(table[q]) for q in range(4)]
    m = len(seq) // L
    blocks = [seq[i * L : (i + 1) * L] for i in range(m)]
    for q0 in range(4):
        q = q0
        ok = True
        for blk in blocks:
            if blk not in sets[q]:
                ok = False
                break
            q = (q + d) % 4
        if ok:
            return True
    return False


def score_fixed_bitpacked(tables, d, seqs, w_mat, L):
    n_t = len(tables)
    n_s = len(seqs)
    n_c = w_mat.shape[1]
    res = np.zeros((n_t, n_c), dtype=np.int64)
    if n_t == 0 or n_s == 0:
        return res
    for b0 in range(0, n_t, 64):
        chunk = tables[b0 : b0 + 64]
        B = len(chunk)
        full_mask = (1 << B) - 1
        pmasks = [defaultdict(int) for _ in range(4)]
        for bi, tab in enumerate(chunk):
            bit = 1 << bi
            for q in range(4):
                pm = pmasks[q]
                for pc in tab[q]:
                    pm[pc] |= bit
        masks = np.zeros(n_s, dtype=np.uint64)
        for si, seq in enumerate(seqs):
            Ls = len(seq)
            if Ls % L != 0:
                continue
            blocks = [seq[i * L : (i + 1) * L] for i in range(Ls // L)]
            tot_m = 0
            for q0 in range(4):
                m = full_mask & (~tot_m)
                if m == 0:
                    break
                q = q0
                for blk in blocks:
                    m &= pmasks[q].get(blk, 0)
                    if m == 0:
                        break
                    q = (q + d) % 4
                tot_m |= m
            masks[si] = tot_m
        res[b0 : b0 + B] = _unpack64_dot(masks, w_mat, B)
    return res


# --- Variable-length word-boundary-aligned (head_tail_ray) exact (seen1, seen2) DP ---
def scalar_word_ways_4(table, d, word):
    sets = [set(table[q]) for q in range(4)]
    max_ls = [max(len(s) for s in sets[q]) for q in range(4)]
    L = len(word)
    out = [[0] * 4 for _ in range(4)]
    for q_in in range(4):
        dp = [[0] * 4 for _ in range(L + 1)]
        dp[0][q_in] = 1
        for pos in range(L):
            row = dp[pos]
            for q in range(4):
                cnt = row[q]
                if cnt == 0:
                    continue
                nxt = (q + d) % 4
                sq = sets[q]
                lim = min(max_ls[q], L - pos)
                for ell in range(1, lim + 1):
                    if word[pos : pos + ell] in sq:
                        v = dp[pos + ell][nxt] + cnt
                        dp[pos + ell][nxt] = 2 if v >= 2 else v
        out[q_in] = dp[L]
    return out


def scalar_eval_ht_lines(table, d, lines, fixed_q0=None):
    cache = {}
    sets = [set(table[q]) for q in range(4)]
    union_1turn = set().union(*sets)

    def get_w(w):
        res = cache.get(w)
        if res is None:
            res = scalar_word_ways_4(table, d, w)
            cache[w] = res
        return res

    runs_adm = runs_uniq = 0
    pairs_adm = pairs_uniq = 0
    w_1turn = 0
    w_adm = 0
    for ln in lines:
        state = [1, 1, 1, 1] if fixed_q0 is None else [1 if q == fixed_q0 else 0 for q in range(4)]
        for w in ln:
            if w in union_1turn:
                w_1turn += 1
            wm = get_w(w)
            if any(wm[a][b] > 0 for a in range(4) for b in range(4)):
                w_adm += 1
            nstate = [0, 0, 0, 0]
            for qi in range(4):
                s = state[qi]
                if s == 0:
                    continue
                for qn in range(4):
                    if wm[qi][qn]:
                        v = nstate[qn] + s * wm[qi][qn]
                        nstate[qn] = 2 if v >= 2 else v
            state = nstate
        tot = sum(state)
        if tot >= 1:
            runs_adm += 1
        if tot == 1:
            runs_uniq += 1

        for i in range(len(ln) - 1):
            wm1 = get_w(ln[i])
            wm2 = get_w(ln[i + 1])
            tot_p = 0
            for qm in range(4):
                lcnt = sum(wm1[q0][qm] for q0 in range(4))
                rcnt = sum(wm2[qm][q2] for q2 in range(4))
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
        "w_1turn": w_1turn,
        "w_adm": w_adm,
    }


def score_ht_bitpacked(tables, d, bundle):
    n_t = len(tables)
    w_seqs = bundle["w_seqs"]
    n_w = len(w_seqs)
    wb_w1 = bundle["wb_w1"]
    wb_w2 = bundle["wb_w2"]
    wb_p_mat = bundle["wb_p_mat"]
    n_p = len(wb_w1)

    pair_adm = np.zeros((n_t, 4), dtype=np.int64)
    pair_uniq = np.zeros((n_t, 4), dtype=np.int64)
    w1turn = np.zeros((n_t, 4), dtype=np.int64)

    for b0 in range(0, n_t, 64):
        chunk = tables[b0 : b0 + 64]
        B = len(chunk)
        full_mask = (1 << B) - 1
        pmasks = [defaultdict(int) for _ in range(4)]
        u_mask = defaultdict(int)
        max_ls = [0, 0, 0, 0]
        for bi, tab in enumerate(chunk):
            bit = 1 << bi
            for q in range(4):
                pm = pmasks[q]
                ml = max_ls[q]
                for pc in tab[q]:
                    pm[pc] |= bit
                    u_mask[pc] |= bit
                    if len(pc) > ml:
                        ml = len(pc)
                max_ls[q] = ml

        L1 = np.zeros((n_w, 4), dtype=np.uint64)
        L2 = np.zeros((n_w, 4), dtype=np.uint64)
        R1 = np.zeros((n_w, 4), dtype=np.uint64)
        R2 = np.zeros((n_w, 4), dtype=np.uint64)
        m_1t = np.zeros(n_w, dtype=np.uint64)

        for wi, word in enumerate(w_seqs):
            m_1t[wi] = u_mask.get(word, 0)
            Lw = len(word)
            l1_row = [0, 0, 0, 0]
            l2_row = [0, 0, 0, 0]
            for q_in in range(4):
                dp1 = [[0, 0, 0, 0] for _ in range(Lw + 1)]
                dp2 = [[0, 0, 0, 0] for _ in range(Lw + 1)]
                dp1[0][q_in] = full_mask
                for pos in range(Lw):
                    r1 = dp1[pos]
                    r2 = dp2[pos]
                    for q in range(4):
                        m1 = r1[q]
                        if m1 == 0:
                            continue
                        m2 = r2[q]
                        nxt = (q + d) % 4
                        pm = pmasks[q]
                        lim = max_ls[q]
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
                acc1 = acc2 = 0
                for qn in range(4):
                    v1 = end1[qn]
                    if v1:
                        v2 = end2[qn]
                        acc2 |= v2 | (acc1 & v1)
                        acc1 |= v1
                        c1 = l1_row[qn]
                        l2_row[qn] |= v2 | (c1 & v1)
                        l1_row[qn] = c1 | v1
                R1[wi, q_in] = acc1
                R2[wi, q_in] = acc2
            for qn in range(4):
                L1[wi, qn] = l1_row[qn]
                L2[wi, qn] = l2_row[qn]

        w1turn[b0 : b0 + B] = _unpack64_dot(m_1t, bundle["w_mat"], B)
        if n_p > 0:
            tot1 = np.zeros(n_p, dtype=np.uint64)
            tot2 = np.zeros(n_p, dtype=np.uint64)
            for qm in range(4):
                a1 = L1[wb_w1, qm]
                a2 = L2[wb_w1, qm]
                b1 = R1[wb_w2, qm]
                b2 = R2[wb_w2, qm]
                c1 = a1 & b1
                c2 = (a2 & b1) | (a1 & b2)
                tot2 |= c2 | (tot1 & c1)
                tot1 |= c1
            pair_adm[b0 : b0 + B] = _unpack64_dot(tot1, wb_p_mat, B)
            pair_uniq[b0 : b0 + B] = _unpack64_dot(tot1 & (~tot2), wb_p_mat, B)

    return pair_adm, pair_uniq, w1turn


def select_best_for_mode(tables, reps, bundle, mode, need_full=False):
    if not tables:
        empty = {
            "sel": "NONE",
            "table_idx": -1,
            "d": 1,
            "even_2w": 0,
            "even_2w_uniq": 0,
            "even_run": 0,
            "even_w": 0,
            "even_1turn": 0,
        }
        return empty, empty

    if mode != "head_tail_ray":
        L = 2 if mode == "c1_c1" else 3
        ps = {d: score_fixed_bitpacked(tables, d, bundle["p_seqs"], bundle["p_mat"], L) for d in (1, -1)}
        rs = {d: score_fixed_bitpacked(tables, d, bundle["r_seqs"], bundle["r_mat"], L) for d in (1, -1)} if need_full else None
        ws = {d: score_fixed_bitpacked(tables, d, bundle["w_seqs"], bundle["w_mat"], L) for d in (1, -1)} if need_full else None
        out = []
        for o_col, e_col in ((0, 1), (2, 3)):
            best_p = -1
            cands = []
            for d in (1, -1):
                pv = ps[d][:, o_col]
                mx = int(pv.max())
                if mx > best_p:
                    best_p = mx
                    cands = [(int(i), d) for i in np.flatnonzero(pv == mx)]
                elif mx == best_p:
                    cands.extend((int(i), d) for i in np.flatnonzero(pv == mx))
            if len(cands) > 1 and need_full:
                chosen = max(cands, key=lambda x: (int(rs[x[1]][x[0], o_col]), int(ws[x[1]][x[0], o_col])))
            else:
                chosen = cands[0]
            ti, db = chosen
            out.append(
                {
                    "sel": f"D={reps[ti]/10:.1f}/d={db}",
                    "table_idx": ti,
                    "d": db,
                    "rep_delta": reps[ti],
                    "even_2w": int(ps[db][ti, e_col]),
                    "even_2w_uniq": int(ps[db][ti, e_col]),
                    "even_run": int(rs[db][ti, e_col]) if rs is not None else 0,
                    "even_w": int(ws[db][ti, e_col]) if ws is not None else 0,
                    "even_1turn": 0,
                }
            )
        return out[0], out[1]

    # head_tail_ray
    res_d = {d: score_ht_bitpacked(tables, d, bundle) for d in (1, -1)}
    out = []
    for o_col, e_col, o_runs, e_runs in (
        (0, 1, bundle["zl_odd_runs"], bundle["zl_even_runs"]),
        (2, 3, bundle["it_odd_runs"], bundle["it_even_runs"]),
    ):
        best_key = (-1, -1)
        cands = []
        for d in (1, -1):
            pa, pu, _ = res_d[d]
            oa = pa[:, o_col]
            ou = pu[:, o_col]
            mx_a = int(oa.max())
            idxs = np.flatnonzero(oa == mx_a)
            mx_u = int(ou[idxs].max())
            key = (mx_a, mx_u)
            if key > best_key:
                best_key = key
                cands = [(int(i), d) for i in idxs if int(ou[i]) == mx_u]
            elif key == best_key:
                cands.extend((int(i), d) for i in idxs if int(ou[i]) == mx_u)
        if len(cands) > 1 and need_full:
            chosen = max(
                cands,
                key=lambda x: (
                    scalar_eval_ht_lines(tables[x[0]], x[1], o_runs)["runs_adm"],
                    int(res_d[x[1]][2][x[0], o_col]),
                ),
            )
        else:
            chosen = cands[0]
        ti, db = chosen
        pa, pu, w1t = res_d[db]
        rec = {
            "sel": f"D={reps[ti]/10:.1f}/d={db}",
            "table_idx": ti,
            "d": db,
            "rep_delta": reps[ti],
            "even_2w": int(pa[ti, e_col]),
            "even_2w_uniq": int(pu[ti, e_col]),
            "even_run": 0,
            "even_w": 0,
            "even_1turn": int(w1t[ti, e_col]),
        }
        if need_full:
            ev = scalar_eval_ht_lines(tables[ti], db, e_runs)
            assert ev["pairs_adm"] == rec["even_2w"], f"HT pair_adm mismatch: {ev['pairs_adm']} vs {rec['even_2w']}"
            assert ev["pairs_uniq"] == rec["even_2w_uniq"], f"HT pair_uniq mismatch"
            assert ev["w_1turn"] == rec["even_1turn"], f"HT w_1turn mismatch"
            rec["even_run"] = ev["runs_adm"]
            rec["even_w"] = ev["w_adm"]
        out.append(rec)
    return out[0], out[1]


def eval_word_order(table, d, runs, mode, seed_key):
    rng = random.Random(det_seed("ray_ord", seed_key))
    if mode != "head_tail_ray":
        L = 2 if mode == "c1_c1" else 3
        cache = {}

        def score_r(r_list):
            s = 0
            for r in r_list:
                for i in range(len(r) - 1):
                    k = (r[i], r[i + 1])
                    v = cache.get(k)
                    if v is None:
                        v = scalar_decode_fixed(table, d, r[i] + r[i + 1], L)
                        cache[k] = v
                    if v:
                        s += 1
            return s
    else:
        wcache = {}

        def get_w(w):
            v = wcache.get(w)
            if v is None:
                v = scalar_word_ways_4(table, d, w)
                wcache[w] = v
            return v

        def score_r(r_list):
            s = 0
            for r in r_list:
                for i in range(len(r) - 1):
                    wm1 = get_w(r[i])
                    wm2 = get_w(r[i + 1])
                    ok = False
                    for qm in range(4):
                        if any(wm1[q0][qm] for q0 in range(4)) and any(wm2[qm][q2] for q2 in range(4)):
                            ok = True
                            break
                    if ok:
                        s += 1
            return s

    real_s = score_r(runs)
    sh = []
    for _ in range(N_ORD_SHUF):
        sh_r = []
        for r in runs:
            c = list(r)
            rng.shuffle(c)
            sh_r.append(c)
        sh.append(score_r(sh_r))
    return real_s, float(np.mean(sh)), sum(1 for v in sh if real_s > v)


def verify_spaceless_rt_fixed(ordered_table, L, seed_key, n_per_start=1000):
    rng = random.Random(det_seed("ray_rt", seed_key))
    inv = [{pc: x for x, pc in enumerate(ordered_table[q])} for q in range(4)]
    for d in (1, -1):
        for q0 in range(4):
            for _ in range(n_per_start):
                n_ch = rng.randint(6, 12)
                xs = [rng.randrange(17) for _ in range(n_ch)]
                toks = []
                q = q0
                for x in xs:
                    toks.extend(ordered_table[q][x])
                    q = (q + d) % 4
                seq = tuple(toks)
                q = q0
                dec = []
                for i in range(0, len(seq), L):
                    dec.append(inv[q][seq[i : i + L]])
                    q = (q + d) % 4
                assert dec == xs
    return 8 * n_per_start


# --- Multiprocessing workers ---
_G = {}


def _worker_part_a(args):
    kind, draw_idx = args
    rings_raw = _G["rings_raw"]
    M = _G["M"]
    if kind == "dealt":
        rng = random.Random(det_seed("rayA_dealt", draw_idx))
        shifts = (0, 0, 0, 0)
        geoms = {r: deal_matched_ring_geom(rings_raw[r], rng) for r in (1, 3, 4)}
        dists = {}
        for pname, r_in in PAIRS:
            for mode in MODES:
                _, _, dist = precompute_twodisc_dist(geoms[1], geoms[r_in], M, mode)
                dists[(pname, mode)] = dist
    else:
        rng = random.Random(det_seed("rayA_shift", draw_idx))
        shifts = tuple(rng.randrange(A) for _ in range(4))
        dists = _G["dists_real"]

    res = {}
    for pname, _ in PAIRS:
        for mode in MODES:
            dist = dists[(pname, mode)]
            ok = np.ones(A, dtype=bool)
            miss = np.zeros(A, dtype=np.int32)
            for q in range(4):
                da = np.roll(dist[q], -shifts[q])
                ok &= (da == 17)
                miss += (17 - da)
            res[(pname, mode)] = (int(ok.sum()), int(miss[0]))
    return kind, res


def _worker_part_b(args):
    kind, draw_idx = args
    rings_raw = _G["rings_raw"]
    M = _G["M"]
    bundle = _G["bundle"]
    active = _G["active_pairs"]
    if kind == "dealt":
        rng = random.Random(det_seed("rayB_dealt", draw_idx))
        shifts = (0, 0, 0, 0)
        geoms = {r: deal_matched_ring_geom(rings_raw[r], rng) for r in (1, 3, 4)}
        pre = {}
        for pname, r_in, mode in active:
            pre[(pname, mode)] = precompute_twodisc_dist(geoms[1], geoms[r_in], M, mode)
    else:
        rng = random.Random(det_seed("rayB_shift", draw_idx))
        shifts = tuple(rng.randrange(A) for _ in range(4))
        geoms = _G["geoms_real"]
        pre = _G["pre_real"]

    res = {}
    spot_ord = {}
    for pname, r_in, mode in active:
        out_c, in_c, dist = pre[(pname, mode)]
        _, _, _, tabs, reps, _ = extract_unique_ray_tables(geoms[1], geoms[r_in], out_c, in_c, dist, shifts, mode)
        zr, ir = select_best_for_mode(tabs, reps, bundle, mode, need_full=False)
        res[(pname, mode)] = (zr["even_2w"], ir["even_2w"])
        if kind == "shift" and draw_idx < 5 and zr["table_idx"] >= 0:
            rs, ms, gts = eval_word_order(
                tabs[zr["table_idx"]], zr["d"], bundle["zl_even_runs"], mode, f"shift_{draw_idx}_{pname}_{mode}"
            )
            spot_ord[(pname, mode)] = (rs, ms, gts)
    return kind, draw_idx, res, spot_ord


def _worker_plant_null(args):
    kind, draw_idx = args
    rings_raw = _G["rings_raw"]
    M = _G["M"]
    specs = _G["plant_specs"]
    if kind == "dealt":
        rng = random.Random(det_seed("rayP_dealt", draw_idx))
        shifts = (0, 0, 0, 0)
        geoms = {r: deal_matched_ring_geom(rings_raw[r], rng) for r in (1, 3, 4)}
        pre = {(pn, md): precompute_twodisc_dist(geoms[1], geoms[ri], M, md) for _, pn, ri, md, _ in specs}
    else:
        rng = random.Random(det_seed("rayP_shift", draw_idx))
        shifts = tuple(rng.randrange(A) for _ in range(4))
        geoms = _G["geoms_real"]
        pre = _G["pre_real"]

    out = {}
    for tag, pn, ri, md, b_key in specs:
        oc, ic, dist = pre[(pn, md)]
        _, _, _, tabs, reps, _ = extract_unique_ray_tables(geoms[1], geoms[ri], oc, ic, dist, shifts, md)
        zr, _ = select_best_for_mode(tabs, reps, _G[b_key], md, need_full=True)
        out[tag] = (zr["even_2w"], zr["even_2w_uniq"], zr["even_run"])
    return kind, out


def gen_plant_lines(ordered_table, oov_runs, seed_key):
    rng = random.Random(det_seed("ray_plant_gen", seed_key))

    def mk(n_lines):
        lns = []
        w_with_q0 = []
        for i in range(n_lines):
            if i < int(n_lines * 0.7):
                n_turns = rng.randint(7, 10)
                n_words = rng.randint(3, 5)
                cuts = sorted(rng.sample(range(1, n_turns), n_words - 1))
                bounds = [0] + cuts + [n_turns]
                q0 = rng.randrange(4)
                q = q0
                ws = []
                for a, b in zip(bounds[:-1], bounds[1:]):
                    toks = []
                    for _ in range(b - a):
                        x = rng.randrange(17)
                        toks.extend(ordered_table[q][x])
                        q = (q + 1) % 4
                    ws.append(tuple(toks))
                lns.append(ws)
                w_with_q0.append((ws, q0))
            else:
                lns.append(list(rng.choice(oov_runs)))
        rng.shuffle(lns)
        return lns, w_with_q0

    o_l, wo = mk(500)
    e_l, we = mk(500)
    return o_l, e_l, wo + we


def main():
    t0 = time.time()
    rings_raw = angle.load()
    M = np.array(rings_raw[2].middles, dtype=np.int64).reshape(4, 17)
    geoms_real = {r: build_ring_geom(rings_raw[r]) for r in (1, 3, 4)}

    pre_real = {}
    dists_real = {}
    for pname, r_in in PAIRS:
        for mode in MODES:
            oc, ic, dist = precompute_twodisc_dist(geoms_real[1], geoms_real[r_in], M, mode)
            pre_real[(pname, mode)] = (oc, ic, dist)
            dists_real[(pname, mode)] = dist

    # 1. Built-in I290 sanity check: R1:qokar + R4:oteeody radial alignment and exact ray check
    r1_qokar_ang = [float(np.mean(m)) for s, m in zip(rings_raw[1].signs, rings_raw[1].middles) if "".join(s) == "qokar"]
    r4_oteeody_ang = [float(np.mean(m)) for s, m in zip(rings_raw[4].signs, rings_raw[4].middles) if "".join(s) == "oteeody"]
    d_ang = ((r4_oteeody_ang[0] - r1_qokar_ang[0] + A // 2) % A - A // 2) / 10.0
    oc_ht, ic_ht, _ = pre_real[("R1_R4", "head_tail_ray")]
    qok_hits = []
    for dl in range(A):
        for q in range(4):
            for x in range(17):
                w_str = "".join(geoms_real[1]["from_start"][int(oc_ht[q, x])] + geoms_real[4]["to_end"][int(ic_ht[dl, q, x])])
                if w_str in ("qokeeody", "qokeody"):
                    qok_hits.append((dl / 10.0, q, x, w_str))
    print(
        f"[Sanity I290] R4:oteeody - R1:qokar = {d_ang:+.2f} deg; exact 0.1-deg R2 rays producing qokeeody/qokeody "
        f"in R1_R4/head_tail_ray: {len(qok_hits)} hits (sample: {qok_hits[:3]}).",
        flush=True,
    )

    # Load Currier B
    zl_odd, zl_even = load_currier_b_runs("zl")
    it_odd, it_even = load_currier_b_runs("it")
    bundle = build_bundles(zl_odd, zl_even, it_odd, it_even)
    print(
        f"Loaded B (Xch, excl f57v/f66r): ZL odd_2w={bundle['n_zl_odd_p']} even_2w={bundle['n_zl_even_p']} "
        f"even_w={bundle['n_zl_even_w']} even_r={bundle['n_zl_even_r']} | IT even_2w={bundle['n_it_even_p']} even_r={bundle['n_it_even_r']}",
        flush=True,
    )

    # 2. Built-in bitpacked DP verification (fixed + head_tail_ray) on 500 pairs x up to 70 tables
    real_tables = {}
    for pname, r_in in PAIRS:
        for mode in MODES:
            oc, ic, dist = pre_real[(pname, mode)]
            real_tables[(pname, mode)] = extract_unique_ray_tables(
                geoms_real[1], geoms_real[r_in], oc, ic, dist, (0, 0, 0, 0), mode
            )

    sub_p = bundle["p_seqs"][:500]
    sub_w = bundle["p_mat"][:500, :1]
    for pname, mode, L in (("R1_R4", "c1_c1", 2), ("R1_R4", "c2_c1", 3)):
        tabs = real_tables[(pname, mode)][3][:70]
        if tabs:
            bp = score_fixed_bitpacked(tabs, 1, sub_p, sub_w, L)[:, 0]
            for ti, tab in enumerate(tabs):
                sc_s = sum(int(sub_w[si, 0]) for si, seq in enumerate(sub_p) if scalar_decode_fixed(tab, 1, seq, L))
                assert sc_s == int(bp[ti]), f"Fixed bitpack mismatch {mode} t={ti}"
            print(f"[Sanity Bitpacked {mode}] 100% exact match vs scalar decoder on 500 pairs x {len(tabs)} tables (best={int(bp.max())}).", flush=True)

    ht_tabs = real_tables[("R1_R4", "head_tail_ray")][3][:70]
    if ht_tabs:
        sub_lines_500 = []
        acc_p = 0
        for ln in zl_odd:
            sub_lines_500.append(ln)
            acc_p += max(0, len(ln) - 1)
            if acc_p >= 500:
                break
        sub_b = build_bundles(sub_lines_500, sub_lines_500[:5], sub_lines_500[:5], sub_lines_500[:5])
        pa, pu, w1t = score_ht_bitpacked(ht_tabs, 1, sub_b)
        for ti, tab in enumerate(ht_tabs):
            ev = scalar_eval_ht_lines(tab, 1, sub_lines_500)
            assert ev["pairs_adm"] == int(pa[ti, 0]) and ev["pairs_uniq"] == int(pu[ti, 0]) and ev["w_1turn"] == int(w1t[ti, 0])
        print(
            f"[Sanity Bitpacked head_tail_ray] 100% exact match vs scalar DP on {sub_b['n_zl_odd_p']} pairs x {len(ht_tabs)} tables "
            f"(adm, uniq & 1-turn; best_adm={int(pa[:, 0].max())}).",
            flush=True,
        )

    _G["rings_raw"] = rings_raw
    _G["M"] = M
    _G["geoms_real"] = geoms_real
    _G["pre_real"] = pre_real
    _G["dists_real"] = dists_real
    _G["bundle"] = bundle

    # === PART A: Two-Disc Ray Reversibility Geometry (100x nulls) ===
    tA = time.time()
    ctx = mp.get_context("fork")
    jobs_a = [("dealt", i) for i in range(N_NULL_A)] + [("shift", i) for i in range(N_NULL_A)]
    with ctx.Pool(N_WORKERS) as pool:
        res_a = pool.map(_worker_part_a, jobs_a)
    dealt_a = [x[1] for x in res_a if x[0] == "dealt"]
    shift_a = [x[1] for x in res_a if x[0] == "shift"]

    print(f"\n=== PART A: TWO-DISC (12|34) RAY REVERSIBILITY GEOMETRY ({N_NULL_A}x NULLS, {time.time()-tA:.1f}s) ===", flush=True)
    geom_rows = []
    for pname, r_in in PAIRS:
        for mode in MODES:
            n_rev, miss0, miss2, tabs, _, _ = real_tables[(pname, mode)]
            dv = [d[(pname, mode)][0] for d in dealt_a]
            sv = [s[(pname, mode)][0] for s in shift_a]
            d_gt = sum(1 for v in dv if v > n_rev)
            s_gt = sum(1 for v in sv if v > n_rev)
            dm0_lt = sum(1 for d in dealt_a if d[(pname, mode)][1] < miss0)
            sm0_lt = sum(1 for s in shift_a if s[(pname, mode)][1] < miss0)
            print(
                f"  {pname:5s} {mode:13s} | rev={n_rev:4d}/3600 (u={len(tabs):4d}) | "
                f"DEALT>r {d_gt:3d}/100(m={np.mean(dv):6.1f},med={np.median(dv):6.1f}) "
                f"SHIFT>r {s_gt:3d}/100(m={np.mean(sv):6.1f}) | D=0 miss={miss0:2d} (+-2deg:{miss2:2d}, d<r {dm0_lt}/100 s<r {sm0_lt}/100)",
                flush=True,
            )
            geom_rows.append(
                {
                    "pair": pname,
                    "mode": mode,
                    "real_n_rev": n_rev,
                    "real_n_uniq": len(tabs),
                    "dealt_gt_real": d_gt,
                    "dealt_mean": f"{np.mean(dv):.1f}",
                    "dealt_med": f"{np.median(dv):.1f}",
                    "shift_gt_real": s_gt,
                    "shift_mean": f"{np.mean(sv):.1f}",
                    "real_D0_miss": miss0,
                    "real_win2deg_miss": miss2,
                    "dealt_D0_lt_real": dm0_lt,
                    "shift_D0_lt_real": sm0_lt,
                }
            )
    with open(os.path.join(OUT_DIR, "ray_composition_geometry.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(geom_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(geom_rows)

    # === PART B: Out-of-Sample Currier B Evaluation (50x nulls) ===
    tB = time.time()
    active_pairs = [(pn, ri, md) for pn, ri in PAIRS for md in MODES if real_tables[(pn, md)][0] > 0]
    _G["active_pairs"] = active_pairs

    real_b = {}
    real_ord = {}
    real_core = {}
    for pname, r_in, mode in active_pairs:
        _, _, _, tabs, reps, _ = real_tables[(pname, mode)]
        zr, ir = select_best_for_mode(tabs, reps, bundle, mode, need_full=True)
        real_b[(pname, mode)] = (zr, ir)
        real_ord[(pname, mode)] = (
            eval_word_order(tabs[zr["table_idx"]], zr["d"], bundle["zl_even_runs"], mode, f"real_zl_{pname}_{mode}"),
            eval_word_order(tabs[ir["table_idx"]], ir["d"], bundle["it_even_runs"], mode, f"real_it_{pname}_{mode}"),
        )
        if mode != "head_tail_ray":
            L = 2 if mode == "c1_c1" else 3
            real_core[(pname, mode)] = [cw for cw in CORE_WORDS if scalar_decode_fixed(tabs[zr["table_idx"]], zr["d"], tok_word(cw), L)]
        else:
            t_b = tabs[zr["table_idx"]]
            real_core[(pname, mode)] = [
                cw for cw in CORE_WORDS if any(scalar_word_ways_4(t_b, zr["d"], tok_word(cw))[a][b] > 0 for a in range(4) for b in range(4))
            ]

    jobs_b = [("dealt", i) for i in range(N_NULL_B)] + [("shift", i) for i in range(N_NULL_B)]
    with ctx.Pool(N_WORKERS) as pool:
        res_b = pool.map(_worker_part_b, jobs_b)
    dealt_b = [x[2] for x in res_b if x[0] == "dealt"]
    shift_b = [x[2] for x in res_b if x[0] == "shift"]
    spot5 = defaultdict(list)
    for kind, di, _, so in res_b:
        if kind == "shift" and di < 5:
            for k, v in so.items():
                spot5[k].append(v)

    print(f"\n=== PART B: TWO-DISC (12|34) RAY CURRIER B EVALUATION ({N_NULL_B}x NULLS, {time.time()-tB:.1f}s) ===", flush=True)
    cur_rows = []
    for pname, r_in in PAIRS:
        for mode in MODES:
            n_rev, _, _, tabs, reps, _ = real_tables[(pname, mode)]
            if n_rev == 0:
                print(f"  {pname:5s} {mode:13s} | n_rev=0 (skipped)", flush=True)
                cur_rows.append(
                    {
                        "pair": pname,
                        "mode": mode,
                        "n_rev": 0,
                        "n_uniq": 0,
                        "zl_sel": "NONE",
                        "zl_even_2w": 0,
                        "zl_even_2w_pct": "0.00",
                        "zl_even_2w_uniq": 0,
                        "zl_ord_shuf": "0.0",
                        "zl_gt_ord": "0/20",
                        "zl_even_run": 0,
                        "zl_even_w": 0,
                        "zl_even_1turn": 0,
                        "dealt_zl_mean": "-",
                        "gt_dealt_zl": "-",
                        "shift_zl_mean": "-",
                        "gt_shift_zl": "-",
                        "it_sel": "NONE",
                        "it_even_2w": 0,
                        "it_gt_ord": "0/20",
                        "gt_dealt_it": "-",
                        "gt_shift_it": "-",
                        "core_zl": "",
                        "shift_spot5_ord": "",
                    }
                )
                continue

            zr, ir = real_b[(pname, mode)]
            (z_os, z_om, z_ogt), (i_os, i_om, i_ogt) = real_ord[(pname, mode)]
            assert z_os == zr["even_2w"] and i_os == ir["even_2w"]
            dz = [d[(pname, mode)][0] for d in dealt_b]
            di = [d[(pname, mode)][1] for d in dealt_b]
            sz = [s[(pname, mode)][0] for s in shift_b]
            si = [s[(pname, mode)][1] for s in shift_b]
            gt_dz = sum(1 for v in dz if zr["even_2w"] > v)
            gt_sz = sum(1 for v in sz if zr["even_2w"] > v)
            gt_di = sum(1 for v in di if ir["even_2w"] > v)
            gt_si = sum(1 for v in si if ir["even_2w"] > v)
            s5 = "; ".join(f"{r}/{m:.0f}({g}/20)" for r, m, g in spot5[(pname, mode)])
            z_pct = 100.0 * zr["even_2w"] / bundle["n_zl_even_p"]

            print(
                f"  {pname:5s} {mode:13s} | rev={n_rev:4d}(u={len(tabs):4d}) sel={zr['sel']:12s} | "
                f"ZL 2w={zr['even_2w']:4d}({z_pct:5.2f}%, u={zr['even_2w_uniq']:4d}, ord {z_ogt:2d}/20 vs {z_om:5.1f}, "
                f"run={zr['even_run']:2d}, w={zr['even_w']:4d}, 1t={zr['even_1turn']:4d}) "
                f"dealt={gt_dz:2d}/50({np.mean(dz):5.1f}) shift={gt_sz:2d}/50({np.mean(sz):5.1f}) | "
                f"IT 2w={ir['even_2w']:4d} ord={i_ogt:2d}/20 d={gt_di:2d}/50 s={gt_si:2d}/50",
                flush=True,
            )
            if s5:
                print(f"      spot-5 SHIFT ord: {s5}", flush=True)

            cur_rows.append(
                {
                    "pair": pname,
                    "mode": mode,
                    "n_rev": n_rev,
                    "n_uniq": len(tabs),
                    "zl_sel": zr["sel"],
                    "zl_even_2w": zr["even_2w"],
                    "zl_even_2w_pct": f"{z_pct:.2f}",
                    "zl_even_2w_uniq": zr["even_2w_uniq"],
                    "zl_ord_shuf": f"{z_om:.1f}",
                    "zl_gt_ord": f"{z_ogt}/20",
                    "zl_even_run": zr["even_run"],
                    "zl_even_w": zr["even_w"],
                    "zl_even_1turn": zr["even_1turn"],
                    "dealt_zl_mean": f"{np.mean(dz):.1f}",
                    "gt_dealt_zl": f"{gt_dz}/50",
                    "shift_zl_mean": f"{np.mean(sz):.1f}",
                    "gt_shift_zl": f"{gt_sz}/50",
                    "it_sel": ir["sel"],
                    "it_even_2w": ir["even_2w"],
                    "it_gt_ord": f"{i_ogt}/20",
                    "gt_dealt_it": f"{gt_di}/50",
                    "gt_shift_it": f"{gt_si}/50",
                    "core_zl": ",".join(real_core[(pname, mode)]),
                    "shift_spot5_ord": s5,
                }
            )

    # === PART C: Calibrated Positive Planted Controls ===
    tP = time.time()
    plant_specs = []
    plant_real = {}
    plant_meta = {}

    fixed_choice = next(
        ((pn, md) for pn, md in (("R1_R4", "c1_c1"), ("R1_R4", "c2_c1"), ("R1_R3", "c1_c1"), ("R1_R3", "c2_c1")) if real_tables[(pn, md)][0] > 0),
        None,
    )
    ht_choice = next(
        ((pn, md) for pn, md in (("R1_R4", "head_tail_ray"), ("R1_R3", "head_tail_ray")) if real_tables[(pn, md)][0] > 0),
        None,
    )
    assert fixed_choice is not None and ht_choice is not None

    for tag, (pn, md) in (("PLANT_RAY_FIXED", fixed_choice), ("PLANT_RAY_HT", ht_choice)):
        r_in = 4 if pn == "R1_R4" else 3
        _, _, _, tabs, reps, first_ord = real_tables[(pn, md)]
        p_dl, p_ord_tab = first_ord
        p_sorted_key = tuple(tuple(sorted(slot)) for slot in p_ord_tab)
        p_odd, p_even, w_q0 = gen_plant_lines(p_ord_tab, zl_odd, f"{tag}_{pn}_{md}")
        if md != "head_tail_ray":
            L = 2 if md == "c1_c1" else 3
            rt_info = f"RT={verify_spaceless_rt_fixed(p_ord_tab, L, tag)}"
        else:
            u_ok = sum(1 for ws, q0 in w_q0 if scalar_eval_ht_lines(p_sorted_key, 1, [ws], fixed_q0=q0)["runs_uniq"] == 1)
            rt_info = f"up={100.0*u_ok/len(w_q0):.1f}%({u_ok}/{len(w_q0)})"
        pb = build_bundles(p_odd, p_even, p_odd[:5], p_even[:5])
        zr, _ = select_best_for_mode(tabs, reps, pb, md, need_full=True)
        exact = (tabs[zr["table_idx"]] == p_sorted_key) and (zr["d"] == 1)
        os_v, om_v, ogt_v = eval_word_order(tabs[zr["table_idx"]], zr["d"], p_even, md, f"{tag}_ord")
        b_key = f"pb_{tag}"
        _G[b_key] = pb
        plant_specs.append((tag, pn, r_in, md, b_key))
        plant_real[tag] = (zr, exact, os_v, om_v, ogt_v, pb["n_zl_even_p"])
        plant_meta[tag] = (pn, md, p_dl, rt_info)

    _G["plant_specs"] = plant_specs
    with ctx.Pool(N_WORKERS) as pool:
        p_nulls = pool.map(_worker_plant_null, jobs_b)
    pd = [x[1] for x in p_nulls if x[0] == "dealt"]
    ps = [x[1] for x in p_nulls if x[0] == "shift"]

    print(f"\n=== PART C: CALIBRATED POSITIVE CONTROLS ({time.time()-tP:.1f}s) ===", flush=True)
    for tag, pn, r_in, md, _ in plant_specs:
        zr, exact, os_v, om_v, ogt_v, tot_2w = plant_real[tag]
        _, _, p_dl, rt_info = plant_meta[tag]
        d2 = [x[tag][0] for x in pd]
        du = [x[tag][1] for x in pd]
        dr = [x[tag][2] for x in pd]
        s2 = [x[tag][0] for x in ps]
        su = [x[tag][1] for x in ps]
        sr = [x[tag][2] for x in ps]
        gt_d2 = sum(1 for v in d2 if zr["even_2w"] > v)
        gt_s2 = sum(1 for v in s2 if zr["even_2w"] > v)
        gt_du = sum(1 for v in du if zr["even_2w_uniq"] > v)
        gt_su = sum(1 for v in su if zr["even_2w_uniq"] > v)
        gt_dr = sum(1 for v in dr if zr["even_run"] > v)
        gt_sr = sum(1 for v in sr if zr["even_run"] > v)
        print(
            f"  {tag} ({pn}/{md}, D={p_dl/10:.1f} deg, {rt_info}) | rec={zr['sel']} exact={exact} | "
            f"2w={zr['even_2w']}/{tot_2w} (u={zr['even_2w_uniq']}, ord {ogt_v}/20 vs {om_v:.1f}) "
            f"dealt={gt_d2}/50({np.mean(d2):.1f}) shift={gt_s2}/50({np.mean(s2):.1f}) | "
            f"uniq d={gt_du}/50 s={gt_su}/50 | run={zr['even_run']}/500 "
            f"dealt={gt_dr}/50({np.mean(dr):.1f}) shift={gt_sr}/50({np.mean(sr):.1f})",
            flush=True,
        )
        cur_rows.append(
            {
                "pair": f"{tag}({pn})",
                "mode": f"{md}|{rt_info}",
                "n_rev": real_tables[(pn, md)][0],
                "n_uniq": len(real_tables[(pn, md)][3]),
                "zl_sel": f"{zr['sel']}|exact={exact}",
                "zl_even_2w": zr["even_2w"],
                "zl_even_2w_pct": f"{100.0 * zr['even_2w'] / tot_2w:.2f}",
                "zl_even_2w_uniq": zr["even_2w_uniq"],
                "zl_ord_shuf": f"{om_v:.1f}",
                "zl_gt_ord": f"{ogt_v}/20",
                "zl_even_run": zr["even_run"],
                "zl_even_w": zr["even_w"],
                "zl_even_1turn": zr["even_1turn"],
                "dealt_zl_mean": f"{np.mean(d2):.1f}",
                "gt_dealt_zl": f"{gt_d2}/50",
                "shift_zl_mean": f"{np.mean(s2):.1f}",
                "gt_shift_zl": f"{gt_s2}/50",
                "it_sel": f"run_d={gt_dr}/50({np.mean(dr):.1f}),s={gt_sr}/50({np.mean(sr):.1f})",
                "it_even_2w": zr["even_run"],
                "it_gt_ord": f"u_d={gt_du}/50,s={gt_su}/50",
                "gt_dealt_it": f"run:{gt_dr}/50",
                "gt_shift_it": f"run:{gt_sr}/50",
                "core_zl": "",
                "shift_spot5_ord": "",
            }
        )

    with open(os.path.join(OUT_DIR, "ray_composition_currier_b.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cur_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(cur_rows)

    print(f"\nDone in {time.time()-t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
