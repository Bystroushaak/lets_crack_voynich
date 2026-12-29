#!/usr/bin/env python3
"""
M131 (Task 46): Locating the Exact Source of the Surviving 1-2 Line `k/t` Wave in BALNEO
(`f75r-f84v`, Clean Prose P*, `ZL` + `IT`, 300x `probes.dealt_places_noself`).

Answers all 4 questions of `tasks/46_balneo_kt_wave_source.md`:
  1. Per-folio localization across all BALNEO folios (`f75r-f84v`): is the wave uniform
     across BALNEO or concentrated in 2-3 specific folios/drawings?
  2. Leave-out ablation of the top-2 and top-3 highest-contributing folios (ZL & IT).
  3. Cross-paragraph boundary test on the same folio (`mean(par_i) -> mean(par_{i+1})` and
     `last_line(par_i) -> first_body_line(par_{i+1})` vs 300x within-folio paragraph shuffle):
     does the k/t wave continue smoothly across paragraph breaks, or reset at each paragraph?
  4. Stem-pair dissection (`qok/qot` vs `ok/ot` vs `bare/other` vs `EXCL_QOK_QOT` ablation):
     is it driven by one lexical pair (`qokedy/qotedy`) or symmetrically across all k/t pairs?

Calibration Gates (2x 100.0% RT plants over line-shuffled BALNEO):
  - `PLANT_SMOOTH_CONT` : continuous AR(1) k/t wave across entire folio (no paragraph reset)
                          -> lights up BOTH within-para AND cross-para boundary!
  - `PLANT_PARA_RESET`  : AR(1) k/t wave that resets at every paragraph break
                          -> lights up within-para (0/300), ZERO across paragraph breaks!
"""

from __future__ import annotations

import os
import random
import re
import sys
from pathlib import Path
from collections import defaultdict

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

harness.attach_voynich_box()
from box import sources


def bare_kt(w: str) -> int:
    w_no = re.sub(r"c[ktpf]h", "", w)
    hk = "k" in w_no
    ht = "t" in w_no
    if hk and not ht:
        return 0
    if ht and not hk:
        return 1
    return -1


def flip_kt_word(w: str, target_kt: int) -> str:
    out = []
    i = 0
    n = len(w)
    while i < n:
        if i + 2 < n and w[i] == "c" and w[i + 1] in ("k", "t", "p", "f") and w[i + 2] == "h":
            out.append(w[i : i + 3])
            i += 3
        elif w[i] in ("k", "t"):
            out.append("t" if target_kt == 1 else "k")
            i += 1
        else:
            out.append(w[i])
            i += 1
    return "".join(out)


def kt_family(w: str) -> str:
    if w.startswith("qo"):
        return "qok_qot"
    if w.startswith("o"):
        return "ok_ot"
    if w.startswith(("ch", "sh")):
        return "bench_kt"
    return "other_kt"


def load_balneo_folios(reading: str) -> list[dict]:
    """Loads all clean prose P* BALNEO folios (`picture == 'B'`, `language == 'B'`)."""
    out = []
    for pg in sources.pages(reading):
        if pg.language != "B":
            continue
        if str(getattr(pg, "picture", "") or "") != "B":
            continue
        paras = []
        for par in pg.paragraphs:
            lns = [[w.written for w in ln if w.written] for ln in par]
            lns = [ln for ln in lns if ln]
            if lns:
                paras.append(lns)
        if paras:
            out.append({"folio": pg.name, "paras": paras})
    return out


# ---------------------------------------------------------------------------
# Helpers: Line k/t Mean, Within-Para Wave (noself), and Cross-Para Boundary
# ---------------------------------------------------------------------------

def line_kt_mean(ln: list[str], fam_mode: str = "all") -> float:
    vals = []
    for w in ln:
        kt = bare_kt(w)
        if kt == -1:
            continue
        if fam_mode == "all":
            vals.append(kt)
        elif fam_mode == "excl_qok":
            if kt_family(w) != "qok_qot":
                vals.append(kt)
        else:
            if kt_family(w) == fam_mode:
                vals.append(kt)
    return float(np.mean(vals)) if vals else float("nan")


