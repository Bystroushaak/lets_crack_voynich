"""
Is the word in `-am` at the right margin a word of the text in another form, or a word added to the line?

Anchor (clean reading): f85r1.19 `okchy okchdy otchedy dam lam`, a paragraph end of five words set flush right
that closes with two words in `-am`; f85r1.3 `... otedy ... otedam`. `margin_form` found that the stems of the
margin words in `-am` are the stems of the `a` family and that the family is missing at the margin by as much as
`am` is added. The same counts leave room for the old reading of `-am` as a line filler: a word added after the
last word of the text. Then the word before it is the true margin word.

Machines: `MarginForm(form)` writes the last word of a line with `am` in place of `form`; `MarginFiller` appends
one word in `-am` that the reader drops. Both `write(*read(line)) == line` and `read(write(x)) == x`.

Count `before`: the share of `a` family endings (`aiin ain air ar al`) on the word before a closing `-am` word,
against the same share with the closing label dealt among the lines of the page.
Count `seam`: how well the first sign of the closing word follows from the ending of the word before (table learnt
on pairs inside the lines), against the closing words dealt among the closed lines of the page.
Count `room`: the family share among the last words of the other lines against the share inside the lines.

Plants, on the text with every last word dropped (so the margin holds inside words): `form` (family ending
rewritten to `am`), `filler anywhere`, `filler, margin avoids the family` (a family word at the margin gives its
place to another word of the line first), `filler after the family`.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-26_lab_form_or_filler/machine.py --reading zl
(`--reading it`; `--language A`)
"""

from __future__ import annotations

import re
import sys
import math
import random
import argparse
import itertools
import statistics
from pathlib import Path
from collections import Counter
from collections import defaultdict
from dataclasses import dataclass

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

CLOSING = "am"
FAMILY = ("aiin", "ain", "air", "ar", "al")
REWRITTEN = ("aiin", "ain", "air", "ar")
ENDINGS = (*FAMILY, CLOSING, "dy", "y", "ol", "or")
UNIT = re.compile(r"c[ktpf]h|ch|sh|.")
CLEAN = ("f85r1", "f66r")
ROUNDS = 500
PLANT_ROUNDS = 200
PLANTS = 8
SEEN = 0.01
ALPHA = 2.0
REST = "rest"
FORM_RATE = 0.6
FILLER_SHARE = 0.17
AVOIDS = (0.25, 0.4)
MIN_WORDS = 3
LONG = 7
PLACES = {"first": 0, "second": 1, "third": 2, "third from the end": -3, "before the last": -2, "last": -1}
WIDTHS = (0.0, 0.5, 0.75, 0.9, 1.05, 9.0)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--language", default="B", choices=("A", "B"))
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    args = parser.parse_args()

    show_anchors()
    rows = list(rows_of(args.language, args.reading))
    check_both_ways(rows)
    rng = random.Random(26)

    print(f"\n== Currier {args.language} {args.reading.upper()}: {len(rows)} lines")
    show(counts_of(rows, ROUNDS, rng))
    show_places(rows)
    show_reach(rows, rng)
    show_plants(rows, rng)


def show_anchors() -> None:
    for folio in CLEAN:
        for line in harness.load_clean(folio):
            words = [str(word) for word in line.words if str(word).isalpha()]
            if len(words) >= 3 and words[-1].endswith(CLOSING):
                print(f"{line.locus}: ... {' '.join(words[-3:])}")


def check_both_ways(rows: list[Row]) -> None:
    form = MarginForm("aiin")
    filler = MarginFiller()
    for row in rows:
        line = list(row.words)
        assert form.write(*form.read(line)) == line
        assert filler.write(*filler.read(line)) == line
        if line[-1].endswith(CLOSING):
            continue

        for added in (None, "dam"):
            assert filler.read(filler.write(line, added)) == (line, added)

        if line[-1].endswith(form.form):
            for flag in (False, True):
                assert form.read(form.write(line, flag)) == (line, flag)

    print(f"both ways: MarginForm and MarginFiller, {len(rows)}/{len(rows)} lines")


