#!/usr/bin/env python3
"""
I613: f57v ring adjacency vs. ordinary manuscript-line-neighbor null and
single-ring dealt_rings(matched=True) ablation for the I610/I611 window deficit.
"""

from collections import Counter, defaultdict
import csv
from pathlib import Path
import random
import re
import sys

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from box import sources, wheel
from box.wheel import dealt_items

OUT_DIR = Path(__file__).resolve().parent
SEED = 20261221
N_BINS = 36
COARSE_HALF_DEG = 15.0
N_MS_SLICES = 500
N_PERM_REF = 1000
N_PERM_SLICE = 50
N_SHUFFLED_NEG = 20
N_DEALT = 200

DELTA_BIN_MASK = [0] * 3600
for _d10 in range(3600):
    _deg = _d10 * 0.1
    _m = 0
    for _b in range(N_BINS):
        _diff = abs(_deg - _b * 10.0) % 360.0
        if min(_diff, 360.0 - _diff) <= COARSE_HALF_DEG:
            _m |= 1 << _b
    DELTA_BIN_MASK[_d10] = _m


def wtext(w):
    r = w.readings()
    return "".join(r[0]) if r and r[0] else ""


def load_pages(ed, lang=None, page_only=None):
    out = []
    for p in sources.pages(ed):
        if page_only is not None:
            if p.name != page_only:
                continue
        elif lang is not None and p.language != lang:
            continue
        lns = []
        for ln in p.lines():
            ws = [wtext(w) for w in ln if wtext(w)]
            if ws:
                lns.append(ws)
        if lns:
            out.append((p.name, lns))
    return out


def load_agreed_pages(lang):
    zl = dict(load_pages("zl", lang))
    it = dict(load_pages("it", lang))
    out = []
    for pn, lns in zl.items():
        ilns = it.get(pn, [])
        good = [ln for i, ln in enumerate(lns) if i < len(ilns) and ln == ilns[i]]
        if good:
            out.append((pn, good))
    return out


def norm_wheel_piece(s):
    s = s.replace("sh", "ch")
    s = re.sub(r"e+", "e", s)
    s = re.sub(r"i+", "i", s)
    return s.replace("a", "o")


def decompose_stem(w):
    s = w
    for p in ("qo", "o"):
        if s.startswith(p) and len(s) > len(p) and s[len(p)] in "ktpf":
            s = s[len(p):]
            break
    return norm_wheel_piece(s)


def norm_head(s):
    for p in ("qo", "o"):
        if s.startswith(p) and len(s) > len(p) and s[len(p)] in "ktpf":
            s = s[len(p):]
            break
    s = s.replace("sh", "ch").replace("a", "o")
    return s[:2] if s.startswith("ch") else s[:1]


def bigrams_2(s):
    if len(s) < 2:
        return {s} if s else set()
    return {s[i:i + 2] for i in range(len(s) - 1)}


def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def adj_jaccard(bgs, circular=False):
    n = len(bgs)
    if n < 2:
        return 0.0
    if circular:
        return sum(jaccard(bgs[i], bgs[(i + 1) % n]) for i in range(n)) / n
    return sum(jaccard(bgs[i], bgs[i + 1]) for i in range(n - 1)) / (n - 1)


