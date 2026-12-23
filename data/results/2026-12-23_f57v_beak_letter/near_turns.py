"""
How far apart are the turns at which the drawn wheel cuts the same word from different items?

Question  beak_letter.py finds the same word on the same letter less often on the drawn wheel than on dealt ones.
          Said before this count: if that is design, the wheel is built for small moves, and the same word should
          be rare at two turns close to each other; the deficit against dealt wheels should sit at the smallest
          distances, up to two or three places of the row.
Measure   the ways of beak_letter.py (one piece of ring 1, one of ring 3 or 4, the turn of the inner disc that
          lays them on one ray). Pairs of ways of one word from different pairs of items, by the distance of
          their turns in places of the row (360 / 68 degrees), bins 0, 1, ... --bins - 1 and the rest.
Null      --dealt N wheels (box.wheel.dealt_items, matched), one process each.
Check     none of its own; it takes the count of beak_letter.py apart.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 results/2026-12-23_f57v_beak_letter/near_turns.py --dealt 60
"""

from __future__ import annotations

import argparse
import statistics
import beak_letter
import multiprocessing
from concurrent.futures import ProcessPoolExecutor

from box import wheel
from box.wheel import compose
from box.wheel import dealt_items

PLACE = 360 / 68


def main() -> None:
    args = parse_args()
    seeds = [beak_letter.DRAWN] + list(range(1, args.dealt + 1))

    with ProcessPoolExecutor(
        max_workers=args.workers, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1
    ) as pool:
        counted = list(pool.map(count, seeds, [args.bins] * len(seeds)))

    drawn, others = counted[0], counted[1:]
    print(
        f"{'places apart':>12} {'drawn pairs':>11} {'drawn share':>11} {'dealt mean':>10} {'dealt min':>9} {'dealt max':>9}  dealt at or below drawn"
    )
    for index in range(args.bins + 1):
        name = f"{index}" if index < args.bins else f"{args.bins}+"
        share = drawn[index] / sum(drawn)
        dealt = [one[index] / sum(one) for one in others]
        print(
            f"{name:>12} {drawn[index]:11d} {share:11.4f} {statistics.mean(dealt):10.4f} {min(dealt):9.4f} "
            f"{max(dealt):9.4f}  {sum(one <= share for one in dealt)} of {len(dealt)}"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--dealt", type=int, default=60)
    parser.add_argument("--bins", type=int, default=9)
    parser.add_argument("--workers", type=int, default=beak_letter.WORKERS)
    return parser.parse_args()


def count(seed: int, bins: int) -> tuple[int, ...]:
    """Pairs of ways of one word from different items by the distance of their turns, for one wheel."""
    if seed != beak_letter.DRAWN:
        dealt_items.install(seed, matched=True)

    pieces = compose.pieces(wheel.Wheel(discs=beak_letter.LAYOUT, stacked=False), sides=(compose.FRONT,))
    outer = [piece for piece in pieces if piece.ring == beak_letter.OUTER]
    inner = [piece for piece in pieces if piece.ring in beak_letter.INNER]

    counted = [0] * (bins + 1)
    for found in beak_letter.ways_of(outer, inner).values():
        for index, first in enumerate(found):
            for second in found[index + 1 :]:
                if first.items != second.items:
                    counted[min(bins, int(beak_letter.apart(first.turn, second.turn) / PLACE))] += 1
    return tuple(counted)


if __name__ == "__main__":
    main()
