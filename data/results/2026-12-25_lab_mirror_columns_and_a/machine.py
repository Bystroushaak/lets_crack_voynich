"""
The mirror of `two_way_track` on a sample it was not made on (Currier A) and one word deeper.

In Currier B the direction of line starts down the margin is the direction of first signs along the line turned
round (`two_way_track`). Lab run M79 found the direction of line starts in Currier A too. Two things follow for a
hand that walks one track both ways:

1. The mirror must hold in Currier A, where it was never looked at, and the track of one language should fit the
   margin of the other.
2. If the whole line hangs on its start, the second and third word of a line should show the direction down the
   page as well; if only the start steps back, they should not.

Machine: `RingWalk` on one ring, forward along lines and backward down the margin, as in `two_way_track`; both
ways on every run of every text used here.

Counts, all without searching a ring: for a column (first word, second, third, last) the table of first signs one
under the other in a paragraph body; how far it is from reading the same up and down (`one way`, against the
deals `inside` the paragraph and by `rank` in the paragraph); and its correlation with the table of first signs
of neighbouring inner words along the line over all pairs of frequent signs, against 10,000 relabelings of signs.

Plants on line starts dealt inside paragraphs, in the geometry of each language. `line read upward`: with a
strength a line starts with a sign drawn from those that stand before the start above it along a line (the margin
read upward is a line). `walk on the ring`: a walk backward on the best round of the words, as in
`two_way_track`; this one spreads the direction over the links of a ring and the count of tables does not see it.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_mirror_columns_and_a/machine.py
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import importlib.util
from pathlib import Path
from collections import Counter

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

DEALS = 150
FEWEST = 40
MOST = 9
PLANTS = 10
RELABELINGS = 10000
STRENGTHS = (0.5, 0.25, 0.1)
COLUMNS = ("first word", "second word", "third word", "last word")
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")

Starts = list[str]
Paragraph = list[list[str]]


def main() -> None:
    parser = argparse.ArgumentParser(description="The mirror in Currier A and in deeper columns.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    ring = lab_machine("2026-12-24_line_start_ring_from_text", "line_start_ring_from_text")
    walks = lab_machine("2026-12-24_line_start_ring_walk", "line_start_ring_walk")
    track = lab_machine("2026-12-25_two_way_track", "two_way_track")
    for reading in ("zl", "it"):
        rng = random.Random(f"{args.seed}/{reading}")
        texts = {language: firsts_of(language, reading) for language in ("B", "A")}
        along = {
            language: [line[1:-1] for paragraph in found for line in paragraph] for language, found in texts.items()
        }
        print(
            f"{reading}: columns of first signs one under the other; {DEALS} deals; mirror against {RELABELINGS} relabelings."
        )
        print(
            "  language  column        pairs   signs                        one way: inside      rank        mirror r   as low"
        )
        for language, found in texts.items():
            for column in COLUMNS:
                down = column_of(found, column)
                signs = frequent(down)
                table = ring.table_of(down, signs)
                own = ring.one_way(table)
                cells = []
                for null in (ring.dealt_inside, ring.dealt_by_rank):
                    draws = [ring.one_way(ring.table_of(null(down, rng), signs)) for _ in range(DEALS)]
                    cells.append(f"{ring.z_of(own, draws):+5.1f} {sum(draw >= own for draw in draws):3d}/{DEALS}")

                r, as_low = mirror(ring, along[language], down, signs, rng)
                print(
                    f"  {language}         {column:12s}  {int(table.sum()):5d}   {' '.join(signs):28s} {cells[0]}   {cells[1]}   "
                    f"{r:+.2f}      {as_low:5d}/{RELABELINGS}"
                )

        starts = {language: column_of(found, "first word") for language, found in texts.items()}
        shared = [sign for sign in frequent(starts["B"]) if sign in frequent(starts["A"])]
        for words, margin in (("B", "A"), ("A", "B")):
            r, as_low = mirror(ring, along[words], starts[margin], shared, rng)
            print(
                f"  words of {words} against line starts of {margin} ({' '.join(shared)}): mirror r {r:+.2f}, as low {as_low}/{RELABELINGS}"
            )

        for language, found in texts.items():
            down = starts[language]
            signs = frequent(down)
            rounds = ring.rounds_of(len(signs))
            best = track.best_round(ring, along[language], signs, rounds)
            path = [signs[place] for place in best]
            print(
                f"  {language}: track of the words {' '.join(path)}; {track.both_ways(walks, along[language], path)} "
                f"along lines, {track.both_ways(walks, down, path[::-1])} down"
            )
            line = ring.table_of(along[language], signs)
            margin = ring.skew_of(ring.table_of(down, signs))
            skew = ring.skew_of(line)
            pairs = sorted(
                (
                    (skew[a, b], margin[a, b], signs[a], signs[b])
                    for a in range(len(signs))
                    for b in range(a + 1, len(signs))
                ),
                key=lambda found: -abs(found[0]),
            )[:5]
            print(
                f"  {language}: strongest pairs along the line and the same down the margin: "
                + ", ".join(f"{left}>{right} {across:+.1f} / {below:+.1f}" for across, below, left, right in pairs)
            )
            for label in ("line read upward", "walk on the ring"):
                for strength in STRENGTHS if label == "line read upward" else STRENGTHS[:1]:
                    seen = []
                    for _ in range(PLANTS):
                        base = ring.dealt_inside(down, rng)
                        if label == "line read upward":
                            text = planted_upward(base, line, signs, strength, rng)
                        else:
                            text = track.planted(base, walks.RingWalk(path[::-1], 1), strength, rng)

                        seen.append(mirror(ring, along[language], text, signs, rng, relabelings=1000)[1] / 1000)

                    print(
                        f"  {language}: planted mirror ({label}), strength {strength:4.2f}: share of relabelings as low, "
                        f"median {sorted(seen)[len(seen) // 2]:.4f}, at most 1 % in {sum(value <= 0.01 for value in seen)}/{PLANTS} texts"
                    )

        print(flush=True)


def mirror(
    ring, along: list[Starts], down: list[Starts], signs: list[str], rng: random.Random, relabelings: int = RELABELINGS
) -> tuple[float, int]:
    """
    The correlation of "forward minus backward" along the line with the same down the column, over all pairs of
    signs, and the number of relabelings of the signs of the column table that give one as low.
    """
    upper = numpy.triu(numpy.ones((len(signs), len(signs)), dtype=bool), 1)
    line = ring.skew_of(ring.table_of(along, signs))[upper]
    column = ring.skew_of(ring.table_of(down, signs))
    own = float(numpy.corrcoef(line, column[upper])[0, 1])
    as_low = 0
    for _ in range(relabelings):
        order = rng.sample(range(len(signs)), len(signs))
        as_low += float(numpy.corrcoef(line, column[numpy.ix_(order, order)][upper])[0, 1]) <= own

    return own, as_low


def planted_upward(
    base: list[Starts], line: numpy.ndarray, signs: list[str], strength: float, rng: random.Random
) -> list[Starts]:
    """
    With the strength a line starts with a sign drawn from the signs that stand BEFORE the start above it along a
    line: the margin read upward is then written like a line.
    """
    place = {sign: number for number, sign in enumerate(signs)}
    out = []
    for starts in base:
        written = [starts[0]]
        for sign in starts[1:]:
            if rng.random() < strength and written[-1] in place:
                sign = rng.choices(signs, weights=line[:, place[written[-1]]] + 0.01)[0]

            written.append(sign)

        out.append(written)

    return out


def frequent(down: list[Starts]) -> list[str]:
    counts = Counter(sign for starts in down for sign in starts)

    return [sign for sign, count in counts.most_common(MOST) if count >= FEWEST]


def column_of(paragraphs: list[Paragraph], column: str) -> list[Starts]:
    """
    The first sign of the word in the column for every line of a paragraph; a line too short for the column breaks
    the run. The second and third word are taken only where they are not the last word of the line.
    """
    at = COLUMNS.index(column)
    runs = []
    for paragraph in paragraphs:
        run: Starts = []
        for line in paragraph:
            if column == "last word" and len(line) >= 3:
                run.append(line[-1])
            elif column != "last word" and (at == 0 or len(line) > at + 1):
                run.append(line[at])
            else:
                runs.append(run)
                run = []

        runs.append(run)

    return [run for run in runs if len(run) > 1]


def firsts_of(language: str, reading: str) -> list[Paragraph]:
    """
    Paragraph bodies (first lines left out) as lines of the first signs of their words.
    """
    if language == "B":
        book = harness.load_b(reading, min_words=1)
        found = [[list(line.words) for line in paragraph] for _, pages in sorted(book.items()) for paragraph in pages]
    else:
        harness.attach_voynich_box()
        from box import sources

        found = []
        for page in sources.pages(reading=reading, kind="P"):
            if page.language == language:
                found.extend(
                    [[word.written for word in line if word.written and word.written.isalpha()] for line in paragraph]
                    for paragraph in page.paragraphs
                )

    out = []
    for paragraph in found:
        lines = [[TOKEN.findall(word)[0] for word in line if TOKEN.findall(word)] for line in paragraph[1:]]
        lines = [line for line in lines if line]
        if len(lines) > 1:
            out.append(lines)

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
