"""
Ladder of the run of `e` (lab task 03): does the run step down by one from gallows word to gallows word?

Anchor: f66r.54 `qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`: the runs of `e` after the gallows go
2 1 1 0, then a bench word, then 2 1 0. Run `drift_clock` found that the long run is used up by the gallows words of
a line and partly comes back with other words. If the thread creeps one sign along the same item with every gallows
word (`ot|eeody`, `ote|eody`, `otee|ody`), the run falls by one step at a time.

Machine `ladder`: a line starts at a level 0, 1 or 2; a gallows word writes the level as its run and, with strength
h, steps the level down by one; a word that is not a gallows word puts the level back to the top with chance g.
Machine `falling chance`: the run is drawn anew for every gallows word, the long run less likely with every
gallows word before it, and with a chance c the run of the gallows word before is copied (memory without direction).
Machine `no memory`: the run drawn anew with fixed chances. Every gallows word also takes a letter that the reader
takes back.

Measure: gallows words of a line that follow each other (other words may stand between). Counts of the steps of the
run from one to the next: 2>1, 1>2, 1>0, 0>1, 2>0, 0>2 (2 = two and more `e`). `ladder index` = log(2>1 / 1>2) +
log(1>0 / 0>1) - log(2>0 / 0>2). When every run is drawn on its own, however the chances change along the line and
whatever is copied, the index is zero: the lopsidedness of the step of two is the sum of the two steps of one. A
ladder makes it positive. Counted for all such pairs, for neighbours, and for pairs with other words between.
Beside it the plain count of steps down against steps up (z = their difference over the root of their sum).

Null: the runs of the gallows words dealt among their places in the line.

Run from the repository root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_e_ladder/machine.py
"""

from __future__ import annotations

import re
import sys
import math
import random
import argparse
from pathlib import Path
from dataclasses import dataclass

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

harness.attach_voynich_box()

from box.plaintext import folded17

DEALS = 500
PLANT_DEALS = 200
PLANT_TEXTS = 10
SEEN = 0.01
TOP = 2
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")
GALLOWS = frozenset("ktpf")
MACHINES = (("ladder", 0.6), ("ladder", 0.3), ("ladder", 0.15), ("falling chance", 0.0), ("no memory", 0.0))
VIEWS = ("all pairs", "neighbours", "words between")
STEPS = ((2, 1), (1, 2), (1, 0), (0, 1), (2, 0), (0, 2))
ANCHOR = ("f66r", "f66r.54")


