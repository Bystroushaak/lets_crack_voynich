"""
Fourth model, for f85r1.22: the hand copies the beginning of an item, stops, and closes the word with `d y`.

`d` and `y` stand side by side as marks on ring 4. The copied beginning may run on into the next item. The message is
the item and the number of signs copied from it. The model writes only words in `dy`; other words are not its business.
"""

import sys
import random
import argparse
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import wheel
import writing

ANCHOR = "f85r1.22"
OTHER_PAGE = {"f85r1": "f66r", "f66r": "f85r1"}
RINGS = (1, 3, 4)
CLOSING = ("d", "y")

Signs = tuple[str, ...]
Rings = dict[int, list[Signs]]


@dataclass(frozen=True)
class Copy:
    ring: int
    item: int
    length: int


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    rings = load_rings()
    pages = {page: load_words(page) for page in OTHER_PAGE}
    show_line(rings)
    for page, words in pages.items():
        closed = [word for word in words if word[-2:] == CLOSING and len(word) > 2]
        print_page(page, closed, pages[OTHER_PAGE[page]], rings, random.Random(args.seed), args.rounds)


def load_rings() -> Rings:
    rings = {}
    for ring in RINGS:
        items = {}
        for sign in wheel.load_signs(ring):
            items.setdefault(sign.item, []).append(sign.text)
        rings[ring] = [tuple(item) for item in items.values()]

    return rings


def load_words(page: str) -> list[Signs]:
    return [
        tuple(writing.split_signs(word))
        for text in wheel.load_lines(page).values()
        for word in writing.split_words(text)
    ]


def write(copy: Copy, rings: Rings) -> Signs:
    return copy_signs(copy, rings) + CLOSING


def copy_signs(copy: Copy, rings: Rings) -> Signs:
    items = rings[copy.ring]
    here, following = items[copy.item], items[(copy.item + 1) % len(items)]

    return (here + following)[: copy.length]


def read(word: Signs, rings: Rings) -> Copy:
    """
    Find the copied item; of several with the same beginning the first is taken, they carry the same message.

    Raises:
        ValueError: When no item of the wheel begins like the word.
    """
    beginning = word[:-2]
    for ring, items in rings.items():
        for item in range(len(items)):
            copy = Copy(ring, item, len(beginning))
            if copy_signs(copy, rings) == beginning:
                return copy

    raise ValueError(f"no item begins with {''.join(beginning)}")


def find_beginnings(rings: Rings) -> set[Signs]:
    return {
        (here + following)[:length]
        for items in rings.values()
        for here, following in zip(items, items[1:] + items[:1], strict=True)
        for length in range(1, len(here + following) + 1)
    }


def show_line(rings: Rings) -> None:
    text = wheel.load_lines(ANCHOR.split(".")[0])[ANCHOR]
    print(f"{ANCHOR}: {text}")
    for word in writing.split_words(text):
        signs = tuple(writing.split_signs(word))
        if signs[-2:] == CLOSING:
            copy = read(signs, rings)
            assert write(copy, rings) == signs
            print(
                f"  {word:8} ring {copy.ring}, {''.join(rings[copy.ring][copy.item])}: {''.join(copy_signs(copy, rings))} + dy"
            )


def print_page(
    page: str, closed: list[Signs], pool: list[Signs], rings: Rings, rng: random.Random, rounds: int
) -> None:
    real = count_writable(closed, rings)
    controls = {
        "items dealt on the rings": [count_writable(closed, deal_items(rings, rng)) for _ in range(rounds)],
        "wheel of random words": [count_writable(closed, replace_items(rings, pool, rng)) for _ in range(rounds)],
    }
    beginnings = find_beginnings(rings)
    missing = Counter("".join(word) for word in closed if word[:-2] not in beginnings)

    print(f"\n{page}: {real} of {len(closed)} words in dy written")
    for name, values in controls.items():
        print(f"  {name}: {sum(values) / rounds:.1f}, {sum(value >= real for value in values)} of {rounds} reach it")
    print("  not written: " + ", ".join(f"{word} {count}x" for word, count in missing.most_common(14)))


def count_writable(words: list[Signs], rings: Rings) -> int:
    beginnings = find_beginnings(rings)

    return sum(word[:-2] in beginnings for word in words)


def deal_items(rings: Rings, rng: random.Random) -> Rings:
    return {ring: rng.sample(items, len(items)) for ring, items in rings.items()}


def replace_items(rings: Rings, pool: list[Signs], rng: random.Random) -> Rings:
    """Put a random word of the other page, with as many signs, in the place of every item of two or more signs."""
    by_length = {}
    for word in pool:
        by_length.setdefault(len(word), []).append(word)

    return {
        ring: [rng.choice(by_length[len(item)]) if len(item) > 1 else item for item in items]
        for ring, items in rings.items()
    }


if __name__ == "__main__":
    main()
