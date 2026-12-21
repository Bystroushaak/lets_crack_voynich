"""
f66r column-word blocks on box.wheel.thread (slovo_sloupce_blok) (I636).

Follows pre-registered plan.md (commit 4a069b0f) with zero parameter deviations.
Directly calls box.wheel.thread, box.wheel.envelope, box.wheel.arcs,
box.sources.wheel.glyphs(2), box.sources.f66r, and box.sources.pages.
"""

import csv
import multiprocessing as mp
import os
import random
import sys
import time
import zlib
from collections import Counter

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from box import sources
from box.sources import f66r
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
    ("1|2|34", "D2", "page=1|2;block=34"),
    ("1|2|34", "D1", "page=1|34;block=2"),
    ("1|2|34", "D0", "page=2|34;block=1"),
    ("1|23|4", "D2", "page=1|23;block=4"),
    ("1|23|4", "D1", "page=1|4;block=23"),
    ("1|23|4", "D0", "page=23|4;block=1"),
    ("12|3|4", "D2", "page=12|3;block=4"),
    ("12|3|4", "D1", "page=12|4;block=3"),
    ("12|3|4", "D0", "page=3|4;block=12"),
]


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
    sign_to_place["169"] = sign_to_place["@169;v"]
    sign_to_place["@169;"] = sign_to_place["@169;v"]
    sign_to_place["172"] = sign_to_place["@172;"]
    sign_to_place["c"] = sign_to_place["e"]
    assert sign_to_place["p"] == sign_to_place["f"] == 8
    return theta, sign_to_place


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


def compute_word_masks(word):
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


def _worker_word_batch(words):
    return [compute_word_masks(w) for w in words]


def transform_mask_3d(mask, block_disc):
    """
    Re-index 72x72 mask to (d_page, d_block).
    """
    if block_disc == "D2":
        return mask
    if block_disc == "D1":
        return mask.T
    if block_disc == "D0":
        p_idx = IDX_G2[:, None]
        b_idx = IDX_G2[None, :]
        return mask[b_idx, (b_idx + p_idx) % G2]
    raise ValueError(block_disc)


def load_f66r_blocks_and_readings(sign_to_place):
    """
    Load canonical f66r 15 blocks (32 lines f66r.50..81), their column words,
    margin signs, and line word lists across remotefox, zl, and it.
    """
    blocks = f66r.blocks(by="paper")
    paper_rows = [r for r in f66r.paper_rows() if r.text.strip()]
    assert len(blocks) == 15 and len(paper_rows) == 32

    block_meta = []
    idx = 0
    for bi, b in enumerate(blocks):
        k = len(b.lines)
        l_idxs = list(range(idx, idx + k))
        idx += k
        block_meta.append(
            {
                "block_id": bi,
                "col_word": b.word.word.written,
                "loci": list(b.lines),
                "line_idxs": l_idxs,
            }
        )
    assert idx == 32

    line_signs = [r.sign for r in paper_rows]
    line_places = [sign_to_place.get(s, None) for s in line_signs]

    readings = {}
    for rd in ("remotefox", "zl", "it"):
        if rd == "remotefox":
            lns = f66r.lines()
        else:
            p66 = [p for p in sources.pages(rd, kind="P") if p.name == "f66r"]
            assert len(p66) == 1
            lns = list(p66[0].lines())
        assert len(lns) == 32
        readings[rd] = [[w.written for w in ln if (not w.uncertain and w.written)] for ln in lns]

    return block_meta, line_signs, line_places, readings


def build_currier_b_pool():
    cnt = Counter()
    for p in sources.pages("zl", language="B"):
        if p.name in ("f57v", "f66r"):
            continue
        for ln in p.lines():
            for w in ln:
                if not w.uncertain and w.written:
                    cnt[w.written] += 1
    return cnt


def build_12_34_line_info(lines_ws, word_masks):
    """
    For each line, return strictly informative word list and (32, 360) int16 matrix.
    """
    L = len(lines_ws)
    mat = np.zeros((L, G1), dtype=np.int16)
    info_ws = []
    for i, ws in enumerate(lines_ws):
        iw = []
        for w in ws:
            m = word_masks[w]["12|34"]
            s = int(m.sum())
            if 0 < s < G1:
                iw.append(w)
                mat[i] += m
        info_ws.append(iw)
    return mat, info_ws


def rolling_max_circular_1d(mat, tol):
    """
    For mat (L, 360), return out[i, d] = max_{e in -tol..+tol} mat[i, (d + e) % 360].
    """
    if tol == 0:
        return mat
    L, K = mat.shape
    pad = np.concatenate([mat[:, -tol:], mat, mat[:, :tol]], axis=1)
    win = np.lib.stride_tricks.sliding_window_view(pad, 2 * tol + 1, axis=1)
    return win.max(axis=2)


