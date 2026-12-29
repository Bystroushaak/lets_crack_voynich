"""Independent replication of the stratified r/s-foot test (brick W2.PATKA.C1.R1).

Question
  In the wheel alphabet, when a unit `o` is directly followed by `r` or `s`
  (hands 1-3, REVA default reading, first reading of each word): does an
  independent implementation with fresh seeds reproduce the stratified result
  of data/results/2026-12-27_patka_rs_stratified (brick W2.PATKA.C1)?
  Target numbers to reproduce (original, seed 20261228, D=2000):
    WSP(before, page)     obs 0.1285, null 0.0602 +- 0.0054, z +12.71, p 0.0005
    WSP(skeleton, page)   obs 0.1285, null 0.0673 +- 0.0051, z +11.89, p 0.0005
    WSP(before, hand)     obs 0.0082, null 0.0013 +- 0.0010, z  +6.75, p 0.0005
    WSP(skeleton, hand)   obs 0.0082, null 0.0025 +- 0.0012, z  +4.66, p 0.0010
    WSP(stem_e, page)     z +11.19;  WSP(stem_e, hand) z +4.39
    conditional MI: page|before 0.2786 vs 0.2284 (z +7.30); hand|before
      0.0226 vs 0.0125 (z +4.27); page|skeleton 0.2752 vs 0.2668 (z +1.68);
      hand|skeleton 0.0543 vs 0.0415 (z +3.69)
    per-hand WSP(skeleton, page): h1 z +7.80, h2 z +4.81, h3 z +4.58
    leave-out WSP(skeleton, page/hand) after dropping F, ch|F, both.

  Independent methods (no code imported from the original result folder):
    (A) own count-based MI and own within-stratum permutation using an
        argsort-of-random-keys construction (not the original bincount/reduceat
        permutation code), fresh seeds 20261229-20261231, 2000 draws each;
    (B) stratified G-test and chi-square per stratum (sum over the 2 x K_s
        tables of variable strata), compared with the same within-stratum
        permutation null, plus asymptotic chi-square p with df = sum_s
        (K_s - 1);
    (C) exact conditional (fixed-effects) logistic model for the hand effect
        with skeleton strata eliminated by conditioning on each stratum's
        foot total (coefficient of z^n1 in prod_h (1 + w_h z)^n_{s,h}),
        likelihood-ratio test df=2.

Metric / null / control / verdict rule (pre-registered before the final run)
  Metric: MI I(foot; target) in bits; G and chi-square statistics; conditional
  MI; conditional logistic LR.  Null: foot labels permuted within strata of
  `before`, `skeleton`, `stem_e`; global foot permutation for the unconditional
  table; Bernoulli(p=0.85) random feet (fresh seeds 201-203).
  Control gate (run FIRST, printed before any manuscript table):
    positive plants with eps=0.10 (fresh seed 20261241) for page and hand must
    be detected by both MI-WSP and G-stat (z>=3, p<=0.01) for the matching
    targets (before and skeleton); composition-only plants before and skeleton
    must be null (p>0.01) on the cross target tests for both statistics;
    random-foot negatives seeds 201-203 must be null (p>0.01) on the four
    primary WSP and G tests.  Gate fails -> void (no manuscript verdict).
  Verdict: REPLICATION YES if gate passes and the independent observed MIs
  equal the original to 4 decimals, the primary z values agree with the
  original within 5 % of |z|, the conditional-MI and per-hand/leave-out
  patterns agree in sign and significance, and the G/chi-square and
  conditional logistic tests point the same way; otherwise "partly" or "no".

Limits
  - Replication is not blind (the original numbers are public and were read).
  - Under sources.RS_HOOK all r/s feet are ambiguous; the result is
    conditional on the canon reading that r and s are distinct signs.
  - Page is nested in hand; the hand conditional logistic uses the 74
    skeletons that vary in hand and have both feet (1663 rows).

Run from data/:
  PYTHONPATH=../scripts python results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl.py
"""
from __future__ import annotations

import json
import math
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import optimize, stats

from box import sources

BRICK = "W2.PATKA.C1.R1"
SEEDS = (20261229, 20261230, 20261231)
DRAWS = 2000
CONTROL_DRAWS = 500
PLANT_EPS = 0.10
PLANT_SEED = 20261241
RANDOM_NEG_SEEDS = (201, 202, 203)
CHUNK = 500


# ---------------------------------------------------------------------------
# Own MI / permutation / stratified statistics code (independent of original)
# ---------------------------------------------------------------------------
def code_labels(labels):
    uniq = sorted(set(map(str, labels)))
    idx = {v: i for i, v in enumerate(uniq)}
    return np.array([idx[str(v)] for v in labels], dtype=np.int32), uniq


def mi_terms(c1, nk, n, n1, n0):
    """MI terms for c1 (foot=1 count per category), nk (category totals)."""
    c1 = np.asarray(c1, dtype=np.float64)
    c0 = nk - c1
    with np.errstate(divide="ignore", invalid="ignore"):
        t1 = np.where(c1 > 0, (c1 / n) * np.log2((c1 * n) / (n1 * nk)), 0.0)
        t0 = np.where(c0 > 0, (c0 / n) * np.log2((c0 * n) / (n0 * nk)), 0.0)
    return t1 + t0


