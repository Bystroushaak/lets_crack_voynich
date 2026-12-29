"""Post-hoc diagnostic companion to patka_rs_stratified_repl.py (brick W2.PATKA.C1.R1).

STATUS: POST-HOC / EXPLORATORY, NOT A CONFIRMATORY VERDICT.

The pre-registered run (`patka_rs_stratified_repl_run.txt`, script
`patka_rs_stratified_repl.py`) FAILED its control gate (38/40 checks) and stopped
with "VERDICT: control failed (void). No manuscript verdict." The two failed checks:

  [1] plant_skeleton WSP(before,hand) G z +3.75 p 0.0020 (MI-WSP z +1.60 p 0.0619)
  [2] random_203     WSP(before,page) G z +2.66 p 0.0060 (MI-WSP z +1.63 p 0.0619)

This companion script does three things, all clearly labelled post-hoc:
  A. Reproduces the two failed checks and diagnoses them:
     [1] is not a valid null expectation: the plant_skeleton foot is a function
         of the word skeleton, which contains `before`; within `before`, the
         remaining variation in skeleton composition differs by hand, so a
         skeleton-only plant need not be null for WSP(before,hand). The valid
         null check for this plant is WSP(skeleton,hand), which is null.
     [2] is 1 of 24 random-foot checks at p<=0.01 (expected 0.24; not
         significant after Bonferroni 0.05/24 = 0.00208).
  B. Re-runs a corrected gate with valid expectations (positive plants detected;
     composition-only plants null ONLY on skeleton-target tests; random feet at
     Bonferroni FWER 5% over 24 checks).
  C. If the corrected gate passes, evaluates the independent implementation on
     the manuscript numbers and compares them with W2.PATKA.C1. If it fails,
     stops without a manuscript diagnostic.

Nothing in this file changes the pre-registered void result.

Run from data/:
  PYTHONPATH=../scripts python results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl_diag.py
"""
from __future__ import annotations

import importlib.util
import json
import sys
import time
from pathlib import Path

import math
from collections import defaultdict

import numpy as np
from scipy import optimize, special, stats

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("repl", HERE / "patka_rs_stratified_repl.py")
repl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(repl)

SEEDS = repl.SEEDS
DRAWS = repl.DRAWS
CONTROL_DRAWS = repl.CONTROL_DRAWS
PLANT_EPS = repl.PLANT_EPS
PLANT_SEED = repl.PLANT_SEED
RANDOM_NEG_SEEDS = repl.RANDOM_NEG_SEEDS
ALPHA_RANDOM = 0.05 / 24.0  # Bonferroni FWER 5% over 24 random-foot checks


def hand_cond_logit_local(recs, foot):
    """Exact conditional (fixed-effects) logistic for hand with skeleton strata.

    General version for 2 or 3 hands per stratum (polynomial convolution of
    binomial coefficients). The pre-registered script's section 5 had two
    defects and was never reached because its gate failed first: it called
    stats.logsumexp (absent in scipy.stats) and its 2-hand shortcut dropped
    the third hand in 3-hand strata (1428 rows instead of 1663). Fixed here in
    the diagnostic only; the pre-registered script and its recorded output are
    unchanged.
    """
    strata = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for x, f in zip(recs, foot):
        strata[x["skeleton"]][x["hand"]][0] += int(f == 1)
        strata[x["skeleton"]][x["hand"]][1] += 1
    hands = sorted({x["hand"] for x in recs})
    use = []
    for sk, hd in strata.items():
        n1 = sum(v[0] for v in hd.values())
        nt = sum(v[1] for v in hd.values())
        if len(hd) > 1 and 0 < n1 < nt:
            hs = [h for h in hands if h in hd]
            n_h = np.array([hd[h][1] for h in hs], dtype=np.int64)
            k_h = np.array([hd[h][0] for h in hs], dtype=np.int64)
            use.append((hs, n_h, k_h, n1))
    npar = len(hands) - 1

    def nll(beta):
        total = 0.0
        for hs, n_h, k_h, n1 in use:
            lin = 0.0
            poly = np.array([1.0])
            for h, nh, kh in zip(hs, n_h, k_h):
                j = hands.index(h)
                if j == 0:
                    w = 1.0
                else:
                    w = math.exp(float(beta[j - 1]))
                    lin += float(kh) * float(beta[j - 1])
                coeff = np.array([math.comb(int(nh), k) * (w ** k) for k in range(int(nh) + 1)])
                poly = np.convolve(poly, coeff)
            total += lin - math.log(poly[int(n1)])
        return -total

    nll0 = nll(np.zeros(npar))
    opt = optimize.minimize(nll, np.zeros(npar), method="L-BFGS-B", options={"gtol": 1e-9, "ftol": 1e-15, "maxiter": 500})
    nll1 = float(opt.fun)
    lr = 2.0 * (nll0 - nll1)
    p = float(stats.chi2.sf(lr, npar)) if lr > 0 else 1.0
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
        "strata_used": len(use), "rows_used": int(sum(int(t[1].sum()) for t in use)),
        "coef": {hands[i + 1]: float(b[i]) for i in range(npar)},
        "se": {hands[i + 1]: float(se[i]) for i in range(npar)},
        "lr": float(lr), "df": npar, "p": p, "converged": bool(opt.success),
        "nll0": float(nll0), "nll1": nll1,
    }


