"""
When the body of a word comes again in a line, where does its front come from: the next copy, the same copy,
or only the seam?

Anchor (clean readings): f66r.54 `qokeody qokeody`, f66r.67 `shedy shedy`, f85r1.30 `chdy chdy` (the body next
to itself, same front); f85r1.3 `qotedy qokchdy otedy` and f66r.51 `okal okedy qokeedy qokal okedy` (the body
one and two words on, the front changed); f66r.54 `qokeeody ... qokeeody`, f85r1.2 and 3 `otedy` four times.

A word is cut into front and body before its first gallows or bench (`qo|kar`, `o|tedy`, `|chdy`). The front
follows the end of the word before it (the seam). When the same body is written again a few words on, three
hands part:

- next copy: the hand takes the same body from the next copy on the wheel ("in turns, first, second, third,
  fourth", the hand prior of the brief), so the front differs from the earlier one more often than the seam gives;
- same copy: the hand writes the earlier word again whole, so the front is the earlier one more often;
- seam only: the front knows the end of the word before it and nothing of the earlier word.

`ByEarlier(cut, reach)` is the codec: `read` gives for every word its body and either its front or the mark
"as the same body `reach` words back"; `write(read(words)) == words` on every line used here. The count is the
number of marks.

Counts: body lines of paragraphs (first line of the paragraph left out), pairs of words of one line, neither the
first word of the line, with the same body 1 to 4 words apart; how many carry the same front. Against

- `dealt`: the fronts dealt among the words with the same body after the same last sign of the word before on
  the same page (keeps every body in its place, the seam and the level of the page);
- `chain`: texts written word by word from the words that follow the same word in the book, judged by the same
  deal. One visible step back writes `A B A` by itself, so only what stands above the chain is more than a step.

Plants on a dealt text: `next copy` and `same copy` at a reach of one and of two words; each planted text is
judged by its own deal like the manuscript. A plain dealt text must not be seen.
The pages dealt alternately into two halves are judged apart.

The cut `leading_q` (front is the `q`, body the rest) is the second axis.

Run from the repository root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_front_on_return/machine.py
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_front_on_return/machine.py --language A
"""

from __future__ import annotations

import re
import sys
import random
import argparse
from pathlib import Path
from itertools import pairwise
from collections import Counter
from dataclasses import replace
from dataclasses import dataclass

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

HIGH = re.compile(r"c[ktpf]h|ch|sh|[ktpf]")
LAGS = (1, 2, 3, 4)
DEALS = 200
CHAINS = 16
PLANTS = 8
SHARES = (0.5, 0.25)
KEPT = (0.15, 0.25, 0.35, 0.5)
TAIL = 2
SAME = "="
ANCHORS = {"f85r1": ("2", "3", "24", "30"), "f66r": ("51", "54", "67")}

Line = tuple[str, list[str]]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--language", default="B", choices=("A", "B"))
    language = parser.parse_args().language

    show_anchors()
    for reading in ("zl", "it"):
        lines = body_lines(language, reading)
        for cut in (before_high, leading_q):
            report(lines, cut, f"Currier {language} {reading.upper()}, cut {cut.__name__}", cut is before_high)


def report(lines: list[Line], cut, label: str, plants: bool) -> None:
    rng = random.Random(11)
    draws = numpy.random.default_rng(11)
    words = [word for _, row in lines for word in row]
    assert all("".join(cut(word)) == word for word in words)
    for reach in LAGS:
        machine = ByEarlier(cut, reach)
        assert all(machine.write(machine.read(row)) == row for _, row in lines)

    layout = layout_of(lines, cut)
    found = judged(layout, draws)
    chains = [judged(layout_of(chain_of(lines, rng), cut), draws) for _ in range(CHAINS)]

    print(f"\n== {label}: {len(lines)} lines, {len(words)} words, both ways {len(lines)}/{len(lines)} for reach 1 to 4")
    print("  lag  same body  same front   dealt        z     low  high   chain z        as high  above chain")
    for lag in LAGS:
        verdict = found[lag]
        beside = numpy.array([chain[lag].z for chain in chains])
        print(
            f"  {lag:3d}  {verdict.returns:9d}  {verdict.same:10d}  {verdict.mean:6.1f} +- {verdict.spread:4.1f}"
            f"  {verdict.z:+5.1f}  {verdict.low:4d}  {verdict.high:4d}"
            f"   {beside.mean():+5.2f} +- {beside.std():4.2f}   {int((beside >= verdict.z).sum()):2d}/{CHAINS}"
            f"   {(verdict.z - beside.mean()) / beside.std():+5.1f}"
        )

    show_halves(lines, cut, draws)
    show_carriers(layout, draws, 2)
    if plants:
        show_plants(layout, found, rng, draws)


