"""
Tenth model, for f66r.54: the hand copies the front of a word outside, and the tail from a ring that turns one way.

A tail is what stands behind the tall sign of an item. After every word the ring goes on by a number of tails, never
back, and that number is the message. The model says nothing about the fronts. It serves as a planted text: a ring that
turns one way must leave a flow round a circle in the order of the tails.
"""

import re
import sys
from pathlib import Path
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import wheel

BEHIND_TALL = re.compile(r".*?[ktpf](.+)")
LARGEST_STEP = 3


@dataclass(frozen=True)
class Message:
    start: int
    steps: tuple[int, ...]


def main() -> None:
    for ring in (1, 3, 4):
        print(f"ring {ring}: {' '.join(find_tails(ring))}")
    tails = find_distinct_tails()
    message = Message(3, (1, 0, 2, 1, 3, 1))
    written = write(message, tails)
    assert read(written, tails) == message
    print(f"steps {message.steps}: {' '.join(written)}")


def find_tails(ring: int) -> list[str]:
    return [match[1] for item in wheel.load_items(ring) if (match := BEHIND_TALL.fullmatch(item.text))]


def find_distinct_tails() -> list[str]:
    """Return the tails of ring 1 in their order, a repeated one only at its first place, so that a tail tells it."""
    return list(dict.fromkeys(find_tails(1)))


def write(message: Message, tails: list[str]) -> list[str]:
    place = message.start
    written = [tails[place]]
    for step in message.steps:
        place = (place + step) % len(tails)
        written.append(tails[place])

    return written


def read(written: list[str], tails: list[str]) -> Message:
    places = [tails.index(tail) for tail in written]

    return Message(places[0], tuple((b - a) % len(tails) for a, b in zip(places, places[1:], strict=False)))


if __name__ == "__main__":
    main()
