"""
The beak of ring 3 set on a row sign: is the drawn wheel by itself a configuration a reader can read?

Question  RemoteFox reads a beak `v` as a pointer at what stands above it: the beak of ring 3 points at the row.
          His prior of 15 Dec 2026: every sign of the row is a letter, to encipher it one turns to the sign.
          The row repeats four times, so one letter stands under the beak at four turns of the inner disc.
          If the wheel is built for this, a word should tell the turn up to the letter: the same word cut from
          other items should come at turns that put the beak on the same letter.
          This asks the drawing only; no manuscript text is used for the verdict.
Machine   discs 12|34. The inner disc (rings 3, 4) is turned until the beak `v` of ring 3 points at a row sign;
          68 turns, one per place of the row as it is drawn (the four copies of a sign are 78 to 103 degrees
          apart, not 90). A word is one piece of ring 1 and one piece of ring 3 or 4 under one thread at that
          turn, in either order (box.wheel.compose pieces: a whole item or one cut).
Writer    write(letter): the words that can be cut at a turn with the beak on that letter.
Reader    read(word): the letters of all turns at which the word can be cut. A word is readable when that is one
          letter; assert read(word) == {letter} for every readable word write() gives.
Measure   meet: pairs of ways to cut the same word from different pairs of items that put the beak on the same
          letter (the row sign nearest to the beak at the middle turn of the way), as a share of all such pairs.
          Chance is about 1/17. Beside it the share of readable words and how many of the 17 letters have one.
Null      --dealt N wheels with the items of rings 1, 3, 4 dealt among places of as many signs
          (box.wheel.dealt_items, matched), one process each. The row and the angle of the beak stay as drawn.
          Here the dealt wheels judge the arrangement of the inscriptions, which is the question.
Check     --plant: ring 1 is made four-fold on purpose (the pieces over the first quarter of the row repeated
          over the same signs of the other three quarters) before the count; meet must rise far above the dealt
          wheels.
Merged    `f` and `p` of place 9 are one letter; a letter is the place in the row, 0 to 16.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 results/2026-12-23_f57v_beak_letter/beak_letter.py --dealt 60
"""

from __future__ import annotations

import argparse
import statistics
import multiprocessing
from collections import Counter
from collections import defaultdict
from dataclasses import dataclass
from concurrent.futures import ProcessPoolExecutor

from box import wheel
from box import sources
from box.wheel import compose
from box.wheel import dealt_items

Letters = tuple[str, ...]

LAYOUT = "12|34"
DRAWN = 0
ROW = 2
OUTER = 1
INNER = (3, 4)
BEAK_RING = 3
BEAK = "v"
QUARTER = 17
WORKERS = 2
PAGES = ("f85r1", "f66r")


def main() -> None:
    args = parse_args()
    seeds = [DRAWN] + list(range(1, args.dealt + 1))

    with ProcessPoolExecutor(
        max_workers=args.workers, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1
    ) as pool:
        counted = list(pool.map(count, seeds, [args.plant] * len(seeds)))

    drawn, others = counted[0], counted[1:]
    name = "planted wheel" if args.plant else "drawn wheel"
    print(
        f"{name}: {drawn.ways} ways, {drawn.words} words; same word from other items {drawn.pairs} pairs, "
        f"{drawn.meeting} put the beak on the same letter, share {drawn.meet:.4f} (chance about {1 / QUARTER:.4f})"
    )
    print(
        f"{name}: words that can be cut with the beak on a sign {drawn.cut}, readable (one letter) {drawn.readable}, "
        f"share {drawn.read:.4f}; letters with a readable word {drawn.letters} of {QUARTER}"
    )
    for line in drawn.shown:
        print("  " + line)

    if others:
        for label, value in (("meet", lambda one: one.meet), ("readable", lambda one: one.read)):
            dealt = [value(one) for one in others]
            print(
                f"dealt {len(dealt)}x, {label}: mean {statistics.mean(dealt):.4f}, min {min(dealt):.4f}, "
                f"max {max(dealt):.4f}; {sum(one >= value(drawn) for one in dealt)} reach {value(drawn):.4f}"
            )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--dealt", type=int, default=60)
    parser.add_argument("--plant", action="store_true", help="ring 1 made four-fold before the count")
    parser.add_argument("--workers", type=int, default=WORKERS)
    return parser.parse_args()


def count(seed: int, plant: bool) -> Counted:
    """The counts for one wheel: the drawn one (seed DRAWN) or the one dealt by the seed. One wheel per process."""
    row = sources.wheel.glyphs(ROW)
    signs = [middle(sign.start, sign.end) for sign in row]
    beak = next(middle(item.start, item.end) for item in sources.wheel.glyphs(BEAK_RING) if item.text == BEAK)
    if seed != DRAWN:
        dealt_items.install(seed, matched=True)

    pieces = compose.pieces(wheel.Wheel(discs=LAYOUT, stacked=False), sides=(compose.FRONT,))
    outer = [piece for piece in pieces if piece.ring == OUTER]
    inner = [piece for piece in pieces if piece.ring in INNER]
    if plant and seed == DRAWN:
        outer = four_fold(outer, signs)

    turns = [(sign - beak) % 360 for sign in signs]
    ways = ways_of(outer, inner)
    pairs, meeting = meetings(ways, turns)
    letters_of = read_all(ways, turns)
    readable = {word: next(iter(letters)) for word, letters in letters_of.items() if len(letters) == 1}

    for letter in range(QUARTER):
        for word in write(letter, readable):
            assert read(word, letters_of) == {letter}, (word, letter)

    return Counted(
        ways=sum(len(found) for found in ways.values()),
        words=len(ways),
        pairs=pairs,
        meeting=meeting,
        cut=len(letters_of),
        readable=len(readable),
        letters=len(set(readable.values())),
        shown=tuple(show(readable, row)) if seed == DRAWN else (),
    )


