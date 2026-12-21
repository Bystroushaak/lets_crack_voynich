#!/usr/bin/env python3
"""
I644: Pair-level substitution inversion on physical f57v Rings 1, 3, 4
(RemoteFox's inverze_substituci, 11 Oct 2026: "what was substituted is no longer
in the text, and they are pairs").

Follows data/results/2026-12-21_pair_substitution_inversion/plan.md (seed 20261221).
Directly loads physical f57v items via box.sources.wheel.glyphs and canonical
manuscript tokens via box.sources.pages.
"""

from __future__ import annotations

import csv
import math
import pathlib
import random
import re
import sys
import time
from collections import Counter, defaultdict

import numpy as np

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from box.sources import pages, wheel  # noqa: E402

OUT_DIR = pathlib.Path(__file__).resolve().parent
SEED = 20261221
N_DRAWS = 200
HOLE_OE_THRESH = 0.25
ORD_OE_THRESH = 0.50
MIN_REPL_TOKENS = 5

PLANT_REWRITES = {
    ("k", "e"): ("l", "s"),
    ("o", "k"): ("r", "s"),
    ("o", "t"): ("d", "s"),
    ("o", "d"): ("m", "o"),
    ("e", "o"): ("f", "y"),
    ("e", "y"): ("p", "s"),
    ("d", "ar"): ("s", "m"),
    ("ch", "e"): ("y", "r"),
}


def is_written_unit(u: str) -> bool:
    if not u or u.startswith("@") or u in ("v", "x", "?"):
        return False
    return True


def folio_parity(name: str) -> str | None:
    m = re.search(r"(\d+)", str(name))
    if not m:
        return None
    return "ODD" if (int(m.group(1)) % 2) == 1 else "EVEN"


def first_units(wd) -> tuple[str, ...]:
    out = []
    for pos in wd.units:
        if pos and pos[0]:
            out.extend(str(x) for x in pos[0])
    return tuple(out)


def load_wheel_items() -> list[dict]:
    """Load all physical items on Rings 1, 3, 4 from box.sources.wheel.glyphs."""
    items = []
    for r in (1, 3, 4):
        for g in wheel.glyphs(r):
            us = tuple(str(u.eva) for u in g.units)
            items.append({"ring": r, "text": g.text, "units": us, "L": len(us)})
    return items


def load_manuscript_data(reading: str, parity: str = "FULL") -> dict:
    """
    Load all non-f57v loci (paragraphs + labels + circles/radii where available)
    via box.sources.pages, matching I194's full-book scope, plus line-adjacent
    cross-space unit transitions from paragraphs.
    """
    word_counts = Counter()
    cross_bg = Counter()

    for kind in ("P", "L", "C", "R"):
        try:
            txt = pages(reading=reading, kind=kind)
        except Exception:
            continue
        for pg in txt:
            if pg.name == "f57v":
                continue
            par = folio_parity(pg.name)
            if parity == "ODD" and par != "ODD":
                continue
            if parity == "EVEN" and par != "EVEN":
                continue
            for pa in pg.paragraphs:
                for ln in pa:
                    prev_last = None
                    for wd in ln:
                        us = first_units(wd)
                        if not us:
                            continue
                        word_counts[us] += 1
                        if kind == "P" and prev_last is not None:
                            cross_bg[(prev_last, us[0])] += 1
                        prev_last = us[-1]

    return build_stats_from_word_counts(word_counts, cross_bg)


def build_stats_from_word_counts(word_counts: Counter, cross_bg: Counter) -> dict:
    """Compute unigrams, within-word bigrams, OE ratios, and O(1) L+Z+R index."""
    uni = Counter()
    in_bg = Counter()
    for us, cnt in word_counts.items():
        for u in us:
            uni[u] += cnt
        for a, b in zip(us, us[1:]):
            in_bg[(a, b)] += cnt

    tot_u = max(1, sum(uni.values()))
    tot_in = max(1, sum(in_bg.values()))
    tot_cr = max(1, sum(cross_bg.values()))

    # Build O(1) replacement index: (L_tuple, R_tuple) -> Counter(Z_tuple) for |Z| in {0, 1, 2}
    lr_index: dict[tuple[tuple[str, ...], tuple[str, ...]], Counter] = defaultdict(Counter)
    for us, cnt in word_counts.items():
        n = len(us)
        for i in range(n + 1):
            L = us[:i]
            for zlen in (0, 1, 2):
                j = i + zlen
                if j > n:
                    continue
                R = us[j:]
                if len(L) + len(R) < 1:
                    continue
                Z = us[i:j]
                lr_index[(L, R)][Z] += cnt

    # Group written book types by canonical unit length
    types_by_len: dict[int, list[tuple[str, ...]]] = defaultdict(list)
    for us in word_counts:
        if len(us) >= 2 and all(is_written_unit(u) for u in us):
            types_by_len[len(us)].append(us)

    return {
        "word_counts": word_counts,
        "uni": uni,
        "in_bg": in_bg,
        "cross_bg": cross_bg,
        "tot_u": tot_u,
        "tot_in": tot_in,
        "tot_cr": tot_cr,
        "lr_index": lr_index,
        "types_by_len": types_by_len,
    }


def pair_oe(a: str, b: str, stats: dict) -> tuple[float, int, float]:
    obs = stats["in_bg"].get((a, b), 0)
    exp = (stats["uni"].get(a, 0) * stats["uni"].get(b, 0)) / float(stats["tot_u"])
    oe = (obs + 0.5) / (exp + 0.5)
    return oe, obs, exp


def written_pairs_of_items(items: list[dict]) -> list[tuple[str, str]]:
    out = []
    for it in items:
        us = it["units"]
        for a, b in zip(us, us[1:]):
            if is_written_unit(a) and is_written_unit(b):
                out.append((a, b))
    return out


# ---------------------------------------------------------------------------
# Part 1: Enrichment of Book-Suppressed 2-Unit Pairs on Physical f57v
# ---------------------------------------------------------------------------

