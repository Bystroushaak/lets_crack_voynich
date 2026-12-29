#!/usr/bin/env python3
"""
M95 (Wave 5):
Part 1 — Surgical Dissection of the New BODY Signal `B_AC1` (`+0.0369/+0.0266, 0/40` in M93
         vs `M66 = -0.0085, 37/40`) on Blind EVEN Currier B (ZL + IT):
         - Spatial isolation: ALL_BODY -> NO_EDGE (col 2..L-3) -> NO_EDGE_NO_BRK (stripping <->)
           -> POS_MATCHED (within-para + exact_prev_E + sh/ch + line-half).
         - Component decomposition on clean BODY_INTERIOR (`NO_EDGE_NO_BRK`):
             C1_SEAM_RANK     : log2(rank_odd(w_t | prev_E))
             C2_UNIGRAM_RARITY: log2(rank_odd_unigram(w_t))
             C3_WORD_LEN      : len(w_t)
             C4_PURE_SEAM_SURP: -log2(P_odd(w_t | prev_E) / P_odd(w_t))
         - Lag profile (`lag = 1, 2, 3, 4` within-line + cross-line `last(r) -> first(r+1)`).
         - Calibrated with 100%-RT positive control (`PLANT_RARITY_BURST`) + `M66_0PT_CODEX`.
         - Concrete forensic examples of top interior rarity bursts on `f66r` / `f85r1` & EVEN B.

Part 2 — Cross-Hand Audit (Davis Hands H1..H5, ZL + IT) & `f57v` Vocabulary Alignment:
         - Measures C1..C4 across all 5 hands (separating device invariant vs scribe habit).
         - Measures WHICH of the 5 Davis hands (`H1..H5`) statistically matches literal `f57v`
           (`R1/R3/R4` words, distinctive non-top10 words, and `P/M/E` piece profile).
"""

from __future__ import annotations

import importlib.util
import math
import os
import random
import sys
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources
from box.sources import slot_cut


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m65_mod = load_module("m65_mod", "2026-12-24_lab_m65_inline_drawing_breaks/machine.py")
m68_mod = load_module("m68_mod", "2026-12-24_lab_m68_zipf_two_speed_detector/machine.py")
m77_mod = load_module("m77_mod", "2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py")
m87_mod = load_module("m87_mod", "2026-12-25_lab_m87_five_hands_live_traces/machine.py")
m93_mod = load_module("m93_mod", "2026-12-25_lab_m93_10beaks_and_seam_stego_cipher/machine.py")


def fine_ctx(prev_w: str) -> str:
    b = "B" if ("sh" in prev_w or "ch" in prev_w) else "N"
    end2 = prev_w[-2:] if prev_w.endswith(("dy", "in", "ol", "or", "al", "ar", "am", "ey")) else prev_w[-1:]
    return f"{b}:{end2}"


def load_currier_b_with_breaks(reading: str) -> list[dict]:
    """Load Currier B folios preserving exact IVTFF `<->` breaks and paragraph structure."""
    b_folios = {f["folio"] for f in m68_mod.load_b_structure(reading)}
    lang_map = {fn: "B" for fn in b_folios}
    path = m65_mod.ZL_PATH if reading == "zl" else m65_mod.IT_PATH
    seg_lines = m65_mod.load_segmented_lines(path, lang_map, "B")
    by_fol = defaultdict(list)
    order = []
    for rec in seg_lines:
        fn = rec["folio"]
        if fn == "f57v":
            continue
        if fn not in by_fol:
            order.append(fn)
        ws = []
        brks = set()
        for si, seg in enumerate(rec["segs"]):
            ws.extend(seg)
            if si < len(rec["segs"]) - 1 and ws:
                brks.add(len(ws) - 1)
        by_fol[fn].append({"words": ws, "breaks": brks, "is_first": rec["is_first"]})

    folios = []
    for idx, fn in enumerate(order):
        lines = by_fol[fn]
        paras = []
        cur = []
        for x in lines:
            if x["is_first"] and cur:
                paras.append(cur)
                cur = []
            cur.append({"words": x["words"], "breaks": x["breaks"]})
        if cur:
            paras.append(cur)
        folios.append({"folio": fn, "idx": idx, "paras": paras})
    return folios


def wrap_plain_as_brk(folios: list[dict]) -> list[dict]:
    return [
        {
            "folio": f["folio"],
            "idx": f["idx"],
            "paras": [[{"words": ln, "breaks": set()} for ln in par] for par in f["paras"]],
        }
        for f in folios
    ]


