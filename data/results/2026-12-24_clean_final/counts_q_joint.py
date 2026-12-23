"""
Does the place on the wheel say more about `q` than the ending of the word before? For `docs/f66r_54_joint.md`.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_q_joint.py
"""

import sys
import random
import argparse
import writing
from box import sources
from pathlib import Path
from itertools import groupby
from itertools import pairwise
from functools import partial
from collections import Counter
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_51_q_home as q_home
import f66r_54_broken_joint as broken_joint
from counts_q_memory import find_tall
from counts_q_memory import find_ending

WORKERS = 4
MIN_AFTER_Y = 20
MIN_AFTER_A = 15
MEASURES = (
    "words right",
    "q without a joint minus with it, same last sign and tall sign",
    "the same inside one page",
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deals", type=int, default=1000)
    args = parser.parse_args()

    lines = load_lines()
    pairs = count_pairs(lines)
    print(f"other pages of language B, {pairs.total()} decided words")
    for name, rings in broken_joint.SETTINGS.items():
        measure = partial(measure_deal, pairs, rings)
        real = measure(None)
        with ProcessPoolExecutor(WORKERS) as pool:
            dealt = list(pool.map(measure, range(args.deals), chunksize=25))
        print(f"  {name}:")
        for index, title in enumerate(MEASURES):
            values = [entry[index] for entry in dealt if entry[index] is not None]
            reach = sum(value >= real[index] for value in values)
            mean = sum(values) / len(values)
            print(f"    {title}: {real[index]:.3f}; items dealt {mean:.3f}, {reach} of {len(values)} reach it")

    print_tails(pairs)
    print_pages(lines)


def load_lines() -> list[tuple[str, list[str]]]:
    return [
        (locus.split(".")[0], [word.written for word in line])
        for locus, line in groupby(sources.pages(language="B").words(), key=lambda word: word.locus)
    ]


def count_pairs(lines: list[tuple[str, list[str]]]) -> Counter:
    return Counter(
        (page, left, find_tall(right), right.startswith("q"))
        for page, words in lines
        if page not in q_home.PAGES
        for left, right in pairwise(words)
        if q_home.DECIDED.match(right)
    )


def measure_deal(pairs: Counter, rings: tuple[int, ...], seed: int | None) -> tuple[float, float | None, float | None]:
    """Give the three `MEASURES` for one wheel, the real one when `seed` is None."""
    joints = broken_joint.Joints(rings, None if seed is None else random.Random(seed))
    joined = {left: joints.is_joined(left) for _, left, _, _ in pairs}
    right = sum(count for (_, left, _, has_q), count in pairs.items() if has_q != joined[left])

    return (
        right / pairs.total(),
        measure_effect(pairs, joined, inside_page=False),
        measure_effect(pairs, joined, inside_page=True),
    )


def measure_effect(pairs: Counter, joined: dict[str, bool], inside_page: bool) -> float | None:
    """Return None when no group has words both with and without a joint."""
    groups = defaultdict(Counter)
    for (page, left, tall, has_q), count in pairs.items():
        group = (writing.split_signs(left)[-1], tall, page if inside_page else None)
        groups[group][joined[left], has_q] += count

    weighted = weights = 0
    for counts in groups.values():
        with_joint = counts[True, True] + counts[True, False]
        without = counts[False, True] + counts[False, False]
        if with_joint and without:
            weight = with_joint * without / (with_joint + without)
            weighted += weight * (counts[False, True] / without - counts[True, True] / with_joint)
            weights += weight

    return weighted / weights if weights else None


def print_tails(pairs: Counter) -> None:
    joints = broken_joint.Joints((1,))
    table = defaultdict(Counter)
    for (_, left, _, has_q), count in pairs.items():
        signs = writing.split_signs(left)
        if signs[-1] == "al":
            tail = next("".join(signs[cut:]) for cut in range(len(signs)) if tuple(signs[cut:]) in joints.read_on)
            table[joints.is_joined(left), tail][has_q] += count

    print("share with q after words in al, by the tail found on ring 1:")
    for (joined, tail), counts in sorted(table.items()):
        print(f"  {'joint' if joined else 'none':5} {tail:5} {counts[True] / counts.total():.2f} of {counts.total()}")


def print_pages(lines: list[tuple[str, list[str]]]) -> None:
    pages = defaultdict(Counter)
    for page, words in lines:
        for left, right in pairwise(words):
            if q_home.DECIDED.match(right):
                pages[page][find_ending(left), right.startswith("q")] += 1

    print("share with q after y and after the family a, page by page:")
    rows = []
    for page, counts in pages.items():
        after_y = counts["y", True] + counts["y", False]
        after_a = counts["a", True] + counts["a", False]
        if after_y >= MIN_AFTER_Y and after_a >= MIN_AFTER_A:
            rows.append((counts["y", True] / after_y, counts["a", True] / after_a, page, after_y, after_a))
    for y, a, page, after_y, after_a in sorted(rows):
        print(f"  {page:6} {y:.2f} of {after_y:3}   {a:.2f} of {after_a:3}")


if __name__ == "__main__":
    main()
