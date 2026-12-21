"""
Constant per-word and per-line disc stepping (delta_0 + j*S_word and delta_0 + l*S_line)
directly on box.wheel.thread (12|34) (I630).

Follows pre-registered plan.md (commit c0b42b70) with zero parameter deviations.
Calls box.wheel.thread, box.wheel.envelope, and box.wheel.arcs directly.
"""

import csv
import multiprocessing as mp
import os
import random
import re
import sys
import time
import zlib
from collections import Counter

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from box import sources
from box.wheel import arcs
from box.wheel import envelope
from box.wheel import thread

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261221
N_NULL = 100
N_WORKERS = 6
UNIT_RE = re.compile(r"c[ktpf]h|ch|sh|.")
GRID_D = np.arange(360, dtype=np.float64)
ARANGE_360 = np.arange(360, dtype=np.int32)
CANONICAL_STEPS = (5, 355, 90, 270, 180)
PLANT_STEP = 21


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def rasterize_arcs_fast(arc_list):
    """
    Fast exact rasterization of merged arcs onto integer grid 0..359.
    """
    if arc_list is True:
        return np.ones(360, dtype=np.uint8)
    if not arc_list:
        return np.zeros(360, dtype=np.uint8)
    m = np.zeros(360, dtype=np.uint8)
    for lo, hi in arc_list:
        span = hi - lo
        if span >= 360.0 - 1e-9:
            return np.ones(360, dtype=np.uint8)
        hit = ((GRID_D - lo) % 360.0) <= (span + 1e-9)
        m[hit] = 1
    return m


def compute_sub_pairs(s):
    """
    Exact 1-thread 12|34 disc_pairs and 1-thread turn mask for string s.
    """
    variants = envelope.decompose_spellings((s,), rings=thread.RINGS)
    comps = [
        c
        for v in variants
        for c in thread.compositions(
            v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=("12|34",), same=thread.CLEAN
        )
    ]
    dp = thread.disc_pairs(comps, thread.PROTOTYPE_CUTS, grouping="12|34")
    turns = thread.one_thread_turns(comps, grouping="12|34", cuts=thread.PROTOTYPE_CUTS)
    return dp, rasterize_arcs_fast(turns)


def _worker_sub_batch(strings):
    return [(s, *compute_sub_pairs(s)) for s in strings]


def combine_arc_opt(a1, a2):
    if a1 is None:
        return True, a2
    if a2 is None:
        return True, a1
    c = arcs.meet(a1, a2)
    return (c is not None), c


def fixed_phi_mask_for_word(word, dp_cache, phis):
    """
    Exact continuous interval algebra for w = head + tail with theta_2 = theta_1 + phi
    across all nonempty EVA-unit splits and all angles phi in phis.
    """
    units = UNIT_RE.findall(word)
    if len(units) < 2:
        return np.zeros(360, dtype=np.uint8)

    found_arcs = []
    for k in range(1, len(units)):
        h = "".join(units[:k])
        t = "".join(units[k:])
        ph = dp_cache[h]
        pt = dp_cache[t]
        if not ph or not pt:
            continue
        for phi in phis:
            pt_sh = [
                (
                    None if a2 is None else arcs.shifted(a2, -phi),
                    None if b2 is None else arcs.shifted(b2, -phi),
                )
                for a2, b2 in pt
            ]
            for a1, b1 in ph:
                for a2s, b2s in pt_sh:
                    ok_a, a_arc = combine_arc_opt(a1, a2s)
                    if not ok_a:
                        continue
                    ok_b, b_arc = combine_arc_opt(b1, b2s)
                    if not ok_b:
                        continue
                    if a_arc is None or b_arc is None:
                        return np.ones(360, dtype=np.uint8)
                    found_arcs.append(arcs.arc(a_arc[0] - b_arc[1], a_arc[1] - b_arc[0]))
    if not found_arcs:
        return np.zeros(360, dtype=np.uint8)
    return rasterize_arcs_fast(arcs.merged(found_arcs))


_G_DP = None
_G_T1 = None


def _worker_word_profiles(words):
    dp_c = _G_DP
    t1_c = _G_T1
    out = []
    for w in words:
        m1 = t1_c[w]
        m_180 = fixed_phi_mask_for_word(w, dp_c, (180.0,))
        out.append((w, m1, m_180))
    return out


def load_currier_b_pages(tr_name):
    pages_out = []
    for p in sources.pages(tr_name, language="B"):
        if p.name in ("f57v", "f66r"):
            continue
        paras = []
        for para in p.paragraphs:
            p_lines = []
            for ln in para:
                ws = [w.written for w in ln if (not w.uncertain and w.written)]
                if ws:
                    p_lines.append(ws)
            if p_lines:
                paras.append(p_lines)
        if paras:
            pages_out.append({"name": p.name, "paragraphs": paras})
    return pages_out


