"""
Rings 3 and 4 tied to each other: which turn of one against the other writes most words, and do the beaks meet there?

Twelfth model, but rings 3 and 4 turn as one disc, freely for every word. A middle and an ending lie on one ray when
the turn equals the difference of their angles, so no grid is needed. Foretold before the first run, if the beaks `v`
are pointers: 0 degrees (as drawn), and 13 and 132, where a beak of ring 3 stands over the beak of ring 4. On a dealt
wheel the beaks move with their items and the same question is asked there. f66r and f85r1 are left out.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_tied_rings.py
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
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_54_least_effort as effort
import f85r1_19_three_touches as touches

TOLERANCES = (1.5, 2.6)
Pair = tuple[effort.Signs, effort.Signs]
Ways = list[tuple[int, frozenset[Pair]]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=1000)
    args = parser.parse_args()

    drawn = tuple(effort.load_ring(number) for number in touches.RINGS)
    for language in "BA":
        tied, free, total = find_words(language, drawn)
        print(f"\nlanguage {language}: {total} words; {free / total:.3f} need no tie, {sum(n for n, _ in tied) / total:.3f} do")
        for tolerance in TOLERANCES:
            with Pool(12) as pool:
                real, *dealt = pool.map(partial(judge, tied, drawn, tolerance), range(-1, args.rounds), chunksize=10)
            show(real, dealt, total, tolerance)


def find_words(language: str, drawn: touches.Rings) -> tuple[Ways, int, int]:
    """Return the words that need a middle and an ending on one ray, with their ways, and the count of the others."""
    stock = touches.find_stock(*(ring.items for ring in drawn))
    words = Counter(
        tuple(writing.split_signs(word.written))
        for page in sources.pages(language=language)
        if page.name not in effort.PAGES
        for word in page.words()
    )
    tied, free = [], 0
    for word, count in words.items():
        ways = touches.find_ways(word, stock)
        if any(not middle or not ending for _, middle, ending in ways):
            free += count
        elif ways:
            tied.append((count, frozenset((middle, ending) for _, middle, ending in ways)))

    return tied, free, words.total()


def judge(tied: Ways, drawn: touches.Rings, tolerance: float, seed: int) -> tuple[np.ndarray, list[float]]:
    """Return the words written at every whole degree of turn and the turns at which a beak meets a beak."""
    rng = random.Random(seed)
    _, middle, inner = drawn if seed < 0 else tuple(effort.deal_ring(ring, rng) for ring in drawn)
    pairs = {pair for _, ways in tied for pair in ways}
    turns = {pair: find_turns(find_places(middle, pair[0], False), find_places(inner, pair[1], True), tolerance) for pair in pairs}
    written = np.zeros(360)
    for count, ways in tied:
        written += count * np.any([turns[pair] for pair in ways], axis=0)
    meet = [(b - a) % 360 for a in find_beaks(middle) for b in find_beaks(inner)]

    return written, meet


def find_places(ring: effort.Ring, piece: effort.Signs, to_end: bool) -> np.ndarray:
    return np.array(
        [
            edges[start]
            for item, edges in zip(ring.items, ring.edges, strict=True)
            for start in range(len(item) - len(piece) + 1)
            if item[start : start + len(piece)] == piece and (not to_end or start + len(piece) == len(item))
        ]
    )


def find_turns(middles: np.ndarray, endings: np.ndarray, tolerance: float) -> np.ndarray:
    wanted = (endings[:, None] - middles[None, :]).ravel()
    apart = np.abs((np.arange(360)[:, None] - wanted[None, :] + 180) % 360 - 180)

    return (apart <= tolerance).any(1)


def find_beaks(ring: effort.Ring) -> list[float]:
    return [
        (edges[place] + ((edges[place + 1] - edges[place]) % 360) / 2) % 360
        for item, edges in zip(ring.items, ring.edges, strict=True)
        for place, sign in enumerate(item)
        if sign == "v"
    ]


def show(real: tuple, dealt: list[tuple], total: int, tolerance: float) -> None:
    written, meet = real
    order = np.argsort(-written)
    print(f"  tolerance {tolerance}: mean {written.mean() / total:.3f}; best turns ", end="")
    print(", ".join(f"{turn}: {written[turn] / total:.3f}" for turn in order[:10]))
    for name, turn in [("as drawn", 0.0), *((f"beaks meet at {angle:.0f}", angle) for angle in meet)]:
        print(f"    {name:20} {written[round(turn) % 360] / total:.3f}, {(written > written[round(turn) % 360]).sum()} turns better")
    ranks = [rank_of_beaks(*result) for result in dealt]
    rank = rank_of_beaks(written, meet)
    print(f"    best meeting of beaks: {rank} turns better; {sum(r <= rank for r in ranks)} of {len(ranks)} dealt wheels as good")
    tops = [result[0].max() for result in dealt]
    print(f"    best turn on dealt wheels {np.mean(tops) / total:.3f}, {sum(top >= written.max() for top in tops)} of {len(tops)} as good")


def rank_of_beaks(written: np.ndarray, meet: list[float]) -> int:
    return min(int((written > written[round(turn) % 360]).sum()) for turn in meet)


if __name__ == "__main__":
    main()
