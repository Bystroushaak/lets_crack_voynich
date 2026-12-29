#!/usr/bin/env python3
"""
W6 red-team brick: independent recomputation of two newest claims (I679, I685)
from box.sources under REVA, ZL and IT, with planted and null controls.

Question: (1) Does the seam -y -> q- vanish across an inline drawing break as I679
claims, when recomputed independently from box.sources? (2) Is the loss of words
ending in a run of e at the line end (I685) reproduced against a same-page
same-length deal null, and is it sensitive to the reading?

Measures:
  (1) Seam: for consecutive word pairs inside a line vs across a drawing break
      (next.before == "/"): contrast P(next starts q | prev ends y) -
      P(next starts q | prev not y) in percentage points, and indicator MI in bits;
      permutation of the y-label within the page (2000 draws).
  (2) Run of e (regex e+(dy|y)$): share among last words of lines inside paragraphs
      vs the same-length interior words of the same page (400 deals), z.

Nulls: within-page label permutation (1); same-page same-length deal (2).
Controls: planted seam inside a line detected and a seam-free plant not flagged (1);
negative control line ends drawn from the interior pool gives z near 0 and a planted
loss of half the run-of-e words gives a more negative z (2).

Prediction (written before the manuscript numbers):
  (1) B inside effect > +15 pp, p < 0.01; B across drawing effect < +8 pp, p > 0.05;
      A inside effect > +2 pp, p < 0.05; A across |effect| < 5 pp, p > 0.05.
  (2) B line end share about half of the same-length expectation, z < -5; negative
      control |z| < 3 on average; positive plant z < -8.

Run from the repo root:
  PYTHONPATH=scripts .venv/bin/python data/results/2026-12-27_w6_redteam_stops/w6_redteam_stops.py
"""
from __future__ import annotations

import math
import random
import re
import statistics
from collections import defaultdict

from box import sources

RUN_E = re.compile(r"e+(dy|y)$")
READINGS = ("remotefox", "zl", "it")
PERM_DRAWS = 2000
DEAL_DRAWS = 400
SEED = 20261227


# ---------------------------------------------------------------- seam measure
def table(pairs):
    """pairs: list of (prev_ends_y, next_starts_q). Returns 2x2 counts."""
    a = b = c = d = 0
    for y, q in pairs:
        if y and q:
            a += 1
        elif y and not q:
            b += 1
        elif not y and q:
            c += 1
        else:
            d += 1
    return a, b, c, d


def seam_stats(pairs):
    a, b, c, d = table(pairs)
    n = a + b + c + d
    if n == 0:
        return {"n": 0, "pp": float("nan"), "mi": float("nan")}
    p_y = (a + b) / n
    p_q = (a + c) / n
    p1 = a / (a + b) if (a + b) else float("nan")
    p0 = c / (c + d) if (c + d) else float("nan")
    pp = 100.0 * (p1 - p0)
    mi = 0.0
    for x, y, px, py in ((a, 1, p_y, p_q), (b, 1, p_y, 1 - p_q),
                         (c, 0, 1 - p_y, p_q), (d, 0, 1 - p_y, 1 - p_q)):
        if x:
            p = x / n
            if px > 0 and py > 0:
                mi += p * math.log2(p / (px * py))
    return {"n": n, "a": a, "b": b, "c": c, "d": d, "p_y": p_y, "p_q": p_q,
            "p_q_given_y": p1, "p_q_given_noty": p0, "pp": pp, "mi": mi}


