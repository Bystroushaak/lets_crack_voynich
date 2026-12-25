"""
Where does the order of line starts come from: is the margin, read upward, written like the inside of a word?

All hands share the order of line starts down the page (`margin_by_hand`): `y` over `d`, `d` over `q`, `o` over
`q`, `q` over a bench. Inside a word the same signs follow each other the other way round: `d` before `y` (`dy`),
`q` before `o` (`qo`). If that holds for the whole table, the column of line starts read from the bottom up is
written like a word, and the shared order is simply the order of signs in the script.

Machine: a word is written down the margin from its last sign to its first, one sign for a line, and read back
from the bottom up; `read(write(word)) == word` on every word of the text used.

Count: the table "before minus after" of neighbouring signs inside words against the table "over minus under" of
line starts, over all pairs of the frequent line starts; their correlation (a mirror gives a negative one).
Nulls: 10,000 relabelings of the signs of the margin table (same freedom, no search), and line starts dealt among
lines with the same place from the top and the bottom of the paragraph (keeps the drift down the paragraph).
For comparison the same against the table of first signs of neighbouring words along the line (`two_way_track`).

Plant: line starts dealt, then with a strength a line starts with a sign drawn from those that stand before the
start above it inside words.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_margin_as_word/machine.py
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

DEALS = 300
PLANTS = 10
RELABELINGS = 10000
STRENGTHS = (0.5, 0.25)

Starts = list[str]


def main() -> None:
    parser = argparse.ArgumentParser(description="The margin read upward against the inside of words.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    ring = lab_machine("2026-12-24_line_start_ring_from_text", "line_start_ring_from_text")
    lab_machine("2026-12-24_line_start_ring_walk", "line_start_ring_walk")
    lab_machine("2026-12-25_two_way_track", "two_way_track")
    mirror = lab_machine("2026-12-25_mirror_columns_and_a", "mirror_columns_and_a")
    for reading in ("zl", "it"):
        for language in ("B", "A"):
            rng = random.Random(f"{args.seed}/{reading}/{language}")
            lines = lines_of(mirror, language, reading)
            words = [signs for paragraph in lines for line in paragraph for signs in line[1:-1]]
            for word in words[:2000]:
                assert read(write(word)) == word

            starts = [[line[0][0] for line in paragraph] for paragraph in lines]
            starts = [run for run in starts if len(run) > 1]
            signs = mirror.frequent(starts)
            first_signs = [[word[0] for word in line[1:-1]] for paragraph in lines for line in paragraph]
            print(
                f"{reading} {language}: {sum(len(run) for run in starts)} line starts, {len(words)} inner words, signs {' '.join(signs)}"
            )
            for label, along in (("inside words", words), ("first signs of words along the line", first_signs)):
                r, as_low = mirror.mirror(ring, along, starts, signs, rng, relabelings=RELABELINGS)
                upper = numpy.triu(numpy.ones((len(signs), len(signs)), dtype=bool), 1)
                inside = ring.skew_of(ring.table_of(along, signs))
                dealt = [
                    float(
                        numpy.corrcoef(
                            inside[upper], ring.skew_of(ring.table_of(by_places(starts, rng), signs))[upper]
                        )[0, 1]
                    )
                    for _ in range(DEALS)
                ]
                print(
                    f"  margin against {label:36s}: r {r:+.2f}; as low in {as_low}/{RELABELINGS} relabelings; dealt with "
                    f"places kept {sum(dealt) / DEALS:+.2f} ± {numpy.std(dealt):.2f}, z {ring.z_of(r, dealt):+.1f}, "
                    f"reach {sum(value <= r for value in dealt)}/{DEALS}"
                )

            table = ring.table_of(words, signs)
            margin = ring.skew_of(ring.table_of(starts, signs))
            inside = ring.skew_of(table)
            pairs = sorted(
                (
                    (inside[a, b], margin[a, b], signs[a], signs[b], int(table[a, b]), int(table[b, a]))
                    for a in range(len(signs))
                    for b in range(a + 1, len(signs))
                ),
                key=lambda found: -abs(found[0]),
            )[:7]
            print(
                "  strongest pairs inside words (before:after) and the same down the margin: "
                + ", ".join(f"{a}{b} {ab}:{ba} / {below:+.1f}" for _, below, a, b, ab, ba in pairs)
            )
            for strength in STRENGTHS:
                seen = []
                for _ in range(PLANTS):
                    text = mirror.planted_upward(by_places(starts, rng), table, signs, strength, rng)
                    seen.append(mirror.mirror(ring, words, text, signs, rng, relabelings=1000)[1] / 1000)

                print(
                    f"  planted (the margin read upward is a word), strength {strength}: share of relabelings as low, "
                    f"median {sorted(seen)[len(seen) // 2]:.3f}, at most 1 % in {sum(value <= 0.01 for value in seen)}/{PLANTS}"
                )

            print(flush=True)


def by_places(starts: list[Starts], rng: random.Random) -> list[Starts]:
    """
    Line starts dealt among lines with the same place from the top and from the bottom of the paragraph.
    """
    groups: dict[tuple, list[str]] = {}
    for run in starts:
        for rank, sign in enumerate(run):
            groups.setdefault((min(rank, 3), min(len(run) - 1 - rank, 3)), []).append(sign)

    for found in groups.values():
        rng.shuffle(found)

    return [[groups[min(rank, 3), min(len(run) - 1 - rank, 3)].pop() for rank in range(len(run))] for run in starts]


def lines_of(mirror, language: str, reading: str) -> list[list[list[list[str]]]]:
    """
    Paragraph bodies as lines of words, every word as its signs; lines of three words and more.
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
        lines = [[mirror.TOKEN.findall(word) for word in line if mirror.TOKEN.findall(word)] for line in paragraph[1:]]
        lines = [line for line in lines if len(line) >= 3]
        if len(lines) > 1:
            out.append(lines)

    return out


def write(word: list[str]) -> list[tuple[int, str]]:
    return [(line, sign) for line, sign in enumerate(reversed(word))]


def read(margin: list[tuple[int, str]]) -> list[str]:
    return [sign for _, sign in sorted(margin, reverse=True)]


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
