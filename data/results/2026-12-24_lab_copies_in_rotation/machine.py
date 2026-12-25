"""
Copies in rotation (lab task 03): when the same rest of a word comes again in a line, is the gallows changed?

Anchor: f85r1.5 `tchedy kchedy qodaiin olkeedy oraiin olshedy okchy kedy tedy tdam`: twice the same rest twice in a
row (`chedy`, `edy`), and both times the gallows is swapped. RemoteFox's prior of 15 Dec 2026 (translated): every
sign of the seventeen gets a letter, "and I would go in turns, first, second, third, fourth". The row stands four
times on the wheel, so a letter has four copies; the gallows would say which copy was taken.

Machine `rotation`: every letter has a pointer to one of its copies; the writer takes the copy under the pointer and
moves the pointer on (cycle of 2 or of 4 copies), with strength h, otherwise a random copy. The word is the copy
(written as the gallows) and the letter (written as the rest); the reader takes the letter from the rest.
Machine `nearest`: the hand takes the copy nearest to where the disc stands (run `discs_in_turn`), so the same
letter twice gives the same copy. Machine `no memory`: a random copy every time.

Measure: pairs of gallows words up to six words apart inside a line (first and last word left out). Share of pairs
with the same gallows, for pairs with the same rest and for pairs with different rests, each above the same share
with the gallows dealt among the gallows words of the line. `difference` = same rest minus different rests: below
zero for a rotation, above zero for the nearest copy. For pairs with the same rest also: the next use of that rest
in the line (`next`) against the one after it (`second`); a cycle of two returns on the second.

Null: the gallows of the gallows words dealt among their places in the line.

What is merged or left out: the rest is everything after the first gallows (variant `ending`: without the run of
`e`); words whose first tall sign is a bench are not gallows words.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_copies_in_rotation/machine.py
"""

from __future__ import annotations

import re
import sys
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

ROW = 17
COPIES = 4
PLACES = ROW * COPIES
FARTHEST = 6
DEALS = 500
PLANT_DEALS = 200
PLANT_TEXTS = 10
SEEN = 0.01
STRENGTHS = (1.0, 0.3, 0.15)
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")
GALLOWS = frozenset("ktpf")
ANCHOR = ("f85r1", "f85r1.5")
GROUPS = ("same rest", "different rests", "same rest, next", "same rest, second", "same rest, neighbours")