def perm_seam(pairs, draws=PERM_DRAWS, seed=SEED):
    """pairs: list of (prev_ends_y, next_starts_q, page). Within-page label permutation."""
    triples = [(bool(y), bool(q), pg) for y, q, pg in pairs]
    obs = seam_stats([(y, q) for y, q, _ in triples])
    by_page = defaultdict(list)
    for i, (_, _, pg) in enumerate(triples):
        by_page[pg].append(i)
    rng = random.Random(seed)
    ys = [t[0] for t in triples]
    qs = [t[1] for t in triples]
    null_pp = []
    for _ in range(draws):
        perm = list(ys)
        for idxs in by_page.values():
            if len(idxs) > 1:
                vals = [perm[i] for i in idxs]
                rng.shuffle(vals)
                for i, v in zip(idxs, vals):
                    perm[i] = v
        st = seam_stats([(perm[i], qs[i]) for i in range(len(triples))])
        null_pp.append(st["pp"])
    mean = statistics.fmean(null_pp)
    sd = statistics.pstdev(null_pp) if len(null_pp) > 1 else 0.0
    ge = sum(1 for v in null_pp if v >= obs["pp"] - 1e-12)
    obs["null_mean"] = mean
    obs["null_sd"] = sd
    obs["z"] = (obs["pp"] - mean) / sd if sd > 0 else float("nan")
    obs["p_pos"] = (1 + ge) / (draws + 1)
    return obs


# ------------------------------------------------------------ run-of-e measure
def has_run(written: str) -> bool:
    return bool(RUN_E.search(written))


def collect_reading(reading: str):
    """Collect seam pairs and line-end/interior words for one reading."""
    seam = {"A": {"inside": [], "across": []}, "B": {"inside": [], "across": []}}
    ends = {"A": [], "B": []}          # (page, length, has_run, word)
    pools = {"A": defaultdict(list), "B": defaultdict(list)}  # (page,len) -> [run flags]
    words_seen = 0
    breaks = {"A": 0, "B": 0}
    for p in sources.pages(reading=reading):
        name = getattr(p, "name", "")
        lang = getattr(p, "language", None)
        if name == "f57v" or lang not in ("A", "B"):
            continue
        paras = p.paragraphs() if callable(p.paragraphs) else p.paragraphs
        for para in paras:
            plines = []
            for ln in para:
                ws = [w for w in ln if not w.uncertain and w.written]
                if ws:
                    plines.append(ws)
                    words_seen += len(ws)
            for li, ws in enumerate(plines):
                last_in_para = (li == len(plines) - 1)
                for i in range(1, len(ws)):
                    prev, cur = ws[i - 1], ws[i]
                    b = cur.before
                    rec = (prev.written.endswith("y"), cur.written.startswith("q"), name)
                    if b == "/":
                        seam[lang]["across"].append(rec)
                        breaks[lang] += 1
                    elif b in (" ", ","):
                        seam[lang]["inside"].append(rec)
                # interior pool: neither first nor last of a line with >= 4 words
                if len(ws) >= 4:
                    for w in ws[1:-1]:
                        pools[lang][(name, len(w.written))].append(has_run(w.written))
                    if not last_in_para:
                        lw = ws[-1]
                        ends[lang].append((name, len(lw.written), has_run(lw.written), lw.written))
    return {"seam": seam, "ends": ends, "pools": pools, "words": words_seen, "breaks": breaks}


def deal_z(ends, pools, draws=DEAL_DRAWS, seed=SEED):
    """Observed share at line ends vs same-page same-length interior deal."""
    usable = [(pg, L, r) for pg, L, r, _ in ends if pools.get((pg, L))]
    excluded = len(ends) - len(usable)
    if not usable:
        return None
    obs = statistics.fmean(1.0 if r else 0.0 for _, _, r in usable) * 100.0
    rng = random.Random(seed)
    shares = []
    for _ in range(draws):
        tot = 0
        for pg, L, _ in usable:
            pool = pools[(pg, L)]
            tot += 1 if pool[rng.randrange(len(pool))] else 0
        shares.append(100.0 * tot / len(usable))
    mean = statistics.fmean(shares)
    sd = statistics.pstdev(shares)
    z = (obs - mean) / sd if sd > 0 else float("nan")
    return {"n": len(usable), "excluded": excluded, "obs": obs, "exp": mean,
            "sd": sd, "z": z}