def score_part1_items(items: list[dict], stats: dict) -> dict:
    pairs = written_pairs_of_items(items)
    if not pairs:
        return {"n_pairs": 0, "mean_log_oe": 0.0, "hole_frac_025": 0.0}
    log_oes = []
    n_holes = 0
    for a, b in pairs:
        oe, _, _ = pair_oe(a, b, stats)
        log_oes.append(math.log2(oe))
        if oe < HOLE_OE_THRESH:
            n_holes += 1
    return {
        "n_pairs": len(pairs),
        "mean_log_oe": float(np.mean(log_oes)),
        "hole_frac_025": n_holes / len(pairs),
    }


def shuffle_wheel_units_global(items: list[dict], rng: random.Random) -> list[dict]:
    """Permute all units across multi-unit items (len >= 2), preserving exact item lengths & wheel unigram multiset."""
    multi = [it for it in items if it["L"] >= 2]
    pool = [u for it in multi for u in it["units"]]
    rng.shuffle(pool)
    out = []
    pos = 0
    for it in multi:
        L = it["L"]
        out.append({"ring": it["ring"], "text": "", "units": tuple(pool[pos : pos + L]), "L": L})
        pos += L
    return out


def sample_book_types_like_wheel(items: list[dict], stats: dict, rng: random.Random) -> list[dict]:
    """Draw a length-matched random sample of unique written manuscript word types."""
    multi_lens = [it["L"] for it in items if it["L"] >= 2]
    tmap = stats["types_by_len"]
    avail_lens = sorted(tmap.keys())
    out = []
    for L in multi_lens:
        cand = tmap.get(L)
        if not cand:
            best_L = min(avail_lens, key=lambda x: abs(x - L))
            cand = tmap[best_L]
        us = cand[rng.randrange(len(cand))]
        out.append({"ring": 0, "text": "".join(us), "units": us, "L": len(us)})
    return out


def build_planted_hole_wheel(items: list[dict], stats: dict, inject_frac: float, seed: int) -> list[dict]:
    """
    Part 1 synthetic plant: start from length-matched real manuscript word types
    and inject one genuine book-suppressed written pair (OE < 0.10) into inject_frac
    of multi-unit items.
    """
    rng = random.Random(seed)
    base = sample_book_types_like_wheel(items, stats, rng)
    # Build pool of genuine book-suppressed written pairs (OE < 0.10, both units freq >= 50)
    freq_u = [u for u, c in stats["uni"].items() if is_written_unit(u) and c >= 50]
    hole_pool = []
    for a in freq_u:
        for b in freq_u:
            oe, _, exp = pair_oe(a, b, stats)
            if oe < 0.10 and exp >= 10.0:
                hole_pool.append((a, b))
    n_inject = int(round(inject_frac * len(base)))
    idxs = list(range(len(base)))
    rng.shuffle(idxs)
    for idx in idxs[:n_inject]:
        us = list(base[idx]["units"])
        a, b = hole_pool[rng.randrange(len(hole_pool))]
        pos = rng.randrange(len(us) - 1)
        us[pos] = a
        us[pos + 1] = b
        base[idx]["units"] = tuple(us)
    return base


def run_part1(items: list[dict], stats: dict, seed: int) -> dict:
    obs = score_part1_items(items, stats)
    rng = random.Random(seed)
    bt_log, bt_hf = [], []
    wu_log, wu_hf = [], []
    for _ in range(N_DRAWS):
        b_it = sample_book_types_like_wheel(items, stats, rng)
        sb = score_part1_items(b_it, stats)
        bt_log.append(sb["mean_log_oe"])
        bt_hf.append(sb["hole_frac_025"])

        w_it = shuffle_wheel_units_global(items, rng)
        sw = score_part1_items(w_it, stats)
        wu_log.append(sw["mean_log_oe"])
        wu_hf.append(sw["hole_frac_025"])

    return {
        "n_pairs": obs["n_pairs"],
        "mean_log_oe": obs["mean_log_oe"],
        "bt_log_mean": float(np.mean(bt_log)),
        "bt_wins_log_low": int(sum(obs["mean_log_oe"] < x for x in bt_log)),
        "wu_log_mean": float(np.mean(wu_log)),
        "wu_wins_log_low": int(sum(obs["mean_log_oe"] < x for x in wu_log)),
        "hole_frac_025": obs["hole_frac_025"],
        "bt_hf_mean": float(np.mean(bt_hf)),
        "bt_wins_hf_hi": int(sum(obs["hole_frac_025"] > x for x in bt_hf)),
        "wu_hf_mean": float(np.mean(wu_hf)),
        "wu_wins_hf_hi": int(sum(obs["hole_frac_025"] > x for x in wu_hf)),
    }


# ---------------------------------------------------------------------------
# Part 2: Direct Pair-Substitution Inversion (XY -> Z Stability & Consistency)
# ---------------------------------------------------------------------------

def lookup_replacements(L: tuple[str, ...], XY: tuple[str, str], R: tuple[str, ...], stats: dict) -> Counter:
    """Return Counter of Z (|Z| in 0..2, Z != XY) matching L + Z + R in manuscript."""
    raw = stats["lr_index"].get((L, R))
    if not raw:
        return Counter()
    out = Counter()
    for z, c in raw.items():
        if z != XY:
            out[z] = c
    return out


def context_stability(repls: Counter) -> tuple[int, float, tuple[str, ...] | None]:
    tot = sum(repls.values())
    if tot == 0:
        return 0, 0.0, None
    top_z, top_c = repls.most_common(1)[0]
    return tot, top_c / tot, top_z


def dist_cosine(c1: Counter, c2: Counter) -> float:
    n1 = math.sqrt(sum(v * v for v in c1.values()))
    n2 = math.sqrt(sum(v * v for v in c2.values()))
    if n1 == 0.0 or n2 == 0.0:
        return 0.0
    if len(c1) <= len(c2):
        dot = sum(v * c2.get(k, 0) for k, v in c1.items())
    else:
        dot = sum(v * c1.get(k, 0) for k, v in c2.items())
    return dot / (n1 * n2)


