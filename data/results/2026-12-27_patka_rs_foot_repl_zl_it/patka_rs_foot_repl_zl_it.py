"""Reading sensitivity of the r/s foot-after-o MI test (brick W2.PATKA.R2).

Question (pre-registered in ledger/logs/W2.PATKA.R2/prereg.json):
  Does the replicated patka_r_s 5-channel pattern (foot after unit o predicted
  by hand, page, unit before o, and next-word start; not by the unit after the
  foot) hold on the ZL and IT transcriptions and when multi-reading words are
  handled as 'any reading contains o+r/s' or dropped, with the independent
  entropy implementation and fresh seed 20261229?

Measure:
  Per-channel empirical mutual information I(foot; context) in bits from
  H(foot) + H(context) - H(foot, context); total S = sum of the five channels;
  z = (S - null mean)/sd; one-sided permutation p = (1 + #{null >= S})/2001;
  G = 2 ln(2) N I with asymptotic chi-square p (df = K-1) as cross-check.
  Delta MI and delta S vs the independent REVA primary observed values and vs
  the recorded original total 0.2057 bits.  Split by hand: hands 1, 2, 3
  separately on the four non-hand channels (page, before, after, next_start)
  as S4.

Null:
  2000 permutations of the foot labels among the eligible occurrences of each
  dataset, margins held, one shared permutation matrix per dataset for all
  channels, seed 20261229.  Hand splits use seed SEED + 1000 * hand.

Control gate (run BEFORE the manuscript score of ZL, then also IT):
  Five positive plants (foot set by alternating sorted categories of hand /
  page / before / after / next_start, eps=0.10 flip noise, seed SEED+17) must
  each give z >= 3.0 and MI(planted) >= 0.5 * max channel MI; power plant_after
  eps=0.40 (seed SEED+29) must give z >= 3.0 (eps=0.50 recorded); three
  random-foot negatives (Bernoulli p=0.85, seeds 101/102/103) must give z < 3.0.
  Gate as W2.PATKA.R1.  A failed gate makes that dataset's verdict void.

Verdict rule (pre-registered):
  control gate failed on ZL -> 'control failed' (void);
  'yes' if REVA independent run matches recorded MI values within 0.005 bits
  and shows total z>=3 with hand, page, before, next_start p<0.01 and after
  p>=0.01; ZL and IT gates pass and each shows total z>=3 with the same channel
  pattern; REVA_any_reading and REVA_drop_multi each show total z>=3 and hand,
  page, before, next_start p<0.01, after p>=0.01; RS_HOOK reported (0
  unambiguous expected, undecided not a failure);
  'partly' if total z>=3 on ZL and IT but a channel pattern or multi-reading
  rule differs; 'no' if total z<3 on ZL or IT despite a passing gate.

Run from data/:
  PYTHONPATH=../scripts uv run --no-sync --project .. python \
      results/2026-12-27_patka_rs_foot_repl_zl_it/patka_rs_foot_repl_zl_it.py
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.stats import chi2, chi2_contingency

from box import sources

SEED = 20261229
DRAWS = 2000
PLANT_EPS = 0.10
CHANNELS = ("hand", "page", "before", "after", "next_start")
NONHAND = ("page", "before", "after", "next_start")
# Recorded values of the original run (patka_rs_foot_run.txt, seed 20261227)
# and the independent replication (seed 20261228); typed for comparison only.
RECORDED = {
    "hand": (0.0082, 15.06),
    "page": (0.1285, 14.10),
    "before": (0.0428, 18.82),
    "after": (0.0088, 1.43),
    "next_start": (0.0173, 3.50),
    "TOTAL S": (0.2057, 20.42),
}


# ---------------------------------------------------------------------------
# Population extraction (box.sources only)
# ---------------------------------------------------------------------------
def occ_positions(rd) -> list[int]:
    return [i for i in range(len(rd) - 1) if rd[i] == "o" and rd[i + 1] in ("r", "s")]


def scan_meta(words, reads_all) -> dict:
    """Counts of multi-reading words and conflicting feet for reporting."""
    multi = sum(1 for rds in reads_all if len(rds) > 1)
    with_any = 0
    extra = 0
    conflicts = 0
    for rds in reads_all:
        first_has = bool(occ_positions(rds[0]))
        other_has = any(bool(occ_positions(r)) for r in rds[1:])
        if first_has or other_has:
            with_any += 1
        if other_has and not first_has:
            extra += 1
        # conflicts: at least one o-position carries both r and s across readings
        conf = False
        for i in range(max(len(r) for r in rds) - 1):
            feet = {r[i + 1] for r in rds
                    if len(r) > i + 1 and r[i] == "o" and r[i + 1] in ("r", "s")}
            if len(feet) > 1:
                conf = True
        if conf:
            conflicts += 1
    return {"multi_words_total": multi, "words_with_occ_any": with_any,
            "extra_words_alt_only": extra, "conflict_words": conflicts}


def collect_records(words, rule: str = "first"):
    """Occurrences of unit o followed by r/s under a multi-reading rule.

    rule = 'first'          : first canonical reading of each word (as R1)
           'any'            : canonical first reading if it has an occurrence,
                              else the first reading that has one; one chosen
                              reading per word; conflicting feet resolved to
                              the chosen reading and counted in meta
           'drop_multi'     : first reading, drop every word with >1 reading
           'drop_conflict'  : first reading, drop every word whose readings
                              disagree on the foot at the same o position
    """
    reads_all = [w.readings() for w in words]
    firsts = [rds[0] for rds in reads_all]
    meta = scan_meta(words, reads_all)
    meta.update({"dropped_words": 0, "dropped_occ": 0})
    rows: list[dict] = []
    for widx, (w, rds) in enumerate(zip(words, reads_all)):
        rd = rds[0]
        if rule == "drop_multi":
            if len(rds) > 1:
                meta["dropped_words"] += 1
                meta["dropped_occ"] += len(occ_positions(rd))
                continue
        elif rule == "drop_conflict":
            conf = False
            for i in occ_positions(rd):
                feet = {r2[i + 1] for r2 in rds
                        if len(r2) > i + 1 and r2[i] == "o" and r2[i + 1] in ("r", "s")}
                if len(feet) > 1:
                    conf = True
            if conf:
                meta["dropped_words"] += 1
                meta["dropped_occ"] += len(occ_positions(rd))
                continue
        elif rule == "any":
            if not occ_positions(rd):
                alt = next((r2 for r2 in rds[1:] if occ_positions(r2)), None)
                if alt is None:
                    continue
                rd = alt
        elif rule != "first":
            raise ValueError(rule)
        for i in occ_positions(rd):
            final = (i + 1 == len(rd) - 1)
            nxt = "NA"
            if final and widx + 1 < len(words):
                nw = words[widx + 1]
                nrd = firsts[widx + 1]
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
                "word_final": bool(final),
            })
    return rows, meta


# ---------------------------------------------------------------------------
# Independent entropy MI implementation (no code from parent folders)
# ---------------------------------------------------------------------------
def entropy_bits(counts: np.ndarray, total: int) -> float:
    p = counts[counts > 0].astype(np.float64) / float(total)
    return float(-np.sum(p * np.log2(p)))


def encode(records: list[dict], names=CHANNELS) -> dict:
    out = {}
    n = len(records)
    for name in names:
        labels = [str(r[name]) for r in records]
        uniq = sorted(set(labels))
        lookup = {v: k for k, v in enumerate(uniq)}
        codes = np.fromiter((lookup[v] for v in labels), dtype=np.int32, count=n)
        counts = np.bincount(codes, minlength=len(uniq)).astype(np.int64)
        order = np.argsort(codes, kind="stable")
        starts = np.searchsorted(codes[order], np.arange(len(uniq)), side="left")
        out[name] = {"codes": codes, "labels": uniq, "counts": counts,
                     "K": len(uniq), "order": order, "starts": starts}
    return out


def observed_mi(foot: np.ndarray, ch: dict) -> dict:
    total = int(foot.size)
    n1 = int(foot.sum())
    n0 = total - n1
    k = ch["K"]
    if k <= 1 or n1 == 0 or n0 == 0:
        return {"mi": 0.0, "g": 0.0, "df": max(k - 1, 0),
                "p_g": float("nan"), "p_chi2": float("nan")}
    c1 = np.bincount(ch["codes"][foot == 1], minlength=k).astype(np.int64)
    c0 = ch["counts"] - c1
    h_foot = entropy_bits(np.array([n1, n0]), total)
    h_ctx = entropy_bits(ch["counts"], total)
    joint = np.concatenate([c1[c1 > 0], c0[c0 > 0]]).astype(np.float64) / total
    h_joint = float(-np.sum(joint * np.log2(joint)))
    mi = max(0.0, h_foot + h_ctx - h_joint)
    g = 2.0 * math.log(2.0) * total * mi
    df = k - 1
    p_g = float(chi2.sf(g, df))
    table = np.vstack([c1, c0])[:, ch["counts"] > 0]
    try:
        _, p_chi2, _, _ = chi2_contingency(table, correction=False)
        p_chi2 = float(p_chi2)
    except ValueError:
        p_chi2 = float("nan")
    return {"mi": mi, "g": float(g), "df": int(df), "p_g": p_g, "p_chi2": p_chi2}


def mi_null_matrix(foot: np.ndarray, ch: dict, perms: np.ndarray) -> np.ndarray:
    """Vectorised entropy-formula MI for every row of the permutation matrix."""
    total = foot.size
    k = ch["K"]
    counts = ch["counts"].astype(np.float64)
    h_ctx = entropy_bits(ch["counts"], total)
    if k <= 1:
        return np.zeros(perms.shape[0], dtype=np.float64)
    fp = foot[perms].astype(np.float32)                 # (B, N)
    n1 = fp.sum(axis=1, keepdims=True).astype(np.float64)
    n0 = total - n1
    ordered = np.ascontiguousarray(fp[:, ch["order"]])
    c1 = np.add.reduceat(ordered, ch["starts"], axis=1).astype(np.float64)
    c0 = counts[None, :] - c1
    with np.errstate(divide="ignore", invalid="ignore"):
        p1 = n1 / total
        p0 = n0 / total
        h_foot = (-np.where(p1 > 0, p1 * np.log2(p1), 0.0)
                  - np.where(p0 > 0, p0 * np.log2(p0), 0.0))
        q1 = c1 / total
        q0 = c0 / total
        h_joint = (-np.sum(np.where(q1 > 0, q1 * np.log2(q1), 0.0), axis=1)
                   - np.sum(np.where(q0 > 0, q0 * np.log2(q0), 0.0), axis=1))
    return np.maximum(0.0, (h_foot[:, 0] + h_ctx - h_joint))


def make_perms(n: int, seed: int, draws: int = DRAWS) -> np.ndarray:
    rng = np.random.default_rng(seed)
    return np.stack([rng.permutation(n) for _ in range(draws)]).astype(np.int32)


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
        info = observed_mi(foot, ch)
        null = mi_null_matrix(foot, ch, perms)
        row = z_and_p(info["mi"], null)
        row.update({"g": info["g"], "df": info["df"], "p_g": info["p_g"],
                    "p_chi2": info["p_chi2"], "K": ch["K"]})
        per_channel[name] = row
        obs_total += info["mi"]
        null_total += null
    total = z_and_p(obs_total, null_total)
    total["g"] = float(sum(r["g"] for r in per_channel.values()))
    total["df"] = int(sum(r["df"] for r in per_channel.values()))
    total["p_g"] = float(chi2.sf(total["g"], total["df"])) if total["df"] > 0 else float("nan")
    total["p_chi2"] = float("nan")
    total["channels"] = per_channel
    return total


def planted_foot(records: list[dict], channel: str, eps: float, seed: int) -> np.ndarray:
    labels = [str(r[channel]) for r in records]
    uniq = sorted(set(labels))
    positive = set(uniq[1::2])
    base = np.array([1 if v in positive else 0 for v in labels], dtype=np.int8)
    rng = np.random.default_rng(seed)
    flip = rng.random(len(labels)) < eps
    return np.where(flip, 1 - base, base).astype(np.int8)


def mi_self_test() -> bool:
    """Hand-computed 8-sample table: cat0 3r/1s, cat1 1r/3s."""
    foot = np.array([1, 1, 0, 1, 1, 0, 0, 0], dtype=np.int8)
    codes = np.array([0, 0, 1, 1, 0, 1, 0, 1], dtype=np.int32)
    counts = np.array([4, 4], dtype=np.int64)
    order = np.argsort(codes, kind="stable")
    starts = np.searchsorted(codes[order], np.arange(2), side="left")
    ch = {"codes": codes, "counts": counts, "K": 2, "order": order, "starts": starts}
    got = observed_mi(foot, ch)["mi"]
    want = (6.0 * math.log2(1.5) + 2.0 * math.log2(0.5)) / 8.0
    # vectorised null with the identity permutation must equal the observed MI
    ident = np.arange(foot.size, dtype=np.int32)[None, :]
    vec = float(mi_null_matrix(foot, ch, ident)[0])
    ok = abs(got - want) < 1e-12 and abs(vec - got) < 1e-9
    print(f"  MI self-test: got {got:.12f}, want {want:.12f}, vector {vec:.12f} "
          f"-> {'PASS' if ok else 'FAIL'}")
    return ok


def fmt_row(name: str, row: dict) -> str:
    return (f"  {name:<11} obs {row['obs']:.4f} bits | null {row['null_mean']:.4f} "
            f"+- {row['null_sd']:.4f} | z {row['z']:+7.2f} | p_perm {row['p_perm']:.4f} "
            f"| G {row['g']:.2f} df {row['df']} p_G {row['p_g']:.2e} "
            f"| p_chi2 {row['p_chi2']:.2e}")


# ---------------------------------------------------------------------------
# Control gate (same mechanism and gate as W2.PATKA.R1)
# ---------------------------------------------------------------------------
def run_gate(label: str, records: list[dict], encoded: dict, foot: np.ndarray,
             perms: np.ndarray, seed: int) -> tuple[dict, bool, bool]:
    n = len(records)
    print(f"\nCONTROLS on {label} (run before the manuscript score):")
    controls = {}
    gate_ok = True
    for chname in CHANNELS:
        pf = planted_foot(records, chname, PLANT_EPS, seed + 17)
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
              f"MI(planted) {planted_mi:.4f} / max {max_mi:.4f} -> "
              f"{'PASS' if ok else 'FAIL'}")
    power = {}
    for eps in (0.40, 0.50):
        pf = planted_foot(records, "after", eps, seed + 29)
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
        negatives.append({"seed": nseed, "z": sc["z"], "p_perm": sc["p_perm"],
                          "ok": bool(ok)})
        print(f"  negative random feet seed={nseed}: S z {sc['z']:+7.2f} -> "
              f"{'PASS' if ok else 'FAIL'}")
    controls["power"] = power
    controls["negatives"] = negatives
    print(f"CONTROL GATE {label}: {'PASS' if gate_ok else 'FAIL'} "
          f"(power at eps=0.40: {'YES' if power_ok else 'NO'})")
    return controls, bool(gate_ok), bool(power_ok)


def pattern_ok(res: dict) -> bool:
    return (all(res["channels"][nm]["p_perm"] < 0.01
                for nm in ("hand", "page", "before", "next_start"))
            and res["channels"]["after"]["p_perm"] >= 0.01)


def main() -> None:
    here = Path(__file__).resolve().parent

    print("PREREGISTRATION (frozen before this run): patka_r_s_foot_repl_zl_it_v1")
    print(f"  brick W2.PATKA.R2; seed={SEED} draws={DRAWS} plant_eps={PLANT_EPS}")
    print("  channels:", ", ".join(CHANNELS))
    print("  metric: S = sum of 5 empirical MIs via entropy formula; G-test cross-check")
    print("  null: foot labels permuted within each dataset; margins held; one shared matrix")
    print("  datasets: REVA_primary, ZL, IT, REVA_any_reading, REVA_drop_multi,")
    print("            REVA_drop_conflict, RS_HOOK (unambiguous only)")
    print("  gate on ZL (and IT): 5 plants eps=0.10 (z>=3 & MI(planted)>=0.5*max),")
    print("        power eps=0.40 z>=3, 3 random negatives z<3; before manuscript score")
    print("  verdict: control failed | yes | partly | no (rule in prereg.json)")
    print("  hand splits: hands 1/2/3 on 4 non-hand channels S4, seed SEED+1000*hand")

    print("\nSELF-TEST")
    test_ok = mi_self_test()
    if not test_ok:
        raise SystemExit("MI self-test failed; refusing to score")

    primary_words = sources.words(hands="123")
    print("\nbanner:", sources.banner(primary_words)[:240])

    results: dict = {"seed": SEED, "draws": DRAWS, "plant_eps": PLANT_EPS,
                     "recorded": RECORDED, "self_test_ok": bool(test_ok),
                     "datasets": {}}

    # ---------------- REVA primary (reference, no gate) ----------------
    reva_records, reva_meta = collect_records(primary_words, "first")
    n = len(reva_records)
    n_r = sum(r["foot"] for r in reva_records)
    n_s = n - n_r
    print(f"\nDATASET REVA_primary (first reading): N={n} (r={n_r}, s={n_s}); "
          f"words={len(primary_words)}, meta={reva_meta}")
    if (n, n_r, n_s) != (2701, 2371, 330):
        raise SystemExit(f"REVA population mismatch: {(n, n_r, n_s)}")
    reva_foot = np.array([r["foot"] for r in reva_records], dtype=np.int8)
    reva_enc = encode(reva_records)
    reva_perms = make_perms(n, SEED)
    reva_res = score(reva_foot, reva_enc, reva_perms)
    print("MANUSCRIPT REVA_primary (independent entropy implementation):")
    for nm in CHANNELS:
        print(fmt_row(nm, reva_res["channels"][nm]))
    print(fmt_row("TOTAL S", reva_res))
    reva_obs = {nm: reva_res["channels"][nm]["obs"] for nm in CHANNELS}
    reva_obs["TOTAL S"] = reva_res["obs"]
    close_recorded = all(abs(reva_obs[nm] - RECORDED[nm][0]) <= 0.005 for nm in CHANNELS) \
        and abs(reva_obs["TOTAL S"] - RECORDED["TOTAL S"][0]) <= 0.005
    reva_ok = bool(reva_res["z"] >= 3.0 and pattern_ok(reva_res) and close_recorded)
    results["datasets"]["REVA_primary"] = {
        "N": n, "n_r": int(n_r), "n_s": int(n_s), "words": len(primary_words),
        "meta": reva_meta, "result": reva_res, "close_to_recorded": bool(close_recorded),
        "ok": reva_ok, "seed": SEED,
    }
    print(f"  REVA check: z>=3 {reva_res['z'] >= 3.0}, channel pattern {pattern_ok(reva_res)}, "
          f"close to recorded {close_recorded} -> {'PASS' if reva_ok else 'FAIL'}")

    # ---------------- ZL (gated before manuscript score) ----------------
    zl_words = sources.words(reading="zl", hands="123")
    zl_records, zl_meta = collect_records(zl_words, "first")
    nz = len(zl_records)
    nz_r = sum(r["foot"] for r in zl_records)
    print(f"\nDATASET ZL (first reading): N={nz} (r={nz_r}, s={nz - nz_r}); "
          f"words={len(zl_words)}, meta={zl_meta}")
    zl_foot = np.array([r["foot"] for r in zl_records], dtype=np.int8)
    zl_enc = encode(zl_records)
    zl_perms = make_perms(nz, SEED)
    zl_controls, zl_gate, zl_power = run_gate("ZL", zl_records, zl_enc, zl_foot,
                                              zl_perms, SEED)
    zl_res = score(zl_foot, zl_enc, zl_perms)
    print("MANUSCRIPT ZL (verdict void if gate failed):")
    for nm in CHANNELS:
        d = zl_res["channels"][nm]["obs"] - reva_obs[nm]
        print(fmt_row(nm, zl_res["channels"][nm]) +
              f" | delta MI vs REVA {d:+.4f} (vs recorded {zl_res['channels'][nm]['obs'] - RECORDED[nm][0]:+.4f})")
    print(fmt_row("TOTAL S", zl_res) +
          f" | delta S vs REVA {zl_res['obs'] - reva_obs['TOTAL S']:+.4f} "
          f"(vs recorded {zl_res['obs'] - RECORDED['TOTAL S'][0]:+.4f})")
    if not zl_gate:
        zl_verdict = "control failed"
    elif zl_res["z"] >= 3.0 and pattern_ok(zl_res):
        zl_verdict = "yes"
    elif zl_res["z"] >= 3.0:
        zl_verdict = "partly"
    else:
        zl_verdict = "no"
    print(f"  VERDICT ZL: {zl_verdict} (gate {'PASS' if zl_gate else 'FAIL'}, "
          f"z>=3 {zl_res['z'] >= 3.0}, pattern {pattern_ok(zl_res)})")
    results["datasets"]["ZL"] = {
        "N": nz, "n_r": int(nz_r), "n_s": int(nz - nz_r), "words": len(zl_words),
        "meta": zl_meta, "controls": zl_controls, "gate_ok": zl_gate,
        "power_ok": zl_power, "result": zl_res, "verdict": zl_verdict,
        "seed": SEED,
    }

    # ---------------- IT (gated before manuscript score) ----------------
    it_words = sources.words(reading="it", hands="123")
    it_records, it_meta = collect_records(it_words, "first")
    ni = len(it_records)
    ni_r = sum(r["foot"] for r in it_records)
    print(f"\nDATASET IT (first reading): N={ni} (r={ni_r}, s={ni - ni_r}); "
          f"words={len(it_words)}, meta={it_meta}")
    it_foot = np.array([r["foot"] for r in it_records], dtype=np.int8)
    it_enc = encode(it_records)
    it_perms = make_perms(ni, SEED)
    it_controls, it_gate, it_power = run_gate("IT", it_records, it_enc, it_foot,
                                              it_perms, SEED)
    it_res = score(it_foot, it_enc, it_perms)
    print("MANUSCRIPT IT (verdict void if gate failed):")
    for nm in CHANNELS:
        d = it_res["channels"][nm]["obs"] - reva_obs[nm]
        print(fmt_row(nm, it_res["channels"][nm]) +
              f" | delta MI vs REVA {d:+.4f} (vs recorded {it_res['channels'][nm]['obs'] - RECORDED[nm][0]:+.4f})")
    print(fmt_row("TOTAL S", it_res) +
          f" | delta S vs REVA {it_res['obs'] - reva_obs['TOTAL S']:+.4f} "
          f"(vs recorded {it_res['obs'] - RECORDED['TOTAL S'][0]:+.4f})")
    if not it_gate:
        it_verdict = "control failed"
    elif it_res["z"] >= 3.0 and pattern_ok(it_res):
        it_verdict = "yes"
    elif it_res["z"] >= 3.0:
        it_verdict = "partly"
    else:
        it_verdict = "no"
    print(f"  VERDICT IT: {it_verdict} (gate {'PASS' if it_gate else 'FAIL'}, "
          f"z>=3 {it_res['z'] >= 3.0}, pattern {pattern_ok(it_res)})")
    results["datasets"]["IT"] = {
        "N": ni, "n_r": int(ni_r), "n_s": int(ni - ni_r), "words": len(it_words),
        "meta": it_meta, "controls": it_controls, "gate_ok": it_gate,
        "power_ok": it_power, "result": it_res, "verdict": it_verdict,
        "seed": SEED,
    }

    # ---------------- REVA multi-reading rules (ungated sensitivities) ----
    alt_sets = {}
    for rule, label in (("any", "REVA_any_reading"),
                        ("drop_multi", "REVA_drop_multi"),
                        ("drop_conflict", "REVA_drop_conflict")):
        recs, meta = collect_records(primary_words, rule)
        na = len(recs)
        na_r = sum(r["foot"] for r in recs)
        print(f"\nDATASET {label} ({rule}): N={na} (r={na_r}, s={na - na_r}); meta={meta}")
        foot = np.array([r["foot"] for r in recs], dtype=np.int8)
        enc = encode(recs)
        perms = make_perms(na, SEED)
        res = score(foot, enc, perms)
        for nm in CHANNELS:
            d = res["channels"][nm]["obs"] - reva_obs[nm]
            print(fmt_row(nm, res["channels"][nm]) + f" | delta MI vs REVA {d:+.4f}")
        print(fmt_row("TOTAL S", res) +
              f" | delta S vs REVA {res['obs'] - reva_obs['TOTAL S']:+.4f} "
              f"(vs recorded {res['obs'] - RECORDED['TOTAL S'][0]:+.4f})")
        ok_rule = bool(res["z"] >= 3.0 and pattern_ok(res))
        print(f"  rule check (SENSITIVITY, no separate gate): z>=3 {res['z'] >= 3.0}, "
              f"pattern {pattern_ok(res)} -> {'PASS' if ok_rule else 'FAIL'}")
        alt_sets[label] = ok_rule
        results["datasets"][label] = {
            "N": na, "n_r": int(na_r), "n_s": int(na - na_r), "meta": meta,
            "result": res, "ok": ok_rule, "seed": SEED,
            "note": "sensitivity dataset: no separate plant gate run (gate on ZL/IT)",
        }

    # ---------------- RS_HOOK (unambiguous occurrences only) ----------------
    hooked_words = sources.words(alphabet=sources.RS_HOOK, hands="123")
    assert len(hooked_words) == len(primary_words)
    firsts = [w.readings()[0] for w in primary_words]
    rs_rows = []
    tot_occ = 0
    amb_occ = 0
    for widx, (w, hw) in enumerate(zip(primary_words, hooked_words)):
        rd = firsts[widx]
        hrds = hw.readings()
        for i in occ_positions(rd):
            tot_occ += 1
            feet = {hr[i + 1] for hr in hrds
                    if len(hr) > i + 1 and hr[i] == "o" and hr[i + 1] in ("r", "s")}
            if len(feet) > 1:
                amb_occ += 1
                continue
            foot = 1 if rd[i + 1] == "r" else 0
            if len(feet) == 1:
                foot = 1 if next(iter(feet)) == "r" else 0
            final = (i + 1 == len(rd) - 1)
            nxt = "NA"
            if final and widx + 1 < len(primary_words):
                nw = primary_words[widx + 1]
                nrd = firsts[widx + 1]
                if (nw.page == w.page and nw.line == w.line
                        and nw.before in (" ", ",") and nrd):
                    nxt = nrd[0]
            rs_rows.append({"foot": foot, "hand": str(w.hand), "page": str(w.page),
                            "before": rd[i - 1] if i > 0 else "START",
                            "after": rd[i + 2] if i + 2 < len(rd) else "END",
                            "next_start": nxt, "word_final": bool(final)})
    print(f"\nDATASET RS_HOOK: primary occurrences {tot_occ}, ambiguous (both r and s "
          f"readings) {amb_occ}, unambiguous kept {len(rs_rows)}")
    if rs_rows:
        nrh = len(rs_rows)
        foot = np.array([r["foot"] for r in rs_rows], dtype=np.int8)
        enc = encode(rs_rows)
        perms = make_perms(nrh, SEED)
        res = score(foot, enc, perms)
        for nm in CHANNELS:
            print(fmt_row(nm, res["channels"][nm]))
        print(fmt_row("TOTAL S", res))
        rs_verdict = "yes" if res["z"] >= 3.0 and pattern_ok(res) else "partly"
        results["datasets"]["RS_HOOK"] = {
            "N": nrh, "n_r": int(foot.sum()), "n_s": int(nrh - foot.sum()),
            "total_primary_occ": tot_occ, "ambiguous": amb_occ,
            "result": res, "verdict": rs_verdict, "seed": SEED,
        }
    else:
        print("  RS_HOOK: every occurrence has both r and s readings -> foot "
              "unidentifiable; verdict undecided (diagnostic only, not a failure)")
        results["datasets"]["RS_HOOK"] = {
            "N": 0, "total_primary_occ": tot_occ, "ambiguous": amb_occ,
            "unambiguous": 0, "verdict": "undecided",
            "note": "every occurrence has both r and s readings under RS_HOOK",
        }

    # ---------------- split by hand (S4 on non-hand channels) ----------------
    print("\nSPLIT BY HAND (4 non-hand channels: page, before, after, next_start):")
    split = {}
    hand_sources = {
        "REVA_primary": (reva_records, {}),
        "ZL": (zl_records, {}),
        "IT": (it_records, {}),
        "REVA_any_reading": (collect_records(primary_words, "any")[0], {}),
        "REVA_drop_multi": (collect_records(primary_words, "drop_multi")[0], {}),
        "REVA_drop_conflict": (collect_records(primary_words, "drop_conflict")[0], {}),
    }
    for label, (recs, _) in hand_sources.items():
        split[label] = {}
        for hand in ("1", "2", "3"):
            h = int(hand)
            sub = [r for r in recs if r["hand"] == hand]
            if not sub:
                continue
            sub_foot = np.array([r["foot"] for r in sub], dtype=np.int8)
            sub_enc = encode(sub, NONHAND)
            hseed = SEED + 1000 * h
            sub_perms = make_perms(len(sub), hseed)
            res = score(sub_foot, sub_enc, sub_perms, names=NONHAND)
            split[label][hand] = {
                "N": len(sub), "n_r": int(sub_foot.sum()),
                "n_s": int(len(sub) - sub_foot.sum()),
                "channels": {nm: {k: res["channels"][nm][k]
                                  for k in ("obs", "z", "p_perm")} for nm in NONHAND},
                "S4_obs": res["obs"], "z": res["z"], "p_perm": res["p_perm"],
                "seed": hseed,
            }
            print(f"  {label:<19} hand {hand}: N={len(sub):<4} "
                  f"(r={int(sub_foot.sum())}, s={len(sub) - int(sub_foot.sum())}) "
                  f"page MI {res['channels']['page']['obs']:.4f} z {res['channels']['page']['z']:+6.2f} | "
                  f"before MI {res['channels']['before']['obs']:.4f} z {res['channels']['before']['z']:+6.2f} | "
                  f"after z {res['channels']['after']['z']:+5.2f} | "
                  f"S4 {res['obs']:.4f} z {res['z']:+6.2f} p {res['p_perm']:.4f}")
    results["split_by_hand"] = split

    # ---------------- overall verdict ----------------
    d_ok = all(alt_sets.values())
    if not zl_gate:
        overall = "control failed"
    elif reva_ok and zl_verdict == "yes" and it_gate and it_verdict == "yes" and d_ok:
        overall = "yes"
    elif (zl_gate and zl_res["z"] >= 3.0) and (it_gate and it_res["z"] >= 3.0):
        overall = "partly"
    else:
        overall = "no"
    print("\nOVERALL VERDICT (W2.PATKA.R2):", overall)
    print(f"  checks: reva_ok={reva_ok} zl_gate={zl_gate} zl_verdict={zl_verdict} "
          f"it_gate={it_gate} it_verdict={it_verdict} "
          f"multi_rules_ok={d_ok} ({', '.join(f'{k}={v}' for k, v in alt_sets.items())})")
    results["overall_verdict"] = overall
    results["checks"] = {"reva_ok": reva_ok, "zl_gate": zl_gate,
                         "zl_verdict": zl_verdict, "it_gate": it_gate,
                         "it_verdict": it_verdict, "multi_rules_ok": d_ok}
    results["reva_obs"] = reva_obs

    out_json = here / "patka_rs_foot_repl_zl_it_results.json"
    out_json.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8")
    print(f"\nresults written to {out_json.name}")


if __name__ == "__main__":
    main()
