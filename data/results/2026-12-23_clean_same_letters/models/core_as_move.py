"""
Fifteenth model: the letter is the move of the wheel, the core of a word says where it stands, the front is a trace.

The wheel has seventeen places in a circle. A letter turns it on by its number of places. The word written then has a
core that belongs to the new place; its front says only what the word before ended in and carries no message. Every
line starts at a place of its own. The reader takes the front off, finds the place of every core and has the letter in
the difference between two neighbours. The first word of a line gives the place and no letter.

The cores are those of the manuscript with their own frequencies, laid out on the circle in some order; a common core
fills several places, which the reader cannot tell apart. `one_core` gives every place its own cores instead.
"""

import re
import random
from collections import Counter
from dataclasses import dataclass

PLACES = 17
FRONT = re.compile(r"(?:q?o|y)(?=[ktpf]|c[ktpf]h)|q(?=o)")


@dataclass(frozen=True)
class Wheel:
    """The cores of every place with their weights."""

    places: tuple[dict[str, float], ...]


def split_front(word: str) -> tuple[str, str]:
    match = FRONT.match(word)
    front = match[0] if match else ""

    return front, word[len(front) :]


def lay_out(
    cores: Counter[str], rng: random.Random, one_core: bool = False, endings: dict[str, str] | None = None, in_a_row: bool = False
) -> Wheel:
    """
    Fill the places one after another so that all are equally often used.

    With `endings` cores of the same ending are kept together, so that the ending tells the place as well as it can.
    The places of one ending then lie side by side (`in_a_row`) or anywhere on the circle.
    """
    order = rng.sample(sorted(cores), len(cores))
    if endings:
        ranks = {ending: rng.random() for ending in sorted(set(endings.values()))}
        order.sort(key=lambda core: ranks[endings[core]])
    if one_core:
        return Wheel(tuple({core: cores[core] for core in order[place::PLACES]} for place in range(PLACES)))
    share, places, room, place = cores.total() / PLACES, [{} for _ in range(PLACES)], cores.total() / PLACES, 0
    for core in order:
        left = float(cores[core])
        while left > 1e-6:
            part = min(left, room)
            places[place][core] = part
            left, room = left - part, room - part
            if room <= 1e-6 and place < PLACES - 1:
                place, room = place + 1, share
            elif room <= 1e-6:
                break

    return Wheel(tuple(places if in_a_row else rng.sample(places, PLACES)))


def write(letters: list[int], start: int, wheel: Wheel, rng: random.Random) -> list[str]:
    """Write one line: the core of the place it starts from and one more for every letter, 1 to 17."""
    place, line = start, [start]
    for letter in letters:
        place = (place + letter) % PLACES
        line.append(place)

    return [rng.choices(list(wheel.places[p]), list(wheel.places[p].values()))[0] for p in line]


def read(cores: list[str], wheel: Wheel) -> tuple[int, list[int]]:
    """
    Return the place the line starts from and its letters.

    Raises:
        ValueError: When a core stands at more than one place or at none.
    """
    found = [[place for place, stock in enumerate(wheel.places) if core in stock] for core in cores]
    if any(len(places) != 1 for places in found):
        raise ValueError("a core does not tell its place")
    places = [place for (place,) in found]

    return places[0], [(b - a - 1) % PLACES + 1 for a, b in zip(places, places[1:], strict=False)]
