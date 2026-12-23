"""
The stock of the twelfth model on the pages of Currier language B it was not built on.

The order of the rings, front on 1, middle on 3, ending on 4, was fixed before.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_three_touches.py
"""

import sys
import random
import argparse
import writing
from box import sources
from pathlib import Path
from functools import partial
from itertools import permutations
from collections import Counter
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_54_least_effort as effort
import f85r1_19_three_touches as touches

Words = Counter[effort.Signs]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=300)
    args = parser.parse_args()

    items = tuple(effort.load_ring(number).items for number in touches.RINGS)
    for reading in ("remotefox", "it"):
        words = Counter(
            tuple(writing.split_signs(word.written))
            for page in sources.pages(reading, language="B")
            if page.name not in effort.PAGES
            for word in page.words()
        )
        print(f"\nreading {reading}: {words.total()} words, {len(words)} different")
        with Pool(12) as pool:
            orders = list(permutations(range(3)))
            for order, share in zip(orders, pool.map(partial(share_of_order, words, items), orders), strict=True):
                print(f"  rings {' '.join(str(touches.RINGS[number]) for number in order)}: {share:.3f}")
            for name, control in (("items exchanged", exchanged), ("words of the book as items", foreign)):
                values = pool.map(partial(control, words, items), range(args.rounds), chunksize=5)
                real = share_of_order(words, items, (0, 1, 2))
                reached = sum(value >= real for value in values)
                print(f"  {name}: {sum(values) / len(values):.3f}, {reached} of {len(values)} reach {real:.3f}")


def share_of_order(words: Words, items: tuple[touches.Items, ...], order: tuple[int, ...]) -> float:
    stock = touches.find_stock(*(items[number] for number in order))

    return sum(count for word, count in words.items() if touches.find_ways(word, stock)) / words.total()


def exchanged(words: Words, items: tuple[touches.Items, ...], seed: int) -> float:
    return share_of_order(words, touches.exchange(items, random.Random(seed)), (0, 1, 2))


def foreign(words: Words, items: tuple[touches.Items, ...], seed: int) -> float:
    rng = random.Random(seed)

    return share_of_order(words, touches.replace_words(items, list(words.elements()), rng), (0, 1, 2))


if __name__ == "__main__":
    main()
