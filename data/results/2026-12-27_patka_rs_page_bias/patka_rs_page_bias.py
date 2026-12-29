"""Nesting, small-page bias and permutation calibration of the r/s foot-after-o effect.

Brick W2.PATKA.C5 (challenger to W2.PATKA.R1 / W2.THEORY.01; preregistered in
voynich-ledger/logs/W2.PATKA.C5/prereg.json before this run).

Question
  In the wheel alphabet, when a unit `o` is directly followed by `r` or `s`
  (hands 1-3, REVA default reading, first reading of each word): is the page
  and hand association of the foot an artefact of page-in-hand nesting,
  small-page bias, or permutation calibration?

Data
  box.sources.words(hands="123") only; first canonical reading of each word;
  every occurrence of unit `o` followed by unit `r` or `s`.  The population is
  fixed by the prior bricks: N=2701 (r=2371, s=330), 188 pages, hands 1/2/3.

Metric
  (A) Nesting: page -> hand determinism; I(F;H|P)=0 identity; chain rule
      I(F;P) = I(F;H) + I(F;P|H) with conditional MI weighted by hand size.
  (B) Page bias: raw I(F;P) vs global foot-permutation null (Null 1) and
      fixed-margin page-label column permutation (Null 2); first-order 2xK
      plug-in bias (K-1)/(2N ln2); page-size thresholds n>=5,10,15 (raw, null
      mean, excess, z, p) for I(F;P) and I(F;P|H); mixed-foot page diagnostic;
      cluster bootstrap over the 188 pages (1000 draws, 95% CI); leave-one-
      page-out jackknife.
  (C) Hand: raw I(F;H) vs permutation null, G-test (df=2), bias term,
      leave-one-hand-out, leave-one-page-out, bootstrap CI.
  (D) Per-hand page MI and page s-share extremes (pages with n>=15).

Null
  Null 1: global foot-label permutation among the 2701 occurrences (holds foot
          and page margins), 2000 draws.
  Null 2: fixed-margin column permutation - page labels permuted among
          occurrences holding page sizes and foot counts (explicit cross-check
          of Null 1); plus within-hand page-label permutation for page|hand.
  Null 3: foot permuted within hand strata for I(F;P|H) (holds each hand's foot
          count and the page composition of each hand), 2000 draws.

Control gate (run and printed BEFORE manuscript scoring; fresh seeds)
  plant_page eps=0.15 (alternating sorted page categories, flip noise): must be
    detected by I(F;P|H) (z>=3, p<=0.01), by I(F;P) (z>=3, p<=0.01) and on the
    n>=10 page-size subset (z>=3, p<=0.01).
  plant_hand eps=0.15 (alternating sorted hand categories, flip noise): must be
    detected by I(F;H) (z>=3, p<=0.01) and be NULL on I(F;P|H)
    (p>0.01, |z|<3).
  Three random-foot negatives (Bernoulli p=0.85, seeds 101-103): null on page
    MI, hand MI and page|hand (p>0.01, |z|<3).
  Gate fail -> verdict "control failed" (void); manuscript printed for
  diagnosis only.

Verdict rule (pre-registered)
  gate fail -> control failed (void);
  else "partly" if the page-within-hand excess survives bias correction and
  thresholds while raw page MI is materially inflated by small-page bias and
  hand is nested in page;
  "yes" if additionally the hand effect is zero/none;
  "no" if the excess vanishes at thresholds.
  Exploratory challenger (not a blind confirmation).

Limits
  - RS_HOOK: under sources.RS_HOOK every r/s foot has both readings, so the
    foot is unidentifiable; conditional on r/s being distinct letters.
  - Hand is nested in page by construction (each page belongs to one hand);
    the hand channel is the between-hand component of page variation.
  - A page effect within skeleton is context dependence, not yet plaintext
    information; compatible with a page setting or a scribal habit.

Run from data/:
  PYTHONPATH=../scripts ../.venv/bin/python3 \
      results/2026-12-27_patka_rs_page_bias/patka_rs_page_bias.py
"""
from __future__ import annotations

import json
import math
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from box import sources

SEED = 20261230
DRAWS = 2000
BOOT = 1000
PLANT_EPS = 0.15
CHUNK = 200
THRESHOLDS = (5, 10, 15)
NEG_SEEDS = (101, 102, 103)


# ---------------------------------------------------------------------------
# MI helpers (bits)
# ---------------------------------------------------------------------------
def encode(labels):
    uniq = sorted(set(map(str, labels)))
    idx = {v: k for k, v in enumerate(uniq)}
    codes = np.fromiter((idx[str(v)] for v in labels), dtype=np.int32, count=len(labels))
    return codes, uniq


def mi_from_rsp(rp: np.ndarray, sp: np.ndarray) -> float:
    """I(F;category) in bits from r (foot=1) and s (foot=0) counts per category."""
    rp = np.asarray(rp, dtype=np.float64)
    sp = np.asarray(sp, dtype=np.float64)
    n1 = float(rp.sum())
    n0 = float(sp.sum())
    n = n1 + n0
    if n == 0 or n1 == 0 or n0 == 0:
        return 0.0
    c = rp + sp
    out = 0.0
    m = rp > 0
    out += float(np.sum((rp[m] / n) * np.log2((rp[m] * n) / (n1 * c[m]))))
    m = sp > 0
    out += float(np.sum((sp[m] / n) * np.log2((sp[m] * n) / (n0 * c[m]))))
    return max(0.0, out)


