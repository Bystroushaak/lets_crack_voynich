"""
Standalone label first sign as wheel setting on box.wheel.thread
(popisek_jako_radek, Form (a)) (I637).

Follows pre-registered plan.md (commit b3bdcf5a) with zero parameter deviations.
Directly calls box.wheel.thread, box.wheel.envelope, box.wheel.arcs,
box.sources.wheel.glyphs(2), and box.sources.pages.
"""

import csv
import multiprocessing as mp
import os
import random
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
from box.wheel import envelope
from box.wheel import thread

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261221
N_NULL = 200
N_WORKERS = 6

G1 = 360
GRID_1D = np.arange(G1, dtype=np.float64)

G2 = 72
STEP_2D = 5.0
GRID_2D = np.arange(G2, dtype=np.float64) * STEP_2D
IDX_G2 = np.arange(G2, dtype=np.int32)
DIFF_IDX_2D = (IDX_G2[None, :] - IDX_G2[:, None]) % G2

GROUPINGS_3D = thread.TWO_TURN_GROUPINGS  # ("1|2|34", "1|23|4", "12|3|4")
ALL_GROUPINGS = ("12|34",) + GROUPINGS_3D

ASSIGNMENTS_3D = [
    ("1|2|34", "D2", "page=1|2;set=34"),
    ("1|2|34", "D1", "page=1|34;set=2"),
    ("1|2|34", "D0", "page=2|34;set=1"),
    ("1|23|4", "D2", "page=1|23;set=4"),
    ("1|23|4", "D1", "page=1|4;set=23"),
    ("1|23|4", "D0", "page=23|4;set=1"),
    ("12|3|4", "D2", "page=12|3;set=4"),
    ("12|3|4", "D1", "page=12|4;set=3"),
    ("12|3|4", "D0", "page=3|4;set=12"),
]

ALL_CONFIGS = [("12|34", "D1", "page=-;set=34")] + ASSIGNMENTS_3D
EXCLUDED_PAGES = {"f57v", "f66r", "f49v", "f76r"}
MULTI_CHAR_OPENERS = ("ch", "sh", "ckh", "cth", "cph", "cfh")


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def load_ring2_geometry():
    r2 = wheel_src.glyphs(2)
    assert len(r2) == 68
    theta = np.zeros((17, 4), dtype=np.float64)
    sign_to_place = {}
    for p in range(17):
        for q in range(4):
            g = r2[q * 17 + p]
            theta[p, q] = (0.5 * (g.glyphs[0].start + g.glyphs[-1].end)) % 360.0
            sign_to_place[g.text] = p
    assert sign_to_place["p"] == sign_to_place["f"] == 8
    return theta, sign_to_place


def strip_r2_c0(word, r2_single_chars):
    if not word or len(word) < 2:
        return None
    if word.startswith(MULTI_CHAR_OPENERS):
        return None
    c0 = word[0]
    if c0 not in r2_single_chars:
        return None
    rest = word[1:]
    if not rest:
        return None
    return c0, rest


def arc_mask_1d(a, grid_deg):
    lo, hi = a
    span = hi - lo
    if span >= 360.0 - 1e-9:
        return np.ones(len(grid_deg), dtype=np.uint8)
    return (((grid_deg - lo) % 360.0) <= (span + 1e-9)).astype(np.uint8)


def region_mask_12_34(reg):
    a, b = reg.discs
    if a is None or b is None:
        return np.ones(G1, dtype=np.uint8)
    return arc_mask_1d(arcs.arc(a[0] - b[1], a[1] - b[0]), GRID_1D)


def region_mask_2d(reg):
    a, b1, b2 = reg.discs
    used = (a is not None) + (b1 is not None) + (b2 is not None)
    if used <= 1:
        return np.ones((G2, G2), dtype=np.uint8)
    m = np.ones((G2, G2), dtype=np.uint8)
    if a is not None and b1 is not None:
        m1 = arc_mask_1d(arcs.arc(a[0] - b1[1], a[1] - b1[0]), GRID_2D)
        m &= m1[:, None]
    if a is not None and b2 is not None:
        m2 = arc_mask_1d(arcs.arc(a[0] - b2[1], a[1] - b2[0]), GRID_2D)
        m &= m2[None, :]
    if b1 is not None and b2 is not None:
        m12 = arc_mask_1d(arcs.arc(b1[0] - b2[1], b1[1] - b2[0]), GRID_2D)
        m &= m12[DIFF_IDX_2D]
    if used == 3:
        s_sum = (a[1] - a[0]) + (b1[1] - b1[0]) + (b2[1] - b2[0])
        if s_sum >= 360.0 - 1e-6:
            for i1, i2 in np.argwhere(m):
                if not reg.holds((float(i1) * STEP_2D, float(i2) * STEP_2D)):
                    m[i1, i2] = 0
    return m


def compute_word_1d_only(word):
    variants = envelope.decompose_spellings((word,), rings=thread.RINGS)
    comps = [
        c
        for v in variants
        for c in thread.compositions(
            v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=("12|34",), same=thread.CLEAN
        )
    ]
    m1 = np.zeros(G1, dtype=np.uint8)
    for c in comps:
        reg = c.region("12|34")
        if reg is None:
            continue
        m1 |= region_mask_12_34(reg)
        if m1.all():
            break
    return word, m1


def compute_word_all(word):
    variants = envelope.decompose_spellings((word,), rings=thread.RINGS)
    comps = [
        c
        for v in variants
        for c in thread.compositions(
            v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=ALL_GROUPINGS, same=thread.CLEAN
        )
    ]
    out = {}
    m1 = np.zeros(G1, dtype=np.uint8)
    for c in comps:
        reg = c.region("12|34")
        if reg is None:
            continue
        m1 |= region_mask_12_34(reg)
        if m1.all():
            break
    out["12|34"] = m1
    for g in GROUPINGS_3D:
        m2 = np.zeros((G2, G2), dtype=np.uint8)
        for c in comps:
            reg = c.region(g)
            if reg is None:
                continue
            m2 |= region_mask_2d(reg)
            if m2.all():
                break
        out[g] = m2
    return word, out


