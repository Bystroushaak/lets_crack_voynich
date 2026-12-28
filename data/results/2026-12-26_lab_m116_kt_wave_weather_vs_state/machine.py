#!/usr/bin/env python3
"""
M116 (Task 32): Dissecting the Surviving Smooth k/t Wave (RESID_r +0.23, 0/300 in BALNEO &
STARS from M112/M115) — Coupled Local Hand-Weather Drift vs Independent k/t State.

Tests on Clean Prose P* (body lines ri >= 1, ZL + IT, 300x `probes.dealt_places_noself`):
  1. Do the other 4 bifolio weather knobs (`o-/qo-`, `ee`, `-edy`, `-aiin`) ALSO have a 1-2 line
     smooth wave inside paragraphs (general local hand-weather drift), or is `k/t` unique?
  2. Multivariate OLS residualization: after regressing line-level `t/(k+t)` on
     `[line_len, norm_pos, frac_oqo, frac_ee, frac_edy, frac_aiin]` (centered per paragraph),
     does the k/t wave survive (`RESID_4KNOB`), or is it absorbed by the 4 weather knobs?
  3. Cross-prefix test (`o-(r) <-> qo-(r+1)` & `qo-(r) <-> o-(r+1)`): if a latent k/t state
     (or wheel setting) drives the wave, `ok-/ot-` on line `r` must predict `qok-/qot-` on
     line `r+1` (even though they share ZERO words and different prefixes!).

Calibration Gates (2x 100.0% RT reversible plants):
  - PLANT_INDEP_KT_WAVE   : latent AR(1) 2-line k/t wave across ALL prefixes -> survives
                            RESID_4KNOB AND lights up CROSS_PREFIX `o- <-> qo-` (0/300)!
  - PLANT_COUPLED_WEATHER : 2-line weather wave where k/t follows `frac_oqo + frac_edy` ->
                            lights up RAW k/t wave, drops to NULL after RESID_4KNOB!
"""

from __future__ import annotations

import os
import random
import re
import sys
from pathlib import Path

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

harness.attach_voynich_box()
from box import sources


# ---------------------------------------------------------------------------
# Helpers: Clean Prose P*, Bare k/t, Prefix Classes, and 4 Weather Knobs
# ---------------------------------------------------------------------------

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


def load_b_prose_paragraphs(reading: str, section_filter: set[str] | None = None) -> list[dict]:
    """
    Loads clean prose paragraphs (`kind='P'`) of Currier B with >= 4 body lines (ri >= 1).
    """
    out = []
    for pg in sources.pages(reading):
        if pg.language != "B":
            continue
        sec = str(getattr(pg, "picture", "") or "")
        if section_filter is not None and sec not in section_filter:
            continue
        for par in pg.paragraphs:
            if len(par) < 5:  # FIRST_LINE + at least 4 body lines
                continue
            body = [[w.written for w in ln if w.written] for ln in par[1:]]
            body = [ln for ln in body if ln]
            if len(body) >= 4:
                out.append({"folio": pg.name, "sec": sec, "hand": str(pg.hand), "lines": body})
    return out


def line_features(ln: list[str]) -> dict[str, float]:
    n = max(1, len(ln))
    kts = [bare_kt(w) for w in ln]
    kts_v = [v for v in kts if v != -1]
    qo_kts = [bare_kt(w) for w in ln if w.startswith("qo") and bare_kt(w) != -1]
    o_kts = [bare_kt(w) for w in ln if w.startswith("o") and not w.startswith("qo") and bare_kt(w) != -1]

    return {
        "n": float(n),
        "kt": float(np.mean(kts_v)) if kts_v else float("nan"),
        "kt_qo": float(np.mean(qo_kts)) if qo_kts else float("nan"),
        "kt_o": float(np.mean(o_kts)) if o_kts else float("nan"),
        "oqo": sum(1 for w in ln if w.startswith("o") or w.startswith("qo")) / n,
        "ee": sum(1 for w in ln if "ee" in w) / n,
        "edy": sum(1 for w in ln if w.endswith("edy") or w.endswith("dy")) / n,
        "aiin": sum(1 for w in ln if w.endswith("aiin") or w.endswith("ain")) / n,
    }