def pearson_gp(grouped) -> float:
    xs, ys = [], []
    for pairs in grouped:
        for (_, a), (_, b) in pairs:
            if not (np.isnan(a) or np.isnan(b)):
                xs.append(a); ys.append(b)
    if len(xs) < 10:
        return 0.0
    x, y = np.array(xs), np.array(ys)
    if np.std(x) < 1e-12 or np.std(y) < 1e-12:
        return 0.0
    return float(np.corrcoef(x, y)[0, 1])


def build_within_para_groups(folios: list[dict], fam_mode: str = "all", excl_folios: set[str] | None = None):
    """Builds centered body-line (ri >= 1) indexed pairs per paragraph for dealt_places_noself."""
    grouped = []
    for f in folios:
        if excl_folios and f["folio"] in excl_folios:
            continue
        for par in f["paras"]:
            body = par[1:]
            if len(body) < 4:
                continue
            vals = [line_kt_mean(ln, fam_mode) for ln in body]
            valid = [v for v in vals if not np.isnan(v)]
            if len(valid) < 3:
                continue
            mu = float(np.mean(valid))
            cvals = [v - mu if not np.isnan(v) else float("nan") for v in vals]
            pairs = [((ri, cvals[ri]), (ri + 1, cvals[ri + 1])) for ri in range(len(body) - 1)]
            if len(pairs) >= 2:
                grouped.append(pairs)
    return grouped


def eval_within_para_wave(folios: list[dict], fam_mode: str = "all", excl_folios: set[str] | None = None, n_perm: int = 300, seed: int = 13101):
    gp = build_within_para_groups(folios, fam_mode=fam_mode, excl_folios=excl_folios)
    obs = pearson_gp(gp)
    nulls = [pearson_gp(probes.dealt_places_noself(gp, seed=seed + k)) for k in range(n_perm)]
    mu = float(np.mean(nulls))
    sd = float(np.std(nulls)) + 1e-9
    n_pairs = sum(1 for ps in gp for (_, a), (_, b) in ps if not (np.isnan(a) or np.isnan(b)))
    return {"obs": obs, "ex": obs - mu, "z": (obs - mu) / sd, "p": sum(1 for v in nulls if v >= obs), "n": n_pairs}


def eval_cross_para_boundary(folios: list[dict], n_perm: int = 300, seed: int = 13120) -> dict:
    """
    Tests whether the k/t wave crosses paragraph boundaries on the SAME folio:
      - `PAR_MEAN`: Pearson r of (mean_kt(par_i), mean_kt(par_{i+1})) centered per folio
                    vs 300x within-folio shuffle of paragraph order (noself)!
      - `LAST_TO_FIRST`: Pearson r of (last_line_kt(par_i), first_body_line_kt(par_{i+1}))
                         centered per folio vs 300x within-folio paragraph-order shuffle!
    """
    gp_mean = []
    gp_bnd = []
    for f in folios:
        ps = [p for p in f["paras"] if len(p) >= 2]
        if len(ps) < 3:
            continue
        p_means = []
        p_lasts = []
        p_firsts = []
        for p in ps:
            all_ws = [w for ln in p[1:] for w in ln]
            kts = [bare_kt(w) for w in all_ws if bare_kt(w) != -1]
            p_means.append(float(np.mean(kts)) if kts else float("nan"))
            p_lasts.append(line_kt_mean(p[-1]))
            p_firsts.append(line_kt_mean(p[1]))

        m_mu = float(np.nanmean(p_means)) if any(not np.isnan(x) for x in p_means) else 0.0
        l_mu = float(np.nanmean(p_lasts)) if any(not np.isnan(x) for x in p_lasts) else 0.0
        f_mu = float(np.nanmean(p_firsts)) if any(not np.isnan(x) for x in p_firsts) else 0.0

        pm_pairs = [((i, p_means[i] - m_mu), (i + 1, p_means[i + 1] - m_mu)) for i in range(len(ps) - 1)]
        pb_pairs = [((i, p_lasts[i] - l_mu), (i + 1, p_firsts[i + 1] - f_mu)) for i in range(len(ps) - 1)]
        if len(pm_pairs) >= 2:
            gp_mean.append(pm_pairs)
            gp_bnd.append(pb_pairs)

    def run_gp(gp, sd_off):
        obs = pearson_gp(gp)
        nulls = [pearson_gp(probes.dealt_places_noself(gp, seed=seed + sd_off + k)) for k in range(n_perm)]
        mu = float(np.mean(nulls))
        sd = float(np.std(nulls)) + 1e-9
        return obs - mu, (obs - mu) / sd, sum(1 for v in nulls if v >= obs)

    return {"par_mean": run_gp(gp_mean, 0), "last_first": run_gp(gp_bnd, 1000)}


