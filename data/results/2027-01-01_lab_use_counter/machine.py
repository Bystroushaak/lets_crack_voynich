"""
Use counter per paragraph: is the dress of a word set by how many times its core was used?

Question
    Neon's open signature `core-demasking-raises-paraburst` says that the same core comes back inside a
    paragraph with another front P and another ending E, top to bottom `o -> qo` and `edy/ey -> y`.
    Theory 3 (fable_astrolab, 1 Jan 2027): the hand takes the copies in turn. The k-th use of a core in
    a paragraph takes the k-th copy, a copy is a dress (P, E), the counters go back to the first copy at
    the paragraph start. Anchor f85r1.2 to .5, core `t`: `otedy otedy otam | otedy qotedy otedy | otar |
    tedy`. Use rank and place go together by definition (a later use lies lower); this run has one job,
    to tell them apart.

Machine
    `UseCounter`: table core -> copies (front, ending); the writer writes the k-th use of a core in the
    unit with copy k (cyclic), the reader splits the word, looks the dress up among the copies of the
    core and checks the copy against its own counter. `read(write(x)) == x` is asserted on every paragraph of B.

Measure
    Words are split by Neon's splitters, imported: `--split canon_a` (default; her canonical
    `canon_pme_split`, `sh` and `ch` never cut, benches in the middle), `canon_b` (a bench before a
    gallows counts as a front) and `old` (her first `morph_pme_split`, which cut `sh` into `s|h`; the
    brief asked for it, she withdrew it while this run was being built). The core is the middle with
    runs of `e` folded (her `V4_CORE_ONLY`). Judged tokens are inner words (not the first, not the last) of
    body lines (not the first line of a paragraph); the counter itself counts every word of the unit.
    1. ORDER: d = mean(feature | first use) - mean(feature | later use), the feature centred inside the
       core (so a core's own liking for a dress cancels). Features: front `o` (+1) against `qo` (-1),
       ending `edy`/`ey` (+1) against `y` (-1), and chi-square over all fronts, all endings, all dresses.
    2. AGREE: pairs of uses of one core in two paragraphs of one folio; share with the same dress for
       first+first (FF), first+later (FL), later+later (LL); FF-FL and FF-LL.
    3. PERIOD: the centred features by use rank 1, 2, 3, 4, 5+; and, direction free, pairs inside a
       paragraph at the same line distance: same dress by rank distance 1, 2, 3, 4+.
    4. RESET: the same code with the unit paragraph, line, page, and the split contrasts.
    5. BLIND: tables learnt on odd folios and judged on even ones and back: hits of the dress predicted
       from the use rank against the same machine with ranks dealt at a held place, and against
       machines of the same size that know only the line (band, parity).

Null
    The place and the core are held and only "which use is first" is dealt: use ranks are permuted
    among judged tokens of one stratum. Every level holds the core (a null that deals ranks between
    cores sees the planted slope and even the bare base, because common cores are both more often
    "later" and richer in dresses). L0 = core x third of the paragraph body; LF = L0 x folio;
    L1 = core x line from the top (to 6) x last line; L2 = L1 x last sign of the word before (the
    seam); L3 = core x exact line from the top x lines to the bottom (to 3) x seam; L4 = L2 x section
    x third of the line; L5 = L4 with the folio in place of the section (the whole demand of the
    brief). Same code for text and plants.

Check (planted texts, before the manuscript)
    On the words of B, cores in place, dresses first dealt among the uses of one core inside a folio
    (base, no order), then written by: (a2, a4) the use counter with 2 and 4 copies, (b2, b4) a slope
    only: copy by the band of the line in the paragraph, (c2) line parity only; each at strength 1.0,
    0.5, 0.25. A level is valid for a statistic when the base, b and c texts are seen (p <= 1 %) in at
    most 5 % of all their texts; the verdict is read at the first valid level of L0 to L5 and only
    as far down in strength as a2 and a4 are seen. No valid level = not evaluable.

What is merged
    Bench state unpacked (`chckhdy -> chkchdy`), runs of `e` folded in the core; nothing else.

Prediction (written before the first run on the text)
    Theory: at a held place first uses carry more `o` and `edy`/`ey`, later uses more `qo` and `y`
    (d > 0 in both channels, ZL and IT, p <= 1 % at the valid level); first uses of a core in two
    paragraphs of a folio agree more than first with later (FF-FL > 0); the paragraph is a stronger
    unit than the line and the page. Builder's expectation: the direction top to bottom is mostly the
    slope down the paragraph (the second line lacks `q`, I682), so on rare cores the order effect stays
    inside 2 sd of the null; if anything is left it is the front on all cores.
    Order of the runs: the first run on the text used `--split old` (run_old_split.txt); the canonical
    runs (run.txt) repeat it after that result had been read. The stages `followup` and `checks` were
    added after the first run and are post hoc.

Inscriptions: none (table from the text, program of the hand).

Run from the repository root (run.txt is the first command with the other three appended; run_old_split.txt
    is the same first three commands with `--split old`, written before the split became a flag and
    not run again since):
    timeout -s KILL 1700 python3 -B data/results/2027-01-01_lab_use_counter/machine.py
    timeout -s KILL 600 python3 -B data/results/2027-01-01_lab_use_counter/machine.py --stage followup
    timeout -s KILL 600 python3 -B data/results/2027-01-01_lab_use_counter/machine.py --stage checks
    timeout -s KILL 600 python3 -B data/results/2027-01-01_lab_use_counter/machine.py --stage order --split canon_b
"""

from __future__ import annotations

import re
import sys
import time
import random
import argparse
import collections
import importlib.util
from types import ModuleType
from pathlib import Path
from dataclasses import dataclass

import numpy as np
from scipy import sparse

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB))

import harness


