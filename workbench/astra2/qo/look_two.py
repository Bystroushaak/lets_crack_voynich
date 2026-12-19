"""
Standalone two-letter lookahead at the I586 q contact, with an explicit initial pointer.
The names giving dare and dire were chosen for the demonstration. They are not a translation.
"""

import argparse

TABLE = (
    ("dar", "e", "rok", "vro", "yv", "rod", "l", "dal", "i", "o", "a", "ya", "ch", "t", "s", "k", "yd"),
    ("qo", "m", "ra", "dar", "e", "ok", "rok", "v", "od", "ka", "dal", "ai", "rop", "ar", "ch", "y", "ot"),
    ("qok", "m", "ar", "e", "ok", "vro", "yv", "od", "k", "d", "pa", "r", "yar", "pch", "ot", "al", "yd"),
    ("e", "oke", "vro", "yv", "ody", "k", "da", "n", "p", "r", "a", "ch", "ypch", "l", "dk", "sh", "yd"),
)
NAMES = "dbcfghleraminostu"
START = 3
SLOTS = tuple[int, ...]


def command(soon: str, later: str) -> str:
    """Three pencil marks beside the table. Stop at a space."""
    if (soon, later) == ("ka", "i"):
        return "qo"
    if (soon, later) in (("ai", "i"), ("y", "")):
        return "qok"
    return "q"


def take_q(text: str, at: int) -> str:
    if text.startswith("qokaii", at) or (at + 4 == len(text) and text.startswith("qoky", at)):
        return "qok"
    if text.startswith("qokai", at):
        return "qo"
    return "q"


def pieces(slots: SLOTS, start: int = START) -> tuple[str, ...]:
    if start not in range(1, 5) or any(x not in range(1, 18) for x in slots):
        raise ValueError("Expected a pointer in 1..4 and slots in 1..17")
    labels = [TABLE[(start - 1 - i) % 4][x - 1] for i, x in enumerate(slots)]
    labels.extend(("", ""))
    for i, x in enumerate(slots):
        if (start - 1 - i) % 4 == 2 and x == 1:
            labels[i] = command(labels[i + 1], labels[i + 2])
    return tuple(labels[:-2])


def read(text: str, start: int = START) -> SLOTS | None:
    if start not in range(1, 5):
        raise ValueError("Initial pointer must be in 1..4")
    at = 0
    slots = []
    while at < len(text):
        p = (start - 1 - len(slots)) % 4
        if p == 2 and text[at] == "q":
            mark = take_q(text, at)
            if not text.startswith(mark, at):
                return None
            slots.append(1)
        else:
            x = next((k for k, w in enumerate(TABLE[p]) if text.startswith(w, at)), None)
            if x is None:
                return None
            slots.append(x + 1)
            mark = TABLE[p][x]
        at += len(mark)
    result = tuple(slots)
    if "".join(pieces(result, start)) != text:
        return None
    return result


def next_pointer(start: int, size: int) -> int:
    return 1 + (start - 1 - size) % 4


def convert(text: str, reading: bool, start: int = START, names: str = NAMES, trace: bool = False) -> tuple[str, int]:
    if len(names) != 17 or len(set(names)) != 17 or any(x.isspace() for x in names):
        raise ValueError("Label the 17 slots with distinct non-space characters")
    words = []
    p = start
    for word in text.split():
        if reading:
            slots = read(word, p)
            if slots is None:
                raise ValueError(f"No reading of {word} from pointer {p}")
        else:
            if not set(word) <= set(names):
                raise ValueError("Use only letters in " + names)
            slots = tuple(names.index(c) + 1 for c in word)
        marks = pieces(slots, p)
        after = next_pointer(p, len(slots))
        if trace:
            print("from", p, "slots", *slots, "marks", " | ".join(marks), "to", after)
        words.append("".join(names[x - 1] for x in slots) if reading else "".join(marks))
        p = after
    return " ".join(words), p


def run(args: argparse.Namespace) -> None:
    if args.slots:
        slot_numbers = tuple(args.slots)
        marks = pieces(slot_numbers, args.start)
        result = "".join(marks)
        assert read(result, args.start) == slot_numbers
        print(" | ".join(marks), "->", result, "to", next_pointer(args.start, len(slot_numbers)))
        return
    reading = args.read is not None
    text = args.read if reading else args.write
    result, after = convert(text, reading, args.start, args.names, args.trace)
    assert convert(result, not reading, args.start, args.names) == (" ".join(text.split()), after)
    print(result, "to", after)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, choices=range(1, 5), default=START)
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--names", default=NAMES)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--read")
    group.add_argument("--write", default="dare dire")
    group.add_argument("--slots", type=int, nargs="+")
    try:
        run(parser.parse_args())
    except ValueError as exc:
        parser.error(str(exc))
