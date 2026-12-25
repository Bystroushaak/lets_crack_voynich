"""
Is the extra sign before the first word of a line put there when it is needed?

`mark_or_word`: the direction of line starts lives in the sign seen first, and it is gone when the marks (the
extra signs of main repo E14) are dealt among lines with the same base word. So a mark stands where it stands
because of the line above. Two machines write a line start that avoids the start above:

`GlyphFirst`: the text flows; at the line start the hand wants a sign other than the one above. If the next word
begins with the sign above, a mark is put before it; otherwise the word is written as it is.
`WordChosen`: marks are put by the word alone (the rule of E14, blind to the line above); the start above is
avoided by which word comes first.

Both ways: a line start is written as mark + base and read back by the split of E14 (`starts.tsv`, main repo,
Zandbergen-Landini only), checked on every row.

Counts over paragraph bodies:
`mark at a clash`: lines that carry a mark although, or because, their base begins with the sign seen first in the
line above. Null: the marks dealt among lines with the same base and the same place in the paragraph (from the top
and from the bottom); the line above stays as it is.
`same start`: pairs of lines one under the other with the same sign seen first, in the text, with whole line
starts dealt (places kept), with marks dealt inside the base and with bases dealt inside the mark. It says how
much of the avoidance each layer carries.

Plants (20 texts each, line starts dealt, then with a strength): `GlyphFirst` puts a mark at a clash; `WordChosen`
changes the base at a clash and leaves the marks alone.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_mark_when_needed/machine.py
"""

from __future__ import annotations

import csv
import sys
import random
import argparse
import importlib.util
from pathlib import Path
from itertools import pairwise

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

DEALS = 300
PLANTS = 20
STRENGTH = 0.5

Paragraph = list[tuple[str, str, str, str]]


def main() -> None:
    parser = argparse.ArgumentParser(description="Marks at line starts: put when needed, or by the word alone.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    layers = lab_machine("2026-12-25_mark_or_word", "mark_or_word")
    lab_machine("2026-12-24_line_start_ring_from_text", "line_start_ring_from_text")
    rows = list(csv.DictReader(layers.STARTS.open(), delimiter="\t"))
    for row in rows:
        assert not row["letter"] or row["letter"] + row["base"] == row["word"]

    print(f"both ways: mark + base == word on {sum(bool(row['letter']) for row in rows)} line starts with a mark")
    for language in ("B", "A"):
        rng = random.Random(f"{args.seed}/{language}")
        paragraphs = layers.bodies_of(rows, language)
        lines = [line for paragraph in paragraphs for line in paragraph]
        marks_of: dict[str, list[str]] = {}
        for line in lines:
            if line[1] != "-":
                marks_of.setdefault(line[2], []).append(line[1])

        bases = [line[2] for line in lines]
        print(f"{language}: {len(lines)} lines, {sum(line[1] != '-' for line in lines)} with a mark")
        print(
            "  text                   clashes  marked at a clash   dealt in the base     z      reach   | same start: text   lines dealt   marks dealt   bases dealt"
        )
        show(f"{language}, manuscript", [paragraphs], layers, rng)
        dealt = [layers.dealt_layers(paragraphs, rng) for _ in range(PLANTS)]
        show(
            f"{language}, GlyphFirst {STRENGTH}",
            [glyph_first(layers, text, marks_of, rng) for text in dealt],
            layers,
            rng,
        )
        show(
            f"{language}, WordChosen {STRENGTH}", [word_chosen(layers, text, bases, rng) for text in dealt], layers, rng
        )
        print(flush=True)


def show(label: str, texts: list[list[Paragraph]], layers, rng: random.Random) -> None:
    deals = DEALS if len(texts) == 1 else 40
    rows = []
    for paragraphs in texts:
        clashes, own = at_clash(paragraphs)
        draws = [
            at_clash(layers.dealt_layer(paragraphs, 1, lambda rank, line: (rank, line[2]), rng), above=paragraphs)[1]
            for _ in range(deals)
        ]
        mean = sum(draws) / len(draws)
        spread = (sum((draw - mean) ** 2 for draw in draws) / len(draws)) ** 0.5
        same = [same_start(paragraphs)]
        for layer, key in (
            (0, lambda rank, line: rank),
            (1, lambda rank, line: (rank, line[2])),
            (2, lambda rank, line: (rank, line[1])),
        ):
            same.append(sum(same_start(layers.dealt_layer(paragraphs, layer, key, rng)) for _ in range(deals)) / deals)

        rows.append(
            (
                clashes,
                own,
                mean,
                spread,
                (own - mean) / spread if spread else 0.0,
                sum(d >= own for d in draws) / deals,
                same,
            )
        )

    count = len(rows)
    clashes, own, mean, spread, z, reach, same = [sum(row[at] for row in rows) / count for at in range(6)] + [
        [sum(row[6][at] for row in rows) / count for at in range(4)]
    ]
    seen = f"{round(reach * deals):3d}/{deals}" if count == 1 else f"{sum(row[5] <= 0.02 for row in rows):2d}/{count} "
    print(
        f"  {label:21s}  {clashes:6.0f}   {own:6.1f}              {mean:6.1f} ± {spread:4.1f}        {z:+5.1f}   {seen}   |"
        f"             {same[0]:6.1f}   {same[1]:6.1f}        {same[2]:6.1f}        {same[3]:6.1f}"
    )


def at_clash(paragraphs: list[Paragraph], above: list[Paragraph] | None = None) -> tuple[int, int]:
    """
    Lines whose base begins with the sign seen first in the line above (clashes), and how many of them carry a
    mark. The line above is taken from `above` when given, so that dealing the marks does not move it.
    """
    clashes = 0
    marked = 0
    for number, paragraph in enumerate(paragraphs):
        upper = above[number] if above else paragraph
        for rank in range(1, len(paragraph)):
            if paragraph[rank][2] == upper[rank - 1][0]:
                clashes += 1
                marked += paragraph[rank][1] != "-"

    return clashes, marked


def same_start(paragraphs: list[Paragraph]) -> int:
    return sum(upper[0] == lower[0] for paragraph in paragraphs for upper, lower in pairwise(paragraph))


def glyph_first(
    layers, paragraphs: list[Paragraph], marks_of: dict[str, list[str]], rng: random.Random
) -> list[Paragraph]:
    out = []
    for paragraph in paragraphs:
        written: Paragraph = []
        for _, mark, base, _ in paragraph:
            line = layers.whole(mark, base)
            if written and line[0] == written[-1][0] and rng.random() < STRENGTH:
                fitting = [other for other in marks_of.get(base, []) if other != written[-1][0]]
                if fitting:
                    line = layers.whole(rng.choice(fitting), base)

            written.append(line)

        out.append(written)

    return out


def word_chosen(layers, paragraphs: list[Paragraph], bases: list[str], rng: random.Random) -> list[Paragraph]:
    out = []
    for paragraph in paragraphs:
        written: Paragraph = []
        for _, mark, base, _ in paragraph:
            line = layers.whole(mark, base)
            if written and line[0] == written[-1][0] and mark == "-" and rng.random() < STRENGTH:
                line = layers.whole(mark, rng.choice([other for other in bases if other != written[-1][0]]))

            written.append(line)

        out.append(written)

    return out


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
