#!/usr/bin/env python3
"""
I615: Left vs. right held-out predictability of the initial sh vs. ch hook
(continuing Astra II's I604 on f76v.13-14 and I605) and page-and-ending
stratified adjacent sh -> sh coupling (lag+1 vs. lag+2).
Text-level measurement; does not call box.wheel.
"""

from collections import defaultdict
import csv
import math
from pathlib import Path
import random
import sys

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from box import sources

OUT_DIR = Path(__file__).resolve().parent
SEED = 20261221
ALPHA = 5.0
N_BOOT = 500
N_PERM = 500
N_PLANT = 5


def wtext(tok):
    r = tok.readings()
    return "".join(r[0]) if r and r[0] else ""


def end4(w):
    for e in ("y", "l", "r", "n"):
        if w.endswith(e):
            return e
    return "oth"


def scls(w, merge_bench=False):
    for p in ("qo", "o"):
        if w.startswith(p) and len(w) > len(p) and w[len(p)] in "ktpf":
            return p
    if w and w[0] in "ktpf":
        return "BARE"
    if w.startswith("sh"):
        return "bench" if merge_bench else "sh"
    if w.startswith("ch"):
        return "bench" if merge_bench else "ch"
    return "oth"


def load_pages(ed, lang):
    out = []
    for p in sources.pages(ed):
        if p.language != lang:
            continue
        lns = []
        for li, ln in enumerate(p.lines(), 1):
            ws = [wtext(t) for t in ln if wtext(t)]
            if ws:
                lns.append((li, ws))
        if lns:
            out.append((p.name, str(p.hand), lns))
    return out


def load_agreed_pages(lang):
    zl = {pn: (h, lns) for pn, h, lns in load_pages("zl", lang)}
    it = {pn: (h, lns) for pn, h, lns in load_pages("it", lang)}
    out = []
    for pn, (h, lns) in zl.items():
        if pn not in it:
            continue
        ilns = it[pn][1]
        good = [
            (li, ws)
            for idx, (li, ws) in enumerate(lns)
            if idx < len(ilns) and ws == ilns[idx][1]
        ]
        if good:
            out.append((pn, h, good))
    return out


def extract_masked_sites(pages):
    train, test = [], []
    for pi, (pn, hand, lns) in enumerate(pages):
        bucket = train if pi % 2 == 0 else test
        for _, ws in lns:
            for i in range(1, len(ws) - 1):
                w = ws[i]
                if not (w.startswith("sh") or w.startswith("ch")) or len(w) < 3:
                    continue
                wL, wR = ws[i - 1], ws[i + 1]
                if wL == w or wR == w:
                    continue
                bucket.append({
                    "page": pn,
                    "hand": hand,
                    "y": 1 if w.startswith("sh") else 0,
                    "L_s": scls(wL, False),
                    "R_s": scls(wR, False),
                    "L_sm": scls(wL, True),
                    "R_sm": scls(wR, True),
                    "L_e": end4(wL),
                    "R_e": end4(wR),
                    "rem": w[2:],
                })
    return train, test


def per_token_loglosses(train, test, feat_fn):
    cnt = defaultdict(lambda: [0, 0])
    g = [0, 0]
    for r in train:
        y = r["y"]
        g[y] += 1
        cnt[feat_fn(r)][y] += 1
    p_g = (g[1] + 0.5) / (g[0] + g[1] + 1.0)
    losses = []
    preds = []
    for r in test:
        y = r["y"]
        c0, c1 = cnt[feat_fn(r)]
        p1 = (c1 + ALPHA * p_g) / (c0 + c1 + ALPHA)
        preds.append(1 if p1 >= 0.5 else 0)
        p = p1 if y == 1 else (1.0 - p1)
        losses.append(-math.log2(max(p, 1e-12)))
    return losses, preds, p_g


