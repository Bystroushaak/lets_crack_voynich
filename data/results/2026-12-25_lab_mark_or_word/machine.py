"""
What steps down the margin: the extra sign before the first word of a line, or the word under it?

The first sign of a line has a direction down the page (main repo E20; lab M79; `line_start_ring_from_text`).
Main repo E14: the extra sign before the first word of a line is chosen by the word it sticks to. The visible
first sign of a line is therefore two layers, a mark (`d`, `y`, `s`, `o`, or none) and the first sign of the base
word. The decisions of E14 for every line start are in the main repo table `starts.tsv` (Zandbergen-Landini).

Two machines, both ways (a line start is written as mark + base and read back by the same split; checked on every
row of the table):

`MarkSteps`: the mark follows the mark of the line above in a preferred order; the base word is free.
`WordSteps`: the first sign of the base word follows the base of the line above; the mark is then added by the
rule of E14 (drawn from the marks seen before that base).

Counts: how far the table "what stands under what" is from one that reads the same up and down (`one way`), for
the sign seen first, the mark, the base, and the kind (mark and base as one). Nulls keep the place of the line
from the top and from the bottom of its paragraph (dealing among lines of the language with the same two places).
Two more: the direction of the sign seen first against texts where the marks are dealt among lines with the same
base, and against texts where the bases are dealt among lines with the same mark. They say which layer has to
stand where it stands for the direction to be there.

Plants: all layers dealt, then with a strength a line takes the next mark (or the next base) in a fixed round
after the line above. Each plant must show in its own test and not in the other.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_mark_or_word/machine.py
"""

from __future__ import annotations

import re
import csv
import sys
import random
import argparse
import importlib.util
from pathlib import Path
from itertools import pairwise
from collections import Counter

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

REPO = Path(__file__).resolve().parents[3]
STARTS = REPO / "data/results/2026-12-16_attached/starts.tsv"
DEALS = 300
PLANTS = 12
STRENGTH = 0.15
FEWEST = 40
MOST = 9
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")
PAIRS = (("d", "q"), ("y", "d"), ("o", "q"), ("s", "q"))

Line = tuple[str, str, str, str]
Paragraph = list[Line]