def build_scoring_tables(odd_folios_brk: list[dict]):
    plain_odd = [
        {"folio": f["folio"], "idx": f["idx"], "paras": [[ln["words"] for ln in par] for par in f["paras"]]}
        for f in odd_folios_brk
    ]
    odd_model = m93_mod.build_odd_seam_model(plain_odd)
    gc = odd_model["global_counts"]
    g_tot = sum(gc.values())
    uni_rank = {w: i for i, (w, _) in enumerate(gc.most_common())}
    uni_prob = {w: c / g_tot for w, c in gc.items()}
    return {
        "odd_model": odd_model,
        "e_cls": odd_model["e_cls"],
        "rmap": odd_model["ctx_rank_map"],
        "pmap": odd_model["ctx_prob_map"],
        "default_key": next(iter(odd_model["ctx_rank_map"])),
        "uni_rank": uni_rank,
        "uni_prob": uni_prob,
        "max_uni_rank": len(uni_rank),
    }


def score_word(prev_w: str, w: str, tbl: dict) -> tuple[float, float, float, float]:
    """Return (C1_seam_rank, C2_unigram_rarity, C3_word_len, C4_pure_seam_surp)."""
    ck = (tbl["e_cls"](prev_w), 0)
    if ck not in tbl["rmap"]:
        ck = tbl["default_key"]
    sr = tbl["rmap"][ck].get(w, 255)
    c1 = math.log2(min(255, sr) + 1.0)
    ur = tbl["uni_rank"].get(w, tbl["max_uni_rank"])
    c2 = math.log2(min(2048, ur) + 1.0)
    c3 = float(len(w))
    p_cond = tbl["pmap"][ck].get(w, 1e-5)
    p_uni = tbl["uni_prob"].get(w, 1e-5)
    c4 = -math.log2(max(p_cond, 1e-6) / max(p_uni, 1e-6))
    return c1, c2, c3, c4


def build_plant_rarity_burst(even_folios_brk: list[dict], tbl: dict, seed: int = 9501) -> list[dict]:
    """
    100%-RT Positive Control (`PLANT_RARITY_BURST`):
    Encodes a binary burst-regime bit `b_t in {0, 1}` (Markov stay-prob = 0.72) into two
    disjoint ODD rarity tiers (Tier 0 = common top-80 words, Tier 1 = rarer words rank 80..600)
    preserving exact `prev_E` seam classes! Decoder asserts 100.0% RT recovery of every bit!
    """
    rng = random.Random(seed)
    vocab = tbl["odd_model"]["vocab"]
    common_pool = vocab[:80]
    rare_pool = vocab[80:700]
    common_set = set(common_pool)
    rare_set = set(rare_pool)
    pmap = tbl["pmap"]
    e_cls = tbl["e_cls"]
    dkey = tbl["default_key"]

    def pick_from(pool: list[str], prev_w: str) -> str:
        ck = (e_cls(prev_w), 0) if prev_w else dkey
        if ck not in pmap:
            ck = dkey
        pm = pmap[ck]
        wts = [pm.get(w, 1e-6) * (0.2 if w == prev_w else 1.0) for w in pool]
        tot = sum(wts)
        r = rng.random() * tot
        acc = 0.0
        for w, wt in zip(pool, wts):
            acc += wt
            if acc >= r:
                return w
        return pool[-1]

    out = []
    tot_bits = 0
    for f in even_folios_brk:
        out_paras = []
        for par in f["paras"]:
            out_par = []
            for ln in par:
                n = len(ln["words"])
                bits = []
                b = rng.randint(0, 1)
                out_ws = []
                prev_w = ""
                for i in range(n):
                    if rng.random() > 0.72:
                        b ^= 1
                    bits.append(b)
                    w = pick_from(rare_pool if b == 1 else common_pool, prev_w)
                    out_ws.append(w)
                    prev_w = w
                # 100% RT verification
                dec = [1 if w in rare_set else 0 for w in out_ws]
                assert dec == bits, "PLANT_RARITY_BURST RT FAILED!"
                tot_bits += len(bits)
                out_par.append({"words": out_ws, "breaks": set(ln["breaks"])})
            out_paras.append(out_par)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
    print(f"  [RT OK] PLANT_RARITY_BURST: 100.0% RT over {tot_bits} regime bits")
    return out


