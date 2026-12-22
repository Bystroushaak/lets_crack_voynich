"""
Fifth model, for f66r.51: `q` is the place where the hand starts again, and `y` is the sign that it was lifted.

Ring 1 has `qokar okal okal` side by side, and `q` nowhere else. After a word that ends in `y` the hand is lifted and
starts again at `q`; after any other ending it goes on along the ring, where the next item starts with `o`. So `q`
before `o` and a tall sign is not part of the message. The message is the words without that `q`, and whether the hand
starts the line at `q`. Only words in `o` with a tall sign, with or without `q`, are decided by the model.
"""

import re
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

ANCHOR = "f66r.51"
NEXT_LINE_TRIED = "f66r.54"
PAGES = ("f85r1", "f66r")
DECIDED = re.compile(r"q?(?=o(?:[ktpf]|c[ktpf]h))")


@dataclass(frozen=True)
class Message:
    """`starts_at_q` is None when the first word of the line does not show it."""

    starts_at_q: bool | None
    stems: tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    lines = {locus: writing.split_words(text) for page in PAGES for locus, text in wheel.load_lines(page).items()}
    words = lines[ANCHOR]
    message = read(words)
    assert write(message) == words
    print(f"{ANCHOR}: {' '.join(words)}\n  message: {' '.join(message.stems)}; starts at q: {message.starts_at_q}")
    print(f"{NEXT_LINE_TRIED}: {mark_breaks(lines[NEXT_LINE_TRIED])}   (>< where the rule breaks)")

    print("\nthe two pages:")
    print_decisions(list(lines.values()), random.Random(args.seed), args.rounds)
    print("  breaks:")
    for locus, words in lines.items():
        if "><" in mark_breaks(words):
            print(f"    {locus:9} {mark_breaks(words)}")


def write(message: Message) -> list[str]:
    words = []
    at_q = bool(message.starts_at_q)
    for stem in message.stems:
        word = f"q{stem}" if at_q and DECIDED.match(stem) else stem
        words.append(word)
        at_q = is_lifted_after(word)

    return words


def read(words: list[str]) -> Message:
    """
    Read the message back.

    Raises:
        ValueError: When this hand cannot have written the line.
    """
    stems = tuple(DECIDED.sub("", word, count=1) if DECIDED.match(word) else word for word in words)
    message = Message(words[0].startswith("q") if DECIDED.match(words[0]) else None, stems)
    if write(message) != words:
        raise ValueError(f"not writable: {mark_breaks(words)}")

    return message


def is_lifted_after(word: str) -> bool:
    return word.endswith("y")


def find_decisions(words: list[str]) -> list[tuple[str, str]]:
    """Return every decided word that is not the first of its line, with the word before it."""
    return [(left, right) for left, right in pairwise(words) if DECIDED.match(right)]


def is_right(left: str, right: str) -> bool:
    return right.startswith("q") == is_lifted_after(left)


def mark_breaks(words: list[str]) -> str:
    marked = words[:1]
    for left, right in pairwise(words):
        if DECIDED.match(right) and not is_right(left, right):
            marked.append("><")
        marked.append(right)

    return " ".join(marked)


def count_right(lines: list[list[str]]) -> tuple[int, int]:
    decisions = [pair for words in lines for pair in find_decisions(words)]

    return sum(is_right(*pair) for pair in decisions), len(decisions)


def print_decisions(lines: list[list[str]], rng: random.Random, rounds: int) -> None:
    right, total = count_right(lines)
    table = Counter((is_lifted_after(a), b.startswith("q")) for words in lines for a, b in find_decisions(words))
    shares = []
    for _ in range(rounds):
        hits, decided = count_right([rng.sample(words, len(words)) for words in lines])
        shares.append(hits / decided)

    print(f"  q written as the rule says: {right} of {total} ({right / total:.3f})")
    print(
        f"  words shuffled in the line: {sum(shares) / rounds:.3f}, {sum(n >= right / total for n in shares)} of {rounds} reach it"
    )
    print(f"  after y: {table[True, True]} with q, {table[True, False]} without")
    print(f"  after the rest: {table[False, True]} with q, {table[False, False]} without")


if __name__ == "__main__":
    main()