def main() -> None:
    parser = argparse.ArgumentParser(description="Mark or word: which layer of a line start steps down the page.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    ring = lab_machine("2026-12-24_line_start_ring_from_text", "line_start_ring_from_text")
    rows = list(csv.DictReader(STARTS.open(), delimiter="\t"))
    for row in rows:
        assert not row["letter"] or row["letter"] + row["base"] == row["word"]

    print(
        f"both ways: mark + base == word on {sum(bool(row['letter']) for row in rows)} of {len(rows)} line starts with a mark"
    )
    for language in ("B", "A"):
        rng = random.Random(f"{args.seed}/{language}")
        paragraphs = bodies_of(rows, language)
        lines = [line for paragraph in paragraphs for line in paragraph]
        marks = Counter(line[1] for line in lines)
        kinds = Counter(line[3] for line in lines)
        print(
            f"{language}: {len(lines)} lines in {len(paragraphs)} paragraph bodies; marks "
            + ", ".join(f"{mark} {count}" for mark, count in marks.most_common(7))
        )
        print("  kinds (mark+base): " + ", ".join(f"{kind} {count}" for kind, count in kinds.most_common(10)))
        print(
            "  text                 seen          mark          base          kind          | seen, marks dealt in the base"
            "   seen, bases dealt in the mark"
        )
        show(f"{language}, manuscript", [paragraphs], ring, rng)
        print("  " + split_pairs(paragraphs))
        base_round = [sign for sign, _ in Counter(line[2] for line in lines).most_common(6)]
        mark_round = [mark for mark, _ in marks.most_common(5)]
        seen_marks: dict[str, list[str]] = {}
        for line in lines:
            seen_marks.setdefault(line[2], []).append(line[1])

        dealt = [dealt_layers(paragraphs, rng) for _ in range(PLANTS)]
        show(f"{language}, MarkSteps {STRENGTH}", [mark_steps(text, mark_round, rng) for text in dealt], ring, rng)
        show(
            f"{language}, WordSteps {STRENGTH}",
            [word_steps(text, base_round, seen_marks, rng) for text in dealt],
            ring,
            rng,
        )
        print(flush=True)


def show(label: str, texts: list[list[Paragraph]], ring, rng: random.Random) -> None:
    """
    One row: for every count the z against its null (the mean over the texts) and in how many texts 2 % is reached.
    A count is: the layer whose table is judged, the layer that is dealt, and what the dealing keeps.
    """
    counts = (
        (0, 0, lambda rank, line: rank),
        (1, 1, lambda rank, line: rank),
        (2, 2, lambda rank, line: rank),
        (3, 3, lambda rank, line: rank),
        (0, 1, lambda rank, line: (rank, line[2])),
        (0, 2, lambda rank, line: (rank, line[1])),
    )
    cells = []
    for judged, dealt, key in counts:
        found = []
        for paragraphs in texts:
            signs = frequent(paragraphs, judged)
            own = ring.one_way(ring.table_of(column(paragraphs, judged), signs))
            draws = [
                ring.one_way(ring.table_of(column(dealt_layer(paragraphs, dealt, key, rng), judged), signs))
                for _ in range(DEALS if len(texts) == 1 else 50)
            ]
            found.append((ring.z_of(own, draws), sum(draw >= own for draw in draws) / len(draws)))

        z = sum(value for value, _ in found) / len(found)
        if len(texts) == 1:
            cells.append(f"{z:+5.1f} {round(found[0][1] * DEALS):3d}/{DEALS}")
        else:
            cells.append(f"{z:+5.1f} {sum(reach <= 0.02 for _, reach in found):2d}/{len(found)} ")

    print(
        f"  {label:19s}  {cells[0]}   {cells[1]}   {cells[2]}   {cells[3]}   | {cells[4]}                    {cells[5]}"
    )


def split_pairs(paragraphs: list[Paragraph]) -> str:
    """
    For the pairs that carry the direction: how often the first sign stands over the second and the other way
    round, apart for a first sign that is a mark and one that begins the word itself.
    """
    found = []
    for upper, lower in PAIRS:
        counts = Counter()
        for paragraph in paragraphs:
            for above, below in pairwise(paragraph):
                if (above[0], below[0]) == (upper, lower):
                    counts["mark" if above[1] != "-" else "bare", "over"] += 1
                elif (above[0], below[0]) == (lower, upper):
                    counts["mark" if below[1] != "-" else "bare", "under"] += 1

        found.append(
            f"{upper} over {lower}: as a mark {counts['mark', 'over']}:{counts['mark', 'under']}, "
            f"as the start of the word {counts['bare', 'over']}:{counts['bare', 'under']}"
        )

    return "; ".join(found)


def whole(mark: str, base: str) -> Line:
    """
    A line start from its two layers: what is seen first, the mark, the base, and both as one kind.
    """
    return (base if mark == "-" else mark, mark, base, f"{mark}+{base}")


def column(paragraphs: list[Paragraph], layer: int) -> list[list[str]]:
    return [[line[layer] for line in paragraph] for paragraph in paragraphs]


def frequent(paragraphs: list[Paragraph], layer: int) -> list[str]:
    counts = Counter(line[layer] for paragraph in paragraphs for line in paragraph)

    return [sign for sign, count in counts.most_common(MOST) if count >= FEWEST]


def places(rank: int, count: int) -> tuple[int, int]:
    return min(rank, 2), min(count - 1 - rank, 2)


def dealt_layer(paragraphs: list[Paragraph], layer: int, key, rng: random.Random) -> list[Paragraph]:
    """
    One layer dealt among the lines of the language that share the key; the key always holds the place of the
    line from the top and from the bottom of its paragraph. Dealing the mark or the base makes the line start
    anew from its two layers; dealing what is seen or the kind moves whole line starts.
    """
    groups: dict[tuple, list] = {}
    for paragraph in paragraphs:
        for rank, line in enumerate(paragraph):
            groups.setdefault(key(places(rank, len(paragraph)), line), []).append(
                line if layer in (0, 3) else line[layer]
            )

    for found in groups.values():
        rng.shuffle(found)

    out = []
    for paragraph in paragraphs:
        written = []
        for rank, line in enumerate(paragraph):
            drawn = groups[key(places(rank, len(paragraph)), line)].pop()
            if layer in (0, 3):
                written.append(drawn)
            else:
                written.append(whole(drawn, line[2]) if layer == 1 else whole(line[1], drawn))

        out.append(written)

    return out


def dealt_layers(paragraphs: list[Paragraph], rng: random.Random) -> list[Paragraph]:
    """
    Whole line starts dealt among lines with the same two places: no order down the page is left.
    """
    groups: dict[tuple, list[Line]] = {}
    for paragraph in paragraphs:
        for rank, line in enumerate(paragraph):
            groups.setdefault(places(rank, len(paragraph)), []).append(line)

    for found in groups.values():
        rng.shuffle(found)

    return [[groups[places(rank, len(paragraph))].pop() for rank in range(len(paragraph))] for paragraph in paragraphs]


def mark_steps(paragraphs: list[Paragraph], order: list[str], rng: random.Random) -> list[Paragraph]:
    out = []
    for paragraph in paragraphs:
        written: Paragraph = []
        for _, mark, base, _ in paragraph:
            if written and rng.random() < STRENGTH and written[-1][1] in order:
                mark = order[(order.index(written[-1][1]) + 1) % len(order)]

            written.append(whole(mark, base))

        out.append(written)

    return out


def word_steps(
    paragraphs: list[Paragraph], order: list[str], seen_marks: dict[str, list[str]], rng: random.Random
) -> list[Paragraph]:
    out = []
    for paragraph in paragraphs:
        written: Paragraph = []
        for _, mark, base, _ in paragraph:
            if written and rng.random() < STRENGTH and written[-1][2] in order:
                base = order[(order.index(written[-1][2]) + 1) % len(order)]
                mark = rng.choice(seen_marks[base])

            written.append(whole(mark, base))

        out.append(written)

    return out


def bodies_of(rows: list[dict], language: str) -> list[Paragraph]:
    """
    For every paragraph of the language its lines after the first: visible first sign, mark (`-` for none) and
    first sign of the base word. A line that is not a plain line start breaks the paragraph.
    """
    paragraphs: list[Paragraph] = []
    current: Paragraph | None = None
    page = None
    for row in rows:
        plain = row["place"] == "1" and row["noise"] == "-" and TOKEN.findall(row["word"])
        if row["language"] != language or row["scope"] == "shifted" or not plain or row["page"] != page:
            current = None

        page = row["page"]
        if row["language"] != language or not plain:
            continue

        if row["scope"] == "paragraph":
            current = []
            paragraphs.append(current)
        elif row["scope"] == "line" and current is not None:
            base = row["base"] if row["letter"] else row["word"]
            current.append(whole(row["letter"] or "-", TOKEN.findall(base)[0]))

    return [paragraph for paragraph in paragraphs if len(paragraph) > 1]


def lab_machine(run: str, name: str):
    date, rest = run.split("_", 1)
    path = Path(__file__).resolve().parent.parent / f"{date}_lab_{rest}" / "machine.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