# ---------------------------------------------------------------------------
# 100% RT Calibration Plants (Smooth Continuous Across Folio vs Paragraph Reset)
# ---------------------------------------------------------------------------

def make_plant_balneo(folios: list[dict], reset_para: bool = False, strength: float = 0.45, seed: int = 13150) -> list[dict]:
    rng = random.Random(seed)
    out = []
    n_rt = 0
    for f in folios:
        # First shuffle body lines within each paragraph & paragraph order to erase real B wave
        ps = []
        for p in f["paras"]:
            body = [list(ln) for ln in p[1:]]
            rng.shuffle(body)
            ps.append([list(p[0])] + body)
        rng.shuffle(ps)

        z = 0.0
        new_ps = []
        for p in ps:
            if reset_para:
                z = rng.gauss(0.0, 1.0)
            new_p = [list(p[0])]
            for ln in p[1:]:
                z = 0.78 * z + rng.gauss(0.0, 1.0)
                tgt = 1 if z >= 0 else 0
                nl = []
                for w in ln:
                    kt = bare_kt(w)
                    if kt != -1 and rng.random() < strength:
                        w2 = flip_kt_word(w, tgt)
                        assert flip_kt_word(w2, kt) == w
                        nl.append(w2); n_rt += 1
                    else:
                        nl.append(w)
                new_p.append(nl)
            new_ps.append(new_p)
        out.append({"folio": f["folio"], "paras": new_ps})
    assert n_rt > 150
    return out


