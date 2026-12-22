"""
Model for f66r.54: `q` is written when the finger passes the only `q` of ring 1 on its way to the next word.

The finger rests on the last sign of the word just written. For the next word it goes round ring 1, always in one
direction, to the next place where the word begins (`o` with its tall sign for the words the model decides, the first
sign for the others) and then on to the next place of the last sign. If it passed `q` before it reached the beginning,
the word gets a `q`. The state is the place of the finger and nothing else. The message is the words without that `q`;
the place of the finger at the start of the line is the setting.
"""

import sys
import random
import argparse
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parent)]

import wheel
import writing
import f66r_51_q_home as q_home

ANCHORS = ("f66r.54", "f66r.51")
DIRECTIONS = {"clockwise": 1, "anticlockwise": -1}


class Finger:
    """The signs of ring 1 in a circle; with a generator the items are dealt among items with as many signs."""

    def __init__(self, step: int, rng: random.Random | None = None) -> None:
        items = load_items()
        if rng:
            items = deal_items(items, rng)
        self.signs = [sign for item in items for sign in item]
        self.step = step
        self.q = self.signs.index("q")
        self.known = {}

    def find_next(self, piece: tuple[str, ...], place: int) -> int | None:
        """Return how many signs the finger moves to the next place of a piece, None when ring 1 does not have it."""
        if (piece, place) not in self.known:
            size = len(self.signs)
            moves = (
                move
                for move in range(1, size + 1)
                if all(
                    self.signs[(place + self.step * move + offset) % size] == sign for offset, sign in enumerate(piece)
                )
            )
            self.known[piece, place] = next(moves, None)

        return self.known[piece, place]

    def move(self, piece: tuple[str, ...], place: int) -> tuple[int, bool]:
        """Go to the next place of a piece; say where the finger stands and whether it passed `q`."""
        moves = self.find_next(piece, place)
        if moves is None:
            return place, False

        to_q = self.step * (self.q - place) % len(self.signs) or len(self.signs)

        return (place + self.step * moves) % len(self.signs), to_q <= moves


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deals", type=int, default=1000)
    args = parser.parse_args()

    lines = {
        locus: writing.split_words(text) for page in q_home.PAGES for locus, text in wheel.load_lines(page).items()
    }
    for locus in ANCHORS:
        for name, step in DIRECTIONS.items():
            show_line(locus, name, lines[locus], Finger(step))
    print("\nf85r1 and f66r, every line started at q:")
    print_scores(list(lines.values()), args.deals)


def load_items() -> list[list[str]]:
    items = {}
    for sign in wheel.load_signs(1):
        items.setdefault(sign.item, []).append(sign.text)

    return list(items.values())


def deal_items(items: list[list[str]], rng: random.Random) -> list[list[str]]:
    dealt = list(items)
    for length in {len(item) for item in items}:
        places = [place for place, item in enumerate(items) if len(item) == length]
        for place, source in zip(places, rng.sample(places, len(places)), strict=True):
            dealt[place] = items[source]

    return dealt


def write(stems: list[str], start: int, finger: Finger) -> list[str]:
    words = []
    place = start
    for stem in stems:
        signs = writing.split_signs(stem)
        decided = bool(q_home.DECIDED.match(stem))
        place, passed = finger.move(tuple(signs[:2] if decided else signs[:1]), place)
        words.append(f"q{stem}" if decided and passed else stem)
        place, _ = finger.move((signs[-1],), place)

    return words


def read(words: list[str], start: int, finger: Finger) -> list[str]:
    """
    Read the message back.

    Raises:
        ValueError: When the finger, started at `start`, does not write these words.
    """
    stems = strip_q(words)
    if write(stems, start, finger) != words:
        raise ValueError(f"not writable from place {start}: {' '.join(words)}")

    return stems


def strip_q(words: list[str]) -> list[str]:
    return [q_home.DECIDED.sub("", word, count=1) if q_home.DECIDED.match(word) else word for word in words]


def count_right(words: list[str], start: int, finger: Finger) -> tuple[int, int]:
    """Count the decided words written right, and all of them; the first word of a line is left out."""
    written = write(strip_q(words), start, finger)
    pairs = [(word, made) for word, made in zip(words[1:], written[1:], strict=True) if q_home.DECIDED.match(word)]

    return sum(word == made for word, made in pairs), len(pairs)


def score(lines: list[list[str]], finger: Finger) -> float:
    counts = [count_right(words, finger.q, finger) for words in lines if words]

    return sum(right for right, _ in counts) / sum(total for _, total in counts)


def print_scores(lines: list[list[str]], deals: int) -> None:
    for name, step in DIRECTIONS.items():
        real = score(lines, Finger(step))
        dealt = [score(lines, Finger(step, random.Random(seed))) for seed in range(deals)]
        reach = sum(value >= real for value in dealt)
        print(
            f"  {name:13} {real:.3f}; items dealt {sum(dealt) / deals:.3f}, best {max(dealt):.3f}, {reach} of {deals} reach it"
        )


def show_line(locus: str, name: str, words: list[str], finger: Finger) -> None:
    start = max(range(len(finger.signs)), key=lambda place: count_right(words, place, finger)[0])
    right, total = count_right(words, start, finger)
    print(f"{locus}, {name}, best start: {right} of {total}\n  manuscript {' '.join(words)}")
    print(f"  written    {' '.join(write(strip_q(words), start, finger))}")


if __name__ == "__main__":
    main()
