"""
Read visible breaks with a possibly uninterrupted hand in the I594 model.

A separates input words. C is a visible break after a whole contact of
the same input word. The full I594 lookahead sees the input word.
"""

from __future__ import annotations

import sys
import argparse

from pathlib import Path
from typing import NamedTuple
from functools import lru_cache
from collections.abc import Iterator

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-18_pointer_constraints"))

from verify_contacts import direct

from opposite import write
from opposite import opposite
from opposite import start_word
from three_marks import write as write_592

Slots = tuple[int, ...]
Groups = tuple[Slots, ...]
Words = tuple[str, ...]


class State(NamedTuple):
    arm: int
    slot: int
    disc: int


class Reading(NamedTuple):
    start: int
    groups: Groups
    gaps: str
    end: State

    @property
    def letters(self) -> Slots:
        return sum(self.groups, ())

    @property
    def lengths(self) -> tuple[int, ...]:
        return tuple(map(len, self.groups))

    def show(self) -> str:
        return " / ".join(" ".join(map(str, g)) for g in self.groups)


def combine(groups: Groups, gaps: str) -> list[Slots]:
    """Place only the active spaces in the input."""
    if len(gaps) + 1 != len(groups) or set(gaps) - set("AC") or not all(groups):
        raise ValueError("Supply one A or C per visible gap and nonempty slot groups.")

    blocks = [groups[0]]
    for action, group in zip(gaps, groups[1:], strict=True):
        if action == "C":
            blocks[-1] += group
        else:
            blocks.append(group)

    return blocks


def emit(start: int, groups: Groups, gaps: str, phase: int = 0, narrow: bool = True) -> tuple[Words, State]:
    """Run the existing writer on the input words and restore the pen lifts."""
    blocks = combine(groups, gaps)
    trace = write(start, blocks, phase, narrow=True) if narrow else write_592(start, blocks, phase)
    cells = iter(cell for block in trace for cell in block)
    words = tuple("".join(next(cells)[3] for _ in group) for group in groups)
    assert next(cells, None) is None
    return words, State(*trace[-1][-1][:3])


@lru_cache(maxsize=48000)
def contacts(word: str, following: str) -> tuple[tuple[int, Slots], ...]:
    """Use I595's complete readings, including q across a visible break."""
    paths = direct(word, following)
    if not paths:
        return ()

    return tuple((int(path[0]), tuple(map(int, path[2:].split()))) for path in paths.split("|"))


def initial_arm(state: State, letters: Slots, narrow: bool = True) -> int:
    """Use all the slots of the input word for the I594 test, including any past a pen lift."""
    if not narrow or letters[0] != 10:
        return start_word(state.arm, state.disc, letters[0])

    _, second, third = (letters + (None, None))[:3]
    return 3 if opposite(second, third, guard=False, narrow=True) else 1


def last_arm(start: int, length: int) -> int:
    return (start - length) % 4 + 1


class Block(NamedTuple):
    first: int
    groups: Groups
    letters: Slots

    def after(self, phase: int) -> State:
        delta = self.letters[-1] - self.letters[0]
        return State(last_arm(self.first, len(self.letters)), self.letters[-1], (phase + delta) % 17)


def input_words(words: Words, following: str = "") -> dict[int, list[Block]]:
    """
    Catalogue input words starting at each visible word.

    Each additional written word inside a block uses the next arm directly.
    The follower's net change within the block telescopes to last minus first.
    """
    table: dict[int, list[Block]] = {}
    for i in reversed(range(len(words))):
        here: list[Block] = []
        next_sign = words[i + 1][0] if i + 1 < len(words) else following[:1]
        for arm, slots in contacts(words[i], next_sign):
            here.append(Block(arm, (slots,), slots))
            adjacent = last_arm(arm, len(slots) + 1)
            for block in table.get(i + 1, ()):
                if block.first == adjacent:
                    here.append(Block(arm, (slots,) + block.groups, slots + block.letters))

        if not here:
            return {}

        table[i] = here

    return table


def read(
    words: Words, phase: int = 0, start: int | None = None, narrow: bool = True, following: str = ""
) -> Iterator[Reading]:
    """Enumerate all orders of inputs and all compatible placements of active gaps."""
    table = input_words(words, following)
    if not table:
        return

    def extend(ptr: int, groups: Groups, gaps: str, end: State) -> Iterator[Reading]:
        if len(groups) == len(words):
            yield Reading(ptr, groups, gaps, end)
            return

        for block in table[len(groups)]:
            if initial_arm(end, block.letters, narrow) != block.first:
                continue

            tail = "A" + "C" * (len(block.groups) - 1)
            yield from extend(ptr, groups + block.groups, gaps + tail, block.after(end.disc))

    for block in table[0]:
        if start is None or block.first == start:
            yield from extend(block.first, block.groups, "C" * (len(block.groups) - 1), block.after(phase))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", help="EVA with its visible spaces, in quotes")
    parser.add_argument("--start", type=int, choices=range(1, 5))
    parser.add_argument("--phase", type=int, choices=range(17), default=0)
    parser.add_argument("--i592", action="store_true", help="Use I592 at active gaps")
    args = parser.parse_args()
    words = tuple(args.text.split())
    n = 0
    for route in read(words, args.phase, args.start, not args.i592):
        assert emit(route.start, route.groups, route.gaps, args.phase, not args.i592) == (words, route.end)
        print(f"P{route.start}  {route.show()}  {route.gaps}  {route.end}")
        n += 1
    print(f"{n} routes")


if __name__ == "__main__":
    main()
