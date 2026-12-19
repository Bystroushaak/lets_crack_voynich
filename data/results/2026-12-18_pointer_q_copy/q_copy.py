"""
A local q spelling for the I586 table, with a reader given the initial arm.

The command defaults to the three-contact rule. The alternative shared
rule uses the 12 9 or final 16 test at word-initial 10 in I594. Every
other cell is fixed. All spaces separate input words.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_q_copy/q_copy.py 3 qokain
python results/2026-12-18_pointer_q_copy/q_copy.py 3 1 12 9 8
"""

from __future__ import annotations

import sys
import argparse

from pathlib import Path
from functools import lru_cache

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "2026-12-18_pointer_bench_entry"))

from opposite import TABLE
from opposite import opposite
from opposite import start_word

Slots = tuple[int, ...]
Words = tuple[str, ...]
Groups = tuple[Slots, ...]
Options = tuple[tuple[int, Slots], ...]
METHODS = ("I586", "q", "qo", "qok", "expand", "join", "shared")
DELAYS = {"one": 1, "two": 2, "three": 3, "rest": None}
ALL = (*METHODS, *DELAYS)


def arm(p: int, n: int) -> int:
    return (p - 1 - n) % 4 + 1


def marked(xs: Slots) -> bool:
    """The existing I594 test, called on 1 here and on 10 at word entry."""
    _, second, third = (xs + (None, None))[:3]
    return opposite(second, third, guard=False, narrow=True)


def entry(p: int, phase: int, xs: Slots) -> int:
    if xs[0] == 10 and marked(xs):
        return 3

    return start_word(p, phase, xs[0])


def spelling(xs: Slots, method: str, following: str = "") -> str:
    """At P3/1 the next two arms inside the word would be P2 and P1."""
    if method in ("q", "qo", "qok"):
        return method

    piece = TABLE[1][xs[1] - 1] if len(xs) > 1 else ""
    if method == "I586":
        return {"o": "q", "k": "qo"}.get((piece or following)[:1], "qok")

    if marked(xs):
        return "qok"

    if method == "expand" or not piece.startswith("o"):
        return "qo"

    if method == "shared" and piece in ("ok", "od") and len(xs) > 2 and TABLE[0][xs[2] - 1] == "a":
        return "qo"

    return "q"


@lru_cache(maxsize=24000)
def possible(text: str, p: int, closed: bool) -> bool:
    """Could the indicated arm spell this entire word or start with this prefix?"""
    if not text:
        return True

    for x, piece in enumerate(TABLE[p - 1], 1):
        for t in (("q", "qo", "qok") if (p, x) == (3, 1) else (piece,)):
            if not closed and t.startswith(text):
                return True

            if text.startswith(t) and possible(text[len(t) :], arm(p, 1), closed):
                return True

    return False


def preferred(text: str, closed: bool) -> str:
    """Try the ordinary qo, then q, then qok. An incomplete rival blocks a change."""
    for token in ("qo", "q", "qok"):
        if text.startswith(token) and possible(text[len(token) :], 2, closed):
            return token

    return ""


def delayed(p: int, xs: Slots, depth: int | None) -> Words:
    """
    Try the I586 form. Use it if the first possible cut points back to it.
    For the unbounded reference, make decisions from the end of the word.
    At depth one through three all following pieces in the test are fixed.
    """
    text = [TABLE[arm(p, i) - 1][x - 1] for i, x in enumerate(xs)]
    for i in reversed(range(len(xs))):
        if (arm(p, i), xs[i]) != (3, 1):
            continue

        stop = len(xs) if depth is None else i + 1 + depth
        following = "".join(text[i + 1 : stop])
        target = {"o": "q", "k": "qo"}.get(following[:1], "qok")
        wanted = preferred(target + following, stop >= len(xs))
        text[i] = target if wanted == target else "qo"

    return tuple(text)


