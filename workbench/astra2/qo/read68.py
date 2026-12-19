"""A small hand-key demonstration. All numbers are one-based.

The alphabet and coincidences are fitted to examples. This file needs
only Python. The physical checks using VM2 are in four_homes.py.
"""

from functools import lru_cache
from dataclasses import dataclass

LETTERS = "ibgtduocenmashlfr"
DEFAULT = {
    "i": (52, 4, "al"),
    "b": (2, 4, "l"),
    "g": (20, 4, "x"),
    "t": (4, 4, "r"),
    "d": (5, 3, "o"),
    "u": (23, 3, "f"),
    "o": (7, 3, "y"),
    "c": (25, 3, "ar"),
    "e": (9, 3, "e"),
    "n": (61, 3, "aiin"),
    "m": (62, 4, "dy"),
    "a": (12, 3, "kee"),
    "s": (30, 4, "s"),
    "h": (48, 3, "sh"),
    "l": (32, 4, "t"),
    "f": (67, 3, "v"),
    "r": (34, 3, "ch"),
}
HOMES = (2, 19, 36, 53)


def cycle(p):
    return 1 + (p - 1) % 68


def slot(p):
    return 1 + (p - 1) % 17


def letter(p):
    return LETTERS[slot(p) - 1]


@dataclass(frozen=True)
class Marks:
    dy: tuple = (19, 40)
    k: tuple = (5, 22, 39)


@dataclass(frozen=True)
class Card:
    marks: Marks = Marks()
    short: int = 53
    long: tuple = (2,) * 13 + (36, 2, 2, 19)


PAPER = Card()


def settings(values):
    return tuple(values.get(i, 2) for i in range(1, 18))


@lru_cache(12000)
def contacts(offset, marks):
    """Align the two discs. The relative offset is outer minus inner."""

    def under(j):
        return cycle(j - offset)

    options = DEFAULT.copy()
    if under(8) in (8, 25):
        options["c"] = (under(8), 1, "kee")
        options["a"] = (46, 4, "ar")
    if under(46) in marks.dy:
        options[letter(under(46))] = (under(46), 1, "dy")
        options["m"] = (45, 4, "dar")
    if under(56) in marks.k:
        options["d"] = (under(56), 1, "k")
    p = under(53)
    options[letter(p)] = (p, 1, "q" if p in (9, 26) else "qo")
    return options


@lru_cache(12000)
def table(offset, marks):
    rows = ((u, p, r, c) for c, (p, r, u) in contacts(offset, marks).items())
    return tuple(sorted(rows, key=lambda t: -len(t[0])))


def turn(s, h, p, w, card):
    home = card.short if w == "q" else card.long[slot(p) - 1] if w == "qo" else 2
    return cycle(s + p - h), home


def encode(state, plain, card=PAPER):
    marks = []
    for c in plain:
        s, h = state
        p, _r, w = contacts((s - h) % 68, card.marks)[c]
        marks.append(w)
        state = turn(s, h, p, w, card)
    return "".join(marks), state


def decode(state, text, card=PAPER):
    """Read without spaces. The only possible prefix pairs are s/sh and k/kee."""
    text = "".join(text.split())
    plain = []
    i = 0
    while i < len(text):
        s, h = state
        for w, p, r, c in table((s - h) % 68, card.marks):
            if text.startswith(w, i):
                plain.append(c)
                state = turn(s, h, p, w, card)
                i += len(w)
                break
        else:
            return None
    return "".join(plain), state


def trace(state, plain, card=PAPER):
    for i, c in enumerate(plain):
        s, h = state
        p, r, w = contacts((s - h) % 68, card.marks)[c]
        state = turn(s, h, p, w, card)
        yield {
            "number": i + 1,
            "before": s,
            "home": h,
            "letter": c,
            "spoke": p,
            "ring": r,
            "mark": w,
            "after": state[0],
            "reset": state[1],
        }


def example():
    msg = "mcuedamhabe"
    start = (44, 2)
    result, last = encode(start, msg)
    assert result == "qokeedy" * 3 + "q"
    assert decode(start, result) == (msg, last)
    print("".join(msg), "->", result)
    print("outer inner  input  small  ring  copied  stop reset")
    for row in trace(start, msg):
        print("{before:>4} {home:>6} {letter:>6} {spoke:>6} {ring:>5} {mark:>7} {after:>5} {reset:>5}".format(**row))
    for written in ("qokedy qokedy qokedy", "qokedy qokeedy qokedy"):
        plain, stop = decode(start, written)
        assert encode(start, plain) == (written.replace(" ", ""), stop)
        print(written, "->", plain, stop)


if __name__ == "__main__":
    example()