def deal_control(ends, pools, mode: str, seed: int):
    """mode 'null': replace every line end by a same-pool draw; 'plant': replace half
    of the line-end words that have a run of e by a same-pool word without one."""
    rng = random.Random(seed)
    new_ends = []
    changed = 0
    for pg, L, r, w in ends:
        pool = pools.get((pg, L))
        item = (pg, L, r, w)
        if pool:
            if mode == "null":
                item = (pg, L, bool(pool[rng.randrange(len(pool))]), w)
            elif mode == "plant" and r and rng.random() < 0.5:
                nonrun = [i for i, f in enumerate(pool) if not f]
                if nonrun:
                    i = nonrun[rng.randrange(len(nonrun))]
                    item = (pg, L, bool(pool[i]), w)
                    changed += 1
        new_ends.append(item)
    return new_ends, changed


# ----------------------------------------------------------------- seam plants
def seam_plant(n, p_y, p_q_y, p_q_n, seed, pages=200):
    rng = random.Random(seed)
    pairs = []
    for i in range(n):
        y = rng.random() < p_y
        p_q = p_q_y if y else p_q_n
        q = rng.random() < p_q
        pairs.append((y, q, f"p{i % pages}"))
    return pairs


def main() -> None:
    print("=== W6 red-team: independent recomputation of I679 (seam across drawing) and I685 (run of e at line end) ===")
    print("sources:", sources.banner(sources.pages()))
    print(f"pre-registered: PERM_DRAWS={PERM_DRAWS} DEAL_DRAWS={DEAL_DRAWS} SEED={SEED}")
    print("prediction seam: B inside > +15 pp p<0.01; B across < +8 pp p>0.05; A inside > +2 pp p<0.05; A across |pp|<5 p>0.05")
    print("prediction run-e: B line end about half of same-length expectation, z < -5; null control |z|<3; plant z < -8")
    print("run-of-e regex:", RUN_E.pattern)

    # ---------------- controls, before manuscript numbers
    print("\n=== CONTROLS (before manuscript numbers) ===")
    pos = perm_seam(seam_plant(4000, 0.25, 0.33, 0.06, seed=11))
    print(f"seam plant INSIDE (seam 0.33 vs 0.06): n={pos['n']} pp={pos['pp']:+.1f} z={pos['z']:+.1f} p_pos={pos['p_pos']:.4f} MI={pos['mi']:.4f} -> "
          f"{'PASS (detected)' if pos['pp'] > 15 and pos['p_pos'] < 0.01 else 'FAIL'}")
    flagged = 0
    pp_null = []
    for k in range(20):
        st = perm_seam(seam_plant(4000, 0.25, 0.13, 0.13, seed=100 + k), draws=500)
        pp_null.append(st["pp"])
        flagged += int(st["p_pos"] < 0.05)
    print(f"seam null plant INSIDE (no seam, 20 draws x 500 perm): mean pp={statistics.fmean(pp_null):+.2f} sd={statistics.pstdev(pp_null):.2f} flagged p<0.05: {flagged}/20 -> "
          f"{'PASS' if flagged <= 3 else 'FAIL'}")
    ac = perm_seam(seam_plant(4000, 0.25, 0.10, 0.10, seed=77), draws=500)
    print(f"seam null plant ACROSS (no seam): n={ac['n']} pp={ac['pp']:+.1f} p_pos={ac['p_pos']:.3f} -> {'PASS (not flagged)' if ac['p_pos'] >= 0.05 else 'FAIL'}")

    # ---------------- manuscript
    all_data = {}
    for reading in READINGS:
        d = collect_reading(reading)
        all_data[reading] = d
        print(f"\n=== READ: {reading} (words={d['words']}, breaks A={d['breaks']['A']} B={d['breaks']['B']}) ===")
        for lang in ("B", "A"):
            for stratum in ("inside", "across"):
                pairs = d["seam"][lang][stratum]
                st = perm_seam(pairs)
                print(f"  seam {lang} {stratum:6}: n={st['n']:5d} P(q|y)={(100*st.get('p_q_given_y', float('nan')) if st['n'] else float('nan')):5.1f}% "
                      f"P(q|not y)={(100*st.get('p_q_given_noty', float('nan')) if st['n'] else float('nan')):5.1f}% "
                      f"pp={st['pp']:+6.1f} MI={st['mi']:.4f} bits null_sd={st['null_sd']:.2f} z={st['z']:+5.1f} p_pos={st['p_pos']:.4f}")
            end = deal_z(d["ends"][lang], d["pools"][lang])
            if end:
                print(f"  run-e {lang}: line ends n={end['n']} (excluded {end['excluded']}) obs={end['obs']:.1f}% "
                      f"expected same-page same-length={end['exp']:.1f} +- {end['sd']:.1f} z={end['z']:+.1f}")
                # controls on the real shape
                null_zs = []
                for k in range(50):
                    ne, _ = deal_control(d["ends"][lang], d["pools"][lang], "null", seed=500 + k)
                    zz = deal_z(ne, d["pools"][lang], draws=100, seed=800 + k)
                    if zz:
                        null_zs.append(zz["z"])
                mean_null = statistics.fmean(null_zs)
                over3 = sum(1 for z in null_zs if abs(z) > 3.0)
                print(f"    null control (line ends drawn from same pool, 50 draws): mean z={mean_null:+.2f}, "
                      f"|z|>3: {over3}/50 -> {'PASS' if abs(mean_null) < 1.0 and over3 <= 5 else 'FAIL'}")
                if end["n"] >= 300:
                    plant, changed = deal_control(d["ends"][lang], d["pools"][lang], "plant", seed=999)
                    pz = deal_z(plant, d["pools"][lang], draws=DEAL_DRAWS, seed=SEED)
                    print(f"    positive plant (half run-of-e line ends replaced, changed={changed}): z={pz['z']:+.1f} "
                          f"vs real z={end['z']:+.1f} -> {'PASS (more negative)' if pz['z'] < end['z'] - 1.0 and pz['z'] < -8 else 'FAIL'}")

    # ---------------- rs_hook invariant check
    a = [(w.written, w.before) for p in sources.pages(reading="zl", alphabet=sources.RS_HOOK) for para in (p.paragraphs() if callable(p.paragraphs) else p.paragraphs) for ln in para for w in ln if not w.uncertain and w.written]
    b = [(w.written, w.before) for p in sources.pages(reading="zl") for para in (p.paragraphs() if callable(p.paragraphs) else p.paragraphs) for ln in para for w in ln if not w.uncertain and w.written]
    print(f"\nrs_hook sensitivity: (written,before) sequence identical under RS_HOOK: {a == b} (n={len(a)}); "
          f"measure uses fixed EVA signs y, q, e, d, so rs_hook cannot change it.")

    # ---------------- verdicts against the pre-registered predictions
    print("\n=== VERDICT AGAINST PRE-REGISTERED PREDICTIONS ===")
    for reading in READINGS:
        d = all_data[reading]
        b_in = perm_seam(d["seam"]["B"]["inside"])
        b_ac = perm_seam(d["seam"]["B"]["across"])
        a_in = perm_seam(d["seam"]["A"]["inside"])
        a_ac = perm_seam(d["seam"]["A"]["across"])
        ok1 = (b_in["pp"] > 15 and b_in["p_pos"] < 0.01 and b_ac["pp"] < 8 and b_ac["p_pos"] > 0.05)
        ok2 = (a_in["pp"] > 2 and a_in["p_pos"] < 0.05 and abs(a_ac["pp"]) < 5 and a_ac["p_pos"] > 0.05)
        be = deal_z(d["ends"]["B"], d["pools"]["B"])
        ok3 = be is not None and be["z"] < -5 and be["obs"] < 0.75 * be["exp"]
        print(f"{reading:9}: seam B inside {b_in['pp']:+.1f} pp (p={b_in['p_pos']:.4f}) across {b_ac['pp']:+.1f} pp (p={b_ac['p_pos']:.3f}) -> {'HOLDS' if ok1 else 'DEVIATES'}; "
              f"A inside {a_in['pp']:+.1f} pp (p={a_in['p_pos']:.4f}) across {a_ac['pp']:+.1f} pp (p={a_ac['p_pos']:.3f}) -> {'HOLDS' if ok2 else 'DEVIATES'}; "
              f"run-e B obs {be['obs']:.1f}% vs {be['exp']:.1f}% z={be['z']:+.1f} -> {'HOLDS' if ok3 else 'DEVIATES'}")


if __name__ == "__main__":
    main()
