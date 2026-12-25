"""
The start of a line: beaks taken in turns, or only "do not start like the line above"?

The first sign of a line avoids the first sign of the line right above it (main repo I46, I670) and two lines lower
there is a slight excess (I46). Direction 6 (a slow ring that goes on from line to line) and the hand taking the
beaks in turns would write that: beak `line number mod p` keeps the sign it showed last, so a line starts like the
line `p` above it. A plain rule that keeps two neighbouring lines from starting alike writes it too: avoiding the
line above makes a line start like the line two above more often, with no memory past one line.

Machine `Beaks(p)`, both ways: the start of a line is a RETURN (the sign its beak showed last in this paragraph) or
a NEW sign; `write(read(starts)) == starts` on every paragraph, and the writer refuses a NEW sign equal to the kept
one.

Count: among pairs of lines of one paragraph `d` lines apart (first lines of paragraphs left out), the share that
start with the same sign, minus what dealing the starts inside the paragraph gives (exact expectation).

Control: chains over lines that keep what every paragraph starts with. The starts of a paragraph are put in a new
order, drawn with a weight built only from pairs standing one under the other (how often a pair stands so in the
book against dealing inside paragraphs); the scale of the weights is set so that the chains avoid the line above
as much as the text. A chain has no memory past one line. A chain drawn from the table of the whole book does not
do: paragraphs have favourite starts, the table mixes them in and the chain avoids the line above three times
less than the text. Plants: `Beaks(p)` written into the chains, with a strength a line takes the start of the
line `p` above.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_line_start_beaks/machine.py
"""

from __future__ import annotations

import re
import sys
import math
import random
import argparse
from pathlib import Path
from itertools import pairwise
from collections import Counter

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

CHAINS = 200
SWEEPS = 8
TRIALS = 20
SCALES = (1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.4)
STRENGTH = 0.1
DISTANCES = (1, 2, 3, 4, 5, 6)
PERIODS = (2, 3, 4)
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")

Starts = list[str]


