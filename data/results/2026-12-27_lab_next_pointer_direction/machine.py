"""
Cell next-pointer of the table of operations: inside a word the hand goes to the next pointer against the clock.

Anchor: f66r, the clean page left out when the mark 17.5 degrees was chosen from ordinary lines (I586), so the page
is blind for the frame. f85r1 is shown beside it.

The pieces of the table were cut to lengths fitted on the text with this very move, so the table cannot judge its
own move. The run therefore uses the pieces of the same contacts cut to the shortest prefix that tells a contact
from the others on its pointer (the model `short` of I586). They come from the drawn wheel and do not depend on
the move.

Moves tried inside a word: next pointer against the clock (the cell), next pointer with the clock, the opposite
pointer, the same pointer. A witness is a clean word no single piece writes and exactly one move writes.
The question to the place: has each of the four quarter steps 1-4, 4-3, 3-2, 2-1 a witness of its own?

Nulls of the same code: the four pieces of every input dealt among the pointers; the six orders in which a round
can visit the four rows. Plant: words written by the machine with the clock must be named as such.

Run from the repository root:
    python3 -B data/results/2026-12-27_lab_next_pointer_direction/machine.py --reading zl
"""

from __future__ import annotations

import csv
import sys
import random
import argparse
import itertools
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import replace

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB))

import probes
import harness
import table as machine

SEED = 20261227
DEALS = 100
PLANTED = 400
PAGES = ("f66r", "f85r1")
CONTACTS = Path(__file__).resolve().parents[1] / "2026-12-17_pointer_cost/contacts.tsv"
CELL = "next pointer against the clock (the cell)"
MOVES = {CELL: -1, "next pointer with the clock": 1, "the opposite pointer": 2, "the same pointer": 0}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl")
    args = parser.parse_args()
    fitted = machine.Frame.from_table(machine.loaded_table())
    short = replace(fitted, pieces=shortest_pieces(), choosing=(0, 0))
    print("Shortest pieces of the same contacts (I586, model short):")
    for pointer, row in enumerate(short.pieces, 1):
        print(f"  {pointer}: {' '.join(row)}")

    check_both_ways(short)
    clean = {page: clean_words(page) for page in PAGES}
    for name, frame in (("shortest pieces", short), ("pieces of the table", fitted)):
        single = single_pieces(frame)
        print(f"\n{name}: clean words no single piece writes, written alone")
        for page, words in clean.items():
            longer = Counter(word for word in words if word not in single)
            print(f"  {page}: {sum(longer.values())} such words of {len(words)}")
            for move, step in MOVES.items():
                tried = replace(frame, step=step)
                print(f"    {move:<42} {written(tried, longer):>3}   witnesses {len(witnesses(frame, longer, step))}")

    show_quarter_steps(short, clean)
    show_dealt(short, clean)
    show_orders(short, clean)
    show_scale(short, fitted, args.reading)
    check_plant(short)


def shortest_pieces() -> tuple[tuple[str, ...], ...]:
    rows: dict[int, dict[int, str]] = {}
    with open(CONTACTS, newline="") as source:
        for row in csv.DictReader(source, delimiter="\t"):
            if row["model"] != "short":
                continue

            pointer, number = (int(part) for part in row["contact"].split("."))
            rows.setdefault(pointer, {})[number] = row["copy"]

    pieces = tuple(tuple(rows[pointer][number] for number in sorted(rows[pointer])) for pointer in sorted(rows))
    if [len(row) for row in pieces] != [machine.INPUTS] * machine.POINTERS:
        raise ValueError(f"{CONTACTS} does not hold one shortest piece per contact")

    return pieces


def clean_words(page: str) -> list[str]:
    return [word for line in harness.load_clean(page) for word in machine.readings_of(line.raw_text)[0]]


def single_pieces(frame: machine.Frame) -> set[str]:
    return {piece for row in frame.pieces for piece in row} | {"q", "qo", "qok"}


def written(frame: machine.Frame, words: Counter) -> int:
    return sum(count for word, count in words.items() if frame.spans(word))


def witnesses(frame: machine.Frame, words: Counter, step: int) -> list[str]:
    others = [replace(frame, step=other) for other in MOVES.values() if other != step]
    mine = replace(frame, step=step)
    return sorted(word for word in words if mine.spans(word) and not any(other.spans(word) for other in others))


def show_quarter_steps(frame: machine.Frame, clean: dict[str, list[str]]) -> None:
    print("\nQuarter steps of the witnesses of the cell, shortest pieces (words with one reading only):")
    for page, words in clean.items():
        single = single_pieces(frame)
        longer = Counter(word for word in words if word not in single)
        steps: dict[tuple[int, int], Counter] = {}
        several = 0
        for word in witnesses(frame, longer, MOVES[CELL]):
            ways, found = frame.read([word])
            if ways != 1:
                several += 1
                continue

            cells = frame.write(*found)[0]
            for (first, _, left), (second, _, right) in itertools.pairwise(cells):
                steps.setdefault((first, second), Counter())[f"{left}+{right}"] += longer[word]

        print(f"  {page} ({several} witnesses with more readings left out)")
        for (first, second), pairs in sorted(steps.items(), reverse=True):
            shown = ", ".join(f"{pair} {count}" for pair, count in pairs.most_common(5))
            print(f"    {first} to {second}: {sum(pairs.values()):>3} joins, {len(pairs)} different: {shown}")

    line = next(line for line in harness.load_clean("f66r") if line.locus.endswith(".51"))
    print("  f66r.51 word by word:")
    for word in machine.readings_of(line.raw_text)[0]:
        named = [name for name, step in MOVES.items() if replace(frame, step=step).spans(word)]
        ways, found = frame.read([word])
        trace = " ".join(f"{pointer}:{piece}" for pointer, _, piece in frame.write(*found)[0]) if ways else "-"
        print(f"    {word:<10} {trace:<28} readings {ways}; moves that write it: {len(named)}")


