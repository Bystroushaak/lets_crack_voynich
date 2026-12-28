"""
The line ties the front of a word to its body (`near_or_shared`). Is that a setting held for the line, or a
word copied from the same line?

Anchor (clean readings): f66r.51 `o|kal o|kedy qo|keedy qo|kal o|kedy` (in one line `kedy` keeps its front and
`kal` changes it), f85r1.3 `o|tedy ... qo|tedy qo|kchdy o|tedy`.

Two hands that both make the same body carry the same front inside a line:

- copy: the line has a front for a body only because the word was written there before; what `kal` took says
  nothing about `kedy` (`AsLastTime`, the codec of `near_or_shared`, per line);
- setting: the line is written at one of a few settings and a setting gives every body its front, so the
  fronts of two different bodies in one line are tied (`LineSetting(table)`: the line names its setting, a word
  is its body and either its front or the mark "the front of the setting").

Both are codecs, `write(read(x)) == x` on every line used here.

Count, body lines of paragraphs, words that have a word before them in the line, cut before the first gallows
or bench, fronts dealt among the words with the same body after the same last sign of the word before on the
same page (`dealt`):
- same body, same line, two or more apart: pairs with the same front above the deal per 100 pairs;
- same body, another line of the paragraph: the same;
- other body, same line, two or more apart: the same (the level of the line);
- tie: for every two bodies that meet in at least `MEET` such pairs, the table front of one by front of the
  other (fronts as the three most frequent and the rest; `--kinds 6` five and the rest), G = 2 * sum O ln(O / E); the sum over the pairs of
  bodies against the same sum in the deals. It sees any tie of the two fronts, not only the same front.

Plants on a dealt text, each judged by its own deal: plain; `copy` (the line has one front for a body, each
body by itself); `level` (the line has one front for all its words); `setting` with 4 and with 17 settings
(every setting gives every body one of its fronts, every word takes it with a share). The text is read against
the plants that give the same count for the same body.
Control: texts written word by word from the words that follow the same word in the book.

Run from the repository root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_line_setting_or_copy/machine.py --reading zl
(`--reading it`; `--kinds 6`)
"""

from __future__ import annotations

import re
import sys
import random
import argparse
from pathlib import Path
from itertools import pairwise
from itertools import combinations
from collections import Counter
from dataclasses import replace
from dataclasses import dataclass

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

HIGH = re.compile(r"c[ktpf]h|ch|sh|[ktpf]")
INSIDE = "same body, in the line"
BELOW = "same body, another line"
OTHER = "other body, in the line"
CLASSES = (INSIDE, BELOW, OTHER)
KINDS = 4
MEET = 20
DEALS = 200
CHAINS = 12
PLANTS = 8
TAIL = 2
MIN_LINES = 100
SAME = "="
CLEAN = ("f85r1", "f66r")
HANDS = (
    ("plain dealt text", "plain", 0, 0.0),
    ("copy in the line 0.2", "copy", 0, 0.2),
    ("level of the line 0.1", "level", 0, 0.1),
    ("level of the line 0.2", "level", 0, 0.2),
    ("setting, 4 settings 0.3", "setting", 4, 0.3),
    ("setting, 4 settings 0.4", "setting", 4, 0.4),
    ("setting, 4 settings 0.5", "setting", 4, 0.5),
    ("setting, 17 settings 0.3", "setting", 17, 0.3),
    ("setting, 17 settings 0.4", "setting", 17, 0.4),
    ("setting, 17 settings 0.5", "setting", 17, 0.5),
)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--kinds", default=4, type=int, choices=(4, 6))
    args = parser.parse_args()
    reading = args.reading
    global KINDS
    KINDS = args.kinds

    show_anchors()
    rows = body_rows(reading)
    rng = random.Random(31)
    draws = numpy.random.default_rng(31)
    layout = layout_of(rows)
    check_both_ways(rows, layout, rng)

    print(
        f"\n== Currier B {reading.upper()}, fronts in {KINDS} kinds: {len(rows)} lines,"
        f" {len(layout.bodies)} words with a word before them"
    )
    print(
        f"  pairs of bodies that meet in a line at least {MEET} times: {layout.meetings}, pairs of words {len(layout.tie[0])}"
    )
    print("  " + shown(judged(layout, draws)))
    show_parts(rows, draws)
    show_chains(rows, rng, draws)
    show_plants(layout, rng, draws)