def cross_item_consistency(ctxs: list[dict], pair_labels: list[tuple[str, str]]) -> tuple[float, int]:
    """Mean pairwise cosine similarity of replacement distributions among contexts sharing the same XY."""
    by_xy = defaultdict(list)
    for c, xy in zip(ctxs, pair_labels):
        by_xy[xy].append(c["repls"])
    sims = []
    n_rep_pairs = 0
    for xy, rlist in by_xy.items():
        if len(rlist) < 2:
            continue
        n_rep_pairs += 1
        for i in range(len(rlist)):
            for j in range(i + 1, len(rlist)):
                sims.append(dist_cosine(rlist[i], rlist[j]))
    return (float(np.mean(sims)) if sims else 0.0), n_rep_pairs


def rewrite_manuscript_with_pair_sub(
    word_counts: Counter,
    cross_bg: Counter,
    rewrites: dict[tuple[str, str], tuple[str, str]],
    rewrite_frac: float,
    seed: int,
) -> dict:
    """
    End-to-end simulation of RemoteFox's 11 Oct pair-inversion hypothesis:
    Rewrites occurrences of chosen wheel pairs XY -> Z*(XY) in rewrite_frac of
    matching tokens, turning XY into genuine book holes whose true inverse is Z*.
    """
    rng = random.Random(seed)
    new_wc = Counter()
    for us, cnt in word_counts.items():
        # Check if word contains any target pair
        n = len(us)
        out_u = []
        i = 0
        changed = False
        while i < n:
            if i + 1 < n and (us[i], us[i + 1]) in rewrites:
                out_u.extend(rewrites[(us[i], us[i + 1])])
                i += 2
                changed = True
            else:
                out_u.append(us[i])
                i += 1
        if not changed:
            new_wc[us] += cnt
        else:
            rewr = tuple(out_u)
            if rewrite_frac >= 0.9999:
                new_wc[rewr] += cnt
            else:
                # Split tokens deterministically/binomially
                n_rew = sum(1 for _ in range(cnt) if rng.random() < rewrite_frac)
                if n_rew > 0:
                    new_wc[rewr] += n_rew
                if cnt - n_rew > 0:
                    new_wc[us] += (cnt - n_rew)
    return build_stats_from_word_counts(new_wc, cross_bg)


def run_part2(items: list[dict], stats: dict, min_len: int, seed: int) -> tuple[dict, list[dict]]:
    """
    Extract all written wheel pair contexts (len >= min_len), split into:
      - hole_ctxs: OE < HOLE_OE_THRESH and repl_tokens >= MIN_REPL_TOKENS
      - ord_ctxs:  OE >= ORD_OE_THRESH and repl_tokens >= MIN_REPL_TOKENS
    Compare hole_ctxs against:
      - 200x ORDINARY_WHEEL_CTRL (length-matched draws from ord_ctxs)
      - 200x BOOK_PAIR_CTRL (exact (|L|, |R|)-matched pair contexts from book types)
      - 200x PAIR_LABEL_PERM (for CROSS_ITEM_CONSIST)
    """
    hole_ctxs = []
    ord_ctxs = []
    all_hole_records = []

    for it in items:
        if it["L"] < min_len:
            continue
        us = it["units"]
        for i in range(len(us) - 1):
            a, b = us[i], us[i + 1]
            if not (is_written_unit(a) and is_written_unit(b)):
                continue
            oe, obs, exp = pair_oe(a, b, stats)
            L, R = us[:i], us[i + 2 :]
            repls = lookup_replacements(L, (a, b), R, stats)
            tot, top1, top_z = context_stability(repls)
            rec = {
                "ring": it["ring"],
                "item": it["text"],
                "L_item": it["L"],
                "pair": (a, b),
                "L": L,
                "R": R,
                "len_L": len(L),
                "len_R": len(R),
                "ctx_len": len(L) + len(R),
                "oe": oe,
                "obs": obs,
                "exp": exp,
                "repl_tot": tot,
                "top1_share": top1,
                "top_z": "+".join(top_z) if top_z else "Ø",
                "repls": repls,
                "top3": "; ".join(f"{'+'.join(z) if z else 'Ø'}:{c}" for z, c in repls.most_common(3)),
            }
            if oe < HOLE_OE_THRESH:
                all_hole_records.append(rec)
                if tot >= MIN_REPL_TOKENS:
                    hole_ctxs.append(rec)
            elif oe >= ORD_OE_THRESH and tot >= MIN_REPL_TOKENS:
                ord_ctxs.append(rec)

    n_h = len(hole_ctxs)
    if n_h == 0:
        return {"n_hole_ctxs": 0, "n_ord_ctxs": len(ord_ctxs)}, all_hole_records

    obs_top1 = float(np.mean([c["top1_share"] for c in hole_ctxs]))
    obs_s70 = sum(1 for c in hole_ctxs if c["top1_share"] >= 0.70) / n_h
    h_labels = [c["pair"] for c in hole_ctxs]
    obs_cons, n_rep_xy = cross_item_consistency(hole_ctxs, h_labels)

    # Build length-matched pools for ORDINARY_WHEEL_CTRL
    ord_by_lr = defaultdict(list)
    ord_by_cl = defaultdict(list)
    for c in ord_ctxs:
        ord_by_lr[(c["len_L"], c["len_R"])].append(c)
        ord_by_cl[c["ctx_len"]].append(c)
    ord_pools = []
    for c in hole_ctxs:
        p = ord_by_lr.get((c["len_L"], c["len_R"]))
        if not p:
            p = ord_by_cl.get(c["ctx_len"])
        if not p:
            p = ord_ctxs
        ord_pools.append(p)

    # Build exact (|L|, |R|)-matched pool from manuscript word types (BOOK_PAIR_CTRL)
    needed_lrs = {(c["len_L"], c["len_R"]) for c in hole_ctxs}
    book_by_lr = defaultdict(list)
    for us in stats["word_counts"]:
        L_u = len(us)
        if L_u < min_len or not all(is_written_unit(u) for u in us):
            continue
        for i in range(L_u - 1):
            ll, lr = i, L_u - i - 2
            if (ll, lr) not in needed_lrs:
                continue
            L_t, R_t = us[:i], us[i + 2 :]
            repls = lookup_replacements(L_t, (us[i], us[i + 1]), R_t, stats)
            tot, top1, _ = context_stability(repls)
            if tot >= MIN_REPL_TOKENS:
                book_by_lr[(ll, lr)].append(top1)
    book_pools = []
    for c in hole_ctxs:
        bp = book_by_lr.get((c["len_L"], c["len_R"]))
        if not bp:
            bp = [x for vals in book_by_lr.values() for x in vals]
        book_pools.append(bp)

    rng = random.Random(seed)
    ord_t1, ord_s70 = [], []
    bk_t1, bk_s70 = [], []
    perm_cons = []

    for _ in range(N_DRAWS):
        # ORDINARY_WHEEL_CTRL
        if ord_ctxs:
            draws = [p[rng.randrange(len(p))] for p in ord_pools]
            ord_t1.append(float(np.mean([d["top1_share"] for d in draws])))
            ord_s70.append(sum(1 for d in draws if d["top1_share"] >= 0.70) / n_h)
        # BOOK_PAIR_CTRL
        if book_pools and book_pools[0]:
            bdraws = [p[rng.randrange(len(p))] for p in book_pools]
            bk_t1.append(float(np.mean(bdraws)))
            bk_s70.append(sum(1 for x in bdraws if x >= 0.70) / n_h)
        # PAIR_LABEL_PERM for CROSS_ITEM_CONSIST
        if n_rep_xy >= 1:
            pl = list(h_labels)
            rng.shuffle(pl)
            pc, _ = cross_item_consistency(hole_ctxs, pl)
            perm_cons.append(pc)

    res = {
        "n_hole_all": len(all_hole_records),
        "n_hole_ctxs": n_h,
        "n_ord_ctxs": len(ord_ctxs),
        "n_rep_xy": n_rep_xy,
        "mean_top1": obs_top1,
        "ord_t1_mean": float(np.mean(ord_t1)) if ord_t1 else 0.0,
        "ord_w_t1": int(sum(obs_top1 > x for x in ord_t1)),
        "bk_t1_mean": float(np.mean(bk_t1)) if bk_t1 else 0.0,
        "bk_w_t1": int(sum(obs_top1 > x for x in bk_t1)),
        "stable70": obs_s70,
        "ord_s70_mean": float(np.mean(ord_s70)) if ord_s70 else 0.0,
        "ord_w_s70": int(sum(obs_s70 > x for x in ord_s70)),
        "bk_s70_mean": float(np.mean(bk_s70)) if bk_s70 else 0.0,
        "bk_w_s70": int(sum(obs_s70 > x for x in bk_s70)),
        "cross_cons": obs_cons,
        "perm_cons_mean": float(np.mean(perm_cons)) if perm_cons else 0.0,
        "perm_w_cons": int(sum(obs_cons > x for x in perm_cons)),
    }
    return res, all_hole_records


