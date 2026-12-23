"""
Do the words of a line follow the order of the items on a ring? The test of `docs/f66r_50_item_order.md`.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_item_order.py
"""

import re
import sys
import wheel
import random
import argparse
import writing
from box import sources
from pathlib import Path
from itertools import groupby
from itertools import pairwise
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_70_read_on as read_on

ANCHOR = "f66r.50"
PAGES = ("f85r1", "f66r")
RING = 3
GAP = 0.25
MATCH_COST = 0.5
LIKE_OTEY = re.compile(r"ote*d?y$")
LIKE_OFCHEY = re.compile(r"o[pf]ch?e*d?y$")

Signs = tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=2000)
    parser.add_argument("--rounds-per-line", type=int, default=20)
    args = parser.parse_args()

    clean = {locus: writing.split_words(text) for page in PAGES for locus, text in wheel.load_lines(page).items()}
    score, dealt, shuffled, path = compare_line(clean[ANCHOR], args.rounds)
    print(f"{ANCHOR}: {path}")
    print(
        f"  score {score:.2f}; reached by {sum(n >= score for n in dealt)} dealt rings and "
        f"{sum(n >= score for n in shuffled)} orders of the words, of {args.rounds}"
    )

    unseen = load_unseen_lines()
    print_pair(unseen)
    with ProcessPoolExecutor() as pool:
        jobs = [words for words in unseen if len(words) >= 4]
        results = list(pool.map(compare_line, jobs, [args.rounds_per_line] * len(jobs), chunksize=20))
    print(f"alignment with ring {RING}, mean of {len(results)} lines of the other pages of language B:")
    print(
        f"  ring 3 {mean(score for score, *_ in results):.3f}, "
        f"dealt rings {mean(mean(dealt) for _, dealt, _, _ in results):.3f}, "
        f"words shuffled {mean(mean(shuffled) for _, _, shuffled, _ in results):.3f}"
    )


def compare_line(words: list[str], rounds: int) -> tuple[float, list[float], list[float], str]:
    """Align a line with the ring, with dealt rings and with its own words in other orders."""
    items = [unite_f_and_p(item) for item in read_on.load_ring_items(RING)]
    cut = [unite_f_and_p(writing.split_signs(word)) for word in words]
    likeness = [[1 - count_edits(word, item) / max(len(word), len(item)) for item in items] for word in cut]
    order = list(range(len(items)))
    rng = random.Random(" ".join(words))

    score, path = align(likeness, order)
    dealt = [align(likeness, rng.sample(order, len(order)))[0] for _ in range(rounds)]
    shuffled = [align(rng.sample(likeness, len(likeness)), order)[0] for _ in range(rounds)]

    return score, dealt, shuffled, " ".join(f"{words[word]}~{''.join(items[item])}" for word, item in path)


def unite_f_and_p(signs: list[str]) -> Signs:
    return tuple(sign.replace("p", "f") for sign in signs)


def count_edits(left: Signs, right: Signs) -> int:
    row = list(range(len(right) + 1))
    for i, here in enumerate(left, 1):
        diagonal, row[0] = row[0], i
        for j, there in enumerate(right, 1):
            diagonal, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, diagonal + (here != there))

    return row[-1]


def align(likeness: list[list[float]], order: list[int]) -> tuple[float, tuple[tuple[int, int], ...]]:
    """Find the best stretch where words and items go in the same order; a skipped word or item costs `GAP`."""
    circle = order + order[: len(order) // 2]
    best = (0, ())
    above = [(0, ())] * (len(circle) + 1)
    for word, row in enumerate(likeness):
        current = [(0, ())]
        for column, item in enumerate(circle):
            score, path = above[column]
            cell = max(
                (score + row[item] - MATCH_COST, (*path, (word, item))),
                (above[column + 1][0] - GAP, above[column + 1][1]),
                (current[column][0] - GAP, current[column][1]),
                (0, ()),
                key=lambda option: option[0],
            )
            current.append(cell)
            best = max(best, cell, key=lambda option: option[0])
        above = current

    return best


def load_unseen_lines() -> list[list[str]]:
    words = sources.pages(language="B").words()
    lines = groupby(words, key=lambda word: word.locus)

    return [[word.written for word in line] for locus, line in lines if locus.split(".")[0] not in PAGES]


def print_pair(lines: list[list[str]]) -> None:
    rng = random.Random(1)
    real = count_pair(lines)
    shuffled = sum((count_pair([rng.sample(words, len(words)) for words in lines]) for _ in range(100)), Counter())
    print("a word like `otey` next to a word like `ofchey`, other pages of language B:")
    for order in ("ring order", "reverse"):
        print(f"  {order}: {real[order]}, words shuffled {shuffled[order] / 100:.1f}")


def count_pair(lines: list[list[str]]) -> Counter:
    pairs = [pair for words in lines for pair in pairwise(words)]

    return Counter(
        {
            "ring order": sum(bool(LIKE_OTEY.match(left) and LIKE_OFCHEY.match(right)) for left, right in pairs),
            "reverse": sum(bool(LIKE_OFCHEY.match(left) and LIKE_OTEY.match(right)) for left, right in pairs),
        }
    )


def mean(values) -> float:
    values = list(values)

    return sum(values) / len(values)


if __name__ == "__main__":
    main()
