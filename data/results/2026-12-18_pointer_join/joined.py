"""
Encode two input words as one visible token when the boundary is recoverable.

The first-read rule stays active at every input space. In each visible
token the full ordinary reading has priority. Otherwise admit one
unique internal break among those allowed by the policy.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_join/joined.py "olchedy" --rule l
"""

from __future__ import annotations

import sys
import argparse

from pathlib import Path
from typing import NamedTuple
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
from first_read import readings

POLICIES = ("plain", "l", "y", "r", "s", "first", "last", "any", "min2")


class Chunk(NamedTuple):
    parts: Words
    inputs: Groups
    starts: tuple[int, ...]
    end: Hand


@lru_cache(maxsize=60000)
def segment(h: Hand, w: str) -> tuple[int, Slots, Hand] | None:
    if h.slot == 0:
        item = next(((p, xs) for p, xs in readings(w) if p == h.p), None)
    else:
        item = take(h, w, "exact")

    if item is None:
        return None

    p, xs = item
    return p, xs, after(p, xs, h.phase)


def pair(h: Hand, left: str, right: str) -> Chunk | None:
    first = segment(h, left)
    if first is None:
        return None

    p, xs, mid = first
    second = segment(mid, right)
    if second is None:
        return None

    q, ys, end = second
    return Chunk((left, right), (xs, ys), (p, q), end)


@lru_cache(maxsize=48000)
def choices(h: Hand, w: str) -> tuple[Chunk, ...]:
    """The reader gets one written token at the current hand."""
    whole = segment(h, w)
    if whole is not None:
        p, xs, end = whole
        return (Chunk((w,), (xs,), (p,), end),)

    return tuple(c for i in range(1, len(w)) if (c := pair(h, w[:i], w[i:])))


def permits(chunk: Chunk, rule: str) -> bool:
    if len(chunk.parts) == 1 or rule == "any":
        return True
    if rule == "first":
        return len(chunk.inputs[0]) == 1
    if rule == "last":
        return len(chunk.inputs[1]) == 1
    if rule == "min2":
        return min(map(len, chunk.inputs)) >= 2
    if rule == "plain":
        return False

    return chunk.parts[0].endswith(rule)


def consume(h: Hand, w: str, rule: str) -> Chunk | None:
    valid = [c for c in choices(h, w) if permits(c, rule)]
    return valid[0] if len(valid) == 1 else None


def read_joined(words: Words, start: int, phase: int, rule: str) -> Route | None:
    h = Hand(start, 0, phase)
    parts, inputs, arms = [], [], []
    for w in words:
        c = consume(h, w, rule)
        if c is None:
            return None

        h = c.end
        parts.extend(c.parts)
        inputs.extend(c.inputs)
        arms.extend(c.starts)
    return Route(tuple(parts), tuple(inputs), tuple(arms), h)


def write_joined(groups: Groups, start: int, phase: int, rule: str, omit_after: frozenset[int] | None = None) -> Words:
    """
    Omit greedily or at the requested one-based input word boundaries.
    A supplied set must contain only permitted, non-overlapping omissions.
    """
    if omit_after is not None and any(i < 1 or i >= len(groups) or i + 1 in omit_after for i in omit_after):
        raise ValueError("Omissions need disjoint pairs of consecutive input words.")
    route = write(groups, start, phase)
    output = []
    h = Hand(start, 0, phase)
    i = 0
    while i < len(groups):
        if i + 1 < len(groups) and (omit_after is None or i + 1 in omit_after):
            together = route.words[i] + route.words[i + 1]
            c = consume(h, together, rule)
            if c is not None and c.parts == route.words[i : i + 2]:
                assert c.inputs == groups[i : i + 2]
                output.append(together)
                h = c.end
                i += 2
                continue

            if omit_after is not None:
                raise ValueError(f"The space after input word {i+1} cannot be recovered.")

        output.append(route.words[i])
        h = after(route.starts[i], groups[i], h.phase)
        i += 1

    assert h == route.end
    return tuple(output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message")
    parser.add_argument("--rule", choices=POLICIES, default="l")
    parser.add_argument("--start", type=int, choices=range(1, 5))
    parser.add_argument("--phase", type=int, choices=range(17), default=0)
    parser.add_argument("--write", action="store_true")
    parser.add_argument(
        "--omit-after", type=int, nargs="*", help="Exact one-based input word numbers before hidden spaces"
    )
    args = parser.parse_args()
    if args.omit_after is not None and not args.write:
        parser.error("--omit-after requires --write")
    if args.write:
        if args.start is None:
            parser.error("--write requires --start")
        groups = tuple(tuple(map(int, x.split())) for x in args.message.split("/"))
        omit = frozenset(args.omit_after) if args.omit_after is not None else None
        try:
            words = write_joined(groups, args.start, args.phase, args.rule, omit)
        except ValueError as error:
            parser.error(str(error))
        print(" ".join(words))
        assert read_joined(words, args.start, args.phase, args.rule) == write(groups, args.start, args.phase)
        return

    words = tuple(args.message.split())
    n = 0
    for p in ((args.start,) if args.start else range(1, 5)):
        r = read_joined(words, p, args.phase, args.rule)
        if r:
            assert write(r.inputs, p, args.phase) == r
            print(f"P{p}  {' '.join(r.words)}  {r.show()}  {r.end}")
            n += 1
    print(f"{n} routes")


if __name__ == "__main__":
    main()
