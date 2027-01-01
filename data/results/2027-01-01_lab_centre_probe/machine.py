"""
Probe, not a machine: are the nine centre inscriptions of f57v composed of pieces of ring items that lie on one ray?

Question  every centre inscription is cut into at most `--pieces` runs of units, each run standing inside one item of
          rings 1, 3, 4; for a cutting the miss is how many degrees the arcs of its items lack to share a ray (0 when
          one ray crosses all of them). A word's miss is the smallest over its cuttings with every piece at least
          `--least` units long.
Null      the same code on wheels with the items of rings 1, 3, 4 dealt among the places of their own ring, an item
          only onto a place of an item with as many signs (box.wheel.dealt_items, matched; the marks stay).
Check     `--plant` replaces the nine inscriptions with nine words composed on the drawn wheel along one ray (the
          start of an item of one ring up to the ray, the rest of an item of another ring from it); the probe must
          find all of them at miss 0 on the drawn wheel and the dealt wheels must not.
Limit     `otodaram` was seen by eye before the probe; all nine are counted and only the null judges. No cell of
          the table: the centre is not a place on a clean page.

Run from the repository root: python3 -B data/results/2027-01-01_lab_centre_probe/machine.py
--deals 500
"""

from __future__ import annotations

import random
import argparse
import itertools
import statistics
from dataclasses import dataclass

from box.wheel import dealt_items
from box.sources import wheel as data

RINGS = (1, 3, 4)
CAP = 180.0
LEAST_PLANTED = 5


@dataclass(frozen=True)
class Piece:
    ring: int
    place: int
    item: str
    units: tuple[str, ...]
    first: int
    start: float
    end: float


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--deals", type=int, default=200)
    parser.add_argument("--pieces", type=int, default=3)
    parser.add_argument("--least", type=int, default=2)
    parser.add_argument("--seed", type=int, default=20270101)
    parser.add_argument("--plant", action="store_true", help="nine words composed along one ray instead of the centre")
    args = parser.parse_args()

    drawn = {ring: tuple(data.glyphs(ring)) for ring in RINGS}
    words = planted_words(drawn, random.Random(args.seed + 1)) if args.plant else centre_words()
    for word in words:
        print("centre", word[0], " ".join(word[1]), f"spoke {word[2]:.0f}")

    found = misses(drawn, words, args.pieces, args.least, show=True)
    rng = random.Random(args.seed)
    dealt = []
    for _ in range(args.deals):
        wheel = dealt_items.dealt_rings(drawn, rng, matched=True)
        dealt.append(misses(wheel, words, args.pieces, args.least, show=False))

    print()
    print(f"pieces <= {args.pieces}, every piece >= {args.least} units, {args.deals} dealt wheels (matched)")
    for limit in (0.0, 3.0, 6.0, 12.0):
        mine = sum(1 for miss in found.values() if miss <= limit)
        theirs = [sum(1 for miss in wheel.values() if miss <= limit) for wheel in dealt]
        above = sum(1 for count in theirs if count >= mine)
        print(
            f"  words with miss <= {limit:4.1f} deg: drawn {mine} of {len(words)}; dealt mean {statistics.mean(theirs):.2f}, dealt >= drawn on {above} of {args.deals}"
        )

    written = sum(1 for miss in found.values() if miss < CAP)
    theirs = [sum(1 for miss in wheel.values() if miss < CAP) for wheel in dealt]
    print(f"  words that can be cut at all: drawn {written}; dealt mean {statistics.mean(theirs):.2f}")
    for name, _units, _spoke in words:
        mine = found[name]
        theirs = [wheel[name] for wheel in dealt]
        below = sum(1 for miss in theirs if miss <= mine)
        print(
            f"  {name:12s} drawn miss {mine:6.1f}; dealt median {statistics.median(theirs):6.1f}, dealt <= drawn on {below} of {args.deals}"
        )


