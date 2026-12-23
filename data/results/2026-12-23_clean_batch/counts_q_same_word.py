"""
Does the same word before give the same choice of `q` on one leaf? For `docs/f66r_54_joint.md`.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_q_same_word.py
"""

import re
import sys
import argparse
import numpy as np
import writing
from box import sources
from pathlib import Path
from itertools import groupby
from itertools import pairwise
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_51_q_home as q_home
from counts_q_memory import find_tall

LEAF = re.compile(r"f(\d+|Ros)")
SHOWN = 12


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=1000)
    args = parser.parse_args()

    spots = collect_spots()
    has_q = np.array([spot["word"].startswith("q") for spot in spots])
    strata = group_spots(spots, ("leaf", "last sign", "tall"))
    dealt = deal_inside(has_q, strata, args.rounds)
    print("share of pairs of spots on one leaf with the same choice, q dealt inside leaf, last sign and tall sign")
    for title, key in {
        "same word before, same tall sign": ("leaf", "before", "tall"),
        "same word before, same word": ("leaf", "before", "stem"),
    }.items():
        groups = group_spots(spots, key)
        real = measure_agreement(groups, has_q)
        control = np.array([measure_agreement(groups, row) for row in dealt])
        print(f"  {title}: {real:.3f}; dealt {control.mean():.3f}, {np.sum(control >= real)} of {args.rounds} reach it")

    groups = group_spots(spots, ("page", "before", "stem"))
    mixed = [group for group in groups if len(set(has_q[group])) == 2]
    print(f"same page, same word before, same word: {len(mixed)} of {len(groups)} come out both ways")
    for group in sorted(mixed, key=len, reverse=True)[:SHOWN]:
        shown = ", ".join(f"{spots[index]['locus']} {spots[index]['word']}" for index in group)
        print(f"  after {spots[group[0]]['before']}: {shown}")


def collect_spots() -> list[dict[str, str]]:
    spots = []
    for locus, line in groupby(sources.pages(language="B").words(), key=lambda word: word.locus):
        for left, right in pairwise(word.written for word in line):
            if q_home.DECIDED.match(right):
                spots.append(
                    {
                        "locus": locus,
                        "page": locus.split(".")[0],
                        "leaf": LEAF.match(locus)[0],
                        "before": left,
                        "last sign": writing.split_signs(left)[-1],
                        "word": right,
                        "stem": right.removeprefix("q"),
                        "tall": find_tall(right),
                    }
                )

    return spots


def group_spots(spots: list[dict[str, str]], key: tuple[str, ...]) -> list[np.ndarray]:
    groups = defaultdict(list)
    for index, spot in enumerate(spots):
        groups[tuple(spot[name] for name in key)].append(index)

    return [np.array(group) for group in groups.values() if len(group) > 1]


def deal_inside(has_q: np.ndarray, strata: list[np.ndarray], rounds: int) -> np.ndarray:
    rng = np.random.default_rng(1)
    dealt = np.tile(has_q, (rounds, 1))
    for group in strata:
        dealt[:, group] = rng.permuted(dealt[:, group], axis=1)

    return dealt


def measure_agreement(groups: list[np.ndarray], has_q: np.ndarray) -> float:
    """Weight every group by its size minus one, so that the large groups do not rule."""
    agreeing = weights = 0
    for group in groups:
        size = len(group)
        ones = has_q[group].sum()
        zeros = size - ones
        agreeing += (ones * (ones - 1) + zeros * (zeros - 1)) / size
        weights += size - 1

    return agreeing / weights


if __name__ == "__main__":
    main()
