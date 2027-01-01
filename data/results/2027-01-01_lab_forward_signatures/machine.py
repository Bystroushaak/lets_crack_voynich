"""
The drawn wheel f57v run forward: which hand writes a text that behaves like Currier B, whatever its words?

Question (theory 8 of fable_astrolab, 1 Jan 2027; not RemoteFox's): every machine on the drawn wheel was judged by
how many words of the book it writes, and the drawn wheel cannot win that: it has no `edy` and no bench with a
gallows. If f57v draws another configuration of the same device, the vocabulary need not match, the behaviour must.
The claim: a hand whose piece depends also on where the other turning disc was left (a knife between the two turning
discs) makes a seam out of any input, a tie of the end of a word to the start of the next, one step long and one way
only; a hand whose piece depends on the disc just set alone makes none.

Machines (writers only, imported; inscriptions, angles and marks are constants of the drawn f57v from box.wheel):
  dt.disc, dt.kind, dt.letter   dial_table: the dial of disc 3 or 4 on a sign of the row, the knife against the
                                standing rings; the three tables of the hand that run fitted (stored there).
  dc.best                       dial_count: the sign also gives the count; the best program on the clean prose.
  ss.thread                     self_setting: a free thread, a word of two pieces (head of ring 1, tail of the disc).
  kb.mixed<N>                   knife_between: a table a reader can read (17 + 17 letters, prefix code, a line in a
                                gap takes the nearer item), at least N cells cut between the two turning discs.
  kb.one.<s>, kb.cell.<s>       knife_between without a reader: one knife between the discs per disc, or a knife
                                between the discs for every cell, drawn at random (command `tables`, stored here).
  rotor                         r2r4_rotor of opus_astrolab (rings 1 + 4): judged forward before, fell on its state.
A step: the disc in turn is set with its dial on a copy of the letter's sign and the piece its cell cuts there is
copied; a letter whose cell cuts nothing is silent. dial_table and dial_count begin every word with the table's
first disc; knife_between takes the discs in turn all along the text. A word is 1, 2 or 3 written pieces.
Axes: the copy of the sign (`first`: the lowest quarter that cuts, `random`, `alternate`: the next quarter at every
step of the disc, `nearest`: the least turn from where the disc stands) x 1, 2, 3 pieces a word.
Input (17 letters on the 17 places of the row; text 0 in the order of the row, the others by a drawn order):
  latin     Egerton 747, Trotula, De Balneis folded to 17 letters, the stream cut into words by the hand;
  shuffled  the same letters in a random order;
  uniform   letters drawn evenly.
Text: the line lengths of the Currier B prose (ZL) and of the clean pages f66r + f85r1; 5 texts a cell.
Measure (no word of the book is counted; B measured by the same code):
  1 seam     I(last unit of a word; first unit of the next) in a line, and the other way I(first unit; last unit of
             the next), each above the same text with the words of every line shuffled; units of the canon (`ch`,
             `sh`, `qo`, the family of `a` whole), beside them single glyphs as the lab's number +0.223 b was taken;
  2 lag 2    the same two words on;
  3 AA, ABA  a word repeated at once, and after one other word, against the shuffled lines;
  4 slots    I(P;M), I(M;E), I(P;E) of the canonical split (neon_astrolab's canon_pme_split);
  5 ends     the share of the four commonest last glyphs and their entropy;
  6 (not judged) TTR over 1000 words, hapax share of types, h2.
Nulls, the same code: the words of every line shuffled; the state cut (`blind`: a knife-between hand looks up its
piece with the other disc on a random place); letters shuffled against Latin; the same hand on 100 wheels with the
items of rings 1, 3, 4 dealt among places of items of the same length (box.wheel.dealt_items, matched).
Added after the first run on the drawn wheel (the prediction below was not touched): the cells judged on the dealt
wheels were picked where the drawn wheel showed a seam; `own` gives every dealt wheel a readable table of its own by
the same solver, and the drawn wheel further tables by other draws of it, because the readable tables of this run
were picked on the drawn wheel and the same table is not a readable one on a dealt wheel.
Check: on B the gauge must return the lab's numbers (seam about +0.22 b, about 15 times the other way, lag 2 nil,
AA 0.92 %) and nil on B with its lines shuffled; mutual_bits and h2 must equal neon_astrolab's mi_bits and char_h2.
A text has room for B's seam only if min(H(last unit), H(first unit)) is at least 0.223 b; below that the cell is
"no room", not a nil. A seam is called when its excess is at least 20 mbit and 3 sd of the shuffles.
The forward writer must write what knife_between's own writer writes, and its reader must read it back.

Expected before the run (written 1 Jan 2027 before the first forward text; letters independent, so by the shape of
the machine alone):
  kb.one, kb.cell  a piece is F(place set, place the other disc was left on). With 2 or 3 pieces a word the last
                   piece of a word and the first of the next share one place and nothing else: a seam forward, nil
                   the other way and nil at lag 2, from uniform letters as from Latin; 50 to 300 mbit. With 1 piece
                   a word the whole words are tied: the seam runs both ways (one side at most 3 times the other)
                   and whole items held for a few places repeat: AA far above the shuffled lines.
  kb.mixed<N>      the same shape, thinner: only N of 34 cells see the state and they copy whole items: 5 to 40
                   mbit forward at 2 and 3 pieces, under a fifth of B.
  blind            every knife-between seam falls to nil.
  dt.*, dc.best    no seam from uniform or shuffled letters with `first` and `random` copies; Latin gives under
                   30 mbit and it goes with the letters shuffled. `nearest` carries the place of a disc to its own
                   next step: at 1 piece a word (always the first disc) a tie of whole words both ways and at lag
                   2; at 2 pieces nothing end -> start. `alternate` is a hidden phase: ties both ways at every lag.
  ss.thread        no seam with `random`; `nearest` ties both ways.
  rotor            a strong tie both ways and at lag 2 (the turn walks slowly): falls on point 2, as it did.
  wheels           the seam of a knife-between hand is the same on the dealt wheels (the drawn one inside their
                   range): it is the hand's, not the drawing's.
  points 4 to 6    every hand far from B (tens to hundreds of types, ends spread over many glyphs): not judged.
So the narrow claim should hold at 2 and 3 pieces a word with the copy held or drawn, and fail in two places: at 1
piece a word the seam is two-sided, and a carried copy (`nearest`, `alternate`) ties words without any knife
between discs.
Merged: hands write signs of the wheel; a piece with a sign the clean prose never writes (`v`, the numbered marks)
is no piece. The gauge reads `ch`, `sh`, `qo` and the family of `a` as one unit each; a gallows inside a bench after
a bench is undone as neon_astrolab's split does.

Run from the repository root: python3 -B
data/results/2027-01-01_lab_forward_signatures/machine.py gauge
"""

from __future__ import annotations