def precompute_circ_dist_matrix(mat):
    """
    32 x 32 exact mean circular distance (in degrees 0..180) between tied argmax
    angles of lines i and j on 12|34.
    """
    L = mat.shape[0]
    arg_sets = []
    for i in range(L):
        mx = mat[i].max()
        arg_sets.append(np.flatnonzero(mat[i] == mx))
    D = np.zeros((L, L), dtype=np.float64)
    for i in range(L):
        a = arg_sets[i][:, None]
        for j in range(i + 1, L):
            b = arg_sets[j][None, :]
            diff = np.abs(a - b)
            cd = np.minimum(diff, G1 - diff)
            val = float(cd.mean())
            D[i, j] = val
            D[j, i] = val
    return D


def eval_track1a_partition(mat, mat15, info_ws, word_masks, dist_mat, block_slices):
    """
    Evaluate all 5 Track 1a metrics for a given partition block_slices (list of lists of line indices).
    """
    n_info = sum(len(x) for x in info_ws)
    p0 = 0
    p15 = 0
    lolo_all_num = 0.0
    lolo_diff_num = 0.0
    lolo_diff_den = 0
    cd_sum = 0.0
    cd_cnt = 0

    for idxs in block_slices:
        gsum = mat[idxs].sum(axis=0)
        p0 += int(gsum.max())
        p15 += int(mat15[idxs].sum(axis=0).max())

        for pos, i in enumerate(idxs):
            other_idxs = [j for j in idxs if j != i]
            other_sum = gsum - mat[i]
            mx = other_sum.max()
            best_ds = np.flatnonzero(other_sum == mx)
            lolo_all_num += float(mat[i, best_ds].mean())

            fit_types = set()
            for j in other_idxs:
                fit_types.update(info_ws[j])
            diff_ws = [w for w in info_ws[i] if w not in fit_types]
            if diff_ws:
                lolo_diff_den += len(diff_ws)
                sub_vec = np.zeros(G1, dtype=np.int16)
                for w in diff_ws:
                    sub_vec += word_masks[w]["12|34"]
                lolo_diff_num += float(sub_vec[best_ds].mean())

            for j in idxs[pos + 1 :]:
                cd_sum += dist_mat[i, j]
                cd_cnt += 1

    return {
        "pooled_tol0": 100.0 * p0 / n_info,
        "pooled_tol15": 100.0 * p15 / n_info,
        "lolo_tol0_all": 100.0 * lolo_all_num / n_info,
        "lolo_tol0_diff": 100.0 * lolo_diff_num / lolo_diff_den if lolo_diff_den else 0.0,
        "circ_dist": cd_sum / cd_cnt,
        "n_info": n_info,
        "n_diff": lolo_diff_den,
    }


def make_slices_from_perm(order, sizes):
    out = []
    pos = 0
    for k in sizes:
        out.append(order[pos : pos + k])
        pos += k
    return out


def eval_track1b_score(mat3d, block_slices):
    """
    mat3d shape (32, 72, 72) indexed [line, d_page, d_block].
    Returns max_{d_page} sum_b max_{d_block} sum_{l in b} mat3d[l, d_page, d_block].
    """
    page_acc = np.zeros(G2, dtype=np.int32)
    for idxs in block_slices:
        bsum = mat3d[idxs].sum(axis=0)  # (72, 72)
        page_acc += bsum.max(axis=1)
    return int(page_acc.max())


def score_track2_fixed_q(mat2, places, block_slices, shifts_1d):
    """
    mat2 shape (24, 720). Global (q, dir), one free d_block(b) per block.
    """
    best = -1
    for di in range(2):
        for q in range(4):
            sh_q = shifts_1d[di, :, q]
            tot = 0
            for idxs in block_slices:
                acc = np.zeros(G1, dtype=np.int16)
                for i in idxs:
                    s = int(sh_q[places[i]])
                    acc += mat2[i, s : s + G1]
                tot += int(acc.max())
            if tot > best:
                best = tot
    return best


def score_track2_any_q(mat2, places, block_slices, shifts_1d):
    """
    mat2 shape (24, 720). Global dir, per-line q_l in 0..3, one free d_block(b) per block.
    """
    best = -1
    for di in range(2):
        sh_d = shifts_1d[di]
        tot = 0
        for idxs in block_slices:
            acc = np.zeros(G1, dtype=np.int16)
            for i in idxs:
                pl = places[i]
                s0 = int(sh_d[pl, 0])
                s1 = int(sh_d[pl, 1])
                s2 = int(sh_d[pl, 2])
                s3 = int(sh_d[pl, 3])
                m0 = np.maximum(mat2[i, s0 : s0 + G1], mat2[i, s1 : s1 + G1])
                m1 = np.maximum(mat2[i, s2 : s2 + G1], mat2[i, s3 : s3 + G1])
                acc += np.maximum(m0, m1)
            tot += int(acc.max())
        if tot > best:
            best = tot
    return best