def _worker_1d(words):
    return [compute_word_1d_only(w) for w in words]


def _worker_all(words):
    return [compute_word_all(w) for w in words]


def transform_mask_for_config(mask, grouping, set_disc):
    if grouping == "12|34":
        return mask[None, :]
    if set_disc == "D2":
        return mask
    if set_disc == "D1":
        return mask.T
    if set_disc == "D0":
        p_idx = IDX_G2[:, None]
        l_idx = IDX_G2[None, :]
        return mask[l_idx, (l_idx + p_idx) % G2]
    raise ValueError(set_disc)


def load_labels(reading, r2_single_chars, sign_to_place):
    out = []
    for p in sources.pages(reading, kind="L"):
        if p.name in EXCLUDED_PAGES:
            continue
        for ln in p.lines():
            for w in ln:
                if w.uncertain or not w.written:
                    continue
                res = strip_r2_c0(w.written, r2_single_chars)
                if res is not None:
                    c0, rest = res
                    out.append((p.name, p.hand, w.written, c0, sign_to_place[c0], rest))
    return out


def load_prose_interior(reading, r2_single_chars, sign_to_place):
    out = []
    for p in sources.pages(reading, kind="P"):
        if p.name in EXCLUDED_PAGES:
            continue
        for ln in p.lines():
            for j, w in enumerate(ln):
                if j == 0 or w.uncertain or not w.written:
                    continue
                res = strip_r2_c0(w.written, r2_single_chars)
                if res is not None:
                    c0, rest = res
                    out.append((p.name, p.hand, w.written, c0, sign_to_place[c0], rest))
    return out


def compute_shift_table(theta_r2, step_deg, K):
    shifts = np.zeros((2, 17, 4), dtype=np.int32)
    for di, d in enumerate((1.0, -1.0)):
        shifts[di] = np.rint((d * theta_r2) / step_deg).astype(np.int32) % K
    return shifts


def score_global_fixed_q(sign_mat2, active_places, shifts_tbl):
    """
    sign_mat2: float64 (S, P, 2*K), already scaled by weight (1/n_tot for TOKEN, 1/(S*n_s) for MACRO).
    """
    S, P, K2 = sign_mat2.shape
    K = K2 // 2
    best = -1.0
    for di in range(2):
        for q in range(4):
            acc = np.zeros((P, K), dtype=np.float64)
            sh_q = shifts_tbl[di, :, q]
            for s in range(S):
                sh = int(sh_q[active_places[s]])
                acc += sign_mat2[s, :, sh : sh + K]
            v = float(acc.max())
            if v > best:
                best = v
    return best


def score_global_any_q(sign_mat2, active_places, shifts_tbl):
    """
    Global dir, per-c0-sign q(c_0) in {0..3}.
    """
    S, P, K2 = sign_mat2.shape
    K = K2 // 2
    best = -1.0
    for di in range(2):
        acc = np.zeros((P, K), dtype=np.float64)
        sh_d = shifts_tbl[di]
        for s in range(S):
            pl = int(active_places[s])
            s0, s1, s2, s3 = int(sh_d[pl, 0]), int(sh_d[pl, 1]), int(sh_d[pl, 2]), int(sh_d[pl, 3])
            m0 = np.maximum(sign_mat2[s, :, s0 : s0 + K], sign_mat2[s, :, s1 : s1 + K])
            m1 = np.maximum(sign_mat2[s, :, s2 : s2 + K], sign_mat2[s, :, s3 : s3 + K])
            acc += np.maximum(m0, m1)
        v = float(acc.max())
        if v > best:
            best = v
    return best


def score_per_page_fixed_q(page_sign_mats2, page_sign_places, shifts_1d):
    """
    page_sign_mats2: list of (S_pg, 720) int16 arrays; page_sign_places: list of int32 arrays (S_pg,).
    Global (q, dir), one free d_0(page) per page.
    """
    best = -1
    for di in range(2):
        for q in range(4):
            sh_q = shifts_1d[di, :, q]
            tot = 0
            for mat2, pls in zip(page_sign_mats2, page_sign_places):
                acc = np.zeros(G1, dtype=np.int16)
                for s in range(len(pls)):
                    sh = int(sh_q[pls[s]])
                    acc += mat2[s, sh : sh + G1]
                tot += int(acc.max())
            if tot > best:
                best = tot
    return best


def score_per_page_any_q(page_tok_mats2, page_tok_places, shifts_1d):
    """
    page_tok_mats2: list of (L_pg, 720) uint8 arrays; page_tok_places: list of int32 arrays (L_pg,).
    Global dir, per-label q_l in {0..3}, one free d_0(page) per page.
    """
    best = -1
    for di in range(2):
        sh_d = shifts_1d[di]
        tot = 0
        for mat2, pls in zip(page_tok_mats2, page_tok_places):
            acc = np.zeros(G1, dtype=np.int16)
            for i in range(len(pls)):
                pl = int(pls[i])
                s0, s1, s2, s3 = int(sh_d[pl, 0]), int(sh_d[pl, 1]), int(sh_d[pl, 2]), int(sh_d[pl, 3])
                m0 = np.maximum(mat2[i, s0 : s0 + G1], mat2[i, s1 : s1 + G1])
                m1 = np.maximum(mat2[i, s2 : s2 + G1], mat2[i, s3 : s3 + G1])
                acc += np.maximum(m0, m1)
            tot += int(acc.max())
        if tot > best:
            best = tot
    return best