def main() -> None:
    parser = argparse.ArgumentParser(description="Ladder of the run of e between gallows words of a line.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    show_anchor()
    shape = described(harness.load_b("zl"), True)
    show_machines(shape, args.seed)
    show_plants(shape, args.seed)
    show_text(args.seed)


def show_anchor() -> None:
    page, locus = ANCHOR
    line = next(line for line in harness.load_clean(page) if line.locus == locus)
    runs = [describe(word) for word in line.words]
    print(
        f"Anchor {locus}: " + " ".join(word if run is None else f"{word}[{run}]" for word, run in zip(line.words, runs))
    )
    print()


def show_machines(shape: list[list[int | None]], seed: int) -> None:
    letters = [int(letter) for letter in folded17.plain("latin", 30000)]
    for name, strength in MACHINES[::2]:
        text, written = write(shape, letters, name, strength, random.Random(seed))
        assert written == letters[: len(written)]
        sample = "  ".join("".join("." if run is None else str(run) for run in line) for line in text[:4])
        print(f"Machine `{name}`: {len(written)} letters written into the gallows words of language B and read back.")
        print(f"  runs of the first lines (. = not a gallows word): {sample}")

    print()


def show_plants(shape: list[list[int | None]], seed: int) -> None:
    letters = [int(letter) for letter in folded17.plain("latin", 30000)]
    print(
        f"Control: {PLANT_TEXTS} texts of each machine, {PLANT_DEALS} deals each; means. Seen = under {SEEN:.0%} of the deals reach the index."
    )
    print("  machine          strength   long run per use   2>1/1>2   1>0/0>1   2>0/0>2   ladder index   z       seen")
    for name, strength in MACHINES:
        rows = []
        falls = []
        for number in range(PLANT_TEXTS):
            rng = random.Random(f"{seed}/{name}/{strength}/{number}")
            start = rng.randrange(len(letters))
            text = write(shape, letters[start:] + letters[:start], name, strength, rng)[0]
            rows.append(judge(text, PLANT_DEALS, numpy.random.default_rng(seed + number))[VIEWS[0]])
            falls.append(fall_per_use(text))

        ratios = [sum(row.ratios[index] for row in rows) / len(rows) for index in range(3)]
        print(
            f"  {name:15s}  {strength:<8.2f}   {sum(falls) / len(falls):+.4f}            "
            + "      ".join(f"{ratio:.2f}" for ratio in ratios)
            + f"      {sum(row.index for row in rows) / len(rows):+.3f}         {sum(row.z for row in rows) / len(rows):+5.1f}   "
            f"{sum(row.reach < SEEN * row.deals for row in rows):2d}/{len(rows)}"
        )

    print()


def show_text(seed: int) -> None:
    print(
        f"Language B, gallows words of a line that follow each other, {DEALS} deals. Reach = deals with the index as high."
    )
    print(
        "  reading  lines      pairs taken      2>1   1>2   1>0   0>1   2>0   0>2    2>1/1>2   1>0/0>1   2>0/0>2   ladder index   z       reach     down   up     z of down against up"
    )
    for reading in ("zl", "it"):
        book = harness.load_b(reading)
        for label, first_lines in (("all", True), ("no first", False)):
            rows = judge(described(book, first_lines), DEALS, numpy.random.default_rng(seed))
            for view in VIEWS:
                row = rows[view]
                print(
                    f"  {reading:7s}  {label:9s}  {view:14s}  "
                    + "  ".join(f"{count:4d}" for count in row.counts)
                    + "    "
                    + "      ".join(f"{ratio:.2f}" for ratio in row.ratios)
                    + f"      {row.index:+.3f}         {row.z:+5.2f}   {row.reach:3d}/{row.deals}   {row.down:5d}  {row.up:5d}  {row.sign_z:+5.2f}"
                )

    print()


def judge(text: list[list[int | None]], deals: int, rng: numpy.random.Generator) -> dict[str, Verdict]:
    """
    Counts of the six steps and the ladder index for every view, with the index judged against the deals.
    """
    runs = []
    line_of = []
    first = []
    second = []
    apart = []
    for number, line in enumerate(text):
        places = [place for place, run in enumerate(line) if run is not None]
        base = len(runs)
        for place in places:
            runs.append(line[place])
            line_of.append(number)

        for index in range(len(places) - 1):
            first.append(base + index)
            second.append(base + index + 1)
            apart.append(places[index + 1] - places[index])

    runs = numpy.array(runs)
    line_of = numpy.array(line_of)
    first = numpy.array(first)
    second = numpy.array(second)
    apart = numpy.array(apart)
    masks = {VIEWS[0]: numpy.ones(len(apart), dtype=bool), VIEWS[1]: apart == 1, VIEWS[2]: apart > 1}

    out = {}
    dealt = [runs[numpy.lexsort((rng.random(len(runs)), line_of))] for _ in range(deals)]
    for view, mask in masks.items():
        counts = steps_of(runs, first[mask], second[mask])
        index = index_of(counts)
        indices = numpy.array([index_of(steps_of(shuffled, first[mask], second[mask])) for shuffled in dealt])
        spread = float(indices.std())
        ratios = tuple(counts[step] / max(1, counts[step + 1]) for step in (0, 2, 4))
        z = (index - float(indices.mean())) / spread if spread else 0.0
        down = counts[0] + counts[2] + counts[4]
        up = counts[1] + counts[3] + counts[5]
        sign_z = (down - up) / math.sqrt(down + up) if down + up else 0.0
        out[view] = Verdict(tuple(counts), ratios, index, z, int((indices >= index).sum()), deals, down, up, sign_z)

    return out


def steps_of(runs: numpy.ndarray, first: numpy.ndarray, second: numpy.ndarray) -> list[int]:
    coded = runs[first] * 3 + runs[second]

    return [int((coded == before * 3 + after).sum()) for before, after in STEPS]


def index_of(counts: list[int]) -> float:
    """
    log(2>1 / 1>2) + log(1>0 / 0>1) - log(2>0 / 0>2), with a half added to every count.
    """
    logs = [math.log((counts[step] + 0.5) / (counts[step + 1] + 0.5)) for step in (0, 2, 4)]

    return logs[0] + logs[1] - logs[2]


def fall_per_use(text: list[list[int | None]]) -> float:
    """
    Slope of the share of long runs on the number of gallows words before, inside lines (the mean of the line off).
    """
    above = []
    uses = []
    for line in text:
        runs = [run for run in line if run is not None]
        if len(runs) < 2:
            continue

        centre = sum(run == TOP for run in runs) / len(runs)
        middle = (len(runs) - 1) / 2
        for use, run in enumerate(runs):
            above.append((run == TOP) - centre)
            uses.append(use - middle)

    above = numpy.array(above)
    uses = numpy.array(uses)

    return float((above * uses).sum() / (uses**2).sum())


def write(
    shape: list[list[int | None]], letters: list[int], machine: str, strength: float, rng: random.Random
) -> tuple[list[list[int | None]], list[int]]:
    """
    A run and a letter into every gallows word of the shape.

    Returns:
        The runs (None for a word that is not a gallows word), and the letters read back.

    Raises:
        ValueError: When the machine is unknown or the letters run out.
    """
    if machine not in ("ladder", "falling chance", "no memory"):
        raise ValueError(f"unknown machine: {machine}")

    stream = iter(letters)
    text = []
    read = []
    for line in shape:
        level = rng.choices((2, 1, 0), weights=(0.30, 0.25, 0.45))[0]
        before = None
        use = 0
        written = []
        for word in line:
            if word is None:
                written.append(None)
                if machine == "ladder" and rng.random() < 0.5:
                    level = rng.choices((2, 1, 0), weights=(0.40, 0.25, 0.35))[0]
                continue

            letter = next(stream, None)
            if letter is None:
                raise ValueError("not enough letters for the words")

            if machine == "ladder":
                run = level
                if rng.random() < strength:
                    level = max(0, level - 1)
                elif rng.random() < 0.5:
                    level = rng.choices((2, 1, 0), weights=(0.30, 0.25, 0.45))[0]
            else:
                long_chance = 0.33 - 0.04 * use if machine == "falling chance" else 0.25
                long_chance = max(0.02, long_chance)
                run = rng.choices((2, 1, 0), weights=(long_chance, 0.20, 0.80 - long_chance))[0]
                if machine == "falling chance" and before is not None and rng.random() < 0.1:
                    run = before

            written.append(run)
            read.append(letter)
            before = run
            use += 1

        text.append(written)

    return text, read


def described(book: dict, first_lines: bool) -> list[list[int | None]]:
    """
    Every line of the book as the run of `e` of its gallows words (0, 1, 2 for two and more), None for other words.
    """
    text = []
    for paragraphs in book.values():
        for paragraph in paragraphs:
            for line in paragraph:
                if not first_lines and line.line_in_para == 0:
                    continue

                text.append([describe(word) for word in line.words])

    return text


def describe(word: str) -> int | None:
    tokens = TOKEN.findall(word)
    for index, token in enumerate(tokens):
        if token.endswith("h"):
            return None

        if token in GALLOWS:
            run = 0
            while index + 1 + run < len(tokens) and tokens[index + 1 + run] == "e":
                run += 1

            return min(run, TOP)

    return None


@dataclass(frozen=True)
class Verdict:
    counts: tuple[int, ...]
    ratios: tuple[float, ...]
    index: float
    z: float
    reach: int
    deals: int
    down: int
    up: int
    sign_z: float


if __name__ == "__main__":
    main()