def eval_ac_dissection(
    folios_brk: list[dict],
    tbl: dict,
    mask_mode: str,
    comp_idx: int,
    lag: int = 1,
    n_perm: int = 100,
    seed: int = 9511,
) -> tuple[float, float, int, int]:
    """
    Measure lag-k autocorrelation of component `comp_idx` (0=C1_seam, 1=C2_unigram, 2=C3_len, 3=C4_surp)
    within BODY lines (`li >= 1`) under strict within-PARAGRAPH permutation controlling for `fine_ctx`
    (and half-of-line in `M4_POS_MATCHED`).
    Returns (obs_r, excess_r, p_ge, n_pairs).
    """
    rng = random.Random(seed)
    # Build per-paragraph list of line-level sequences of `(key, val)` so pairs ONLY span within-line
    # valid positions under mask_mode!
    para_lines = []  # list of list of list of (key, val)
    for f in folios_brk:
        for par in f["paras"]:
            pl = []
            for li, ln in enumerate(par):
                if li == 0:
                    continue
                ws = ln["words"]
                brks = ln["breaks"]
                L = len(ws)
                if L < 3:
                    continue
                if mask_mode == "M1_ALL_BODY":
                    lo, hi = 1, L
                else:
                    lo, hi = 2, L - 2
                if hi - lo <= lag:
                    continue
                seq = []
                for i in range(lo, hi):
                    if not ws[i - 1] or not ws[i]:
                        seq.append(None)
                        continue
                    if mask_mode in ("M3_NO_EDGE_NO_BRK", "M4_POS_MATCHED"):
                        if (i - 1) in brks or i in brks:
                            seq.append(None)
                            continue
                    fc = fine_ctx(ws[i - 1])
                    if mask_mode == "M4_POS_MATCHED":
                        half = "L" if i < L / 2.0 else "R"
                        fc = f"{fc}:{half}"
                    val = score_word(ws[i - 1], ws[i], tbl)[comp_idx]
                    seq.append((fc, val))
                if sum(1 for x in seq if x is not None) >= lag + 2:
                    pl.append(seq)
            if pl:
                para_lines.append(pl)

    def calc_r(all_pl) -> tuple[float, int]:
        xs, ys = [], []
        for pl in all_pl:
            for seq in pl:
                for i in range(len(seq) - lag):
                    a, b = seq[i], seq[i + lag]
                    if a is not None and b is not None:
                        xs.append(a[1])
                        ys.append(b[1])
        if len(xs) < 20:
            return 0.0, len(xs)
        ax = np.array(xs, dtype=np.float64)
        ay = np.array(ys, dtype=np.float64)
        if np.std(ax) < 1e-12 or np.std(ay) < 1e-12:
            return 0.0, len(xs)
        return float(np.corrcoef(ax, ay)[0, 1]), len(xs)

    obs_r, n_pairs = calc_r(para_lines)
    if n_pairs < 20:
        return 0.0, 0.0, n_perm, n_pairs

    null_rs = []
    for _ in range(n_perm):
        shuf_all = []
        for pl in para_lines:
            by_k = defaultdict(list)
            for seq in pl:
                for item in seq:
                    if item is not None:
                        by_k[item[0]].append(item[1])
            for k in by_k:
                rng.shuffle(by_k[k])
            ptrs = defaultdict(int)
            new_pl = []
            for seq in pl:
                new_seq = []
                for item in seq:
                    if item is None:
                        new_seq.append(None)
                    else:
                        k = item[0]
                        new_seq.append((k, by_k[k][ptrs[k]]))
                        ptrs[k] += 1
                new_pl.append(new_seq)
            shuf_all.append(new_pl)
        r_v, _ = calc_r(shuf_all)
        null_rs.append(r_v)

    ex = obs_r - float(np.mean(null_rs))
    p_ge = int(np.sum(np.array(null_rs) >= obs_r))
    return obs_r, ex, p_ge, n_pairs


def eval_cross_line_ac(folios_brk: list[dict], tbl: dict, comp_idx: int, n_perm: int = 100, seed: int = 9533):
    """Cross-line BODY->BODY correlation: mean(line r) vs mean(line r+1) within same paragraph!"""
    rng = random.Random(seed)
    para_means = []
    for f in folios_brk:
        for par in f["paras"]:
            lvals = []
            for li, ln in enumerate(par):
                if li == 0:
                    continue
                ws = ln["words"]
                brks = ln["breaks"]
                vals = [
                    score_word(ws[i - 1], ws[i], tbl)[comp_idx]
                    for i in range(2, len(ws) - 2)
                    if ws[i - 1] and ws[i] and (i - 1) not in brks and i not in brks
                ]
                if len(vals) >= 2:
                    lvals.append(float(np.mean(vals)))
            if len(lvals) >= 3:
                para_means.append(lvals)

    def corr_adj(pm):
        xs, ys = [], []
        for lv in pm:
            for i in range(len(lv) - 1):
                xs.append(lv[i])
                ys.append(lv[i + 1])
        if len(xs) < 20:
            return 0.0, len(xs)
        return float(np.corrcoef(xs, ys)[0, 1]), len(xs)

    obs, npairs = corr_adj(para_means)
    nulls = []
    for _ in range(n_perm):
        sh = []
        for lv in para_means:
            c = list(lv)
            rng.shuffle(c)
            sh.append(c)
        nulls.append(corr_adj(sh)[0])
    return obs, obs - float(np.mean(nulls)), int(np.sum(np.array(nulls) >= obs)), npairs