def pearson_pairs(grouped_indexed_pairs) -> float:
    xs, ys = [], []
    for pairs in grouped_indexed_pairs:
        for (_, a), (_, b) in pairs:
            if not (np.isnan(a) or np.isnan(b)):
                xs.append(a)
                ys.append(b)
    if len(xs) < 15:
        return 0.0
    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    sx, sy = np.std(x), np.std(y)
    if sx < 1e-12 or sy < 1e-12:
        return 0.0
    return float(np.corrcoef(x, y)[0, 1])


def eval_noself_wave(grouped_indexed_pairs, n_perm: int = 300, seed: int = 11601) -> tuple[float, float, int]:
    obs = pearson_pairs(grouped_indexed_pairs)
    nulls = []
    for k in range(n_perm):
        sh = probes.dealt_places_noself(grouped_indexed_pairs, seed=seed + k)
        nulls.append(pearson_pairs(sh))
    mu = float(np.mean(nulls))
    sd = float(np.std(nulls)) + 1e-9
    p = sum(1 for v in nulls if v >= obs)
    return obs - mu, (obs - mu) / sd, p


def build_feature_wave_pairs(paras: list[dict], feat_key: str, lag: int = 1, residualize_4knobs: bool = False):
    """
    Builds paragraph-grouped indexed pairs `((r, val_r), (r+lag, val_{r+lag}))` centered
    per paragraph. If `residualize_4knobs=True`, first fits pooled OLS of `feat_key` on
    `[n, norm_pos, oqo, ee, edy, aiin]` (within-paragraph centered) and uses the OLS residuals!
    """
    # Compute all line features per paragraph
    par_feats = []
    X_rows, y_rows = [], []
    for par in paras:
        lns = par["lines"]
        L = len(lns)
        fs = [line_features(ln) for ln in lns]
        # Paragraph means for centering
        means = {}
        for k in ("n", "oqo", "ee", "edy", "aiin", feat_key):
            vs = [f[k] for f in fs if not np.isnan(f[k])]
            means[k] = float(np.mean(vs)) if vs else 0.0
        par_feats.append((fs, means, L))
        if residualize_4knobs:
            for ri, f in enumerate(fs):
                if not np.isnan(f[feat_key]):
                    pos = ri / max(1, L - 1) - 0.5
                    X_rows.append([
                        f["n"] - means["n"],
                        pos,
                        f["oqo"] - means["oqo"],
                        f["ee"] - means["ee"],
                        f["edy"] - means["edy"],
                        f["aiin"] - means["aiin"],
                    ])
                    y_rows.append(f[feat_key] - means[feat_key])

    beta = None
    r2 = 0.0
    if residualize_4knobs and len(X_rows) > 20:
        X = np.array(X_rows, dtype=float)
        y = np.array(y_rows, dtype=float)
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        yhat = X @ beta
        r2 = 1.0 - float(np.var(y - yhat) / (np.var(y) + 1e-12))

    grouped = []
    for fs, means, L in par_feats:
        vals = []
        for ri, f in enumerate(fs):
            v = f[feat_key]
            if np.isnan(v):
                vals.append(float("nan"))
            else:
                vc = v - means[feat_key]
                if residualize_4knobs and beta is not None:
                    pos = ri / max(1, L - 1) - 0.5
                    x = np.array([
                        f["n"] - means["n"], pos,
                        f["oqo"] - means["oqo"], f["ee"] - means["ee"],
                        f["edy"] - means["edy"], f["aiin"] - means["aiin"],
                    ])
                    vc = vc - float(x @ beta)
                vals.append(vc)
        pairs = [((ri, vals[ri]), (ri + lag, vals[ri + lag])) for ri in range(L - lag)]
        if len(pairs) >= 2:
            grouped.append(pairs)
    return grouped, r2