def eval_part1_global(sign_counts_mat, active_places, sign_n_info, shifts_tbl, scope, mode, rng_seed):
    """
    sign_counts_mat: (S, P, K) raw hit counts per distinct active Ring-2 place.
    scope in ('GLOBAL_TOKEN', 'GLOBAL_MACRO'); mode in ('FIXED_Q', 'ANY_Q').
    """
    if scope == "GLOBAL_MACRO":
        keep = [i for i, n in enumerate(sign_n_info) if n >= 3]
        sub_mat = sign_counts_mat[keep].astype(np.float64)
        sub_places = np.array([active_places[i] for i in keep], dtype=np.int32)
        sub_n = [sign_n_info[i] for i in keep]
        for i, n in enumerate(sub_n):
            sub_mat[i] /= float(n)
        sub_mat /= float(len(keep))
        n_eff = sum(sub_n)
    else:
        sub_mat = sign_counts_mat.astype(np.float64) / float(sum(sign_n_info))
        sub_places = np.array(active_places, dtype=np.int32)
        n_eff = sum(sign_n_info)

    mat2 = np.concatenate([sub_mat, sub_mat], axis=2)
    scorer = score_global_fixed_q if mode == "FIXED_Q" else score_global_any_q
    obs = 100.0 * scorer(mat2, sub_places, shifts_tbl)

    rng = np.random.default_rng(rng_seed)
    nulls = np.empty(N_NULL, dtype=np.float64)
    for r in range(N_NULL):
        perm17 = rng.permutation(17)
        nulls[r] = 100.0 * scorer(mat2, perm17[sub_places], shifts_tbl)
    gt = int(np.sum(obs > nulls + 1e-12))
    return obs, float(nulls.mean()), gt, n_eff, len(sub_places)


def eval_part1_per_page(page_groups, shifts_1d, mode, rng_seed):
    """
    page_groups: list of (page_name, list of (place, mask_1d)) for pages with >= 2 distinct places.
    """
    n_tot = sum(len(xs) for _, xs in page_groups)
    rng = np.random.default_rng(rng_seed)
    if mode == "FIXED_Q":
        pg_mats2 = []
        pg_pls = []
        for _, xs in page_groups:
            by_pl = defaultdict(lambda: np.zeros(G1, dtype=np.int16))
            for pl, m in xs:
                by_pl[pl] += m
            pls = sorted(by_pl.keys())
            mat = np.stack([by_pl[p] for p in pls], axis=0)
            pg_mats2.append(np.concatenate([mat, mat], axis=1))
            pg_pls.append(np.array(pls, dtype=np.int32))
        obs = 100.0 * score_per_page_fixed_q(pg_mats2, pg_pls, shifts_1d) / n_tot
        nulls = np.empty(N_NULL, dtype=np.float64)
        for r in range(N_NULL):
            perm17 = rng.permutation(17)
            p_pls = [perm17[arr] for arr in pg_pls]
            nulls[r] = 100.0 * score_per_page_fixed_q(pg_mats2, p_pls, shifts_1d) / n_tot
    else:
        pg_mats2 = []
        pg_pls = []
        for _, xs in page_groups:
            mat = np.stack([m for _, m in xs], axis=0)
            pg_mats2.append(np.concatenate([mat, mat], axis=1))
            pg_pls.append(np.array([pl for pl, _ in xs], dtype=np.int32))
        obs = 100.0 * score_per_page_any_q(pg_mats2, pg_pls, shifts_1d) / n_tot
        nulls = np.empty(N_NULL, dtype=np.float64)
        for r in range(N_NULL):
            perm17 = rng.permutation(17)
            p_pls = [perm17[arr] for arr in pg_pls]
            nulls[r] = 100.0 * score_per_page_any_q(pg_mats2, p_pls, shifts_1d) / n_tot
    gt = int(np.sum(obs > nulls + 1e-12))
    return obs, float(nulls.mean()), gt, n_tot, len(page_groups)


def eval_part2_carry(items_by_c0, masks_1d, type_shifts=None):
    """
    items_by_c0: dict c0 -> list of strictly informative rest strings in reading order.
    Returns (token_diff_carry_pct, n_b_diff, type_carry_pct, n_odd_types).
    """
    td_num = 0.0
    td_den = 0
    ty_num = 0.0
    ty_den = 0

    def get_m(w):
        m = masks_1d[w]
        if type_shifts is not None:
            return np.roll(m, type_shifts[w])
        return m

    for c0 in sorted(items_by_c0.keys()):
        seq = items_by_c0[c0]
        if len(seq) >= 6:
            split_a = seq[0::2]
            split_b = seq[1::2]
            a_types = set(split_a)
            b_diff = [w for w in split_b if w not in a_types]
            if b_diff:
                acc = np.zeros(G1, dtype=np.int32)
                for w in split_a:
                    acc += get_m(w)
                mx = acc.max()
                best_ds = np.flatnonzero(acc == mx)
                b_acc = np.zeros(G1, dtype=np.int32)
                for w in b_diff:
                    b_acc += get_m(w)
                td_num += float(b_acc[best_ds].mean())
                td_den += len(b_diff)

        utypes = sorted(set(seq))
        if len(utypes) >= 6:
            ta = utypes[0::2]
            tb = utypes[1::2]
            acc = np.zeros(G1, dtype=np.int32)
            for w in ta:
                acc += get_m(w)
            mx = acc.max()
            best_ds = np.flatnonzero(acc == mx)
            b_acc = np.zeros(G1, dtype=np.int32)
            for w in tb:
                b_acc += get_m(w)
            ty_num += float(b_acc[best_ds].mean())
            ty_den += len(tb)

    td_pct = 100.0 * td_num / td_den if td_den else 0.0
    ty_pct = 100.0 * ty_num / ty_den if ty_den else 0.0
    return td_pct, td_den, ty_pct, ty_den