def show_anchors() -> None:
    for folio in CLEAN:
        for line in harness.load_clean(folio):
            parts = [before_high(str(word)) for word in line.words]
            fronts: dict[str, set[str]] = {}
            for front, body in parts[1:]:
                if HIGH.search(body):
                    fronts.setdefault(body, set()).add(front or "-")

            twice = {body: found for body, found in fronts.items() if sum(part[1] == body for part in parts[1:]) > 1}
            if len(twice) > 1:
                kept = ", ".join(f"{body}: {'/'.join(sorted(found))}" for body, found in twice.items())
                print(f"{line.locus:10s} " + " ".join("|".join(part) for part in parts) + f"   <- {kept}")


def check_both_ways(rows: list[Row], layout: Layout, rng: random.Random) -> None:
    last_time = AsLastTime(before_high)
    table = [{body: layout.names[front] for body, front in row.items()} for row in table_of(layout, 4, rng)]
    setting = LineSetting(before_high, table)
    marks = {"copy": 0, "setting": 0}
    for row in rows:
        message = last_time.read(row.words)
        assert last_time.write(message) == row.words
        marks["copy"] += sum(front == SAME for front, _ in message)

        state, message = setting.read(row.words)
        assert setting.write((state, message)) == row.words
        marks["setting"] += sum(front == SAME for front, _ in message)

    print(
        f"\nboth ways: AsLastTime {len(rows)}/{len(rows)} lines ({marks['copy']} marks),"
        f" LineSetting with a random table of 4 settings {len(rows)}/{len(rows)} lines ({marks['setting']} marks)"
    )


def show_parts(rows: list[Row], draws: numpy.random.Generator) -> None:
    pages = sorted({row.page for row in rows})
    parts = [("odd pages", set(pages[0::2])), ("even pages", set(pages[1::2]))]
    for section in sorted({row.section for row in rows}):
        parts.append((f"section {section}", {row.page for row in rows if row.section == section}))

    for name, kept in parts:
        some = [row for row in rows if row.page in kept]
        if len(some) >= MIN_LINES:
            print(f"  {name}: " + shown(judged(layout_of(some), draws)))


def show_chains(rows: list[Row], rng: random.Random, draws: numpy.random.Generator) -> None:
    ties = numpy.array([judged(layout_of(chain_of(rows, rng)), draws).tie.z for _ in range(CHAINS)])
    print(f"  chain, tie z {ties.mean():+.2f} +- {ties.std():.2f} (highest {ties.max():+.1f})")


def show_plants(layout: Layout, rng: random.Random, draws: numpy.random.Generator) -> None:
    bases = [replace(layout, fronts=dealt_fronts(layout, 1, draws)[0]) for _ in range(PLANTS)]
    print(f"  plants, {PLANTS} texts each (above per 100 pairs; seen = at most {TAIL} of {DEALS} deals as high):")
    print(f"  {'hand':26s} {'same body':>10s} {'below':>7s} {'other':>7s} {'tie z':>7s}   seen: same body  other  tie")
    for name, kind, states, share in HANDS:
        texts = [judged(planted(base, kind, states, share, rng), draws) for base in bases]
        above = [numpy.mean([100 * text.verdicts[label].above for text in texts]) for label in CLASSES]
        seen = [sum(text.verdicts[label].high <= TAIL for text in texts) for label in (INSIDE, OTHER)]
        print(
            f"  {name:26s} {above[0]:+10.2f} {above[1]:+7.2f} {above[2]:+7.2f} {numpy.mean([text.tie.z for text in texts]):+7.1f}"
            f"              {seen[0]}/{PLANTS}    {seen[1]}/{PLANTS}  {sum(text.tie.high <= TAIL for text in texts)}/{PLANTS}"
        )


def shown(found: Judged) -> str:
    classes = ", ".join(
        f"{name} {100 * found.verdicts[name].above:+.2f} (z {found.verdicts[name].z:+.1f}, {found.verdicts[name].pairs} pairs)"
        for name in CLASSES
    )
    return f"{classes}; tie G {found.tie.same:.0f} against {found.tie.mean:.0f} +- {found.tie.spread:.0f}, z {found.tie.z:+.1f}, {found.tie.high}/{DEALS} deals as high"


