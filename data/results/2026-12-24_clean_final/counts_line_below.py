"""
The fourteenth model on Currier language B: is the first sign of a line a step along the row from the one above?

Two questions. Does the first sign of a line depend on the one above at all (lines of a page dealt again)? And are the
steps uneven in the order of the row more than in other orders of its signs? Lines two and three above are the control:
they are as near on the page, but the scribe does not start from them. Planted: a share of the lines written by steps of
Latin letters, commonest letter = step 1.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts OMP_NUM_THREADS=1 python3 counts_line_below.py
"""

import sys
import argparse
import numpy as np
import writing
from box import sources
from box.sources import corpora
from pathlib import Path
from functools import partial
from itertools import islice
from collections import Counter
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f85r1_19_line_below as line_below

PLANTS = 24
SHARES = (1.0, 0.5, 0.25)
OUTSIDE = -1
ALL_SIGNS = ("d", "y", "s", "q", "o", "t", "ch", "sh", "l", "k", "f", "r", "aiin", "ar", "al", "ain", "cth")

Paragraphs = list[tuple[int, np.ndarray]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=2000)
    args = parser.parse_args()

    row = line_below.load_row()
    with Pool(12) as pool:
        print_columns(pool, args.rounds)
        print_repeats(pool, args.rounds)
        for reading in ("remotefox", "it"):
            paragraphs = load_paragraphs(reading, row)
            print(f"\nreading {reading}: {sum(len(signs) for _, signs in paragraphs)} lines inside paragraphs")
            for name, result in zip((1, 2, 3), pool.map(partial(judge, paragraphs, args.rounds), (1, 2, 3)), strict=True):
                print(f"  {name} above: {describe(result, args.rounds)}")
            if reading == "remotefox":
                show_pairs(paragraphs, row)
                for share in SHARES:
                    planted = [plant(paragraphs, share, seed) for seed in range(PLANTS)]
                    found = pool.map(partial(judge_first, 300), planted)
                    print(
                        f"  planted in {share:.0%} of the lines: dependence seen in {sum(r[4] <= 3 for r in found)},"
                        f" order of the row in {sum(r[7] <= 3 for r in found)} of {PLANTS} texts"
                    )


def print_columns(pool: Pool, rounds: int) -> None:
    """Ask the same of the first signs of other words that stand under one another."""
    print("pairs of lines, first sign of the word at the same place in the line:")
    names = {0: "first word", 1: "second word", 2: "third word", 3: "fourth word", -1: "last word"}
    loaded = [load_paragraphs("remotefox", ALL_SIGNS, place) for place in names]
    for name, result in zip(names.values(), pool.map(partial(judge_first, rounds), loaded), strict=True):
        pairs, same, usual, fewer, bound, *_ = result
        print(
            f"  {name:12} {pairs} pairs, same sign {same}, dealt {usual:.0f}, {fewer} of {rounds} as few;"
            f" dependence reached by {bound}"
        )


def print_repeats(pool: Pool, rounds: int) -> None:
    """Show for every sign how often it begins two lines under each other."""
    readings = ("remotefox", "it")
    found = pool.map(partial(count_repeats, rounds), [load_paragraphs(reading, ALL_SIGNS) for reading in readings])
    print("the same first sign in two lines under each other, seen/dealt:")
    for reading, (table, usual) in zip(readings, found, strict=True):
        cells = [f"{sign} {n:.0f}/{m:.0f}" for sign, n, m in zip(ALL_SIGNS, table, usual, strict=True) if m > 4]
        print(f"  {reading:9} " + "  ".join(cells))


def count_repeats(rounds: int, paragraphs: Paragraphs) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(3)
    dealt = [np.diag(count_pairs(deal(paragraphs, rng), 1)) for _ in range(rounds)]

    return np.diag(count_pairs(paragraphs, 1)), np.mean(dealt, 0)


def load_paragraphs(reading: str, row: tuple[str, ...], place: int = 0) -> Paragraphs:
    """Return for every paragraph its page and the numbers of the first signs of its lines but the first."""
    found = []
    for number, page in enumerate(sources.pages(reading, language="B")):
        for paragraph in page.paragraphs:
            signs = [line_below.SAME.get(s, s) for s in (find_sign(line, place) for line in paragraph[1:])]
            found.append((number, np.array([row.index(sign) if sign in row else OUTSIDE for sign in signs], int)))

    return [(page, signs) for page, signs in found if len(signs) > 1]


