"""
One pointer and a single return to 1. A constructed key for f108v.40.

All positions are one-based. The 17 letters repeat four times. Each input
has one default on a moving inner ring. If a copy is currently beside
outer 53, take that copy instead and write qo. Turn both discs, leave
the outer one where it stops and restore the inner to 1 after every
letter. Spaces and original spellings of folded letters are lost.
"""

import argparse

TABLE = (
    ("b", 1, 3, "aiin"),
    ("f", 36, 3, "y"),
    ("c", 20, 3, "ar"),
    ("d", 4, 4, "r"),
    ("g", 5, 4, "m"),
    ("o", 6, 3, "che"),
    ("r", 41, 3, "al"),
    ("h", 8, 3, "she"),
    ("i", 26, 3, "o"),
    ("l", 44, 4, "e"),
    ("m", 45, 3, "cho"),
    ("a", 12, 3, "k"),
    ("n", 13, 4, "f"),
    ("s", 14, 3, "l"),
    ("e", 49, 4, "t"),
    ("t", 67, 3, "v"),
    ("u", 51, 4, "d"),
)
NAMES = "".join(row[0] for row in TABLE)
FOLD = str.maketrans("jyvwkqxzp", "iiuuccssf")
LINE = "daiin sheeal qokeedy qokeedy qokeedy qotey qokeey qokeey otedy qotaiin"


def fold(source):
    return "".join(c for c in source.lower().translate(FOLD) if c in NAMES)


def turn(s, c):
    if not 1 <= s <= 68:
        raise ValueError("The outer position must be within 1..68.")
    q = (53 - s) % 68 + 1
    if c == NAMES[(q - 1) % 17]:
        return q, 1, "qo", 53
    _, p, r, w = TABLE[NAMES.index(c)]
    return p, r, w, (s + p - 2) % 68 + 1


def walk(text, read=False, start=1):
    raw = "".join(text.split()) if read else fold(text)
    pos = 0
    s = start
    while pos < len(raw):
        if not read:
            letter = raw[pos]
        elif raw[pos] == "q":
            letter = NAMES[(53 - s) % 17]
        else:
            letter = next((x for x, p, r, w in TABLE if raw.startswith(w, pos)), None)
            if letter is None:
                return
        p, r, u, j = turn(s, letter)
        if read and not raw.startswith(u, pos):
            return
        yield s, letter, p, r, u, j
        pos += len(u) if read else 1
        s = j


def encode(text, start=1):
    end = start
    out = []
    for _, _, _, _, w, end in walk(text, False, start):
        out.append(w)
    return "".join(out), end


def decode(text, start=1):
    end = start
    out = []
    used = 0
    for _, c, _, _, w, end in walk(text, True, start):
        out.append(c)
        used += len(w)
    if used != len("".join(text.split())):
        return None
    return "".join(out), end


def run(args):
    reverse = args.encode is None
    text = args.encode if not reverse else LINE if args.decode is None else args.decode
    if args.trace:
        print("outer letter copy ring    mark stop")
        for s, c, p, r, w, j in walk(text, reverse, args.start):
            print(f"{s:>5} {c:>5} {p:>5} {r:>4} {w:>7} {j:>4}")
    result = decode(text, args.start) if reverse else encode(text, args.start)
    if result is None:
        print("Not readable from this position.")
        return
    recovered, stop = result
    if reverse:
        assert encode(recovered, args.start) == ("".join(text.split()), stop)
    else:
        assert decode(recovered, args.start) == (fold(text), stop)
    print(recovered, "to", stop)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--trace", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--encode")
    group.add_argument("--decode")
    run(parser.parse_args())
