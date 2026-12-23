"""
What does the page change about `q`, and which pages share it? For `docs/f66r_54_joint.md`.

The level of a page is the share of `q` minus the share expected from the group of the word before and the tall sign.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_q_pages.py
"""

import re
import sys
import argparse
import numpy as np
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_51_q_home as q_home
from counts_q_joint import load_lines
from counts_q_memory import find_tall
from counts_q_memory import find_ending

SECTIONS = {"f75 to f84": range(75, 85), "f103 to f116": range(103, 117)}
FOLIO = re.compile(r"f(\d+)([rv])$")
MIN_K = 30
MIN_T = 15


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=5000)
    args = parser.parse_args()

    words = collect_words()
    expected = find_expected(words)
    rng = np.random.default_rng(1)
    for name, folios in SECTIONS.items():
        pages = {
            page: entries
            for page, entries in words.items()
            if FOLIO.match(page) and int(FOLIO.match(page)[1]) in folios
        }
        big = [
            page
            for page, entries in pages.items()
            if count_tall(entries, "k") >= MIN_K and count_tall(entries, "t") >= MIN_T
        ]
        level_k = np.array([find_level(words[page], expected, "k") for page in big])
        level_t = np.array([find_level(words[page], expected, "t") for page in big])
        share_t = np.array(
            [
                count_tall(words[page], "t") / (count_tall(words[page], "k") + count_tall(words[page], "t"))
                for page in big
            ]
        )
        print(f"{name}, {len(big)} pages with enough words; correlation, and as strong with the pages shuffled")
        print_correlation("q in ok with q in ot", level_k, level_t, rng, args.rounds)
        print_correlation("q in ok with the share of ot", level_k, share_t, rng, args.rounds)
        print_pairs({page: find_level(entries, expected, "kt") for page, entries in pages.items()}, folios, rng, args)


def collect_words() -> dict[str, list[tuple[str, str, bool]]]:
    """Give for every page its decided words: group of the word before, tall sign, whether the word has `q`."""
    pages = defaultdict(list)
    for page, words in load_lines():
        for left, right in zip([None, *words], words):
            if q_home.DECIDED.match(right):
                group = "line start" if left is None else find_ending(left)
                pages[page].append((group, find_tall(right), right.startswith("q")))

    return pages


def find_expected(words: dict[str, list[tuple[str, str, bool]]]) -> dict[tuple[str, str], float]:
    groups = defaultdict(list)
    for entries in words.values():
        for group, tall, has_q in entries:
            groups[group, tall].append(has_q)

    return {key: float(np.mean(values)) for key, values in groups.items()}


def find_level(entries: list[tuple[str, str, bool]], expected: dict[tuple[str, str], float], talls: str) -> float:
    return float(np.mean([has_q - expected[group, tall] for group, tall, has_q in entries if tall in talls]))


def count_tall(entries: list[tuple[str, str, bool]], sign: str) -> int:
    return sum(tall == sign for _, tall, _ in entries)


def print_correlation(title: str, one: np.ndarray, other: np.ndarray, rng: np.random.Generator, rounds: int) -> None:
    real = np.corrcoef(one, other)[0, 1]
    shuffled = np.array([np.corrcoef(one, rng.permutation(other))[0, 1] for _ in range(rounds)])
    print(f"  {title}: {real:+.2f}, {np.sum(np.abs(shuffled) >= abs(real))} of {rounds}")


def print_pairs(levels: dict[str, float], folios: range, rng: np.random.Generator, args: argparse.Namespace) -> None:
    """Compare the mean difference of level inside pairs of pages with the same pairs after shuffling the pages."""
    names = list(levels)
    pairs = {
        "two sides of a leaf": [(f"f{folio}r", f"f{folio}v") for folio in folios],
        "facing pages": [(f"f{folio}v", f"f{folio + 1}r") for folio in folios],
        "two leaves of a sheet, same side": [
            (f"f{folio}{side}", f"f{folios[0] + folios[-1] - folio}{side}")
            for folio in folios[: len(folios) // 2]
            for side in "rv"
        ],
    }
    for title, members in pairs.items():
        present = [(names.index(a), names.index(b)) for a, b in members if a in levels and b in levels]
        values = np.array([levels[name] for name in names])
        left, right = np.array(present).T
        real = np.abs(values[left] - values[right]).mean()
        shuffled = []
        for _ in range(args.rounds):
            dealt = rng.permutation(values)
            shuffled.append(np.abs(dealt[left] - dealt[right]).mean())
        close = np.sum(np.array(shuffled) <= real)
        print(
            f"  {title}: differ by {real:.3f}, shuffled {np.mean(shuffled):.3f},"
            f" {close} of {args.rounds} as close ({len(present)} pairs)"
        )


if __name__ == "__main__":
    main()