def score_track3(block_mats, col_masks, n_info):
    """
    block_mats shape (8, 360), col_masks shape (8, 360) bool/uint8.
    Returns (colword_max_pct, colword_mean_pct).
    """
    tot_max = 0
    tot_mean = 0.0
    for b in range(len(block_mats)):
        active = col_masks[b].astype(bool)
        vals = block_mats[b, active]
        tot_max += int(vals.max())
        tot_mean += float(vals.mean())
    return 100.0 * tot_max / n_info, 100.0 * tot_mean / n_info


def generate_plant_lines_1d(
    real_info_per_line, block_slices, target_deltas_per_line, pool_ws, pool_masks_1d, pool_probs, sig_frac, rng_seed
):
    """
    Generate exact real-density planted word lists (matching exact real n_info_l per line)
    for 12|34 Tracks 1a, 2, and 3.
    """
    rng = np.random.default_rng(rng_seed)
    n_pool = len(pool_ws)
    lines_ws = []
    for i, n_inf in enumerate(real_info_per_line):
        if n_inf == 0:
            lines_ws.append([])
            continue
        dt = target_deltas_per_line[i]
        active = np.flatnonzero(pool_masks_1d[:, dt])
        assert len(active) > 0
        pa = pool_probs[active]
        pa = pa / pa.sum()
        n_sig = n_inf if sig_frac >= 1.0 else int((rng.random(n_inf) < sig_frac).sum())
        n_noi = n_inf - n_sig
        ws = []
        if n_sig > 0:
            picks_s = rng.choice(active, size=n_sig, replace=True, p=pa)
            ws.extend(pool_ws[int(idx)] for idx in picks_s)
        if n_noi > 0:
            picks_n = rng.choice(n_pool, size=n_noi, replace=True, p=pool_probs)
            ws.extend(pool_ws[int(idx)] for idx in picks_n)
        lines_ws.append(ws)
    return lines_ws


def generate_plant_mat_3d(
    real_info_per_line, block_slices, pool_masks_3d, pool_probs, sig_frac, rng_seed
):
    """
    Generate exact real-density (32, 72, 72) int16 matrix for 3-disc Track 1b:
    one random true d_page for f66r, one random true d_block(b) per block.
    """
    rng = np.random.default_rng(rng_seed)
    true_dp = int(rng.integers(0, G2))
    n_pool = len(pool_probs)
    mat = np.zeros((len(real_info_per_line), G2, G2), dtype=np.int16)
    n_tot = 0
    for idxs in block_slices:
        true_db = int(rng.integers(0, G2))
        active = np.flatnonzero(pool_masks_3d[:, true_dp, true_db])
        assert len(active) > 0
        pa = pool_probs[active]
        pa = pa / pa.sum()
        for i in idxs:
            n_inf = real_info_per_line[i]
            if n_inf == 0:
                continue
            n_tot += n_inf
            n_sig = n_inf if sig_frac >= 1.0 else int((rng.random(n_inf) < sig_frac).sum())
            n_noi = n_inf - n_sig
            if n_sig > 0:
                picks_s = rng.choice(active, size=n_sig, replace=True, p=pa)
                mat[i] += pool_masks_3d[picks_s].sum(axis=0, dtype=np.int16)
            if n_noi > 0:
                picks_n = rng.choice(n_pool, size=n_noi, replace=True, p=pool_probs)
                mat[i] += pool_masks_3d[picks_n].sum(axis=0, dtype=np.int16)
    return mat, n_tot


