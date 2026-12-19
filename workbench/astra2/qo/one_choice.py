"""
Read optional cth and ckh after an ordinary ch or sh. Each writer chooses once
what the joined mark means. A reader can expand either spelling.
"""

import argparse
from one_home import use
from one_home import turn
from one_bench import rules
from one_home import LABELS
from one_bench import ORDERS
from one_bench import SAMPLE
from one_home import normalize
from one_bench import ALTERNATE


def spelling(raw, order, choose):
    """Call choose at each opportunity with the current offsets on both tapes."""
    pairs = rules(order, True)
    out = ""
    pos = 0
    ready = False
    while pos < len(raw):
        if ready:
            pair = next(((a, b) for a, b in pairs if raw.startswith(a, pos)), None)
            if pair and choose(pos, len(out), pair[1]):
                pos += len(pair[0])
                out += pair[1]
                ready = False
                continue
        ready = raw.startswith(("ch", "sh"), pos)
        size = 2 if ready else 1
        out += raw[pos : pos + size]
        pos += size
    return out


def decisions(ink, order):
    """A spelling has a unique expansion under a chosen convention."""
    raw = ink
    for part, visible in rules(order, True):
        raw = raw.replace(visible, part)
    choices = []

    def choose(pos, at, join):
        take = ink.startswith(join, at)
        choices.append((pos, take))
        return take

    if spelling(raw, order, choose) != ink:
        raise ValueError("Unexpected bench")
    return raw, tuple(choices)


def render(source, top=1, order="cht", separate=(), names=LABELS):
    """Look under the arrow immediately after the previous ordinary ch or sh."""
    result = []
    for number, line in enumerate(normalize(source).split(" / ")):
        if number:
            top = (top - 19) % 68 + 1
        words = []
        for word in line.split():
            where = {}
            raw = ""
            for i, letter in enumerate(word):
                where[len(raw)] = top
                stroke = turn(top, 1 + names.index(letter), i == 0, names)
                raw += stroke.mark
                top = stroke.after
            words.append(spelling(raw, order, lambda j, at, joint, step=where: step[j] not in separate))
        result.append(" ".join(words))
    return " / ".join(result), top


def read(ink, top=1, order="cht", names=LABELS):
    raw, _ = decisions(normalize(ink), order)
    return use(raw, top, True, names)


def show(args):
    separate = set(args.separate or ())
    if args.write:
        ink, end = render(args.write, args.start, args.order, separate)
        assert read(ink, args.start, args.order) == (normalize(args.write), end)
        print(ink, "->", end)
    elif args.read:
        source, end = read(args.read, args.start, args.order)
        print(source, "->", end)
        if args.separate is not None:
            print("Writer with this setting", render(source, args.start, args.order, separate))
    else:
        for t in ("t", "k"):
            short = "chc" + t + "hy"
            full = decisions(short, args.order)[0]
            print("Two spellings", short, full)
            way = read(short, args.start, args.order)
            assert read(full, args.start, args.order) == way
            for places, wanted in (((), short), (range(1, 69), full)):
                assert render(way[0], args.start, args.order, places) == (wanted, way[1])
                print(way[0], "->", wanted, "->", *read(wanted, args.start, args.order))
        for ink in (SAMPLE, ALTERNATE):
            source, end = read(ink, args.start, args.order)
            print("f66r.54–56", "same writing", render(source, args.start, args.order, separate) == (ink, end))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--order", choices=ORDERS, default="cht")
    parser.add_argument("--separate", type=int, nargs="*", help="Leave open when one of these numbers is at the arrow")
    side = parser.add_mutually_exclusive_group()
    side.add_argument("--read")
    side.add_argument("--write")
    try:
        show(parser.parse_args())
    except ValueError as err:
        parser.error(str(err))