def folio_bootstrap_diff(test, losses_r, losses_l, rng, n_boot=N_BOOT):
    by_page = defaultdict(list)
    for r, lr, ll in zip(test, losses_r, losses_l):
        # gain_R - gain_L = (-lr) - (-ll) = ll - lr
        by_page[r["page"]].append(ll - lr)
    pages = sorted(by_page.keys())
    n_p = len(pages)
    if n_p == 0:
        return 0, 0.0
    pos = 0
    diffs = []
    for _ in range(n_boot):
        tot = 0.0
        cnt = 0
        for _ in range(n_p):
            vals = by_page[pages[rng.randrange(n_p)]]
            tot += sum(vals)
            cnt += len(vals)
        d = tot / cnt if cnt else 0.0
        diffs.append(d)
        if d > 0.0:
            pos += 1
    return pos, float(np.mean(diffs))


def synthesize_planted_pages(real_pages, mode, rng):
    """
    Generate synthetic corpora on the exact ZL_B folio/line skeleton:
    - PLANT_BACKWARD: sh at w_i driven by w_{i-1} being qo- (+25 pp), w_{i+1} independent.
    - PLANT_FORWARD: free 1-bit sh at w_i (P=0.37) drives w_{i+1} qo- (+20 pp) and sh (+15 pp).
    """
    # Collect representative tokens by class from real_pages
    end_pool = ("y", "l", "r", "n", "o")
    rems = ("edy", "ey", "ol", "or", "al", "ar", "eedy", "ckhy")

    def make_tok(cls, end_ch):
        if cls == "qo":
            return f"qok{end_ch}"
        if cls == "o":
            return f"ok{end_ch}"
        if cls == "BARE":
            return f"ke{end_ch}"
        if cls == "sh":
            return "sh" + rng.choice(rems)
        if cls == "ch":
            return "ch" + rng.choice(rems)
        return f"da{end_ch}"

    syn_pages = []
    for pn, hand, lns in real_pages:
        syn_lns = []
        for li, ws in lns:
            n = len(ws)
            out_ws = []
            prev_cls = "oth"
            for idx in range(n):
                e = rng.choice(end_pool)
                if mode == "PLANT_BACKWARD":
                    r = rng.random()
                    if r < 0.25:
                        # bench word: sh probability depends on prev_cls == 'qo'
                        p_sh = 0.55 if prev_cls == "qo" else 0.30
                        cls = "sh" if rng.random() < p_sh else "ch"
                    elif r < 0.50:
                        cls = "qo"
                    elif r < 0.70:
                        cls = "o"
                    elif r < 0.80:
                        cls = "BARE"
                    else:
                        cls = "oth"
                else:
                    # PLANT_FORWARD: if prev_cls == 'sh', raise qo (+20 pp) and sh (+15 pp among benches)
                    if prev_cls == "sh":
                        r = rng.random()
                        if r < 0.45:
                            cls = "qo"
                        elif r < 0.60:
                            cls = "o"
                        elif r < 0.68:
                            cls = "BARE"
                        elif r < 0.81:
                            cls = "sh"
                        elif r < 0.93:
                            cls = "ch"
                        else:
                            cls = "oth"
                    else:
                        r = rng.random()
                        if r < 0.25:
                            cls = "qo"
                        elif r < 0.48:
                            cls = "o"
                        elif r < 0.58:
                            cls = "BARE"
                        elif r < 0.67:
                            cls = "sh"
                        elif r < 0.83:
                            cls = "ch"
                        else:
                            cls = "oth"
                tok = make_tok(cls, e)
                # Ensure no accidental exact adjacent repeat
                if out_ws and tok == out_ws[-1]:
                    tok = tok + "a"
                out_ws.append(tok)
                prev_cls = cls
            syn_lns.append((li, out_ws))
        syn_pages.append((pn, hand, syn_lns))
    return syn_pages


