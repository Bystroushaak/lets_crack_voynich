"""
The rule of `models/f66r_51_q_home.py` on the pages of Currier language B it was not taken from.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_q_home.py
"""

import re
import sys
import random
import argparse
import writing
from box import sources
from pathlib import Path
from itertools import groupby
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_51_q_home as q_home
import f66r_54_passing_q as passing_q

A_FAMILY = re.compile(r"ai*[nrlm]")
GROUPS = ("line start", "y", "o or d", "l, r, s or n", "a-family")
TALL_SIGNS = ("k", "t", "p", "f", "bench")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=200)
    args = parser.parse_args()

    lines = [
        [word.written for word in line]
        for locus, line in groupby(sources.pages(language="B").words(), key=lambda word: word.locus)
        if locus.split(".")[0] not in q_home.PAGES
    ]
    print(f"other pages of language B, {len(lines)} lines:")
    q_home.print_decisions(lines, random.Random(1), args.rounds)
    print("  the finger that passes q, every line started at q:")
    passing_q.print_scores(lines, args.rounds)
    print_last_signs(lines)
    print_groups(lines)
    print_tall_signs(lines, random.Random(1), args.rounds)


def print_last_signs(lines: list[list[str]]) -> None:
    table = {}
    for words in lines:
        for left, right in q_home.find_decisions(words):
            table.setdefault(writing.split_signs(left)[-1], Counter())[right.startswith("q")] += 1

    print("  share with q by the last sign of the word before:")
    for sign, counts in sorted(table.items(), key=lambda entry: -entry[1].total())[:14]:
        print(f"    {sign:5} {counts[True] / counts.total():.2f}  of {counts.total()}")


def print_groups(lines: list[list[str]]) -> None:
    """Show the share of words with `q` by the group of signs before the word, a line start being a group too."""
    table = Counter()
    for words in lines:
        for left, right in zip([None, *words], words):
            if q_home.DECIDED.match(right):
                table[find_group(left), find_tall(right), right.startswith("q")] += 1
    print("  share with q by what stands before the word:")
    for group in GROUPS:
        shares = [
            f"{tall} {table[group, tall, True] / (table[group, tall, True] + table[group, tall, False]):.2f}"
            f" of {table[group, tall, True] + table[group, tall, False]}"
            for tall in ("k", "t")
        ]
        print(f"    {group:15} {'; '.join(shares)}")


def find_group(word: str | None) -> str:
    if word is None:
        return "line start"
    last = writing.split_signs(word)[-1]
    if A_FAMILY.fullmatch(last):
        return "a-family"

    return next(
        (
            group
            for group in ("y", "o or d", "l, r, s or n")
            if last in group.replace(" or ", " ").split(" ") or f"{last}," in group
        ),
        "other",
    )


def print_tall_signs(lines: list[list[str]], rng: random.Random, rounds: int) -> None:
    table = count_tall_signs(lines)
    shuffled = sum(
        (count_tall_signs([rng.sample(words, len(words)) for words in lines]) for _ in range(rounds)), Counter()
    )
    print("  share with q by the tall sign of the word (in brackets with the words shuffled in the line):")
    for tall in TALL_SIGNS:
        shares = [
            f"{'after y' if lifted else 'after the rest'} {find_share(table, tall, lifted)}"
            f" ({find_share(shuffled, tall, lifted)}) of {table[tall, lifted, True] + table[tall, lifted, False]}"
            for lifted in (True, False)
        ]
        print(f"    {tall:6} {'; '.join(shares)}")


def count_tall_signs(lines: list[list[str]]) -> Counter:
    return Counter(
        (find_tall(right), q_home.is_lifted_after(left), right.startswith("q"))
        for words in lines
        for left, right in q_home.find_decisions(words)
    )


def find_tall(word: str) -> str:
    sign = writing.split_signs(word.removeprefix("q"))[1]

    return "bench" if len(sign) > 1 else sign


def find_share(table: Counter, tall: str, lifted: bool) -> str:
    with_q, without = table[tall, lifted, True], table[tall, lifted, False]

    return f"{with_q / (with_q + without):.2f}"


if __name__ == "__main__":
    main()
