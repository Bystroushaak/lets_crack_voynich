"""
The ninth model on Currier language B: does the ending of a line act on the `q` that begins the next one?

Only words in `o` with a tall sign that begin a line inside a paragraph are counted. The control is the direction: a
state acts forwards, so the ending of the line itself, written after its first word, must not matter.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_over_the_line.py
"""

import sys
import random
import argparse
from box import sources
from pathlib import Path
from collections import defaultdict
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_51_q_home as q_home
import f85r1_19_over_the_line as over_the_line


@dataclass(frozen=True)
class Start:
    page: str
    hand: str
    with_q: bool
    after_y_above: bool
    after_y_own: bool


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=5000)
    args = parser.parse_args()

    for reading in ("remotefox", "it"):
        pages = sources.pages(reading, language="B")
        print(f"\nreading {reading}")
        for mode in over_the_line.MODES:
            print(f"  {mode}: {count_exceptions(pages, mode)} exceptions at line starts")
        starts = find_starts(pages)
        for name, chosen in (
            ("all", starts),
            ("hand 2", [s for s in starts if s.hand == "2"]),
            ("hand 3", [s for s in starts if s.hand == "3"]),
        ):
            print_effect(name, chosen, "after_y_above", args.rounds)
            print_effect(name, chosen, "after_y_own", args.rounds)


def count_exceptions(pages: sources.Text, mode: str) -> int:
    """Count exceptions at the first words of lines, first lines of paragraphs left out."""
    return sum(
        place == 0 and number > 0
        for page in pages
        for paragraph in page.paragraphs
        for number, place in over_the_line.read([[w.written for w in line] for line in paragraph], mode).exceptions
    )


def find_starts(pages: sources.Text) -> list[Start]:
    return [
        Start(
            page.name,
            page.hand,
            line[0].written.startswith("q"),
            q_home.is_lifted_after(above[-1].written),
            q_home.is_lifted_after(line[-1].written),
        )
        for page in pages
        for paragraph in page.paragraphs
        for above, line in zip(paragraph, paragraph[1:], strict=False)
        if len(line) > 1 and q_home.DECIDED.match(line[0].written)
    ]


def print_effect(name: str, starts: list[Start], ending: str, rounds: int) -> None:
    rng = random.Random(1)
    by_page = defaultdict(list)
    for start in starts:
        by_page[start.page].append((getattr(start, ending), start.with_q))
    real = find_difference([pair for pairs in by_page.values() for pair in pairs])
    dealt = [find_difference([pair for pairs in by_page.values() for pair in deal(pairs, rng)]) for _ in range(rounds)]
    shares = [
        f"{sum(q for y, q in pairs if y == after)}/{sum(y == after for y, _ in pairs)}"
        for pairs in [[pair for pairs in by_page.values() for pair in pairs]]
        for after in (True, False)
    ]
    print(
        f"  {name:7} {ending:14} with q after y {shares[0]}, after the rest {shares[1]}, difference {real:+.3f};"
        f" dealt inside the page {sum(dealt) / rounds:+.3f}, {sum(d >= real for d in dealt)} of {rounds} reach it"
    )


def deal(pairs: list[tuple[bool, bool]], rng: random.Random) -> list[tuple[bool, bool]]:
    choices = [with_q for _, with_q in pairs]
    rng.shuffle(choices)

    return [(after_y, with_q) for (after_y, _), with_q in zip(pairs, choices, strict=True)]


def find_difference(pairs: list[tuple[bool, bool]]) -> float:
    after_y = [with_q for y, with_q in pairs if y]
    after_rest = [with_q for y, with_q in pairs if not y]

    return sum(after_y) / len(after_y) - sum(after_rest) / len(after_rest)


if __name__ == "__main__":
    main()
