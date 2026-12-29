"""
T144 first geometry without language: frame and seam of the f57v mark groups under a turn of ring 3 against ring 1.

Question: is there a turn of ring 3 against ring 1 (68 places of the row, 5.294 deg each) at which the mark groups of
rings 1 and 3 explain the seam rule of the text better than the drawn wheel and better than a wheel whose items are
dealt, and does the frame rule fit more groups there?

Operational reading of TODO T144 (which names no code): a mark group is a maximal run of `kind == "mark"` items on
ring 1 or ring 3 (`box.sources.wheel.items`, canonical reading). A thread through the middle of the last mark of the
group (geometry_vm default point 0.5) is placed on the turned wheel; the group's partner is the item of the OTHER
ring crossed by that thread. The seam rule is I90's (`box.language.seam_table.fit`, canonical wheel alphabet,
hands 1 to 3, >0.5 = the word after has the start the text writes most often after the end of the last mark).
The frame rule is I68's (`f57v_rewrite_rule.frame`): the word begins with the first mark and ends with the last two
marks in order or reversed (groups of 2+ marks). Every turn k in 0..67 is scanned (68 turns x 20 groups = 1360
aligned pairs), so the statistic is the maximum over the 68 turns and the null applies the same scan to every draw.

Metric: hits(k) = number of the 20 groups whose partner under turn k is a word and whose seam fit >= 0.5 (fixed
denominator 20; non-word partners, gaps and unjudged pairs are misses). Secondary: mean fit over judged pairs,
frame hits, drawn turn k = 0, hits by row quadrant, sum of hits over the 68 turns.
Null: N_words = word texts dealt among word slots within each ring (marks stay; 20 groups always); N_all = all item
texts dealt among all slots within each ring (kind moves with the text; group count varies, so its normalised
hit rate over all turn-group pairs is compared). 5,000 draws each, seeds 20261227 and 20261228. p = (1 + count of
null draws >= observed) / (draws + 1). Because both sides take the maximum over 68 turns, the p-value includes the
multiple comparison over turns.
Control (plant, run BEFORE the manuscript): at a planted turn k* the non-gap partner slots of the groups receive
word texts of the wheel that fit the group's last mark (seam fit >= 0.5); the scan must name k* as the unique best
turn and its hits must exceed the 95th percentile of the N_words null maxima. Planted turns: 5, 17, 29, 34, 51.
Verdict rule (written before the manuscript was scanned): YES if the best turn or the drawn turn has p <= 0.05
against the null (max over turns, both nulls for the best turn), NO if the plant gate passes and no p <= 0.05,
CONTROL FAILED if the plant gate fails.

Run from data/:
cd data && PYTHONPATH=../scripts uv run --project .. python results/2026-12-27_t144_seam_turn/t144_seam_turn.py
(imports only box.sources, box.language.seam_table and box.wheel.cut; needs numpy and scipy)
"""
from __future__ import annotations

import math
import random
import statistics
import time
from collections import Counter

from box import sources
from box.language import seam_table
from box.sources.alphabet import Alphabet
from box.wheel import cut

DRAWS = 5000
SEED_WORDS = 20261227
SEED_ALL = 20261228
PLANT_TURNS = (5, 17, 29, 34, 51)
ROW_ZERO = 308.55  # start of ring 2, degrees
TURNS = 68


