#!/usr/bin/env python3
"""
I611: Modification capacity H(mod | stem, page) and physical f57v ±15 deg
window clustering behind the I610 Part A2 below-null anomaly.
"""

from collections import Counter, defaultdict
import csv
import math
from pathlib import Path
import random
import re
import sys
import unicodedata

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from box import sources, wheel
from box.wheel import dealt_items

OUT_DIR = Path(__file__).resolve().parent
N_BINS = 36
COARSE_HALF_DEG = 15.0
DELTA_BIN_MASK = [0] * 3600
for _d10 in range(3600):
    _deg = _d10 * 0.1
    _m = 0
    for _b in range(N_BINS):
        _diff = abs(_deg - _b * 10.0) % 360.0
        if min(_diff, 360.0 - _diff) <= COARSE_HALF_DEG:
            _m |= 1 << _b
    DELTA_BIN_MASK[_d10] = _m

FOLD17 = {
    "j": "i", "k": "c", "q": "c", "v": "u", "w": "u",
    "x": "s", "y": "i", "z": "s", "h": "g",
}


def wtext(w):
    r = w.readings()
    return "".join(r[0]) if r and r[0] else ""


def load_pages(ed, lang):
    out = []
    for p in sources.pages(ed):
        if p.language != lang:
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


def decompose_stem_mod(w):
    s = w
    pref = "-"
    for p in ("qo", "o"):
        if s.startswith(p) and len(s) > len(p) and s[len(p)] in "ktpf":
            pref = p
            s = s[len(p):]
            break
    else:
        if s and s[0] in "ktpf":
            pref = "B"

    if "sh" in s:
        bench = "sh"
    elif "ch" in s:
        bench = "ch"
    else:
        bench = "-"
    s = s.replace("sh", "ch")

    e_runs = [len(x) for x in re.findall(r"e+", s)]
    e_max = max(e_runs) if e_runs else 0
    e_cls = str(min(e_max, 2))
    s = re.sub(r"e+", "e", s)

    i_runs = [len(x) for x in re.findall(r"i+", s)]
    i_max = max(i_runs) if i_runs else 0
    i_cls = str(min(i_max, 2))
    s = re.sub(r"i+", "i", s)

    has_o = "o" in s
    has_a = "a" in s
    if has_a and not has_o:
        oa = "a"
    elif has_o and not has_a:
        oa = "o"
    elif has_a and has_o:
        oa = "oa"
    else:
        oa = "-"
    s = s.replace("a", "o")
    return s, (pref, bench, e_cls, i_cls, oa)


def norm_wheel_piece(s):
    s = s.replace("sh", "ch")
    s = re.sub(r"e+", "e", s)
    s = re.sub(r"i+", "i", s)
    return s.replace("a", "o")


def mid_deg_item(it):
    a0, a1 = it.glyphs[0].start, it.glyphs[-1].end
    return (a0 + 0.5 * ((a1 - a0) % 360.0)) % 360.0


def shannon_h(counts):
    tot = sum(counts.values())
    if tot == 0:
        return 0.0
    return -sum((c / tot) * math.log2(c / tot) for c in counts.values() if c > 0)


def cond_entropy_all(pairs):
    tot = len(pairs)
    if tot == 0:
        return 0.0, 0.0, 0.0, 0.0, 0.0, 0, 0
    hy = shannon_h(Counter(y for _, y in pairs))
    by_x = defaultdict(Counter)
    for x, y in pairs:
        by_x[x][y] += 1
    h_plug = 0.0
    h_mm = 0.0
    rel_n = 0
    h_rel = 0.0
    h_rel_mm = 0.0
    for cnt in by_x.values():
        nx = sum(cnt.values())
        hx = shannon_h(cnt)
        mm_corr = (len(cnt) - 1) / (2.0 * nx * math.log(2.0))
        h_plug += (nx / tot) * hx
        h_mm += (nx / tot) * (hx + mm_corr)
        if nx >= 5:
            rel_n += nx
            h_rel += nx * hx
            h_rel_mm += nx * (hx + mm_corr)
    return (
        hy,
        h_plug,
        h_mm,
        h_rel / rel_n if rel_n else 0.0,
        h_rel_mm / rel_n if rel_n else 0.0,
        rel_n,
        len(by_x),
    )


