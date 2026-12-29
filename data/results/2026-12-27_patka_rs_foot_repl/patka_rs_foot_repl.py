"""Independent replication of the r/s foot-after-o MI test (theory patka_r_s).

Question (frozen before this run; brick W2.PATKA.R1):
  In the wheel alphabet, when a unit `o` is directly followed by `r` or `s`,
  is the choice of the foot (r vs s) predicted by hand, page, the unit before
  `o` (START if none), the unit after the foot (END if word-final), or the
  first unit of the next word on the same line (NA otherwise)?

Measure (independent implementation):
  S = sum over the five channels of empirical I(foot; context) in bits,
  computed from entropies H(foot) + H(context) - H(foot, context) on the
  observed contingency counts.  For every channel we also report the G-test
  statistic G = 2 * ln(2) * N * I, its asymptotic chi-square p with df = K-1,
  and the Pearson chi-square p of the 2 x K table (cross-check only; sparse
  tables make asymptotic p-values optimistic).

Null:
  2000 permutations of the foot labels among the eligible occurrences (fresh
  seed 20261228, different from the original 20261227), margins held; one
  shared permutation matrix per dataset for all five channels.  z = (S - mean) /
  sd of the null; one-sided permutation p = (1 + #{null >= S}) / (2001).

Control gate (run BEFORE the manuscript score; v2-style gate of the parent
brick, chosen after the parent's v1 gate was found structurally invalid):
  Five positive plants (foot set by the sorted categories of hand/page/before/
  after/next_start, eps = 0.10 flip noise, seed 20261228+17): each must give
  z >= 3.0 and MI(planted channel) >= 0.5 * max_channel_MI.
  Three random-foot negatives (Bernoulli p=0.85, seeds 101/102/103): each must
  give z < 3.0.
  Power spot-check: plant_after at eps = 0.40 (must give z >= 3.0) and
  eps = 0.50 (zero-effect level, recorded).

Verdict rule (pre-registered for this replication):
  control gate failed -> "control failed" (void);
  gate passed and primary total S z >= 3.0, the four context channels with
  known effects (hand, page, before, next_start) have permutation p < 0.01,
  the after channel has p >= 0.01, and every observed MI is within 0.02 bits
  of the recorded original values -> "yes";
  gate passed and total z >= 3.0 but one of the finer checks differs -> "partly";
  otherwise -> "no".

Split-half replication (also pre-registered):
  hands 1 vs hands 2+3 on the four non-hand channels (page, before, after,
  next_start) with fresh permutations (seeds 20261228+101 / +202); both halves
  must give S4 z >= 3.0.  The hand channel is constant inside hand 1.

Run from data/:
  PYTHONPATH=../scripts uv run --no-sync --project .. python \
      results/2026-12-27_patka_rs_foot_repl/patka_rs_foot_repl.py
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.stats import chi2, chi2_contingency

from box import sources

SEED = 20261228
DRAWS = 2000
PLANT_EPS = 0.10
CHANNELS = ("hand", "page", "before", "after", "next_start")
NONHAND = ("page", "before", "after", "next_start")

# Recorded values from the original run (patka_rs_foot_run.txt, seed 20261227),
# typed here only for comparison; nothing is read from the original folder.
RECORDED = {
    "hand": (0.0082, 15.06),
    "page": (0.1285, 14.10),
    "before": (0.0428, 18.82),
    "after": (0.0088, 1.43),
    "next_start": (0.0173, 3.50),
    "TOTAL S": (0.2057, 20.42),
}


# ----------------------------------------------------------------------------
# Data extraction (box.sources only; first canonical reading of each word)
# ----------------------------------------------------------------------------
def records_from_words(words) -> list[dict]:
    """All unit-o followed by unit-r/s occurrences with the five contexts."""
    first_readings = [w.readings()[0] for w in words]
    rows: list[dict] = []
    for widx, (w, rd) in enumerate(zip(words, first_readings)):
        for i in range(len(rd) - 1):
            if rd[i] != "o" or rd[i + 1] not in ("r", "s"):
                continue
            final = (i + 1 == len(rd) - 1)
            nxt = "NA"
            if final and widx + 1 < len(words):
                nw = words[widx + 1]
                nrd = first_readings[widx + 1]
                if (nw.page == w.page and nw.line == w.line
                        and nw.before in (" ", ",") and nrd):
                    nxt = nrd[0]
            rows.append({
                "foot": 1 if rd[i + 1] == "r" else 0,
                "hand": str(w.hand),
                "page": str(w.page),
                "before": rd[i - 1] if i > 0 else "START",
                "after": rd[i + 2] if i + 2 < len(rd) else "END",
                "next_start": nxt,
                "word_final": final,
            })
    return rows


def encode(records: list[dict], names=CHANNELS) -> dict:
    """Integer category codes per channel, plus marginals."""
    out = {}
    for name in names:
        labels = [str(r[name]) for r in records]
        uniq = sorted(set(labels))
        lookup = {v: k for k, v in enumerate(uniq)}
        codes = np.fromiter((lookup[v] for v in labels), dtype=np.int32, count=len(labels))
        counts = np.bincount(codes, minlength=len(uniq)).astype(np.int64)
        out[name] = {"codes": codes, "labels": uniq, "counts": counts, "K": len(uniq)}
    return out


# ----------------------------------------------------------------------------
# Mutual information and permutation null (independent entropy + loop design)
# ----------------------------------------------------------------------------
def entropy_bits(counts: np.ndarray, total: int) -> float:
    p = counts[counts > 0] / float(total)
    return float(-np.sum(p * np.log2(p)))


def mi_from_counts(foot_sum: int, total: int, ctx_counts: np.ndarray,
                   foot_per_cat: np.ndarray, ctx_entropy: float,
                   foot_entropy: float) -> float:
    """I(F;C) = H(F) + H(C) - H(F,C) in bits from a 2 x K table."""
    c1 = foot_per_cat.astype(np.float64)
    c0 = ctx_counts.astype(np.float64) - c1
    joint = np.concatenate([c1[c1 > 0], c0[c0 > 0]]) / float(total)
    h_joint = float(-np.sum(joint * np.log2(joint))) if joint.size else 0.0
    return foot_entropy + ctx_entropy - h_joint


def observed_mi(foot: np.ndarray, ch: dict) -> dict:
    """Observed MI plus G-test / Pearson chi-square cross-checks."""
    total = int(foot.size)
    n1 = int(foot.sum())
    n0 = total - n1
    ctx_counts = ch["counts"]
    foot_per_cat = np.bincount(ch["codes"][foot == 1], minlength=ch["K"]).astype(np.int64)
    if n1 == 0 or n0 == 0 or ch["K"] <= 1:
        return {"mi": 0.0, "g": 0.0, "df": max(ch["K"] - 1, 0),
                "p_g": float("nan"), "p_chi2": float("nan")}
    h_foot = entropy_bits(np.array([n1, n0]), total)
    h_ctx = entropy_bits(ctx_counts, total)
    mi = mi_from_counts(n1, total, ctx_counts, foot_per_cat, h_ctx, h_foot)
    mi = max(0.0, mi)
    g = 2.0 * math.log(2.0) * total * mi
    df = ch["K"] - 1
    p_g = float(chi2.sf(g, df))
    table = np.vstack([foot_per_cat, ctx_counts - foot_per_cat])
    table = table[:, ctx_counts > 0]
    try:
        _, p_chi2, _, _ = chi2_contingency(table, correction=False)
        p_chi2 = float(p_chi2)
    except ValueError:
        p_chi2 = float("nan")
    return {"mi": float(mi), "g": float(g), "df": int(df),
            "p_g": p_g, "p_chi2": p_chi2}


def mi_for_permutation(foot_perm: np.ndarray, ctx_counts: np.ndarray,
                       codes: np.ndarray, k: int) -> float:
    """MI of one permuted foot vector (loop-based; independent of parent code)."""
    total = int(foot_perm.size)
    n1 = int(foot_perm.sum())
    n0 = total - n1
    if n1 == 0 or n0 == 0 or k <= 1:
        return 0.0
    c1 = np.bincount(codes, weights=foot_perm.astype(np.float64), minlength=k)
    c0 = ctx_counts.astype(np.float64) - c1
    h_foot = -(n1 / total) * math.log2(n1 / total) - (n0 / total) * math.log2(n0 / total)
    m = ctx_counts.astype(np.float64)
    h_ctx = float(-np.sum((m / total) * np.log2(m / total)))
    joint = np.concatenate([c1[c1 > 0], c0[c0 > 0]]) / total
    h_joint = float(-np.sum(joint * np.log2(joint)))
    return max(0.0, h_foot + h_ctx - h_joint)


def make_perms(n: int, seed: int, draws: int = DRAWS) -> np.ndarray:
    rng = np.random.default_rng(seed)
    return np.stack([rng.permutation(n) for _ in range(draws)]).astype(np.int32)


def permutation_null(foot: np.ndarray, ch: dict, perms: np.ndarray) -> np.ndarray:
    codes, counts, k = ch["codes"], ch["counts"], ch["K"]
    null = np.empty(perms.shape[0], dtype=np.float64)
    for b in range(perms.shape[0]):
        null[b] = mi_for_permutation(foot[perms[b]], counts, codes, k)
    return null


def z_and_p(obs: float, null: np.ndarray) -> dict:
    mean = float(null.mean())
    sd = float(null.std(ddof=1))
    z = (obs - mean) / sd if sd > 0 else float("nan")
    p = (1 + int(np.sum(null >= obs))) / (null.size + 1)
    return {"obs": float(obs), "null_mean": mean, "null_sd": sd,
            "z": float(z), "p_perm": float(p)}


def score(foot: np.ndarray, encoded: dict, perms: np.ndarray,
          names=CHANNELS) -> dict:
    per_channel = {}
    obs_total = 0.0
    null_total = np.zeros(perms.shape[0], dtype=np.float64)
    for name in names:
        ch = encoded[name]
        obs_info = observed_mi(foot, ch)
        null = permutation_null(foot, ch, perms)
        row = z_and_p(obs_info["mi"], null)
        row.update({"g": obs_info["g"], "df": obs_info["df"],
                    "p_g": obs_info["p_g"], "p_chi2": obs_info["p_chi2"],
                    "K": ch["K"]})
        per_channel[name] = row
        obs_total += obs_info["mi"]
        null_total += null
    total = z_and_p(obs_total, null_total)
    total["g"] = float(sum(row["g"] for row in per_channel.values()))
    total["df"] = int(sum(row["df"] for row in per_channel.values()))
    total["p_g"] = float(chi2.sf(total["g"], total["df"])) if total["df"] > 0 else float("nan")
    total["p_chi2"] = float("nan")
    total["channels"] = per_channel
    return total


# ----------------------------------------------------------------------------
# Plants and negatives (same mechanism as the parent brick)
# ----------------------------------------------------------------------------
def planted_foot(records: list[dict], channel: str, eps: float, seed: int) -> np.ndarray:
    labels = [str(r[channel]) for r in records]
    uniq = sorted(set(labels))
    positive = set(uniq[1::2])
    base = np.array([1 if v in positive else 0 for v in labels], dtype=np.int8)
    rng = np.random.default_rng(seed)
    flip = rng.random(len(labels)) < eps
    return np.where(flip, 1 - base, base).astype(np.int8)


def mi_self_test() -> bool:
    """Hand-computed 8-sample table: cat0 has 3 r / 1 s, cat1 has 1 r / 3 s."""
    foot = np.array([1, 1, 0, 1, 1, 0, 0, 0], dtype=np.int8)
    codes = np.array([0, 0, 1, 1, 0, 1, 0, 1], dtype=np.int32)
    counts = np.array([4, 4], dtype=np.int64)
    ch = {"codes": codes, "counts": counts, "K": 2}
    got = observed_mi(foot, ch)["mi"]
    want = (6.0 * math.log2(1.5) + 2.0 * math.log2(0.5)) / 8.0
    ok = abs(got - want) < 1e-12
    print(f"  MI self-test (hand table): got {got:.12f}, want {want:.12f} -> "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


def fmt_row(name: str, row: dict) -> str:
    return (f"  {name:<11} obs {row['obs']:.4f} bits | null {row['null_mean']:.4f} "
            f"+- {row['null_sd']:.4f} | z {row['z']:+7.2f} | p_perm {row['p_perm']:.4f} "
            f"| G {row['g']:.2f} df {row['df']} p_G {row['p_g']:.2e} "
            f"| p_chi2 {row['p_chi2']:.2e}")


def main() -> None:
    here = Path(__file__).resolve().parent
    print("PREREGISTRATION (frozen before this replication run): patka_r_s_foot_repl_v1")
    print(f"  seed={SEED} draws={DRAWS} plant_eps={PLANT_EPS}")
    print("  channels:", ", ".join(CHANNELS))
    print("  metric: S = sum of 5 mutual informations I(foot; context) via entropy formula")
    print("  null: foot labels permuted among eligible occurrences; margins held; one shared perm matrix")
    print("  gate: 5 positive plants eps=0.10 (z>=3 and MI(planted)>=0.5*max MI), 3 random negatives (z<3),")
    print("        power spot-check plant_after eps=0.40 z>=3; gate runs before manuscript score")
    print("  verdict: control failed | yes (z>=3, hand/page/before/next_start p<0.01, after p>=0.01,")
    print("           each |MI - recorded| <= 0.02 bits) | partly (z>=3 but finer check differs) | no")
    print("  split-half: hands 1 vs hands 2+3 on 4 non-hand channels, fresh perms, both S4 z>=3")

    print("\nSELF-TEST")
    test_ok = mi_self_test()
    if not test_ok:
        raise SystemExit("MI self-test failed; refusing to score")

    primary_words = sources.words(hands="123")
    print("\nsources:", sources.banner(primary_words)[:220])
    records = records_from_words(primary_words)
    n = len(records)
    n_r = sum(r["foot"] for r in records)
    n_s = n - n_r
    print(f"\nDATASET primary REVA hands 1-3: N={n} (r={n_r}, s={n_s})")
    if (n, n_r, n_s) != (2701, 2371, 330):
        raise SystemExit(f"population mismatch: got {(n, n_r, n_s)}, expected (2701, 2371, 330)")
    encoded = encode(records)
    for name in CHANNELS:
        ch = encoded[name]
        top = sorted(zip(ch["labels"], ch["counts"].tolist()), key=lambda t: -t[1])[:8]
        print(f"  marginal {name:<10} K={ch['K']:<4} " + ", ".join(f"{k}:{v}" for k, v in top))

    foot = np.array([r["foot"] for r in records], dtype=np.int8)
    perms = make_perms(n, SEED, DRAWS)

    # ---------------- controls first ----------------
    print("\nCONTROLS (run before the manuscript is scored):")
    controls = {}
    gate_ok = True
    for chname in CHANNELS:
        pf = planted_foot(records, chname, PLANT_EPS, SEED + 17)
        sc = score(pf, encoded, perms)
        mis = {k: v["obs"] for k, v in sc["channels"].items()}
        top = max(mis, key=mis.get)
        planted_mi = mis[chname]
        max_mi = max(mis.values())
        ok = (sc["z"] >= 3.0) and (planted_mi >= 0.5 * max_mi)
        gate_ok &= bool(ok)
        controls[f"plant_{chname}_eps{PLANT_EPS}"] = {
            "z": sc["z"], "p_perm": sc["p_perm"], "planted_mi": planted_mi,
            "max_mi": max_mi, "top_channel": top, "ok": bool(ok),
        }
        print(f"  plant_{chname:<10} S z {sc['z']:+7.2f} top {top:<10} "
              f"MI(planted) {planted_mi:.4f} / max {max_mi:.4f} -> {'PASS' if ok else 'FAIL'}")
    power = {}
    for eps in (0.40, 0.50):
        pf = planted_foot(records, "after", eps, SEED + 29)
        sc = score(pf, encoded, perms)
        power[str(eps)] = {"z": sc["z"], "p_perm": sc["p_perm"],
                           "mi_after": sc["channels"]["after"]["obs"]}
        print(f"  power plant_after eps={eps:.2f}: S z {sc['z']:+7.2f} "
              f"MI(after) {sc['channels']['after']['obs']:.4f}")
    power_ok = power["0.4"]["z"] >= 3.0
    gate_ok &= bool(power_ok)
    negatives = []
    for nseed in (101, 102, 103):
        rng = np.random.default_rng(nseed)
        nf = (rng.random(n) < 0.85).astype(np.int8)
        sc = score(nf, encoded, perms)
        ok = sc["z"] < 3.0
        gate_ok &= bool(ok)
        negatives.append({"seed": nseed, "z": sc["z"], "p_perm": sc["p_perm"], "ok": bool(ok)})
        print(f"  negative random feet seed={nseed}: S z {sc['z']:+7.2f} -> {'PASS' if ok else 'FAIL'}")
    controls["power"] = power
    controls["negatives"] = negatives
    print(f"CONTROL GATE: {'PASS' if gate_ok else 'FAIL'} (power at eps=0.40: {'YES' if power_ok else 'NO'})")

    # ---------------- manuscript ----------------
    print("\nMANUSCRIPT (independent implementation, same null):")
    res = score(foot, encoded, perms)
    for name in CHANNELS:
        print(fmt_row(name, res["channels"][name]))
        rec_mi, rec_z = RECORDED[name]
        got = res["channels"][name]
        print(f"              recorded: MI {rec_mi:.4f}, z {rec_z:+.2f} | "
              f"delta MI {got['obs'] - rec_mi:+.4f}, delta z {got['z'] - rec_z:+.2f}")
    print(fmt_row("TOTAL S", res))
    print(f"              recorded: MI {RECORDED['TOTAL S'][0]:.4f}, z {RECORDED['TOTAL S'][1]:+.2f} | "
          f"delta MI {res['obs'] - RECORDED['TOTAL S'][0]:+.4f}, "
          f"delta z {res['z'] - RECORDED['TOTAL S'][1]:+.2f}")

    # ---------------- split-half replication ----------------
    print("\nSPLIT-HALF REPLICATION (4 non-hand channels, fresh permutations):")
    halves = {}
    for label, keep_hand, hseed in (("hand1", ("1",), SEED + 101),
                                    ("hands2+3", ("2", "3"), SEED + 202)):
        sub_idx = [i for i, r in enumerate(records) if r["hand"] in keep_hand]
        sub_records = [records[i] for i in sub_idx]
        sub_foot = foot[sub_idx]
        sub_enc = encode(sub_records, NONHAND)
        sub_perms = make_perms(len(sub_idx), hseed, DRAWS)
        sub = score(sub_foot, sub_enc, sub_perms, names=NONHAND)
        halves[label] = {"N": len(sub_idx), "n_r": int(sub_foot.sum()),
                         "n_s": int(len(sub_idx) - sub_foot.sum()),
                         "total_S4": sub,
                         "z_ok": bool(sub["z"] >= 3.0)}
        print(f"  {label}: N={len(sub_idx)} (r={int(sub_foot.sum())}, "
              f"s={len(sub_idx) - int(sub_foot.sum())})")
        for name in NONHAND:
            print("    " + fmt_row(name, sub["channels"][name]))
        print("    " + fmt_row("TOTAL S4", sub))
    halves_ok = all(h["z_ok"] for h in halves.values())
    print(f"SPLIT-HALF: {'PASS' if halves_ok else 'FAIL'} (both halves S4 z>=3)")

    # ---------------- verdict ----------------
    channel_pattern = all(
        res["channels"][nm]["p_perm"] < 0.01 for nm in ("hand", "page", "before", "next_start")
    ) and res["channels"]["after"]["p_perm"] >= 0.01
    close = all(abs(res["channels"][nm]["obs"] - RECORDED[nm][0]) <= 0.02
                for nm in CHANNELS) and abs(res["obs"] - RECORDED["TOTAL S"][0]) <= 0.02
    if not gate_ok:
        verdict = "control failed"
    elif res["z"] >= 3.0 and channel_pattern and close:
        verdict = "yes"
    elif res["z"] >= 3.0:
        verdict = "partly"
    else:
        verdict = "no"
    print("\nVERDICT (replication):", verdict)
    print(f"  checks: gate={gate_ok} total_z>=3={res['z'] >= 3.0} "
          f"channel_pattern={channel_pattern} close_to_recorded={close} "
          f"split_half={halves_ok}")

    results = {
        "seed": SEED, "draws": DRAWS, "plant_eps": PLANT_EPS,
        "population": {"N": n, "r": n_r, "s": n_s},
        "self_test_ok": bool(test_ok),
        "controls": controls, "gate_ok": bool(gate_ok), "power_ok": bool(power_ok),
        "primary": res, "recorded": RECORDED,
        "split_half": halves, "split_half_ok": bool(halves_ok),
        "verdict": verdict,
        "checks": {"total_z_ge_3": bool(res["z"] >= 3.0),
                   "channel_pattern": bool(channel_pattern),
                   "close_to_recorded": bool(close)},
    }
    out_json = here / "patka_rs_foot_repl_results.json"
    out_json.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8")
    print(f"\nresults written to {out_json.name}")


if __name__ == "__main__":
    main()
