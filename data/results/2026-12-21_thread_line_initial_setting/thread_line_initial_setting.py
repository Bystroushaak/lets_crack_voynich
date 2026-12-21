"""
Line-initial and paragraph-initial word/sign as 12|34 thread turn setting
vs. atypical-target artifact directly on box.wheel.thread (I631).

Follows pre-registered plan.md (commit 90a39d40) with zero parameter deviations.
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
N_NULL = 100
N_WORKERS = 6
UNIT_RE = re.compile(r"c[ktpf]h|ch|sh|.")
GRID_D = np.arange(360, dtype=np.float64)
ARANGE_360 = np.arange(360, dtype=np.int32)


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def first_unit(w):
    m = UNIT_RE.match(w)
    return m.group(0) if m else ""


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
    return [(w, t1_c[w], fixed_phi_mask_for_word(w, dp_c, (180.0,))) for w in words]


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
    w2id = {}
    rows = []
    for w, m in mask_map.items():
        s = int(m.sum())
        if 1 <= s <= 359:
            w2id[w] = len(rows)
            rows.append(m)
    m_arr = np.stack(rows, axis=0).astype(np.uint8)
    return w2id, m_arr


def arc_shift_m(m_arr, rng):
    v = m_arr.shape[0]
    shifts = np.array([rng.randrange(360) for _ in range(v)], dtype=np.int32)
    m2 = np.hstack([m_arr, m_arr])
    return m2[np.arange(v)[:, None], shifts[:, None] + ARANGE_360[None, :]]


def summarize_positional_profiles(corpus_name, profile_name, pages, mask_map):
    buckets = defaultdict(list)
    for pg in pages:
        for para in pg["paragraphs"]:
            for l_idx, ln in enumerate(para):
                n = len(ln)
                for j, w in enumerate(ln):
                    if j == 0:
                        pos = "para_first" if l_idx == 0 else "line_first"
                    elif j == n - 1:
                        pos = "line_last"
                    else:
                        pos = "interior"
                    buckets[pos].append(w)
    rows = []
    for pos in ("para_first", "line_first", "interior", "line_last"):
        ws = buckets[pos]
        n_tot = len(ws)
        n_z = n_i = n_j = 0
        w_sum = 0
        for w in ws:
            s = int(mask_map[w].sum())
            if s == 0:
                n_z += 1
            elif s == 360:
                n_j += 1
            else:
                n_i += 1
                w_sum += s
        rows.append(
            {
                "corpus": corpus_name,
                "profile": profile_name,
                "position": pos,
                "n_tot": n_tot,
                "pct_zero": f"{100.0 * n_z / n_tot:.2f}",
                "pct_info": f"{100.0 * n_i / n_tot:.2f}",
                "mean_width_deg": f"{(w_sum / n_i) if n_i else 0.0:.2f}",
                "pct_joker": f"{100.0 * n_j / n_tot:.2f}",
            }
        )
    return rows


def score_parity_s0(lines, w2id, m_arr, even_to_odd=True):
    """
    Stationary S=0 tie-averaged line_carry_diff for EVEN_TO_ODD or ODD_TO_EVEN.
    """
    hits = 0.0
    n_b = 0
    for ln in lines:
        if len(ln) < 2:
            continue
        if even_to_odd:
            a_raw = ln[0::2]
            b_raw = ln[1::2]
        else:
            a_raw = ln[1::2]
            b_raw = ln[0::2]
        a_ids = [w2id[w] for w in a_raw if w in w2id]
        if not a_ids:
            continue
        a_set = set(a_ids)
        b_ids = [w2id[w] for w in b_raw if w in w2id and w2id[w] not in a_set]
        if not b_ids:
            continue
        sa = m_arr[a_ids].sum(axis=0, dtype=np.int16)
        sb = m_arr[b_ids].sum(axis=0, dtype=np.int16)
        mx = int(sa.max())
        ties = sa == mx
        hits += float(sb[ties].mean())
        n_b += len(b_ids)
    return (hits / n_b if n_b else 0.0), n_b


def eval_test1_parity(corpus_name, profile_name, pages, w2id, m_arr):
    full_lines = [ln for pg in pages for para in pg["paragraphs"] for ln in para if len(ln) >= 2]
    int_lines = [ln[1:-1] for pg in pages for para in pg["paragraphs"] for ln in para if len(ln) >= 4]
    configs = [
        ("EVEN_TO_ODD", full_lines, True),
        ("ODD_TO_EVEN", full_lines, False),
        ("INTERIOR_E2O", int_lines, True),
        ("INTERIOR_O2E", int_lines, False),
    ]
    rows = []
    for mode, lines, e2o in configs:
        obs, n_b = score_parity_s0(lines, w2id, m_arr, even_to_odd=e2o)
        rng = random.Random(det_seed("T1", corpus_name, profile_name, mode))
        nulls = []
        for _ in range(N_NULL):
            sh_lines = []
            for ln in lines:
                cp = list(ln)
                rng.shuffle(cp)
                sh_lines.append(cp)
            r, _ = score_parity_s0(sh_lines, w2id, m_arr, even_to_odd=e2o)
            nulls.append(r)
        gt = sum(1 for x in nulls if obs > x)
        mn = float(np.mean(nulls))
        print(
            f"  T1 {corpus_name:18s} {profile_name:12s} {mode:12s} | "
            f"obs={100*obs:5.2f}% vs wshuf={100*mn:5.2f}% (diff={100*(obs-mn):+5.2f}pp, {gt:3d}/100, n={n_b})",
            flush=True,
        )
        rows.append(
            {
                "corpus": corpus_name,
                "profile": profile_name,
                "mode": mode,
                "n_b": n_b,
                "obs_pct": f"{100*obs:.2f}",
                "wshuf_mean_pct": f"{100*mn:.2f}",
                "diff_pp": f"{100*(obs-mn):+.2f}",
                "gt_wshuf": f"{gt}/{N_NULL}",
            }
        )
    return rows


def score_w0_to_rest_pairs(pairs, m_arr):
    """
    Given list of (w0_id, rest_ids) where w0_id is informative and rest_ids exclude w0_id,
    compute token-weighted mean_{d in M(w0)} hit(w_rest, d).
    """
    widths = m_arr.sum(axis=1, dtype=np.float64)
    hits = 0.0
    n_tok = 0
    for w0, rest in pairs:
        if not rest:
            continue
        m0 = m_arr[w0]
        w0_len = widths[w0]
        # Sum of overlaps across rest tokens
        ov = (m_arr[rest] & m0).sum()
        hits += float(ov) / w0_len
        n_tok += len(rest)
    return (hits / n_tok if n_tok else 0.0), n_tok


def eval_test2_w0(corpus_name, profile_name, pages, w2id, m_arr):
    rows = []

    # 2A: Line w0 -> rest (lines with len >= 2)
    page_lines_ids = []
    real_pairs = []
    for pg in pages:
        p_lns = []
        for para in pg["paragraphs"]:
            for ln in para:
                if len(ln) < 2:
                    continue
                w0_id = w2id.get(ln[0])
                rest_raw = [w2id[w] for w in ln[1:] if w in w2id]
                p_lns.append((w0_id, rest_raw))
                if w0_id is not None:
                    r_diff = [x for x in rest_raw if x != w0_id]
                    if r_diff:
                        real_pairs.append((w0_id, r_diff))
        if p_lns:
            page_lines_ids.append(p_lns)

    obs_l, n_l = score_w0_to_rest_pairs(real_pairs, m_arr)
    rng_sh = random.Random(det_seed("T2_LINE_SH", corpus_name, profile_name))
    sh_vals = []
    for _ in range(N_NULL):
        sh_pairs = []
        for p_lns in page_lines_ids:
            w0s = [x[0] for x in p_lns]
            rng_sh.shuffle(w0s)
            for w0_p, (_, rest_raw) in zip(w0s, p_lns):
                if w0_p is not None:
                    r_diff = [x for x in rest_raw if x != w0_p]
                    if r_diff:
                        sh_pairs.append((w0_p, r_diff))
        sh_vals.append(score_w0_to_rest_pairs(sh_pairs, m_arr)[0])

    rng_arc = random.Random(det_seed("T2_LINE_ARC", corpus_name, profile_name))
    arc_vals = [score_w0_to_rest_pairs(real_pairs, arc_shift_m(m_arr, rng_arc))[0] for _ in range(N_NULL)]
    gt_sh = sum(1 for x in sh_vals if obs_l > x)
    gt_arc = sum(1 for x in arc_vals if obs_l > x)
    print(
        f"  T2_LINE_W0 {corpus_name:15s} {profile_name:12s} | "
        f"obs={100*obs_l:5.2f}% (n={n_l}) | SHUF_PG:{gt_sh:3d}[{100*np.mean(sh_vals):5.2f}] ARC:{gt_arc:3d}[{100*np.mean(arc_vals):5.2f}]",
        flush=True,
    )
    rows.append(
        {
            "test": "T2_LINE_W0",
            "corpus": corpus_name,
            "profile": profile_name,
            "n_eval": n_l,
            "obs_pct": f"{100*obs_l:.2f}",
            "null1_name": "LINE_W0_SHUF_PAGE",
            "null1_mean_pct": f"{100*np.mean(sh_vals):.2f}",
            "gt_null1": f"{gt_sh}/{N_NULL}",
            "null2_name": "ARC_SHIFT",
            "null2_mean_pct": f"{100*np.mean(arc_vals):.2f}",
            "gt_null2": f"{gt_arc}/{N_NULL}",
            "extra_metric": "",
        }
    )

    # 2B: Matched same-word interior control (w at j=0 vs same w at interior 1 <= j <= len-2)
    widths = m_arr.sum(axis=1, dtype=np.float64)
    occ_j0 = defaultdict(list)
    occ_int = defaultdict(list)
    for pg in pages:
        for para in pg["paragraphs"]:
            for ln in para:
                n = len(ln)
                if n < 3:
                    continue
                ids = [w2id.get(w) for w in ln]
                for j, wid in enumerate(ids):
                    if wid is None:
                        continue
                    if j == n - 1:
                        continue
                    others = [ids[k] for k in range(n) if k != j and ids[k] is not None and ids[k] != wid]
                    if not others:
                        continue
                    sc = float((m_arr[others] & m_arr[wid]).sum()) / (widths[wid] * len(others))
                    if j == 0:
                        occ_j0[wid].append(sc)
                    else:
                        occ_int[wid].append(sc)

    shared = sorted(set(occ_j0.keys()) & set(occ_int.keys()))
    def calc_matched_diff(j0_d, int_d):
        num = 0.0
        den = 0.0
        for wid in shared:
            wgt = min(len(j0_d[wid]), len(int_d[wid]))
            num += wgt * (float(np.mean(j0_d[wid])) - float(np.mean(int_d[wid])))
            den += wgt
        return (num / den if den else 0.0), int(den)

    obs_diff, w_sum = calc_matched_diff(occ_j0, occ_int)
    mean_j0 = float(np.average([np.mean(occ_j0[w]) for w in shared], weights=[min(len(occ_j0[w]), len(occ_int[w])) for w in shared])) if shared else 0.0
    mean_int = float(np.average([np.mean(occ_int[w]) for w in shared], weights=[min(len(occ_j0[w]), len(occ_int[w])) for w in shared])) if shared else 0.0

    rng_p = random.Random(det_seed("T2_MATCHED", corpus_name, profile_name))
    perm_diffs = []
    for _ in range(N_NULL):
        num = 0.0
        den = 0.0
        for wid in shared:
            n0 = len(occ_j0[wid])
            ni = len(occ_int[wid])
            comb = occ_j0[wid] + occ_int[wid]
            rng_p.shuffle(comb)
            wgt = min(n0, ni)
            num += wgt * (float(np.mean(comb[:n0])) - float(np.mean(comb[n0:])))
            den += wgt
        perm_diffs.append(num / den if den else 0.0)
    gt_p = sum(1 for x in perm_diffs if obs_diff > x)
    print(
        f"  T2_MATCHED {corpus_name:15s} {profile_name:12s} | "
        f"j0={100*mean_j0:5.2f}% vs int={100*mean_int:5.2f}% (diff={100*obs_diff:+5.2f}pp, {gt_p:3d}/100, types={len(shared)}, w={w_sum})",
        flush=True,
    )
    rows.append(
        {
            "test": "T2_MATCHED_INT",
            "corpus": corpus_name,
            "profile": profile_name,
            "n_eval": w_sum,
            "obs_pct": f"{100*obs_diff:+.2f}",
            "null1_name": "TYPE_POS_PERM",
            "null1_mean_pct": f"{100*np.mean(perm_diffs):+.2f}",
            "gt_null1": f"{gt_p}/{N_NULL}",
            "null2_name": "N_SHARED_TYPES",
            "null2_mean_pct": str(len(shared)),
            "gt_null2": f"j0={100*mean_j0:.2f}/int={100*mean_int:.2f}",
            "extra_metric": "",
        }
    )

    # 2C: Paragraph w0 -> rest (lines l >= 1, excluding line 0 for I255)
    para_items = []
    real_p_pairs = []
    for pg in pages:
        for para in pg["paragraphs"]:
            if len(para) < 2:
                continue
            w0_id = w2id.get(para[0][0])
            rest_raw = [w2id[w] for ln in para[1:] for w in ln if w in w2id]
            para_items.append((w0_id, rest_raw))
            if w0_id is not None:
                r_diff = [x for x in rest_raw if x != w0_id]
                if r_diff:
                    real_p_pairs.append((w0_id, r_diff))

    obs_p, n_p = score_w0_to_rest_pairs(real_p_pairs, m_arr)
    rng_psh = random.Random(det_seed("T2_PARA_SH", corpus_name, profile_name))
    psh_vals = []
    w0_list = [x[0] for x in para_items]
    for _ in range(N_NULL):
        w0_perm = list(w0_list)
        rng_psh.shuffle(w0_perm)
        sh_p = []
        for w0_p, (_, rest_raw) in zip(w0_perm, para_items):
            if w0_p is not None:
                r_diff = [x for x in rest_raw if x != w0_p]
                if r_diff:
                    sh_p.append((w0_p, r_diff))
        psh_vals.append(score_w0_to_rest_pairs(sh_p, m_arr)[0])
    rng_parc = random.Random(det_seed("T2_PARA_ARC", corpus_name, profile_name))
    parc_vals = [score_w0_to_rest_pairs(real_p_pairs, arc_shift_m(m_arr, rng_parc))[0] for _ in range(N_NULL)]
    gt_psh = sum(1 for x in psh_vals if obs_p > x)
    gt_parc = sum(1 for x in parc_vals if obs_p > x)
    print(
        f"  T2_PARA_W0 {corpus_name:15s} {profile_name:12s} | "
        f"obs={100*obs_p:5.2f}% (n={n_p}) | SHUF_P:{gt_psh:3d}[{100*np.mean(psh_vals):5.2f}] ARC:{gt_parc:3d}[{100*np.mean(parc_vals):5.2f}]",
        flush=True,
    )
    rows.append(
        {
            "test": "T2_PARA_W0",
            "corpus": corpus_name,
            "profile": profile_name,
            "n_eval": n_p,
            "obs_pct": f"{100*obs_p:.2f}",
            "null1_name": "PARA_W0_SHUF",
            "null1_mean_pct": f"{100*np.mean(psh_vals):.2f}",
            "gt_null1": f"{gt_psh}/{N_NULL}",
            "null2_name": "ARC_SHIFT",
            "null2_mean_pct": f"{100*np.mean(parc_vals):.2f}",
            "gt_null2": f"{gt_parc}/{N_NULL}",
            "extra_metric": "",
        }
    )

    return rows


def fit_and_eval_c0_key(odd_units, even_units, m_arr, min_count):
    """
    units: list of (c0, rest_wids).
    Fit tie-averaged argmax delta*(c0) on odd_units for c0 with >= min_count occurrences;
    evaluate on even_units whose c0 was trained, plus compare against global delta*.
    """
    cnt_odd = Counter(c0 for c0, rest in odd_units if rest)
    trained_c0s = {c0 for c0, cnt in cnt_odd.items() if cnt >= min_count}
    sums_by_c0 = defaultdict(lambda: np.zeros(360, dtype=np.int32))
    global_sum = np.zeros(360, dtype=np.int32)
    for c0, rest in odd_units:
        if not rest:
            continue
        s = m_arr[rest].sum(axis=0, dtype=np.int32)
        global_sum += s
        if c0 in trained_c0s:
            sums_by_c0[c0] += s

    ties_by_c0 = {}
    for c0, s in sums_by_c0.items():
        ties_by_c0[c0] = s == s.max()
    global_ties = global_sum == global_sum.max()

    hits_c0 = 0.0
    hits_glob = 0.0
    n_tok = 0
    for c0, rest in even_units:
        if c0 not in ties_by_c0 or not rest:
            continue
        s_ev = m_arr[rest].sum(axis=0, dtype=np.int32)
        hits_c0 += float(s_ev[ties_by_c0[c0]].mean())
        hits_glob += float(s_ev[global_ties].mean())
        n_tok += len(rest)

    r_c0 = hits_c0 / n_tok if n_tok else 0.0
    r_glob = hits_glob / n_tok if n_tok else 0.0
    return r_c0, r_c0 - r_glob, n_tok, len(trained_c0s)


def eval_test3_c0(corpus_name, profile_name, pages, w2id, m_arr, level="line"):
    odd_pages = [pg for i, pg in enumerate(pages) if i % 2 == 0]
    even_pages = [pg for i, pg in enumerate(pages) if i % 2 == 1]

    if level == "line":
        min_cnt = 10
        def extract_by_page(pgs):
            out = []
            for pg in pgs:
                lns = []
                for para in pg["paragraphs"]:
                    for ln in para:
                        if len(ln) < 2:
                            continue
                        c0 = first_unit(ln[0])
                        rest = [w2id[w] for w in ln[1:] if w in w2id]
                        lns.append((c0, rest))
                if lns:
                    out.append(lns)
            return out
        odd_pg_u = extract_by_page(odd_pages)
        even_pg_u = extract_by_page(even_pages)
        odd_u = [u for p in odd_pg_u for u in p]
        even_u = [u for p in even_pg_u for u in p]
        tag = "T3_LINE_C0"
        sh_name = "SIGN_SHUF_PAGE"
    else:
        min_cnt = 5
        def extract_paras(pgs):
            out = []
            for pg in pgs:
                for para in pg["paragraphs"]:
                    if len(para) < 2:
                        continue
                    c0 = first_unit(para[0][0])
                    rest = [w2id[w] for ln in para[1:] for w in ln if w in w2id]
                    out.append((c0, rest))
            return out
        odd_u = extract_paras(odd_pages)
        even_u = extract_paras(even_pages)
        odd_pg_u = [odd_u]
        even_pg_u = [even_u]
        tag = "T3_PARA_C0"
        sh_name = "SIGN_SHUF_SPLIT"

    obs_r, obs_gain, n_tok, n_c0 = fit_and_eval_c0_key(odd_u, even_u, m_arr, min_cnt)

    rng_sh = random.Random(det_seed(tag, "SH", corpus_name, profile_name))
    sh_vals = []
    for _ in range(N_NULL):
        o_sh = []
        for grp in odd_pg_u:
            c0s = [x[0] for x in grp]
            rng_sh.shuffle(c0s)
            o_sh.extend([(c, x[1]) for c, x in zip(c0s, grp)])
        e_sh = []
        for grp in even_pg_u:
            c0s = [x[0] for x in grp]
            rng_sh.shuffle(c0s)
            e_sh.extend([(c, x[1]) for c, x in zip(c0s, grp)])
        sh_vals.append(fit_and_eval_c0_key(o_sh, e_sh, m_arr, min_cnt)[0])

    rng_arc = random.Random(det_seed(tag, "ARC", corpus_name, profile_name))
    arc_vals = [fit_and_eval_c0_key(odd_u, even_u, arc_shift_m(m_arr, rng_arc), min_cnt)[0] for _ in range(N_NULL)]

    gt_sh = sum(1 for x in sh_vals if obs_r > x)
    gt_arc = sum(1 for x in arc_vals if obs_r > x)
    print(
        f"  {tag:10s} {corpus_name:15s} {profile_name:12s} | "
        f"obs={100*obs_r:5.2f}% (gain={100*obs_gain:+5.2f}pp, n={n_tok}, c0s={n_c0}) | "
        f"SHUF:{gt_sh:3d}[{100*np.mean(sh_vals):5.2f}] ARC:{gt_arc:3d}[{100*np.mean(arc_vals):5.2f}]",
        flush=True,
    )
    return {
        "test": tag,
        "corpus": corpus_name,
        "profile": profile_name,
        "n_eval": n_tok,
        "obs_pct": f"{100*obs_r:.2f}",
        "null1_name": sh_name,
        "null1_mean_pct": f"{100*np.mean(sh_vals):.2f}",
        "gt_null1": f"{gt_sh}/{N_NULL}",
        "null2_name": "ARC_SHIFT",
        "null2_mean_pct": f"{100*np.mean(arc_vals):.2f}",
        "gt_null2": f"{gt_arc}/{N_NULL}",
        "extra_metric": f"gain={100*obs_gain:+.2f}pp;c0s={n_c0}",
    }


def build_plants(zl_pages, prof_masks):
    freq_all = Counter(w for pg in zl_pages for para in pg["paragraphs"] for ln in para for w in ln)
    freq_j0 = Counter(ln[0] for pg in zl_pages for para in pg["paragraphs"] for ln in para)
    freq_rest = Counter(w for pg in zl_pages for para in pg["paragraphs"] for ln in para for w in ln[1:])

    m_b1 = prof_masks["BASELINE_1T"]
    m_d180 = prof_masks["DIAMETER_180"]
    b1_d = [[] for _ in range(360)]
    b1_w = [[] for _ in range(360)]
    d180_d = [[] for _ in range(360)]
    d180_w = [[] for _ in range(360)]
    oov_w, oov_wt = [], []
    for w, c in freq_all.items():
        s1 = int(m_b1[w].sum())
        s2 = int(m_d180[w].sum())
        if s1 == 0 and s2 == 0:
            oov_w.append(w)
            oov_wt.append(c)
        if 1 <= s1 <= 359:
            for d in np.flatnonzero(m_b1[w]):
                b1_d[d].append(w)
                b1_w[d].append(c)
        if 1 <= s2 <= 359:
            for d in np.flatnonzero(m_d180[w]):
                d180_d[d].append(w)
                d180_w[d].append(c)

    def draw_active(rng, d, oov_rate=0.15):
        if rng.random() < oov_rate:
            return rng.choices(oov_w, weights=oov_wt, k=1)[0]
        if rng.random() < 0.50:
            return rng.choices(b1_d[d], weights=b1_w[d], k=1)[0]
        return rng.choices(d180_d[d], weights=d180_w[d], k=1)[0]

    # 1. PLANT_ATYPICAL_J0 (mechanistic Reading 1 control: no shared delta, real positional marginals)
    j0_ws, j0_wt = list(freq_j0.keys()), list(freq_j0.values())
    rs_ws, rs_wt = list(freq_rest.keys()), list(freq_rest.values())
    rng1 = random.Random(det_seed("PLANT_ATYPICAL_J0"))
    plant_atyp = []
    for pg in zl_pages:
        paras = []
        for para in pg["paragraphs"]:
            lns = []
            for ln in para:
                w0 = rng1.choices(j0_ws, weights=j0_wt, k=1)[0]
                rest = rng1.choices(rs_ws, weights=rs_wt, k=len(ln) - 1) if len(ln) > 1 else []
                lns.append([w0] + rest)
            paras.append(lns)
        plant_atyp.append({"name": pg["name"], "paragraphs": paras})

    # 2. PLANT_J0_SETTING (Reading 2 control: random delta_l per line, w0 100% active + rest 85% active)
    rng2 = random.Random(det_seed("PLANT_J0_SETTING"))
    plant_j0 = []
    for pg in zl_pages:
        paras = []
        for para in pg["paragraphs"]:
            lns = []
            for ln in para:
                d_l = rng2.randrange(360)
                w0 = draw_active(rng2, d_l, oov_rate=0.0)
                rest = [draw_active(rng2, d_l, oov_rate=0.15) for _ in range(len(ln) - 1)]
                lns.append([w0] + rest)
            paras.append(lns)
        plant_j0.append({"name": pg["name"], "paragraphs": paras})

    # 3. PLANT_C0_SETTING (line level & paragraph level: fixed delta_true(c0) per initial EVA unit)
    all_c0s = sorted({first_unit(ln[0]) for pg in zl_pages for para in pg["paragraphs"] for ln in para})
    rng3 = random.Random(det_seed("PLANT_C0_MAP"))
    c0_delta = {c: rng3.randrange(360) for c in all_c0s}

    rng3l = random.Random(det_seed("PLANT_C0_LINE"))
    plant_c0_line = []
    for pg in zl_pages:
        paras = []
        for para in pg["paragraphs"]:
            lns = []
            for ln in para:
                d_c = c0_delta[first_unit(ln[0])]
                rest = [draw_active(rng3l, d_c, oov_rate=0.15) for _ in range(len(ln) - 1)]
                lns.append([ln[0]] + rest)
            paras.append(lns)
        plant_c0_line.append({"name": pg["name"], "paragraphs": paras})

    rng3p = random.Random(det_seed("PLANT_C0_PARA"))
    plant_c0_para = []
    for pg in zl_pages:
        paras = []
        for para in pg["paragraphs"]:
            d_c = c0_delta[first_unit(para[0][0])]
            lns = [list(para[0])]
            for ln in para[1:]:
                lns.append([draw_active(rng3p, d_c, oov_rate=0.15) for _ in range(len(ln))])
            paras.append(lns)
        plant_c0_para.append({"name": pg["name"], "paragraphs": paras})

    return plant_atyp, plant_j0, plant_c0_line, plant_c0_para


def main():
    t0 = time.time()

    # Sanity 1: I290 exact check & fast rasterizer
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
        assert m_fast[330] == 1, f"{w_chk} not active at -30 deg"
    print("[Sanity 1 I290 & Rasterizer] qokeeody & qokeody active at delta=-30 deg, fast rasterizer 100% exact.", flush=True)

    zl_pages = load_currier_b_pages("zl")
    it_pages = load_currier_b_pages("it")
    all_words = sorted({w for pg in zl_pages + it_pages for para in pg["paragraphs"] for ln in para for w in ln})
    all_subs = set(all_words)
    for w in all_words:
        units = UNIT_RE.findall(w)
        for k in range(1, len(units)):
            all_subs.add("".join(units[:k]))
            all_subs.add("".join(units[k:]))
    all_subs = sorted(all_subs)

    ctx = mp.get_context("fork")
    t1 = time.time()
    chunks = [all_subs[i : i + 250] for i in range(0, len(all_subs), 250)]
    dp_cache, t1_cache = {}, {}
    with ctx.Pool(N_WORKERS) as pool:
        for res in pool.imap_unordered(_worker_sub_batch, chunks):
            for s, dp, m1 in res:
                dp_cache[s] = dp
                t1_cache[s] = m1

    global _G_DP, _G_T1
    _G_DP, _G_T1 = dp_cache, t1_cache
    w_chunks = [all_words[i : i + 200] for i in range(0, len(all_words), 200)]
    prof_masks = {"BASELINE_1T": {}, "DIAMETER_180": {}}
    with ctx.Pool(N_WORKERS) as pool:
        for res in pool.imap_unordered(_worker_word_profiles, w_chunks):
            for w, m1, m180 in res:
                prof_masks["BASELINE_1T"][w] = m1
                prof_masks["DIAMETER_180"][w] = m180
    print(f"Precomputed masks for {len(all_words)} words ({len(all_subs)} substrings) in {time.time() - t1:.1f}s.", flush=True)

    tables = {p: build_vocab_table(prof_masks[p]) for p in ("BASELINE_1T", "DIAMETER_180")}

    # Sanity 2: Parity symmetry on shuffled lines
    sample_lns = [ln for pg in zl_pages[:10] for para in pg["paragraphs"] for ln in para if len(ln) >= 2][:100]
    rng_s2 = random.Random(det_seed("SANITY2"))
    w2id_b1, marr_b1 = tables["BASELINE_1T"]
    e2o_sh, o2e_sh = [], []
    for _ in range(50):
        sh = [random.Random(rng_s2.randrange(1 << 30)).sample(ln, len(ln)) for ln in sample_lns]
        e2o_sh.append(score_parity_s0(sh, w2id_b1, marr_b1, True)[0])
        o2e_sh.append(score_parity_s0(sh, w2id_b1, marr_b1, False)[0])
    print(
        f"[Sanity 2 Parity Symmetry on 100 shuffled lines] E2O={100*np.mean(e2o_sh):.2f}% vs O2E={100*np.mean(o2e_sh):.2f}% (diff={100*(np.mean(e2o_sh)-np.mean(o2e_sh)):+.2f}pp).",
        flush=True,
    )

    plant_atyp, plant_j0, plant_c0_line, plant_c0_para = build_plants(zl_pages, prof_masks)

    # PART A: Positional Profile Shares
    print("\n=== PART A: POSITIONAL PROFILE SHARES (box.wheel.thread 12|34) ===", flush=True)
    pos_rows = []
    for cname, pgs in (("ZL_B", zl_pages), ("IT_B", it_pages)):
        for pname in ("BASELINE_1T", "DIAMETER_180"):
            rs = summarize_positional_profiles(cname, pname, pgs, prof_masks[pname])
            pos_rows.extend(rs)
            for r in rs:
                print(
                    f"  {cname:4s} {pname:12s} {r['position']:10s} | n={r['n_tot']:5d} | "
                    f"zero={r['pct_zero']:5s}% info={r['pct_info']:5s}% (w={r['mean_width_deg']:6s} deg) joker={r['pct_joker']:5s}%",
                    flush=True,
                )

    # TEST 1: Parity-Flip Separation (Reading 1 vs Reading 2)
    print("\n=== TEST 1: PARITY-FLIP SEPARATION AT S=0 (100x WLINE_SHUF) ===", flush=True)
    t1_rows = []
    for cname, pgs in (
        ("ZL_B", zl_pages),
        ("IT_B", it_pages),
        ("PLANT_ATYPICAL_J0", plant_atyp),
        ("PLANT_J0_SETTING", plant_j0),
    ):
        for pname in ("BASELINE_1T", "DIAMETER_180"):
            w2id, marr = tables[pname]
            t1_rows.extend(eval_test1_parity(cname, pname, pgs, w2id, marr))

    # TEST 2 & TEST 3: Initial Word & Initial Sign as Turn Key
    print("\n=== TEST 2: DIRECT w_0 -> REST & MATCHED SAME-WORD INTERIOR CONTROL ===", flush=True)
    t23_rows = []
    for cname, pgs in (
        ("ZL_B", zl_pages),
        ("IT_B", it_pages),
        ("PLANT_ATYPICAL_J0", plant_atyp),
        ("PLANT_J0_SETTING", plant_j0),
    ):
        for pname in ("BASELINE_1T", "DIAMETER_180"):
            w2id, marr = tables[pname]
            t23_rows.extend(eval_test2_w0(cname, pname, pgs, w2id, marr))

    print("\n=== TEST 3: FIRST EVA UNIT c_0 -> delta*(c_0) (odd -> even, 100x nulls) ===", flush=True)
    for cname, pgs in (("ZL_B", zl_pages), ("IT_B", it_pages), ("PLANT_C0_LINE", plant_c0_line)):
        for pname in ("BASELINE_1T", "DIAMETER_180"):
            w2id, marr = tables[pname]
            t23_rows.append(eval_test3_c0(cname, pname, pgs, w2id, marr, level="line"))
    for cname, pgs in (("ZL_B", zl_pages), ("IT_B", it_pages), ("PLANT_C0_PARA", plant_c0_para)):
        for pname in ("BASELINE_1T", "DIAMETER_180"):
            w2id, marr = tables[pname]
            t23_rows.append(eval_test3_c0(cname, pname, pgs, w2id, marr, level="para"))

    with open(os.path.join(OUT_DIR, "positional_profiles.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(pos_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(pos_rows)

    with open(os.path.join(OUT_DIR, "parity_flip_results.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(t1_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(t1_rows)

    with open(os.path.join(OUT_DIR, "initial_word_and_sign_results.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(t23_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(t23_rows)

    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
