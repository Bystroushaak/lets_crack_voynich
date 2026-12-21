#!/usr/bin/env python3
"""
I612: Multi-word `sh` carry-and-cancel state trace in Currier B
(text-level state trace; does not call box.wheel).
"""

from collections import Counter, defaultdict
import csv
from pathlib import Path
import random
import sys

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from box import sources

OUT_DIR = Path(__file__).resolve().parent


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
            out.append((p.name, p.hand, lns))
    return out


def load_agreed_pages(lang):
    zl = {pn: (hd, lns) for pn, hd, lns in load_pages("zl", lang)}
    it = {pn: lns for pn, _, lns in load_pages("it", lang)}
    out = []
    for pn, (hd, lns) in zl.items():
        ilns = it.get(pn, [])
        good = [ln for i, ln in enumerate(lns) if i < len(ilns) and ln == ilns[i]]
        if good:
            out.append((pn, hd, good))
    return out


def gal_info(w):
    if w.startswith("qo") and len(w) > 2 and w[2] in "ktpf":
        return ("qo", w[2])
    if w.startswith("o") and len(w) > 1 and w[1] in "ktpf":
        return ("o", w[1])
    if w and w[0] in "ktpf":
        return ("B", w[0])
    return None


def wcls(w):
    if w.startswith("sh"):
        return "sh"
    if w.startswith("ch"):
        return "ch"
    g = gal_info(w)
    if g:
        return f"gal_{g[0]}"
    if w.startswith("d"):
        return "d"
    if w.startswith(("ol", "or")):
        return "olr"
    if w.startswith(("al", "ar")):
        return "alr"
    if "sh" in w:
        return "int_sh"
    return "oth"


def perm_mh(obs, n_perm=500, seed=20261221):
    """
    Stratified Mantel-Haenszel weighted pp difference (group 1 minus group 0)
    with two-sided within-stratum permutation p-value.
    obs: list of (stratum_key, grp_01, outcome_01)
    """
    by_st = defaultdict(list)
    r1 = n1_tot = r0 = n0_tot = 0
    for k, grp, y in obs:
        by_st[k].append((grp, y))
        if grp == 1:
            r1 += y
            n1_tot += 1
        else:
            r0 += y
            n0_tot += 1

    def calc(groups):
        num = den = 0.0
        eff_strata = 0
        for vals in groups.values():
            a1 = sum(y for x, y in vals if x == 1)
            c1 = sum(1 for x, _ in vals if x == 1)
            a0 = sum(y for x, y in vals if x == 0)
            c0 = sum(1 for x, _ in vals if x == 0)
            if c1 > 0 and c0 > 0:
                w = (c1 * c0) / (c1 + c0)
                num += w * (a1 / c1 - a0 / c0)
                den += w
                eff_strata += 1
        return (100.0 * num / den if den > 0 else 0.0), eff_strata

    real, eff_s = calc(by_st)
    if eff_s == 0:
        return real, 1.0, r1, n1_tot, r0, n0_tot, 0
    rng = random.Random(seed)
    ge = le = 0
    for _ in range(n_perm):
        pg = {}
        for k, vals in by_st.items():
            if len(vals) < 2:
                pg[k] = vals
                continue
            xs = [x for x, _ in vals]
            ys = [y for _, y in vals]
            rng.shuffle(xs)
            pg[k] = list(zip(xs, ys))
        v, _ = calc(pg)
        if v >= real:
            ge += 1
        if v <= real:
            le += 1
    p2 = min(2.0 * min(ge + 1, le + 1) / (n_perm + 1), 1.0)
    return real, p2, r1, n1_tot, r0, n0_tot, eff_s