def run_part_a(datasets, rng):
    models = [
        ("L_start", 6, lambda r: r["L_s"]),
        ("R_start", 6, lambda r: r["R_s"]),
        ("L_start_merged", 5, lambda r: r["L_sm"]),
        ("R_start_merged", 5, lambda r: r["R_sm"]),
        ("L_end", 5, lambda r: r["L_e"]),
        ("R_end", 5, lambda r: r["R_e"]),
        ("L_start_end", 30, lambda r: (r["L_s"], r["L_e"])),
        ("R_start_end", 30, lambda r: (r["R_s"], r["R_e"])),
        ("BODY_rem", -1, lambda r: r["rem"]),
    ]

    rows = []
    boot_summary = {}

    def eval_dataset(ds_name, pages):
        train, test = extract_masked_sites(pages)
        n_tr, n_te = len(train), len(test)
        p_sh_tr = sum(r["y"] for r in train) / n_tr
        base_ch = 100.0 * sum(r["y"] == 0 for r in test) / n_te
        h0 = -sum(math.log2(p_sh_tr if r["y"] else (1.0 - p_sh_tr)) for r in test) / n_te

        loss_map = {}
        for mname, n_cells, fn in models:
            losses, preds, _ = per_token_loglosses(train, test, fn)
            loss_map[mname] = losses
            acc = 100.0 * sum(p == r["y"] for p, r in zip(preds, test)) / n_te
            hce = float(np.mean(losses))
            gain = h0 - hce
            rows.append({
                "dataset": ds_name,
                "model": mname,
                "n_cells": n_cells,
                "n_train": n_tr,
                "n_test": n_te,
                "always_ch_pct": round(base_ch, 3),
                "acc_pct": round(acc, 3),
                "acc_gain_pp": round(acc - base_ch, 3),
                "H0_bits": round(h0, 4),
                "H_ce_bits": round(hce, 4),
                "gain_bits": round(gain, 4),
                "residual_H_pct": round(100.0 * hce / h0, 2),
                "boot_R_gt_L": -1,
            })

        pos_m, _ = folio_bootstrap_diff(test, loss_map["R_start_merged"], loss_map["L_start_merged"], rng)
        pos_s, _ = folio_bootstrap_diff(test, loss_map["R_start"], loss_map["L_start"], rng)
        boot_summary[ds_name] = (pos_m, pos_s)
        for row in rows[-len(models):]:
            if row["model"] == "R_start_merged":
                row["boot_R_gt_L"] = pos_m
            elif row["model"] == "R_start":
                row["boot_R_gt_L"] = pos_s

    for ds_name, pages in datasets:
        eval_dataset(ds_name, pages)

    # Synthetic polarity controls (5 replicates each on ZL_B skeleton)
    zl_b_pages = dict(datasets)["ZL_B"]
    for pmode in ("PLANT_BACKWARD", "PLANT_FORWARD"):
        r_gt_l_cnt = 0
        lm_gains, rm_gains, res_pcts = [], [], []
        for rep in range(N_PLANT):
            sp = synthesize_planted_pages(zl_b_pages, pmode, rng)
            train, test = extract_masked_sites(sp)
            p_sh_tr = sum(r["y"] for r in train) / len(train)
            h0 = -sum(math.log2(p_sh_tr if r["y"] else (1.0 - p_sh_tr)) for r in test) / len(test)
            ll_l, _, _ = per_token_loglosses(train, test, lambda r: r["L_sm"])
            ll_r, _, _ = per_token_loglosses(train, test, lambda r: r["R_sm"])
            gl = h0 - float(np.mean(ll_l))
            gr = h0 - float(np.mean(ll_r))
            lm_gains.append(gl)
            rm_gains.append(gr)
            res_pcts.append(100.0 * float(np.mean(ll_r)) / h0)
            if gr > gl:
                r_gt_l_cnt += 1
        rows.append({
            "dataset": f"{pmode}_mean5",
            "model": "L_start_merged",
            "n_cells": 5,
            "n_train": 0,
            "n_test": 0,
            "always_ch_pct": 0.0,
            "acc_pct": 0.0,
            "acc_gain_pp": 0.0,
            "H0_bits": 0.0,
            "H_ce_bits": 0.0,
            "gain_bits": round(float(np.mean(lm_gains)), 4),
            "residual_H_pct": 0.0,
            "boot_R_gt_L": r_gt_l_cnt,
        })
        rows.append({
            "dataset": f"{pmode}_mean5",
            "model": "R_start_merged",
            "n_cells": 5,
            "n_train": 0,
            "n_test": 0,
            "always_ch_pct": 0.0,
            "acc_pct": 0.0,
            "acc_gain_pp": 0.0,
            "H0_bits": 0.0,
            "H_ce_bits": 0.0,
            "gain_bits": round(float(np.mean(rm_gains)), 4),
            "residual_H_pct": round(float(np.mean(res_pcts)), 2),
            "boot_R_gt_L": r_gt_l_cnt,
        })

    return rows, boot_summary


