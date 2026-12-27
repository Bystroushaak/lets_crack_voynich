"""
Does the front `qo` against `o` hold over a few words, with the body of the word held?

Anchor: f85r1.29 `... qokchdy qotol okar otar otchy okam`: two words with `qo`, then four with `o`, before bodies
that all begin with a gallows. The run `ends_inside_paragraphs` left a trace that `q` comes in stretches.

Machine: `SlowFront`. The message is words without `q` and a state that changes now and then; the writer marks
a wanted word with `q` only while the state is on, the reader drops every `q`. `read(write(x)) == x`.

Measure: among words whose body begins with a gallows and whose front is `qo` or `o`, the share of pairs in a
line that carry the same front, by the count of words between them, for different bodies and for the same body.

Null: every such word gets the front of a word of the same page that follows a word with the same last sign
(with the same body where the page has enough of them). A null over the whole language is printed beside it.

Check: texts with the seam alone and texts where every page has its own share of `q` must stay silent; texts
written by the machine with a state that holds for about five words must be seen.

Run from the repository root: python3 -B data/results/2026-12-27_lab_front_stretches/machine.py --reading zl
"""

import re
import sys
import random
import argparse
import statistics
import importlib.util
from pathlib import Path
from dataclasses import dataclass

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "2026-12-24_astrolab_lab"))

import harness

spec = importlib.util.spec_from_file_location("ends", HERE.parents[1] / "2026-12-27_lab_ends_inside_paragraphs/machine.py")
ends = importlib.util.module_from_spec(spec)
sys.modules["ends"] = ends
spec.loader.exec_module(ends)

MARK = "q"
GALLOWS_BODY = re.compile(r"(q?o)([ktpf].*)")
MIN_WORDS = 5
MIN_POOL = 5
DEALS = 300
CHECKS = 10
CHECK_DEALS = 100
WORDS_APART = (1, 2, 3, 4, 5, 6)
KINDS = ("different bodies", "the same body")
STAYS = 0.8
DROPPED = 0.9
PAGE_DROP = 0.8
ANCHOR = ("oees", "aiin", "olkeeody", "ors", "cheey", "qokchdy", "qotol", "okar", "otar", "otchy", "okam")

Line = tuple[str, list[str]]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--language", default="B", choices=("A", "B"))
    args = parser.parse_args()

    rng = random.Random(20261227)
    lines = load_lines(args.reading, args.language)
    eligible = sum(GALLOWS_BODY.fullmatch(word) is not None for _, line in lines for word in line)
    print(
        f"reading {args.reading}, language {args.language}: {len(lines)} lines, {eligible} words with qo or o before a gallows"
    )
    print(
        "anchor f85r1.29: " + " ".join("Q" if w.startswith("qo") else "o" for w in ANCHOR if GALLOWS_BODY.fullmatch(w))
    )

    check_both_ways(lines, rng)
    check_the_test(lines, rng)
    show("manuscript, fronts dealt within the page", lines, rng, True)
    show("manuscript, fronts dealt over the whole language", lines, rng, False)


def check_both_ways(lines: list[Line], rng: random.Random) -> None:
    machine = SlowFront(MARK, STAYS, DROPPED)
    for _, line in lines:
        plain = machine.read(line)
        wanted = [word.startswith(MARK) for word in line]
        assert machine.read(machine.write(plain, wanted, rng)) == plain

    print(f"\nboth ways: {len(lines)} lines read back without the mark, all of them")


def check_the_test(lines: list[Line], rng: random.Random) -> None:
    followers = ends.followers_of([line for _, line in lines])
    machine = SlowFront(MARK, STAYS, DROPPED)
    found: dict[tuple, list[float]] = {}
    for _ in range(CHECKS):
        chained = [(page, ends.chain_of(line, followers, rng)) for page, line in lines]
        drop_of = {page: rng.random() * PAGE_DROP for page, _ in lines}
        paged = [
            (page, [w.removeprefix(MARK) if w.startswith(MARK) and rng.random() < drop_of[page] else w for w in line])
            for page, line in chained
        ]
        slowed = [
            (page, machine.write(machine.read(line), [word.startswith(MARK) for word in line], rng))
            for page, line in chained
        ]
        for name, text in (("seam alone", chained), ("page has its share", paged), ("slow state written", slowed)):
            for cell, (_, _, z, _) in against_deals(text, rng, CHECK_DEALS, True).items():
                found.setdefault((name, *cell), []).append(z)

    print(f"\ncheck of the test: {CHECKS} texts, z of the share of pairs of different bodies with the same front")
    for name in ("seam alone", "page has its share", "slow state written"):
        cells = " ".join(f"{statistics.mean(found[(name, KINDS[0], apart)]):+5.1f}" for apart in WORDS_APART)
        spread = statistics.mean(statistics.stdev(found[(name, KINDS[0], apart)]) for apart in WORDS_APART)
        print(f"  {name:20s} words apart {WORDS_APART}: {cells}   (spread about {spread:.1f})")