def mi_from_rsp_batch(rp: np.ndarray, sp: np.ndarray) -> np.ndarray:
    """Vectorised mi_from_rsp over rows; rp/sp shape (B, K)."""
    rp = np.asarray(rp, dtype=np.float64)
    sp = np.asarray(sp, dtype=np.float64)
    n1 = rp.sum(axis=1, keepdims=True)
    n0 = sp.sum(axis=1, keepdims=True)
    n = n1 + n0
    c = rp + sp
    with np.errstate(divide="ignore", invalid="ignore"):
        t1 = np.where(rp > 0, (rp / n) * np.log2((rp * n) / (n1 * c)), 0.0)
        t0 = np.where(sp > 0, (sp / n) * np.log2((sp * n) / (n0 * c)), 0.0)
    out = np.sum(t1 + t0, axis=1)
    out = np.where((n1[:, 0] > 0) & (n0[:, 0] > 0), out, 0.0)
    return np.maximum(0.0, out)


def mi_bits(foot: np.ndarray, codes: np.ndarray, k: int) -> float:
    if k <= 1:
        return 0.0
    rp = np.bincount(codes, weights=foot.astype(np.float64), minlength=k)
    tot = np.bincount(codes, minlength=k).astype(np.float64)
    return mi_from_rsp(rp, tot - rp)


def _mi_batch_idx(foot: np.ndarray, codes: np.ndarray, k: int, idx: np.ndarray) -> np.ndarray:
    """MI(foot[idx[b]]; codes) for every row b of idx (shape B x N)."""
    b = idx.shape[0]
    if k <= 1:
        return np.zeros(b, dtype=np.float64)
    fp = foot[idx].astype(np.float64)  # (B, N)
    n = fp.shape[1]
    n1 = fp.sum(axis=1, keepdims=True)
    n0 = n - n1
    cnt = np.bincount(codes, minlength=k).astype(np.float64)
    order = np.argsort(codes, kind="stable")
    sc = codes[order]
    starts = np.searchsorted(sc, np.arange(k), side="left")
    nf1 = np.add.reduceat(fp[:, order], starts, axis=1)
    nf0 = cnt[None, :] - nf1
    with np.errstate(divide="ignore", invalid="ignore"):
        t1 = np.where(nf1 > 0, (nf1 / n) * np.log2((nf1 * n) / (n1 * cnt[None, :])), 0.0)
        t0 = np.where(nf0 > 0, (nf0 / n) * np.log2((nf0 * n) / (n0 * cnt[None, :])), 0.0)
    return np.maximum(0.0, np.sum(t1 + t0, axis=1))


def global_null(foot: np.ndarray, codes: np.ndarray, k: int, seed: int,
                draws: int = DRAWS) -> np.ndarray:
    """Null 1: foot labels permuted among occurrences (margins held)."""
    rng = np.random.default_rng(seed)
    n = len(foot)
    out = np.empty(draws, dtype=np.float64)
    for start in range(0, draws, CHUNK):
        b = min(CHUNK, draws - start)
        idx = np.stack([rng.permutation(n) for _ in range(b)]).astype(np.int32)
        out[start:start + b] = _mi_batch_idx(foot, codes, k, idx)
    return out


def label_perm_null(foot: np.ndarray, codes: np.ndarray, k: int, seed: int,
                    draws: int = DRAWS) -> np.ndarray:
    """Null 2: fixed-margin column permutation - page labels permuted over occurrences."""
    rng = np.random.default_rng(seed)
    out = np.empty(draws, dtype=np.float64)
    for d in range(draws):
        out[d] = mi_bits(foot, rng.permutation(codes), k)
    return out


def conditional_obs(foot, hand_codes, page_codes_global, hand_ids):
    """I(F;P|H) = sum_h (n_h/N) I(F;P|H=h), with pages encoded per hand."""
    n = len(foot)
    total = 0.0
    parts = {}
    for h in hand_ids:
        m = hand_codes == h
        nh = int(m.sum())
        pc, _ = encode(page_codes_global[m])
        obs_h = mi_bits(foot[m], pc, len(set(pc.tolist())))
        parts[h] = {"n": nh, "pages": int(len(set(pc.tolist()))), "obs": obs_h}
        total += (nh / n) * obs_h
    return total, parts


def conditional_null(foot, hand_codes, page_codes_global, hand_ids,
                     seed: int, draws: int = DRAWS) -> np.ndarray:
    """Null 3: foot permuted within hand strata; weighted conditional MI per draw."""
    rng = np.random.default_rng(seed)
    n = len(foot)
    out = np.zeros(draws, dtype=np.float64)
    for h in hand_ids:
        m = hand_codes == h
        nh = int(m.sum())
        if nh < 2:
            continue
        fh = foot[m]
        pc, _ = encode(page_codes_global[m])
        k = int(pc.max()) + 1
        local = np.flatnonzero(m)
        # idx rows are indices into fh (local), so build a mapping so that
        # _mi_batch_idx works on a compact local foot vector.
        fh_local = fh
        w = nh / n
        for start in range(0, draws, CHUNK):
            b = min(CHUNK, draws - start)
            idx = np.stack([rng.permutation(nh) for _ in range(b)]).astype(np.int32)
            out[start:start + b] += w * _mi_batch_idx(fh_local, pc, k, idx)
        _ = local
    return out