def mh_from_strata(strata):
    num = den = 0.0
    t1 = s1 = t0 = s0 = 0
    for ys1, ys0 in strata.values():
        n1, n0 = len(ys1), len(ys0)
        if n1 == 0 or n0 == 0:
            continue
        k1, k0 = sum(ys1), sum(ys0)
        t1 += n1
        s1 += k1
        t0 += n0
        s0 += k0
        w = (n1 * n0) / (n1 + n0)
        num += w * ((k1 / n1) - (k0 / n0))
        den += w
    mh = 100.0 * num / den if den else 0.0
    return mh, s1, t1, s0, t0


def mh_perm_test(strata, rng, n_perm=N_PERM):
    obs, s1, t1, s0, t0 = mh_from_strata(strata)
    active = []
    for ys1, ys0 in strata.values():
        n1, n0 = len(ys1), len(ys0)
        if n1 > 0 and n0 > 0:
            active.append((n1, n0, ys1 + ys0))
    ge = 0
    for _ in range(n_perm):
        num = den = 0.0
        for n1, n0, pool in active:
            p = list(pool)
            rng.shuffle(p)
            k1 = sum(p[:n1])
            k0 = sum(p[n1:])
            w = (n1 * n0) / (n1 + n0)
            num += w * ((k1 / n1) - (k0 / n0))
            den += w
        val = 100.0 * num / den if den else 0.0
        if abs(val) >= abs(obs) - 1e-12:
            ge += 1
    pval = (1 + ge) / (n_perm + 1)
    return obs, pval, s1, t1, s0, t0


