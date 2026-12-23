"""
Is there one position of rings 3 and 4 that holds for the whole of f66r? The twelfth model with a finger that jumps.

The position is looked for on every second line and tried without any change on the others. Work is compared with
wheels whose items are dealt again, treated in the same way. Needs only the data of this folder.

OMP_NUM_THREADS=1 python3 counts_ring_position.py
"""

import sys
import random
import argparse
import numpy as np
from pathlib import Path
from functools import partial
from dataclasses import dataclass
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_54_least_effort as effort
import f85r1_19_three_touches as touches
from counts_jumping_finger import move_rings

PAGES = ("f66r", "f85r1")


@dataclass(frozen=True)
class Result:
    """Work per line with moving rings; for either half the position found on it and the work of the other half there."""

    lines: np.ndarray
    positions: tuple[tuple[int, int], ...]
    foretold: tuple[float, ...]
    ranks: tuple[float, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=200)
    args = parser.parse_args()

    drawn = tuple(effort.load_ring(number) for number in touches.RINGS)
    for page in PAGES:
        lines = {locus: line for locus, line in effort.load_lines().items() if locus.startswith(f"{page}.")}
        with Pool(12) as pool:
            real, *dealt = pool.map(partial(measure, list(lines.values()), drawn), range(-1, args.rounds), chunksize=1)
        print(f"\n{page}")
        print_lines(lines, real, dealt)
        print_foretold(lines, real, dealt)


def measure(lines: list[list[effort.Signs]], drawn: touches.Rings, seed: int) -> Result:
    rng = random.Random(seed)
    turned = drawn if seed < 0 else tuple(effort.deal_ring(ring, rng) for ring in drawn)
    maps = {word: touches.find_costs(word, turned).min(0) for word in {word for line in lines for word in line}}
    work, still = [], []
    for line in lines:
        state = maps[line[0]][None]
        for word in line[1:]:
            state = move_rings(state) + maps[word]
        work.append(float(state.min()))
        still.append(sum(maps[word] for word in line))
    halves = [sum(still[first::2]) for first in (0, 1)]
    positions = [np.unravel_index(half.argmin(), half.shape) for half in halves]
    foretold = [float(other[place]) for place, other in zip(positions, halves[::-1], strict=True)]
    ranks = [float((other <= value).mean()) for value, other in zip(foretold, halves[::-1], strict=True)]
    degrees = tuple((int(a) * touches.STEP, int(b) * touches.STEP) for a, b in positions)

    return Result(np.array(work), degrees, tuple(foretold), tuple(ranks))


def print_lines(lines: dict[str, list[effort.Signs]], real: Result, dealt: list[Result]) -> None:
    work = np.array([result.lines for result in dealt])
    saved = work.mean(0) - real.lines
    print(f"  degrees saved against dealt wheels: {saved.sum():.0f}; lines by what they save:")
    for number in np.argsort(-saved)[:8]:
        locus = list(lines)[number]
        reached = (work[:, number] <= real.lines[number]).sum()
        words = " ".join("".join(word) for word in lines[locus])
        print(f"    {locus:9} {saved[number]:4.0f}  {reached:3} of {len(dealt)} as cheap  {words}")
    print(f"  lines that save: {(saved > 0).sum()} of {len(saved)}")


def print_foretold(lines: dict[str, list[effort.Signs]], real: Result, dealt: list[Result]) -> None:
    for half, name in enumerate(("odd lines, tried on the even", "even lines, tried on the odd")):
        others = np.array([result.foretold[half] for result in dealt])
        count = sum(map(len, list(lines.values())[1 - half :: 2]))
        print(
            f"  position from the {name}: ring 3 at {real.positions[half][0]}, ring 4 at {real.positions[half][1]};"
            f" better than {1 - real.ranks[half]:.0%} of all positions there;"
            f" {real.foretold[half] / count:.1f} a word, dealt wheels {others.mean() / count:.1f},"
            f" {(others <= real.foretold[half]).sum()} of {len(dealt)} as cheap"
        )


if __name__ == "__main__":
    main()