def quad_of(angle: float) -> int:
    return int(((angle - ROW_ZERO) % 360.0) // 90.0)


def main() -> None:
    t0 = time.time()
    reader = seam_table.Reader(Alphabet())
    text = sources.pages(hands="123")
    lines = seam_table.text_lines(text)
    st = seam_table.Text(lines, reader)
    starts = st.starts()
    print(sources.banner(text))
    print(f"alphabet: {Alphabet().profile()}")
    print(f"seam table: {st.pairs:.0f} word pairs, {sum(len(l) for l in lines)} words, hands 1-3, canonical reading")
    print(f"fit rule: seam_table.fit (I90) >= 0.5; frame rule: starts with first mark and ends with last two marks, order or reversed (I68)")
    print()

    its = {r: list(sources.wheel.items(r)) for r in (1, 3, 4)}
    pool_w = sorted({it.text for r in (1, 3, 4) for it in its[r] if it.kind == "word"})
    pool_m = sorted({it.text for r in (1, 3) for it in its[r] if it.kind == "mark"})
    fit_cache: dict[tuple[str, str], float | None] = {}

    def fit(mark: str, word: str) -> float | None:
        key = (mark, word)
        if key not in fit_cache:
            fit_cache[key] = seam_table.fit(starts, reader, mark, word)[0]
        return fit_cache[key]

    for m in pool_m:
        for wd in pool_w:
            fit(m, wd)

    def groups_of(ring_texts):
        out = []
        for r in (1, 3):
            n = len(its[r])
            flags = [ring_texts[r][s][1] == "mark" for s in range(n)]
            if all(flags) or not any(flags):
                continue
            b = flags.index(False)
            idx = [(b + j) % n for j in range(n)]
            run = []
            for pos, s in enumerate(idx):
                if flags[s]:
                    run.append(s)
                    nxt = idx[(pos + 1) % n]
                    if not flags[nxt]:
                        marks = [ring_texts[r][j][0] for j in run]
                        out.append({"ring": r, "slots": list(run), "marks": marks, "last_slot": s,
                                    "last_mark": marks[-1], "after_slot": nxt})
                        run = []
        return out

    real = {r: {it.place: (it.text, it.kind) for it in its[r]} for r in (1, 3)}
    groups_real = groups_of(real)
    print(f"drawn wheel groups: {len(groups_real)} ({sum(1 for g in groups_real if g['ring'] == 1)} on ring 1, "
          f"{sum(1 for g in groups_real if g['ring'] == 3)} on ring 3)")
    for g in groups_real:
        print(f"  ring {g['ring']}: {' '.join(g['marks'])}  (last mark {g['last_mark']!r}, last slot {g['last_slot']}, "
              f"middle {its[g['ring']][g['last_slot']].middle:.1f} deg)")

    # same-ring I90 check under the canonical grouping (context, not the turn test)
    same_fit = same_judged = same_frame = 0
    for g in groups_real:
        sc = fit(g["last_mark"], real[g["ring"]][g["after_slot"]][0])
        if sc is not None:
            same_judged += 1
            same_fit += sc >= 0.5
        marks, word = g["marks"], real[g["ring"]][g["after_slot"]][0]
        if len(marks) >= 2 and word.startswith(marks[0]) and (word.endswith("".join(marks[-2:])) or word.endswith("".join(marks[-2:][::-1]))):
            same_frame += 1
    print(f"drawn same-ring check: seam fit >= 0.5 in {same_fit}/{same_judged} judged groups (I90 legacy grouping: 12/14); "
          f"frame fits {same_frame}/{len(groups_real)} groups (the two known: o d + okeeod, l o + lkeeol)")
    print()

    print("PREDICTION AND VERDICT RULE (written before the manuscript turn scan)")
    print("  If some turn of ring 3 against ring 1 unites the mark groups with the seam, hits(k) at that turn should")
    print("  stand above the maximum over the 68 turns of a wheel with the same items dealt (N_words, N_all), and a")
    print("  mechanically planted alignment must come back at its planted turn (plant gate).")
    print("  Rule: YES if best turn or drawn turn k=0 has p <= 0.05 vs the null; NO if the plant gate passes and no")
    print("  turn reaches p <= 0.05; CONTROL FAILED if the plant gate fails.")
    print()

    # geometry: partner slot for each (group ring, last-mark slot, turn)
    mid = {r: [it.middle for it in its[r]] for r in (1, 3)}
    partner: dict[tuple[int, int], list[int | None]] = {}
    for r in (1, 3):
        pring = 1 if r == 3 else 3
        for slot in range(len(its[r])):
            a = mid[r][slot]
            row = []
            for k in range(TURNS):
                t = k * 360.0 / TURNS
                ang = (a + t) if r == 3 else (a - t)
                c = cut.cross(pring, ang % 360.0, cut.SIGN)[0]
                row.append(c.item.place if c.item is not None else None)
            partner[(r, slot)] = row
    assert all(len(partner[(r, s)]) == TURNS for r in (1, 3) for s in range(len(its[r])))

    def frame_of(marks, word):
        if len(marks) < 2 or not word.startswith(marks[0]):
            return False
        last2 = "".join(marks[-2:])
        return word.endswith(last2) or word.endswith(last2[::-1])

    def score_turn(groups, ring_texts, k):
        hits = valid = fhits = 0
        scores = []
        pairs = []
        qhits = [0, 0, 0, 0]
        for g in groups:
            r = g["ring"]
            pring = 1 if r == 3 else 3
            pslot = partner[(r, g["last_slot"])][k]
            t = k * 360.0 / TURNS
            world = (mid[r][g["last_slot"]] + t) % 360.0 if r == 3 else mid[r][g["last_slot"]]
            if pslot is None:
                continue
            word, kind = ring_texts[pring][pslot]
            if kind != "word":
                continue
            sc = fit_cache[(g["last_mark"], word)]
            if sc is None:
                continue
            valid += 1
            scores.append(sc)
            if sc >= 0.5:
                hits += 1
                qhits[quad_of(world)] += 1
            if frame_of(g["marks"], word):
                fhits += 1
            pairs.append((r, " ".join(g["marks"]), word, round(sc, 2), quad_of(world)))
        mean = sum(scores) / len(scores) if scores else float("nan")
        return {"k": k, "hits": hits, "valid": valid, "frame": fhits, "mean": mean, "pairs": pairs, "qhits": qhits}

    def scan(ring_texts):
        groups = groups_of(ring_texts)
        rows = [score_turn(groups, ring_texts, k) for k in range(TURNS)]
        return groups, rows

    def shuffle_words(rng):
        out = {}
        for r in (1, 3):
            d = {it.place: (it.text, it.kind) for it in its[r]}
            wslots = [it.place for it in its[r] if it.kind == "word"]
            wt = [it.text for it in its[r] if it.kind == "word"]
            rng.shuffle(wt)
            for s, tx in zip(wslots, wt):
                d[s] = (tx, "word")
            out[r] = d
        return out

    def shuffle_all(rng):
        out = {}
        for r in (1, 3):
            pairs = [(it.text, it.kind) for it in its[r]]
            rng.shuffle(pairs)
            out[r] = {it.place: pairs[j] for j, it in enumerate(its[r])}
        return out

    def null_stats(fn, draws, seed):
        rng = random.Random(seed)
        max_hits, k0_hits, max_mean, sums, ngrp, qmax = [], [], [], [], [], [[], [], [], []]
        for _ in range(draws):
            rt = fn(rng)
            groups, rows = scan(rt)
            ngrp.append(len(groups))
            max_hits.append(max(r["hits"] for r in rows))
            k0_hits.append(rows[0]["hits"])
            max_mean.append(max(r["mean"] for r in rows if r["valid"] > 0))
            sums.append(sum(r["hits"] for r in rows))
            for q in range(4):
                qmax[q].append(max(r["qhits"][q] for r in rows))
        return {"max_hits": max_hits, "k0_hits": k0_hits, "max_mean": max_mean, "sums": sums,
                "ngrp": ngrp, "qmax": qmax}

    def pval(null_list, obs):
        return (1 + sum(1 for x in null_list if x >= obs)) / (len(null_list) + 1)

    # ---- controls first: nulls (needed for the plant gate) ----
    t1 = time.time()
    null_w = null_stats(shuffle_words, DRAWS, SEED_WORDS)
    null_a = null_stats(shuffle_all, DRAWS, SEED_ALL)
    print(f"nulls done ({DRAWS} draws each):")
    print(f"  N_words: 20 groups always; max hits mean {statistics.mean(null_w['max_hits']):.2f} sd "
          f"{statistics.stdev(null_w['max_hits']):.2f}, 95th pct {sorted(null_w['max_hits'])[int(0.95 * DRAWS) - 1]}, "
          f"max {max(null_w['max_hits'])}")
    print(f"  N_all: groups mean {statistics.mean(null_a['ngrp']):.1f} (range {min(null_a['ngrp'])}-{max(null_a['ngrp'])}); "
          f"max hits mean {statistics.mean(null_a['max_hits']):.2f} sd {statistics.stdev(null_a['max_hits']):.2f}, "
          f"95th pct {sorted(null_a['max_hits'])[int(0.95 * DRAWS) - 1]}, max {max(null_a['max_hits'])}; "
          f"normalised hit rate mean {statistics.mean(s / (TURNS * n) for s, n in zip(null_a['sums'], null_a['ngrp'])):.4f}")
    print()

    # ---- plant control ----
    print("PLANT CONTROL (mechanical alignment at a planted turn k*; must pass before the manuscript verdict)")

    def plant(kstar):
        d = {r: {it.place: (it.text, it.kind) for it in its[r]} for r in (1, 3)}
        planted = gaps = 0
        for g in groups_real:
            pring = 1 if g["ring"] == 3 else 3
            pslot = partner[(g["ring"], g["last_slot"])][kstar]
            if pslot is None:
                gaps += 1
                continue
            cands = [wd for wd in pool_w if (fit_cache[(g["last_mark"], wd)] or 0.0) >= 0.5]
            if cands:
                d[pring][pslot] = (cands[0], "word")
                planted += 1
        _, rows = scan(d)
        best = max(rows, key=lambda r: (r["hits"], r["mean"]))
        at = rows[kstar]
        ties = sum(1 for r in rows if r["hits"] == best["hits"])
        return planted, gaps, at, best, ties

    plant_pass = 0
    q95_w = sorted(null_w["max_hits"])[int(0.95 * DRAWS) - 1]
    for kstar in PLANT_TURNS:
        planted, gaps, at, best, ties = plant(kstar)
        pv = pval(null_w["max_hits"], at["hits"])
        ok = (best["k"] == kstar and ties == 1 and at["hits"] > q95_w and pv <= 0.05)
        plant_pass += ok
        print(f"  k*={kstar:2d}: planted {planted} slots, gaps {gaps}; at k*: hits {at['hits']}, valid {at['valid']}, "
              f"mean {at['mean']:.2f}; best turn k={best['k']} (hits {best['hits']}, turns tied {ties}); "
              f"p vs N_words max = {pv:.4f}; {'PASS' if ok else 'FAIL'}")
    print(f"  plant gate: {plant_pass}/{len(PLANT_TURNS)} planted turns passed (needs all; hits > 95th pct {q95_w} and p <= 0.05)")
    print()
    if plant_pass < len(PLANT_TURNS):
        print("VERDICT: CONTROL FAILED - the scan did not recover the planted turn; manuscript numbers are not a verdict.")
        return

    # ---- manuscript ----
    groups, rows = scan(real)
    best = max(rows, key=lambda r: (r["hits"], r["mean"]))
    obs_max = best["hits"]
    obs_k0 = rows[0]["hits"]
    obs_mean = max(r["mean"] for r in rows if r["valid"] > 0)
    obs_sum = sum(r["hits"] for r in rows)
    print("MANUSCRIPT (68 turns of ring 3 against ring 1, 20 groups, 1360 aligned pairs)")
    top = sorted(rows, key=lambda r: (-r["hits"], -r["mean"]))[:10]
    print("  top turns: k | hits | valid | mean fit | frame")
    for r in top:
        print(f"    {r['k']:2d} | {r['hits']:2d} | {r['valid']:2d} | {r['mean']:.3f} | {r['frame']}")
    print(f"  drawn turn k=0: hits {obs_k0}, valid {rows[0]['valid']}, mean {rows[0]['mean']:.3f}, frame {rows[0]['frame']}")
    print(f"  spread over turns: hits mean {statistics.mean(r['hits'] for r in rows):.2f}, "
          f"valid mean {statistics.mean(r['valid'] for r in rows):.2f}, frame max {max(r['frame'] for r in rows)}, "
          f"frame sum {sum(r['frame'] for r in rows)} / {TURNS * len(groups)} pairs")
    print(f"  best turn k={best['k']} pairs (ring, marks, partner word, fit, quadrant):")
    for p in sorted(best["pairs"], key=lambda x: -x[3]):
        print(f"    ring {p[0]} | {' '.join(p[1].split())} -> {p[2]} | fit {p[3]:.2f} | quadrant {p[4]}")
    print(f"  drawn k=0 pairs:")
    for p in sorted(rows[0]["pairs"], key=lambda x: -x[3]):
        print(f"    ring {p[0]} | {' '.join(p[1].split())} -> {p[2]} | fit {p[3]:.2f} | quadrant {p[4]}")
    print()
    print("COMPARISON WITH NULLS (p includes the maximum over 68 turns)")
    p_max_w = pval(null_w["max_hits"], obs_max)
    p_max_a = pval(null_a["max_hits"], obs_max)
    p_k0_w = pval(null_w["k0_hits"], obs_k0)
    p_k0_a = pval(null_a["k0_hits"], obs_k0)
    p_mean_w = pval(null_w["max_mean"], obs_mean)
    p_mean_a = pval(null_a["max_mean"], obs_mean)
    p_sum_w = pval(null_w["sums"], obs_sum)
    obs_rate = obs_sum / (TURNS * len(groups))
    a_rates = [s / (TURNS * n) for s, n in zip(null_a["sums"], null_a["ngrp"])]
    p_rate_a = pval(a_rates, obs_rate)
    print(f"  best turn hits: observed {obs_max} at k={best['k']} | N_words null mean {statistics.mean(null_w['max_hits']):.2f} "
          f"p={p_max_w:.4f} | N_all null mean {statistics.mean(null_a['max_hits']):.2f} p={p_max_a:.4f}")
    print(f"  drawn k=0 hits: observed {obs_k0} | N_words null mean {statistics.mean(null_w['k0_hits']):.2f} p={p_k0_w:.4f} | "
          f"N_all null mean {statistics.mean(null_a['k0_hits']):.2f} p={p_k0_a:.4f}")
    print(f"  max mean fit: observed {obs_mean:.3f} | N_words null mean {statistics.mean(null_w['max_mean']):.3f} p={p_mean_w:.4f} | "
          f"N_all null mean {statistics.mean(null_a['max_mean']):.3f} p={p_mean_a:.4f}")
    print(f"  sum of hits over 68 turns: observed {obs_sum} (rate {obs_rate:.4f}) | N_words null mean {statistics.mean(null_w['sums']):.1f} "
          f"p={p_sum_w:.4f} | N_all normalised mean {statistics.mean(a_rates):.4f} p={p_rate_a:.4f}")
    print()
    print("SECONDARY (quadrant counts; 4 quadrants x 68 turns, exploratory)")
    for q in range(4):
        obs_q = max(r["qhits"][q] for r in rows)
        pw = pval(null_w["qmax"][q], obs_q)
        pa = pval(null_a["qmax"][q], obs_q)
        print(f"  quadrant {q}: observed max {obs_q} | N_words null mean {statistics.mean(null_w['qmax'][q]):.2f} p={pw:.4f} | "
              f"N_all null mean {statistics.mean(null_a['qmax'][q]):.2f} p={pa:.4f}")
    print()
    sig = min(p_max_w, p_max_a, p_k0_w, p_k0_a) <= 0.05
    verdict = "YES (some turn or the drawn turn beats the null)" if sig else "NO"
    print(f"VERDICT: {verdict}")


if __name__ == "__main__":
    main()
