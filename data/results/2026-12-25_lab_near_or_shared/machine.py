"""
When the body of a word comes back with its front: did the hand write the word before last again, do the words
of one paragraph share their fronts, or does the line?

Anchor (clean readings): f66r.70 `keody chdy keody` (the body over one word, the same front), f85r1.3 `otedy ...
qotedy ... otedy` and f85r1.24 `qokar chedy okar` (the body over one word, the front changed), f85r1.2 and 3
`otedy` four times in two lines (the same word far apart).

`front_on_return` found that over one word the body carries its earlier front more often than the seam and the
page give (post hoc). M99 answered that the paragraph, not the page, sets the level of the fronts ("weather").
A paragraph does not know how far apart two words stand and a line break does not stop a habit of the last few
words, so the hands part on distance and on the break:

- `ByEarlier(cut, 2)`: the front is written out or taken from the same body two words back in the line (the
  word before last written again whole);
- `AsLastTime(cut)`: the front is written out or taken from the last word with the same body in the same
  stretch, however far back (the shared front; the stretch is the line or the paragraph).

Both are codecs, `write(read(x)) == x` on every line and paragraph used here.

Count: pairs of words with the same body (cut before the first gallows or bench) in one paragraph, neither the
first word of its line, first lines of paragraphs left out. Classes: beside, over one, over two, four or five
apart, six or more apart (all in one line), another line; pooled: far in the line (four or more), in the line
two or more apart, over the line break at most 8 words apart. One class of pairs with different bodies: both
words hold a gallows or bench, same line, two or more apart. For every class the pairs with the same front
against `dealt` (fronts dealt among the words with the same body after the same last sign of the word before on
the same page), given as pairs above the deal per 100 pairs. Other cells are axes (`--cells`): `bench` adds
whether the word before holds `ch` or `sh`, `edge` adds the place in the line (second word, last word, inside),
`paragraph` takes the paragraph instead of the page (the null of M99).

Four gaps, each the difference of two classes with its spread from the same deals:
- again:  over one minus far in the line (is the word before last more than the rest of the line);
- line:   in the line minus another line (the line against the paragraph);
- break:  in the line minus over the line break (the line against the running text);
- beside: in the line two or more apart minus beside;
- body:   in the line, same body minus other body (does the line hold a front for a body or a level for all).

Plants on a dealt text, each judged by its own deal: plain; `paragraph` / `line` (the stretch has one front for
a body and every word with that body takes it with a share); `window` (a word takes with a share the front of
an earlier word with the same body within 8 words of running text, line breaks ignored); `level of the line`
(the line has one front for all its words, taken with a share by every word whose body takes that front
somewhere); `again` (the front of the same body two words back with a share); `line` with `again`.
Control: texts written word by word from the words that follow the same word in the book (one visible step).
The pages dealt alternately into two halves and the sections of the book are judged apart.

Run from the repository root, one reading and one kind of cells at a time:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_near_or_shared/machine.py --reading zl --cells seam
(`--reading it`; `--cells bench`, `edge`, `paragraph`)
"""

from __future__ import annotations

import re
import sys
import random
import argparse
from pathlib import Path
from itertools import groupby
from itertools import pairwise
from itertools import combinations
from dataclasses import replace
from dataclasses import dataclass

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