def extract_observations(pages):
    tests = defaultdict(list)
    for pn, _, lns in pages:
        for ln in lns:
            L = len(ln)
            # d=1: interior sh vs ch -> G; adjacent qo vs o -> G
            for i in range(1, L - 1):
                w0, w1 = ln[i], ln[i + 1]
                g1 = gal_info(w1)
                if g1 is not None and w0 != w1:
                    iq = 1 if g1[0] == "qo" else 0
                    if w0.startswith("sh"):
                        tests["d1_sh_vs_ch"].append(((pn, w0[-1], g1[1]), 1, iq))
                    elif w0.startswith("ch"):
                        tests["d1_sh_vs_ch"].append(((pn, w0[-1], g1[1]), 0, iq))
                    g0 = gal_info(w0)
                    if g0 is not None and g0[0] in ("qo", "o"):
                        tests["d2_qo_vs_o_adj"].append(((pn, w0[-1], g1[1]), 1 if g0[0] == "qo" else 0, iq))

            # d=2: 3-word windows (interior trigger i >= 1)
            for i in range(1, L - 2):
                w0, w1, w2 = ln[i], ln[i + 1], ln[i + 2]
                g2 = gal_info(w2)
                if g2 is not None:
                    iq = 1 if g2[0] == "qo" else 0
                    g1 = gal_info(w1)
                    if w0.startswith(("sh", "ch")):
                        is_sh0 = 1 if w0.startswith("sh") else 0
                        if g1 is not None:
                            tests["d2_consumed_GAL"].append(((pn, w1[-1], g2[1]), is_sh0, iq))
                        elif w1.startswith("ch"):
                            tests["d2_cleared_ch"].append(((pn, w1[-1], g2[1]), is_sh0, iq))
                        elif not w1.startswith("sh"):
                            tests["d2_carry_X_page_end"].append(((pn, w1[-1]), is_sh0, iq))
                            tests["d2_carry_X_page_end_gal"].append(((pn, w1[-1], g2[1]), is_sh0, iq))
                            if not w1.startswith("qo"):
                                tests["d2_carry_X_noqo_page_end_gal"].append(((pn, w1[-1], g2[1]), is_sh0, iq))

                    if w1.startswith("sh") and w0 != w1:
                        is_sh0 = 1 if w0.startswith("sh") else 0
                        tests["d2_cancel_shsh_vs_nonsh_peg"].append(((pn, w1[-1], g2[1]), is_sh0, iq))
                        tests["d2_cancel_shsh_exact_w1_vs_nonsh"].append((w1, is_sh0, iq))
                        if w0.startswith(("sh", "ch")):
                            tests["d2_cancel_shsh_vs_ch_peg"].append(((pn, w1[-1], g2[1]), is_sh0, iq))
                            tests["d2_cancel_shsh_exact_w1_vs_ch"].append((w1, is_sh0, iq))
                        if not w0.startswith(("sh", "ch")):
                            if "sh" in w0:
                                tests["d2_intsh_vs_intch_before_sh"].append(((w1[-1], g2[1]), 1, iq))
                            elif "ch" in w0:
                                tests["d2_intsh_vs_intch_before_sh"].append(((w1[-1], g2[1]), 0, iq))

                    g0 = gal_info(w0)
                    if g0 is not None and g0[0] in ("qo", "o"):
                        is_qo0 = 1 if g0[0] == "qo" else 0
                        if w1.startswith("sh"):
                            tests["d2_qo_vs_o_across_sh"].append(((pn, w1[-1], g2[1]), is_qo0, iq))
                        elif g1 is None and not w1.startswith(("sh", "ch")):
                            tests["d2_qo_vs_o_across_X"].append(((pn, w1[-1], g2[1]), is_qo0, iq))

                # Backward controls: gallows at w0 BEFORE (sh/ch · X) or (sh/ch · sh)
                g0 = gal_info(w0)
                if g0 is not None and w1 != w2:
                    iq0 = 1 if g0[0] == "qo" else 0
                    if w1.startswith(("sh", "ch")) and gal_info(w2) is None and not w2.startswith(("sh", "ch")):
                        tests["backward_G_before_shX"].append(((pn, g0[1]), 1 if w1.startswith("sh") else 0, iq0))
                    if w2.startswith("sh") and w1.startswith(("sh", "ch")):
                        tests["backward_G_before_shsh"].append(((pn, g0[1]), 1 if w1.startswith("sh") else 0, iq0))

            # d=3: 4-word predictions (sh->X->sh->G vs ch->X->sh->G and sh->GAL->sh->G vs ch->GAL->sh->G)
            for i in range(1, L - 3):
                w0, w1, w2, w3 = ln[i], ln[i + 1], ln[i + 2], ln[i + 3]
                g3 = gal_info(w3)
                if g3 is None or not w2.startswith("sh"):
                    continue
                if not w0.startswith(("sh", "ch")):
                    continue
                is_sh0 = 1 if w0.startswith("sh") else 0
                iq3 = 1 if g3[0] == "qo" else 0
                g1 = gal_info(w1)
                if g1 is not None:
                    tests["d3_discharge_then_rearm"].append(((w2[-1], g3[1]), is_sh0, iq3))
                elif not w1.startswith(("sh", "ch")):
                    tests["d3_carry_then_cancel"].append(((w2[-1], g3[1]), is_sh0, iq3))
    return tests


