"""
The drawn wheel f57v with a free thread: does a word carry its own setting, so that a reader needs no key?

Question: every way of linking the setting of one word to the next is closed on the text (a turn held along a stretch,
a step, the place left by the word before; main repo L29, L30, I316, I319), so the setting must be fresh at every word
and the word alone must tell it. RemoteFox, 23 Dec 2026 (skill voynich-astrolab; translated), on the message lying in
the movement of the wheel: "i agree with that movement of the wheel, that is my thesis"; that a word then says where
the wheel stands is the agents' wording of it, not his. RemoteFox, 10 Nov 2026 (main repo,
scripts/box/wheel/dialing.py; translated): "what if you simply set something (i will say a beak, but maybe it is not
a beak ...) on the letter you want to encipher". Put together in the plainest way, by the agent: the hand turns a
disc until its dial lies on the letter's sign
of the row, lays a thread over the wheel wherever it likes and copies along it. The reader finds the thread from the
first piece and the turn of the disc from the second, and reads the letter under the dial. No table, no key, no
state carried between words. Does the drawn wheel let a reader do that?

Machine: inscriptions and angles are constants read from box.sources.wheel (the drawn f57v, angles by unit measured
on the scan); nothing on the rings is chosen. Layout 12|3|4: rings 1 and 2 stand, ring 3 and ring 4 turn each by
itself, the dial of a disc is the bare `v` of its ring. A state is (item of ring 1, cut in it, disc, item of the disc,
cut in it). Shape `outer`: the word is the units of the ring-1 item before its cut and the units of the disc's item
from its cut on; shape `inner` the mirror (the disc's item before its cut, the ring-1 item from its cut on). The turn
of the disc is what brings the two cuts onto one ray; the letter is the sign of the row nearest to the dial at that
turn (one of 17, the four copies of the row alike).
Writer: a state gives its word and its letter. Reader: a word gives every (disc, letter) that some state writes it
with. A word reads when that is one letter.
Measure: words of the clean prose (f66r, f85r1) the shape writes, and of those the words that read as one letter;
over all states of the wheel, the states whose word reads as one letter and the signs of the row that have one.
Null: the same on wheels with the items of rings 1, 3, 4 dealt among places of items with as many signs
(box.wheel.dealt_items, matched; the marks and so the dials stay).
Checks: both ways over every state (the reader returns the writer's letter among its letters); `plant` writes a text
from states of the drawn wheel that read as one letter, which the drawn wheel must read back whole and a dealt wheel
must not; `--unique` gives every item an inscription of its own, on which every state must read.
Expected before the run (pencil check of 1 Jan 2027 on the clean prose, 100 dealt wheels): about a third of the words
written, about 40 read as one letter, the drawn wheel in the middle of the dealt ones.
Merged: a gallows inside a bench is read as the gallows and the bench (the forced cell
gallows-into-bench-after-bench); a word is cut into the units the wheel has, longest first.

Run from the repository root: python3 -B
data/results/2027-01-01_lab_self_setting/machine.py text --deals 200
"""

from __future__ import annotations

import sys
import random
import argparse
import statistics
import importlib.util
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

from box.wheel import dealt_items
from box.sources import wheel as data

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESIDUE = LAB.parent / "2026-12-30_lab_wheel_residue/machine.py"
OUTER = 1
ROW = 2
DISCS = (3, 4)
SIGNS = 17
SHAPES = ("outer", "inner")
ANCHOR = "f66r.54"
BENCHED = (("ckh", "kch"), ("cth", "tch"), ("cph", "pch"), ("cfh", "fch"))

Word = tuple[str, ...]
Letter = tuple[int, int]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("text", "states", "plant", "line"))
    parser.add_argument("--shape", default="outer", choices=SHAPES)
    parser.add_argument("--least", type=int, default=1, help="fewest units in either piece")
    parser.add_argument("--deals", type=int, default=100)
    parser.add_argument("--unique", action="store_true", help="control: every item an inscription of its own")
    parser.add_argument("--rest", choices=("zl", "it"), help="the rest of the B prose instead of the clean pages")
    parser.add_argument("--name", default=ANCHOR, help="the line shown by `line`")
    parser.add_argument("--seed", type=int, default=20270101)
    args = parser.parse_args()

    {"text": show_text, "states": show_states, "plant": show_plant, "line": show_line}[args.command](args)