def show(counts: Counts) -> None:
    before = counts.before
    print(f"  {counts.closed} lines close with a word in -{CLOSING}")
    print(
        f"  before: family share on the word before the closing word {100 * before.seen:.1f} %,"
        f" label dealt in the page {100 * before.mean:.1f} +- {100 * before.spread:.1f} (z {before.z:+.1f},"
        f" {before.below} below and {before.above} above of {before.rounds})"
    )
    print(
        f"          for comparison: before a family word inside the lines {100 * counts.before_family:.1f} %,"
        f" last word of the other lines {100 * counts.margin_family:.1f} %"
    )
    seam = counts.seam
    print(
        f"  seam:   bits the word before gives about the first sign of the closing word {seam.seen:+.3f},"
        f" closing words dealt in the page {seam.mean:+.3f} +- {seam.spread:.3f} (z {seam.z:+.1f},"
        f" {seam.above} of {seam.rounds} reach it)"
    )
    print(
        f"          for comparison: last word of the other lines {counts.seam_margin:+.3f},"
        f" a word inside the lines {counts.seam_inside:+.3f}"
    )
    print(
        f"  room:   family share inside the lines {100 * counts.inside_family:.1f} %, last word of the other lines"
        f" {100 * counts.margin_family:.1f} % (missing {100 * (counts.inside_family - counts.margin_family):.1f} points)"
    )
    length = counts.length
    print(
        f"  words in the line: closed lines {length.seen:.2f}, label dealt in the page {length.mean:.2f}"
        f" +- {length.spread:.2f} (z {length.z:+.1f})"
    )


def show_places(rows: list[Row]) -> None:
    lines = [row.words for row in rows if not row.last and len(row.words) >= LONG]
    print(
        f"  the a family by place in the line ({len(lines)} lines of {LONG} or more words inside paragraphs), per cent:"
    )
    print(f"  {'place':20s} {'family':>7s} {'-am':>6s} {'both':>6s}")
    for name, place in PLACES.items():
        words = [line[place] for line in lines]
        family = 100 * statistics.mean(ending_of(word) in FAMILY for word in words)
        closing = 100 * statistics.mean(word.endswith(CLOSING) for word in words)
        print(f"  {name:20s} {family:7.1f} {closing:6.1f} {family + closing:6.1f}")


def show_reach(rows: list[Row], rng: random.Random) -> None:
    inside = [row for row in rows if not row.last and row.width is not None]
    closed = [row.words[-1].endswith(CLOSING) for row in inside]
    for name, values in (
        ("words in the line", [len(row.words) for row in inside]),
        ("width of the line", [row.width for row in inside]),
    ):
        dealt = dealt_label(inside, closed, values, ROUNDS, rng)
        print(
            f"  {name}, lines inside paragraphs: closed {dealt.seen:.2f}, label dealt in the page {dealt.mean:.2f}"
            f" +- {dealt.spread:.2f} (z {dealt.z:+.1f})"
        )

    ends = [row for row in rows if row.last and row.width is not None]
    print(f"  reach: last lines of paragraphs ({len(ends)}) by width against the other lines of the paragraph:")
    for low, high in itertools.pairwise(WIDTHS):
        lines = [row for row in ends if low <= row.width < high]
        taken = sum(row.words[-1].endswith(CLOSING) for row in lines)
        family = sum(ending_of(row.words[-1]) in FAMILY for row in lines)
        print(
            f"    width {low:.2f} to {high:.2f}: {len(lines):4d} lines, close in -{CLOSING} {taken:3d}"
            f" ({100 * taken / max(len(lines), 1):.1f} %), in the family {100 * family / max(len(lines), 1):.1f} %"
        )

    dealt = dealt_label(
        ends, [row.words[-1].endswith(CLOSING) for row in ends], [row.width for row in ends], ROUNDS, rng
    )
    print(
        f"    width of the closed ones {dealt.seen:.2f}, label dealt in the page {dealt.mean:.2f} +- {dealt.spread:.2f}"
        f" (z {dealt.z:+.1f}, {dealt.above} of {dealt.rounds} reach it)"
    )


def show_plants(rows: list[Row], rng: random.Random) -> None:
    base = [
        Row(row.page, row.words[:-1])
        for row in rows
        if len(row.words) > MIN_WORDS and not row.words[-2].endswith(CLOSING)
    ]
    fillers = [row.words[-1] for row in rows if row.words[-1].endswith(CLOSING)]
    kinds = {
        "form": lambda: plant_form(base, rng),
        "filler anywhere": lambda: plant_filler(base, fillers, 0.0, rng),
        "filler after the family": lambda: plant_filler_after(base, fillers, rng),
    }
    for share in AVOIDS:
        kinds[f"filler, margin avoids the family {share}"] = lambda share=share: plant_filler(base, fillers, share, rng)

    print(f"\n  plants on the text without its last words ({len(base)} lines), {PLANTS} texts each;")
    print(f"  seen = at most {SEEN:.0%} of {PLANT_ROUNDS} dealt texts on that side")
    print(
        f"  {'plant':38s} {'closed':>6s} {'before %':>9s} {'z':>6s} {'below':>6s} {'above':>6s}"
        f" {'seam':>7s} {'z':>6s} {'tied':>5s} {'room':>6s}"
    )
    for name, make in kinds.items():
        texts = [counts_of(make(), PLANT_ROUNDS, rng) for _ in range(PLANTS)]
        limit = SEEN * PLANT_ROUNDS
        print(
            f"  {name:38s} {statistics.mean(text.closed for text in texts):6.0f}"
            f" {100 * statistics.mean(text.before.seen for text in texts):9.1f}"
            f" {statistics.mean(text.before.z for text in texts):+6.1f}"
            f" {sum(text.before.below <= limit for text in texts):4d}/{PLANTS}"
            f" {sum(text.before.above <= limit for text in texts):4d}/{PLANTS}"
            f" {statistics.mean(text.seam.seen for text in texts):+7.3f}"
            f" {statistics.mean(text.seam.z for text in texts):+6.1f}"
            f" {sum(text.seam.above <= limit for text in texts):3d}/{PLANTS}"
            f" {100 * statistics.mean(text.inside_family - text.margin_family for text in texts):6.1f}"
        )


