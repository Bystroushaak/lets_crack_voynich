"""
Fixed-angle two-position thread words (180-deg diameter, 90-deg cross,
and drawn pink-v cross) directly on box.wheel.thread (12|34) (I629).

Follows pre-registered plan.md (commit a85b5ef9) with zero parameter deviations.
Calls box.wheel.thread, box.wheel.envelope, box.wheel.arcs, and box.wheel.angle_rings directly.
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
from box.wheel import angle_rings as angle
from box.wheel import arcs
from box.wheel import envelope
from box.wheel import thread

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261221
N_NULL = 100
N_WORKERS = 6
UNIT_RE = re.compile(r"c[ktpf]h|ch|sh|.")
GRID_D = np.arange(360, dtype=np.float64)


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def rasterize_arcs_fast(arc_list):
    """Fast exact rasterization of merged arcs onto integer grid 0..359."""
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
    """Exact 1-thread 12|34 disc_pairs and 1-thread turn mask for string s."""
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
    across all nonempty EVA-unit splits and all angles phi in `phis`.
    Returns uint8[360] mask.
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
            # Pre-shift tail pairs by -phi
            pt_sh = [
                (
                    None if a2 is None else arcs.shifted(a2, -phi),
                    None if b2 is None else arcs.shifted(b2, -phi),
                )
                for a2, b2 in pt
            ]
            for a1, b1 in ph:
                for a2s, b2s in pt_sh:
                    okA, A = combine_arc_opt(a1, a2s)
                    if not okA:
                        continue
                    okB, B = combine_arc_opt(b1, b2s)
                    if not okB:
                        continue
                    if A is None or B is None:
                        return np.ones(360, dtype=np.uint8)
                    found_arcs.append(arcs.arc(A[0] - B[1], A[1] - B[0]))
    if not found_arcs:
        return np.zeros(360, dtype=np.uint8)
    return rasterize_arcs_fast(arcs.merged(found_arcs))


_G_DP = None
_G_T1 = None
_G_PINK_PHIS = None


def _worker_word_profiles(words):
    dp_c = _G_DP
    t1_c = _G_T1
    pink_phis = _G_PINK_PHIS
    out = []
    for w in words:
        m1 = t1_c[w]
        m_180 = fixed_phi_mask_for_word(w, dp_c, (180.0,))
        m_0_180 = m1 | m_180
        m_90_270 = fixed_phi_mask_for_word(w, dp_c, (90.0, 270.0))
        m_cross90 = m_0_180 | m_90_270
        m_pink = m1 | fixed_phi_mask_for_word(w, dp_c, pink_phis)
        out.append((w, m1, m_180, m_0_180, m_cross90, m_pink))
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


def summarize_profile_shares(pages, mask_map):
    n_tot = n_zero = n_info = n_joker = width_sum = 0
    for pg in pages:
        for para in pg["paragraphs"]:
            for ln in para:
                for w in ln:
                    n_tot += 1
                    s = int(mask_map[w].sum())
                    if s == 0:
                        n_zero += 1
                    elif s == 360:
                        n_joker += 1
                    else:
                        n_info += 1
                        width_sum += s
    return {
        "n_tot": n_tot,
        "n_zero": n_zero,
        "n_info": n_info,
        "n_joker": n_joker,
        "pct_zero": 100.0 * n_zero / n_tot,
        "pct_info": 100.0 * n_info / n_tot,
        "pct_joker": 100.0 * n_joker / n_tot,
        "mean_width_deg": (width_sum / n_info) if n_info else 0.0,
    }


def index_pages_for_fast_eval(pages, mask_map):
    t2i = {}
    masks_list = []
    struct_pages = []
    for pg in pages:
        p_out = []
        for para in pg["paragraphs"]:
            l_out = []
            for ln in para:
                ids = []
                for w in ln:
                    m = mask_map[w]
                    s = int(m.sum())
                    if 1 <= s <= 359:
                        idx = t2i.get(w)
                        if idx is None:
                            idx = len(masks_list)
                            t2i[w] = idx
                            masks_list.append(m)
                        ids.append(idx)
                    else:
                        ids.append(-1)
                l_out.append(ids)
            p_out.append(l_out)
        struct_pages.append(p_out)
    mask_mat = np.stack(masks_list, axis=0) if masks_list else np.zeros((0, 360), dtype=np.uint8)
    return mask_mat, struct_pages


def eval_metrics_fast(mask_mat, struct_pages, do_para_shuf=False, seed_key=""):
    line_hits = line_tot = 0
    para_hits = para_tot = 0
    carry_all_hits = carry_all_tot = 0
    carry_diff_hits = carry_diff_tot = 0
    adj_diff_hits = adj_diff_tot = 0

    # Records for both standard PARA_SHUF and symmetric PARA_SHUF_SYM
    para_records = []

    for pg in struct_pages:
        for para in pg:
            line_best_d = []
            line_info_lists = []
            for ln in para:
                ids = [x for x in ln if x >= 0]
                line_info_lists.append(ids)
                if ids:
                    prof = mask_mat[ids].sum(axis=0)
                    bd = int(np.argmax(prof))
                    line_hits += int(prof[bd])
                    line_tot += len(ids)
                    line_best_d.append(bd)
                else:
                    line_best_d.append(-1)

            if len(para) < 2:
                continue

            all_p_ids = [x for ids in line_info_lists for x in ids]
            if all_p_ids:
                para_hits += int(mask_mat[all_p_ids].sum(axis=0).max())
                para_tot += len(all_p_ids)

            for li in range(len(para) - 1):
                d_prev = line_best_d[li]
                if d_prev < 0:
                    continue
                prev_set = set(line_info_lists[li])
                diff_ids = [x for x in line_info_lists[li + 1] if x not in prev_set]
                if diff_ids:
                    adj_diff_hits += int(mask_mat[diff_ids, d_prev].sum())
                    adj_diff_tot += len(diff_ids)

            a_ids = [x for ids in line_info_lists[0::2] for x in ids]
            b_ids = [x for ids in line_info_lists[1::2] for x in ids]
            if not a_ids or not b_ids:
                continue
            d_a = int(np.argmax(mask_mat[a_ids].sum(axis=0)))
            a_set = frozenset(a_ids)
            b_diff = [x for x in b_ids if x not in a_set]

            carry_all_hits += int(mask_mat[b_ids, d_a].sum())
            carry_all_tot += len(b_ids)
            if b_diff:
                carry_diff_hits += int(mask_mat[b_diff, d_a].sum())
                carry_diff_tot += len(b_diff)
            if do_para_shuf:
                para_records.append((d_a, a_set, b_ids, b_diff))

    res = {
        "line_best": line_hits / line_tot if line_tot else 0.0,
        "para_best": para_hits / para_tot if para_tot else 0.0,
        "para_carry_all": carry_all_hits / carry_all_tot if carry_all_tot else 0.0,
        "para_carry_diff": carry_diff_hits / carry_diff_tot if carry_diff_tot else 0.0,
        "adj_carry_diff": adj_diff_hits / adj_diff_tot if adj_diff_tot else 0.0,
        "n_para_tok": para_tot,
        "n_carry_diff_tok": carry_diff_tot,
        "n_adj_diff_tok": adj_diff_tot,
    }

    if do_para_shuf and para_records:
        rng = random.Random(det_seed("para_shuf_sym", seed_key))
        n_pr = len(para_records)
        sh_sym = []
        sh_std = []
        sh_all = []
        for _ in range(N_NULL):
            perm = list(range(n_pr))
            rng.shuffle(perm)
            h_sym = t_sym = 0
            h_std = 0
            h_all = 0
            for pi, qi in enumerate(perm):
                d_q, a_set_q, _, _ = para_records[qi]
                _, _, b_ids_p, b_diff_p = para_records[pi]
                h_all += int(mask_mat[b_ids_p, d_q].sum())
                if b_diff_p:
                    h_std += int(mask_mat[b_diff_p, d_q].sum())
                # Symmetric conditioning: exclude types in training set A(q) of delta_q*!
                b_diff_sym = [x for x in b_ids_p if x not in a_set_q]
                if b_diff_sym:
                    h_sym += int(mask_mat[b_diff_sym, d_q].sum())
                    t_sym += len(b_diff_sym)
            sh_all.append(h_all / carry_all_tot if carry_all_tot else 0.0)
            sh_std.append(h_std / carry_diff_tot if carry_diff_tot else 0.0)
            sh_sym.append(h_sym / t_sym if t_sym else 0.0)
        res["ps_sym_mean"] = float(np.mean(sh_sym))
        res["ps_sym_gt"] = sum(1 for v in sh_sym if res["para_carry_diff"] > v)
        res["ps_std_mean"] = float(np.mean(sh_std))
        res["ps_std_gt"] = sum(1 for v in sh_std if res["para_carry_diff"] > v)
        res["ps_all_gt"] = sum(1 for v in sh_all if res["para_carry_all"] > v)
    else:
        res["ps_sym_mean"] = res["ps_std_mean"] = 0.0
        res["ps_sym_gt"] = res["ps_std_gt"] = res["ps_all_gt"] = 0
    return res


def run_nulls_for_indexed(mask_mat, struct_pages, seed_tag):
    n_t = mask_mat.shape[0]
    arc_res = []
    deal_res = []
    rng_a = random.Random(det_seed("arc_shift", seed_tag))
    rng_d = random.Random(det_seed("line_deal", seed_tag))
    cols = np.arange(360)[None, :]
    for _ in range(N_NULL):
        shifts = np.array([rng_a.randrange(360) for _ in range(n_t)], dtype=np.int32)[:, None]
        shifted_mat = mask_mat[np.arange(n_t)[:, None], (cols - shifts) % 360]
        arc_res.append(eval_metrics_fast(shifted_mat, struct_pages, do_para_shuf=False))

        dealt_pages = []
        for pg in struct_pages:
            flat = [x for para in pg for ln in para for x in ln]
            rng_d.shuffle(flat)
            pos = 0
            new_pg = []
            for para in pg:
                new_para = []
                for ln in para:
                    L = len(ln)
                    new_para.append(flat[pos : pos + L])
                    pos += L
                new_pg.append(new_para)
            dealt_pages.append(new_pg)
        deal_res.append(eval_metrics_fast(mask_mat, dealt_pages, do_para_shuf=False))
    return arc_res, deal_res


def build_planted_diameter_pages(zl_pages, profiles):
    """
    Calibrated positive control PLANT_DIAMETER_PARA on exact ZL_B paragraph/line skeleton:
      - Independent random physical turn delta_p per paragraph.
      - 85% wheel words: 50% from DIAMETER_180 delta-informative words active at delta_p,
        50% from BASELINE_1T delta-informative words active at delta_p (frequency-weighted).
      - 15% real Currier B OOV words.
    """
    rng = random.Random(det_seed("plant_diameter_para"))
    freq = Counter(w for pg in zl_pages for para in pg["paragraphs"] for ln in para for w in ln)
    d180_by_d = [[] for _ in range(360)]
    d180_w_by_d = [[] for _ in range(360)]
    b1t_by_d = [[] for _ in range(360)]
    b1t_w_by_d = [[] for _ in range(360)]

    for w, cnt in freq.items():
        m180 = profiles["DIAMETER_180"][w]
        if 1 <= int(m180.sum()) <= 359:
            for d in np.flatnonzero(m180).tolist():
                d180_by_d[d].append(w)
                d180_w_by_d[d].append(cnt)
        m1t = profiles["BASELINE_1T"][w]
        if 1 <= int(m1t.sum()) <= 359:
            for d in np.flatnonzero(m1t).tolist():
                b1t_by_d[d].append(w)
                b1t_w_by_d[d].append(cnt)

    valid_ds = [d for d in range(360) if d180_by_d[d] and b1t_by_d[d]]
    all_w = list(freq.keys())
    all_wt = [freq[w] for w in all_w]

    plant_pages = []
    for pg in zl_pages:
        new_paras = []
        for para in pg["paragraphs"]:
            d_p = rng.choice(valid_ds)
            p180, w180 = d180_by_d[d_p], d180_w_by_d[d_p]
            p1t, w1t = b1t_by_d[d_p], b1t_w_by_d[d_p]
            new_lns = []
            for ln in para:
                new_w = []
                for _ in range(len(ln)):
                    if rng.random() < 0.85:
                        if rng.random() < 0.50:
                            new_w.append(rng.choices(p180, weights=w180, k=1)[0])
                        else:
                            new_w.append(rng.choices(p1t, weights=w1t, k=1)[0])
                    else:
                        new_w.append(rng.choices(all_w, weights=all_wt, k=1)[0])
                new_lns.append(new_w)
            new_paras.append(new_lns)
        plant_pages.append({"name": pg["name"], "paragraphs": new_paras})
    return plant_pages, len(valid_ds)


def main():
    t0 = time.time()

    # Load pink v angles from box.wheel.angle_rings.load()
    rings_raw = angle.load()
    pink_cells = tuple(int(m[0]) for t, m in zip(rings_raw[2].texts, rings_raw[2].middles) if t == "v")
    assert pink_cells == (3297, 651, 1550, 2355)
    pink_deg = tuple(c / 10.0 for c in pink_cells)
    pink_phis = tuple(sorted({round((b - a) % 360.0, 2) for a in pink_deg for b in pink_deg if a != b}))
    print(f"Pink-v non-zero pairwise angular offsets ({len(pink_phis)}): {pink_phis}", flush=True)

    # 1. Built-in sanity check: I290 + fast rasterizer equivalence with thread.holds_at
    for w_chk in ("qokeeody", "qokeody"):
        variants = envelope.decompose_spellings((w_chk,), rings=thread.RINGS)
        comps = [
            c
            for v in variants
            for c in thread.compositions(
                v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=("12|34",), same=thread.CLEAN
            )
        ]
        turns = thread.one_thread_turns(comps, grouping="12|34", cuts=thread.PROTOTYPE_CUTS)
        m_fast = rasterize_arcs_fast(turns)
        m_ref = np.array([1 if thread.holds_at(turns, float(d)) else 0 for d in range(360)], dtype=np.uint8)
        assert np.array_equal(m_fast, m_ref), f"Rasterizer mismatch on {w_chk}"
        assert m_fast[330] == 1, f"I290 check failed at -30 deg on {w_chk}"
    print("[Sanity I290 & Rasterizer] qokeeody & qokeody active at delta=-30 deg, fast rasterizer 100% exact.", flush=True)

    # Load Currier B pages
    zl_pages = load_currier_b_pages("zl")
    it_pages = load_currier_b_pages("it")
    zl_words = {w for pg in zl_pages for para in pg["paragraphs"] for ln in para for w in ln}
    it_words = {w for pg in it_pages for para in pg["paragraphs"] for ln in para for w in ln}
    all_words = sorted(zl_words | it_words)

    all_subs = set(all_words)
    for w in all_words:
        units = UNIT_RE.findall(w)
        if len(units) >= 2:
            for k in range(1, len(units)):
                all_subs.add("".join(units[:k]))
                all_subs.add("".join(units[k:]))
    sub_list = sorted(all_subs)
    print(f"Loaded B: ZL words={len(zl_words)}, IT words={len(it_words)}, unique substrings={len(sub_list)}", flush=True)

    t1 = time.time()
    ctx = mp.get_context("fork")
    chunk_sz = max(1, (len(sub_list) + N_WORKERS * 4 - 1) // (N_WORKERS * 4))
    chunks = [sub_list[i : i + chunk_sz] for i in range(0, len(sub_list), chunk_sz)]
    dp_cache = {}
    t1_cache = {}
    with ctx.Pool(N_WORKERS) as pool:
        for batch in pool.map(_worker_sub_batch, chunks):
            for s, dp, m1 in batch:
                dp_cache[s] = dp
                t1_cache[s] = m1
    print(f"Precomputed {len(dp_cache)} substring disc_pairs in {time.time()-t1:.1f}s.", flush=True)

    # 2. Built-in sanity check: phi=0 deg interval combination vs 1-thread & GENERAL_2POS on 200 words
    chk_words = all_words[:200]
    strict_tighter = 0
    for w in chk_words:
        m_phi0 = fixed_phi_mask_for_word(w, dp_cache, (0.0,))
        # Every turn in m_phi0 must also be in unconstrained GENERAL_2POS (which drops theta_1==theta_2)
        units = UNIT_RE.findall(w)
        m_gen = np.zeros(360, dtype=np.uint8)
        for k in range(1, len(units)):
            m_gen |= (t1_cache["".join(units[:k])] & t1_cache["".join(units[k:])])
        assert np.all(m_phi0 <= m_gen), f"Algebra bug: phi=0 exceeds GENERAL_2POS on {w}"
        if int(m_phi0.sum()) < int(m_gen.sum()):
            strict_tighter += 1
    print(
        f"[Sanity Fixed-Angle Algebra] phi=0 subset of GENERAL_2POS on 200/200 words "
        f"(strictly tighter on {strict_tighter}/200 words).",
        flush=True,
    )

    # Compute the 5 profiles across all_words in parallel
    t2 = time.time()
    global _G_DP, _G_T1, _G_PINK_PHIS
    _G_DP = dp_cache
    _G_T1 = t1_cache
    _G_PINK_PHIS = pink_phis
    w_chunk_sz = max(1, (len(all_words) + N_WORKERS * 4 - 1) // (N_WORKERS * 4))
    w_chunks = [all_words[i : i + w_chunk_sz] for i in range(0, len(all_words), w_chunk_sz)]
    pnames_all = ("BASELINE_1T", "DIAMETER_180", "DIAMETER_0_180", "CROSS_90", "PINK_CROSS")
    profiles = {k: {} for k in pnames_all}
    with ctx.Pool(N_WORKERS) as pool:
        for batch in pool.map(_worker_word_profiles, w_chunks):
            for w, m1, m180, m0180, mc90, mpk in batch:
                profiles["BASELINE_1T"][w] = m1
                profiles["DIAMETER_180"][w] = m180
                profiles["DIAMETER_0_180"][w] = m0180
                profiles["CROSS_90"][w] = mc90
                profiles["PINK_CROSS"][w] = mpk
    print(f"Computed 5 fixed-angle profiles for {len(all_words)} words in {time.time()-t2:.1f}s.", flush=True)

    # === PART A: Profile Shares ===
    print("\n=== PART A: FIXED-ANGLE TWO-POSITION PROFILE SHARES (box.wheel.thread 12|34) ===", flush=True)
    prof_rows = []
    for cname, pages in (("ZL_B", zl_pages), ("IT_B", it_pages)):
        for pname in pnames_all:
            st = summarize_profile_shares(pages, profiles[pname])
            print(
                f"  {cname:4s} {pname:14s} | tot={st['n_tot']:5d} | "
                f"zero={st['pct_zero']:5.2f}% | info(1-359)={st['pct_info']:5.2f}% (n={st['n_info']:5d}, mean_w={st['mean_width_deg']:5.1f} deg) | "
                f"joker(360)={st['pct_joker']:5.2f}%",
                flush=True,
            )
            prof_rows.append({"corpus": cname, "profile": pname, **{k: (f"{v:.2f}" if isinstance(v, float) else v) for k, v in st.items()}})

    with open(os.path.join(OUT_DIR, "fixed_angle_profiles.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(prof_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(prof_rows)

    # === PART B & C: Out-of-Sample Paragraph Coherence, Symmetric PARA_SHUF_SYM & Planted Control ===
    plant_pages, n_valid_ds = build_planted_diameter_pages(zl_pages, profiles)
    print(f"\n[Plant Setup] PLANT_DIAMETER_PARA: valid_deltas={n_valid_ds}/360, 85% wheel (50% DIAMETER_180 + 50% BASELINE_1T) / 15% OOV.", flush=True)

    print(f"\n=== PART B & C: PARAGRAPH COHERENCE & CARRY ({N_NULL}x ARC_SHIFT, LINE_DEAL, PARA_SHUF_SYM) ===", flush=True)
    carry_rows = []
    for cname, pages in (("ZL_B", zl_pages), ("IT_B", it_pages), ("PLANT_DIAMETER_PARA", plant_pages)):
        for pname in pnames_all:
            t_ev = time.time()
            m_mat, s_pages = index_pages_for_fast_eval(pages, profiles[pname])
            real_r = eval_metrics_fast(m_mat, s_pages, do_para_shuf=True, seed_key=f"{cname}_{pname}")
            arc_r, deal_r = run_nulls_for_indexed(m_mat, s_pages, f"{cname}_{pname}")

            def cmp(key, nulls):
                vals = [x[key] for x in nulls]
                return float(np.mean(vals)), sum(1 for v in vals if real_r[key] > v)

            pb_am, pb_ag = cmp("para_best", arc_r)
            pb_dm, pb_dg = cmp("para_best", deal_r)
            cd_am, cd_ag = cmp("para_carry_diff", arc_r)
            cd_dm, cd_dg = cmp("para_carry_diff", deal_r)
            ad_am, ad_ag = cmp("adj_carry_diff", arc_r)
            ad_dm, ad_dg = cmp("adj_carry_diff", deal_r)
            lb_am, lb_ag = cmp("line_best", arc_r)
            lb_dm, lb_dg = cmp("line_best", deal_r)

            print(
                f"  {cname:19s} {pname:14s} ({time.time()-t_ev:4.1f}s) | "
                f"para_best={100*real_r['para_best']:5.2f}% (A:{pb_ag:3d} D:{pb_dg:3d}) | "
                f"carry_diff={100*real_r['para_carry_diff']:5.2f}% (n={real_r['n_carry_diff_tok']:4d}, "
                f"A:{cd_ag:3d}[{100*cd_am:5.2f}] D:{cd_dg:3d}[{100*cd_dm:5.2f}] "
                f"PS_SYM:{real_r['ps_sym_gt']:3d}[{100*real_r['ps_sym_mean']:5.2f}] PS_STD:{real_r['ps_std_gt']:3d}[{100*real_r['ps_std_mean']:5.2f}]) | "
                f"adj_diff={100*real_r['adj_carry_diff']:5.2f}% (A:{ad_ag:3d} D:{ad_dg:3d})",
                flush=True,
            )

            carry_rows.append(
                {
                    "corpus": cname,
                    "profile": pname,
                    "n_para_tok": real_r["n_para_tok"],
                    "n_carry_diff_tok": real_r["n_carry_diff_tok"],
                    "line_best_pct": f"{100*real_r['line_best']:.2f}",
                    "line_gt_arc": f"{lb_ag}/100",
                    "line_gt_deal": f"{lb_dg}/100",
                    "para_best_pct": f"{100*real_r['para_best']:.2f}",
                    "para_arc_mean": f"{100*pb_am:.2f}",
                    "para_gt_arc": f"{pb_ag}/100",
                    "para_deal_mean": f"{100*pb_dm:.2f}",
                    "para_gt_deal": f"{pb_dg}/100",
                    "carry_diff_pct": f"{100*real_r['para_carry_diff']:.2f}",
                    "carry_diff_arc_mean": f"{100*cd_am:.2f}",
                    "carry_diff_gt_arc": f"{cd_ag}/100",
                    "carry_diff_deal_mean": f"{100*cd_dm:.2f}",
                    "carry_diff_gt_deal": f"{cd_dg}/100",
                    "carry_diff_ps_sym_mean": f"{100*real_r['ps_sym_mean']:.2f}",
                    "carry_diff_gt_ps_sym": f"{real_r['ps_sym_gt']}/100",
                    "carry_diff_ps_std_mean": f"{100*real_r['ps_std_mean']:.2f}",
                    "carry_diff_gt_ps_std": f"{real_r['ps_std_gt']}/100",
                    "adj_diff_pct": f"{100*real_r['adj_carry_diff']:.2f}",
                    "adj_diff_arc_mean": f"{100*ad_am:.2f}",
                    "adj_diff_gt_arc": f"{ad_ag}/100",
                    "adj_diff_deal_mean": f"{100*ad_dm:.2f}",
                    "adj_diff_gt_deal": f"{ad_dg}/100",
                }
            )

    with open(os.path.join(OUT_DIR, "fixed_angle_carry.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(carry_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(carry_rows)

    print(f"\nDone in {time.time()-t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
