#!/usr/bin/env python3
"""Deep anatomy of Currier B's 1-way 3-state cycle and 2-register length bunching.

Checks:
1. Line-position profile (pos0, pos1, interior, penult, last, first-line-of-para) of
   [short<=3], [non-qo -n], [non-qo -y], [qo-*], [non-qo -l], [non-qo -r].
2. Sub-family decomposition of the 3-state cycle:
   - (-aiin, -ain, -other_n) vs (-edy, -ey/-eey, -other_y) vs (qok-, qot-, other_qo)
   - Is it universal across sub-families or one fossilized pair?
3. Genuine 3-word motif (n -> y -> qo) vs Markov-1 expectation (obs vs exp).
4. Per-folio distribution across all Currier B folios (fraction supporting each edge).
5. Does top Semitic census hit (Arabic Ibn Sina Qanun, Hebrew Rashi Torah, Yoruba Bible,
   Arabic Ibn Jazla) survive within-line shuffling for word-length bunching like Voynich B,
   or is theirs purely between-line?
6. Line-level length/register check for Currier B vs Arabic Qanun / Hebrew Rashi:
   short-register (<=3) vs long-register (>=6) bigram matrix & top short/long tokens.
"""
from __future__ import annotations

import json
import random
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

AUDIT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(AUDIT_DIR))
import deep_dissect_b_mechanisms as dd  # noqa: E402
import path_a_local_audit as pa  # noqa: E402
import path_a_normalized_controls as pan  # noqa: E402


def tag_3state(w: str) -> str:
    if w.startswith("qo"):
        return "qo"
    if w[-1] == "n":
        return "n"
    if w[-1] == "y":
        return "y"
    return "o"


def tag_sub(w: str) -> str:
    if w.startswith("qok"):
        return "qok"
    if w.startswith("qot"):
        return "qot"
    if w.startswith("qo"):
        return "qo_oth"
    if w.endswith("aiin"):
        return "aiin"
    if w.endswith("ain"):
        return "ain"
    if w.endswith("n"):
        return "n_oth"
    if w.endswith("eedy") or w.endswith("edy"):
        return "edy"
    if w.endswith("eey") or w.endswith("ey"):
        return "ey"
    if w.endswith("dy"):
        return "dy_oth"
    if w.endswith("y"):
        return "y_oth"
    if w.endswith("l"):
        return "l"
    if w.endswith("r"):
        return "r"
    return "oth"