def plant_form(base: list[Row], rng: random.Random) -> list[Row]:
    out = []
    for row in base:
        line = list(row.words)
        form = ending_of(line[-1])
        if form in REWRITTEN and rng.random() < FORM_RATE:
            line = MarginForm(form).write(line, True)

        out.append(Row(row.page, tuple(line)))

    return out


def plant_filler(base: list[Row], fillers: list[str], avoids: float, rng: random.Random) -> list[Row]:
    machine = MarginFiller()
    out = []
    for row in base:
        line = list(row.words)
        others = [place for place in range(1, len(line) - 1) if ending_of(line[place]) not in FAMILY]
        if others and ending_of(line[-1]) in FAMILY and rng.random() < avoids:
            place = rng.choice(others)
            line[place], line[-1] = line[-1], line[place]

        added = rng.choice(fillers) if rng.random() < FILLER_SHARE else None
        out.append(Row(row.page, tuple(machine.write(line, added))))

    return out


def plant_filler_after(base: list[Row], fillers: list[str], rng: random.Random) -> list[Row]:
    machine = MarginFiller()
    out = []
    for row in base:
        chosen = ending_of(row.words[-1]) in REWRITTEN and rng.random() < FORM_RATE
        out.append(Row(row.page, tuple(machine.write(list(row.words), rng.choice(fillers) if chosen else None))))

    return out


def counts_of(rows: list[Row], rounds: int, rng: random.Random) -> Counts:
    closed = [row.words[-1].endswith(CLOSING) for row in rows]
    others = [row for row, flag in zip(rows, closed) if not flag]
    inside = [word for row in rows for word in row.words[1:-1]]
    before_family = [
        ending_of(row.words[place - 1]) in FAMILY
        for row in rows
        for place in range(2, len(row.words) - 1)
        if ending_of(row.words[place]) in FAMILY
    ]
    table = SeamTable(rows)

    return Counts(
        closed=sum(closed),
        before=dealt_label(rows, closed, [ending_of(row.words[-2]) in FAMILY for row in rows], rounds, rng),
        length=dealt_label(rows, closed, [len(row.words) for row in rows], rounds, rng),
        seam=dealt_closing(rows, closed, table, rounds, rng),
        before_family=statistics.mean(before_family),
        margin_family=statistics.mean(ending_of(row.words[-1]) in FAMILY for row in others),
        inside_family=statistics.mean(ending_of(word) in FAMILY for word in inside),
        seam_margin=statistics.mean(table.gain(row.words[-2], row.words[-1]) for row in others),
        seam_inside=statistics.mean(
            table.gain(row.words[place], row.words[place + 1]) for row in rows for place in range(1, len(row.words) - 2)
        ),
    )


def dealt_label(rows: list[Row], closed: list[bool], values: list[float], rounds: int, rng: random.Random) -> Dealt:
    pages = defaultdict(list)
    for index, row in enumerate(rows):
        pages[row.page].append(index)

    taken = {page: sum(closed[index] for index in indices) for page, indices in pages.items()}
    total = sum(taken.values())
    seen = sum(value for value, flag in zip(values, closed) if flag) / total
    dealt = [
        sum(values[index] for page, indices in pages.items() for index in rng.sample(indices, taken[page])) / total
        for _ in range(rounds)
    ]

    return Dealt.of(seen, dealt)


def dealt_closing(rows: list[Row], closed: list[bool], table: SeamTable, rounds: int, rng: random.Random) -> Dealt:
    lines = [row for row, flag in zip(rows, closed) if flag]
    per_page = Counter(row.page for row in lines)
    groups = defaultdict(list)
    for index, row in enumerate(lines):
        groups[row.page if per_page[row.page] > 1 else REST].append(index)

    def mean_gain(words: list[str]) -> float:
        return statistics.mean(table.gain(row.words[-2], word) for row, word in zip(lines, words))

    seen = mean_gain([row.words[-1] for row in lines])
    dealt = []
    for _ in range(rounds):
        words = [row.words[-1] for row in lines]
        for indices in groups.values():
            mixed = rng.sample(indices, len(indices))
            for target, source in zip(indices, mixed):
                words[target] = lines[source].words[-1]

        dealt.append(mean_gain(words))

    return Dealt.of(seen, dealt)


