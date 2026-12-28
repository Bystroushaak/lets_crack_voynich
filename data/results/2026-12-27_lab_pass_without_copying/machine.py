"""
The cell pass-without-copying of the table of operations.

Anchor: f85r1.19 `okchy okchdy otchedy dam,lam`. The table writes `otchedy` as one round of the four pointers
back to the first: ot . ch . e . d . y on pointers 2 1 4 3 2. It cannot write `okchy` and `okchdy`. If the hand
may pass one pointer without copying, the three words are the same round and differ only in which pointers are
passed.

Passing one pointer of four means taking the opposite one. The null of the same size gives the hand another
extra move between two pieces of a word instead: the other neighbour (two pointers passed) or the same pointer
again (three passed).

Counted: the anchor, the places of the table, the word types of Currier B prose as a scale only, and the same on
tables with the pieces dealt among the cells. Both ways: messages written with the extra move are read back.

Run from the repository root:
    python3 -B data/results/2026-12-27_lab_pass_without_copying/machine.py --reading zl
"""

from __future__ import annotations

import sys
import random
import argparse
import itertools
from pathlib import Path
from collections import Counter
from dataclasses import replace

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

import probes
import harness
import table as machine

ANCHOR = "f85r1.19"
LADDER = ["okchy", "okchdy", "otchedy"]
SEED = 20261227
MESSAGES = 200
DEALT = 12
COMMON = 1500
PASSED = "opposite pointer (one passed)"
MOVES = {
    "no extra move": (),
    PASSED: (1,),
    "other neighbour (two passed)": (2,),
    "same pointer again (three passed)": (3,),
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl")
    args = parser.parse_args()
    rng = random.Random(SEED)
    loaded = machine.loaded_table()
    frame = machine.Frame.from_table(loaded)
    frames = {name: replace(frame, passes=frozenset(passes)) for name, passes in MOVES.items()}

    show_anchor(frames, loaded)
    check_both_ways(frames, rng)
    show_places(frames, loaded)
    words = prose_words(args.reading)
    show_corpus(frames, words, args.reading)
    show_dealt(frame, words, rng)


def show_anchor(frames: dict[str, machine.Frame], loaded: dict) -> None:
    """
    Every word of the anchor alone, then what each space wants: how many pointers the hand has to move across it
    (0 holds the pointer of the last piece, 1 is the next pointer, 2 the opposite one) for the pair to be read.
    """
    place = next(place for place in loaded["place"] if place["locus"] == ANCHOR)
    line = machine.readings_of(place["words"])[0]
    print(f"Anchor {ANCHOR}: {place['words']}")
    for name, frame in frames.items():
        alone = "  ".join(f"{word} {frame.read([word])[0]}" for word in line)
        print(f"  {name:<34} readings alone: {alone}")

    print("\n  Readings of two words next to each other by the move across the space (0 hold, 1 next, 2 opposite, 3):")
    for name in list(frames)[:2]:
        for pair in itertools.pairwise(line):
            found = [replace(frames[name], across=across).read(list(pair))[0] for across in range(machine.POINTERS)]
            print(
                f"    {name:<34} {' '.join(pair):<18} {'  '.join(f'{across}: {ways}' for across, ways in enumerate(found))}"
            )

    frame = replace(frames[PASSED], across=0)
    ways, found = frame.read(LADDER)
    print(f"\n  The three words with one pointer passed and the pointer held, first of {ways} readings (- is a pass):")
    start, groups = found
    for word, row in zip(LADDER, frame.write(start, groups)):
        steps = "  ".join(f"{pointer}:{piece or '-':<3}" for pointer, _, piece in row)
        print(f"    {word:<8} {steps}   inputs {' '.join(str(number) for _, number, _ in row)}")

    for name, frame in frames.items():
        counted = "  ".join(f"across {across}: {replace(frame, across=across).read(LADDER)[0]}" for across in range(3))
        print(f"  {name:<34} the three as a line, {counted}")


def check_both_ways(frames: dict[str, machine.Frame], rng: random.Random) -> None:
    print(f"\nBoth ways, {MESSAGES} random messages of three words, the extra move used where the dice say so:")
    for name, frame in frames.items():
        unique = 0
        used = 0
        for _ in range(MESSAGES):
            groups = [random_group(frame, rng) for _ in range(3)]
            start = rng.randint(1, machine.POINTERS)
            words = machine.text_of(frame.write(start, groups)).split()
            ways, found = frame.read(words)
            assert ways >= 1
            assert machine.text_of(frame.write(*found)).split() == words
            used += any(0 in group for group in groups)
            if ways == 1:
                assert found == (start, groups)
                unique += 1

        print(f"  {name:<34} all read back; one reading only {unique:>3}; messages that use the move {used}")


def random_group(frame: machine.Frame, rng: random.Random) -> tuple[int, ...]:
    group = [rng.randint(1, machine.INPUTS)]
    for _ in range(rng.randint(0, 2)):
        if frame.passes and rng.random() < 0.3:
            group.extend([0] * min(frame.passes))

        group.append(rng.randint(1, machine.INPUTS))

    return tuple(group)


def show_places(frames: dict[str, machine.Frame], loaded: dict) -> None:
    print(f"\nThe {len(loaded['place'])} places of the table: lines read whole, words written alone")
    for name, frame in frames.items():
        whole = []
        written = 0
        total = 0
        for place in loaded["place"]:
            readings = machine.readings_of(place["words"])
            if any(frame.read(line)[0] for line in readings):
                whole.append(place["locus"])

            best = max(readings, key=lambda line: sum(frame.read([word])[0] > 0 for word in line))
            written += sum(frame.read([word])[0] > 0 for word in best)
            total += len(best)

        print(f"  {name:<34} lines {len(whole)} {whole}   words {written} of {total}")


def show_corpus(frames: dict[str, machine.Frame], words: Counter, reading: str) -> None:
    tokens = sum(words.values())
    print(f"\nScale only, Currier B prose in {reading}: {tokens} words, the {len(words)} most common types of them")
    for name, frame in frames.items():
        written = sum(count for word, count in words.items() if frame.read([word])[0])
        print(f"  {name:<34} written alone {written:>6} ({written / tokens:.1%})")


def show_dealt(frame: machine.Frame, words: Counter, rng: random.Random) -> None:
    """
    The same four moves on tables with the same pieces dealt among the cells: what any extra move is worth.
    """
    tokens = sum(words.values())
    shares: dict[str, list[float]] = {name: [] for name in MOVES}
    for _ in range(DEALT):
        pieces = [piece for row in frame.pieces for piece in row]
        rng.shuffle(pieces)
        rows = tuple(tuple(pieces[row * machine.INPUTS :][: machine.INPUTS]) for row in range(machine.POINTERS))
        for name, passes in MOVES.items():
            dealt = replace(frame, pieces=rows, passes=frozenset(passes))
            shares[name].append(sum(count for word, count in words.items() if dealt.read([word])[0]) / tokens)

    print(f"\nThe same on {DEALT} tables with the pieces dealt among the cells (share of words written alone):")
    for name, found in shares.items():
        print(f"  {name:<34} mean {sum(found) / len(found):.1%}   least {min(found):.1%}   most {max(found):.1%}")


def prose_words(reading: str) -> Counter:
    counts: Counter = Counter()
    for paragraphs in probes._as_folio_dict(harness.load_b(reading)).values():
        for paragraph in paragraphs:
            for line in paragraph:
                counts.update(word for word in line if word.isalpha())

    return Counter(dict(counts.most_common(COMMON)))


if __name__ == "__main__":
    main()