import sys
import json
import math
import bisect
import random
import argparse
import itertools
import statistics
import collections
import importlib.util
import multiprocessing
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass
from collections.abc import Iterator
from concurrent.futures import ProcessPoolExecutor

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
HERE = Path(__file__).resolve().parent
MACHINES = {
    "dial_table": "../2026-12-31_lab_dial_table/machine.py",
    "knife_between": "../2026-12-31_lab_knife_between/machine.py",
    "self_setting": "../2027-01-01_lab_self_setting/machine.py",
    "dial_count": "../2027-01-01_lab_dial_count/machine.py",
    "rotor": "../2026-12-27_lab_r2r4_rotor/machine.py",
    "gauges": "../2027-01-01_lab_em_seam_anatomy_and_chain_pme/machine.py",
}
DISCS = (3, 4)
PLACES = 68
SIGNS = 17
QUARTERS = 4
FIRST = "first"
RANDOM = "random"
ALTERNATE = "alternate"
NEAREST = "nearest"
ANY = "any"
COPIES = (FIRST, RANDOM, ALTERNATE, NEAREST)
LATIN = "latin"
SHUFFLED = "shuffled"
UNIFORM = "uniform"
LETTERS = (LATIN, SHUFFLED, UNIFORM)
PROSE = "prose"
CLEAN = "clean"
STEPS = (1, 2, 3)
DT_TABLES = ("disc", "kind", "letter")
DC_BEST = ("@171; r2:64 on ring 3", "x r2:22 on ring 4")
MIXED_STATEFUL = (6, 10, 14)
RAW_SEEDS = (1, 2)
LEAST_COVER = 0.3
SEGMENT = 200_000
MOST_SILENT = 100_000
B_SEAM = 0.223
LEAST_SEAM = 0.020
SIDED = 5.0
SLOTS = ("first", "last", "first_glyph", "last_glyph", "p", "m", "e")
SHOWN_LINES = 10
DEALT_HANDS = "kb,rotor,dt.letter"

Word = tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("tables", "gauge", "drawn", "wheels", "own", "trace"))
    parser.add_argument("--hands", help="only the hands whose name begins with one of these, comma separated")
    parser.add_argument("--texts", type=int, default=5, help="texts written per cell")
    parser.add_argument("--shuffles", type=int, default=2, help="shuffles of the lines per text")
    parser.add_argument("--processes", type=int, default=2)
    parser.add_argument("--wheels", type=int, default=100, help="wheels: dealt wheels")
    parser.add_argument("--seconds", type=float, default=60.0, help="tables, own: the solver's time per table")
    parser.add_argument("--drawn", type=int, default=0, help="own: further readable tables on the drawn wheel")
    parser.add_argument("--letters", default=UNIFORM, choices=LETTERS, help="trace: the input")
    parser.add_argument("--copy", default=RANDOM, choices=(*COPIES, ANY), help="trace: the copy of the sign")
    parser.add_argument("--steps", type=int, default=2, help="trace: pieces a word")
    parser.add_argument("--lines", type=int, default=3, help="trace: lines shown step by step")
    parser.add_argument("--plain", action="store_true", help="trace: the lines alone, without their steps")
    args = parser.parse_args()

    commands = {
        "tables": show_tables,
        "gauge": show_gauge,
        "drawn": show_drawn,
        "wheels": show_wheels,
        "own": show_own,
        "trace": show_trace,
    }
    commands[args.command](args)


def show_gauge(args: argparse.Namespace) -> None:
    """The check of the gauge: Currier B by the same code, B with its lines shuffled, the clean pages."""
    gauges = machine("gauges")
    gauges.run_canonical_unit_tests()
    lexicon = Lexicon()
    rng = np.random.default_rng(1)
    texts = {f"B {reading}": b_lines(reading) for reading in ("zl", "it")}
    mixer = random.Random(7)
    texts["B zl, lines shuffled"] = [mixer.sample(line, len(line)) for line in texts["B zl"]]
    texts["clean pages f66r + f85r1"] = clean_lines()
    texts["clean pages, lines shuffled"] = [mixer.sample(line, len(line)) for line in texts["clean pages f66r + f85r1"]]
    print(f"== gauge: the texts of the book by the code that judges the hands ({args.shuffles * 10} shuffles each)")
    print(HEAD)
    for name, lines in texts.items():
        numbers = measured(lines, lexicon, rng, args.shuffles * 10)
        print(shown_row(name, summed([numbers])))
        print(
            f"      single glyphs: seam {1000 * numbers['fwd_glyph']:+.1f} back {1000 * numbers['back_glyph']:+.1f}"
            f" (raw {1000 * numbers['raw_fwd_glyph']:.1f} / {1000 * numbers['raw_back_glyph']:.1f}, ratio of the raw"
            f" {numbers['raw_fwd_glyph'] / max(0.0005, numbers['raw_back_glyph']):.1f}); canon units raw"
            f" {1000 * numbers['raw_fwd']:.1f} / {1000 * numbers['raw_back']:.1f}; H(E slot) {numbers['h_e']:.2f} b;"
            f" words {numbers['words']:.0f}"
        )

    check_against_neon(texts["B zl"], lexicon)
    seam = texts["B zl"]
    after = collections.Counter((a[-1], b[0] == "q") for line in seam for a, b in itertools.pairwise(line))
    shares = {end: after[end, True] / (after[end, True] + after[end, False]) for end in "yrln"}
    print("  the place in the text: after -y the next word begins with q- in", shown_shares(shares))


def check_against_neon(lines: list[list[str]], lexicon: Lexicon) -> None:
    """mutual_bits and weighted h2 against neon_astrolab's mi_bits, eval_ep_asym and char_h2 on the same words."""
    gauges = machine("gauges")
    words = [word for line in lines for word in line]
    ids = lexicon.ids(words)
    columns = lexicon.columns()
    rows = np.repeat(np.arange(len(lines)), [len(line) for line in lines])
    near = rows[:-1] == rows[1:]
    mine = mutual_bits(columns["last_glyph"][ids[:-1][near]], columns["first_glyph"][ids[1:][near]])
    theirs, _, ratio = gauges.eval_ep_asym({"all": [lines]})
    assert abs(1000 * mine - theirs) < 1e-6, (mine, theirs)
    split = [gauges.canon_pme_split(word) for word in words]
    assert abs(mutual_bits(columns["m"][ids], columns["e"][ids]) - gauges.mi_bits([(m, e) for _, m, e in split])) < 1e-9
    assert abs(weighted_h2(collections.Counter(words)) - gauges.char_h2(words)) < 1e-9
    print(
        f"  checked: mutual_bits = neon_astrolab's mi_bits (eval_ep_asym {theirs:.1f} mbit, ratio {ratio:.1f}),"
        " weighted h2 = char_h2"
    )