def centre_words() -> list[tuple[str, tuple[str, ...], float]]:
    words = []
    for item in data.glyphs(data.CENTRE_RING):
        units = tuple(unit.eva for unit in item.units)
        middle = (item.glyphs[0].start + item.glyphs[-1].end) / 2
        words.append((item.text, units, middle))

    return words


def planted_words(wheel: dict, rng: random.Random, count: int = 9) -> list[tuple[str, tuple[str, ...], float]]:
    """
    Words composed along one ray of the drawn wheel: the first units of an item of one ring up to the ray and the
    last units of an item of another ring from it, at least two units each and five together, no word twice.
    """
    words = []
    while len(words) < count:
        ray = rng.uniform(0.0, 360.0)
        outer, inner = rng.sample(RINGS, 2)
        head = cut_at(wheel[outer], ray, head=True)
        tail = cut_at(wheel[inner], ray, head=False)
        if not head or not tail or len(head + tail) < LEAST_PLANTED:
            continue

        name = "".join(head + tail)
        if all(name != word[0] for word in words):
            words.append((name, head + tail, ray))

    return words


def cut_at(items: tuple, ray: float, head: bool) -> tuple[str, ...] | None:
    for item in items:
        for index in range(2, len(item.units) - 1):
            if (ray - item.units[index].start) % 360.0 < (item.units[index].end - item.units[index].start) % 360.0:
                units = item.units[:index] if head else item.units[index:]
                return tuple(unit.eva for unit in units)

    return None


def misses(wheel: dict, words: list, most: int, least: int, show: bool) -> dict[str, float]:
    runs = runs_of(wheel)
    result = {}
    for name, units, _spoke in words:
        best = CAP
        shown = None
        for cutting in cuttings(units, most, least):
            choices = [runs.get(part, ()) for part in cutting]
            if not all(choices):
                continue

            for pieces in itertools.product(*choices):
                if len({(piece.ring, piece.place) for piece in pieces}) < len(pieces):
                    continue

                miss = lack(pieces)
                if miss < best:
                    best = miss
                    shown = pieces

        result[name] = best
        if show:
            print(f"{name:12s} miss {best:6.1f}  " + described(shown))

    return result


def runs_of(wheel: dict) -> dict[tuple[str, ...], tuple[Piece, ...]]:
    runs: dict[tuple[str, ...], list[Piece]] = {}
    for ring, items in wheel.items():
        for item in items:
            texts = tuple(unit.eva for unit in item.units)
            for first in range(len(texts)):
                for last in range(first + 1, len(texts) + 1):
                    piece = Piece(
                        ring, item.place, item.text, texts[first:last], first, item.units[0].start, item.units[-1].end
                    )
                    runs.setdefault(texts[first:last], []).append(piece)

    return {key: tuple(value) for key, value in runs.items()}


def cuttings(units: tuple[str, ...], most: int, least: int):
    size = len(units)
    for count in range(1, most + 1):
        for cuts in itertools.combinations(range(1, size), count - 1):
            edges = (0, *cuts, size)
            parts = [units[edges[i] : edges[i + 1]] for i in range(count)]
            if all(len(part) >= least for part in parts):
                yield parts


def lack(pieces: tuple[Piece, ...]) -> float:
    """
    Degrees the arcs of the pieces' items lack to share one ray: 0 when a ray crosses all of them.
    """
    best = CAP
    for anchor in pieces:
        low = anchor.start
        spans = [unrolled(piece, low) for piece in pieces]
        latest = max(start for start, _end in spans)
        earliest = min(end for _start, end in spans)
        best = min(best, max(0.0, latest - earliest))

    return best


def unrolled(piece: Piece, low: float) -> tuple[float, float]:
    width = (piece.end - piece.start) % 360.0
    start = (piece.start - low + 180.0) % 360.0 - 180.0
    return start, start + width


def described(pieces) -> str:
    if not pieces:
        return "no cutting"

    return " + ".join(
        f"{'-'.join(piece.units)} [r{piece.ring} {piece.item} {piece.start:.0f}-{piece.end:.0f}]" for piece in pieces
    )


if __name__ == "__main__":
    main()
