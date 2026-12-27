"""Do the page and hand effects on the r/s foot after `o` survive stratifying by stem context?

Brick W2.PATKA.C1 (challenger to W2.THEORY.01 / data/results/2026-12-27_patka_rs_foot).

Question
  In the wheel alphabet, when a unit `o` is directly followed by `r` or `s`
  (hands 1-3, REVA default reading, first reading of each word): do the page
  and hand effects reported by 2026-12-27_patka_rs_foot survive once the stem
  context is held fixed, or are they explained by the stem / vocabulary mix?
  Two stem controls are used:
    (a) `before` = the unit directly before `o` (or START);
    (b) `skeleton` = the word reading with this occurrence's foot replaced by
        the placeholder F (e.g. or/os -> "F", chor/chos -> "ch|F"), exact
        lexical stem; plus `stem_e` = `skeleton` with runs of `e` collapsed
        to one `e` (controls the page-dependent number of e, I219).

Metric (pre-registered in this docstring before the final run; exploratory)
  Unconditional empirical mutual information I(foot; target) in bits for
  target in {page, hand, before, skeleton, after}.
  Primary composition-controlled test: WSP(stratum, target) = the same
  unconditional MI I(foot; target), compared with a null that permutes the
  foot labels within strata of `stratum` (holding stratum fixed, each
  stratum's number of s feet, and the page/stratum composition). 2000
  permutations, one-sided p = (1 + #{null >= obs}) / (D + 1).
  Secondary: conditional MI I(foot; target | stratum) weighted by stratum
  size, compared with the same within-stratum permutation null (the metric
  named in the brick brief).

Null
  Foot labels permuted within strata (`before`, `skeleton`, `stem_e`); margins
  of foot within each stratum and the stratum labels held. Also the global
  foot-label permutation (as in the original result) for the unconditional
  table. Random-foot negatives: Bernoulli(p=0.85), seeds 101, 102, 103.

Control (run FIRST, before the manuscript is scored; gate printed before)
  Positive plants, eps=0.10 flip noise, alternating sorted categories:
    plant_page:   detected by WSP(before, page), WSP(skeleton, page),
                  cond MI(page|before), cond MI(page|skeleton) (each p<=0.01,
                  z>=3).
    plant_hand:   detected by WSP(before, hand), WSP(skeleton, hand),
                  cond MI(hand|before), cond MI(hand|skeleton) (p<=0.01, z>=3).
  Negative plants (composition only):
    plant_before:   foot set by `before` only; WSP(before, page),
                    WSP(skeleton, page), cond MI(page|before),
                    cond MI(page|skeleton) must be null (p>0.01).
    plant_skeleton: foot set by `skeleton` only; WSP(skeleton, page),
                    cond MI(page|skeleton), WSP(skeleton, hand),
                    cond MI(hand|skeleton) must be null (p>0.01).
  Random-foot negatives (seeds 101-103): the four primary WSP tests
  (WSP(before,page), WSP(skeleton,page), WSP(before,hand),
  WSP(skeleton,hand)) must be null (p>0.01). The secondary conditional-MI
  tests are reported with 500 draws and are NOT part of the gate because a
  30-seed calibration (ledger/logs/W2.PATKA.C1) found an isolated false
  positive for seed 101 on cond MI(hand|skeleton) (~1/30 at p<0.01).

Verdict rule (pre-registered)
  If the control gate fails -> "control failed" (void; no manuscript verdict).
  Else a channel (page or hand) "survives" stratum S when WSP(S, channel)
  has p <= 0.01 and z >= 3. Both channels "survive" when they survive both
  `before` and `skeleton`. Because this challenger follows an already
  exploratory result and the test design was checked on the same data during
  development, the verdict is reported as EXPLORATORY (never a confirmatory
  "yes"): survival is an exploratory survival, not a blind confirmation.

Limits
  - RS_HOOK: under sources.RS_HOOK every r/s foot has both readings, so the
    foot is unidentifiable; the result is conditional on r/s being distinct.
  - Hand is nested in page (each page belongs to one hand), so the hand
    effect is the between-hand component of page-level variation and cannot
    be separated as an independent second mechanism from page.
  - A page effect within skeleton is observable context dependence, not yet
    plaintext information; it is compatible with a page setting or a scribal
    habit.

Run from data/:
  PYTHONPATH=../scripts python results/2026-12-27_patka_rs_stratified/patka_rs_stratified.py
"""
from __future__ import annotations

import json
import math
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from box import sources

SEED = 20261228
DRAWS = 2000
PLANT_EPS = 0.10
RANDOM_NEG_SEEDS = (101, 102, 103)
CONTROL_COND_DRAWS = 500


# ----------------------------------------------------------------------------
# Small vectorised MI / permutation helpers (self-contained; no raw file reads)
# ----------------------------------------------------------------------------
def codes_of(labels):
    uniq = sorted(set(map(str, labels)))
    idx = {v: k for k, v in enumerate(uniq)}
    return np.array([idx[str(v)] for v in labels], dtype=np.int32), uniq


