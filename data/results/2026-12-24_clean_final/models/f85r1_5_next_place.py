"""
Second model for f85r1.5: the tall sign comes from the place where the next piece of the word stands on ring 3.

The hand goes round ring 3 in one direction. It cuts the word into pieces that stand on the ring, also across two
neighbouring items, goes to the next place of each piece and copies what is there. A sign the ring does not have is
written without a move; a bench takes the tall sign the hand passed last. The message is the words without their tall
sign, the start place is the setting of the line.
"""

import sys
import random
import argparse
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import wheel
import writing

ANCHOR = "f85r1.5"
PAGES = ("f85r1", "f66r")
LONGEST = 12


@dataclass(frozen=True)
class Variant:
    """`step` is 1 for clockwise; `longest_piece` is 2 when only pairs of signs are looked for."""

    step: int
    longest_piece: int


VARIANTS = [Variant(step, longest) for step in (1, -1) for longest in (2, LONGEST)]


class Ring:
    """The signs of one ring in a circle, with the next place of every piece."""

    def __init__(self, items: list[list[str]], step: int) -> None:
        self.signs = [sign for item in items for sign in item]
        self.size = len(self.signs)
        self.places = self._find_places()
        self.step = step
        self.passed_tall = [self._find_passed_tall(place) for place in range(self.size)]
        self.next_places = {}

    def _find_places(self) -> dict[tuple[str, ...], list[int]]:
        hidden = [writing.hide_tall(sign) for sign in self.signs]
        places = {}
        for start in range(self.size):
            for length in range(1, LONGEST + 1):
                piece = tuple(hidden[(start + offset) % self.size] for offset in range(length))
                places.setdefault(piece, []).append(start)

        return places

    def _find_passed_tall(self, place: int) -> str:
        behind = (self.signs[(place - self.step * offset) % self.size] for offset in range(self.size))

        return next(sign for sign in behind if sign in ("k", "t"))

    def go_to_next(self, piece: tuple[str, ...], place: int) -> int:
        if (piece, place) not in self.next_places:
            self.next_places[piece, place] = min(
                self.places[piece], key=lambda target: (self.step * (target - place) - 1) % self.size
            )

        return self.next_places[piece, place]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deals", type=int, default=200)
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    items = load_ring_items()
    lines = {locus: writing.split_words(text) for page in PAGES for locus, text in wheel.load_lines(page).items()}
    lines = {locus: words for locus, words in lines.items() if any(writing.tall_signs(word) for word in words)}

    for variant in VARIANTS:
        print(f"\n{variant}")
        show_line(lines[ANCHOR], Ring(items, variant.step), variant)

    print("\nall lines, best start each:")
    with ProcessPoolExecutor(len(VARIANTS)) as pool:
        jobs = [pool.submit(compare_with_dealt, lines, items, variant, args.seed, args.deals) for variant in VARIANTS]
        for job in jobs:
            print(job.result())

    print_signs_before_tall(lines, items)


def load_ring_items() -> list[list[str]]:
    items = {}
    for sign in wheel.load_signs(3):
        items.setdefault(sign.item, []).append(sign.text)

    return list(items.values())


def write(stems: list[str], start: int, ring: Ring, longest_piece: int) -> list[str]:
    return write_pieces([cut_into_pieces(stem, ring, longest_piece) for stem in stems], start, ring)


def write_pieces(line: list[list[tuple[str, ...]]], start: int, ring: Ring) -> list[str]:
    words = []
    place = start
    for pieces in line:
        word = ""
        for piece in pieces:
            if piece in ring.places:
                place = ring.go_to_next(piece, place)
                word += "".join(ring.signs[(place + offset) % ring.size] for offset in range(len(piece)))
            else:
                word += writing.show_tall(piece[0], ring.passed_tall[place])
        words.append(word)

    return words


def read(words: list[str], start: int, ring: Ring, longest_piece: int) -> list[str]:
    """
    Read the message back.

    Raises:
        ValueError: When the hand, started at `start`, does not write these words.
    """
    stems = [writing.hide_tall(word) for word in words]
    if write(stems, start, ring, longest_piece) != words:
        raise ValueError(f"not writable from place {start}: {' '.join(words)}")

    return stems


