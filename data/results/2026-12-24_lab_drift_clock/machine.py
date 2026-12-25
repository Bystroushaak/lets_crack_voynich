"""
Drift clock (lab task 03): what moves the drift of `k` to `t` and of long runs of `e` along a line?

Anchor: f66r.53 `shdy qotedy chdy chedy qotedal chcpheor ykady dar qotey kolar` and the count of lab run M35: from
left to right in a line the share of `t` among `k` and `t` grows (1.9 points a word) and words with `ee` get rarer.
Run `discs_in_turn` found two clocks in the memory of the hand: the choice of the gallows fades with the next
gallows word, the run of `e` with every word. If a part of the wheel creeps as the line is written, the same
question holds for the creep: does it step with every word, or only when a gallows word is written?

Machine: every gallows word takes a letter (the reader takes it back), a mark that is `t` with a chance that grows
by a step and a long run with a chance that falls by a step. `by word`: one step for every word of the line before
it. `by use`: one step for every gallows word of the line before it. `by use, others back`: as `by use`, and every
other word before it gives a part of the long run back. `first only`: only the first gallows word of a line has
the long run more often, nothing steps. The steps are of the size found in the manuscript.

Measure: gallows words that are not first or last in their line, marks `k` and `t` only. Two slopes of the share of
`t` (and of runs of two and more `e`, and of words that begin with `q`), fitted together inside the lines (the mean of the line taken
off): `per use` = change with one more gallows word before it in the line, `per word` = change with one more word
before it, each with the other held.

Null: the marks and runs of the counted words of a line dealt among their places in the line.

Control: both machines written into the lines of language B with the steps of the manuscript.

What is merged or left out: a word is a gallows word when its first tall sign is a bare gallows; `p` and `f` words
are left out of the count but counted as uses; first lines of paragraphs are a separate row.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_drift_clock/machine.py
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

DEALS = 500
PLANT_DEALS = 200
PLANT_TEXTS = 10
SEEN = 0.01
MACHINES = ("by word", "by use", "by use, others back", "first only")
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")
GALLOWS = frozenset("ktpf")
PROPERTIES = ("t", "long run", "q")
ANCHOR = ("f66r", "f66r.53")


def main() -> None:
    parser = argparse.ArgumentParser(description="Drift clock: by word or by use of a gallows word.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    show_anchor()
    shape = described(harness.load_b("zl"), "inner")
    show_machines(shape, args.seed)
    show_plants(shape, args.seed)
    show_text(args.seed)


def show_anchor() -> None:
    page, locus = ANCHOR
    line = next(line for line in harness.load_clean(page) if line.locus == locus)
    cells = []
    use = 0
    for place, word in enumerate(line.words):
        mark = describe(word)[0]
        cells.append(word if mark is None else f"{word}[{mark}, word {place}, use {use}]")
        use += mark is not None

    print(f"Anchor {locus}: " + " ".join(cells))
    print()


def show_machines(shape: list[list[Word]], seed: int) -> None:
    letters = [int(letter) for letter in folded17.plain("latin", 30000)]
    for name in MACHINES:
        text, written = write(shape, letters, name, random.Random(seed))
        assert written == letters[: len(written)]
        marks = " ".join(f"{word.mark}{word.letter}" for word in text[0] if word.mark is not None)
        print(f"Machine `{name}`: {len(written)} letters written into the gallows words of language B and read back.")
        print(f"  first line, mark and letter: {marks}")

    print()


def show_plants(shape: list[list[Word]], seed: int) -> None:
    letters = [int(letter) for letter in folded17.plain("latin", 30000)]
    print(
        f"Control: {PLANT_TEXTS} texts of each machine, {PLANT_DEALS} deals each; means of the slopes (share per step)."
    )
    print(f"Seen up / down = texts where under {SEEN:.0%} of the deals have the slope as high / as low.")
    print("  machine               property    per use    z       up     down     per word   z       up     down")
    for name in MACHINES:
        texts = []
        for number in range(PLANT_TEXTS):
            rng = random.Random(f"{seed}/{name}/{number}")
            start = rng.randrange(len(letters))
            texts.append(write(shape, letters[start:] + letters[:start], name, rng)[0])

        for property_name in PROPERTIES[:2]:
            rows = [
                judge(text, property_name, PLANT_DEALS, numpy.random.default_rng(seed + number))
                for number, text in enumerate(texts)
            ]
            print(
                f"  {name:20s}  {property_name:9s}   {mean(rows, 'per_use'):+.4f}    {mean(rows, 'use_z'):+5.1f}   "
                f"{seen(rows, 'use_up'):2d}/{len(rows)}  {seen(rows, 'use_down'):2d}/{len(rows)}    "
                f"{mean(rows, 'per_word'):+.4f}    {mean(rows, 'word_z'):+5.1f}   {seen(rows, 'word_up'):2d}/{len(rows)}  {seen(rows, 'word_down'):2d}/{len(rows)}"
            )

    print()


def show_text(seed: int) -> None:
    print(f"Language B, {DEALS} deals. Up / down = deals with the slope as high / as low as in the text.")
    print(
        "  reading  lines              property    words    share    per use    z       up       down      per word   z       up       down"
    )
    for reading in ("zl", "it"):
        book = harness.load_b(reading)
        for lines in ("inner", "first", "all"):
            text = described(book, lines)
            for property_name in PROPERTIES:
                row = judge(text, property_name, DEALS, numpy.random.default_rng(seed))
                print(
                    f"  {reading:7s}  {lines + ' lines':17s}  {property_name:9s}   {row.words:5d}   {row.share:.3f}    "
                    f"{row.per_use:+.4f}    {row.use_z:+5.2f}   {row.use_up:3d}/{row.deals}  {row.use_down:3d}/{row.deals}   "
                    f"{row.per_word:+.4f}    {row.word_z:+5.2f}   {row.word_up:3d}/{row.deals}  {row.word_down:3d}/{row.deals}"
                )

    print()


def mean(rows: list[Verdict], name: str) -> float:
    return sum(getattr(row, name) for row in rows) / len(rows)


def seen(rows: list[Verdict], name: str) -> int:
    return sum(getattr(row, name) < SEEN * row.deals for row in rows)


def judge(text: list[list[Word]], property_name: str, deals: int, rng: numpy.random.Generator) -> Verdict:
    """
    The two slopes of a share among the counted gallows words, each above its mean in the deals.

    Returns:
        The number of counted words and the share; the slope per use (inside the place of the line) and per word
        (inside the number of uses before), in spreads of the deals, and how many deals are as high and as low.
    """
    values = []
    line_of = []
    place_of = []
    use_of = []
    for number, line in enumerate(text):
        use = 0
        for place, word in enumerate(line):
            if word.mark is None:
                continue

            if 0 < place < len(line) - 1 and word.mark in "kt":
                values.append(float(value_of(word, property_name)))
                line_of.append(number)
                place_of.append(place)
                use_of.append(use)

            use += 1

    values = numpy.array(values)
    line_of = numpy.array(line_of)
    place_of = numpy.array(place_of, dtype=float)
    use_of = numpy.array(use_of, dtype=float)
    weights = slopes_inside_lines(numpy.stack([use_of, place_of]), line_of)

    own = weights @ values
    dealt = numpy.empty((deals, 2))
    for deal in range(deals):
        dealt[deal] = weights @ values[numpy.lexsort((rng.random(len(values)), line_of))]

    above = own - dealt.mean(axis=0)
    spread = dealt.std(axis=0)
    centred_deals = dealt - dealt.mean(axis=0)
    up = (centred_deals >= above).sum(axis=0)
    down = (centred_deals <= above).sum(axis=0)
    z = above / numpy.where(spread > 0, spread, 1.0)

    return Verdict(
        len(values),
        float(values.mean()),
        float(above[0]),
        float(z[0]),
        int(up[0]),
        int(down[0]),
        float(above[1]),
        float(z[1]),
        int(up[1]),
        int(down[1]),
        deals,
    )


def value_of(word: Word, property_name: str) -> bool:
    if property_name == "t":
        return word.mark == "t"

    if property_name == "long run":
        return word.run >= 2

    return word.q


def slopes_inside_lines(steps: numpy.ndarray, line_of: numpy.ndarray) -> numpy.ndarray:
    """
    Weights that turn values into their slopes on both kinds of steps at once, inside the lines.

    The mean of the line is taken off every kind of step, so what differs between lines cannot enter; the two
    slopes are the least-squares fit on what is left, each with the other held.
    """
    inside = steps.astype(float).copy()
    for number in numpy.unique(line_of):
        here = line_of == number
        inside[:, here] -= inside[:, here].mean(axis=1, keepdims=True)

    return numpy.linalg.solve(inside @ inside.T, inside)


def write(
    shape: list[list[Word]], letters: list[int], machine: str, rng: random.Random
) -> tuple[list[list[Word]], list[int]]:
    """
    A letter, a mark and a run into every gallows word of the shape, with the chances of the machine.

    Returns:
        The text, and the letters read back from it.

    Raises:
        ValueError: When the letters run out.
    """
    stream = iter(letters)
    text = []
    for line in shape:
        written = []
        use = 0
        for place, word in enumerate(line):
            if word.mark is None:
                written.append(word)
                continue

            letter = next(stream, None)
            if letter is None:
                raise ValueError("not enough letters for the words")

            t_chance, long_chance = chances(machine, use, place - use)
            written.append(
                Word("t" if rng.random() < t_chance else "k", 2 if rng.random() < long_chance else 1, False, letter)
            )
            use += 1

        text.append(written)

    return text, [word.letter for line in text for word in line if word.mark is not None]


def chances(machine: str, uses: int, others: int) -> tuple[float, float]:
    """
    Chance of `t` and of a long run for a gallows word with that many gallows words and other words before it.

    Raises:
        ValueError: When the machine is unknown.
    """
    if machine == "by word":
        return 0.25 + 0.019 * (uses + others), 0.33 - 0.020 * (uses + others)

    if machine == "by use":
        return 0.25 + 0.035 * uses, 0.33 - 0.040 * uses

    if machine == "by use, others back":
        return 0.25 + 0.035 * uses, 0.33 - 0.040 * uses + 0.018 * others

    if machine == "first only":
        return 0.30, 0.25 + (0.08 if uses == 0 else 0.0)

    raise ValueError(f"unknown machine: {machine}")


def described(book: dict, lines: str) -> list[list[Word]]:
    """
    Every line of the book as words with the mark of a gallows word (None otherwise) and its run of `e`.

    `lines`: `inner` leaves out the first lines of paragraphs, `first` takes only them, `all` takes every line.
    """
    text = []
    for paragraphs in book.values():
        for paragraph in paragraphs:
            for line in paragraph:
                first = line.line_in_para == 0
                if (lines == "inner" and first) or (lines == "first" and not first):
                    continue

                text.append([Word(*describe(word), word.startswith("q"), -1) for word in line.words])

    return text


def describe(word: str) -> tuple[str | None, int]:
    tokens = TOKEN.findall(word)
    for index, token in enumerate(tokens):
        if token.endswith("h"):
            return None, 0

        if token in GALLOWS:
            run = 0
            while index + 1 + run < len(tokens) and tokens[index + 1 + run] == "e":
                run += 1

            return token, run

    return None, 0


@dataclass(frozen=True)
class Word:
    mark: str | None
    run: int
    q: bool
    letter: int


@dataclass(frozen=True)
class Verdict:
    words: int
    share: float
    per_use: float
    use_z: float
    use_up: int
    use_down: int
    per_word: float
    word_z: float
    word_up: int
    word_down: int
    deals: int


if __name__ == "__main__":
    main()