def len_med_within_line_z(pages: list[dict], n_perms: int = 200, seed: int = 42) -> dict:
    rng = random.Random(seed)
    all_lens = [len(w) for p in pages for ln in p["lines"] for w in ln["words"]]
    med = float(np.median(all_lens))
    lines = [[0 if len(w) <= med else 1 for w in ln["words"]] for p in pages for ln in p["lines"] if len(ln["words"]) >= 2]
    all_l_raw = [[len(w) for w in ln["words"]] for p in pages for ln in p["lines"] if len(ln["words"]) >= 2]

    def same_rate(ls):
        s = tot = 0
        for v in ls:
            for i in range(len(v) - 1):
                tot += 1
                if v[i] == v[i + 1]:
                    s += 1
        return s / max(tot, 1), tot

    def same_rate_folio(pg_ls):
        s = tot = 0
        for pl in pg_ls:
            for v in pl:
                for i in range(len(v) - 1):
                    tot += 1
                    if v[i] == v[i + 1]:
                        s += 1
        return s / max(tot, 1)

    obs, tot = same_rate(lines)
    # Within-line null
    wl_null = []
    for _ in range(n_perms):
        sh = []
        for v in lines:
            vc = v[:]
            rng.shuffle(vc)
            sh.append(vc)
        wl_null.append(same_rate(sh)[0])
    wl_arr = np.array(wl_null)
    wl_z = (obs - wl_arr.mean()) / (wl_arr.std() + 1e-12)

    # Between-line variance share
    flat = [x for v in all_l_raw for x in v]
    total_var = float(np.var(flat))
    line_means = [float(np.mean(v)) for v in all_l_raw]
    between_var = float(np.var(line_means))
    within_var = float(np.mean([np.var(v) for v in all_l_raw]))

    # Folio-level (page-block) null
    pg_ls = []
    for p in pages:
        pl = [[0 if len(w) <= med else 1 for w in ln["words"]] for ln in p["lines"] if len(ln["words"]) >= 2]
        if pl:
            pg_ls.append(pl)
    fol_null = []
    for _ in range(n_perms):
        sh_pgs = []
        for pl in pg_ls:
            bag = [x for v in pl for x in v]
            rng.shuffle(bag)
            idx = 0
            spl = []
            for v in pl:
                spl.append(bag[idx : idx + len(v)])
                idx += len(v)
            sh_pgs.append(spl)
        fol_null.append(same_rate_folio(sh_pgs))
    fol_arr = np.array(fol_null)
    fol_z = (obs - fol_arr.mean()) / (fol_arr.std() + 1e-12)

    # Also compute S->S (<=3), L->L (>=6) O/E
    sl_counts = np.zeros((3, 3), dtype=int)
    for p in pages:
        for ln in p["lines"]:
            ws = ln["words"]
            for i in range(len(ws) - 1):
                a = 0 if len(ws[i]) <= 3 else (2 if len(ws[i]) >= 6 else 1)
                b = 0 if len(ws[i + 1]) <= 3 else (2 if len(ws[i + 1]) >= 6 else 1)
                sl_counts[a, b] += 1
    tot_sl = sl_counts.sum()
    rs = sl_counts.sum(axis=1, keepdims=True)
    cs = sl_counts.sum(axis=0, keepdims=True)
    exp = (rs * cs) / max(tot_sl, 1)
    oe = np.round(sl_counts / np.maximum(exp, 1e-9), 3)

    return {
        "n_tok": len(all_lens),
        "n_l1_pairs": tot,
        "med_len": med,
        "obs_pct": round(100 * obs, 2),
        "folio_null_pct": round(100 * float(fol_arr.mean()), 2),
        "folio_L1_z": round(float(fol_z), 2),
        "within_line_null_pct": round(100 * float(wl_arr.mean()), 2),
        "within_line_L1_z": round(float(wl_z), 2),
        "between_line_var_share": round(between_var / max(total_var, 1e-9), 3),
        "SS_oe": float(oe[0, 0]),
        "SL_oe": float(oe[0, 2]),
        "LL_oe": float(oe[2, 2]),
        "LS_oe": float(oe[2, 0]),
        "pct_short_le3": round(100 * sum(1 for x in all_lens if x <= 3) / len(all_lens), 1),
        "pct_long_ge6": round(100 * sum(1 for x in all_lens if x >= 6) / len(all_lens), 1),
        "top_short_le3": Counter(w for p in pages for ln in p["lines"] for w in ln["words"] if len(w) <= 3).most_common(6),
    }