def heldout_hce_mod_given_stem(pages_recs, ax_fn):
    tr_by_stem = defaultdict(Counter)
    tr_global = Counter()
    te_pairs = []
    for idx, (_, recs) in enumerate(pages_recs):
        is_odd = idx % 2 == 1
        for st, md in recs:
            y = ax_fn(md)
            if y is None:
                continue
            if is_odd:
                tr_by_stem[st][y] += 1
                tr_global[y] += 1
            else:
                te_pairs.append((st, y))
    if not te_pairs or not tr_global:
        return 0.0, 0
    tot_g = sum(tr_global.values())
    vocab_g = len(tr_global)
    alpha = 1.0
    ll = 0.0
    for st, y in te_pairs:
        cnt = tr_by_stem.get(st)
        if cnt:
            nx = sum(cnt.values())
            p_g = (tr_global.get(y, 0) + 0.5) / (tot_g + 0.5 * (vocab_g + 1))
            p = (cnt.get(y, 0) + alpha * p_g) / (nx + alpha)
        else:
            p = (tr_global.get(y, 0) + 0.5) / (tot_g + 0.5 * (vocab_g + 1))
        ll += -math.log2(p)
    return ll / len(te_pairs), len(te_pairs)


def run_part1_mod_capacity():
    axes = [
        ("full_mod", lambda md: md),
        ("pref", lambda md: None if md[0] == "-" else md[0]),
        ("bench", lambda md: None if md[1] == "-" else md[1]),
        ("e_cls_all", lambda md: md[2]),
        ("e_cls_ge1", lambda md: None if md[2] == "0" else md[2]),
        ("i_cls_all", lambda md: md[3]),
        ("i_cls_ge1", lambda md: None if md[3] == "0" else md[3]),
        ("oa", lambda md: None if md[4] == "-" else md[4]),
    ]
    datasets = [
        ("ZL_B", load_pages("zl", "B")),
        ("IT_B", load_pages("it", "B")),
        ("ZLandIT_B", load_agreed_pages("B")),
        ("ZL_A", load_pages("zl", "A")),
        ("IT_A", load_pages("it", "A")),
        ("ZLandIT_A", load_agreed_pages("A")),
    ]

    rows = []
    for ds_name, pages in datasets:
        pages_recs = []
        word_cnt = Counter()
        stem_cnt = Counter()
        for pn, lns in pages:
            recs = []
            for ln in lns:
                for w in ln:
                    st, md = decompose_stem_mod(w)
                    recs.append((st, md))
                    word_cnt[w] += 1
                    stem_cnt[st] += 1
            pages_recs.append((pn, recs))
        h_word = shannon_h(word_cnt)
        h_stem = shannon_h(stem_cnt)
        for ax_name, ax_fn in axes:
            st_pairs = []
            pg_pairs = []
            for pn, recs in pages_recs:
                for st, md in recs:
                    y = ax_fn(md)
                    if y is None:
                        continue
                    st_pairs.append((st, y))
                    pg_pairs.append(((pn, st), y))
            hy, hs_p, hs_mm, hs_r, hs_rmm, rn_s, _ = cond_entropy_all(st_pairs)
            _, hsp_p, hsp_mm, hsp_r, hsp_rmm, rn_sp, _ = cond_entropy_all(pg_pairs)
            h_ce, n_te = heldout_hce_mod_given_stem(pages_recs, ax_fn)
            rows.append({
                "dataset": ds_name,
                "axis": ax_name,
                "n_tokens": len(st_pairs),
                "H_word_b": round(h_word, 4),
                "H_stem_b": round(h_stem, 4),
                "H_mod_b": round(hy, 4),
                "H_mod_given_stem_plug": round(hs_p, 4),
                "H_mod_given_stem_MM": round(hs_mm, 4),
                "H_mod_given_stem_n5_MM": round(hs_rmm, 4),
                "n5_stem_toks": rn_s,
                "H_ce_odd_even_given_stem": round(h_ce, 4),
                "H_mod_given_stem_page_plug": round(hsp_p, 4),
                "H_mod_given_stem_page_MM": round(hsp_mm, 4),
                "H_mod_given_stem_page_n5_plug": round(hsp_r, 4),
                "H_mod_given_stem_page_n5_MM": round(hsp_rmm, 4),
                "n5_stem_page_toks": rn_sp,
            })

    # Natural-language reference capacity (17-letter folded Caesar Latin & Boccaccio Italian)
    for lname, fname in [("REF_latin_caesar", "latin_caesar.txt"), ("REF_italian_boccaccio", "italian_boccaccio.txt")]:
        raw = (REPO_ROOT / "data" / fname).read_text(encoding="utf-8", errors="replace")
        idx = raw.find("*** START OF")
        if idx != -1:
            raw = raw[idx + 100:]
        raw = re.sub(r"<[^>]+>", " ", raw)
        norm = unicodedata.normalize("NFKD", raw).lower()
        words = re.findall(r"[a-z]+", norm)[:23000]
        fwords = ["".join(FOLD17.get(c, c) for c in w) for w in words]
        chars = [c for w in fwords for c in w]
        h1_c = shannon_h(Counter(chars))
        _, h2_c, _, _, _, _, _ = cond_entropy_all(list(zip(chars[:-1], chars[1:])))
        h1_w = shannon_h(Counter(fwords))
        mean_len = len(chars) / len(fwords)
        rows.append({
            "dataset": lname,
            "axis": "ref_17letter_text",
            "n_tokens": len(fwords),
            "H_word_b": round(h1_w, 4),
            "H_stem_b": round(mean_len, 4),
            "H_mod_b": round(h1_c, 4),
            "H_mod_given_stem_plug": round(h2_c, 4),
            "H_mod_given_stem_MM": round(h2_c * mean_len, 4),
            "H_mod_given_stem_n5_MM": 0.0,
            "n5_stem_toks": 0,
            "H_ce_odd_even_given_stem": 0.0,
            "H_mod_given_stem_page_plug": 0.0,
            "H_mod_given_stem_page_MM": 0.0,
            "H_mod_given_stem_page_n5_plug": 0.0,
            "H_mod_given_stem_page_n5_MM": 0.0,
            "n5_stem_page_toks": 0,
        })
    return rows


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


