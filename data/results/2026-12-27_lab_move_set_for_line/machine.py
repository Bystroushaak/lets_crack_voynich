"""
The cell move-set-for-the-line of the table of operations.

Anchor: f85r1.19 `otchedy dam lam`, f85r1.5 `kedy tedy tdam`, f66r.51 `okedy qokeedy qokal`. Where the table
writes two words next to each other in one way only, the pointer has to move a known number of pointers across
the space between them. No such number holds for the whole text (cell hold-across-space, neon_astrolab). Inside
these lines the number repeats: 2 and 2, 1 and 1, 3 and 3.

Operation: at a space the hand moves the same number of pointers through the whole line; the number is set for
the line. The reader finds it at the first space where only one move fits.

Count: among the spaces of one line that allow one move only, how often two of them want the same move.
Null: the same words shuffled inside their line, which keeps what rhyming neighbours do on their own.
Plant: the machine writes every line with one move for the line (must stand out) and with a move drawn anew at
every space (must not).

Run from the repository root:
    python3 -B data/results/2026-12-27_lab_move_set_for_line/machine.py --reading zl
"""

from __future__ import annotations

import sys
import random
import argparse
import functools
import itertools
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import replace

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB))

import probes
import harness
import table as machine

SEED = 20261227
SHUFFLES = 200
PLANTS = 20
SHOWN = ("f66r.51", "f66r.54", "f85r1.3", "f85r1.5", "f85r1.19", "f85r1.24")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl")
    args = parser.parse_args()
    rng = random.Random(SEED)
    frame = machine.Frame.from_table(machine.loaded_table())
    spans = functools.cache(frame.spans)

    clean = clean_lines()
    check_spans(frame, spans, clean)
    show_places(spans, clean)
    judge("the clean pages f66r and f85r1", list(clean.values()), spans, rng)
    prose = prose_lines(args.reading)
    judge(f"Currier B prose in {args.reading} (scale only)", prose, spans, rng)
    check_the_test(frame, spans, prose, rng)


def check_spans(frame: machine.Frame, spans, clean: dict[str, list[str]]) -> None:
    """
    The moves read off the spans of two words are the moves with which the machine reads the two words.
    """
    pairs = {pair for line in clean.values() for pair in itertools.pairwise(line)}
    for first, second in pairs:
        read = {across for across in range(machine.POINTERS) if replace(frame, across=across).read([first, second])[0]}
        assert read == moves_of(spans, first, second), (first, second)

    print(f"Moves from spans agree with the reader on all {len(pairs)} pairs of words of the clean pages")


def show_places(spans, clean: dict[str, list[str]]) -> None:
    print("\nThe move across each space (. = the table does not write both words, ? = more than one move fits):")
    for locus in SHOWN:
        line = clean[locus]
        shown = [line[0]]
        for first, second in itertools.pairwise(line):
            moves = moves_of(spans, first, second)
            shown.append(f"[{'.' if not moves else next(iter(moves)) if len(moves) == 1 else '?'}]")
            shown.append(second)

        print(f"  {locus:<9} {' '.join(shown)}")


def judge(name: str, lines: list[list[str]], spans, rng: random.Random) -> tuple[float, float]:
    known = Counter(move for line in lines for move in single_moves(spans, line))
    same, pairs = agreement(spans, lines)
    shuffled = [share(*agreement(spans, [rng.sample(line, len(line)) for line in lines])) for _ in range(SHUFFLES)]
    mean, spread = statistics.mean(shuffled), statistics.pstdev(shuffled)
    reached = sum(value >= share(same, pairs) for value in shuffled)
    z = (share(same, pairs) - mean) / spread if spread else 0.0
    print(f"\n{name}: {len(lines)} lines, {sum(known.values())} spaces with one move only", end="")
    print("  (" + ", ".join(f"move {move}: {known[move]}" for move in range(machine.POINTERS)) + ")")
    print(f"  two such spaces of one line want the same move: {same} of {pairs} ({share(same, pairs):.1%})")
    print(
        f"  the same words shuffled in the line: {mean:.1%} +- {spread:.1%}, z {z:+.1f}, reached by {reached} of {SHUFFLES}"
    )
    return z, share(same, pairs)


