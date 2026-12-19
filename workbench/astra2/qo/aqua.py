"""
Portable I586 variant. A repeated input at one contact is written with the pen held there.
The selected names are for illustrating aqua and acqua. Spaces are supplied.
"""

import argparse
from look_two import SLOTS
from look_two import TABLE
from typing import NamedTuple

NAMES = "cbdefghilumnotras"
HEADER = (14, 16)


class Stroke(NamedTuple):
    arm: int
    place: int
    used: SLOTS
    ink: str


def heads(after: str) -> str:
    return "qo" if not after or after == "y" else "y"


def pen(slots: SLOTS, after: str = "") -> tuple[Stroke, ...]:
    if not slots or any(i not in range(1, 18) for i in slots):
        raise ValueError("Expected 1..17 per letter")
    result = []
    p = 1
    if slots[0] in HEADER:
        extra = heads(after)
        i = 1 if extra == "qo" else 16
        result.append(Stroke(2, i, (), TABLE[1][i - 1]))
    j = 0
    while j < len(slots):
        x = slots[j]
        mark = TABLE[p - 1][x - 1]
        hold = 1
        if p == 4 and x == 1:
            if slots[j + 1 : j + 2] == (1,):
                mark = "ee"
                hold = 2
            elif slots[j + 1 : j + 2] == (4,):
                mark = "eey"
        result.append(Stroke(p, x, slots[j : j + hold], mark))
        j += hold
        p = p - 1 if p > 1 else 4
    return tuple(result)


def ink(strokes: tuple[Stroke, ...]) -> str:
    return "".join(t.ink for t in strokes)


def read(word: str, after: str = "") -> SLOTS | None:
    if not word:
        return None
    j = 0
    if word.startswith(("qok", "qot", "yk", "yt")):
        j = 2 if word.startswith("qo") else 1
    slots = []
    p = 1
    while j < len(word):
        if p == 4 and word.startswith("ee", j):
            if word.startswith("eeye", j):
                slots.append(1)
                j += 3
            else:
                slots.extend((1, 1))
                j += 2
        else:
            c = next((x for x, t in enumerate(TABLE[p - 1], 1) if word.startswith(t, j)), 0)
            if not c:
                return None
            slots.append(c)
            j += len(TABLE[p - 1][c - 1])
        p = p - 1 if p > 1 else 4
    trial = tuple(slots)
    if not trial or ink(pen(trial, after)) != word:
        return None
    return trial


def convert(text: str, back: bool = False, after: str = "", names: str = NAMES, trace: bool = False) -> str:
    if len(names) != 17 or len(set(names)) != 17 or any(x.isspace() for x in names):
        raise ValueError("Label the 17 slots by distinct letters")
    words = []
    previous = after[-1:]
    for word in text.split():
        if back:
            path = read(word, previous)
            if not path:
                raise ValueError(f"No reading of {word} after {previous or 'start'}")
        else:
            if set(word) - set(names):
                raise ValueError("Use the 17 folded letters " + names)
            path = tuple(names.index(c) + 1 for c in word)
        steps = pen(path, previous)
        written = ink(steps)
        original = "".join(names[i - 1] for i in path)
        if trace:
            print(original, "=>", " | ".join(s.ink for s in steps), "=>", written)
            for s in steps:
                print(" ", s.arm, s.place, "".join(names[v - 1] for v in s.used) or "-", s.ink)
        previous = written[-1]
        words.append(original if back else written)
    return " ".join(words)


def run(args: argparse.Namespace) -> None:
    back = args.read is not None
    text = args.read if back else args.write
    value = convert(text, back, args.after, args.names, args.trace)
    assert convert(value, not back, args.after, args.names) == " ".join(text.split())
    print(value)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--names", default=NAMES)
    parser.add_argument(
        "--after", default="l", help="Last visible sign before the first word. Use an empty string at a line start."
    )
    parser.add_argument("--trace", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", default="acua acua accua")
    group.add_argument("--read")
    try:
        run(parser.parse_args())
    except ValueError as e:
        parser.error(str(e))