def bigrams_2(s):
    if len(s) < 2:
        return {s} if s else set()
    return {s[i:i + 2] for i in range(len(s) - 1)}


def jaccard(a, b):
    if not a or not b:
        return 0.0
    inter = len(a & b)
    return inter / len(a | b)


def ring_neighbor_similarity(rdict, r_ids):
    adj_sims = []
    win_sims = []
    for r in r_ids:
        its = []
        for it in rdict[r]:
            t = it.text
            if t.startswith("@") or t in ("v", "x"):
                continue
            ns = norm_wheel_piece(t)
            if len(ns) >= 2:
                its.append((mid_deg_item(it), ns, bigrams_2(ns)))
        n = len(its)
        if n < 2:
            continue
        for i in range(n):
            _, _, bg_i = its[i]
            _, _, bg_next = its[(i + 1) % n]
            adj_sims.append(jaccard(bg_i, bg_next))
            a_i = its[i][0]
            for j in range(i + 1, n):
                diff = abs(its[j][0] - a_i) % 360.0
                if min(diff, 360.0 - diff) <= COARSE_HALF_DEG:
                    win_sims.append(jaccard(bg_i, its[j][2]))
    return (
        float(np.mean(adj_sims)) if adj_sims else 0.0,
        float(np.mean(win_sims)) if win_sims else 0.0,
    )


def build_planted_clustered_rings(rings_dict):
    """Positive control: group items on R1, R3, R4 by sorted normalized stem around the circle."""
    out = {}
    for r, items in rings_dict.items():
        if r == 2:
            out[r] = items
            continue
        # Keep exact original angular slots, assign sorted item texts by normalized stem
        sorted_items = sorted(items, key=lambda it: (norm_wheel_piece(it.text), it.text))
        rebuilt = []
        for orig_slot, src_it in zip(items, sorted_items):
            # Shallow clone preserving orig_slot's angle via lightweight proxy object
            class _Proxy:
                pass
            pr = _Proxy()
            pr.text = src_it.text
            pr.glyphs = orig_slot.glyphs
            rebuilt.append(pr)
        out[r] = tuple(rebuilt)
    return out


