"""
Is the order of line starts the seam turned upright: does a line start follow the END of the first word above?

Inside a line the start of a word depends on the end of the word before it (the seam, `-y` before `q`). At the
start of a line there is no word before; the nearest written word is the first word of the line above. If
whatever makes the seam takes that word for the one before, the start of a line depends on the END of the first
word of the line above, and the order down the margin (`d` over `q`, `q` over a bench) is the seam seen from the
side. The other reading: the eye sees the sign the line above STARTS with and the hand starts otherwise.

Machines, both ways on every pair of lines (a pair is written as the first word above and the start below and
read back as it stands): `SeamFromAbove` draws the start below from the starts that follow the end of the word
above along a line; `GlyphAbove` takes the next sign in a round after the start above.

Counts over pairs of body lines one under the other (a = first sign of the first word above, e = its last sign,
b = first sign of the line below):
`end beyond start`: what e tells about b when a is known; null: b dealt among pairs with the same a and the same
place in the paragraph (from the top and the bottom).
`start beyond end`: what a tells about b when e is known; null: b dealt among pairs with the same e and place.
`like the seam`: the correlation of the pulls of (e, b) down the margin with the pulls of (end of a word, start of
the next word) along the line; null: b dealt among pairs with the same place.

Plants (strength 0.3, 15 texts): starts dealt with places kept, then written by each machine.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_seam_from_above/machine.py
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import importlib.util
from pathlib import Path
from itertools import pairwise
from collections import Counter

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

DEALS = 300
PLANTS = 15
STRENGTH = 0.3
FEWEST = 30

Pair = tuple[str, str, str, tuple]


def main() -> None:
    parser = argparse.ArgumentParser(description="Line starts: the end or the start of the first word above.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    lab_machine("2026-12-24_line_start_ring_from_text", "line_start_ring_from_text")
    lab_machine("2026-12-24_line_start_ring_walk", "line_start_ring_walk")
    lab_machine("2026-12-25_two_way_track", "two_way_track")
    mirror = lab_machine("2026-12-25_mirror_columns_and_a", "mirror_columns_and_a")
    words = lab_machine("2026-12-25_margin_as_word", "margin_as_word")
    for reading in ("zl", "it"):
        for language in ("B", "A"):
            rng = random.Random(f"{args.seed}/{reading}/{language}")
            lines = words.lines_of(mirror, language, reading)
            pairs = pairs_of(lines)
            for pair in pairs[:500]:
                assert read(write(pair)) == pair

            seam = Counter(
                (left[-1], right[0])
                for paragraph in lines
                for line in paragraph
                for left, right in pairwise(line[1:-1])
            )
            after: dict[str, list[str]] = {}
            for (end, start), count in seam.items():
                after.setdefault(end, []).extend([start] * count)

            order = [sign for sign, _ in Counter(pair[2] for pair in pairs).most_common(6)]
            print(f"{reading} {language}: {len(pairs)} pairs of body lines")
            print("  text                    end beyond start     start beyond end     like the seam")
            show("manuscript", [pairs], seam, rng)
            show("SeamFromAbove", [seam_from_above(dealt(pairs, 3, rng), after, rng) for _ in range(PLANTS)], seam, rng)
            show("GlyphAbove", [glyph_above(dealt(pairs, 3, rng), order, rng) for _ in range(PLANTS)], seam, rng)
            print(flush=True)


def show(label: str, texts: list[list[Pair]], seam: Counter, rng: random.Random) -> None:
    deals = DEALS if len(texts) == 1 else 40
    cells = []
    for count, given in (
        (lambda pairs: told(pairs, 1, 0), 0),
        (lambda pairs: told(pairs, 0, 1), 1),
        (lambda pairs: like(pairs, seam), 3),
    ):
        found = []
        for pairs in texts:
            own = count(pairs)
            draws = [count(dealt(pairs, given, rng)) for _ in range(deals)]
            mean = sum(draws) / deals
            spread = (sum((draw - mean) ** 2 for draw in draws) / deals) ** 0.5
            found.append(((own - mean) / spread if spread else 0.0, sum(draw >= own for draw in draws) / deals))

        z = sum(value for value, _ in found) / len(found)
        if len(texts) == 1:
            cells.append(f"{z:+5.1f} {round(found[0][1] * deals):3d}/{deals}")
        else:
            cells.append(f"{z:+5.1f} {sum(reach <= 0.025 for _, reach in found):2d}/{len(found)}  ")

    print(f"  {label:20s}    {cells[0]}        {cells[1]}        {cells[2]}")


def told(pairs: list[Pair], about: int, given: int) -> float:
    """
    What the sign `about` of the word above tells about the start below when the sign `given` is known (bits).
    """
    joint = Counter((pair[given], pair[about], pair[2]) for pair in pairs)
    with_about = Counter((pair[given], pair[about]) for pair in pairs)
    with_below = Counter((pair[given], pair[2]) for pair in pairs)
    alone = Counter(pair[given] for pair in pairs)
    total = len(pairs)

    return sum(
        count / total * math.log2(count * alone[g] / (with_about[g, x] * with_below[g, b]))
        for (g, x, b), count in joint.items()
    )


def like(pairs: list[Pair], seam: Counter) -> float:
    """
    The correlation of the pulls (end above, start below) with the pulls (end of a word, start of the next word)
    along the line, over the cells frequent in both.
    """
    down = Counter((pair[1], pair[2]) for pair in pairs)
    xs = []
    ys = []
    for table, out in ((down, xs), (seam, ys)):
        ends = Counter()
        starts = Counter()
        for (end, start), count in table.items():
            ends[end] += count
            starts[start] += count

        total = sum(table.values())
        out.append((table, ends, starts, total))

    (down, down_ends, down_starts, down_total), (seam, seam_ends, seam_starts, seam_total) = xs.pop(), ys.pop()
    for end in down_ends:
        for start in down_starts:
            expected_down = down_ends[end] * down_starts[start] / down_total
            expected_seam = seam_ends.get(end, 0) * seam_starts.get(start, 0) / seam_total
            if expected_down >= 5 and expected_seam >= 5:
                xs.append(math.log((down[end, start] + 0.5) / (expected_down + 0.5)))
                ys.append(math.log((seam[end, start] + 0.5) / (expected_seam + 0.5)))

    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)
    top = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys, strict=True))
    bottom = math.sqrt(sum((x - mean_x) ** 2 for x in xs) * sum((y - mean_y) ** 2 for y in ys))

    return top / bottom if bottom else 0.0


def dealt(pairs: list[Pair], given: int, rng: random.Random) -> list[Pair]:
    """
    The starts below dealt among pairs with the same place in the paragraph and, for `given` 0 or 1, the same
    start or end of the word above.
    """
    groups: dict[tuple, list[str]] = {}
    for pair in pairs:
        groups.setdefault((pair[3], pair[given] if given < 2 else None), []).append(pair[2])

    for found in groups.values():
        rng.shuffle(found)

    return [(pair[0], pair[1], groups[pair[3], pair[given] if given < 2 else None].pop(), pair[3]) for pair in pairs]


def seam_from_above(pairs: list[Pair], after: dict[str, list[str]], rng: random.Random) -> list[Pair]:
    return [
        (a, e, rng.choice(after[e]) if e in after and rng.random() < STRENGTH else b, places)
        for a, e, b, places in pairs
    ]


def glyph_above(pairs: list[Pair], order: list[str], rng: random.Random) -> list[Pair]:
    return [
        (a, e, order[(order.index(a) + 1) % len(order)] if a in order and rng.random() < STRENGTH else b, places)
        for a, e, b, places in pairs
    ]


def pairs_of(lines: list) -> list[Pair]:
    counts = Counter()
    for paragraph in lines:
        for line in paragraph:
            counts[line[0][0]] += 1
            counts["-" + line[0][-1]] += 1

    def kept(sign: str) -> str:
        return sign if counts[sign] >= FEWEST else "other"

    pairs = []
    for paragraph in lines:
        for rank in range(1, len(paragraph)):
            upper, lower = paragraph[rank - 1][0], paragraph[rank][0]
            places = (min(rank - 1, 2), min(len(paragraph) - 1 - rank, 2))
            pairs.append((kept(upper[0]), kept("-" + upper[-1])[1:] or "other", kept(lower[0]), places))

    return pairs


def write(pair: Pair) -> tuple[tuple[str, str], str, tuple]:
    return (pair[0], pair[1]), pair[2], pair[3]


def read(written: tuple[tuple[str, str], str, tuple]) -> Pair:
    return written[0][0], written[0][1], written[1], written[2]


def lab_machine(run: str, name: str):
    date, rest = run.split("_", 1)
    path = Path(__file__).resolve().parent.parent / f"{date}_lab_{rest}" / "machine.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