def show_text(args: argparse.Namespace) -> None:
    drawn = Wheel.drawn(args.unique)
    words = Counter(word for _, row in text_rows(args, drawn) for word in row)
    print(
        f"shape {args.shape}, pieces of at least {args.least}, {args.rest or 'clean prose'}: {sum(words.values())} words"
    )
    mine = counted(words, drawn.readings(args.shape, args.least))
    theirs = [counted(words, wheel.readings(args.shape, args.least)) for wheel in dealt(drawn, args)]
    compared(mine, theirs)

    found = drawn.readings(args.shape, args.least)
    row = drawn.signs()
    for word, count in words.most_common(400):
        letters = found.get(word)
        if letters and count >= 3:
            names = " ".join(f"d{disc}:{row[letter]}" for disc, letter in sorted(letters))
            print(f"  {count:3d} {''.join(word):12s} {len(letters):2d}  {names[:110]}")


def show_states(args: argparse.Namespace) -> None:
    drawn = Wheel.drawn(args.unique)
    print(
        f"shape {args.shape}, pieces of at least {args.least}, wheel {'with unique items' if args.unique else 'drawn'}"
    )
    mine = capacity(drawn, args)
    theirs = [capacity(wheel, args) for wheel in dealt(drawn, args)]
    compared(mine, theirs)


def show_plant(args: argparse.Namespace) -> None:
    drawn = Wheel.drawn(False)
    rng = random.Random(args.seed)
    found = drawn.readings(args.shape, args.least)
    plain = [state for state in drawn.states(args.shape, args.least) if len(found[state.word]) == 1]
    planted = [rng.choice(plain) for _ in range(sum(len(row.raw) for row in residue().clean_rows()))]
    print(
        f"plant: {len(planted)} words written by states of the drawn wheel that read as one letter ({len(plain)} such states)"
    )

    mine = read_back(planted, found)
    theirs = [read_back(planted, wheel.readings(args.shape, args.least)) for wheel in dealt(drawn, args)]
    compared(mine, theirs)


def show_line(args: argparse.Namespace) -> None:
    drawn = Wheel.drawn(False)
    row = drawn.signs()
    words = next(words for place, words in text_rows(args, drawn) if place == args.name)
    by_word = defaultdict(list)
    for state in drawn.states(args.shape, args.least):
        by_word[state.word].append(state)

    print(f"{args.name}, shape {args.shape}:")
    for word in words:
        states = by_word.get(word, [])
        letters = sorted({(state.disc, state.letter) for state in states})
        print(f"  {''.join(word):10s} {len(letters)} letters" + ("" if states else ": not written"))
        for state in states[:6]:
            print(f"      {state.cuts}  turn {state.turn:+7.1f}  dial of disc {state.disc} on {row[state.letter]}")


def compared(mine: dict[str, int], theirs: list[dict[str, int]]) -> None:
    for key, value in mine.items():
        if not theirs:
            print(f"  {key:44s} {value:6d}")
            continue

        values = [count[key] for count in theirs]
        above = sum(1 for other in values if other >= value)
        print(
            f"  {key:44s} drawn {value:6d}; dealt mean {statistics.mean(values):8.1f}, {min(values)} to {max(values)}; dealt >= drawn on {above} of {len(values)}"
        )


def counted(words: Counter, found: dict[Word, set[Letter]]) -> dict[str, int]:
    written = one = known = 0
    for word, count in words.items():
        letters = found.get(word)
        if not letters:
            continue

        written += count
        one += count * (len(letters) == 1)
        known += count * any(sum(1 for on, _ in letters if on == disc) == 1 for disc in DISCS)

    return {"written in the shape": written, "read as one letter": one, "one letter if the disc is known": known}


def capacity(wheel: Wheel, args: argparse.Namespace) -> dict[str, int]:
    found = wheel.readings(args.shape, args.least)
    states = wheel.states(args.shape, args.least)
    for state in states:
        assert (state.disc, state.letter) in found[state.word], state

    plain = [state for state in states if len(found[state.word]) == 1]
    counts = {"states": len(states), "states that read as one letter": len(plain)}
    for disc in DISCS:
        counts[f"signs of the row with such a state, disc {disc}"] = len({s.letter for s in plain if s.disc == disc})

    return counts


def read_back(planted: list[State], found: dict[Word, set[Letter]]) -> dict[str, int]:
    written = one = right = 0
    for state in planted:
        letters = found.get(state.word, set())
        written += bool(letters)
        one += len(letters) == 1
        right += letters == {(state.disc, state.letter)}

    return {"written in the shape": written, "read as one letter": one, "read as the letter written": right}