HIGH = re.compile(r"c[ktpf]h|ch|sh|[ktpf]")
BESIDE = "beside"
NEAR = "over one"
MIDDLE = "four or five apart"
EDGE = "six or more apart"
FAR = "far in the line"
INSIDE = "in the line, 2 or more"
BREAK = "over the break, to 8"
BELOW = "another line"
OTHER = "other body, in line"
IN_LINE = {1: BESIDE, 2: NEAR, 3: "over two"}
CLASSES = (BESIDE, NEAR, "over two", MIDDLE, EDGE, FAR, INSIDE, BREAK, BELOW, OTHER)
GAPS = {
    "again": (NEAR, FAR),
    "line": (INSIDE, BELOW),
    "break": (INSIDE, BREAK),
    "beside": (INSIDE, BESIDE),
    "body": (INSIDE, OTHER),
}
SHOWN = (BESIDE, NEAR, FAR, BREAK, BELOW, OTHER)
WINDOW = 8
DEALS = 200
CHAINS = 12
PLANTS = 8
SHARED = (0.3, 0.5)
COPIED = (0.15, 0.25)
LEVELS = (0.15, 0.3)
TAIL = 2
MIN_LINES = 100
SAME = "="
CLEAN = ("f85r1", "f66r")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--language", default="B", choices=("A", "B"))
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--cells", default="seam", choices=tuple(CELLS))
    args = parser.parse_args()

    show_anchors()
    rows = body_rows(args.language, args.reading)
    check_both_ways(rows)
    report(rows, CELLS[args.cells], f"Currier {args.language} {args.reading.upper()}, cells {args.cells}")


def show_anchors() -> None:
    for folio in CLEAN:
        for line in harness.load_clean(folio):
            parts = [before_high(str(word)) for word in line.words]
            marks = [
                f"{''.join(parts[place])} {'same' if parts[place][0] == parts[place - 2][0] else 'changed'}"
                for place in range(3, len(parts))
                if parts[place][1] == parts[place - 2][1]
            ]
            if marks:
                print(f"{line.locus:10s} " + " ".join("|".join(part) for part in parts) + "   <- " + ", ".join(marks))


def check_both_ways(rows: list[Row]) -> None:
    earlier = ByEarlier(before_high, 2)
    last_time = AsLastTime(before_high)
    marks = {"again": 0, "line": 0, "paragraph": 0}
    paragraphs = 0
    for _, group in groupby(rows, key=lambda row: row.paragraph):
        paragraphs += 1
        words = [word for row in group for word in row.words]
        message = last_time.read(words)
        assert last_time.write(message) == words
        marks["paragraph"] += sum(front == SAME for front, _ in message)

    for row in rows:
        for name, machine in (("again", earlier), ("line", last_time)):
            message = machine.read(row.words)
            assert machine.write(message) == row.words
            marks[name] += sum(front == SAME for front, _ in message)

    print(
        f"\nboth ways: ByEarlier {len(rows)}/{len(rows)} lines ({marks['again']} marks), AsLastTime {len(rows)}/{len(rows)}"
        f" lines ({marks['line']} marks) and {paragraphs}/{paragraphs} paragraphs ({marks['paragraph']} marks)"
    )


def report(rows: list[Row], cell, label: str) -> None:
    rng = random.Random(23)
    draws = numpy.random.default_rng(23)
    layout = layout_of(rows, cell)
    found = judged(layout, draws)

    print(f"\n== {label}: {len(rows)} lines, {len(layout.words)} words with a word before them")
    print("  class                   pairs  same front   dealt         z   as high  above per 100 pairs")
    for name in CLASSES:
        verdict = found.verdicts[name]
        print(
            f"  {name:22s} {verdict.pairs:6d}  {verdict.same:10d}  {verdict.mean:7.1f} +- {verdict.spread:4.1f}"
            f"  {verdict.z:+5.1f}  {verdict.high:4d}/{DEALS}  {100 * verdict.above:+6.2f}"
        )

    for name, (upper, lower) in GAPS.items():
        print(f"  gap {name:6s} ({upper} minus {lower}): {found.gaps[name].shown()}")

    show_halves(rows, cell, draws)
    show_sections(rows, cell, draws)
    show_chains(rows, cell, found, rng, draws)
    show_plants(layout, rng, draws)