def cut_into_pieces(stem: str, ring: Ring, longest_piece: int) -> list[tuple[str, ...]]:
    """Take the longest piece the ring has, from the left; a sign it does not have stands alone."""
    signs = tuple(writing.split_signs(stem.replace("cHh", "ckh")))
    signs = tuple(writing.hide_tall(sign) for sign in signs)
    pieces = []
    while signs:
        lengths = range(min(longest_piece, len(signs)), 0, -1)
        length = next((length for length in lengths if signs[:length] in ring.places), 1)
        pieces.append(signs[:length])
        signs = signs[length:]

    return pieces


def count_hits(words: list[str], written: list[str]) -> int:
    pairs = zip(words, written, strict=True)

    return sum(a == b for left, right in pairs for a, b in zip(left, right, strict=True) if a in "kt")


def find_best_start(words: list[str], ring: Ring, longest_piece: int) -> tuple[int, int]:
    """Return the most tall signs any start place gets right, and that place."""
    line = [cut_into_pieces(writing.hide_tall(word), ring, longest_piece) for word in words]

    return max((count_hits(words, write_pieces(line, start, ring)), -start) for start in range(ring.size))


def show_line(words: list[str], ring: Ring, variant: Variant) -> None:
    hits, negative_start = find_best_start(words, ring, variant.longest_piece)
    stems = [writing.hide_tall(word) for word in words]
    written = write(stems, -negative_start, ring, variant.longest_piece)
    pieces = [
        "|".join("".join(piece) for piece in cut_into_pieces(stem, ring, variant.longest_piece)) for stem in stems
    ]

    print(f"  manuscript: {' '.join(words)}")
    print(f"  written:    {' '.join(written)}   {hits} of {sum(len(writing.tall_signs(word)) for word in words)}")
    print(f"  pieces:     {' '.join(pieces)}")


def compare_with_dealt(
    lines: dict[str, list[str]], items: list[list[str]], variant: Variant, seed: int, deals: int
) -> str:
    rng = random.Random(seed)
    total = sum(len(writing.tall_signs(word)) for words in lines.values() for word in words)
    real_hits, real_lines = score_ring(lines, Ring(items, variant.step), variant.longest_piece)
    dealt = [
        score_ring(lines, Ring(rng.sample(items, len(items)), variant.step), variant.longest_piece)
        for _ in range(deals)
    ]
    better = sum(hits >= real_hits for hits, _ in dealt)

    return (
        f"  {variant}\n"
        f"    ring 3: {real_hits} of {total} tall signs, {real_lines} of {len(lines)} lines whole\n"
        f"    dealt rings: {sum(hits for hits, _ in dealt) / deals:.1f} tall signs, "
        f"{sum(whole for _, whole in dealt) / deals:.1f} lines; {better} of {deals} reach ring 3"
    )


def score_ring(lines: dict[str, list[str]], ring: Ring, longest_piece: int) -> tuple[int, int]:
    hits = whole = 0
    for words in lines.values():
        best, _ = find_best_start(words, ring, longest_piece)
        hits += best
        whole += best == sum(len(writing.tall_signs(word)) for word in words)

    return hits, whole


def print_signs_before_tall(lines: dict[str, list[str]], items: list[list[str]]) -> None:
    in_text = Counter()
    for words in lines.values():
        for word in words:
            signs = writing.split_signs(word)
            in_text.update((left, right) for left, right in zip(["^", *signs], signs) if right in ("k", "t"))
    ring = [sign for item in items for sign in item]
    on_ring = Counter((left, right) for left, right in zip(ring[-1:] + ring, ring) if right in ("k", "t"))

    print("\nsign before the tall sign (^ is the start of a word): text k/t, ring 3 k/t across items")
    for left in sorted({left for left, _ in in_text}, key=lambda left: -in_text[left, "k"] - in_text[left, "t"]):
        text = f"{in_text[left, 'k']}/{in_text[left, 't']}"
        print(f"  {left:5} {text:8} {on_ring[left, 'k']}/{on_ring[left, 't']}")


if __name__ == "__main__":
    main()
