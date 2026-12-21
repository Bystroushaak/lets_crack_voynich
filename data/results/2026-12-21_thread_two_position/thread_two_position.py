"""
Two-position thread words (12|34, qo/qok anchor + general two-position profile)
directly on box.wheel.thread (closing the open limit of I296) (I628).

Follows pre-registered plan.md (commit 4a53953e) with zero parameter deviations.
Calls box.wheel.thread and box.wheel.envelope directly.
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
from box.wheel import envelope
from box.wheel import thread

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261221
N_NULL = 100
N_WORKERS = 6
UNIT_RE = re.compile(r"c[ktpf]h|ch|sh|.")
GRID = np.arange(360, dtype=np.float64)


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def rasterize_turns(turns):
    """Convert box.wheel.thread.one_thread_turns output into bool[360] mask for delta in 0..359."""
    if turns is True:
        return np.ones(360, dtype=np.uint8)
    if not turns:
        return np.zeros(360, dtype=np.uint8)
    m = np.zeros(360, dtype=np.uint8)
    for d in range(360):
        # thread.holds_at uses signed angles; delta and delta-360 are equivalent mod 360
        if thread.holds_at(turns, float(d)):
            m[d] = 1
    return m


def compute_1t_mask_str(s):
    variants = envelope.decompose_spellings((s,), rings=thread.RINGS)
    comps = [
        c
        for v in variants
        for c in thread.compositions(
            v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=("12|34",), same=thread.CLEAN
        )
    ]
    turns = thread.one_thread_turns(comps, grouping="12|34", cuts=thread.PROTOTYPE_CUTS)
    return rasterize_turns(turns)


def _worker_1t_batch(strings):
    return [(s, compute_1t_mask_str(s)) for s in strings]


def load_currier_b_pages(tr_name):
    """
    Returns list of pages:
      {"name": folio, "paragraphs": list of list of list of str (written words)}
    Excludes f57v, f66r, and uncertain/empty words (matching I296/I620-I627).
    """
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


def build_profile_masks(all_words, t1_cache):
    """
    For every word w in all_words, build the 4 uint8[360] masks:
      - BASELINE_1T: T_1T(w)
      - QO_ONLY: for qo- words not already 1T-trivial (sum < 360), union of T_1T(w[2:]) and T_1T(w[3:]) (if qok-); else zeros
      - JOINT_QO_1T: T_1T(w) for non-qo; T_1T(w) | T_QO_strip(w) for qo-
      - GENERAL_2POS: union over all nonempty EVA-unit splits w=head+tail of T_1T(head) & T_1T(tail)
    """
    profiles = {k: {} for k in ("BASELINE_1T", "QO_ONLY", "JOINT_QO_1T", "GENERAL_2POS")}
    for w in all_words:
        m1 = t1_cache[w]
        profiles["BASELINE_1T"][w] = m1

        m_strip = np.zeros(360, dtype=np.uint8)
        if w.startswith("qo") and len(w) > 2:
            m_strip |= t1_cache[w[2:]]
            if w.startswith("qok") and len(w) > 3:
                m_strip |= t1_cache[w[3:]]
        if w.startswith("qo") and len(w) > 2 and int(m1.sum()) < 360:
            profiles["QO_ONLY"][w] = m_strip
        else:
            profiles["QO_ONLY"][w] = np.zeros(360, dtype=np.uint8)
        profiles["JOINT_QO_1T"][w] = m1 | m_strip

        units = UNIT_RE.findall(w)
        if len(units) >= 2:
            m2 = np.zeros(360, dtype=np.uint8)
            for k in range(1, len(units)):
                h = "".join(units[:k])
                t = "".join(units[k:])
                m2 |= (t1_cache[h] & t1_cache[t])
                if int(m2.sum()) == 360:
                    break
            profiles["GENERAL_2POS"][w] = m2
        else:
            profiles["GENERAL_2POS"][w] = np.zeros(360, dtype=np.uint8)
    return profiles


def summarize_profile_shares(pages, mask_map):
    n_tot = n_zero = n_info = n_joker = 0
    width_sum = 0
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
    mean_w = (width_sum / n_info) if n_info else 0.0
    return {
        "n_tot": n_tot,
        "n_zero": n_zero,
        "n_info": n_info,
        "n_joker": n_joker,
        "pct_zero": 100.0 * n_zero / n_tot,
        "pct_info": 100.0 * n_info / n_tot,
        "pct_joker": 100.0 * n_joker / n_tot,
        "mean_width_deg": mean_w,
    }


def index_pages_for_fast_eval(pages, mask_map):
    """
    Keep only strictly delta-informative tokens (1 <= sum(mask) <= 359) as integer IDs 0..n_info_types-1.
    Returns (mask_mat [n_types, 360] uint8, struct_pages) where each page has list of paragraphs,
    each paragraph has list of lines, each line is list of type_ids (int; -1 omitted or stored separately).
    Note: for LINE_DEAL we preserve exact line lengths of ALL tokens (using -1 for non-informative tokens)
    so shuffling words among lines of a page keeps exact line lengths identically to I296!
    """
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
    return mask_mat, struct_pages, t2i


def eval_metrics_fast(mask_mat, struct_pages, do_para_shuf=False, seed_key=""):
    """
    Compute all four pre-registered metrics on strictly delta-informative tokens:
      - line_best_cov: fraction of info tokens covered by best delta per line
      - para_best_cov: fraction of info tokens in >=2-line paras covered by best delta per para
      - para_carry_all: alternating split A -> split B coverage on >=2-line paras (all info tokens in B)
      - para_carry_diff: alternating split A -> split B coverage strictly on word types absent from split A
      - adj_carry_diff: adjacent line l -> l+1 within paras strictly on word types absent from line l
    Also returns para_shuf (100x) stats for para_carry_all and para_carry_diff if do_para_shuf=True.
    """
    line_hits = line_tot = 0
    para_hits = para_tot = 0
    carry_all_hits = carry_all_tot = 0
    carry_diff_hits = carry_diff_tot = 0
    adj_diff_hits = adj_diff_tot = 0

    # Store per-paragraph (delta_A, B_all_ids, B_diff_ids) for PARA_SHUF
    para_records = []

    for pg in struct_pages:
        for para in pg:
            # Line-level best coverage + per-line best delta for adj carry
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

            # Paragraph-level best coverage
            all_p_ids = [x for ids in line_info_lists for x in ids]
            if all_p_ids:
                prof_p = mask_mat[all_p_ids].sum(axis=0)
                para_hits += int(prof_p.max())
                para_tot += len(all_p_ids)

            # Adjacent-line diff_word carry within paragraph
            for li in range(len(para) - 1):
                d_prev = line_best_d[li]
                if d_prev < 0:
                    continue
                prev_set = set(line_info_lists[li])
                diff_ids = [x for x in line_info_lists[li + 1] if x not in prev_set]
                if diff_ids:
                    adj_diff_hits += int(mask_mat[diff_ids, d_prev].sum())
                    adj_diff_tot += len(diff_ids)

            # Alternating-line split A (0,2,4...) -> split B (1,3,5...)
            a_ids = [x for ids in line_info_lists[0::2] for x in ids]
            b_ids = [x for ids in line_info_lists[1::2] for x in ids]
            if not a_ids or not b_ids:
                continue
            d_a = int(np.argmax(mask_mat[a_ids].sum(axis=0)))
            a_set = set(a_ids)
            b_diff = [x for x in b_ids if x not in a_set]

            carry_all_hits += int(mask_mat[b_ids, d_a].sum())
            carry_all_tot += len(b_ids)
            if b_diff:
                carry_diff_hits += int(mask_mat[b_diff, d_a].sum())
                carry_diff_tot += len(b_diff)
            if do_para_shuf:
                para_records.append((d_a, b_ids, b_diff))

    res = {
        "line_best": line_hits / line_tot if line_tot else 0.0,
        "para_best": para_hits / para_tot if para_tot else 0.0,
        "para_carry_all": carry_all_hits / carry_all_tot if carry_all_tot else 0.0,
        "para_carry_diff": carry_diff_hits / carry_diff_tot if carry_diff_tot else 0.0,
        "adj_carry_diff": adj_diff_hits / adj_diff_tot if adj_diff_tot else 0.0,
        "n_line_tok": line_tot,
        "n_para_tok": para_tot,
        "n_carry_all_tok": carry_all_tot,
        "n_carry_diff_tok": carry_diff_tot,
        "n_adj_diff_tok": adj_diff_tot,
    }

    if do_para_shuf and para_records:
        rng = random.Random(det_seed("para_shuf", seed_key))
        deltas = [r[0] for r in para_records]
        sh_all = []
        sh_diff = []
        for _ in range(N_NULL):
            perm = list(deltas)
            rng.shuffle(perm)
            ha = hd = 0
            for d_p, (_, b_ids, b_diff) in zip(perm, para_records):
                ha += int(mask_mat[b_ids, d_p].sum())
                if b_diff:
                    hd += int(mask_mat[b_diff, d_p].sum())
            sh_all.append(ha / carry_all_tot if carry_all_tot else 0.0)
            sh_diff.append(hd / carry_diff_tot if carry_diff_tot else 0.0)
        res["ps_all_mean"] = float(np.mean(sh_all))
        res["ps_all_gt"] = sum(1 for v in sh_all if res["para_carry_all"] > v)
        res["ps_diff_mean"] = float(np.mean(sh_diff))
        res["ps_diff_gt"] = sum(1 for v in sh_diff if res["para_carry_diff"] > v)
    else:
        res["ps_all_mean"] = 0.0
        res["ps_all_gt"] = 0
        res["ps_diff_mean"] = 0.0
        res["ps_diff_gt"] = 0
    return res


def run_nulls_for_indexed(mask_mat, struct_pages, seed_tag):
    """
    Run 100x ARC_SHIFT (random shift per word type) and 100x LINE_DEAL (deal words among lines of same page).
    """
    n_t = mask_mat.shape[0]
    arc_res = []
    deal_res = []
    rng_a = random.Random(det_seed("arc_shift", seed_tag))
    rng_d = random.Random(det_seed("line_deal", seed_tag))

    cols = np.arange(360)[None, :]
    for _ in range(N_NULL):
        # ARC_SHIFT: circularly shift each row by uniform random shift in 0..359
        shifts = np.array([rng_a.randrange(360) for _ in range(n_t)], dtype=np.int32)[:, None]
        shifted_mat = mask_mat[np.arange(n_t)[:, None], (cols - shifts) % 360]
        arc_res.append(eval_metrics_fast(shifted_mat, struct_pages, do_para_shuf=False))

        # LINE_DEAL: shuffle all tokens within each page preserving exact paragraph & line lengths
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


def build_planted_two_pos_pages(zl_pages, profiles):
    """
    Calibrated positive control PLANT_TWO_POS_PARA on exact ZL_B folio/paragraph/line skeleton:
      - Each paragraph p gets an independent uniform random turn delta_p in 0..359.
      - 85% of words are drawn from real ZL_B delta-informative word types active at delta_p,
        matching real Currier B's qo- rate (qo- from QO_ONLY active at delta_p, non-qo from BASELINE_1T active at delta_p).
      - 15% of words are kept as real Currier B OOV words.
    """
    rng = random.Random(det_seed("plant_two_pos_para"))
    # Collect real token frequencies for weighted realistic sampling
    freq = Counter(w for pg in zl_pages for para in pg["paragraphs"] for ln in para for w in ln)
    n_tot = sum(freq.values())
    n_qo = sum(c for w, c in freq.items() if w.startswith("qo") and len(w) > 2)
    p_qo = n_qo / n_tot

    qo_by_d = [[] for _ in range(360)]
    nonqo_by_d = [[] for _ in range(360)]
    qo_w_by_d = [[] for _ in range(360)]
    nonqo_w_by_d = [[] for _ in range(360)]

    for w, cnt in freq.items():
        if w.startswith("qo") and len(w) > 2:
            m = profiles["QO_ONLY"][w]
            s = int(m.sum())
            if 1 <= s <= 359:
                for d in np.flatnonzero(m).tolist():
                    qo_by_d[d].append(w)
                    qo_w_by_d[d].append(cnt)
        else:
            m = profiles["BASELINE_1T"][w]
            s = int(m.sum())
            if 1 <= s <= 359:
                for d in np.flatnonzero(m).tolist():
                    nonqo_by_d[d].append(w)
                    nonqo_w_by_d[d].append(cnt)

    # Ensure every delta has non-empty pools (restrict delta_p to valid deltas if any empty)
    valid_ds = [d for d in range(360) if qo_by_d[d] and nonqo_by_d[d]]

    all_words_list = list(freq.keys())
    all_words_w = [freq[w] for w in all_words_list]

    plant_pages = []
    for pg in zl_pages:
        new_paras = []
        for para in pg["paragraphs"]:
            d_p = rng.choice(valid_ds)
            q_pool, q_wt = qo_by_d[d_p], qo_w_by_d[d_p]
            n_pool, n_wt = nonqo_by_d[d_p], nonqo_w_by_d[d_p]
            new_lns = []
            for ln in para:
                n_l = len(ln)
                new_w = []
                for _ in range(n_l):
                    if rng.random() < 0.85:
                        if rng.random() < p_qo:
                            new_w.append(rng.choices(q_pool, weights=q_wt, k=1)[0])
                        else:
                            new_w.append(rng.choices(n_pool, weights=n_wt, k=1)[0])
                    else:
                        new_w.append(rng.choices(all_words_list, weights=all_words_w, k=1)[0])
                new_lns.append(new_w)
            new_paras.append(new_lns)
        plant_pages.append({"name": pg["name"], "paragraphs": new_paras})
    return plant_pages, len(valid_ds), p_qo


def main():
    t0 = time.time()

    # 1. Built-in I290 sanity check on box.wheel.thread
    m_qokeeody = compute_1t_mask_str("qokeeody")
    m_qokeody = compute_1t_mask_str("qokeody")
    assert m_qokeeody[330] == 1 and m_qokeody[330] == 1, "I290 sanity failed at delta=-30 deg (330)"
    print(
        f"[Sanity I290 box.wheel.thread] qokeeody width={int(m_qokeeody.sum())} deg, qokeody width={int(m_qokeody.sum())} deg, "
        f"both active at delta=-30 deg (330): OK.",
        flush=True,
    )

    # Load ZL_B and IT_B with exact paragraphs
    zl_pages = load_currier_b_pages("zl")
    it_pages = load_currier_b_pages("it")
    zl_words = {w for pg in zl_pages for para in pg["paragraphs"] for ln in para for w in ln}
    it_words = {w for pg in it_pages for para in pg["paragraphs"] for ln in para for w in ln}
    all_words = sorted(zl_words | it_words)

    # Collect all unique strings needed for 1-thread decomposition (full words + qo/qok strips + all head/tail splits)
    all_subs = set(all_words)
    for w in all_words:
        if w.startswith("qo") and len(w) > 2:
            all_subs.add(w[2:])
            if w.startswith("qok") and len(w) > 3:
                all_subs.add(w[3:])
        units = UNIT_RE.findall(w)
        if len(units) >= 2:
            for k in range(1, len(units)):
                all_subs.add("".join(units[:k]))
                all_subs.add("".join(units[k:]))
    sub_list = sorted(all_subs)
    print(
        f"Loaded B: ZL pages={len(zl_pages)} words={len(zl_words)} | IT pages={len(it_pages)} words={len(it_words)} | "
        f"total unique substrings for box.wheel.thread={len(sub_list)}",
        flush=True,
    )

    # Precompute 1-thread masks across 6 workers
    t1 = time.time()
    chunk_sz = max(1, (len(sub_list) + N_WORKERS * 4 - 1) // (N_WORKERS * 4))
    chunks = [sub_list[i : i + chunk_sz] for i in range(0, len(sub_list), chunk_sz)]
    ctx = mp.get_context("fork")
    t1_cache = {}
    with ctx.Pool(N_WORKERS) as pool:
        for batch in pool.map(_worker_1t_batch, chunks):
            for s, m in batch:
                t1_cache[s] = m
    print(f"Precomputed {len(t1_cache)} 1-thread 12|34 masks in {time.time()-t1:.1f}s.", flush=True)

    profiles = build_profile_masks(all_words, t1_cache)

    # === PART A: Profile Shares (0 deg vs 1-359 deg vs 360 deg joker) ===
    print("\n=== PART A: TWO-POSITION PROFILE SHARES (box.wheel.thread 12|34, PROTOTYPE_CUTS) ===", flush=True)
    prof_rows = []
    for cname, pages in (("ZL_B", zl_pages), ("IT_B", it_pages)):
        for pname in ("BASELINE_1T", "QO_ONLY", "JOINT_QO_1T", "GENERAL_2POS"):
            st = summarize_profile_shares(pages, profiles[pname])
            print(
                f"  {cname:4s} {pname:12s} | tot={st['n_tot']:5d} | "
                f"zero={st['pct_zero']:5.2f}% | info(1-359)={st['pct_info']:5.2f}% (n={st['n_info']:5d}, mean_w={st['mean_width_deg']:5.1f} deg) | "
                f"joker(360)={st['pct_joker']:5.2f}%",
                flush=True,
            )
            prof_rows.append({"corpus": cname, "profile": pname, **{k: (f"{v:.2f}" if isinstance(v, float) else v) for k, v in st.items()}})

    with open(os.path.join(OUT_DIR, "two_position_profiles.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(prof_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(prof_rows)

    # === PART B & C: Out-of-Sample Paragraph Coherence, Carry & Planted Control ===
    plant_pages, n_valid_ds, p_qo = build_planted_two_pos_pages(zl_pages, profiles)
    print(f"\n[Plant Setup] PLANT_TWO_POS_PARA: valid_deltas={n_valid_ds}/360, qo_rate={100*p_qo:.2f}%, 85% wheel / 15% OOV.", flush=True)

    print(f"\n=== PART B & C: PARAGRAPH COHERENCE & CARRY ({N_NULL}x ARC_SHIFT, LINE_DEAL, PARA_SHUF) ===", flush=True)
    carry_rows = []
    eval_jobs = [
        ("ZL_B", zl_pages, ("BASELINE_1T", "QO_ONLY", "JOINT_QO_1T", "GENERAL_2POS")),
        ("IT_B", it_pages, ("BASELINE_1T", "QO_ONLY", "JOINT_QO_1T", "GENERAL_2POS")),
        ("PLANT_TWO_POS_PARA", plant_pages, ("BASELINE_1T", "QO_ONLY", "JOINT_QO_1T", "GENERAL_2POS")),
    ]

    for cname, pages, pnames in eval_jobs:
        for pname in pnames:
            t_ev = time.time()
            m_mat, s_pages, _ = index_pages_for_fast_eval(pages, profiles[pname])
            real_r = eval_metrics_fast(m_mat, s_pages, do_para_shuf=True, seed_key=f"{cname}_{pname}")
            arc_r, deal_r = run_nulls_for_indexed(m_mat, s_pages, f"{cname}_{pname}")

            def cmp(key, nulls):
                vals = [x[key] for x in nulls]
                gt = sum(1 for v in vals if real_r[key] > v)
                return float(np.mean(vals)), gt

            pb_am, pb_ag = cmp("para_best", arc_r)
            pb_dm, pb_dg = cmp("para_best", deal_r)
            ca_am, ca_ag = cmp("para_carry_all", arc_r)
            ca_dm, ca_dg = cmp("para_carry_all", deal_r)
            cd_am, cd_ag = cmp("para_carry_diff", arc_r)
            cd_dm, cd_dg = cmp("para_carry_diff", deal_r)
            ad_am, ad_ag = cmp("adj_carry_diff", arc_r)
            ad_dm, ad_dg = cmp("adj_carry_diff", deal_r)
            lb_am, lb_ag = cmp("line_best", arc_r)
            lb_dm, lb_dg = cmp("line_best", deal_r)

            print(
                f"  {cname:18s} {pname:12s} ({time.time()-t_ev:4.1f}s) | "
                f"para_best={100*real_r['para_best']:5.2f}% (A:{pb_ag:3d} D:{pb_dg:3d}) | "
                f"carry_diff={100*real_r['para_carry_diff']:5.2f}% (n={real_r['n_carry_diff_tok']:4d}, "
                f"A:{cd_ag:3d}[{100*cd_am:5.2f}] D:{cd_dg:3d}[{100*cd_dm:5.2f}] PS:{real_r['ps_diff_gt']:3d}[{100*real_r['ps_diff_mean']:5.2f}]) | "
                f"adj_diff={100*real_r['adj_carry_diff']:5.2f}% (A:{ad_ag:3d} D:{ad_dg:3d}) | "
                f"line_best={100*real_r['line_best']:5.2f}% (A:{lb_ag:3d} D:{lb_dg:3d})",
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
                    "carry_all_pct": f"{100*real_r['para_carry_all']:.2f}",
                    "carry_all_gt_arc": f"{ca_ag}/100",
                    "carry_all_gt_deal": f"{ca_dg}/100",
                    "carry_all_gt_ps": f"{real_r['ps_all_gt']}/100",
                    "carry_diff_pct": f"{100*real_r['para_carry_diff']:.2f}",
                    "carry_diff_arc_mean": f"{100*cd_am:.2f}",
                    "carry_diff_gt_arc": f"{cd_ag}/100",
                    "carry_diff_deal_mean": f"{100*cd_dm:.2f}",
                    "carry_diff_gt_deal": f"{cd_dg}/100",
                    "carry_diff_ps_mean": f"{100*real_r['ps_diff_mean']:.2f}",
                    "carry_diff_gt_ps": f"{real_r['ps_diff_gt']}/100",
                    "adj_diff_pct": f"{100*real_r['adj_carry_diff']:.2f}",
                    "adj_diff_arc_mean": f"{100*ad_am:.2f}",
                    "adj_diff_gt_arc": f"{ad_ag}/100",
                    "adj_diff_deal_mean": f"{100*ad_dm:.2f}",
                    "adj_diff_gt_deal": f"{ad_dg}/100",
                }
            )

    with open(os.path.join(OUT_DIR, "two_position_carry.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(carry_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(carry_rows)

    print(f"\nDone in {time.time()-t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
