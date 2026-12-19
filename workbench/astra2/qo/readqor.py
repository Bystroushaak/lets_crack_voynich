"""
Continuous f66r.54–56 reading, with invented letter names and one ligature.
Use with read54.py. No lookup of the manuscript or the source is needed.
"""

import argparse
from read54 import ABC
from read54 import ROW
from read54 import Card
from read54 import fold
from read54 import cycle

LINES = (ROW, "ykeeody choekeey okeody chekeody qokeey dyky chctho rotaiin", "dsheol okaiin sheodaiin")
MARKS = (
    (35, 4, "s"),
    (19, 3, "d"),
    (20, 4, "x"),
    (4, 3, "y"),
    (5, 4, "m"),
    (6, 3, "ch"),
    (41, 4, "as"),
    (8, 3, "she"),
    (60, 4, "t"),
    (61, 4, "o"),
    (45, 4, "dar"),
    (12, 4, "e"),
    (47, 3, "r"),
    (31, 3, "aiin"),
    (49, 4, "todal"),
    (33, 3, "k"),
    (17, 3, "ol"),
)


class Block(Card):
    name = "qor"
    homes = (4, 21, 38, 55)

    def __init__(self, bench="tch"):
        super().__init__(38, 8, "qok", MARKS)
        self.bench = bench

    def pen(self, text):
        return text.replace(self.bench, "cth")

    def undo(self, text):
        return "".join(text.split()).replace("cth", self.bench)

    def encode(self, text, start=None, names=ABC):
        written, end = super().encode(text, start, names)
        return self.pen(written), end

    def decode(self, text, start=None, names=ABC):
        raw = self.undo(text)
        if self.pen(raw) != "".join(text.split()):
            return None
        return super().decode(raw, start, names)


def run(args):
    card = Block(args.bench)
    start = (card.start, card.home) if args.start is None else tuple(args.start)
    if args.encode is not None:
        text = fold(args.encode)
        written, end = card.encode(text, start, args.names)
        print(written, end)
        assert card.decode(written, start, args.names) == (text, end)
        return
    lines = LINES if args.decode is None else (args.decode,)
    state = start
    message = []
    for i, line in enumerate(lines, 54):
        print("At", state, "under 53", cycle(53 + state[1] - state[0]))
        if args.trace:
            for (s, h), c, p, r, w, (j, g) in card.walk(card.undo(line), True, state, args.names):
                print(f"{s:>3} {h:>3}  {c}  {p:>2}  {r}  {w:<5}  {j:>2} {g:>2}")
        answer = card.decode(line, state, args.names)
        if answer is None:
            print("Cannot read", line)
            return
        word, state = answer
        message.append(word)
        print(i, word)
    raw = "".join("".join(lines).split())
    print("End", state, "under 53", cycle(53 + state[1] - state[0]))
    assert card.decode(raw, start, args.names) == ("".join(message), state)
    assert card.encode("".join(message), start, args.names) == (raw, state)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bench", choices=("tch", "cht"), default="tch")
    parser.add_argument("--names", default=ABC)
    parser.add_argument("--start", type=int, nargs=2)
    parser.add_argument("--trace", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--encode")
    group.add_argument("--decode")
    run(parser.parse_args())