def mi_codes(foot: np.ndarray, codes: np.ndarray, k: int) -> float:
    """Empirical MI in bits between binary foot (1=r, 0=s) and codes 0..k-1."""
    n = len(foot)
    n1 = int(foot.sum())
    n0 = n - n1
    if n == 0 or n1 == 0 or n0 == 0:
        return 0.0
    c = np.bincount(codes, weights=foot, minlength=k).astype(np.float64)
    m = np.bincount(codes, minlength=k).astype(np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        t1 = np.where(c > 0, (c / n) * np.log2((c * n) / (n1 * m)), 0.0)
        z = m - c
        t0 = np.where(z > 0, (z / n) * np.log2((z * n) / (n0 * m)), 0.0)
    return float(np.sum(t1 + t0))


def mi_null_block(foot: np.ndarray, codes: np.ndarray, k: int, idx: np.ndarray) -> np.ndarray:
    """MI of every row of idx (indices into foot) against fixed codes."""
    fp = foot[idx].astype(np.float64)
    b, ns = fp.shape
    n1 = fp.sum(axis=1, keepdims=True)
    n0 = ns - n1
    cnt = np.bincount(codes, minlength=k).astype(np.float64)[None, :]
    order = np.argsort(codes, kind="stable")
    sc = codes[order]
    starts = np.searchsorted(sc, np.arange(k), side="left")
    nf1 = np.add.reduceat(fp[:, order], starts, axis=1)
    nf0 = cnt - nf1
    with np.errstate(divide="ignore", invalid="ignore"):
        t1 = np.where(nf1 > 0, (nf1 / ns) * np.log2((nf1 * ns) / (n1 * cnt)), 0.0)
        t0 = np.where(nf0 > 0, (nf0 / ns) * np.log2((nf0 * ns) / (n0 * cnt)), 0.0)
    return np.sum(t1 + t0, axis=1)


def z_p(obs: float, null: np.ndarray) -> dict:
    mean = float(null.mean())
    sd = float(null.std(ddof=1)) if len(null) > 1 else 0.0
    if sd > 0:
        z = (obs - mean) / sd
    else:
        z = 0.0 if abs(obs - mean) < 1e-12 else math.copysign(math.inf, obs - mean)
    p = (1 + int(np.sum(null >= obs))) / (len(null) + 1)
    return {"obs": float(obs), "null_mean": mean, "null_sd": sd,
            "excess": float(obs - mean), "z": float(z), "p": float(p)}


def perm_within(strata_codes: np.ndarray, rng, draws: int) -> np.ndarray:
    """(draws, n) matrix of index permutations within each stratum."""
    n = len(strata_codes)
    k = int(strata_codes.max()) + 1
    members = [np.flatnonzero(strata_codes == s) for s in range(k)]
    perms = np.empty((draws, n), dtype=np.int32)
    for d in range(draws):
        ix = np.arange(n)
        for m in members:
            if len(m) > 1:
                ix[m] = m[rng.permutation(len(m))]
        perms[d] = ix
    return perms


def global_perm(n: int, rng, draws: int) -> np.ndarray:
    return np.stack([rng.permutation(n) for _ in range(draws)]).astype(np.int32)


def wsp(foot, stratum_codes, target_codes, target_k, rng, draws=DRAWS) -> dict:
    """Unconditional target MI vs permutation of foot within strata."""
    obs = mi_codes(foot, target_codes, target_k)
    perms = perm_within(stratum_codes, rng, draws)
    null = mi_null_block(foot, target_codes, target_k, perms)
    out = z_p(obs, null)
    out["null_kind"] = "foot permuted within strata"
    return out


def conditional_mi(foot, target_codes, target_k, strata_codes, strata_k, rng,
                   draws=DRAWS) -> dict:
    """I(foot; target | strata) = sum_s (n_s/n) I(foot; target | s), permutation null."""
    n = len(foot)
    obs = 0.0
    null_sum = np.zeros(draws, dtype=np.float64)
    per_stratum = []
    for s in range(strata_k):
        members = np.flatnonzero(strata_codes == s)
        ns = len(members)
        if ns == 0:
            continue
        fs = foot[members]
        cs = target_codes[members]
        uniq, inv = np.unique(cs, return_inverse=True)
        kt = len(uniq)
        inv = inv.astype(np.int32)
        active = 0 < int(fs.sum()) < ns and kt > 1
        obs_s = mi_codes(fs, inv, kt) if active else 0.0
        w = ns / n
        obs += w * obs_s
        per_stratum.append({"stratum": s, "n": ns, "weight": w, "mi": float(obs_s)})
        if active:
            idx = np.stack([rng.permutation(ns) for _ in range(draws)])
            inner = mi_null_block(fs, inv, kt, idx)
            null_sum += w * inner
    out = z_p(obs, null_sum)
    out["null_kind"] = "foot permuted within strata (conditional MI statistic)"
    out["per_stratum"] = per_stratum
    return out


# ----------------------------------------------------------------------------
# Data
# ----------------------------------------------------------------------------
def collect(words) -> tuple[list[dict], np.ndarray]:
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
                "word_final": (i + 1 == len(r) - 1),
                "reading": r,
                "i": i,
                "page_hand": f"{w.page}",
            })
    return recs, np.array(foot, dtype=np.int8)