def show_plants(layout: Layout, found: dict[int, Verdict], rng: random.Random, draws: numpy.random.Generator) -> None:
    bases = [replace(layout, fronts=dealt_fronts(layout, 1, draws)[0]) for _ in range(PLANTS)]
    plain = [judged(base, draws) for base in bases]
    seen = sum(min(verdict[lag].low, verdict[lag].high) <= TAIL for verdict in plain for lag in (1, 2))
    print(f"  plant, plain dealt text: seen {seen}/{2 * PLANTS} (lags 1 and 2, either side)")

    verdict = found[2]
    print(f"  the text at lag 2 stands {verdict.same - verdict.mean:+.1f} pairs above its deal")
    for share in KEPT:
        kept = [judged(planted(base, 2, share, "same copy", rng), draws)[2] for base in bases]
        print(
            f"  plant, same copy 2 back, share {share:.2f}:"
            f" {numpy.mean([one.same - one.mean for one in kept]):+5.1f} pairs above its deal,"
            f" seen {sum(one.high <= TAIL for one in kept)}/{PLANTS}, z {numpy.mean([one.z for one in kept]):+.1f}"
        )

    for reach in (1, 2):
        for share in SHARES:
            turned = [judged(planted(base, reach, share, "next copy", rng), draws)[reach] for base in bases]
            print(
                f"  plant, next copy {reach} back, share {share:.2f}:"
                f" seen {sum(one.low <= TAIL for one in turned)}/{PLANTS}, z {numpy.mean([one.z for one in turned]):+.1f}"
            )


def show_halves(lines: list[Line], cut, draws: numpy.random.Generator) -> None:
    """
    The pages in book order dealt alternately into two halves, each judged alone.
    """
    pages = sorted({page for page, _ in lines})
    for name, half in (("odd", set(pages[0::2])), ("even", set(pages[1::2]))):
        found = judged(layout_of([line for line in lines if line[0] in half], cut), draws)
        shown = ", ".join(f"lag {lag} {found[lag].same} ({found[lag].mean:.1f}) z {found[lag].z:+.1f}" for lag in LAGS)
        print(f"  {name:4s} pages: {shown}")


def show_carriers(layout: Layout, draws: numpy.random.Generator, lag: int) -> None:
    earlier, later = layout.pairs[lag]
    size = len(layout.names)
    dealt = dealt_fronts(layout, DEALS, draws)
    keys = dealt[:, earlier] * size + dealt[:, later]
    expected = numpy.stack([numpy.bincount(row, minlength=size * size) for row in keys]).mean(axis=0)
    seen = numpy.bincount(layout.fronts[earlier] * size + layout.fronts[later], minlength=size * size)
    shown = []
    for key in numpy.argsort(-seen)[:7]:
        first, second = divmod(int(key), size)
        shown.append(f"{layout.names[first] or '-'}:{layout.names[second] or '-'} {seen[key]} ({expected[key]:.1f})")

    whole = Counter(
        layout.words[second]
        for first, second in zip(earlier.tolist(), later.tolist())
        if layout.fronts[first] == layout.fronts[second]
    )
    print(f"  lag {lag}, fronts earlier:later, seen (dealt): " + ", ".join(shown))
    print(f"  lag {lag}, whole words back: " + ", ".join(f"{word} {count}" for word, count in whole.most_common(8)))


def show_anchors() -> None:
    for folio, numbers in ANCHORS.items():
        for line in harness.load_clean(folio):
            if str(line.locus).split(".")[-1] in numbers:
                print(f"{line.locus:10s} " + " ".join("|".join(before_high(str(word))) for word in line.words))


def judged(layout: Layout, draws: numpy.random.Generator) -> dict[int, Verdict]:
    dealt = dealt_fronts(layout, DEALS, draws)
    out = {}
    for lag in LAGS:
        earlier, later = layout.pairs[lag]
        same = int((layout.fronts[earlier] == layout.fronts[later]).sum())
        got = (dealt[:, earlier] == dealt[:, later]).sum(axis=1)
        out[lag] = Verdict(
            returns=len(earlier),
            same=same,
            mean=float(got.mean()),
            spread=float(got.std()),
            low=int((got <= same).sum()),
            high=int((got >= same).sum()),
        )

    return out


def dealt_fronts(layout: Layout, count: int, draws: numpy.random.Generator) -> numpy.ndarray:
    """
    Fronts dealt inside their cells: `count` texts at once, every body stays where it is.
    """
    order = numpy.argsort(layout.cells, kind="stable")
    inside = numpy.argsort(layout.cells[order][None, :] + draws.random((count, len(order))), axis=1)
    out = numpy.empty((count, len(order)), dtype=layout.fronts.dtype)
    out[:, order] = layout.fronts[order][inside]

    return out