def load_run_machine(run: str) -> ModuleType:
    """Neon's run modules are also called `machine`; load each under its own name so they do not clash."""
    spec = importlib.util.spec_from_file_location(
        f"neon_{run[11:]}", LAB.parent / f"{run[:10]}_lab_{run[11:]}" / "machine.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


neon = load_run_machine("2027-01-01_para_rekey_and_scale_ladder")
canon = load_run_machine("2027-01-01_canon_sh_and_zipf_stream")

SPLITS = {
    "old": neon.morph_pme_split,
    "canon_a": lambda word: canon.canon_pme_split(word, "CANON_A"),
    "canon_b": lambda word: canon.canon_pme_split(word, "CANON_B"),
}
SPLIT = "canon_a"
SPLIT_CACHE: dict[tuple[str, str], tuple[str, str, str]] = {}

SEED = 20270101 + 3
LEVELS = ("L0", "LF", "L1", "L2", "L3", "L4", "L5")
JUDGED_LEVELS = ("L0", "L1", "L2", "L3", "L4", "L5")
AXIS_LEVEL = "L2"
CORE_SETS = ("ALL", "NON5", "V4KEEP")
STATS = ("P o-qo", "E edy/ey-y", "chi PE", "AGREE FF-FL")
FRONT_ORDER = ("o", "", "y", "d", "s", "l", "r", "ol", "ch", "sh", "q", "qo")
END_ORDER = (
    "edy", "ey", "eey", "eedy", "ody", "dy", "aiin", "ain", "air", "iin", "in", "ol", "al", "l", "or", "ar", "r",
    "am", "om", "m", "s", "oth", "", "y",
)  # fmt: skip
PLANT_KINDS = ("a2", "a4", "b2", "b4", "c2")
STRENGTHS = (1.0, 0.5, 0.25)
SEEN = 0.01

Text = dict[str, list[list[list[str]]]]
Dress = tuple[str, str]


def main() -> None:
    global SPLIT
    args = parse_args()
    SPLIT = args.split
    print(f"=== SPLIT of the word: {SPLIT} ===")
    started = time.time()
    rng = np.random.default_rng(SEED)
    texts = {reading: neon.load_b_paras_and_meta(reading) for reading in ("zl", "it")}
    if args.stage == "followup":
        for reading in ("zl", "it"):
            follow_up(reading, *texts[reading], args.perms, rng)

        return

    if args.stage == "checks":
        check_period_and_blind(*texts["zl"], rng)
        return

    if args.stage == "order":
        for reading in ("zl", "it"):
            text, meta = texts[reading]
            tok = tokenize(text, meta, "core")
            print(f"\n=== MANUSCRIPT {reading.upper()}, order table only ===")
            print("  " + direction_pairs(tok))
            for core_set in CORE_SETS:
                for level in JUDGED_LEVELS[1:]:
                    res = order_tests(tok, core_set, level, "para", args.perms, rng, agree=True)
                    print(f"  {reading.upper()} {core_set:6s} {level} {describe(res)}")

        return

    show_anchor()
    check_round_trip(texts["zl"][0])
    valid = {}
    for reading, n_texts in (("zl", args.plant_texts), ("it", max(2, args.plant_texts // 2))):
        text, meta = texts[reading]
        valid[reading] = run_plants(reading, text, meta, n_texts, args.plant_perms, rng)
        print(f"  [{time.time() - started:.0f} s]")

    if args.stage == "plants":
        return

    for reading in ("zl", "it"):
        text, meta = texts[reading]
        print(f"\n=== MANUSCRIPT {reading.upper()} ===")
        check_neon_input(text, reading)
        run_text(reading, text, meta, valid[reading], args.perms, rng)
        print(f"  [{time.time() - started:.0f} s]")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--stage", choices=("plants", "all", "followup", "checks", "order"), default="all")
    parser.add_argument("--split", choices=tuple(SPLITS), default="canon_a")
    parser.add_argument("--perms", type=int, default=500)
    parser.add_argument("--plant-perms", type=int, default=100)
    parser.add_argument("--plant-texts", type=int, default=3)
    return parser.parse_args()


def show_anchor() -> None:
    print("=== ANCHOR f85r1, first paragraph: dress of every core that comes back (clean reading) ===")
    lines = [ln for ln in harness.load_clean("f85r1") if ln.para_idx == 0]
    uses = collections.defaultdict(list)
    for ln in lines:
        for word in ln.words:
            front, middle, end = split_pme(word.replace(",", ""))
            uses[fold_e(middle)].append(f"{ln.locus.split('.')[-1]}:{front or '0'}|{end or '0'}")

    for core, seq in sorted(uses.items(), key=lambda kv: -len(kv[1])):
        if len(seq) >= 2:
            print(f"  {core:5s} " + "  ".join(seq))


def check_round_trip(text: Text) -> None:
    print("\n=== ROUND TRIP of UseCounter (plaintext = middles of B paragraphs, table from B) ===")
    middles = text_middles(text)
    for n_copies in (2, 4):
        for reset in ("para", "line"):
            machine = UseCounter(build_copies(text, n_copies), reset)
            show_copies(machine, n_copies, reset)
            samples = [para for paras in middles.values() for para in paras]
            done, total = harness.verify_round_trip(machine.write, machine.read, samples)
            sizes = collections.Counter(len(c) for c in machine.copies.values())
            print(
                f"  copies {n_copies}, reset {reset}: read(write(x)) == x on {done}/{total} paragraphs; cores by number of copies {dict(sorted(sizes.items()))}"
            )


def show_copies(machine: UseCounter, n_copies: int, reset: str) -> None:
    if reset != "para":
        return

    for core in ("t", "k", "kch", "tch"):
        print(
            f"  copies {n_copies} of `{core}`: " + ", ".join(f"{f or '0'}|{e or '0'}" for f, e in machine.copies[core])
        )

    wrote = machine.write([["t", "t", "t"], ["t", "t", "t"], ["t"], ["t"]])
    print("  the anchor cores `t` x 8 written by the counter: " + " | ".join(" ".join(line) for line in wrote))


def check_period_and_blind(text: Text, meta: dict, rng: np.random.Generator) -> None:
    """The period and blind-half measures on planted texts (ZL words, one text per cell, 100 deals)."""
    print(f"\n=== CHECK of PERIOD and BLIND on planted texts (ZL words, NON5, level {AXIS_LEVEL}, 100 deals) ===")
    py_rng = random.Random(SEED + 99)
    base = deal_dresses(text, py_rng)
    cells = [("base", 0.0, base)]
    cells += [(kind, s, plant(base, kind, s, py_rng)[0]) for kind in ("a2", "a4") for s in STRENGTHS]
    cells += [("b2", 1.0, plant(base, "b2", 1.0, py_rng)[0]), ("c2", 1.0, plant(base, "c2", 1.0, py_rng)[0])]
    for kind, strength, planted in cells:
        tok = tokenize(planted, meta, "core")
        print(f"  {kind} {strength}: " + rank_profile(tok, "NON5", AXIS_LEVEL, "para", 100, rng))
        print(f"  {kind} {strength}: " + period_pairs(tok, "NON5", "para", 100, rng))
        for line in blind_prediction(tok, "NON5", AXIS_LEVEL, 100, rng):
            if "core only" in line or "counter" in line or "first/later" in line:
                print(f"  {kind} {strength}: {line}")


def check_neon_input(text: Text, reading: str) -> None:
    if SPLIT != "old":
        return

    print("  -- input check: Neon's own audit (her code, her keep set), to compare with 18:4 / 17:2 and 28:6 / 26:4")
    _, keep = neon.build_global_keep_sets(text, ("V4_CORE_ONLY",))
    neon.audit_vertical_directionality(text, keep["V4_CORE_ONLY"], reading.upper(), n_flip=200)


def direction_pairs(tok: Tokens) -> str:
    """
    The input this run stands on, counted by this code: pairs of uses of one rare core in one
    paragraph body (all words of the line), three or more lines apart, top against bottom.
    """
    front = {name: tok.codes["front"].get(name, -1) for name in ("o", "qo")}
    end = {name: tok.codes["end"].get(name, -1) for name in ("ey", "edy", "y")}
    groups = collections.defaultdict(list)
    for i in np.flatnonzero((tok.li >= 1) & tok.v4keep):
        groups[(int(tok.para[i]), int(tok.key[i]))].append(i)

    counts: collections.Counter = collections.Counter()
    for members in groups.values():
        for n, a in enumerate(members):
            for b in members[n + 1 :]:
                if tok.li[b] - tok.li[a] < 3:
                    continue

                counts["o>qo"] += tok.front[a] == front["o"] and tok.front[b] == front["qo"]
                counts["qo>o"] += tok.front[a] == front["qo"] and tok.front[b] == front["o"]
                counts["edy>y"] += tok.end[a] in (end["ey"], end["edy"]) and tok.end[b] == end["y"]
                counts["y>edy"] += tok.end[a] == end["y"] and tok.end[b] in (end["ey"], end["edy"])

    return (
        f"input check, rare cores, pairs 3+ lines apart, top to bottom: `o -> qo` {counts['o>qo']}:{counts['qo>o']},"
        f" `ey/edy -> y` {counts['edy>y']}:{counts['y>edy']}"
        " (Neon: old split 18:4 / 17:2 and 28:6 / 26:4; canonical A 20:3 / 12:2 and 24:7 / 22:5)"
    )


def run_plants(reading: str, text: Text, meta: dict, n_texts: int, n_perms: int, rng: np.random.Generator) -> dict:
    """
    Write the planted texts, judge them by the same code as the manuscript and pick the valid level.

    Returns:
        (core set, statistic) -> (valid level or None, weakest strength at which a2 and a4 are seen).
    """
    print(
        f"\n=== PLANTS on the words of B ({reading.upper()}), {n_texts} texts per cell, {n_perms} deals, seen = p <= 1 % ==="
    )
    seen = collections.defaultdict(list)
    kept_share = []
    for draw in range(n_texts):
        py_rng = random.Random(SEED + 1000 * draw + (reading == "it"))
        base = deal_dresses(text, py_rng)
        cells = [("base", 0.0, base)]
        for kind in PLANT_KINDS:
            for strength in STRENGTHS:
                planted, share = plant(base, kind, strength, py_rng)
                kept_share.append(share)
                cells.append((kind, strength, planted))

        for kind, strength, planted in cells:
            tok = tokenize(planted, meta, "core")
            for core_set in CORE_SETS:
                for level in LEVELS:
                    res = order_tests(tok, core_set, level, "para", n_perms, rng, agree=True)
                    for stat in STATS:
                        seen[(core_set, level, stat, kind, strength)].append(res[stat]["p"] <= SEEN)

    print(
        f"  planted words read back with the planted dress by the standard split: {100 * min(kept_share):.1f} to {100 * max(kept_share):.1f} %"
    )
    valid = {}
    for core_set in CORE_SETS:
        for stat in STATS:
            chosen = None
            for level in LEVELS:
                row = []
                alarms = sum(seen[(core_set, level, stat, "base", 0.0)])
                row.append(f"base {alarms}/{n_texts}")
                for kind in PLANT_KINDS:
                    counts = [sum(seen[(core_set, level, stat, kind, s)]) for s in STRENGTHS]
                    if kind[0] != "a":
                        alarms += sum(counts)
                    row.append(f"{kind} " + " ".join(f"{c}/{n_texts}" for c in counts))

                power = None
                for strength in STRENGTHS:
                    if not all(
                        sum(seen[(core_set, level, stat, kind, strength)]) >= 0.75 * n_texts for kind in ("a2", "a4")
                    ):
                        break

                    power = strength

                allowed = max(1, int(0.05 * n_texts * 10))
                ok = alarms <= allowed and power is not None
                if ok and chosen is None and level in JUDGED_LEVELS:
                    chosen = (level, power)

                mark = "valid" if ok else ("false alarms" if alarms > allowed else "blind")
                print(f"  {core_set:6s} {level} {stat:12s} | " + " | ".join(row) + f" | alarms {alarms} -> {mark}")

            valid[(core_set, stat)] = chosen
            verdict = (
                f"level {chosen[0]}, counter seen down to strength {chosen[1]}"
                if chosen
                else "NOT EVALUABLE (no valid level)"
            )
            print(f"  => {core_set} {stat}: {verdict}")

    return valid


def run_text(reading: str, text: Text, meta: dict, valid: dict, n_perms: int, rng: np.random.Generator) -> None:
    tok = tokenize(text, meta, "core")
    print(f"  tokens {tok.n}, judged (body lines, inner words) {int(tok.judged.sum())}")
    print("  " + direction_pairs(tok))

    print("  -- 1+2. ORDER against place, unit paragraph, same core (V4); d = first minus later, centred in the core")
    for core_set in CORE_SETS:
        for level in LEVELS:
            res = order_tests(tok, core_set, level, "para", n_perms, rng, agree=True)
            print(f"  {reading.upper()} {core_set:6s} {level} {describe(res)}")

        for stat in STATS:
            chosen = valid.get((core_set, stat))
            where = f"read at {chosen[0]} (counter seen down to {chosen[1]})" if chosen else "NOT EVALUABLE"
            print(f"     verdict line {core_set} {stat}: {where}")

    print(f"  -- 3. PERIOD: centred feature by use rank (obs minus dealt mean, z), level {AXIS_LEVEL}")
    for core_set in ("ALL", "NON5"):
        print(f"  {reading.upper()} {core_set:6s} " + rank_profile(tok, core_set, AXIS_LEVEL, "para", n_perms, rng))
        print(f"  {reading.upper()} {core_set:6s} " + period_pairs(tok, core_set, "para", n_perms, rng))

    print(f"  -- 4. RESET unit (level {AXIS_LEVEL}) and split contrasts")
    for unit in ("para", "line", "page"):
        for core_set in CORE_SETS:
            res = order_tests(tok, core_set, AXIS_LEVEL, unit, n_perms, rng, agree=False)
            print(f"  {reading.upper()} unit {unit:4s} {core_set:6s} {AXIS_LEVEL} {describe(res)}")

    for core_set in ("ALL", "NON5"):
        for name, res in split_contrasts(tok, core_set, AXIS_LEVEL, n_perms, rng).items():
            print(f"  {reading.upper()} {core_set:6s} {AXIS_LEVEL} {name}: {describe(res)}")

    print(f"  -- counter counts only judged tokens (Neon's way of dropping edges), unit paragraph, level {AXIS_LEVEL}")
    for core_set in CORE_SETS:
        res = order_tests(tok, core_set, AXIS_LEVEL, "para", n_perms, rng, agree=False, count_all=False)
        print(f"  {reading.upper()} {core_set:6s} {AXIS_LEVEL} {describe(res)}")

    print(f"  -- axes: sections, hands, blind halves (unit paragraph, level {AXIS_LEVEL}, NON5 and ALL)")
    for subset in ("BALNEO", "STARS", "HERBAL_B", "PHARMA_COSMO", "H2", "H3", "ODD", "EVEN"):
        for core_set in ("NON5", "ALL"):
            res = order_tests(tok, core_set, AXIS_LEVEL, "para", n_perms, rng, agree=False, subset=subset)
            print(f"  {reading.upper()} {subset:12s} {core_set:6s} {AXIS_LEVEL} {describe(res)}")

    print("  -- what counts as the same: body (core + ending; front only) and Neon's stem")
    for identity in ("body", "stem"):
        tok_id = tokenize(text, meta, identity)
        for core_set in CORE_SETS:
            res = order_tests(tok_id, core_set, AXIS_LEVEL, "para", n_perms, rng, agree=True)
            print(f"  {reading.upper()} same {identity:4s} {core_set:6s} {AXIS_LEVEL} {describe(res)}")

    print(
        f"  -- 5. BLIND halves: dress hits of tables learnt on the other half (P / E / PE), level {AXIS_LEVEL} for the dealt ranks"
    )
    for core_set in CORE_SETS:
        for line in blind_prediction(tok, core_set, AXIS_LEVEL, min(200, n_perms), rng):
            print(f"  {reading.upper()} {core_set:6s} {line}")


def describe(res: dict) -> str:
    parts = [
        f"first {res['n_first']} later {res['n_later']} informative {res['informative']} (min side {res['min_side']})"
    ]
    for stat in ("P o-qo", "E edy/ey-y"):
        r = res[stat]
        parts.append(
            f"{stat}: d {100 * r['obs']:+.1f} pp, dealt {100 * r['mean']:+.1f} +- {100 * r['sd']:.1f}, z {r['z']:+.1f}, p {r['count']}/{r['k']}"
        )

    for stat in ("chi P", "chi E", "chi PE"):
        r = res[stat]
        parts.append(f"{stat}: {r['obs']:.1f} dealt {r['mean']:.1f} +- {r['sd']:.1f} p {r['count']}/{r['k']}")

    if "AGREE FF-FL" in res:
        r = res["AGREE FF-FL"]
        parts.append(
            f"AGREE same dress FF {100 * r['ff']:.1f} % ({r['n_ff']}) FL {100 * r['fl']:.1f} % ({r['n_fl']}) LL {100 * r['ll']:.1f} % ({r['n_ll']});"
            f" FF-FL {100 * r['obs']:+.1f} pp, dealt {100 * r['mean']:+.1f} +- {100 * r['sd']:.1f}, z {r['z']:+.1f}, p {r['count']}/{r['k']};"
            f" FF-LL {100 * r['obs_ll']:+.1f} pp, dealt {100 * r['mean_ll']:+.1f} +- {100 * r['sd_ll']:.1f}, z {r['z_ll']:+.1f}"
        )

    return " | ".join(parts)


def order_tests(
    tok: Tokens,
    core_set: str,
    level: str,
    unit: str,
    n_perms: int,
    rng: np.random.Generator,
    agree: bool,
    subset: str = "",
    count_all: bool = True,
) -> dict:
    """
    First use against later use at a held place, for every channel.

    Args:
        tok: Tokens of one text.
        core_set: ALL, NON5 (outside the five commonest cores) or V4KEEP (Neon's rare cores).
        level: Which place is held (L0, LF, L1 to L5).
        unit: Where the counter goes back to the first copy (para, line, page).
        n_perms: Number of deals of the use ranks inside the strata.
        rng: Random generator.
        agree: Also judge pairs across paragraphs of a folio.
        subset: Section, hand or blind half; empty for all of B.
        count_all: The counter counts every word of the unit (otherwise only judged tokens).

    Returns:
        Statistic name -> observed value, dealt mean and sd, z, count of deals at least as far.
    """
    sel = np.flatnonzero(tok.judged & tok.in_set(core_set) & tok.in_subset(subset))
    rank = use_ranks(tok, unit, np.ones(tok.n, dtype=bool) if count_all else tok.judged)[sel]
    first = (rank == 1).astype(np.float32)
    strata = tok.strata(level)[sel]
    dealt = permuted(first, strata, n_perms, rng)
    out = stratum_counts(first, strata)
    out.update(contrasts(tok, sel, first, dealt))
    if agree:
        out["AGREE FF-FL"] = agreement(tok, sel, first, dealt, (core_set, subset))

    return out


def contrasts(tok: Tokens, sel: np.ndarray, first: np.ndarray, dealt: np.ndarray) -> dict:
    out = {}
    scale = 1.0 / max(1.0, first.sum()) + 1.0 / max(1.0, (1 - first).sum())
    for name, feature in (("P o-qo", tok.front_dir), ("E edy/ey-y", tok.end_dir)):
        centred = centre(feature[sel].astype(float), tok.key[sel])
        out[name] = summary(scale * (first @ centred), scale * (dealt @ centred))

    for name, codes in (("chi P", tok.front), ("chi E", tok.end), ("chi PE", tok.dress)):
        matrix = one_hot(codes[sel], 30)
        for col in range(matrix.shape[1]):
            matrix[:, col] = centre(matrix[:, col], tok.key[sel])

        obs = first @ matrix
        null = dealt @ matrix
        mean = null.mean(axis=0)
        sd = null.std(axis=0)
        live = sd > 1e-9
        chi_obs = float((((obs - mean)[live] / sd[live]) ** 2).sum())
        chi_null = (((null - mean)[:, live] / sd[live]) ** 2).sum(axis=1)
        out[name] = {
            "obs": chi_obs,
            "mean": float(chi_null.mean()),
            "sd": float(chi_null.std()),
            "count": int((chi_null >= chi_obs).sum()),
            "k": len(chi_null),
            "p": float((chi_null >= chi_obs).mean()),
        }

    return out


def agreement(tok: Tokens, sel: np.ndarray, first: np.ndarray, dealt: np.ndarray, cache_key: tuple) -> dict:
    """Same dress in pairs of uses of one core in two paragraphs of one folio: FF against FL and LL."""
    if cache_key not in tok.pair_cache:
        tok.pair_cache[cache_key] = pairs_across_paragraphs(tok, sel)

    left, right = tok.pair_cache[cache_key]
    n = len(sel)
    if not len(left):
        empty = summary(0.0, np.zeros(len(dealt)))
        empty.update(
            {
                "ff": 0.0,
                "fl": 0.0,
                "ll": 0.0,
                "n_ff": 0,
                "n_fl": 0,
                "n_ll": 0,
                "obs_ll": 0.0,
                "mean_ll": 0.0,
                "sd_ll": 0.0,
                "z_ll": 0.0,
            }
        )
        return empty

    same = (tok.dress[sel[left]] == tok.dress[sel[right]]).astype(np.float32)
    pairs = sparse.csr_matrix((np.ones(len(left), dtype=np.float32), (left, right)), shape=(n, n))
    matches = sparse.csr_matrix((same, (left, right)), shape=(n, n))
    labels = np.vstack([first[None, :], dealt])

    def rates(matrix_pairs: sparse.csr_matrix, matrix_match: sparse.csr_matrix) -> tuple:
        later = 1.0 - labels
        n_ff = ((matrix_pairs @ labels.T).T * labels).sum(axis=1)
        n_ll = ((matrix_pairs @ later.T).T * later).sum(axis=1)
        m_ff = ((matrix_match @ labels.T).T * labels).sum(axis=1)
        m_ll = ((matrix_match @ later.T).T * later).sum(axis=1)
        n_fl = len(left) - n_ff - n_ll
        m_fl = same.sum() - m_ff - m_ll
        return n_ff, n_fl, n_ll, m_ff, m_fl, m_ll

    n_ff, n_fl, n_ll, m_ff, m_fl, m_ll = rates(pairs, matches)
    ff = m_ff / np.maximum(1, n_ff)
    fl = m_fl / np.maximum(1, n_fl)
    ll = m_ll / np.maximum(1, n_ll)
    out = summary(float(ff[0] - fl[0]), ff[1:] - fl[1:])
    other = summary(float(ff[0] - ll[0]), ff[1:] - ll[1:])
    out.update(
        {
            "ff": float(ff[0]),
            "fl": float(fl[0]),
            "ll": float(ll[0]),
            "n_ff": int(n_ff[0]),
            "n_fl": int(n_fl[0]),
            "n_ll": int(n_ll[0]),
        }
    )
    out.update({"obs_ll": other["obs"], "mean_ll": other["mean"], "sd_ll": other["sd"], "z_ll": other["z"]})
    return out


def pairs_across_paragraphs(tok: Tokens, sel: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    groups = collections.defaultdict(list)
    for local, glob in enumerate(sel):
        groups[(tok.fol[glob], tok.key[glob])].append(local)

    left, right = [], []
    for members in groups.values():
        for i, a in enumerate(members):
            for b in members[i + 1 :]:
                if tok.para[sel[a]] != tok.para[sel[b]]:
                    left.append(a)
                    right.append(b)

    return np.array(left, dtype=int), np.array(right, dtype=int)


def rank_profile(tok: Tokens, core_set: str, level: str, unit: str, n_perms: int, rng: np.random.Generator) -> str:
    sel = np.flatnonzero(tok.judged & tok.in_set(core_set))
    rank = np.minimum(use_ranks(tok, unit, np.ones(tok.n, dtype=bool))[sel], 5)
    dealt = permuted(rank, tok.strata(level)[sel], n_perms, rng)
    parts = []
    for name, feature in (("P o-qo", tok.front_dir), ("E edy/ey-y", tok.end_dir)):
        centred = centre(feature[sel].astype(float), tok.key[sel])
        cells = []
        for k in range(1, 6):
            obs = centred[rank == k].mean()
            null = np.array([centred[row == k].mean() for row in dealt])
            cells.append(
                f"rank {k}{'+' if k == 5 else ''} (n {int((rank == k).sum())}) {100 * (obs - null.mean()):+.1f} pp z {(obs - null.mean()) / max(1e-9, null.std()):+.1f}"
            )

        parts.append(f"{name}: " + ", ".join(cells))

    return " | ".join(parts)


def period_pairs(tok: Tokens, core_set: str, unit: str, n_perms: int, rng: np.random.Generator) -> str:
    """
    Direction free period: inside a unit, same dress of two uses of a core by their rank distance.

    The place is held by the pair: rank distances are dealt among pairs of the same core, the same
    line distance (to 6) and, on one line, the same word distance (to 4).
    """
    sel = np.flatnonzero(tok.judged & tok.in_set(core_set))
    rank = use_ranks(tok, unit, np.ones(tok.n, dtype=bool))
    unit_id = {"para": tok.para, "line": tok.line, "page": tok.fol}[unit]
    groups = collections.defaultdict(list)
    for glob in sel:
        groups[(unit_id[glob], tok.key[glob])].append(glob)

    rows = []
    for members in groups.values():
        for i, a in enumerate(members):
            for b in members[i + 1 :]:
                line_gap = min(6, abs(int(tok.li[b]) - int(tok.li[a])))
                word_gap = min(4, abs(int(tok.wi[b]) - int(tok.wi[a]))) if line_gap == 0 else 9
                gap = min(4, int(rank[b] - rank[a]))
                rows.append((int(tok.key[a]) * 100 + line_gap * 10 + word_gap, gap, int(tok.dress[a] == tok.dress[b])))

    if not rows:
        return "PERIOD pairs: none"

    table = np.array(rows)
    strata, gap, same = table[:, 0], table[:, 1], table[:, 2].astype(float)
    strata = np.unique(strata, return_inverse=True)[1]
    dealt_gap = permuted(gap, strata, n_perms, rng)
    cells = []
    for g in (1, 2, 3, 4):
        obs = same[gap == g].mean() if (gap == g).any() else 0.0
        null = np.array([same[row == g].mean() if (row == g).any() else 0.0 for row in dealt_gap])
        cells.append(
            f"rank gap {g}{'+' if g == 4 else ''} (n {int((gap == g).sum())}) same dress {100 * obs:.1f} % dealt {100 * null.mean():.1f} +- {100 * null.std():.1f}"
        )

    return "PERIOD pairs at a held line distance: " + "; ".join(cells)


def split_contrasts(tok: Tokens, core_set: str, level: str, n_perms: int, rng: np.random.Generator) -> dict:
    """Where the counter goes back: tokens that are first in one unit, split by being first in another."""
    everything = np.ones(tok.n, dtype=bool)
    ranks = {unit: use_ranks(tok, unit, everything) for unit in ("para", "line", "page")}
    base = tok.judged & tok.in_set(core_set)
    cases = {
        "first in paragraph: first on page against seen in an earlier paragraph": (
            base & (ranks["para"] == 1),
            ranks["page"] == 1,
        ),
        "later in paragraph: first on its line against later on its line": (
            base & (ranks["para"] > 1),
            ranks["line"] == 1,
        ),
        "first on its line: first in paragraph against later in paragraph": (
            base & (ranks["line"] == 1),
            ranks["para"] == 1,
        ),
    }
    return {name: cut(tok, mask, label, tok.strata(level), n_perms, rng) for name, (mask, label) in cases.items()}


def cut(
    tok: Tokens, mask: np.ndarray, label: np.ndarray, strata: np.ndarray, n_perms: int, rng: np.random.Generator
) -> dict:
    """The order contrasts for any set of tokens, any label and any strata (all given over all tokens)."""
    sel = np.flatnonzero(mask)
    first = label[sel].astype(np.float32)
    cells = np.unique(strata[sel], return_inverse=True)[1]
    dealt = permuted(first, cells, n_perms, rng)
    res = stratum_counts(first, cells)
    res.update(contrasts(tok, sel, first, dealt))
    return res


def follow_up(reading: str, text: Text, meta: dict, n_perms: int, rng: np.random.Generator) -> None:
    """
    Three cuts added AFTER the first run on the text (post hoc), each with the place it was missing.

    F1: the page as the unit left an ending effect; the paragraph's place on the page is now held.
    F2: the line as the unit left a front effect; the word's place in the line is now held.
    F3: rare cores only: tokens with the front `o` or `qo`, and first uses against far returns
    (three or more lines below the first use). Controls: a text with the dress set by the paragraph's
    place on the page (d2), by the word's place in the line (w2), and a use counter (a2), strength 0.5.
    """
    print(
        f"\n=== FOLLOW-UP (post hoc, after the first run on the text) {reading.upper()}, level {AXIS_LEVEL} plus the named place ==="
    )
    py_rng = random.Random(SEED + 77 + (reading == "it"))
    base = deal_dresses(text, py_rng)
    texts = {"manuscript": text}
    for kind in ("d2", "w2", "a2"):
        texts[f"plant {kind} 0.5"] = plant(base, kind, 0.5, py_rng)[0]

    for name, body in texts.items():
        tok = tokenize(body, meta, "core")
        everything = np.ones(tok.n, dtype=bool)
        ranks = {unit: use_ranks(tok, unit, everything) for unit in ("para", "line", "page")}
        first_para = np.zeros(int(tok.fol.max()) + 1, dtype=np.int64) + tok.n
        np.minimum.at(first_para, tok.fol, tok.para)
        para_on_page = np.minimum(tok.para - first_para[tok.fol], 5)
        first_line = np.zeros(tok.n, dtype=np.int64)
        seen: dict[tuple[int, int], int] = {}
        for i in range(tok.n):
            first_line[i] = seen.setdefault((int(tok.para[i]), int(tok.key[i])), int(tok.li[i]))

        for core_set in ("ALL", "NON5"):
            base_mask = tok.judged & tok.in_set(core_set)
            cuts = {
                "F1 first in paragraph, first on page against seen in an earlier paragraph": (
                    base_mask & (ranks["para"] == 1),
                    ranks["page"] == 1,
                    (),
                ),
                "F1 the same, paragraph's place on the page held": (
                    base_mask & (ranks["para"] == 1),
                    ranks["page"] == 1,
                    (para_on_page,),
                ),
                "F2 first on its line against later on its line": (base_mask, ranks["line"] == 1, ()),
                "F2 the same, word's place in the line held": (base_mask, ranks["line"] == 1, (np.minimum(tok.wi, 8),)),
            }
            for label, (mask, first, extra) in cuts.items():
                res = cut(tok, mask, first, tok.strata(AXIS_LEVEL, extra), n_perms, rng)
                print(f"  {reading.upper()} {name:14s} {core_set:6s} {label}: {describe(res)}")

        rare = tok.judged & tok.in_set("V4KEEP")
        o_or_qo = tok.front_dir != 0
        far = (ranks["para"] == 1) | (tok.li - first_line >= 3)
        for level in ("L0", "L1", "L2"):
            res = cut(tok, rare & o_or_qo, ranks["para"] == 1, tok.strata(level), n_perms, rng)
            print(
                f"  {reading.upper()} {name:14s} V4KEEP F3 only fronts `o` and `qo`, first against later, {level}: {describe(res)}"
            )
            res = cut(tok, rare & far, ranks["para"] == 1, tok.strata(level), n_perms, rng)
            print(
                f"  {reading.upper()} {name:14s} V4KEEP F3 first against returns 3+ lines below the first use, {level}: {describe(res)}"
            )


def blind_prediction(tok: Tokens, core_set: str, level: str, n_perms: int, rng: np.random.Generator) -> list[str]:
    """
    Tables core x class -> commonest dress, learnt on one half of the folios and judged on the other.

    The class is the copy the machine expects: the use rank (counter of 2, of 4, first against later),
    the band of the line (2, 4), the parity of the line, or nothing. Ranks dealt at a held place give
    the null for the machines that read the counter.
    """
    sel = np.flatnonzero(tok.judged & tok.in_set(core_set))
    rank = use_ranks(tok, "para", np.ones(tok.n, dtype=bool))[sel]
    odd = tok.in_subset("ODD")[sel]
    depth = tok.li[sel] / tok.nl[sel]
    classes = {
        "core only": np.zeros(len(sel), dtype=int),
        "line band 2": (2 * depth).astype(int),
        "line band 4": (4 * depth).astype(int),
        "line parity": tok.li[sel] % 2,
    }
    by_rank = {
        "counter 2": lambda r: (r - 1) % 2,
        "counter 4": lambda r: (r - 1) % 4,
        "first/later": lambda r: np.minimum(r, 2) - 1,
    }
    channels = {"P": tok.front[sel], "E": tok.end[sel], "PE": tok.dress[sel]}
    key = tok.key[sel]

    def hits(cls: np.ndarray) -> list[int]:
        return [table_hits(key, cls, codes, odd) + table_hits(key, cls, codes, ~odd) for codes in channels.values()]

    lines = [f"judged tokens {len(sel)}"]
    for name, cls in classes.items():
        lines.append(f"{name:12s} hits P / E / PE: " + " / ".join(str(h) for h in hits(cls)))

    dealt = permuted(rank, tok.strata(level)[sel], n_perms, rng)
    for name, to_class in by_rank.items():
        obs = hits(to_class(rank))
        null = np.array([hits(to_class(row)) for row in dealt])
        cells = [
            f"{o} (dealt ranks {m:.1f} +- {s:.1f}, z {(o - m) / max(1e-9, s):+.1f})"
            for o, m, s in zip(obs, null.mean(axis=0), null.std(axis=0))
        ]
        lines.append(f"{name:12s} hits P / E / PE: " + " / ".join(cells))

    return lines


def table_hits(key: np.ndarray, cls: np.ndarray, codes: np.ndarray, train: np.ndarray) -> int:
    cell = key.astype(np.int64) * 8 + cls
    width = int(codes.max()) + 1
    test = ~train
    guess = look_up(cell[test], *commonest(cell[train], codes[train], width))
    fallback = look_up(cls[test].astype(np.int64), *commonest(cls[train].astype(np.int64), codes[train], width))
    guess = np.where(guess >= 0, guess, fallback)
    return int((guess == codes[test]).sum())


def commonest(cell: np.ndarray, codes: np.ndarray, width: int) -> tuple[np.ndarray, np.ndarray]:
    """For every cell its commonest code, as two aligned arrays sorted by cell."""
    pairs, counts = np.unique(cell * width + codes, return_counts=True)
    cells = pairs // width
    order = np.lexsort((counts, cells))
    cells = cells[order]
    last = np.append(cells[1:] != cells[:-1], True)
    return cells[last], (pairs[order] % width)[last]


def look_up(wanted: np.ndarray, cells: np.ndarray, codes: np.ndarray) -> np.ndarray:
    if not len(cells):
        return np.full(len(wanted), -1)

    at = np.minimum(np.searchsorted(cells, wanted), len(cells) - 1)
    return np.where(cells[at] == wanted, codes[at], -1)


def stratum_counts(first: np.ndarray, strata: np.ndarray) -> dict:
    n_first = np.bincount(strata, weights=first.astype(float))
    n_all = np.bincount(strata).astype(float)
    mixed = (n_first > 0) & (n_first < n_all)
    return {
        "n_first": int(first.sum()),
        "n_later": int((1 - first).sum()),
        "informative": int(n_all[mixed].sum()),
        "min_side": int(np.minimum(n_first, n_all - n_first)[mixed].sum()),
    }


def summary(obs: float, null: np.ndarray) -> dict:
    mean = float(null.mean())
    sd = float(null.std())
    count = int((np.abs(null - mean) >= abs(obs - mean) - 1e-12).sum())
    return {
        "obs": obs,
        "mean": mean,
        "sd": sd,
        "z": (obs - mean) / max(1e-9, sd),
        "count": count,
        "k": len(null),
        "p": count / max(1, len(null)),
    }


def permuted(values: np.ndarray, strata: np.ndarray, n_perms: int, rng: np.random.Generator) -> np.ndarray:
    """Deal `values` among the members of each stratum, `n_perms` times; one deal per row."""
    shared = np.flatnonzero(np.bincount(strata)[strata] > 1)
    cells = strata[shared].astype(float)
    ordered = values[shared][np.argsort(cells, kind="stable")]
    out = np.tile(values, (n_perms, 1))
    for row in range(n_perms):
        out[row, shared[np.argsort(cells + rng.random(len(shared)))]] = ordered

    return out


def centre(feature: np.ndarray, key: np.ndarray) -> np.ndarray:
    total = np.bincount(key, weights=feature)
    count = np.bincount(key)
    return feature - (total / np.maximum(1, count))[key]


def one_hot(codes: np.ndarray, top: int) -> np.ndarray:
    common = [code for code, _ in collections.Counter(codes.tolist()).most_common(top)]
    matrix = np.zeros((len(codes), len(common) + 1))
    column = {code: i for i, code in enumerate(common)}
    for row, code in enumerate(codes.tolist()):
        matrix[row, column.get(code, len(common))] = 1.0

    return matrix


def use_ranks(tok: Tokens, unit: str, counted: np.ndarray) -> np.ndarray:
    """Rank of every token among the uses of its key inside the unit (1 = first use; 0 = not counted)."""
    unit_id = {"para": tok.para, "line": tok.line, "page": tok.fol}[unit]
    rank = np.zeros(tok.n, dtype=int)
    seen: dict[tuple[int, int], int] = {}
    for i in np.flatnonzero(counted):
        cell = (int(unit_id[i]), int(tok.key[i]))
        seen[cell] = seen.get(cell, 0) + 1
        rank[i] = seen[cell]

    return rank


def tokenize(text: Text, meta: dict, identity: str) -> Tokens:
    """
    Turn a text (folio -> paragraphs -> lines -> words) into arrays, one row per word.

    Args:
        text: The manuscript or a planted text, in Neon's shape.
        meta: Folio -> section and hand.
        identity: What counts as the same thing coming back: `core` (V4), `body` (core + ending), `stem`.
    """
    codes = collections.defaultdict(dict)

    def code(kind: str, value) -> int:
        return codes[kind].setdefault(value, len(codes[kind]))

    rows = []
    para_id = line_id = 0
    for fol_index, fol in enumerate(sorted(text)):
        for para in text[fol]:
            for li, line in enumerate(para):
                for wi, word in enumerate(line):
                    front, key, end = split_word(word, identity)
                    rows.append(
                        (
                            fol_index,
                            code("sec", meta[fol]["section"]),
                            code("hand", meta[fol]["hand"]),
                            para_id,
                            line_id,
                            li,
                            len(para),
                            wi,
                            len(line),
                            code("prev", line[wi - 1][-1] if wi else ""),
                            code("front", front),
                            code("end", end),
                            code("key", key),
                            code("dress", (front, end)),
                            (front == "o") - (front == "qo"),
                            (end in ("edy", "ey")) - (end == "y"),
                        )
                    )
                line_id += 1
            para_id += 1

    return Tokens(np.array(rows, dtype=np.int64), {kind: dict(table) for kind, table in codes.items()})


def split_word(word: str, identity: str) -> tuple[str, str, str]:
    if identity == "stem" and SPLIT == "old":
        stem, end = neon.stem_and_end_b(word)
        body = neon.body_key(word)
        return word[: len(word) - len(body)], stem, end

    if identity == "stem":
        return split_pme(word)

    front, middle, end = split_pme(word)
    if identity == "body":
        return front, fold_e(middle) + "|" + end, end

    return front, fold_e(middle), end


def split_pme(word: str) -> tuple[str, str, str]:
    """Front, middle, ending of a word by the split chosen for the run (`--split`)."""
    if (SPLIT, word) not in SPLIT_CACHE:
        SPLIT_CACHE[(SPLIT, word)] = SPLITS[SPLIT](word)

    return SPLIT_CACHE[(SPLIT, word)]


def fold_e(middle: str) -> str:
    return re.sub(r"e+", "e", middle)


def text_middles(text: Text) -> dict[str, list[list[list[str]]]]:
    return {fol: [[[split_pme(w)[1] for w in line] for line in para] for para in paras] for fol, paras in text.items()}


def build_copies(text: Text, n_copies: int) -> dict[str, list[Dress]]:
    """
    Table core -> up to `n_copies` dresses, in one order for all cores (`o` first, `qo` last; `edy`
    first, `y` last). A dress enters the table only when the standard split reads it back from every
    middle of the core, so a written word has one reading and the reader is the split itself.
    """
    fronts = collections.defaultdict(collections.Counter)
    ends = collections.defaultdict(collections.Counter)
    joint = collections.defaultdict(collections.Counter)
    middles = collections.defaultdict(set)
    for paras in text.values():
        for para in paras:
            for line in para:
                for word in line:
                    front, middle, end = split_pme(word)
                    core = fold_e(middle)
                    fronts[core][front] += 1
                    ends[core][end] += 1
                    joint[core][(front, end)] += 1
                    middles[core].add(middle)

    copies: dict[str, list[Dress]] = {}
    for core in sorted(joint):
        top_fronts = sorted([f for f, _ in fronts[core].most_common(n_copies)], key=FRONT_ORDER.index)
        top_ends = sorted([e for e, _ in ends[core].most_common(n_copies)], key=END_ORDER.index)
        wanted = [
            (top_fronts[min(k, len(top_fronts) - 1)], top_ends[min(k, len(top_ends) - 1)]) for k in range(n_copies)
        ]
        wanted += [dress for dress, _ in joint[core].most_common()]
        chosen: list[Dress] = []
        for front, end in wanted:
            if len(chosen) == n_copies or (front, end) in chosen:
                continue

            if all(split_pme(front + middle + end) == (front, middle, end) for middle in middles[core]):
                chosen.append((front, end))

        if not chosen:
            raise ValueError(f"core {core}: no dress is read back from all its middles {sorted(middles[core])}")

        copies[core] = chosen

    return copies


def deal_dresses(text: Text, rng: random.Random) -> Text:
    """Base of the plants: cores stay in place, dresses are dealt among the uses of one core in a folio."""
    out: Text = {}
    for fol, paras in text.items():
        pool = collections.defaultdict(list)
        for para in paras:
            for line in para:
                for word in line:
                    front, middle, end = split_pme(word)
                    pool[fold_e(middle)].append((front, end))

        for dresses in pool.values():
            rng.shuffle(dresses)

        new_paras = []
        for para in paras:
            new_para = []
            for line in para:
                new_line = []
                for word in line:
                    _, middle, _ = split_pme(word)
                    front, end = pool[fold_e(middle)].pop()
                    new_line.append(front + middle + end)
                new_para.append(new_line)
            new_paras.append(new_para)
        out[fol] = new_paras

    return out


def plant(base: Text, kind: str, strength: float, rng: random.Random) -> tuple[Text, float]:
    """
    Write a planted text over the base.

    Args:
        base: Text with dealt dresses.
        kind: `a2`/`a4` use counter of 2/4 copies, `b2`/`b4` copy by the band of the line in the
            paragraph, `c2` copy by the parity of the line; for the follow-up `d2` copy by the place of
            the paragraph on the page and `w2` copy by the place of the word in the line.
        strength: Share of words that take the dress the rule gives; the rest keep the base dress.
        rng: Random generator.

    Returns:
        The planted text and the share of rule-written words that the standard split reads back with
        the planted dress.
    """
    n_copies = int(kind[1])
    copies = build_copies(base, n_copies)
    counter = UseCounter(copies, "para")
    out: Text = {}
    written = kept = 0
    for fol, paras in base.items():
        new_paras = []
        for pi, para in enumerate(paras):
            middles = [[split_pme(w)[1] for w in line] for line in para]
            if kind[0] == "a":
                ruled = counter.write(middles)
            else:
                ruled = []
                for li, line in enumerate(middles):
                    by_place = {
                        "b": int(n_copies * li / len(middles)),
                        "c": li % 2,
                        "d": int(n_copies * pi / len(paras)),
                    }
                    ruled.append(
                        [
                            word_of(copies, middle, by_place.get(kind[0], int(n_copies * wi / len(line))))
                            for wi, middle in enumerate(line)
                        ]
                    )

            new_para = []
            for old_line, new_line, mid_line in zip(para, ruled, middles):
                line = []
                for old, new, middle in zip(old_line, new_line, mid_line):
                    if rng.random() < strength:
                        written += 1
                        kept += split_pme(new)[1] == middle
                        line.append(new)
                    else:
                        line.append(old)
                new_para.append(line)
            new_paras.append(new_para)
        out[fol] = new_paras

    return out, kept / max(1, written)


def word_of(copies: dict[str, list[Dress]], middle: str, index: int) -> str:
    dresses = copies[fold_e(middle)]
    front, end = dresses[index % len(dresses)]
    return front + middle + end


class UseCounter:
    """
    The hand takes the copies of a core in turn: the k-th use in the unit is written with copy k.

    The plaintext of a paragraph is its lines of middles; the counters go back to the first copy at the
    start of every paragraph (`reset="para"`) or of every line (`reset="line"`).
    """

    def __init__(self, copies: dict[str, list[Dress]], reset: str) -> None:
        self.copies = copies
        self.reset = reset

    def write(self, para: list[list[str]]) -> list[list[str]]:
        out = []
        used: collections.Counter = collections.Counter()
        for line in para:
            if self.reset == "line":
                used.clear()

            words = []
            for middle in line:
                core = fold_e(middle)
                index = used[core] % len(self.copies[core])
                front, end = self.copies[core][index]
                used[core] += 1
                words.append(front + middle + end)
            out.append(words)

        return out

    def read(self, para: list[list[str]]) -> list[list[str]]:
        out = []
        used: collections.Counter = collections.Counter()
        for line in para:
            if self.reset == "line":
                used.clear()

            middles = []
            for word in line:
                front, middle, end = split_pme(word)
                core = fold_e(middle)
                if (front, end) not in self.copies.get(core, ()):
                    raise ValueError(f"{word}: `{front}|{end}` is no copy of the core {core}")

                if self.copies[core].index((front, end)) != used[core] % len(self.copies[core]):
                    raise ValueError(f"{word}: the copy of {core} does not follow the counter ({used[core]})")

                used[core] += 1
                middles.append(middle)
            out.append(middles)

        return out


@dataclass
class Tokens:
    """One row per word: where it stands and how it is dressed; columns as built in `tokenize`."""

    rows: np.ndarray
    codes: dict[str, dict]

    def __post_init__(self) -> None:
        names = (
            "fol",
            "sec",
            "hand",
            "para",
            "line",
            "li",
            "nl",
            "wi",
            "nw",
            "prev",
            "front",
            "end",
            "key",
            "dress",
            "front_dir",
            "end_dir",
        )
        for column, name in enumerate(names):
            setattr(self, name, self.rows[:, column])

        self.n = len(self.rows)
        self.pair_cache: dict = {}
        self.judged = (self.li >= 1) & (self.wi >= 1) & (self.wi <= self.nw - 2)
        counts = np.bincount(self.key)
        order = np.argsort(-counts, kind="stable")
        self.top5 = np.isin(self.key, order[:5])
        self.v4keep = ~np.isin(self.key, order[:30]) & (counts[self.key] >= 2)

    def in_set(self, core_set: str) -> np.ndarray:
        if core_set == "ALL":
            return np.ones(self.n, dtype=bool)

        return ~self.top5 if core_set == "NON5" else self.v4keep

    def in_subset(self, subset: str) -> np.ndarray:
        if not subset:
            return np.ones(self.n, dtype=bool)

        if subset in ("ODD", "EVEN"):
            return (self.fol % 2 == 0) == (subset == "ODD")

        kind = "hand" if subset in self.codes["hand"] else "sec"
        return self.rows[:, 2 if kind == "hand" else 1] == self.codes[kind].get(subset, -1)

    def strata(self, level: str, extra: tuple = ()) -> np.ndarray:
        third = np.minimum(2, (3 * (self.li - 1)) // np.maximum(1, self.nl - 1))
        place = np.minimum(2, (3 * (self.wi - 1)) // np.maximum(1, self.nw - 2))
        line = np.minimum(self.li, 6)
        last = (self.li == self.nl - 1).astype(int)
        parts = {
            "L0": (self.key, third),
            "LF": (self.key, self.fol, third),
            "L1": (self.key, line, last),
            "L2": (self.key, line, last, self.prev),
            "L3": (self.key, self.li, np.minimum(self.nl - 1 - self.li, 3), self.prev),
            "L4": (self.key, self.sec, line, last, place, self.prev),
            "L5": (self.key, self.fol, line, last, place, self.prev),
        }[level]
        combined = np.zeros(self.n, dtype=np.int64)
        for part in parts + tuple(extra):
            combined = combined * (int(part.max()) + 2) + part

        return np.unique(combined, return_inverse=True)[1]


if __name__ == "__main__":
    main()