def run_startup_sanity_checks(block_meta, line_places, word_masks, theta_r2):
    print("=== STARTUP SANITY CHECKS ===")
    sizes = [len(b["line_idxs"]) for b in block_meta]
    assert sizes == [2, 2, 3, 2, 2, 2, 2, 2, 2, 3, 2, 2, 2, 2, 2], sizes
    mapped_blocks = [b for b in block_meta if all(line_places[i] is not None for i in b["line_idxs"])]
    assert len(mapped_blocks) == 11 and sum(len(b["line_idxs"]) for b in mapped_blocks) == 24
    inf_col_blocks = [b for b in block_meta if 0 < int(word_masks[b["col_word"]]["12|34"].sum()) < G1]
    assert len(inf_col_blocks) == 8 and sum(len(b["line_idxs"]) for b in inf_col_blocks) == 18
    print(f"  [OK 1] 15 blocks (32 lines), 11 fully R2-mapped blocks (24 lines), 8 informative col-word blocks (18 lines)")

    # 2. 8,000 rasterizer checks vs Region.holds + I290
    rng = random.Random(SEED)
    sample_ws = rng.sample(sorted(word_masks.keys()), 100)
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
        m1 = word_masks[w]["12|34"]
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
            m2 = word_masks[w][g]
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
        assert word_masks[w]["12|34"][330] == 1
        assert word_masks[w]["1|2|34"][0, 66] == 1
        assert word_masks[w]["12|3|4"][66, 66] == 1
    print(f"  [OK 2] 8,000 rasterizer checks vs Region.holds passed 100% (IEEE-754 tol hits={bh}) + I290 verified")

    # 3. Verify rolling_max_circular_1d & Track 2 scorers vs naive scalar loops
    rng_np = np.random.default_rng(SEED)
    test_mat = rng_np.integers(0, 5, size=(10, G1), dtype=np.int16)
    got15 = rolling_max_circular_1d(test_mat, 15)
    for i in range(10):
        for d in range(G1):
            ref = max(int(test_mat[i, (d + e) % G1]) for e in range(-15, 16))
            assert int(got15[i, d]) == ref

    shifts_1d = np.zeros((2, 17, 4), dtype=np.int32)
    for di, sgn in enumerate((1.0, -1.0)):
        shifts_1d[di] = np.rint(sgn * theta_r2).astype(np.int32) % G1
    t_slices = [[0, 1], [2, 3, 4], [5, 6], [7, 8, 9]]
    t_places = [int(x) for x in rng_np.integers(0, 17, size=10)]
    t_mat2 = np.concatenate([test_mat, test_mat], axis=1)

    # Naive FIXED_Q
    ref_fq = -1
    for di in range(2):
        for q in range(4):
            tot = 0
            for idxs in t_slices:
                bmx = -1
                for db in range(G1):
                    s = sum(int(test_mat[i, (db + int(shifts_1d[di, t_places[i], q])) % G1]) for i in idxs)
                    if s > bmx:
                        bmx = s
                tot += bmx
            if tot > ref_fq:
                ref_fq = tot
    assert score_track2_fixed_q(t_mat2, t_places, t_slices, shifts_1d) == ref_fq

    # Naive ANY_Q
    ref_aq = -1
    for di in range(2):
        tot = 0
        for idxs in t_slices:
            bmx = -1
            for db in range(G1):
                s = sum(
                    max(int(test_mat[i, (db + int(shifts_1d[di, t_places[i], q])) % G1]) for q in range(4))
                    for i in idxs
                )
                if s > bmx:
                    bmx = s
            tot += bmx
        if tot > ref_aq:
            ref_aq = tot
    assert score_track2_any_q(t_mat2, t_places, t_slices, shifts_1d) == ref_aq
    print("  [OK 3] Rolling +-15 deg max and Track 2 FIXED_Q/ANY_Q matched naive scalar loops 100% (max_diff=0)")