# ---------------------------------------------------------------------------
# Part 3: Hidden Word-Boundary / Cross-Space Seam Reading of Wheel Holes
# ---------------------------------------------------------------------------

def score_part3_holes(items: list[dict], stats: dict) -> dict:
    """Evaluate cross-space seam enrichment on written wheel holes (OE < 0.25)."""
    eps = 1e-5
    tot_in = float(stats["tot_in"])
    tot_cr = float(stats["tot_cr"])
    ratios = []
    n_dom = 0
    for a, b in written_pairs_of_items(items):
        oe, obs_in, _ = pair_oe(a, b, stats)
        if oe >= HOLE_OE_THRESH:
            continue
        obs_cr = stats["cross_bg"].get((a, b), 0)
        r_in = obs_in / tot_in
        r_cr = obs_cr / tot_cr
        ratios.append(math.log2((r_cr + eps) / (r_in + eps)))
        if r_cr > 3.0 * r_in and obs_cr >= 10:
            n_dom += 1
    if not ratios:
        return {"n_holes": 0, "mean_log_cr": 0.0, "seam_dom_frac": 0.0}
    return {
        "n_holes": len(ratios),
        "mean_log_cr": float(np.mean(ratios)),
        "seam_dom_frac": n_dom / len(ratios),
    }


def build_planted_space_wheel(items: list[dict], reading: str, concat_frac: float, seed: int) -> list[dict]:
    """
    Part 3 synthetic plant: build wheels of the exact R1, R3, R4 length distribution
    by concatenating real adjacent manuscript words (w_i + w_{i+1}) across spaces in
    concat_frac of len>=4 items (and real book types for the rest).
    """
    rng = random.Random(seed)
    adj_by_len = defaultdict(list)
    word_by_len = defaultdict(list)
    for pg in pages(reading=reading, kind="P"):
        if pg.name == "f57v":
            continue
        for pa in pg.paragraphs:
            for ln in pa:
                seq = [first_units(wd) for wd in ln]
                for us in seq:
                    if len(us) >= 2 and all(is_written_unit(u) for u in us):
                        word_by_len[len(us)].append(us)
                for u1, u2 in zip(seq, seq[1:]):
                    if u1 and u2 and all(is_written_unit(u) for u in u1 + u2):
                        comb = u1 + u2
                        if 3 <= len(comb) <= 10:
                            adj_by_len[len(comb)].append(comb)

    out = []
    for it in items:
        L = it["L"]
        if L < 2:
            continue
        if L >= 4 and rng.random() < concat_frac and adj_by_len.get(L):
            us = adj_by_len[L][rng.randrange(len(adj_by_len[L]))]
        else:
            cand = word_by_len.get(L) or word_by_len[min(word_by_len, key=lambda x: abs(x - L))]
            us = cand[rng.randrange(len(cand))]
        out.append({"ring": it["ring"], "text": "".join(us), "units": us, "L": len(us)})
    return out


def run_part3(items: list[dict], stats: dict, seed: int) -> dict:
    obs = score_part3_holes(items, stats)
    rng = random.Random(seed)
    null_cr, null_dom = [], []
    for _ in range(N_DRAWS):
        w_sh = shuffle_wheel_units_global(items, rng)
        s = score_part3_holes(w_sh, stats)
        null_cr.append(s["mean_log_cr"])
        null_dom.append(s["seam_dom_frac"])
    return {
        "n_holes": obs["n_holes"],
        "mean_log_cr": obs["mean_log_cr"],
        "wu_cr_mean": float(np.mean(null_cr)),
        "wu_w_cr": int(sum(obs["mean_log_cr"] > x for x in null_cr)),
        "seam_dom_frac": obs["seam_dom_frac"],
        "wu_dom_mean": float(np.mean(null_dom)),
        "wu_w_dom": int(sum(obs["seam_dom_frac"] > x for x in null_dom)),
    }