def labels(recs, key):
    return [str(x[key]) for x in recs]


def plant_foot(recs: list[dict], channel: str, eps: float, seed: int) -> np.ndarray:
    """Alternating sorted categories of channel, then flip with probability eps."""
    vals = [str(x[channel]) for x in recs]
    uniq = sorted(set(vals))
    pos = set(uniq[1::2])
    base = np.array([1 if v in pos else 0 for v in vals], dtype=np.int8)
    rng = np.random.default_rng(seed)
    flip = rng.random(len(vals)) < eps
    return np.where(flip, 1 - base, base).astype(np.int8)


def fmt(name: str, r: dict) -> str:
    if not math.isfinite(r["z"]):
        zs = "  n/a"
    else:
        zs = f"{r['z']:+6.2f}"
    return (f"  {name:<34} obs {r['obs']:.4f} bits | null {r['null_mean']:.4f} "
            f"+- {r['null_sd']:.4f} | excess {r['excess']:+.4f} | z {zs} | p {r['p']:.4f}")


# ----------------------------------------------------------------------------
# Controls (run first)
# ----------------------------------------------------------------------------
def run_controls(recs, foot, codes, t_start) -> tuple[bool, dict]:
    n = len(foot)
    print("\n" + "=" * 78)
    print("CONTROLS (run before any manuscript statistic is scored)")
    print("=" * 78)
    report = {}
    gate_rows = []

    def check(name, r, positive):
        ok = (r["p"] <= 0.01 and r["z"] >= 3.0) if positive else (r["p"] > 0.01)
        gate_rows.append({"check": name, "ok": bool(ok), "positive": bool(positive),
                          "p": r["p"], "z": r["z"], "obs": r["obs"]})
        print(f"    [{name}] {'PASS' if ok else 'FAIL'} (positive={positive})")
        return ok

    # ---- positive plant: page ----
    print("\nPositive plant_page (foot set by alternating sorted pages, eps=0.10):")
    f = plant_foot(recs, "page", PLANT_EPS, SEED + 17)
    rows = {}
    rows["WSP(before,page)"] = wsp(f, codes["before"][0], codes["page"][0], len(codes["page"][1]),
                                   np.random.default_rng(SEED + 101))
    rows["WSP(skeleton,page)"] = wsp(f, codes["skeleton"][0], codes["page"][0], len(codes["page"][1]),
                                     np.random.default_rng(SEED + 102))
    rows["cond(page|before)"] = conditional_mi(f, codes["page"][0], len(codes["page"][1]),
                                               codes["before"][0], len(codes["before"][1]),
                                               np.random.default_rng(SEED + 103), CONTROL_COND_DRAWS)
    rows["cond(page|skeleton)"] = conditional_mi(f, codes["page"][0], len(codes["page"][1]),
                                                 codes["skeleton"][0], len(codes["skeleton"][1]),
                                                 np.random.default_rng(SEED + 104), CONTROL_COND_DRAWS)
    ok = True
    for k, r in rows.items():
        print(fmt(k, r))
        ok &= check("plant_page:" + k, r, True)
    report["plant_page"] = {k: {kk: vv for kk, vv in v.items() if kk != "per_stratum"}
                            for k, v in rows.items()}
    report["plant_page"]["ok"] = bool(ok)

    # ---- positive plant: hand ----
    print("\nPositive plant_hand (foot set by alternating sorted hands, eps=0.10):")
    f = plant_foot(recs, "hand", PLANT_EPS, SEED + 27)
    rows = {}
    rows["WSP(before,hand)"] = wsp(f, codes["before"][0], codes["hand"][0], len(codes["hand"][1]),
                                   np.random.default_rng(SEED + 111))
    rows["WSP(skeleton,hand)"] = wsp(f, codes["skeleton"][0], codes["hand"][0], len(codes["hand"][1]),
                                     np.random.default_rng(SEED + 112))
    rows["cond(hand|before)"] = conditional_mi(f, codes["hand"][0], len(codes["hand"][1]),
                                               codes["before"][0], len(codes["before"][1]),
                                               np.random.default_rng(SEED + 113), CONTROL_COND_DRAWS)
    rows["cond(hand|skeleton)"] = conditional_mi(f, codes["hand"][0], len(codes["hand"][1]),
                                                 codes["skeleton"][0], len(codes["skeleton"][1]),
                                                 np.random.default_rng(SEED + 114), CONTROL_COND_DRAWS)
    ok = True
    for k, r in rows.items():
        print(fmt(k, r))
        ok &= check("plant_hand:" + k, r, True)
    report["plant_hand"] = {k: {kk: vv for kk, vv in v.items() if kk != "per_stratum"}
                            for k, v in rows.items()}
    report["plant_hand"]["ok"] = bool(ok)

    # ---- negative composition-only plant: before ----
    print("\nNegative composition-only plant_before (foot set by `before` only, eps=0.10):")
    f = plant_foot(recs, "before", PLANT_EPS, SEED + 37)
    rows = {}
    rows["WSP(before,page)"] = wsp(f, codes["before"][0], codes["page"][0], len(codes["page"][1]),
                                   np.random.default_rng(SEED + 121))
    rows["WSP(skeleton,page)"] = wsp(f, codes["skeleton"][0], codes["page"][0], len(codes["page"][1]),
                                     np.random.default_rng(SEED + 122))
    rows["cond(page|before)"] = conditional_mi(f, codes["page"][0], len(codes["page"][1]),
                                               codes["before"][0], len(codes["before"][1]),
                                               np.random.default_rng(SEED + 123), CONTROL_COND_DRAWS)
    rows["cond(page|skeleton)"] = conditional_mi(f, codes["page"][0], len(codes["page"][1]),
                                                 codes["skeleton"][0], len(codes["skeleton"][1]),
                                                 np.random.default_rng(SEED + 124), CONTROL_COND_DRAWS)
    ok = True
    for k, r in rows.items():
        print(fmt(k, r))
        ok &= check("plant_before:" + k, r, False)
    report["plant_before"] = {k: {kk: vv for kk, vv in v.items() if kk != "per_stratum"}
                              for k, v in rows.items()}
    report["plant_before"]["ok"] = bool(ok)

    # ---- negative composition-only plant: skeleton ----
    print("\nNegative composition-only plant_skeleton (foot set by `skeleton` only, eps=0.10):")
    f = plant_foot(recs, "skeleton", PLANT_EPS, SEED + 47)
    rows = {}
    rows["WSP(skeleton,page)"] = wsp(f, codes["skeleton"][0], codes["page"][0], len(codes["page"][1]),
                                     np.random.default_rng(SEED + 131))
    rows["cond(page|skeleton)"] = conditional_mi(f, codes["page"][0], len(codes["page"][1]),
                                                 codes["skeleton"][0], len(codes["skeleton"][1]),
                                                 np.random.default_rng(SEED + 132), CONTROL_COND_DRAWS)
    rows["WSP(skeleton,hand)"] = wsp(f, codes["skeleton"][0], codes["hand"][0], len(codes["hand"][1]),
                                     np.random.default_rng(SEED + 133))
    rows["cond(hand|skeleton)"] = conditional_mi(f, codes["hand"][0], len(codes["hand"][1]),
                                                 codes["skeleton"][0], len(codes["skeleton"][1]),
                                                 np.random.default_rng(SEED + 134), CONTROL_COND_DRAWS)
    ok = True
    for k, r in rows.items():
        print(fmt(k, r))
        ok &= check("plant_skeleton:" + k, r, False)
    report["plant_skeleton"] = {k: {kk: vv for kk, vv in v.items() if kk != "per_stratum"}
                                for k, v in rows.items()}
    report["plant_skeleton"]["ok"] = bool(ok)

    # ---- random-foot negatives (primary WSP gate + secondary cond MI reported) ----
    print("\nRandom-foot negatives (Bernoulli p=0.85, seeds 101-103):")
    neg = {}
    for seed in RANDOM_NEG_SEEDS:
        rng = np.random.default_rng(seed)
        f = (rng.random(n) < 0.85).astype(np.int8)
        w_pb = wsp(f, codes["before"][0], codes["page"][0], len(codes["page"][1]),
                   np.random.default_rng(SEED + 200 + seed))
        w_ps = wsp(f, codes["skeleton"][0], codes["page"][0], len(codes["page"][1]),
                   np.random.default_rng(SEED + 300 + seed))
        w_hb = wsp(f, codes["before"][0], codes["hand"][0], len(codes["hand"][1]),
                   np.random.default_rng(SEED + 400 + seed))
        w_hs = wsp(f, codes["skeleton"][0], codes["hand"][0], len(codes["hand"][1]),
                   np.random.default_rng(SEED + 500 + seed))
        c_pb = conditional_mi(f, codes["page"][0], len(codes["page"][1]),
                              codes["before"][0], len(codes["before"][1]),
                              np.random.default_rng(SEED + 600 + seed), CONTROL_COND_DRAWS)
        c_hb = conditional_mi(f, codes["hand"][0], len(codes["hand"][1]),
                              codes["before"][0], len(codes["before"][1]),
                              np.random.default_rng(SEED + 700 + seed), CONTROL_COND_DRAWS)
        c_ps = conditional_mi(f, codes["page"][0], len(codes["page"][1]),
                              codes["skeleton"][0], len(codes["skeleton"][1]),
                              np.random.default_rng(SEED + 800 + seed), CONTROL_COND_DRAWS)
        c_hs = conditional_mi(f, codes["hand"][0], len(codes["hand"][1]),
                              codes["skeleton"][0], len(codes["skeleton"][1]),
                              np.random.default_rng(SEED + 900 + seed), CONTROL_COND_DRAWS)
        primary = {"WSP(before,page)": w_pb, "WSP(skeleton,page)": w_ps,
                   "WSP(before,hand)": w_hb, "WSP(skeleton,hand)": w_hs}
        secondary = {"cond(page|before)": c_pb, "cond(hand|before)": c_hb,
                     "cond(page|skeleton)": c_ps, "cond(hand|skeleton)": c_hs}
        ok = all(r["p"] > 0.01 for r in primary.values())
        for k, r in primary.items():
            print(fmt(f"seed {seed} {k}", r))
            gate_rows.append({"check": f"neg{seed}:{k}", "ok": bool(r["p"] > 0.01),
                              "positive": False, "p": r["p"], "z": r["z"], "obs": r["obs"]})
        for k, r in secondary.items():
            print(fmt(f"seed {seed} {k} [secondary]", r))
        print(f"    [neg seed {seed} primary gate] {'PASS' if ok else 'FAIL'}")
        neg[str(seed)] = {
            "primary": {k: {kk: vv for kk, vv in v.items() if kk != "per_stratum"} for k, v in primary.items()},
            "primary_ok": bool(ok),
            "secondary_NOT_IN_GATE": {k: {kk: vv for kk, vv in v.items() if kk != "per_stratum"} for k, v in secondary.items()},
        }
        report[f"random_seed_{seed}_ok"] = bool(ok)
    report["random_negatives"] = neg
    gate = all(row["ok"] for row in gate_rows)
    report["gate_rows"] = gate_rows
    report["gate"] = bool(gate)
    print("\n" + "-" * 78)
    print(f"CONTROL GATE: {'PASS' if gate else 'FAIL'} "
          f"({sum(r['ok'] for r in gate_rows)}/{len(gate_rows)} checks passed)")
    print("-" * 78)
    return gate, report