def planted(layout: Layout, reach: int, share: float, kind: str, rng: random.Random) -> Layout:
    """
    A hand that, where the body stood `reach` words back, takes the other front (`next copy`) or the same front
    (`same copy`) with the given share.
    """
    fronts = layout.fronts.copy()
    earlier, later = layout.pairs[reach]
    for first, second in sorted(zip(earlier.tolist(), later.tolist()), key=lambda pair: pair[1]):
        if rng.random() >= share:
            continue

        if kind == "same copy":
            fronts[second] = fronts[first]
            continue

        others = [front for front in layout.options[layout.bodies[second]] if front != fronts[first]]
        if others and fronts[second] == fronts[first]:
            fronts[second] = rng.choice(others)

    return replace(layout, fronts=fronts)


def layout_of(lines: list[Line], cut) -> Layout:
    """
    The words that have a word before them in the line, as arrays: front, body, cell, and the pairs of equal bodies.
    """
    names: dict[str, int] = {}
    body_ids: dict[str, int] = {}
    cell_ids: dict[tuple, int] = {}
    fronts, bodies, cells, words = [], [], [], []
    pairs = {lag: ([], []) for lag in LAGS}
    for page, row in lines:
        parts = [cut(word) for word in row]
        start = len(fronts) - 1
        for place in range(1, len(row)):
            front, body = parts[place]
            fronts.append(names.setdefault(front, len(names)))
            bodies.append(body_ids.setdefault(body, len(body_ids)))
            cells.append(cell_ids.setdefault((body, row[place - 1][-1], page), len(cell_ids)))
            words.append(row[place])
            for lag in LAGS:
                if place + lag < len(row) and parts[place + lag][1] == body:
                    pairs[lag][0].append(start + place)
                    pairs[lag][1].append(start + place + lag)

    options: dict[int, list[int]] = {}
    for front, body in zip(fronts, bodies):
        options.setdefault(body, []).append(front)

    return Layout(
        fronts=numpy.array(fronts),
        bodies=bodies,
        cells=numpy.array(cells),
        pairs={
            lag: (numpy.array(first, dtype=int), numpy.array(second, dtype=int))
            for lag, (first, second) in pairs.items()
        },
        options=options,
        names=list(names),
        words=words,
    )


def chain_of(lines: list[Line], rng: random.Random) -> list[Line]:
    """
    The same pages and line lengths, every next word drawn from the words that follow the same word in the book.
    """
    firsts = [row[0] for _, row in lines]
    everything = [word for _, row in lines for word in row]
    after: dict[str, list[str]] = {}
    for _, row in lines:
        for left, right in pairwise(row):
            after.setdefault(left, []).append(right)

    out = []
    for page, row in lines:
        word = rng.choice(firsts)
        written = [word]
        for _ in range(len(row) - 1):
            word = rng.choice(after.get(word) or everything)
            written.append(word)

        out.append((page, written))

    return out


def body_lines(language: str, reading: str) -> list[Line]:
    """
    Lines of paragraphs without the first line of each; language B from the lab data, language A from the main repo.
    """
    if language == "B":
        return [
            (folio, list(line.words))
            for folio, paragraphs in sorted(harness.load_b(reading, min_words=3).items())
            for paragraph in paragraphs
            for line in paragraph[1:]
        ]

    harness.attach_voynich_box()
    from box import sources

    out = []
    for page in sources.pages(reading=reading, kind="P"):
        if page.language != language:
            continue

        for paragraph in page.paragraphs:
            rows = [[word.written for word in line if word.written and word.written.isalpha()] for line in paragraph]
            out.extend((page.name, row) for row in [row for row in rows if len(row) >= 3][1:])

    return out


def before_high(word: str) -> tuple[str, str]:
    found = HIGH.search(word)
    if found is None:
        return "", word

    return word[: found.start()], word[found.start() :]


def leading_q(word: str) -> tuple[str, str]:
    if word.startswith("q") and len(word) > 1:
        return "q", word[1:]

    return "", word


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


@dataclass(frozen=True)
class Layout:
    fronts: numpy.ndarray
    bodies: list[int]
    cells: numpy.ndarray
    pairs: dict[int, tuple[numpy.ndarray, numpy.ndarray]]
    options: dict[int, list[int]]
    names: list[str]
    words: list[str]


@dataclass(frozen=True)
class Verdict:
    returns: int
    same: int
    mean: float
    spread: float
    low: int
    high: int

    @property
    def z(self) -> float:
        return (self.same - self.mean) / self.spread if self.spread else 0.0


if __name__ == "__main__":
    main()