@lru_cache(maxsize=8)
def reach(method: str) -> int | None:
    depth = DELAYS[method]
    if depth is None:
        return None

    return 3 + sum(max(map(len, TABLE[arm(3, i) - 1])) for i in range(1, depth + 1))


def pieces(p: int, xs: Slots, method: str = "shared", following: str = "") -> Words:
    if method not in ALL or not xs or any(not 1 <= x <= 17 for x in xs):
        raise ValueError("Check the method and input slots.")

    if method in DELAYS:
        return delayed(p, xs, DELAYS[method])

    return tuple(
        spelling(xs[i:], method, following) if (arm(p, i), x) == (3, 1) else TABLE[arm(p, i) - 1][x - 1]
        for i, x in enumerate(xs)
    )


def emit(p: int, xs: Slots, method: str = "shared", following: str = "") -> str:
    return "".join(pieces(p, xs, method, following))


def cut(text: str) -> str:
    """Select the written part of P3/1 directly, without searching a suffix."""
    if text.startswith("qokaii") or text == "qoky":
        return "qok"

    after = text[2:]
    if after.startswith(("t", "d", "k")) and not after.startswith(("ka", "da")):
        return "q"

    return "qo"


def read(p: int, text: str, method: str = "shared") -> Slots | None:
    """Read from a known arm, then reject noncanonical spellings by writing back."""
    if method not in DELAYS and method != "shared":
        raise ValueError("The direct reader takes shared or a delay method.")

    remaining = text
    slots = []
    while remaining:
        a = arm(p, len(slots))
        if a == 3 and remaining.startswith("qo"):
            x = 1
            if method == "shared":
                t = cut(remaining)
            else:
                limit = reach(method)
                t = preferred(remaining[:limit], limit is None or len(remaining) <= limit)
                if not t:
                    return None
        else:
            match = next(((x, t) for x, t in enumerate(TABLE[a - 1], 1) if remaining.startswith(t)), None)
            if match is None:
                return None

            x, t = match

        slots.append(x)
        remaining = remaining[len(t) :]

    result = tuple(slots)
    return result if result and emit(p, result, method) == text else None


@lru_cache(maxsize=72000)
def unrestricted(text: str, p: int) -> tuple[Slots, ...]:
    """Independently enumerate every split with q, qo or qok at P3/1."""
    if not text:
        return ((),)

    found = []
    for x, piece in enumerate(TABLE[p - 1], 1):
        for t in (("q", "qo", "qok") if (p, x) == (3, 1) else (piece,)):
            if text.startswith(t):
                for rest in unrestricted(text[len(t) :], arm(p, 1)):
                    found.append((x,) + rest)

    return tuple(found)


@lru_cache(maxsize=72000)
def options(text: str, method: str, following: str = "") -> Options:
    if "q" not in text:
        return static(text)

    if method != "I586" and following:
        return options(text, method)

    return tuple((p, xs) for p in range(1, 5) for xs in unrestricted(text, p) if emit(p, xs, method, following) == text)


@lru_cache(maxsize=20000)
def static(text: str) -> Options:
    return tuple((p, xs) for p in range(1, 5) for xs in unrestricted(text, p))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start", type=int, choices=range(1, 5))
    parser.add_argument("word", nargs="+")
    parser.add_argument("--method", choices=("shared", *DELAYS), default="three")
    args = parser.parse_args()
    p = args.start
    if len(args.word) == 1 and not args.word[0].isdigit():
        xs = read(p, args.word[0], args.method)
        if xs is None:
            print("No reading at this arm.")
            return
    else:
        xs = tuple(map(int, args.word))

    ws = pieces(p, xs, args.method)
    print("Slots", *xs)
    print("Arms", *(arm(p, i) for i in range(len(xs))))
    print("Pieces", *ws)
    print("Written", "".join(ws))
    assert read(p, "".join(ws), args.method) == xs


if __name__ == "__main__":
    main()