def build_vocab_table(mask_map):
    """
    Build compact indexed lookup for strictly delta-informative words (1 <= sum <= 359).
    Returns (w2id, M2) where M2 has shape (V, 720) uint8 (M concatenated with M).
    """
    w2id = {}
    rows = []
    for w, m in mask_map.items():
        s = int(m.sum())
        if 1 <= s <= 359:
            w2id[w] = len(rows)
            rows.append(m)
    m_arr = np.stack(rows, axis=0).astype(np.uint8)
    m2 = np.hstack([m_arr, m_arr])
    return w2id, m_arr, m2


def pack_word_step_units(pages, w2id):
    """
    Pack Part 1 (per-word stepping along lines) into flat arrays for vectorized scoring.
    Within each line l, split A = even word indices j%2==0 (informative),
    split B_diff = odd word indices j%2==1 (informative, word type not in A of line l).
    """
    a_wids, a_pos, a_starts = [], [], []
    b_wids, b_pos, b_starts = [], [], []
    for pg in pages:
        for para in pg["paragraphs"]:
            for ln in para:
                a_items = []
                a_types = set()
                for j in range(0, len(ln), 2):
                    wid = w2id.get(ln[j])
                    if wid is not None:
                        a_items.append((wid, j))
                        a_types.add(wid)
                if not a_items:
                    continue
                b_items = []
                for j in range(1, len(ln), 2):
                    wid = w2id.get(ln[j])
                    if wid is not None and wid not in a_types:
                        b_items.append((wid, j))
                if not b_items:
                    continue
                a_starts.append(len(a_wids))
                for wid, j in a_items:
                    a_wids.append(wid)
                    a_pos.append(j)
                b_starts.append(len(b_wids))
                for wid, j in b_items:
                    b_wids.append(wid)
                    b_pos.append(j)
    return (
        np.array(a_wids, dtype=np.int32),
        np.array(a_pos, dtype=np.int32),
        np.array(a_starts, dtype=np.int32),
        np.array(b_wids, dtype=np.int32),
        np.array(b_pos, dtype=np.int32),
        np.array(b_starts, dtype=np.int32),
    )


def pack_line_step_units(pages, w2id):
    """
    Pack Part 2 (per-line stepping along paragraphs) into flat arrays for vectorized scoring.
    Within each paragraph p, split A = even line indices l%2==0 (informative),
    split B_diff = odd line indices l%2==1 (informative, word type not in A of paragraph p).
    """
    a_wids, a_pos, a_starts = [], [], []
    b_wids, b_pos, b_starts = [], [], []
    for pg in pages:
        for para in pg["paragraphs"]:
            if len(para) < 2:
                continue
            a_items = []
            a_types = set()
            for l_idx in range(0, len(para), 2):
                for w in para[l_idx]:
                    wid = w2id.get(w)
                    if wid is not None:
                        a_items.append((wid, l_idx))
                        a_types.add(wid)
            if not a_items:
                continue
            b_items = []
            for l_idx in range(1, len(para), 2):
                for w in para[l_idx]:
                    wid = w2id.get(w)
                    if wid is not None and wid not in a_types:
                        b_items.append((wid, l_idx))
            if not b_items:
                continue
            a_starts.append(len(a_wids))
            for wid, l_idx in a_items:
                a_wids.append(wid)
                a_pos.append(l_idx)
            b_starts.append(len(b_wids))
            for wid, l_idx in b_items:
                b_wids.append(wid)
                b_pos.append(l_idx)
    return (
        np.array(a_wids, dtype=np.int32),
        np.array(a_pos, dtype=np.int32),
        np.array(a_starts, dtype=np.int32),
        np.array(b_wids, dtype=np.int32),
        np.array(b_pos, dtype=np.int32),
        np.array(b_starts, dtype=np.int32),
    )