def build_cross_prefix_pairs(paras: list[dict], lag: int = 1):
    """
    Tests whether `o-` prefix k/t on line `r` predicts `qo-` prefix k/t on line `r+lag`
    (and symmetrically `qo-(r) -> o-(r+lag)`), centered per paragraph! Zero shared words!
    """
    grouped_o_qo = []
    grouped_qo_o = []
    for par in paras:
        lns = par["lines"]
        L = len(lns)
        fs = [line_features(ln) for ln in lns]
        vo = [f["kt_o"] for f in fs]
        vq = [f["kt_qo"] for f in fs]
        mo = float(np.nanmean(vo)) if any(not np.isnan(x) for x in vo) else 0.0
        mq = float(np.nanmean(vq)) if any(not np.isnan(x) for x in vq) else 0.0
        poq = [((ri, vo[ri] - mo), (ri + lag, vq[ri + lag] - mq)) for ri in range(L - lag)]
        pqo = [((ri, vq[ri] - mq), (ri + lag, vo[ri + lag] - mo)) for ri in range(L - lag)]
        if len(poq) >= 2:
            grouped_o_qo.append(poq)
            grouped_qo_o.append(pqo)
    return grouped_o_qo, grouped_qo_o


# ---------------------------------------------------------------------------
# 100% RT Calibration Plants (on line-shuffled B paragraphs)
# ---------------------------------------------------------------------------

def shuffle_paragraphs(paras: list[dict], seed: int) -> list[dict]:
    rng = random.Random(seed)
    out = []
    for par in paras:
        lns = [list(ln) for ln in par["lines"]]
        rng.shuffle(lns)
        out.append({**par, "lines": lns})
    return out


def make_plant_indep_kt_wave(base_paras: list[dict], strength: float = 0.42, seed: int = 11610) -> list[dict]:
    """
    100% RT Plant: independent smooth 2-line latent k/t wave across ALL prefixes (o-, qo-, bare).
    Must survive RESID_4KNOB AND light up CROSS_PREFIX (o- <-> qo-)!
    """
    rng = random.Random(seed)
    out = []
    n_rt = 0
    for par in base_paras:
        L = len(par["lines"])
        # Smooth AR(1) latent wave (phi = 0.72)
        z = 0.0
        states = []
        for _ in range(L):
            z = 0.72 * z + rng.gauss(0.0, 1.0)
            states.append(1 if z >= 0 else 0)
        new_lns = []
        for ri, ln in enumerate(par["lines"]):
            tgt = states[ri]
            nl = []
            for w in ln:
                kt = bare_kt(w)
                if kt != -1 and rng.random() < strength:
                    w2 = flip_kt_word(w, tgt)
                    assert flip_kt_word(w2, kt) == w
                    nl.append(w2)
                    n_rt += 1
                else:
                    nl.append(w)
            new_lns.append(nl)
        out.append({**par, "lines": new_lns})
    assert n_rt > 200
    return out


def make_plant_coupled_weather(base_paras: list[dict], seed: int = 11611) -> list[dict]:
    """
    100% RT Plant: sorts/waves lines smoothly by their existing weather score (oqo + edy) and
    drives k/t strictly from that weather score -> RAW k/t wave is strong, RESID_4KNOB drops to NULL!
    """
    rng = random.Random(seed)
    out = []
    n_rt = 0
    for par in base_paras:
        lns = list(par["lines"])
        # Order lines slightly along their (oqo + edy) weather to create a smooth weather wave
        scored = []
        for ln in lns:
            f = line_features(ln)
            sc = f["oqo"] + f["edy"] + rng.gauss(0.0, 0.12)
            scored.append((sc, ln))
        scored.sort(key=lambda x: x[0])
        new_lns = []
        for sc, ln in scored:
            f = line_features(ln)
            # Drive k/t deterministically from line's (oqo + edy) above median
            p_t = min(0.95, max(0.05, 0.1 + 1.4 * (f["oqo"] + f["edy"] - 0.35)))
            nl = []
            for w in ln:
                kt = bare_kt(w)
                if kt != -1 and rng.random() < 0.65:
                    tgt = 1 if rng.random() < p_t else 0
                    w2 = flip_kt_word(w, tgt)
                    assert flip_kt_word(w2, kt) == w
                    nl.append(w2)
                    n_rt += 1
                else:
                    nl.append(w)
            new_lns.append(nl)
        out.append({**par, "lines": new_lns})
    assert n_rt > 200
    return out