def adj_equal_rate(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    return sum(seq[i] == seq[i + 1] for i in range(n - 1)) / (n - 1)


def seq_metrics(words, rng, mode, n_perm):
    rep = [norm_wheel_piece(w) for w in words] if mode == "NORM" else list(words)
    bgs = [bigrams_2(x) for x in rep]
    lin = adj_jaccard(bgs, circular=False)
    circ = adj_jaccard(bgs, circular=True)
    idx = list(range(len(bgs)))
    pvals = []
    for _ in range(n_perm):
        rng.shuffle(idx)
        pvals.append(
            sum(jaccard(bgs[idx[i]], bgs[idx[i + 1]]) for i in range(len(idx) - 1)) / (len(idx) - 1)
        )
    perm_mean = float(np.mean(pvals))
    heads = [norm_head(w) for w in words]
    lasts = [w[-1] for w in words]
    has_rep = int(any(words[i] == words[i + 1] for i in range(len(words) - 1)))
    return {
        "adj_jac_lin": lin,
        "adj_jac_circ": circ,
        "within_perm_mean": perm_mean,
        "seq_lift": lin - perm_mean,
        "norm_head_adj": adj_equal_rate(heads),
        "last_char_adj": adj_equal_rate(lasts),
        "has_adj_repeat": has_rep,
    }


def extract_ring_words(w_obj, ring_id):
    out = []
    for it in w_obj.items(ring_id):
        t = it.text
        if t.startswith("@") or t in ("v", "x"):
            continue
        if len(norm_wheel_piece(t)) >= 2 and re.fullmatch(r"[a-z]+", t):
            out.append(t)
    return out


def run_part_a(w_obj):
    rng = random.Random(SEED)
    ring_words = {
        "R1": extract_ring_words(w_obj, 1),
        "R3": extract_ring_words(w_obj, 3),
    }

    corpora = []
    for cname, pages in [
        ("ZL_A", load_pages("zl", "A")),
        ("ZL_B", load_pages("zl", "B")),
        ("IT_A", load_pages("it", "A")),
        ("IT_B", load_pages("it", "B")),
        ("ZLandIT_B", load_agreed_pages("B")),
    ]:
        eligible = []
        for _, lns in pages:
            toks = [t for ln in lns for t in ln if re.fullmatch(r"[a-z]{2,}", t)]
            if len(toks) >= 35:
                eligible.append(toks)
        corpora.append((cname, eligible))

    rows = []
    for mode in ("NORM", "RAW"):
        ref_stats = {}
        for rname, words in ring_words.items():
            real_m = seq_metrics(words, rng, mode, N_PERM_REF)
            planted_words = sorted(words, key=lambda t: (norm_wheel_piece(t), t))
            plant_m = seq_metrics(planted_words, rng, mode, N_PERM_REF)
            shuf_lifts = []
            shuf_lins = []
            for _ in range(N_SHUFFLED_NEG):
                sw = list(words)
                rng.shuffle(sw)
                sm = seq_metrics(sw, rng, mode, N_PERM_REF)
                shuf_lifts.append(sm["seq_lift"])
                shuf_lins.append(sm["adj_jac_lin"])
            ref_stats[rname] = (
                real_m,
                plant_m,
                float(np.mean(shuf_lins)),
                float(np.mean(shuf_lifts)),
            )

        for cname, eligible in corpora:
            for rname, words in ring_words.items():
                L = len(words)
                real_m, plant_m, shuf_lin, shuf_lift = ref_stats[rname]
                ms_lin, ms_circ, ms_perm, ms_lift = [], [], [], []
                ms_head, ms_last, ms_rep = [], [], []
                for _ in range(N_MS_SLICES):
                    pg = rng.choice(eligible)
                    st = rng.randint(0, len(pg) - L)
                    sl = pg[st:st + L]
                    m = seq_metrics(sl, rng, mode, N_PERM_SLICE)
                    ms_lin.append(m["adj_jac_lin"])
                    ms_circ.append(m["adj_jac_circ"])
                    ms_perm.append(m["within_perm_mean"])
                    ms_lift.append(m["seq_lift"])
                    ms_head.append(m["norm_head_adj"])
                    ms_last.append(m["last_char_adj"])
                    ms_rep.append(m["has_adj_repeat"])

                rows.append({
                    "mode": mode,
                    "ring": rname,
                    "length": L,
                    "corpus": cname,
                    "n_folios": len(eligible),
                    "real_adj_jac_lin": round(real_m["adj_jac_lin"], 4),
                    "real_adj_jac_circ": round(real_m["adj_jac_circ"], 4),
                    "real_within_perm": round(real_m["within_perm_mean"], 4),
                    "real_seq_lift": round(real_m["seq_lift"], 4),
                    "ms_lin_mean": round(float(np.mean(ms_lin)), 4),
                    "ms_circ_mean": round(float(np.mean(ms_circ)), 4),
                    "ms_perm_mean": round(float(np.mean(ms_perm)), 4),
                    "ms_lift_mean": round(float(np.mean(ms_lift)), 4),
                    "real_gt_ms_lin": sum(real_m["adj_jac_lin"] > x for x in ms_lin),
                    "real_gt_ms_circ": sum(real_m["adj_jac_circ"] > x for x in ms_circ),
                    "real_gt_ms_lift": sum(real_m["seq_lift"] > x for x in ms_lift),
                    "planted_lin": round(plant_m["adj_jac_lin"], 4),
                    "planted_lift": round(plant_m["seq_lift"], 4),
                    "planted_gt_ms_lin": sum(plant_m["adj_jac_lin"] > x for x in ms_lin),
                    "planted_gt_ms_lift": sum(plant_m["seq_lift"] > x for x in ms_lift),
                    "shuffled_neg_lin": round(shuf_lin, 4),
                    "shuffled_neg_lift": round(shuf_lift, 4),
                    "real_head_adj": round(real_m["norm_head_adj"], 4),
                    "ms_head_adj": round(float(np.mean(ms_head)), 4),
                    "real_gt_ms_head": sum(real_m["norm_head_adj"] > x for x in ms_head),
                    "real_last_adj": round(real_m["last_char_adj"], 4),
                    "ms_last_adj": round(float(np.mean(ms_last)), 4),
                    "real_gt_ms_last": sum(real_m["last_char_adj"] > x for x in ms_last),
                    "real_has_adj_rep": real_m["has_adj_repeat"],
                    "ms_has_adj_rep_cnt": sum(ms_rep),
                })
    return rows


def mid_deg_item(it):
    a0, a1 = it.glyphs[0].start, it.glyphs[-1].end
    return (a0 + 0.5 * ((a1 - a0) % 360.0)) % 360.0


def collect_stem_pieces(rdict, r_ids, strip_gal_pref=False):
    d = defaultdict(list)
    for r in r_ids:
        for it in rdict[r]:
            t = it.text
            if t.startswith("@") or t in ("v", "x"):
                continue
            ang = mid_deg_item(it)
            cands = set()
            if len(t) >= 2:
                cands.add(t)
            if len(t) >= 3:
                for k in range(2, len(t)):
                    if k >= 2:
                        cands.add(t[:k])
                    if len(t) - k >= 2:
                        cands.add(t[k:])
            for c in cands:
                ns = norm_wheel_piece(c)
                if len(ns) >= 2:
                    d[ns].append(ang)
                    if strip_gal_pref:
                        for p in ("qo", "o"):
                            if ns.startswith(p) and len(ns) > len(p) and ns[len(p)] in "ktpf":
                                d[ns[len(p):]].append(ang)
    return d


def eval_window_metrics(rdict, target_cnts, all_targets):
    r1_pcs = collect_stem_pieces(rdict, (1,), strip_gal_pref=True)
    r34_pcs = collect_stem_pieces(rdict, (3, 4), strip_gal_pref=False)
    stem_masks = {}
    for s1, angs1 in r1_pcs.items():
        for s2, angs2 in r34_pcs.items():
            st = s1 + s2
            if st not in all_targets:
                continue
            m = stem_masks.get(st, 0)
            for a1 in angs1:
                for a2 in angs2:
                    d10 = int(round(((a2 - a1) % 360.0) * 10.0)) % 3600
                    m |= DELTA_BIN_MASK[d10]
            stem_masks[st] = m

    out = {}
    for ds_name, cnt in target_cnts.items():
        tot_toks = sum(cnt.values())
        bin_stems = [0] * N_BINS
        bin_toks = [0] * N_BINS
        for st, c in cnt.items():
            m = stem_masks.get(st, 0)
            if not m:
                continue
            for b in range(N_BINS):
                if (m >> b) & 1:
                    bin_stems[b] += 1
                    bin_toks[b] += c
        out[f"{ds_name}_mean_stems"] = float(np.mean(bin_stems))
        out[f"{ds_name}_best_cov_pct"] = 100.0 * max(bin_toks) / tot_toks
    return out


def sort_single_ring(rings_dict, target_r):
    out = dict(rings_dict)
    items = rings_dict[target_r]
    sorted_items = sorted(items, key=lambda it: (norm_wheel_piece(it.text), it.text))
    rebuilt = []
    for orig_slot, src_it in zip(items, sorted_items):
        class _Proxy:
            pass
        pr = _Proxy()
        pr.text = src_it.text
        pr.glyphs = orig_slot.glyphs
        rebuilt.append(pr)
    out[target_r] = tuple(rebuilt)
    return out


def run_part_b(w_obj):
    rings_dict = {r: tuple(w_obj.items(r)) for r in (1, 2, 3, 4)}
    target_cnts = {}
    for ds_name, ed, lang, page_only in [
        ("ZL_B", "zl", "B", None),
        ("IT_B", "it", "B", None),
        ("f66r", "zl", None, "f66r"),
    ]:
        cnt = Counter()
        for _, lns in load_pages(ed, lang=lang, page_only=page_only):
            for ln in lns:
                for w in ln:
                    cnt[decompose_stem(w)] += 1
        target_cnts[ds_name] = cnt
    all_targets = set().union(*target_cnts.values())

    obs = eval_window_metrics(rings_dict, target_cnts, all_targets)
    planted_r1 = eval_window_metrics(sort_single_ring(rings_dict, 1), target_cnts, all_targets)
    planted_r3 = eval_window_metrics(sort_single_ring(rings_dict, 3), target_cnts, all_targets)

    rows = []
    modes = [
        ("ONLY_R1", (1,)),
        ("ONLY_R3", (3,)),
        ("ONLY_R4", (4,)),
        ("R1+R3+R4", (1, 3, 4)),
    ]
    for mode_name, deal_set in modes:
        rng = random.Random(SEED)
        null_vals = defaultdict(list)
        for _ in range(N_DEALT):
            sub = {r: rings_dict[r] for r in deal_set}
            dealt = dealt_items.dealt_rings(sub, rng, matched=True)
            merged = dict(rings_dict)
            merged.update(dealt)
            res = eval_window_metrics(merged, target_cnts, all_targets)
            for k, v in res.items():
                null_vals[k].append(v)

        for ds_name in ("ZL_B", "IT_B", "f66r"):
            for suffix in ("mean_stems", "best_cov_pct"):
                key = f"{ds_name}_{suffix}"
                arr = np.array(null_vals[key])
                m = float(arr.mean())
                sd = float(arr.std(ddof=1))
                z = (obs[key] - m) / sd if sd > 0 else 0.0
                rows.append({
                    "ablation": mode_name,
                    "metric": key,
                    "real_f57v": round(obs[key], 4),
                    "dealt_mean": round(m, 4),
                    "dealt_sd": round(sd, 4),
                    "z_score": round(z, 3),
                    "real_gt_dealt": int(sum(obs[key] > x for x in arr)),
                    "n_dealt": N_DEALT,
                    "planted_R1_val": round(planted_r1[key], 4),
                    "planted_R1_gt_dealt": int(sum(planted_r1[key] > x for x in arr)),
                    "planted_R3_val": round(planted_r3[key], 4),
                    "planted_R3_gt_dealt": int(sum(planted_r3[key] > x for x in arr)),
                })
    return rows


def write_tsv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def main():
    w_obj = wheel.Wheel(discs="12|34")
    rows_a = run_part_a(w_obj)
    write_tsv(OUT_DIR / "ring_vs_manuscript_lines.tsv", rows_a)
    print(f"Part A done: {len(rows_a)} rows -> ring_vs_manuscript_lines.tsv")
    for r in rows_a:
        if r["mode"] == "NORM":
            print(
                f"  [NORM] {r['ring']} vs {r['corpus']:9s}: "
                f"lin={r['real_adj_jac_lin']:.4f} vs {r['ms_lin_mean']:.4f} ({r['real_gt_ms_lin']}/500) | "
                f"lift={r['real_seq_lift']:+.4f} vs {r['ms_lift_mean']:+.4f} ({r['real_gt_ms_lift']}/500) | "
                f"planted lin={r['planted_gt_ms_lin']}/500 lift={r['planted_gt_ms_lift']}/500 | "
                f"shuf_lift={r['shuffled_neg_lift']:+.4f}"
            )

    rows_b = run_part_b(w_obj)
    write_tsv(OUT_DIR / "single_ring_ablation.tsv", rows_b)
    print(f"\nPart B done: {len(rows_b)} rows -> single_ring_ablation.tsv")
    for r in rows_b:
        if r["metric"].endswith("mean_stems"):
            print(
                f"  {r['ablation']:8s} | {r['metric']:16s}: "
                f"real={r['real_f57v']:.2f} vs dealt={r['dealt_mean']:.2f} (z={r['z_score']:+.2f}, gt={r['real_gt_dealt']}/200) | "
                f"plantR1={r['planted_R1_val']:.2f}({r['planted_R1_gt_dealt']}/200) plantR3={r['planted_R3_val']:.2f}({r['planted_R3_gt_dealt']}/200)"
            )


if __name__ == "__main__":
    main()