def show_tables(args: argparse.Namespace) -> None:
    """The knife-between hands of this run, found once and stored: readable mixed tables and raw tables."""
    between = machine("knife_between")
    writable = between.written_signs("undone")
    wheel = between.Wheel.cut_out(writable, "mixed", False, True)
    for stateful in MIXED_STATEFUL:
        asked = argparse.Namespace(
            code="prefix", letters=SIGNS, stateful=stateful, seconds=args.seconds, workers=2, seed=stateful
        )
        try:
            table = between.hidden_table(wheel, {disc: 0 for disc in DISCS}, asked, random.Random(stateful))
        except ValueError as error:
            print(f"kb.mixed{stateful}: {error}")
            continue

        between.check_table(wheel, table, "prefix", quiet=True)
        store(f"kb.mixed{stateful}", table.cells)
        print(
            f"kb.mixed{stateful}: a readable table, {table.stateful(wheel)} of {len(table.cells)} cells between the"
            " turning discs (prefix code, both discs held in quarter 1, a line in a gap takes the nearer item)"
        )
        between.show_table(wheel, table)
        check_writer(f"kb.mixed{stateful}", wheel, table)

    parts = {
        disc: [part for part in wheel.between if cover(wheel, part, disc, range(PLACES)) >= LEAST_COVER]
        for disc in DISCS
    }
    print(
        f"raw knives between the discs that cut a piece at {LEAST_COVER:.0%} of the standings or more:",
        {d: len(p) for d, p in parts.items()},
    )
    for seed in RAW_SEEDS:
        rng = random.Random(f"raw.{seed}")
        one = {disc: rng.choice(parts[disc]) for disc in DISCS}
        store(f"kb.one.{seed}", {(disc, letter): one[disc] for disc in DISCS for letter in range(SIGNS)})
        print(f"kb.one.{seed}: " + "; ".join(f"disc {disc}: {one[disc].name}" for disc in DISCS))
        cells = {}
        for disc in DISCS:
            for letter in range(SIGNS):
                fitting = [
                    part
                    for part in wheel.between
                    if cover(wheel, part, disc, range(letter, PLACES, SIGNS)) >= LEAST_COVER
                ]
                cells[disc, letter] = rng.choice(fitting)
        store(f"kb.cell.{seed}", cells)
        print(f"kb.cell.{seed}: {len(set(cells.values()))} different knives and kinds over {len(cells)} cells")


def cover(wheel, part, disc: int, places) -> float:
    """The share of standings (a place of the disc in `places`, any place of the other disc) where the part cuts."""
    cut_at = [wheel.seen(part, disc, place, column) is not None for place in places for column in range(PLACES)]
    return sum(cut_at) / len(cut_at)


def check_writer(name: str, wheel, table) -> None:
    """The forward writer of this run against knife_between's own writer and reader, on random messages."""
    between = machine("knife_between")
    hand = built(name)
    rng = random.Random(name)
    for _ in range(50):
        message = [rng.randrange(SIGNS) for _ in range(30)]
        hand.begin()
        mine = tuple(sign for letter in message for sign in hand.step(letter, FIRST, False, rng))
        theirs = between.written(wheel, table, message, DISCS[0], {disc: 0 for disc in DISCS})
        assert mine == theirs, (message, mine, theirs)
        read = between.readings(wheel, table, theirs, DISCS[0], {disc: 0 for disc in DISCS}, most=2)
        assert read == [tuple(message)], (message, read)
    print("  checked: 50 random messages of 30 letters, this writer = knife_between's writer, its reader reads one way")


def show_drawn(args: argparse.Namespace) -> None:
    """Every hand on the drawn wheel: every cell of the axes, five texts each, and ten lines of what it writes."""
    names = chosen(args.hands)
    jobs = [HandJob(name, None, cells_of(name), args.texts, args.shuffles) for name in names]
    print(
        f"== drawn wheel: {len(names)} hands, {sum(len(job.cells) for job in jobs)} cells, {args.texts} texts a cell,"
        f" {args.shuffles} shuffles a text; numbers are means over the texts, the seam also lowest to highest"
    )
    print(HEAD)
    samples = {}
    for done in in_processes(hand_job, jobs, args.processes, fresh=False):
        print(f"-- {done.name}: {done.described}")
        for cell, summary in done.rows:
            print(shown_row(cell.shown(), summary))
        samples[done.name] = done.sample

    print(f"== what the hands write: the first {SHOWN_LINES} lines of text 0 (latin, copy random, 2 pieces a word)")
    for name in names:
        print(f"-- {name}")
        for line in samples[name]:
            print("    " + " ".join(line))


def show_wheels(args: argparse.Namespace) -> None:
    """The same hands on wheels with the items of rings 1, 3, 4 dealt (matched): is the seam the drawing's?"""
    names = chosen(args.hands or DEALT_HANDS)
    cells = {name: dealt_cells(name) for name in names}
    drawn = hand_jobs(WheelJob(None, cells, args.texts, args.shuffles))
    jobs = [WheelJob(seed, cells, 1, args.shuffles) for seed in range(1, args.wheels + 1)]
    dealt = in_processes(hand_jobs, jobs, args.processes, fresh=True)
    print(
        f"== drawn against {len(dealt)} matched wheels (items of rings 1, 3, 4 dealt among places of items of the"
        f" same length, the marks stay); the same tables of the hand; drawn = mean of {args.texts} texts (lowest to"
        " highest), a dealt wheel = 1 text; seam and lag in mbit above the shuffled lines"
    )
    for name in names:
        for cell, mine in drawn[name]:
            theirs = [dict(found[name])[cell] for found in dealt]
            line = f"  {cell.shown():44}"
            for key, label in (("fwd", "seam"), ("back", "back"), ("lag2", "lag 2")):
                values = [1000 * one[key] for one in theirs]
                line += (
                    f" | {label} drawn {1000 * mine[key]:+6.1f}"
                    + (f" ({1000 * mine['fwd_low']:+.1f} to {1000 * mine['fwd_high']:+.1f})" if key == "fwd" else "")
                    + f", dealt {statistics.mean(values):+6.1f} ({min(values):+.1f} to {max(values):+.1f})"
                )
                if key == "fwd":
                    line += f", as high or higher {sum(1 for value in values if value >= 1000 * mine[key])} of {len(values)}"
            ratios = [one["aa"] / max(one["aa_null"], 1e-4) for one in theirs]
            line += (
                f" | AA over shuffled drawn {mine['aa'] / max(mine['aa_null'], 1e-4):.2f}, dealt"
                f" {statistics.mean(ratios):.2f} ({min(ratios):.2f} to {max(ratios):.2f})"
                f" | types drawn {mine['types']:.0f}, dealt {statistics.mean(one['types'] for one in theirs):.0f}"
            )
            print(line)


