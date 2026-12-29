"""
T144 challenger: legacy wheel grouping (22 groups), rs_hook readings and IT transcription.

Question: does the T144 verdict of W4.MACHINE.01 (no turn of ring 3 against ring 1 unites the mark groups
of rings 1 and 3 with the seam better than a dealt wheel: best turn k=22, 7/20 hits, p=0.609 / 0.270) change
when the same turn scan is run (a) with the legacy wheel grouping of seam_table.ring_items / seam_table.groups
(22 groups: 13 on ring 1, 9 on ring 3; raw f57v_prstence.tsv texts), (b) under the rs_hook alphabet (bare r/s
read as either), or (c) with Takahashi's IT transcription instead of REVA?

Operationalization (kept as close to W4.MACHINE.01 as possible so that only the named variable changes):
- A mark group is a maximal circular run of marks. Canonical variants use box.sources.wheel.items(r) and the
  kind 'mark' (20 groups: 11 + 9), exactly as W4.MACHINE.01. The legacy variant uses seam_table.ring_items()
  raw items of rings 1 and 3 and the classification of seam_table.groups (one glyph or in f57v_reading.RED;
  22 groups: 13 + 9), with their own legacy texts and angular spans (start/end, circular middle).
- Turn k in 0..67 turns ring 3 by +k/68 of the circle against ring 1. For a group, the thread goes through the
  middle of its last mark. The partner is the item on the other ring under that thread. As in W4.MACHINE.01,
  a thread only has a partner where box.wheel.cut.cross(ring, angle, cut.SIGN) reports a sign under the line;
  in the legacy variant the crossed item is then the legacy item whose angular span holds the ray (legacy
  items may split a canonical merged word: sal+y vs saly, dy+das vs dydas, s+aiin vs saiin).
- Seam-explained = partner is a word and seam_table.fit(starts, reader, last_mark, partner_word) >= 0.5
  (I90 rule, FLOOR_I90=5, same code; canonical reader. Starts/reader come from the variant's text/alphabet:
  legacy and canon variants: REVA pages(hands='123') with CANON; rs_hook: REVA with Alphabet(rs_hook=True);
  it: pages(reading='it', hands='123') with CANON).
- Frame-explained = partner starts with the first mark and ends with the last two marks in order or reversed
  (I68 rule lifted to wheel signs, runs of 2+ marks only).
- Scan size: 68 turns x 22 groups = 1496 aligned pairs (legacy), 68 x 20 = 1360 (canonical variants).

Metric: hits(k) = number of groups whose partner under turn k is a word with seam fit >= 0.5; maximum over
the 68 turns, drawn turn k=0, max mean fit, sum of hits over turns (normalised rate when the number of groups
varies), frame hits, quadrant counts. Primary decision statistics are the same as W4.MACHINE.01: best-turn
hits and drawn-turn hits against the same two nulls; p includes the maximum over 68 turns.
Null (2000 draws each per variant, fresh seeds): N_words = word texts dealt among word slots within each ring
(marks stay); N_all = all item texts (with their word/mark class) dealt among all slots within each ring.
Each null takes the maximum over the 68 turns; p = (1 + count of null >= observed) / (draws + 1).
Control (per variant, run BEFORE the manuscript scan): plant at k* in {5,17,29,34,51} by putting wheel words
that fit the group's last mark into the partner slots at k* (words from the variant's wheel word pool); the
scan must name k* as the unique best turn and its hits must exceed the 95th percentile of the N_words null
maxima with p <= 0.05. All 5 planted turns must pass, otherwise that variant's manuscript numbers are void.
Verdict rule per variant (pre-registered, identical to W4.MACHINE.01): YES if the best turn or the drawn turn
has p <= 0.05 against either null; NO if the plant gate passes and no p <= 0.05; CONTROL FAILED if the plant
gate fails. Overall: the T144 verdict changes if any variant with a passing plant gate is YES.
(Secondary statistics - mean fit, sum/rate, frame, quadrants - are exploratory and do not change a verdict.)

Run from data/:
cd data && PYTHONPATH=../scripts uv run --no-sync --project .. python results/2026-12-27_t144_legacy/t144_legacy.py
options: --variant legacy|rs_hook|it|canon|all (default all), --draws N (default 2000), --no-nulls
"""
from __future__ import annotations

import argparse
import random
import statistics
import sys
import time