def eval_len_microscopy(even_brk: list[dict], tbl: dict, label: str, n_perm: int = 100, seed: int = 9588):
    """
    1D: Pinpoint the exact physical source of the sharp Lag+1 `C3_WordLen` (+0.080/+0.075, 0/100):
      (a) Does C2_UniRarity survive when shuffling strictly within `(para, fine_ctx, len(w))`?
      (b) Contingency breakdown: SHORT(<=3)->SHORT(<=3) vs LONG(>=7)->LONG(>=7) excess (pp).
      (c) Slot decomposition: lag-1 r of len(P), len(M), len(E) (and `M_t != M_{t+1}` filter).
      (d) Does `C3_WordLen` survive when excluding same-initial pairs (`w_t[0] == w_{t+1}[0]`)?
    """
    rng = random.Random(seed)
    para_lines = []
    for f in even_brk:
        for par in f["paras"]:
            pl = []
            for li, ln in enumerate(par):
                if li == 0:
                    continue
                ws = ln["words"]
                brks = ln["breaks"]
                L = len(ws)
                if L < 6:
                    continue
                seq = []
                for i in range(2, L - 2):
                    if not ws[i - 1] or not ws[i] or (i - 1) in brks or i in brks:
                        seq.append(None)
                        continue
                    w = ws[i]
                    fc = fine_ctx(ws[i - 1])
                    ur = math.log2(min(2048, tbl["uni_rank"].get(w, tbl["max_uni_rank"])) + 1.0)
                    res = slot_cut.cut(w)
                    if res is None:
                        lp, lm, le = 0, len(w), 0
                    else:
                        p = "" if res[0] == "-" else res[0]
                        m = "".join("" if x == "-" else x for x in res[1:6])
                        e = "".join("" if x == "-" else x for x in res[6:])
                        lp, lm, le = len(p), len(m), len(e)
                    seq.append((fc, len(w), ur, lp, lm, le, w[0]))
                if sum(1 for x in seq if x is not None) >= 3:
                    pl.append(seq)
            if pl:
                para_lines.append(pl)

    def stats(all_pl):
        l1, l2 = [], []
        l1_di, l2_di = [], []
        p1, p2, m1, m2, e1, e2 = [], [], [], [], [], []
        u1, u2 = [], []
        ss_h = ss_t = ll_h = ll_t = 0
        for pl in all_pl:
            for seq in pl:
                for i in range(len(seq) - 1):
                    a, b = seq[i], seq[i + 1]
                    if a is None or b is None:
                        continue
                    l1.append(a[1]); l2.append(b[1])
                    u1.append(a[2]); u2.append(b[2])
                    p1.append(a[3]); p2.append(b[3])
                    m1.append(a[4]); m2.append(b[4])
                    e1.append(a[5]); e2.append(b[5])
                    if a[6] != b[6]:
                        l1_di.append(a[1]); l2_di.append(b[1])
                    if a[1] <= 3:
                        ss_t += 1
                        if b[1] <= 3: ss_h += 1
                    if a[1] >= 7:
                        ll_t += 1
                        if b[1] >= 7: ll_h += 1
        def rc(x, y):
            return float(np.corrcoef(x, y)[0, 1]) if len(x) > 20 and np.std(x) > 1e-9 and np.std(y) > 1e-9 else 0.0
        return (
            rc(l1, l2),
            rc(l1_di, l2_di),
            rc(p1, p2),
            rc(m1, m2),
            rc(e1, e2),
            100.0 * ss_h / max(1, ss_t),
            100.0 * ll_h / max(1, ll_t),
            rc(u1, u2),
        )

    obs = stats(para_lines)

    # Null 1: within-(para, fine_ctx) shuffle
    n_res = [[] for _ in range(8)]
    for _ in range(n_perm):
        sh_all = []
        for pl in para_lines:
            by_k = defaultdict(list)
            for seq in pl:
                for it in seq:
                    if it is not None:
                        by_k[it[0]].append(it)
            for k in by_k:
                rng.shuffle(by_k[k])
            ptrs = defaultdict(int)
            new_pl = []
            for seq in pl:
                ns = []
                for it in seq:
                    if it is None:
                        ns.append(None)
                    else:
                        k = it[0]
                        ns.append(by_k[k][ptrs[k]])
                        ptrs[k] += 1
                new_pl.append(ns)
            sh_all.append(new_pl)
        sv = stats(sh_all)
        for j in range(8):
            n_res[j].append(sv[j])

    # Null 2: within-(para, fine_ctx, len_bucket) shuffle ONLY for testing whether UniRarity survives length!
    u_len_null = []
    for _ in range(n_perm):
        sh_all = []
        for pl in para_lines:
            by_k = defaultdict(list)
            for seq in pl:
                for it in seq:
                    if it is not None:
                        lb = min(8, max(2, it[1]))
                        by_k[(it[0], lb)].append(it)
            for k in by_k:
                rng.shuffle(by_k[k])
            ptrs = defaultdict(int)
            new_pl = []
            for seq in pl:
                ns = []
                for it in seq:
                    if it is None:
                        ns.append(None)
                    else:
                        k = (it[0], min(8, max(2, it[1])))
                        ns.append(by_k[k][ptrs[k]])
                        ptrs[k] += 1
                new_pl.append(ns)
            sh_all.append(new_pl)
        u_len_null.append(stats(sh_all)[7])

    ex = [obs[j] - float(np.mean(n_res[j])) for j in range(8)]
    ps = [int(np.sum(np.array(n_res[j]) >= obs[j])) for j in range(8)]
    u_after_len_ex = obs[7] - float(np.mean(u_len_null))
    u_after_len_p = int(np.sum(np.array(u_len_null) >= obs[7]))

    print(
        f"  {label:14s}: Len={ex[0]:+.4f}({ps[0]:2d}) | DiffInitLen={ex[1]:+.4f}({ps[1]:2d}) | "
        f"lenP={ex[2]:+.4f}({ps[2]:2d}) lenM={ex[3]:+.4f}({ps[3]:2d}) lenE={ex[4]:+.4f}({ps[4]:2d}) | "
        f"S->S={ex[5]:+5.2f}pp({ps[5]:2d}) L->L={ex[6]:+5.2f}pp({ps[6]:2d}) | "
        f"UniRar|Len={u_after_len_ex:+.4f}({u_after_len_p:2d})"
    )


