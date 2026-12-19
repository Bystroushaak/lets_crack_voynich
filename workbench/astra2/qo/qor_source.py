"""
A necessary repeated source sequence from three words and the nearby cut constraints.
"""

import numpy as np
from short54 import A
from short54 import B
from common import write
from common import output
from qor_words import VARY
from source54 import direct
from bodies_next import show
from qor_words import COMMON
from itertools import product
from qor_words import choices
from collections import Counter
from patterns import references

SEED = 665403
RANGE = ("qok", "qo", "q")


def ordinary(mark):
    return () if mark == "qok" else ("k",) if mark == "qo" else ("o", "k")


def shapes():
    for terms in product(*VARY):
        for word in (A, B):
            assert set(choices(COMMON | set(terms), word)) == {
                (q,) + ordinary(q) + tuple("eeody" if word == A else "eody") for q in RANGE
            }


def sequence(a, b, c):
    return tuple((q,) + ordinary(q) + tuple(body) for q, body in zip((a, b, c), ("eeody", "eody", "eody"), strict=True))


def window(text, b, c, partial=False):
    # i is the e at the beginning of the first shared eody.
    data = np.frombuffer(text, dtype=np.uint8)
    width = 4 + 1 + len(ordinary(b))
    third = width + 4 + 1 + len(ordinary(c))
    floor = width if partial else third
    n = len(text) - floor - 3
    if n <= 0:
        return np.empty(0, dtype=np.int32)
    idx = np.flatnonzero(data[:n] == data[width : width + n])
    for step in (1, 2, 3):
        idx = idx[data[idx + step] == data[idx + step + width]]
    if not partial:
        for step in range(4):
            idx = idx[data[idx + step] == data[idx + step + third]]
    return idx[idx >= 2]


def find(text, b, c, partial=False):
    positions = window(text, b, c, partial)
    data = np.frombuffer(text, dtype=np.uint8)
    positions = positions[data[positions - 1] == data[positions]]
    for i, j in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)):
        positions = positions[data[positions + i] != data[positions + j]]
    for a in RANGE:
        size = len(ordinary(a)) + 2
        pat = sequence(a, b, c)[: 2 if partial else 3]
        starts = positions[positions >= size] - size
        occupied = {}
        for i, u in enumerate(sum(pat, ())):
            if u.startswith("q"):
                continue
            if u in occupied:
                starts = starts[data[starts + i] == data[starts + occupied[u]]]
            else:
                for j in occupied.values():
                    starts = starts[data[starts + i] != data[starts + j]]
                occupied[u] = i
        yield a, starts


def control():
    rng = np.random.default_rng(SEED)
    calls = 0
    for marks in product(RANGE, repeat=3):
        pat = sequence(*marks)
        book = rng.integers(0, 17, 39, dtype=np.uint8).tobytes()
        vals = dict(zip("keody", rng.permutation(17)[:5], strict=True))
        plant = bytes(int(vals.get(u, rng.integers(17))) for u in sum(pat, ()))
        book = book[:13] + plant + book[13:]
        for b, c in product(RANGE, repeat=2):
            for partial in (True, False):
                for a, items in find(book, b, c, partial):
                    target = sequence(a, b, c)[: 2 if partial else 3]
                    assert list(items) == list(direct(book, target))
                    if (a, b, c) == marks:
                        assert 13 in items
                    calls += 1
    print(calls, "plant and brute comparisons", flush=True)


def run(folder):
    shapes()
    control()
    rng = np.random.default_rng(SEED + 1)
    records = []
    examples = []
    for name, b in references():
        for label, text in (("ordered", b), ("shuffled", rng.permutation(np.frombuffer(b, dtype=np.uint8)).tobytes())):
            counter = Counter()
            for length in (2, 3):
                partial = length == 2
                locs = set()
                for second, third in product(RANGE, ("qok",) if partial else RANGE):
                    for first, starts in find(text, second, third, partial):
                        locs.update(map(int, starts))
                        if first == second == third == "qok":
                            counter["minimal"] += len(starts)
                        if length == 3:
                            pat = sequence(first, second, third)
                            size = len(sum(pat, ()))
                            for start in starts:
                                body = text[start : start + size]
                                assert list(direct(body, pat)) == [0]
                                examples.append(
                                    {
                                        "book": name,
                                        "sample": label,
                                        "start": int(start),
                                        "a": first,
                                        "b": second,
                                        "c": third,
                                        "letters": show(body),
                                    }
                                )
                records.append(
                    {"book": name, "sample": label, "length": length, "starts": len(locs), "qok": counter["minimal"]}
                )
                counter.clear()
    write(folder / "qor_source.tsv", records)
    if examples:
        write(folder / "qor_samples.tsv", examples)
    for label, length in product(("ordered", "shuffled"), (2, 3)):
        keep = [x for x in records if x["sample"] == label and x["length"] == length]
        print(label, length, len(keep), sum(x["starts"] for x in keep), sum(x["qok"] for x in keep))
    print(examples[:4])


if __name__ == "__main__":
    run(output(__doc__))