def judged(layout: Layout, draws: numpy.random.Generator) -> Judged:
    dealt = dealt_fronts(layout, DEALS, draws)
    verdicts = {}
    for name, (earlier, later) in layout.pairs.items():
        got = (dealt[:, earlier] == dealt[:, later]).sum(axis=1)
        same = int((layout.fronts[earlier] == layout.fronts[later]).sum())
        verdicts[name] = Verdict(len(earlier), same, float(got.mean()), float(got.std()), int((got >= same).sum()))

    first, second, meeting = layout.tie
    seen = tie_of(
        layout.kinds[layout.fronts[None, first]], layout.kinds[layout.fronts[None, second]], meeting, layout.meetings
    )[0]
    got = tie_of(layout.kinds[dealt[:, first]], layout.kinds[dealt[:, second]], meeting, layout.meetings)
    tie = Verdict(len(first), float(seen), float(got.mean()), float(got.std()), int((got >= seen).sum()))

    return Judged(verdicts=verdicts, tie=tie)


def tie_of(one: numpy.ndarray, other: numpy.ndarray, meeting: numpy.ndarray, meetings: int) -> numpy.ndarray:
    """
    For every text (row) the sum over the pairs of bodies of G = 2 * sum O ln(O / E) of the table front by front.
    """
    texts = one.shape[0]
    size = meetings * KINDS * KINDS
    keys = meeting[None, :] * KINDS * KINDS + one * KINDS + other + numpy.arange(texts)[:, None] * size
    tables = numpy.bincount(keys.ravel(), minlength=texts * size).reshape(texts, meetings, KINDS, KINDS).astype(float)
    total = tables.sum(axis=(2, 3), keepdims=True)
    expected = tables.sum(axis=3, keepdims=True) * tables.sum(axis=2, keepdims=True) / total
    with numpy.errstate(divide="ignore", invalid="ignore"):
        terms = numpy.where(tables > 0, tables * numpy.log(tables / expected), 0.0)

    return 2 * terms.sum(axis=(1, 2, 3))


def dealt_fronts(layout: Layout, count: int, draws: numpy.random.Generator) -> numpy.ndarray:
    """
    Fronts dealt inside their cells: `count` texts at once, every body stays where it is.
    """
    order = numpy.argsort(layout.cells, kind="stable")
    inside = numpy.argsort(layout.cells[order][None, :] + draws.random((count, len(order))), axis=1)
    out = numpy.empty((count, len(order)), dtype=layout.fronts.dtype)
    out[:, order] = layout.fronts[order][inside]

    return out


def planted(layout: Layout, kind: str, states: int, share: float, rng: random.Random) -> Layout:
    """
    A dealt text rewritten by one hand: `copy` (the line has one front for a body, each body by itself), `level`
    (the line has one front for all its words), `setting` (the line has one of `states` settings and a setting
    gives every body one of its fronts). Every word with a gallows or bench follows the hand with the given share.
    """
    if kind == "plain":
        return layout

    fronts = layout.fronts.copy()
    table = table_of(layout, states, rng) if kind == "setting" else []
    for members in layout.lines:
        state = rng.randrange(states) if kind == "setting" else 0
        favourite = layout.fronts[rng.choice(members)]
        own: dict[str, int] = {}
        for member in members:
            body = layout.bodies[member]
            own.setdefault(body, layout.fronts[member])
            if rng.random() >= share:
                continue

            if kind == "copy":
                fronts[member] = own[body]
            elif kind == "setting":
                fronts[member] = table[state][body]
            elif favourite in layout.options[body]:
                fronts[member] = favourite

    return replace(layout, fronts=fronts)


def table_of(layout: Layout, states: int, rng: random.Random) -> list[dict[str, int]]:
    """
    For every setting one front for every body, drawn from the fronts the body takes in the text.
    """
    return [{body: rng.choice(found) for body, found in layout.taken.items()} for _ in range(states)]


