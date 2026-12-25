"""
A ring of line starts read off the text: does the order "what stands under what" close into a circle?

The table of line starts one under the other (Currier B) has a direction: under `q` comes `ch`, under `ch` comes
`t`, under `t` `y`, under `y` `d`, under `d` `q` again, each link forward above 1.25 times the deal and backward at
most 1.1 times. The drawn rings of f57v do not carry that order (`line_start_ring_walk`). Direction 1: the real
wheel is another configuration, to be read off the text.

Machine `RingWalk` (from `line_start_ring_walk`), on a ring with one place for every frequent line start: the hand
keeps its place and for the next line goes forward to the wanted sign; both ways as there.

The circle was picked by eye from the whole table, so:

1. Held out. The best circle (a directed round through all frequent starts, the sum of forward minus backward
   counts on its links, each divided by the root of their sum) is searched on every other folio and judged on the
   rest: its sum there against the two nulls below, and the mean step of the walk on that ring against rings with
   the same signs in another order (the text fixed, so the avoidance of the same sign cancels).
2. Two nulls. `inside`: the starts dealt inside the paragraph. `rank`: the starts dealt among the lines that have
   the same place in their paragraphs (second line with second lines, ...), inside the reading. The second keeps a
   drift down the paragraph (signs commoner at the top than at the bottom), which gives a direction but cannot
   close a circle.
3. The whole table: how far it is from a table that reads the same upward and downward (sum over pairs of signs of
   (n_ab - n_ba)^2 / (n_ab + n_ba)), against both nulls.
4. Plant: with a strength a line start is written by a walk on a hidden ring (steps of 1 to 3 places), the rest
   stays as in the text dealt inside paragraphs. The same search must find it.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_line_start_ring_from_text/machine.py
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import importlib.util
from pathlib import Path
from itertools import pairwise
from itertools import permutations
from collections import Counter

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

DEALS = 300
FEWEST = 50
STRENGTHS = (0.5, 0.25, 0.1)
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")

Starts = list[str]


def main() -> None:
    parser = argparse.ArgumentParser(description="A ring of line starts read off the text.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    walks = lab_machine("2026-12-24_lab_line_start_ring_walk", "line_start_ring_walk")
    for reading in ("zl", "it"):
        folios = starts_by_folio(reading)
        rng = random.Random(f"{args.seed}/{reading}")
        everything = [starts for _, found in folios for starts in found]
        counts = Counter(sign for starts in everything for sign in starts)
        signs = [sign for sign, count in counts.most_common() if count >= FEWEST]
        rounds = rounds_of(len(signs))
        print(f"{reading}: {len(everything)} paragraph bodies, frequent starts: {' '.join(signs)}")
        print(
            "  text                  one-way table      inside        rank      |  ring found on one half -> judged on the other half"
        )
        show(f"{reading}, manuscript", folios, signs, rounds, walks, rng)
        for strength in STRENGTHS:
            hidden = list(signs)
            rng.shuffle(hidden)
            show(
                f"{reading}, planted {strength}",
                planted(folios, walks.RingWalk(hidden, 1), strength, rng),
                signs,
                rounds,
                walks,
                rng,
                hidden,
            )

        print(flush=True)


def show(
    label: str,
    folios: list[tuple[str, list[Starts]]],
    signs: list[str],
    rounds: numpy.ndarray,
    walks,
    rng: random.Random,
    hidden: list[str] | None = None,
) -> None:
    everything = [starts for _, found in folios for starts in found]
    cells = []
    own = one_way(table_of(everything, signs))
    for null in (dealt_inside, dealt_by_rank):
        draws = [one_way(table_of(null(everything, rng), signs)) for _ in range(DEALS)]
        cells.append(f"{z_of(own, draws):+5.1f} {sum(draw >= own for draw in draws):3d}/{DEALS}")

    print(f"  {label:20s}  {own:6.1f}       {cells[0]}   {cells[1]}")
    halves = (
        [found for number, (_, found) in enumerate(folios) if number % 2 == 0],
        [found for number, (_, found) in enumerate(folios) if number % 2],
    )
    for learn, judge in ((0, 1), (1, 0)):
        learned = [starts for found in halves[learn] for starts in found]
        judged = [starts for found in halves[judge] for starts in found]
        skew = skew_of(table_of(learned, signs))
        best = rounds[int(numpy.argmax(skew[rounds, numpy.roll(rounds, -1, axis=1)].sum(axis=1)))]
        ring = [signs[place] for place in best]
        walk = walks.RingWalk(ring, 1)
        own_sum = round_sum(table_of(judged, signs), best)
        own_step = walks.mean_step(judged, walk)[0]
        cells = []
        for null in (dealt_inside, dealt_by_rank):
            sums = [round_sum(table_of(null(judged, rng), signs), best) for _ in range(DEALS)]
            cells.append(f"{z_of(own_sum, sums):+5.1f} {sum(draw >= own_sum for draw in sums):3d}/{DEALS}")

        steps = [walks.mean_step(judged, walks.RingWalk(rng.sample(ring, len(ring)), 1))[0] for _ in range(DEALS)]
        same = f"  hidden: {' '.join(turned(hidden, ring[0]))}" if hidden else ""
        print(
            f"      half {learn + 1} -> {judge + 1}: ring {' '.join(ring)}   sum {own_sum:+6.2f}  inside {cells[0]}  "
            f"rank {cells[1]}   step {own_step:.2f} against dealt rings {z_of(own_step, steps):+5.1f} "
            f"{sum(draw <= own_step for draw in steps):3d}/{DEALS}{same}"
        )


def turned(ring: list[str], first: str) -> list[str]:
    at = ring.index(first)

    return ring[at:] + ring[:at]


def z_of(value: float, draws: list[float]) -> float:
    mean = sum(draws) / len(draws)
    spread = (sum((draw - mean) ** 2 for draw in draws) / len(draws)) ** 0.5

    return (value - mean) / spread if spread else 0.0


def one_way(table: numpy.ndarray) -> float:
    """
    How far the table is from one that reads the same upward and downward.
    """
    both = table + table.T
    upper = numpy.triu(numpy.ones_like(table, dtype=bool), 1) & (both >= 5)

    return float((((table - table.T) ** 2)[upper] / both[upper]).sum())


def skew_of(table: numpy.ndarray) -> numpy.ndarray:
    return (table - table.T) / numpy.sqrt(table + table.T + 1.0)


def round_sum(table: numpy.ndarray, order: numpy.ndarray) -> float:
    return float(skew_of(table)[order, numpy.roll(order, -1)].sum())


def rounds_of(count: int) -> numpy.ndarray:
    """
    Every directed round through `count` places, the first place fixed.
    """
    return numpy.array([(0, *rest) for rest in permutations(range(1, count))])


def table_of(paragraphs: list[Starts], signs: list[str]) -> numpy.ndarray:
    place = {sign: number for number, sign in enumerate(signs)}
    table = numpy.zeros((len(signs), len(signs)))
    for starts in paragraphs:
        for upper, lower in pairwise(starts):
            if upper in place and lower in place:
                table[place[upper], place[lower]] += 1

    return table


def dealt_inside(paragraphs: list[Starts], rng: random.Random) -> list[Starts]:
    return [rng.sample(starts, len(starts)) for starts in paragraphs]


def dealt_by_rank(paragraphs: list[Starts], rng: random.Random) -> list[Starts]:
    """
    The starts dealt among the lines with the same place in their paragraphs; lines past the tenth as one group.
    """
    groups: dict[int, list[str]] = {}
    for starts in paragraphs:
        for rank, sign in enumerate(starts):
            groups.setdefault(min(rank, 10), []).append(sign)

    for found in groups.values():
        rng.shuffle(found)

    return [[groups[min(rank, 10)].pop() for rank in range(len(starts))] for starts in paragraphs]


def planted(
    folios: list[tuple[str, list[Starts]]], walk, strength: float, rng: random.Random
) -> list[tuple[str, list[Starts]]]:
    out = []
    count = len(walk.signs)
    for folio, found in folios:
        written_paragraphs = []
        for starts in found:
            place = rng.randrange(count)
            written = []
            for sign in rng.sample(starts, len(starts)):
                if rng.random() < strength:
                    place = (place + rng.randint(1, 3)) % count
                    sign = walk.signs[place]
                elif sign in walk.places:
                    place = walk.places[sign][0]

                written.append(sign)

            written_paragraphs.append(written)

        out.append((folio, written_paragraphs))

    return out


def starts_by_folio(reading: str) -> list[tuple[str, list[Starts]]]:
    book = harness.load_b(reading, min_words=1)
    folios = []
    for folio, found in sorted(book.items()):
        paragraphs = []
        for paragraph in found:
            starts = [TOKEN.findall(line.words[0])[0] for line in paragraph[1:] if TOKEN.findall(line.words[0])]
            if len(starts) > 1:
                paragraphs.append(starts)

        folios.append((folio, paragraphs))

    return folios


def lab_machine(run: str, name: str):
    path = Path(__file__).resolve().parent.parent / run / "machine.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