def pack_line_step_para_shuf_sym(pages, w2id, rng):
    """
    Symmetric PARA_SHUF_SYM packing for Part 2:
    Permute paragraphs across the split (q = perm[p]), pair split A(q) with
    split B(p) excluding word types appearing in split A(q).
    """
    para_a = []
    para_b = []
    for pg in pages:
        for para in pg["paragraphs"]:
            if len(para) < 2:
                continue
            a_items = []
            a_types = set()
            for l_idx in range(0, len(para), 2):
                for w in para[l_idx]:
                    wid = w2id.get(w)
                    if wid is not None:
                        a_items.append((wid, l_idx))
                        a_types.add(wid)
            b_raw = []
            for l_idx in range(1, len(para), 2):
                for w in para[l_idx]:
                    wid = w2id.get(w)
                    if wid is not None:
                        b_raw.append((wid, l_idx))
            if a_items and b_raw:
                para_a.append((a_items, a_types))
                para_b.append(b_raw)

    n_p = len(para_a)
    perm = list(range(n_p))
    rng.shuffle(perm)
    a_wids, a_pos, a_starts = [], [], []
    b_wids, b_pos, b_starts = [], [], []
    for p_idx in range(n_p):
        q_idx = perm[p_idx]
        a_items, a_types = para_a[q_idx]
        b_items = [(wid, l_idx) for wid, l_idx in para_b[p_idx] if wid not in a_types]
        if not b_items:
            continue
        a_starts.append(len(a_wids))
        for wid, l_idx in a_items:
            a_wids.append(wid)
            a_pos.append(l_idx)
        b_starts.append(len(b_wids))
        for wid, l_idx in b_items:
            b_wids.append(wid)
            b_pos.append(l_idx)
    return (
        np.array(a_wids, dtype=np.int32),
        np.array(a_pos, dtype=np.int32),
        np.array(a_starts, dtype=np.int32),
        np.array(b_wids, dtype=np.int32),
        np.array(b_pos, dtype=np.int32),
        np.array(b_starts, dtype=np.int32),
    )


def _build_pos_groups(wids, pos, starts, m_arr):
    """
    Group tokens by their step index `pos` and pre-sum masks per (unit, pos) into
    contiguous doubled arrays mat2 of shape (K, 720) int16.
    For each step S, each pos group contributes via a single contiguous slice mat2[:, sh:sh+360].
    """
    n_u = len(starts)
    by_pos = {}
    for u in range(n_u):
        i0 = int(starts[u])
        i1 = int(starts[u + 1]) if u + 1 < n_u else len(wids)
        u_map = {}
        for i in range(i0, i1):
            p = int(pos[i])
            w = int(wids[i])
            if p in u_map:
                u_map[p].append(w)
            else:
                u_map[p] = [w]
        for p, ws in u_map.items():
            if p not in by_pos:
                by_pos[p] = ([], [])
            by_pos[p][0].append(u)
            if len(ws) == 1:
                row = m_arr[ws[0]].astype(np.int16)
            else:
                row = m_arr[ws].sum(axis=0, dtype=np.int16)
            by_pos[p][1].append(row)
    groups = []
    for p, (u_list, rows) in sorted(by_pos.items()):
        mat = np.stack(rows, axis=0)
        mat2 = np.hstack([mat, mat])
        groups.append((p, np.array(u_list, dtype=np.int32), mat2))
    return groups


def prepare_fast_packed(packed, m_arr):
    a_wids, a_pos, a_starts, b_wids, b_pos, b_starts = packed
    n_u = len(a_starts)
    n_b = len(b_wids)
    a_groups = _build_pos_groups(a_wids, a_pos, a_starts, m_arr)
    b_groups = _build_pos_groups(b_wids, b_pos, b_starts, m_arr)
    return n_u, n_b, a_groups, b_groups


def score_step_fast(fast_pk, step, sa_buf=None, sb_buf=None):
    """
    Exact tie-averaged hit rate on split B_diff for a given integer step S in 0..359
    using contiguous slices over pre-grouped (unit, pos) matrices.
    """
    n_u, n_b, a_groups, b_groups = fast_pk
    if n_b == 0:
        return 0.0, 0
    if sa_buf is None:
        sa = np.zeros((n_u, 360), dtype=np.int16)
        sb = np.zeros((n_u, 360), dtype=np.int16)
    else:
        sa = sa_buf
        sb = sb_buf
        sa.fill(0)
        sb.fill(0)
    for p, uids, mat2 in a_groups:
        sh = (p * step) % 360
        sa[uids] += mat2[:, sh : sh + 360]
    for p, uids, mat2 in b_groups:
        sh = (p * step) % 360
        sb[uids] += mat2[:, sh : sh + 360]
    mx = sa.max(axis=1, keepdims=True)
    ties = sa == mx
    tie_cnt = ties.sum(axis=1)
    hits = ((ties * sb).sum(axis=1) / tie_cnt).sum()
    return float(hits / n_b), n_b


def best_step_1_359(fast_pk):
    """
    Exact sweep over all 359 non-zero steps S in 1..359.
    """
    n_u, n_b, _, _ = fast_pk
    sa_buf = np.zeros((n_u, 360), dtype=np.int16)
    sb_buf = np.zeros((n_u, 360), dtype=np.int16)
    best_s = 1
    best_r = -1.0
    for s in range(1, 360):
        r, _ = score_step_fast(fast_pk, s, sa_buf, sb_buf)
        if r > best_r:
            best_r = r
            best_s = s
    return best_s, best_r, n_b


