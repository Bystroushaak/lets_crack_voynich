"""
I680 against the place in the line: does the share of t (and of ee) follow the earlier words with a gallows,
the place of the word, or the signs already written?

Every count takes the mean of the line off, leaves the first and the last word of the line out as outcomes and
uses lines of four or more words. The gallows of a word is the first of k t p f in it. Tokens that are not plain
letters are left out.

Run from `data/`:
    PYTHONPATH=../scripts python3 results/2026-12-30_i680_place_or_gallows/place_or_gallows.py all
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
LANGUAGES = ("B", "A")
GALLOWS = re.compile(r"[ktpf]")
UNIT = re.compile(r"c[ktpf]h|ch|sh|ai*[nr]|a[lm]|.")
COLUMNS = ("place", "from_end", "signs", "gallows", "before", "far", "back2", "back3", "back4", "beyond")
DEALS = 300
SHUFFLES = 200
PLANTS = 100


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("what", choices=[*COUNTS, "all"])
    args = parser.parse_args()

    for name in COUNTS if args.what == "all" else [args.what]:
        print(f"\n######## {name}: {COUNTS[name].__doc__.strip().splitlines()[0]}")
        COUNTS[name](random.Random(20261230))


def profile(rng: random.Random) -> None:
    """
    Share of t among the words with k or t by the place of the word in the line.
    """
    for reading in READINGS:
        for language in LANGUAGES:
            lines = lines_of(reading, language)
            starts, ends, thirds = [], [], []
            for line in lines:
                size = len(line.words)
                for place, word in enumerate(line.words):
                    if word.kind not in ("k", "t"):
                        continue

                    starts.append((min(place, 9), word.kind == "t"))
                    ends.append((min(size - 1 - place, 9), word.kind == "t"))
                    if 0 < place < size - 1:
                        thirds.append((3 * place // size, word.kind == "t"))

            print(
                f"{reading} {language}, {len(lines)} lines of 4 or more words; share of t in % (words), 9 = nine or more"
            )
            print(f"   counted from the start of the line: {shares_by_key(starts)}")
            print(f"   counted from the end of the line:   {shares_by_key(ends)}")
            print(f"   thirds of the line, first and last word left out: {shares_by_key(thirds)}")


def fixed_place(rng: random.Random) -> None:
    """
    At a fixed place: what one earlier word with a gallows adds in place of another word.
    """
    for reading in READINGS:
        for language in LANGUAGES:
            lines = lines_of(reading, language)
            print(f"\n==== {reading} {language}: {len(lines)} lines of 4 or more words; points of share")
            for outcome in ("t", "ee"):
                for margin in (1, 2):
                    for body_only in (False, True):
                        table = table_of(lines, outcome, margin, body_only)
                        which = "without the first lines of paragraphs" if body_only else "all lines"
                        print(
                            f"-- {outcome}, {margin} left out at each end, {which}: {len(table.y)} words, share {100 * table.y.mean():.1f} %"
                        )
                        report_fixed_place(table, rng)


def report_fixed_place(table: Table, rng: random.Random) -> None:
    print("   the place alone: {:+.2f} per word (z {:+.1f})".format(*slope(table, table.y, ("place",), "place")))
    counts = numpy.column_stack([table.pick("gallows"), table.pick("place") - table.pick("gallows")])
    slopes, errors = fit(table.y, counts, table.lines)
    print(
        f"   two counts, as in the fact: per earlier word with a gallows {100 * slopes[0]:+.2f} (z {slopes[0] / errors[0]:+.1f}), per other earlier word {100 * slopes[1]:+.2f} (z {slopes[1] / errors[1]:+.1f})"
    )

    places = table.classes("place")
    print("   at a fixed place, one earlier word with a gallows in place of another word:")
    for name, held in (
        ("the place as a straight line", table.pick("place")),
        ("the place as classes", places),
        ("the place from both ends as classes", numpy.column_stack([places, table.classes("from_end")])),
    ):
        slopes, errors = fit(table.y, numpy.column_stack([table.pick("gallows"), held]), table.lines)
        print(f"      {name}: {100 * slopes[0]:+.2f} (z {slopes[0] / errors[0]:+.1f})")

    with_classes = numpy.column_stack([table.pick("gallows"), places])
    real = 100 * fit(table.y, with_classes, table.lines)[0][0]
    made = numpy.array([100 * fit(dealt_at_place(table, rng), with_classes, table.lines)[0][0] for _ in range(DEALS)])
    extreme = int((made >= real).sum() if real > made.mean() else (made <= real).sum())
    print(
        f"      outcomes dealt among the same place of the page ({DEALS}x): {made.mean():+.2f} +- {made.std():.2f}, z {(real - made.mean()) / made.std():+.1f}, {extreme} of {DEALS} as extreme"
    )

    slopes, errors = fit(table.y, numpy.column_stack([table.pick("before", "far"), places]), table.lines)
    print(
        f"   the word just before taken apart: it has a gallows {100 * slopes[0]:+.2f} (z {slopes[0] / errors[0]:+.1f}); per word with a gallows two or more back {100 * slopes[1]:+.2f} (z {slopes[1] / errors[1]:+.1f})"
    )

    by_distance = numpy.column_stack([table.pick("before", "back2", "back3", "back4", "beyond"), places])
    slopes, errors = fit(table.y, by_distance, table.lines)
    print(
        "   a word with a gallows 1, 2, 3, 4 back and each one beyond: "
        + ", ".join(f"{100 * slopes[at]:+.2f} (z {slopes[at] / errors[at]:+.1f})" for at in range(5))
    )


def shuffled(rng: random.Random) -> None:
    """
    The slopes against the same lines with their inner words shuffled.

    The shuffle keeps what the words of a line are and loses their order. It carries every tie that only comes
    from taking the line mean off: the lengths of the words of one line add up to its length, so many signs
    before a word go with a short word, and words with ee are long.
    """
    models = {
        "the place alone, per word": (("place",), "place"),
        "the signs written before alone, per 5 signs": (("signs",), "signs"),
        "place and signs together, per word": (("place", "signs"), "place"),
        "place and signs together, per 5 signs": (("place", "signs"), "signs"),
        "at a fixed place, per earlier word with a gallows": (("place", "gallows"), "gallows"),
        "per earlier word with a gallows, place and signs held": (("place", "signs", "gallows"), "gallows"),
        "at a fixed place, a gallows in the word just before": (("place", "before"), "before"),
        "a gallows in the word just before, place and signs held": (("place", "signs", "before"), "before"),
    }
    for reading in READINGS:
        for language in LANGUAGES:
            lines = lines_of(reading, language)
            texts = [[shuffled_inside(line, rng) for line in lines] for _ in range(SHUFFLES)]
            print(f"\n==== {reading} {language}: {len(lines)} lines; inner words shuffled inside the line {SHUFFLES}x")
            for outcome in ("t", "ee"):
                real_table = table_of(lines, outcome)
                tables = [table_of(text, outcome) for text in texts]
                print(f"-- {outcome}: points of share")
                for name, (columns, wanted) in models.items():
                    real = slope(real_table, real_table.y, columns, wanted)[0]
                    made = numpy.array([slope(table, table.y, columns, wanted)[0] for table in tables])
                    extreme = int((made >= real).sum() if real > made.mean() else (made <= real).sum())
                    print(
                        f"   {name}: {real:+.2f}; shuffled {made.mean():+.2f} +- {made.std():.2f}, z {(real - made.mean()) / made.std():+.1f}, {extreme} of {SHUFFLES} as extreme"
                    )


def plants(rng: random.Random) -> None:
    """
    Power of the test: k or t drawn by three rules on the real lines of B, then measured like the text.

    Each rule is fitted to the text first, so the planted slopes have the size of the real ones. The chance of t
    is the share of t on the page plus the fitted slopes times the distance from the line mean.
    """
    rules = {
        "the place only": ("place",),
        "the count of earlier gallows words only": ("gallows",),
        "the place and a gallows just before": ("place", "before"),
    }
    measures = {
        "per gallows word at a fixed place": (("place", "gallows"), "gallows"),
        "a gallows just before": (("place", "before", "far"), "before"),
        "per gallows word two or more back": (("place", "before", "far"), "far"),
    }
    dice = numpy.random.default_rng(rng.randrange(2**32))
    for reading in READINGS:
        table = table_of(lines_of(reading, "B"), "t")
        real = [slope(table, table.y, columns, wanted)[0] for columns, wanted in measures.values()]
        print(f"{reading} B, {len(table.y)} words with k or t; " + "; ".join(measures))
        print("   the text: " + ", ".join(f"{value:+.2f}" for value in real))
        for name, columns in rules.items():
            chance = chance_of_t(table, columns)
            made = []
            for _ in range(PLANTS):
                drawn = (dice.random(len(chance)) < chance).astype(float)
                made.append([slope(table, drawn, picked, wanted)[0] for picked, wanted in measures.values()])

            made = numpy.array(made)
            print(
                f"   planted by {name} ({PLANTS}x): "
                + ", ".join(
                    f"{made[:, at].mean():+.2f} +- {made[:, at].std():.2f} (text at z {(real[at] - made[:, at].mean()) / made[:, at].std():+.1f})"
                    for at in range(len(measures))
                )
            )


def chance_of_t(table: Table, columns: tuple[str, ...]) -> numpy.ndarray:
    picked = table.pick(*columns)
    slopes = fit(table.y, picked, table.lines)[0]
    on_page = numpy.bincount(table.pages, weights=table.y) / numpy.maximum(numpy.bincount(table.pages), 1)
    return numpy.clip(on_page[table.pages] + off_line_mean(picked, table.lines) @ slopes, 0.02, 0.98)


def slope(table: Table, outcome: numpy.ndarray, columns: tuple[str, ...], wanted: str) -> tuple[float, float]:
    """
    One slope in points of share and its z, with the other named columns held.
    """
    slopes, errors = fit(outcome, table.pick(*columns), table.lines)
    at = columns.index(wanted)
    return 100 * slopes[at], slopes[at] / errors[at]


def fit(outcome: numpy.ndarray, held: numpy.ndarray, lines: numpy.ndarray) -> tuple[numpy.ndarray, numpy.ndarray]:
    """
    Least squares with the mean of every line taken off; the errors are clustered by line.
    """
    outcome = off_line_mean(outcome, lines)
    held = off_line_mean(held, lines)
    bread = numpy.linalg.pinv(held.T @ held)
    slopes = bread @ held.T @ outcome

    _, line_of = numpy.unique(lines, return_inverse=True)
    by_line = numpy.zeros((line_of.max() + 1, held.shape[1]))
    numpy.add.at(by_line, line_of, held * (outcome - held @ slopes)[:, None])
    spread = bread @ (by_line.T @ by_line) @ bread
    return slopes, numpy.sqrt(numpy.maximum(numpy.diag(spread), 1e-30))


def off_line_mean(values: numpy.ndarray, lines: numpy.ndarray) -> numpy.ndarray:
    _, line_of, sizes = numpy.unique(lines, return_inverse=True, return_counts=True)
    if values.ndim == 1:
        return values - (numpy.bincount(line_of, weights=values) / sizes)[line_of]

    sums = numpy.zeros((len(sizes), values.shape[1]))
    numpy.add.at(sums, line_of, values)
    return values - (sums / sizes[:, None])[line_of]


def dealt_at_place(table: Table, rng: random.Random) -> numpy.ndarray:
    groups: dict[tuple[int, float], list[int]] = defaultdict(list)
    for at, (page, place) in enumerate(zip(table.pages, table.rows[:, 0])):
        groups[int(page), min(place, 9.0)].append(at)

    made = table.y.copy()
    for members in groups.values():
        values = [table.y[at] for at in members]
        rng.shuffle(values)
        made[members] = values

    return made


def shuffled_inside(line: Line, rng: random.Random) -> Line:
    inner = line.words[1:-1]
    rng.shuffle(inner)
    return Line(page=line.page, opens_paragraph=line.opens_paragraph, words=[line.words[0], *inner, line.words[-1]])


def shares_by_key(pairs: list[tuple[int, bool]]) -> str:
    seen: dict[int, list[int]] = defaultdict(lambda: [0, 0])
    for key, hit in pairs:
        seen[key][0] += 1
        seen[key][1] += hit

    return "  ".join(f"{key}: {100 * hits / count:.1f} ({count})" for key, (count, hits) in sorted(seen.items()))


def table_of(lines: list[Line], outcome: str, margin: int = 1, body_only: bool = False) -> Table:
    """
    One row per counted word: the outcome and what stands before the word in its line.

    Lines that hold a single counted word are dropped: nothing is left of it once the line mean is off.
    """
    values, rows, numbers, pages = [], [], [], []
    for number, line in enumerate(lines):
        if body_only and line.opens_paragraph:
            continue

        has = [word.kind != "" for word in line.words]
        gallows = 0
        signs = 0
        for place, word in enumerate(line.words):
            inside = margin <= place < len(line.words) - margin
            if inside and has[place] and (outcome == "ee" or word.kind in ("k", "t")):
                back = [float(place > step and has[place - 1 - step]) for step in range(4)]
                values.append(float(word.kind == "t") if outcome == "t" else float(word.has_ee))
                rows.append(
                    (
                        place,
                        len(line.words) - 1 - place,
                        signs / 5.0,
                        gallows,
                        back[0],
                        gallows - back[0],
                        back[1],
                        back[2],
                        back[3],
                        gallows - sum(back),
                    )
                )
                numbers.append(number)
                pages.append(line.page)

            gallows += has[place]
            signs += word.signs

    numbers = numpy.array(numbers)
    _, line_of, sizes = numpy.unique(numbers, return_inverse=True, return_counts=True)
    keep = sizes[line_of] >= 2
    return Table(
        y=numpy.array(values)[keep],
        rows=numpy.array(rows, dtype=float)[keep],
        lines=numbers[keep],
        pages=numpy.array(pages)[keep],
    )


def lines_of(reading: str, language: str) -> list[Line]:
    lines = []
    for number, page in enumerate(sources.pages(reading, kind="P", language=language)):
        for paragraph in page.paragraphs:
            for at, line in enumerate(paragraph):
                words = [word.written for word in line if word.written.isalpha()]
                if len(words) >= 4:
                    lines.append(Line(page=number, opens_paragraph=at == 0, words=[word_of(word) for word in words]))

    return lines


def word_of(written: str) -> Word:
    found = GALLOWS.search(written)
    return Word(kind=found.group() if found else "", signs=len(UNIT.findall(written)), has_ee="ee" in written)


@dataclass
class Table:
    y: numpy.ndarray
    rows: numpy.ndarray
    lines: numpy.ndarray
    pages: numpy.ndarray

    def pick(self, *names: str) -> numpy.ndarray:
        return self.rows[:, [COLUMNS.index(name) for name in names]]

    def classes(self, name: str) -> numpy.ndarray:
        values = self.rows[:, COLUMNS.index(name)]
        kinds = numpy.unique(values)[1:]
        return (values[:, None] == kinds[None, :]).astype(float)


@dataclass
class Line:
    page: int
    opens_paragraph: bool
    words: list[Word]


@dataclass
class Word:
    kind: str
    signs: int
    has_ee: bool


COUNTS: dict[str, Callable[[random.Random], None]] = {
    "profile": profile,
    "fixed_place": fixed_place,
    "shuffled": shuffled,
    "plants": plants,
}

if __name__ == "__main__":
    main()