def show_halves(rows: list[Row], cell, draws: numpy.random.Generator) -> None:
    """
    The pages in book order dealt alternately into two halves, each judged alone.
    """
    pages = sorted({row.page for row in rows})
    for name, half in (("odd", set(pages[0::2])), ("even", set(pages[1::2]))):
        found = judged(layout_of([row for row in rows if row.page in half], cell), draws)
        shown = ", ".join(f"{gap} z {found.gaps[gap].z:+.1f} ({found.gaps[gap].high}/{DEALS})" for gap in GAPS)
        print(f"  {name:4s} pages, gaps: {shown}")


def show_sections(rows: list[Row], cell, draws: numpy.random.Generator) -> None:
    for section in sorted({row.section for row in rows}):
        some = [row for row in rows if row.section == section]
        if len(some) < MIN_LINES:
            continue

        found = judged(layout_of(some, cell), draws)
        classes = ", ".join(
            f"{name} {100 * found.verdicts[name].above:+.2f} (z {found.verdicts[name].z:+.1f})"
            for name in (INSIDE, BREAK, BELOW, OTHER)
        )
        gaps = ", ".join(f"{gap} z {found.gaps[gap].z:+.1f}" for gap in ("line", "break", "body"))
        print(
            f"  section {section or '-'}: {len(some)} lines, {found.verdicts[INSIDE].pairs} pairs in the line;"
            f" {classes}; gaps {gaps}"
        )


def show_chains(rows: list[Row], cell, found: Judged, rng: random.Random, draws: numpy.random.Generator) -> None:
    chains = [judged(layout_of(chain_of(rows, rng), cell), draws) for _ in range(CHAINS)]
    shown = []
    for name in GAPS:
        beside = numpy.array([chain.gaps[name].z for chain in chains])
        shown.append(
            f"{name} z {beside.mean():+.2f} +- {beside.std():.2f}"
            f" ({int((beside >= found.gaps[name].z).sum())}/{CHAINS} as high as the text)"
        )

    print("  chain, gaps: " + ", ".join(shown))


def show_plants(layout: Layout, rng: random.Random, draws: numpy.random.Generator) -> None:
    bases = [replace(layout, fronts=dealt_fronts(layout, 1, draws)[0]) for _ in range(PLANTS)]
    hands = [("plain dealt text", lambda base: base)]
    for scope in ("paragraph", "line"):
        for share in SHARED:
            hands.append((f"{scope} {share}", lambda base, scope=scope, share=share: shared(base, scope, share, rng)))
    for share in SHARED:
        hands.append((f"window {share}", lambda base, share=share: windowed(base, share, rng)))
    for share in LEVELS:
        hands.append((f"level of the line {share}", lambda base, share=share: levelled(base, share, rng)))
    for share in COPIED:
        hands.append((f"again {share}", lambda base, share=share: copied(base, share, rng)))
    hands.append(
        (
            f"line {SHARED[0]} with again {COPIED[1]}",
            lambda base: copied(shared(base, "line", SHARED[0], rng), COPIED[1], rng),
        )
    )

    print(f"  plants, {PLANTS} texts each (above per 100 pairs; seen = at most {TAIL} of {DEALS} deals as high):")
    print(
        f"  {'hand':26s} {'beside':>7s} {'over 1':>7s} {'far':>7s} {'break':>7s} {'below':>7s} {'other':>7s}"
        f"   seen: over 1  " + "  ".join(f"{name:>6s}" for name in GAPS)
    )
    for name, hand in hands:
        texts = [judged(hand(base), draws) for base in bases]
        above = [numpy.mean([100 * text.verdicts[kind].above for text in texts]) for kind in SHOWN]
        plain = sum(text.verdicts[NEAR].high <= TAIL for text in texts)
        seen = [sum(text.gaps[gap].high <= TAIL for text in texts) for gap in GAPS]
        print(
            f"  {name:26s} "
            + " ".join(f"{value:+7.2f}" for value in above)
            + f"         {plain}/{PLANTS}     "
            + "     ".join(f"{count}/{PLANTS}" for count in seen)
        )