def inspect_top_interior_bursts(even_folios_brk: list[dict], tbl: dict):
    """Print concrete BODY_INTERIOR adjacent rare-word bursts from EVEN B & anchor pages f66r/f85r1."""
    print("\n--- Forensic Examples: Top BODY_INTERIOR Adjacent Rare-Word Pairs (Blind EVEN ZL, no edges, no <->) ---")
    cands = []
    for f in even_folios_brk:
        for pi, par in enumerate(f["paras"]):
            for li, ln in enumerate(par):
                if li == 0:
                    continue
                ws = ln["words"]
                brks = ln["breaks"]
                L = len(ws)
                for i in range(2, L - 3):
                    if (i - 1) in brks or i in brks or (i + 1) in brks:
                        continue
                    u1 = tbl["uni_rank"].get(ws[i], tbl["max_uni_rank"])
                    u2 = tbl["uni_rank"].get(ws[i + 1], tbl["max_uni_rank"])
                    if u1 >= 400 and u2 >= 400:
                        cands.append((min(u1, u2), u1 + u2, f["folio"], pi, li, i, ws[i - 1], ws[i], ws[i + 1], ws[i + 2]))
    cands.sort(key=lambda x: (-x[0], -x[1]))
    for row in cands[:12]:
        _, _, fn, pi, li, i, w0, w1, w2, w3 = row
        print(f"  {fn:6s} p{pi:02d}.L{li:02d}[{i}..{i+1}]: ... {w0} | [{w1} , {w2}] | {w3} ...")

    # Also check clean anchor pages f66r and f85r1
    for page in ("f66r", "f85r1"):
        clines = harness.load_clean(page, min_words=5)
        hits = []
        for cl in clines:
            ws = cl.words
            for i in range(2, len(ws) - 3):
                u1 = tbl["uni_rank"].get(ws[i], tbl["max_uni_rank"])
                u2 = tbl["uni_rank"].get(ws[i + 1], tbl["max_uni_rank"])
                if u1 >= 300 and u2 >= 300:
                    hits.append((cl.locus, ws[i - 1], ws[i], ws[i + 1], ws[i + 2], u1, u2))
        print(f"  Anchor {page} interior rare pairs (rank>=300): {len(hits)} hits; sample:")
        for loc, w0, w1, w2, w3, u1, u2 in hits[:5]:
            print(f"    {loc:10s}: ... {w0} | [{w1}(#{u1}) , {w2}(#{u2})] | {w3} ...")


