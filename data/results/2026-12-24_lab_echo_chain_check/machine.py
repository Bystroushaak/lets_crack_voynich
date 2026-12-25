"""
Check of the two-word echo window of lab runs M44 and M45 against a chain of words.

M44 and M45 (neon2) find, above a shuffle inside the paragraph: rare bodies of words come again one and two words
later in a line and not three; a word with the same core and another ending comes again two words later, hardly
next to it; the same ending with another core is most frequent next to it. Run `clock_null_check` showed that
"clocks" along a line can be made by the seam alone. The same control is put on the echoes here.

Check: the counts of M45, with its own split of a word (`me_col`, `is_edit_dist_1` are taken from its machine), on
the manuscript and on chain texts: lines of the same lengths in the same paragraphs, the first word of a line drawn
from the first words of lines, every next word from the words that follow the same word in the book (`whole word`),
or a word with the same last sign (`last sign`). A chain has no memory beyond one word, so whatever it shows two
and three words apart comes from steps of one word.

Measure: share of pairs of words of one line, one, two and three words apart, that match in the given way, above
the mean of the same share after the words of every paragraph are shuffled.

No machine is written here: the control is the chain text.

Run from the repository root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_echo_chain_check/machine.py
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from itertools import pairwise
from collections import Counter

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

SHUFFLES = 8
CHAINS = 10
LAGS = (1, 2, 3)
ORDERS = ("whole word", "last sign")
MATCHES = ("rare body again", "same core, other ending", "same ending, other core", "one sign apart")

Paragraph = list[list[str]]
BODIES: dict[str, tuple[str, str]] = {}
NEAR: dict[tuple[str, str], bool] = {}


def main() -> None:
    parser = argparse.ArgumentParser(description="Echo window of M44 and M45 against a chain of words.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    m45 = machine_m45()
    for reading in ("zl", "it"):
        book = harness.load_b(reading, min_words=3)
        paragraphs = [
            [list(line.words) for line in paragraph] for _, found in sorted(book.items()) for paragraph in found
        ]
        own = above_shuffle(paragraphs, m45, random.Random(args.seed))
        chains = {}
        for order in ORDERS:
            rng = random.Random(f"{args.seed}/{order}")
            chains[order] = numpy.array(
                [above_shuffle(chain_of(paragraphs, order, rng), m45, rng) for _ in range(CHAINS)]
            )

        print(
            f"{reading}: points of share above the shuffle inside the paragraph, {SHUFFLES} shuffles; chains: mean ± spread of {CHAINS}."
        )
        print("  match                      apart   manuscript   chain by whole word   z       chain by last sign   z")
        for row, match in enumerate(MATCHES):
            for column, lag in enumerate(LAGS):
                cells = []
                for order in ORDERS:
                    values = chains[order][:, row, column]
                    spread = float(values.std())
                    z = (own[row, column] - float(values.mean())) / spread if spread else 0.0
                    cells.append(f"{values.mean():+.2f} ± {spread:.2f}        {z:+5.1f}")

                print(f"  {match:25s}  {lag}       {own[row, column]:+.2f}        {cells[0]}   {cells[1]}")

        print()


def above_shuffle(paragraphs: list[Paragraph], m45, rng: random.Random) -> numpy.ndarray:
    """
    For every kind of match and every distance: the share of matching pairs minus its mean over the shuffles.
    """
    bodies = Counter(m45.me_col(word) for paragraph in paragraphs for line in paragraph for word in line)
    frequent = {body for body, _ in bodies.most_common(10)}
    own = shares_of(paragraphs, frequent, m45)
    shuffled = numpy.zeros_like(own)
    for _ in range(SHUFFLES):
        dealt = []
        for paragraph in paragraphs:
            words = [word for line in paragraph for word in line]
            rng.shuffle(words)
            lines = []
            at = 0
            for line in paragraph:
                lines.append(words[at : at + len(line)])
                at += len(line)

            dealt.append(lines)

        shuffled += shares_of(dealt, frequent, m45)

    return own - shuffled / SHUFFLES


def shares_of(paragraphs: list[Paragraph], frequent: set, m45) -> numpy.ndarray:
    """
    Percent of pairs inside a line that match, by kind of match (rows) and distance (columns); the counts of M45.
    """
    hits = [[0] * len(LAGS) for _ in MATCHES]
    totals = [[0] * len(LAGS) for _ in MATCHES]
    for paragraph in paragraphs:
        for line in paragraph:
            bodies = [BODIES.get(word) or BODIES.setdefault(word, m45.me_col(word)) for word in line]
            for column, lag in enumerate(LAGS):
                pairs = len(line) - lag
                if pairs <= 0:
                    continue

                for row in (1, 2, 3):
                    totals[row][column] += pairs

                for left in range(pairs):
                    first = bodies[left]
                    second = bodies[left + lag]
                    if first not in frequent:
                        totals[0][column] += 1
                        hits[0][column] += first == second

                    if first[0] == second[0]:
                        hits[1][column] += first[1] != second[1]
                    elif first[1] == second[1]:
                        hits[2][column] += 1

                    key = (line[left], line[left + lag])
                    near = NEAR.get(key)
                    if near is None:
                        near = NEAR.setdefault(key, m45.is_edit_dist_1(*key))

                    hits[3][column] += near

    return 100.0 * numpy.array(hits) / numpy.maximum(numpy.array(totals), 1)


def chain_of(paragraphs: list[Paragraph], order: str, rng: random.Random) -> list[Paragraph]:
    """
    The same paragraphs and line lengths, every next word drawn from the words that follow the same key in the book.
    """
    lines = [line for paragraph in paragraphs for line in paragraph]
    firsts = [line[0] for line in lines]
    everything = [word for line in lines for word in line]
    after: dict[str, list[str]] = {}
    for line in lines:
        for left, right in pairwise(line):
            after.setdefault(key_of(left, order), []).append(right)

    out = []
    for paragraph in paragraphs:
        written_paragraph = []
        for line in paragraph:
            word = rng.choice(firsts)
            written = [word]
            for _ in range(len(line) - 1):
                word = rng.choice(after.get(key_of(word, order)) or everything)
                written.append(word)

            written_paragraph.append(written)

        out.append(written_paragraph)

    return out


def key_of(word: str, order: str) -> str:
    return word if order == "whole word" else word[-1]


def machine_m45():
    """
    The machine of lab run M45, for its split of a word and its test of words one sign apart.
    """
    path = Path(__file__).resolve().parent.parent / "2026-12-24_lab_m45_rare_echo_crossline" / "machine.py"
    spec = importlib.util.spec_from_file_location("m45", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules["m45"] = module
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
