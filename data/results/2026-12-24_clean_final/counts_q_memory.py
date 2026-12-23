"""
How far does the ending of a word act on the `q` of other words? For `docs/f66r_54_model.md`.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_q_memory.py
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
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_51_q_home as q_home

A_FAMILY = re.compile(r"ai*[nrlm]")
LAGS = (-4, -3, -2, -1, 1, 2, 3, 4)
ENDINGS = ("y", "aiin", "ain", "ar", "al")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=20)
    args = parser.parse_args()

    words = sources.pages(language="B").words()
    lines = [[word.written for word in line] for _, line in groupby(words, key=lambda word: word.locus)]
    rng = random.Random(1)
    shuffled = [[rng.sample(line, len(line)) for line in lines] for _ in range(args.rounds)]

    print("share of words with q when the word so far away ends in y, minus when it ends in the family a")
    print("(within the same tall sign and, except at -1, the same ending of the word just before)")
    for lag in LAGS:
        control = sum(measure_effect(text, lag) for text in shuffled) / args.rounds
        print(f"  {lag:+d}: {measure_effect(lines, lag):+.3f}; words shuffled in the line {control:+.3f}")

    print("share of t among the words in o with k or t, without q, by the ending before")
    for ending in ENDINGS:
        k, t = count_tall(lines, ending)
        print(f"  {ending:5} {t / (k + t):.2f} of {k + t}")


def measure_effect(lines: list[list[str]], lag: int) -> float:
    groups = defaultdict(Counter)
    for words in lines:
        for index, word in enumerate(words):
            if not q_home.DECIDED.match(word) or not 0 <= index + lag < len(words) or (lag != -1 and index == 0):
                continue

            ending = find_ending(words[index + lag])
            before = None if lag == -1 else find_ending(words[index - 1])
            groups[find_tall(word), before][ending, word.startswith("q")] += 1

    weighted = weights = 0
    for counts in groups.values():
        after_y = counts["y", True] + counts["y", False]
        after_a = counts["a", True] + counts["a", False]
        if after_y and after_a:
            weight = after_y * after_a / (after_y + after_a)
            weighted += weight * (counts["y", True] / after_y - counts["a", True] / after_a)
            weights += weight

    return weighted / weights


def find_ending(word: str) -> str:
    last = writing.split_signs(word)[-1]

    return "a" if A_FAMILY.fullmatch(last) else "y" if last == "y" else "other"


def find_tall(word: str) -> str:
    return writing.split_signs(word.removeprefix("q"))[1]


def count_tall(lines: list[list[str]], ending: str) -> tuple[int, int]:
    counts = Counter(
        find_tall(right)
        for words in lines
        for left, right in q_home.find_decisions(words)
        if not right.startswith("q") and writing.split_signs(left)[-1] == ending
    )

    return counts["k"], counts["t"]


if __name__ == "__main__":
    main()