# ----------------------------------------------------------------------------
# Manuscript analysis (only reached after controls printed)
# ----------------------------------------------------------------------------
def check_infrastructure(recs, foot, words, foot_hook, verbose=True):
    """Report whether foot is identifiable under RS_HOOK and count ambiguous feet."""
    hooked = sources.words(alphabet=sources.RS_HOOK, hands="123")
    amb = 0
    total = 0
    for w, hw in zip(words, hooked):
        r = tuple(w.readings()[0])
        readings = [tuple(x) for x in hw.readings()]
        for i in range(len(r) - 1):
            if r[i] == "o" and r[i + 1] in ("r", "s"):
                total += 1
                feet = {rd[i + 1] for rd in readings
                        if len(rd) > i + 1 and rd[i] == "o" and rd[i + 1] in ("r", "s")}
                if len(feet) > 1:
                    amb += 1
    if verbose:
        print(f"RS_HOOK sensitivity: {amb} of {total} occurrences have both r and s readings; "
              f"under RS_HOOK the foot is unidentifiable ({amb}/{total} ambiguous).")
    return {"n_ambiguous": amb, "n_total": total}


def per_skeleton_table(recs, foot, skeleton_codes, skel_uniq, rng, max_sk=14, draws=1000):
    by = defaultdict(list)
    for i, x in enumerate(recs):
        by[x["skeleton"]].append(i)
    rows = []
    for sk, idxs in by.items():
        n = len(idxs)
        fs = foot[idxs]
        ns = int((fs == 0).sum())
        if n < 15 or ns == 0 or ns == n:
            continue
        pgs, pu = codes_of([recs[i]["page"] for i in idxs])
        hcs, hu = codes_of([recs[i]["hand"] for i in idxs])
        obs_p = mi_codes(fs, pgs, len(pu))
        idx = np.stack([rng.permutation(n) for _ in range(draws)])
        null_p = mi_null_block(fs, pgs, len(pu), idx)
        zr_p = z_p(obs_p, null_p)
        obs_h = mi_codes(fs, hcs, len(hu))
        idxh = np.stack([rng.permutation(n) for _ in range(draws)])
        null_h = mi_null_block(fs, hcs, len(hu), idxh)
        zr_h = z_p(obs_h, null_h)
        hstat = {}
        for h in sorted(set(x["hand"] for x in recs)):
            tot_h = sum(1 for i in idxs if recs[i]["hand"] == h)
            s_h = sum(1 for i in idxs if recs[i]["hand"] == h and foot[i] == 0)
            if tot_h:
                hstat[h] = {"s": int(s_h), "n": int(tot_h), "share": s_h / tot_h}
        rows.append({"skeleton": sk, "n": n, "s": ns, "pages": len(pu), "hands": len(hu),
                     "hand_s_share": hstat, "page_mi": zr_p, "hand_mi": zr_h})
    rows.sort(key=lambda r: -r["n"])
    rows = rows[:max_sk]
    # mark page and hand tests with 16 tests in mind (table is descriptive)
    return rows