def score_step_scalar_ref(packed, m_arr, step):
    """
    Independent scalar reference implementation for sanity checking score_step_fast.
    """
    a_wids, a_pos, a_starts, b_wids, b_pos, b_starts = packed
    n_u = len(a_starts)
    total_hits = 0.0
    total_b = len(b_wids)
    for u in range(n_u):
        a0 = a_starts[u]
        a1 = a_starts[u + 1] if u + 1 < n_u else len(a_wids)
        b0 = b_starts[u]
        b1 = b_starts[u + 1] if u + 1 < n_u else len(b_wids)
        sa = np.zeros(360, dtype=np.int32)
        for i in range(a0, a1):
            sh = (int(a_pos[i]) * step) % 360
            sa += np.roll(m_arr[a_wids[i]], -sh)
        mx = int(sa.max())
        best_ds = np.flatnonzero(sa == mx)
        sb = np.zeros(360, dtype=np.int32)
        for i in range(b0, b1):
            sh = (int(b_pos[i]) * step) % 360
            sb += np.roll(m_arr[b_wids[i]], -sh)
        total_hits += float(sb[best_ds].mean())
    return total_hits / total_b if total_b else 0.0


def make_wline_shuf(pages, rng):
    out = []
    for pg in pages:
        new_paras = []
        for para in pg["paragraphs"]:
            new_lines = []
            for ln in para:
                ln_copy = list(ln)
                rng.shuffle(ln_copy)
                new_lines.append(ln_copy)
            new_paras.append(new_lines)
        out.append({"name": pg["name"], "paragraphs": new_paras})
    return out


def make_line_deal(pages, rng):
    out = []
    for pg in pages:
        toks = [w for para in pg["paragraphs"] for ln in para for w in ln]
        rng.shuffle(toks)
        idx = 0
        new_paras = []
        for para in pg["paragraphs"]:
            new_lines = []
            for ln in para:
                k = len(ln)
                new_lines.append(toks[idx : idx + k])
                idx += k
            new_paras.append(new_lines)
        out.append({"name": pg["name"], "paragraphs": new_paras})
    return out


def make_para_line_shuf(pages, rng):
    out = []
    for pg in pages:
        new_paras = []
        for para in pg["paragraphs"]:
            p_copy = list(para)
            rng.shuffle(p_copy)
            new_paras.append(p_copy)
        out.append({"name": pg["name"], "paragraphs": new_paras})
    return out


def make_arc_shift_m_arr(m_arr, rng):
    v = m_arr.shape[0]
    shifts = np.array([rng.randrange(360) for _ in range(v)], dtype=np.int32)
    m2_orig = np.hstack([m_arr, m_arr])
    return m2_orig[np.arange(v)[:, None], shifts[:, None] + ARANGE_360[None, :]]


# Worker globals for null sweeps
_W_ODD_PAGES = None
_W_EVEN_PAGES = None
_W_ALL_PAGES = None
_W_W2ID = None
_W_MARR = None
_W_M2 = None
_W_PACKED_ODD = None
_W_PACKED_EVEN = None
_W_PACKED_ALL = None


def _init_null_worker(odd_p, even_p, all_p, w2id, m_arr, m2, pk_odd, pk_even, pk_all):
    global _W_ODD_PAGES, _W_EVEN_PAGES, _W_ALL_PAGES, _W_W2ID, _W_MARR, _W_M2
    global _W_PACKED_ODD, _W_PACKED_EVEN, _W_PACKED_ALL
    _W_ODD_PAGES = odd_p
    _W_EVEN_PAGES = even_p
    _W_ALL_PAGES = all_p
    _W_W2ID = w2id
    _W_MARR = m_arr
    _W_M2 = m2
    _W_PACKED_ODD = pk_odd
    _W_PACKED_EVEN = pk_even
    _W_PACKED_ALL = pk_all