def main():
    print("=" * 124)
    print("M131 (Task 46): Locating the Source of the Surviving 1-2 Line k/t Wave in BALNEO (f75r-f84v, ZL + IT)")
    print("=" * 124)

    bal_zl = load_balneo_folios("zl")
    bal_it = load_balneo_folios("it")
    p_cont = make_plant_balneo(bal_zl, reset_para=False, strength=0.45, seed=13150)
    p_rst = make_plant_balneo(bal_zl, reset_para=True, strength=0.45, seed=13151)

    # --- PART 1: Per-Folio Localization Across BALNEO (ZL & IT) ---
    print("\n--- PART 1: Per-Folio Localization of BALNEO k/t Wave (sorted by ZL contribution, 300x noself) ---")
    hdr1 = f"{'Folio':8s} | {'N_pr ZL':>7s} {'ZL ex_r (z, p/300)':>21s} | {'N_pr IT':>7s} {'IT ex_r (z, p/300)':>21s} | {'ZL cov_share':>12s}"
    print(hdr1)
    print("-" * len(hdr1))

    # Compute per-folio stats and covariance contributions
    it_by_name = {f["folio"]: f for f in bal_it}
    fol_stats = []
    for fz in bal_zl:
        fn = fz["folio"]
        rz = eval_within_para_wave([fz], n_perm=300, seed=13101)
        fi = it_by_name.get(fn)
        ri = eval_within_para_wave([fi], n_perm=300, seed=13102) if fi else {"n": 0, "ex": 0.0, "z": 0.0, "p": 300}
        # Approximate contribution = n * ex_r
        fol_stats.append((fn, rz, ri, rz["n"] * rz["ex"]))

    tot_pos = sum(max(0.0, c) for _, _, _, c in fol_stats) + 1e-9
    fol_stats.sort(key=lambda x: x[3], reverse=True)
    for fn, rz, ri, contrib in fol_stats:
        if rz["n"] < 5:
            continue
        sh_pct = 100.0 * contrib / tot_pos
        print(
            f"{fn:8s} | {rz['n']:7d} {rz['ex']:+6.3f} ({rz['z']:+4.1f}, {rz['p']:3d}) | "
            f"{ri['n']:7d} {ri['ex']:+6.3f} ({ri['z']:+4.1f}, {ri['p']:3d}) | {sh_pct:+10.1f}%"
        )

    top2 = {x[0] for x in fol_stats[:2]}
    top3 = {x[0] for x in fol_stats[:3]}
    print(f"\n  Top-2 ZL folios: {sorted(top2)} | Top-3 ZL folios: {sorted(top3)}")

    # --- PART 2: Leave-Out Top-2 / Top-3 Folios & Stem-Pair Dissection ---
    print("\n--- PART 2: Leave-Out Top-2/3 Folios & Stem-Pair Dissection (300x dealt_places_noself) ---")
    hdr2 = f"{'Subset / Stem Family':26s} | {'ZL N':>5s} {'ZL ex_r (z, p/300)':>21s} | {'IT N':>5s} {'IT ex_r (z, p/300)':>21s}"
    print(hdr2)
    print("-" * len(hdr2))
    for label, fam, excl in [
        ("ALL BALNEO (baseline)",    "all",      None),
        ("LEAVE OUT TOP-2 FOLIOS",   "all",      top2),
        ("LEAVE OUT TOP-3 FOLIOS",   "all",      top3),
        ("ONLY qok-/qot- family",    "qok_qot",  None),
        ("ONLY ok-/ot- family",      "ok_ot",    None),
        ("ONLY bench ch/sh+k/t",     "bench_kt", None),
        ("ONLY other/bare k/t",      "other_kt", None),
        ("EXCL qok-/qot- (all rest)","excl_qok", None),
    ]:
        rz = eval_within_para_wave(bal_zl, fam_mode=fam, excl_folios=excl, n_perm=300, seed=13110)
        ri = eval_within_para_wave(bal_it, fam_mode=fam, excl_folios=excl, n_perm=300, seed=13111)
        print(
            f"{label:26s} | {rz['n']:5d} {rz['ex']:+6.3f} ({rz['z']:+4.1f}, {rz['p']:3d}) | "
            f"{ri['n']:5d} {ri['ex']:+6.3f} ({ri['z']:+4.1f}, {ri['p']:3d})"
        )

    # --- PART 3: Cross-Paragraph Boundary Test (Same Folio, par_i -> par_{i+1}) ---
    print("\n--- PART 3: Cross-Paragraph Boundary Test (Same Folio, 300x Within-Folio Paragraph Shuffle) ---")
    hdr3 = f"{'Corpus':20s} | {'WITHIN_PARA (z, p)':>21s} | {'PAR_MEAN i->i+1 (z,p)':>22s} | {'LAST->FIRST (z, p)':>21s}"
    print(hdr3)
    print("-" * len(hdr3))
    for name, ds in [
        ("PLANT_SMOOTH_CONT", p_cont),
        ("PLANT_PARA_RESET",  p_rst),
        ("BALNEO_ZL",         bal_zl),
        ("BALNEO_IT",         bal_it),
    ]:
        rw = eval_within_para_wave(ds, n_perm=300, seed=13130)
        rc = eval_cross_para_boundary(ds, n_perm=300, seed=13140)
        pm = rc["par_mean"]
        lf = rc["last_first"]
        print(
            f"{name:20s} | {rw['ex']:+6.3f} ({rw['z']:+4.1f}, {rw['p']:3d}) | "
            f"{pm[0]:+6.3f} ({pm[1]:+4.1f}, {pm[2]:3d})  | {lf[0]:+6.3f} ({lf[1]:+4.1f}, {lf[2]:3d})"
        )


if __name__ == "__main__":
    main()
