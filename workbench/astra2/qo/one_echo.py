"""
Single letter versus a doubled source letter. Hold the finger once
and choose how many i to write. Use the same one-return disc.
"""

import re
import argparse
from one_home import use
from one_home import turn
from one_lap import CASES
from one_home import LABELS
from one_home import normalize

ENDING = re.compile("aiin|ain")


def encode(text, top=1, reverse=False, trace=False):
    results = []
    for n, line in enumerate(normalize(text).split(" / ")):
        if n:
            top = (top - 19) % 68 + 1
        words = []
        for w in line.split():
            letters = []
            i = 0
            while i < len(w):
                motion = turn(top, LABELS.index(w[i]) + 1, i == 0, LABELS)
                mark = motion.mark
                take = 1
                if mark == "aiin":
                    repeat = w[i + 1 : i + 2] == w[i]
                    if repeat:
                        take = 2
                    mark = "aiin" if repeat != reverse else "ain"
                if trace:
                    print(f"{w[i:i+take]:>3}  {top:>2}  {mark:>5}  {motion.after:>2}")
                letters.append(mark)
                top = motion.after
                i += take
            words.append("".join(letters))
        results.append(" ".join(words))
    return " / ".join(results), top


def read(ink, top=1, reverse=False):
    ink = normalize(ink)
    raw = ENDING.sub("aiin", ink)
    skeleton, end = use(raw, top, True, LABELS)
    ticks = iter(ENDING.findall(ink))
    start = top
    result = []
    for n, line in enumerate(skeleton.split(" / ")):
        if n:
            top = (top - 19) % 68 + 1
        words = []
        for w in line.split():
            parts = []
            for j, c in enumerate(w):
                motion = turn(top, LABELS.index(c) + 1, j == 0, LABELS)
                parts.append(c)
                if motion.mark == "aiin" and ((next(ticks) == "aiin") != reverse):
                    parts.append(c)
                top = motion.after
            words.append("".join(parts))
        result.append(" ".join(words))
    src = " / ".join(result)
    assert end == top and next(ticks, None) is None
    if encode(src, start, reverse) != (ink, end):
        raise ValueError("A repeated letter would have been paired earlier.")
    return src, end


def paths(ink, reverse=False):
    for p in range(1, 69):
        try:
            src, end = read(ink, p, reverse)
        except ValueError:
            continue
        yield p, src, end


def run(args):
    if args.write:
        text = normalize(args.write)
        ink, end = encode(text, args.start, args.reverse, args.trace)
        assert read(ink, args.start, args.reverse) == (text, end)
        print(ink, "->", end)
    elif args.read:
        src, end = read(args.read, args.start, args.reverse)
        if args.trace:
            encode(src, args.start, args.reverse, True)
        print(src, "->", end)
    else:
        for loc, ink in CASES:
            src, end = read(ink, args.start, args.reverse)
            assert encode(src, args.start, args.reverse, args.trace) == (ink, end)
            print(loc, src, "->", ink, "->", src, end)
        print("f111v.30 starts", len(list(paths("qetain otain ar lkain", args.reverse))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=2)
    parser.add_argument("--reverse", action="store_true", help="Double the source letter for ain instead")
    parser.add_argument("--trace", action="store_true")
    side = parser.add_mutually_exclusive_group()
    side.add_argument("--read")
    side.add_argument("--write")
    try:
        run(parser.parse_args())
    except ValueError as err:
        parser.error(str(err))