def _worker_null_part1(task):
    null_kind, draw_idx, seed_val = task
    rng = random.Random(seed_val)
    if null_kind == "WLINE_SHUF":
        odd_s = make_wline_shuf(_W_ODD_PAGES, rng)
        even_s = make_wline_shuf(_W_EVEN_PAGES, rng)
        pk_o = pack_word_step_units(odd_s, _W_W2ID)
        pk_e = pack_word_step_units(even_s, _W_W2ID)
        pk_a = pack_word_step_units(odd_s + even_s, _W_W2ID)
        m_cur = _W_MARR
    elif null_kind == "LINE_DEAL":
        odd_s = make_line_deal(_W_ODD_PAGES, rng)
        even_s = make_line_deal(_W_EVEN_PAGES, rng)
        pk_o = pack_word_step_units(odd_s, _W_W2ID)
        pk_e = pack_word_step_units(even_s, _W_W2ID)
        pk_a = pack_word_step_units(odd_s + even_s, _W_W2ID)
        m_cur = _W_MARR
    elif null_kind == "ARC_SHIFT":
        m_cur = make_arc_shift_m_arr(_W_MARR, rng)
        pk_o = _W_PACKED_ODD
        pk_e = _W_PACKED_EVEN
        pk_a = _W_PACKED_ALL
    else:
        raise ValueError(null_kind)

    fp_o = prepare_fast_packed(pk_o, m_cur)
    fp_e = prepare_fast_packed(pk_e, m_cur)
    fp_a = prepare_fast_packed(pk_a, m_cur)
    s_star, _, _ = best_step_1_359(fp_o)
    even_r, _ = score_step_fast(fp_e, s_star)
    canon_r = [score_step_fast(fp_a, cs)[0] for cs in CANONICAL_STEPS]
    return null_kind, even_r, canon_r


def _worker_null_part2(task):
    null_kind, draw_idx, seed_val = task
    rng = random.Random(seed_val)
    if null_kind == "PARA_LINE_SHUF":
        odd_s = make_para_line_shuf(_W_ODD_PAGES, rng)
        even_s = make_para_line_shuf(_W_EVEN_PAGES, rng)
        pk_o = pack_line_step_units(odd_s, _W_W2ID)
        pk_e = pack_line_step_units(even_s, _W_W2ID)
        pk_a = pack_line_step_units(odd_s + even_s, _W_W2ID)
        m_cur = _W_MARR
    elif null_kind == "PARA_SHUF_SYM":
        pk_o = pack_line_step_para_shuf_sym(_W_ODD_PAGES, _W_W2ID, rng)
        pk_e = pack_line_step_para_shuf_sym(_W_EVEN_PAGES, _W_W2ID, rng)
        pk_a = pack_line_step_para_shuf_sym(_W_ALL_PAGES, _W_W2ID, rng)
        m_cur = _W_MARR
    elif null_kind == "ARC_SHIFT":
        m_cur = make_arc_shift_m_arr(_W_MARR, rng)
        pk_o = _W_PACKED_ODD
        pk_e = _W_PACKED_EVEN
        pk_a = _W_PACKED_ALL
    else:
        raise ValueError(null_kind)

    fp_o = prepare_fast_packed(pk_o, m_cur)
    fp_e = prepare_fast_packed(pk_e, m_cur)
    fp_a = prepare_fast_packed(pk_a, m_cur)
    s_star, _, _ = best_step_1_359(fp_o)
    even_r, _ = score_step_fast(fp_e, s_star)
    canon_r = [score_step_fast(fp_a, cs)[0] for cs in CANONICAL_STEPS]
    return null_kind, even_r, canon_r


def build_plant_corpora(zl_pages, prof_masks):
    """
    Build PLANT_WORD_STEP (S_word = +21 deg) and PLANT_LINE_STEP (S_line = +21 deg)
    on the exact ZL_B folio/paragraph/line/word-count skeleton.
    85% wheel (50% BASELINE_1T + 50% DIAMETER_180, frequency-weighted real ZL_B informative types
    active at the target delta) / 15% real Currier B OOV words.
    """
    freq = Counter(w for pg in zl_pages for para in pg["paragraphs"] for ln in para for w in ln)
    m_b1 = prof_masks["BASELINE_1T"]
    m_d180 = prof_masks["DIAMETER_180"]

    b1_by_d = [[] for _ in range(360)]
    b1_w_by_d = [[] for _ in range(360)]
    d180_by_d = [[] for _ in range(360)]
    d180_w_by_d = [[] for _ in range(360)]
    oov_words = []
    oov_weights = []

    for w, c in freq.items():
        s1 = int(m_b1[w].sum())
        s2 = int(m_d180[w].sum())
        if s1 == 0 and s2 == 0:
            oov_words.append(w)
            oov_weights.append(c)
        if 1 <= s1 <= 359:
            for d in np.flatnonzero(m_b1[w]):
                b1_by_d[d].append(w)
                b1_w_by_d[d].append(c)
        if 1 <= s2 <= 359:
            for d in np.flatnonzero(m_d180[w]):
                d180_by_d[d].append(w)
                d180_w_by_d[d].append(c)

    valid_d = sum(1 for d in range(360) if b1_by_d[d] and d180_by_d[d])
    assert valid_d == 360, f"Expected 360 valid deltas, got {valid_d}"
    assert oov_words, "Empty OOV word pool"

    def draw_word(rng, d):
        if rng.random() >= 0.85:
            return rng.choices(oov_words, weights=oov_weights, k=1)[0]
        if rng.random() < 0.50:
            return rng.choices(b1_by_d[d], weights=b1_w_by_d[d], k=1)[0]
        return rng.choices(d180_by_d[d], weights=d180_w_by_d[d], k=1)[0]

    # PLANT_WORD_STEP
    rng_w = random.Random(det_seed("PLANT_WORD_STEP"))
    plant_word_pages = []
    for pg in zl_pages:
        new_paras = []
        for para in pg["paragraphs"]:
            new_lines = []
            for ln in para:
                d0 = rng_w.randrange(360)
                new_ln = [draw_word(rng_w, (d0 + j * PLANT_STEP) % 360) for j in range(len(ln))]
                new_lines.append(new_ln)
            new_paras.append(new_lines)
        plant_word_pages.append({"name": pg["name"], "paragraphs": new_paras})

    # PLANT_LINE_STEP
    rng_l = random.Random(det_seed("PLANT_LINE_STEP"))
    plant_line_pages = []
    for pg in zl_pages:
        new_paras = []
        for para in pg["paragraphs"]:
            d0 = rng_l.randrange(360)
            new_lines = []
            for l_idx, ln in enumerate(para):
                dl = (d0 + l_idx * PLANT_STEP) % 360
                new_ln = [draw_word(rng_l, dl) for _ in range(len(ln))]
                new_lines.append(new_ln)
            new_paras.append(new_lines)
        plant_line_pages.append({"name": pg["name"], "paragraphs": new_paras})

    return plant_word_pages, plant_line_pages, valid_d