def show_own(args: argparse.Namespace) -> None:
    """
    The readable mixed table against dealt wheels that each get a readable table of their own: the table of the
    drawn wheel was picked by the solver as readable there, so the same table on a dealt wheel is the weaker hand.
    """
    cells = [Cell("kb.own", letters, FIRST, 2) for letters in (UNIFORM, LATIN)]
    drawn = {
        name: run_cells(
            built(name), [Cell(name, cell.letters, FIRST, 2) for cell in cells], args.texts, args.shuffles, None
        )[0]
        for name in chosen("kb.mixed")
    }
    seeds = [*range(1, args.wheels + 1), *range(-1, -args.drawn - 1, -1)]
    jobs = [OwnJob(seed, cells, args.texts, args.shuffles, args.seconds) for seed in seeds]
    dealt = in_processes(own_job, jobs, args.processes, fresh=True)
    print(
        f"== a readable table of its own for each of {args.wheels} matched wheels, and {args.drawn} further tables on the"
        " drawn wheel by other draws of the solver (the same solver, prefix code, 17 + 17"
        f" letters, both discs held in quarter 1, a line in a gap takes the nearer item; {args.texts} texts a cell);"
        " seam, back and lag 2 in mbit above the shuffled lines"
    )
    for rows in drawn.values():
        for cell, summary in rows:
            print(f"  drawn {shown_ties(cell, summary)}")
    for job, done in zip(jobs, dealt):
        if done is None:
            print(f"  {wheel_name(job.seed)}: the solver found no readable table in {args.seconds:.0f} s")
            continue

        stateful, rows = done
        for cell, summary in rows:
            print(f"  {wheel_name(job.seed)}, {stateful} cells between the discs: {shown_ties(cell, summary)}")


def wheel_name(seed: int) -> str:
    return f"matched.{seed}" if seed > 0 else f"drawn, draw {-seed} of the solver"


def shown_ties(cell: Cell, summary: dict[str, float]) -> str:
    return (
        f"{cell.shown():28} seam {1000 * summary['fwd']:+6.1f} ({1000 * summary['fwd_low']:+.1f} to"
        f" {1000 * summary['fwd_high']:+.1f}) back {1000 * summary['back']:+5.1f} lag 2 {1000 * summary['lag2']:+5.1f}"
        f" AA/shuffled {100 * summary['aa']:.2f}/{100 * summary['aa_null']:.2f} types {summary['types']:.0f}"
    )


def own_job(job: OwnJob) -> tuple[int, list[tuple[Cell, dict[str, float]]]] | None:
    """
    One wheel (dealt by a seed above zero, the drawn one below): the solver's readable table on it (10 cells
    between the discs, or 6), then its forward texts.
    """
    if job.seed > 0:
        from box.wheel import dealt_items

        dealt_items.install(job.seed, matched=True)
    between = machine("knife_between")
    wheel = between.Wheel.cut_out(between.written_signs("undone"), "mixed", False, True)
    for stateful in MIXED_STATEFUL[1::-1]:
        asked = argparse.Namespace(
            code="prefix", letters=SIGNS, stateful=stateful, seconds=job.seconds, workers=1, seed=abs(job.seed)
        )
        try:
            table = between.hidden_table(wheel, {disc: 0 for disc in DISCS}, asked, random.Random(job.seed))
        except ValueError:
            continue

        between.check_table(wheel, table, "prefix", quiet=True)
        kept = {"cells": [[disc, letter, part.as_list()] for (disc, letter), part in sorted(table.cells.items())]}
        hand = dial_hand("kb.own", kept, by_word=False, nearest=True)
        return table.stateful(wheel), run_cells(hand, job.cells, job.texts, job.shuffles, max(job.seed, 0))[0]

    return None


def show_trace(args: argparse.Namespace) -> None:
    """Lines of one hand step by step on the items of the wheel: where the end of a word and the next start come from."""
    for name in chosen(args.hands):
        hand = built(name)
        cell = Cell(name, args.letters, args.copy, args.steps)
        rng = random.Random(f"{cell.shown()}.0")
        hand.begin()
        hand.trace = []
        letters = letters_of(cell.letters, 0, rng)
        print(f"== trace: {cell.shown()}; {hand.described}")
        for length in shape_of(PROSE)[: args.lines]:
            words = [written_word(hand, letters, cell, rng) for _ in range(length)]
            print("  " + " ".join(words))
            if args.plain:
                continue

            for word, steps in zip(words, hand.trace[-length:]):
                print(f"    {word}")
                for step in steps:
                    print(f"      {hand.shown_step(step)}")


def chosen(only: str | None) -> list[str]:
    """
    Raises:
        ValueError: No hand of this run begins with a given name.
    """
    names = hand_names()
    if not only:
        return names

    kept = [name for name in names if any(name.startswith(begin) for begin in only.split(","))]
    if not kept:
        raise ValueError(f"no hand begins with {only!r}; the hands: {', '.join(names)}")
    return kept


def hand_names() -> list[str]:
    stored = sorted(path.stem for path in (HERE / "tables").glob("kb.*.json"))
    mixed = sorted((name for name in stored if name.startswith("kb.mixed")), key=lambda name: int(name[8:]))
    raw = [name for name in stored if not name.startswith("kb.mixed")]
    return [*(f"dt.{table}" for table in DT_TABLES), "dc.best", "ss.thread", *mixed, *raw, "rotor"]


def cells_of(name: str) -> list[Cell]:
    """The cells of a hand on the drawn wheel: input x copy x pieces a word, the state cut, the clean-page shape."""
    if name == "rotor":
        return [Cell(name, letters, ANY, steps) for letters in LETTERS for steps in STEPS]
    if name == "ss.thread":
        return [Cell(name, letters, copy, 1) for letters in LETTERS for copy in COPIES]

    cells = [Cell(name, letters, copy, steps) for letters in LETTERS for copy in COPIES for steps in STEPS]
    if name.startswith("kb."):
        cells += [Cell(name, UNIFORM, RANDOM, steps, blind=True) for steps in STEPS]
    cells += [Cell(name, letters, RANDOM, 2, shape=CLEAN) for letters in (LATIN, UNIFORM)]
    return cells


def dealt_cells(name: str) -> list[Cell]:
    """The cells judged on the dealt wheels: where the drawn wheel shows a seam, and the stateless hand beside them."""
    if name == "rotor":
        return [Cell(name, UNIFORM, ANY, 2)]
    if name.startswith("kb."):
        return [Cell(name, UNIFORM, FIRST, 2), Cell(name, UNIFORM, NEAREST, 2), Cell(name, LATIN, FIRST, 2)]

    return [Cell(name, LATIN, FIRST, 3), Cell(name, LATIN, RANDOM, 2), Cell(name, UNIFORM, NEAREST, 3)]


def hand_jobs(job: WheelJob) -> dict[str, list[tuple[Cell, dict[str, float]]]]:
    """One wheel (drawn, or dealt by the seed before anything is cut): every chosen hand, its cells."""
    if job.seed is not None:
        from box.wheel import dealt_items

        dealt_items.install(job.seed, matched=True)

    return {
        name: hand_job(HandJob(name, job.seed, cells, job.texts, job.shuffles)).rows
        for name, cells in job.cells.items()
    }


def hand_job(job: HandJob) -> HandDone:
    hand = built(job.name, job.seed)
    rows, sample = run_cells(hand, job.cells, job.texts, job.shuffles, job.seed)
    return HandDone(job.name, hand.described, rows, sample)


