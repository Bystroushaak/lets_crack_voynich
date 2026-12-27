"""
Check of the cell piece-by-next-sign of the table of operations.

Anchor: f66r.51 `qokeedy qokal`, f66r.67 `qokaldy`, f85r1.25 `qokaiin`. The run piece_by_next_sign (neon_astrolab)
showed that no single piece in the cell of pointer 3, input 1 writes the clean pages, that the rule "q before a
piece in o, qo before a piece in k, else qok" does, and marked the cell forced.

Forced means that a place leaves no other choice. Another choice inside the same frame: three plain cells on
pointer 3 with the pieces `qok`, `q` and `qo`, the last two on the inputs 6 and 7, whose pieces `vro` and `yv`
hold the unwritten sign `v` and never match the text.

Count: words in `q` of the clean pages and of Currier B prose written alone, and the readings they get.
Both ways: random messages written by the plain cells are read back.

Run from the repository root:
    python3 -B data/results/2026-12-27_lab_plain_q_cells/machine.py --reading zl
"""

from __future__ import annotations

import sys
import random
import argparse
from pathlib import Path
from collections import Counter
from dataclasses import replace

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB))

import probes
import harness
import table as machine

SEED = 20261227
MESSAGES = 200
POINTER = 3
RULE = "the cell with the rule (q / qo / qok by the next sign)"
VARIANTS = {
    RULE: None,
    "one plain cell qok": {1: "qok"},
    "plain cells qok and q (q on input 6)": {1: "qok", 6: "q"},
    "plain cells qok, q and qo (inputs 6 and 7)": {1: "qok", 6: "q", 7: "qo"},
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl")
    args = parser.parse_args()
    frame = machine.Frame.from_table(machine.loaded_table())
    dead = [(number + 1, piece) for number, piece in enumerate(frame.pieces[POINTER - 1]) if "v" in piece]
    print(f"pointer {POINTER}: input 1 holds `{frame.pieces[POINTER - 1][0]}`; cells with the unwritten sign: {dead}")

    frames = {name: frame if cells is None else plain(frame, cells) for name, cells in VARIANTS.items()}
    check_both_ways(frames)
    clean = [
        word
        for page in ("f66r", "f85r1")
        for line in harness.load_clean(page)
        for word in machine.readings_of(line.raw_text)[0]
        if word.startswith("q")
    ]
    prose = prose_words(args.reading)
    print(
        f"\nWords in q: clean pages {len(clean)}; Currier B prose in {args.reading} {sum(prose.values())} ({len(prose)} types)"
    )
    for name, tried in frames.items():
        on_clean = [word for word in clean if tried.spans(word)]
        readings = sum(tried.read([word])[0] for word in set(on_clean))
        written = sum(count for word, count in prose.items() if tried.spans(word))
        print(
            f"  {name:<56} clean {len(on_clean):>2} of {len(clean)}, {readings} readings of {len(set(on_clean))} types; B {written}"
        )

    rule, cells = frames[RULE], frames[list(VARIANTS)[-1]]
    only_rule = sorted({word for word in clean if rule.spans(word) and not cells.spans(word)})
    only_cells = sorted({word for word in clean if cells.spans(word) and not rule.spans(word)})
    print(
        f"\nClean words only the rule writes: {only_rule or 'none'}; only the three plain cells: {only_cells or 'none'}"
    )


def plain(frame: machine.Frame, cells: dict[int, str]) -> machine.Frame:
    row = list(frame.pieces[POINTER - 1])
    for number, piece in cells.items():
        row[number - 1] = piece

    pieces = (*frame.pieces[: POINTER - 1], tuple(row), *frame.pieces[POINTER:])
    return replace(frame, pieces=pieces, choosing=(0, 0))


def check_both_ways(frames: dict[str, machine.Frame]) -> None:
    print(f"\nBoth ways, {MESSAGES} random messages of three words:")
    for name, frame in frames.items():
        rng = random.Random(SEED)
        unique = 0
        for _ in range(MESSAGES):
            groups = [tuple(rng.randint(1, machine.INPUTS) for _ in range(rng.randint(1, 3))) for _ in range(3)]
            start = rng.randint(1, machine.POINTERS)
            words = machine.text_of(frame.write(start, groups)).split()
            ways, found = frame.read(words)
            assert ways >= 1
            assert machine.text_of(frame.write(*found)).split() == words
            unique += ways == 1

        print(f"  {name:<56} all read back; one reading only {unique}")


def prose_words(reading: str) -> Counter:
    counts: Counter = Counter()
    for paragraphs in probes._as_folio_dict(harness.load_b(reading)).values():
        for paragraph in paragraphs:
            for line in paragraph:
                counts.update(word for word in line if word.isalpha() and word.startswith("q"))

    return counts


if __name__ == "__main__":
    main()