def analyze_voynich_b(pages: list[dict], label: str) -> dict:
    # 1. Line-position profile
    pos_counts = defaultdict(Counter)
    p_tags = Counter()
    for p in pages:
        for ln in p["lines"]:
            ws = ln["words"]
            L = len(ws)
            if L < 3:
                continue
            for i, w in enumerate(ws):
                if i == 0:
                    slot = "pos0_first"
                elif i == 1:
                    slot = "pos1"
                elif i == L - 1:
                    slot = "last"
                elif i == L - 2:
                    slot = "penult"
                else:
                    slot = "interior"
                tg = tag_3state(w)
                if tg == "o":
                    tg = f"other_{w[-1]}" if w[-1] in ("l", "r") else "other_rest"
                pos_counts[slot][tg] += 1
                pos_counts[slot]["_tot"] += 1
                if len(w) <= 3:
                    pos_counts[slot]["_short<=3"] += 1
                if len(w) >= 6:
                    pos_counts[slot]["_long>=6"] += 1
                p_tags[tg] += 1

    pos_pct = {}
    for slot in ("pos0_first", "pos1", "interior", "penult", "last"):
        tot = max(pos_counts[slot]["_tot"], 1)
        pos_pct[slot] = {
            "n": tot,
            "n_pct": round(100 * pos_counts[slot]["n"] / tot, 1),
            "y_pct": round(100 * pos_counts[slot]["y"] / tot, 1),
            "qo_pct": round(100 * pos_counts[slot]["qo"] / tot, 1),
            "l_pct": round(100 * pos_counts[slot]["other_l"] / tot, 1),
            "r_pct": round(100 * pos_counts[slot]["other_r"] / tot, 1),
            "short<=3_pct": round(100 * pos_counts[slot]["_short<=3"] / tot, 1),
            "long>=6_pct": round(100 * pos_counts[slot]["_long>=6"] / tot, 1),
        }

    # 2. Sub-family transition asymmetry matrix (only major sub-families)
    major = ["aiin", "ain", "n_oth", "edy", "ey", "dy_oth", "y_oth", "qok", "qot", "qo_oth"]
    sub_pair = Counter()
    for p in pages:
        for ln in p["lines"]:
            ts = [tag_sub(w) for w in ln["words"]]
            for i in range(len(ts) - 1):
                sub_pair[(ts[i], ts[i + 1])] += 1

    sub_edges = {}
    for a in ("aiin", "ain", "n_oth"):
        for b in ("edy", "ey", "dy_oth", "y_oth"):
            ab, ba = sub_pair[(a, b)], sub_pair[(b, a)]
            if ab + ba >= 25:
                sub_edges[f"{a}->{b}"] = f"{ab}:{ba} ({ab/max(ba,1):.2f}x)"
    for a in ("edy", "ey", "dy_oth", "y_oth"):
        for b in ("qok", "qot", "qo_oth"):
            ab, ba = sub_pair[(a, b)], sub_pair[(b, a)]
            if ab + ba >= 25:
                sub_edges[f"{a}->{b}"] = f"{ab}:{ba} ({ab/max(ba,1):.2f}x)"
    for a in ("qok", "qot", "qo_oth"):
        for b in ("aiin", "ain", "n_oth"):
            ab, ba = sub_pair[(a, b)], sub_pair[(b, a)]
            if ab + ba >= 25:
                sub_edges[f"{a}->{b}"] = f"{ab}:{ba} ({ab/max(ba,1):.2f}x)"

    # Also check qo-internal ending asymmetry: does qo-n vs qo-y behave like non-qo n/y or like qo?
    qo_end_pair = Counter()
    for p in pages:
        for ln in p["lines"]:
            ws = ln["words"]
            for i in range(len(ws) - 1):
                def qt(w):
                    if w.startswith("qo"):
                        if w[-1] == "y": return "qo_y"
                        if w[-1] == "n": return "qo_n"
                        return "qo_o"
                    if w[-1] == "y": return "nq_y"
                    if w[-1] == "n": return "nq_n"
                    return "nq_o"
                qo_end_pair[(qt(ws[i]), qt(ws[i + 1]))] += 1
    qo_internal = {}
    for a, b in (("qo_n", "qo_y"), ("nq_n", "qo_y"), ("nq_n", "qo_n"), ("nq_y", "qo_y"), ("nq_y", "qo_n"), ("qo_y", "nq_n"), ("qo_n", "nq_y")):
        ab, ba = qo_end_pair[(a, b)], qo_end_pair[(b, a)]
        qo_internal[f"{a}->{b}"] = f"{ab}:{ba} ({ab/max(ba,1):.2f}x)"

    # 3. 3-word motif test vs Markov-1 expectation
    trans = Counter()
    src_tot = Counter()
    tri = Counter()
    for p in pages:
        for ln in p["lines"]:
            ts = [tag_3state(w) for w in ln["words"]]
            for i in range(len(ts) - 1):
                trans[(ts[i], ts[i + 1])] += 1
                src_tot[ts[i]] += 1
            for i in range(len(ts) - 2):
                tri[(ts[i], ts[i + 1], ts[i + 2])] += 1
    tri_ratios = {}
    for a, b, c in (("n", "y", "qo"), ("y", "qo", "n"), ("qo", "n", "y"), ("y", "qo", "y"), ("n", "qo", "n"), ("qo", "y", "qo"), ("y", "n", "y"), ("n", "y", "n"), ("qo", "y", "n")):
        obs = tri[(a, b, c)]
        # Expected under Markov-1: count(a->b) * P(b->c) * (approx survival for 3rd slot = same line)
        # More exact: use observed count(a, b, *) * P(b->c)
        ab_any = sum(tri[(a, b, x)] for x in ("n", "y", "qo", "o"))
        p_bc = trans[(b, c)] / max(src_tot[b], 1)
        exp = ab_any * p_bc
        tri_ratios[f"{a}->{b}->{c}"] = {"obs": obs, "exp_m1": round(exp, 1), "ratio": round(obs / max(exp, 1e-6), 3)}

    # 4. Per-folio consistency (all Currier B folios)
    folio_rows = []
    sec_summary = defaultdict(lambda: {"n_folios": 0, "ny_pos": 0, "yq_pos": 0, "qn_pos": 0, "all3": 0, "ny": [0, 0], "yq": [0, 0], "qn": [0, 0]})
    for p in pages:
        c = Counter()
        for ln in p["lines"]:
            ts = [tag_3state(w) for w in ln["words"]]
            for i in range(len(ts) - 1):
                c[(ts[i], ts[i + 1])] += 1
        ny, yn = c[("n", "y")], c[("y", "n")]
        yq, qy = c[("y", "qo")], c[("qo", "y")]
        qn, nq = c[("qo", "n")], c[("n", "qo")]
        sec = p.get("section", "?")
        rec = {
            "page": p["page"],
            "sec": sec,
            "n_tok": sum(len(ln["words"]) for ln in p["lines"]),
            "ny:yn": f"{ny}:{yn}",
            "yq:qy": f"{yq}:{qy}",
            "qn:nq": f"{qn}:{nq}",
            "ny_fwd": ny > yn,
            "yq_fwd": yq > qy,
            "qn_fwd": qn > nq,
            "all3_fwd": (ny > yn) and (yq > qy) and (qn > nq),
        }
        folio_rows.append(rec)
        ss = sec_summary[sec]
        ss["n_folios"] += 1
        if ny > yn: ss["ny_pos"] += 1
        if yq > qy: ss["yq_pos"] += 1
        if qn > nq: ss["qn_pos"] += 1
        if rec["all3_fwd"]: ss["all3"] += 1
        ss["ny"][0] += ny; ss["ny"][1] += yn
        ss["yq"][0] += yq; ss["yq"][1] += qy
        ss["qn"][0] += qn; ss["qn"][1] += nq

    # Filter folios with >= 50 tokens for clean fraction
    elig = [r for r in folio_rows if r["n_tok"] >= 100]
    frac = {
        "n_folios_all": len(folio_rows),
        "n_folios_ge100": len(elig),
        "ny_gt_yn_ge100": f"{sum(r['ny_fwd'] for r in elig)}/{len(elig)} ({round(100*sum(r['ny_fwd'] for r in elig)/max(len(elig),1),1)}%)",
        "yq_gt_qy_ge100": f"{sum(r['yq_fwd'] for r in elig)}/{len(elig)} ({round(100*sum(r['yq_fwd'] for r in elig)/max(len(elig),1),1)}%)",
        "qn_gt_nq_ge100": f"{sum(r['qn_fwd'] for r in elig)}/{len(elig)} ({round(100*sum(r['qn_fwd'] for r in elig)/max(len(elig),1),1)}%)",
        "all3_fwd_ge100": f"{sum(r['all3_fwd'] for r in elig)}/{len(elig)} ({round(100*sum(r['all3_fwd'] for r in elig)/max(len(elig),1),1)}%)",
    }

    # Check if any >=100-token folio cleanly REVERSES >=2 edges
    rev_folios = [r for r in elig if (not r["ny_fwd"]) + (not r["yq_fwd"]) + (not r["qn_fwd"]) >= 2]

    # Top bigrams for each forward edge (non-qo -n -> non-qo -y, non-qo -y -> qo-*, qo-* -> non-qo -n)
    top_ny = Counter()
    top_yq = Counter()
    top_qn = Counter()
    for p in pages:
        for ln in p["lines"]:
            ws = ln["words"]
            for i in range(len(ws) - 1):
                a, b = tag_3state(ws[i]), tag_3state(ws[i + 1])
                if (a, b) == ("n", "y"): top_ny[(ws[i], ws[i + 1])] += 1
                elif (a, b) == ("y", "qo"): top_yq[(ws[i], ws[i + 1])] += 1
                elif (a, b) == ("qo", "n"): top_qn[(ws[i], ws[i + 1])] += 1

    return {
        "pos_pct": pos_pct,
        "sub_family_edges": sub_edges,
        "qo_internal_ending_edges": qo_internal,
        "trigram_vs_markov1": tri_ratios,
        "folio_fraction": frac,
        "section_summary": dict(sec_summary),
        "reversing_folios_ge100": rev_folios,
        "top_edges": {
            "n->y": [[f"{a} {b}", c] for (a, b), c in top_ny.most_common(8)],
            "y->qo": [[f"{a} {b}", c] for (a, b), c in top_yq.most_common(8)],
            "qo->n": [[f"{a} {b}", c] for (a, b), c in top_qn.most_common(8)],
        },
        "folio_rows": folio_rows,
    }


