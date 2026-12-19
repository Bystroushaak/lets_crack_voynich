"""
Two fixed alphabets for f66r.54. All positions are one-based.

The small disc carries 17 labels four times. Each label has one ordinary
contact. If the label occurs directly beneath outer 53, that copy takes
priority. Only the two p copies give qokar. The inner disc returns to its
usual home, except after a q command, when it returns to the copy in the
arrival quarter. The alphabet names are arbitrary. No translation is implied.
"""

import argparse
from dataclasses import dataclass

ROW = "qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary"
ABC = "abcdefghilmnorstu"
FOLD = str.maketrans("jyvwkqxzp", "iiuuccssf")


def cycle(p):
    return 1 + (p - 1) % 68


def slot(p):
    return 1 + (p - 1) % 17


def fold(text):
    return "".join(c for c in text.lower().translate(FOLD) if c in ABC)


@dataclass(frozen=True)
class Card:
    home: int
    start: int
    short: str
    marks: tuple

    def turn(self, state, letter, names):
        s, h = state
        position = names.index(letter)
        under = cycle(53 + h - s)
        if position == (under - 1) % 17:
            mark = "qokar" if under in (43, 60) else self.short
            return under, 1, mark, (53, slot(self.home) + 17 * ((under - 1) // 17))
        p, ring, mark = self.marks[position]
        return p, ring, mark, (cycle(s + p - h), self.home)

    def walk(self, text, read, start=None, names=ABC):
        if sorted(names) != list(ABC):
            raise ValueError("The names must be a permutation of " + ABC)
        state = start or (self.start, self.home)
        if not (1 <= state[0] <= 68 and 1 <= state[1] <= 68 and slot(state[1]) == slot(self.home)):
            raise ValueError("Invalid starting position")
        at = 0
        while at < len(text):
            if read:
                if text[at] == "q":
                    letter = names[(53 + state[1] - state[0] - 1) % 17]
                else:
                    choices = [
                        (len(w), c) for c, (_, _, w) in zip(names, self.marks, strict=True) if text.startswith(w, at)
                    ]
                    if not choices:
                        return
                    letter = max(choices)[1]
            else:
                letter = text[at]
            p, r, u, stop = self.turn(state, letter, names)
            if read and not text.startswith(u, at):
                return
            yield state, letter, p, r, u, stop
            at += len(u) if read else 1
            state = stop

    def encode(self, text, start=None, names=ABC):
        state = start or (self.start, self.home)
        joined = []
        events = self.walk(fold(text), False, state, names)
        for _, _, _, _, w, state in events:
            joined.append(w)
        return "".join(joined), state

    def decode(self, text, start=None, names=ABC):
        state = start or (self.start, self.home)
        compact = "".join(text.split())
        joined = []
        length = 0
        events = self.walk(compact, True, state, names)
        for _, c, _, _, w, state in events:
            length += len(w)
            joined.append(c)
        if length != len(compact):
            return None
        return "".join(joined), state


# Each entry gives the ordinary small-disc position, ring and inscription.
SHORT = Card(
    1,
    32,
    "qo",
    (
        (18, 4, "k"),
        (2, 4, "l"),
        (54, 3, "al"),
        (55, 4, "sheky"),
        (5, 4, "m"),
        (23, 4, "r"),
        (58, 3, "d"),
        (8, 4, "aiin"),
        (43, 4, "te"),
        (61, 4, "o"),
        (45, 4, "dar"),
        (12, 3, "keeod"),
        (30, 4, "s"),
        (31, 4, "y"),
        (32, 4, "t"),
        (16, 3, "ke"),
        (34, 3, "ch"),
    ),
)
DIRECT = Card(
    17,
    66,
    "qok",
    (
        (18, 4, "k"),
        (2, 4, "l"),
        (54, 3, "al"),
        (55, 4, "sheky"),
        (56, 4, "e"),
        (23, 4, "r"),
        (58, 3, "daiin"),
        (25, 3, "ar"),
        (26, 3, "o"),
        (61, 3, "aiin"),
        (62, 4, "dy"),
        (63, 4, "x"),
        (13, 4, "f"),
        (31, 4, "y"),
        (32, 4, "t"),
        (50, 3, "dar"),
        (34, 3, "ch"),
    ),
)
CARDS = {26: SHORT, 28: DIRECT}


def run(card, args):
    state = tuple(args.start) if args.start else (card.start, card.home)
    print("Ordinary home", card.home, "starting at", state)
    read = args.encode is None
    text = "".join((ROW if args.decode is None else args.decode).split()) if read else fold(args.encode)
    if args.trace:
        print("outer inner  input  copy  ring  mark   stop home")
    done = 0
    answer = []
    events = card.walk(text, read, state, args.names)
    for (s, h), c, p, r, w, state in events:
        if args.trace:
            print(f"{s:>5} {h:>5} {c:>6} {p:>5} {r:>5} {w:>6} {state[0]:>5} {state[1]:>4}")
        answer.append(c if read else w)
        done += len(w) if read else 1
    print("".join(answer), "to", state)
    if done < len(text):
        print(f"Stopped after {done} characters. Unread {text[done:]}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", choices=tuple(CARDS), type=int, default=26)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--encode", help="Latin source, reduced to 17 letters")
    group.add_argument("--decode", help="Written EVA without unknown signs")
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--start", type=int, nargs=2, metavar=("OUTER", "INNER"))
    parser.add_argument("--names", default=ABC, help="Label the 17 slots in the order given")
    arguments = parser.parse_args()
    run(CARDS[arguments.key], arguments)