def ways_of(outer: list, inner: list) -> dict[Letters, list[Way]]:
    """Every word of one outer and one inner piece, with the turn of the inner disc that lays them on one ray."""
    ways: dict[Letters, list[Way]] = defaultdict(list)
    for first in outer:
        for second in inner:
            for outer_arc in first.arcs:
                for inner_arc in second.arcs:
                    turn = (middle(*outer_arc) - middle(*inner_arc)) % 360
                    reach = (width(*outer_arc) + width(*inner_arc)) / 2
                    items = (first.place, second.ring, second.place)
                    for front in first.readings:
                        for back in second.readings:
                            ways[front + back].append(Way(turn, reach, items))
                            ways[back + front].append(Way(turn, reach, items))
    return ways


def meetings(ways: dict[Letters, list[Way]], turns: list[float]) -> tuple[int, int]:
    """Pairs of ways of one word from different items, and how many of them put the beak on the same letter."""
    pairs = meeting = 0
    for found in ways.values():
        everyone: Counter[int] = Counter()
        by_items: dict[tuple, Counter[int]] = defaultdict(Counter)
        for way in found:
            letter = nearest(way.turn, turns) % QUARTER
            everyone[letter] += 1
            by_items[way.items][letter] += 1

        pairs += couples(sum(everyone.values())) - sum(couples(sum(own.values())) for own in by_items.values())
        meeting += sum(couples(times) for times in everyone.values()) - sum(
            couples(times) for own in by_items.values() for times in own.values()
        )
    return pairs, meeting


def couples(count: int) -> int:
    return count * (count - 1) // 2


def nearest(angle: float, marks: list[float]) -> int:
    """The index of the mark nearest to the angle on the circle."""
    return min(range(len(marks)), key=lambda index: apart(angle, marks[index]))


def read_all(ways: dict[Letters, list[Way]], turns: list[float]) -> dict[Letters, set[int]]:
    """For every word the letters under the beak at the turns where the word can be cut."""
    letters_of: dict[Letters, set[int]] = {}
    for word, found in ways.items():
        letters = {
            place % QUARTER for way in found for place, turn in enumerate(turns) if apart(turn, way.turn) <= way.reach
        }
        if letters:
            letters_of[word] = letters
    return letters_of


def write(letter: int, readable: dict[Letters, int]) -> list[Letters]:
    """The words a reader takes for this letter and for no other."""
    return [word for word, own in readable.items() if own == letter]


def read(word: Letters, letters_of: dict[Letters, set[int]]) -> set[int]:
    return letters_of.get(word, set())


def four_fold(outer: list, signs: list[float]) -> list:
    """Ring 1 with the pieces over the first quarter of the row repeated over the same signs of the other three."""
    planted = []
    for piece in outer:
        over = nearest(middle(*piece.arcs[0]), signs)
        if over >= QUARTER:
            continue

        for step in range(4):
            shift = signs[over + step * QUARTER] - signs[over]
            planted.append(
                Planted(
                    ring=piece.ring,
                    place=(piece.place, step),
                    readings=piece.readings,
                    arcs=tuple(((low + shift) % 360, (high + shift) % 360) for low, high in piece.arcs),
                )
            )
    return planted


def show(readable: dict[Letters, int], row: list) -> list[str]:
    """Readable words that stand on the two pages read from the scan, by letter."""
    on_pages: Counter[Letters] = Counter()
    for name in PAGES:
        for word in sources.page(name).words():
            for reading in word.readings():
                if reading in readable:
                    on_pages[reading] += 1
                    break

    by_letter: dict[int, list[str]] = defaultdict(list)
    for word, times in on_pages.most_common():
        by_letter[readable[word]].append(f"{''.join(word)}×{times}")
    return [f"{row[letter].text:6} {' '.join(words)}" for letter, words in sorted(by_letter.items())]


def middle(low: float, high: float) -> float:
    return (low + width(low, high) / 2) % 360


def width(low: float, high: float) -> float:
    return (high - low) % 360


def apart(first: float, second: float) -> float:
    return abs((first - second + 180) % 360 - 180)


@dataclass(frozen=True)
class Way:
    turn: float
    reach: float
    items: tuple


@dataclass(frozen=True)
class Planted:
    ring: int
    place: tuple[int, int]
    readings: tuple[Letters, ...]
    arcs: tuple[tuple[float, float], ...]


@dataclass(frozen=True)
class Counted:
    ways: int
    words: int
    pairs: int
    meeting: int
    cut: int
    readable: int
    letters: int
    shown: tuple[str, ...]

    @property
    def meet(self) -> float:
        return self.meeting / self.pairs if self.pairs else 0.0

    @property
    def read(self) -> float:
        return self.readable / self.cut if self.cut else 0.0


if __name__ == "__main__":
    main()