def show(name: str, lines: list[Line], rng: random.Random, within_page: bool) -> None:
    print(f"\n{name}: pairs in a line with the same front, percent")
    print(f"  {'pairs of':18s} {'words apart':>11s} {'pairs':>6s} {'seen':>6s} {'dealt':>6s} {'z':>6s}")
    for (kind, apart), (seen, mean, z, pairs) in against_deals(lines, rng, DEALS, within_page).items():
        print(f"  {kind:18s} {apart:11d} {pairs:6d} {seen:6.1f} {mean:6.1f} {z:+6.1f}")


def against_deals(
    lines: list[Line], rng: random.Random, deals: int, within_page: bool
) -> dict[tuple[str, int], tuple[float, float, float, int]]:
    """
    For pairs of different bodies and of the same body, by words apart: seen share with the same front, mean of
    the deals, z and the count of pairs.
    """
    pools: dict[tuple, list[bool]] = {}
    rows = []
    for page, line in lines:
        row = []
        for place, (before, word) in enumerate(zip(["", *line], line)):
            cut = GALLOWS_BODY.fullmatch(word)
            if cut is None or not before:
                continue

            marked = cut.group(1).startswith(MARK)
            keys = keys_of(page if within_page else "", before, cut.group(2))
            for key in keys:
                pools.setdefault(key, []).append(marked)

            row.append((marked, keys, cut.group(2), place))

        rows.append(row)

    drawn_from = [
        [next(pools[key] for key in keys if len(pools[key]) >= MIN_POOL or key == keys[-1]) for _, keys, _, _ in row]
        for row in rows
    ]
    places = {
        (kind, apart): [
            (number, first, second)
            for number, row in enumerate(rows)
            for first in range(len(row))
            for second in range(first + 1, len(row))
            if row[second][3] - row[first][3] == apart
            and (row[first][2] == row[second][2]) == (kind == "the same body")
        ]
        for kind in KINDS
        for apart in WORDS_APART
    }
    seen = agreement([[marked for marked, _, _, _ in row] for row in rows], places)
    dealt = [agreement([[rng.choice(pool) for pool in row] for row in drawn_from], places) for _ in range(deals)]
    found = {}
    for cell, pairs in places.items():
        values = [deal[cell] for deal in dealt]
        mean = statistics.mean(values)
        found[cell] = (seen[cell], mean, (seen[cell] - mean) / (statistics.stdev(values) or 1.0), len(pairs))

    return found


def agreement(rows: list[list[bool]], places: dict[tuple[str, int], list[tuple[int, int, int]]]) -> dict:
    return {
        cell: 100
        * sum(rows[number][first] == rows[number][second] for number, first, second in pairs)
        / max(1, len(pairs))
        for cell, pairs in places.items()
    }


def keys_of(page: str, before: str, body: str) -> tuple[tuple, ...]:
    end = ends.end_of(before)
    return ((page, "body", body, end), (page, "gallows", body[0], end), (page, "end", end), (page,))


def load_lines(reading: str, language: str) -> list[Line]:
    """
    Whole lines of the language that are neither the first nor the last line of a paragraph, with their page.
    """
    harness.attach_voynich_box()
    from box import sources

    lines = []
    for page in sources.pages(reading=reading, kind="P"):
        if page.language != language:
            continue

        for paragraph in page.paragraphs:
            for line in paragraph[1:-1]:
                words = [word for word in line if word.written and word.written.isalpha()]
                if len(words) >= MIN_WORDS and len({word.part for word in words}) == 1:
                    lines.append((page.name, [word.written for word in words]))

    return lines


@dataclass(frozen=True)
class SlowFront:
    mark: str
    stays: float
    dropped: float

    def write(self, plain: list[str], wanted: list[bool], rng: random.Random) -> list[str]:
        """
        The state is on or off and stays as it is with the chance `stays`; while it is off, a wanted mark is
        left out with the chance `dropped`.
        """
        written = []
        is_on = rng.random() < 0.5
        for word, wish in zip(plain, wanted):
            if rng.random() >= self.stays:
                is_on = not is_on

            keeps = is_on or rng.random() >= self.dropped
            written.append(self.mark + word if wish and keeps else word)

        return written

    def read(self, written: list[str]) -> list[str]:
        return [word.removeprefix(self.mark) for word in written]


if __name__ == "__main__":
    main()