def run_cells(
    hand, cells: list[Cell], texts: int, shuffles: int, seed: int | None
) -> tuple[list[tuple[Cell, dict[str, float]]], list[list[str]]]:
    """Every cell of a hand: its texts written and measured, and the first lines of the text that is shown."""
    lexicon = Lexicon()
    rows = []
    sample: list[list[str]] = []
    for cell in cells:
        found = []
        for index in range(texts):
            rng = random.Random(f"{cell.shown()}.{index}.{seed}")
            lines, silent = written_lines(hand, cell, index, rng)
            numbers = measured(lines, lexicon, np.random.default_rng(rng.randrange(2**32)), shuffles)
            numbers["silent"] = silent
            found.append(numbers)
            shown = (cell.letters, cell.steps, cell.shape, cell.blind) == (LATIN, min(2, hand.most), PROSE, False)
            if index == 0 and shown and cell.copy in (RANDOM, ANY):
                sample = lines[:SHOWN_LINES]
        rows.append((cell, summed(found)))
    return rows, sample


def written_lines(hand, cell: Cell, index: int, rng: random.Random) -> tuple[list[list[str]], float]:
    """
    One text: the hand writes the letters into the lines of the shape; with it the share of silent letters.
    """
    letters = letters_of(cell.letters, index, rng)
    hand.begin()
    lines = [[written_word(hand, letters, cell, rng) for _ in range(length)] for length in shape_of(cell.shape)]
    return lines, hand.silent / max(1, hand.taken)


def written_word(hand, letters: Iterator[int], cell: Cell, rng: random.Random) -> str:
    """
    Raises:
        ValueError: The hand stays silent for MOST_SILENT letters on end.
    """
    hand.new_word()
    pieces: list[Word] = []
    quiet = 0
    while len(pieces) < cell.steps:
        piece = hand.step(next(letters), cell.copy, cell.blind, rng)
        hand.taken += 1
        if piece is None:
            hand.silent += 1
            quiet += 1
            if quiet > MOST_SILENT:
                raise ValueError(f"the hand {hand.name} writes nothing from these letters")
            continue

        pieces.append(piece)
    return "".join(sign for piece in pieces for sign in piece)


