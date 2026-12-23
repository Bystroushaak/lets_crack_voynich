"""
Fourteenth model, for the line beginnings of f85r1: a line starts where the hand gets to from the line above.

The scribe sees the first sign of the line above, finds it on the row of seventeen, goes on along the row and writes
the sign he gets to at the beginning of the new line. The length of the step is the message, nothing is remembered.
Whatever stands after the first sign is not the business of the model. A line that begins with a sign outside the row
(`q`, `ch`, `sh`) breaks the chain, and the next one starts it again.
"""

import sys
from pathlib import Path
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import wheel
import writing

PAGE = "f85r1"
FIRST_LINES = frozenset({1, 7, 11, 17, 20, 23, 26, 28, 31})
SAME = {"p": "f"}


@dataclass(frozen=True)
class Message:
    start: str
    steps: tuple[int, ...]


def main() -> None:
    row = load_row()
    print("the row: " + " ".join(row))
    chain = []
    for locus, text in wheel.load_lines(PAGE).items():
        sign = find_first(text)
        if int(locus.split(".")[1]) in FIRST_LINES or sign not in row:
            show(chain, row)
            chain = []
        if int(locus.split(".")[1]) not in FIRST_LINES and sign in row:
            chain.append(sign)
    show(chain, row)


def load_row() -> tuple[str, ...]:
    """Return the seventeen signs in their order on ring 2; place 9 is `f` in two quarters and `p` in the others."""
    return tuple(item.text for item in wheel.load_items(2)[:17])


def find_first(text: str) -> str:
    sign = writing.split_signs(writing.split_words(text)[0])[0]

    return SAME.get(sign, sign)


def write(message: Message, row: tuple[str, ...]) -> list[str]:
    place = row.index(message.start)
    signs = [message.start]
    for step in message.steps:
        place = (place + step) % len(row)
        signs.append(row[place])

    return signs


def read(signs: list[str], row: tuple[str, ...]) -> Message:
    places = [row.index(sign) for sign in signs]

    return Message(signs[0], tuple((b - a) % len(row) for a, b in zip(places, places[1:], strict=False)))


def show(chain: list[str], row: tuple[str, ...]) -> None:
    if len(chain) > 1:
        message = read(chain, row)
        assert write(message, row) == chain
        print(f"  {' '.join(chain):16} steps {' '.join(map(str, message.steps))}")


if __name__ == "__main__":
    main()
