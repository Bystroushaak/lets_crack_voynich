"""
Third model, for f66r.70: after `l` the hand does not lift and also copies the neighbouring sign on the ring.

The message is a list of steps. A step is either one sign written freely, or a place on the wheel where `l` or `al`
stands: the hand then writes that sign and the one after it, clockwise on the same ring. The spaces are given with the
message, because the step goes across them.
"""

import sys
import random
import argparse
from pathlib import Path
from itertools import pairwise
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import wheel
import writing

ANCHOR = "f66r.70"
PAGES = ("f85r1", "f66r")
RINGS = (1, 3, 4)

Rings = dict[int, list[str]]


@dataclass(frozen=True)
class Place:
    ring: int
    index: int


@dataclass(frozen=True)
class Message:
    steps: tuple[str | Place, ...]
    word_lengths: tuple[int, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()
    rng = random.Random(args.seed)

    items = {ring: load_ring_items(ring) for ring in RINGS}
    rings = join_items(items)
    lines = {locus: writing.split_words(text) for page in PAGES for locus, text in wheel.load_lines(page).items()}

    show_line(ANCHOR, lines[ANCHOR], rings)
    print(f"\nneighbours of l on the wheel: {', '.join(' '.join(pair) for pair in sorted(find_neighbours(rings)))}")
    print_breaks(lines, rings)
    print_controls(list(lines.values()), items, rng, args.rounds)


def load_ring_items(ring: int) -> list[list[str]]:
    items = {}
    for sign in wheel.load_signs(ring):
        items.setdefault(sign.item, []).append(sign.text)

    return list(items.values())


def join_items(items: dict[int, list[list[str]]]) -> Rings:
    return {ring: [sign for item in ring_items for sign in item] for ring, ring_items in items.items()}


def write(message: Message, rings: Rings) -> list[str]:
    signs = []
    for step in message.steps:
        if isinstance(step, Place):
            ring = rings[step.ring]
            signs += [ring[step.index], ring[(step.index + 1) % len(ring)]]
        else:
            signs.append(step)

    rest = iter(signs)

    return ["".join(next(rest) for _ in range(length)) for length in message.word_lengths]


def read(words: list[str], rings: Rings) -> Message:
    """
    Read the message back.

    Of several places with the same two signs the first is taken: they carry the same message.

    Raises:
        ValueError: When a sign stands after `l` that never does so on the wheel.
    """
    cut = [writing.split_signs(word) for word in words]
    signs = [sign for word in cut for sign in word]
    steps = []
    index = 0
    while index < len(signs):
        if not is_l(signs[index]) or index + 1 == len(signs):
            steps.append(signs[index])
            index += 1
            continue

        steps.append(find_place(signs[index], signs[index + 1], rings))
        index += 2

    return Message(tuple(steps), tuple(len(word) for word in cut))


def is_l(sign: str) -> bool:
    return sign in ("l", "al")


def find_place(sign: str, neighbour: str, rings: Rings) -> Place:
    for ring, signs in rings.items():
        for index, here in enumerate(signs):
            if here == sign and signs[(index + 1) % len(signs)] == neighbour:
                return Place(ring, index)

    raise ValueError(f"{sign} {neighbour} is not on the wheel")


def find_neighbours(rings: Rings) -> set[tuple[str, str]]:
    return {
        (here, following)
        for signs in rings.values()
        for here, following in zip(signs, signs[1:] + signs[:1], strict=True)
        if is_l(here)
    }


def find_pairs(lines: list[list[str]]) -> Counter:
    """Count every `l` or `al` of the lines with the sign after it; a space between them does not matter."""
    pairs = Counter()
    for words in lines:
        signs = [sign for word in words for sign in writing.split_signs(word)]
        pairs.update((here, following) for here, following in pairwise(signs) if is_l(here))

    return pairs


def count_writable(pairs: Counter, rings: Rings) -> int:
    neighbours = find_neighbours(rings)

    return sum(count for pair, count in pairs.items() if pair in neighbours)


def show_line(locus: str, words: list[str], rings: Rings) -> None:
    print(f"{locus}: {' '.join(words)}")
    message = read(words, rings)
    assert write(message, rings) == words
    for step in message.steps:
        if isinstance(step, Place):
            sign = wheel.load_signs(step.ring)[step.index]
            print(f"  l at ring {step.ring}, {sign.start} deg: {' '.join(write(Message((step,), (1, 1)), rings))}")


def print_breaks(lines: dict[str, list[str]], rings: Rings) -> None:
    neighbours = find_neighbours(rings)
    breaks = Counter(
        {pair: count for pair, count in find_pairs(list(lines.values())).items() if pair not in neighbours}
    )
    print(
        "pairs of the two pages the wheel does not have: "
        + ", ".join(f"{a} {b} {n}x" for (a, b), n in breaks.most_common())
    )


def print_controls(lines: list[list[str]], items: dict[int, list[list[str]]], rng: random.Random, rounds: int) -> None:
    pairs = find_pairs(lines)
    rings = join_items(items)
    real = count_writable(pairs, rings)
    dealt = [
        count_writable(pairs, join_items({ring: rng.sample(row, len(row)) for ring, row in items.items()}))
        for _ in range(rounds)
    ]
    shuffled = [
        count_share(find_pairs([rng.sample(words, len(words)) for words in lines]), rings) for _ in range(rounds)
    ]

    print(f"\nl with a neighbour the wheel has: {real} of {pairs.total()} ({real / pairs.total():.3f})")
    print(
        f"  items dealt on the rings: {sum(dealt) / rounds / pairs.total():.3f}, {sum(n >= real for n in dealt)} of {rounds} reach it"
    )
    print(
        f"  words shuffled in the line: {sum(shuffled) / rounds:.3f}, {sum(n >= real / pairs.total() for n in shuffled)} of {rounds} reach it"
    )


def count_share(pairs: Counter, rings: Rings) -> float:
    return count_writable(pairs, rings) / pairs.total()


if __name__ == "__main__":
    main()