def eval_part(part_id, corpus_name, profile_name, pages, mask_map):
    t0 = time.time()
    odd_pages = [pg for i, pg in enumerate(pages) if i % 2 == 0]
    even_pages = [pg for i, pg in enumerate(pages) if i % 2 == 1]
    w2id, m_arr, m2 = build_vocab_table(mask_map)

    if part_id == 1:
        pk_odd = pack_word_step_units(odd_pages, w2id)
        pk_even = pack_word_step_units(even_pages, w2id)
        pk_all = pack_word_step_units(pages, w2id)
        null_kinds = ("WLINE_SHUF", "ARC_SHIFT", "LINE_DEAL")
        worker_fn = _worker_null_part1
    else:
        pk_odd = pack_line_step_units(odd_pages, w2id)
        pk_even = pack_line_step_units(even_pages, w2id)
        pk_all = pack_line_step_units(pages, w2id)
        null_kinds = ("PARA_LINE_SHUF", "ARC_SHIFT", "PARA_SHUF_SYM")
        worker_fn = _worker_null_part2

    fp_odd = prepare_fast_packed(pk_odd, m_arr)
    fp_even = prepare_fast_packed(pk_even, m_arr)
    fp_all = prepare_fast_packed(pk_all, m_arr)

    s_star, odd_rate, n_odd = best_step_1_359(fp_odd)
    even_rate, n_even = score_step_fast(fp_even, s_star)
    s0_even_rate, _ = score_step_fast(fp_even, 0)
    even_best_s, even_best_r, _ = best_step_1_359(fp_even)

    canon_obs = []
    n_all = len(pk_all[3])
    for cs in CANONICAL_STEPS:
        r_c, _ = score_step_fast(fp_all, cs)
        canon_obs.append(r_c)

    tasks = []
    for nk in null_kinds:
        for i in range(N_NULL):
            tasks.append((nk, i, det_seed(part_id, corpus_name, profile_name, nk, i)))

    null_even = {nk: [] for nk in null_kinds}
    null_canon = {nk: [[] for _ in CANONICAL_STEPS] for nk in null_kinds}

    ctx = mp.get_context("fork")
    with ctx.Pool(
        N_WORKERS,
        initializer=_init_null_worker,
        initargs=(odd_pages, even_pages, pages, w2id, m_arr, m2, pk_odd, pk_even, pk_all),
    ) as pool:
        for nk, ev_r, can_r in pool.imap_unordered(worker_fn, tasks, chunksize=4):
            null_even[nk].append(ev_r)
            for idx_c, val_c in enumerate(can_r):
                null_canon[nk][idx_c].append(val_c)

    dt = time.time() - t0
    nk1, nk2, nk3 = null_kinds
    gt1 = sum(1 for x in null_even[nk1] if even_rate > x)
    gt2 = sum(1 for x in null_even[nk2] if even_rate > x)
    gt3 = sum(1 for x in null_even[nk3] if even_rate > x)
    m1 = float(np.mean(null_even[nk1]))
    m2_v = float(np.mean(null_even[nk2]))
    m3 = float(np.mean(null_even[nk3]))

    print(
        f"  P{part_id} {corpus_name:16s} {profile_name:13s} ({dt:5.1f}s) | "
        f"S*={s_star:3d} (odd={100*odd_rate:5.2f}%, even_best={even_best_s:3d}@{100*even_best_r:5.2f}%) | "
        f"even_carry={100*even_rate:5.2f}% (S0={100*s0_even_rate:5.2f}%, n={n_even}) | "
        f"{nk1[:4]}:{gt1:3d}[{100*m1:5.2f}] ARC:{gt2:3d}[{100*m2_v:5.2f}] {nk3[:4]}:{gt3:3d}[{100*m3:5.2f}]",
        flush=True,
    )

    main_row = {
        "corpus": corpus_name,
        "profile": profile_name,
        "n_odd": n_odd,
        "n_even": n_even,
        "s_star_odd": s_star,
        "odd_pct": f"{100*odd_rate:.2f}",
        "even_pct": f"{100*even_rate:.2f}",
        "s0_even_pct": f"{100*s0_even_rate:.2f}",
        "even_best_s": even_best_s,
        "even_best_pct": f"{100*even_best_r:.2f}",
        f"{nk1.lower()}_mean": f"{100*m1:.2f}",
        f"gt_{nk1.lower()}": f"{gt1}/{N_NULL}",
        "arc_mean": f"{100*m2_v:.2f}",
        "gt_arc": f"{gt2}/{N_NULL}",
        f"{nk3.lower()}_mean": f"{100*m3:.2f}",
        f"gt_{nk3.lower()}": f"{gt3}/{N_NULL}",
    }

    canon_rows = []
    for idx_c, cs in enumerate(CANONICAL_STEPS):
        obs_c = canon_obs[idx_c]
        c_gt1 = sum(1 for x in null_canon[nk1][idx_c] if obs_c > x)
        c_gt2 = sum(1 for x in null_canon[nk2][idx_c] if obs_c > x)
        c_gt3 = sum(1 for x in null_canon[nk3][idx_c] if obs_c > x)
        canon_rows.append(
            {
                "part": f"P{part_id}",
                "corpus": corpus_name,
                "profile": profile_name,
                "step_deg": cs,
                "n_all": n_all,
                "obs_pct": f"{100*obs_c:.2f}",
                "null1_name": nk1,
                "null1_mean": f"{100*np.mean(null_canon[nk1][idx_c]):.2f}",
                "gt_null1": f"{c_gt1}/{N_NULL}",
                "arc_mean": f"{100*np.mean(null_canon[nk2][idx_c]):.2f}",
                "gt_arc": f"{c_gt2}/{N_NULL}",
                "null3_name": nk3,
                "null3_mean": f"{100*np.mean(null_canon[nk3][idx_c]):.2f}",
                "gt_null3": f"{c_gt3}/{N_NULL}",
            }
        )

    return main_row, canon_rows