def run_part_b(datasets, rng):
    rows = []

    def add_test(label, pages, lag, hand_filter=None, end_filter=None):
        strata = defaultdict(lambda: ([], []))
        for pn, hand, lns in pages:
            if hand_filter is not None and hand != hand_filter:
                continue
            for _, ws in lns:
                for i in range(1, len(ws) - lag):
                    w0, wt = ws[i], ws[i + lag]
                    if w0 == wt:
                        continue
                    if not (w0.startswith("sh") or w0.startswith("ch")):
                        continue
                    if not (wt.startswith("sh") or wt.startswith("ch")):
                        continue
                    e0 = end4(w0)
                    if end_filter is not None and e0 != end_filter:
                        continue
                    y = 1 if wt.startswith("sh") else 0
                    key = (pn, e0)
                    if w0.startswith("sh"):
                        strata[key][0].append(y)
                    else:
                        strata[key][1].append(y)
        mh, pval, s1, t1, s0, t0 = mh_perm_test(strata, rng)
        rows.append({
            "slice": label,
            "lag": lag,
            "sh_hits": s1,
            "sh_n": t1,
            "sh_pct": round(100.0 * s1 / t1, 2) if t1 else 0.0,
            "ch_hits": s0,
            "ch_n": t0,
            "ch_pct": round(100.0 * s0 / t0, 2) if t0 else 0.0,
            "mh_diff_pp": round(mh, 2),
            "perm_p": round(pval, 4),
            "n_perm": N_PERM,
        })

    ds_map = dict(datasets)
    for ds_name, pages in datasets:
        add_test(ds_name, pages, 1)
        add_test(ds_name, pages, 2)

    # Hand splits
    for tr in ("ZL", "IT"):
        add_test(f"{tr}_B_hand2", ds_map[f"{tr}_B"], 1, hand_filter="2")
        add_test(f"{tr}_B_hand2", ds_map[f"{tr}_B"], 2, hand_filter="2")
        add_test(f"{tr}_B_hand3", ds_map[f"{tr}_B"], 1, hand_filter="3")
        add_test(f"{tr}_B_hand3", ds_map[f"{tr}_B"], 2, hand_filter="3")
        add_test(f"{tr}_A_hand1", ds_map[f"{tr}_A"], 1, hand_filter="1")
        add_test(f"{tr}_A_hand1", ds_map[f"{tr}_A"], 2, hand_filter="1")

    # Ending breakdown on ZL_B and IT_B
    for tr in ("ZL", "IT"):
        for e0 in ("y", "l", "r", "n"):
            add_test(f"{tr}_B_end_{e0}", ds_map[f"{tr}_B"], 1, end_filter=e0)

    # Concrete agreed ZL∩IT_B examples (anchored on f76v.13-14 plus agreed sh->sh after -l/-r/-n)
    ex_rows = []
    zl_b = {pn: (h, dict(lns)) for pn, h, lns in ds_map["ZL_B"]}
    it_b = {pn: (h, dict(lns)) for pn, h, lns in ds_map["IT_B"]}
    for li in (13, 14):
        zws = zl_b["f76v"][1][li]
        iws = it_b["f76v"][1][li]
        ex_rows.append({
            "category": "I604_anchor_f76v",
            "folio_line": f"f76v.{li}",
            "hand": zl_b["f76v"][0],
            "zl_eq_it": zws == iws,
            "excerpt": " ".join(zws[:6]),
        })
    seen_end = defaultdict(int)
    for pn, hand, lns in ds_map["ZLandIT_B"]:
        for li, ws in lns:
            for i in range(1, len(ws) - 1):
                w0, w1 = ws[i], ws[i + 1]
                if w0 != w1 and w0.startswith("sh") and w1.startswith("sh"):
                    e0 = end4(w0)
                    if e0 in ("l", "r", "n") and seen_end[e0] < 6:
                        seen_end[e0] += 1
                        lo = max(0, i - 1)
                        hi = min(len(ws), i + 3)
                        ex_rows.append({
                            "category": f"agreed_sh_sh_end_{e0}",
                            "folio_line": f"{pn}.{li}",
                            "hand": hand,
                            "zl_eq_it": True,
                            "excerpt": " ".join(ws[lo:hi]),
                        })
    return rows, ex_rows


def write_tsv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def main():
    rng = random.Random(SEED)
    datasets = [
        ("ZL_B", load_pages("zl", "B")),
        ("IT_B", load_pages("it", "B")),
        ("ZLandIT_B", load_agreed_pages("B")),
        ("ZL_A", load_pages("zl", "A")),
        ("IT_A", load_pages("it", "A")),
    ]

    rows_a, boot_summary = run_part_a(datasets, rng)
    write_tsv(OUT_DIR / "masked_sh_prediction.tsv", rows_a)
    print("Part A (masked sh/ch held-out odd->even):")
    for r in rows_a:
        if r["model"] in ("L_start", "R_start", "L_start_merged", "R_start_merged", "BODY_rem"):
            print(
                f"  {r['dataset']:20s} | {r['model']:14s}: gain={r['gain_bits']:+.4f} b | "
                f"acc={r['acc_pct']:5.2f}% ({r['acc_gain_pp']:+5.2f} pp) | resH={r['residual_H_pct']:5.2f}% | boot={r['boot_R_gt_L']}"
            )

    rows_b, ex_rows = run_part_b(datasets, rng)
    write_tsv(OUT_DIR / "sh_to_sh_coupling.tsv", rows_b)
    write_tsv(OUT_DIR / "sh_examples.tsv", ex_rows)
    print("\nPart B (sh->sh stratified by (page, prev_end4)):")
    for r in rows_b:
        print(
            f"  {r['slice']:14s} lag+{r['lag']}: MH={r['mh_diff_pp']:+6.2f} pp (p={r['perm_p']:.4f}) | "
            f"sh={r['sh_hits']}/{r['sh_n']} ({r['sh_pct']}%) vs ch={r['ch_hits']}/{r['ch_n']} ({r['ch_pct']}%)"
        )


if __name__ == "__main__":
    main()