def rows_of(language: str, reading: str):
    if language == "B":
        for folio, paragraphs in sorted(harness.load_b(reading, min_words=1).items()):
            for paragraph in paragraphs:
                yield from rows_in(folio, [tuple(line.words) for line in paragraph])

        return

    harness.attach_voynich_box()
    from box import sources

    for number, page in enumerate(sources.pages(reading=reading, kind="P")):
        if page.language != language:
            continue

        for paragraph in page.paragraphs:
            lines = [
                tuple(word.written for word in line if word.written and word.written.isalpha()) for line in paragraph
            ]
            yield from rows_in(f"page {number}", [line for line in lines if line])


def rows_in(page: str, lines: list[tuple[str, ...]]):
    sizes = [len(" ".join(line)) for line in lines]
    for place, line in enumerate(lines):
        if len(line) < MIN_WORDS:
            continue

        others = sizes[:place] + sizes[place + 1 :]
        width = sizes[place] / statistics.median(others) if others else None
        yield Row(page, line, place == len(lines) - 1, width)


def ending_of(word: str) -> str:
    for form in ENDINGS:
        if word.endswith(form):
            return form

    return word[-1]


def first_of(word: str) -> str:
    return UNIT.match(word).group()


class MarginForm:
    """
    The last word of a line that ends in `form` may be written with `am` in place of the form (one flag a line).
    """

    def __init__(self, form: str) -> None:
        self.form = form

    def write(self, words: list[str], closed: bool) -> list[str]:
        if not closed:
            return list(words)

        assert words[-1].endswith(self.form)
        return [*words[:-1], words[-1][: -len(self.form)] + CLOSING]

    def read(self, line: list[str]) -> tuple[list[str], bool]:
        if not line[-1].endswith(CLOSING):
            return list(line), False

        return [*line[:-1], line[-1][: -len(CLOSING)] + self.form], True


class MarginFiller:
    """
    A line may be closed with one added word in `-am`; the reader drops it.
    """

    def write(self, words: list[str], added: str | None) -> list[str]:
        if added is None:
            return list(words)

        assert added.endswith(CLOSING)
        return [*words, added]

    def read(self, line: list[str]) -> tuple[list[str], str | None]:
        if not line[-1].endswith(CLOSING):
            return list(line), None

        return list(line[:-1]), line[-1]


class SeamTable:
    """
    How the first sign of a word follows from the ending of the word before, learnt on pairs inside the lines.
    """

    def __init__(self, rows: list[Row]) -> None:
        self.pairs = Counter()
        self.ends = Counter()
        self.firsts = Counter()
        for row in rows:
            for place in range(1, len(row.words) - 2):
                end = ending_of(row.words[place])
                first = first_of(row.words[place + 1])
                self.pairs[end, first] += 1
                self.ends[end] += 1
                self.firsts[first] += 1

        self.total = sum(self.firsts.values())

    def gain(self, before: str, word: str) -> float:
        first = first_of(word)
        if not self.firsts[first]:
            return 0.0

        end = ending_of(before)
        plain = self.firsts[first] / self.total
        told = (self.pairs[end, first] + ALPHA * plain) / (self.ends[end] + ALPHA)
        return math.log2(told / plain)


@dataclass(frozen=True)
class Row:
    page: str
    words: tuple[str, ...]
    last: bool = False
    width: float | None = None


@dataclass(frozen=True)
class Dealt:
    """
    A count on the text against the same count on dealt texts.
    """

    seen: float
    mean: float
    spread: float
    below: int
    above: int
    rounds: int

    @classmethod
    def of(cls, seen: float, dealt: list[float]) -> Dealt:
        return cls(
            seen=seen,
            mean=statistics.mean(dealt),
            spread=statistics.pstdev(dealt),
            below=sum(value <= seen for value in dealt),
            above=sum(value >= seen for value in dealt),
            rounds=len(dealt),
        )

    @property
    def z(self) -> float:
        return (self.seen - self.mean) / self.spread if self.spread else 0.0


@dataclass(frozen=True)
class Counts:
    closed: int
    before: Dealt
    length: Dealt
    seam: Dealt
    before_family: float
    margin_family: float
    inside_family: float
    seam_margin: float
    seam_inside: float


if __name__ == "__main__":
    main()
