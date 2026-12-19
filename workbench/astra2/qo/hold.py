"""
One held letter on the f57v table at 202.3 degrees. Three explicit reading conventions.
Spaces are retained. The input labels are illustrative, with u for v and c for q.
"""

import argparse
from typing import NamedTuple

RING = tuple(
    tuple(s.split())
    for s in (
        "q am d e o v yv rod k n pa rop ya pch s al yd",
        "m r dar e ok v y od kar dal i op a ch t s kal",
        "m a dar e ok v yv od k dal i op r ya p t s",
        "am ara dar e ok rok yv dy k dal i rop aro ch yp ot l",
    )
)
FINE = (("q", "a", "d", "e", "o", "v", "yv", "rod", "kar", "n", "pa", "rop", "ya", "pch", "s", "kal", "yd"), *RING[1:])
FREZZI = "ubclodfeghmnraist"
KEMPIS = "badusefmgonhictlr"
HELD = {(3, 4), (4, 11)}
SLOTS = tuple[int, ...]


class Action(NamedTuple):
    arm: int
    place: int
    used: SLOTS
    copy: str


def spell(slots: SLOTS, marker: bool = False, enable: bool = True, ring=RING) -> tuple[Action, ...]:
    """Choose the first arm from the input. One movement may consume two repeated letters."""
    if not slots or any(i not in range(1, 18) for i in slots):
        raise ValueError("Expected 1..17 per input letter")
    first = slots[0]
    p = 1 if first == 3 or first == 1 and not marker else 2
    actions = []
    if marker and enable and first in (5, 15):
        actions.append(Action(1, 1, (), "q" if first == 5 else "qo"))
    j = 0
    while j < len(slots):
        x = slots[j]
        mark = ring[p - 1][x - 1]
        step = 1
        if (p, x) == (1, 1) and slots[j + 1 : j + 2] == (15,):
            mark = "qo"
        if (p, x) in HELD and slots[j + 1 : j + 2] == (x,):
            mark *= 2
            step = 2
        actions.append(Action(p, x, slots[j : j + step], mark))
        j += step
        p = p % 4 + 1
    return tuple(actions)


def ink(actions: tuple[Action, ...]) -> str:
    return "".join(a.copy for a in actions)


def decode(text: str, marker: bool = False, enable: bool = True, ring=RING) -> SLOTS | None:
    if not text:
        return None
    d = text.startswith("d") and not text.startswith("dal")
    p = 1 if d or text.startswith("q") else 2
    slots = []
    j = 0
    while j < len(text):
        x = next((x for x, w in enumerate(ring[p - 1], 1) if text.startswith(w, j)), None)
        if x is None:
            return None
        w = ring[p - 1][x - 1]
        if (p, x) == (1, 1) and text.startswith("qot", j):
            w = "qo"
        if marker and not j and (p, x) == (1, 1):
            pass
        elif (p, x) in HELD and text.startswith(w * 2, j):
            w *= 2
            slots.extend((x, x))
        else:
            slots.append(x)
        p = p % 4 + 1
        j += len(w)
    result = tuple(slots)
    if not result or ink(spell(result, marker, enable, ring)) != text:
        return None
    return result


def convert(
    text: str,
    reading: bool = False,
    marker: bool = False,
    names: str | None = None,
    trace: bool = False,
    seam: bool = False,
    after: str = "",
    ring=RING,
) -> str:
    marker = marker or seam
    if names is None:
        names = KEMPIS if marker else FREZZI
    if len(names) != 17 or len(set(names)) != 17 or any(x.isspace() for x in names):
        raise ValueError("Label the 17 slots by distinct letters")
    words = []
    for w in text.split():
        enable = not seam or not after or after[-1] == "y"
        if reading:
            path = decode(w, marker, enable, ring)
            if path is None:
                raise ValueError("No complete reading of " + w)
        else:
            if set(w) - set(names):
                raise ValueError("Use the folded alphabet " + names)
            path = tuple(names.index(c) + 1 for c in w)
        actions = spell(path, marker, enable, ring)
        original = "".join(names[x - 1] for x in path)
        written = ink(actions)
        after = written
        if trace:
            print(original, "=>", " | ".join(a.copy for a in actions), "=>", written)
            for a in actions:
                print(" ", a.arm, a.place, "".join(names[x - 1] for x in a.used) or "-", a.copy)
        words.append(original if reading else written)
    return " ".join(words)


def run(args: argparse.Namespace) -> None:
    reading = args.read is not None
    text = args.read if reading else args.write
    if text is None:
        text = "sum suum tum tuum cum cuum sano sanno" if args.marker or args.seam else "uole uolle uile uille ale alle"
    ring = FINE if args.fine else RING
    result = convert(text, reading, args.marker, args.names, args.trace, args.seam, args.after, ring)
    assert convert(result, not reading, args.marker, args.names, False, args.seam, args.after, ring) == " ".join(
        text.split()
    )
    print(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--names")
    parser.add_argument("--fine", action="store_true", help="Use unrounded measured centres at 202.26875 degrees.")
    rules = parser.add_mutually_exclusive_group()
    rules.add_argument("--seam", action="store_true", help="Add the marker only at line start or after a visible y.")
    parser.add_argument("--after", default="", help="Visible prior ending for the seam rule.")
    rules.add_argument("--marker", action="store_true", help="Opening q before ok or qo before t takes no input.")
    parser.add_argument("--trace", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--read")
    group.add_argument("--write")
    try:
        run(parser.parse_args())
    except ValueError as exc:
        parser.error(str(exc))