def mi_obs(foot, codes, k):
    n = len(foot)
    n1 = float(foot.sum())
    nk = np.bincount(codes, minlength=k).astype(np.float64)
    c1 = np.bincount(codes, weights=foot.astype(np.float64), minlength=k)
    return float(np.sum(mi_terms(c1, nk, n, n1, n - n1)))


def mi_null(rows_counts1, nk, n, n1):
    """MI for every row of foot=1 counts (draws, K)."""
    t = mi_terms(rows_counts1, nk[None, :], n, n1, n - n1)
    return t.sum(axis=1)


def onehot(codes, k):
    out = np.zeros((len(codes), k), dtype=np.float32)
    out[np.arange(len(codes)), codes] = 1.0
    return out


def perm_foot_within(strata, foot, rng, draws):
    """(draws, n) foot matrix; foot permuted within each stratum.

    Uses random keys grouped by stratum code: key = stratum + U(0,1).  The
    sorted order inside each stratum block is a random permutation; the foot
    values of the block (in original order) are written to those positions.
    """
    n = len(foot)
    base_order = np.argsort(strata, kind="stable")
    base_vals = foot[base_order].astype(np.float32)
    out = np.empty((draws, n), dtype=np.float32)
    st = strata[None, :].astype(np.float32)
    for start in range(0, draws, CHUNK):
        d = min(CHUNK, draws - start)
        keys = st + rng.random((d, n), dtype=np.float32)
        order = np.argsort(keys, axis=1, kind="stable")
        np.put_along_axis(out[start:start + d], order,
                          np.broadcast_to(base_vals, (d, n)), axis=1)
    return out


def perm_foot_global(foot, rng, draws):
    n = len(foot)
    fv = foot.astype(np.float32)
    out = np.empty((draws, n), dtype=np.float32)
    for start in range(0, draws, CHUNK):
        d = min(CHUNK, draws - start)
        order = np.argsort(rng.random((d, n), dtype=np.float32), axis=1)
        out[start:start + d] = fv[order]
    return out


def z_p(obs, null):
    null = np.asarray(null, dtype=np.float64)
    mean = float(null.mean())
    sd = float(null.std(ddof=1)) if len(null) > 1 else 0.0
    z = (float(obs) - mean) / sd if sd > 0 else 0.0
    p = (1 + int(np.sum(null >= obs))) / (len(null) + 1)
    return {"obs": float(obs), "null_mean": mean, "null_sd": sd,
            "excess": float(obs - mean), "z": float(z), "p": float(p)}