# ---------------------------------------------------------------------------
# Startup sanity checks (100% pass required before main run)
# ---------------------------------------------------------------------------

def run_sanity_checks(items: list[dict], zl_stats: dict) -> None:
    print("=== STARTUP SANITY CHECKS ===")

    # Check 1: Physical f57v inventory
    n_all = len(items)
    n2 = sum(it["L"] >= 2 for it in items)
    n3 = sum(it["L"] >= 3 for it in items)
    n4 = sum(it["L"] >= 4 for it in items)
    p3 = sum(it["L"] - 1 for it in items if it["L"] >= 3)
    p4 = sum(it["L"] - 1 for it in items if it["L"] >= 4)
    print(f"  [Check 1] Physical f57v R1,R3,R4: items={n_all} (len>=2:{n2}, >=3:{n3}, >=4:{n4}); pair ctxs >=3:{p3}, >=4:{p4}.")
    assert (n_all, n2, n3, n4, p3, p4) == (118, 55, 44, 30, 141, 113)

    # Check 2: Fast lr_index vs brute-force scan over all manuscript types on 50 contexts
    ctxs = []
    for it in items:
        if it["L"] >= 4:
            us = it["units"]
            for i in range(len(us) - 1):
                ctxs.append((us[:i], (us[i], us[i + 1]), us[i + 2 :]))
    rng = random.Random(SEED)
    sample_ctxs = rng.sample(ctxs, min(50, len(ctxs)))
    mismatches = 0
    for L, XY, R in sample_ctxs:
        fast = lookup_replacements(L, XY, R, zl_stats)
        brute = Counter()
        ll, lr = len(L), len(R)
        for wus, cnt in zl_stats["word_counts"].items():
            nw = len(wus)
            if ll + lr <= nw <= ll + lr + 2:
                if wus[:ll] == L and (lr == 0 or wus[nw - lr :] == R):
                    z = wus[ll : nw - lr if lr else nw]
                    if z != XY:
                        brute[z] += cnt
        if fast != brute:
            mismatches += 1
    print(f"  [Check 2] Indexed L+Z+R lookup vs brute-force scan (50 wheel contexts): mismatches={mismatches}")
    assert mismatches == 0

    # Check 3: Structural null invariants
    bt = sample_book_types_like_wheel(items, zl_stats, rng)
    wu = shuffle_wheel_units_global(items, rng)
    orig_multi_lens = sorted(it["L"] for it in items if it["L"] >= 2)
    orig_multi_uni = Counter(u for it in items if it["L"] >= 2 for u in it["units"])
    assert sorted(it["L"] for it in bt) == orig_multi_lens
    assert sorted(it["L"] for it in wu) == orig_multi_lens
    assert Counter(u for it in wu for u in it["units"]) == orig_multi_uni
    print("  [Check 3] BOOK_TYPE_SAMPLE & WHEEL_UNIT_SHUF structural invariants verified 100%.")
    print("  ALL 3 STARTUP SANITY CHECKS PASSED 100%.\n")


# ---------------------------------------------------------------------------
# Static 3-panel SVG diagram
# ---------------------------------------------------------------------------

