"""
A trial reversible sequence of words using the I586 table.

All gaps are input boundaries. Use the three-contact I600 q spelling.
Use a proposed new arm only if the reader can distinguish it from
the ordinary arm and from other proposals. See plan.md.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_first_read/first_read.py "qokcheody cheodal" --start 3
python results/2026-12-18_pointer_first_read/first_read.py "1 6 13 1 8 16 / 12 4 9 11 14" --start 3 --write
"""

from __future__ import annotations

import sys
import argparse

from pathlib import Path
from typing import NamedTuple
from functools import lru_cache

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-18_pointer_q_copy"))

from q_copy import arm
from q_copy import emit
from q_copy import read
from q_copy import Slots
from q_copy import Words
from q_copy import entry
from q_copy import Groups
from q_copy import pieces
from q_copy import Options
from q_copy import possible
from q_copy import start_word

RULES = ("ordinary", "prefix", "single", "exact", "optional")
THREE = "three"


class Hand(NamedTuple):
    p: int
    slot: int
    phase: int


class Route(NamedTuple):
    words: Words
    inputs: Groups
    starts: tuple[int, ...]
    end: Hand

    def show(self) -> str:
        return " / ".join(" ".join(map(str, g)) for g in self.inputs)


def after(p: int, xs: Slots, phase: int) -> Hand:
    return Hand(arm(p, len(xs) - 1), xs[-1], (phase + xs[-1] - xs[0]) % 17)


def ordinary(hand: Hand) -> int:
    """I592 motion from the marks alone. Slot 1 has no I592 priority."""
    return start_word(hand.p, hand.phase, 1)


def proposal(hand: Hand, xs: Slots) -> int:
    if (hand.p, hand.slot, xs[0]) in ((2, 16, 12), (4, 8, 1), (4, 8, 15)):
        return arm(hand.p, 2)

    return entry(hand.p, hand.phase, xs)


@lru_cache(maxsize=24000)
def readings(w: str) -> Options:
    return tuple((p, xs) for p in range(1, 5) if (xs := read(p, w, THREE)))


@lru_cache(maxsize=16000)
def short_permission(p: int, xs: Slots) -> bool:
    """The first three pieces must exclude even a raw prefix from every other arm."""
    prefix = "".join(pieces(p, xs, THREE)[:3])
    return all(not possible(prefix, q, len(xs) <= 3) for q in range(1, 5) if p != q)


def accept_move(hand: Hand, w: str, p: int, xs: Slots, rule: str) -> bool:
    if rule == "prefix":
        return short_permission(p, xs)

    if rule == "single":
        return len(readings(w)) == 1

    if rule in ("exact", "optional"):
        return not any(q == ordinary(hand) or q == proposal(hand, ys) for q, ys in readings(w) if q != p)

    if rule == "ordinary":
        return False

    raise ValueError(rule)


def choose(hand: Hand, xs: Slots, rule: str) -> int:
    """Try the proposed move, then use the ordinary arm if it is not recoverable."""
    b = ordinary(hand)
    if rule == "ordinary":
        return b

    p = proposal(hand, xs)
    if p == b or accept_move(hand, emit(p, xs, THREE), p, xs, rule):
        return p

    return b


def take(hand: Hand, w: str, rule: str) -> tuple[int, Slots] | None:
    """Decode one word without knowing any later words."""
    b = ordinary(hand)
    for p, xs in readings(w):
        if p == b:
            if rule == "optional" or choose(hand, xs, rule) == b:
                return p, xs

            return None

    moves = [(p, xs) for p, xs in readings(w) if proposal(hand, xs) == p and accept_move(hand, w, p, xs, rule)]
    assert len(moves) <= 1
    return moves[0] if moves else None


def write(groups: Groups, start: int, phase: int = 0, rule: str = "exact", stay: frozenset[int] = frozenset()) -> Route:
    """With rule optional the writer may stay ordinary at selected zero-based word indices."""
    if stay and (rule != "optional" or any(i < 1 or i >= len(groups) for i in stay)):
        raise ValueError("Select indices of noninitial words under the optional rule.")
    if not groups or not all(groups) or start not in range(1, 5) or phase not in range(17) or rule not in RULES:
        raise ValueError("Check input, start, phase and rule.")

    starts, words = [], []
    hand = Hand(start, 0, phase)
    for i, xs in enumerate(groups):
        p = choose(hand, xs, rule) if i else start
        if i in stay:
            p = ordinary(hand)
        words.append(emit(p, xs, THREE))
        starts.append(p)
        hand = after(p, xs, hand.phase)

    return Route(tuple(words), groups, tuple(starts), hand)


def decode(words: Words, start: int, phase: int = 0, rule: str = "exact") -> Route | None:
    if not words or start not in range(1, 5) or phase not in range(17) or rule not in RULES:
        raise ValueError("Check words, start, phase and rule.")

    xs = read(start, words[0], THREE)
    if not xs:
        return None

    groups, starts = [xs], [start]
    hand = after(start, xs, phase)
    for w in words[1:]:
        move = take(hand, w, rule)
        if move is None:
            return None

        p, xs = move
        groups.append(xs)
        starts.append(p)
        hand = after(p, xs, hand.phase)

    return Route(words, tuple(groups), tuple(starts), hand)


def explain(r: Route, phase: int) -> None:
    hand = Hand(r.starts[0], 0, phase)
    for i, (w, xs, p) in enumerate(zip(r.words, r.inputs, r.starts, strict=True)):
        move = "start" if not i else f"ordinary P{ordinary(hand)}, proposed P{proposal(hand,xs)}"
        cells = " ".join(pieces(p, xs, THREE))
        hand = after(p, xs, hand.phase)
        print(f"{w}   {move}   use P{p}   {cells}   {hand}")

    print(r.show())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message", help="Written words, or slot numbers with / between input words")
    parser.add_argument("--start", type=int, choices=range(1, 5))
    parser.add_argument("--phase", type=int, choices=range(17), default=0)
    parser.add_argument("--rule", choices=RULES, default="exact")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        if args.start is None:
            parser.error("--write requires --start")
        groups = tuple(tuple(map(int, s.split())) for s in args.message.split("/"))
        r = write(groups, args.start, args.phase, args.rule)
        print(" ".join(r.words))
        assert decode(r.words, args.start, args.phase, args.rule) == r
        explain(r, args.phase)
        return

    n = 0
    for p in ((args.start,) if args.start else range(1, 5)):
        r = decode(tuple(args.message.split()), p, args.phase, args.rule)
        if r:
            explain(r, args.phase)
            n += 1
    print(f"{n} routes")


if __name__ == "__main__":
    main()