def build_1step_markov_control(pages_b, rng, reps=10):
    """
    Negative control: 1-step Markov chain preserving exact empirical P(next_token | prev_token)
    within Currier B (with backoff to P(next_token | prev_class_end)), so it reproduces
    1-step sh->qo (I605) and ending seams (I90/I145) with ZERO multi-word state memory.
    """
    trans_exact = defaultdict(list)
    trans_cls = defaultdict(list)
    starts = []
    for _, _, lns in pages_b:
        for ln in lns:
            if len(ln) >= 2:
                starts.append(ln[0])
                for i in range(len(ln) - 1):
                    w0, w1 = ln[i], ln[i + 1]
                    trans_exact[w0].append(w1)
                    trans_cls[(wcls(w0), w0[-1])].append(w1)

    synth_pages = []
    for r in range(reps):
        for pn, hd, lns in pages_b:
            slns = []
            for ln in lns:
                cur = rng.choice(starts)
                out = [cur]
                for _ in range(len(ln) - 1):
                    opts = trans_exact.get(cur)
                    if opts and len(opts) >= 3:
                        cur = rng.choice(opts)
                    else:
                        c_opts = trans_cls.get((wcls(cur), cur[-1]))
                        cur = rng.choice(c_opts) if c_opts else rng.choice(starts)
                    out.append(cur)
                slns.append(out)
            synth_pages.append((f"{pn}_r{r}", hd, slns))
    return synth_pages


def build_planted_1bit_flipflop(pages_b, rng, reps=4):
    """
    Positive control: synthetic corpus keeping real Currier B line structure and word-class
    frequencies, driven by an explicit 1-bit flip-flop state S in {0, 1}:
      - sh toggles S = 1 - S
      - ch or gallows resets S = 0
      - ordinary X preserves S
      - gallows outputs qo- with p_high=0.72 at S=1 vs p_low=0.40 at S=0 (with o-/B at 0.44/0.16).
    """
    sh_pool = ["shedy", "shey", "sheol", "shol", "shdy", "shor", "shckhy", "sheedy"]
    ch_pool = ["chedy", "chey", "chol", "chdy", "chor", "cheol", "chckhy", "cheedy"]
    x_pool = ["daiin", "dal", "dy", "ol", "al", "ar", "or", "dar", "aiin", "daly", "ody", "olaiin"]
    gal_stems = [("k", "edy"), ("k", "eedy"), ("k", "ain"), ("k", "al"), ("t", "edy"), ("t", "aiin"), ("t", "al")]

    synth_pages = []
    for r in range(reps):
        for pn, hd, lns in pages_b:
            slns = []
            for ln in lns:
                S = 0
                out = []
                for _ in ln:
                    u = rng.random()
                    if u < 0.14:
                        w = rng.choice(sh_pool)
                        S = 1 - S
                    elif u < 0.30:
                        w = rng.choice(ch_pool)
                        S = 0
                    elif u < 0.65:
                        gl, tail = rng.choice(gal_stems)
                        p_qo = 0.72 if S == 1 else 0.40
                        v = rng.random()
                        if v < p_qo:
                            w = "qo" + gl + tail
                        elif v < p_qo + (1.0 - p_qo) * 0.72:
                            w = "o" + gl + tail
                        else:
                            w = gl + tail
                        S = 0
                    else:
                        w = rng.choice(x_pool)
                    out.append(w)
                slns.append(out)
            synth_pages.append((f"{pn}_p{r}", hd, slns))
    return synth_pages