def main() -> None:
    parser = argparse.ArgumentParser(description="Copies in rotation: the gallows on a repeated rest.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    show_anchor()
    shape = [[word is not None for word in line] for line in described(harness.load_b("zl"), "rest")]
    show_machines(shape, args.seed)
    show_plants(shape, args.seed)
    show_text(args.seed)


def show_anchor() -> None:
    page, locus = ANCHOR
    line = next(line for line in harness.load_clean(page) if line.locus == locus)
    cells = []
    for word in line.words:
        cut = describe(word, "rest")
        cells.append(word if cut is None else f"{word}[{cut.mark}|{cut.rest}]")

    print(f"Anchor {locus}, gallows words as gallows|rest: " + " ".join(cells))
    print()


def show_machines(shape: list[list[bool]], seed: int) -> None:
    letters = latin()
    for name in ("rotation of 2", "rotation of 4", "nearest", "no memory"):
        text = write(shape, letters, name, 1.0, random.Random(seed))
        count = sum(word is not None for line in text for word in line)
        assert read(text) == letters[:count]
        sample = " ".join(f"{word.mark}:{word.rest}" for word in text[0] if word is not None)
        print(f"Machine `{name}`: {count} letters written into the gallows words of language B and read back.")
        print(f"  first line, copy:letter: {sample}")

    print()


def show_plants(shape: list[list[bool]], seed: int) -> None:
    letters = latin()
    print(
        f"Control: {PLANT_TEXTS} texts for each row, {PLANT_DEALS} deals each; means. Shares of pairs with the same copy above"
    )
    print(f"the deals. Seen = under {SEEN:.0%} of the deals have the difference as far from zero on that side.")
    print(
        "  machine         strength   same rest   different rests   difference   z       seen low  seen high   next      second"
    )
    for name in ("rotation of 2", "rotation of 4", "nearest", "no memory"):
        for strength in STRENGTHS if name != "no memory" else (0.0,):
            rows = []
            for number in range(PLANT_TEXTS):
                rng = random.Random(f"{seed}/{name}/{strength}/{number}")
                start = rng.randrange(len(letters))
                text = write(shape, letters[start:] + letters[:start], name, strength, rng)
                rows.append(judge(text, PLANT_DEALS, numpy.random.default_rng(seed + number)))

            low = sum(row.low < SEEN * row.deals for row in rows)
            high = sum(row.high < SEEN * row.deals for row in rows)
            print(
                f"  {name:14s}  {strength:<8.2f}   {mean(rows, GROUPS[0]):+.4f}     {mean(rows, GROUPS[1]):+.4f}           "
                f"{sum(row.difference for row in rows) / len(rows):+.4f}      {sum(row.z for row in rows) / len(rows):+5.1f}   "
                f"{low:2d}/{len(rows)}     {high:2d}/{len(rows)}       {mean(rows, GROUPS[2]):+.4f}   {mean(rows, GROUPS[3]):+.4f}"
            )

    print()


def show_text(seed: int) -> None:
    print(
        f"Language B, gallows words among the inner words of a line, pairs up to {FARTHEST} words apart, {DEALS} deals."
    )
    print(
        "Shares of pairs with the same gallows above the deals; low / high = deals with the difference as far down / up."
    )
    print(
        "  reading  rest taken   lines          pairs same/different   same rest   different rests   difference   z       low      high      next (pairs)      second (pairs)    neighbours (pairs)"
    )
    for reading in ("zl", "it"):
        book = harness.load_b(reading)
        for cut in ("rest", "ending"):
            for label, first_lines in (("all", True), ("no first", False)):
                row = judge(described(book, cut, first_lines), DEALS, numpy.random.default_rng(seed))
                print(
                    f"  {reading:7s}  {cut:10s}   {label:12s}   {row.pairs[GROUPS[0]]:5d} / {row.pairs[GROUPS[1]]:<6d}         "
                    f"{row.above[GROUPS[0]]:+.4f}     {row.above[GROUPS[1]]:+.4f}           {row.difference:+.4f}      {row.z:+5.2f}   "
                    f"{row.low:3d}/{row.deals}  {row.high:3d}/{row.deals}   "
                    + "   ".join(f"{row.above[group]:+.4f} ({row.pairs[group]:4d})" for group in GROUPS[2:])
                )

    print()


def mean(rows: list[Verdict], group: str) -> float:
    return sum(row.above[group] for row in rows) / len(rows)


def judge(text: list[list[Word | None]], deals: int, rng: numpy.random.Generator) -> Verdict:
    """
    Shares of pairs with the same gallows in every group of pairs, above their means in the deals.

    Returns:
        The shares above the deals, the numbers of pairs, the difference `same rest` minus `different rests`
        above the deals, in spreads of the deals, and how many deals have it as low and as high.
    """
    codes: dict = {}
    marks = []
    line_of = []
    first = []
    second = []
    group_of = {group: [] for group in GROUPS}
    for number, line in enumerate(text):
        places = [place for place, word in enumerate(line) if word is not None]
        base = len(marks)
        for place in places:
            marks.append(codes.setdefault(line[place].mark, len(codes)))
            line_of.append(number)

        for left in range(len(places)):
            between = 0
            for right in range(left + 1, len(places)):
                if places[right] - places[left] > FARTHEST:
                    break

                same = line[places[left]].rest == line[places[right]].rest
                first.append(base + left)
                second.append(base + right)
                group_of[GROUPS[0]].append(same)
                group_of[GROUPS[1]].append(not same)
                group_of[GROUPS[2]].append(same and between == 0)
                group_of[GROUPS[3]].append(same and between == 1)
                group_of[GROUPS[4]].append(same and places[right] - places[left] == 1)
                between += same

    marks = numpy.array(marks)
    line_of = numpy.array(line_of)
    first = numpy.array(first)
    second = numpy.array(second)
    masks = numpy.array([group_of[group] for group in GROUPS], dtype=float)
    counts = masks.sum(axis=1)
    weights = masks / numpy.maximum(counts, 1.0)[:, None]

    own = weights @ (marks[first] == marks[second])
    dealt = numpy.empty((deals, len(GROUPS)))
    for deal in range(deals):
        shuffled = marks[numpy.lexsort((rng.random(len(marks)), line_of))]
        dealt[deal] = weights @ (shuffled[first] == shuffled[second])

    above = own - dealt.mean(axis=0)
    differences = dealt[:, 0] - dealt[:, 1]
    centre = float(differences.mean())
    spread = float(differences.std())
    difference = float(own[0] - own[1]) - centre

    return Verdict(
        dict(zip(GROUPS, (float(value) for value in above))),
        dict(zip(GROUPS, (int(value) for value in counts))),
        difference,
        difference / spread if spread else 0.0,
        int((differences - centre <= difference).sum()),
        int((differences - centre >= difference).sum()),
        deals,
    )


def write(
    shape: list[list[bool]], letters: list[int], machine: str, strength: float, rng: random.Random
) -> list[list[Word | None]]:
    """
    One letter into every gallows word of the shape; the copy is chosen by the machine, a random copy otherwise.

    Raises:
        ValueError: When the machine is unknown or the letters run out.
    """
    stream = iter(letters)
    text = []
    for line in shape:
        pointer = [rng.randrange(COPIES) for _ in range(ROW)]
        stands = rng.randrange(PLACES)
        written = []
        for is_gallows in line:
            if not is_gallows:
                written.append(None)
                continue

            letter = next(stream, None)
            if letter is None:
                raise ValueError("not enough letters for the words")

            copy = rng.randrange(COPIES)
            if machine == "no memory" or rng.random() >= strength:
                pass
            elif machine.startswith("rotation of "):
                cycle = int(machine.removeprefix("rotation of "))
                copy = pointer[letter] % cycle
                pointer[letter] = (copy + 1) % cycle
            elif machine == "nearest":
                copy = min(range(COPIES), key=lambda one: distance(letter + ROW * one, stands))
            else:
                raise ValueError(f"unknown machine: {machine}")

            stands = letter + ROW * copy
            written.append(Word(copy, letter))

        text.append(written)

    return text


def read(text: list[list[Word | None]]) -> list[int]:
    return [word.rest for line in text for word in line if word is not None]


def distance(first: int, second: int) -> int:
    return min((first - second) % PLACES, (second - first) % PLACES)


def latin() -> list[int]:
    return [int(letter) for letter in folded17.plain("latin", 30000)]


def described(book: dict, cut: str, first_lines: bool = True) -> list[list[Word | None]]:
    """
    The inner words (first and last left out) of every line: a gallows word as gallows and rest, any other as None.
    """
    text = []
    for paragraphs in book.values():
        for paragraph in paragraphs:
            for line in paragraph:
                if not first_lines and line.line_in_para == 0:
                    continue

                inner = [describe(word, cut) for word in line.words[1:-1]]
                if inner:
                    text.append(inner)

    return text


def describe(word: str, cut: str) -> Word | None:
    """
    Gallows and rest of a word whose first tall sign is a bare gallows; `ending` leaves the run of `e` out of the rest.
    """
    tokens = TOKEN.findall(word)
    for index, token in enumerate(tokens):
        if token.endswith("h"):
            return None

        if token in GALLOWS:
            after = tokens[index + 1 :]
            if cut == "ending":
                while after and after[0] == "e":
                    after = after[1:]

            return Word(token, "".join(after))

    return None


@dataclass(frozen=True)
class Word:
    mark: str | int
    rest: str | int


@dataclass(frozen=True)
class Verdict:
    above: dict[str, float]
    pairs: dict[str, int]
    difference: float
    z: float
    low: int
    high: int
    deals: int


if __name__ == "__main__":
    main()