def run_startup_sanity_checks(labels_zl, labels_it, masks_1d, masks_3d, theta_r2):
    print("=== STARTUP SANITY CHECKS ===")
    assert len(labels_zl) == 896 and len(labels_it) == 771, (len(labels_zl), len(labels_it))
    for lbls in (labels_zl, labels_it):
        for _, _, w, _, _, _ in lbls:
            assert not w.startswith(MULTI_CHAR_OPENERS), f"Leaked multi-char opener: {w}"
    p_zl = len({pg for pg in set(x[0] for x in labels_zl) if len({x[3] for x in labels_zl if x[0] == pg}) >= 2})
    p_it = len({pg for pg in set(x[0] for x in labels_it) if len({x[3] for x in labels_it if x[0] == pg}) >= 2})
    assert p_zl == 46 and p_it == 44, (p_zl, p_it)
    print(f"  [OK 1] Canonical labels: ZL={len(labels_zl)} ({p_zl} multi-c0 pages), IT={len(labels_it)} ({p_it} multi-c0 pages), 0 leaked openers")

    # 2. 8,000 rasterizer checks vs Region.holds + I290
    rng = random.Random(SEED)
    sample_ws = rng.sample(sorted(masks_3d.keys()), 100)
    bh = 0
    for w in sample_ws:
        variants = envelope.decompose_spellings((w,), rings=thread.RINGS)
        comps = [
            c
            for v in variants
            for c in thread.compositions(
                v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=ALL_GROUPINGS, same=thread.CLEAN
            )
        ]
        m1 = masks_1d[w]
        for _ in range(20):
            d = rng.randrange(G1)
            ref = any(c.region("12|34") is not None and c.region("12|34").holds((float(d),)) for c in comps)
            if bool(m1[d]) != ref:
                near = any(
                    c.region("12|34") is not None
                    and (c.region("12|34").holds((float(d) - 1e-6,)) or c.region("12|34").holds((float(d) + 1e-6,)))
                    for c in comps
                )
                assert bool(m1[d]) == near, f"12|34 mismatch {w} {d}"
                bh += 1
        for g in GROUPINGS_3D:
            m2 = masks_3d[w][g]
            for _ in range(20):
                i1, i2 = rng.randrange(G2), rng.randrange(G2)
                d1, d2 = float(i1) * STEP_2D, float(i2) * STEP_2D
                ref = any(c.region(g) is not None and c.region(g).holds((d1, d2)) for c in comps)
                if bool(m2[i1, i2]) != ref:
                    near = any(
                        c.region(g) is not None
                        and any(
                            c.region(g).holds((d1 + e1, d2 + e2))
                            for e1 in (-1e-6, 0.0, 1e-6)
                            for e2 in (-1e-6, 0.0, 1e-6)
                        )
                        for c in comps
                    )
                    assert bool(m2[i1, i2]) == near, f"{g} mismatch {w} ({i1},{i2})"
                    bh += 1
    for w in ("qokeeody", "qokeody"):
        assert masks_1d[w][330] == 1
        assert masks_3d[w]["1|2|34"][0, 66] == 1
        assert masks_3d[w]["12|3|4"][66, 66] == 1
    print(f"  [OK 2] 8,000 rasterizer checks vs Region.holds passed 100% (IEEE-754 tol hits={bh}) + I290 verified")

    # 3. Verify Part 1 vectorized scorers vs naive scalar loops
    rng_np = np.random.default_rng(SEED)
    for K, P, step in ((360, 1, 1.0), (72, 72, 5.0)):
        S = 6
        t_mat = rng_np.uniform(0.0, 1.0, size=(S, P, K))
        t_mat2 = np.concatenate([t_mat, t_mat], axis=2)
        t_pls = np.array([0, 2, 5, 10, 14, 15], dtype=np.int32)
        sh_tbl = compute_shift_table(theta_r2, step, K)

        ref_fq = -1.0
        for di in range(2):
            for q in range(4):
                for p in range(P):
                    for k0 in range(K):
                        tot = sum(t_mat[s, p, (k0 + int(sh_tbl[di, t_pls[s], q])) % K] for s in range(S))
                        if tot > ref_fq:
                            ref_fq = tot
        assert abs(score_global_fixed_q(t_mat2, t_pls, sh_tbl) - ref_fq) < 1e-12

        ref_aq = -1.0
        for di in range(2):
            for p in range(P):
                for k0 in range(K):
                    tot = sum(
                        max(t_mat[s, p, (k0 + int(sh_tbl[di, t_pls[s], q])) % K] for q in range(4))
                        for s in range(S)
                    )
                    if tot > ref_aq:
                        ref_aq = tot
        assert abs(score_global_any_q(t_mat2, t_pls, sh_tbl) - ref_aq) < 1e-12

    # Per-page scorer check
    sh1 = compute_shift_table(theta_r2, 1.0, G1)
    pg_m = [rng_np.integers(0, 3, size=(4, G1), dtype=np.int16) for _ in range(3)]
    pg_m2 = [np.concatenate([m, m], axis=1) for m in pg_m]
    pg_p = [np.array([0, 2, 11, 14], dtype=np.int32), np.array([0, 6, 10, 14], dtype=np.int32), np.array([1, 2, 3, 15], dtype=np.int32)]
    ref_pp_fq = -1
    for di in range(2):
        for q in range(4):
            tot = 0
            for m, pls in zip(pg_m, pg_p):
                tot += max(sum(int(m[s, (k0 + int(sh1[di, pls[s], q])) % G1]) for s in range(4)) for k0 in range(G1))
            if tot > ref_pp_fq:
                ref_pp_fq = tot
    assert score_per_page_fixed_q(pg_m2, pg_p, sh1) == ref_pp_fq

    ref_pp_aq = -1
    for di in range(2):
        tot = 0
        for m, pls in zip(pg_m, pg_p):
            tot += max(
                sum(max(int(m[s, (k0 + int(sh1[di, pls[s], q])) % G1]) for q in range(4)) for s in range(4))
                for k0 in range(G1)
            )
        if tot > ref_pp_aq:
            ref_pp_aq = tot
    assert score_per_page_any_q(pg_m2, pg_p, sh1) == ref_pp_aq
    print("  [OK 3] Vectorized GLOBAL_TOKEN/MACRO & PER_PAGE_12_34 FIXED_Q/ANY_Q matched naive scalar loops (max_diff < 1e-12)")