def write_tsv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def main():
    rng = random.Random(20261221)
    zl_b = load_pages("zl", "B")
    it_b = load_pages("it", "B")
    ag_b = load_agreed_pages("B")
    zl_a = load_pages("zl", "A")
    it_a = load_pages("it", "A")
    ag_a = load_agreed_pages("A")

    zl_b_odd = [x for i, x in enumerate(zl_b) if i % 2 == 1]
    zl_b_even = [x for i, x in enumerate(zl_b) if i % 2 == 0]
    it_b_odd = [x for i, x in enumerate(it_b) if i % 2 == 1]
    it_b_even = [x for i, x in enumerate(it_b) if i % 2 == 0]

    print("[1] Generating 1-step Markov negative control and planted 1-bit flip-flop control...")
    ctrl_markov = build_1step_markov_control(zl_b, rng, reps=5)
    ctrl_flipflop = build_planted_1bit_flipflop(zl_b, rng, reps=4)

    datasets = [
        ("ZL_B", zl_b),
        ("IT_B", it_b),
        ("ZLandIT_B", ag_b),
        ("ZL_B_odd", zl_b_odd),
        ("ZL_B_even", zl_b_even),
        ("IT_B_odd", it_b_odd),
        ("IT_B_even", it_b_even),
        ("ZL_A", zl_a),
        ("IT_A", it_a),
        ("ZLandIT_A", ag_a),
        ("CTRL_1step_markov", ctrl_markov),
        ("CTRL_planted_1bit_flipflop", ctrl_flipflop),
    ]

    test_order = [
        "d1_sh_vs_ch",
        "d2_carry_X_page_end",
        "d2_carry_X_page_end_gal",
        "d2_carry_X_noqo_page_end_gal",
        "d2_consumed_GAL",
        "d2_cleared_ch",
        "d2_cancel_shsh_vs_nonsh_peg",
        "d2_cancel_shsh_vs_ch_peg",
        "d2_cancel_shsh_exact_w1_vs_nonsh",
        "d2_cancel_shsh_exact_w1_vs_ch",
        "d2_intsh_vs_intch_before_sh",
        "d3_carry_then_cancel",
        "d3_discharge_then_rearm",
        "d2_qo_vs_o_adj",
        "d2_qo_vs_o_across_X",
        "d2_qo_vs_o_across_sh",
        "backward_G_before_shX",
        "backward_G_before_shsh",
    ]

    print("[2] Running core stratified permutation tests (500x)...")
    core_rows = []
    for ds_name, pages in datasets:
        tmap = extract_observations(pages)
        n_perm = 300 if ds_name.startswith("CTRL_") else 500
        for tname in test_order:
            obs = tmap.get(tname, [])
            diff, p2, r1, n1, r0, n0, eff_s = perm_mh(obs, n_perm=n_perm, seed=20261221)
            raw1 = round(100.0 * r1 / n1, 2) if n1 else 0.0
            raw0 = round(100.0 * r0 / n0, 2) if n0 else 0.0
            core_rows.append({
                "dataset": ds_name,
                "test": tname,
                "grp1_hits": r1,
                "grp1_n": n1,
                "grp1_raw_pct": raw1,
                "grp0_hits": r0,
                "grp0_n": n0,
                "grp0_raw_pct": raw0,
                "raw_diff_pp": round(raw1 - raw0, 2),
                "mh_strat_diff_pp": round(diff, 2),
                "perm_p2": round(p2, 4),
                "eff_strata": eff_s,
            })
        if ds_name in ("ZL_B", "IT_B", "ZLandIT_B", "ZL_A", "CTRL_1step_markov", "CTRL_planted_1bit_flipflop"):
            print(f"\n--- {ds_name} ---")
            for row in core_rows[-len(test_order):]:
                if row["test"] in (
                    "d1_sh_vs_ch", "d2_carry_X_page_end_gal", "d2_consumed_GAL", "d2_cleared_ch",
                    "d2_cancel_shsh_vs_nonsh_peg", "d2_cancel_shsh_exact_w1_vs_nonsh",
                    "d3_carry_then_cancel", "d3_discharge_then_rearm", "d2_qo_vs_o_across_X",
                    "backward_G_before_shsh",
                ):
                    print(f"  {row['test']:33s}: raw={row['grp1_raw_pct']:5.1f}%({row['grp1_hits']:3d}/{row['grp1_n']:4d}) vs {row['grp0_raw_pct']:5.1f}%({row['grp0_hits']:3d}/{row['grp0_n']:4d}) | MH={row['mh_strat_diff_pp']:+6.2f} pp (p={row['perm_p2']:.4f})")

    write_tsv(OUT_DIR / "latch_core_tests.tsv", core_rows)

    print("\n[3] Computing predecessor breakdown, {qo, o, BARE} split, and exact sh-run lengths...")
    pred_rows = []
    for ds_name, pages in [("ZL_B", zl_b), ("IT_B", it_b), ("ZLandIT_B", ag_b), ("ZL_A", zl_a), ("IT_A", it_a)]:
        by_w0 = defaultdict(Counter)
        by_run = defaultdict(Counter)
        for _, _, lns in pages:
            for ln in lns:
                for i in range(1, len(ln) - 2):
                    w0, w1, w2 = ln[i], ln[i + 1], ln[i + 2]
                    g2 = gal_info(w2)
                    if g2 is None or not w1.startswith("sh") or w0 == w1:
                        continue
                    by_w0[wcls(w0)][g2[0]] += 1
                for i in range(1, len(ln)):
                    g = gal_info(ln[i])
                    if g is None:
                        continue
                    k = 0
                    j = i - 1
                    while j >= 0 and ln[j].startswith("sh"):
                        k += 1
                        j -= 1
                    if k >= 1:
                        by_run[k][g[0]] += 1
        for c0, cnt in sorted(by_w0.items()):
            n = sum(cnt.values())
            pred_rows.append({
                "dataset": ds_name, "kind": "pred_before_sh_G", "key": c0, "n": n,
                "qo_n": cnt["qo"], "qo_pct": round(100.0 * cnt["qo"] / n, 2),
                "o_pct": round(100.0 * cnt["o"] / n, 2), "B_pct": round(100.0 * cnt["B"] / n, 2),
            })
        for k in sorted(by_run):
            cnt = by_run[k]
            n = sum(cnt.values())
            pred_rows.append({
                "dataset": ds_name, "kind": "max_sh_run_before_G", "key": f"k={k}", "n": n,
                "qo_n": cnt["qo"], "qo_pct": round(100.0 * cnt["qo"] / n, 2),
                "o_pct": round(100.0 * cnt["o"] / n, 2), "B_pct": round(100.0 * cnt["B"] / n, 2),
            })
    write_tsv(OUT_DIR / "latch_predecessors_and_runs.tsv", pred_rows)

    print("[4] Computing per-hand breakdown and concrete examples...")
    hand_rows = []
    for ds_name, pages in [("ZL_B", zl_b), ("IT_B", it_b), ("ZL_A", zl_a), ("IT_A", it_a)]:
        by_hd = defaultdict(list)
        for pn, hd, lns in pages:
            by_hd[hd].append((pn, hd, lns))
        for hd, hpages in sorted(by_hd.items()):
            tmap = extract_observations(hpages)
            for tname in ("d1_sh_vs_ch", "d2_carry_X_page_end_gal", "d2_consumed_GAL", "d2_cancel_shsh_vs_nonsh_peg", "d2_qo_vs_o_across_X"):
                obs = tmap.get(tname, [])
                diff, p2, r1, n1, r0, n0, eff_s = perm_mh(obs, n_perm=300, seed=20261221)
                if n1 + n0 < 10:
                    continue
                hand_rows.append({
                    "dataset": ds_name, "hand": hd, "test": tname,
                    "grp1": f"{r1}/{n1}", "grp1_pct": round(100.0 * r1 / n1, 1) if n1 else 0.0,
                    "grp0": f"{r0}/{n0}", "grp0_pct": round(100.0 * r0 / n0, 1) if n0 else 0.0,
                    "mh_strat_diff_pp": round(diff, 2), "perm_p2": round(p2, 4),
                })
    write_tsv(OUT_DIR / "latch_by_hand.tsv", hand_rows)

    # Concrete examples (ZL B with IT agreement flag)
    it_b_map = {pn: lns for pn, _, lns in it_b}
    ex_rows = []
    for pn, hd, lns in zl_b:
        ilns = it_b_map.get(pn, [])
        for lno, ln in enumerate(lns, 1):
            agreed = lno - 1 < len(ilns) and ln == ilns[lno - 1]
            # k >= 3 sh-runs before G
            for i in range(1, len(ln)):
                g = gal_info(ln[i])
                if not g:
                    continue
                k = 0
                j = i - 1
                while j >= 0 and ln[j].startswith("sh"):
                    k += 1
                    j -= 1
                if k >= 3:
                    ex_rows.append({
                        "category": f"sh_run_k={k}", "folio_line": f"{pn}.{lno}", "hand": hd,
                        "zl_eq_it": agreed, "excerpt": " ".join(ln[max(0, i - k - 1):i + 2]),
                    })
            # Notable sh->sh->non-qo and sh->X->qo on agreed lines
            if agreed:
                for i in range(1, len(ln) - 2):
                    w0, w1, w2 = ln[i], ln[i + 1], ln[i + 2]
                    g2 = gal_info(w2)
                    if not g2:
                        continue
                    if w0.startswith("sh") and w1.startswith("sh") and w0 != w1 and g2[0] != "qo":
                        ex_rows.append({
                            "category": "sh_sh_non_qo_agreed", "folio_line": f"{pn}.{lno}", "hand": hd,
                            "zl_eq_it": True, "excerpt": " ".join(ln[max(0, i - 1):min(len(ln), i + 4)]),
                        })
                    elif w0.startswith("sh") and gal_info(w1) is None and not w1.startswith(("sh", "ch", "qo")) and g2[0] == "qo" and len([x for x in ex_rows if x["category"] == "sh_X_qo_agreed"]) < 15:
                        ex_rows.append({
                            "category": "sh_X_qo_agreed", "folio_line": f"{pn}.{lno}", "hand": hd,
                            "zl_eq_it": True, "excerpt": " ".join(ln[max(0, i - 1):min(len(ln), i + 4)]),
                        })
    write_tsv(OUT_DIR / "latch_concrete_examples.tsv", ex_rows)
    print("DONE.")


if __name__ == "__main__":
    main()