def main():
    t_start = time.time()

    # Sanity 1: I290 exact check & rasterizer verification
    for w_check in ("qokeeody", "qokeody"):
        variants = envelope.decompose_spellings((w_check,), rings=thread.RINGS)
        comps = [
            c
            for v in variants
            for c in thread.compositions(
                v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=("12|34",), same=thread.CLEAN
            )
        ]
        ref_turns = thread.one_thread_turns(comps, grouping="12|34", cuts=thread.PROTOTYPE_CUTS)
        m_fast = rasterize_arcs_fast(ref_turns)
        m_ref = np.array([1 if thread.holds_at(ref_turns, float(d)) else 0 for d in range(360)], dtype=np.uint8)
        assert np.array_equal(m_fast, m_ref), f"Rasterizer mismatch on {w_check}"
        assert m_fast[330] == 1, f"{w_check} not active at delta=-30 deg"
    print("[Sanity 1 I290 & Rasterizer] qokeeody & qokeody active at delta=-30 deg, fast rasterizer 100% exact.", flush=True)

    zl_pages = load_currier_b_pages("zl")
    it_pages = load_currier_b_pages("it")
    zl_words = {w for pg in zl_pages for para in pg["paragraphs"] for ln in para for w in ln}
    it_words = {w for pg in it_pages for para in pg["paragraphs"] for ln in para for w in ln}
    all_words = sorted(zl_words | it_words)

    all_subs = set(all_words)
    for w in all_words:
        units = UNIT_RE.findall(w)
        for k in range(1, len(units)):
            all_subs.add("".join(units[:k]))
            all_subs.add("".join(units[k:]))
    all_subs = sorted(all_subs)
    print(f"Loaded B: ZL words={len(zl_words)}, IT words={len(it_words)}, unique substrings={len(all_subs)}", flush=True)

    t1 = time.time()
    chunks = [all_subs[i : i + 250] for i in range(0, len(all_subs), 250)]
    dp_cache = {}
    t1_cache = {}
    ctx = mp.get_context("fork")
    with ctx.Pool(N_WORKERS) as pool:
        for res in pool.imap_unordered(_worker_sub_batch, chunks):
            for s, dp, m1 in res:
                dp_cache[s] = dp
                t1_cache[s] = m1
    print(f"Precomputed {len(all_subs)} substring disc_pairs in {time.time() - t1:.1f}s.", flush=True)

    t2 = time.time()
    global _G_DP, _G_T1
    _G_DP = dp_cache
    _G_T1 = t1_cache
    w_chunks = [all_words[i : i + 200] for i in range(0, len(all_words), 200)]
    prof_masks = {"BASELINE_1T": {}, "DIAMETER_180": {}}
    with ctx.Pool(N_WORKERS) as pool:
        for res in pool.imap_unordered(_worker_word_profiles, w_chunks):
            for w, m1, m180 in res:
                prof_masks["BASELINE_1T"][w] = m1
                prof_masks["DIAMETER_180"][w] = m180
    print(f"Computed BASELINE_1T and DIAMETER_180 masks for {len(all_words)} words in {time.time() - t2:.1f}s.", flush=True)

    # Sanity 2: Vectorized vs scalar tie-averaged verification on 20 random steps
    rng_san = random.Random(det_seed("SANITY_VEC"))
    test_steps = [0, 5, 21, 90, 180] + [rng_san.randrange(1, 360) for _ in range(15)]
    w2id_san, m_arr_san, m2_san = build_vocab_table(prof_masks["BASELINE_1T"])
    pk1_san = pack_word_step_units(zl_pages[:8], w2id_san)
    pk2_san = pack_line_step_units(zl_pages[:8], w2id_san)
    fp1_san = prepare_fast_packed(pk1_san, m_arr_san)
    fp2_san = prepare_fast_packed(pk2_san, m_arr_san)
    max_err1 = max(abs(score_step_fast(fp1_san, s)[0] - score_step_scalar_ref(pk1_san, m_arr_san, s)) for s in test_steps)
    max_err2 = max(abs(score_step_fast(fp2_san, s)[0] - score_step_scalar_ref(pk2_san, m_arr_san, s)) for s in test_steps)
    assert max_err1 < 1e-12 and max_err2 < 1e-12, f"Vec/scalar mismatch: {max_err1}, {max_err2}"
    print(f"[Sanity 2 Vec vs Scalar] 20 steps exact on Part 1 (max_err={max_err1:.2e}) & Part 2 (max_err={max_err2:.2e}).", flush=True)

    plant_word_pages, plant_line_pages, valid_d = build_plant_corpora(zl_pages, prof_masks)
    print(f"[Plant Setup] PLANT_WORD_STEP & PLANT_LINE_STEP at S=+{PLANT_STEP} deg: valid_deltas={valid_d}/360, 85% wheel / 15% OOV.", flush=True)

    p1_rows = []
    p2_rows = []
    canon_rows = []

    print("\n=== PART 1: PER-WORD STEPPING ALONG A LINE (delta_0 + j * S_word, 100x nulls) ===", flush=True)
    for cname, pgs in (("ZL_B", zl_pages), ("IT_B", it_pages), ("PLANT_WORD_STEP", plant_word_pages)):
        for pname in ("BASELINE_1T", "DIAMETER_180"):
            r_main, r_can = eval_part(1, cname, pname, pgs, prof_masks[pname])
            p1_rows.append(r_main)
            canon_rows.extend(r_can)

    print("\n=== PART 2: PER-LINE STEPPING ALONG A PARAGRAPH (delta_0 + l * S_line, 100x nulls) ===", flush=True)
    for cname, pgs in (("ZL_B", zl_pages), ("IT_B", it_pages), ("PLANT_LINE_STEP", plant_line_pages)):
        for pname in ("BASELINE_1T", "DIAMETER_180"):
            r_main, r_can = eval_part(2, cname, pname, pgs, prof_masks[pname])
            p2_rows.append(r_main)
            canon_rows.extend(r_can)

    with open(os.path.join(OUT_DIR, "word_step_results.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(p1_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(p1_rows)

    with open(os.path.join(OUT_DIR, "line_step_results.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(p2_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(p2_rows)

    with open(os.path.join(OUT_DIR, "canonical_steps.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(canon_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(canon_rows)

    print(f"\nDone in {time.time() - t_start:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