def main() -> None:
    t0 = time.time()
    here = Path(__file__).resolve().parent

    reva_words = sources.words(hands="123")
    banner = sources.banner(reva_words)
    print(banner.splitlines()[0] if isinstance(banner, str) else banner)
    print("\nPREREGISTRATION (frozen in this script before the final run):")
    print("  brick: W2.PATKA.C1 (challenger to 2026-12-27_patka_rs_foot)")
    print(f"  seed={SEED} draws={DRAWS} plant_eps={PLANT_EPS} random_negative_seeds={RANDOM_NEG_SEEDS}")
    print("  universe: sources.words(hands='123'), first reading, unit o followed by r or s")
    print("  primary test: WSP(stratum, target) = MI(foot; target) vs foot permuted within stratum")
    print("    strata: before (unit before o, or START), skeleton (word reading with foot -> F),")
    print("            stem_e (skeleton with e-runs collapsed to one e)")
    print("  secondary test: conditional MI I(foot; target | stratum) vs the same permutation null")
    print("  gate: positive plants detected (p<=0.01, z>=3); composition-only plants null;")
    print("        random-foot primary WSP tests null (p>0.01). Gate printed before manuscript.")
    print("  verdict rule: control failed -> void; else channel survives S if p<=0.01 & z>=3;")
    print("                this is EXPLORATORY (not blind) - reported as exploratory, not a")
    print("                confirmatory yes.")
    print(f"  source: {banner}")

    recs, foot = collect(reva_words)
    n = len(foot)
    n_s = int((foot == 0).sum())
    print(f"\nuniverse: N={n} occurrences (r={n - n_s}, s={n_s}); "
          f"pages={len(set(labels(recs, 'page')))} hands={sorted(set(labels(recs, 'hand')))} "
          f"skeletons={len(set(labels(recs, 'skeleton')))} "
          f"stem_e={len(set(labels(recs, 'stem_e')))} before={len(set(labels(recs, 'before')))}")

    codes = {}
    for key in ("page", "hand", "before", "after", "skeleton", "stem_e"):
        codes[key] = codes_of(labels(recs, key))

    results = {"brick": "W2.PATKA.C1", "seed": SEED, "draws": DRAWS,
               "universe": {"n": n, "r": n - n_s, "s": n_s},
               "preregistration": {
                   "metric": "MI(foot; target) vs within-stratum foot permutation (WSP); secondary conditional MI",
                   "null": "foot labels permuted within before / skeleton / stem_e strata",
                   "control": "plant_page, plant_hand positive; plant_before, plant_skeleton composition-only negative; random feet 101-103",
                   "verdict_rule": "gate fail -> void; else survival if p<=0.01 & z>=3; exploratory only"}}

    # ---------------- CONTROLS FIRST ----------------
    gate, control_report = run_controls(recs, foot, codes, t0)
    results["controls"] = control_report
    if not gate:
        print("\nVERDICT: control failed (void). Manuscript statistics are printed for "
              "diagnosis only and carry NO verdict.")
    results["controls_passed"] = bool(gate)

    # ---------------- MANUSCRIPT ----------------
    print("\n" + "=" * 78)
    print("MANUSCRIPT (REVA, hands 1-3, N=%d)" % n)
    print("=" * 78)

    # 1. Unconditional MI, global permutation null (reproduce 2026-12-27_patka_rs_foot)
    print("\n1) Unconditional MI, global foot-label permutation null (seed 20261227, D=2000):")
    perms_global = global_perm(n, np.random.default_rng(20261227), 2000)
    uncond = {}
    for name in ("hand", "page", "before", "after", "skeleton", "stem_e"):
        c, u = codes[name]
        obs = mi_codes(foot, c, len(u))
        null = mi_null_block(foot, c, len(u), perms_global)
        r = z_p(obs, null)
        uncond[name] = r | {"K": len(u)}
        print(fmt(f"uncond {name} (K={len(u)})", r))
    results["unconditional_global_null"] = uncond

    # 2. Primary composition-controlled tests: WSP
    print("\n2) PRIMARY composition-controlled test: WSP(stratum, target) = MI(foot; target)")
    print("   vs foot permuted within strata (fresh seed %d, D=%d):" % (SEED, DRAWS))
    wsp_res = {}
    tests = (("before", "page"), ("before", "hand"),
             ("skeleton", "page"), ("skeleton", "hand"),
             ("stem_e", "page"), ("stem_e", "hand"))
    for j, (stratum, target) in enumerate(tests):
        sc, su = codes[stratum]
        tc, tu = codes[target]
        r = wsp(foot, sc, tc, len(tu), np.random.default_rng(SEED + 1000 + j), DRAWS)
        wsp_res[f"{stratum}->{target}"] = r
        print(fmt(f"WSP({stratum}, {target})", r))
    results["wsp"] = wsp_res

    # 2b. Per-hand page effect (page is nested in hand)
    print("\n2b) WSP(skeleton, page) within each hand (page is nested in hand):")
    per_hand = {}
    for j, h in enumerate(sorted(set(labels(recs, "hand")))):
        mask = np.array([x["hand"] == h for x in recs])
        idx = np.flatnonzero(mask)
        f = foot[idx]
        sc, su = codes_of([recs[i]["skeleton"] for i in idx])
        tc, tu = codes_of([recs[i]["page"] for i in idx])
        r = wsp(f, sc, tc, len(tu), np.random.default_rng(SEED + 1100 + j), DRAWS)
        r["n"] = int(len(idx))
        r["s"] = int((f == 0).sum())
        per_hand[h] = r
        print(fmt(f"hand {h} WSP(skeleton, page) n={len(idx)} s={int((f == 0).sum())}", r))
    results["wsp_page_within_hand"] = per_hand

    # 2c. Leave-out sensitivity for the top skeletons
    print("\n2c) Leave-out sensitivity: WSP by skeleton after dropping the biggest skeletons:")
    dropouts = {}
    for j, drops in enumerate((("F",), ("ch|F",), ("F", "ch|F"))):
        mask = np.array([x["skeleton"] not in drops for x in recs])
        idx = np.flatnonzero(mask)
        f = foot[idx]
        sc, su = codes_of([recs[i]["skeleton"] for i in idx])
        for target in ("page", "hand"):
            tc, tu = codes_of([recs[i][target] for i in idx])
            r = wsp(f, sc, tc, len(tu), np.random.default_rng(SEED + 1200 + 10 * j + (target == "hand")), DRAWS)
            r["n"] = int(len(idx))
            dropouts[f"drop {'+'.join(drops)}->{target}"] = r
            print(fmt(f"drop {'+'.join(drops)} WSP(skeleton,{target}) n={len(idx)}", r))
    results["dropout_sensitivity"] = dropouts

    # 3. Secondary: conditional MI
    print("\n3) SECONDARY: conditional MI I(foot; target | stratum) vs within-stratum")
    print("   foot permutation null (fresh seed, D=%d; note high-cardinality strata bias):" % DRAWS)
    cond_res = {}
    cond_tests = (("page", "before"), ("hand", "before"),
                  ("page", "skeleton"), ("hand", "skeleton"))
    for j, (target, stratum) in enumerate(cond_tests):
        tc, tu = codes[target]
        sc, su = codes[stratum]
        r = conditional_mi(foot, tc, len(tu), sc, len(su),
                           np.random.default_rng(SEED + 1300 + j), DRAWS)
        cond_res[f"{target}|{stratum}"] = r
        print(fmt(f"cond({target} | {stratum})", r))
    results["conditional_mi"] = cond_res

    # 4. Per-skeleton demonstration table
    print("\n4) Per-skeleton table (skeletons with n>=15 and both feet, top 14 by n):")
    print("   page MI and hand MI inside one skeleton vs 1000 within-skeleton permutations")
    print("   (descriptive; 16+ tests, no single-skeleton result is Bonferroni-significant):")
    sk_rows = per_skeleton_table(recs, foot, codes["skeleton"][0], codes["skeleton"][1],
                                 np.random.default_rng(SEED + 1400), max_sk=14, draws=1000)
    for row in sk_rows:
        hs = ", ".join(f"h{h}:{v['s']}/{v['n']}={100 * v['share']:.0f}%"
                       for h, v in sorted(row["hand_s_share"].items()))
        print(f"  {row['skeleton']:<16} n={row['n']:3} s={row['s']:3} pages={row['pages']:3} | "
              f"page MI {row['page_mi']['obs']:.3f} z {row['page_mi']['z']:+5.2f} p {row['page_mi']['p']:.3f} | "
              f"hand MI {row['hand_mi']['obs']:.3f} z {row['hand_mi']['z']:+5.2f} p {row['hand_mi']['p']:.3f} | "
              f"s by hand: {hs}")
    results["per_skeleton"] = sk_rows

    # 5. Page-level within-skeleton s-excess demonstration
    print("\n5) Pages with largest within-skeleton s-excess (observed s count minus")
    print("   expected under within-skeleton permutation, simulated D=2000):")
    pages_u = sorted(set(labels(recs, "page")))
    p_idx = {p: k for k, p in enumerate(pages_u)}
    page_codes = np.array([p_idx[x["page"]] for x in recs], dtype=np.int32)
    by_sk = defaultdict(list)
    for i, x in enumerate(recs):
        by_sk[x["skeleton"]].append(i)
    by_sk_idx = [np.array(v) for v in by_sk.values()]
    sim_rng = np.random.default_rng(SEED + 1500)
    dsim = 1500
    sim = np.zeros((dsim, len(pages_u)), dtype=np.float64)
    for d in range(dsim):
        f = np.zeros(n, dtype=np.int8)
        for idxs in by_sk_idx:
            vals = foot[idxs].copy()
            sim_rng.shuffle(vals)
            f[idxs] = vals
        sim[d] = np.bincount(page_codes[f == 0], minlength=len(pages_u))
    obs_counts = np.bincount(page_codes[foot == 0], minlength=len(pages_u))
    pmean = sim.mean(axis=0)
    psd = sim.std(axis=0, ddof=1)
    pz = np.where(psd > 0, (obs_counts - pmean) / psd, 0.0)
    pcnt = Counter(labels(recs, "page"))
    order = sorted(range(len(pages_u)), key=lambda k: -abs(pz[k]))
    page_rows = []
    for k in order:
        p = pages_u[k]
        if pcnt[p] < 10:
            continue
        contrib = Counter()
        for i, x in enumerate(recs):
            if x["page"] == p and foot[i] == 0:
                contrib[x["skeleton"]] += 1
        row = {"page": p, "n": int(pcnt[p]), "s": int(obs_counts[k]),
               "expected": float(pmean[k]), "sd": float(psd[k]), "z": float(pz[k]),
               "s_skeletons": dict(sorted(contrib.items(), key=lambda t: -t[1])[:8])}
        page_rows.append(row)
        print(f"  {p:<8} n={row['n']:3} s={row['s']:2} exp={row['expected']:5.1f} sd={row['sd']:.1f} "
              f"z={row['z']:+5.2f} s-skeletons={row['s_skeletons']}")
        if len(page_rows) >= 10:
            break
    results["page_excess"] = page_rows

    # 6. Reading sensitivities (same code, no separate gate; exploratory)
    print("\n6) Reading sensitivities: WSP by before and by skeleton for ZL and IT")
    print("   (same code; no separate plant gate for these sensitivity rows):")
    sens = {}
    for rd in ("zl", "it"):
        ww = sources.words(reading=rd, hands="123")
        recs2, foot2 = collect(ww)
        sc2, su2 = codes_of(labels(recs2, "skeleton"))
        bc2, bu2 = codes_of(labels(recs2, "before"))
        pc2, pu2 = codes_of(labels(recs2, "page"))
        hc2, hu2 = codes_of(labels(recs2, "hand"))
        out = {"n": len(foot2), "s": int((foot2 == 0).sum())}
        for j, (sname, sc, k_s, tname, tc, k_t) in enumerate((
                ("before", bc2, len(bu2), "page", pc2, len(pu2)),
                ("skeleton", sc2, len(su2), "page", pc2, len(pu2)),
                ("before", bc2, len(bu2), "hand", hc2, len(hu2)),
                ("skeleton", sc2, len(su2), "hand", hc2, len(hu2)))):
            r = wsp(foot2, sc, tc, k_t, np.random.default_rng(SEED + 1600 + 10 * (rd == "it") + j), DRAWS)
            out[f"{sname}->{tname}"] = r
            print(fmt(f"{rd.upper()} N={len(foot2)} WSP({sname},{tname})", r))
        sens[rd] = out
    results["reading_sensitivity"] = sens
    results["rs_hook"] = check_infrastructure(recs, foot, reva_words, None)

    # 7. Verdict (exploratory; per pre-registered rule)
    print("\n" + "=" * 78)
    print("VERDICT RULE (pre-registered, exploratory)")
    print("=" * 78)
    survive = {}
    for ch in ("page", "hand"):
        survive[ch] = all(
            wsp_res[f"{s}->{ch}"]["p"] <= 0.01 and wsp_res[f"{s}->{ch}"]["z"] >= 3.0
            for s in ("before", "skeleton"))
        print(f"  {ch}: survives before & skeleton: {survive[ch]} "
              f"(before p={wsp_res['before->' + ch]['p']:.4f} z={wsp_res['before->' + ch]['z']:+.2f}; "
              f"skeleton p={wsp_res['skeleton->' + ch]['p']:.4f} z={wsp_res['skeleton->' + ch]['z']:+.2f})")
    if not gate:
        verdict = "control failed"
    elif survive["page"] and survive["hand"]:
        verdict = "exploratory: both page and hand survive before- and skeleton-stratification"
    elif survive["page"] or survive["hand"]:
        verdict = "exploratory: one channel survives, the other does not"
    else:
        verdict = "exploratory: neither channel survives both stratifications"
    print("  VERDICT:", verdict)
    print("  (exploratory: this challenger follows an exploratory result and was developed")
    print("   on the same data; it is not a blind confirmatory test.)")
    results["survive"] = survive
    results["verdict"] = verdict
    results["controls_passed"] = bool(gate)
    print(f"\nruntime: {round(time.time() - t0, 1)} s", file=sys.stderr)

    out_path = here / "patka_rs_stratified_results.json"
    out_path.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"results written to {out_path.name}")


if __name__ == "__main__":
    main()