def run_part2_wheel_clustering(w_obj, rng, n_null=200):
    rings_dict = {r: tuple(w_obj.items(r)) for r in (1, 2, 3, 4)}

    target_cnts = {}
    for name, ed, lang, page_only in [
        ("ZL_B", "zl", "B", None),
        ("IT_B", "it", "B", None),
        ("f66r", "zl", None, "f66r"),
    ]:
        cnt = Counter()
        for p in sources.pages(ed):
            if page_only is not None and p.name != page_only:
                continue
            if lang is not None and p.language != lang:
                continue
            for ln in p.lines():
                for w in ln:
                    wt = wtext(w)
                    if wt:
                        cnt[decompose_stem_mod(wt)[0]] += 1
        target_cnts[name] = (cnt, sum(cnt.values()))

    u_all_targets = {k: set(v[0].keys()) for k, v in target_cnts.items()}

    def eval_wheel(rdict):
        d1 = collect_stem_pieces(rdict, (1,), strip_gal_pref=True)
        d34 = collect_stem_pieces(rdict, (3, 4), strip_gal_pref=False)
        all_sets = [set() for _ in range(N_BINS)]
        t_sets = {k: [set() for _ in range(N_BINS)] for k in target_cnts}
        for L, a1s in d1.items():
            for R, a2s in d34.items():
                st = L + R
                mk = 0
                for a0 in a1s:
                    for a1 in a2s:
                        mk |= DELTA_BIN_MASK[int(round(((a1 - a0) % 360.0) * 10.0)) % 3600]
                        if mk == (1 << N_BINS) - 1:
                            break
                    if mk == (1 << N_BINS) - 1:
                        break
                hits = [k for k in target_cnts if st in u_all_targets[k]]
                for b in range(N_BINS):
                    if (mk >> b) & 1:
                        all_sets[b].add(st)
                        for k in hits:
                            t_sets[k][b].add(st)

        res = {}
        all_c = [len(s) for s in all_sets]
        res["all_producible_mean_stems_per_bin"] = float(np.mean(all_c))
        res["all_producible_max_stems_in_bin"] = float(max(all_c))
        for k, (cnt, tot) in target_cnts.items():
            sc = [len(s) for s in t_sets[k]]
            tc = [100.0 * sum(cnt[st] for st in s) / tot for s in t_sets[k]]
            best_b = int(np.argmax(tc))
            res[f"{k}_mean_stems_per_bin"] = float(np.mean(sc))
            res[f"{k}_max_stems_in_bin"] = float(max(sc))
            res[f"{k}_mean_tok_cov_pct"] = float(np.mean(tc))
            res[f"{k}_best_tok_cov_pct"] = float(tc[best_b])
            res[f"{k}_mean_cov_per_stem_pct"] = float(np.mean([t / s for t, s in zip(tc, sc) if s > 0]))
            res[f"{k}_best_bin_cov_per_stem_pct"] = float(tc[best_b] / sc[best_b]) if sc[best_b] > 0 else 0.0

        for label, rids in [("R1", (1,)), ("R3", (3,)), ("R4", (4,)), ("R134_pooled", (1, 3, 4))]:
            adj_s, win_s = ring_neighbor_similarity(rdict, rids)
            res[f"jaccard_adj_{label}"] = adj_s
            res[f"jaccard_win15_{label}"] = win_s
        return res

    real_res = eval_wheel(rings_dict)
    planted_res = eval_wheel(build_planted_clustered_rings(rings_dict))
    null_list = [eval_wheel(dealt_items.dealt_rings(rings_dict, rng, matched=True)) for _ in range(n_null)]

    rows = []
    for metric in real_res:
        rv = real_res[metric]
        pv = planted_res[metric]
        nv = [d[metric] for d in null_list]
        nm = float(np.mean(nv))
        ns = float(np.std(nv))
        beat_hi = sum(1 for x in nv if rv > x)
        beat_lo = sum(1 for x in nv if rv < x)
        plant_hi = sum(1 for x in nv if pv > x)
        plant_lo = sum(1 for x in nv if pv < x)
        z = (rv - nm) / ns if ns > 1e-12 else 0.0
        rows.append({
            "metric": metric,
            "real_f57v": round(rv, 4),
            "matched_mean": round(nm, 4),
            "matched_std": round(ns, 4),
            "z_score": round(z, 2),
            "real_gt_matched": f"{beat_hi}/{n_null}",
            "real_lt_matched": f"{beat_lo}/{n_null}",
            "planted_clustered": round(pv, 4),
            "planted_gt_matched": f"{plant_hi}/{n_null}",
            "planted_lt_matched": f"{plant_lo}/{n_null}",
        })
    return rows


def write_tsv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def main():
    rng = random.Random(20261221)
    print("[Part 1] Computing modification capacity H(mod | stem, page)...")
    r1 = run_part1_mod_capacity()
    write_tsv(OUT_DIR / "mod_capacity.tsv", r1)
    for row in r1:
        if row["axis"] in ("full_mod", "pref", "bench", "oa", "ref_17letter_text") and row["dataset"] in ("ZL_B", "IT_B", "ZLandIT_B", "ZL_A", "REF_latin_caesar", "REF_italian_boccaccio"):
            print(f"  {row['dataset']:21s} {row['axis']:17s} H_w={row['H_word_b']:6.3f} H_s={row['H_stem_b']:6.3f} H(m|s,pg)n5MM={row['H_mod_given_stem_page_n5_MM']:5.3f} H_ce(m|s)={row['H_ce_odd_even_given_stem']:5.3f}")

    print("[Part 2] Computing distinct stems per +-15 deg window & physical ring clustering (200x matched)...")
    w_obj = wheel.Wheel(discs="12|34")
    r2 = run_part2_wheel_clustering(w_obj, rng, n_null=200)
    write_tsv(OUT_DIR / "wheel_window_clustering.tsv", r2)
    for row in r2:
        print(f"  {row['metric']:35s}: real={row['real_f57v']:8.4f}  null={row['matched_mean']:8.4f}  z={row['z_score']:+6.2f}  gt={row['real_gt_matched']:7s}  plant={row['planted_clustered']:8.4f} (gt={row['planted_gt_matched']})")
    print("DONE.")


if __name__ == "__main__":
    main()