def judged(layout: Layout, draws: numpy.random.Generator) -> Judged:
    dealt = dealt_fronts(layout, DEALS, draws)
    counts, verdicts = {}, {}
    for name, (earlier, later) in layout.pairs.items():
        got = (dealt[:, earlier] == dealt[:, later]).sum(axis=1)
        same = int((layout.fronts[earlier] == layout.fronts[later]).sum())
        counts[name] = got
        verdicts[name] = Verdict(
            pairs=len(earlier),
            same=same,
            mean=float(got.mean()),
            spread=float(got.std()),
            high=int((got >= same).sum()),
        )

    gaps = {}
    for name, (upper, lower) in GAPS.items():
        top, bottom = verdicts[upper], verdicts[lower]
        dealt_gap = (counts[upper] - top.mean) / top.pairs - (counts[lower] - bottom.mean) / bottom.pairs
        gap = top.above - bottom.above
        gaps[name] = Gap(value=gap, spread=float(dealt_gap.std()), high=int((dealt_gap >= gap).sum()))

    return Judged(verdicts=verdicts, gaps=gaps)


def dealt_fronts(layout: Layout, count: int, draws: numpy.random.Generator) -> numpy.ndarray:
    """
    Fronts dealt inside their cells: `count` texts at once, every body stays where it is.
    """
    order = numpy.argsort(layout.cells, kind="stable")
    inside = numpy.argsort(layout.cells[order][None, :] + draws.random((count, len(order))), axis=1)
    out = numpy.empty((count, len(order)), dtype=layout.fronts.dtype)
    out[:, order] = layout.fronts[order][inside]

    return out


def shared(layout: Layout, scope: str, share: float, rng: random.Random) -> Layout:
    """
    A text where the paragraph or the line has one front for a body (the front of one of its words with that body)
    and every word with that body takes it with the given share, at any distance.
    """
    fronts = layout.fronts.copy()
    for members in layout.groups[scope]:
        favourite = layout.fronts[rng.choice(members)]
        for member in members:
            if rng.random() < share:
                fronts[member] = favourite

    return replace(layout, fronts=fronts)


def levelled(layout: Layout, share: float, rng: random.Random) -> Layout:
    """
    A text where the line has one front for all its words (the front of one of them) and every word whose body
    takes that front somewhere in the text takes it with the given share, whatever its body.
    """
    fronts = layout.fronts.copy()
    for members in layout.groups["high"]:
        favourite = layout.fronts[rng.choice(members)]
        for member in members:
            if favourite in layout.options[layout.bodies[member]] and rng.random() < share:
                fronts[member] = favourite

    return replace(layout, fronts=fronts)


def windowed(layout: Layout, share: float, rng: random.Random) -> Layout:
    """
    A text where a word takes, with the given share, the front of an earlier word with the same body at most
    `WINDOW` words back in the running text of the paragraph, whether or not a line break lies between.
    """
    fronts = layout.fronts.copy()
    for members in layout.groups["paragraph"]:
        for place, member in enumerate(members):
            recent = [other for other in members[:place] if layout.running[member] - layout.running[other] <= WINDOW]
            if recent and rng.random() < share:
                fronts[member] = fronts[rng.choice(recent)]

    return replace(layout, fronts=fronts)


def copied(layout: Layout, share: float, rng: random.Random) -> Layout:
    """
    A hand that, where the body stood two words back, writes that word again whole with the given share.
    """
    fronts = layout.fronts.copy()
    earlier, later = layout.pairs[NEAR]
    for first, second in sorted(zip(earlier.tolist(), later.tolist()), key=lambda pair: pair[1]):
        if rng.random() < share:
            fronts[second] = fronts[first]

    return replace(layout, fronts=fronts)