def find_sign(line: list[sources.Word], place: int) -> str:
    return writing.split_signs(line[place].written)[0] if len(line) > max(place, 0) else ""


def count_pairs(paragraphs: Paragraphs, apart: int) -> np.ndarray:
    table = np.zeros((17, 17))
    for _, signs in paragraphs:
        above, below = signs[:-apart], signs[apart:]
        known = (above != OUTSIDE) & (below != OUTSIDE)
        np.add.at(table, (above[known], below[known]), 1)

    return table


def deal(paragraphs: Paragraphs, rng: np.random.Generator) -> Paragraphs:
    """Deal the lines of a page among all their places."""
    pages = {}
    for page, signs in paragraphs:
        pages.setdefault(page, []).append(signs)
    dealt = []
    for page, parts in pages.items():
        mixed = rng.permutation(np.concatenate(parts))
        for part in np.split(mixed, np.cumsum([len(part) for part in parts])[:-1]):
            dealt.append((page, part))

    return dealt


def judge(paragraphs: Paragraphs, rounds: int, apart: int) -> tuple:
    rng = np.random.default_rng(1)
    table = count_pairs(paragraphs, apart)
    tables = np.array([count_pairs(deal(paragraphs, rng), apart) for _ in range(rounds)])
    usual = tables.mean(0)
    scale = np.sqrt(np.maximum(usual, 0.5))
    bound = (((table - usual) / scale) ** 2).sum()
    bounds = (((tables - usual) / scale) ** 2).sum((1, 2))
    same, sames = np.trace(table), np.trace(tables, axis1=1, axis2=2)
    order = find_unevenness(table, usual, np.arange(17))
    orders = np.array([find_unevenness(table, usual, rng.permutation(17)) for _ in range(rounds)])

    return (
        int(table.sum()), int(same), float(sames.mean()), int((sames <= same).sum()), int((bounds >= bound).sum()),
        order, float(orders.mean()), int((orders >= order).sum()),
    )


def judge_first(rounds: int, paragraphs: Paragraphs) -> tuple:
    return judge(paragraphs, rounds, 1)


def find_unevenness(table: np.ndarray, usual: np.ndarray, places: np.ndarray) -> float:
    """Return how far the counts of the sixteen steps other than none are from the usual ones."""
    steps = (places[None, :] - places[:, None]) % 17
    seen, expected = (np.bincount(steps.ravel(), counts.ravel(), 17)[1:] for counts in (table, usual))

    return float((((seen - expected) ** 2) / np.maximum(expected, 1)).sum())


def describe(result: tuple, rounds: int) -> str:
    pairs, same, usual, fewer, bound, order, orders, reached = result

    return (
        f"{pairs} pairs; same sign {same}, dealt {usual:.0f}, {fewer} of {rounds} as few; dependence reached by {bound};"
        f" steps uneven {order:.1f}, other orders of the row {orders:.1f}, {reached} of {rounds} reach it"
    )


def show_pairs(paragraphs: Paragraphs, row: tuple[str, ...]) -> None:
    rng = np.random.default_rng(2)
    table = count_pairs(paragraphs, 1)
    usual = np.mean([count_pairs(deal(paragraphs, rng), 1) for _ in range(500)], 0)
    often = np.argsort(-table.sum(1))[:6]
    print("  sign above (rows) and below, seen/usual:  " + "".join(f"{row[b]:>9}" for b in often))
    for a in often:
        print(f"    {row[a]:>38}  " + "".join(f"{table[a, b]:4.0f}/{usual[a, b]:<4.0f}" for b in often))


def plant(paragraphs: Paragraphs, share: float, seed: int) -> Paragraphs:
    rng = np.random.default_rng(seed)
    letters = [c for text in islice(corpora.words("latin"), 1) for word in text for c in word if c.isalpha()]
    steps = {letter: number % 17 for number, (letter, _) in enumerate(Counter(letters).most_common(), 1)}
    at, planted = int(rng.integers(len(letters) // 2)), []
    for page, signs in paragraphs:
        signs = signs.copy()
        for i in range(1, len(signs)):
            if signs[i - 1] != OUTSIDE and rng.random() < share:
                signs[i] = (signs[i - 1] + steps[letters[at]]) % 17
                at += 1
        planted.append((page, signs))

    return planted


if __name__ == "__main__":
    main()
