"""
Down the body of a paragraph: do the endings in a run of e, the words with e and the share of qo change with the
depth of the line?

The body of a paragraph is its lines without the first one. Lines count with three or more words of plain
letters, bodies with four or more such lines. The slope is in points of share per line down, with the mean of
every paragraph taken off. The null shuffles the lines of a body inside their paragraph.

Run from `data/`:
    PYTHONPATH=../scripts python3 results/2027-01-01_e_down_the_paragraph/e_down_the_paragraph.py all
"""

from __future__ import annotations

import re
import numpy
import random
import argparse
from box import sources
from dataclasses import dataclass
from collections import defaultdict
from collections.abc import Callable

READINGS = ("remotefox", "it")
TEXTS = (("A", None), ("A", "1"), ("B", None), ("B", "2"), ("B", "3"))
E_ENDING = re.compile(r"e+d?y$")
O_START = re.compile(r"q?o")
SHUFFLES = 300
PLANTS = 100
PLANT_SHUFFLES = 100
APART = 3
OUTCOMES = {
    "ending in e..y or e..dy, among words ending in y": "ending",
    "words with e, among all words": "any_e",
    "words with ee, among all words": "ee",
    "qo, among words starting o or qo": "qo",
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("what", choices=[*COUNTS, "all"])
    args = parser.parse_args()

    for name in COUNTS if args.what == "all" else [args.what]:
        print(f"\n######## {name}: {COUNTS[name].__doc__.strip().splitlines()[0]}")
        COUNTS[name](random.Random(20270101))


def profile(rng: random.Random) -> None:
    """
    The shares by the line of the body, counted from the second line of the paragraph.
    """
    for reading in READINGS:
        for language in ("A", "B"):
            found = bodies(reading, language, None, strict=False)
            print(
                f"{reading} {language}: {len(found)} bodies of 4 or more lines; share in % (words), line 6 = sixth and later"
            )
            for label, outcome in OUTCOMES.items():
                table = table_of(found, outcome, inner=False)
                shown = []
                for line in range(6):
                    here = table.depth >= line if line == 5 else table.depth == line
                    shown.append(f"{line + 1}: {100 * table.y[here].mean():.1f} ({int(here.sum())})")
                print(f"   {label}: " + "  ".join(shown))


def slopes(rng: random.Random) -> None:
    """
    The slope per line down, against the lines of the body shuffled inside the paragraph.
    """
    for reading in READINGS:
        for language, hand in TEXTS:
            for strict in (False, True):
                found = bodies(reading, language, hand, strict)
                if len(found) < 20:
                    continue

                which = "last line of the paragraph and edge words of lines left out" if strict else "whole body"
                print(f"\n{reading} {language}{' hand ' + hand if hand else ''}, {len(found)} bodies, {which}")
                for label, outcome in OUTCOMES.items():
                    table = table_of(found, outcome, inner=strict)
                    real = slope_down(table.y, table.depth, table.body)
                    made = numpy.array(
                        [slope_down(table.y, shuffled_depth(table, rng), table.body) for _ in range(SHUFFLES)]
                    )
                    extreme = int((numpy.abs(made - made.mean()) >= abs(real - made.mean())).sum())
                    print(
                        f"   {label}: {100 * table.y.mean():.1f} % of {len(table.y)} words; per line down {real:+.2f}; shuffled {made.mean():+.2f} +- {made.std():.2f}, z {(real - made.mean()) / made.std():+.1f}, {extreme} of {SHUFFLES} as far"
                    )


def pairs(rng: random.Random) -> None:
    """
    The same word in one body with and without the piece: which of the two stands higher.
    """
    kinds = {
        "stem + e..(d)y above, stem + y below": lambda word: (
            E_ENDING.sub("", word) + "y" if E_ENDING.search(word) else ""
        ),
        "oX above, qoX below": lambda word: "q" + word if word.startswith("o") else "",
    }
    for reading in READINGS:
        for language in ("A", "B"):
            found = bodies(reading, language, None, strict=False)
            print(f"{reading} {language}: {len(found)} bodies; pairs {APART} or more lines apart")
            for label, other_form in kinds.items():
                upper, lower, table = pair_lines(found, other_form)
                real_down, real_up = balance(upper, lower, table.line_depth)
                made = []
                for _ in range(SHUFFLES):
                    dealt = dealt_line_depths(table, rng)
                    down, up = balance(upper, lower, dealt)
                    made.append(down - up)

                made = numpy.array(made)
                real = real_down - real_up
                extreme = int((numpy.abs(made - made.mean()) >= abs(real - made.mean())).sum())
                print(
                    f"   {label}: {real_down} against {real_up} the other way; difference {real:+d}, shuffled {made.mean():+.1f} +- {made.std():.1f}, z {(real - made.mean()) / made.std():+.1f}, {extreme} of {SHUFFLES} as far"
                )


def plants(rng: random.Random) -> None:
    """
    Power of the test: a planted slope of the size found, half of it and none, on the real bodies.

    The words and their lines stay; only the outcome is drawn again, with the chance of the paragraph plus the
    planted slope times the distance from the mean depth of the paragraph.
    """
    dice = numpy.random.default_rng(rng.randrange(2**32))
    for language, outcome, found_slope in (("A", "ending", 1.34), ("B", "any_e", -0.43)):
        table = table_of(bodies("remotefox", language, None, strict=False), outcome, inner=False)
        print(
            f"remotefox {language}, outcome {outcome}, {len(table.y)} words; {PLANTS} planted texts, {PLANT_SHUFFLES} shuffles each"
        )
        for planted in (0.0, found_slope / 2, found_slope):
            chance = planted_chance(table, planted / 100)
            seen = 0
            measured = []
            for _ in range(PLANTS):
                drawn = (dice.random(len(chance)) < chance).astype(float)
                real = slope_down(drawn, table.depth, table.body)
                made = numpy.array(
                    [slope_down(drawn, shuffled_depth(table, rng), table.body) for _ in range(PLANT_SHUFFLES)]
                )
                as_far = (numpy.abs(made - made.mean()) >= abs(real - made.mean())).mean()
                seen += as_far < 0.05
                measured.append(real)

            print(
                f"   planted {planted:+.2f} per line: measured {numpy.mean(measured):+.2f} +- {numpy.std(measured):.2f}; found (under 5 % of shuffles as far) in {seen} of {PLANTS}"
            )


def planted_chance(table: Table, slope: float) -> numpy.ndarray:
    sizes = numpy.bincount(table.body)
    base = numpy.bincount(table.body, weights=table.y) / numpy.maximum(sizes, 1)
    mean_depth = numpy.bincount(table.body, weights=table.depth) / numpy.maximum(sizes, 1)
    return numpy.clip(base[table.body] + slope * (table.depth - mean_depth[table.body]), 0.02, 0.98)


def slope_down(outcome: numpy.ndarray, depth: numpy.ndarray, body: numpy.ndarray) -> float:
    """
    Points of share per line down, with the mean of every body taken off.
    """
    sizes = numpy.maximum(numpy.bincount(body), 1)
    outcome = outcome - (numpy.bincount(body, weights=outcome) / sizes)[body]
    depth = depth - (numpy.bincount(body, weights=depth) / sizes)[body]
    return 100 * float(outcome @ depth) / float(depth @ depth)


def shuffled_depth(table: Table, rng: random.Random) -> numpy.ndarray:
    return dealt_line_depths(table, rng)[table.line]


def dealt_line_depths(table: Table, rng: random.Random) -> numpy.ndarray:
    dealt = table.line_depth.copy()
    for lines in table.lines_of_body:
        depths = [table.line_depth[line] for line in lines]
        rng.shuffle(depths)
        dealt[lines] = depths

    return dealt


def balance(upper: numpy.ndarray, lower: numpy.ndarray, line_depth: numpy.ndarray) -> tuple[int, int]:
    """
    How many pairs have the first form higher by APART lines or more, and how many the second.
    """
    apart = line_depth[lower] - line_depth[upper]
    return int((apart >= APART).sum()), int((apart <= -APART).sum())


def pair_lines(
    found: list[list[list[str]]], other_form: Callable[[str], str]
) -> tuple[numpy.ndarray, numpy.ndarray, Table]:
    """
    Every meeting of a word and its other form inside one body, as the lines of the two.
    """
    table = table_of(found, "any_e", inner=False)
    upper, lower = [], []
    line = 0
    for body in found:
        where: dict[str, list[int]] = defaultdict(list)
        for words in body:
            for word in words:
                where[word].append(line)
            line += 1

        for word, lines in where.items():
            other = other_form(word)
            if other and other != word and other in where:
                for first in lines:
                    for second in where[other]:
                        upper.append(first)
                        lower.append(second)

    return numpy.array(upper, dtype=int), numpy.array(lower, dtype=int), table


def table_of(found: list[list[list[str]]], outcome: str, inner: bool) -> Table:
    """
    One row per counted word: the outcome, the depth of its line, its body and its line.
    """
    values, depths, numbers, lines = [], [], [], []
    line_depth: list[float] = []
    lines_of_body: list[list[int]] = []
    for number, body in enumerate(found):
        lines_of_body.append([])
        for depth, words in enumerate(body):
            line = len(line_depth)
            line_depth.append(float(depth))
            lines_of_body[-1].append(line)
            for word in words[1:-1] if inner else words:
                value = value_of(word, outcome)
                if value is None:
                    continue

                values.append(value)
                depths.append(float(depth))
                numbers.append(number)
                lines.append(line)

    return Table(
        y=numpy.array(values),
        depth=numpy.array(depths),
        body=numpy.array(numbers),
        line=numpy.array(lines),
        line_depth=numpy.array(line_depth),
        lines_of_body=lines_of_body,
    )


def value_of(word: str, outcome: str) -> float | None:
    if outcome == "ending":
        return float(bool(E_ENDING.search(word))) if word.endswith("y") else None

    if outcome == "qo":
        return float(word.startswith("qo")) if O_START.match(word) else None

    return float(("ee" if outcome == "ee" else "e") in word)


def bodies(reading: str, language: str, hand: str | None, strict: bool) -> list[list[list[str]]]:
    found = []
    for page in sources.pages(reading, kind="P", language=language):
        if hand and str(page.hand) != hand:
            continue

        for paragraph in page.paragraphs:
            lines = paragraph[1:-1] if strict else paragraph[1:]
            body = [[word.written for word in line if word.written.isalpha()] for line in lines]
            body = [words for words in body if len(words) >= 3]
            if len(body) >= 4:
                found.append(body)

    return found


@dataclass
class Table:
    y: numpy.ndarray
    depth: numpy.ndarray
    body: numpy.ndarray
    line: numpy.ndarray
    line_depth: numpy.ndarray
    lines_of_body: list[list[int]]


COUNTS: dict[str, Callable[[random.Random], None]] = {
    "profile": profile,
    "slopes": slopes,
    "pairs": pairs,
    "plants": plants,
}

if __name__ == "__main__":
    main()
