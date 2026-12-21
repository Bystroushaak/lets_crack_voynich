"""
Direct radial 4-quadrant reading (+M[q, x] + offset, without pink pointers)
on physical f57v (box.wheel.angle_rings.load()) (I626).

Follows pre-registered plan.md (commit 6e9e518d) with zero parameter deviations.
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
    ("R1_rad", (1, 1, 1, 1)),
    ("R3_rad", (3, 3, 3, 3)),
    ("R1_R3_alt_rad", (1, 3, 1, 3)),
    ("R1_R3_pair_rad", (1, 1, 3, 3)),
]
WIDTHS = ("L2", "L3", "PF")
CORE_WORDS = ("qokee", "qokeedy", "shedy", "chedy", "qokaiin", "daiin")


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def build_ring_geom_from_items(items_signs, middles_items):
    signs = []
    to_end = []
    for w in items_signs:
        L = len(w)
        for pos in range(L):
            signs.append(w[pos])
            to_end.append(tuple(w[pos:]))
    signs = tuple(signs)
    mid = np.array([v for m in middles_items for v in m], dtype=np.int64)
    near = np.argmin(np.abs((CELLS[:, None] - mid + A // 2) % A - A // 2), axis=1).astype(np.int32)
    N = len(signs)
    p1 = [(signs[j],) for j in range(N)]
    p2 = [tuple(signs[(j + t) % N] for t in range(2)) for j in range(N)]
    p3 = [tuple(signs[(j + t) % N] for t in range(3)) for j in range(N)]
    p4 = [tuple(signs[(j + t) % N] for t in range(4)) for j in range(N)]
    return {
        "signs": signs,
        "mid": mid,
        "near": near,
        "N": N,
        "p1": p1,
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


def precompute_radial_ring(geom, M):
    """
    Direct radial +M[q, x] + offset orientation (no pink pointers).
    Returns:
      contacts: (3600, 4, 17) int32 glyph indices on ring
      dist: dict {'p2','p3','p4','to_end'} -> (4, 3600) int32 distinct output counts (0..17)
      pf_sum: (4, 3600) int32 sum of minimal disambiguating prefix lengths (1..4) or 9999 if p4 < 17
      pf_len_per_x: (4, 3600, 17) uint8 minimal prefix length (1..4) where p4 == 17, else 0
    """
    rel = (CELLS[:, None, None] + M[None, :, :]) % A
    contacts = geom["near"][rel]  # (3600, 4, 17)
    N = geom["N"]

    p_ids = {}
    for key in ("p1", "p2", "p3", "p4", "to_end"):
        umap = {}
        arr = np.empty(N, dtype=np.int32)
        for j, tup in enumerate(geom[key]):
            arr[j] = umap.setdefault(tup, len(umap))
        p_ids[key] = arr

    dist = {}
    for key in ("p2", "p3", "p4", "to_end"):
        out = np.empty((4, A), dtype=np.int32)
        ids = p_ids[key]
        for q in range(4):
            arr = np.sort(ids[contacts[:, q, :]], axis=1)
            out[q] = 1 + np.count_nonzero(np.diff(arr, axis=1), axis=1)
        dist[key] = out

    pf_sum = np.full((4, A), 9999, dtype=np.int32)
    pf_k = np.zeros((4, A, 17), dtype=np.uint8)
    for q in range(4):
        c_q = contacts[:, q, :]  # (3600, 17)
        uniq = {}
        for L, pk in ((1, "p1"), (2, "p2"), (3, "p3"), (4, "p4")):
            vals = p_ids[pk][c_q]
            eq_cnt = (vals[:, :, None] == vals[:, None, :]).sum(axis=2)
            uniq[L] = (eq_cnt == 1)
        valid = uniq[4].all(axis=1)
        if np.any(valid):
            min_k = 4 - (
                uniq[1][valid].astype(np.int32)
                + uniq[2][valid].astype(np.int32)
                + uniq[3][valid].astype(np.int32)
            )
            pf_sum[q, valid] = min_k.sum(axis=1)
            pf_k[q, valid] = min_k.astype(np.uint8)
    return contacts, dist, pf_sum, pf_k


def part_a_stats_for_wheel(dist_by_r, pf_sum_by_r, shifts, quad_rings):
    """
    Compute Part A counts across all 3,600 offsets + drawn offset=0 and +-2 deg window.
    shifts: tuple of 4 ints (0,0,0,0) for real/dealt, or random 4 shifts for SHIFTED_QUADRANTS.
    """
    out = {}
    for key in ("p2", "p3", "p4", "to_end"):
        ok = np.ones(A, dtype=bool)
        miss = np.zeros(A, dtype=np.int32)
        for q in range(4):
            d_arr = np.roll(dist_by_r[quad_rings[q]][key][q], -shifts[q])
            ok &= (d_arr == 17)
            miss += (17 - d_arr)
        out[f"n_{key}"] = int(ok.sum())
        out[f"miss0_{key}"] = int(miss[0])
        win_idx = np.concatenate([np.arange(0, 21), np.arange(A - 20, A)])
        out[f"miss2deg_{key}"] = int(miss[win_idx].min())

    tot_pf = np.zeros(A, dtype=np.int32)
    for q in range(4):
        tot_pf += np.roll(pf_sum_by_r[quad_rings[q]][q], -shifts[q])
    m_pf = int(tot_pf.min())
    out["min_pf_len"] = (m_pf / 68.0) if m_pf < 9999 else float("nan")
    return out


def extract_unique_radial_tables(geoms, contacts_by_r, dist_by_r, pf_k_by_r, shifts, quad_rings, width):
    """
    Extract all unique reversible 4-quadrant tables across all 3,600 offsets for width in {'L2','L3','PF'}.
    Returns (n_rev, unique_tables, reps, mean_ks, ordered_first).
    """
    d_key = "p2" if width == "L2" else ("p3" if width == "L3" else "p4")
    ok = np.ones(A, dtype=bool)
    for q in range(4):
        ok &= (np.roll(dist_by_r[quad_rings[q]][d_key][q], -shifts[q]) == 17)
    offs = np.flatnonzero(ok)
    n_rev = len(offs)
    if n_rev == 0:
        return 0, [], [], [], None

    seen = {}
    unique_tables = []
    reps = []
    mean_ks = []
    ordered_first = None

    for off in offs.tolist():
        slots_sorted = []
        slots_ordered = []
        tot_k = 0
        for q in range(4):
            r = quad_rings[q]
            h_eff = (off + shifts[q]) % A
            c_idx = contacts_by_r[r][h_eff, q]
            if width == "L2":
                pcs = geoms[r]["p2"]
                row = tuple(pcs[int(j)] for j in c_idx)
                tot_k += 34
            elif width == "L3":
                pcs = geoms[r]["p3"]
                row = tuple(pcs[int(j)] for j in c_idx)
                tot_k += 51
            else:
                p4 = geoms[r]["p4"]
                ks = pf_k_by_r[r][q, h_eff]
                row = tuple(p4[int(j)][: int(ks[x])] for x, j in enumerate(c_idx))
                tot_k += int(ks.sum())
            slots_ordered.append(row)
            slots_sorted.append(tuple(sorted(row)))
        key = tuple(slots_sorted)
        if ordered_first is None:
            ordered_first = (off, tuple(slots_ordered))
        if key not in seen:
            seen[key] = len(unique_tables)
            unique_tables.append(key)
            reps.append(off)
            mean_ks.append(tot_k / 68.0)
    return n_rev, unique_tables, reps, mean_ks, ordered_first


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


def runs_to_pairs_words(runs):
    pairs = []
    words = []
    for r in runs:
        for w in r:
            words.append(w)
        for i in range(len(r) - 1):
            pairs.append(r[i] + r[i + 1])
    return pairs, words


def build_bundle(zl_odd, zl_even, it_odd, it_even):
    zl_op, zl_ow = runs_to_pairs_words(zl_odd)
    zl_ep, zl_ew = runs_to_pairs_words(zl_even)
    it_op, it_ow = runs_to_pairs_words(it_odd)
    it_ep, it_ew = runs_to_pairs_words(it_even)

    def idx_counter(lists_4):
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

    p_seqs, p_mat = idx_counter([zl_op, zl_ep, it_op, it_ep])
    r_seqs, r_mat = idx_counter(
        [
            [tuple(u for w in r for u in w) for r in zl_odd],
            [tuple(u for w in r for u in w) for r in zl_even],
            [tuple(u for w in r for u in w) for r in it_odd],
            [tuple(u for w in r for u in w) for r in it_even],
        ]
    )
    w_seqs, w_mat = idx_counter([zl_ow, zl_ew, it_ow, it_ew])
    return {
        "p_seqs": p_seqs,
        "p_mat": p_mat,
        "r_seqs": r_seqs,
        "r_mat": r_mat,
        "w_seqs": w_seqs,
        "w_mat": w_mat,
        "zl_even_runs": zl_even,
        "it_even_runs": it_even,
        "n_zl_odd_p": len(zl_op),
        "n_zl_even_p": len(zl_ep),
        "n_zl_even_w": len(zl_ew),
        "n_zl_even_r": len(zl_even),
        "n_it_even_p": len(it_ep),
        "n_it_even_w": len(it_ew),
        "n_it_even_r": len(it_even),
    }


def scalar_decode_pf(table, d, seq, start_q=None):
    """
    Deterministic prefix-free (works identically for L=2, L=3, and PF 1-4) decoder.
    Returns True iff seq decodes cleanly on a turn boundary from start_q (or any q0 in 0..3 if start_q is None).
    """
    sets = [set(table[q]) for q in range(4)]
    Ls = len(seq)
    q0s = (start_q,) if start_q is not None else (0, 1, 2, 3)
    for q0 in q0s:
        pos = 0
        q = q0
        ok = True
        while pos < Ls:
            sq = sets[q]
            matched = 0
            lim = 4 if (Ls - pos) >= 4 else (Ls - pos)
            for ell in range(1, lim + 1):
                if seq[pos : pos + ell] in sq:
                    matched = ell
                    break
            if matched == 0:
                ok = False
                break
            pos += matched
            q = (q + d) % 4
        if ok:
            return True
    return False


def verify_spaceless_rt(ordered_table, seed_key, n_per_start=1000):
    """
    Verify 100% exact spaceless round-trip decoding on 8 x n_per_start random 17-letter strings.
    """
    rng = random.Random(det_seed("rt_check", seed_key))
    # Build inverse map piece -> x per quadrant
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
                # Decode
                pos = 0
                q = q0
                dec = []
                Ls = len(seq)
                while pos < Ls:
                    iq = inv[q]
                    found = None
                    lim = 4 if (Ls - pos) >= 4 else (Ls - pos)
                    for ell in range(1, lim + 1):
                        sub = seq[pos : pos + ell]
                        if sub in iq:
                            found = (ell, iq[sub])
                            break
                    assert found is not None, "RT decode failed"
                    pos += found[0]
                    dec.append(found[1])
                    q = (q + d) % 4
                assert dec == xs, f"RT mismatch: {dec} != {xs}"
    return 8 * n_per_start


def _unpack64_dot(masks_u64, mat_f32, n_bits):
    bv = np.ascontiguousarray(masks_u64).view(np.uint8).reshape(len(masks_u64), 8)
    bits = np.unpackbits(bv, axis=1, bitorder="little")[:, :n_bits]
    return np.rint(bits.T.astype(np.float32) @ mat_f32).astype(np.int64)


def score_tables_bitpacked(tables, d, seqs, w_mat, width):
    """
    Exact 64-table uint64 bitpacked scorer for L2, L3, or PF (1-4 sign).
    Returns int64 array of shape (len(tables), w_mat.shape[1]).
    """
    n_t = len(tables)
    n_s = len(seqs)
    n_c = w_mat.shape[1]
    res = np.zeros((n_t, n_c), dtype=np.int64)
    if n_t == 0 or n_s == 0:
        return res

    fixed_L = 2 if width == "L2" else (3 if width == "L3" else 0)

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
        if fixed_L:
            L = fixed_L
            for si, seq in enumerate(seqs):
                Ls = len(seq)
                if Ls % L != 0:
                    continue
                m_cnt = Ls // L
                blocks = [seq[i * L : (i + 1) * L] for i in range(m_cnt)]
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
        else:
            # PF (1-4 sign): exact bitpacked DP
            for si, seq in enumerate(seqs):
                Ls = len(seq)
                dp = [[0, 0, 0, 0] for _ in range(Ls + 1)]
                dp[0] = [full_mask, full_mask, full_mask, full_mask]
                for pos in range(Ls):
                    row = dp[pos]
                    if (row[0] | row[1] | row[2] | row[3]) == 0:
                        continue
                    rem = Ls - pos
                    lim = 4 if rem >= 4 else rem
                    for q in range(4):
                        m = row[q]
                        if m == 0:
                            continue
                        nxt = (q + d) % 4
                        pm = pmasks[q]
                        for ell in range(1, lim + 1):
                            em = pm.get(seq[pos : pos + ell], 0)
                            if em:
                                hit = m & em
                                if hit:
                                    dp[pos + ell][nxt] |= hit
                end = dp[Ls]
                masks[si] = end[0] | end[1] | end[2] | end[3]

        res[b0 : b0 + B] = _unpack64_dot(masks, w_mat, B)
    return res


def select_best_radial(tables, reps, mean_ks, bundle, width, need_full=False):
    if not tables:
        empty = {"sel": "NONE", "table_idx": -1, "d": 1, "mean_k": 0.0, "even_2w": 0, "even_run": 0, "even_w": 0}
        return empty, empty

    p_scores = {d: score_tables_bitpacked(tables, d, bundle["p_seqs"], bundle["p_mat"], width) for d in (1, -1)}
    r_scores = None
    w_scores = None
    if need_full:
        r_scores = {d: score_tables_bitpacked(tables, d, bundle["r_seqs"], bundle["r_mat"], width) for d in (1, -1)}
        w_scores = {d: score_tables_bitpacked(tables, d, bundle["w_seqs"], bundle["w_mat"], width) for d in (1, -1)}

    out = []
    for o_col, e_col in ((0, 1), (2, 3)):
        best_p = -1
        cands = []
        for d in (1, -1):
            pv = p_scores[d][:, o_col]
            mx = int(pv.max())
            if mx > best_p:
                best_p = mx
                cands = [(int(i), d) for i in np.flatnonzero(pv == mx)]
            elif mx == best_p:
                cands.extend((int(i), d) for i in np.flatnonzero(pv == mx))

        if len(cands) > 1 and need_full:
            chosen = max(cands, key=lambda x: (int(r_scores[x[1]][x[0], o_col]), int(w_scores[x[1]][x[0], o_col])))
        else:
            chosen = cands[0]

        ti, d_b = chosen
        rec = {
            "sel": f"off={reps[ti]/10:.1f}/d={d_b}",
            "table_idx": ti,
            "d": d_b,
            "rep_off": reps[ti],
            "mean_k": mean_ks[ti],
            "odd_2w": int(p_scores[d_b][ti, o_col]),
            "even_2w": int(p_scores[d_b][ti, e_col]),
            "even_run": int(r_scores[d_b][ti, e_col]) if r_scores is not None else 0,
            "even_w": int(w_scores[d_b][ti, e_col]) if w_scores is not None else 0,
        }
        out.append(rec)
    return out[0], out[1]


def eval_word_order(table, d, runs, seed_key):
    rng = random.Random(det_seed("rad_ord", seed_key))
    cache = {}

    def ok_pair(a, b):
        key = (a, b)
        v = cache.get(key)
        if v is None:
            v = scalar_decode_pf(table, d, a + b)
            cache[key] = v
        return v

    def score_runs(r_list):
        s = 0
        for r in r_list:
            for i in range(len(r) - 1):
                if ok_pair(r[i], r[i + 1]):
                    s += 1
        return s

    real_s = score_runs(runs)
    sh = []
    for _ in range(N_ORD_SHUF):
        sh_r = []
        for r in runs:
            c = list(r)
            rng.shuffle(c)
            sh_r.append(c)
        sh.append(score_runs(sh_r))
    return real_s, float(np.mean(sh)), sum(1 for v in sh if real_s > v)


# --- Multiprocessing workers ---
_G = {}


def _worker_part_a(args):
    kind, draw_idx = args
    rings_raw = _G["rings_raw"]
    M = _G["M"]
    if kind == "dealt":
        rng = random.Random(det_seed("radA_dealt", draw_idx))
        shifts = (0, 0, 0, 0)
        geoms = {r: deal_matched_ring_geom(rings_raw[r], rng) for r in (1, 3)}
        dist_by_r = {}
        pf_by_r = {}
        for r in (1, 3):
            _, d, pfs, _ = precompute_radial_ring(geoms[r], M)
            dist_by_r[r] = d
            pf_by_r[r] = pfs
    else:
        rng = random.Random(det_seed("radA_shift", draw_idx))
        shifts = tuple(rng.randrange(A) for _ in range(4))
        dist_by_r = _G["dist_real"]
        pf_by_r = _G["pf_sum_real"]

    res = {}
    for cname, q_rings in CONFIGS:
        res[cname] = part_a_stats_for_wheel(dist_by_r, pf_by_r, shifts, q_rings)
    return kind, res


def _worker_part_b(args):
    kind, draw_idx = args
    rings_raw = _G["rings_raw"]
    M = _G["M"]
    bundle = _G["bundle"]
    active = _G["active_pairs"]
    if kind == "dealt":
        rng = random.Random(det_seed("radB_dealt", draw_idx))
        shifts = (0, 0, 0, 0)
        geoms = {r: deal_matched_ring_geom(rings_raw[r], rng) for r in (1, 3)}
        contacts_by_r = {}
        dist_by_r = {}
        pf_k_by_r = {}
        for r in (1, 3):
            c, d, _, pk = precompute_radial_ring(geoms[r], M)
            contacts_by_r[r] = c
            dist_by_r[r] = d
            pf_k_by_r[r] = pk
    else:
        rng = random.Random(det_seed("radB_shift", draw_idx))
        shifts = tuple(rng.randrange(A) for _ in range(4))
        geoms = _G["geoms_real"]
        contacts_by_r = _G["contacts_real"]
        dist_by_r = _G["dist_real"]
        pf_k_by_r = _G["pf_k_real"]

    res = {}
    spot_ord = {}
    for cname, q_rings, width in active:
        _, tabs, reps, mks, _ = extract_unique_radial_tables(
            geoms, contacts_by_r, dist_by_r, pf_k_by_r, shifts, q_rings, width
        )
        zr, ir = select_best_radial(tabs, reps, mks, bundle, width, need_full=False)
        res[(cname, width)] = (zr["even_2w"], ir["even_2w"])
        if kind == "shift" and draw_idx < 5 and zr["table_idx"] >= 0:
            rs, ms, gts = eval_word_order(
                tabs[zr["table_idx"]], zr["d"], bundle["zl_even_runs"], f"shift_{draw_idx}_{cname}_{width}"
            )
            spot_ord[(cname, width)] = (rs, ms, gts)
    return kind, draw_idx, res, spot_ord


def _worker_plant_null(args):
    kind, draw_idx = args
    rings_raw = _G["rings_raw"]
    M = _G["M"]
    if kind == "dealt":
        rng = random.Random(det_seed("radP_dealt", draw_idx))
        shifts = (0, 0, 0, 0)
        geoms = {r: deal_matched_ring_geom(rings_raw[r], rng) for r in (1, 3)}
        contacts_by_r = {}
        dist_by_r = {}
        pf_k_by_r = {}
        for r in (1, 3):
            c, d, _, pk = precompute_radial_ring(geoms[r], M)
            contacts_by_r[r] = c
            dist_by_r[r] = d
            pf_k_by_r[r] = pk
    else:
        rng = random.Random(det_seed("radP_shift", draw_idx))
        shifts = tuple(rng.randrange(A) for _ in range(4))
        geoms = _G["geoms_real"]
        contacts_by_r = _G["contacts_real"]
        dist_by_r = _G["dist_real"]
        pf_k_by_r = _G["pf_k_real"]

    out = {}
    for tag, q_rings, width, b_key in _G["plant_specs"]:
        _, tabs, reps, mks, _ = extract_unique_radial_tables(
            geoms, contacts_by_r, dist_by_r, pf_k_by_r, shifts, q_rings, width
        )
        zr, _ = select_best_radial(tabs, reps, mks, _G[b_key], width, need_full=True)
        out[tag] = (zr["even_2w"], zr["even_run"])
    return kind, out


def gen_plant_corpus(ordered_table, oov_runs, seed_key):
    rng = random.Random(det_seed("rad_plant_gen", seed_key))

    def mk(n_lines):
        lns = []
        for i in range(n_lines):
            if i < int(n_lines * 0.7):
                n_turns = rng.randint(7, 10)
                n_words = rng.randint(3, 5)
                cuts = sorted(rng.sample(range(1, n_turns), n_words - 1))
                bounds = [0] + cuts + [n_turns]
                q = rng.randrange(4)
                ws = []
                for a, b in zip(bounds[:-1], bounds[1:]):
                    toks = []
                    for _ in range(b - a):
                        x = rng.randrange(17)
                        toks.extend(ordered_table[q][x])
                        q = (q + 1) % 4
                    ws.append(tuple(toks))
                lns.append(ws)
            else:
                lns.append(list(rng.choice(oov_runs)))
        rng.shuffle(lns)
        return lns

    return mk(500), mk(500)


def main():
    t0 = time.time()
    rings_raw = angle.load()
    M = np.array(rings_raw[2].middles, dtype=np.int64).reshape(4, 17)
    geoms_real = {r: build_ring_geom(rings_raw[r]) for r in (1, 3)}
    contacts_real = {}
    dist_real = {}
    pf_sum_real = {}
    pf_k_real = {}
    for r in (1, 3):
        c, d, pfs, pfk = precompute_radial_ring(geoms_real[r], M)
        contacts_real[r] = c
        dist_real[r] = d
        pf_sum_real[r] = pfs
        pf_k_real[r] = pfk

    # 1. Built-in sanity check: confirm +M orientation differs from -M orientation on R1 and R3
    for r in (1, 3):
        rel_neg = (CELLS[:, None, None] - M[None, :, :]) % A
        c_neg = geoms_real[r]["near"][rel_neg]
        diff_frac = float(np.mean(contacts_real[r] != c_neg))
        assert diff_frac > 0.85, f"Unexpectedly small +M vs -M diff on R{r}: {diff_frac}"
    print("[Sanity +M vs -M] Direct radial +M contacts verified distinct from mirror -M contacts on R1 and R3.", flush=True)

    # Load Currier B
    zl_odd, zl_even = load_currier_b_runs("zl")
    it_odd, it_even = load_currier_b_runs("it")
    bundle = build_bundle(zl_odd, zl_even, it_odd, it_even)
    print(
        f"Loaded B (Xch, excl f57v/f66r): ZL odd_2w={bundle['n_zl_odd_p']} even_2w={bundle['n_zl_even_p']} "
        f"even_r={bundle['n_zl_even_r']} | IT even_2w={bundle['n_it_even_p']} even_r={bundle['n_it_even_r']}",
        flush=True,
    )

    # 2. Built-in sanity check: 64-table bitpacked DP vs scalar decoder on 500 pairs x 70 tables for L2/L3/PF
    sub_p = bundle["p_seqs"][:500]
    sub_w = bundle["p_mat"][:500, :1]
    for w_chk in ("L2", "L3", "PF"):
        _, tabs_chk, _, _, _ = extract_unique_radial_tables(
            geoms_real, contacts_real, dist_real, pf_k_real, (0, 0, 0, 0), (1, 1, 1, 1), w_chk
        )
        if not tabs_chk:
            _, tabs_chk, _, _, _ = extract_unique_radial_tables(
                geoms_real, contacts_real, dist_real, pf_k_real, (0, 0, 0, 0), (1, 3, 1, 3), w_chk
            )
        if tabs_chk:
            stabs = tabs_chk[:70]
            bp = score_tables_bitpacked(stabs, 1, sub_p, sub_w, w_chk)[:, 0]
            for ti, tab in enumerate(stabs):
                sc_s = sum(int(sub_w[si, 0]) for si, seq in enumerate(sub_p) if scalar_decode_pf(tab, 1, seq))
                assert sc_s == int(bp[ti]), f"Bitpack mismatch {w_chk} t={ti}: {sc_s} vs {bp[ti]}"
            print(f"[Sanity Bitpacked {w_chk}] 100% exact match vs scalar decoder on 500 pairs x {len(stabs)} tables (best={int(bp.max())}).", flush=True)

    _G["rings_raw"] = rings_raw
    _G["M"] = M
    _G["geoms_real"] = geoms_real
    _G["contacts_real"] = contacts_real
    _G["dist_real"] = dist_real
    _G["pf_sum_real"] = pf_sum_real
    _G["pf_k_real"] = pf_k_real
    _G["bundle"] = bundle

    # === PART A: Radial Reversibility Geometry & Drawn offset=0 Check (100x nulls) ===
    tA = time.time()
    real_a = {cname: part_a_stats_for_wheel(dist_real, pf_sum_real, (0, 0, 0, 0), qr) for cname, qr in CONFIGS}
    ctx = mp.get_context("fork")
    jobs_a = [("dealt", i) for i in range(N_NULL_A)] + [("shift", i) for i in range(N_NULL_A)]
    with ctx.Pool(N_WORKERS) as pool:
        res_a = pool.map(_worker_part_a, jobs_a)
    dealt_a = [x[1] for x in res_a if x[0] == "dealt"]
    shift_a = [x[1] for x in res_a if x[0] == "shift"]

    print(f"\n=== PART A: DIRECT RADIAL (+M) REVERSIBILITY GEOMETRY ({N_NULL_A}x NULLS, {time.time()-tA:.1f}s) ===", flush=True)
    geom_rows = []
    for cname, qr in CONFIGS:
        ra = real_a[cname]
        for key in ("p2", "p3", "p4", "to_end"):
            rv = ra[f"n_{key}"]
            dv = [d[cname][f"n_{key}"] for d in dealt_a]
            sv = [s[cname][f"n_{key}"] for s in shift_a]
            d_gt = sum(1 for v in dv if v > rv)
            s_gt = sum(1 for v in sv if v > rv)
            m0 = ra[f"miss0_{key}"]
            m2 = ra[f"miss2deg_{key}"]
            dm0_lt = sum(1 for d in dealt_a if d[cname][f"miss0_{key}"] < m0)
            sm0_lt = sum(1 for s in shift_a if s[cname][f"miss0_{key}"] < m0)
            print(
                f"  {cname:14s} {key:6s} | rev={rv:4d}/3600 | DEALT>r {d_gt:3d}/100(m={np.mean(dv):6.1f},med={np.median(dv):6.1f}) "
                f"SHIFT>r {s_gt:3d}/100(m={np.mean(sv):6.1f}) | off=0 miss={m0:2d} (+-2deg:{m2:2d}, d<r {dm0_lt}/100 s<r {sm0_lt}/100)",
                flush=True,
            )
            geom_rows.append(
                {
                    "config": cname,
                    "quad_rings": ",".join(map(str, qr)),
                    "metric": key,
                    "real_n_rev": rv,
                    "dealt_gt_real": d_gt,
                    "dealt_mean": f"{np.mean(dv):.1f}",
                    "dealt_med": f"{np.median(dv):.1f}",
                    "shift_gt_real": s_gt,
                    "shift_mean": f"{np.mean(sv):.1f}",
                    "real_off0_miss": m0,
                    "real_win2deg_miss": m2,
                    "dealt_off0_lt_real": dm0_lt,
                    "shift_off0_lt_real": sm0_lt,
                }
            )
        # min_pf_len
        rpf = ra["min_pf_len"]
        dpf = [d[cname]["min_pf_len"] for d in dealt_a if not np.isnan(d[cname]["min_pf_len"])]
        spf = [s[cname]["min_pf_len"] for s in shift_a if not np.isnan(s[cname]["min_pf_len"])]
        d_sh = sum(1 for v in dpf if v < rpf) if not np.isnan(rpf) else -1
        s_sh = sum(1 for v in spf if v < rpf) if not np.isnan(rpf) else -1
        print(
            f"  {cname:14s} min_pf | real={rpf:.3f} | DEALT<r {d_sh}/{len(dpf)}(m={np.mean(dpf):.3f}) "
            f"SHIFT<r {s_sh}/{len(spf)}(m={np.mean(spf):.3f})",
            flush=True,
        )
        geom_rows.append(
            {
                "config": cname,
                "quad_rings": ",".join(map(str, qr)),
                "metric": "min_pf_len",
                "real_n_rev": f"{rpf:.3f}",
                "dealt_gt_real": f"shorter:{d_sh}/{len(dpf)}",
                "dealt_mean": f"{np.mean(dpf):.3f}",
                "dealt_med": f"{np.median(dpf):.3f}",
                "shift_gt_real": f"shorter:{s_sh}/{len(spf)}",
                "shift_mean": f"{np.mean(spf):.3f}",
                "real_off0_miss": "-",
                "real_win2deg_miss": "-",
                "dealt_off0_lt_real": "-",
                "shift_off0_lt_real": "-",
            }
        )

    with open(os.path.join(OUT_DIR, "radial_geometry.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(geom_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(geom_rows)

    # === PART B: Out-of-Sample Currier B Evaluation (50x nulls) ===
    tB = time.time()
    real_tables = {}
    active_pairs = []
    for cname, qr in CONFIGS:
        for width in WIDTHS:
            n_rev, tabs, reps, mks, first_ord = extract_unique_radial_tables(
                geoms_real, contacts_real, dist_real, pf_k_real, (0, 0, 0, 0), qr, width
            )
            real_tables[(cname, width)] = (n_rev, tabs, reps, mks, first_ord)
            if n_rev > 0:
                active_pairs.append((cname, qr, width))
    _G["active_pairs"] = active_pairs

    real_b = {}
    real_ord = {}
    real_core = {}
    for cname, qr, width in active_pairs:
        _, tabs, reps, mks, _ = real_tables[(cname, width)]
        zr, ir = select_best_radial(tabs, reps, mks, bundle, width, need_full=True)
        real_b[(cname, width)] = (zr, ir)
        real_ord[(cname, width)] = (
            eval_word_order(tabs[zr["table_idx"]], zr["d"], bundle["zl_even_runs"], f"real_zl_{cname}_{width}"),
            eval_word_order(tabs[ir["table_idx"]], ir["d"], bundle["it_even_runs"], f"real_it_{cname}_{width}"),
        )
        real_core[(cname, width)] = [cw for cw in CORE_WORDS if scalar_decode_pf(tabs[zr["table_idx"]], zr["d"], tok_word(cw))]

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

    print(f"\n=== PART B: DIRECT RADIAL (+M) CURRIER B EVALUATION ({N_NULL_B}x NULLS, {time.time()-tB:.1f}s) ===", flush=True)
    cur_rows = []
    for cname, qr in CONFIGS:
        for width in WIDTHS:
            n_rev, tabs, reps, mks, _ = real_tables[(cname, width)]
            if n_rev == 0:
                print(f"  {cname:14s} {width:2s} | n_rev=0 (skipped)", flush=True)
                cur_rows.append(
                    {
                        "config": cname,
                        "width": width,
                        "n_rev": 0,
                        "n_uniq": 0,
                        "zl_sel": "NONE",
                        "mean_k": "-",
                        "zl_even_2w": 0,
                        "zl_even_2w_pct": "0.00",
                        "zl_ord_shuf": "0.0",
                        "zl_gt_ord": "0/20",
                        "zl_even_run": 0,
                        "zl_even_w": 0,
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

            zr, ir = real_b[(cname, width)]
            (z_os, z_om, z_ogt), (i_os, i_om, i_ogt) = real_ord[(cname, width)]
            assert z_os == zr["even_2w"] and i_os == ir["even_2w"]
            dz = [d[(cname, width)][0] for d in dealt_b]
            di = [d[(cname, width)][1] for d in dealt_b]
            sz = [s[(cname, width)][0] for s in shift_b]
            si = [s[(cname, width)][1] for s in shift_b]
            gt_dz = sum(1 for v in dz if zr["even_2w"] > v)
            gt_sz = sum(1 for v in sz if zr["even_2w"] > v)
            gt_di = sum(1 for v in di if ir["even_2w"] > v)
            gt_si = sum(1 for v in si if ir["even_2w"] > v)
            s5 = "; ".join(f"{r}/{m:.0f}({g}/20)" for r, m, g in spot5[(cname, width)])
            z_pct = 100.0 * zr["even_2w"] / bundle["n_zl_even_p"]

            print(
                f"  {cname:14s} {width:2s} | rev={n_rev:4d}(u={len(tabs):4d}) sel={zr['sel']:13s} k={zr['mean_k']:.2f} | "
                f"ZL 2w={zr['even_2w']:4d}({z_pct:5.2f}%, ord {z_ogt:2d}/20 vs {z_om:6.1f}, run={zr['even_run']:2d}, w={zr['even_w']:4d}) "
                f"dealt={gt_dz:2d}/50({np.mean(dz):6.1f}) shift={gt_sz:2d}/50({np.mean(sz):6.1f}) | "
                f"IT 2w={ir['even_2w']:4d} ord={i_ogt:2d}/20 d={gt_di:2d}/50 s={gt_si:2d}/50",
                flush=True,
            )
            if s5:
                print(f"      spot-5 SHIFT ord: {s5}", flush=True)

            cur_rows.append(
                {
                    "config": cname,
                    "width": width,
                    "n_rev": n_rev,
                    "n_uniq": len(tabs),
                    "zl_sel": zr["sel"],
                    "mean_k": f"{zr['mean_k']:.3f}",
                    "zl_even_2w": zr["even_2w"],
                    "zl_even_2w_pct": f"{z_pct:.2f}",
                    "zl_ord_shuf": f"{z_om:.1f}",
                    "zl_gt_ord": f"{z_ogt}/20",
                    "zl_even_run": zr["even_run"],
                    "zl_even_w": zr["even_w"],
                    "dealt_zl_mean": f"{np.mean(dz):.1f}",
                    "gt_dealt_zl": f"{gt_dz}/50",
                    "shift_zl_mean": f"{np.mean(sz):.1f}",
                    "gt_shift_zl": f"{gt_sz}/50",
                    "it_sel": ir["sel"],
                    "it_even_2w": ir["even_2w"],
                    "it_gt_ord": f"{i_ogt}/20",
                    "gt_dealt_it": f"{gt_di}/50",
                    "gt_shift_it": f"{gt_si}/50",
                    "core_zl": ",".join(real_core[(cname, width)]),
                    "shift_spot5_ord": s5,
                }
            )

    # === PART C: Calibrated Positive Planted Controls (PLANT_RAD_L2 & PLANT_RAD_PF) ===
    tP = time.time()
    plant_specs = []
    plant_real = {}
    plant_meta = {}
    for width, tag in (("L2", "PLANT_RAD_L2"), ("PF", "PLANT_RAD_PF")):
        chosen = None
        for cand in ("R1_R3_alt_rad", "R1_rad", "R3_rad", "R1_R3_pair_rad"):
            if real_tables[(cand, width)][0] > 0:
                chosen = cand
                break
        if chosen is None:
            print(f"  [{tag}] No reversible {width} setting exists on real f57v; skipping.", flush=True)
            continue
        qr = [q for cn, q in CONFIGS if cn == chosen][0]
        _, tabs, reps, mks, first_ord = real_tables[(chosen, width)]
        p_off, p_ord_tab = first_ord
        rt_n = verify_spaceless_rt(p_ord_tab, f"{tag}_{chosen}")
        p_sorted_key = tuple(tuple(sorted(slot)) for slot in p_ord_tab)
        p_odd, p_even = gen_plant_corpus(p_ord_tab, zl_odd, f"{tag}_{chosen}")
        pb = build_bundle(p_odd, p_even, p_odd[:5], p_even[:5])
        zr, _ = select_best_radial(tabs, reps, mks, pb, width, need_full=True)
        exact = (tabs[zr["table_idx"]] == p_sorted_key) and (zr["d"] == 1)
        os_v, om_v, ogt_v = eval_word_order(tabs[zr["table_idx"]], zr["d"], p_even, f"{tag}_ord")
        b_key = f"pb_{tag}"
        _G[b_key] = pb
        plant_specs.append((tag, qr, width, b_key))
        plant_real[tag] = (zr, exact, os_v, om_v, ogt_v, pb["n_zl_even_p"])
        plant_meta[tag] = (chosen, width, p_off, rt_n)

    _G["plant_specs"] = plant_specs
    with ctx.Pool(N_WORKERS) as pool:
        p_nulls = pool.map(_worker_plant_null, jobs_b)
    pd = [x[1] for x in p_nulls if x[0] == "dealt"]
    ps = [x[1] for x in p_nulls if x[0] == "shift"]

    print(f"\n=== PART C: CALIBRATED POSITIVE CONTROLS ({time.time()-tP:.1f}s) ===", flush=True)
    for tag, qr, width, _ in plant_specs:
        zr, exact, os_v, om_v, ogt_v, tot_2w = plant_real[tag]
        chosen, _, p_off, rt_n = plant_meta[tag]
        d2 = [x[tag][0] for x in pd]
        dr = [x[tag][1] for x in pd]
        s2 = [x[tag][0] for x in ps]
        sr = [x[tag][1] for x in ps]
        gt_d2 = sum(1 for v in d2 if zr["even_2w"] > v)
        gt_s2 = sum(1 for v in s2 if zr["even_2w"] > v)
        gt_dr = sum(1 for v in dr if zr["even_run"] > v)
        gt_sr = sum(1 for v in sr if zr["even_run"] > v)
        print(
            f"  {tag} ({chosen}, off={p_off/10:.1f} deg, RT={rt_n}) | rec={zr['sel']} exact={exact} | "
            f"2w={zr['even_2w']}/{tot_2w} ({100.0*zr['even_2w']/tot_2w:.1f}%, ord {ogt_v}/20 vs {om_v:.1f}) "
            f"dealt={gt_d2}/50({np.mean(d2):.1f}) shift={gt_s2}/50({np.mean(s2):.1f}) | "
            f"run={zr['even_run']}/500 dealt={gt_dr}/50({np.mean(dr):.1f}) shift={gt_sr}/50({np.mean(sr):.1f})",
            flush=True,
        )
        cur_rows.append(
            {
                "config": f"{tag}({chosen})",
                "width": f"{width}|RT={rt_n}",
                "n_rev": real_tables[(chosen, width)][0],
                "n_uniq": len(real_tables[(chosen, width)][1]),
                "zl_sel": f"{zr['sel']}|exact={exact}",
                "mean_k": f"{zr['mean_k']:.3f}",
                "zl_even_2w": zr["even_2w"],
                "zl_even_2w_pct": f"{100.0 * zr['even_2w'] / tot_2w:.2f}",
                "zl_ord_shuf": f"{om_v:.1f}",
                "zl_gt_ord": f"{ogt_v}/20",
                "zl_even_run": zr["even_run"],
                "zl_even_w": zr["even_w"],
                "dealt_zl_mean": f"{np.mean(d2):.1f}",
                "gt_dealt_zl": f"{gt_d2}/50",
                "shift_zl_mean": f"{np.mean(s2):.1f}",
                "gt_shift_zl": f"{gt_s2}/50",
                "it_sel": f"run_d={gt_dr}/50({np.mean(dr):.1f})",
                "it_even_2w": zr["even_run"],
                "it_gt_ord": f"run_s={gt_sr}/50({np.mean(sr):.1f})",
                "gt_dealt_it": f"run:{gt_dr}/50",
                "gt_shift_it": f"run:{gt_sr}/50",
                "core_zl": "",
                "shift_spot5_ord": "",
            }
        )

    with open(os.path.join(OUT_DIR, "radial_currier_b.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cur_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(cur_rows)

    print(f"\nDone in {time.time()-t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
