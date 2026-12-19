"""
A trial distinction between initial ch and sh at an I601 word entry.

The optional mark changes no input or movement. Its permission
depends only on the ordinary row and the actual starting row.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-19_pointer_marked/marked.py "ol shedy" --start 1
python results/2026-12-19_pointer_marked/marked.py "10 14 / 13 1 10 16" --start 1 --write
"""

from __future__ import annotations

import sys
import argparse

from pathlib import Path
from functools import lru_cache

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-18_pointer_first_read"))

from first_read import Hand
from first_read import take
from first_read import Route
from first_read import Slots
from first_read import Words
from first_read import after
from first_read import write
from first_read import Groups
from first_read import ordinary
from first_read import readings

RULES = ("plain", "move", "stay", "local", "optional")


def usual(h: Hand) -> int:
    return ordinary(h) if h.slot else h.p


def literal(h: Hand, w: str) -> tuple[int, Slots] | None:
    if h.slot:
        return take(h, w, "exact")

    return next(((p, xs) for p, xs in readings(w) if p == h.p), None)


def permit(b: int, p: int, mode: str) -> bool:
    if mode == "plain" or b == p == 4:
        return False

    if mode == "move":
        return b != p
    if mode == "stay":
        return b == p
    if mode == "local":
        return b != 4
    if mode == "optional":
        return True

    raise ValueError(mode)


def line(r: Route, phase: int, mode: str, selected: frozenset[int] | None = None) -> Route:
    """Apply the visible mark after the base writer has made its decisions."""
    if selected is not None and mode not in ("local", "optional"):
        raise ValueError("A free choice of sites requires an optional rule.")

    h = Hand(r.starts[0], 0, phase)
    out = []
    used = set()
    for i, (w, p, xs) in enumerate(zip(r.words, r.starts, r.inputs, strict=True)):
        if w.startswith("ch") and permit(usual(h), p, mode) and (selected is None or i in selected):
            w = "sh" + w[2:]
            used.add(i)

        out.append(w)
        h = after(p, xs, h.phase)

    if selected is not None and used != selected:
        raise ValueError("An indicated mark is unavailable.")
    assert h == r.end
    return r._replace(words=tuple(out))


def put(groups: Groups, start: int, phase: int, mode: str, selected: frozenset[int] | None = None) -> Route:
    return line(write(groups, start, phase), phase, mode, selected)


@lru_cache(maxsize=84000)
def get(h: Hand, w: str, mode: str) -> tuple[int, Slots] | None:
    item = literal(h, w)
    if w.startswith("sh"):
        if item:
            assert item[0] == usual(h) == 4 and item[1][0] == 16
            return item

        alt = literal(h, "ch" + w[2:])
        if alt and permit(usual(h), alt[0], mode):
            return alt
        return None

    if item and w.startswith("ch") and mode in ("move", "stay") and permit(usual(h), item[0], mode):
        return None
    return item


def read(words: Words, start: int, phase: int, mode: str) -> Route | None:
    h = Hand(start, 0, phase)
    starts, groups = [], []
    for w in words:
        item = get(h, w, mode)
        if item is None:
            return None

        p, xs = item
        starts.append(p)
        groups.append(xs)
        h = after(p, xs, h.phase)
    return Route(words, tuple(groups), tuple(starts), h)


def check(r: Route, phase: int, mode: str) -> None:
    original = write(r.inputs, r.starts[0], phase)
    chosen = None
    if mode in ("local", "optional"):
        chosen = frozenset(i for i, (a, b) in enumerate(zip(r.words, original.words, strict=True)) if a != b)

    assert line(original, phase, mode, chosen) == r
    assert read(r.words, r.starts[0], phase, mode) == r


def show(r: Route, phase: int) -> None:
    h = Hand(r.starts[0], 0, phase)
    original = write(r.inputs, h.p, phase)
    print(" ".join(r.words))
    print(r.show())
    for i, (w, xs, p) in enumerate(zip(r.words, r.inputs, r.starts, strict=True)):
        b = usual(h)
        h = after(p, xs, h.phase)
        print(f"ordinary P{b}, chosen P{p}, {original.words[i]} -> {w}, {h}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message")
    parser.add_argument("--start", type=int, choices=range(1, 5))
    parser.add_argument("--phase", type=int, choices=range(17), default=0)
    parser.add_argument("--rule", choices=RULES, default="move")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--mark", type=int, nargs="*", help="One-based word indices for optional marking")
    args = parser.parse_args()
    if args.write:
        if args.start is None:
            parser.error("--write requires --start")
        chosen = frozenset(x - 1 for x in args.mark) if args.mark is not None else None
        try:
            groups = tuple(tuple(map(int, x.split())) for x in args.message.split("/"))
            r = put(groups, args.start, args.phase, args.rule, chosen)
        except ValueError as exc:
            parser.error(str(exc))
        show(r, args.phase)
        check(r, args.phase, args.rule)
        return

    if args.mark is not None:
        parser.error("--mark requires --write")
    n = 0
    for p in ((args.start,) if args.start else range(1, 5)):
        r = read(tuple(args.message.split()), p, args.phase, args.rule)
        if r:
            check(r, args.phase, args.rule)
            show(r, args.phase)
            n += 1
    print(n, "routes")


if __name__ == "__main__":
    main()