def letters_of(kind: str, index: int, rng: random.Random) -> Iterator[int]:
    """The letters of text `index` as places of the row: Latin from its own stretch, the same shuffled, or even."""
    if kind == UNIFORM:
        return iter(lambda: rng.randrange(SIGNS), None)

    latin = latin_letters()
    start = (index * len(latin) // 7) % len(latin)
    stretch = [latin[(start + at) % len(latin)] for at in range(SEGMENT)]
    order = list(range(SIGNS)) if index == 0 else random.Random(f"order.{index}").sample(range(SIGNS), SIGNS)
    stretch = [order[letter] for letter in stretch]
    if kind == SHUFFLED:
        rng.shuffle(stretch)
    return itertools.cycle(stretch)


def latin_letters() -> list[int]:
    if not LATIN_KEPT:
        from box.plaintext import folded17

        place = {letter: index for index, letter in enumerate(folded17.LETTERS)}
        by_treatise = machine("gauges").load_authentic_latin_by_treatise()
        LATIN_KEPT.extend(place[letter] for words in by_treatise.values() for word in words for letter in word)
    return LATIN_KEPT


def shape_of(name: str) -> list[int]:
    if name not in SHAPES_KEPT:
        SHAPES_KEPT[name] = [len(line) for line in (b_lines("zl") if name == PROSE else clean_lines())]
    return SHAPES_KEPT[name]


def b_lines(reading: str) -> list[list[str]]:
    by_folio, _ = machine("gauges").load_b_paras_and_meta(reading)
    return [line for paragraphs in by_folio.values() for paragraph in paragraphs for line in paragraph]


def clean_lines() -> list[list[str]]:
    return [list(row.raw) for row in machine("dial_table").residue().clean_rows()]


def measured(lines: list[list[str]], lexicon: Lexicon, rng: np.random.Generator, shuffles: int) -> dict[str, float]:
    """
    The signatures of one text (module, Measure). Seam, lag 2, AA and ABA are given raw, as the mean of the
    shuffled lines and (fwd, back, lag2, fwd_glyph, back_glyph) as the excess over it; `sd` is the spread of the
    seam over the shuffles, `room` the most a seam could be.
    """
    words = [word for line in lines for word in line]
    ids = lexicon.ids(words)
    columns = lexicon.columns()
    rows = np.repeat(np.arange(len(lines)), [len(line) for line in lines])
    raw = seam_numbers(ids, rows, columns)
    nulls = [seam_numbers(ids[np.lexsort((rng.random(len(ids)), rows))], rows, columns) for _ in range(shuffles)]
    found = {f"raw_{key}": value for key, value in raw.items()}
    for key in raw:
        null = statistics.mean(one[key] for one in nulls)
        found[f"{key}_null"] = null
        found[key] = raw[key] if key in ("aa", "aba") else raw[key] - null
    found["sd"] = statistics.stdev(one["fwd"] for one in nulls) if shuffles > 1 else 0.0

    counts = np.bincount(ids)
    counts = counts[counts > 0]
    slot = {name: columns[name][ids] for name in SLOTS}
    ends = np.sort(np.bincount(slot["last_glyph"]))[::-1]
    found.update(
        words=float(len(words)),
        types=float(len(counts)),
        room=min(entropy(slot["last"]), entropy(slot["first"])),
        pm=mutual_bits(slot["p"], slot["m"]),
        me=mutual_bits(slot["m"], slot["e"]),
        pe=mutual_bits(slot["p"], slot["e"]),
        top4=float(ends[:4].sum() / len(words)),
        h_end=entropy(slot["last_glyph"]),
        h_e=entropy(slot["e"]),
        ttr=statistics.mean(
            len(set(words[at : at + 1000])) / len(words[at : at + 1000])
            for at in range(0, max(1, len(words) - 999), 1000)
        ),
        hapax=float((counts == 1).sum() / len(counts)),
        h2=weighted_h2(collections.Counter(words)),
        silent=0.0,
    )
    return found


def seam_numbers(ids: np.ndarray, rows: np.ndarray, columns: dict[str, np.ndarray]) -> dict[str, float]:
    """The ties between neighbouring words of a line, for the words in the given order."""
    near = rows[:-1] == rows[1:]
    far = rows[:-2] == rows[2:]
    one, next_one = ids[:-1][near], ids[1:][near]
    left, middle, right = ids[:-2][far], ids[1:-1][far], ids[2:][far]
    return {
        "fwd": mutual_bits(columns["last"][one], columns["first"][next_one]),
        "back": mutual_bits(columns["first"][one], columns["last"][next_one]),
        "lag2": mutual_bits(columns["last"][left], columns["first"][right]),
        "fwd_glyph": mutual_bits(columns["last_glyph"][one], columns["first_glyph"][next_one]),
        "back_glyph": mutual_bits(columns["first_glyph"][one], columns["last_glyph"][next_one]),
        "aa": float((one == next_one).mean()) if len(one) else 0.0,
        "aba": float(((left == right) & (left != middle)).mean()) if len(left) else 0.0,
    }


def mutual_bits(xs: np.ndarray, ys: np.ndarray) -> float:
    """The plug-in mutual information of two paired columns of codes, in bits (as neon_astrolab's mi_bits)."""
    count = len(xs)
    if count < 2:
        return 0.0

    width = int(ys.max()) + 1
    joint = np.bincount(xs.astype(np.int64) * width + ys)
    codes = np.flatnonzero(joint)
    both = joint[codes].astype(float)
    alone = np.bincount(xs)[codes // width] * np.bincount(ys)[codes % width]
    return float((both / count * np.log2(both * count / alone)).sum())


def entropy(codes: np.ndarray) -> float:
    counts = np.bincount(codes)
    shares = counts[counts > 0] / len(codes)
    return float(-(shares * np.log2(shares)).sum())


def weighted_h2(words: collections.Counter) -> float:
    """The entropy of a glyph given the glyph before it, words counted with their frequency (as char_h2)."""
    before: collections.Counter = collections.Counter()
    pairs: collections.Counter = collections.Counter()
    for word, count in words.items():
        framed = f"^{word}$"
        for one, next_one in itertools.pairwise(framed):
            before[one] += count
            pairs[one, next_one] += count
    total = sum(before.values())
    return (
        -sum(count / total * math.log2(count / before[one]) for (one, _), count in pairs.items()) if total > 1 else 0.0
    )


def summed(found: list[dict[str, float]]) -> dict[str, float]:
    """The mean of every number over the texts of a cell, with the lowest and highest seam."""
    summary = {key: statistics.mean(one[key] for one in found) for key in found[0]}
    summary["fwd_low"] = min(one["fwd"] for one in found)
    summary["fwd_high"] = max(one["fwd"] for one in found)
    return summary


def verdict(summary: dict[str, float]) -> str:
    """What a cell shows on points 1 to 3 (module, Check)."""
    if summary["room"] < B_SEAM:
        return "no room"

    seam = summary["fwd"] >= max(LEAST_SEAM, 3 * summary["sd"])
    back = summary["back"] >= max(LEAST_SEAM, 3 * summary["sd"])
    lag = summary["lag2"] >= max(LEAST_SEAM, 3 * summary["sd"])
    repeats = "AA high" if summary["aa"] > 1.5 * max(summary["aa_null"], 1e-4) else "AA as shuffled or lower"
    if not seam:
        return "no seam" + (", tie the other way" if back else "") + (", tie at lag 2" if lag else "") + f"; {repeats}"

    one_way = summary["back"] * SIDED <= summary["fwd"]
    one_step = summary["lag2"] * SIDED <= summary["fwd"]
    return f"SEAM {'one way' if one_way else 'both ways'}, {'one step' if one_step else 'also lag 2'}; {repeats}"


def shown_row(name: str, summary: dict[str, float]) -> str:
    return (
        f"  {name:44} {summary['types']:6.0f} {100 * summary['silent']:4.0f}"
        f" | {1000 * summary['fwd']:+7.1f} ({1000 * summary['fwd_low']:+.1f} to {1000 * summary['fwd_high']:+.1f})"
        f" sd {1000 * summary['sd']:.1f} | {1000 * summary['back']:+7.1f} | {1000 * summary['lag2']:+7.1f}"
        f" | {summary['room']:4.2f} | {100 * summary['aa']:5.2f}/{100 * summary['aa_null']:5.2f}"
        f" {100 * summary['aba']:5.2f}/{100 * summary['aba_null']:5.2f}"
        f" | {summary['pm']:4.2f} {summary['me']:4.2f} {summary['pe']:4.2f}"
        f" | {100 * summary['top4']:3.0f} {summary['h_end']:4.2f}"
        f" | {summary['ttr']:5.3f} {100 * summary['hapax']:3.0f} {summary['h2']:4.2f} | {verdict(summary)}"
    )


def shown_shares(shares: dict[str, float]) -> str:
    return ", ".join(f"-{end} {100 * share:.0f} %" for end, share in shares.items())


def built(name: str, seed: int | None = None):
    """
    The hand of that name on the wheel of this process (the drawn one, or the one installed before; `seed` deals
    the wheels of the two machines that deal their own).

    Raises:
        ValueError: An unknown hand.
    """
    if name.startswith("dt."):
        path = LAB / MACHINES["dial_table"]
        kept = json.loads((path.parent / "tables" / f"table_drawn_{name[3:]}.json").read_text(encoding="utf-8"))
        return dial_hand(name, kept, by_word=True, nearest=False)
    if name.startswith("kb."):
        kept = json.loads((HERE / "tables" / f"{name}.json").read_text(encoding="utf-8"))
        return dial_hand(name, kept, by_word=False, nearest=True)
    if name == "dc.best":
        return count_hand(name)
    if name == "ss.thread":
        return ThreadHand.cut_out(name, seed)
    if name == "rotor":
        return RotorHand.cut_out(name, seed)

    raise ValueError(f"no hand is named {name!r}")


def dial_hand(name: str, kept: dict, by_word: bool, nearest: bool) -> DialHand:
    """A hand from a stored table: per cell (disc, sign of the row) a knife and a kind of piece, cut by box.wheel."""
    from box.wheel import knife

    dial = machine("dial_table")
    between = machine("knife_between")
    writable = between.written_signs("undone")
    dials = {disc: next(mark for mark in knife.markers(rings=(disc,)) if mark.item == "v") for disc in DISCS}
    rows: dict[int, list] = {disc: [NOTHING] * PLACES for disc in DISCS}
    parts = {}
    cut_once: dict = {}
    for disc, letter, (ring, place, sign, cut_ring, kind, under) in kept["cells"]:
        mark = next(one for one in knife.markers(rings=(ring,)) if (one.place, one.sign) == (place, sign))
        part = dial.Part(knife.Knife(mark, cut_ring), kind, under)
        parts[disc, letter] = part
        if {ring, cut_ring} == set(DISCS):
            if part not in cut_once:
                cut_once[part] = between.pieces_at(part, dials, writable, False, nearest)
            by_both = cut_once[part]
            for copy in range(letter, PLACES, SIGNS):
                rows[disc][copy] = tuple(by_both[copy]) if disc == 3 else tuple(row[copy] for row in by_both)
        else:
            alone = between.standing_at(part, disc, dials[disc], writable, nearest)
            for copy in range(letter, PLACES, SIGNS):
                rows[disc][copy] = (alone[copy],) * PLACES
    stateful = sum(1 for part in parts.values() if {part.blade.marker.ring, part.blade.ring} == set(DISCS))
    described = (
        f"{len(parts)} cells, {stateful} cut between the two turning discs;"
        f" {'every word begins with' if by_word else 'the discs in turn all along the text, from'} disc"
        f" {kept.get('first', DISCS[0])}; a line in a gap takes {'the nearer item' if nearest else 'nothing'}"
    )
    return DialHand(name, described, kept.get("first", DISCS[0]), by_word, rows, parts, dials, nearest)


def count_hand(name: str) -> DialHand:
    """dial_count's own variant (x written, rank, a head from ring 1 and a tail from the turning ring) at its best program."""
    count = machine("dial_count")
    dial = count.Dial.cut_out(False)
    writable = machine("knife_between").written_signs("undone")
    sign = machine("dial_table").SIGN
    knives = {disc: [blade.describe() for blade in dial.knives[disc]] for disc in DISCS}
    program = count.Program(DISCS[0], tuple(knives[disc].index(wanted) for disc, wanted in zip(DISCS, DC_BEST)))
    hand = count.Hand(dial, count.PRIMARY.shape, program, count.drawn_counts(count.PRIMARY.x, count.PRIMARY.order))
    rows: dict[int, list] = {disc: [NOTHING] * PLACES for disc in DISCS}
    for disc in DISCS:
        for place in range(PLACES):
            piece = hand.piece_at(disc, place)
            if piece and set(sign.findall("".join(piece))) <= writable:
                rows[disc][place] = (tuple(piece),) * PLACES
    items = {disc: [hand.item_at(disc, place) for place in range(PLACES)] for disc in DISCS}
    return DialHand(name, hand.describe(), program.first, True, rows, {}, dial.dials, False, items)


def store(name: str, cells: dict) -> None:
    folder = HERE / "tables"
    folder.mkdir(exist_ok=True)
    kept = [[disc, letter, part.as_list()] for (disc, letter), part in sorted(cells.items())]
    (folder / f"{name}.json").write_text(
        json.dumps({"first": DISCS[0], "cells": kept}, indent=1) + "\n", encoding="utf-8"
    )


def in_processes(work, jobs: list, processes: int, fresh: bool) -> list:
    """The jobs in at most `processes` processes, in order; `fresh`: a new process for every job (a dealt wheel)."""
    context = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(processes, mp_context=context, max_tasks_per_child=1 if fresh else None) as pool:
        return list(pool.map(work, jobs))


def machine(name: str):
    """A machine of the lab by its name in MACHINES, loaded once (under the name its own users load it by)."""
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, LAB / MACHINES[name])
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


class Lexicon:
    """Every word seen so far as a number, with its units and slots as numbers (the columns of the gauge)."""

    def __init__(self) -> None:
        self.words: dict[str, int] = {}
        self.codes: dict[str, dict[str, int]] = {name: {} for name in SLOTS}
        self.values: dict[str, list[int]] = {name: [] for name in SLOTS}

    def ids(self, words: list[str]) -> np.ndarray:
        known = self.words
        for word in words:
            if word not in known:
                known[word] = len(known)
                self.add(word)
        return np.fromiter((known[word] for word in words), dtype=np.int64, count=len(words))

    def add(self, word: str) -> None:
        gauges = machine("gauges")
        units = gauges.tokenize_canon(word)
        prefix, middle, ending = gauges.canon_pme_split(word)
        found = (units[0], units[-1], word[0], word[-1], prefix, middle, ending)
        for name, value in zip(SLOTS, found):
            self.values[name].append(self.codes[name].setdefault(value, len(self.codes[name])))

    def columns(self) -> dict[str, np.ndarray]:
        return {name: np.array(values, dtype=np.int64) for name, values in self.values.items()}


@dataclass
class DialHand:
    """
    A hand that sets the dial of disc 3 or 4 on a sign of the row and copies what its cell cuts there.
    rows[disc][place][place the other disc stands on] is the piece (None: nothing); a cell that does not look at
    the other disc has one piece along its row.
    """

    name: str
    described: str
    first: int
    by_word: bool
    rows: dict[int, list]
    parts: dict
    dials: dict
    nearest: bool
    items: dict | None = None
    most: int = 3
    standing: dict[int, int] = field(default_factory=dict)
    count: dict[int, int] = field(default_factory=dict)
    turn: int = 0
    taken: int = 0
    silent: int = 0
    trace: list | None = None

    def begin(self) -> None:
        self.standing = {disc: 0 for disc in DISCS}
        self.count = {disc: 0 for disc in DISCS}
        self.carried = {
            disc: [
                any(self.rows[disc][copy] is not NOTHING for copy in COPIES_OF[letter][0]) for letter in range(SIGNS)
            ]
            for disc in DISCS
        }
        self.order = (self.first, DISCS[1 - DISCS.index(self.first)])
        self.turn = 0
        self.taken = 0
        self.silent = 0
        self.trace = None

    def new_word(self) -> None:
        if self.by_word:
            self.turn = 0
        if self.trace is not None:
            self.trace.append([])

    def step(self, letter: int, copy: str, blind: bool, rng: random.Random) -> Word | None:
        """
        The disc in turn is set on a copy of the letter's sign that cuts a piece, in the order of the copy rule; a
        letter the disc has no cell for is passed over, a cell that cuts nothing on any copy leaves the disc on the
        first copy tried and writes nothing.
        """
        disc = self.order[self.turn % 2]
        if not self.carried[disc][letter]:
            return None

        other = self.order[(self.turn + 1) % 2]
        column = rng.randrange(PLACES) if blind else self.standing[other]
        rows = self.rows[disc]
        places = self.copies(disc, letter, copy, rng)
        if not self.by_word:
            self.turn += 1
        for place in places:
            piece = rows[place][column]
            if piece is not None:
                self.standing[disc] = place
                if self.by_word:
                    self.turn += 1
                if self.trace is not None:
                    self.trace[-1].append((disc, place, column, piece))
                return piece

        self.standing[disc] = places[0]
        return None

    def copies(self, disc: int, letter: int, copy: str, rng: random.Random) -> tuple[int, ...]:
        """The four copies of the sign in the order the copy rule tries them."""
        if copy == FIRST:
            return COPIES_OF[letter][0]
        if copy == RANDOM:
            return tuple(rng.sample(COPIES_OF[letter][0], QUARTERS))
        if copy == ALTERNATE:
            self.count[disc] = (self.count[disc] + 1) % QUARTERS
            return COPIES_OF[letter][self.count[disc]]

        return nearest_copies(self.standing[disc], letter)

    def shown_step(self, step: tuple) -> str:
        from box.wheel import cut
        from box.wheel import dialing

        disc, place, column, piece = step
        if not ROW_KEPT:
            ROW_KEPT.extend(machine("dial_table").Wheel.cut_out().row)
        other = DISCS[1 - DISCS.index(disc)]
        here = f"disc {disc} set on `{ROW_KEPT[place % SIGNS]}` (copy {place // SIGNS + 1})"
        if self.items is not None:
            return f"{here}: the knife lies on `{''.join(self.items[disc][place])}`, copied `{''.join(piece)}`"

        part = self.parts[disc, place % SIGNS]
        mark = part.blade.marker
        if {mark.ring, part.blade.ring} == set(DISCS):
            crossings = dialing.crossed(
                part.blade, self.dials[mark.ring], self.dials[part.blade.ring], cut.SIGN, self.nearest
            )
            at = (place, column) if mark.ring == disc else (column, place)
            crossing = crossings[at[0]][at[1]]
            return (
                f"{here}, disc {other} left on `{ROW_KEPT[column % SIGNS]}` (copy {column // SIGNS + 1}): the mark"
                f" `{mark.text}` of r{mark.ring}:{mark.place} ({mark.item}) lies on `{crossing.item.text}`"
                f" (r{crossing.ring}:{crossing.place}), {part.kind}/{part.under} -> `{''.join(piece)}`  [STATE]"
            )

        return f"{here}: {part.name} -> `{''.join(piece)}`"


@dataclass
class ThreadHand:
    """self_setting forward: a letter is a state of the wheel (disc, cut of ring 1, cut of the disc) under its dial."""

    name: str
    described: str
    states: dict
    turns: dict
    most: int = 1
    standing: dict[int, float] = field(default_factory=dict)
    count: collections.Counter = field(default_factory=collections.Counter)
    taken: int = 0
    silent: int = 0
    trace: list | None = None

    @classmethod
    def cut_out(cls, name: str, seed: int | None) -> ThreadHand:
        setting = machine("self_setting")
        sign = machine("dial_table").SIGN
        writable = machine("knife_between").written_signs("undone")
        wheel = setting.Wheel.drawn(False)
        if seed is not None:
            wheel = wheel.dealt(random.Random(seed))
        states = collections.defaultdict(list)
        for state in wheel.states("outer", 2):
            if set(sign.findall("".join(state.word))) <= writable:
                states[state.disc, state.letter].append(state)
        states = {cell: sorted(found, key=lambda state: state.turn) for cell, found in states.items()}
        turns = {cell: [state.turn for state in found] for cell, found in states.items()}
        described = (
            f"{sum(len(found) for found in states.values())} states over {len(states)} cells; a word is one state"
            " (head of a ring-1 item to the thread, tail of the disc's item from it), the disc drawn at random"
        )
        return cls(name, described, states, turns)

    def begin(self) -> None:
        self.standing = {disc: 0.0 for disc in DISCS}
        self.count = collections.Counter()
        self.taken = 0
        self.silent = 0
        self.trace = None

    def new_word(self) -> None:
        if self.trace is not None:
            self.trace.append([])

    def step(self, letter: int, copy: str, blind: bool, rng: random.Random) -> Word | None:
        disc = rng.choice(DISCS)
        found = self.states.get((disc, letter))
        if not found:
            return None

        if copy == FIRST:
            state = found[0]
        elif copy == RANDOM:
            state = rng.choice(found)
        elif copy == ALTERNATE:
            self.count[disc, letter] += 1
            state = found[self.count[disc, letter] % len(found)]
        else:
            turns = self.turns[disc, letter]
            at = bisect.bisect_left(turns, self.standing[disc])
            near = (found[at % len(found)], found[at - 1])
            state = min(near, key=lambda one: abs((one.turn - self.standing[disc] + 180.0) % 360.0 - 180.0))
        self.standing[disc] = state.turn
        if self.trace is not None:
            self.trace[-1].append(state)
        return state.word

    def shown_step(self, state) -> str:
        return f"disc {state.disc} turned {state.turn:+.1f} deg, letter {state.letter}: {state.cuts}"


@dataclass
class RotorHand:
    """r2r4_rotor forward: the spoke of the letter's sign meets a sign of ring 1 and of ring 4; the disc turns on."""

    name: str
    described: str
    rotor: object
    turns: int
    most: int = 3
    turn: int = 0
    taken: int = 0
    silent: int = 0
    trace: list | None = None
    known: dict = field(default_factory=dict)

    @classmethod
    def cut_out(cls, name: str, seed: int | None) -> RotorHand:
        from box.wheel import two_discs

        rotor = machine("rotor")
        discs = two_discs.Discs.drawn() if seed is None else two_discs.Discs.dealt(seed)
        built_rotor = rotor.Rotor(discs, tuple(range(rotor.QUARTERS)), (1, 4))
        described = f"signs of rings 1 + 4 on the spoke, any copy, a turn of one sign after every letter; writable {built_rotor.writable():.3f}"
        return cls(name, described, built_rotor, rotor.TURNS)

    def begin(self) -> None:
        self.turn = 0
        self.taken = 0
        self.silent = 0
        self.trace = None

    def new_word(self) -> None:
        if self.trace is not None:
            self.trace.append([])

    def step(self, letter: int, copy: str, blind: bool, rng: random.Random) -> Word | None:
        key = (letter, self.turn)
        if key not in self.known:
            self.known[key] = self.rotor.write_one(letter, self.turn)
        got = self.known[key]
        if got is None:
            self.turn = (self.turn + 1) % self.turns
            return None

        sign, at = got
        if self.trace is not None:
            self.trace[-1].append((letter, self.turn, at, sign))
        self.turn = (at + 1) % self.turns
        return (sign,)

    def shown_step(self, step: tuple) -> str:
        letter, turn, at, sign = step
        return f"letter {letter} from turn {turn}: written at turn {at} as `{sign}`"


@dataclass(frozen=True)
class Cell:
    hand: str
    letters: str
    copy: str
    steps: int
    blind: bool = False
    shape: str = PROSE

    def shown(self) -> str:
        return (
            f"{self.hand} {self.letters} {self.copy} {self.steps}"
            + (" blind" if self.blind else "")
            + (" clean-page shape" if self.shape == CLEAN else "")
        )


@dataclass
class HandJob:
    name: str
    seed: int | None
    cells: list[Cell]
    texts: int
    shuffles: int


@dataclass
class WheelJob:
    seed: int | None
    cells: dict[str, list[Cell]]
    texts: int
    shuffles: int


@dataclass
class OwnJob:
    seed: int
    cells: list[Cell]
    texts: int
    shuffles: int
    seconds: float


@dataclass
class HandDone:
    name: str
    described: str
    rows: list[tuple[Cell, dict[str, float]]]
    sample: list[list[str]]


@dataclass(frozen=True)
class Nothing:
    """The row of a place whose cell the hand does not have."""

    def __getitem__(self, column: int) -> None:
        return None


def nearest_copies(standing: int, letter: int) -> tuple[int, ...]:
    """The copies of the sign by the least turn from where the dial stands; of two as far, the one ahead first."""
    key = (standing, letter)
    if key not in NEAREST_KEPT:
        NEAREST_KEPT[key] = tuple(
            sorted(
                COPIES_OF[letter][0],
                key=lambda place: (
                    min((place - standing) % PLACES, (standing - place) % PLACES),
                    (place - standing) % PLACES,
                ),
            )
        )
    return NEAREST_KEPT[key]


NOTHING = Nothing()
COPIES_OF = tuple(
    tuple(tuple(letter + SIGNS * ((start + turn) % QUARTERS) for turn in range(QUARTERS)) for start in range(QUARTERS))
    for letter in range(SIGNS)
)
NEAREST_KEPT: dict[tuple[int, int], tuple[int, ...]] = {}
LATIN_KEPT: list[int] = []
SHAPES_KEPT: dict[str, list[int]] = {}
ROW_KEPT: list[str] = []
HEAD = (
    "  cell (hand input copy pieces)                 types sil% | seam mbit (lowest to highest) sd | back | lag 2"
    " | room b | AA/shuf ABA/shuf % | I(P;M) I(M;E) I(P;E) | top4% H(end) | TTR1k hap% h2 | points 1 to 3"
)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
