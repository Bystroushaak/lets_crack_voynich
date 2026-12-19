"""
One moving paper circle. Keep the fingertip on the table while turning it.
Use alongside readwolf.py, read54.py and readqor.py. No external packages.
"""

import read54
import readqor
import argparse
import readwolf
from dataclasses import dataclass

AD_NAMES = "bcfsehulodigmnrat"


@dataclass(frozen=True)
class Sector:
    number: int
    letter: str
    mark: str
    exception: str
    target: int


@dataclass(frozen=True)
class Wheel:
    name: str
    sectors: tuple
    home: int
    bench: str = ""

    def put(self, number):
        if not 1 <= number <= len(self.sectors):
            raise ValueError(f"{self.name} has {len(self.sectors)} positions.")
        return self.sectors[number - 1 :] + self.sectors[: number - 1]

    def move(self, rim, letter, control=""):
        """Only the fixed line, the chosen sector and the fingertip are used."""
        top = rim[0]
        if top.letter == letter:
            finger = 0
            mark = top.exception
            target = self.home if control == "one" else top.target
        else:
            finger = next(i for i, v in enumerate(rim) if v.letter == letter and v.mark)
            mark = rim[finger].mark
            target = self.home
        start = next(i for i, v in enumerate(rim) if v.number == target)
        offset = (start - finger) % len(rim)
        if control == "mirror":
            offset = -offset
        new = rim[offset:] + rim[:offset]
        if control != "mirror":
            assert new[finger].number == target
        return finger, target, mark, new

    def pen(self, text):
        return text.replace(self.bench, "cth") if self.bench else text

    def events(self, text, start, read=False):
        if read:
            printed = "".join(text.split())
            text = printed.replace("cth", self.bench) if self.bench else printed
            if self.pen(text) != printed:
                raise ValueError("Invalid ligature.")
        else:
            text = read54.fold(text)
        rim = self.put(start)
        pos = 0
        while pos < len(text):
            if read and text[pos] == "q":
                letter = rim[0].letter
            elif read:
                choices = [(len(v.mark), v.letter) for v in rim if v.mark and text.startswith(v.mark, pos)]
                if not choices:
                    raise ValueError(f"No mark at offset {pos}.")
                letter = max(choices)[1]
            else:
                letter = text[pos]
            finger, target, mark, nxt = self.move(rim, letter)
            if read and not text.startswith(mark, pos):
                raise ValueError(f"Wrong mark at offset {pos}, expected {mark}.")
            yield rim[0], letter, finger, mark, target, nxt[0]
            rim = nxt
            pos += len(mark) if read else 1

    def use(self, text, start, read=False):
        stop = self.put(start)[0]
        result = []
        for _, letter, _, mark, _, stop in self.events(text, start, read):
            result.append(letter if read else mark)
        result = "".join(result)
        return (result if read else self.pen(result)), stop.number


def wolf():
    sectors = tuple(Sector(i, c, w, "qo", 1) for i, (c, _, _, w) in enumerate(readwolf.TABLE, 1))
    return Wheel("wolf", sectors, 1)


def card(name, table, names=read54.ABC):
    circle = []
    for i in range(68):
        n = i + 1
        p, _, w = table.marks[i % 17]
        target = 1 + (table.home - 1) % 17 + 17 * (i // 17)
        command = "qokar" if n in (43, 60) else table.short
        circle.append(Sector(n, names[i % 17], w if n == p else "", command, target))
    return Wheel(name, tuple(circle), table.home, getattr(table, "bench", ""))


AD = card("ad", read54.SHORT, AD_NAMES)
DIRECT = card("direct", read54.DIRECT)
QOR = card("qor", readqor.Block())
ALT = card("alt", readqor.Block("cht"))
WOLF = wolf()
WHEELS = {w.name: w for w in (WOLF, AD, DIRECT, QOR, ALT)}


def run(args):
    chosen = WHEELS[args.key]
    read = args.decode is not None
    if args.encode is not None or read:
        text = args.decode if read else args.encode
        start = args.start if args.start is not None else chosen.home
    else:
        text, start, read = {
            "wolf": ("al lupo", 1, False),
            "ad": ("ad uno ad uno", 35, False),
            "direct": (read54.ROW, 4, True),
            "qor": ("".join(readqor.LINES), 15, True),
            "alt": ("".join(readqor.LINES), 15, True),
        }[chosen.name]
        if args.start is not None:
            start = args.start
    print("line before   input   finger*    mark   bring   line after")
    for top, c, finger, mark, target, end in chosen.events(text, start, read):
        print(
            f"{top.letter:>3} {top.number:>2} {c:>11} {finger:>8} {mark:>9} {target:>7}     {end.letter} {end.number:>2}"
        )
    result, stop = chosen.use(text, start, read)
    assert chosen.use(result, start, not read) == ("".join(text.split()) if read else read54.fold(text), stop)
    print("* Clockwise steps from the fixed line. Keep the finger still until the target is there.")
    print(result, "to", stop)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", choices=WHEELS, default="wolf")
    parser.add_argument("--start", type=int, help="Number of the first sector at the fixed line")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--encode")
    group.add_argument("--decode")
    run(parser.parse_args())
