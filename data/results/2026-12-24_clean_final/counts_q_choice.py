"""
What is left to choose about `q`, in bits per word, and what else goes with it? For `docs/f66r_54_joint.md`.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_q_choice.py
"""

import sys
import argparse
import numpy as np
import writing
from pathlib import Path
from itertools import pairwise
from collections import Counter
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_51_q_home as q_home
from counts_q_joint import load_lines
from counts_q_memory import find_tall
from counts_q_memory import find_ending
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import KFold
from sklearn.model_selection import cross_val_predict
from sklearn.feature_extraction import DictVectorizer

BASE = ("last sign before", "tall sign")
STARTS = ("sh", "ch", "o", "l", "d", "y")
SEED = 1


def main() -> None:
    argparse.ArgumentParser(description=__doc__).parse_args()

    rows = [row for page, words in load_lines() for row in describe_words(page, words)]
    print(f"language B, {len(rows)} decided words; bits per word, the words predicted being left out of the fit")
    print(f"  nothing known: {measure_bits(rows, ()):.3f}")
    print(f"  {' and '.join(BASE)}: {measure_bits(rows, BASE):.3f}")
    for feature in rows[0]:
        if feature not in (*BASE, "q", "group before"):
            print(f"    with {feature}: {measure_bits(rows, (*BASE, feature)):.3f}")
    print_starts(rows)


def describe_words(page: str, words: list[str]) -> list[dict]:
    return [
        {
            "q": right.startswith("q"),
            "group before": find_ending(left),
            "last sign before": writing.split_signs(left)[-1],
            "tall sign": find_tall(right),
            "first sign of the word before": find_start(left),
            "q of the word before": left.startswith("q"),
            "rest of the word": "".join(writing.split_signs(right.removeprefix("q"))[2:]),
            "place in the line": min(place, 9),
            "page": page,
        }
        for place, (left, right) in enumerate(pairwise(words), start=1)
        if q_home.DECIDED.match(right)
    ]


def find_start(word: str) -> str:
    return writing.split_signs(word.removeprefix("q") or word)[0]


def measure_bits(rows: list[dict], features: tuple[str, ...]) -> float:
    has_q = np.array([row["q"] for row in rows])
    table = DictVectorizer().fit_transform([{name: str(row[name]) for name in features} | {"one": 1} for row in rows])
    folds = KFold(10, shuffle=True, random_state=SEED)
    chance = cross_val_predict(LogisticRegression(max_iter=2000), table, has_q, cv=folds, method="predict_proba")

    return float(-np.log2(np.where(has_q, chance[:, 1], chance[:, 0])).mean())


def print_starts(rows: list[dict]) -> None:
    table = defaultdict(Counter)
    for row in rows:
        if row["tall sign"] == "k":
            table[row["group before"], row["first sign of the word before"]][row["q"]] += 1

    print("share with q among the words in k, by the first sign of the word before:")
    for ending in ("y", "a"):
        shares = (
            f"{start} {table[ending, start][True] / table[ending, start].total():.2f}"
            f" of {table[ending, start].total()}"
            for start in STARTS
        )
        print(f"  word before ends in {ending}: {'; '.join(shares)}")


if __name__ == "__main__":
    main()