def layout_of(rows: list[Row]) -> Layout:
    """
    The words that have a word before them in the line, as arrays; pairs of equal bodies in a line and in the
    paragraph, pairs of different bodies in a line, and for the tie the pairs of bodies that meet often enough.
    """
    names: dict[str, int] = {}
    cell_ids: dict[tuple, int] = {}
    fronts, cells, bodies, places, lines = [], [], [], [], []
    in_paragraph: dict[tuple, list[int]] = {}
    with_high: dict[int, list[int]] = {}
    for number, row in enumerate(rows):
        for place in range(1, len(row.words)):
            front, body = before_high(row.words[place])
            in_paragraph.setdefault((row.paragraph, body), []).append(len(fronts))
            if HIGH.search(body):
                with_high.setdefault(number, []).append(len(fronts))

            fronts.append(names.setdefault(front, len(names)))
            cells.append(cell_ids.setdefault((body, row.words[place - 1][-1], row.page), len(cell_ids)))
            bodies.append(body)
            places.append(place)
            lines.append(number)

    pairs = {name: ([], []) for name in CLASSES}
    for members in in_paragraph.values():
        for first, second in combinations(members, 2):
            if lines[first] != lines[second]:
                name = BELOW
            elif places[second] - places[first] > 1:
                name = INSIDE
            else:
                continue

            pairs[name][0].append(first)
            pairs[name][1].append(second)

    met: dict[tuple[str, str], list[tuple[int, int]]] = {}
    for members in with_high.values():
        for first, second in combinations(members, 2):
            if bodies[first] == bodies[second] or places[second] - places[first] < 2:
                continue

            pairs[OTHER][0].append(first)
            pairs[OTHER][1].append(second)
            if bodies[first] > bodies[second]:
                first, second = second, first

            met.setdefault((bodies[first], bodies[second]), []).append((first, second))

    often = [found for found in met.values() if len(found) >= MEET]
    tie = (
        numpy.array([first for found in often for first, _ in found], dtype=int),
        numpy.array([second for found in often for _, second in found], dtype=int),
        numpy.array([number for number, found in enumerate(often) for _ in found], dtype=int),
    )

    frequent = [front for front, _ in Counter(fronts).most_common(KINDS - 1)]
    kinds = numpy.array([frequent.index(front) if front in frequent else KINDS - 1 for front in range(len(names))])
    taken: dict[str, list[int]] = {}
    for front, body in zip(fronts, bodies):
        taken.setdefault(body, []).append(front)

    return Layout(
        fronts=numpy.array(fronts),
        cells=numpy.array(cells),
        bodies=bodies,
        names=list(names),
        pairs={
            name: (numpy.array(first, dtype=int), numpy.array(second, dtype=int))
            for name, (first, second) in pairs.items()
        },
        tie=tie,
        meetings=len(often),
        kinds=kinds,
        lines=[members for members in with_high.values() if len(members) > 1],
        taken=taken,
        options={body: set(found) for body, found in taken.items()},
    )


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


def body_rows(reading: str) -> list[Row]:
    """
    Lines of paragraphs of language B without the first line of each.
    """
    out = []
    number = 0
    for folio, paragraphs in sorted(harness.load_b(reading, min_words=3).items()):
        for paragraph in paragraphs:
            number += 1
            out.extend(Row(folio, number, list(line.words), str(line.section)) for line in paragraph[1:])

    return out


def before_high(word: str) -> tuple[str, str]:
    found = HIGH.search(word)
    if found is None:
        return "", word

    return word[: found.start()], word[found.start() :]


class AsLastTime:
    """
    The front of a word is either written out or taken from the last word with the same body in the same line.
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


class LineSetting:
    """
    The line names one setting; the front of a word is either written out or the front that setting gives its body.
    """

    def __init__(self, cut, table: list[dict[str, str]]) -> None:
        self.cut = cut
        self.table = table

    def read(self, words: list[str]) -> tuple[int, list[tuple[str, str]]]:
        parts = [self.cut(word) for word in words]
        fits = [sum(given.get(body) == front for front, body in parts) for given in self.table]
        state = fits.index(max(fits))
        given = self.table[state]
        return state, [(SAME if given.get(body) == front else front, body) for front, body in parts]

    def write(self, message: tuple[int, list[tuple[str, str]]]) -> list[str]:
        state, parts = message
        return [(self.table[state][body] if front == SAME else front) + body for front, body in parts]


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
    bodies: list[str]
    names: list[str]
    pairs: dict[str, tuple[numpy.ndarray, numpy.ndarray]]
    tie: tuple[numpy.ndarray, numpy.ndarray, numpy.ndarray]
    meetings: int
    kinds: numpy.ndarray
    lines: list[list[int]]
    taken: dict[str, list[int]]
    options: dict[str, set[int]]


@dataclass(frozen=True)
class Verdict:
    pairs: int
    same: float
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
class Judged:
    verdicts: dict[str, Verdict]
    tie: Verdict


if __name__ == "__main__":
    main()
