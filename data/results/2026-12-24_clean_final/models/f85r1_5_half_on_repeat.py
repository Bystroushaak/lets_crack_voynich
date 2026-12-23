"""
First model for f85r1.5: the hand stays in one half of ring 3 and changes it only to write the same word again.

The message is the words without their tall sign and the half in which the line starts. `k` is the sign of one half,
`t` of the other. The model says nothing about where `ch` and `dy` come from.
"""

import sys
import random
import argparse
from pathlib import Path
from itertools import pairwise
from dataclasses import dataclass
from collections.abc import Callable

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import wheel
import writing

ANCHOR = "f85r1.5"
PAGES = ("f85r1", "f66r")
OTHER_HALF = {"k": "t", "t": "k"}


@dataclass(frozen=True)
class Message:
    """`start` is None when no word of the line has a tall sign, because the half then leaves no trace."""

    start: str | None
    stems: tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()
    rng = random.Random(args.seed)

    words = writing.split_words(wheel.load_lines("f85r1")[ANCHOR])
    message = read(words)
    assert write(message) == words
    print(f"{ANCHOR}: start in half {message.start}, {' '.join(message.stems)}")
    print(f"  written back: {' '.join(write(message))}")
    print(f"  tall signs shuffled: {share_writable(words, shuffle_tall, rng, args.rounds):.3f} still writable")
    print(f"  words shuffled:      {share_writable(words, shuffle_words, rng, args.rounds):.3f} still writable")

    lines = [(locus, writing.split_words(text)) for page in PAGES for locus, text in wheel.load_lines(page).items()]
    print_repeats(lines)
    print_other_lines([(locus, words) for locus, words in lines if locus != ANCHOR], rng, args.rounds)


def write(message: Message) -> list[str]:
    words = []
    half = message.start
    previous = None
    for stem in message.stems:
        if half and stem == previous:
            half = OTHER_HALF[half]
        words.append(writing.show_tall(stem, half) if half else stem)
        previous = stem

    return words


def read(words: list[str]) -> Message:
    """
    Read the message back.

    Raises:
        ValueError: When this hand cannot have written the line.
    """
    stems = tuple(writing.hide_tall(word) for word in words)
    if not any(writing.HIDDEN in stem for stem in stems):
        return Message(None, stems)

    for start in OTHER_HALF:
        message = Message(start, stems)
        if write(message) == words:
            return message

    raise ValueError(f"not writable: {' '.join(words)}")


def is_writable(words: list[str]) -> bool:
    try:
        read(words)
    except ValueError:
        return False

    return True


def shuffle_tall(words: list[str], rng: random.Random) -> list[str]:
    """Deal the tall signs of the line again over the same places."""
    signs = [sign for word in words for sign in writing.tall_signs(word)]
    rng.shuffle(signs)
    dealt = iter(signs)

    return [writing.TALL.sub(lambda _: next(dealt), word) for word in words]


def shuffle_words(words: list[str], rng: random.Random) -> list[str]:
    return rng.sample(words, len(words))


def share_writable(words: list[str], shuffle: Callable, rng: random.Random, rounds: int) -> float:
    return sum(is_writable(shuffle(words, rng)) for _ in range(rounds)) / rounds


def print_repeats(lines: list[tuple[str, list[str]]]) -> None:
    print("\nneighbouring words with the same stem and a tall sign (the model wants a change each time):")
    for locus, words in lines:
        for left, right in pairwise(words):
            if writing.hide_tall(left) == writing.hide_tall(right) and writing.tall_signs(left):
                print(f"  {locus:10} {left} {right}  {'change' if left != right else 'NO CHANGE'}")


def print_other_lines(lines: list[tuple[str, list[str]]], rng: random.Random, rounds: int) -> None:
    lines = [(locus, words) for locus, words in lines if sum(len(writing.tall_signs(word)) for word in words) > 1]
    writable = [locus for locus, words in lines if is_writable(words)]
    expected = sum(share_writable(words, shuffle_tall, rng, rounds // 20) for _, words in lines)

    print(f"\nother lines with two or more tall signs: {len(writable)} of {len(lines)} writable")
    print(f"  tall signs shuffled: {expected:.1f} expected")
    print(f"  writable: {' '.join(writable)}")
    print("  first break in the rest:")
    for locus, words in lines:
        if locus not in writable:
            print(f"    {locus:10} {find_break(words)}")


def find_break(words: list[str]) -> str:
    longest = next(end for end in range(len(words), 0, -1) if is_writable(words[:end]))

    return f"{' '.join(words[:longest])} >< {words[longest]}"


if __name__ == "__main__":
    main()