def dealt(drawn: Wheel, args: argparse.Namespace) -> list[Wheel]:
    rng = random.Random(args.seed)
    return [drawn.dealt(rng) for _ in range(args.deals)]


def text_rows(args: argparse.Namespace, wheel: Wheel) -> list[tuple[str, list[Word]]]:
    units = wheel.units()
    rows = residue().rest_rows(args.rest) if args.rest else residue().clean_rows()
    return [(row.place, [cut_into(word, units) for word in row.raw]) for row in rows]


def cut_into(word: str, units: set[str]) -> Word:
    """The word as units of the wheel, longest first; a gallows inside a bench as the gallows and the bench."""
    for benched, undone in BENCHED:
        word = word.replace(benched, undone)

    longest = max(len(unit) for unit in units)
    found = []
    at = 0
    while at < len(word):
        size = next(
            size for size in range(min(longest, len(word) - at), 0, -1) if word[at : at + size] in units or size == 1
        )
        found.append(word[at : at + size])
        at += size

    return tuple(found)


def residue():
    if "residue" not in sys.modules:
        spec = importlib.util.spec_from_file_location("residue", RESIDUE)
        module = importlib.util.module_from_spec(spec)
        sys.modules["residue"] = module
        spec.loader.exec_module(module)

    return sys.modules["residue"]


def apart(one: float, other: float) -> float:
    return abs((one - other + 180.0) % 360.0 - 180.0)


@dataclass(frozen=True)
class State:
    disc: int
    letter: int
    word: Word
    turn: float
    cuts: str


@dataclass
class Wheel:
    """
    The rings as box.sources.wheel gives them (or dealt), and whether every item is to count as its own inscription.
    """

    rings: dict[int, tuple[data.GlyphItem, ...]]
    row: tuple[data.GlyphItem, ...]
    unique: bool

    @classmethod
    def drawn(cls, unique: bool) -> Wheel:
        return cls({ring: tuple(data.glyphs(ring)) for ring in (OUTER, *DISCS)}, tuple(data.glyphs(ROW)), unique)

    def dealt(self, rng: random.Random) -> Wheel:
        return Wheel(dealt_items.dealt_rings(self.rings, rng, matched=True), self.row, self.unique)

    def signs(self) -> tuple[str, ...]:
        return tuple(item.text for item in self.row)[:SIGNS]

    def units(self) -> set[str]:
        return {unit.eva for items in self.rings.values() for item in items for unit in item.units}

    def texts(self, item: data.GlyphItem) -> Word:
        if self.unique:
            return tuple(f"{item.ring}.{item.place}.{unit.index}" for unit in item.units)

        return tuple(unit.eva for unit in item.units)

    def letter_at(self, angle: float) -> int:
        nearest = min(self.row, key=lambda item: apart(angle % 360.0, (item.units[0].start + item.units[-1].end) / 2))
        return nearest.place % SIGNS

    def states(self, shape: str, least: int) -> list[State]:
        found = []
        for disc in DISCS:
            dial = next(item for item in self.rings[disc] if item.text == "v")
            beak = (dial.units[0].start + dial.units[-1].end) / 2
            for standing in self.rings[OUTER]:
                for turning in self.rings[disc]:
                    first, second = (standing, turning) if shape == "outer" else (turning, standing)
                    found.extend(self.cut_pairs(first, second, standing, disc, beak, least))

        return found

    def cut_pairs(self, first, second, standing, disc: int, beak: float, least: int) -> list[State]:
        """Every state that copies the start of `first` up to a cut and the rest of `second` from a cut on."""
        found = []
        heads = self.texts(first)
        tails = self.texts(second)
        for stop in range(least, len(heads) + 1):
            for start in range(len(tails) - least + 1):
                before = first.units[stop - 1].end
                after = second.units[start].start
                turn = (before - after) if first is standing else (after - before)
                turn = (turn + 180.0) % 360.0 - 180.0
                cuts = f"r{first.ring} {''.join(heads[:stop])}|{''.join(heads[stop:])} + r{second.ring} {''.join(tails[:start])}|{''.join(tails[start:])}"
                found.append(State(disc, self.letter_at(beak + turn), heads[:stop] + tails[start:], turn, cuts))

        return found

    def readings(self, shape: str, least: int) -> dict[Word, set[Letter]]:
        found: dict[Word, set[Letter]] = defaultdict(set)
        for state in self.states(shape, least):
            found[state.word].add((state.disc, state.letter))

        return found


if __name__ == "__main__":
    main()