def main() -> None:
    t0 = time.time()
    zl_b = dd.load_pages_with_meta(pa.ZL_PATH, "B", merge_commas=True, split_drawings=True)
    it_b = dd.load_pages_with_meta(pa.IT_PATH, "B", merge_commas=False, split_drawings=True)

    out = {
        "ZL_B_anatomy": analyze_voynich_b(zl_b, "ZL_B_strict"),
        "IT_B_anatomy": analyze_voynich_b(it_b, "IT_B_strict"),
        "within_line_len_comparison": {},
    }

    # Compare within-line length bunching: Voynich B vs top Semitic/Afroasiatic census hits!
    out["within_line_len_comparison"]["Voynich_ZL_B"] = len_med_within_line_z(zl_b, 200)
    out["within_line_len_comparison"]["Voynich_IT_B"] = len_med_within_line_z(it_b, 200)
    for lbl, fn in (
        ("Arabic_IbnJazla_Taqwim", "arabic_ibn_jazla_taqwim_abdan.txt"),
        ("Arabic_IbnSina_Qanun", "arabic_ibn_sina_qanun.txt"),
        ("Yoruba_Bible_NT", "yoruba_bible_nt.txt"),
        ("Hebrew_Rashi_Torah", "hebrew_rashi_torah.txt"),
        ("Hebrew_IbnEzra_Torah", "hebrew_ibn_ezra_torah.txt"),
        ("Hebrew_Sforno_Torah", "hebrew_sforno_torah.txt"),
    ):
        pgs, _ = pan.load_clean_lines(pan.PERIOD_DIR / fn, max_words=20000, strip_marks=True, strip_heb_punct=True)
        out["within_line_len_comparison"][lbl] = len_med_within_line_z(pgs, 200)

    dest = AUDIT_DIR / "b_cycle_anatomy_out.json"
    dest.write_text(json.dumps({"meta": {"runtime_s": round(time.time() - t0, 2)}, "results": out}, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"WROTE {dest} in {round(time.time() - t0, 2)}s")

    for k in ("ZL_B_anatomy", "IT_B_anatomy"):
        a = out[k]
        print(f"\n=== {k} ===")
        print("  pos_pct:")
        for sl, sv in a["pos_pct"].items():
            print(f"    {sl:11s} n={sv['n']:5d}  n={sv['n_pct']:4.1f}%  y={sv['y_pct']:4.1f}%  qo={sv['qo_pct']:4.1f}%  l={sv['l_pct']:4.1f}%  r={sv['r_pct']:4.1f}%  <=3={sv['short<=3_pct']:4.1f}%  >=6={sv['long>=6_pct']:4.1f}%")
        print("  folio_fraction:", a["folio_fraction"])
        print("  sections:", {s: {kk: vv for kk, vv in sv.items()} for s, sv in a["section_summary"].items()})
        print("  reversing_folios_ge100:", [r["page"] + "(" + r["sec"] + ")" for r in a["reversing_folios_ge100"]])
        print("  trigram_vs_markov1:")
        for tk, tv in a["trigram_vs_markov1"].items():
            print(f"    {tk:12s} obs={tv['obs']:4d} exp_m1={tv['exp_m1']:6.1f} ratio={tv['ratio']:.3f}")
        print("  qo_internal:", a["qo_internal_ending_edges"])
        print("  sub_family_edges:")
        for sk, sv in a["sub_family_edges"].items():
            print(f"    {sk:18s} {sv}")
        print("  top_edges:", a["top_edges"])

    print("\n=== WITHIN-LINE WORD-LENGTH BUNCHING: VOYNICH B vs TOP CENSUS HITS ===")
    for lbl, r in out["within_line_len_comparison"].items():
        print(f"  {lbl:24s} fol_z={r['folio_L1_z']:+6.2f} wl_z={r['within_line_L1_z']:+6.2f} btv={r['between_line_var_share']:.3f} SS={r['SS_oe']:.3f} SL={r['SL_oe']:.3f} LL={r['LL_oe']:.3f} <=3={r['pct_short_le3']:4.1f}% >=6={r['pct_long_ge6']:4.1f}% topS={r['top_short_le3'][:4]}")


if __name__ == "__main__":
    main()
