"""
A trial way to signal two final inputs within one I601 word.

The original input has one word per visible word. When the last pair
is eligible, try the gap motion before that pair without inserting
a visible space. Ordinary readings take precedence. See ending_plan.md.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_join/tails.py "16 4 10 16" --start 4 --write
python results/2026-12-18_pointer_join/tails.py shedy --start 4
"""

from __future__ import annotations

import argparse

from joined import Hand
from joined import Slots
from joined import Words
from joined import after
from joined import Groups
from joined import segment

from first_read import emit
from first_read import THREE
from first_read import choose
from typing import NamedTuple
from functools import lru_cache

TAILS = {"ol": (10, 14), "dy": (10, 16), "or": (10, 10)}
RULES = {
    "plain": (),
    **{s: (t,) for s, t in TAILS.items()},
    "both": ((10, 14), (10, 16)),
    "optional": ((10, 14), (10, 16)),
}


class Form(NamedTuple):
    text: str
    xs: Slots
    start: int
    cut: int
    end: Hand


def ordinary_form(h: Hand, xs: Slots) -> Form:
    p = h.p if not h.slot else choose(h, xs, "exact")
    return Form(emit(p, xs, THREE), xs, p, 0, after(p, xs, h.phase))


def ending(h: Hand, xs: Slots) -> Form | None:
    prefix = ordinary_form(h, xs[:-2])
    tail = ordinary_form(prefix.end, xs[-2:])
    word = prefix.text + tail.text
    if segment(h, word) is not None:
        return None

    return Form(word, xs, prefix.start, len(prefix.text), tail.end)


def write_form(h: Hand, xs: Slots, rule: str, stay: bool = False) -> Form:
    if stay and rule != "optional":
        raise ValueError("Only optional writing allows a free stay.")

    if not stay and len(xs) >= 4 and xs[-2:] in RULES[rule]:
        special = ending(h, xs)
        if special is not None:
            return special

    return ordinary_form(h, xs)


@lru_cache(maxsize=84000)
def read_form(h: Hand, w: str, rule: str) -> Form | None:
    whole = segment(h, w)
    if whole is not None:
        p, xs, end = whole
        if rule != "optional" and len(xs) >= 4 and xs[-2:] in RULES[rule] and ending(h, xs) is not None:
            return None

        return Form(w, xs, p, 0, end)

    ys = TAILS.get(w[-2:])
    if len(w) <= 2 or ys not in RULES[rule]:
        return None

    first = segment(h, w[:-2])
    if first is None or len(first[1]) < 2:
        return None

    p, xs, mid = first
    tail = segment(mid, w[-2:])
    assert tail is not None and tail[1] == ys
    return Form(w, xs + ys, p, len(w) - 2, tail[2])


def write_words(words: Groups, h: Hand, rule: str) -> tuple[Form, ...]:
    out = []
    for xs in words:
        form = write_form(h, xs, rule)
        out.append(form)
        h = form.end

    return tuple(out)


def read_words(words: Words, h: Hand, rule: str) -> tuple[Form, ...] | None:
    out = []
    for w in words:
        form = read_form(h, w, rule)
        if form is None:
            return None
        out.append(form)
        h = form.end

    return tuple(out)


def explain(route: tuple[Form, ...]) -> str:
    return " ".join(f.text[: f.cut] + "|" + f.text[f.cut :] if f.cut else f.text for f in route)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message")
    parser.add_argument("--rule", choices=RULES, default="both")
    parser.add_argument("--start", type=int, choices=range(1, 5))
    parser.add_argument("--phase", type=int, choices=range(17), default=0)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        if args.start is None:
            parser.error("--write requires --start")
        words = tuple(tuple(map(int, x.split())) for x in args.message.split("/"))
        h = Hand(args.start, 0, args.phase)
        route = write_words(words, h, args.rule)
        text = tuple(f.text for f in route)
        assert read_words(text, h, args.rule) == route
        print(" ".join(text))
        print(explain(route), route[-1].end)
        return

    for p in ((args.start,) if args.start else range(1, 5)):
        h = Hand(p, 0, args.phase)
        route = read_words(tuple(args.message.split()), h, args.rule)
        if route:
            print(f"P{p}", explain(route), route[-1].end)
            print(" / ".join(" ".join(map(str, f.xs)) for f in route))


if __name__ == "__main__":
    main()