def check_the_test(frame: machine.Frame, spans, lines: list[list[str]], rng: random.Random) -> None:
    """
    Lines written by the machine from the words of the manuscript: the inputs of every word it writes alone, with
    one move for the whole line or with a move drawn anew at every space.
    """
    groups = {word: frame.read([word])[1][1][0] for line in lines for word in line if spans(word)}
    print(f"\nCheck of the test on {PLANTS} planted texts each (inputs of {len(groups)} words the table writes):")
    for name, per_line in (("one move for the line", True), ("a move drawn at every space", False)):
        scores = []
        for _ in range(PLANTS):
            planted = [
                written(frame, [groups[word] for word in line if word in groups], per_line, rng) for line in lines
            ]
            planted = [line for line in planted if len(line) >= 2]
            planted_spans = functools.cache(frame.spans)
            same, pairs = agreement(planted_spans, planted)
            null = [
                share(*agreement(planted_spans, [rng.sample(line, len(line)) for line in planted])) for _ in range(20)
            ]
            scores.append((share(same, pairs), (share(same, pairs) - statistics.mean(null)) / statistics.pstdev(null)))

        shares, zs = zip(*scores)
        print(
            f"  {name:<28} agreement {min(shares):.1%} to {max(shares):.1%}; z {min(zs):+.1f} to {max(zs):+.1f}; z at +3 or more in {sum(z >= 3 for z in zs)} of {PLANTS}"
        )


def written(frame: machine.Frame, groups: list[tuple[int, ...]], per_line: bool, rng: random.Random) -> list[str]:
    """
    One line: both ways for a move held through the line, word by word for moves drawn at every space.
    """
    if not groups:
        return []

    start = rng.randint(1, machine.POINTERS)
    if per_line:
        held = replace(frame, across=rng.randrange(machine.POINTERS))
        words = machine.text_of(held.write(start, groups)).split()
        assert held.read(words)[0] >= 1
        return words

    words = []
    for group in groups:
        row = frame.write(start, [group])[0]
        words.append("".join(piece for _, _, piece in row))
        start = (row[-1][0] - 1 + rng.randrange(machine.POINTERS) * frame.step) % machine.POINTERS + 1

    return words


def agreement(spans, lines: list[list[str]]) -> tuple[int, int]:
    same = 0
    pairs = 0
    for line in lines:
        moves = Counter(single_moves(spans, line))
        total = sum(moves.values())
        pairs += total * (total - 1) // 2
        same += sum(count * (count - 1) // 2 for count in moves.values())

    return same, pairs


def share(same: int, pairs: int) -> float:
    return same / pairs if pairs else 0.0


def single_moves(spans, line: list[str]) -> list[int]:
    found = [moves_of(spans, first, second) for first, second in itertools.pairwise(line)]
    return [next(iter(moves)) for moves in found if len(moves) == 1]


def moves_of(spans, first: str, second: str) -> set[int]:
    """
    How many pointers the hand may move across the space between two words: from the last pointer of the first
    to the first pointer of the second, counted against the clock as the frame steps.
    """
    return {(end - start) % machine.POINTERS for _, end in spans(first) for start, _ in spans(second)}


def clean_lines() -> dict[str, list[str]]:
    return {
        line.locus: machine.readings_of(line.raw_text)[0]
        for page in ("f66r", "f85r1")
        for line in harness.load_clean(page)
        if len(machine.readings_of(line.raw_text)[0]) >= 2
    }


def prose_lines(reading: str) -> list[list[str]]:
    lines = []
    for paragraphs in probes._as_folio_dict(harness.load_b(reading)).values():
        for paragraph in paragraphs:
            lines.extend(words for line in paragraph if len(words := [word for word in line if word.isalpha()]) >= 2)

    return lines


if __name__ == "__main__":
    main()