def main() -> None:
    parser = argparse.ArgumentParser(description="Line starts: beaks in turns or avoiding the line above.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    show_anchors()
    for reading in ("zl", "it"):
        paragraphs = starts_of(reading)
        rng = random.Random(f"{args.seed}/{reading}")
        for period in PERIODS:
            print(f"{reading}: {both_ways(paragraphs, Beaks(period))}")

        scale, avoided = fitted_scale(paragraphs, rng)
        print(
            f"{reading}: pulls of pairs one under the other at scale {scale}: the chains avoid the line above by {avoided:+.2f} points"
        )
        pull = pulls_of(paragraphs, scale)
        chains = [chain_of(paragraphs, pull, rng) for _ in range(CHAINS)]
        chained = [above_deal(chain) for chain in chains]
        plants = {
            period: [above_deal(planted(chain, Beaks(period), STRENGTH, rng)) for chain in chains] for period in PERIODS
        }
        own = above_deal(paragraphs)
        print(
            f"{reading}: {sum(len(starts) for starts in paragraphs)} lines in {len(paragraphs)} paragraph bodies; "
            f"same start, points of share above the deal inside the paragraph; chain: mean ± spread of {CHAINS}; "
            f"plants at strength {STRENGTH}."
        )
        print(
            "  lines apart   pairs   manuscript   chain over lines     z      reach       "
            + "      ".join(f"beaks {period}    z " for period in PERIODS)
        )
        for row, distance in enumerate(DISTANCES):
            values = [chain[0][row] for chain in chained]
            mean = sum(values) / len(values)
            spread = (sum((value - mean) ** 2 for value in values) / len(values)) ** 0.5
            cells = []
            for period in PERIODS:
                planted_mean = sum(plant[0][row] for plant in plants[period]) / CHAINS
                cells.append(f"{planted_mean:+6.2f}  {(planted_mean - mean) / spread:+5.1f}")

            reach = sum(value >= own[0][row] for value in values)
            print(
                f"  {distance}             {own[1][row]:5d}   {own[0][row]:+6.2f}       {mean:+6.2f} ± {spread:4.2f}   "
                f"{(own[0][row] - mean) / spread:+5.1f}   {reach:3d}/{CHAINS}     " + "     ".join(cells)
            )

        print(flush=True)


def show_anchors() -> None:
    print("Anchors, line starts down the clean pages (a new paragraph after `|`):")
    for page in ("f66r", "f85r1"):
        signs = []
        paragraph = None
        for line in harness.load_clean(page):
            words = [word for word in line.words if word.isalpha()]
            if len(words) < 3:
                continue

            if paragraph is not None and line.para_idx != paragraph:
                signs.append("|")

            paragraph = line.para_idx
            signs.append(TOKEN.findall(words[0])[0])

        print(f"  {page}: {' '.join(signs)}")

    print()


def both_ways(paragraphs: list[Starts], machine: Beaks) -> str:
    returns = 0
    lines = 0
    for starts in paragraphs:
        message = machine.read(starts)
        assert machine.write(message) == starts
        assert machine.read(machine.write(message)) == message
        returns += sum(move[0] == "return" for move in message)
        lines += len(starts)

    return (
        f"beaks {machine.period}: write(read(starts)) == starts on {len(paragraphs)}/{len(paragraphs)} paragraphs; "
        f"{returns} of {lines} line starts read as RETURN ({returns / lines:.1%})"
    )


def above_deal(paragraphs: list[Starts]) -> tuple[list[float], list[int]]:
    """
    For every distance: the share of pairs with the same start minus the exact share under dealing the starts
    inside the paragraph, in points; and the number of pairs.
    """
    same = [0.0] * len(DISTANCES)
    dealt = [0.0] * len(DISTANCES)
    pairs = [0] * len(DISTANCES)
    for starts in paragraphs:
        count = len(starts)
        if count < 2:
            continue

        expected = sum(number * (number - 1) for number in Counter(starts).values()) / (count * (count - 1))
        for row, distance in enumerate(DISTANCES):
            for upper in range(count - distance):
                same[row] += starts[upper] == starts[upper + distance]
                dealt[row] += expected
                pairs[row] += 1

    return [(same[row] - dealt[row]) / max(1, pairs[row]) * 100 for row in range(len(DISTANCES))], pairs


def chain_of(paragraphs: list[Starts], pull: dict[tuple[str, str], float], rng: random.Random) -> list[Starts]:
    """
    Every paragraph keeps its own starts and gets them in a new order: orders are drawn with a weight that is the
    product of the pulls of the pairs standing one under the other (swaps accepted by that weight).
    """
    out = []
    for starts in paragraphs:
        written = list(starts)
        rng.shuffle(written)
        count = len(written)
        for _ in range(SWEEPS * count if count > 2 else 0):
            left, right = rng.sample(range(count), 2)
            if written[left] == written[right]:
                continue

            touched = {place for place in (left - 1, left, right - 1, right) if 0 <= place < count - 1}
            before = sum(pull[written[place], written[place + 1]] for place in touched)
            written[left], written[right] = written[right], written[left]
            after = sum(pull[written[place], written[place + 1]] for place in touched)
            if after < before and rng.random() >= math.exp(after - before):
                written[left], written[right] = written[right], written[left]

        out.append(written)

    return out


def pulls_of(paragraphs: list[Starts], scale: float) -> dict[tuple[str, str], float]:
    """
    For every pair of starts: the logarithm of how often they stand one under the other against dealing the starts
    inside the paragraph, times the scale.
    """
    seen: Counter = Counter()
    dealt: Counter = Counter()
    signs = sorted({sign for starts in paragraphs for sign in starts})
    for starts in paragraphs:
        counts = Counter(starts)
        seen.update(pairwise(starts))
        for upper, above in counts.items():
            for lower, below in counts.items():
                dealt[upper, lower] += above * (below - (upper == lower)) / len(starts)

    return {
        (upper, lower): scale * math.log((seen[upper, lower] + 0.5) / (dealt[upper, lower] + 0.5))
        for upper in signs
        for lower in signs
    }


def fitted_scale(paragraphs: list[Starts], rng: random.Random) -> tuple[float, float]:
    """
    The scale of the pulls at which the chains avoid the line above as much as the text does.
    """
    target = above_deal(paragraphs)[0][0]
    best = (1.0, float("inf"))
    for scale in SCALES:
        pull = pulls_of(paragraphs, scale)
        got = sum(above_deal(chain_of(paragraphs, pull, rng))[0][0] for _ in range(TRIALS)) / TRIALS
        if abs(got - target) < abs(best[1] - target):
            best = (scale, got)

    return best


def planted(base: list[Starts], machine: Beaks, strength: float, rng: random.Random) -> list[Starts]:
    out = []
    for starts in base:
        written: Starts = []
        for place, sign in enumerate(starts):
            if place >= machine.period and rng.random() < strength:
                sign = written[place - machine.period]

            written.append(sign)

        assert machine.write(machine.read(written)) == written
        out.append(written)

    return out


def starts_of(reading: str) -> list[Starts]:
    """
    The first sign of every line of a paragraph body (the first line of the paragraph left out), language B.
    """
    book = harness.load_b(reading, min_words=1)
    paragraphs = []
    for _, found in sorted(book.items()):
        for paragraph in found:
            starts = [TOKEN.findall(line.words[0])[0] for line in paragraph[1:] if TOKEN.findall(line.words[0])]
            if len(starts) > 1:
                paragraphs.append(starts)

    return paragraphs


class Beaks:
    """
    The beaks are taken in turns, one for a line; a beak keeps the sign it showed last in the paragraph.
    """

    def __init__(self, period: int) -> None:
        self.period = period

    def read(self, starts: Starts) -> list[tuple]:
        kept: dict[int, str] = {}
        message = []
        for place, sign in enumerate(starts):
            beak = place % self.period
            message.append(("return",) if kept.get(beak) == sign else ("new", sign))
            kept[beak] = sign

        return message

    def write(self, message: list[tuple]) -> Starts:
        kept: dict[int, str] = {}
        starts = []
        for place, move in enumerate(message):
            beak = place % self.period
            if move[0] == "return":
                sign = kept[beak]
            else:
                sign = move[1]
                assert kept.get(beak) != sign

            kept[beak] = sign
            starts.append(sign)

        return starts


if __name__ == "__main__":
    main()
