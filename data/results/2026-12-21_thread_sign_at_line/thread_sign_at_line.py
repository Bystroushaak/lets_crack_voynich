"""
Margin sign-at-line setting on physical f57v Ring 2 via box.wheel.thread
for f66r and f49v (disky_radek_stranka / nastav_znakem) (I635).

Follows pre-registered plan.md (commit 7eccc6bf) with zero parameter deviations.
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
    ("1|2|34", "D2", "page=1|2;line=34"),
    ("1|2|34", "D1", "page=1|34;line=2"),
    ("1|2|34", "D0", "page=2|34;line=1"),
    ("1|23|4", "D2", "page=1|23;line=4"),
    ("1|23|4", "D1", "page=1|4;line=23"),
    ("1|23|4", "D0", "page=23|4;line=1"),
    ("12|3|4", "D2", "page=12|3;line=4"),
    ("12|3|4", "D1", "page=12|4;line=3"),
    ("12|3|4", "D0", "page=3|4;line=12"),
]

ALL_CONFIGS = [("12|34", "D1", "page=-;line=34")] + ASSIGNMENTS_3D


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def load_ring2_geometry():
    """
    Load exact physical midpoint angles THETA_R2[place, q] (shape 17 x 4)
    from box.sources.wheel.glyphs(2), plus canonical sign -> place map.
    """
    r2 = wheel_src.glyphs(2)
    assert len(r2) == 68, f"Expected 68 Ring-2 glyphs, got {len(r2)}"
    theta = np.zeros((17, 4), dtype=np.float64)
    sign_to_place = {}
    for p in range(17):
        for q in range(4):
            g = r2[q * 17 + p]
            mid = 0.5 * (g.glyphs[0].start + g.glyphs[-1].end)
            theta[p, q] = mid % 360.0
            sign_to_place[g.text] = p
    # Canonical aliases matching box.sources.f66r / I111 / I245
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
            pts = np.argwhere(m)
            for i1, i2 in pts:
                if not reg.holds((float(i1) * STEP_2D, float(i2) * STEP_2D)):
                    m[i1, i2] = 0
    return m


def compute_word_masks(word):
    """
    Compute exact 1D (12|34, 360) and 2D (3-disc, 72x72) masks in one pass.
    """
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


def transform_mask_for_config(mask, grouping, line_disc):
    """
    Re-index mask to shape (P, K) where axis 0 is d_page and axis 1 is d_line.
    For 12|34: (1, 360).
    For 3-disc: (72, 72) with:
      D2: d_page = i1, d_line = i2 -> mask[p, l]
      D1: d_page = i2, d_line = i1 -> mask[l, p]
      D0: d_page = (i2 - i1) % 72, d_line = i1 -> mask[l, (l + p) % 72]
    """
    if grouping == "12|34":
        return mask[None, :]
    if line_disc == "D2":
        return mask
    if line_disc == "D1":
        return mask.T
    if line_disc == "D0":
        p_idx = IDX_G2[:, None]
        l_idx = IDX_G2[None, :]
        return mask[l_idx, (l_idx + p_idx) % G2]
    raise ValueError(line_disc)


def load_f66r_page(reading, sign_to_place):
    """
    Load f66r 32 non-empty lines paired with canonical f66r paper margin signs.
    Returns list of (locus, raw_sign, place_or_None, words).
    """
    paper_rows = [r for r in f66r.paper_rows() if r.text.strip()]
    assert len(paper_rows) == 32
    if reading == "remotefox":
        lns = f66r.lines()
    else:
        p66 = [p for p in sources.pages(reading, kind="P") if p.name == "f66r"]
        assert len(p66) == 1
        lns = list(p66[0].lines())
    assert len(lns) == 32, f"f66r [{reading}] expected 32 lines, got {len(lns)}"
    out = []
    for ln, pr in zip(lns, paper_rows):
        ws = [w.written for w in ln if (not w.uncertain and w.written)]
        loc = ln[0].locus if ln else ""
        out.append((loc, pr.sign, sign_to_place.get(pr.sign, None), ws))
    return out


def load_f49v_page(reading, sign_to_place):
    """
    Load f49v 26 text lines paired 1-to-1 with its 26 margin sign lines.
    """
    p_l = [p for p in sources.pages(reading, kind="L") if p.name == "f49v"]
    p_p = [p for p in sources.pages(reading, kind="P") if p.name == "f49v"]
    assert len(p_l) == 1 and len(p_p) == 1
    l_lines = list(p_l[0].lines())
    p_lines = list(p_p[0].lines())
    assert len(l_lines) == 26 and len(p_lines) == 26
    out = []
    for ll, pl in zip(l_lines, p_lines):
        raw_sign = ll[0].written
        ws = [w.written for w in pl if (not w.uncertain and w.written)]
        loc = pl[0].locus if pl else ""
        out.append((loc, raw_sign, sign_to_place.get(raw_sign, None), ws))
    return out


def build_language_word_counts(lang):
    """
    Frequency-weighted real ZL word counts for Currier B (f66r plants) or A (f49v plants).
    """
    cnt = Counter()
    for p in sources.pages("zl", language=lang):
        if p.name in ("f57v", "f66r", "f49v"):
            continue
        for ln in p.lines():
            for w in ln:
                if not w.uncertain and w.written:
                    cnt[w.written] += 1
    return cnt


def build_line_matrices(lines_words, word_masks, grouping, line_disc):
    """
    Build L_mat (shape L x P x K, int16) of strictly informative token hits per line,
    plus profile counts (n_tot, n_zero, n_info, n_joker).
    """
    if grouping == "12|34":
        P, K, full_cells = 1, G1, G1
    else:
        P, K, full_cells = G2, G2, G2 * G2

    L = len(lines_words)
    mat = np.zeros((L, P, K), dtype=np.int16)
    n_tot = n_zero = n_info = n_joker = 0
    for i, ws in enumerate(lines_words):
        for w in ws:
            n_tot += 1
            m = word_masks[w][grouping]
            s = int(m.sum())
            if s == 0:
                n_zero += 1
            elif s == full_cells:
                n_joker += 1
            else:
                n_info += 1
                mat[i] += transform_mask_for_config(m, grouping, line_disc)
    return mat, (n_tot, n_zero, n_info, n_joker)


def compute_shift_table(theta_r2, step_deg, K):
    """
    Precompute integer shifts[dir_idx, place, q] in {0..K-1} for dir in (+1, -1).
    """
    shifts = np.zeros((2, 17, 4), dtype=np.int32)
    for di, d in enumerate((1.0, -1.0)):
        shifts[di] = np.rint((d * theta_r2) / step_deg).astype(np.int32) % K
    return shifts


def score_fixed_q(mat2, places, shifts_tbl):
    """
    Fast exact max_{q in 0..3, dir in +1/-1, d_page, d_line_0} sum_l mat[l, p, (k + shift_l) % K].
    """
    L, P, K2 = mat2.shape
    K = K2 // 2
    best = -1
    for di in range(2):
        for q in range(4):
            acc = np.zeros((P, K), dtype=np.int16)
            sh_q = shifts_tbl[di, :, q]
            for i in range(L):
                s = int(sh_q[places[i]])
                acc += mat2[i, :, s : s + K]
            v = int(acc.max())
            if v > best:
                best = v
    return best


def score_any_q(mat2, places, shifts_tbl):
    """
    Fast exact max_{dir in +1/-1, d_page, d_line_0} sum_l max_{q in 0..3} mat[l, p, (k + shift_{l,q}) % K].
    """
    L, P, K2 = mat2.shape
    K = K2 // 2
    best = -1
    for di in range(2):
        acc = np.zeros((P, K), dtype=np.int16)
        sh_d = shifts_tbl[di]
        for i in range(L):
            pl = places[i]
            s0 = int(sh_d[pl, 0])
            s1 = int(sh_d[pl, 1])
            s2 = int(sh_d[pl, 2])
            s3 = int(sh_d[pl, 3])
            m0 = np.maximum(mat2[i, :, s0 : s0 + K], mat2[i, :, s1 : s1 + K])
            m1 = np.maximum(mat2[i, :, s2 : s2 + K], mat2[i, :, s3 : s3 + K])
            acc += np.maximum(m0, m1)
        v = int(acc.max())
        if v > best:
            best = v
    return best


def run_eval_with_nulls(mat, places, shifts_tbl, mode, rng_seed):
    """
    Evaluate real score plus 200x SIGN_SHUF and 200x SIGN_ANGLE_SHUF.
    """
    mat2 = np.concatenate([mat, mat], axis=2)
    scorer = score_fixed_q if mode == "FIXED_Q" else score_any_q
    obs = scorer(mat2, places, shifts_tbl)

    rng = np.random.default_rng(rng_seed)
    L = len(places)
    places_arr = np.array(places, dtype=np.int32)

    shuf_vals = np.empty(N_NULL, dtype=np.int32)
    for r in range(N_NULL):
        perm_p = rng.permutation(places_arr)
        shuf_vals[r] = scorer(mat2, perm_p, shifts_tbl)

    ang_vals = np.empty(N_NULL, dtype=np.int32)
    for r in range(N_NULL):
        perm17 = rng.permutation(17)
        mapped = perm17[places_arr]
        ang_vals[r] = scorer(mat2, mapped, shifts_tbl)

    gt_shuf = int(np.sum(obs > shuf_vals))
    gt_ang = int(np.sum(obs > ang_vals))
    return obs, float(shuf_vals.mean()), gt_shuf, float(ang_vals.mean()), gt_ang


def generate_planted_page_mat(
    line_lengths, places, shifts_tbl, mode, grouping, line_disc, pool_info_masks, pool_info_probs, rng_seed
):
    """
    Generate a matched calibrated 85%-wheel / 15%-OOV planted page on the exact
    (line_lengths, places) skeleton, directly returning its L_mat and n_info.
    """
    rng = np.random.default_rng(rng_seed)
    L = len(line_lengths)
    if grouping == "12|34":
        P, K = 1, G1
    else:
        P, K = G2, G2

    true_d_page = int(rng.integers(0, P))
    true_d_line0 = int(rng.integers(0, K))
    true_dir = int(rng.integers(0, 2))
    true_q_fixed = int(rng.integers(0, 4))

    mat = np.zeros((L, P, K), dtype=np.int16)
    n_info = 0
    for i in range(L):
        n_w = line_lengths[i]
        q_use = true_q_fixed if mode == "FIXED_Q" else int(rng.integers(0, 4))
        sh = int(shifts_tbl[true_dir, places[i], q_use])
        target_k = (true_d_line0 + sh) % K
        # Find active informative words at (true_d_page, target_k)
        active_idx = np.flatnonzero(pool_info_masks[:, true_d_page, target_k])
        assert len(active_idx) > 0, f"Empty active pool at ({true_d_page}, {target_k}) for {grouping}/{line_disc}"
        probs = pool_info_probs[active_idx]
        probs = probs / probs.sum()
        # Draw 85% informative wheel tokens, 15% OOV (0-cell, contributes 0 to mat & n_info)
        is_wheel = rng.random(n_w) < 0.85
        n_wh = int(is_wheel.sum())
        if n_wh > 0:
            picks = rng.choice(active_idx, size=n_wh, replace=True, p=probs)
            mat[i] += pool_info_masks[picks].sum(axis=0, dtype=np.int16)
            n_info += n_wh
    return mat, n_info


def run_sign_group_diag(mat_12_34, raw_signs, rng_seed):
    """
    Secondary non-parametric diagnostic on 12|34 (1-deg grid) ignoring Ring-2 angles:
    for lines sharing the same margin sign (groups of size >= 2), measure:
      1) pooled_max: sum_{g: |G|>=2} max_d sum_{l in G} mat[l, 0, d]
      2) lolo_carry: leave-one-line-out carry within each repeated-sign group
    against 200x SIGN_SHUF (permuting raw_signs across all lines of the page).
    """
    mat1 = mat_12_34[:, 0, :]  # (L, 360)

    def eval_signs(s_list):
        groups = {}
        for i, s in enumerate(s_list):
            groups.setdefault(s, []).append(i)
        pooled = 0
        lolo_num = 0.0
        n_grouped_lines = 0
        for s, idxs in groups.items():
            if len(idxs) < 2:
                continue
            n_grouped_lines += len(idxs)
            gsum = mat1[idxs].sum(axis=0)
            pooled += int(gsum.max())
            for i in idxs:
                other = gsum - mat1[i]
                mx = other.max()
                best_ds = np.flatnonzero(other == mx)
                lolo_num += float(mat1[i, best_ds].mean())
        return pooled, lolo_num, n_grouped_lines

    obs_p, obs_lolo, n_gl = eval_signs(raw_signs)
    rng = random.Random(rng_seed)
    p_nulls = []
    lolo_nulls = []
    for _ in range(N_NULL):
        perm = list(raw_signs)
        rng.shuffle(perm)
        vp, vl, _ = eval_signs(perm)
        p_nulls.append(vp)
        lolo_nulls.append(vl)
    gt_p = sum(1 for v in p_nulls if obs_p > v)
    gt_lolo = sum(1 for v in lolo_nulls if obs_lolo > v)
    return obs_p, float(np.mean(p_nulls)), gt_p, obs_lolo, float(np.mean(lolo_nulls)), gt_lolo, n_gl


def run_startup_sanity_checks(theta_r2, sign_to_place, word_masks):
    print("=== STARTUP SANITY CHECKS ===")
    # 1. Ring-2 angles & page sign mapping
    assert theta_r2.shape == (17, 4)
    assert abs(theta_r2[0, 0] - 309.325) < 0.2, theta_r2[0, 0]
    assert abs(theta_r2[14, 0] - 29.575) < 0.2, theta_r2[14, 0]
    f66_rf = load_f66r_page("remotefox", sign_to_place)
    f49_rf = load_f49v_page("remotefox", sign_to_place)
    f49_zl = load_f49v_page("zl", sign_to_place)
    f49_it = load_f49v_page("it", sign_to_place)
    n66_m = sum(x[2] is not None for x in f66_rf)
    n49_rf_m = sum(x[2] is not None for x in f49_rf)
    n49_zl_m = sum(x[2] is not None for x in f49_zl)
    n49_it_m = sum(x[2] is not None for x in f49_it)
    assert n66_m == 28, n66_m
    assert n49_rf_m == 22, n49_rf_m
    assert n49_zl_m == 20 and n49_it_m == 20, (n49_zl_m, n49_it_m)
    print(f"  [OK 1] Ring-2 68 angles verified; mapped lines: f66r={n66_m}/32, f49v rf={n49_rf_m}/26 zl={n49_zl_m}/26 it={n49_it_m}/26")

    # 2. Exact rasterizer verification vs Region.holds on 100 words x 20 turns x 4 groupings
    rng = random.Random(SEED)
    all_ws = sorted(word_masks.keys())
    sample_ws = rng.sample(all_ws, min(100, len(all_ws)))
    boundary_hits = 0
    for w in sample_ws:
        variants = envelope.decompose_spellings((w,), rings=thread.RINGS)
        comps = [
            c
            for v in variants
            for c in thread.compositions(
                v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=ALL_GROUPINGS, same=thread.CLEAN
            )
        ]
        # 12|34
        m1 = word_masks[w]["12|34"]
        for _ in range(20):
            d = rng.randrange(G1)
            ref = any(c.region("12|34") is not None and c.region("12|34").holds((float(d),)) for c in comps)
            if bool(m1[d]) != ref:
                # Boundary tolerance check (+-1e-6 deg)
                near = any(
                    c.region("12|34") is not None
                    and (
                        c.region("12|34").holds((float(d) - 1e-6,))
                        or c.region("12|34").holds((float(d) + 1e-6,))
                    )
                    for c in comps
                )
                assert bool(m1[d]) == near, f"12|34 mismatch on {w} d={d}"
                boundary_hits += 1
        # 3-disc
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
                    assert bool(m2[i1, i2]) == near, f"{g} mismatch on {w} ({i1},{i2})"
                    boundary_hits += 1
    print(f"  [OK 2] 8,000 rasterizer checks vs Region.holds passed 100% (IEEE-754 boundary tol hits: {boundary_hits})")

    # 3. I290 anchor check on f66r.54
    for w in ("qokeeody", "qokeody"):
        assert word_masks[w]["12|34"][330] == 1, f"{w} missing at 12|34 -30 deg"
        assert word_masks[w]["1|2|34"][0, 66] == 1, f"{w} missing at 1|2|34 (0,-30)"
        assert word_masks[w]["12|3|4"][66, 66] == 1, f"{w} missing at 12|3|4 (-30,-30)"
    print("  [OK 3] I290 qokeeody & qokeody verified on 12|34 (-30), 1|2|34 (0,-30), 12|3|4 (-30,-30)")

    # 4. Vectorized score_fixed_q & score_any_q vs naive scalar reference
    rng_np = np.random.default_rng(SEED)
    for K, P, step in ((360, 1, 1.0), (72, 72, 5.0)):
        test_mat = rng_np.integers(0, 4, size=(12, P, K), dtype=np.int16)
        test_mat2 = np.concatenate([test_mat, test_mat], axis=2)
        test_places = [int(x) for x in rng_np.integers(0, 17, size=12)]
        sh_tbl = compute_shift_table(theta_r2, step, K)

        # FIXED_Q naive
        ref_fq = -1
        for di in range(2):
            for q in range(4):
                for p in range(P):
                    for k0 in range(K):
                        tot = 0
                        for i in range(12):
                            s = int(sh_tbl[di, test_places[i], q])
                            tot += int(test_mat[i, p, (k0 + s) % K])
                        if tot > ref_fq:
                            ref_fq = tot
        got_fq = score_fixed_q(test_mat2, test_places, sh_tbl)
        assert got_fq == ref_fq, f"FIXED_Q mismatch K={K}: {got_fq} != {ref_fq}"

        # ANY_Q naive
        ref_aq = -1
        for di in range(2):
            for p in range(P):
                for k0 in range(K):
                    tot = 0
                    for i in range(12):
                        pl = test_places[i]
                        tot += max(int(test_mat[i, p, (k0 + int(sh_tbl[di, pl, q])) % K]) for q in range(4))
                    if tot > ref_aq:
                        ref_aq = tot
        got_aq = score_any_q(test_mat2, test_places, sh_tbl)
        assert got_aq == ref_aq, f"ANY_Q mismatch K={K}: {got_aq} != {ref_aq}"
    print("  [OK 4] Vectorized score_fixed_q & score_any_q matched naive scalar loops 100% identically (max_diff=0)")


def main():
    t0 = time.time()
    theta_r2, sign_to_place = load_ring2_geometry()

    # Load all target pages across remotefox, zl, it
    page_data = {}
    for rd in ("remotefox", "zl", "it"):
        page_data[("f66r", rd)] = load_f66r_page(rd, sign_to_place)
        page_data[("f49v", rd)] = load_f49v_page(rd, sign_to_place)

    # Load Currier B & A ZL word frequency pools for calibrated PLANT controls
    pool_counts = {
        "B": build_language_word_counts("B"),
        "A": build_language_word_counts("A"),
    }

    # Collect all unique words needed
    unique_words = set(["qokeeody", "qokeody"])
    for rows in page_data.values():
        for _, _, _, ws in rows:
            unique_words.update(ws)
    unique_words.update(pool_counts["B"].keys())
    unique_words.update(pool_counts["A"].keys())
    unique_words = sorted(unique_words)
    print(f"Computing exact 12|34 + 3-disc thread masks for {len(unique_words)} unique words across {N_WORKERS} workers...")

    chunk = max(1, (len(unique_words) + N_WORKERS * 4 - 1) // (N_WORKERS * 4))
    batches = [unique_words[i : i + chunk] for i in range(0, len(unique_words), chunk)]
    word_masks = {}
    ctx = mp.get_context("fork")
    with ctx.Pool(N_WORKERS) as pool:
        for res in pool.imap_unordered(_worker_word_batch, batches):
            for w, mdict in res:
                word_masks[w] = mdict
    print(f"Masks built in {time.time() - t0:.1f}s.")

    run_startup_sanity_checks(theta_r2, sign_to_place, word_masks)

    shifts_1d = compute_shift_table(theta_r2, 1.0, G1)
    shifts_2d = compute_shift_table(theta_r2, STEP_2D, G2)

    # Part A: Profile shares on mapped lines of f66r and f49v
    print("\n=== PART A: PROFILE SHARES ON MAPPED LINES ===")
    profile_rows = []
    for pname in ("f66r", "f49v"):
        for rd in ("remotefox", "zl", "it"):
            mapped = [r for r in page_data[(pname, rd)] if r[2] is not None]
            lines_ws = [r[3] for r in mapped]
            for g in ALL_GROUPINGS:
                ld = "D1" if g == "12|34" else "D2"
                _, (n_tot, n_zero, n_info, n_joker) = build_line_matrices(lines_ws, word_masks, g, ld)
                row = {
                    "page": pname,
                    "reading": rd,
                    "grouping": g,
                    "n_mapped_lines": len(mapped),
                    "n_tot": n_tot,
                    "n_zero": n_zero,
                    "n_info": n_info,
                    "n_joker": n_joker,
                    "pct_zero": f"{100.0 * n_zero / n_tot:.2f}",
                    "pct_info": f"{100.0 * n_info / n_tot:.2f}",
                    "pct_joker": f"{100.0 * n_joker / n_tot:.2f}",
                }
                profile_rows.append(row)
                print(
                    f"  {pname} [{rd:<9}] {g:<6} lines={len(mapped):2d} tot={n_tot:3d} "
                    f"zero={row['pct_zero']:>5}% info={row['pct_info']:>5}% (n={n_info:3d}) joker={row['pct_joker']:>5}%"
                )

    with open(os.path.join(OUT_DIR, "sign_at_line_profiles.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(profile_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(profile_rows)

    # Pre-build strictly-informative plant word pools per (lang, grouping, line_disc)
    print("\n=== PART B & C: SIGN-AT-LINE EVALUATION + 40 MATCHED PLANT CONTROLS ===")
    result_rows = []
    for pname, lang in (("f66r", "B"), ("f49v", "A")):
        # Skeleton for matched PLANT controls (exact remotefox mapped lines, lengths, signs)
        rf_mapped = [r for r in page_data[(pname, "remotefox")] if r[2] is not None]
        skel_lengths = [len(r[3]) for r in rf_mapped]
        skel_places = [r[2] for r in rf_mapped]

        for grouping, line_disc, assign_lbl in ALL_CONFIGS:
            sh_tbl = shifts_1d if grouping == "12|34" else shifts_2d
            full_cells = G1 if grouping == "12|34" else G2 * G2

            # Build informative pool array for this (lang, grouping, line_disc)
            pool_ws = []
            pool_wts = []
            for w_str, cnt_val in pool_counts[lang].items():
                s_val = int(word_masks[w_str][grouping].sum())
                if 0 < s_val < full_cells:
                    pool_ws.append(w_str)
                    pool_wts.append(cnt_val)
            pool_masks = np.stack(
                [transform_mask_for_config(word_masks[w_str][grouping], grouping, line_disc) for w_str in pool_ws],
                axis=0,
            )
            pool_probs = np.array(pool_wts, dtype=np.float64)
            pool_probs /= pool_probs.sum()

            for mode in ("FIXED_Q", "ANY_Q"):
                # 1. Matched calibrated PLANT control first
                p_mat, p_n_info = generate_planted_page_mat(
                    skel_lengths,
                    skel_places,
                    sh_tbl,
                    mode,
                    grouping,
                    line_disc,
                    pool_masks,
                    pool_probs,
                    det_seed("plant_gen", pname, grouping, line_disc, mode),
                )
                p_obs, p_shuf_m, p_gt_shuf, p_ang_m, p_gt_ang = run_eval_with_nulls(
                    p_mat, skel_places, sh_tbl, mode, det_seed("plant_eval", pname, grouping, line_disc, mode)
                )
                evaluable = (p_gt_shuf >= 196) and (p_gt_ang >= 196)
                result_rows.append(
                    {
                        "page": pname,
                        "grouping": grouping,
                        "line_disc": line_disc,
                        "assignment": assign_lbl,
                        "mode": mode,
                        "reading": "PLANT",
                        "evaluable": "yes" if evaluable else "no",
                        "n_lines": len(skel_places),
                        "n_info": p_n_info,
                        "obs_hits": p_obs,
                        "hit_pct": f"{100.0 * p_obs / p_n_info:.2f}",
                        "shuf_mean_pct": f"{100.0 * p_shuf_m / p_n_info:.2f}",
                        "gt_sign_shuf": f"{p_gt_shuf}/{N_NULL}",
                        "ang_mean_pct": f"{100.0 * p_ang_m / p_n_info:.2f}",
                        "gt_ang_shuf": f"{p_gt_ang}/{N_NULL}",
                    }
                )
                ev_tag = "EVAL" if evaluable else "NOT_EVAL"
                print(
                    f"  {pname} {grouping:<6} {line_disc} {mode:<7} PLANT [{ev_tag:<8}]: "
                    f"{100.0*p_obs/p_n_info:5.2f}% (n={p_n_info:3d}) "
                    f"SHUF:{p_gt_shuf:3d}/200 [{100.0*p_shuf_m/p_n_info:5.2f}%] "
                    f"ANG:{p_gt_ang:3d}/200 [{100.0*p_ang_m/p_n_info:5.2f}%]"
                )

                # 2. Real readings: remotefox, zl, it
                for rd in ("remotefox", "zl", "it"):
                    mapped = [r for r in page_data[(pname, rd)] if r[2] is not None]
                    r_places = [r[2] for r in mapped]
                    r_mat, (_, _, r_n_info, _) = build_line_matrices([r[3] for r in mapped], word_masks, grouping, line_disc)
                    r_obs, r_shuf_m, r_gt_shuf, r_ang_m, r_gt_ang = run_eval_with_nulls(
                        r_mat, r_places, sh_tbl, mode, det_seed("real_eval", pname, rd, grouping, line_disc, mode)
                    )
                    result_rows.append(
                        {
                            "page": pname,
                            "grouping": grouping,
                            "line_disc": line_disc,
                            "assignment": assign_lbl,
                            "mode": mode,
                            "reading": rd,
                            "evaluable": "yes" if evaluable else "no",
                            "n_lines": len(r_places),
                            "n_info": r_n_info,
                            "obs_hits": r_obs,
                            "hit_pct": f"{100.0 * r_obs / r_n_info:.2f}",
                            "shuf_mean_pct": f"{100.0 * r_shuf_m / r_n_info:.2f}",
                            "gt_sign_shuf": f"{r_gt_shuf}/{N_NULL}",
                            "ang_mean_pct": f"{100.0 * r_ang_m / r_n_info:.2f}",
                            "gt_ang_shuf": f"{r_gt_ang}/{N_NULL}",
                        }
                    )
                    if r_gt_shuf >= 190 or r_gt_ang >= 190 or rd == "remotefox":
                        print(
                            f"    {rd:<9}: {100.0*r_obs/r_n_info:5.2f}% (n={r_n_info:3d}) "
                            f"SHUF:{r_gt_shuf:3d}/200 [{100.0*r_shuf_m/r_n_info:5.2f}%] "
                            f"ANG:{r_gt_ang:3d}/200 [{100.0*r_ang_m/r_n_info:5.2f}%]"
                        )

    with open(os.path.join(OUT_DIR, "sign_at_line_results.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(result_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(result_rows)

    # Secondary diagnostic: non-parametric SIGN_GROUP_12_34 (ignores Ring-2 angles)
    print("\n=== SECONDARY DIAGNOSTIC: SIGN_GROUP_12_34 (SAME-SIGN CONSISTENCY) ===")
    diag_rows = []
    for pname, lang in (("f66r", "B"), ("f49v", "A")):
        # Build 12|34 informative pool for a matched same-sign PLANT control
        pool_ws = [w_s for w_s in pool_counts[lang] if 0 < int(word_masks[w_s]["12|34"].sum()) < G1]
        pool_masks = np.stack([word_masks[w_s]["12|34"][None, :] for w_s in pool_ws], axis=0)
        pool_probs = np.array([pool_counts[lang][w_s] for w_s in pool_ws], dtype=np.float64)
        pool_probs /= pool_probs.sum()

        rf_all = page_data[(pname, "remotefox")]
        # Normalize 'c' -> 'e' and ignore '?'
        def norm_sign(s):
            return "e" if s == "c" else s

        # Matched PLANT where each distinct sign gets an independent random delta in 0..359
        rng_p = np.random.default_rng(det_seed("sign_group_plant", pname))
        raw_signs_rf = [norm_sign(r[1]) for r in rf_all]
        sign_delta = {s: int(rng_p.integers(0, G1)) for s in sorted(set(raw_signs_rf))}
        p_mat = np.zeros((len(rf_all), 1, G1), dtype=np.int16)
        p_n_info_grp = 0
        grp_counts = Counter(raw_signs_rf)
        for i, r in enumerate(rf_all):
            n_w = len(r[3])
            d_t = sign_delta[raw_signs_rf[i]]
            active = np.flatnonzero(pool_masks[:, 0, d_t])
            pr = pool_probs[active]
            pr = pr / pr.sum()
            n_wh = int((rng_p.random(n_w) < 0.85).sum())
            if n_wh > 0:
                picks = rng_p.choice(active, size=n_wh, replace=True, p=pr)
                p_mat[i] += pool_masks[picks].sum(axis=0, dtype=np.int16)
                if grp_counts[raw_signs_rf[i]] >= 2:
                    p_n_info_grp += n_wh

        obs_p, pm, gtp, obs_l, lm, gtl, ngl = run_sign_group_diag(
            p_mat, raw_signs_rf, det_seed("sg_eval_plant", pname)
        )
        diag_rows.append(
            {
                "page": pname,
                "reading": "PLANT_GROUP",
                "n_lines_total": len(raw_signs_rf),
                "n_grouped_lines": ngl,
                "n_info_grouped": p_n_info_grp,
                "pooled_pct": f"{100.0 * obs_p / p_n_info_grp:.2f}",
                "pooled_shuf_mean": f"{100.0 * pm / p_n_info_grp:.2f}",
                "gt_pooled": f"{gtp}/{N_NULL}",
                "lolo_pct": f"{100.0 * obs_l / p_n_info_grp:.2f}",
                "lolo_shuf_mean": f"{100.0 * lm / p_n_info_grp:.2f}",
                "gt_lolo": f"{gtl}/{N_NULL}",
            }
        )
        print(
            f"  {pname} PLANT_GROUP (grp_lines={ngl}, n_info={p_n_info_grp}): "
            f"pooled={100.0*obs_p/p_n_info_grp:.2f}% ({gtp}/200 vs {100.0*pm/p_n_info_grp:.2f}%) "
            f"lolo={100.0*obs_l/p_n_info_grp:.2f}% ({gtl}/200 vs {100.0*lm/p_n_info_grp:.2f}%)"
        )

        for rd in ("remotefox", "zl", "it"):
            rows_rd = [r for r in page_data[(pname, rd)] if r[1] != "?"]
            signs_rd = [norm_sign(r[1]) for r in rows_rd]
            mat_rd, _ = build_line_matrices([r[3] for r in rows_rd], word_masks, "12|34", "D1")
            gc = Counter(signs_rd)
            n_info_grp = sum(
                1
                for i, r in enumerate(rows_rd)
                if gc[signs_rd[i]] >= 2
                for w_s in r[3]
                if 0 < int(word_masks[w_s]["12|34"].sum()) < G1
            )
            obs_p, pm, gtp, obs_l, lm, gtl, ngl = run_sign_group_diag(
                mat_rd, signs_rd, det_seed("sg_eval_real", pname, rd)
            )
            diag_rows.append(
                {
                    "page": pname,
                    "reading": rd,
                    "n_lines_total": len(signs_rd),
                    "n_grouped_lines": ngl,
                    "n_info_grouped": n_info_grp,
                    "pooled_pct": f"{100.0 * obs_p / n_info_grp:.2f}",
                    "pooled_shuf_mean": f"{100.0 * pm / n_info_grp:.2f}",
                    "gt_pooled": f"{gtp}/{N_NULL}",
                    "lolo_pct": f"{100.0 * obs_l / n_info_grp:.2f}",
                    "lolo_shuf_mean": f"{100.0 * lm / n_info_grp:.2f}",
                    "gt_lolo": f"{gtl}/{N_NULL}",
                }
            )
            print(
                f"  {pname} {rd:<11} (grp_lines={ngl}, n_info={n_info_grp}): "
                f"pooled={100.0*obs_p/n_info_grp:.2f}% ({gtp}/200 vs {100.0*pm/n_info_grp:.2f}%) "
                f"lolo={100.0*obs_l/n_info_grp:.2f}% ({gtl}/200 vs {100.0*lm/n_info_grp:.2f}%)"
            )

    with open(os.path.join(OUT_DIR, "sign_group_diag.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(diag_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(diag_rows)

    print(f"\nDONE in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