def eval_f57v_vs_five_hands(hands_zl: dict[str, list[dict]], hands_it: dict[str, list[dict]]):
    """
    Compare literal `f57v` written words (R1, R3, R4) and P/M/E piece inventory against
    ALL 5 Davis Scribal Hands (`H1..H5`, ZL + IT)!
    """
    print("\n" + "=" * 116)
    print("PART 2B: LITERAL `f57v` WHEEL VOCABULARY & P+M+E ALIGNMENT ACROSS ALL 5 DAVIS SCRIBAL HANDS (H1-H5)")
    print("=" * 116)

    w = harness.load_wheel()
    unwr_set = set(w["unwritten_symbols"])
    f57_by_ring = {}
    f57_all = set()
    for rn in ("1", "3", "4"):
        ws = [
            it["text"]
            for it in w["rings"][rn]
            if it.get("kind") == "word" and it["text"] not in unwr_set and len(it["text"]) >= 2
        ]
        f57_by_ring[rn] = set(ws)
        f57_all.update(ws)

    # Global top-15 universal words across the whole manuscript (to isolate DISTINCTIVE f57v words!)
    all_tok_zl = Counter()
    for h, fols in hands_zl.items():
        for f in fols:
            for par in f["paras"]:
                for ln in par:
                    all_tok_zl.update(ln["words"])
    top15 = {wd for wd, _ in all_tok_zl.most_common(15)}
    f57_distinct = f57_all - top15

    # P+M+E piece vectors of f57v written words
    def pme_vec(words_iter):
        c = Counter()
        for wd in words_iter:
            res = slot_cut.cut(wd)
            if res is None:
                c[f"M:{wd}"] += 1
            else:
                p = "" if res[0] == "-" else res[0]
                m = "".join("" if x == "-" else x for x in res[1:6])
                e = "".join("" if x == "-" else x for x in res[6:])
                if p: c[f"P:{p}"] += 1
                if m: c[f"M:{m}"] += 1
                if e: c[f"E:{e}"] += 1
        return c

    def cosine(c1: Counter, c2: Counter) -> float:
        num = sum(v * c2[k] for k, v in c1.items())
        d1 = math.sqrt(sum(v * v for v in c1.values()))
        d2 = math.sqrt(sum(v * v for v in c2.values()))
        return num / max(1e-12, d1 * d2)

    f57_pme = pme_vec(f57_all)
    print(f"Literal f57v written words (len>=2): R1={len(f57_by_ring['1'])}, R3={len(f57_by_ring['3'])}, R4={len(f57_by_ring['4'])}, ALL={len(f57_all)}, Distinctive(excl top15)={len(f57_distinct)}")

    hdr = (
        f"{'Hand (Rd)':12s} {'Fol':>3s} {'Tok':>6s} | {'AllCov%':>7s} {'DistCov%':>8s} | "
        f"{'R1%':>5s} {'R3%':>5s} {'R4%':>5s} | {'TypesHit':>8s} {'DistHit':>7s} | {'PME_cos':>7s}"
    )
    print(hdr)
    print("-" * len(hdr))
    for rd, hdict in (("ZL", hands_zl), ("IT", hands_it)):
        for h in ("1", "2", "3", "4", "5"):
            fols = hdict.get(h, [])
            ws = [wd for f in fols for par in f["paras"] for ln in par for wd in ln["words"]]
            n = max(1, len(ws))
            wset = set(ws)
            all_cov = 100.0 * sum(1 for wd in ws if wd in f57_all) / n
            dist_cov = 100.0 * sum(1 for wd in ws if wd in f57_distinct) / n
            r1_cov = 100.0 * sum(1 for wd in ws if wd in f57_by_ring["1"]) / n
            r3_cov = 100.0 * sum(1 for wd in ws if wd in f57_by_ring["3"]) / n
            r4_cov = 100.0 * sum(1 for wd in ws if wd in f57_by_ring["4"]) / n
            thit = len(wset & f57_all)
            dhit = len(wset & f57_distinct)
            pcos = cosine(f57_pme, pme_vec(ws))
            print(
                f"H{h} ({rd})      {len(fols):3d} {n:6d} | {all_cov:6.2f}% {dist_cov:7.2f}% | "
                f"{r1_cov:4.2f}% {r3_cov:4.2f}% {r4_cov:4.2f}% | {thit:4d}/{len(f57_all):<3d} {dhit:3d}/{len(f57_distinct):<3d} | {pcos:7.4f}"
            )
        if rd == "ZL":
            print("-" * len(hdr))

    # Print which distinctive f57v words appear uniquely or strongly enriched in H1 (A) vs H2/H3 (B)
    print("\nDistinctive f57v words: Hand-1 (Currier A) vs Hand-2 (Bio/Herbal B) vs Hand-3 (Stars B) token counts (ZL):")
    hc = {}
    for h in ("1", "2", "3", "4", "5"):
        hc[h] = Counter(wd for f in hands_zl[h] for par in f["paras"] for ln in par for wd in ln["words"])
    matched = [(sum(hc[h][wd] for h in ("1", "2", "3", "4", "5")), wd) for wd in f57_distinct]
    matched.sort(reverse=True)
    for tot, wd in matched[:20]:
        if tot == 0:
            continue
        rn_lbl = "".join(r for r in ("1", "3", "4") if wd in f57_by_ring[r])
        print(
            f"  R{rn_lbl:2s} {wd:12s} (tot={tot:3d}): H1={hc['1'][wd]:3d}  H2={hc['2'][wd]:3d}  "
            f"H3={hc['3'][wd]:3d}  H4={hc['4'][wd]:2d}  H5={hc['5'][wd]:2d}"
        )


