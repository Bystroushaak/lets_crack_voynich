"""
What the next line begins with when a line ends in `m`, in Currier language B.

On f85r1 seven of the eight lines that begin with `t` or `r` stand under a line that ends in `m`. The page is left out
of the test, because the idea comes from it. Only pairs of lines inside one paragraph count.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_after_m.py
"""

import random
import argparse
import writing
from box import sources
from collections import Counter
from collections.abc import Iterable

ORIGIN = "f85r1"
STARTS = (("t", "r"), ("q",))

Pair = tuple[bool, str]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=5000)
    args = parser.parse_args()

    for reading in ("remotefox", "it"):
        pages = {page.name: list(find_pairs(page)) for page in sources.pages(reading, language="B")}
        print(f"\nreading {reading}")
        print_table("f85r1, the origin", pages[ORIGIN])
        others = {name: pairs for name, pairs in pages.items() if name != ORIGIN}
        print_table("other pages", [pair for pairs in others.values() for pair in pairs])
        for starts in STARTS:
            print_test(others, starts, random.Random(1), args.rounds)


def find_pairs(page: sources.Page) -> Iterable[Pair]:
    for paragraph in page.paragraphs:
        for above, below in zip(paragraph, paragraph[1:], strict=False):
            yield above[-1].written.endswith("m"), writing.split_signs(below[0].written)[0]


def print_table(name: str, pairs: list[Pair]) -> None:
    after = {ends: Counter(sign for end, sign in pairs if end == ends) for ends in (True, False)}
    print(f"  {name}: {after[True].total()} lines under `m`, {after[False].total()} under another ending")
    for sign, _ in Counter(sign for _, sign in pairs).most_common(12):
        shares = [f"{after[ends][sign] / after[ends].total():.3f}" for ends in (True, False)]
        print(f"    {sign:3} under m {shares[0]}  otherwise {shares[1]}")


def print_test(pages: dict[str, list[Pair]], starts: tuple[str, ...], rng: random.Random, rounds: int) -> None:
    real = find_difference(pages.values(), starts)
    dealt = [find_difference([deal(pairs, rng) for pairs in pages.values()], starts) for _ in range(rounds)]
    reached = sum(abs(value) >= abs(real) for value in dealt)
    print(f"  {' or '.join(starts)} under `m` minus otherwise: {real:+.3f}")
    print(f"  starts dealt inside the page: {sum(dealt) / rounds:+.3f}, {reached} of {rounds} are as far from zero")


def deal(pairs: list[Pair], rng: random.Random) -> list[Pair]:
    signs = [sign for _, sign in pairs]
    rng.shuffle(signs)

    return [(ends, sign) for (ends, _), sign in zip(pairs, signs, strict=True)]


def find_difference(pages: Iterable[list[Pair]], starts: tuple[str, ...]) -> float:
    hits, totals = Counter(), Counter()
    for pairs in pages:
        for ends, sign in pairs:
            totals[ends] += 1
            hits[ends] += sign in starts

    return hits[True] / totals[True] - hits[False] / totals[False]


if __name__ == "__main__":
    main()
