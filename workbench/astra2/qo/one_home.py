"""
One fitted return to mark 11. At a line boundary turn back by 18 positions.
Use a slash between lines. The letter names are arbitrary and the spaces are supplied.
"""

import argparse
from typing import NamedTuple

RIM = (18, 36, 20, 55, 5, 23, 41, 42, 43, 44, 45, 29, 47, 31, 49, 16, 51)
SIGNS = ("k", "y", "x", "sh", "m", "f", "a", "s", "v", "e", "ch", "o", "r", "aiin", "t", "l", "d")
LENGTHS = ("31112112311121112", "12222221111321211", "12111111332211112", "22112112222112212")
COMMANDS = tuple("qok"[: int(x)] for s in LENGTHS for x in s)
NAMES = "abcdefghilmnorstu"
LABELS = "eabcdfghilmtnorsu"
SELECTED = "qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary / ykeeody choekeey okeody chekeody qokeey dyky"
MISS = "qosheo lchdy lshedy olkeeedy lr al"


class Pen(NamedTuple):
    top: int
    letter: str
    mark: str
    place: int
    finger: int
    after: int


def turn(top, slot, opening, names=NAMES):
    if not 1 <= top <= 68 or not 1 <= slot <= 17:
        raise ValueError("Position outside disc")
    meet = opening and slot == (top - 1) % 17 + 1
    w = COMMANDS[top - 1] if meet else SIGNS[slot - 1]
    near = top if meet else RIM[slot - 1]
    finger = (near - top) % 68
    return Pen(top, names[slot - 1], w, near, finger, (10 - finger) % 68 + 1)


def normalize(text):
    blocks = [" ".join(b.split()) for b in text.split("/")]
    if not all(blocks):
        raise ValueError("Empty line")
    return " / ".join(blocks)


def use(text, top=1, reading=False, names=NAMES, trace=False):
    if len(names) != 17 or len(set(names)) != 17 or any(c.isspace() or c == "/" for c in names):
        raise ValueError("Supply seventeen different one-character names")
    if not 1 <= top <= 68:
        raise ValueError("Position outside disc")
    out = []
    for i, block in enumerate(normalize(text).split(" / "), 1):
        if i > 1:
            next_top = (top - 19) % 68 + 1
            if trace:
                print("Line turn", top, "->", next_top)
            top = next_top
        words = []
        for j, w in enumerate(block.split(), 1):
            letters = []
            p = 0
            while p < len(w):
                if not reading:
                    place = 1 + names.index(w[p])
                elif w[p] == "q":
                    if p:
                        raise ValueError("Internal q")
                    place = (top - 1) % 17 + 1
                else:
                    piece = max((a for a in SIGNS if w.startswith(a, p)), key=len, default=None)
                    if piece is None:
                        raise ValueError("Outside inventory at " + w[p:])
                    place = SIGNS.index(piece) + 1
                stroke = turn(top, place, p == 0, names)
                if reading and not w.startswith(stroke.mark, p):
                    raise ValueError(f"Expected {stroke.mark} at word {j}, position {top}, found {w[p:]}")
                if trace:
                    print(
                        f"{i:>3} {j:>3} {top:>3} {stroke.letter:>5} {stroke.mark:>6} {stroke.place:>6} {stroke.finger:>6} {stroke.after:>3}"
                    )
                letters.append(stroke.letter if reading else stroke.mark)
                p += len(stroke.mark) if reading else 1
                top = stroke.after
            words.append("".join(letters))
        out.append(" ".join(words))
    return " / ".join(out), top


def starts(text, names=NAMES):
    for i in range(1, 69):
        try:
            letters, end = use(text, i, True, names)
        except ValueError:
            continue
        assert use(letters, i, False, names) == (normalize(text), end)
        yield i, letters, end


def main(args):
    if args.compare:
        for sample in (SELECTED, SELECTED.replace("choekeey", "choekchy")):
            result, end = use(sample, args.start, True, LABELS, args.trace)
            assert use(result, args.start, False, LABELS) == (sample, end)
            right = result.split(" / ")[1].split()
            print(sample.split(" / ")[1], "->", " ".join(right))
            print("Word 5", right[4], "-> qokeey, end of excerpt", end)
        return
    if args.miss:
        assert not list(starts(MISS))
        for cmd in ("q", "qo"):
            i = COMMANDS.index(cmd) + 1
            try:
                use(MISS, i, True, trace=args.trace)
            except ValueError as exc:
                print(cmd, exc)
            else:
                raise AssertionError
        print("qok does not fit the first word. No start for", MISS)
        return
    reading = args.write is None
    text = args.read if args.read is not None else SELECTED if reading else args.write
    if args.trace:
        print("row num top input output sector finger end")
    result, end = use(text, args.start, reading, args.names, args.trace)
    assert use(result, args.start, not reading, args.names) == (normalize(text), end)
    print(args.start, normalize(text), "->", result, "->", end)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--names", default=NAMES)
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--trace", action="store_true")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--read")
    mode.add_argument("--write")
    mode.add_argument("--miss", action="store_true")
    mode.add_argument("--compare", action="store_true", help="Use the fitted names for ella and stella at f66r.55.")
    try:
        main(parser.parse_args())
    except ValueError as err:
        parser.error(str(err))