def write_svg_diagram(
    p1_zl: dict,
    p1_it: dict,
    p2_zl: dict,
    p2_it: dict,
    p2_plant: dict,
    hole_details: list[dict],
    out_path: pathlib.Path,
) -> None:
    W, H = 1220, 470
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        "<style>",
        '  text { font-family: "DejaVu Sans", Arial, sans-serif; fill: #222; }',
        "  .title { font-size: 16px; font-weight: bold; }",
        "  .sub { font-size: 11px; fill: #555; }",
        "  .panel { font-size: 13px; font-weight: bold; }",
        "  .lbl { font-size: 10px; fill: #444; }",
        "  .grid { stroke: #e5e8ec; stroke-width: 1; }",
        "  .axis { stroke: #666; stroke-width: 1.2; }",
        "</style>",
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fcfcfd"/>',
        '<text x="20" y="28" class="title">I644: Pair-Level Substitution Inversion on Physical f57v Rings 1, 3, 4 (inverze_substituci)</text>',
        '<text x="20" y="45" class="sub">Canonical wheel alphabet (CANON) across ZL &amp; IT: (A) hole enrichment, (B) pair-replacement stability vs. end-to-end plant, (C) cross-space seams</text>',
    ]

    # --- Panel A: Part 1 hole_frac_025 & mean_log_oe comparison ---
    ax, ay, aw, ah = 55, 85, 330, 290
    lines.append(f'<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" fill="#ffffff" stroke="#ccc"/>')
    lines.append(f'<text x="{ax}" y="{ay - 12}" class="panel">A. Share of Book-Suppressed Pairs (OE &lt; 0.25)</text>')
    ymax = 0.60
    for tick in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
        yy = ay + ah - (tick / ymax) * ah
        lines.append(f'<line x1="{ax}" y1="{yy:.1f}" x2="{ax + aw}" y2="{yy:.1f}" class="grid"/>')
        lines.append(f'<text x="{ax - 6}" y="{yy + 3:.1f}" text-anchor="end" class="lbl">{int(100*tick)}%</text>')

    bars_a = [
        ("f57v\nZL", p1_zl["hole_frac_025"], "#d9534f"),
        ("f57v\nIT", p1_it["hole_frac_025"], "#f0ad4e"),
        ("Book\nTypes", p1_zl["bt_hf_mean"], "#0275d8"),
        ("Unit\nShuf", p1_zl["wu_hf_mean"], "#6c757d"),
    ]
    gw = (aw - 20) / len(bars_a)
    for i, (lbl, val, col) in enumerate(bars_a):
        xx = ax + 18 + i * gw
        hh = min(ymax, val) / ymax * ah
        lines.append(f'<rect x="{xx:.1f}" y="{ay + ah - hh:.1f}" width="{gw - 20:.1f}" height="{hh:.1f}" fill="{col}" opacity="0.88"/>')
        lines.append(f'<text x="{xx + (gw - 20)/2:.1f}" y="{ay + ah - hh - 6:.1f}" text-anchor="middle" class="lbl" font-weight="bold">{100*val:.1f}%</text>')
        l1, l2 = lbl.split("\n")
        lines.append(f'<text x="{xx + (gw - 20)/2:.1f}" y="{ay + ah + 14}" text-anchor="middle" class="lbl">{l1}</text>')
        lines.append(f'<text x="{xx + (gw - 20)/2:.1f}" y="{ay + ah + 26}" text-anchor="middle" class="lbl">{l2}</text>')

    # --- Panel B: Part 2 Replacement Stability (len >= 4) ---
    bx, by, bw, bh = 440, 85, 360, 290
    lines.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#ffffff" stroke="#ccc"/>')
    lines.append(f'<text x="{bx}" y="{by - 12}" class="panel">B. Pair-Inversion Stability (len ≥ 4): Top-1 &amp; Cross-Item</text>')
    for tick in (0.2, 0.4, 0.6, 0.8, 1.0):
        yy = by + bh - tick * bh
        lines.append(f'<line x1="{bx}" y1="{yy:.1f}" x2="{bx + bw}" y2="{yy:.1f}" class="grid"/>')
        lines.append(f'<text x="{bx - 6}" y="{yy + 3:.1f}" text-anchor="end" class="lbl">{tick:.1f}</text>')

    grps_b = [
        ("PLANT\n100", p2_plant["mean_top1"], p2_plant["cross_cons"]),
        ("f57v\nZL", p2_zl["mean_top1"], p2_zl["cross_cons"]),
        ("f57v\nIT", p2_it["mean_top1"], p2_it["cross_cons"]),
        ("Ord\nWheel", p2_zl["ord_t1_mean"], p2_zl["perm_cons_mean"]),
        ("Book\nPairs", p2_zl["bk_t1_mean"], 0.0),
    ]
    gw2 = (bw - 16) / len(grps_b)
    bw2 = gw2 * 0.36
    for i, (lbl, v1, v2) in enumerate(grps_b):
        gx = bx + 10 + i * gw2
        h1 = max(0.0, min(1.0, v1)) * bh
        h2 = max(0.0, min(1.0, v2)) * bh
        lines.append(f'<rect x="{gx + 2:.1f}" y="{by + bh - h1:.1f}" width="{bw2:.1f}" height="{h1:.1f}" fill="#0275d8"/>')
        if v2 > 0:
            lines.append(f'<rect x="{gx + 4 + bw2:.1f}" y="{by + bh - h2:.1f}" width="{bw2:.1f}" height="{h2:.1f}" fill="#2ca02c"/>')
        l1, l2 = lbl.split("\n")
        lines.append(f'<text x="{gx + gw2/2:.1f}" y="{by + bh + 14}" text-anchor="middle" class="lbl">{l1}</text>')
        lines.append(f'<text x="{gx + gw2/2:.1f}" y="{by + bh + 26}" text-anchor="middle" class="lbl">{l2}</text>')

    lines.append(f'<rect x="{bx}" y="{by + bh + 42}" width="11" height="10" fill="#0275d8"/>')
    lines.append(f'<text x="{bx + 15}" y="{by + bh + 51}" class="lbl">Mean Top-1 Share</text>')
    lines.append(f'<rect x="{bx + 135}" y="{by + bh + 42}" width="11" height="10" fill="#2ca02c"/>')
    lines.append(f'<text x="{bx + 150}" y="{by + bh + 51}" class="lbl">Cross-Item Consistency</text>')

    # --- Panel C: Scatter of distinct wheel holes: log2(OE) vs log2(cross/within) ---
    cx, cy, cw, ch = 855, 85, 335, 290
    lines.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="#ffffff" stroke="#ccc"/>')
    lines.append(f'<text x="{cx}" y="{cy - 12}" class="panel">C. f57v Suppressed Pairs: Within OE vs. Cross-Space</text>')
    xmin, xmax = -6.2, -1.8
    ymin, ymax_c = -8.0, 6.0

    def x_c(v):
        return cx + 14 + (max(xmin, min(xmax, v)) - xmin) / (xmax - xmin) * (cw - 28)

    def y_c(v):
        return cy + ch - 12 - (max(ymin, min(ymax_c, v)) - ymin) / (ymax_c - ymin) * (ch - 24)

    lines.append(f'<line x1="{cx}" y1="{y_c(0.0):.1f}" x2="{cx + cw}" y2="{y_c(0.0):.1f}" class="axis"/>')
    for yt in (-6, -3, 0, 3, 6):
        lines.append(f'<line x1="{cx}" y1="{y_c(yt):.1f}" x2="{cx + cw}" y2="{y_c(yt):.1f}" class="grid"/>')
        lines.append(f'<text x="{cx - 6}" y="{y_c(yt) + 3:.1f}" text-anchor="end" class="lbl">{yt:+d}</text>')
    for xt in (-6, -5, -4, -3, -2):
        lines.append(f'<line x1="{x_c(xt):.1f}" y1="{cy}" x2="{x_c(xt):.1f}" y2="{cy + ch}" class="grid"/>')
        lines.append(f'<text x="{x_c(xt):.1f}" y="{cy + ch + 14}" text-anchor="middle" class="lbl">{xt}</text>')
    lines.append(f'<text x="{cx + cw/2:.1f}" y="{cy + ch + 30}" text-anchor="middle" class="lbl">log2(within-word OE) — more suppressed left</text>')

    for hd in hole_details:
        xx = x_c(hd["log_oe"])
        yy = y_c(hd["log_cr"])
        col = "#2ca02c" if hd["log_cr"] > 1.58 else "#d9534f"
        lines.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="4" fill="{col}" opacity="0.85"/>')
        lines.append(f'<text x="{xx + 5:.1f}" y="{yy + 3:.1f}" font-size="9" font-weight="bold" fill="{col}">{hd["pair"]}</text>')

    lines.append("</svg>")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_tsv(path: pathlib.Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main() -> None:
    t0 = time.time()
    print("Loading physical f57v R1,R3,R4 items and canonical ZL/IT manuscripts ...")
    wheel_items = load_wheel_items()
    zl_full = load_manuscript_data("zl", "FULL")
    it_full = load_manuscript_data("it", "FULL")
    zl_odd = load_manuscript_data("zl", "ODD")
    zl_even = load_manuscript_data("zl", "EVEN")
    print(
        f"  ZL FULL: {len(zl_full['word_counts'])} types, {sum(zl_full['word_counts'].values())} tokens | "
        f"IT FULL: {len(it_full['word_counts'])} types, {sum(it_full['word_counts'].values())} tokens"
    )

    run_sanity_checks(wheel_items, zl_full)

    # --- PART 1: Enrichment of Book-Suppressed 2-Unit Pairs on f57v ---
    print("=== PART 1: ENRICHMENT OF BOOK-SUPPRESSED 2-UNIT PAIRS ON f57v (200x BT / WU) ===")
    p1_rows = []
    plant_h100 = build_planted_hole_wheel(wheel_items, zl_full, 0.50, SEED + 11)
    plant_h50 = build_planted_hole_wheel(wheel_items, zl_full, 0.25, SEED + 12)
    p1_targets = [
        ("PLANT_HOLE_100", plant_h100, zl_full),
        ("PLANT_HOLE_50", plant_h50, zl_full),
        ("ZL_FULL", wheel_items, zl_full),
        ("IT_FULL", wheel_items, it_full),
        ("ZL_ODD", wheel_items, zl_odd),
        ("ZL_EVEN", wheel_items, zl_even),
    ]
    p1_store = {}
    for idx, (nm, its, st) in enumerate(p1_targets):
        r = run_part1(its, st, SEED + 100 + idx * 11)
        p1_store[nm] = r
        row = {
            "source": nm, "n_pairs": r["n_pairs"],
            "mean_log_oe": f'{r["mean_log_oe"]:+.4f}',
            "bt_log_mean": f'{r["bt_log_mean"]:+.4f}', "bt_w_log_low": r["bt_wins_log_low"],
            "wu_log_mean": f'{r["wu_log_mean"]:+.4f}', "wu_w_log_low": r["wu_wins_log_low"],
            "hole_frac_025": f'{r["hole_frac_025"]:.4f}',
            "bt_hf_mean": f'{r["bt_hf_mean"]:.4f}', "bt_w_hf_hi": r["bt_wins_hf_hi"],
            "wu_hf_mean": f'{r["wu_hf_mean"]:.4f}', "wu_w_hf_hi": r["wu_wins_hf_hi"],
        }
        p1_rows.append(row)
        print(
            f"  {nm:14s} (np={r['n_pairs']:3d}): logOE={r['mean_log_oe']:+.3f} "
            f"[BT:{r['bt_log_mean']:+.3f} w={r['bt_wins_log_low']:3d}, WU:{r['wu_log_mean']:+.3f} w={r['wu_wins_log_low']:3d}] | "
            f"hole25={r['hole_frac_025']:.3f} [BT:{r['bt_hf_mean']:.3f} w={r['bt_wins_hf_hi']:3d}, WU:{r['wu_hf_mean']:.3f} w={r['wu_wins_hf_hi']:3d}]"
        )

    write_tsv(
        OUT_DIR / "hole_enrichment_results.tsv",
        [
            "source", "n_pairs", "mean_log_oe", "bt_log_mean", "bt_w_log_low",
            "wu_log_mean", "wu_w_log_low", "hole_frac_025", "bt_hf_mean", "bt_w_hf_hi",
            "wu_hf_mean", "wu_w_hf_hi",
        ],
        p1_rows,
    )

    # --- PART 2: Direct Pair-Substitution Inversion (XY -> Z) ---
    print("\n=== PART 2: PAIR-SUBSTITUTION INVERSION (XY -> Z, 200x ORD / BOOK / PERM) ===")
    plant_sub100 = rewrite_manuscript_with_pair_sub(zl_full["word_counts"], zl_full["cross_bg"], PLANT_REWRITES, 1.00, SEED + 21)
    plant_sub50 = rewrite_manuscript_with_pair_sub(zl_full["word_counts"], zl_full["cross_bg"], PLANT_REWRITES, 0.90, SEED + 22)

    p2_rows = []
    p2_store = {}
    ctx_export = []
    for min_len in (4, 3):
        print(f"--- Context min_item_len = {min_len} (|L|+|R| >= {min_len - 2}) ---")
        for idx, (nm, st) in enumerate(
            [
                ("PLANT_SUB_100", plant_sub100),
                ("PLANT_SUB_50", plant_sub50),
                ("ZL_FULL", zl_full),
                ("IT_FULL", it_full),
                ("ZL_ODD", zl_odd),
                ("ZL_EVEN", zl_even),
            ]
        ):
            r, recs = run_part2(wheel_items, st, min_len, SEED + 2000 + min_len * 100 + idx * 13)
            p2_store[(min_len, nm)] = r
            if min_len == 4 and nm in ("ZL_FULL", "IT_FULL"):
                for rec in recs:
                    ctx_export.append(
                        {
                            "source": nm, "ring": rec["ring"], "item": rec["item"],
                            "L": "+".join(rec["L"]), "pair": "+".join(rec["pair"]), "R": "+".join(rec["R"]),
                            "oe": f'{rec["oe"]:.4f}', "obs": rec["obs"], "exp": f'{rec["exp"]:.1f}',
                            "repl_tot": rec["repl_tot"], "top1_share": f'{rec["top1_share"]:.3f}',
                            "top3_replacements": rec["top3"],
                        }
                    )
            row = {
                "min_len": min_len, "source": nm,
                "n_hole_all": r.get("n_hole_all", 0), "n_hole_ctxs": r["n_hole_ctxs"],
                "n_ord_ctxs": r["n_ord_ctxs"], "n_rep_xy": r.get("n_rep_xy", 0),
                "mean_top1": f'{r.get("mean_top1", 0.0):.4f}',
                "ord_t1_mean": f'{r.get("ord_t1_mean", 0.0):.4f}', "ord_w_t1": r.get("ord_w_t1", 0),
                "bk_t1_mean": f'{r.get("bk_t1_mean", 0.0):.4f}', "bk_w_t1": r.get("bk_w_t1", 0),
                "stable70": f'{r.get("stable70", 0.0):.4f}',
                "ord_s70_mean": f'{r.get("ord_s70_mean", 0.0):.4f}', "ord_w_s70": r.get("ord_w_s70", 0),
                "bk_s70_mean": f'{r.get("bk_s70_mean", 0.0):.4f}', "bk_w_s70": r.get("bk_w_s70", 0),
                "cross_cons": f'{r.get("cross_cons", 0.0):.4f}',
                "perm_cons_mean": f'{r.get("perm_cons_mean", 0.0):.4f}', "perm_w_cons": r.get("perm_w_cons", 0),
            }
            p2_rows.append(row)
            print(
                f"  {nm:13s} (nh={r['n_hole_ctxs']:2d}/{r.get('n_hole_all',0):2d}, rep={r.get('n_rep_xy',0):2d}): "
                f"top1={r.get('mean_top1',0):.3f} [ORD:{r.get('ord_t1_mean',0):.3f} w={r.get('ord_w_t1',0):3d}, BK:{r.get('bk_t1_mean',0):.3f} w={r.get('bk_w_t1',0):3d}] | "
                f"s70={r.get('stable70',0):.3f} [ORD w={r.get('ord_w_s70',0):3d}, BK w={r.get('bk_w_s70',0):3d}] | "
                f"cons={r.get('cross_cons',0):.3f} [PRM:{r.get('perm_cons_mean',0):.3f} w={r.get('perm_w_cons',0):3d}]"
            )

    write_tsv(
        OUT_DIR / "pair_inversion_results.tsv",
        [
            "min_len", "source", "n_hole_all", "n_hole_ctxs", "n_ord_ctxs", "n_rep_xy",
            "mean_top1", "ord_t1_mean", "ord_w_t1", "bk_t1_mean", "bk_w_t1",
            "stable70", "ord_s70_mean", "ord_w_s70", "bk_s70_mean", "bk_w_s70",
            "cross_cons", "perm_cons_mean", "perm_w_cons",
        ],
        p2_rows,
    )
    write_tsv(
        OUT_DIR / "pair_inversion_contexts.tsv",
        ["source", "ring", "item", "L", "pair", "R", "oe", "obs", "exp", "repl_tot", "top1_share", "top3_replacements"],
        ctx_export,
    )

    # --- PART 3: Hidden Word-Boundary / Cross-Space Seam Reading ---
    print("\n=== PART 3: CROSS-SPACE SEAM READING OF WHEEL HOLES (200x WHEEL_UNIT_SHUF) ===")
    plant_sp100 = build_planted_space_wheel(wheel_items, "zl", 1.00, SEED + 31)
    plant_sp50 = build_planted_space_wheel(wheel_items, "zl", 0.50, SEED + 32)
    p3_rows = []
    for idx, (nm, its, st) in enumerate(
        [
            ("PLANT_SPACE_100", plant_sp100, zl_full),
            ("PLANT_SPACE_50", plant_sp50, zl_full),
            ("ZL_FULL", wheel_items, zl_full),
            ("IT_FULL", wheel_items, it_full),
            ("ZL_ODD", wheel_items, zl_odd),
            ("ZL_EVEN", wheel_items, zl_even),
        ]
    ):
        r = run_part3(its, st, SEED + 3000 + idx * 17)
        row = {
            "source": nm, "n_holes": r["n_holes"],
            "mean_log_cr": f'{r["mean_log_cr"]:+.4f}',
            "wu_cr_mean": f'{r["wu_cr_mean"]:+.4f}', "wu_w_cr": r["wu_w_cr"],
            "seam_dom_frac": f'{r["seam_dom_frac"]:.4f}',
            "wu_dom_mean": f'{r["wu_dom_mean"]:.4f}', "wu_w_dom": r["wu_w_dom"],
        }
        p3_rows.append(row)
        print(
            f"  {nm:15s} (nh={r['n_holes']:2d}): log_cr={r['mean_log_cr']:+.3f} [WU:{r['wu_cr_mean']:+.3f} w={r['wu_w_cr']:3d}] | "
            f"dom3x={r['seam_dom_frac']:.3f} [WU:{r['wu_dom_mean']:.3f} w={r['wu_w_dom']:3d}]"
        )

    write_tsv(
        OUT_DIR / "hidden_spaces_results.tsv",
        ["source", "n_holes", "mean_log_cr", "wu_cr_mean", "wu_w_cr", "seam_dom_frac", "wu_dom_mean", "wu_w_dom"],
        p3_rows,
    )

    # Distinct wheel holes for SVG Panel C
    eps = 1e-5
    seen_hp = set()
    hole_details = []
    for a, b in written_pairs_of_items(wheel_items):
        if (a, b) in seen_hp:
            continue
        oe, obs_in, _ = pair_oe(a, b, zl_full)
        if oe < HOLE_OE_THRESH:
            seen_hp.add((a, b))
            r_in = obs_in / float(zl_full["tot_in"])
            r_cr = zl_full["cross_bg"].get((a, b), 0) / float(zl_full["tot_cr"])
            hole_details.append(
                {
                    "pair": f"{a}+{b}",
                    "log_oe": math.log2(oe),
                    "log_cr": math.log2((r_cr + eps) / (r_in + eps)),
                }
            )

    write_svg_diagram(
        p1_store["ZL_FULL"],
        p1_store["IT_FULL"],
        p2_store[(4, "ZL_FULL")],
        p2_store[(4, "IT_FULL")],
        p2_store[(4, "PLANT_SUB_100")],
        hole_details,
        OUT_DIR / "pair_inversion_f57v.svg",
    )

    print(f"\nDone in {time.time() - t0:.1f}s. Artifacts written to {OUT_DIR}")


if __name__ == "__main__":
    main()