def layout_of(rows: list[Row], cell) -> Layout:
    """
    The words that have a word before them in the line, as arrays, and the pairs of equal bodies by distance.
    """
    names: dict[str, int] = {}
    cell_ids: dict[tuple, int] = {}
    fronts, cells, words, lines, places, running, bodies = [], [], [], [], [], [], []
    with_high: dict[int, list[int]] = {}
    in_paragraph: dict[tuple, list[int]] = {}
    written = 0
    paragraph = None
    for number, row in enumerate(rows):
        if row.paragraph != paragraph:
            written = 0
            paragraph = row.paragraph

        for place in range(1, len(row.words)):
            front, body = before_high(row.words[place])
            in_paragraph.setdefault((row.paragraph, body), []).append(len(fronts))
            if HIGH.search(body):
                with_high.setdefault(number, []).append(len(fronts))

            bodies.append(body)
            fronts.append(names.setdefault(front, len(names)))
            cells.append(cell_ids.setdefault((body, *cell(row, place)), len(cell_ids)))
            words.append(row.words[place])
            lines.append(number)
            places.append(place)
            running.append(written + place)

        written += len(row.words)

    pairs = {name: ([], []) for name in CLASSES}
    groups = {"paragraph": [], "line": [], "high": [members for members in with_high.values() if len(members) > 1]}
    for members in groups["high"]:
        for first, second in combinations(members, 2):
            if bodies[first] != bodies[second] and places[second] - places[first] > 1:
                pairs[OTHER][0].append(first)
                pairs[OTHER][1].append(second)

    options: dict[str, set[int]] = {}
    for front, body in zip(fronts, bodies):
        options.setdefault(body, set()).add(front)

    for members in in_paragraph.values():
        if len(members) < 2:
            continue

        groups["paragraph"].append(members)
        for _, same_line in groupby(members, key=lambda member: lines[member]):
            tokens = list(same_line)
            if len(tokens) > 1:
                groups["line"].append(tokens)

        for first, second in combinations(members, 2):
            if lines[first] == lines[second]:
                found = classes_in_line(places[second] - places[first])
            else:
                found = (BELOW, BREAK) if running[second] - running[first] <= WINDOW else (BELOW,)

            for name in found:
                pairs[name][0].append(first)
                pairs[name][1].append(second)

    return Layout(
        fronts=numpy.array(fronts),
        cells=numpy.array(cells),
        pairs={
            name: (numpy.array(first, dtype=int), numpy.array(second, dtype=int))
            for name, (first, second) in pairs.items()
        },
        groups=groups,
        running=running,
        bodies=bodies,
        options=options,
        words=words,
    )


def classes_in_line(apart: int) -> tuple[str, ...]:
    if apart == 1:
        return (BESIDE,)

    if apart in IN_LINE:
        return IN_LINE[apart], INSIDE

    return MIDDLE if apart <= 5 else EDGE, FAR, INSIDE


def seam_cell(row: Row, place: int) -> tuple:
    return row.words[place - 1][-1], row.page


def bench_cell(row: Row, place: int) -> tuple:
    before = row.words[place - 1]
    return before[-1], "ch" in before or "sh" in before, row.page


def edge_cell(row: Row, place: int) -> tuple:
    where = "second" if place == 1 else "last" if place == len(row.words) - 1 else "inside"
    return row.words[place - 1][-1], row.page, where


def paragraph_cell(row: Row, place: int) -> tuple:
    return row.words[place - 1][-1], row.paragraph


CELLS = {"seam": seam_cell, "bench": bench_cell, "edge": edge_cell, "paragraph": paragraph_cell}


def chain_of(rows: list[Row], rng: random.Random) -> list[Row]:
    """
    The same pages, paragraphs and line lengths, every next word drawn from the words that follow the same word.
    """
    firsts = [row.words[0] for row in rows]
    everything = [word for row in rows for word in row.words]
    after: dict[str, list[str]] = {}
    for row in rows:
        for left, right in pairwise(row.words):
            after.setdefault(left, []).append(right)

    out = []
    for row in rows:
        word = rng.choice(firsts)
        written = [word]
        for _ in range(len(row.words) - 1):
            word = rng.choice(after.get(word) or everything)
            written.append(word)

        out.append(replace(row, words=written))

    return out


