"""
What the hand of the twelfth model writes when rings 3 and 4 stand still and only the finger moves.

Frequent words of language B without f66r and f85r1, written with no changed sign.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts OMP_NUM_THREADS=1 python3 counts_position_words.py
"""

import sys
import random
import argparse
import numpy as np
from pathlib import Path
from functools import partial
from collections import Counter
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import counts_page_position as pages
import f66r_54_least_effort as effort
import f85r1_19_three_touches as touches

FREQUENT = 1500
POSITION = (250, 330)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=59)
    args = parser.parse_args()

    drawn = tuple(effort.load_ring(number) for number in touches.RINGS)
    words = sum((half for halves in pages.load_pages().values() for half in halves), Counter())
    with Pool(12) as pool:
        real, *dealt = pool.map(partial(share_written, words, drawn), range(-1, args.rounds), chunksize=1)
    best = np.unravel_index(real.argmax(), real.shape)
    ring_3, ring_4 = (angle // touches.STEP for angle in POSITION)
    tops = [share.max() for share in dealt]
    print(f"best position: ring 3 at {best[0] * touches.STEP}, ring 4 at {best[1] * touches.STEP}: {real.max():.3f}")
    print(f"as drawn: {real[0, 0]:.3f}, {(real <= real[0, 0]).mean():.0%} of positions no better; mean {real.mean():.3f}")
    print(f"best on dealt wheels: {np.mean(tops):.3f}, {sum(top >= real.max() for top in tops)} of {len(tops)} as good")

    rays = {}
    for word, count in words.most_common(FREQUENT):
        exact = np.flatnonzero(touches.find_costs(word, drawn)[:, ring_3, ring_4] == 0)
        if len(exact):
            rays.setdefault(int(exact[0]) * touches.STEP, []).append(f"{''.join(word)} {count}")
    for finger, found in sorted(rays.items()):
        print(f"  finger {finger:3}: {', '.join(found[:12])}")


def share_written(words: Counter, drawn: touches.Rings, seed: int) -> np.ndarray:
    rng = random.Random(seed)
    turned = drawn if seed < 0 else tuple(effort.deal_ring(ring, rng) for ring in drawn)

    return sum(
        count * (touches.find_costs(word, turned).min(0) == 0) for word, count in words.most_common(FREQUENT)
    ) / words.total()


if __name__ == "__main__":
    main()
