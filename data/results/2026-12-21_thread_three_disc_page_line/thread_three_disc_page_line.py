"""
Three-disc page-turn + line-turn reading on box.wheel.thread (1|2|34, 1|23|4, 12|3|4)
testing open theory disky_radek_stranka (I634).

Follows pre-registered plan.md (commit dfc513b6) with zero parameter deviations.
Calls box.wheel.thread, box.wheel.envelope, and box.wheel.arcs directly.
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
from box.wheel import arcs
from box.wheel import envelope
from box.wheel import thread

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261221
N_NULL = 100
N_WORKERS = 6
G = 72
STEP_DEG = 5.0
GRID_DEG = np.arange(G, dtype=np.float64) * STEP_DEG
IDX_G = np.arange(G, dtype=np.int32)
DIFF_IDX = (IDX_G[None, :] - IDX_G[:, None]) % G  # [i1, i2] -> (i2 - i1) % G
GROUPINGS = thread.TWO_TURN_GROUPINGS  # ("1|2|34", "1|23|4", "12|3|4")


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def arc_mask_1d(a):
    """
    Exact uint8[72] mask of grid angles 0, 5, ..., 355 inside arc a = (lo, hi).
    """
    lo, hi = a
    span = hi - lo
    if span >= 360.0 - 1e-9:
        return np.ones(G, dtype=np.uint8)
    return (((GRID_DEG - lo) % 360.0) <= (span + 1e-9)).astype(np.uint8)


def region_mask_2d(reg):
    """
    Exact uint8[72, 72] mask for a 3-disc thread.Region(grouping, (A, B1, B2)),
    indexed by [i1, i2] where d1 = 5*i1, d2 = 5*i2.
    """
    a, b1, b2 = reg.discs
    used = (a is not None) + (b1 is not None) + (b2 is not None)
    if used <= 1:
        return np.ones((G, G), dtype=np.uint8)

    m = np.ones((G, G), dtype=np.uint8)
    if a is not None and b1 is not None:
        m1 = arc_mask_1d(arcs.arc(a[0] - b1[1], a[1] - b1[0]))
        m &= m1[:, None]
    if a is not None and b2 is not None:
        m2 = arc_mask_1d(arcs.arc(a[0] - b2[1], a[1] - b2[0]))
        m &= m2[None, :]
    if b1 is not None and b2 is not None:
        m12 = arc_mask_1d(arcs.arc(b1[0] - b2[1], b1[1] - b2[0]))
        m &= m12[DIFF_IDX]

    # Circle-Helly exact guard when all 3 discs are active (verify active points with reg.holds)
    if used == 3:
        s_sum = (a[1] - a[0]) + (b1[1] - b1[0]) + (b2[1] - b2[0])
        if s_sum >= 360.0 - 1e-6:
            pts = np.argwhere(m)
            for i1, i2 in pts:
                if not reg.holds((float(i1) * STEP_DEG, float(i2) * STEP_DEG)):
                    m[i1, i2] = 0
    return m


def compute_word_3disc_masks(word):
    """
    Compute exact 72x72 masks for word across all 3 groupings in GROUPINGS.
    """
    variants = envelope.decompose_spellings((word,), rings=thread.RINGS)
    comps = [
        c
        for v in variants
        for c in thread.compositions(
            v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=GROUPINGS, same=thread.CLEAN
        )
    ]
    out = {}
    for g in GROUPINGS:
        m = np.zeros((G, G), dtype=np.uint8)
        for c in comps:
            reg = c.region(g)
            if reg is None:
                continue
            rm = region_mask_2d(reg)
            m |= rm
            if m.all():
                break
        out[g] = m
    return word, out


def _worker_word_batch(words):
    return [compute_word_3disc_masks(w) for w in words]


def load_currier_b_pages(tr_name):
    pages_out = []
    for p in sources.pages(tr_name, language="B"):
        if p.name in ("f57v", "f66r"):
            continue
        lines = []
        for para in p.paragraphs:
            for ln in para:
                ws = [w.written for w in ln if (not w.uncertain and w.written)]
                if ws:
                    lines.append(ws)
        if lines:
            pages_out.append({"name": p.name, "lines": lines})
    return pages_out


def build_view_table(mask_map, line_disc_mode):
    """
    Build compact indexed lookup for strictly 2D-informative words (1 <= sum <= G*G - 1),
    re-indexed into (d_page, d_line) coordinates:
      - 'D2': d_page = i1, d_line = i2
      - 'D1': d_page = i2, d_line = i1
      - 'D0': d_page = (i2 - i1) % G, d_line = i1  (so i2 = (i1 + d_page) % G)
    Returns (w2id, M_view) of shape (V, G, G) uint8.
    """
    w2id = {}
    rows = []
    full = G * G
    l_grid = IDX_G[None, :]  # (1, G)
    p_grid = IDX_G[:, None]  # (G, 1)
    i2_for_d0 = (l_grid + p_grid) % G  # [d_page, d_line] -> i2

    for w, m in mask_map.items():
        s = int(m.sum())
        if 1 <= s < full:
            w2id[w] = len(rows)
            if line_disc_mode == "D2":
                rows.append(m)
            elif line_disc_mode == "D1":
                rows.append(m.T.copy())
            elif line_disc_mode == "D0":
                # M_view[p, l] = M[l, (l + p) % G]
                rows.append(m[l_grid, i2_for_d0].copy())
            else:
                raise ValueError(line_disc_mode)
    return w2id, np.stack(rows, axis=0).astype(np.uint8)


def index_pages(pages, w2id):
    """
    Convert pages to lists of lines of wids (keeping only informative tokens per line,
    preserving original line positions for line_split_carry_diff diagnostic).
    """
    out = []
    for pg in pages:
        lns = []
        for ln in pg["lines"]:
            # Store list of (j, wid) for informative tokens
            toks = [(j, w2id[w]) for j, w in enumerate(ln) if w in w2id]
            lns.append(toks)
        out.append(lns)
    return out


def eval_page_carry(idx_pages, m_view, do_line_split=False):
    """
    Evaluate primary page_carry_diff (and optional line_split_carry_diff diagnostic)
    for indexed pages against M_view[V, G_page, G_line].
    """
    # Precompute page A scores and B raw lines
    page_a_ties = []
    page_a_types = []
    page_b_lines = []

    for lns in idx_pages:
        if len(lns) < 2:
            continue
        a_lns = lns[0::2]
        b_lns = lns[1::2]
        a_types = {wid for ln in a_lns for _, wid in ln}
        if not a_types:
            continue

        # score_A(d_page) = sum_{l in A} max_{d_line} sum_{w in l} M_view[w, d_page, d_line]
        score_a = np.zeros(G, dtype=np.int32)
        for ln in a_lns:
            if not ln:
                continue
            wids = [wid for _, wid in ln]
            l_mat = m_view[wids].sum(axis=0, dtype=np.int16)  # (G_page, G_line)
            score_a += l_mat.max(axis=1)
        ties_a = score_a == score_a.max()
        page_a_ties.append(ties_a)
        page_a_types.append(a_types)
        page_b_lines.append(b_lns)

    hits_b = 0.0
    n_b = 0
    hits_ls = 0.0
    n_ls = 0

    for ties_a, a_types, b_lns in zip(page_a_ties, page_a_types, page_b_lines):
        for ln in b_lns:
            b_toks = [(j, wid) for j, wid in ln if wid not in a_types]
            if not b_toks:
                continue
            wids = [wid for _, wid in b_toks]
            l_mat = m_view[wids].sum(axis=0, dtype=np.int16)  # (G_page, G_line)
            best_by_p = l_mat.max(axis=1)  # (G_page,)
            hits_b += float(best_by_p[ties_a].mean())
            n_b += len(wids)

            if do_line_split:
                ev_w = [wid for j, wid in b_toks if j % 2 == 0]
                if not ev_w:
                    continue
                ev_set = set(ev_w)
                od_w = [wid for j, wid in b_toks if j % 2 == 1 and wid not in ev_set]
                if not od_w:
                    continue
                m_ev = m_view[ev_w].sum(axis=0, dtype=np.int16)  # (G_page, G_line)
                m_od = m_view[od_w].sum(axis=0, dtype=np.int16)
                # At each tied d_page, average over tied best d_line on even words
                p_idxs = np.flatnonzero(ties_a)
                p_sum = 0.0
                for pi in p_idxs:
                    row_e = m_ev[pi]
                    t_l = row_e == row_e.max()
                    p_sum += float(m_od[pi, t_l].mean())
                hits_ls += p_sum / len(p_idxs)
                n_ls += len(od_w)

    r_b = hits_b / n_b if n_b else 0.0
    r_ls = hits_ls / n_ls if n_ls else 0.0
    return r_b, n_b, r_ls, n_ls, page_a_ties, page_a_types, page_b_lines


def eval_page_shuf_sym_once(page_a_ties, page_a_types, page_b_lines, m_view, rng, do_line_split=False):
    n_p = len(page_a_ties)
    perm = list(range(n_p))
    rng.shuffle(perm)
    hits_b = 0.0
    n_b = 0
    hits_ls = 0.0
    n_ls = 0
    for p_i in range(n_p):
        q_i = perm[p_i]
        ties_q = page_a_ties[q_i]
        a_types_q = page_a_types[q_i]
        for ln in page_b_lines[p_i]:
            b_toks = [(j, wid) for j, wid in ln if wid not in a_types_q]
            if not b_toks:
                continue
            wids = [wid for _, wid in b_toks]
            l_mat = m_view[wids].sum(axis=0, dtype=np.int16)
            best_by_p = l_mat.max(axis=1)
            hits_b += float(best_by_p[ties_q].mean())
            n_b += len(wids)
            if do_line_split:
                ev_w = [wid for j, wid in b_toks if j % 2 == 0]
                if not ev_w:
                    continue
                ev_set = set(ev_w)
                od_w = [wid for j, wid in b_toks if j % 2 == 1 and wid not in ev_set]
                if not od_w:
                    continue
                m_ev = m_view[ev_w].sum(axis=0, dtype=np.int16)
                m_od = m_view[od_w].sum(axis=0, dtype=np.int16)
                p_idxs = np.flatnonzero(ties_q)
                p_sum = 0.0
                for pi in p_idxs:
                    row_e = m_ev[pi]
                    t_l = row_e == row_e.max()
                    p_sum += float(m_od[pi, t_l].mean())
                hits_ls += p_sum / len(p_idxs)
                n_ls += len(od_w)
    return (hits_b / n_b if n_b else 0.0), (hits_ls / n_ls if n_ls else 0.0)


def eval_corpus_line_shuf_once(idx_pages, m_view, rng):
    all_lns = [ln for pg in idx_pages for ln in pg]
    rng.shuffle(all_lns)
    sh_pages = []
    pos = 0
    for pg in idx_pages:
        k = len(pg)
        sh_pages.append(all_lns[pos : pos + k])
        pos += k
    r_b, _, _, _, _, _, _ = eval_page_carry(sh_pages, m_view, do_line_split=False)
    return r_b


def eval_arc_shift_2d_once(idx_pages, m_view, rng):
    v = m_view.shape[0]
    m_sh = np.empty_like(m_view)
    for wid in range(v):
        sp = rng.randrange(G)
        sl = rng.randrange(G)
        m_sh[wid] = np.roll(np.roll(m_view[wid], sp, axis=0), sl, axis=1)
    r_b, _, _, _, _, _, _ = eval_page_carry(idx_pages, m_sh, do_line_split=False)
    return r_b


# Globals for fork-based parallel null worker
_G_IDX_PAGES = None
_G_M_VIEW = None
_G_PA_TIES = None
_G_PA_TYPES = None
_G_PB_LINES = None


def _null_worker(task):
    kind, seed_val = task
    rng = random.Random(seed_val)
    if kind == "PS":
        rb, rls = eval_page_shuf_sym_once(_G_PA_TIES, _G_PA_TYPES, _G_PB_LINES, _G_M_VIEW, rng, do_line_split=True)
        return kind, rb, rls
    elif kind == "CLS":
        rb = eval_corpus_line_shuf_once(_G_IDX_PAGES, _G_M_VIEW, rng)
        return kind, rb, 0.0
    elif kind == "ARC":
        rb = eval_arc_shift_2d_once(_G_IDX_PAGES, _G_M_VIEW, rng)
        return kind, rb, 0.0
    raise ValueError(kind)


def build_plant_pages(zl_pages, mask_map, line_disc_mode, seed_tag):
    """
    Calibrated positive control on exact ZL_B folio/line/word-count skeleton:
    Each folio gets random d_page in 0..71, each line gets independent random d_line in 0..71.
    85% real ZL_B strictly 2D-informative words active at (d_page, d_line) / 15% real ZL_B OOV (0 cells).
    """
    freq = Counter(w for pg in zl_pages for ln in pg["lines"] for w in ln)
    w2id, m_view = build_view_table(mask_map, line_disc_mode)
    id2w = {i: w for w, i in w2id.items()}

    oov_ws, oov_wt = [], []
    for w, c in freq.items():
        if int(mask_map[w].sum()) == 0:
            oov_ws.append(w)
            oov_wt.append(c)

    # Precompute active word pools per (d_page, d_line) cell
    cell_ws = [[[] for _ in range(G)] for _ in range(G)]
    cell_wt = [[[] for _ in range(G)] for _ in range(G)]
    for wid, w in id2w.items():
        c = freq.get(w, 0)
        if c == 0:
            continue
        pts = np.argwhere(m_view[wid])
        for pi, li in pts:
            cell_ws[pi][li].append(w)
            cell_wt[pi][li].append(c)

    valid_cells = sum(1 for pi in range(G) for li in range(G) if cell_ws[pi][li])
    assert valid_cells == G * G, f"Expected all {G*G} valid cells, got {valid_cells}"

    rng = random.Random(det_seed("PLANT", seed_tag))
    out = []
    for pg in zl_pages:
        dp = rng.randrange(G)
        new_lns = []
        for ln in pg["lines"]:
            dl = rng.randrange(G)
            c_ws = cell_ws[dp][dl]
            c_wt = cell_wt[dp][dl]
            new_ln = []
            for _ in range(len(ln)):
                if rng.random() < 0.85:
                    new_ln.append(rng.choices(c_ws, weights=c_wt, k=1)[0])
                else:
                    new_ln.append(rng.choices(oov_ws, weights=oov_wt, k=1)[0])
            new_lns.append(new_ln)
        out.append({"name": pg["name"], "lines": new_lns})
    return out


def main():
    t0 = time.time()

    zl_pages = load_currier_b_pages("zl")
    it_pages = load_currier_b_pages("it")
    all_words = sorted({w for pg in zl_pages + it_pages for ln in pg["lines"] for w in ln})
    print(f"Loaded Currier B: ZL folios={len(zl_pages)}, IT folios={len(it_pages)}, unique words={len(all_words)}", flush=True)

    # Sanity 1 & 2: Verify I290 & 2D rasterizer against Region.holds on 100 words x 20 random (d1,d2) x 3 groupings
    rng_s = random.Random(SEED + 99)
    san_words = ["qokeeody", "qokeody"] + rng_s.sample(all_words, 98)
    for w in san_words:
        variants = envelope.decompose_spellings((w,), rings=thread.RINGS)
        comps = [
            c
            for v in variants
            for c in thread.compositions(
                v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=GROUPINGS, same=thread.CLEAN
            )
        ]
        _, masks_w = compute_word_3disc_masks(w)
        for g in GROUPINGS:
            regs = [c.region(g) for c in comps if c.region(g) is not None]
            for _ in range(20):
                i1 = rng_s.randrange(G)
                i2 = rng_s.randrange(G)
                d1, d2 = i1 * STEP_DEG, i2 * STEP_DEG
                ref = any(r.holds((d1, d2)) for r in regs)
                got = bool(masks_w[g][i1, i2])
                if got != ref:
                    # Allow only exact IEEE-754 boundary rounding within +-1e-6 deg
                    ref_eps = any(
                        r.holds((d1 + e1, d2 + e2))
                        for r in regs
                        for e1 in (-1e-6, 0.0, 1e-6)
                        for e2 in (-1e-6, 0.0, 1e-6)
                    )
                    assert got == ref_eps, f"2D rasterizer mismatch on {w} {g} ({i1},{i2}): got={got}, ref={ref}"
        if w in ("qokeeody", "qokeody"):
            # -30 deg = 330 deg = index 66 on 5-deg grid
            assert masks_w["1|2|34"][0, 66] == 1, f"I290 check failed on 1|2|34 for {w}"
            assert masks_w["12|3|4"][66, 66] == 1, f"I290 check failed on 12|3|4 for {w}"
    print("[Sanity 1 & 2] 2D rasterizer 100% exact vs Region.holds on 6,000 checks; I290 qokeeody/qokeody verified on 1|2|34 and 12|3|4.", flush=True)

    # Precompute 2D masks for all words across all 3 groupings in parallel
    t1 = time.time()
    ctx = mp.get_context("fork")
    w_chunks = [all_words[i : i + 120] for i in range(0, len(all_words), 120)]
    masks_by_g = {g: {} for g in GROUPINGS}
    with ctx.Pool(N_WORKERS) as pool:
        for batch in pool.imap_unordered(_worker_word_batch, w_chunks):
            for w, out_g in batch:
                for g in GROUPINGS:
                    masks_by_g[g][w] = out_g[g]
    print(f"Precomputed 72x72 2D masks for {len(all_words)} words x 3 groupings in {time.time() - t1:.1f}s.", flush=True)

    # === PART A: 2D Profile Shares ===
    print("\n=== PART A: THREE-DISC 2D PROFILE SHARES (box.wheel.thread, 72x72 grid) ===", flush=True)
    prof_rows = []
    full_cells = G * G
    for cname, pgs in (("ZL_B", zl_pages), ("IT_B", it_pages)):
        toks = [w for pg in pgs for ln in pg["lines"] for w in ln]
        n_tot = len(toks)
        for g in GROUPINGS:
            mm = masks_by_g[g]
            n_z = n_i = n_j = 0
            area_sum = 0.0
            for w in toks:
                s = int(mm[w].sum())
                if s == 0:
                    n_z += 1
                elif s == full_cells:
                    n_j += 1
                else:
                    n_i += 1
                    area_sum += s / full_cells
            mean_area = (100.0 * area_sum / n_i) if n_i else 0.0
            print(
                f"  {cname:4s} {g:7s} | tot={n_tot:5d} | zero={100*n_z/n_tot:5.2f}% | "
                f"info={100*n_i/n_tot:5.2f}% (n={n_i:5d}, mean_area={mean_area:5.2f}%) | joker={100*n_j/n_tot:5.2f}%",
                flush=True,
            )
            prof_rows.append(
                {
                    "corpus": cname,
                    "grouping": g,
                    "n_tot": n_tot,
                    "n_zero": n_z,
                    "n_info": n_i,
                    "n_joker": n_j,
                    "pct_zero": f"{100*n_z/n_tot:.2f}",
                    "pct_info": f"{100*n_i/n_tot:.2f}",
                    "mean_area_pct": f"{mean_area:.2f}",
                    "pct_joker": f"{100*n_j/n_tot:.2f}",
                }
            )

    # === PART B & C: All 9 (grouping, line_disc) Configurations + Matched Plants ===
    print(f"\n=== PART B & C: THREE-DISC PAGE+LINE CARRY ({N_NULL}x PAGE_SHUF_SYM, CORPUS_LINE_SHUF, ARC_SHIFT_2D) ===", flush=True)
    carry_rows = []
    global _G_IDX_PAGES, _G_M_VIEW, _G_PA_TIES, _G_PA_TYPES, _G_PB_LINES

    for g in GROUPINGS:
        disc_names = g.split("|")
        mode_labels = {
            "D2": f"page={disc_names[0]}|{disc_names[1]};line={disc_names[2]}",
            "D1": f"page={disc_names[0]}|{disc_names[2]};line={disc_names[1]}",
            "D0": f"page={disc_names[1]}|{disc_names[2]};line={disc_names[0]}",
        }
        for mode in ("D2", "D1", "D0"):
            w2id, m_view = build_view_table(masks_by_g[g], mode)
            plant_pgs = build_plant_pages(zl_pages, masks_by_g[g], mode, f"{g}_{mode}")

            for cname, pgs in (("ZL_B", zl_pages), ("IT_B", it_pages), ("PLANT_3DISC", plant_pgs)):
                t_c = time.time()
                idx_pgs = index_pages(pgs, w2id)
                r_b, n_b, r_ls, n_ls, pa_ties, pa_types, pb_lns = eval_page_carry(idx_pgs, m_view, do_line_split=True)

                _G_IDX_PAGES = idx_pgs
                _G_M_VIEW = m_view
                _G_PA_TIES = pa_ties
                _G_PA_TYPES = pa_types
                _G_PB_LINES = pb_lns

                tasks = []
                for nk in ("PS", "CLS", "ARC"):
                    for i in range(N_NULL):
                        tasks.append((nk, det_seed(g, mode, cname, nk, i)))

                null_rb = {"PS": [], "CLS": [], "ARC": []}
                null_rls = []
                with ctx.Pool(N_WORKERS) as pool:
                    for nk, rb_v, rls_v in pool.imap_unordered(_null_worker, tasks, chunksize=6):
                        null_rb[nk].append(rb_v)
                        if nk == "PS":
                            null_rls.append(rls_v)

                gt_ps = sum(1 for x in null_rb["PS"] if r_b > x)
                gt_cls = sum(1 for x in null_rb["CLS"] if r_b > x)
                gt_arc = sum(1 for x in null_rb["ARC"] if r_b > x)
                gt_ls_ps = sum(1 for x in null_rls if r_ls > x)
                dt = time.time() - t_c

                print(
                    f"  {g:7s} {mode:2s} ({mode_labels[mode]:21s}) {cname:11s} ({dt:4.1f}s) | "
                    f"carry={100*r_b:5.2f}% (n={n_b:4d}) | "
                    f"PS:{gt_ps:3d}[{100*np.mean(null_rb['PS']):5.2f}] "
                    f"CLS:{gt_cls:3d}[{100*np.mean(null_rb['CLS']):5.2f}] "
                    f"ARC:{gt_arc:3d}[{100*np.mean(null_rb['ARC']):5.2f}] | "
                    f"ls={100*r_ls:5.2f}% (PS:{gt_ls_ps:3d}[{100*np.mean(null_rls):5.2f}])",
                    flush=True,
                )
                carry_rows.append(
                    {
                        "grouping": g,
                        "line_disc": mode,
                        "assignment": mode_labels[mode],
                        "corpus": cname,
                        "n_b_diff": n_b,
                        "carry_pct": f"{100*r_b:.2f}",
                        "ps_mean": f"{100*np.mean(null_rb['PS']):.2f}",
                        "gt_ps": f"{gt_ps}/{N_NULL}",
                        "cls_mean": f"{100*np.mean(null_rb['CLS']):.2f}",
                        "gt_cls": f"{gt_cls}/{N_NULL}",
                        "arc_mean": f"{100*np.mean(null_rb['ARC']):.2f}",
                        "gt_arc": f"{gt_arc}/{N_NULL}",
                        "n_ls": n_ls,
                        "ls_pct": f"{100*r_ls:.2f}",
                        "ls_ps_mean": f"{100*np.mean(null_rls):.2f}",
                        "gt_ls_ps": f"{gt_ls_ps}/{N_NULL}",
                    }
                )

    with open(os.path.join(OUT_DIR, "three_disc_profiles.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(prof_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(prof_rows)

    with open(os.path.join(OUT_DIR, "three_disc_carry.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(carry_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(carry_rows)

    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
