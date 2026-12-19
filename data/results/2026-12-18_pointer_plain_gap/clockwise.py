"""
A trial writing motion at input 10 after P2 or P4. See turn_plan.md.

A real break turns clockwise. Within one input word the movement is
counterclockwise even if the pen leaves a visible gap. Four policies
limit the optional lifts. Reverse is the direction control.
"""

from __future__ import annotations

import argparse

from motion import Slots
from motion import State
from motion import Words
from motion import Groups
from motion import Reading
from opposite import TABLE
from motion import contacts
from motion import last_arm
from motion import start_word
from functools import lru_cache
from collections.abc import Iterator

POLICIES = ("fixed", "free", "short", "whole", "reverse")


def step(p: int, n: int) -> int:
    return (p - 1 + n) % 4 + 1


def active(p: int, phase: int, slot: int, reverse: bool = False) -> int:
    if slot == 10 and p in (2, 4):
        return step(p, -1 if reverse else 1)

    return start_word(p, phase, slot)


def short(p: int, slots: Slots) -> bool:
    """One more input, if present, suffices to check this permission."""
    assert p in (2, 4) and slots[0] == 10
    if len(slots) == 1:
        return True

    if p == 4:
        return TABLE[1][slots[1] - 1] not in ("ar", "ka")

    return TABLE[3][slots[1] - 1][0] not in ("d", "k")


@lru_cache(maxsize=24000)
def could_start(p: int, word: str, following: str) -> bool:
    """Does any follower setting admit this written word after an active space?"""
    return any(arm == active(p, phase, xs[0]) for arm, xs in contacts(word, following) for phase in range(17))


def allowed(policy: str, p: int, slots: Slots, word: str, following: str) -> bool:
    if policy == "fixed" or p not in (2, 4) or slots[0] != 10:
        return False

    if policy == "short":
        return short(p, slots)

    if policy == "whole":
        return not could_start(p, word, following)

    return policy in ("free", "reverse")


def write_turn(start: int, groups: Groups, gaps: str, phase: int = 0, reverse: bool = False) -> tuple[Words, State]:
    """
    Forward motion given the proposed pen lifts. Check the permission
    separately on the resulting spelling. The reverse control turns
    counterclockwise on 10 also at a real break after an even pointer.
    """
    if len(gaps) + 1 != len(groups) or not all(groups) or set(gaps) - set("AC"):
        raise ValueError("Invalid input groups or actions.")

    arm = start
    last = 0
    cells = []
    for i, group in enumerate(groups):
        for j, slot in enumerate(group):
            if j or (i and gaps[i - 1] == "C"):
                if not j and (arm % 2 or slot != 10):
                    raise ValueError("Lift only before 10 after P2 or P4.")

                arm = (arm - 2) % 4 + 1
                phase = (phase + slot - last) % 17
            elif i:
                if slot == 10:
                    if arm == 2:
                        arm = 1 if reverse else 3
                    elif arm == 4:
                        arm = 3 if reverse else 1
                    else:
                        arm = 1
                elif slot == 13:
                    arm = 1
                elif phase == 9:
                    arm = 4
                elif phase == 12:
                    arm = arm % 4 + 1
                elif phase == 14:
                    arm = (arm - 2) % 4 + 1

            last = slot
            cells.append((i, arm, slot, TABLE[arm - 1][slot - 1]))

    words = [""] * len(groups)
    for k, (i, p, x, piece) in enumerate(cells):
        if (p, x) == (3, 1) and k + 1 < len(cells):
            piece = {"o": "q", "k": "qo"}.get(cells[k + 1][-1][0], piece)

        words[i] += piece

    return tuple(words), State(arm, last, phase)


def read_turn(words: Words, policy: str, phase: int = 0, start: int | None = None) -> Iterator[Reading]:
    """Recover the input labels without seeing which of the written gaps are lifts."""
    if policy not in POLICIES:
        raise ValueError(policy)

    following = tuple(w[0] for w in words[1:]) + ("",)
    parts = []
    for word, after in zip(words, following, strict=True):
        options = contacts(word, after)
        if not options:
            return

        parts.append(options)

    def visit(first: int, groups: Groups, gaps: str, state: State) -> Iterator[Reading]:
        i = len(groups)
        if i == len(words):
            yield Reading(first, groups, gaps, state)
            return

        for p, xs in parts[i]:
            final = last_arm(p, len(xs))
            if p == active(state.arm, state.disc, xs[0], policy == "reverse"):
                v = (state.disc + xs[-1] - xs[0]) % 17
                yield from visit(first, groups + (xs,), gaps + "A", State(final, xs[-1], v))

            if p == step(state.arm, -1) and allowed(policy, state.arm, xs, words[i], following[i]):
                v = (state.disc + xs[-1] - state.slot) % 17
                yield from visit(first, groups + (xs,), gaps + "C", State(final, xs[-1], v))

    for first, xs in parts[0]:
        if start is None or start == first:
            state = State(last_arm(first, len(xs)), xs[-1], (phase + xs[-1] - xs[0]) % 17)
            yield from visit(first, (xs,), "", state)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text")
    parser.add_argument("--policy", choices=POLICIES, default="short")
    parser.add_argument("--start", type=int, choices=range(1, 5))
    parser.add_argument("--phase", type=int, choices=range(17), default=0)
    args = parser.parse_args()
    words = tuple(args.text.split())
    n = 0
    for route in read_turn(words, args.policy, args.phase, args.start):
        actual = write_turn(route.start, route.groups, route.gaps, args.phase, args.policy == "reverse")
        assert actual == (words, route.end)
        print(f"P{route.start}  {route.show()}  {route.gaps}  {route.end}")
        n += 1
    print(f"{n} routes")


if __name__ == "__main__":
    main()
