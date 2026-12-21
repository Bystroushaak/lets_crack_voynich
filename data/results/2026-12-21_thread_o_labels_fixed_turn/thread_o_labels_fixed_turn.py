"""
Dominant o- standalone labels at one fixed turn on box.wheel.thread
(popisek_jako_radek) (I638).

Follows pre-registered plan.md (commit 32f054fd) with zero parameter deviations.
Directly calls box.wheel.thread, box.wheel.envelope, box.wheel.arcs,
and box.sources.pages.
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
from box.wheel import arcs
from box.wheel import envelope
from box.wheel import thread

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261221
N_NULL = 200
N_WORKERS = 6

G1 = 360
GRID_1D = np.arange(G1, dtype=np.float64)
QUADS = (0, 90, 180, 270)

G2 = 72
STEP_2D = 5.0
GRID_2D = np.arange(G2, dtype=np.float64) * STEP_2D
IDX_G2 = np.arange(G2, dtype=np.int32)
DIFF_IDX_2D = (IDX_G2[None, :] - IDX_G2[:, None]) % G2

GROUPINGS_3D = thread.TWO_TURN_GROUPINGS  # ("1|2|34", "1|23|4", "12|3|4")
ALL_GROUPINGS = ("12|34",) + GROUPINGS_3D
EXCLUDED_PAGES = {"f57v", "f66r", "f49v", "f76r"}
SCOPES_1D = ("H1", "H2", "H12", "H4", "ALL")
SCOPES_3D = ("H12", "ALL")


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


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


def _worker_all(words):
    return [compute_word_all(w) for w in words]


def _worker_1d(words):
    return [compute_word_1d_only(w) for w in words]


def load_o_tokens(reading, kind):
    """
    Load certain len>=2 tokens starting with 'o' (excluding f57v, f66r, f49v, f76r).
    For kind='P', keep interior tokens (j >= 1) only.
    Returns list of (page, hand, whole, rest).
    """
    out = []
    for p in sources.pages(reading, kind=kind):
        if p.name in EXCLUDED_PAGES:
            continue
        for ln in p.lines():
            for j, w in enumerate(ln):
                if kind == "P" and j == 0:
                    continue
                if w.uncertain or not w.written or len(w.written) < 2:
                    continue
                if w.written[0] == "o":
                    out.append((p.name, p.hand, w.written, w.written[1:]))
    return out


def filter_scope(items, scope):
    if scope == "H1":
        return [x for x in items if x[1] == "1"]
    if scope == "H2":
        return [x for x in items if x[1] == "2"]
    if scope == "H12":
        return [x for x in items if x[1] in ("1", "2")]
    if scope == "H4":
        return [x for x in items if x[1] == "4"]
    if scope == "ALL":
        return list(items)
    raise ValueError(scope)


def build_prose_index(prose_items, target, masks, full_cells):
    """
    Index strictly informative prose strings by (hand, len) and by (len) for fast sampling.
    """
    by_hl = defaultdict(list)
    by_h = defaultdict(list)
    by_l = defaultdict(list)
    all_inf = []
    for _, h, whole, rest in prose_items:
        s_str = rest if target == "rest" else whole
        s = int(masks[s_str].sum())
        if 0 < s < full_cells:
            ln = len(s_str)
            by_hl[(h, ln)].append(s_str)
            by_h[h].append(s_str)
            by_l[ln].append(s_str)
            all_inf.append(s_str)
    return by_hl, by_h, by_l, all_inf


def sample_prose_o_matched(lbl_strata, scope, by_hl, by_h, by_l, all_inf, rng_py):
    """
    Sample running-text interior o- strings without replacement matching each label's
    exact (hand, len) stratum. Strict same-hand on H1, H2, H12 (ZERO cross-hand fallback);
    length-matched corpus-wide on H4 and the H4 portion of ALL.
    """
    strict_same_hand_hands = {"1", "2", "3"} if scope in ("H1", "H2", "H12", "ALL") else set()
    used_hl = defaultdict(set)
    out = []
    for (h, ln), need in sorted(lbl_strata.items()):
        if h in strict_same_hand_hands:
            # Strict same-hand pool: exact length first, then +-1, +-2, ... within SAME hand
            cand = []
            for delta_l in range(0, 12):
                ls = [ln] if delta_l == 0 else [ln - delta_l, ln + delta_l]
                for l_try in ls:
                    if l_try >= 1 and by_hl[(h, l_try)]:
                        cand.extend(by_hl[(h, l_try)])
                if len(cand) >= need:
                    break
            assert len(cand) >= need, f"Insufficient same-hand prose for hand={h} len={ln}: need {need}, have {len(cand)}"
            out.extend(rng_py.sample(cand, need))
        else:
            # Corpus-wide length-matched pool for Hand 4
            cand = []
            for delta_l in range(0, 12):
                ls = [ln] if delta_l == 0 else [ln - delta_l, ln + delta_l]
                for l_try in ls:
                    if l_try >= 1 and by_l[l_try]:
                        cand.extend(by_l[l_try])
                if len(cand) >= need:
                    break
            if len(cand) >= need:
                out.extend(rng_py.sample(cand, need))
            else:
                out.extend(rng_py.sample(all_inf, need))
    return out


def eval_1d_metrics(seq, masks_1d, type_shifts=None):
    """
    Compute all Part 1 & Part 2 width-adjusted metrics on a sequence of strictly
    informative strings seq (12|34, 360 grid).
    """
    n_tok = len(seq)
    utypes = sorted(set(seq))
    n_ty = len(utypes)

    def get_m(w):
        m = masks_1d[w]
        if type_shifts is not None:
            return np.roll(m, type_shifts[w])
        return m

    # Token curve
    tok_curve = np.zeros(G1, dtype=np.float64)
    for w in seq:
        tok_curve += get_m(w)
    tok_curve = 100.0 * tok_curve / n_tok
    tok_mean = float(tok_curve.mean())
    tok_ex = tok_curve - tok_mean
    ex0_tok = float(tok_ex[0])
    rank0_tok = int(np.sum(tok_curve[0] > tok_curve[1:] + 1e-12))
    pk_tok = float(tok_ex.max())
    arg_tok = int(np.argmax(tok_curve))

    # Type curve
    ty_curve = np.zeros(G1, dtype=np.float64)
    for w in utypes:
        ty_curve += get_m(w)
    ty_curve = 100.0 * ty_curve / n_ty
    ty_mean = float(ty_curve.mean())
    ty_ex = ty_curve - ty_mean
    ex0_ty = float(ty_ex[0])
    rank0_ty = int(np.sum(ty_curve[0] > ty_curve[1:] + 1e-12))
    quad_ty = float(max(ty_ex[q] for q in QUADS))
    pk_ty = float(ty_ex.max())
    arg_ty = int(np.argmax(ty_curve))

    # Out-of-sample even -> odd unique type excess
    ta = utypes[0::2]
    tb = utypes[1::2]
    ca = np.zeros(G1, dtype=np.float64)
    for w in ta:
        ca += get_m(w)
    mxa = ca.max()
    best_ds = np.flatnonzero(ca == mxa)
    cb = np.zeros(G1, dtype=np.float64)
    for w in tb:
        cb += get_m(w)
    cb = 100.0 * cb / len(tb)
    oos_ty_ex = float(cb[best_ds].mean() - cb.mean())

    return {
        "n_tok": n_tok,
        "n_ty": n_ty,
        "hit0_tok": float(tok_curve[0]),
        "mean_tok": tok_mean,
        "ex0_tok": ex0_tok,
        "rank0_tok": rank0_tok,
        "hit0_ty": float(ty_curve[0]),
        "mean_ty": ty_mean,
        "ex0_ty": ex0_ty,
        "rank0_ty": rank0_ty,
        "quad_ty": quad_ty,
        "pk_tok": pk_tok,
        "arg_tok": arg_tok,
        "pk_ty": pk_ty,
        "arg_ty": arg_ty,
        "oos_ty_ex": oos_ty_ex,
    }


def eval_3d_metrics(seq, masks_g, type_shifts=None):
    """
    Compute width-adjusted Part 1 (0, 0) & Part 2 (best d1*, d2*) metrics on 3-disc 72x72.
    """
    utypes = sorted(set(seq))
    n_ty = len(utypes)

    def get_m(w):
        m = masks_g[w]
        if type_shifts is not None:
            s1, s2 = type_shifts[w]
            return np.roll(np.roll(m, s1, axis=0), s2, axis=1)
        return m

    ty_grid = np.zeros((G2, G2), dtype=np.float64)
    for w in utypes:
        ty_grid += get_m(w)
    ty_grid = 100.0 * ty_grid / n_ty
    ty_mean = float(ty_grid.mean())
    ty_ex = ty_grid - ty_mean
    ex00_ty = float(ty_ex[0, 0])
    flat = ty_grid.ravel()
    rank00_ty = int(np.sum(flat[0] > flat[1:] + 1e-12))
    pk_ty = float(ty_ex.max())
    best_flat = int(np.argmax(flat))
    arg_d1, arg_d2 = (best_flat // G2) * 5, (best_flat % G2) * 5

    # OOS even -> odd unique types
    ta = utypes[0::2]
    tb = utypes[1::2]
    ga = np.zeros((G2, G2), dtype=np.float64)
    for w in ta:
        ga += get_m(w)
    mxa = ga.max()
    best_mask = ga == mxa
    gb = np.zeros((G2, G2), dtype=np.float64)
    for w in tb:
        gb += get_m(w)
    gb = 100.0 * gb / len(tb)
    oos_ty_ex = float(gb[best_mask].mean() - gb.mean())

    return {
        "n_tok": len(seq),
        "n_ty": n_ty,
        "mean_ty": ty_mean,
        "ex00_ty": ex00_ty,
        "rank00_ty": rank00_ty,
        "pk_ty": pk_ty,
        "arg_d1": arg_d1,
        "arg_d2": arg_d2,
        "oos_ty_ex": oos_ty_ex,
    }


def generate_plant_1d(n_tok, target_delta, pool_ws, pool_m, pool_p, sig_frac, rng_seed):
    rng = np.random.default_rng(rng_seed)
    active = np.flatnonzero(pool_m[:, target_delta])
    assert len(active) > 0
    pa = pool_p[active]
    pa = pa / pa.sum()
    n_sig = n_tok if sig_frac >= 1.0 else int((rng.random(n_tok) < sig_frac).sum())
    n_noi = n_tok - n_sig
    seq = []
    if n_sig > 0:
        seq.extend(pool_ws[int(i)] for i in rng.choice(active, size=n_sig, replace=True, p=pa))
    if n_noi > 0:
        seq.extend(pool_ws[int(i)] for i in rng.choice(len(pool_ws), size=n_noi, replace=True, p=pool_p))
    rng.shuffle(seq)
    return seq


def generate_plant_3d(n_tok, td1, td2, pool_ws, pool_m, pool_p, sig_frac, rng_seed):
    rng = np.random.default_rng(rng_seed)
    active = np.flatnonzero(pool_m[:, td1, td2])
    assert len(active) > 0
    pa = pool_p[active]
    pa = pa / pa.sum()
    n_sig = n_tok if sig_frac >= 1.0 else int((rng.random(n_tok) < sig_frac).sum())
    n_noi = n_tok - n_sig
    seq = []
    if n_sig > 0:
        seq.extend(pool_ws[int(i)] for i in rng.choice(active, size=n_sig, replace=True, p=pa))
    if n_noi > 0:
        seq.extend(pool_ws[int(i)] for i in rng.choice(len(pool_ws), size=n_noi, replace=True, p=pool_p))
    rng.shuffle(seq)
    return seq


def run_startup_sanity_checks(lbl_zl, lbl_it, prose_zl, prose_it, masks_1d, masks_3d):
    print("=== STARTUP SANITY CHECKS ===")
    assert len(lbl_zl) == 621 and len(lbl_it) == 519, (len(lbl_zl), len(lbl_it))
    assert len(filter_scope(lbl_zl, "H1")) == 128 and len(filter_scope(lbl_it, "H1")) == 124
    assert len(filter_scope(lbl_zl, "H2")) == 74 and len(filter_scope(lbl_it, "H2")) == 75
    assert len(filter_scope(lbl_zl, "H4")) == 417 and len(filter_scope(lbl_it, "H4")) == 319
    # Verify ZERO cross-hand fallback on H1, H2, H12 for both ZL and IT
    for rd, lbls, pr in (("ZL", lbl_zl, prose_zl), ("IT", lbl_it, prose_it)):
        by_hl, by_h, by_l, all_inf = build_prose_index(pr, "rest", masks_1d, G1)
        for h in ("1", "2"):
            n_need = sum(1 for x in lbls if x[1] == h and 0 < int(masks_1d[x[3]].sum()) < G1)
            assert len(by_h[h]) >= n_need, f"{rd} Hand {h} prose shortage: {len(by_h[h])} < {n_need}"
    print("  [OK 1] o-label counts verified (ZL=621, IT=519) & ZERO hand fallback on H1, H2, H12")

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

    # 3. Width-adjusted excess zero-mean identity
    test_seq = [x[3] for x in lbl_zl if 0 < int(masks_1d[x[3]].sum()) < G1][:50]
    curve = np.mean([masks_1d[w] for w in test_seq], axis=0) * 100.0
    ex = curve - curve.mean()
    assert abs(float(ex.mean())) < 1e-12
    print("  [OK 3] Width-adjusted excess zero-mean identity verified (< 1e-12)")


def main():
    t0 = time.time()
    lbl_zl = load_o_tokens("zl", "L")
    lbl_it = load_o_tokens("it", "L")
    prose_zl = load_o_tokens("zl", "P")
    prose_it = load_o_tokens("it", "P")

    # All rest strings need 12|34 + 3-disc masks; whole strings need 12|34 only
    words_all = set(["qokeeody", "qokeody"])
    for items in (lbl_zl, lbl_it, prose_zl, prose_it):
        for _, _, _, rest in items:
            words_all.add(rest)
    words_all = sorted(words_all)

    words_1d_extra = set()
    for items in (lbl_zl, lbl_it, prose_zl, prose_it):
        for _, _, whole, _ in items:
            words_1d_extra.add(whole)
    words_1d_extra = sorted(words_1d_extra - set(words_all))

    print(
        f"Building exact 12|34+3-disc masks for {len(words_all)} rest strings "
        f"and 12|34-only masks for {len(words_1d_extra)} whole strings across {N_WORKERS} workers..."
    )
    ctx = mp.get_context("fork")
    masks_1d = {}
    masks_3d = {}
    ca = max(1, (len(words_all) + N_WORKERS * 4 - 1) // (N_WORKERS * 4))
    ba = [words_all[i : i + ca] for i in range(0, len(words_all), ca)]
    with ctx.Pool(N_WORKERS) as pool:
        for res in pool.imap_unordered(_worker_all, ba):
            for w, md in res:
                masks_1d[w] = md["12|34"]
                masks_3d[w] = {g: md[g] for g in GROUPINGS_3D}
        if words_1d_extra:
            cb = max(1, (len(words_1d_extra) + N_WORKERS * 4 - 1) // (N_WORKERS * 4))
            bb = [words_1d_extra[i : i + cb] for i in range(0, len(words_1d_extra), cb)]
            for res in pool.imap_unordered(_worker_1d, bb):
                for w, m1 in res:
                    masks_1d[w] = m1
    print(f"Masks built in {time.time() - t0:.1f}s.")

    run_startup_sanity_checks(lbl_zl, lbl_it, prose_zl, prose_it, masks_1d, masks_3d)

    # =========================================================================
    # PART A: PROFILE SHARES & MEAN ARC WIDTHS (LABELS VS PROSE)
    # =========================================================================
    print("\n=== PART A: o- LABEL & PROSE PROFILE SHARES ===")
    prof_rows = []
    for rd, lbls, pr in (("ZL", lbl_zl, prose_zl), ("IT", lbl_it, prose_it)):
        for kind_lbl, items in (("label", lbls), ("prose_int", pr)):
            for target in ("rest", "whole"):
                grps = ALL_GROUPINGS if target == "rest" else ("12|34",)
                for g in grps:
                    full = G1 if g == "12|34" else G2 * G2
                    n_tot = len(items)
                    n_z = n_i = n_j = 0
                    w_sum = 0.0
                    for _, _, whole, rest in items:
                        s_str = rest if target == "rest" else whole
                        m = masks_1d[s_str] if g == "12|34" else masks_3d[s_str][g]
                        s = int(m.sum())
                        if s == 0:
                            n_z += 1
                        elif s == full:
                            n_j += 1
                        else:
                            n_i += 1
                            w_sum += s
                    mean_w = (w_sum / n_i) if g == "12|34" else (100.0 * w_sum / (n_i * full))
                    row = {
                        "corpus": rd,
                        "source": kind_lbl,
                        "target": target,
                        "grouping": g,
                        "n_tot": n_tot,
                        "n_zero": n_z,
                        "n_info": n_i,
                        "n_joker": n_j,
                        "pct_zero": f"{100.0 * n_z / n_tot:.2f}",
                        "pct_info": f"{100.0 * n_i / n_tot:.2f}",
                        "pct_joker": f"{100.0 * n_j / n_tot:.2f}",
                        "mean_active": f"{mean_w:.2f}",
                    }
                    prof_rows.append(row)
                    if g == "12|34":
                        print(
                            f"  {rd} {kind_lbl:<9} {target:<5} 12|34: tot={n_tot:4d} "
                            f"zero={row['pct_zero']:>5}% info={row['pct_info']:>5}% (n={n_i:4d}, mean_w={mean_w:5.1f} deg) joker={row['pct_joker']:>5}%"
                        )

    with open(os.path.join(OUT_DIR, "o_label_profiles.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(prof_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(prof_rows)

    # =========================================================================
    # PART 1 & 2 ON 12|34 (rest & whole, 5 SCOPES H1, H2, H12, H4, ALL)
    # =========================================================================
    print("\n=== 12|34 FIXED-TURN EVALUATION (PART 1 null 0 deg/quads & PART 2 peak/OOS) ===")
    rows_1d = []
    for target in ("rest", "whole"):
        # Pre-build prose indices for ZL and IT
        pidx = {
            "ZL": build_prose_index(prose_zl, target, masks_1d, G1),
            "IT": build_prose_index(prose_it, target, masks_1d, G1),
        }
        # Plant pool from ZL prose (frequency weighted)
        zl_cnt = Counter(x[3] if target == "rest" else x[2] for x in prose_zl)
        pool_ws = [w for w in zl_cnt if 0 < int(masks_1d[w].sum()) < G1]
        pool_m = np.stack([masks_1d[w] for w in pool_ws], axis=0)
        pool_p = np.array([zl_cnt[w] for w in pool_ws], dtype=np.float64)
        pool_p /= pool_p.sum()

        for scope in SCOPES_1D:
            # Compute prose reference argmax delta* on ALL prose interior o- words of this scope
            prose_ref_zl = [
                (x[3] if target == "rest" else x[2])
                for x in filter_scope(prose_zl, scope if scope != "H4" else "ALL")
                if 0 < int(masks_1d[x[3] if target == "rest" else x[2]].sum()) < G1
            ]
            pr_m_zl = eval_1d_metrics(prose_ref_zl, masks_1d)

            # Build real ZL & IT informative label sequences and strata
            real_seqs = {}
            real_strata = {}
            for rd, lbls in (("ZL", lbl_zl), ("IT", lbl_it)):
                sub = filter_scope(lbls, scope)
                seq = []
                strata = Counter()
                for _, h, whole, rest in sub:
                    s_str = rest if target == "rest" else whole
                    if 0 < int(masks_1d[s_str].sum()) < G1:
                        seq.append(s_str)
                        strata[(h, len(s_str))] += 1
                real_seqs[rd] = seq
                real_strata[rd] = strata

            # Precompute 200x PROSE_O_MATCHED null distributions for ZL and IT
            pm_nulls = {}
            for rd in ("ZL", "IT"):
                by_hl, by_h, by_l, all_inf = pidx[rd]
                rng_pm = random.Random(det_seed("pm_1d", target, scope, rd))
                null_list = []
                for _ in range(N_NULL):
                    smpl = sample_prose_o_matched(real_strata[rd], scope, by_hl, by_h, by_l, all_inf, rng_pm)
                    null_list.append(eval_1d_metrics(smpl, masks_1d))
                pm_nulls[rd] = null_list

            # Build calibrated plants on ZL exact n_info
            n_zl = len(real_seqs["ZL"])
            rng_dt = np.random.default_rng(det_seed("plant_dt", target, scope))
            rand_dt = int(rng_dt.integers(1, G1))
            datasets = [
                ("PLANT_0_100", "ZL", generate_plant_1d(n_zl, 0, pool_ws, pool_m, pool_p, 1.0, det_seed("p0_100", target, scope))),
                ("PLANT_0_50", "ZL", generate_plant_1d(n_zl, 0, pool_ws, pool_m, pool_p, 0.5, det_seed("p0_50", target, scope))),
                ("PLANT_FIX_100", "ZL", generate_plant_1d(n_zl, rand_dt, pool_ws, pool_m, pool_p, 1.0, det_seed("pf_100", target, scope))),
                ("PLANT_FIX_50", "ZL", generate_plant_1d(n_zl, rand_dt, pool_ws, pool_m, pool_p, 0.5, det_seed("pf_50", target, scope))),
                ("ZL", "ZL", real_seqs["ZL"]),
                ("IT", "IT", real_seqs["IT"]),
            ]

            eval_gates = {}
            for ds_name, rd_ref, seq in datasets:
                obs = eval_1d_metrics(seq, masks_1d)
                # 200x ARC_SHIFT
                rng_as = random.Random(det_seed("as_1d", target, scope, ds_name))
                ut_all = sorted(set(seq))
                as_list = []
                for _ in range(N_NULL):
                    tsh = {w: rng_as.randrange(G1) for w in ut_all}
                    as_list.append(eval_1d_metrics(seq, masks_1d, type_shifts=tsh))

                pms = pm_nulls[rd_ref]
                mkeys = ("ex0_tok", "ex0_ty", "quad_ty", "pk_tok", "pk_ty", "oos_ty_ex")
                gt_pm = {k: sum(1 for r in pms if obs[k] > r[k] + 1e-12) for k in mkeys}
                gt_as = {k: sum(1 for r in as_list if obs[k] > r[k] + 1e-12) for k in mkeys}

                if ds_name == "PLANT_0_100":
                    eval_gates["ex0_tok"] = (gt_pm["ex0_tok"] >= 196) and (gt_as["ex0_tok"] >= 196) and (obs["rank0_tok"] >= 352)
                    eval_gates["ex0_ty"] = (gt_pm["ex0_ty"] >= 196) and (gt_as["ex0_ty"] >= 196) and (obs["rank0_ty"] >= 352)
                    eval_gates["quad_ty"] = (gt_pm["quad_ty"] >= 196) and (gt_as["quad_ty"] >= 196)
                elif ds_name == "PLANT_FIX_100":
                    for k in ("pk_tok", "pk_ty", "oos_ty_ex"):
                        eval_gates[k] = (gt_pm[k] >= 196) and (gt_as[k] >= 196)

                row = {
                    "target": target,
                    "scope": scope,
                    "dataset": ds_name,
                    "n_tok": obs["n_tok"],
                    "n_ty": obs["n_ty"],
                    "mean_ty": f"{obs['mean_ty']:.2f}",
                    "ex0_ty": f"{obs['ex0_ty']:.2f}",
                    "rank0_ty": f"{obs['rank0_ty']}/359",
                    "ex0_ty_pm": f"{gt_pm['ex0_ty']}/200",
                    "ex0_ty_as": f"{gt_as['ex0_ty']}/200",
                    "quad_ty": f"{obs['quad_ty']:.2f}",
                    "quad_pm": f"{gt_pm['quad_ty']}/200",
                    "quad_as": f"{gt_as['quad_ty']}/200",
                    "pk_tok": f"{obs['pk_tok']:.2f}",
                    "pk_tok_pm": f"{gt_pm['pk_tok']}/200",
                    "pk_tok_as": f"{gt_as['pk_tok']}/200",
                    "pk_ty": f"{obs['pk_ty']:.2f}",
                    "pk_ty_pm": f"{gt_pm['pk_ty']}/200",
                    "pk_ty_as": f"{gt_as['pk_ty']}/200",
                    "oos_ty_ex": f"{obs['oos_ty_ex']:.2f}",
                    "oos_pm": f"{gt_pm['oos_ty_ex']}/200",
                    "oos_as": f"{gt_as['oos_ty_ex']}/200",
                    "arg_ty_deg": obs["arg_ty"],
                    "prose_arg_ty_deg": pr_m_zl["arg_ty"],
                    "eval_p1_0": "yes" if eval_gates.get("ex0_ty", False) else "no",
                    "eval_p1_q": "yes" if eval_gates.get("quad_ty", False) else "no",
                    "eval_p2_pk": "yes" if eval_gates.get("pk_ty", False) else "no",
                    "eval_p2_oos": "yes" if eval_gates.get("oos_ty_ex", False) else "no",
                }
                rows_1d.append(row)
                if ds_name in ("PLANT_0_100", "PLANT_FIX_100", "PLANT_FIX_50", "ZL", "IT"):
                    print(
                        f"  {target:<5} {scope:<3} {ds_name:<13} (n={obs['n_tok']:3d},ty={obs['n_ty']:3d},mw={obs['mean_ty']:4.1f}%): "
                        f"ex0={obs['ex0_ty']:+5.2f} (rk={obs['rank0_ty']:3d} pm={gt_pm['ex0_ty']:3d} as={gt_as['ex0_ty']:3d}) "
                        f"quad={obs['quad_ty']:+5.2f} ({gt_pm['quad_ty']:3d}/{gt_as['quad_ty']:3d}) "
                        f"pkTy={obs['pk_ty']:+5.2f}@{obs['arg_ty']:3d}d ({gt_pm['pk_ty']:3d}/{gt_as['pk_ty']:3d}) "
                        f"oos={obs['oos_ty_ex']:+5.2f} ({gt_pm['oos_ty_ex']:3d}/{gt_as['oos_ty_ex']:3d}) [prose@{pr_m_zl['arg_ty']}d]"
                    )

    with open(os.path.join(OUT_DIR, "o_label_12_34.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_1d[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows_1d)

    # =========================================================================
    # 3-DISC (1|2|34, 1|23|4, 12|3|4) FIXED-TURN EVALUATION (rest, H12 & ALL)
    # =========================================================================
    print("\n=== 3-DISC FIXED-TURN EVALUATION (rest, H12 & ALL) ===")
    rows_3d = []
    zl_rest_cnt = Counter(x[3] for x in prose_zl)
    for g in GROUPINGS_3D:
        full_3d = G2 * G2
        masks_g = {w: md[g] for w, md in masks_3d.items()}
        pidx_g = {
            "ZL": build_prose_index(prose_zl, "rest", masks_g, full_3d),
            "IT": build_prose_index(prose_it, "rest", masks_g, full_3d),
        }
        pool_ws = [w for w in zl_rest_cnt if 0 < int(masks_g[w].sum()) < full_3d]
        pool_m = np.stack([masks_g[w] for w in pool_ws], axis=0)
        pool_p = np.array([zl_rest_cnt[w] for w in pool_ws], dtype=np.float64)
        pool_p /= pool_p.sum()

        for scope in SCOPES_3D:
            real_seqs = {}
            real_strata = {}
            for rd, lbls in (("ZL", lbl_zl), ("IT", lbl_it)):
                sub = filter_scope(lbls, scope)
                seq = []
                strata = Counter()
                for _, h, _, rest in sub:
                    if 0 < int(masks_g[rest].sum()) < full_3d:
                        seq.append(rest)
                        strata[(h, len(rest))] += 1
                real_seqs[rd] = seq
                real_strata[rd] = strata

            pm_nulls = {}
            for rd in ("ZL", "IT"):
                by_hl, by_h, by_l, all_inf = pidx_g[rd]
                rng_pm = random.Random(det_seed("pm_3d", g, scope, rd))
                pm_nulls[rd] = [
                    eval_3d_metrics(
                        sample_prose_o_matched(real_strata[rd], scope, by_hl, by_h, by_l, all_inf, rng_pm), masks_g
                    )
                    for _ in range(N_NULL)
                ]

            n_zl = len(real_seqs["ZL"])
            rng_dt = np.random.default_rng(det_seed("p3d_dt", g, scope))
            td1, td2 = int(rng_dt.integers(1, G2)), int(rng_dt.integers(1, G2))
            datasets = [
                ("PLANT_00_100", "ZL", generate_plant_3d(n_zl, 0, 0, pool_ws, pool_m, pool_p, 1.0, det_seed("p3_00_100", g, scope))),
                ("PLANT_FIX_100", "ZL", generate_plant_3d(n_zl, td1, td2, pool_ws, pool_m, pool_p, 1.0, det_seed("p3_f_100", g, scope))),
                ("PLANT_FIX_50", "ZL", generate_plant_3d(n_zl, td1, td2, pool_ws, pool_m, pool_p, 0.5, det_seed("p3_f_50", g, scope))),
                ("ZL", "ZL", real_seqs["ZL"]),
                ("IT", "IT", real_seqs["IT"]),
            ]

            ev_g = {}
            for ds_name, rd_ref, seq in datasets:
                obs = eval_3d_metrics(seq, masks_g)
                rng_as = random.Random(det_seed("as_3d", g, scope, ds_name))
                ut_all = sorted(set(seq))
                as_list = []
                for _ in range(N_NULL):
                    tsh = {w: (rng_as.randrange(G2), rng_as.randrange(G2)) for w in ut_all}
                    as_list.append(eval_3d_metrics(seq, masks_g, type_shifts=tsh))
                pms = pm_nulls[rd_ref]
                mkeys = ("ex00_ty", "pk_ty", "oos_ty_ex")
                gt_pm = {k: sum(1 for r in pms if obs[k] > r[k] + 1e-12) for k in mkeys}
                gt_as = {k: sum(1 for r in as_list if obs[k] > r[k] + 1e-12) for k in mkeys}

                if ds_name == "PLANT_00_100":
                    ev_g["ex00_ty"] = (gt_pm["ex00_ty"] >= 196) and (gt_as["ex00_ty"] >= 196)
                elif ds_name == "PLANT_FIX_100":
                    ev_g["pk_ty"] = (gt_pm["pk_ty"] >= 196) and (gt_as["pk_ty"] >= 196)
                    ev_g["oos_ty_ex"] = (gt_pm["oos_ty_ex"] >= 196) and (gt_as["oos_ty_ex"] >= 196)

                rows_3d.append(
                    {
                        "grouping": g,
                        "scope": scope,
                        "dataset": ds_name,
                        "n_tok": obs["n_tok"],
                        "n_ty": obs["n_ty"],
                        "mean_ty": f"{obs['mean_ty']:.2f}",
                        "ex00_ty": f"{obs['ex00_ty']:.2f}",
                        "ex00_pm": f"{gt_pm['ex00_ty']}/200",
                        "ex00_as": f"{gt_as['ex00_ty']}/200",
                        "pk_ty": f"{obs['pk_ty']:.2f}",
                        "pk_pm": f"{gt_pm['pk_ty']}/200",
                        "pk_as": f"{gt_as['pk_ty']}/200",
                        "oos_ty_ex": f"{obs['oos_ty_ex']:.2f}",
                        "oos_pm": f"{gt_pm['oos_ty_ex']}/200",
                        "oos_as": f"{gt_as['oos_ty_ex']}/200",
                        "arg_d1_d2": f"({obs['arg_d1']},{obs['arg_d2']})",
                        "eval_00": "yes" if ev_g.get("ex00_ty", False) else "no",
                        "eval_pk": "yes" if ev_g.get("pk_ty", False) else "no",
                        "eval_oos": "yes" if ev_g.get("oos_ty_ex", False) else "no",
                    }
                )
                print(
                    f"  {g:<6} {scope:<3} {ds_name:<13} (n={obs['n_tok']:3d},ty={obs['n_ty']:3d}): "
                    f"ex00={obs['ex00_ty']:+5.2f} ({gt_pm['ex00_ty']:3d}/{gt_as['ex00_ty']:3d}) "
                    f"pkTy={obs['pk_ty']:+5.2f} ({gt_pm['pk_ty']:3d}/{gt_as['pk_ty']:3d}) "
                    f"oos={obs['oos_ty_ex']:+5.2f} ({gt_pm['oos_ty_ex']:3d}/{gt_as['oos_ty_ex']:3d})"
                )

    with open(os.path.join(OUT_DIR, "o_label_3disc.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_3d[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows_3d)

    print(f"\nDONE in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
