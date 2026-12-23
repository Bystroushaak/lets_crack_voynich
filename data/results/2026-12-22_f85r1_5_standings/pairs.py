"""
Neighbours that differ in one sign: does the wheel write both without moving, the changed sign taken from the other
ring of the same disc?

Question  f85r1.5 has `tchedy kchedy` and `kedy tedy`. On the drawn wheel 12|34 each pair is written at one standing
          of both discs with the same pieces but one: `t` of the row against `k` of `karody` above it (rings 2, 1),
          `k` of ring 3 against `t` of ring 4 below it. Is that the wheel, or does any wheel with these items do it?
Measure   over the neighbouring words of --pages that have as many units (two at least) and differ in exactly one,
          a placement of two pieces at least: how many pairs
          have two placements (box.wheel.compose, one thread, at most --most pieces) whose arcs meet on both discs,
          whose pieces are the same but one, and whose changed pieces lie on different rings of one disc (`ring`),
          or merely anywhere at that standing (`any`).
Null      --dealt N: N wheels with the items of rings 1, 3, 4 dealt among places of as many signs
          (box.wheel.dealt_items, matched), one process each, the same code. The row (ring 2) stays as drawn.
Check     none planted: the question is only whether the drawn wheel stands out among dealt ones.
Merged    nothing; words through box.sources in RemoteFox's reading.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 results/2026-12-22_f85r1_5_standings/pairs.py --pages f85r1,f66r --dealt 200
"""

from __future__ import annotations

import argparse
import multiprocessing
from dataclasses import dataclass
from concurrent.futures import ProcessPoolExecutor

from box import wheel
from box import sources
from box.wheel import arcs
from box.wheel import compose
from box.wheel import dealt_items

LAYOUT = "12|34"
DRAWN = 0
WORKERS = 2


def main() -> None:
    args = parse_args()
    pages = tuple(args.pages.split(","))

    drawn = count_standing_pairs(DRAWN, pages, args.most, show=True)
    print(f"drawn wheel: {drawn.pairs} pairs differing in one unit; standing still, other ring of the disc: {drawn.ring}; standing still, any piece: {drawn.any}")
    if not args.dealt:
        return

    with ProcessPoolExecutor(max_workers=args.workers, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1) as pool:
        dealt = list(pool.map(count_standing_pairs, range(1, args.dealt + 1), [pages] * args.dealt, [args.most] * args.dealt))

    for name in ("ring", "any"):
        counts = sorted(getattr(one, name) for one in dealt)
        at_least = sum(count >= getattr(drawn, name) for count in counts)
        print(f"dealt {args.dealt}x, {name}: mean {sum(counts) / len(counts):.2f}, median {counts[len(counts) // 2]}, max {counts[-1]}; {at_least} of {args.dealt} reach the drawn {getattr(drawn, name)}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--pages", default="f85r1")
    parser.add_argument("--most", type=int, default=3)
    parser.add_argument("--dealt", type=int, default=0)
    parser.add_argument("--workers", type=int, default=WORKERS)
    return parser.parse_args()


def count_standing_pairs(seed: int, pages: tuple[str, ...], most: int, show: bool = False) -> Counted:
    """The count for one wheel: the drawn one (seed DRAWN) or the one dealt by the seed. One wheel per process."""
    if seed != DRAWN:
        dealt_items.install(seed, matched=True)

    available = compose.pieces(wheel.Wheel(discs=LAYOUT, stacked=False), sides=(compose.FRONT,))
    ways: dict[tuple[str, ...], list[compose.Placement]] = {}
    pairs = ring = anywhere = 0

    for first, second in one_unit_neighbours(pages):
        pairs += 1
        for word in (first, second):
            if word.readings() not in ways:
                ways[word.readings()] = compose.placements(word.readings(), available, most=most)

        found = standing_still(ways[first.readings()], ways[second.readings()])
        ring += any(same_disc for _, _, same_disc in found)
        anywhere += bool(found)
        if show:
            shown = next((pair for pair in found if pair[2]), found[0] if found else None)
            print(f"  {first.locus:10} {first.written} {second.written}: " + ("no standing" if shown is None else f"{shown[0].describe()}  ||  {shown[1].describe()}"))

    return Counted(pairs, ring, anywhere)


def one_unit_neighbours(pages: tuple[str, ...]) -> list[tuple[sources.Word, sources.Word]]:
    """Neighbouring words of a line with as many units that differ in exactly one, in the first reading of each."""
    out = []
    for name in pages:
        words = list(sources.page(name).words())
        for first, second in zip(words, words[1:]):
            if first.locus != second.locus:
                continue

            a, b = first.readings()[0], second.readings()[0]
            if len(a) == len(b) >= 2 and sum(x != y for x, y in zip(a, b)) == 1:
                out.append((first, second))
    return out


def standing_still(first: list[compose.Placement], second: list[compose.Placement]) -> list[tuple[compose.Placement, compose.Placement, bool]]:
    """
    Pairs of placements at one standing with the same pieces but one; the flag says the changed pieces lie on
    different rings of one disc.
    """
    out = []
    for one in first:
        for other in second:
            if len(one.pieces) != len(other.pieces) or len(one.pieces) < 2:
                continue

            changed = [(a, b) for a, b in zip(one.pieces, other.pieces) if (a.ring, a.place, a.units) != (b.ring, b.place, b.units)]
            if len(changed) != 1 or not arcs_meet(one, other):
                continue

            a, b = changed[0]
            out.append((one, other, a.disc == b.disc and a.ring != b.ring))
    return out


def arcs_meet(one: compose.Placement, other: compose.Placement) -> bool:
    for disc in (0, 1):
        a, b = one.arc(disc), other.arc(disc)
        if a is not None and b is not None and arcs.meet(arcs.arc(*a), arcs.arc(*b)) is None:
            return False
    return True


@dataclass(frozen=True)
class Counted:
    pairs: int
    ring: int
    any: int


if __name__ == "__main__":
    main()
