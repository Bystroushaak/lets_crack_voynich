"""
Minimum forward strokes of f66r.54, between clock positions of the q contact.
"""

import ctypes
import random
import tempfile
import subprocess
import numpy as np
from common import WHEEL
from common import folio
from common import steps
from common import write
from pathlib import Path
from common import output
from route_wheel import Q
from column66 import column
from bodies_next import show
from route_wheel import HOME
from itertools import product
from itertools import pairwise
from functools import lru_cache
from patterns import references
from route_wheel import options
from anchor_spokes import PIECES
from anchor_spokes import splits

A = "qokeeody"
B = "qokeody"
C = "qokar"
D = "sheky"
E = "okedy"
F = "kodary"
LINE = (A, B, B, C, D, A, E, F)
LENGTHS = (3, 3, 3, 1, 1, 3, 3, 4)
WORD = "".join(LINE)


@lru_cache(None)
def ways(word):
    all_cuts = list(splits(word))
    n = min(map(len, all_cuts))
    return tuple(c for c in all_cuts if len(c) == n)


def validate(folder=None):
    rows = []
    for panel in ("remotefox", "zl", "it", "paper"):
        data = folio("f66r", panel)["f66r.54"]
        assert tuple(t.written for t in data) == LINE
        assert all(not t.uncertain and len(t.variants) == 1 for t in data)
    assert [(mark, lbl) for locus, lbl, mark, i in column() if locus == "f66r.54"] == [("y", "qor")]
    assert [i + 1 for i, c in enumerate(WHEEL.row) if c == "y"] == [15, 32, 49, 66]
    for x, y in pairwise(LINE):
        assert not any(x.endswith(w[:i]) and y.startswith(w[i:]) for w in PIECES for i in range(1, len(w)))
    assert tuple(len(ways(x)[0]) for x in LINE) == LENGTHS and sum(LENGTHS) == 21
    assert {t[0] for t in ways(A)} == {"qo"}
    assert {t[0] for t in ways(B)} == {"qo", "qok"}
    assert all(t[1].startswith("kee") for t in ways(A))
    assert {t[1] for t in ways(B) if t[0] == "qo"} == {"ke"}
    assert ways(C) == ((C,),) and ways(D) == ((D,),)
    assert PIECES[D] == {(4, 54)}
    for w in dict.fromkeys(LINE):
        for v in ways(w):
            rows.append(
                {
                    "word": w,
                    "length": len(v),
                    "cuts": "|".join(v),
                    "contacts": " ".join(",".join(f"{r}.{j+1}" for r, j in sorted(PIECES[m])) for m in v),
                }
            )
    if folder is not None:
        write(folder / "short54_ways.tsv", rows)


def names(values):
    counts = {}
    return "".join(chr(97 + counts.setdefault(c, len(counts))) for c in values)


@lru_cache(None)
def arms(h, word):
    out = []
    for marks in ways(word):
        _u, v, w = marks
        for x in options(v, Q, h):
            for y in options(w, (Q + x) % 17, h):
                out.append(((x, y, (-x - y) % 17), marks))
    return tuple(out)


def cores(h):
    """
    Source positions 1 through 13 of the minimum path, counting from zero.
    """
    j = (55 - h) % 17
    for (a, wa), (b, wb), (c, wc), (d, wd) in product(arms(h, A), arms(h, B), arms(h, B), arms(h, A)):
        yield a + b + c + (j, (-j) % 17) + d[:2], wa + wb + wc + (C, D) + wd


SEED = 660054
COUNTERS = ("six", "six_arrow", "six_under", "eight", "arrow", "under")
TAILS = tuple(v + w for v, w in product(ways(E), ways(F)))


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory(prefix="astra2-min54-") as work:
        source = Path(__file__).with_suffix(".cpp")
        so = Path(work) / "short54.so"
        subprocess.run(
            ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", str(source), "-o", str(so)],
            check=True,
        )
        module = ctypes.CDLL(str(so))
    integer = ctypes.c_int
    array = ctypes.c_void_p
    module.prepare.argtypes = [array, integer]
    module.match_minimum.argtypes = [array, array, integer, array, array, integer, array]
    module.prepare.restype = module.match_minimum.restype = integer
    return module


@lru_cache(None)
def board():
    raw = bytearray()
    kinds = bytearray()
    labels = {}
    for h in HOME:
        for v, m in cores(h):
            raw.extend(v)
            raw.append(h)
            kinds.append(labels.setdefault(m, len(labels)))
    paths = np.frombuffer(raw, dtype=np.uint8).reshape((-1, 14))
    index = np.frombuffer(kinds, dtype=np.uint8)
    assert len(index) == len(paths) == 910927 and len(labels) == 144
    tail = np.zeros((7, 17, 17, 17), dtype=np.uint32)
    assert len(TAILS) == 4 and all(len(w) == 7 for w in TAILS)
    for i, words in enumerate(TAILS):
        for j, u in enumerate(words):
            for h in HOME:
                for s in range(17):
                    tail[j, h - 1, s, list(options(u, s, h))] |= 1 << i
    assert paths.flags.c_contiguous and tail.flags.c_contiguous
    assert kernel().prepare(paths.ctypes.data, len(paths)) == 114543
    return paths, index, tuple(labels), tail


