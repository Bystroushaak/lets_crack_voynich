"""
Read aloud on the two printed 17-place templates. No manuscript data or libraries needed.
"""

import argparse
from dataclasses import dataclass

OLD = ("d", "o", "", "l", "t", "", "", "e", "k", "", "", "", "", "y", "ch", "", "")
NEW = ("s", "aiin", "t", "l", "m", "r", "a", "sh", "e", "o", "", "k", "ch", "y", "", "", "d")
STRIPS = {
    "f84v.13": "qotedy dokedy dol lkeey",
    "f114v.15": "qotody cheol kchedy ldy",
    "f107v.8": "qotedy ltedy otedam",
    "f66v.8": "qokol keedy cheky chety kody",
}


@dataclass(frozen=True)
class Card:
    rim: tuple
    home: int
    after: int

    def trace(self, text, cut):
        joined = "".join(text.split())
        if cut not in ("q", "qo", "qok", "qokar") or not joined.startswith(cut):
            raise ValueError("Invalid initial cut")
        top = self.after
        order = list(range(1, 18))
        circle = order[top - 1 :] + order[: top - 1]
        i = len(cut)
        while i < len(joined):
            mark = max((c for c in self.rim if c and joined.startswith(c, i)), key=len, default=None)
            if mark is None:
                raise ValueError(f"No mark for {joined[i:]} on this card")
            sector = self.rim.index(mark) + 1
            finger = circle.index(sector)
            if finger == 0:
                yield top, mark, sector, finger, None
                return
            while circle[finger] != self.home:
                circle = circle[1:] + circle[:1]
            yield top, mark, sector, finger, circle[0]
            top = circle[0]
            i += len(mark)

    def works(self, text, cut):
        return all(stop is not None for *_, stop in self.trace(text, cut))


A = Card(OLD, 1, 1)
B = Card(NEW, 9, 2)


def main(args):
    trial = B if args.card == "B" else A
    words = STRIPS.get(args.text, args.text)
    print("Check", words, "with card", args.card)
    for cut in ("q", "qo", "qok", "qokar"):
        if not words.startswith(cut):
            continue
        print("After", cut, "put", trial.after, "at the line")
        print("top  wanted  sector  finger  next")
        for top, mark, sector, index, stop in trial.trace(words, cut):
            state = str(stop) if stop is not None else "forced q"
            print(f"{top:>3} {mark:>7} {sector:>7} {index:>7}  {state}")
        if trial.works(words, cut):
            print("No premature q on this strip.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--card", choices=("A", "B"), default="A")
    parser.add_argument("text", nargs="?", default="f84v.13")
    main(parser.parse_args())
