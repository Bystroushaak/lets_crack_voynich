"""
Where page_thread breaks: why do neighbours share a row sign less often on the drawn wheel than on dealt ones?

Question  page_thread counts 43 neighbour pairs staying on a row sign on the drawn wheel against 55.21 on wheels
          with the items of rings 1, 3, 4 dealt among places of as many signs. Is it that a word has fewer homes
          on the drawn wheel, or as many homes that lie apart for words that stand next to each other?
Measure   per wheel, same reader as page_thread (one disc, no turning, 68 sectors of the row signs):
          homes     row signs a written word can be written from, mean over written tokens;
          expected  pairs that would share a home if each word's homes lay on random signs, as many as it has:
                    sum over pairs of 1 - C(68 - a, b) / C(68, b);
          stays     pairs that do share one; lift = stays / expected;
          signs     how many of the 68 signs are a home of any word type, and the effective number of signs
                    1 / sum p^2 over the share p of homes each sign holds;
          rings     share of the pieces of all homes taken from each ring.
Null      --dealt N wheels (box.wheel.dealt_items, matched), one process each. The row stays as drawn.
Check     none of its own: this takes page_thread's machine apart, it adds no verdict about the manuscript.
Merged    nothing; words through box.sources in RemoteFox's reading.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 results/2026-12-23_f85r1_28_page_thread/why_below.py --pages f85r1,f66r --dealt 30
"""

from __future__ import annotations

import math
import argparse
import statistics
import multiprocessing
from collections import Counter
from dataclasses import dataclass
from concurrent.futures import ProcessPoolExecutor

import page_thread

SIGNS = 68


def main() -> None:
    args = parse_args()
    text = page_thread.real_text(tuple(args.pages.split(",")))
    seeds = [page_thread.DRAWN] + list(range(1, args.dealt + 1))

    with ProcessPoolExecutor(
        max_workers=args.workers, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1
    ) as pool:
        taken = list(pool.map(take_apart, seeds, [text] * len(seeds), [args.most] * len(seeds)))

    drawn, others = taken[0], taken[1:]
    print(
        f"{'wheel':>6} {'written':>7} {'homes':>6} {'pairs':>5} {'expected':>8} {'stays':>5} {'lift':>5} "
        f"{'signs':>5} {'effective':>9} {'pieces':>6}  rings"
    )
    for seed, one in zip(seeds, taken):
        print(row(str(seed) if seed else "drawn", one))

    print()
    for name, value in VALUES.items():
        dealt = [value(one) for one in others]
        below = sum(other <= value(drawn) for other in dealt)
        print(
            f"{name:>9}: drawn {value(drawn):8.3f}  dealt mean {statistics.mean(dealt):8.3f} "
            f"min {min(dealt):8.3f} max {max(dealt):8.3f}  dealt at or below drawn {below} of {len(dealt)}"
        )

    rings = sorted(set(drawn.rings) | {ring for one in others for ring in one.rings})
    for ring in rings:
        dealt = [one.ring_share(ring) for one in others]
        print(f"   ring {ring}: drawn {drawn.ring_share(ring):.3f}  dealt mean {statistics.mean(dealt):.3f}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--pages", default="f85r1,f66r")
    parser.add_argument("--most", type=int, default=3)
    parser.add_argument("--dealt", type=int, default=30)
    parser.add_argument("--workers", type=int, default=page_thread.WORKERS)
    return parser.parse_args()


def take_apart(seed: int, text: page_thread.Text, most: int) -> Apart:
    """The counts for one wheel: the drawn one (seed DRAWN) or the one dealt by the seed. One wheel per process."""
    reader = page_thread.Reader(seed, most)
    written = homes_of_tokens = pairs = stays = 0
    expected = 0.0
    types: dict[str, dict] = {}

    for _, line in text:
        homes = [reader.homes(word) for word in line]
        for word, found in zip(line, homes):
            if found:
                written += 1
                homes_of_tokens += len(found)
                types[word.written] = found

        line_pairs, line_stays = page_thread.count_stays(line, homes)
        pairs += line_pairs
        stays += line_stays
        expected += sum(
            chance_to_meet(len(homes[index]), len(homes[index + 1]))
            for index in range(len(line) - 1)
            if homes[index] and homes[index + 1] and line[index].written != line[index + 1].written
        )

    on_sign: Counter[int] = Counter()
    rings: Counter[str] = Counter()
    pieces = placements = 0
    for found in types.values():
        on_sign.update(found.keys())
        for placement in found.values():
            placements += 1
            pieces += len(placement.pieces)
            rings.update(str(piece.ring) for piece in placement.pieces)

    total = sum(on_sign.values())
    effective = 1 / sum((count / total) ** 2 for count in on_sign.values())
    return Apart(
        written=written,
        homes=homes_of_tokens / written,
        pairs=pairs,
        expected=expected,
        stays=stays,
        signs=len(on_sign),
        effective=effective,
        pieces=pieces / placements,
        rings=dict(rings),
    )


def chance_to_meet(first: int, second: int) -> float:
    """Two sets of that many signs, laid at random among the 68, share a sign with this chance."""
    return 1 - math.comb(SIGNS - first, second) / math.comb(SIGNS, second)


def row(name: str, one: Apart) -> str:
    rings = " ".join(f"{ring}:{one.ring_share(ring):.2f}" for ring in sorted(one.rings))
    return (
        f"{name:>6} {one.written:7d} {one.homes:6.2f} {one.pairs:5d} {one.expected:8.2f} {one.stays:5d} "
        f"{one.lift:5.2f} {one.signs:5d} {one.effective:9.2f} {one.pieces:6.2f}  {rings}"
    )


@dataclass(frozen=True)
class Apart:
    written: int
    homes: float
    pairs: int
    expected: float
    stays: int
    signs: int
    effective: float
    pieces: float
    rings: dict[str, int]

    @property
    def lift(self) -> float:
        return self.stays / self.expected if self.expected else 0.0

    def ring_share(self, ring: str) -> float:
        return self.rings.get(ring, 0) / sum(self.rings.values())


VALUES = {
    "written": lambda one: one.written,
    "homes": lambda one: one.homes,
    "pairs": lambda one: one.pairs,
    "expected": lambda one: one.expected,
    "stays": lambda one: one.stays,
    "lift": lambda one: one.lift,
    "signs": lambda one: one.signs,
    "effective": lambda one: one.effective,
    "pieces": lambda one: one.pieces,
}


if __name__ == "__main__":
    main()
