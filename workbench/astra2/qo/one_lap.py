"""
Three short manuscript paths. Treat final ain and aiin as a single input.
A decreasing top means the number at the arrow decreases during a turn.
"""

import argparse
from one_home import use
from one_home import turn
from one_home import LABELS
from one_home import COMMANDS

CASES = (("f116r.16", "qotey dain"), ("f81r.22", "qol ol daiin"), ("f25v.5", "qochol dol cho daiin daiin"))


def walk(ink, start=2, way="decrease", trace=False):
    written = " ".join(w[:-3] + "aiin" if w.endswith("ain") else w for w in ink.split())
    prefix, word = written.rsplit(" ", 1)
    assert word == "daiin"
    first, before = use(prefix, start, True, LABELS)
    if 1 + (before - 1) % 17 == 17:
        return first, before, None, None, None
    src, end = use(written, start, True, LABELS)
    assert src == first + " uo" and use(src, start, False, LABELS) == (written, end)
    top = start
    total = 0
    starts = {i - src[:i].count(" ") for i, c in enumerate(src) if c != " " and (i == 0 or src[i - 1] == " ")}
    letters = src.replace(" ", "")
    for j, c in enumerate(letters):
        action = turn(top, 1 + LABELS.index(c), j in starts, LABELS)
        if j == len(letters) - 1:
            assert action.mark == "aiin" and end == action.after
            return src, before, top, total, end
        delta = action.after - top
        if not j:
            delta = 0
        elif way == "decrease":
            delta = -((-delta) % 68)
        elif way == "increase":
            delta %= 68
        else:
            delta = (delta + 34) % 68 - 34
        total += delta
        assert (10 + total) % 68 + 1 == action.after
        if trace:
            print(f"{action.letter:>3} {action.mark:>6} {top:>3} -> {action.after:>3}  {delta:>4}  {total:>4}")
        top = action.after
    raise AssertionError("Missing ending")


def show(way, trace):
    for name, text in CASES:
        print(name, text)
        for start in (2, 5):
            src, before, place, distance, end = walk(text, start, way, trace)
            if start == 2:
                assert (before, place, end) == (33, 61, 41)
                print(
                    COMMANDS[start - 1], src, "before d", before, "before ending", place, "turn", distance, "end", end
                )
            else:
                assert before == 51 and end is None
                print(COMMANDS[start - 1], src, "before d", before, "must write", COMMANDS[before - 1])
    print("All labels were chosen for the experiment.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--way", choices=("decrease", "increase", "short"), default="decrease")
    parser.add_argument("--trace", action="store_true")
    args = parser.parse_args()
    show(args.way, args.trace)