def z_p(obs: float, null: np.ndarray) -> dict:
    mean = float(null.mean())
    sd = float(null.std(ddof=1)) if len(null) > 1 else 0.0
    z = (obs - mean) / sd if sd > 0 else 0.0
    p = (1 + int(np.sum(null >= obs))) / (len(null) + 1)
    return {"obs": float(obs), "null_mean": mean, "null_sd": sd,
            "excess": float(obs - mean), "z": float(z), "p": float(p)}


def bias_term(k: int, n: int) -> float:
    """First-order plug-in bias (K-1)/(2 N ln 2) in bits for a 2 x K table."""
    return (k - 1) / (2.0 * n * math.log(2.0))


def g_stat(mi: float, n: int) -> float:
    return 2.0 * math.log(2.0) * n * mi


# ---------------------------------------------------------------------------
# Data extraction (box.sources only; first canonical reading)
# ---------------------------------------------------------------------------
def collect(words):
    pages, hands, feet = [], [], []
    for w in words:
        r = w.readings()[0]
        for i in range(len(r) - 1):
            if r[i] == "o" and r[i + 1] in ("r", "s"):
                pages.append(str(w.page))
                hands.append(str(w.hand))
                feet.append(1 if r[i + 1] == "r" else 0)
    return pages, hands, np.asarray(feet, dtype=np.int8)


def plant_foot(records_labels, channel_vals, eps: float, seed: int) -> np.ndarray:
    uniq = sorted(set(channel_vals))
    pos = set(uniq[1::2])
    base = np.array([1 if v in pos else 0 for v in channel_vals], dtype=np.int8)
    rng = np.random.default_rng(seed)
    flip = rng.random(len(base)) < eps
    return np.where(flip, 1 - base, base).astype(np.int8)


def subset_mask(pages, threshold: int) -> np.ndarray:
    cnt = Counter(pages)
    return np.array([cnt[p] >= threshold for p in pages], dtype=bool)


def mi_self_test() -> bool:
    """Hand-computed 8-sample table: cat0 has 3 r / 1 s, cat1 has 1 r / 3 s."""
    foot = np.array([1, 1, 0, 1, 1, 0, 0, 0], dtype=np.int8)
    codes = np.array([0, 0, 1, 1, 0, 1, 0, 1], dtype=np.int32)
    got = mi_bits(foot, codes, 2)
    want = (6.0 * math.log2(1.5) + 2.0 * math.log2(0.5)) / 8.0
    bat = _mi_batch_idx(foot, codes, 2, np.arange(len(foot), dtype=np.int32)[None, :])[0]
    ok = abs(got - want) < 1e-12 and abs(bat - want) < 1e-12
    print(f"  MI self-test (hand table): scalar {got:.12f}, batch {bat:.12f}, "
          f"want {want:.12f} -> {'PASS' if ok else 'FAIL'}")
    return bool(ok)


# ---------------------------------------------------------------------------
# Bootstrap and jackknife
# ---------------------------------------------------------------------------
def bootstrap_page_mi(rp: np.ndarray, sp: np.ndarray, draws: int, seed: int) -> np.ndarray:
    """Cluster bootstrap over pages: resample pages with replacement; MI(F;P)."""
    rng = np.random.default_rng(seed)
    k = len(rp)
    out = np.empty(draws, dtype=np.float64)
    for start in range(0, draws, 100):
        b = min(100, draws - start)
        mult = rng.multinomial(k, np.full(k, 1.0 / k), size=b).astype(np.float64)
        out[start:start + b] = mi_from_rsp_batch(mult * rp[None, :], mult * sp[None, :])
    return out


def bootstrap_hand_and_cond(rp, sp, hand_of_page, hand_ids, draws: int, seed: int):
    """Stratified cluster bootstrap within hand (pages resampled within each hand).

    Returns arrays (cond_mi, hand_mi) per draw; hand sizes are held by resampling
    exactly K_h pages (with replacement) inside hand h.
    """
    rng = np.random.default_rng(seed)
    # matrix of r/s counts per (draw, hand) and per-hand MI per draw
    hcount = np.zeros((draws, len(hand_ids), 2), dtype=np.float64)
    cond_parts = np.zeros((draws, len(hand_ids)), dtype=np.float64)
    for hi, h in enumerate(hand_ids):
        sel = np.flatnonzero(hand_of_page == h)
        k = len(sel)
        r_h = rp[sel]
        s_h = sp[sel]
        for start in range(0, draws, 100):
            b = min(100, draws - start)
            mult = rng.multinomial(k, np.full(k, 1.0 / k), size=b).astype(np.float64)
            rb = mult * r_h[None, :]
            sb = mult * s_h[None, :]
            cond_parts[start:start + b, hi] = mi_from_rsp_batch(rb, sb)
            hcount[start:start + b, hi, 0] = rb.sum(axis=1)
            hcount[start:start + b, hi, 1] = sb.sum(axis=1)
    ht = hcount[:, :, 0] + hcount[:, :, 1]
    weights = ht / ht.sum(axis=1, keepdims=True)
    cond = np.sum(weights * cond_parts, axis=1)
    # hand MI from the resampled hand totals per draw
    hand_mi = mi_from_rsp_batch(hcount[:, :, 0], hcount[:, :, 1])
    return cond, hand_mi