def show_dealt(frame: machine.Frame, clean: dict[str, list[str]]) -> None:
    rng = random.Random(SEED)
    single = single_pieces(frame)
    print(f"\nNull: the four pieces of every input dealt among the pointers, {DEALS} tables, shortest pieces")
    for page, words in clean.items():
        longer = Counter(word for word in words if word not in single)
        seen = {move: written(replace(frame, step=step), longer) for move, step in MOVES.items()}
        dealt: dict[str, list[int]] = {move: [] for move in MOVES}
        gaps = []
        for _ in range(DEALS):
            columns = [rng.sample(column, len(column)) for column in zip(*frame.pieces)]
            other = replace(frame, pieces=tuple(zip(*columns)))
            counts = {move: written(replace(other, step=step), longer) for move, step in MOVES.items()}
            for move, count in counts.items():
                dealt[move].append(count)

            turning = sorted((counts[CELL], counts["next pointer with the clock"]))
            gaps.append(turning[1] - turning[0])

        print(f"  {page}")
        for move in MOVES:
            mean, spread = statistics.mean(dealt[move]), statistics.pstdev(dealt[move])
            above = sum(count >= seen[move] for count in dealt[move])
            print(f"    {move:<42} seen {seen[move]:>3}; dealt {mean:5.1f} +- {spread:4.1f}; as many in {above}")

        gap = seen[CELL] - seen["next pointer with the clock"]
        print(
            f"    against minus with the clock: seen {gap:+d}; dealt, the better way minus the other "
            f"{statistics.mean(gaps):.1f} +- {statistics.pstdev(gaps):.1f}; as large in {sum(g >= gap for g in gaps)}"
        )


def show_orders(frame: machine.Frame, clean: dict[str, list[str]]) -> None:
    single = single_pieces(frame)
    print("\nNull: the six orders in which a round can visit the four rows (1 4 3 2 is the cell, 1 2 3 4 its mirror)")
    for page, words in clean.items():
        longer = Counter(word for word in words if word not in single)
        counts = {}
        for rest in itertools.permutations((2, 3, 4)):
            visited = (1, *rest)
            rows = dict(zip((1, 4, 3, 2), visited))
            pieces = tuple(frame.pieces[rows[pointer] - 1] for pointer in range(1, machine.POINTERS + 1))
            counts[visited] = written(replace(frame, pieces=pieces, step=-1), longer)

        shown = ", ".join(f"{' '.join(map(str, order))}: {count}" for order, count in counts.items())
        print(f"  {page}: {shown}")


def show_scale(short: machine.Frame, fitted: machine.Frame, reading: str) -> None:
    prose = prose_words(reading)
    print(f"\nScale only, Currier B prose in {reading}: {sum(prose.values())} words, written alone")
    for name, frame in (("shortest pieces", short), ("pieces of the table", fitted)):
        single = single_pieces(frame)
        longer = Counter({word: count for word, count in prose.items() if word not in single})
        counts = [f"{move.split(' (')[0]} {written(replace(frame, step=step), longer)}" for move, step in MOVES.items()]
        print(f"  {name}, {sum(longer.values())} words no single piece writes: {'; '.join(counts)}")


def check_both_ways(frame: machine.Frame) -> None:
    rng = random.Random(SEED)
    for step in MOVES.values():
        tried = replace(frame, step=step)
        for _ in range(machine.MESSAGES):
            groups = [tuple(rng.randint(1, machine.INPUTS) for _ in range(rng.randint(1, 3))) for _ in range(3)]
            start = rng.randint(1, machine.POINTERS)
            words = machine.text_of(tried.write(start, groups)).split()
            ways, found = tried.read(words)
            assert ways >= 1
            assert machine.text_of(tried.write(*found)).split() == words

    print(f"Both ways: {machine.MESSAGES} random messages per move written and read back.")


def check_plant(frame: machine.Frame) -> None:
    print(f"\nPlant: {PLANTED} words of two to four inputs written by the machine with one move, then all moves asked")
    for planted, step in MOVES.items():
        rng = random.Random(SEED)
        writer = replace(frame, step=step)
        single = single_pieces(frame)
        words: Counter = Counter()
        while sum(words.values()) < PLANTED:
            group = tuple(rng.randint(1, machine.INPUTS) for _ in range(rng.randint(2, 4)))
            word = machine.text_of(writer.write(rng.randint(1, machine.POINTERS), [group]))
            if word not in single and "v" not in word:
                words[word] += 1

        counts = {move: written(replace(frame, step=other), words) for move, other in MOVES.items()}
        named = max(counts, key=counts.get)
        shown = ", ".join(str(count) for count in counts.values())
        print(f"  written with {planted.split(' (')[0]:<32} counts {shown}; named right: {named == planted}")


def prose_words(reading: str) -> Counter:
    counts: Counter = Counter()
    for paragraphs in probes._as_folio_dict(harness.load_b(reading)).values():
        for paragraph in paragraphs:
            for line in paragraph:
                counts.update(word for word in line if word.isalpha())

    return counts


if __name__ == "__main__":
    main()
