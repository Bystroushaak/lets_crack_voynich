"""
One position of rings 3 and 4 for the book, or one for every page? The twelfth model with a finger that jumps.

f66r and f85r1 gave ring 4 at 330 degrees, ring 3 at 250 and 100. Here the other pages of language B are asked. The
position of a page is found on every second line and tried on the others, beside the position of all other pages.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts OMP_NUM_THREADS=1 python3 counts_page_position.py
"""

import sys
import random
import argparse
import numpy as np
import writing
from box import sources
from pathlib import Path
from functools import partial
from collections import Counter
from dataclasses import dataclass
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_54_least_effort as effort
import f85r1_19_three_touches as touches

FORETOLD = 330
LEAST_WORDS = 100

Halves = dict[str, tuple[Counter, Counter]]


@dataclass(frozen=True)
class Result:
    """Work per word on all pages with rings that stand still; `by_ring_4` is the best for every angle of ring 4."""

    one_position: float
    by_ring_4: np.ndarray
    best: tuple[int, int]
    own_position: float
    position_of_others: float
    foreign_position: float


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=47)
    args = parser.parse_args()

    drawn = tuple(effort.load_ring(number) for number in touches.RINGS)
    pages = load_pages()
    with Pool(12) as pool:
        real, *dealt = pool.map(partial(measure, pages, drawn), range(-1, args.rounds), chunksize=1)
    print(f"{len(pages)} pages, {sum(sum(map(Counter.total, halves)) for halves in pages.values())} words")
    print(f"  best single position: ring 3 at {real.best[0]}, ring 4 at {real.best[1]}")
    order = np.argsort(real.by_ring_4)
    print("  ring 4, best angles: " + ", ".join(f"{i * touches.STEP}: {real.by_ring_4[i]:.2f}" for i in order[:6]))
    print(f"  ring 4 at {FORETOLD} is number {list(order).index(FORETOLD // touches.STEP) + 1} of {len(order)}")
    for name in ("one_position", "own_position", "position_of_others", "foreign_position"):
        print_row(name, getattr(real, name), np.array([getattr(result, name) for result in dealt]))


def load_pages() -> Halves:
    pages = {}
    for page in sources.pages(language="B"):
        lines = [[tuple(writing.split_signs(word.written)) for word in line] for line in page.lines()]
        if page.name not in effort.PAGES and sum(map(len, lines)) >= LEAST_WORDS:
            pages[page.name] = tuple(Counter(word for line in lines[first::2] for word in line) for first in (0, 1))

    return pages


def measure(pages: Halves, drawn: touches.Rings, seed: int) -> Result:
    rng = random.Random(seed)
    turned = drawn if seed < 0 else tuple(effort.deal_ring(ring, rng) for ring in drawn)
    words = sorted({word for halves in pages.values() for half in halves for word in half})
    index = {word: number for number, word in enumerate(words)}
    maps = np.array([touches.find_costs(word, turned).min(0).ravel() for word in words])
    counts = np.zeros((len(pages), 2, len(words)), dtype=np.float32)
    for number, halves in enumerate(pages.values()):
        for half, found in enumerate(halves):
            for word, count in found.items():
                counts[number, half, index[word]] = count
    work, size = counts @ maps, counts.sum()
    total = work.sum((0, 1))
    best = np.unravel_index(total.argmin(), (touches.SIZE, touches.SIZE))
    others = (total - work.sum(1)).argmin(1)
    own = work.argmin(2)[:, ::-1]
    rows, sides = np.indices(own.shape)
    foreign = np.mean([work[rows, sides, np.roll(own, shift, 0)].sum() for shift in range(1, len(pages))])

    return Result(
        float(total.min() / size),
        total.reshape(touches.SIZE, touches.SIZE).min(0) / size,
        (int(best[0]) * touches.STEP, int(best[1]) * touches.STEP),
        float(work[rows, sides, own].sum() / size),
        float(work[rows, sides, others[:, None]].sum() / size),
        float(foreign / size),
    )


def print_row(name: str, real: float, dealt: np.ndarray) -> None:
    print(
        f"  {name.replace('_', ' '):19} {abs(real):.2f}  dealt {abs(dealt.mean()):.2f} (sd {dealt.std():.2f}),"
        f" {(dealt <= real).sum()} of {len(dealt)} as good"
    )


if __name__ == "__main__":
    main()