def main():
    t0 = time.time()
    theta_r2, sign_to_place = load_ring2_geometry()
    r2_single_chars = {k for k in sign_to_place if len(k) == 1}

    labels_zl = load_labels("zl", r2_single_chars, sign_to_place)
    labels_it = load_labels("it", r2_single_chars, sign_to_place)
    prose_zl = load_prose_interior("zl", r2_single_chars, sign_to_place)
    prose_it = load_prose_interior("it", r2_single_chars, sign_to_place)

    # Words needing full 12|34 + 3-disc masks: all label rest strings (ZL, IT) + ZL prose rest strings (for 3-disc plant pool)
    words_all = set(["qokeeody", "qokeody"])
    for lbls in (labels_zl, labels_it):
        for _, _, _, _, _, rest in lbls:
            words_all.add(rest)
    for _, _, _, _, _, rest in prose_zl:
        words_all.add(rest)
    words_all = sorted(words_all)

    # Extra words needing 12|34 1D masks only: label whole words (ZL, IT) + prose whole words (ZL) + IT prose rest
    words_1d_extra = set()
    for lbls in (labels_zl, labels_it):
        for _, _, whole, _, _, _ in lbls:
            words_1d_extra.add(whole)
    for _, _, whole, _, _, _ in prose_zl:
        words_1d_extra.add(whole)
    for _, _, _, _, _, rest in prose_it:
        words_1d_extra.add(rest)
    words_1d_extra = sorted(words_1d_extra - set(words_all))

    print(
        f"Building exact 12|34+3-disc masks for {len(words_all)} words "
        f"and 12|34-only masks for {len(words_1d_extra)} extra words across {N_WORKERS} workers..."
    )
    ctx = mp.get_context("fork")
    masks_1d = {}
    masks_3d = {}
    chunk_a = max(1, (len(words_all) + N_WORKERS * 4 - 1) // (N_WORKERS * 4))
    batches_a = [words_all[i : i + chunk_a] for i in range(0, len(words_all), chunk_a)]
    with ctx.Pool(N_WORKERS) as pool:
        for res in pool.imap_unordered(_worker_all, batches_a):
            for w, md in res:
                masks_1d[w] = md["12|34"]
                masks_3d[w] = {g: md[g] for g in GROUPINGS_3D}
        if words_1d_extra:
            chunk_b = max(1, (len(words_1d_extra) + N_WORKERS * 4 - 1) // (N_WORKERS * 4))
            batches_b = [words_1d_extra[i : i + chunk_b] for i in range(0, len(words_1d_extra), chunk_b)]
            for res in pool.imap_unordered(_worker_1d, batches_b):
                for w, m1 in res:
                    masks_1d[w] = m1
    print(f"All masks built in {time.time() - t0:.1f}s.")

    run_startup_sanity_checks(labels_zl, labels_it, masks_1d, masks_3d, theta_r2)

    shifts_1d = compute_shift_table(theta_r2, 1.0, G1)
    shifts_2d = compute_shift_table(theta_r2, STEP_2D, G2)

    # =========================================================================
    # PART A: LABEL PROFILE SHARES
    # =========================================================================
    print("\n=== PART A: STANDALONE LABEL PROFILE SHARES ===")
    profile_rows = []
    for rd, lbls in (("ZL", labels_zl), ("IT", labels_it)):
        for target in ("rest", "whole"):
            grps = ALL_GROUPINGS if target == "rest" else ("12|34",)
            for g in grps:
                full = G1 if g == "12|34" else G2 * G2
                n_tot = len(lbls)
                n_z = n_i = n_j = 0
                for _, _, whole, _, _, rest in lbls:
                    s_str = rest if target == "rest" else whole
                    m = masks_1d[s_str] if g == "12|34" else masks_3d[s_str][g]
                    s = int(m.sum())
                    if s == 0:
                        n_z += 1
                    elif s == full:
                        n_j += 1
                    else:
                        n_i += 1
                row = {
                    "corpus": rd,
                    "target": target,
                    "grouping": g,
                    "n_tot": n_tot,
                    "n_zero": n_z,
                    "n_info": n_i,
                    "n_joker": n_j,
                    "pct_zero": f"{100.0 * n_z / n_tot:.2f}",
                    "pct_info": f"{100.0 * n_i / n_tot:.2f}",
                    "pct_joker": f"{100.0 * n_j / n_tot:.2f}",
                }
                profile_rows.append(row)
                print(
                    f"  {rd} {target:<5} {g:<6}: tot={n_tot:3d} zero={row['pct_zero']:>5}% "
                    f"info={row['pct_info']:>5}% (n={n_i:3d}) joker={row['pct_joker']:>5}%"
                )

    with open(os.path.join(OUT_DIR, "label_profiles.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(profile_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(profile_rows)

    # Pre-build ZL prose frequency pools for calibrated PLANT controls
    prose_rest_cnt = Counter(x[5] for x in prose_zl)
    prose_whole_cnt = Counter(x[2] for x in prose_zl)

    # =========================================================================
    # PART 1: PHYSICAL RING-2 ANGLE SETTING (GLOBAL_TOKEN, GLOBAL_MACRO, PER_PAGE_12_34)
    # =========================================================================
    print("\n=== PART 1: PHYSICAL RING-2 ANGLE SETTING (200x SIGN_ANGLE_SHUF) ===")
    p1_rows = []

    def build_sign_counts_real(lbls, target, grouping, set_disc):
        full = G1 if grouping == "12|34" else G2 * G2
        P, K = (1, G1) if grouping == "12|34" else (G2, G2)
        by_pl = defaultdict(lambda: np.zeros((P, K), dtype=np.int32))
        cnt_pl = Counter()
        for _, _, whole, _, pl, rest in lbls:
            s_str = rest if target == "rest" else whole
            m = masks_1d[s_str] if grouping == "12|34" else masks_3d[s_str][grouping]
            s = int(m.sum())
            if 0 < s < full:
                by_pl[pl] += transform_mask_for_config(m, grouping, set_disc)
                cnt_pl[pl] += 1
        pls = sorted(by_pl.keys())
        mat = np.stack([by_pl[p] for p in pls], axis=0)
        ns = [cnt_pl[p] for p in pls]
        return mat, pls, ns

    def build_sign_counts_plant(
        real_pls, real_ns, grouping, set_disc, shifts_tbl, mode, pool_masks, pool_probs, sig_frac, rng_seed
    ):
        rng = np.random.default_rng(rng_seed)
        P, K = (1, G1) if grouping == "12|34" else (G2, G2)
        true_dp = int(rng.integers(0, P))
        true_d0 = int(rng.integers(0, K))
        true_dir = int(rng.integers(0, 2))
        true_q_fixed = int(rng.integers(0, 4))
        n_pool = len(pool_probs)

        mats = []
        for pl, n_inf in zip(real_pls, real_ns):
            q_use = true_q_fixed if mode == "FIXED_Q" else int(rng.integers(0, 4))
            sh = int(shifts_tbl[true_dir, pl, q_use])
            tk = (true_d0 + sh) % K
            active = np.flatnonzero(pool_masks[:, true_dp, tk])
            assert len(active) > 0
            pa = pool_probs[active]
            pa = pa / pa.sum()
            n_sig = n_inf if sig_frac >= 1.0 else int((rng.random(n_inf) < sig_frac).sum())
            n_noi = n_inf - n_sig
            acc = np.zeros((P, K), dtype=np.int32)
            if n_sig > 0:
                picks_s = rng.choice(active, size=n_sig, replace=True, p=pa)
                acc += pool_masks[picks_s].sum(axis=0, dtype=np.int32)
            if n_noi > 0:
                picks_n = rng.choice(n_pool, size=n_noi, replace=True, p=pool_probs)
                acc += pool_masks[picks_n].sum(axis=0, dtype=np.int32)
            mats.append(acc)
        return np.stack(mats, axis=0)

    # 1A: GLOBAL_TOKEN & GLOBAL_MACRO for rest (12|34 + 9 three-disc) and whole (12|34)
    p1_jobs = []
    for cfg in ALL_CONFIGS:
        p1_jobs.append(("rest", cfg))
    p1_jobs.append(("whole", ALL_CONFIGS[0]))

    for target, (grouping, set_disc, assign_lbl) in p1_jobs:
        sh_tbl = shifts_1d if grouping == "12|34" else shifts_2d
        full = G1 if grouping == "12|34" else G2 * G2
        cnt_src = prose_rest_cnt if target == "rest" else prose_whole_cnt
        pool_ws = [
            w for w in cnt_src if 0 < int((masks_1d[w] if grouping == "12|34" else masks_3d[w][grouping]).sum()) < full
        ]
        pool_masks = np.stack(
            [
                transform_mask_for_config(
                    masks_1d[w] if grouping == "12|34" else masks_3d[w][grouping], grouping, set_disc
                )
                for w in pool_ws
            ],
            axis=0,
        )
        pool_probs = np.array([cnt_src[w] for w in pool_ws], dtype=np.float64)
        pool_probs /= pool_probs.sum()

        zl_mat, zl_pls, zl_ns = build_sign_counts_real(labels_zl, target, grouping, set_disc)
        it_mat, it_pls, it_ns = build_sign_counts_real(labels_it, target, grouping, set_disc)

        for mode in ("FIXED_Q", "ANY_Q"):
            p100_mat = build_sign_counts_plant(
                zl_pls, zl_ns, grouping, set_disc, sh_tbl, mode, pool_masks, pool_probs, 1.0,
                det_seed("p1_gen100", target, grouping, set_disc, mode),
            )
            p50_mat = build_sign_counts_plant(
                zl_pls, zl_ns, grouping, set_disc, sh_tbl, mode, pool_masks, pool_probs, 0.5,
                det_seed("p1_gen50", target, grouping, set_disc, mode),
            )

            for scope in ("GLOBAL_TOKEN", "GLOBAL_MACRO"):
                ev_ok = False
                for ds_name, mat_use, pls_use, ns_use in (
                    ("PLANT_MATCHED_100", p100_mat, zl_pls, zl_ns),
                    ("PLANT_MATCHED_50", p50_mat, zl_pls, zl_ns),
                    ("ZL", zl_mat, zl_pls, zl_ns),
                    ("IT", it_mat, it_pls, it_ns),
                ):
                    obs, nm, gt, n_eff, n_sgn = eval_part1_global(
                        mat_use, pls_use, ns_use, sh_tbl, scope, mode,
                        det_seed("p1_eval", target, scope, grouping, set_disc, mode, ds_name),
                    )
                    if ds_name == "PLANT_MATCHED_100":
                        ev_ok = gt >= 196
                    ev_flag = "yes" if ev_ok else "no"
                    p1_rows.append(
                        {
                            "target": target,
                            "scope": scope,
                            "grouping": grouping,
                            "set_disc": set_disc,
                            "assignment": assign_lbl,
                            "mode": mode,
                            "corpus": ds_name,
                            "evaluable": ev_flag,
                            "n_units": n_sgn,
                            "n_info": n_eff,
                            "obs_pct": f"{obs:.2f}",
                            "ang_shuf_mean_pct": f"{nm:.2f}",
                            "gt_ang_shuf": f"{gt}/{N_NULL}",
                        }
                    )
                    if ds_name == "PLANT_MATCHED_100" or gt >= 190 or grouping == "12|34":
                        print(
                            f"  {target:<5} {scope:<12} {grouping:<6} {set_disc} {mode:<7} {ds_name:<17} "
                            f"[eval={ev_flag:<3}]: {obs:5.2f}% (n={n_eff:3d}, s={n_sgn:2d}) ANG:{gt:3d}/200 [{nm:5.2f}%]"
                        )

    # 1B: PER_PAGE_12_34 (for rest and whole, FIXED_Q and ANY_Q)
    print("\n=== PART 1B: PER_PAGE_12_34 (FREE d_0 PER LABEL PAGE, 200x SIGN_ANGLE_SHUF) ===")
    for target in ("rest", "whole"):
        cnt_src = prose_rest_cnt if target == "rest" else prose_whole_cnt
        pool_ws = [w for w in cnt_src if 0 < int(masks_1d[w].sum()) < G1]
        pool_masks_1d = np.stack([masks_1d[w] for w in pool_ws], axis=0)
        pool_probs_1d = np.array([cnt_src[w] for w in pool_ws], dtype=np.float64)
        pool_probs_1d /= pool_probs_1d.sum()

        def build_page_groups_real(lbls):
            by_pg = defaultdict(list)
            for pg, _, whole, _, pl, rest in lbls:
                s_str = rest if target == "rest" else whole
                m = masks_1d[s_str]
                s = int(m.sum())
                if 0 < s < G1:
                    by_pg[pg].append((pl, m))
            return [(pg, xs) for pg, xs in sorted(by_pg.items()) if len({p for p, _ in xs}) >= 2]

        pg_zl = build_page_groups_real(labels_zl)
        pg_it = build_page_groups_real(labels_it)

        def build_page_groups_plant(pg_skel, mode, sig_frac, rng_seed):
            rng = np.random.default_rng(rng_seed)
            true_dir = int(rng.integers(0, 2))
            true_q_fixed = int(rng.integers(0, 4))
            n_pool = len(pool_probs_1d)
            out_pgs = []
            for pg, xs in pg_skel:
                d0_pg = int(rng.integers(0, G1))
                new_xs = []
                for pl, _ in xs:
                    q_use = true_q_fixed if mode == "FIXED_Q" else int(rng.integers(0, 4))
                    tk = (d0_pg + int(shifts_1d[true_dir, pl, q_use])) % G1
                    if sig_frac >= 1.0 or rng.random() < sig_frac:
                        active = np.flatnonzero(pool_masks_1d[:, tk])
                        pa = pool_probs_1d[active]
                        pa = pa / pa.sum()
                        idx = int(rng.choice(active, p=pa))
                    else:
                        idx = int(rng.choice(n_pool, p=pool_probs_1d))
                    new_xs.append((pl, pool_masks_1d[idx]))
                out_pgs.append((pg, new_xs))
            return out_pgs

        for mode in ("FIXED_Q", "ANY_Q"):
            pg_p100 = build_page_groups_plant(pg_zl, mode, 1.0, det_seed("pp_gen100", target, mode))
            pg_p50 = build_page_groups_plant(pg_zl, mode, 0.5, det_seed("pp_gen50", target, mode))
            ev_ok = False
            for ds_name, pgs in (
                ("PLANT_MATCHED_100", pg_p100),
                ("PLANT_MATCHED_50", pg_p50),
                ("ZL", pg_zl),
                ("IT", pg_it),
            ):
                obs, nm, gt, n_eff, n_pgs = eval_part1_per_page(
                    pgs, shifts_1d, mode, det_seed("pp_eval", target, mode, ds_name)
                )
                if ds_name == "PLANT_MATCHED_100":
                    ev_ok = gt >= 196
                ev_flag = "yes" if ev_ok else "no"
                p1_rows.append(
                    {
                        "target": target,
                        "scope": "PER_PAGE_12_34",
                        "grouping": "12|34",
                        "set_disc": "D1",
                        "assignment": "page=d0(p);set=34",
                        "mode": mode,
                        "corpus": ds_name,
                        "evaluable": ev_flag,
                        "n_units": n_pgs,
                        "n_info": n_eff,
                        "obs_pct": f"{obs:.2f}",
                        "ang_shuf_mean_pct": f"{nm:.2f}",
                        "gt_ang_shuf": f"{gt}/{N_NULL}",
                    }
                )
                print(
                    f"  {target:<5} PER_PAGE_12_34 {mode:<7} {ds_name:<17} [eval={ev_flag:<3}]: "
                    f"{obs:5.2f}% (n={n_eff:3d}, pgs={n_pgs:2d}) ANG:{gt:3d}/200 [{nm:5.2f}%]"
                )

    with open(os.path.join(OUT_DIR, "label_ring2_angle.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(p1_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(p1_rows)

    # =========================================================================
    # PART 2: NON-PARAMETRIC WITHIN-c0 CARRY VS 200x PROSE_MATCHED & ARC_SHIFT
    # =========================================================================
    print("\n=== PART 2: NON-PARAMETRIC LABEL CARRY VS 200x PROSE_MATCHED & 200x ARC_SHIFT ===")
    p2_rows = []
    for rd, lbls, prose in (("ZL", labels_zl, prose_zl), ("IT", labels_it, prose_it)):
        # Collect strictly informative rest labels grouped by c0, and exact (hand, c0) strata counts
        lbl_by_c0 = defaultdict(list)
        strata_cnt = Counter()
        for _, hand, _, c0, _, rest in lbls:
            s = int(masks_1d[rest].sum())
            if 0 < s < G1:
                lbl_by_c0[c0].append(rest)
                strata_cnt[(hand, c0)] += 1

        prose_by_hc0 = defaultdict(list)
        prose_by_c0 = defaultdict(list)
        for _, hand, _, c0, _, rest in prose:
            s = int(masks_1d[rest].sum())
            if 0 < s < G1:
                prose_by_hc0[(hand, c0)].append(rest)
                prose_by_c0[c0].append(rest)

        # Log fallback strata explicitly
        fallback_strata = []
        for (h, c0), k in sorted(strata_cnt.items()):
            if len(prose_by_hc0[(h, c0)]) < k:
                fallback_strata.append((h, c0, k, len(prose_by_hc0[(h, c0)])))
        print(f"  [{rd}] PROSE_MATCHED fallback strata (hand, c0, need, have_in_hand): {fallback_strata}")

        def sample_prose_matched(rng_py):
            out_c0 = defaultdict(list)
            for (h, c0), k in sorted(strata_cnt.items()):
                pool_hc = prose_by_hc0[(h, c0)]
                if len(pool_hc) >= k:
                    picks = rng_py.sample(pool_hc, k)
                else:
                    pool_all = prose_by_c0[c0]
                    if len(pool_all) >= k:
                        picks = rng_py.sample(pool_all, k)
                    else:
                        picks = [rng_py.choice(pool_all) for _ in range(k)]
                out_c0[c0].extend(picks)
            return out_c0

        # Precompute 200x PROSE_MATCHED null distribution (shared across real + plants for this corpus)
        rng_pm = random.Random(det_seed("p2_prose_matched", rd))
        pm_td = []
        pm_ty = []
        for _ in range(N_NULL):
            smpl = sample_prose_matched(rng_pm)
            td, _, ty, _ = eval_part2_carry(smpl, masks_1d)
            pm_td.append(td)
            pm_ty.append(ty)

        # Build calibrated PLANT_MATCHED_100 & PLANT_MATCHED_50 on ZL only (same skeleton)
        ds_list = []
        if rd == "ZL":
            pool_ws_r = [w for w in prose_rest_cnt if 0 < int(masks_1d[w].sum()) < G1]
            pool_m_r = np.stack([masks_1d[w] for w in pool_ws_r], axis=0)
            pool_p_r = np.array([prose_rest_cnt[w] for w in pool_ws_r], dtype=np.float64)
            pool_p_r /= pool_p_r.sum()
            for pname, sfrac in (("PLANT_MATCHED_100", 1.0), ("PLANT_MATCHED_50", 0.5)):
                rng_pl = np.random.default_rng(det_seed("p2_plant", pname))
                pl_by_c0 = {}
                for c0, seq in sorted(lbl_by_c0.items()):
                    dt = int(rng_pl.integers(0, G1))
                    active = np.flatnonzero(pool_m_r[:, dt])
                    pa = pool_p_r[active]
                    pa = pa / pa.sum()
                    out_seq = []
                    for _ in seq:
                        if sfrac >= 1.0 or rng_pl.random() < sfrac:
                            idx = int(rng_pl.choice(active, p=pa))
                        else:
                            idx = int(rng_pl.choice(len(pool_ws_r), p=pool_p_r))
                        out_seq.append(pool_ws_r[idx])
                    pl_by_c0[c0] = out_seq
                ds_list.append((pname, pl_by_c0))
        ds_list.append((rd, lbl_by_c0))

        ev_td = True
        ev_ty = True
        for ds_name, by_c0 in ds_list:
            obs_td, n_td, obs_ty, n_ty = eval_part2_carry(by_c0, masks_1d)
            # 200x ARC_SHIFT
            rng_as = random.Random(det_seed("p2_arc", rd, ds_name))
            ut_all = sorted({w for seq in by_c0.values() for w in seq})
            as_td = []
            as_ty = []
            for _ in range(N_NULL):
                tsh = {w: rng_as.randrange(G1) for w in ut_all}
                td, _, ty, _ = eval_part2_carry(by_c0, masks_1d, type_shifts=tsh)
                as_td.append(td)
                as_ty.append(ty)

            gt_pm_td = sum(1 for v in pm_td if obs_td > v)
            gt_as_td = sum(1 for v in as_td if obs_td > v)
            gt_pm_ty = sum(1 for v in pm_ty if obs_ty > v)
            gt_as_ty = sum(1 for v in as_ty if obs_ty > v)

            if ds_name == "PLANT_MATCHED_100":
                ev_td = gt_pm_td >= 196
                ev_ty = gt_pm_ty >= 196

            for mname, ov, n_ev, pm_m, gt_pm, as_m, gt_as, ev_ok in (
                ("token_diff_carry", obs_td, n_td, float(np.mean(pm_td)), gt_pm_td, float(np.mean(as_td)), gt_as_td, ev_td),
                ("type_carry", obs_ty, n_ty, float(np.mean(pm_ty)), gt_pm_ty, float(np.mean(as_ty)), gt_as_ty, ev_ty),
            ):
                p2_rows.append(
                    {
                        "corpus_ref": rd,
                        "dataset": ds_name,
                        "metric": mname,
                        "evaluable": "yes" if ev_ok else "no",
                        "n_eval": n_ev,
                        "obs_pct": f"{ov:.2f}",
                        "prose_mean_pct": f"{pm_m:.2f}",
                        "gt_prose_matched": f"{gt_pm}/{N_NULL}",
                        "arc_mean_pct": f"{as_m:.2f}",
                        "gt_arc_shift": f"{gt_as}/{N_NULL}",
                    }
                )
                print(
                    f"  {rd} {ds_name:<17} {mname:<16} [eval={'yes' if ev_ok else 'no ':<3}]: "
                    f"{ov:5.2f}% (n={n_ev:3d}) PROSE:{gt_pm:3d}/200 [{pm_m:5.2f}%] ARC:{gt_as:3d}/200 [{as_m:5.2f}%]"
                )

    with open(os.path.join(OUT_DIR, "label_prose_matched.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(p2_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(p2_rows)

    print(f"\nDONE in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
