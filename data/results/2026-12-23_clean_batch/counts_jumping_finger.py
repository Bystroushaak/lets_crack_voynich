"""
The twelfth model with a finger that jumps freely and rings that move by little: does the drawn wheel save work?

Two pages read from the scan and four further pages of language B, chosen before the run.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts OMP_NUM_THREADS=1 python3 counts_jumping_finger.py
"""

import sys
import random
import argparse
import numpy as np
import writing
from box import sources
from pathlib import Path
from functools import partial
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_54_least_effort as effort
import f85r1_19_three_touches as touches

NEW_PAGES = ("f76r", "f80r", "f103r", "f111r")

Lines = list[list[effort.Signs]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=200)
    args = parser.parse_args()

    drawn = tuple(effort.load_ring(number) for number in touches.RINGS)
    pages = {page: [] for page in effort.PAGES}
    for locus, line in effort.load_lines().items():
        pages[locus.split(".")[0]].append(line)
    for page in sources.pages(only=frozenset(NEW_PAGES)):
        lines = [[tuple(writing.split_signs(word.written)) for word in line] for line in page.lines()]
        pages[page.name] = [line for line in lines if len(line) > 2]

    with Pool(12) as pool:
        real, *dealt = pool.map(partial(measure, pages, drawn), range(-1, args.rounds), chunksize=1)
    dealt = np.array(dealt)
    counts = {name: sum(map(len, lines)) for name, lines in pages.items()}
    for number, name in enumerate(pages):
        print_row(name, real[number], dealt[:, number], counts[name])
    for title, first, last in (("two pages", 0, 2), ("four new pages", 2, 6)):
        size = sum(list(counts.values())[first:last])
        print_row(title, sum(real[first:last]), dealt[:, first:last].sum(1), size)


def measure(pages: dict[str, Lines], drawn: touches.Rings, seed: int) -> list[float]:
    """Return the work for every page, on the drawn wheel for seed -1 and on a dealt one for the others."""
    rng = random.Random(seed)
    turned = drawn if seed < 0 else tuple(effort.deal_ring(ring, rng) for ring in drawn)
    words = {word for lines in pages.values() for line in lines for word in line}
    maps = {word: touches.find_costs(word, turned).min(0, keepdims=True) for word in words}
    work = []
    for lines in pages.values():
        total = 0.0
        for line in lines:
            state = maps[line[0]]
            for word in line[1:]:
                state = move_rings(state) + maps[word]
            total += float(state.min())
        work.append(total)

    return work


def move_rings(costs: np.ndarray) -> np.ndarray:
    """Do what `touches.move` does for a free finger; its axis has already been taken at its cheapest."""
    for axis in (1, 2):
        for width in (1, 2, 4, 8, 16):
            near = np.minimum(np.roll(costs, width, axis), np.roll(costs, -width, axis))
            costs = np.minimum(costs, near + np.float32(width * touches.STEP))

    return costs


def print_row(name: str, real: float, dealt: np.ndarray, count: int) -> None:
    print(
        f"  {name:15} {count:4} words  drawn {real / count:.2f}  dealt {dealt.mean() / count:.2f}"
        f" (sd {dealt.std() / count:.2f}), {(dealt <= real).sum()} of {len(dealt)} as cheap"
    )


if __name__ == "__main__":
    main()