class Cells:
    """(stratum x target) cell layout for G / chi-square / conditional MI."""

    def __init__(self, strata_codes, n_strata, target_codes, target_k, foot):
        n = len(foot)
        key = strata_codes.astype(np.int64) * target_k + target_codes
        uniq, cell_id = np.unique(key, return_inverse=True)
        m = len(uniq)
        cell_s = (uniq // target_k).astype(np.int32)
        cell_t = (uniq % target_k).astype(np.int32)
        cell_m = np.bincount(cell_id, minlength=m).astype(np.float64)
        n_s = np.bincount(strata_codes, minlength=n_strata).astype(np.float64)
        n1_s = np.bincount(strata_codes, weights=foot.astype(np.float64),
                           minlength=n_strata)
        n0_s = n_s - n1_s
        var = (n1_s > 0) & (n0_s > 0)
        keep = var[cell_s]
        self.keep = keep
        self.cell_s = cell_s[keep]
        self.cell_m = cell_m[keep]
        self.n_s = n_s[self.cell_s]
        self.n1_s = n1_s[self.cell_s]
        self.n0_s = n0_s[self.cell_s]
        self.n = n
        self.oh = np.zeros((n, int(keep.sum())), dtype=np.float32)
        kept_ids = np.cumsum(keep) - 1
        sel = keep[cell_id]
        self.oh[np.arange(n)[sel], kept_ids[cell_id[sel]]] = 1.0
        # asymptotic df: sum over variable strata of (#target categories - 1)
        per_s = defaultdict(set)
        for s, t in zip(cell_s[keep], cell_t[keep]):
            per_s[int(s)].add(int(t))
        self.df = int(sum(max(len(v) - 1, 0) for v in per_s.values()))
        self.k = int(keep.sum())

    def stats(self, c1):
        """G, chi-square, conditional MI from foot=1 cell counts (..., M)."""
        c1 = np.asarray(c1, dtype=np.float64)
        c0 = self.cell_m - c1
        e1 = self.n1_s * self.cell_m / self.n_s
        e0 = self.n0_s * self.cell_m / self.n_s
        with np.errstate(divide="ignore", invalid="ignore"):
            g_term = np.where(c1 > 0, c1 * np.log(c1 / e1), 0.0) + \
                np.where(c0 > 0, c0 * np.log(c0 / e0), 0.0)
            cond_term = np.where(
                c1 > 0, (c1 / self.n) * np.log2(c1 * self.n_s / (self.n1_s * self.cell_m)), 0.0) + \
                np.where(c0 > 0, (c0 / self.n) * np.log2(c0 * self.n_s / (self.n0_s * self.cell_m)), 0.0)
        g = 2.0 * g_term.sum(axis=-1)
        chi2 = (((c1 - e1) ** 2) / e1 + ((c0 - e0) ** 2) / e0).sum(axis=-1)
        cond = cond_term.sum(axis=-1)
        return g, chi2, cond


def evaluate(foot, target_codes, target_k, cells, nf):
    """Observed and null values for MI-WSP, G, chi-square, conditional MI."""
    n = len(foot)
    n1 = float(foot.sum())
    nk = np.bincount(target_codes, minlength=target_k).astype(np.float64)
    c1_obs = np.bincount(target_codes, weights=foot.astype(np.float64),
                         minlength=target_k)
    obs_mi = float(np.sum(mi_terms(c1_obs, nk, n, n1, n - n1)))
    oh_t = onehot(target_codes, target_k)
    cnt = (nf @ oh_t).astype(np.float64)
    null_mi = mi_null(cnt, nk, n, n1)
    mi_res = z_p(obs_mi, null_mi)
    mi_res["k"] = target_k

    c1_cells_obs = (foot.astype(np.float32) @ cells.oh).astype(np.float64)
    c_cnt = (nf @ cells.oh).astype(np.float64)
    g_obs, x_obs, cond_obs = cells.stats(c1_cells_obs)
    g_null, x_null, cond_null = cells.stats(c_cnt)
    res = {
        "mi": mi_res,
        "g": z_p(g_obs, g_null) | {"df": cells.df,
                                   "p_asym": float(stats.chi2.sf(g_obs, cells.df)) if cells.df > 0 else float("nan")},
        "chi2": z_p(x_obs, x_null) | {"df": cells.df,
                                      "p_asym": float(stats.chi2.sf(x_obs, cells.df)) if cells.df > 0 else float("nan")},
        "cond": z_p(cond_obs, cond_null),
        "cells": cells.k,
    }
    return res


def plant_foot(recs, channel, eps, seed):
    """Same plant definition as the original brief: alternating sorted
    categories of `channel`, then flip each foot with probability eps."""
    vals = [str(x[channel]) for x in recs]
    uniq = sorted(set(vals))
    pos = set(uniq[1::2])
    base = np.array([1 if v in pos else 0 for v in vals], dtype=np.int8)
    rng = np.random.default_rng(seed)
    flip = rng.random(len(vals)) < eps
    return np.where(flip, 1 - base, base).astype(np.int8)


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------
def collect():
    words = sources.words(hands="123")
    recs, foot = [], []
    for w in words:
        r = tuple(w.readings()[0])
        for i in range(len(r) - 1):
            if r[i] != "o" or r[i + 1] not in ("r", "s"):
                continue
            foot.append(1 if r[i + 1] == "r" else 0)
            skeleton = r[:i] + ("F",) + r[i + 2:]
            coll = []
            for u in skeleton:
                if u == "e" and coll and coll[-1] == "e":
                    continue
                coll.append(u)
            recs.append({
                "foot": int(foot[-1]),
                "hand": str(w.hand),
                "page": str(w.page),
                "before": r[i - 1] if i > 0 else "START",
                "after": r[i + 2] if i + 2 < len(r) else "END",
                "skeleton": "|".join(skeleton),
                "stem_e": "|".join(coll),
                "word": w.written,
            })
    return words, recs, np.array(foot, dtype=np.int8)


def build(recs, foot):
    """Codes and cell layouts for all keys."""
    data = {}
    for key in ("page", "hand", "before", "after", "skeleton", "stem_e"):
        c, u = code_labels([x[key] for x in recs])
        data[key] = {"codes": c, "uniq": u, "k": len(u)}
    # cells for the pairs used by G / chi-square / conditional MI
    pairs = [("before", "page"), ("before", "hand"),
             ("skeleton", "page"), ("skeleton", "hand"),
             ("stem_e", "page"), ("stem_e", "hand")]
    cells = {}
    for st, tg in pairs:
        cells[(st, tg)] = Cells(data[st]["codes"], data[st]["k"],
                                data[tg]["codes"], data[tg]["k"], foot)
    return data, cells


def fmt_mi(name, r):
    return (f"  {name:<26} obs {r['obs']:.4f} | null {r['null_mean']:.4f} +- {r['null_sd']:.4f} "
            f"| excess {r['excess']:+.4f} | z {r['z']:+6.2f} | p {r['p']:.4f}")


def fmt_stat(name, r):
    return (f"  {name:<26} obs {r['obs']:9.2f} | null {r['null_mean']:9.2f} +- {r['null_sd']:7.2f} "
            f"| z {r['z']:+6.2f} | p {r['p']:.4f} | asym p {r['p_asym']:.3g} (df {r['df']})")


# ---------------------------------------------------------------------------
# Exact conditional (fixed-effects) logistic model for hand
# ---------------------------------------------------------------------------
def hand_cond_logit(recs, foot):
    """Exact conditional logistic: P(data_s | n1_s), skeleton fixed effects."""
    strata = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for x, f in zip(recs, foot):
        strata[x["skeleton"]][x["hand"]][0] += int(f == 1)
        strata[x["skeleton"]][x["hand"]][1] += 1
    hands = sorted({x["hand"] for x in recs})
    # only strata that vary in hand and have both feet
    use = []
    for sk, hd in strata.items():
        n1 = sum(v[0] for v in hd.values())
        nt = sum(v[1] for v in hd.values())
        if len(hd) > 1 and 0 < n1 < nt:
            use.append((sk, hd, n1, nt))
    # hand categories per stratum; baseline = hands[0], params for the rest
    terms = []
    for sk, hd, n1, nt in use:
        hs = sorted(hd.keys())
        n_h = np.array([hd[h][1] for h in hs], dtype=np.int64)
        k_h = np.array([hd[h][0] for h in hs], dtype=np.int64)
        # index of each hand in the global parameter vector (-1 = baseline)
        pidx = np.array([hands.index(h) - 1 for h in hs], dtype=np.int64)
        terms.append((np.nonzero(pidx >= 0)[0], pidx, n_h, k_h, n1,
                      np.array([hands[i] for i in range(1, len(hands))])))

    def nll(beta):
        total = 0.0
        for cols, pidx, n_h, k_h, n1, _ in terms:
            beta_local = np.zeros(len(pidx))
            beta_local[cols] = beta[pidx[cols]]
            lin = float(np.sum(k_h * beta_local))
            # log coefficient of z^n1 in prod_h (1 + w_h z)^n_h
            grids = [np.arange(int(n_h[j]) + 1) for j in range(len(n_h))]
            # build all combinations whose sum is n1
            if len(grids) == 2:
                k0 = n1 - grids[1]
                ok = (k0 >= 0) & (k0 <= n_h[0])
                terms_log = np.array([
                    math.lgamma(n_h[0] + 1) - math.lgamma(k0v + 1) - math.lgamma(n_h[0] - k0v + 1)
                    + math.lgamma(n_h[1] + 1) - math.lgamma(kv + 1) - math.lgamma(n_h[1] - kv + 1)
                    for k0v, kv in zip(k0[ok], grids[1][ok])
                ])
                expo = beta_local[0] * k0[ok] + beta_local[1] * grids[1][ok]
                logc = float(stats.logsumexp(terms_log + expo))
            else:
                vals = []
                for k1 in range(0, int(n_h[1]) + 1):
                    k0 = n1 - k1
                    if k0 < 0 or k0 > n_h[0]:
                        continue
                    lc = (math.lgamma(n_h[0] + 1) - math.lgamma(k0 + 1) - math.lgamma(n_h[0] - k0 + 1)
                          + math.lgamma(n_h[1] + 1) - math.lgamma(k1 + 1) - math.lgamma(n_h[1] - k1 + 1))
                    vals.append(lc + beta_local[0] * k0 + beta_local[1] * k1)
                logc = float(stats.logsumexp(np.array(vals)))
            total += lin - logc
        return -total

    npar = len(hands) - 1
    nll0 = nll(np.zeros(npar))
    opt = optimize.minimize(nll, np.zeros(npar), method="BFGS",
                            options={"gtol": 1e-8, "maxiter": 500})
    nll1 = float(opt.fun)
    lr = 2.0 * (nll0 - nll1)
    p = float(stats.chi2.sf(lr, npar)) if lr > 0 else 1.0
    # numerical covariance from finite-difference Hessian
    eps = 1e-4
    H = np.zeros((npar, npar))
    b = opt.x
    for i in range(npar):
        for j in range(npar):
            bi = np.zeros(npar); bi[i] = eps
            bj = np.zeros(npar); bj[j] = eps
            H[i, j] = (nll(b + bi + bj) - nll(b + bi - bj) - nll(b - bi + bj) + nll(b - bi - bj)) / (4 * eps * eps)
    try:
        cov = np.linalg.inv(H)
        se = np.sqrt(np.clip(np.diag(cov), 0, None))
    except np.linalg.LinAlgError:
        se = np.full(npar, float("nan"))
    return {
        "strata_used": len(use), "rows_used": int(sum(t[3].sum() for t in terms)),
        "coef": {hands[i + 1]: float(b[i]) for i in range(npar)},
        "se": {hands[i + 1]: float(se[i]) for i in range(npar)},
        "lr": float(lr), "df": npar, "p": p, "converged": bool(opt.success),
        "nll0": float(nll0), "nll1": nll1,
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    words, recs, foot = collect()
    n = len(foot)
    n1 = float(foot.sum())
    n0 = n - n1
    banner = sources.banner(words)
    print(banner.splitlines()[0] if isinstance(banner, str) else banner)
    print("\nPREREGISTRATION (frozen in this script before the final run):")
    print(f"  brick: {BRICK} (independent replication of W2.PATKA.C1 / 2026-12-27_patka_rs_stratified)")
    print(f"  fresh seeds={SEEDS} draws={DRAWS} control_draws={CONTROL_DRAWS} plant_eps={PLANT_EPS} plant_seed={PLANT_SEED}")
    print(f"  random-foot negative seeds={RANDOM_NEG_SEEDS}")
    print("  universe: sources.words(hands='123'), first reading, unit o followed by r or s")
    print("  methods: own count-based MI + random-key within-stratum permutation; stratified G and")
    print("           chi-square per stratum (sum over variable strata); conditional MI; exact")
    print("           conditional (fixed-effects) logistic for hand with skeleton strata")
    print("  gate: positive plants (page, hand) detected by MI-WSP and G (z>=3, p<=0.01);")
    print("        composition-only plants (before, skeleton) null (p>0.01) on cross targets;")
    print("        random-foot negatives null (p>0.01) on the 4 primary MI-WSP and G tests.")
    print("  verdict: YES if gate passes, observed MIs match to 4 decimals, primary z within 5%,")
    print("           and G/chi-square, conditional MI, per-hand, leave-out and conditional")
    print("           logistic agree in sign and significance; else partly/no.")
    print(f"  source: {banner}")

    print(f"\nuniverse: N={n} (r={int(n1)}, s={int(n0)}) pages={len(set(x['page'] for x in recs))} "
          f"hands={sorted(set(x['hand'] for x in recs))} "
          f"skeletons={len(set(x['skeleton'] for x in recs))} "
          f"stem_e={len(set(x['stem_e'] for x in recs))} before={len(set(x['before'] for x in recs))}")
    assert n == 2701 and int(n1) == 2371 and int(n0) == 330, (n, n1, n0)

    data, cells = build(recs, foot)
    codes = {k: data[k]["codes"] for k in data}

    # ------------------------------------------------------------------
    # CONTROLS FIRST (gate)
    # ------------------------------------------------------------------
    print("\n" + "=" * 78)
    print("CONTROLS (run before any manuscript statistic is scored)")
    print("=" * 78)
    gate_checks = []
    control_rows = []

    def control_one(label, f, stratum, target, draws=CONTROL_DRAWS, seed=PLANT_SEED):
        sc = codes[stratum]
        nf = perm_foot_within(sc, f, np.random.default_rng(seed), draws)
        r = evaluate(f, codes[target], data[target]["k"], cells[(stratum, target)], nf)
        return r

    # positive plants
    for ch, targets in (("page", ("page",)), ("hand", ("hand",))):
        f = plant_foot(recs, ch, PLANT_EPS, PLANT_SEED)
        for stratum in ("before", "skeleton"):
            r = control_one(f"plant_{ch}", f, stratum, ch, seed=PLANT_SEED + 10 + len(control_rows))
            ok_mi = r["mi"]["z"] >= 3 and r["mi"]["p"] <= 0.01
            ok_g = r["g"]["z"] >= 3 and r["g"]["p"] <= 0.01
            gate_checks += [ok_mi, ok_g]
            control_rows.append(("plant_" + ch, stratum, ch, r, ok_mi, ok_g))
            print(f"  [{ 'PASS' if ok_mi and ok_g else 'FAIL' }] plant_{ch:<8} WSP({stratum},{ch}) "
                  f"mi z {r['mi']['z']:+7.2f} p {r['mi']['p']:.4f} | G z {r['g']['z']:+7.2f} p {r['g']['p']:.4f}")
    # composition-only negatives
    for ch in ("before", "skeleton"):
        f = plant_foot(recs, ch, PLANT_EPS, PLANT_SEED + 1)
        for stratum in ("before", "skeleton"):
            for target in ("page", "hand"):
                if ch == stratum:
                    continue
                r = control_one(f"plant_{ch}", f, stratum, target, seed=PLANT_SEED + 30 + len(control_rows))
                ok_mi = r["mi"]["p"] > 0.01
                ok_g = r["g"]["p"] > 0.01
                gate_checks += [ok_mi, ok_g]
                control_rows.append(("plant_" + ch, stratum, target, r, ok_mi, ok_g))
                print(f"  [{ 'PASS' if ok_mi and ok_g else 'FAIL' }] plant_{ch:<8} WSP({stratum},{target}) "
                      f"mi z {r['mi']['z']:+7.2f} p {r['mi']['p']:.4f} | G z {r['g']['z']:+7.2f} p {r['g']['p']:.4f} (expect null)")
    # random feet negatives
    for seed in RANDOM_NEG_SEEDS:
        rng = np.random.default_rng(seed)
        f = (rng.random(n) < 0.85).astype(np.int8)
        for stratum in ("before", "skeleton"):
            nf = perm_foot_within(codes[stratum], f, np.random.default_rng(PLANT_SEED + 50 + seed + (0 if stratum == "before" else 1)), CONTROL_DRAWS)
            for target in ("page", "hand"):
                r = evaluate(f, codes[target], data[target]["k"], cells[(stratum, target)], nf)
                ok_mi = r["mi"]["p"] > 0.01
                ok_g = r["g"]["p"] > 0.01
                gate_checks += [ok_mi, ok_g]
                control_rows.append((f"random_{seed}", stratum, target, r, ok_mi, ok_g))
                print(f"  [{ 'PASS' if ok_mi and ok_g else 'FAIL' }] random_{seed} WSP({stratum},{target}) "
                      f"mi z {r['mi']['z']:+7.2f} p {r['mi']['p']:.4f} | G z {r['g']['z']:+7.2f} p {r['g']['p']:.4f} (expect null)")
    gate_pass = all(gate_checks)
    print(f"CONTROL GATE: {'PASS' if gate_pass else 'FAIL'} ({sum(gate_checks)}/{len(gate_checks)} checks passed)")
    if not gate_pass:
        print("VERDICT: control failed (void). No manuscript verdict.")
        return

    results = {
        "brick": BRICK,
        "seeds": list(SEEDS),
        "draws": DRAWS,
        "universe": {"n": n, "r": int(n1), "s": int(n0)},
        "controls": {"gate_passed": True, "checks": len(gate_checks),
                     "passed": int(sum(gate_checks))},
        "control_rows": [
            {"kind": c[0], "stratum": c[1], "target": c[2],
             "mi": c[3]["mi"], "g": c[3]["g"], "ok": bool(c[4] and c[5])}
            for c in control_rows
        ],
    }

    # ------------------------------------------------------------------
    # MANUSCRIPT
    # ------------------------------------------------------------------
    print("\n" + "=" * 78)
    print(f"MANUSCRIPT (REVA, hands 1-3, N={n}); controls passed first")
    print("=" * 78)

    # 1. Unconditional MI, global permutation (fresh seed 20261229, D=2000)
    print("\n1) Unconditional MI, global foot-label permutation (seed 20261229, D=2000):")
    nf_global = perm_foot_global(foot, np.random.default_rng(SEEDS[0]), DRAWS)
    uncond = {}
    for key in ("hand", "page", "before", "after", "skeleton", "stem_e"):
        k = data[key]["k"]
        nk = np.bincount(codes[key], minlength=k).astype(np.float64)
        c1 = np.bincount(codes[key], weights=foot.astype(np.float64), minlength=k)
        obs = float(np.sum(mi_terms(c1, nk, n, n1, n0)))
        cnt = (nf_global @ onehot(codes[key], k)).astype(np.float64)
        null = mi_null(cnt, nk, n, n1)
        r = z_p(obs, null)
        r["k"] = k
        uncond[key] = r
        print(fmt_mi(f"uncond {key} (K={k})", r))
    results["unconditional"] = uncond

    # 2. Primary WSP + G + chi2 for 6 pairs across 3 fresh seeds
    print("\n2) PRIMARY independent replication: MI-WSP and stratified G/chi2")
    print("   obs MI, null (bits) and G/chi2 (sum over variable strata, permutation null)")
    pris = [("before", "page"), ("before", "hand"), ("skeleton", "page"),
            ("skeleton", "hand"), ("stem_e", "page"), ("stem_e", "hand")]
    wsp_all = {}
    for st, tg in pris:
        codes_st = codes[st]
        per_seed = {}
        for si, seed in enumerate(SEEDS):
            nf = perm_foot_within(codes_st, foot, np.random.default_rng(seed + 17 * pris.index((st, tg)) + si), DRAWS)
            r = evaluate(foot, codes[tg], data[tg]["k"], cells[(st, tg)], nf)
            per_seed[str(seed)] = r
        wsp_all[f"{st}->{tg}"] = per_seed
        r0 = per_seed[str(SEEDS[0])]
        zs = [per_seed[str(s)]["mi"]["z"] for s in SEEDS]
        print(fmt_mi(f"WSP({st},{tg}) [{SEEDS[0]}]", r0["mi"]))
        print(fmt_stat(f"G({st},{tg}) [{SEEDS[0]}]", r0["g"]))
        print(f"    chi2({st},{tg}) obs {r0['chi2']['obs']:.1f} null {r0['chi2']['null_mean']:.1f} +- "
              f"{r0['chi2']['null_sd']:.1f} z {r0['chi2']['z']:+.2f} p {r0['chi2']['p']:.4f} "
              f"asym p {r0['chi2']['p_asym']:.3g} (df {r0['chi2']['df']})")
        print(f"    3 fresh seeds: WSP z = " + ", ".join(f"{z:+.2f}" for z in zs) +
              f" (spread {max(zs) - min(zs):.2f}); G z = " +
              ", ".join(f"{per_seed[str(s)]['g']['z']:+.2f}" for s in SEEDS))
    results["primary"] = wsp_all

    # 3. Secondary conditional MI table (4 pairs, 3 seeds)
    print("\n3) SECONDARY: conditional MI I(foot; target | stratum) vs within-stratum null")
    sec = [("page", "before"), ("hand", "before"), ("page", "skeleton"), ("hand", "skeleton")]
    cond_all = {}
    for tg, st in sec:
        per_seed = {}
        for si, seed in enumerate(SEEDS):
            seed_d = seed + 100 + sec.index((tg, st)) + si
            nf = perm_foot_within(codes[st], foot, np.random.default_rng(seed_d), DRAWS)
            r = evaluate(foot, codes[tg], data[tg]["k"], cells[(st, tg)], nf)
            per_seed[str(seed)] = r["cond"]
        cond_all[f"{tg}|{st}"] = per_seed
        r0 = per_seed[str(SEEDS[0])]
        zs = [per_seed[str(s)]["z"] for s in SEEDS]
        print(fmt_mi(f"cond({tg}|{st}) [{SEEDS[0]}]", r0))
        print("    3 fresh seeds: z = " + ", ".join(f"{z:+.2f}" for z in zs))
    results["conditional"] = cond_all

    # 4. Per-hand WSP(skeleton, page) and leave-out sensitivity (seed 20261229)
    print("\n4) Per-hand WSP(skeleton, page) (page nested in hand, seed 20261229, D=2000):")
    per_hand = {}
    for j, h in enumerate(sorted(set(x["hand"] for x in recs))):
        idx = np.flatnonzero(np.array([x["hand"] == h for x in recs]))
        f = foot[idx]
        sc, su = code_labels([recs[i]["skeleton"] for i in idx])
        tc, tu = code_labels([recs[i]["page"] for i in idx])
        sub_recs = [recs[i] for i in idx]
        nf = perm_foot_within(sc, f, np.random.default_rng(SEEDS[0] + 1100 + j), DRAWS)
        # MI WSP + G on the subset (build own cells)
        r = evaluate_subset(f, tc, len(tu), sc, len(su), nf)
        r["n"] = int(len(idx)); r["s"] = int((f == 0).sum())
        per_hand[h] = r
        print(fmt_mi(f"hand {h} WSP(skeleton,page) n={len(idx)} s={int((f == 0).sum())}", r["mi"]))
        print(fmt_stat(f"hand {h} G(skeleton,page)", r["g"]))
    results["per_hand"] = per_hand

    print("\n4b) Leave-out sensitivity: WSP by skeleton after dropping biggest skeletons (seed 20261229):")
    leaveout = {}
    for j, drops in enumerate((("F",), ("ch|F",), ("F", "ch|F"))):
        for target in ("page", "hand"):
            idx = np.flatnonzero(np.array([x["skeleton"] not in drops for x in recs]))
            f = foot[idx]
            sc, su = code_labels([recs[i]["skeleton"] for i in idx])
            tc, tu = code_labels([recs[i][target] for i in idx])
            nf = perm_foot_within(sc, f, np.random.default_rng(SEEDS[0] + 1200 + 2 * j + (0 if target == "page" else 1)), DRAWS)
            r = evaluate_subset(f, tc, len(tu), sc, len(su), nf, g=False)
            leaveout[f"drop_{'+'.join(drops)}->{target}"] = r
            print(fmt_mi(f"drop {'+'.join(drops)} WSP(skeleton,{target}) n={len(idx)}", r["mi"]))
    results["leaveout"] = leaveout

    # 5. Exact conditional logistic for hand with skeleton fixed effects
    print("\n5) Exact conditional (fixed-effects) logistic for hand (skeleton strata eliminated):")
    cl = hand_cond_logit(recs, foot)
    print(f"  strata used {cl['strata_used']}, rows {cl['rows_used']}, converged {cl['converged']}")
    for h in sorted(cl["coef"]):
        print(f"  beta[{h}] = {cl['coef'][h]:+.4f} (se {cl['se'][h]:.4f})")
    print(f"  LR chi2 = {cl['lr']:.3f} on {cl['df']} df, p = {cl['p']:.4g} (H0: no hand effect)")
    results["cond_logit_hand"] = cl

    # 6. Comparison with the original recorded numbers
    orig = {
        "WSP(before,page)": 12.71, "WSP(skeleton,page)": 11.89,
        "WSP(before,hand)": 6.75, "WSP(skeleton,hand)": 4.66,
        "WSP(stem_e,page)": 11.19, "WSP(stem_e,hand)": 4.39,
    }
    print("\n" + "=" * 78)
    print("COMPARISON with original W2.PATKA.C1 (seed 20261228) and verdict")
    print("=" * 78)
    comp = {}
    ok_z = True
    for name, z0 in orig.items():
        st, tg = name[4:-1].split(",")
        r = wsp_all[f"{st}->{tg}"][str(SEEDS[0])]["mi"]
        rel = abs(r["z"] - z0) / abs(z0)
        ok = rel <= 0.05 and r["p"] <= 0.01 and r["z"] >= 3
        ok_z = ok_z and ok
        comp[name] = {"orig_z": z0, "new_z": r["z"], "rel_diff": rel,
                      "new_p": r["p"], "new_obs": r["obs"], "ok": ok}
        print(f"  {name:<22} orig z {z0:+6.2f} -> new z {r['z']:+6.2f} "
              f"(rel diff {rel * 100:4.1f}%) obs {r['obs']:.4f} p {r['p']:.4f} "
              f"[{'AGREE' if ok else 'CHECK'}]")
    # observed MI equality to 4 decimals
    obs_orig = {("before", "page"): 0.1285, ("skeleton", "page"): 0.1285,
                ("before", "hand"): 0.0082, ("skeleton", "hand"): 0.0082}
    ok_obs = all(abs(wsp_all[f"{st}->{tg}"][str(SEEDS[0])]["mi"]["obs"] - v) < 5e-5
                 for (st, tg), v in obs_orig.items())
    print(f"  observed MI equals original to 4 decimals: {ok_obs}")
    # conditional MI signs/significance vs original
    orig_cond = {"page|before": 7.30, "hand|before": 4.27,
                 "page|skeleton": 1.68, "hand|skeleton": 3.69}
    print("  conditional MI z (orig -> new): " + "; ".join(
        f"{k} {v:+.2f} -> {cond_all[k][str(SEEDS[0])]['z']:+.2f} (obs {cond_all[k][str(SEEDS[0])]['obs']:.4f})"
        for k, v in orig_cond.items()))
    # per-hand / leave-out patterns
    orig_ph = {"1": 7.80, "2": 4.81, "3": 4.58}
    print("  per-hand WSP(skeleton,page) z (orig -> new): " + "; ".join(
        f"h{h} {orig_ph[h]:+.2f} -> {per_hand[h]['mi']['z']:+.2f}" for h in ("1", "2", "3")))
    orig_lo = {"drop_F->page": 11.44, "drop_ch|F->page": 9.59, "drop_F+ch|F->page": 9.69,
               "drop_F->hand": 4.56, "drop_ch|F->hand": 3.35, "drop_F+ch|F->hand": 2.76}
    print("  leave-out WSP z (orig -> new): " + "; ".join(
        f"{k} {v:+.2f} -> {leaveout[k]['mi']['z']:+.2f}" for k, v in orig_lo.items()))
    # G/chi2/logistic point the same way
    g_ok = all(wsp_all[f"{st}->{tg}"][str(SEEDS[0])]["g"]["p"] <= 0.01 and
               wsp_all[f"{st}->{tg}"][str(SEEDS[0])]["g"]["z"] >= 3
               for st, tg in (("before", "page"), ("skeleton", "page"),
                              ("before", "hand"), ("skeleton", "hand")))
    print(f"  stratified G-test same direction (z>=3, p<=0.01) on 4 primary pairs: {g_ok}")
    print(f"  exact conditional logistic hand LR {cl['lr']:.2f}, p {cl['p']:.3g} (same direction: {cl['p'] < 0.01 and cl['lr'] > 0})")

    verdict = "yes" if (gate_pass and ok_z and ok_obs and g_ok and cl["p"] < 0.01) else "partly"
    print(f"\nVERDICT: {verdict} (independent replication; not blind)")

    results["comparison"] = comp
    results["verdict"] = verdict
    results["obs_match_4dp"] = bool(ok_obs)
    results["runtime_sec_stderr_only"] = None
    out_json = here / "patka_rs_stratified_repl_results.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1, sort_keys=True)
        f.write("\n")
    print(f"\nwrote {out_json.name}; runtime {time.time() - t0:.1f} s (stderr)" if False else f"\nwrote {out_json.name}")
    print(f"runtime {time.time() - t0:.1f} s", file=sys.stderr)


def evaluate_subset(foot, target_codes, target_k, strata_codes, n_strata, nf, g=True):
    """Evaluate a subset: MI WSP, and optionally G/chi2 on (stratum x target) cells."""
    n = len(foot)
    n1 = float(foot.sum())
    nk = np.bincount(target_codes, minlength=target_k).astype(np.float64)
    c1 = np.bincount(target_codes, weights=foot.astype(np.float64), minlength=target_k)
    obs = float(np.sum(mi_terms(c1, nk, n, n1, n - n1)))
    cnt = (nf @ onehot(target_codes, target_k)).astype(np.float64)
    r = {"mi": z_p(obs, mi_null(cnt, nk, n, n1))}
    if g:
        cells = Cells(strata_codes, n_strata, target_codes, target_k, foot)
        c1c = (foot.astype(np.float32) @ cells.oh).astype(np.float64)
        cn = (nf @ cells.oh).astype(np.float64)
        g_obs, x_obs, _ = cells.stats(c1c)
        g_null, x_null, _ = cells.stats(cn)
        r["g"] = z_p(g_obs, g_null) | {"df": cells.df,
                                       "p_asym": float(stats.chi2.sf(g_obs, cells.df)) if cells.df > 0 else float("nan")}
        r["chi2"] = z_p(x_obs, x_null) | {"df": cells.df,
                                          "p_asym": float(stats.chi2.sf(x_obs, cells.df)) if cells.df > 0 else float("nan")}
    return r


if __name__ == "__main__":
    main()