def main():
    t0 = time.time()
    theta_r2, sign_to_place = load_ring2_geometry()
    block_meta, line_signs, line_places, readings = load_f66r_blocks_and_readings(sign_to_place)
    pool_cnt = build_currier_b_pool()

    unique_words = set(["qokeeody", "qokeody"])
    for b in block_meta:
        unique_words.add(b["col_word"])
    for lns in readings.values():
        for ws in lns:
            unique_words.update(ws)
    unique_words.update(pool_cnt.keys())
    unique_words = sorted(unique_words)

    print(f"Building exact 12|34 + 3-disc masks for {len(unique_words)} words across {N_WORKERS} workers...")
    chunk = max(1, (len(unique_words) + N_WORKERS * 4 - 1) // (N_WORKERS * 4))
    batches = [unique_words[i : i + chunk] for i in range(0, len(unique_words), chunk)]
    word_masks = {}
    ctx = mp.get_context("fork")
    with ctx.Pool(N_WORKERS) as pool:
        for res in pool.imap_unordered(_worker_word_batch, batches):
            for w, mdict in res:
                word_masks[w] = mdict
    print(f"Masks built in {time.time() - t0:.1f}s.")

    run_startup_sanity_checks(block_meta, line_places, word_masks, theta_r2)

    shifts_1d = np.zeros((2, 17, 4), dtype=np.int32)
    for di, sgn in enumerate((1.0, -1.0)):
        shifts_1d[di] = np.rint(sgn * theta_r2).astype(np.int32) % G1

    block_slices = [b["line_idxs"] for b in block_meta]
    block_sizes = [len(s) for s in block_slices]
    cyclic_shifts = [make_slices_from_perm([(i + k) % 32 for i in range(32)], block_sizes) for k in range(1, 32)]

    # 12|34 informative plant pool
    pool_ws_1d = [w for w in pool_cnt if 0 < int(word_masks[w]["12|34"].sum()) < G1]
    pool_masks_1d = np.stack([word_masks[w]["12|34"] for w in pool_ws_1d], axis=0)
    pool_probs_1d = np.array([pool_cnt[w] for w in pool_ws_1d], dtype=np.float64)
    pool_probs_1d /= pool_probs_1d.sum()

    rf_mat_1d, rf_info_ws = build_12_34_line_info(readings["remotefox"], word_masks)
    rf_info_per_line_1d = [len(x) for x in rf_info_ws]

    # =========================================================================
    # TRACK 1a: 12|34 WITHIN-BLOCK TURN SHARING
    # =========================================================================
    print("\n=== TRACK 1a: 12|34 WITHIN-BLOCK TURN SHARING (15 BLOCKS / 32 LINES) ===")
    t1a_rows = []
    # Build PLANT_MATCHED_100 and PLANT_MATCHED_50
    t1a_datasets = []
    for pname, sfrac in (("PLANT_MATCHED_100", 1.0), ("PLANT_MATCHED_50", 0.5)):
        rng_d = np.random.default_rng(det_seed("t1a_deltas", pname))
        line_deltas = [0] * 32
        for idxs in block_slices:
            db = int(rng_d.integers(0, G1))
            for i in idxs:
                line_deltas[i] = db
        p_ws = generate_plant_lines_1d(
            rf_info_per_line_1d,
            block_slices,
            line_deltas,
            pool_ws_1d,
            pool_masks_1d,
            pool_probs_1d,
            sfrac,
            det_seed("t1a_gen", pname),
        )
        t1a_datasets.append((pname, p_ws))
    for rd in ("remotefox", "zl", "it"):
        t1a_datasets.append((rd, readings[rd]))

    metrics_1a = [
        ("pooled_tol0", True),
        ("pooled_tol15", True),
        ("lolo_tol0_diff", True),
        ("lolo_tol0_all", True),
        ("circ_dist", False),  # lower is better
    ]
    eval_gate_1a = {}
    for ds_name, lns_ws in t1a_datasets:
        mat, info_ws = build_12_34_line_info(lns_ws, word_masks)
        mat15 = rolling_max_circular_1d(mat, 15)
        dist_mat = precompute_circ_dist_matrix(mat)
        obs = eval_track1a_partition(mat, mat15, info_ws, word_masks, dist_mat, block_slices)

        rng = random.Random(det_seed("t1a_null", ds_name))
        shuf_res = {m: [] for m, _ in metrics_1a}
        for _ in range(N_NULL):
            perm = list(range(32))
            rng.shuffle(perm)
            res = eval_track1a_partition(mat, mat15, info_ws, word_masks, dist_mat, make_slices_from_perm(perm, block_sizes))
            for m, _ in metrics_1a:
                shuf_res[m].append(res[m])

        cyc_res = {m: [] for m, _ in metrics_1a}
        for cs in cyclic_shifts:
            res = eval_track1a_partition(mat, mat15, info_ws, word_masks, dist_mat, cs)
            for m, _ in metrics_1a:
                cyc_res[m].append(res[m])

        for m, higher_better in metrics_1a:
            ov = obs[m]
            sv = shuf_res[m]
            cv = cyc_res[m]
            if higher_better:
                gt_s = sum(1 for v in sv if ov > v)
                gt_c = sum(1 for v in cv if ov > v)
            else:
                gt_s = sum(1 for v in sv if ov < v)
                gt_c = sum(1 for v in cv if ov < v)
            if ds_name == "PLANT_MATCHED_100":
                eval_gate_1a[m] = (gt_s >= 196) and (gt_c >= 30)
            ev_flag = "yes" if eval_gate_1a[m] else "no"
            t1a_rows.append(
                {
                    "metric": m,
                    "reading": ds_name,
                    "evaluable": ev_flag,
                    "n_info": obs["n_info"],
                    "n_diff": obs["n_diff"],
                    "obs": f"{ov:.2f}",
                    "shuf_mean": f"{np.mean(sv):.2f}",
                    "gt_block_shuf": f"{gt_s}/{N_NULL}",
                    "cyc_mean": f"{np.mean(cv):.2f}",
                    "gt_contig_shift": f"{gt_c}/31",
                }
            )
            print(
                f"  {m:<15} {ds_name:<17} [eval={ev_flag:<3}]: obs={ov:6.2f} "
                f"SHUF:{gt_s:3d}/200 [{np.mean(sv):6.2f}] CYC:{gt_c:2d}/31 [{np.mean(cv):6.2f}]"
            )

    with open(os.path.join(OUT_DIR, "block_share_12_34.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(t1a_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(t1a_rows)

    # =========================================================================
    # TRACK 1b: 3-DISC PAGE + BLOCK (9 ASSIGNMENTS)
    # =========================================================================
    print("\n=== TRACK 1b: 3-DISC PAGE + BLOCK (9 ASSIGNMENTS ON f66r) ===")
    t1b_rows = []
    for grouping, block_disc, assign_lbl in ASSIGNMENTS_3D:
        full_cells = G2 * G2
        # Build real-density per-line info counts from remotefox
        rf_inf_3d = [
            sum(1 for w_s in ws if 0 < int(word_masks[w_s][grouping].sum()) < full_cells)
            for ws in readings["remotefox"]
        ]
        pool_ws_3d = [w_s for w_s in pool_cnt if 0 < int(word_masks[w_s][grouping].sum()) < full_cells]
        pool_masks_3d = np.stack(
            [transform_mask_3d(word_masks[w_s][grouping], block_disc) for w_s in pool_ws_3d], axis=0
        )
        pool_probs_3d = np.array([pool_cnt[w_s] for w_s in pool_ws_3d], dtype=np.float64)
        pool_probs_3d /= pool_probs_3d.sum()

        ds_3d = []
        for pname, sfrac in (("PLANT_MATCHED_100", 1.0), ("PLANT_MATCHED_50", 0.5)):
            pm, pn = generate_plant_mat_3d(
                rf_inf_3d, block_slices, pool_masks_3d, pool_probs_3d, sfrac, det_seed("t1b_gen", pname, grouping, block_disc)
            )
            ds_3d.append((pname, pm, pn))
        for rd in ("remotefox", "zl", "it"):
            mat3 = np.zeros((32, G2, G2), dtype=np.int16)
            n_i = 0
            for i, ws in enumerate(readings[rd]):
                for w_s in ws:
                    m = word_masks[w_s][grouping]
                    s = int(m.sum())
                    if 0 < s < full_cells:
                        mat3[i] += transform_mask_3d(m, block_disc)
                        n_i += 1
            ds_3d.append((rd, mat3, n_i))

        ev_ok = False
        for ds_name, mat3, n_i in ds_3d:
            obs_v = eval_track1b_score(mat3, block_slices)
            rng = random.Random(det_seed("t1b_null", ds_name, grouping, block_disc))
            shuf_vs = []
            for _ in range(N_NULL):
                perm = list(range(32))
                rng.shuffle(perm)
                shuf_vs.append(eval_track1b_score(mat3, make_slices_from_perm(perm, block_sizes)))
            cyc_vs = [eval_track1b_score(mat3, cs) for cs in cyclic_shifts]
            gt_s = sum(1 for v in shuf_vs if obs_v > v)
            gt_c = sum(1 for v in cyc_vs if obs_v > v)
            if ds_name == "PLANT_MATCHED_100":
                ev_ok = (gt_s >= 196) and (gt_c >= 30)
            ev_flag = "yes" if ev_ok else "no"
            t1b_rows.append(
                {
                    "grouping": grouping,
                    "block_disc": block_disc,
                    "assignment": assign_lbl,
                    "reading": ds_name,
                    "evaluable": ev_flag,
                    "n_info": n_i,
                    "obs_hits": obs_v,
                    "hit_pct": f"{100.0 * obs_v / n_i:.2f}",
                    "shuf_mean_pct": f"{100.0 * np.mean(shuf_vs) / n_i:.2f}",
                    "gt_block_shuf": f"{gt_s}/{N_NULL}",
                    "cyc_mean_pct": f"{100.0 * np.mean(cyc_vs) / n_i:.2f}",
                    "gt_contig_shift": f"{gt_c}/31",
                }
            )
            if ds_name in ("PLANT_MATCHED_100", "PLANT_MATCHED_50", "remotefox") or gt_s >= 190:
                print(
                    f"  {grouping:<6} {block_disc} {ds_name:<17} [eval={ev_flag:<3}]: "
                    f"{100.0*obs_v/n_i:5.2f}% (n={n_i:3d}) "
                    f"SHUF:{gt_s:3d}/200 [{100.0*np.mean(shuf_vs)/n_i:5.2f}%] "
                    f"CYC:{gt_c:2d}/31 [{100.0*np.mean(cyc_vs)/n_i:5.2f}%]"
                )

    with open(os.path.join(OUT_DIR, "block_share_3disc.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(t1b_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(t1b_rows)

    # =========================================================================
    # TRACK 2: LITERAL BLOCK + RING-2 SIGN FINE-TUNING (11 MAPPED BLOCKS / 24 LINES)
    # =========================================================================
    print("\n=== TRACK 2: BLOCK + RING-2 SIGN FINE-TUNING (11 MAPPED BLOCKS / 24 LINES) ===")
    mapped_blocks = [b for b in block_meta if all(line_places[i] is not None for i in b["line_idxs"])]
    t2_orig_idxs = [i for b in mapped_blocks for i in b["line_idxs"]]
    t2_places = [line_places[i] for i in t2_orig_idxs]
    t2_slices = []
    pos = 0
    for b in mapped_blocks:
        k = len(b["line_idxs"])
        t2_slices.append(list(range(pos, pos + k)))
        pos += k
    assert pos == 24
    t2_rf_inf = [rf_info_per_line_1d[i] for i in t2_orig_idxs]

    t2_rows = []
    for mode in ("FIXED_Q", "ANY_Q"):
        scorer = score_track2_fixed_q if mode == "FIXED_Q" else score_track2_any_q
        t2_ds = []
        for pname, sfrac in (("PLANT_MATCHED_100", 1.0), ("PLANT_MATCHED_50", 0.5)):
            rng_p = np.random.default_rng(det_seed("t2_deltas", mode, pname))
            true_dir = int(rng_p.integers(0, 2))
            true_q = int(rng_p.integers(0, 4))
            line_deltas = [0] * 24
            for idxs in t2_slices:
                db = int(rng_p.integers(0, G1))
                for i in idxs:
                    qu = true_q if mode == "FIXED_Q" else int(rng_p.integers(0, 4))
                    line_deltas[i] = (db + int(shifts_1d[true_dir, t2_places[i], qu])) % G1
            p_ws = generate_plant_lines_1d(
                t2_rf_inf, t2_slices, line_deltas, pool_ws_1d, pool_masks_1d, pool_probs_1d, sfrac, det_seed("t2_gen", mode, pname)
            )
            p_mat, p_iw = build_12_34_line_info(p_ws, word_masks)
            t2_ds.append((pname, p_mat, sum(len(x) for x in p_iw)))
        for rd in ("remotefox", "zl", "it"):
            sub_ws = [readings[rd][i] for i in t2_orig_idxs]
            r_mat, r_iw = build_12_34_line_info(sub_ws, word_masks)
            t2_ds.append((rd, r_mat, sum(len(x) for x in r_iw)))

        ev_ok = False
        places_arr = np.array(t2_places, dtype=np.int32)
        for ds_name, mat24, n_i in t2_ds:
            mat2 = np.concatenate([mat24, mat24], axis=1)
            obs_v = scorer(mat2, places_arr, t2_slices, shifts_1d)
            rng_n = np.random.default_rng(det_seed("t2_null", mode, ds_name))
            shuf_vs = [scorer(mat2, rng_n.permutation(places_arr), t2_slices, shifts_1d) for _ in range(N_NULL)]
            ang_vs = [scorer(mat2, rng_n.permutation(17)[places_arr], t2_slices, shifts_1d) for _ in range(N_NULL)]
            gt_s = sum(1 for v in shuf_vs if obs_v > v)
            gt_a = sum(1 for v in ang_vs if obs_v > v)
            if ds_name == "PLANT_MATCHED_100":
                ev_ok = (gt_s >= 196) and (gt_a >= 196)
            ev_flag = "yes" if ev_ok else "no"
            t2_rows.append(
                {
                    "mode": mode,
                    "reading": ds_name,
                    "evaluable": ev_flag,
                    "n_blocks": len(t2_slices),
                    "n_lines": 24,
                    "n_info": n_i,
                    "obs_hits": obs_v,
                    "hit_pct": f"{100.0 * obs_v / n_i:.2f}",
                    "shuf_mean_pct": f"{100.0 * np.mean(shuf_vs) / n_i:.2f}",
                    "gt_sign_shuf": f"{gt_s}/{N_NULL}",
                    "ang_mean_pct": f"{100.0 * np.mean(ang_vs) / n_i:.2f}",
                    "gt_ang_shuf": f"{gt_a}/{N_NULL}",
                }
            )
            print(
                f"  {mode:<7} {ds_name:<17} [eval={ev_flag:<3}]: {100.0*obs_v/n_i:5.2f}% (n={n_i:3d}) "
                f"SHUF:{gt_s:3d}/200 [{100.0*np.mean(shuf_vs)/n_i:5.2f}%] "
                f"ANG:{gt_a:3d}/200 [{100.0*np.mean(ang_vs)/n_i:5.2f}%]"
            )

    with open(os.path.join(OUT_DIR, "block_plus_sign.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(t2_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(t2_rows)

    # =========================================================================
    # TRACK 3: DIRECT COLUMN-WORD ARC CONSTRAINT (8 INFORMATIVE COL WORDS / 18 LINES)
    # =========================================================================
    print("\n=== TRACK 3: DIRECT COLUMN-WORD ARC CONSTRAINT (8 BLOCKS / 18 LINES) ===")
    inf_blocks = [b for b in block_meta if 0 < int(word_masks[b["col_word"]]["12|34"].sum()) < G1]
    col_masks = np.stack([word_masks[b["col_word"]]["12|34"] for b in inf_blocks], axis=0)  # (8, 360)
    t3_orig_idxs = [i for b in inf_blocks for i in b["line_idxs"]]
    t3_slices = []
    pos = 0
    for b in inf_blocks:
        k = len(b["line_idxs"])
        t3_slices.append(list(range(pos, pos + k)))
        pos += k
    assert pos == 18
    t3_rf_inf = [rf_info_per_line_1d[i] for i in t3_orig_idxs]

    t3_ds = []
    for pname, sfrac in (("PLANT_MATCHED_100", 1.0), ("PLANT_MATCHED_50", 0.5)):
        rng_p = np.random.default_rng(det_seed("t3_deltas", pname))
        line_deltas = [0] * 18
        for bi, idxs in enumerate(t3_slices):
            valid_ds = np.flatnonzero(col_masks[bi])
            db = int(rng_p.choice(valid_ds))
            for i in idxs:
                line_deltas[i] = db
        p_ws = generate_plant_lines_1d(
            t3_rf_inf, t3_slices, line_deltas, pool_ws_1d, pool_masks_1d, pool_probs_1d, sfrac, det_seed("t3_gen", pname)
        )
        p_mat, p_iw = build_12_34_line_info(p_ws, word_masks)
        bm = np.stack([p_mat[idxs].sum(axis=0) for idxs in t3_slices], axis=0)
        t3_ds.append((pname, bm, sum(len(x) for x in p_iw)))
    for rd in ("remotefox", "zl", "it"):
        sub_ws = [readings[rd][i] for i in t3_orig_idxs]
        r_mat, r_iw = build_12_34_line_info(sub_ws, word_masks)
        bm = np.stack([r_mat[idxs].sum(axis=0) for idxs in t3_slices], axis=0)
        t3_ds.append((rd, bm, sum(len(x) for x in r_iw)))

    t3_rows = []
    ev_t3 = {}
    for ds_name, bm, n_i in t3_ds:
        omax, omean = score_track3(bm, col_masks, n_i)
        rng_n = np.random.default_rng(det_seed("t3_null", ds_name))
        shuf_max, shuf_mean = [], []
        for _ in range(N_NULL):
            perm = rng_n.permutation(len(inf_blocks))
            vm, vmu = score_track3(bm, col_masks[perm], n_i)
            shuf_max.append(vm)
            shuf_mean.append(vmu)
        arc_max, arc_mean = [], []
        for _ in range(N_NULL):
            shifts = rng_n.integers(0, G1, size=len(inf_blocks))
            sm = np.stack([np.roll(col_masks[b], int(shifts[b])) for b in range(len(inf_blocks))], axis=0)
            vm, vmu = score_track3(bm, sm, n_i)
            arc_max.append(vm)
            arc_mean.append(vmu)

        for mname, ov, sv, av in (
            ("colword_max", omax, shuf_max, arc_max),
            ("colword_mean", omean, shuf_mean, arc_mean),
        ):
            gt_s = sum(1 for v in sv if ov > v)
            gt_a = sum(1 for v in av if ov > v)
            if ds_name == "PLANT_MATCHED_100":
                ev_t3[mname] = (gt_s >= 196) and (gt_a >= 196)
            ev_flag = "yes" if ev_t3[mname] else "no"
            t3_rows.append(
                {
                    "metric": mname,
                    "reading": ds_name,
                    "evaluable": ev_flag,
                    "n_blocks": len(inf_blocks),
                    "n_lines": 18,
                    "n_info": n_i,
                    "obs_pct": f"{ov:.2f}",
                    "shuf_mean_pct": f"{np.mean(sv):.2f}",
                    "gt_colword_shuf": f"{gt_s}/{N_NULL}",
                    "arc_mean_pct": f"{np.mean(av):.2f}",
                    "gt_arc_shift": f"{gt_a}/{N_NULL}",
                }
            )
            print(
                f"  {mname:<12} {ds_name:<17} [eval={ev_flag:<3}]: {ov:5.2f}% (n={n_i:3d}) "
                f"SHUF:{gt_s:3d}/200 [{np.mean(sv):5.2f}%] ARC:{gt_a:3d}/200 [{np.mean(av):5.2f}%]"
            )

    with open(os.path.join(OUT_DIR, "block_colword_arc.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(t3_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(t3_rows)

    print(f"\nDONE in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