def body_rows(language: str, reading: str) -> list[Row]:
    """
    Lines of paragraphs without the first line of each; language B from the lab data, language A from the main repo.
    """
    out = []
    number = 0
    if language == "B":
        for folio, paragraphs in sorted(harness.load_b(reading, min_words=3).items()):
            for paragraph in paragraphs:
                number += 1
                out.extend(Row(folio, number, list(line.words), str(line.section)) for line in paragraph[1:])

        return out

    harness.attach_voynich_box()
    from box import sources

    for page in sources.pages(reading=reading, kind="P"):
        if page.language != language:
            continue

        for paragraph in page.paragraphs:
            number += 1
            lines = [[word.written for word in line if word.written and word.written.isalpha()] for line in paragraph]
            out.extend(Row(page.name, number, line, "") for line in [line for line in lines if len(line) >= 3][1:])

    return out


def before_high(word: str) -> tuple[str, str]:
    found = HIGH.search(word)
    if found is None:
        return "", word

    return word[: found.start()], word[found.start() :]


class ByEarlier:
    """
    The front of a word is either written out or taken from the same body `reach` words back in the line.
    """

    def __init__(self, cut, reach: int) -> None:
        self.cut = cut
        self.reach = reach

    def read(self, words: list[str]) -> list[tuple[str, str]]:
        parts = [self.cut(word) for word in words]
        out = []
        for place, (front, body) in enumerate(parts):
            back = place - self.reach
            if back >= 1 and parts[back] == (front, body):
                out.append((SAME, body))
            else:
                out.append((front, body))

        return out

    def write(self, message: list[tuple[str, str]]) -> list[str]:
        parts: list[tuple[str, str]] = []
        for front, body in message:
            if front == SAME:
                earlier, same_body = parts[len(parts) - self.reach]
                assert same_body == body
                front = earlier

            parts.append((front, body))

        return [front + body for front, body in parts]


class AsLastTime:
    """
    The front of a word is either written out or taken from the last word with the same body in the same stretch.
    """

    def __init__(self, cut) -> None:
        self.cut = cut

    def read(self, words: list[str]) -> list[tuple[str, str]]:
        last: dict[str, str] = {}
        out = []
        for word in words:
            front, body = self.cut(word)
            out.append((SAME if last.get(body) == front else front, body))
            last[body] = front

        return out

    def write(self, message: list[tuple[str, str]]) -> list[str]:
        last: dict[str, str] = {}
        words = []
        for front, body in message:
            if front == SAME:
                front = last[body]

            last[body] = front
            words.append(front + body)

        return words


@dataclass(frozen=True)
class Row:
    page: str
    paragraph: int
    words: list[str]
    section: str


@dataclass(frozen=True)
class Layout:
    fronts: numpy.ndarray
    cells: numpy.ndarray
    pairs: dict[str, tuple[numpy.ndarray, numpy.ndarray]]
    groups: dict[str, list[list[int]]]
    running: list[int]
    bodies: list[str]
    options: dict[str, set[int]]
    words: list[str]


@dataclass(frozen=True)
class Verdict:
    pairs: int
    same: int
    mean: float
    spread: float
    high: int

    @property
    def z(self) -> float:
        return (self.same - self.mean) / self.spread if self.spread else 0.0

    @property
    def above(self) -> float:
        return (self.same - self.mean) / self.pairs


@dataclass(frozen=True)
class Gap:
    value: float
    spread: float
    high: int

    @property
    def z(self) -> float:
        return self.value / self.spread if self.spread else 0.0

    def shown(self) -> str:
        return f"{100 * self.value:+.2f} per 100 pairs, z {self.z:+.1f}, {self.high}/{DEALS} deals as high"


@dataclass(frozen=True)
class Judged:
    verdicts: dict[str, Verdict]
    gaps: dict[str, Gap]


if __name__ == "__main__":
    main()
