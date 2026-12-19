"""
One-home disc. Spell the aiin contact with as many i as the red digit.
Keep ch before k or t separate at two positions. They were fitted to
the two selected lines. This is a demonstration with invented names.
"""

import re
import argparse
from one_home import turn
from one_choice import read
from one_home import LABELS
from one_bench import SAMPLE
from one_home import COMMANDS
from one_home import normalize
from one_bench import ALTERNATE
from one_choice import spelling

FORMS = ("ain", "aiin", "iiin")
PATTERN = re.compile("aiin|iiin|ain")
PAGES = (
    "qoeedy lchedy chees ol oiiin chchky shekeey qokey qoky saiin sy",
    "qokeedy qokey daiin olkain dal chedy ololdal chchty tedy",
)
SPOTS = ((43, 68), (18, 43))


def plain(ink):
    return PATTERN.sub("aiin", ink)


def write_line(source, top=1, after=False, forms=FORMS, trace=False):
    separate = SPOTS[int(after)]
    result = []
    for number, line in enumerate(normalize(source).split(" / ")):
        if number:
            top = (top - 19) % 68 + 1
        words = []
        for word in line.split():
            where = {}
            raw = ""
            before = top
            for i, letter in enumerate(word):
                where[len(raw)] = top
                motion = turn(top, LABELS.index(letter) + 1, i == 0, LABELS)
                ink = motion.mark
                if ink == "aiin":
                    look = motion.after if after else top
                    count = len(COMMANDS[look - 1])
                    ink = forms[count - 1]
                    if trace:
                        print("  aiin", look, "red", count, "gives", ink)
                raw += ink
                top = motion.after
            ink = spelling(raw, "cht", lambda j, at, m, step=where: step[j] not in separate)
            if trace:
                print(f"{before:>2}  {word:>10}   {ink:>12}   {top:>2}")
            words.append(ink)
        result.append(" ".join(words))
    return " / ".join(result), top


def decipher(ink, top=1, after=False, forms=FORMS):
    ink = normalize(ink)
    src, end = read(plain(ink), top)
    other, finish = write_line(src, top, after, forms)
    assert end == finish
    if ink != other:
        raise ValueError("This writer would give " + other)
    return src, end


def paths(ink, after=False, forms=FORMS):
    for s in range(1, 69):
        try:
            src, end = decipher(ink, s, after, forms)
        except ValueError:
            continue
        yield s, src, end


def example(opts):
    if opts.write:
        text = normalize(opts.write)
        ink, end = write_line(text, opts.start, opts.after, trace=opts.trace)
        assert decipher(ink, opts.start, opts.after) == (text, end)
        print(ink, "->", end)
    elif opts.read:
        src, end = decipher(opts.read, opts.start, opts.after)
        if opts.trace:
            write_line(src, opts.start, opts.after, trace=True)
        print(src, "->", end)
    else:
        for loc, ink in zip(
            ("f76v.37", "f78r.30", "f66r RF", "f66r IT", "qokain", "qokaiin"),
            (*PAGES, SAMPLE, ALTERNATE, "qokain", "qokaiin"),
            strict=True,
        ):
            solutions = list(paths(ink, opts.after))
            print(loc, "starts", len(solutions))
            if solutions:
                top, src, end = solutions[0]
                print(top, src, "->", end)
                assert write_line(src, top, opts.after, trace=opts.trace) == (ink, end)
                print(ink)
            elif loc.startswith("f66r"):
                src, end = read(plain(ink), 1)
                print("Writer at 1", *write_line(src, 1, opts.after))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument(
        "--after", action="store_true", help="Use the digit after the stroke and the alternative pair of marks"
    )
    parser.add_argument("--trace", action="store_true")
    side = parser.add_mutually_exclusive_group()
    side.add_argument("--read")
    side.add_argument("--write")
    try:
        example(parser.parse_args())
    except ValueError as err:
        parser.error(str(err))