def jackknife_page_mi(rp: np.ndarray, sp: np.ndarray):
    k = len(rp)
    vals = np.empty(k, dtype=np.float64)
    for i in range(k):
        r2 = np.delete(rp, i)
        s2 = np.delete(sp, i)
        vals[i] = mi_from_rsp(r2, s2)
    loo = float(vals.min())
    hi = float(vals.max())
    mean = float(vals.mean())
    se = math.sqrt((k - 1) / k * float(np.sum((vals - mean) ** 2)))
    return {"min": loo, "max": hi, "mean": mean, "jackknife_se": se,
            "worst_page": None}


def jackknife_hand_mi(rp, sp, hand_of_page, hand_ids):
    """Leave-one-hand-out and leave-one-page-out jackknife of I(F;H)."""
    loo_hands = {}
    for h in hand_ids:
        keep = hand_of_page != h
        r_h = np.array([rp[np.flatnonzero(hand_of_page == hh)].sum() for hh in hand_ids if hh != h])
        s_h = np.array([sp[np.flatnonzero(hand_of_page == hh)].sum() for hh in hand_ids if hh != h])
        loo_hands[str(h)] = mi_from_rsp(r_h, s_h)
    k = len(rp)
    vals = np.empty(k, dtype=np.float64)
    for i in range(k):
        r2 = rp.copy()
        s2 = sp.copy()
        r2[i] = 0.0
        s2[i] = 0.0
        r_h = np.array([r2[hand_of_page == hh].sum() for hh in hand_ids])
        s_h = np.array([s2[hand_of_page == hh].sum() for hh in hand_ids])
        vals[i] = mi_from_rsp(r_h, s_h)
    mean = float(vals.mean())
    se = math.sqrt((k - 1) / k * float(np.sum((vals - mean) ** 2)))
    return {"leave_one_hand_out": loo_hands, "loo_page_min": float(vals.min()),
            "loo_page_max": float(vals.max()), "loo_page_mean": mean,
            "jackknife_se": se}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main() -> None:
    here = Path(__file__).resolve().parent
    print("PREREGISTRATION (frozen before this run): patka_rs_page_bias_v1")
    print(f"  brick W2.PATKA.C5; seed={SEED} draws={DRAWS} boot={BOOT} plant_eps={PLANT_EPS}")
    print("  metric: (A) nesting identity, (B) page MI bias/threshold/bootstrap/jackknife,")
    print("          (C) hand MI bias/bootstrap/jackknife, (D) per-hand page MI + s-share extremes")
    print("  null: Null1 global foot permutation; Null2 fixed-margin page-label permutation;")
    print("        Null3 foot permutation within hand strata for I(F;P|H)")
    print("  gate: plant_page eps=0.15 detected by I(F;P|H), I(F;P), n>=10 subset;")
    print("        plant_hand eps=0.15 detected by I(F;H) and null on I(F;P|H);")
    print("        3 random-foot negatives null on page, hand, page|hand; gate before manuscript")
    print("  verdict: control failed | partly | yes | no (rule in prereg.json)")

    print("\nSELF-TEST")
    if not mi_self_test():
        raise SystemExit("MI self-test failed; refusing to score")

    words = sources.words(hands="123")
    print("\nbanner:", sources.banner(words)[:250])
    page_labels, hand_labels, foot = collect(words)
    n = len(foot)
    n_r = int(foot.sum())
    n_s = n - n_r
    page_codes, page_uniq = encode(page_labels)
    hand_codes, hand_uniq = encode(hand_labels)
    k_page = len(page_uniq)
    k_hand = len(hand_uniq)
    hand_ids = list(range(k_hand))
    print(f"\nPOPULATION: N={n} (r={n_r}, s={n_s}); pages={k_page}; hands={dict(zip(hand_uniq, np.bincount(hand_codes).tolist()))}")
    if (n, n_r, n_s) != (2701, 2371, 330):
        raise SystemExit(f"population mismatch: {(n, n_r, n_s)} != (2701, 2371, 330)")

    # page -> hand determinism
    page_to_hand = defaultdict(set)
    for p, h in zip(page_labels, hand_labels):
        page_to_hand[p].add(h)
    nondet = [p for p, s in page_to_hand.items() if len(s) > 1]
    print(f"  page->hand determinism: {k_page - len(nondet)}/{k_page} pages belong to one hand; "
          f"violations: {len(nondet)}")
    hand_of_page = np.array([hand_codes[hand_labels.index(next(iter(page_to_hand[p])))] for p in page_uniq])
    # per-page r/s counts
    pidx = {p: i for i, p in enumerate(page_uniq)}
    rp = np.zeros(k_page, dtype=np.float64)
    sp = np.zeros(k_page, dtype=np.float64)
    for p, f in zip(page_labels, foot):
        if f:
            rp[pidx[p]] += 1.0
        else:
            sp[pidx[p]] += 1.0

    # ------------------------------------------------------------------
    # CONTROLS (before manuscript)
    # ------------------------------------------------------------------
    print("\nCONTROLS (run and printed before the manuscript is scored):")
    controls = {}
    gate_ok = True

    def page_tests(f):
        obs_p = mi_bits(f, page_codes, k_page)
        n1 = global_null(f, page_codes, k_page, SEED + 1001)
        t1 = z_p(obs_p, n1)
        obs_c, _ = conditional_obs(f, hand_codes, page_codes, hand_ids)
        n3 = conditional_null(f, hand_codes, page_codes, hand_ids, SEED + 1002)
        t3 = z_p(obs_c, n3)
        mask = subset_mask(page_labels, 10)
        pc_sub, _ = encode(np.asarray(page_labels)[mask])
        obs_sub = mi_bits(f[mask], pc_sub, int(pc_sub.max()) + 1)
        n_sub = global_null(f[mask], pc_sub, int(pc_sub.max()) + 1, SEED + 1003)
        tsub = z_p(obs_sub, n_sub)
        return t1, t3, tsub

    def hand_tests(f):
        obs_h = mi_bits(f, hand_codes, k_hand)
        nh = global_null(f, hand_codes, k_hand, SEED + 1004)
        th = z_p(obs_h, nh)
        obs_c, _ = conditional_obs(f, hand_codes, page_codes, hand_ids)
        nc = conditional_null(f, hand_codes, page_codes, hand_ids, SEED + 1005)
        tc = z_p(obs_c, nc)
        return th, tc

    # plant_page
    f_pp = plant_foot(None, page_labels, PLANT_EPS, SEED + 17)
    pp_p, pp_c, pp_sub = page_tests(f_pp)
    ok_pp = (pp_p["z"] >= 3 and pp_p["p"] <= 0.01 and pp_c["z"] >= 3 and pp_c["p"] <= 0.01
             and pp_sub["z"] >= 3 and pp_sub["p"] <= 0.01)
    gate_ok &= bool(ok_pp)
    controls["plant_page"] = {"I_FP": pp_p, "I_FP_given_H": pp_c, "I_FP_n_ge_10": pp_sub,
                              "ok": bool(ok_pp)}
    print(f"  plant_page eps={PLANT_EPS}: I(F;P) obs {pp_p['obs']:.4f} z {pp_p['z']:+.2f} p {pp_p['p']:.4f} | "
          f"I(F;P|H) obs {pp_c['obs']:.4f} z {pp_c['z']:+.2f} p {pp_c['p']:.4f} | "
          f"n>=10 I(F;P) z {pp_sub['z']:+.2f} p {pp_sub['p']:.4f} -> {'PASS' if ok_pp else 'FAIL'}")

    # plant_hand
    f_ph = plant_foot(None, hand_labels, PLANT_EPS, SEED + 18)
    ph_h, ph_c = hand_tests(f_ph)
    ok_ph = (ph_h["z"] >= 3 and ph_h["p"] <= 0.01
             and not (ph_c["p"] <= 0.01 or abs(ph_c["z"]) >= 3))
    gate_ok &= bool(ok_ph)
    controls["plant_hand"] = {"I_FH": ph_h, "I_FP_given_H": ph_c, "ok": bool(ok_ph)}
    print(f"  plant_hand eps={PLANT_EPS}: I(F;H) obs {ph_h['obs']:.4f} z {ph_h['z']:+.2f} p {ph_h['p']:.4f} | "
          f"I(F;P|H) obs {ph_c['obs']:.4f} z {ph_c['z']:+.2f} p {ph_c['p']:.4f} (must be null) "
          f"-> {'PASS' if ok_ph else 'FAIL'}")

    # random-foot negatives
    negatives = []
    for i, ns in enumerate(NEG_SEEDS):
        rng = np.random.default_rng(ns)
        f_n = (rng.random(n) < 0.85).astype(np.int8)
        np_ = global_null(f_n, page_codes, k_page, SEED + 2000 + 10 * i)
        tp = z_p(mi_bits(f_n, page_codes, k_page), np_)
        nh_ = global_null(f_n, hand_codes, k_hand, SEED + 2001 + 10 * i)
        th = z_p(mi_bits(f_n, hand_codes, k_hand), nh_)
        nc_ = conditional_null(f_n, hand_codes, page_codes, hand_ids, SEED + 2002 + 10 * i)
        obs_c, _ = conditional_obs(f_n, hand_codes, page_codes, hand_ids)
        tc = z_p(obs_c, nc_)
        ok = all(not (t["p"] <= 0.01 or abs(t["z"]) >= 3) for t in (tp, th, tc))
        gate_ok &= bool(ok)
        negatives.append({"seed": ns, "page": tp, "hand": th, "page_given_hand": tc, "ok": bool(ok)})
        print(f"  negative seed={ns}: page z {tp['z']:+.2f} p {tp['p']:.4f} | hand z {th['z']:+.2f} "
              f"p {th['p']:.4f} | page|hand z {tc['z']:+.2f} p {tc['p']:.4f} -> {'PASS' if ok else 'FAIL'}")
    controls["negatives"] = negatives
    print(f"CONTROL GATE: {'PASS' if gate_ok else 'FAIL'}")

    # ------------------------------------------------------------------
    # MANUSCRIPT
    # ------------------------------------------------------------------
    print("\nMANUSCRIPT (printed for diagnosis; void if gate failed):")
    res = {"population": {"N": n, "r": n_r, "s": n_s, "pages": k_page,
                          "hands": dict(zip(hand_uniq, np.bincount(hand_codes).tolist()))}}

    # (A) nesting
    print("\n(A) NESTING")
    mi_p = mi_bits(foot, page_codes, k_page)
    mi_h = mi_bits(foot, hand_codes, k_hand)
    mi_c, cond_parts = conditional_obs(foot, hand_codes, page_codes, hand_ids)
    print(f"  I(F;P) = {mi_p:.6f} bits; I(F;H) = {mi_h:.6f} bits; I(F;P|H) = {mi_c:.6f} bits")
    print(f"  chain rule I(F;H)+I(F;P|H) = {mi_h + mi_c:.6f}; identity diff = {abs(mi_p - mi_h - mi_c):.3e} bits")
    print(f"  I(F;H|P) = 0 exactly in the sample because page->hand is deterministic "
          f"({len(nondet)} violations)")
    for h in hand_ids:
        part = cond_parts[h]
        print(f"    hand {hand_uniq[h]}: n={part['n']} pages={part['pages']} I(F;P|H=h)={part['obs']:.4f} bits")
    res["nesting"] = {"I_FP": mi_p, "I_FH": mi_h, "I_FP_given_H": mi_c,
                      "chain_diff": abs(mi_p - mi_h - mi_c), "page_to_hand_violations": len(nondet),
                      "cond_parts": {str(hand_uniq[h]): cond_parts[h] for h in hand_ids}}

    # (B) page bias
    print("\n(B) PAGE BIAS")
    n1 = global_null(foot, page_codes, k_page, SEED + 3001)
    t1 = z_p(mi_p, n1)
    n2 = label_perm_null(foot, page_codes, k_page, SEED + 3002)
    bias_p = bias_term(k_page, n)
    g_p = g_stat(mi_p, n)
    print(f"  raw I(F;P) = {mi_p:.4f} bits; first-order bias (K-1)/(2N ln2) = {bias_p:.4f} bits; "
          f"bias-corrected = {mi_p - bias_p:.4f} bits")
    print(f"  Null 1 global foot permutation: mean {t1['null_mean']:.4f} +- {t1['null_sd']:.4f}; "
          f"excess {t1['excess']:+.4f} bits; z {t1['z']:+.2f}; p {t1['p']:.4f}; "
          f"G {g_p:.2f} df {k_page - 1}")
    print(f"  Null 2 fixed-margin page-label permutation: mean {n2.mean():.4f} +- {n2.std(ddof=1):.4f}")
    nn3 = conditional_null(foot, hand_codes, page_codes, hand_ids, SEED + 3003)
    tc = z_p(mi_c, nn3)
    bias_c = sum((cond_parts[h]["n"] / n) * bias_term(cond_parts[h]["pages"], cond_parts[h]["n"])
                 for h in hand_ids)
    print(f"  I(F;P|H): raw {mi_c:.4f}; bias term {bias_c:.4f}; Null 3 (foot perm within hand) "
          f"mean {tc['null_mean']:.4f} +- {tc['null_sd']:.4f}; excess {tc['excess']:+.4f}; "
          f"z {tc['z']:+.2f}; p {tc['p']:.4f}")
    # within-hand page-label permutation cross-check
    rng = np.random.default_rng(SEED + 3004)
    wl = np.empty(200, dtype=np.float64)  # 200 draws cross-check is enough (cheap loop)
    for d in range(200):
        codes_perm = page_codes.copy()
        for h in hand_ids:
            m = hand_codes == h
            codes_perm[m] = rng.permutation(page_codes[m])
        val, _ = conditional_obs(foot, hand_codes, codes_perm, hand_ids)
        wl[d] = val
    print(f"  Within-hand page-label permutation (200 draws, cross-check): "
          f"mean {wl.mean():.4f} +- {wl.std(ddof=1):.4f}")

    # thresholds
    thresholds = {}
    print("  Page-size thresholds (pages with n >= t):")
    for t in THRESHOLDS:
        mask = subset_mask(page_labels, t)
        n_t = int(mask.sum())
        pages_t = len(set(np.asarray(page_labels)[mask].tolist()))
        pc_t, _ = encode(np.asarray(page_labels)[mask])
        k_t = int(pc_t.max()) + 1
        f_t = foot[mask]
        obs_t = mi_bits(f_t, pc_t, k_t)
        null_t = global_null(f_t, pc_t, k_t, SEED + 3100 + t)
        tt = z_p(obs_t, null_t)
        hc_t = hand_codes[mask]
        pc_glob_t = page_codes[mask]
        obs_ct, _ = conditional_obs(f_t, hc_t, pc_glob_t, hand_ids)
        null_ct = conditional_null(f_t, hc_t, pc_glob_t, hand_ids, SEED + 3200 + t)
        tct = z_p(obs_ct, null_ct)
        bias_t = bias_term(k_t, n_t)
        thresholds[str(t)] = {"pages": pages_t, "N": n_t, "raw": obs_t, "bias": bias_t,
                              "null_mean": tt["null_mean"], "null_sd": tt["null_sd"],
                              "excess": tt["excess"], "z": tt["z"], "p": tt["p"],
                              "cond_raw": obs_ct, "cond_null_mean": tct["null_mean"],
                              "cond_excess": tct["excess"], "cond_z": tct["z"],
                              "cond_p": tct["p"]}
        print(f"    n>={t:<2}: pages={pages_t:<3} N={n_t:<4} | I(F;P) raw {obs_t:.4f} bias {bias_t:.4f} "
              f"null {tt['null_mean']:.4f}+-{tt['null_sd']:.4f} excess {tt['excess']:+.4f} "
              f"z {tt['z']:+.2f} p {tt['p']:.4f} | I(F;P|H) raw {obs_ct:.4f} null {tct['null_mean']:.4f} "
              f"excess {tct['excess']:+.4f} z {tct['z']:+.2f} p {tct['p']:.4f}")

    # mixed-foot pages diagnostic
    mixed = int(np.sum((rp > 0) & (sp > 0)))
    r_only = int(np.sum((rp > 0) & (sp == 0)))
    s_only = int(np.sum((rp == 0) & (sp > 0)))
    print(f"  Mixed-foot pages: {mixed} mixed, {r_only} r-only, {s_only} s-only "
          f"(r-only pages carry {int(rp[(rp > 0) & (sp == 0)].sum())} r occurrences, zero MI by themselves)")
    res["page_bias"] = {"raw": mi_p, "bias": bias_p, "bias_corrected": mi_p - bias_p,
                        "null1": t1, "null2_mean": float(n2.mean()), "null2_sd": float(n2.std(ddof=1)),
                        "cond_raw": mi_c, "cond_bias": bias_c, "cond_test": tc,
                        "within_hand_label_perm_mean": float(wl.mean()),
                        "within_hand_label_perm_sd": float(wl.std(ddof=1)),
                        "thresholds": thresholds,
                        "mixed_pages": {"mixed": mixed, "r_only": r_only, "s_only": s_only,
                                        "r_occ_in_r_only": int(rp[(rp > 0) & (sp == 0)].sum())}}

    # bootstrap and jackknife for page MI
    bp = bootstrap_page_mi(rp, sp, BOOT, SEED + 3301)
    ci_p = (float(np.percentile(bp, 2.5)), float(np.percentile(bp, 97.5)))
    jk = jackknife_page_mi(rp, sp)
    # identify page whose removal changes MI most
    vals_loo = np.empty(k_page)
    for i in range(k_page):
        vals_loo[i] = mi_from_rsp(np.delete(rp, i), np.delete(sp, i))
    worst = int(np.argmin(vals_loo))
    best = int(np.argmax(vals_loo))
    jk["most_influential_low"] = {"page": page_uniq[worst], "loo_mi": float(vals_loo[worst]),
                                  "count": int(rp[worst] + sp[worst])}
    jk["most_influential_high"] = {"page": page_uniq[best], "loo_mi": float(vals_loo[best]),
                                   "count": int(rp[best] + sp[best])}
    print(f"  Cluster bootstrap over pages (1000 draws, page resampled with replacement): "
          f"I(F;P) 95% CI [{ci_p[0]:.4f}, {ci_p[1]:.4f}]")
    print(f"  Leave-one-page-out jackknife: min {jk['min']:.4f} ({page_uniq[worst]}, n={int(rp[worst]+sp[worst])}), "
          f"max {jk['max']:.4f} ({page_uniq[best]}, n={int(rp[best]+sp[best])}), mean {jk['mean']:.4f}, "
          f"jackknife SE {jk['jackknife_se']:.4f}")
    res["page_bootstrap_ci"] = list(ci_p)
    res["page_jackknife"] = jk

    # (C) hand
    print("\n(C) HAND")
    nh1 = global_null(foot, hand_codes, k_hand, SEED + 3401)
    th = z_p(mi_h, nh1)
    bias_h = bias_term(k_hand, n)
    g_h = g_stat(mi_h, n)
    jkh = jackknife_hand_mi(rp, sp, hand_of_page, hand_ids)
    cond_boot, hand_boot = bootstrap_hand_and_cond(rp, sp, hand_of_page, hand_ids, BOOT, SEED + 3402)
    ci_h = (float(np.percentile(hand_boot, 2.5)), float(np.percentile(hand_boot, 97.5)))
    ci_c = (float(np.percentile(cond_boot, 2.5)), float(np.percentile(cond_boot, 97.5)))
    print(f"  raw I(F;H) = {mi_h:.4f} bits; bias (K=3) = {bias_h:.4f}; Null 1 mean {th['null_mean']:.4f} "
          f"+- {th['null_sd']:.4f}; excess {th['excess']:+.4f}; z {th['z']:+.2f}; p {th['p']:.4f}; "
          f"G {g_h:.2f} df {k_hand - 1}")
    print(f"  leave-one-hand-out I(F;H): " + ", ".join(
        f"drop {h}: {v:.4f}" for h, v in jkh["leave_one_hand_out"].items()))
    print(f"  leave-one-page-out: min {jkh['loo_page_min']:.4f}, max {jkh['loo_page_max']:.4f}, "
          f"mean {jkh['loo_page_mean']:.4f}, jackknife SE {jkh['jackknife_se']:.4f}")
    print(f"  stratified cluster bootstrap (pages within hand, 1000 draws): "
          f"I(F;H) 95% CI [{ci_h[0]:.4f}, {ci_h[1]:.4f}]; I(F;P|H) 95% CI [{ci_c[0]:.4f}, {ci_c[1]:.4f}]")
    res["hand"] = {"raw": mi_h, "bias": bias_h, "null1": th, "g": g_h, "df": k_hand - 1,
                   "jackknife": jkh, "bootstrap_ci": list(ci_h), "cond_bootstrap_ci": list(ci_c)}

    # (D) per-hand page MI and s-share extremes
    print("\n(D) PER-HAND PAGE MI AND PAGE S-SHARE EXTREMES")
    per_hand = {}
    for h in hand_ids:
        m = hand_codes == h
        f_h = foot[m]
        # recover the per-occurrence page labels of this hand
        glob_labels = np.array(page_uniq)[page_codes[m]]
        pc_loc, loc_uniq = encode(glob_labels)
        k_h = len(loc_uniq)
        obs_h = mi_bits(f_h, pc_loc, k_h)
        null_h = global_null(f_h, pc_loc, k_h, SEED + 3500 + h)
        tt_h = z_p(obs_h, null_h)
        # pages n>=15 s-share
        cnt_h = Counter(glob_labels.tolist())
        s_by_page = defaultdict(int)
        for p, f in zip(glob_labels, f_h):
            if f == 0:
                s_by_page[p] += 1
        shares = sorted(((p, s_by_page[p] / cnt_h[p], cnt_h[p]) for p in cnt_h if cnt_h[p] >= 15),
                        key=lambda t: t[1])
        bias_hh = bias_term(k_h, len(f_h))
        per_hand[str(hand_uniq[h])] = {
            "N": int(len(f_h)), "pages": k_h, "raw": obs_h, "bias": bias_hh,
            "null_mean": tt_h["null_mean"], "null_sd": tt_h["null_sd"],
            "excess": tt_h["excess"], "z": tt_h["z"], "p": tt_h["p"],
            "s_share_min": shares[0] if shares else None,
            "s_share_max": shares[-1] if shares else None,
            "pages_n15": len(shares),
        }
        print(f"  hand {hand_uniq[h]}: N={len(f_h)} pages={k_h} I(F;P) raw {obs_h:.4f} bias {bias_hh:.4f} "
              f"null {tt_h['null_mean']:.4f}+-{tt_h['null_sd']:.4f} excess {tt_h['excess']:+.4f} "
              f"z {tt_h['z']:+.2f} p {tt_h['p']:.4f} | pages n>=15: {len(shares)}; "
              f"s-share min {shares[0][0]} {shares[0][1]:.3f} (n={shares[0][2]}), "
              f"max {shares[-1][0]} {shares[-1][1]:.3f} (n={shares[-1][2]})")
    # overall extremes among pages n>=15
    pages_n15 = [(p, float(sp[pidx[p]] / (rp[pidx[p]] + sp[pidx[p]])), int(rp[pidx[p]] + sp[pidx[p]]))
                 for p in page_uniq if rp[pidx[p]] + sp[pidx[p]] >= 15]
    pages_n15.sort(key=lambda t: t[1])
    print("  Page s-share extremes (n>=15, all hands):")
    print("    lowest : " + ", ".join(f"{p} {sh:.3f} (n={cn})" for p, sh, cn in pages_n15[:5]))
    print("    highest: " + ", ".join(f"{p} {sh:.3f} (n={cn})" for p, sh, cn in pages_n15[-5:]))
    res["per_hand"] = per_hand
    res["page_s_extremes_n15"] = {"lowest": pages_n15[:5], "highest": pages_n15[-5:]}

    # ------------------------------------------------------------------
    # Verdict (pre-registered rule)
    # ------------------------------------------------------------------
    print("\nVERDICT RULE (pre-registered):")
    if not gate_ok:
        verdict = "control failed"
        reason = "control gate failed; manuscript numbers are void diagnostics only"
    else:
        raw = mi_p
        bias_pct = 100.0 * bias_p / raw if raw > 0 else 0.0
        th_ok = all(thresholds[str(t)]["z"] >= 3 and thresholds[str(t)]["p"] <= 0.01 for t in THRESHOLDS)
        cond_ok = tc["z"] >= 3 and tc["p"] <= 0.01
        hand_none = not (th["p"] <= 0.01 and th["z"] >= 3)
        material = bias_pct >= 25.0
        if cond_ok and th_ok and material:
            verdict = "yes" if hand_none else "partly"
            reason = (f"page-within-hand excess survives bias correction and all thresholds; "
                      f"raw page MI is materially inflated by small-page bias ({bias_pct:.1f}% of raw); "
                      f"hand is nested in page and {'zero' if hand_none else 'nonzero'}")
        elif not th_ok:
            verdict = "no"
            reason = "page excess vanishes at one or more page-size thresholds"
        else:
            verdict = "no"
            reason = "page-within-hand excess does not survive bias correction"
    print(f"  verdict: {verdict} ({reason})")
    res["gate_ok"] = bool(gate_ok)
    res["verdict"] = verdict
    res["verdict_reason"] = reason
    res["controls"] = controls

    out_json = here / "patka_rs_page_bias_results.json"
    out_json.write_text(json.dumps(res, indent=2, ensure_ascii=False, default=str) + "\n",
                        encoding="utf-8")
    print(f"\nresults written to {out_json.name}")


if __name__ == "__main__":
    main()
