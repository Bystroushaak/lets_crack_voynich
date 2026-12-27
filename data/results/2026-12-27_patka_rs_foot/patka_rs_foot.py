"""Does the r/s foot after `o` carry information? (theory patka_r_s, untested)

Question (frozen in ledger/logs/W2.THEORY.01/prereg_patka.json before the run):
  In the wheel alphabet, when a unit `o` is directly followed by `r` or `s`,
  is the choice of the foot (r vs s) predicted by any of five pre-registered
  contexts: hand, page, the unit before `o` (START if none), the unit after the
  foot (END if word-final), and the first unit of the next word on the same
  line (NA when not word-final or no same-line successor)?

Measure:
  S = sum over the 5 channels of empirical mutual information I(foot; context)
  in bits, on one shared permutation null over the foot labels.

Null:
  2000 permutations of the foot labels among the eligible occurrences (seed
  20261227); margins of foot and of every context held. z = (S - mean) / sd,
  one-sided p = (1 + #{null >= S}) / (2001).

Control (gate, run before the manuscript is scored):
  Positive plants P_after, P_hand, P_page, P_next: foot set deterministically
  by alternating the sorted categories of that channel, eps = 0.10 flip noise.
  All must give z >= 3.0 and the planted channel must have the largest MI.
  Negative controls: synthetic random feet Bernoulli(p=0.85), 3 seeds; all
  must give z < 3.0.
  Power: plant_after noise curve eps in {0.0, 0.25, 0.50, 0.75}.

Verdict rule (v1, pre-registered):
  control gate failed -> "control failed" (void);
  z >= 3.0 and at least one channel p < 0.01 (Bonferroni 0.05/5) -> "yes";
  z < 3.0 and plant_after eps=0.50 z >= 3.0 -> "no";
  otherwise -> "weak".

Protocol note (honest): v1's gate failed structurally (a hand plant also raises
MI(page) because page is nested in hand; eps=0.50 is a zero-effect power level).
v1 is recorded as void. v2 (ledger/logs/W2.THEORY.01/prereg_patka_v2.json) was
written AFTER v1 output was seen; it changes only the gate (planted MI >= 0.5 x
max channel MI; power at eps=0.40) and is reported as exploratory.

Sensitivity (pre-registered): all hands; reading='zl'; reading='it'; drop
occurrences whose foot is ambiguous (both r and s) across sources.RS_HOOK
readings.

Run from data/:
  PYTHONPATH=../scripts python results/2026-12-27_patka_rs_foot/patka_rs_foot.py
  (here: PYTHONPATH=../scripts ../voynich-ledger/venv-light/bin/python ...)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from box import sources

SEED = 20261227
DRAWS = 2000
PLANT_EPS = 0.10
CHANNELS = ("hand", "page", "before", "after", "next_start")
CHANNEL_DESC = {
    "hand": "scribe hand",
    "page": "page (folio side)",
    "before": "unit before o, or START",
    "after": "unit after foot, or END",
    "next_start": "first unit of next word on same line, else NA",
}


def collect(words) -> list[dict]:
    """Every occurrence of unit o directly followed by unit r or s (first reading)."""
    out: list[dict] = []
    firsts = [w.readings()[0] for w in words]
    for j, (w, r) in enumerate(zip(words, firsts)):
        for i in range(len(r) - 1):
            if r[i] != "o" or r[i + 1] not in ("r", "s"):
                continue
            word_final = i + 1 == len(r) - 1
            ns = "NA"
            if word_final and j + 1 < len(words):
                nw = words[j + 1]
                nr = firsts[j + 1]
                if (nw.page == w.page and nw.line == w.line
                        and nw.before in (" ", ",") and nr):
                    ns = nr[0]
            out.append({
                "foot": 1 if r[i + 1] == "r" else 0,
                "hand": str(w.hand),
                "page": str(w.page),
                "before": r[i - 1] if i > 0 else "START",
                "after": r[i + 2] if i + 2 < len(r) else "END",
                "next_start": ns,
                "word_final": word_final,
                "written": w.written,
                "r": r,
                "i": i,
            })
    return out


def make_channels(records: list[dict], names=CHANNELS):
    chans = []
    n = len(records)
    for name in names:
        labels = [str(rec[name]) for rec in records]
        uniq = sorted(set(labels))
        index = {v: k for k, v in enumerate(uniq)}
        codes = np.array([index[v] for v in labels], dtype=np.int32)
        k = len(uniq)
        order = np.argsort(codes, kind="stable")
        sorted_codes = codes[order]
        starts = np.searchsorted(sorted_codes, np.arange(k), side="left")
        counts = np.bincount(codes, minlength=k).astype(np.int64)
        chans.append({
            "name": name, "labels": uniq, "codes": codes, "K": k,
            "order": order, "starts": starts, "m": counts, "N": n,
        })
    return chans


def mi_one(foot: np.ndarray, ch: dict) -> float:
    n = ch["N"]
    n1 = int(foot.sum())
    n0 = n - n1
    m = ch["m"]
    c = np.bincount(ch["codes"], weights=foot, minlength=ch["K"])
    with np.errstate(divide="ignore", invalid="ignore"):
        t1 = np.where(c > 0, (c / n) * np.log2((c * n) / (n1 * m)), 0.0)
        z = m - c
        t0 = np.where(z > 0, (z / n) * np.log2((z * n) / (n0 * m)), 0.0)
    return float(np.sum(t1 + t0))


def mi_null(foot: np.ndarray, ch: dict, perms: np.ndarray) -> np.ndarray:
    """MI of every permuted foot vector against the fixed context codes."""
    fp = foot[perms].astype(np.float32)          # (B, N)
    n1 = fp.sum(axis=1, keepdims=True)            # (B, 1)
    b, n = fp.shape
    n0 = n - n1
    m = ch["m"][None, :].astype(np.float32)       # (1, K)
    ordered = np.ascontiguousarray(fp[:, ch["order"]])
    nf1 = np.add.reduceat(ordered, ch["starts"], axis=1)  # (B, K)
    nf0 = m - nf1
    with np.errstate(divide="ignore", invalid="ignore"):
        t1 = np.where(nf1 > 0, (nf1 / n) * np.log2((nf1 * n) / (n1 * m)), 0.0)
        t0 = np.where(nf0 > 0, (nf0 / n) * np.log2((nf0 * n) / (n0 * m)), 0.0)
    return np.sum(t1 + t0, axis=1)


def z_of(obs: float, null: np.ndarray) -> dict:
    mean = float(null.mean())
    sd = float(null.std(ddof=1))
    z = (obs - mean) / sd if sd > 0 else float("nan")
    p = (1 + int(np.sum(null >= obs))) / (len(null) + 1)
    return {"obs": obs, "null_mean": mean, "null_sd": sd, "z": z, "p": p}


def score(foot: np.ndarray, chans: list[dict], perms: np.ndarray) -> dict:
    rows = {}
    null_sum = np.zeros(perms.shape[0], dtype=np.float64)
    obs_sum = 0.0
    for ch in chans:
        obs = mi_one(foot, ch)
        null = mi_null(foot, ch, perms)
        obs_sum += obs
        null_sum += null
        rows[ch["name"]] = z_of(obs, null)
    total = z_of(obs_sum, null_sum)
    total["channels"] = rows
    return total


def plant_foot(records: list[dict], channel: str, eps: float, seed: int) -> np.ndarray:
    labels = [str(rec[channel]) for rec in records]
    uniq = sorted(set(labels))
    pos = set(uniq[1::2])
    base = np.array([1 if v in pos else 0 for v in labels], dtype=np.int8)
    rng = np.random.default_rng(seed)
    flip = rng.random(len(labels)) < eps
    return np.where(flip, 1 - base, base).astype(np.int8)


def build_perms(n: int, seed: int = SEED, draws: int = DRAWS) -> np.ndarray:
    rng = np.random.default_rng(seed)
    return np.stack([rng.permutation(n) for _ in range(draws)]).astype(np.int32)


def fmt_row(name: str, r: dict) -> str:
    return (f"  {name:<12} obs {r['obs']:.4f} bits | null {r['null_mean']:.4f} "
            f"+- {r['null_sd']:.4f} | z {r['z']:+7.2f} | p {r['p']:.4f}")


def conclusion(res: dict, controls_ok: bool, power: bool) -> str:
    if not controls_ok:
        return "control failed"
    sig = res["z"] >= 3.0 and any(c["p"] < 0.01 for c in res["channels"].values())
    if sig:
        return "yes"
    if res["z"] < 3.0 and power:
        return "no"
    return "weak"


def analyse(records: list[dict], name: str, seed: int = SEED,
            draws: int = DRAWS, controls: bool = False) -> dict:
    print(f"\n=== dataset {name}: N={len(records)} eligible occurrences ===")
    if not records:
        print("  empty universe: every occurrence has both r and s readings under "
              "sources.RS_HOOK, so no unambiguous foot exists to score")
        return {"name": name, "N": 0, "n_r": 0, "n_s": 0,
                "verdict": "undecided",
                "note": "empty universe under RS_HOOK (all feet ambiguous r/s)"}
    foot = np.array([rec["foot"] for rec in records], dtype=np.int8)
    chans = make_channels(records)
    perms = build_perms(len(records), seed, draws)
    print(f"\n=== dataset {name}: N={len(records)} eligible occurrences "
          f"(r={int(foot.sum())}, s={int(len(foot) - foot.sum())}) ===")
    print("  per-channel marginals:")
    for ch in chans:
        top = sorted(zip(ch["labels"], ch["m"].tolist()), key=lambda t: -t[1])[:8]
        print(f"    {ch['name']:<11} K={ch['K']:<4} " +
              ", ".join(f"{k}:{v}" for k, v in top))
    out = {"name": name, "N": len(records), "n_r": int(foot.sum()),
           "n_s": int(len(foot) - foot.sum()), "controls": {}, "channels": {}}

    controls_ok, power = False, False
    v2_ok, v2_power = False, False
    if controls:
        print("  CONTROLS (first, before the manuscript is scored):")
        plant_rows = {}
        v2_plant_ok = {}
        for chname in CHANNELS:
            f = plant_foot(records, chname, PLANT_EPS, seed + 17)
            s = score(f, chans, perms)
            mis = {k: v["obs"] for k, v in s["channels"].items()}
            top = max(mis, key=mis.get)
            ok = s["z"] >= 3.0 and top == chname                 # v1 gate
            ok2 = s["z"] >= 3.0 and mis[chname] >= 0.5 * max(mis.values())  # v2 gate
            plant_rows[chname] = {"total": s, "top_channel": top, "ok": bool(ok)}
            v2_plant_ok[chname] = bool(ok2)
            out["controls"][f"plant_{chname}_eps{PLANT_EPS}"] = {
                "z": s["z"], "p": s["p"], "top_channel": top,
                "planted_mi": mis[chname], "max_mi": max(mis.values()),
                "mi": mis, "ok_v1": bool(ok), "ok_v2": bool(ok2),
            }
            print(f"    plant_{chname:<10} S z {s['z']:+7.2f}  top channel {top:<10} "
                  f"MI(planted) {mis[chname]:.4f} / max {max(mis.values()):.4f} bits  "
                  f"v1 {'PASS' if ok else 'FAIL'} | v2 {'PASS' if ok2 else 'FAIL'}")
        curve = {}
        for eps in (0.0, 0.25, 0.35, 0.40, 0.45, 0.50, 0.75):
            f = plant_foot(records, "after", eps, seed + 29)
            s = score(f, chans, perms)
            curve[str(eps)] = {"z": s["z"], "p": s["p"],
                               "mi_after": s["channels"]["after"]["obs"]}
            print(f"    power plant_after eps={eps:.2f}: S z {s['z']:+7.2f}  "
                  f"MI(after) {s['channels']['after']['obs']:.4f} bits")
        out["controls"]["power_curve_plant_after"] = curve
        neg_rows = []
        for k, nseed in enumerate((101, 102, 103)):
            rng = np.random.default_rng(nseed)
            f = (rng.random(len(records)) < 0.85).astype(np.int8)
            s = score(f, chans, perms)
            neg_rows.append({"seed": nseed, "z": s["z"], "p": s["p"]})
            print(f"    negative random feet seed={nseed}: S z {s['z']:+7.2f}  p {s['p']:.4f}")
        out["controls"]["negative_random"] = neg_rows
        negatives_ok = all(r["z"] < 3.0 for r in neg_rows)
        controls_ok = all(r["ok"] for r in plant_rows.values()) and negatives_ok
        power = curve["0.5"]["z"] >= 3.0
        v2_ok = all(v2_plant_ok.values()) and negatives_ok
        v2_power = curve["0.4"]["z"] >= 3.0
        print(f"  CONTROL GATE v1 (pre-registered): {'PASS' if controls_ok else 'FAIL'} | "
              f"power at eps=0.50: {'YES' if power else 'NO'}")
        print(f"  CONTROL GATE v2 (post-hoc gate repair, exploratory): "
              f"{'PASS' if v2_ok else 'FAIL'} | power at eps=0.40: "
              f"{'YES' if v2_power else 'NO'}")
        out["controls_ok_v1"] = bool(controls_ok)
        out["power_v1"] = bool(power)
        out["controls_ok_v2"] = bool(v2_ok)
        out["power_v2"] = bool(v2_power)

    res = score(foot, chans, perms)
    print("  MANUSCRIPT (same code, same null):")
    for chname in CHANNELS:
        r = res["channels"][chname]
        print(fmt_row(chname, r))
        out["channels"][chname] = r
    print(fmt_row("TOTAL S", res))
    out["total"] = res
    if controls:
        out["verdict_v1"] = conclusion(res, controls_ok, power)
        out["verdict_v2"] = conclusion(res, v2_ok, v2_power)
        out["verdict"] = out["verdict_v1"]
        print(f"  VERDICT v1 ({name}, pre-registered): {out['verdict_v1']}")
        print(f"  VERDICT v2 ({name}, post-hoc gate repair, exploratory): {out['verdict_v2']}")
    else:
        out["verdict"] = conclusion(res, True, False)
        out["verdict_note"] = "sensitivity dataset: no separate plant gate run"
        print(f"  VERDICT ({name}, sensitivity, no separate plant gate): {out['verdict']}")

    # Demonstration on words and positions: word-final -or vs -os by next word start.
    final = [rec for rec in records if rec["word_final"]]
    for foot_val, label in ((1, "-or"), (0, "-os")):
        sub = [rec for rec in final if rec["foot"] == foot_val]
        c = {}
        for rec in sub:
            c[rec["next_start"]] = c.get(rec["next_start"], 0) + 1
        top = sorted(c.items(), key=lambda t: -t[1])[:8]
        tot = sum(c.values())
        print(f"  next_start after word-final {label} (n={len(sub)} of {tot}): " +
              ", ".join(f"{k} {v} ({100*v/tot:.1f}%)" for k, v in top))
        out.setdefault("demo", {})[label] = {"n": len(sub), "top": top}
    for foot_val, label in ((0, "-os"), (1, "-or")):
        sub = [rec for rec in records if rec["foot"] == foot_val and not rec["word_final"]]
        c = {}
        for rec in sub:
            c[rec["after"]] = c.get(rec["after"], 0) + 1
        top = sorted(c.items(), key=lambda t: -t[1])[:8]
        tot = max(1, sum(c.values()))
        print(f"  in-word after {label} (n={len(sub)}): " +
              ", ".join(f"{k} {v} ({100*v/tot:.1f}%)" for k, v in top))
    # Descriptive breakdown by hand, before-unit and page (words and positions).
    for label, key in (("hand", "hand"), ("before", "before")):
        agg = {}
        for rec in records:
            k = rec[key]
            nr, ns = agg.get(k, (0, 0))
            agg[k] = (nr + rec["foot"], ns + 1 - rec["foot"])
        items = sorted(agg.items(), key=lambda t: -sum(t[1]))[:12]
        print(f"  s-share by {label} (top categories): " + "; ".join(
            f"{k} {ns}/{nr+ns}={100*ns/(nr+ns):.1f}%" for k, (nr, ns) in items))
        out.setdefault("demo", {})[f"s_share_by_{label}"] = {
            str(k): {"r": int(nr), "s": int(ns)} for k, (nr, ns) in items}
    pag = {}
    for rec in records:
        nr, ns = pag.get(rec["page"], (0, 0))
        pag[rec["page"]] = (nr + rec["foot"], ns + 1 - rec["foot"])
    big = [(k, nr, ns) for k, (nr, ns) in pag.items() if nr + ns >= 15]
    big.sort(key=lambda t: -(t[2] / (t[1] + t[2])))
    print("  page s-share extremes (pages with n>=15): low " + "; ".join(
        f"{k} {ns}/{nr+ns}={100*ns/(nr+ns):.1f}%" for k, nr, ns in big[-3:][::-1]) +
        " | high " + "; ".join(
        f"{k} {ns}/{nr+ns}={100*ns/(nr+ns):.1f}%" for k, nr, ns in big[:3]))
    out["demo"]["page_s_share_extremes"] = [
        {"page": k, "r": nr, "s": ns} for k, nr, ns in big[:3] + big[-3:][::-1]]
    return out


def main() -> None:
    here = Path(__file__).resolve().parent

    print("PREREGISTRATION (frozen before manuscript scoring): patka_r_s_foot_v1")
    print(f"  seed={SEED} draws={DRAWS} plant_eps={PLANT_EPS}")
    print("  channels:", ", ".join(f"{c} ({CHANNEL_DESC[c]})" for c in CHANNELS))
    print("  metric: S = sum of 5 mutual informations I(foot; context) in bits")
    print("  null: foot labels permuted among eligible occurrences; margins held")
    print("  gate: 4 positive plants eps=0.10 each z>=3 & planted channel top;")
    print("        3 random-foot negatives z<3; power if plant_after eps=0.50 z>=3")
    print("  verdict: control failed | yes (z>=3 & channel p<0.01) | no (z<3 & power) | weak")

    words = sources.words()
    print(sources.banner(words))
    print("sources.banner:", sources.banner(words)[:160])

    results = {}
    primary_words = sources.words(hands="123")
    primary_records = collect(primary_words)
    results["primary_REVA_hands123"] = analyse(
        primary_records, "primary_REVA_hands123", controls=True)

    all_records = collect(words)
    results["all_hands_REVA"] = analyse(all_records, "all_hands_REVA")

    for rd in ("zl", "it"):
        ww = sources.words(reading=rd, hands="123")
        recs = collect(ww)
        results[f"{rd}_hands123"] = analyse(recs, f"{rd}_hands123")

    # RS_HOOK sensitivity: drop occurrences whose foot flips between r and s.
    hooked = sources.words(alphabet=sources.RS_HOOK, hands="123")
    assert len(hooked) == len(primary_words)
    # index eligible occurrences by (word index, unit position)
    amb = set()
    for j, (w, hw) in enumerate(zip(primary_words, hooked)):
        readings = hw.readings()
        r = w.readings()[0]
        for i in range(len(r) - 1):
            if r[i] == "o" and r[i + 1] in ("r", "s"):
                feet = {rd[i + 1] for rd in readings
                        if len(rd) > i + 1 and rd[i] == "o" and rd[i + 1] in ("r", "s")}
                if len(feet) > 1:
                    amb.add((j, i))
    keep_keys = set()
    for widx, w in enumerate(primary_words):
        r = w.readings()[0]
        for i in range(len(r) - 1):
            if r[i] == "o" and r[i + 1] in ("r", "s") and (widx, i) not in amb:
                keep_keys.add((widx, i))
    # rebuild records with word index
    unamb_records = []
    firsts = [w.readings()[0] for w in primary_words]
    for widx, (w, r) in enumerate(zip(primary_words, firsts)):
        for i in range(len(r) - 1):
            if (widx, i) not in keep_keys:
                continue
            word_final = i + 1 == len(r) - 1
            ns = "NA"
            if word_final and widx + 1 < len(primary_words):
                nw = primary_words[widx + 1]
                nr = firsts[widx + 1]
                if (nw.page == w.page and nw.line == w.line
                        and nw.before in (" ", ",") and nr):
                    ns = nr[0]
            unamb_records.append({
                "foot": 1 if r[i + 1] == "r" else 0, "hand": str(w.hand),
                "page": str(w.page), "before": r[i - 1] if i > 0 else "START",
                "after": r[i + 2] if i + 2 < len(r) else "END",
                "next_start": ns, "word_final": word_final,
            })
    print(f"\nRS_HOOK ambiguity: {len(amb)} of {len(primary_records)} occurrences "
          f"have both r and s readings; {len(unamb_records)} unambiguous kept")
    results["rs_hook_unambiguous_REVA_hands123"] = analyse(
        unamb_records, "rs_hook_unambiguous_REVA_hands123")
    results["rs_hook_unambiguous_REVA_hands123"]["n_ambiguous_dropped"] = len(amb)

    out_path = here / "patka_rs_foot_results.json"
    out_path.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8")
    print(f"\nresults written to {out_path.name}")
    print("VERDICTS: " + ", ".join(f"{k}={v['verdict']}" for k, v in results.items()
                                   if isinstance(v, dict) and "verdict" in v))


if __name__ == "__main__":
    main()