def main():
    print("=" * 116)
    print("M95: PART 1 — SURGICAL DISSECTION OF `B_AC1` (BODY ADJACENCY WAVE) ON BLIND EVEN CURRIER B (ZL + IT)")
    print("=" * 116)

    b_zl_brk = load_currier_b_with_breaks("zl")
    b_it_brk = load_currier_b_with_breaks("it")
    odd_zl = [f for f in b_zl_brk if f["idx"] % 2 == 1]
    even_zl = [f for f in b_zl_brk if f["idx"] % 2 == 0]
    even_it = [f for f in b_it_brk if f["idx"] % 2 == 0]

    tbl_zl = build_scoring_tables(odd_zl)
    odd_it = [f for f in b_it_brk if f["idx"] % 2 == 1]
    tbl_it = build_scoring_tables(odd_it)

    plant_burst = build_plant_rarity_burst(even_zl, tbl_zl, seed=9501)
    m66_even = [f for f in wrap_plain_as_brk(m77_mod.build_m66_codex_as_folios(9566)) if f["idx"] % 2 == 0]

    # 1A: Spatial isolation of C1_SEAM_RANK across M1..M4
    print("\n--- 1A. Spatial Isolation of `C1_SEAM_RANK` lag-1 (100x within-para exact-prev-E+ch/sh shuffle) ---")
    hdr1 = f"{'Corpus':18s} | {'M1_ALL_BODY':>16s} | {'M2_NO_EDGE':>16s} | {'M3_NO_EDG_BRK':>16s} | {'M4_POS_MATCH':>16s}"
    print(hdr1)
    print("-" * len(hdr1))
    test_sets = [
        ("PLANT_RAR_BURST", plant_burst, tbl_zl),
        ("M66_0PT_EVEN",    m66_even,    tbl_zl),
        ("CURRIER_B_ZL_EV", even_zl,     tbl_zl),
        ("CURRIER_B_IT_EV", even_it,     tbl_it),
    ]
    for name, data, tbl in test_sets:
        cols = []
        for mm in ("M1_ALL_BODY", "M2_NO_EDGE", "M3_NO_EDGE_NO_BRK", "M4_POS_MATCHED"):
            _, ex, p, n = eval_ac_dissection(data, tbl, mm, comp_idx=0, lag=1, n_perm=100, seed=9511)
            cols.append(f"{ex:+.4f} ({p:3d}/100)")
        print(f"{name:18s} | {cols[0]:>16s} | {cols[1]:>16s} | {cols[2]:>16s} | {cols[3]:>16s}")

    # 1B: Component Decomposition on clean BODY_INTERIOR (`M3_NO_EDGE_NO_BRK`)
    print("\n--- 1B. Component Decomposition on Clean BODY_INTERIOR (`M3_NO_EDGE_NO_BRK`, lag-1, 100x perm) ---")
    hdr2 = (
        f"{'Corpus':18s} | {'C1_SeamRank':>16s} | {'C2_UniRarity':>16s} | "
        f"{'C3_WordLen':>16s} | {'C4_PureSeamSurp':>16s}"
    )
    print(hdr2)
    print("-" * len(hdr2))
    for name, data, tbl in test_sets:
        cols = []
        for ci in range(4):
            _, ex, p, n = eval_ac_dissection(data, tbl, "M3_NO_EDGE_NO_BRK", comp_idx=ci, lag=1, n_perm=100, seed=9520 + ci)
            cols.append(f"{ex:+.4f} ({p:3d}/100)")
        print(f"{name:18s} | {cols[0]:>16s} | {cols[1]:>16s} | {cols[2]:>16s} | {cols[3]:>16s}")

    # 1C: Lag Profile (lag=1, 2, 3, 4 within-line + cross-line mean r) on clean BODY_INTERIOR
    print("\n--- 1C. Lag Profile on Clean BODY_INTERIOR (`M3_NO_EDGE_NO_BRK`, 100x perm, ZL + IT) ---")
    comp_names = ("C1_SeamRank", "C2_UniRarity", "C3_WordLen", "C4_PureSeamSurp")
    hdr3 = f"{'Comp (Rd)':18s} | {'Lag+1':>15s} | {'Lag+2':>15s} | {'Lag+3':>15s} | {'Lag+4':>15s} | {'CrossLine':>15s}"
    print(hdr3)
    print("-" * len(hdr3))
    for ci, cname in enumerate(comp_names):
        for rd, data, tbl in (("ZL", even_zl, tbl_zl), ("IT", even_it, tbl_it)):
            cells = []
            for lg in (1, 2, 3, 4):
                _, ex, p, _ = eval_ac_dissection(data, tbl, "M3_NO_EDGE_NO_BRK", comp_idx=ci, lag=lg, n_perm=100, seed=9530 + lg)
                cells.append(f"{ex:+.4f}({p:2d})")
            _, cex, cp, _ = eval_cross_line_ac(data, tbl, comp_idx=ci, n_perm=100, seed=9540 + ci)
            cells.append(f"{cex:+.4f}({cp:2d})")
            print(f"{cname[:12]+'('+rd+')':18s} | {cells[0]:>15s} | {cells[1]:>15s} | {cells[2]:>15s} | {cells[3]:>15s} | {cells[4]:>15s}")

    print("\n--- 1D. Microscopy of Sharp Lag+1 `C3_WordLen` & `C2_UniRarity|Len` (BODY_INTERIOR, 100x perm) ---")
    eval_len_microscopy(m66_even, tbl_zl, "M66_0PT_EVEN", n_perm=100, seed=9588)
    eval_len_microscopy(even_zl,  tbl_zl, "CURRIER_B_ZL", n_perm=100, seed=9588)
    eval_len_microscopy(even_it,  tbl_it, "CURRIER_B_IT", n_perm=100, seed=9588)

    inspect_top_interior_bursts(even_zl, tbl_zl)

    # PART 2A: All 5 Davis Scribal Hands (H1..H5, ZL + IT) on Clean BODY_INTERIOR (`M3_NO_EDGE_NO_BRK`)
    print("\n" + "=" * 116)
    print("PART 2A: CLEAN BODY_INTERIOR WAVE (C1..C4, lag-1) ACROSS ALL 5 DAVIS SCRIBAL HANDS (H1-H5, ZL + IT)")
    print("=" * 116)
    hands_zl = m87_mod.load_by_hand_with_breaks("zl")
    hands_it = m87_mod.load_by_hand_with_breaks("it")

    # Build hand-specific unigram/seam scorer on each hand's own ODD folios (or full hand for H4/H5 tiny N,
    # using ODD split for H1/H2/H3 so there is zero train/test leakage!)
    hdr4 = (
        f"{'Hand (Rd)':12s} {'N_pr':>5s} | {'C1_SeamRank':>16s} | {'C2_UniRarity':>16s} | "
        f"{'C3_WordLen':>16s} | {'C4_PureSeamSurp':>16s}"
    )
    print(hdr4)
    print("-" * len(hdr4))
    for rd, hdict in (("ZL", hands_zl), ("IT", hands_it)):
        for h in ("1", "2", "3", "4", "5"):
            fols = hdict[h]
            if len(fols) >= 12:
                tr = [f for f in fols if f["idx"] % 2 == 1]
                te = [f for f in fols if f["idx"] % 2 == 0]
            else:
                tr = fols
                te = fols
            htbl = build_scoring_tables(tr)
            cols = []
            npairs = 0
            for ci in range(4):
                _, ex, p, n = eval_ac_dissection(te, htbl, "M3_NO_EDGE_NO_BRK", comp_idx=ci, lag=1, n_perm=100, seed=9550 + ci)
                cols.append(f"{ex:+.4f} ({p:3d}/100)")
                if ci == 0:
                    npairs = n
            print(f"H{h} ({rd})      {npairs:5d} | {cols[0]:>16s} | {cols[1]:>16s} | {cols[2]:>16s} | {cols[3]:>16s}")
        if rd == "ZL":
            print("-" * len(hdr4))

    # PART 2B: Literal f57v vocabulary alignment across all 5 hands
    eval_f57v_vs_five_hands(hands_zl, hands_it)


if __name__ == "__main__":
    main()
