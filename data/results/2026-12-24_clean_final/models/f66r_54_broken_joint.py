"""
Model for f66r.54: `q` marks a space where the wheel has no joint between the two words.

After a word the hand rests behind the item whose tail agrees with the longest tail of that word. When the next item of
the ring begins with `o`, the hand reads on and the next word begins with `o`. Otherwise it jumps to the only item in
`qo`, `qokar` on ring 1, and the word begins with `qo`. A line starts with a jump. The `q` belongs to the space, not to
the word: the message is the words without it. The setting is the choice of rings the hand reads on.
"""

import sys
import random
import argparse
from pathlib import Path
from itertools import pairwise

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parent)]

import wheel
import writing
import f66r_51_q_home as q_home

ANCHORS = ("f66r.54", "f66r.51")
SETTINGS = {"ring 1": (1,), "rings 1, 3 and 4": (1, 3, 4)}


class Joints:
    """Every tail of an item with whether an item in `o` follows it; with a generator the items are dealt."""

    def __init__(self, rings: tuple[int, ...], rng: random.Random | None = None) -> None:
        self.read_on = {}
        for ring in rings:
            items = load_items(ring)
            if rng:
                items = deal_items(items, rng)
            for item, following in zip(items, items[1:] + items[:1], strict=True):
                for cut in range(len(item)):
                    tail = item[cut:]
                    self.read_on[tail] = self.read_on.get(tail, False) or following[0] == "o"

    def is_joined(self, word: str) -> bool:
        """Say whether the hand can read on behind this word; one place with a joint is enough."""
        signs = tuple(writing.split_signs(word))
        tails = (signs[cut:] for cut in range(len(signs)))

        return next((self.read_on[tail] for tail in tails if tail in self.read_on), False)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deals", type=int, default=2000)
    args = parser.parse_args()

    lines = {
        locus: writing.split_words(text) for page in q_home.PAGES for locus, text in wheel.load_lines(page).items()
    }
    for locus in ANCHORS:
        for name, rings in SETTINGS.items():
            show_line(locus, name, lines[locus], Joints(rings))
    print("\nf85r1 and f66r:")
    print_scores(list(lines.values()), args.deals)


def load_items(ring: int) -> list[tuple[str, ...]]:
    return [tuple(writing.split_signs(item.text)) for item in wheel.load_items(ring)]


def deal_items(items: list[tuple[str, ...]], rng: random.Random) -> list[tuple[str, ...]]:
    """Deal the items among the places of items with as many signs."""
    dealt = list(items)
    for length in {len(item) for item in items}:
        places = [place for place, item in enumerate(items) if len(item) == length]
        for place, source in zip(places, rng.sample(places, len(places)), strict=True):
            dealt[place] = items[source]

    return dealt


def write(stems: list[str], joints: Joints) -> list[str]:
    words = []
    for stem in stems:
        jumps = not words or not joints.is_joined(words[-1])
        words.append(f"q{stem}" if q_home.DECIDED.match(stem) and jumps else stem)

    return words


def read(words: list[str], joints: Joints) -> list[str]:
    """
    Read the message back.

    Raises:
        ValueError: When the hand does not write these words with this wheel.
    """
    stems = strip_q(words)
    if write(stems, joints) != words:
        raise ValueError(f"not writable: {' '.join(words)}")

    return stems


def strip_q(words: list[str]) -> list[str]:
    return [word.removeprefix("q") if q_home.DECIDED.match(word) else word for word in words]


def count_right(words: list[str], joints: Joints) -> tuple[int, int]:
    """
    Count the decided words with the right start, and all of them, the first word of the line left out.

    Each word is judged after the word the manuscript has before it, so that one break does not move the next.
    """
    pairs = [(left, right) for left, right in pairwise(words) if q_home.DECIDED.match(right)]

    return sum(right.startswith("q") != joints.is_joined(left) for left, right in pairs), len(pairs)


def score(lines: list[list[str]], joints: Joints) -> float:
    counts = [count_right(words, joints) for words in lines]

    return sum(right for right, _ in counts) / sum(total for _, total in counts)


def print_scores(lines: list[list[str]], deals: int) -> None:
    for name, rings in SETTINGS.items():
        joints = Joints(rings)
        real = score(lines, joints)
        dealt = [score(lines, Joints(rings, random.Random(seed))) for seed in range(deals)]
        shuffled = [
            score([random.Random(seed).sample(words, len(words)) for words in lines], joints) for seed in range(20)
        ]
        reach = sum(value >= real for value in dealt)
        print(
            f"  {name:17} {real:.3f}; items dealt {sum(dealt) / deals:.3f}, best {max(dealt):.3f},"
            f" {reach} of {deals} reach it; words shuffled {sum(shuffled) / len(shuffled):.3f}"
        )


def show_line(locus: str, name: str, words: list[str], joints: Joints) -> None:
    right, total = count_right(words, joints)
    print(f"{locus}, {name}: {right} of {total}\n  manuscript {' '.join(words)}")
    print(f"  written    {' '.join(write(strip_q(words), joints))}")


if __name__ == "__main__":
    main()
