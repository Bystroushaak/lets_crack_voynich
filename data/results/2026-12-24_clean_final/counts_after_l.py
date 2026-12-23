"""
Count what follows `l` in Currier language B, with the controls of `docs/f66r_70_model.md`.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_after_l.py
"""

import sys
import random
import argparse
import writing
from box import sources
from pathlib import Path
from itertools import groupby
from itertools import pairwise
from dataclasses import replace
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_70_read_on as read_on

PIECES = ("kee", "kar", "kal", "kaiin", "kain", "kch", "ked", "key", "ko", "ky")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=500)
    parser.add_argument("--reading", default="remotefox")
    args = parser.parse_args()

    words = sources.pages(args.reading, language="B").words()
    lines = [list(line) for _, line in groupby(words, key=lambda word: word.locus)]
    print_across_space(lines, random.Random(1), args.rounds)
    plain = [[word.written for word in line] for line in lines]
    print_what_follows_k(plain)
    print_neighbours_of_l(plain, random.Random(1), args.rounds // 5)
    items = {ring: read_on.load_ring_items(ring) for ring in read_on.RINGS}
    read_on.print_controls(plain, items, random.Random(1), args.rounds // 5)


def print_across_space(lines: list[list], rng: random.Random, rounds: int) -> None:
    table = Counter()
    for line in lines:
        for left, right in pairwise(line):
            if right.written[:1] in ("k", "t"):
                space = "uncertain" if right.before == "," else "certain"
                table[space, left.written[-1:] == "l", right.written[0]] += 1
    print("first sign of a word, k/t, by the end of the word before:")
    for space in ("certain", "uncertain"):
        for after_l in (True, False):
            name = "after l" if after_l else "after the rest"
            print(f"  {space:9} {name:15} {table[space, after_l, 'k']}/{table[space, after_l, 't']}")

    real = count_across(lines)
    shuffled = [count_across([shuffle_words(line, rng) for line in lines]) for _ in range(rounds)]
    for key in sorted(real):
        values = [counts[key] for counts in shuffled]
        reach = sum(value >= real[key] for value in values)
        space, sign = key
        print(
            f"  {space:9} l + {sign}-: {real[key]}, words shuffled in the line {sum(values) / rounds:.1f}, "
            f"{reach} of {rounds} reach it"
        )


def shuffle_words(line: list, rng: random.Random) -> list:
    """Deal the words of the line again; the spaces stay where they are."""
    dealt = rng.sample(line, len(line))

    return [replace(word, before=here.before) for word, here in zip(dealt, line, strict=True)]


def count_across(lines: list[list]) -> Counter:
    return Counter(
        ("uncertain" if right.before == "," else "certain", right.written[0])
        for line in lines
        for left, right in pairwise(line)
        if left.written[-1:] == "l" and right.written[:1] in ("k", "t")
    )


def print_what_follows_k(lines: list[list[str]]) -> None:
    tables = {"after l": Counter(), "after o": Counter(), "after the rest": Counter()}
    for line in lines:
        signs = [sign for word in line for sign in writing.split_signs(word)]
        for place in range(1, len(signs) - 2):
            if signs[place] != "k":
                continue

            left = "l" if signs[place - 1].endswith("l") else signs[place - 1]
            name = f"after {left}" if left in ("l", "o") else "after the rest"
            tables[name][find_piece("".join(signs[place : place + 3]))] += 1

    print("\nwhat k begins, in per cent, by the sign before k (spaces ignored):")
    print(f"  {'':16}" + "".join(f"{piece:>7}" for piece in PIECES) + "      n")
    for name, table in tables.items():
        total = table.total()
        print(f"  {name:16}" + "".join(f"{100 * table[piece] / total:7.1f}" for piece in PIECES) + f"  {total:5}")


def print_neighbours_of_l(lines: list[list[str]], rng: random.Random, rounds: int) -> None:
    items = {ring: read_on.load_ring_items(ring) for ring in read_on.RINGS}
    on_wheel = {following for _, following in read_on.find_neighbours(read_on.join_items(items))}
    real = count_starts_after_l(lines)
    shuffled = sum(
        (count_starts_after_l([rng.sample(line, len(line)) for line in lines]) for _ in range(rounds)), Counter()
    )

    print("\nfirst sign of a word after a word in l: found / words shuffled in the line (* after l on the wheel)")
    for sign, count in real.most_common(16):
        expected = shuffled[sign] / rounds
        print(f"  {'*' if sign in on_wheel else ' '} {sign:5} {count:4} / {expected:6.1f}  = {count / expected:.2f}")


def count_starts_after_l(lines: list[list[str]]) -> Counter:
    return Counter(
        writing.split_signs(right)[0] for line in lines for left, right in pairwise(line) if left[-1:] == "l" and right
    )


def find_piece(signs: str) -> str:
    return next((piece for piece in PIECES if signs.startswith(piece)), "other")


if __name__ == "__main__":
    main()
