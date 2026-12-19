"""
One 68-position disc. At a supplied word start compare the letter with the one at the top line.
Use the return opposite ch for an ordinary opening. Use ch everywhere else.
Arbitrary letter names. The key was fitted to selected q passages.
"""

import argparse
from typing import NamedTuple

NAMES = "abcdefghilmnorstu"
BOCCACCIO = "msaebctfgidunhlor"
FITTED = "doue due muoue due due diis un m uerte"
SIGNS = ("aiin", "y", "x", "l", "m", "f", "a", "s", "v", "e", "ch", "o", "r", "sh", "t", "k", "d")
RIM = (1, 36, 20, 21, 5, 23, 41, 42, 43, 44, 45, 46, 47, 48, 49, 16, 51)
COMMANDS = ("q", "qo", "qok", "qokar")
LENGTHS = (
    "12121232312122112",
    "12121232313122121",
    "12121232312122211",
    "12121232311122132",
)
TOP = tuple(COMMANDS[int(s) - 1] for row in LENGTHS for s in row)
SELECTED = "qokol chol qokol qokol chol cheey or aiin oldal"


class Stroke(NamedTuple):
    top: int
    letter: str
    output: str
    nail: int
    home: int
    end: int


def turn(top: int, place: int, first: bool, names: str = NAMES, commands: tuple[str, ...] = TOP) -> Stroke:
    if not (1 <= place <= 17 and 1 <= top <= 68):
        raise ValueError("Position outside the disc")
    special = first and place == (top - 1) % 17 + 1
    # Hold the paper beside the ordinary marked copy or beside the top itself.
    near = top if special else RIM[place - 1]
    mark = commands[top - 1] if special else SIGNS[place - 1]
    home = 11 if first and not special else 45
    nail = (near - top) % 68
    end = 1 + (home - 1 - nail) % 68
    return Stroke(top, names[place - 1], mark, nail, home, end)


def use(
    text: str, top: int, reading: bool = False, names: str = NAMES, trace: bool = False, commands: tuple[str, ...] = TOP
) -> tuple[str, int]:
    if len(names) != 17 or len(set(names)) != 17 or any(c.isspace() for c in names):
        raise ValueError("Supply 17 different input letters")
    out = []
    for word in text.split():
        result = []
        offset = 0
        while offset < len(word):
            if reading:
                if word[offset] == "q":
                    if offset:
                        raise ValueError("A q inside a word")
                    slot = (top - 1) % 17 + 1
                else:
                    piece = max((w for w in SIGNS if word.startswith(w, offset)), key=len, default=None)
                    if piece is None:
                        raise ValueError("No mark at " + word[offset:])
                    slot = 1 + SIGNS.index(piece)
            else:
                slot = 1 + names.index(word[offset])
            step = turn(top, slot, offset == 0, names, commands)
            if trace:
                print(
                    f"{len(out)+1:>3} {step.top:>3} {step.letter:>5} {step.output:>6} {step.nail:>4} {step.home:>4} {step.end:>4}"
                )
            if reading and not word.startswith(step.output, offset):
                raise ValueError(f"Expected {step.output} at {word[offset:]} on top {top}")
            result.append(step.letter if reading else step.output)
            top = step.end
            offset += len(step.output) if reading else 1
        out.append("".join(result))
    return " ".join(out), top


def starts(text: str, names: str = NAMES, commands: tuple[str, ...] = TOP):
    for top in range(1, 69):
        try:
            result, end = use(text, top, True, names, commands=commands)
        except ValueError:
            continue
        yield top, result, end


def main(args):
    if args.boccaccio:
        args.names = BOCCACCIO
        if args.start is None:
            args.start = 11
    reading = args.write is None
    text = args.read if args.read is not None else SELECTED if reading else args.write
    if args.start is not None:
        positions = [args.start]
    elif reading:
        positions = [top for top, _, _ in starts(text, args.names)]
    else:
        positions = [45]
    if not positions:
        print("No start accepts this text.")
    for top in positions:
        if args.trace:
            print("  # top input output nail home  end")
        result, end = use(text, top, reading, args.names, args.trace)
        assert use(result, top, not reading, args.names) == (" ".join(text.split()), end)
        print(top, text, "->", result, "->", end)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    names = parser.add_mutually_exclusive_group()
    names.add_argument("--names", default=NAMES)
    names.add_argument(
        "--boccaccio",
        action="store_true",
        help="Use a fitted Italian vocabulary, with v folded to u. Defaults to start 11.",
    )
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--start", type=int)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--read")
    mode.add_argument("--write")
    try:
        main(parser.parse_args())
    except ValueError as exc:
        parser.error(str(exc))