def main():
    print("=" * 124)
    print("M116 (Task 32): Dissecting the Surviving Smooth k/t Wave (5 Weather Knobs, RESID_4KNOB, Cross-Prefix o- <-> qo-)")
    print("=" * 124)

    b_zl = load_b_prose_paragraphs("zl")
    b_it = load_b_prose_paragraphs("it")
    bal_zl = load_b_prose_paragraphs("zl", {"B"})
    bal_it = load_b_prose_paragraphs("it", {"B"})
    st_zl = load_b_prose_paragraphs("zl", {"S"})
    st_it = load_b_prose_paragraphs("it", {"S"})

    b_shuf = shuffle_paragraphs(b_zl, seed=11600)
    p_indep = make_plant_indep_kt_wave(b_shuf, strength=0.42, seed=11610)
    p_coupl = make_plant_coupled_weather(b_shuf, seed=11611)

    print("\n--- PART 1: Smooth Lag-1 Wave Across ALL 5 Bifolio Weather Knobs (300x dealt_places_noself, ex_r / z / p) ---")
    hdr1 = f"{'Corpus':16s} | {'k/t RAW':>18s} | {'o-/qo-':>18s} | {'ee':>18s} | {'-edy':>18s} | {'-aiin':>18s}"
    print(hdr1)
    print("-" * len(hdr1))
    for name, ds in [
        ("PLANT_INDEP_KT", p_indep),
        ("PLANT_COUPLED",  p_coupl),
        ("CURRIER_B_ZL",   b_zl),
        ("CURRIER_B_IT",   b_it),
        ("BALNEO_ZL",      bal_zl),
        ("BALNEO_IT",      bal_it),
        ("STARS_ZL",       st_zl),
        ("STARS_IT",       st_it),
    ]:
        cells = []
        for fk in ("kt", "oqo", "ee", "edy", "aiin"):
            gp, _ = build_feature_wave_pairs(ds, fk, lag=1, residualize_4knobs=False)
            ex, z, p = eval_noself_wave(gp, n_perm=300, seed=11620)
            cells.append(f"{ex:+.3f} ({z:+4.1f},{p:3d})")
        print(f"{name:16s} | " + " | ".join(f"{c:>18s}" for c in cells))

    print("\n--- PART 2: k/t Wave After Subtracting All 4 Weather Knobs (RESID_4KNOB) & Cross-Prefix o-(r) <-> qo-(r+1) ---")
    hdr2 = f"{'Corpus':16s} | {'R2_4k':>5s} | {'k/t RESID_4KNOB':>19s} | {'o-(r)->qo-(r+1)':>19s} | {'qo-(r)->o-(r+1)':>19s} | {'k/t SAME qo->qo':>19s}"
    print(hdr2)
    print("-" * len(hdr2))
    for name, ds in [
        ("PLANT_INDEP_KT", p_indep),
        ("PLANT_COUPLED",  p_coupl),
        ("CURRIER_B_ZL",   b_zl),
        ("CURRIER_B_IT",   b_it),
        ("BALNEO_ZL",      bal_zl),
        ("BALNEO_IT",      bal_it),
        ("STARS_ZL",       st_zl),
        ("STARS_IT",       st_it),
    ]:
        gp_res, r2 = build_feature_wave_pairs(ds, "kt", lag=1, residualize_4knobs=True)
        er, zr, pr = eval_noself_wave(gp_res, n_perm=300, seed=11630)
        gp_oq, gp_qo = build_cross_prefix_pairs(ds, lag=1)
        e1, z1, p1 = eval_noself_wave(gp_oq, n_perm=300, seed=11631)
        e2, z2, p2 = eval_noself_wave(gp_qo, n_perm=300, seed=11632)
        gp_qq, _ = build_feature_wave_pairs(ds, "kt_qo", lag=1, residualize_4knobs=False)
        eq, zq, pq = eval_noself_wave(gp_qq, n_perm=300, seed=11633)
        print(
            f"{name:16s} | {r2:5.3f} | {er:+.3f} ({zr:+4.1f}, {pr:3d}) | "
            f"{e1:+.3f} ({z1:+4.1f}, {p1:3d}) | {e2:+.3f} ({z2:+4.1f}, {p2:3d}) | {eq:+.3f} ({zq:+4.1f}, {pq:3d})"
        )


if __name__ == "__main__":
    main()
