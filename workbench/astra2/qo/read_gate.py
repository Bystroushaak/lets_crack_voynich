"""
A disc where only a supplied word boundary enables the q line.
Input is already in the 17-letter alphabet. The demonstration uses the first of 751 placements.
"""

import argparse
from typing import NamedTuple
from dataclasses import dataclass
from collections.abc import Iterator

LABELS = "abcdefghilmnorstu"
RIM = ("k", "y", "x", "r", "m", "f", "a", "sh", "v", "e", "ch", "o", "s", "aiin", "t", "l", "d")
SPECIAL = ("q", "qo", "qok", "qokar")


class Motion(NamedTuple):
    top: int
    letter: str
    place: int
    finger: int
    first: bool
    written: str
    target: int
    after: int


@dataclass(frozen=True)
class Gate:
    rim: tuple[str, ...] = RIM
    home: int = 1
    after_q: int = 1
    space: int = 0
    commands: tuple[str, ...] = ("qo",) * 17

    def __post_init__(self) -> None:
        if sorted(self.rim) != sorted(RIM) or len(self.commands) != 17 or not set(self.commands) <= set(SPECIAL):
            raise ValueError("Invalid mark table")
        if not (1 <= self.home <= 17 and 1 <= self.after_q <= 17 and 0 <= self.space < 17):
            raise ValueError("Invalid return or space step")

    def turn(self, top: int, place: int, first: bool) -> Motion:
        if not (1 <= top <= 17 and 1 <= place <= 17):
            raise ValueError("Position must be in 1..17")
        special = first and place == top
        mark = self.commands[top - 1] if special else self.rim[place - 1]
        target = self.after_q if special else self.home
        order = list(range(1, 18))
        circle = order[top - 1 :] + order[: top - 1]
        finger = circle.index(place)
        while circle[finger] != target:
            circle = circle[1:] + circle[:1]
        return Motion(top, LABELS[place - 1], place, finger, first, mark, target, circle[0])

    def motions(self, word: str, top: int, reading: bool) -> Iterator[Motion]:
        at = 0
        while at < len(word):
            if reading and word[at] == "q":
                place = top
            elif reading:
                ordinary = max((w for w in self.rim if word.startswith(w, at)), key=len, default=None)
                if ordinary is None:
                    raise ValueError(f"No mark for {word[at:]} in {word}")
                place = self.rim.index(ordinary) + 1
            else:
                place = LABELS.index(word[at]) + 1
            action = self.turn(top, place, at == 0)
            if reading and not word.startswith(action.written, at):
                raise ValueError(f"Expected {action.written} at {word[at:]} in {word}")
            at += len(action.written) if reading else 1
            top = action.after
            yield action

    def use(self, text: str, top: int, reading: bool = False, trace: bool = False) -> tuple[str, int]:
        out = []
        for i, word in enumerate(text.split()):
            if i:
                top = 1 + (top - 1 - self.space) % 17
            chars = []
            for event in self.motions(word, top, reading):
                if trace:
                    print(
                        f"{i+1:>4} {event.top:>4} {event.letter:>6} {event.place:>6} {event.finger:>7} {event.written:>7} {event.target:>7} {event.after:>6}"
                    )
                chars.append(event.letter if reading else event.written)
                top = event.after
            out.append("".join(chars))
        return " ".join(out), top


def demo(args: argparse.Namespace) -> None:
    key = Gate(home=args.home, after_q=args.home, commands=(args.mark,) * 17)
    reading = args.decode is not None
    tests = (
        [args.decode if reading else args.encode]
        if reading or args.encode is not None
        else ["aa", "a a", "aar", "a ar", "amor"]
    )
    for text in tests:
        if args.trace:
            print("word  top  input  place  finger    mark  target  after")
        result, end = key.use(text, args.start, reading, args.trace)
        assert key.use(result, args.start, not reading) == (" ".join(text.split()), end)
        print(text, "->", result, "to", end)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", type=int, default=1)
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--mark", choices=SPECIAL, default="qo")
    parser.add_argument("--trace", action="store_true")
    side = parser.add_mutually_exclusive_group()
    side.add_argument("--encode")
    side.add_argument("--decode")
    opts = parser.parse_args()
    try:
        demo(opts)
    except ValueError as exc:
        parser.error(str(exc))