def match(text, capacity=0):
    paths, _index, _labels, tail = board()
    seq = np.frombuffer(text, dtype=np.uint8)
    assert seq.ndim == 1 and seq.flags.c_contiguous
    totals = np.zeros(12, dtype=np.uint64)
    out = np.empty((capacity, 11), dtype=np.int32)
    n = kernel().match_minimum(
        paths.ctypes.data, seq.ctypes.data, len(seq), tail.ctypes.data, totals.ctypes.data, capacity, out.ctypes.data
    )
    assert n >= 0 and int(totals[9]) == n
    if n > capacity and capacity:
        assert n < 5_000_000, n
        return match(text, n)
    return dict(zip(COUNTERS + tuple("paths_" + s for s in COUNTERS), map(int, totals), strict=True)), out[:n].copy()


def record(path, text):
    paths, kinds, labels, _ = board()
    at, entry, bits, mask, *tail = map(int, path)
    *head, h = map(int, paths[entry])
    source = show(text[at : at + 21])
    assert len(source) == 21
    deltas = tuple(head + tail)
    choices = labels[kinds[entry]]
    return at, source, h, deltas, choices, bits, mask


def check(path, text):
    at, src, h, seq, head, bits, mask = record(path, text)
    assert names(seq) == names(src[1:])
    if src[0] in src[1:]:
        assert mask == 1 << seq[src[1:].index(src[0])]
    else:
        assert mask == ((1 << 17) - 1) ^ sum(1 << d for d in set(seq))
    assert tuple(head[k] for k in (0, 3, 6, 9, 10, 11)) in tuple(
        (a[0], b[0], c[0], C, D, d[0]) for a, b, c, d in product(ways(A), ways(B), ways(B), ways(A))
    )
    for i, tail in enumerate(TAILS):
        s = Q
        for d, u in zip(seq, head[1:] + tail, strict=True):
            if d not in options(u, s, h):
                assert not bits & (1 << i)
                break
            s = (s + d) % 17
        else:
            assert bits & (1 << i)
    return at


def plant(rng, h, before):
    seq = list(range(17))
    rng.shuffle(seq)
    labels = bytes(seq)
    outer = before
    board68 = steps(h - 1, 0)[0]
    letters = []
    marks = []
    for word in LINE:
        for u in rng.choice(ways(word)):
            ring, j = rng.choice(sorted(PIECES[u]))
            p = j if ring != 1 else (j - outer + h) % 68
            outer = 1 + board68[outer - 1][p]
            if ring == 1:
                assert outer == j + 1
            marks.append(u)
            letters.append(labels[(p + 1 - h) % 17])
    return bytes(letters), tuple(marks), labels


def controls():
    rng = random.Random(SEED)
    for h in HOME:
        before = rng.choice((15, 32, 49, 66))
        text, cuts, labels = plant(rng, h, before)
        scores, found = match(text, 1000)
        assert scores["arrow"] == scores["eight"] == 1
        exact = tuple(labels.index(j) for j in text[1:])
        assert any(
            z == h and v == exact and marks == cuts[:14] and bit & (1 << TAILS.index(cuts[14:])) and mask & (1 << 4)
            for _, _, z, v, marks, bit, mask in (record(r, text) for r in found)
        )
        for row in found:
            check(row, text)
        scores, _ = match(text[:14])
        assert scores["six_arrow"] == 1 and scores["eight"] == 0
        text, cuts, labels = plant(rng, h, (53 + h - 15 - 1) % 68 + 1)
        assert match(text)[0]["under"] == 1
    assert not any(match(bytes(37))[0].values())
    print("All 34 y controls and a broken stream checked", flush=True)


def run(folder):
    validate(folder)
    controls()
    results = []
    rng = np.random.default_rng(SEED + 1)
    for book, data in references():
        mixed = rng.permutation(np.frombuffer(data, dtype=np.uint8)).tobytes()
        for source, b in (("ordered", data), ("shuffled", mixed)):
            totals, _ = match(b)
            results.append(dict(book=book, sample=source, n=len(b), **totals))
        print(book, results[-2]["six"], results[-2]["eight"], results[-2]["paths_eight"], flush=True)
    write(folder / "short54_screen.tsv", results)
    for sample in ("ordered", "shuffled"):
        subtotal = [r for r in results if r["sample"] == sample]
        print(sample, {k: sum(r[k] for r in subtotal) for k in ["n", *totals]}, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
