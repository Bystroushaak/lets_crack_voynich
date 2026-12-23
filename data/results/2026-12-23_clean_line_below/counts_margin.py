"""
Who avoids the sign above, the eye or the setting of the line?

The first sign of a line avoids the first sign of the line above. Two places tell a habit of the eye from a setting that
belongs to the line. Behind a drawing the text has a left margin of its own, but no new line begins there: the eye
should avoid the sign above there too, a setting of the line should not. And over the end of a paragraph the eye sees
the line above as well, while a setting of the paragraph would break off.

The upper sign of every pair is replaced by one from another line of the page at the same kind of place. The same lines
at their true beginning show how strong the avoidance is there, that is what could be seen.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_margin.py
"""

import argparse
import numpy as np
import writing
from box import sources
from collections import Counter
from dataclasses import dataclass

DRAWING = "/"
TALL = ("k", "t", "p", "f")


@dataclass(frozen=True)
class Pair:
    """Two signs under each other, and the signs of the page that could have stood above."""

    above: str
    below: str
    others: tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=5000)
    args = parser.parse_args()

    for reading in ("remotefox", "it"):
        for language in ("B", "A"):
            pages = sources.pages(reading, language=language)
            print(f"\nreading {reading}, language {language}")
            starts, behind, begins = [], [], []
            for page in pages:
                starts += pair_inside(page, find_start)
                behind += pair_inside(page, find_behind_drawing)
                begins += pair_inside(page, find_start_of_broken)
            show("beginnings of lines", starts, args.rounds)
            show("behind a drawing", behind, args.rounds)
            show("the same lines, their beginning", begins, args.rounds)
            show("over the end of a paragraph", [p for page in pages for p in pair_paragraphs(page)], args.rounds)


def find_start(line: list[sources.Word]) -> str:
    return first_sign(line[0])


def find_behind_drawing(line: list[sources.Word]) -> str:
    return next((first_sign(word) for word in line[1:] if word.before == DRAWING), "")


def find_start_of_broken(line: list[sources.Word]) -> str:
    return first_sign(line[0]) if find_behind_drawing(line) else ""


def first_sign(word: sources.Word) -> str:
    return writing.split_signs(word.written)[0]


def pair_inside(page: sources.Page, find: callable) -> list[Pair]:
    """Pair neighbouring lines of a paragraph, its first line left out."""
    signs = [[find(line) for line in paragraph[1:]] for paragraph in page.paragraphs]
    stock = [sign for part in signs for sign in part if sign]

    return [
        Pair(above, below, leave_out(stock, below))
        for part in signs
        for above, below in zip(part, part[1:], strict=False)
        if above and below and len(stock) > 2
    ]


def pair_paragraphs(page: sources.Page) -> list[Pair]:
    """Pair the last line of a paragraph with the first of the next, where that does not begin with a tall sign."""
    stock = [first_sign(line[0]) for paragraph in page.paragraphs for line in paragraph[1:]]
    pairs = []
    for upper, lower in zip(page.paragraphs, page.paragraphs[1:], strict=False):
        below = first_sign(lower[0][0])
        if len(upper) > 1 and below not in TALL:
            pairs.append(Pair(first_sign(upper[-1][0]), below, tuple(stock)))

    return pairs


def leave_out(stock: list[str], sign: str) -> tuple[str, ...]:
    """The lower line itself cannot stand above."""
    rest = list(stock)
    rest.remove(sign)

    return tuple(rest)


def show(name: str, pairs: list[Pair], rounds: int) -> None:
    if not pairs:
        print(f"  {name:32} none")
        return
    rng = np.random.default_rng(1)
    seen = sum(pair.above == pair.below for pair in pairs)
    chances = np.array([pair.others.count(pair.below) / len(pair.others) for pair in pairs])
    drawn = (rng.random((rounds, len(pairs))) < chances).sum(1)
    repeats = Counter(pair.below for pair in pairs if pair.above == pair.below).most_common(5)
    print(
        f"  {name:32} {len(pairs):4} pairs, same {seen:3}, usual {chances.sum():5.1f}, ratio {seen / chances.sum():.2f},"
        f" {(drawn <= seen).sum():4} of {rounds} as few   {' '.join(f'{sign}{n}' for sign, n in repeats)}"
    )


if __name__ == "__main__":
    main()