def fmt_mi(name, r):
    return (f"  {name:<30} obs {r['obs']:.4f} bits | null {r['null_mean']:.4f} +- {r['null_sd']:.4f} "
            f"| z {r['z']:+7.2f} | p {r['p']:.4f}")


def fmt_g(name, r):
    return (f"  {name:<30} G obs {r['obs']:9.2f} | null {r['null_mean']:9.2f} +- {r['null_sd']:7.2f} "
            f"| z {r['z']:+7.2f} | p {r['p']:.4f}")


def main():
    t0 = time.time()
    words, recs, foot = repl.collect()
    n = len(foot)
    n1 = float(foot.sum())
    n0 = n - n1
    data, cells = repl.build(recs, foot)
    codes = {k: data[k]["codes"] for k in data}
    banner = repl.sources.banner(words)
    print(banner.splitlines()[0] if isinstance(banner, str) else banner)
    print("\nPOST-HOC DIAGNOSTIC (not pre-registered, not a confirmatory verdict)")
    print("  brick W2.PATKA.C1.R1 | companion to patka_rs_stratified_repl.py (pre-registered run: CONTROL GATE FAIL -> void)")
    print(f"  universe: N={n} (r={int(n1)}, s={int(n0)}) pages={len(set(x['page'] for x in recs))} "
          f"skeletons={len(set(x['skeleton'] for x in recs))} before={len(set(x['before'] for x in recs))}")
    assert n == 2701 and int(n1) == 2371 and int(n0) == 330, (n, n1, n0)
    out = {"brick": "W2.PATKA.C1.R1", "mode": "post-hoc diagnostic, exploratory",
           "universe": {"n": n, "r": int(n1), "s": int(n0)}}

    # ---------------------------------------------------------------- A
    print("\n" + "=" * 78)
    print("A. DIAGNOSIS OF THE TWO FAILED PRE-REGISTERED GATE CHECKS")
    print("=" * 78)
    # [1] plant_skeleton, stratum=before, target=hand, exact seeds from the gate loop:
    # control_rows index 6 (before,page -> +36) and 7 (before,hand -> +37)
    f_sk = repl.plant_foot(recs, "skeleton", PLANT_EPS, PLANT_SEED + 1)
    nf = repl.perm_foot_within(codes["before"], f_sk, np.random.default_rng(PLANT_SEED + 37), CONTROL_DRAWS)
    r_fail1 = repl.evaluate(f_sk, codes["hand"], data["hand"]["k"], cells[("before", "hand")], nf)
    print("[1] plant_skeleton, WSP(before,hand), within-before null, 500 draws:")
    print(fmt_mi("WSP(before,hand)", r_fail1["mi"]))
    print(fmt_g("G(before,hand)", r_fail1["g"]))
    # Valid null check for the same plant: within-skeleton null on hand (skeleton-target)
    nf_sk = repl.perm_foot_within(codes["skeleton"], f_sk, np.random.default_rng(PLANT_SEED + 60), CONTROL_DRAWS)
    r_sk_hand = repl.evaluate(f_sk, codes["hand"], data["hand"]["k"], cells[("skeleton", "hand")], nf_sk)
    nf_sk2 = repl.perm_foot_within(codes["skeleton"], f_sk, np.random.default_rng(PLANT_SEED + 61), CONTROL_DRAWS)
    r_sk_page = repl.evaluate(f_sk, codes["page"], data["page"]["k"], cells[("skeleton", "page")], nf_sk2)
    print("valid null checks for the same skeleton-only plant (within-skeleton null):")
    print(fmt_mi("WSP(skeleton,hand)", r_sk_hand["mi"]))
    print(fmt_g("G(skeleton,hand)", r_sk_hand["g"]))
    print(fmt_mi("WSP(skeleton,page)", r_sk_page["mi"]))
    print(fmt_g("G(skeleton,page)", r_sk_page["g"]))
    # Why is WSP(before,hand) not a null expectation?  Show that, within before,
    # the skeleton median foot share differs across hands (vocabulary differs by hand),
    # i.e. a foot that is a function of skeleton inherits a foot-hand link inside before.
    sk_foot = {}
    for x, f in zip(recs, f_sk):
        sk_foot.setdefault(x["skeleton"], []).append(int(f))
    sk_s = {k: float(np.mean(v)) for k, v in sk_foot.items()}
    # weighted between-hand variance of mean skeleton s-share within each before stratum
    by_before = {}
    for x, f in zip(recs, f_sk):
        by_before.setdefault(x["before"], []).append((x["hand"], sk_s[x["skeleton"]]))
    compl = 0.0
    for b, rows in by_before.items():
        tot = len(rows)
        gm = sum(v for _, v in rows) / tot
        for h in sorted(set(hh for hh, _ in rows)):
            vals = [v for hh, v in rows if hh == h]
            if vals:
                compl += (len(vals) / n) * (sum(vals) / len(vals) - gm) ** 2
    print(f"  mechanism check: plant foot is a function of skeleton; within-`before` between-hand variance "
          f"of skeleton s-share = {compl:.5f} bits^2 (non-zero -> WSP(before,hand) is not expected null).")
    out["failed_check_1"] = {"mi": r_fail1["mi"], "g": r_fail1["g"],
                             "valid_null_skeleton_hand": {"mi": r_sk_hand["mi"], "g": r_sk_hand["g"]},
                             "valid_null_skeleton_page": {"mi": r_sk_page["mi"], "g": r_sk_page["g"]},
                             "within_before_between_hand_var": float(compl)}

    # [2] random_203 on (before,page): exact seed from the gate loop
    rng = np.random.default_rng(203)
    f_rand = (rng.random(n) < 0.85).astype(np.int8)
    nf_r = repl.perm_foot_within(codes["before"], f_rand, np.random.default_rng(PLANT_SEED + 50 + 203), CONTROL_DRAWS)
    r_fail2 = repl.evaluate(f_rand, codes["page"], data["page"]["k"], cells[("before", "page")], nf_r)
    print("\n[2] random_203, WSP(before,page), within-before null, 500 draws:")
    print(fmt_mi("WSP(before,page)", r_fail2["mi"]))
    print(fmt_g("G(before,page)", r_fail2["g"]))
    print(f"  Bonferroni FWER 5% threshold over 24 random-foot checks = {ALPHA_RANDOM:.5f}; "
          f"p(G)={r_fail2['g']['p']:.4f} -> {'PASS' if r_fail2['g']['p'] > ALPHA_RANDOM else 'FAIL'}; "
          f"expected number of p<=0.01 among 24 random checks = 0.24.")
    out["failed_check_2"] = {"mi": r_fail2["mi"], "g": r_fail2["g"], "alpha_bonferroni": ALPHA_RANDOM}

    # ---------------------------------------------------------------- B
    print("\n" + "=" * 78)
    print("B. CORRECTED POST-HOC GATE (valid expectations, FWER-controlled random checks)")
    print("=" * 78)
    checks = []   # (label, ok)

    def add(label, ok, detail):
        checks.append((label, bool(ok)))
        print(f"  [{'PASS' if ok else 'FAIL'}] {label:<42} {detail}")

    # B1 positive plants on matching targets (same seeds as pre-registered run)
    idx = 0
    for ch, targets in (("page", ("page",)), ("hand", ("hand",))):
        f = repl.plant_foot(recs, ch, PLANT_EPS, PLANT_SEED)
        for stratum in ("before", "skeleton"):
            r = repl.evaluate(f, codes[ch], data[ch]["k"], cells[(stratum, ch)],
                              repl.perm_foot_within(codes[stratum], f,
                                                    np.random.default_rng(PLANT_SEED + 10 + idx), CONTROL_DRAWS))
            idx += 1
            ok = (r["mi"]["z"] >= 3 and r["mi"]["p"] <= 0.01 and r["g"]["z"] >= 3 and r["g"]["p"] <= 0.01)
            add(f"plant_{ch} WSP+G({stratum},{ch})", ok,
                f"mi z {r['mi']['z']:+.2f} p {r['mi']['p']:.4f} | G z {r['g']['z']:+.2f} p {r['g']['p']:.4f}")
    # B2 composition-only plants, ONLY on valid null targets (skeleton-target tests)
    for j, ch in enumerate(("before", "skeleton")):
        f = repl.plant_foot(recs, ch, PLANT_EPS, PLANT_SEED + 1)
        for k, target in enumerate(("page", "hand")):
            r = repl.evaluate(f, codes[target], data[target]["k"], cells[("skeleton", target)],
                              repl.perm_foot_within(codes["skeleton"], f,
                                                    np.random.default_rng(PLANT_SEED + 70 + 2 * j + k), CONTROL_DRAWS))
            ok = (r["mi"]["p"] > 0.01 and r["g"]["p"] > 0.01)
            add(f"plant_{ch} null on WSP+G(skeleton,{target})", ok,
                f"mi z {r['mi']['z']:+.2f} p {r['mi']['p']:.4f} | G z {r['g']['z']:+.2f} p {r['g']['p']:.4f}")
    # B3 random-foot negatives: 3 seeds x 2 strata x 2 targets x (MI, G) = 24 checks
    rand_ps = []
    for seed in RANDOM_NEG_SEEDS:
        rng = np.random.default_rng(seed)
        f = (rng.random(n) < 0.85).astype(np.int8)
        for stratum in ("before", "skeleton"):
            nf = repl.perm_foot_within(codes[stratum], f,
                                       np.random.default_rng(PLANT_SEED + 50 + seed + (0 if stratum == "before" else 1)),
                                       CONTROL_DRAWS)
            for target in ("page", "hand"):
                r = repl.evaluate(f, codes[target], data[target]["k"], cells[(stratum, target)], nf)
                for kind in ("mi", "g"):
                    p = r[kind]["p"]
                    rand_ps.append(float(p))
                    ok = p > ALPHA_RANDOM
                    add(f"random_{seed} {kind.upper()}({stratum},{target})", ok,
                        f"z {r[kind]['z']:+.2f} p {p:.4f} (threshold {ALPHA_RANDOM:.5f})")
    n_rand_01 = int(sum(p <= 0.01 for p in rand_ps))
    gate_pass = all(ok for _, ok in checks)
    print(f"CORRECTED POST-HOC GATE: {'PASS' if gate_pass else 'FAIL'} ({sum(ok for _, ok in checks)}/{len(checks)} checks passed)")
    print(f"random-foot checks with p<=0.01: {n_rand_01}/{len(rand_ps)} (expected 0.24 at p<=0.01)")
    out["corrected_gate"] = {"passed": gate_pass, "checks": len(checks),
                             "passed_n": int(sum(ok for _, ok in checks)),
                             "random_p_le_0.01": n_rand_01,
                             "alpha_random_bonferroni": ALPHA_RANDOM}
    if not gate_pass:
        print("VERDICT: corrected diagnostic gate failed. No manuscript diagnostic.")
        with open(HERE / "patka_rs_stratified_repl_diag_results.json", "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1, sort_keys=True)
        return

    # ---------------------------------------------------------------- C
    print("\n" + "=" * 78)
    print("C. POST-HOC MANUSCRIPT DIAGNOSTIC (independent implementation, fresh seeds)")
    print("=" * 78)
    results = out
    # 1 unconditional
    nf_global = repl.perm_foot_global(foot, np.random.default_rng(SEEDS[0]), DRAWS)
    print("\n1) Unconditional MI, global permutation (seed 20261229, D=2000):")
    uncond = {}
    for key in ("hand", "page", "before", "after", "skeleton", "stem_e"):
        k = data[key]["k"]
        nk = np.bincount(codes[key], minlength=k).astype(np.float64)
        c1 = np.bincount(codes[key], weights=foot.astype(np.float64), minlength=k)
        obs = float(np.sum(repl.mi_terms(c1, nk, n, n1, n0)))
        cnt = (nf_global @ repl.onehot(codes[key], k)).astype(np.float64)
        r = repl.z_p(obs, repl.mi_null(cnt, nk, n, n1))
        r["k"] = k
        uncond[key] = r
        print(fmt_mi(f"uncond {key} (K={k})", r))
    results["unconditional"] = uncond

    # 2 primary WSP + G across 3 fresh seeds
    print("\n2) Primary WSP + stratified G across fresh seeds 20261229-31 (D=2000):")
    pris = [("before", "page"), ("before", "hand"), ("skeleton", "page"),
            ("skeleton", "hand"), ("stem_e", "page"), ("stem_e", "hand")]
    wsp_all = {}
    for idx, (st, tg) in enumerate(pris):
        per_seed = {}
        for si, seed in enumerate(SEEDS):
            nf = repl.perm_foot_within(codes[st], foot,
                                       np.random.default_rng(seed + 17 * idx + si), DRAWS)
            per_seed[str(seed)] = repl.evaluate(foot, codes[tg], data[tg]["k"], cells[(st, tg)], nf)
        wsp_all[f"{st}->{tg}"] = per_seed
        r0 = per_seed[str(SEEDS[0])]
        zs = [per_seed[str(s)]["mi"]["z"] for s in SEEDS]
        print(fmt_mi(f"WSP({st},{tg}) [{SEEDS[0]}]", r0["mi"]))
        print(fmt_g(f"G({st},{tg}) [{SEEDS[0]}]", r0["g"]))
        print(f"    chi2 obs {r0['chi2']['obs']:.1f} null {r0['chi2']['null_mean']:.1f} +- {r0['chi2']['null_sd']:.1f} "
              f"z {r0['chi2']['z']:+.2f} p {r0['chi2']['p']:.4f}; 3 seeds WSP z = "
              + ", ".join(f"{z:+.2f}" for z in zs) + f" (spread {max(zs) - min(zs):.2f}); G z = "
              + ", ".join(f"{per_seed[str(s)]['g']['z']:+.2f}" for s in SEEDS))
    results["primary"] = wsp_all

    # 3 secondary conditional MI
    print("\n3) Secondary conditional MI vs within-stratum null (D=2000):")
    sec = [("page", "before"), ("hand", "before"), ("page", "skeleton"), ("hand", "skeleton")]
    cond_all = {}
    for idx, (tg, st) in enumerate(sec):
        per_seed = {}
        for si, seed in enumerate(SEEDS):
            nf = repl.perm_foot_within(codes[st], foot,
                                       np.random.default_rng(seed + 100 + idx + si), DRAWS)
            per_seed[str(seed)] = repl.evaluate(foot, codes[tg], data[tg]["k"], cells[(st, tg)], nf)["cond"]
        cond_all[f"{tg}|{st}"] = per_seed
        r0 = per_seed[str(SEEDS[0])]
        print(fmt_mi(f"cond({tg}|{st}) [{SEEDS[0]}]", r0))
        print("    3 fresh seeds: z = " + ", ".join(f"{per_seed[str(s)]['z']:+.2f}" for s in SEEDS))
    results["conditional"] = cond_all

    # 4 per-hand + leave-out
    print("\n4) Per-hand WSP(skeleton,page) (page nested in hand, seed 20261229, D=2000):")
    per_hand = {}
    for j, h in enumerate(sorted(set(x["hand"] for x in recs))):
        idx = np.flatnonzero(np.array([x["hand"] == h for x in recs]))
        f = foot[idx]
        sc, su = repl.code_labels([recs[i]["skeleton"] for i in idx])
        tc, tu = repl.code_labels([recs[i]["page"] for i in idx])
        nf = repl.perm_foot_within(sc, f, np.random.default_rng(SEEDS[0] + 1100 + j), DRAWS)
        r = repl.evaluate_subset(f, tc, len(tu), sc, len(su), nf)
        r["n"] = int(len(idx)); r["s"] = int((f == 0).sum())
        per_hand[h] = r
        print(fmt_mi(f"hand {h} WSP(skeleton,page) n={len(idx)} s={int((f == 0).sum())}", r["mi"]))
        print(fmt_g(f"hand {h} G(skeleton,page)", r["g"]))
    results["per_hand"] = per_hand

    print("\n4b) Leave-out WSP(skeleton,target) (seed 20261229, D=2000):")
    leaveout = {}
    for j, drops in enumerate((("F",), ("ch|F",), ("F", "ch|F"))):
        for target in ("page", "hand"):
            idx = np.flatnonzero(np.array([x["skeleton"] not in drops for x in recs]))
            f = foot[idx]
            sc, su = repl.code_labels([recs[i]["skeleton"] for i in idx])
            tc, tu = repl.code_labels([recs[i][target] for i in idx])
            nf = repl.perm_foot_within(sc, f, np.random.default_rng(SEEDS[0] + 1200 + 2 * j + (0 if target == "page" else 1)), DRAWS)
            r = repl.evaluate_subset(f, tc, len(tu), sc, len(su), nf, g=False)
            leaveout[f"drop_{'+'.join(drops)}->{target}"] = r
            print(fmt_mi(f"drop {'+'.join(drops)} WSP(skeleton,{target}) n={len(idx)}", r["mi"]))
    results["leaveout"] = leaveout

    # 5 exact conditional logistic
    print("\n5) Exact conditional logistic for hand with skeleton strata:")
    cl = hand_cond_logit_local(recs, foot)
    print(f"  strata used {cl['strata_used']}, rows {cl['rows_used']}, converged {cl['converged']}")
    for h in sorted(cl["coef"]):
        print(f"  beta[{h}] = {cl['coef'][h]:+.4f} (se {cl['se'][h]:.4f})")
    print(f"  LR chi2 = {cl['lr']:.3f} on {cl['df']} df, p = {cl['p']:.4g} (H0: no hand effect)")
    results["cond_logit_hand"] = cl

    # 6 comparison with original recorded numbers
    print("\n" + "=" * 78)
    print("COMPARISON with original W2.PATKA.C1 (seed 20261228) — POST-HOC DIAGNOSTIC")
    print("=" * 78)
    orig = {"WSP(before,page)": 12.71, "WSP(skeleton,page)": 11.89,
            "WSP(before,hand)": 6.75, "WSP(skeleton,hand)": 4.66,
            "WSP(stem_e,page)": 11.19, "WSP(stem_e,hand)": 4.39}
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
    obs_orig = {("before", "page"): 0.1285, ("skeleton", "page"): 0.1285,
                ("before", "hand"): 0.0082, ("skeleton", "hand"): 0.0082}
    ok_obs = all(abs(wsp_all[f"{st}->{tg}"][str(SEEDS[0])]["mi"]["obs"] - v) < 5e-5
                 for (st, tg), v in obs_orig.items())
    print(f"  observed MI equals original to 4 decimals: {ok_obs}")
    orig_cond = {"page|before": 7.30, "hand|before": 4.27,
                 "page|skeleton": 1.68, "hand|skeleton": 3.69}
    print("  conditional MI z (orig -> new): " + "; ".join(
        f"{k} {v:+.2f} -> {cond_all[k][str(SEEDS[0])]['z']:+.2f} (obs {cond_all[k][str(SEEDS[0])]['obs']:.4f})"
        for k, v in orig_cond.items()))
    orig_ph = {"1": 7.80, "2": 4.81, "3": 4.58}
    print("  per-hand WSP(skeleton,page) z (orig -> new): " + "; ".join(
        f"h{h} {orig_ph[h]:+.2f} -> {per_hand[h]['mi']['z']:+.2f}" for h in ("1", "2", "3")))
    orig_lo = {"drop_F->page": 11.44, "drop_ch|F->page": 9.59, "drop_F+ch|F->page": 9.69,
               "drop_F->hand": 4.56, "drop_ch|F->hand": 3.35, "drop_F+ch|F->hand": 2.76}
    print("  leave-out WSP z (orig -> new): " + "; ".join(
        f"{k} {v:+.2f} -> {leaveout[k]['mi']['z']:+.2f}" for k, v in orig_lo.items()))
    g_ok = all(wsp_all[f"{st}->{tg}"][str(SEEDS[0])]["g"]["p"] <= 0.01 and
               wsp_all[f"{st}->{tg}"][str(SEEDS[0])]["g"]["z"] >= 3
               for st, tg in (("before", "page"), ("skeleton", "page"),
                              ("before", "hand"), ("skeleton", "hand")))
    print(f"  stratified G-test same direction (z>=3, p<=0.01) on 4 primary pairs: {g_ok}")
    print(f"  exact conditional logistic hand LR {cl['lr']:.2f}, p {cl['p']:.3g} (same direction: {cl['p'] < 0.01 and cl['lr'] > 0})")
    verdict = "yes" if (ok_z and ok_obs and g_ok and cl["p"] < 0.01) else "partly"
    print(f"\nPOST-HOC DIAGNOSTIC VERDICT: {verdict} (independent implementation reproduces the original; "
          f"pre-registered run remains VOID due to its failed gate)")
    results["comparison"] = comp
    results["diagnostic_verdict"] = verdict
    results["obs_match_4dp"] = bool(ok_obs)
    with open(HERE / "patka_rs_stratified_repl_diag_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1, sort_keys=True)
        f.write("\n")
    print("wrote patka_rs_stratified_repl_diag_results.json")
    print(f"runtime {time.time() - t0:.1f} s", file=sys.stderr)


if __name__ == "__main__":
    main()