import canon_alphabet as canon
import f57v_reading as reading
from box import sources
from box.language import seam_table
from box.sources.alphabet import Alphabet
from box.wheel import cut

TURNS = 68
PLANT_TURNS = (5, 17, 29, 34, 51)
ROW_ZERO = 308.55
DRAWS = 2000
SEEDS = {
    "legacy": (2026122701, 2026122711),
    "rs_hook": (2026122702, 2026122712),
    "it": (2026122703, 2026122713),
    "canon": (2026122704, 2026122714),
}
VARIANT_MODEL = {"legacy": "legacy", "rs_hook": "canon", "it": "canon", "canon": "canon"}
VARIANT_TEXT = {"legacy": "canon", "rs_hook": "rs_hook", "it": "it", "canon": "canon"}


def quad_of(angle: float) -> int:
    return int(((angle - ROW_ZERO) % 360.0) // 90.0)


def circ_mid(a: float, b: float) -> float:
    if b < a:
        b += 360.0
    return ((a + b) / 2.0) % 360.0


def interval_contains(a: float, b: float, ang: float) -> bool:
    if b < a:
        b += 360.0
    x = ang
    if x < a:
        x += 360.0
    return a <= x <= b


class Model:
    """Wheel model: slots, marks, words, angular middles and the turn-dependent partner map."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.legacy_amb = 0
        if name == "legacy":
            li = seam_table.ring_items()
            self.items = {}
            for r in (1, 3, 4):
                key = f"prstenec{r}"
                lst = []
                for i, (tx, a, b) in enumerate(li[key]):
                    marked = len(canon.GLYPHS.findall(tx)) == 1 or (key, tx) in reading.RED
                    lst.append({"slot": i, "text": tx, "start": a, "end": b, "marked": marked})
                self.items[r] = lst
            self.mid = {r: [circ_mid(x["start"], x["end"]) for x in self.items[r]] for r in (1, 3)}
            self.pool_mark = sorted({x["text"] for r in (1, 3) for x in self.items[r] if x["marked"]})
            self.pool_word = sorted({x["text"] for r in (1, 3, 4) for x in self.items[r] if not x["marked"]})
        else:
            all_items = {r: list(sources.wheel.items(r)) for r in (1, 3, 4)}
            self.items = {}
            for r in (1, 3, 4):
                lst = [{"slot": it.place, "text": it.text, "kind": it.kind} for it in all_items[r]]
                assert [x["slot"] for x in lst] == list(range(len(lst))), f"non-contiguous places on ring {r}"
                self.items[r] = lst
            self.mid = {r: [it.middle for it in all_items[r]] for r in (1, 3)}
            self.pool_mark = sorted({it.text for r in (1, 3) for it in all_items[r] if it.kind == "mark"})
            self.pool_word = sorted({it.text for r in (1, 3, 4) for it in all_items[r] if it.kind == "word"})
        self.n = {r: len(self.items[r]) for r in (1, 3)}
        self.real = self._real_slots()
        self._build_partner()

    def _real_slots(self) -> dict:
        out = {}
        for r in (1, 3):
            if self.name == "legacy":
                out[r] = [(x["text"], not x["marked"], x["marked"]) for x in self.items[r]]
            else:
                out[r] = [(x["text"], x["kind"] == "word", x["kind"] == "mark") for x in self.items[r]]
        return out

    def _legacy_at(self, r: int, ang: float) -> int | None:
        hits = [x["slot"] for x in self.items[r] if interval_contains(x["start"], x["end"], ang)]
        if len(hits) == 1:
            return hits[0]
        if len(hits) > 1:
            self.legacy_amb += 1
        return None

    def _build_partner(self) -> None:
        self.partner: dict[tuple[int, int], list[int | None]] = {}
        for r in (1, 3):
            pring = 3 if r == 1 else 1
            for slot in range(self.n[r]):
                a = self.mid[r][slot]
                row = []
                for k in range(TURNS):
                    t = k * 360.0 / TURNS
                    world = (a + t) % 360.0 if r == 3 else (a - t) % 360.0
                    cs = cut.cross(pring, world, cut.SIGN)
                    c = cs[0] if cs else None
                    if c is None or c.item is None:
                        row.append(None)
                        continue
                    if self.name == "legacy":
                        row.append(self._legacy_at(pring, world))
                    else:
                        pslot = c.item.place
                        assert 0 <= pslot < self.n[pring]
                        row.append(pslot)
                self.partner[(r, slot)] = row

    def groups_of(self, ring_texts: dict) -> list[dict]:
        out = []
        for r in (1, 3):
            n = self.n[r]
            flags = [ring_texts[r][s][2] for s in range(n)]
            if all(flags) or not any(flags):
                continue
            b = flags.index(False)
            idx = [(b + j) % n for j in range(n)]
            run = []
            for pos, s in enumerate(idx):
                if flags[s]:
                    run.append(s)
                nxt = idx[(pos + 1) % n]
                if run and not flags[nxt]:
                    marks = [ring_texts[r][j][0] for j in run]
                    out.append({"ring": r, "slots": list(run), "marks": marks, "last_slot": s,
                                "last_mark": marks[-1], "after_slot": nxt})
                    run = []
        return out


def setup_text(kind: str):
    if kind == "it":
        text = sources.pages(reading="it", hands="123")
        reader = seam_table.Reader(Alphabet())
        label = "IT transcription (reading='it', hands='123'), canonical wheel alphabet"
    elif kind == "rs_hook":
        text = sources.pages(hands="123")
        reader = seam_table.Reader(Alphabet(rs_hook=True))
        label = "REVA reading (default pages(hands='123')), rs_hook alphabet (bare r/s read as either)"
    else:
        text = sources.pages(hands="123")
        reader = seam_table.Reader(Alphabet())
        label = "REVA reading (default pages(hands='123')), canonical wheel alphabet"
    lines = seam_table.text_lines(text)
    st = seam_table.Text(lines, reader)
    starts = st.starts()
    return text, reader, st, starts, label


def frame_of(marks: list[str], word: str) -> bool:
    if len(marks) < 2 or not word.startswith(marks[0]):
        return False
    last2 = "".join(marks[-2:])
    return word.endswith(last2) or word.endswith(last2[::-1])


def shuffle_words(model: Model, ring_texts: dict, rng: random.Random) -> dict:
    out = {}
    for r in (1, 3):
        slots = list(ring_texts[r])
        wslots = [i for i, (_t, is_word, _is_mark) in enumerate(slots) if is_word]
        texts = [slots[i][0] for i in wslots]
        rng.shuffle(texts)
        for i, tx in zip(wslots, texts):
            slots[i] = (tx, True, False)
        out[r] = slots
    return out


def shuffle_all(model: Model, ring_texts: dict, rng: random.Random) -> dict:
    out = {}
    for r in (1, 3):
        slots = list(ring_texts[r])
        rng.shuffle(slots)
        out[r] = slots
    return out


def pval(null_list: list[float], obs: float) -> float:
    return (1 + sum(1 for x in null_list if x >= obs)) / (len(null_list) + 1)


def run_variant(variant: str, draws: int, do_nulls: bool = True) -> dict:
    t0 = time.time()
    model = Model(VARIANT_MODEL[variant])
    text, reader, st, starts, text_label = setup_text(VARIANT_TEXT[variant])
    alphabet = reader.alphabet
    if variant == "legacy":
        desc = "legacy wheel grouping (seam_table.ring_items/groups; raw f57v_prstence.tsv; 22 groups), " + text_label
    elif variant == "rs_hook":
        desc = "canonical wheel grouping (20 groups), " + text_label
    elif variant == "it":
        desc = "canonical wheel grouping (20 groups), " + text_label
    else:
        desc = "canonical wheel grouping (20 groups), " + text_label

    print("=" * 100)
    print(f"VARIANT {variant}: {desc}")
    print("=" * 100)
    try:
        print(sources.banner(text))
    except Exception as exc:  # banner is informative only
        print(f"banner unavailable: {exc}")
    print(f"text: {text_label}")
    print(f"alphabet: {alphabet.describe()} | profile {alphabet.profile()}")
    print(f"seam table: {st.pairs:.0f} word pairs, {sum(len(l) for l in seam_table.text_lines(text))} words, hands 1-3")
    print(f"fit rule: seam_table.fit (I90) >= 0.5; frame rule: starts with first mark and ends with last two marks, order or reversed (I68)")

    fit_cache: dict[tuple[str, str], float | None] = {}
    for m in model.pool_mark:
        for w in model.pool_word:
            fit_cache[(m, w)] = seam_table.fit(starts, reader, m, w)[0]

    real = model.real
    groups_real = model.groups_of(real)
    g1 = sum(1 for g in groups_real if g["ring"] == 1)
    g3 = sum(1 for g in groups_real if g["ring"] == 3)
    print()
    print(f"drawn wheel groups: {len(groups_real)} ({g1} on ring 1, {g3} on ring 3)")
    for g in groups_real:
        mid = model.mid[g["ring"]][g["last_slot"]]
        print(f"  ring {g['ring']}: {' '.join(g['marks'])}  (last mark {g['last_mark']!r}, last slot {g['last_slot']}, "
              f"middle {mid:.1f} deg)")

    # same-ring I90 / I68 context check (not the turn test)
    same_fit = same_judged = same_frame = 0
    for g in groups_real:
        r = g["ring"]
        after_tx, after_word, _after_mark = real[r][g["after_slot"]]
        if after_word:
            sc = fit_cache.get((g["last_mark"], after_tx))
            if sc is None:
                sc = seam_table.fit(starts, reader, g["last_mark"], after_tx)[0]
            if sc is not None:
                same_judged += 1
                same_fit += sc >= 0.5
            if frame_of(g["marks"], after_tx):
                same_frame += 1
    print(f"drawn same-ring check: seam fit >= 0.5 in {same_fit}/{same_judged} judged groups; "
          f"frame fits {same_frame}/{len(groups_real)} groups (the two known: o d + okeeod, l o + lkeeol)")
    print()

    def score_turn(groups: list[dict], ring_texts: dict, k: int) -> dict:
        hits = valid = fhits = 0
        scores = []
        pairs = []
        qhits = [0, 0, 0, 0]
        t = k * 360.0 / TURNS
        for g in groups:
            r = g["ring"]
            pring = 3 if r == 1 else 1
            pslot = model.partner[(r, g["last_slot"])][k]
            if pslot is None:
                continue
            # world angle of the thread: ring 1 stands, ring 3 is turned by +t (same convention as W4.MACHINE.01)
            world = (model.mid[r][g["last_slot"]] + t) % 360.0 if r == 3 else model.mid[r][g["last_slot"]]
            tx, is_word, _is_mark = ring_texts[pring][pslot]
            if not is_word:
                continue
            sc = fit_cache.get((g["last_mark"], tx))
            if sc is None:
                continue
            valid += 1
            scores.append(sc)
            if sc >= 0.5:
                hits += 1
                qhits[quad_of(world)] += 1
            if frame_of(g["marks"], tx):
                fhits += 1
            pairs.append((r, " ".join(g["marks"]), tx, round(sc, 2), quad_of(world)))
        mean = sum(scores) / len(scores) if scores else float("nan")
        return {"k": k, "hits": hits, "valid": valid, "frame": fhits, "mean": mean, "pairs": pairs, "qhits": qhits}

    def scan(ring_texts: dict) -> tuple[list[dict], list[dict]]:
        groups = model.groups_of(ring_texts)
        rows = [score_turn(groups, ring_texts, k) for k in range(TURNS)]
        return groups, rows

    def null_stats(fn, ndraws: int, seed: int) -> dict:
        rng = random.Random(seed)
        max_hits, k0_hits, max_mean, sums, ngrp, frame_max, frame_sums = [], [], [], [], [], [], []
        qmax = [[], [], [], []]
        for _ in range(ndraws):
            rt = fn(model, real, rng)
            groups, rows = scan(rt)
            ng = len(groups)
            ngrp.append(ng)
            max_hits.append(max(r["hits"] for r in rows))
            k0_hits.append(rows[0]["hits"])
            means = [r["mean"] for r in rows if r["valid"] > 0]
            max_mean.append(max(means) if means else float("nan"))
            sums.append(sum(r["hits"] for r in rows))
            frame_sums.append(sum(r["frame"] for r in rows))
            frame_max.append(max(r["frame"] for r in rows))
            for q in range(4):
                qmax[q].append(max(r["qhits"][q] for r in rows))
        return {"max_hits": max_hits, "k0_hits": k0_hits, "max_mean": max_mean, "sums": sums,
                "ngrp": ngrp, "qmax": qmax, "frame_max": frame_max, "frame_sums": frame_sums}

    print("PREDICTION AND VERDICT RULE (written before this variant's manuscript turn scan)")
    print("  If some turn of ring 3 against ring 1 unites the mark groups with the seam under this grouping/reading,")
    print("  hits(k) at that turn should stand above the maximum over the 68 turns of a wheel with the same items")
    print("  dealt (N_words, N_all), and a mechanically planted alignment must come back at its planted turn.")
    print("  Rule: YES if best turn or drawn turn k=0 has p <= 0.05 vs either null; NO if the plant gate passes")
    print("  and no turn reaches p <= 0.05; CONTROL FAILED if the plant gate fails.")
    print()

    if not do_nulls:
        groups, rows = scan(real)
        best = max(rows, key=lambda r: (r["hits"], r["mean"]))
        print(f"[no-null mode] manuscript best turn k={best['k']} hits {best['hits']}/{len(groups)} valid {best['valid']} "
              f"mean {best['mean']:.3f}; drawn k=0 hits {rows[0]['hits']} valid {rows[0]['valid']} mean {rows[0]['mean']:.3f}; "
              f"frame sum {sum(r['frame'] for r in rows)} max {max(r['frame'] for r in rows)}")
        for p in sorted(best["pairs"], key=lambda x: -x[3]):
            print(f"    ring {p[0]} | {' '.join(p[1].split())} -> {p[2]} | fit {p[3]:.2f} | quadrant {p[4]}")
        return {"variant": variant, "verdict": "no-nulls", "groups": len(groups)}

    seed_w, seed_a = SEEDS[variant]
    # ---- nulls first (needed for the plant gate) ----
    null_w = null_stats(shuffle_words, draws, seed_w)
    null_a = null_stats(shuffle_all, draws, seed_a)
    q95_w = sorted(null_w["max_hits"])[int(0.95 * draws) - 1]
    a_rates_null = [s / (TURNS * n) if n else float("nan") for s, n in zip(null_a["sums"], null_a["ngrp"])]
    print(f"nulls done ({draws} draws each; seeds {seed_w}, {seed_a}):")
    print(f"  N_words: {len(groups_real)} groups always; max hits mean {statistics.mean(null_w['max_hits']):.2f} sd "
          f"{statistics.stdev(null_w['max_hits']):.2f}, 95th pct {q95_w}, max {max(null_w['max_hits'])}, "
          f"frame max mean {statistics.mean(null_w['frame_max']):.2f}, frame sum mean {statistics.mean(null_w['frame_sums']):.2f}")
    print(f"  N_all: groups mean {statistics.mean(null_a['ngrp']):.1f} (range {min(null_a['ngrp'])}-{max(null_a['ngrp'])}); "
          f"max hits mean {statistics.mean(null_a['max_hits']):.2f} sd {statistics.stdev(null_a['max_hits']):.2f}, "
          f"95th pct {sorted(null_a['max_hits'])[int(0.95 * draws) - 1]}, max {max(null_a['max_hits'])}; "
          f"normalised hit rate mean {statistics.mean(a_rates_null):.4f}; frame max mean {statistics.mean(null_a['frame_max']):.2f}")
    print()

    # ---- plant control ----
    print("PLANT CONTROL (mechanical alignment at a planted turn k*; must pass before this variant's manuscript verdict)")
    cands_by_mark = {m: [w for w in model.pool_word if (fit_cache[(m, w)] or 0.0) >= 0.5] for m in model.pool_mark}

    def plant(kstar: int):
        d = {r: list(real[r]) for r in (1, 3)}
        planted = gaps = 0
        for g in groups_real:
            r = g["ring"]
            pring = 3 if r == 1 else 1
            pslot = model.partner[(r, g["last_slot"])][kstar]
            if pslot is None:
                gaps += 1
                continue
            cands = cands_by_mark.get(g["last_mark"], [])
            if cands:
                d[pring][pslot] = (cands[0], True, False)
                planted += 1
        _, rows = scan(d)
        best = max(rows, key=lambda r: (r["hits"], r["mean"]))
        at = rows[kstar]
        ties = sum(1 for r in rows if r["hits"] == best["hits"])
        return planted, gaps, at, best, ties

    plant_pass = 0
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
        print("VARIANT VERDICT: CONTROL FAILED - the scan did not recover the planted turn; manuscript numbers are not a verdict.")
        hits_for_05 = next((h for h in range(0, 60) if pval(null_w["max_hits"], h) <= 0.05), None)
        print(f"  power diagnostic: under this variant's N_words null, the smallest all-turns-max hit count with p <= 0.05 "
              f"is {hits_for_05}; planted turns whose scan yields fewer hits cannot pass the gate.")
        groups_r, rows_r = scan(real)
        best_r = max(rows_r, key=lambda r: (r["hits"], r["mean"]))
        print(f"  VOID DIAGNOSTIC (not a verdict; the manuscript p is void because the plant gate failed): descriptive manuscript "
              f"best turn k={best_r['k']} hits {best_r['hits']}/{len(groups_r)}, drawn k=0 hits {rows_r[0]['hits']}; "
              f"p vs N_words max = {pval(null_w['max_hits'], best_r['hits']):.4f}, "
              f"p vs N_all max = {pval(null_a['max_hits'], best_r['hits']):.4f}.")
        print()
        return {"variant": variant, "groups": len(groups_real), "plant_pass": plant_pass, "verdict": "control failed",
                "hits_for_05": hits_for_05}

    # ---- manuscript ----
    groups, rows = scan(real)
    best = max(rows, key=lambda r: (r["hits"], r["mean"]))
    obs_max = best["hits"]
    obs_k0 = rows[0]["hits"]
    obs_mean = max(r["mean"] for r in rows if r["valid"] > 0)
    obs_sum = sum(r["hits"] for r in rows)
    obs_frame_sum = sum(r["frame"] for r in rows)
    obs_frame_max = max(r["frame"] for r in rows)
    obs_rate = obs_sum / (TURNS * len(groups))
    print(f"MANUSCRIPT ({TURNS} turns of ring 3 against ring 1, {len(groups)} groups, {TURNS * len(groups)} aligned pairs)")
    top = sorted(rows, key=lambda r: (-r["hits"], -r["mean"]))[:10]
    print("  top turns: k | hits | valid | mean fit | frame")
    for r in top:
        print(f"    {r['k']:2d} | {r['hits']:2d} | {r['valid']:2d} | {r['mean']:.3f} | {r['frame']}")
    print(f"  drawn turn k=0: hits {obs_k0}, valid {rows[0]['valid']}, mean {rows[0]['mean']:.3f}, frame {rows[0]['frame']}")
    print(f"  spread over turns: hits mean {statistics.mean(r['hits'] for r in rows):.2f}, "
          f"valid mean {statistics.mean(r['valid'] for r in rows):.2f}, frame max {obs_frame_max}, "
          f"frame sum {obs_frame_sum} / {TURNS * len(groups)} pairs")
    print(f"  best turn k={best['k']} pairs (ring, marks, partner word, fit, quadrant):")
    for p in sorted(best["pairs"], key=lambda x: -x[3]):
        print(f"    ring {p[0]} | {' '.join(p[1].split())} -> {p[2]} | fit {p[3]:.2f} | quadrant {p[4]}")
    print("  drawn k=0 pairs:")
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
    p_rate_a = pval(a_rates_null, obs_rate)
    p_fmax_w = pval(null_w["frame_max"], obs_frame_max)
    p_fmax_a = pval(null_a["frame_max"], obs_frame_max)
    p_fsum_w = pval(null_w["frame_sums"], obs_frame_sum)
    p_fsum_a = pval(null_a["frame_sums"], obs_frame_sum)
    print(f"  best turn hits: observed {obs_max} at k={best['k']} | N_words null mean {statistics.mean(null_w['max_hits']):.2f} "
          f"p={p_max_w:.4f} | N_all null mean {statistics.mean(null_a['max_hits']):.2f} p={p_max_a:.4f}")
    print(f"  drawn k=0 hits: observed {obs_k0} | N_words null mean {statistics.mean(null_w['k0_hits']):.2f} p={p_k0_w:.4f} | "
          f"N_all null mean {statistics.mean(null_a['k0_hits']):.2f} p={p_k0_a:.4f}")
    print(f"  max mean fit: observed {obs_mean:.3f} | N_words null mean {statistics.mean(null_w['max_mean']):.3f} p={p_mean_w:.4f} | "
          f"N_all null mean {statistics.mean(null_a['max_mean']):.3f} p={p_mean_a:.4f}")
    print(f"  sum of hits over 68 turns: observed {obs_sum} (rate {obs_rate:.4f}) | N_words null mean {statistics.mean(null_w['sums']):.1f} "
          f"p={p_sum_w:.4f} | N_all normalised mean {statistics.mean(a_rates_null):.4f} p={p_rate_a:.4f}")
    print(f"  frame max over turns: observed {obs_frame_max} | N_words null mean {statistics.mean(null_w['frame_max']):.2f} "
          f"p={p_fmax_w:.4f} | N_all null mean {statistics.mean(null_a['frame_max']):.2f} p={p_fmax_a:.4f}")
    print(f"  frame sum over turns: observed {obs_frame_sum} | N_words null mean {statistics.mean(null_w['frame_sums']):.2f} "
          f"p={p_fsum_w:.4f} | N_all null mean {statistics.mean(null_a['frame_sums']):.2f} p={p_fsum_a:.4f}")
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
    print(f"VARIANT VERDICT: {verdict}")
    print(f"  (best turn k={best['k']}; p_max_w={p_max_w:.4f}, p_max_a={p_max_a:.4f}, p_k0_w={p_k0_w:.4f}, p_k0_a={p_k0_a:.4f})")
    print()
    print(f"[done in {time.time() - t0:.1f} s]", file=sys.stderr)
    return {"variant": variant, "groups": len(groups_real), "plant_pass": plant_pass,
            "best_k": best["k"], "best_hits": obs_max, "k0_hits": obs_k0,
            "p_max_w": p_max_w, "p_max_a": p_max_a, "p_k0_w": p_k0_w, "p_k0_a": p_k0_a,
            "p_mean_w": p_mean_w, "p_mean_a": p_mean_a, "p_sum_w": p_sum_w, "p_rate_a": p_rate_a,
            "p_fmax_w": p_fmax_w, "p_fmax_a": p_fmax_a, "p_fsum_w": p_fsum_w, "p_fsum_a": p_fsum_a,
            "obs_frame_sum": obs_frame_sum, "obs_frame_max": obs_frame_max,
            "obs_sum": obs_sum, "obs_rate": obs_rate,
            "verdict": "YES" if sig else "NO", "legacy_ambiguous": model.legacy_amb}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", default="all", choices=("legacy", "rs_hook", "it", "canon", "all"))
    ap.add_argument("--draws", type=int, default=DRAWS)
    ap.add_argument("--no-nulls", action="store_true")
    args = ap.parse_args()
    names = ["legacy", "rs_hook", "it"] if args.variant == "all" else [args.variant]
    results = [run_variant(v, args.draws, not args.no_nulls) for v in names]
    print("=" * 100)
    print("SUMMARY ACROSS VARIANTS")
    print("=" * 100)
    print("variant | groups | plant gate | best turn | best hits | p_max N_words | p_max N_all | k0 hits | p_k0 N_words | "
          "p_k0 N_all | verdict")
    for r in results:
        if "p_max_w" not in r:
            print(f"{r['variant']} | {r.get('groups', '?')} | {r.get('plant_pass', '?')}/5 | - | - | - | - | - | - | - | {r['verdict']}")
        else:
            print(f"{r['variant']} | {r['groups']} | {r['plant_pass']}/5 | k={r['best_k']} | {r['best_hits']} | "
                  f"{r['p_max_w']:.4f} | {r['p_max_a']:.4f} | {r['k0_hits']} | {r['p_k0_w']:.4f} | {r['p_k0_a']:.4f} | {r['verdict']}")
    passed = [r for r in results if "p_max_w" in r]
    reopened = [r["variant"] for r in passed if r["verdict"].startswith("YES")]
    failed = [r["variant"] for r in results if "p_max_w" not in r]
    print()
    if failed:
        print(f"variants with failed/void controls or no nulls: {', '.join(failed)}")
    if not passed:
        print("OVERALL: no valid verdict (controls or nulls not run).")
    elif reopened:
        print(f"OVERALL: T144 verdict CHANGES - variant(s) with passing control beat the null: {', '.join(reopened)}")
    elif failed:
        print("OVERALL: INCOMPLETE - no passing variant beats the null, but at least one variant's control failed; "
              "see the variant line above.")
    else:
        print("OVERALL: T144 verdict UNCHANGED - no variant with a passing plant gate beats the null "
              f"(passing variants: {', '.join(r['variant'] for r in passed)}).")


if __name__ == "__main__":
    main()
