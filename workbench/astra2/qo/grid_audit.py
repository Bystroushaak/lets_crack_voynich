"""Check every surviving four-route signature by independent domain propagation."""

import ctypes
import argparse
import tempfile
import subprocess
import numpy as np
from common import WHEEL
from common import steps
from common import write
from pathlib import Path
from four_routes import read
from itertools import pairwise
from collections import Counter
from functools import lru_cache
from bodies_next import read_tsv
from itertools import combinations

NAMES = "abcdefghilmnorstu"
TARGETS = (("cheyqokeeyq",), ("cheyq",), ("okeedyqokeyq", "okeodyqokeyq"))
ORDER = (1, 0, 2)


def grid():
    inventory = {}
    for p in range(68):
        spoke = WHEEL.on_spoke(p)
        for r in (1, 3, 4):
            part = spoke[r]
            if part is None:
                continue
            prefix = ""
            for sign in part.signs[part.under :]:
                prefix += sign
                inventory.setdefault(prefix, set()).add((r, p))
    assert {u for u in inventory if "q" in u} == {"q", "qo", "qok", "qokar"}
    assert inventory["q"] == {(1, 52)}
    assert all(not any(s in u for s in ("yq", "yo", "yc")) for u in inventory)
    return inventory


def segments(text, amount, inventory):
    for cuts in combinations(range(1, len(text)), amount - 1):
        edges = (0,) + cuts + (len(text),)
        word = tuple(text[a:b] for a, b in pairwise(edges))
        if all(u in inventory for u in word):
            yield word


def groups(inventory):
    # A final q always means the complete first stroke regardless of its output length.
    for n in range(2, 7):
        residuals = [w[1:] for w in segments("qokeedy", n + 1, inventory)]
        assert residuals
        yield (-1, n, False), residuals
        yield (-1, n, True), [w + ("q",) for w in residuals]
    for j, choices in enumerate(TARGETS):
        for n in range(2, 15):
            marks = [w for text in choices for w in segments(text, n, inventory)]
            if marks:
                yield (j, n, True), marks


@lru_cache(None)
def tables():
    inventory = grid()
    choices = dict(groups(inventory))
    marks = {u for rows in choices.values() for row in rows for u in row}
    permissions = {u: np.zeros((17, 17, 17), dtype=np.uint64) for u in marks}
    vis = [[set() for _ in range(68)] for _ in range(2)]
    for u in marks:
        for r, p in inventory[u]:
            vis[int(r != 1)][p].add(u)
    for h in range(17):
        turn = steps(h, 0)[0]
        for s in range(17):
            for p in range(68):
                d = (p - h) % 17
                end = turn[s][p]
                assert end % 17 == (s + d) % 17
                for other in (17, 34, 51):
                    assert turn[s + other][(p - other) % 68] == end
                for u in vis[0][end] | vis[1][p]:
                    permissions[u][h, s, d] = 1

    count = sum(len(rows[0]) for rows in choices.values())
    paths = np.zeros((17, count, 17, 17), dtype=np.uint64)
    offsets = {}
    at = 0
    for kind, rows in choices.items():
        assert 1 <= len(rows) <= 64
        offsets[kind] = at
        for bit, row in enumerate(rows):
            assert len(row) == len(rows[0])
            for i, u in enumerate(row):
                paths[:, at + i] |= permissions[u] << bit
        at += len(rows[0])
    possible = np.sum((paths != 0) * (1 << np.arange(17, dtype=np.uint32)), axis=-1, dtype=np.uint32)
    assert at == count and paths.flags.c_contiguous and possible.flags.c_contiguous
    return offsets, count, paths, possible


@lru_cache(None)
def binary():
    with tempfile.TemporaryDirectory(prefix="astra2-check-") as temp:
        dest = Path(temp) / "check.so"
        opts = ["-std=c++17", "-Wall", "-Wextra", "-Werror", "-fPIC", "-O3", "-shared"]
        subprocess.run(["g++", *opts, str(Path(__file__).with_suffix(".cpp")), "-o", str(dest)], check=True)
        lib = ctypes.CDLL(str(dest))
    n = ctypes.c_int
    a = ctypes.c_void_p
    lib.check_graph.argtypes = [n, a, n, a, a, n, a]
    lib.check_graph.restype = n
    return lib


def audit(arms, gaps, count, exact=True, selection=None):
    offsets, slots, paths, possible = tables()
    legs = [((-1, len(w), bool(c)), w + c, None) for w, c in arms]
    for j in (ORDER[:count] if selection is None else selection):
        arm, source = gaps[j]
        legs.append(((j, len(source), True), source, arm))
    post = []
    edges = []
    node = 0
    for label, (kind, src, index) in enumerate(legs):
        if kind not in offsets:
            return 0
        start = 0 if index is None else post[index]
        for i, c in enumerate(src):
            if kind[2] and i == len(src) - 1:
                end = 0
            else:
                node += 1
                end = node
            edges.append((start, NAMES.index(c), end, offsets[kind] + i, label))
            if index is None and i + 1 == kind[1]:
                post.append(end)
            start = end
    assert len(post) == len(arms)
    buf = np.array(edges, dtype=np.int32, order="C")
    visits = ctypes.c_uint64()
    h = binary().check_graph(
        len(edges), buf.ctypes.data, slots, paths.ctypes.data, possible.ctypes.data, int(exact), ctypes.byref(visits)
    )
    assert 0 <= h <= 17
    return h


def checks(folder):
    from route_grid import examples

    for key, gaps in examples():
        assert audit(key, gaps, 3) and audit(key, gaps, 3, exact=False)
    for row in read_tsv(folder / "route_wheel.tsv"):
        key = tuple(tuple(s.split("+")) for s in row["returns"].split())
        gaps = tuple((int(v[0]) - 1, v[2:]) for v in row["gaps"].split())
        for j, tag in enumerate(("local", "with38", "with35", "with42")):
            assert bool(audit(key, gaps, j)) == bool(int(row[tag]))
    print("Physical controls checked, 17 planted trails and 168 three-route comparisons", flush=True)


def last(folder):
    n = 0
    for row in read_tsv(folder / "four_last.tsv"):
        key = tuple(tuple(s.split("+")) for s in row["arms"].split())
        gaps = tuple((int(v[0]), v[2:]) for v in row["gaps"].split())
        assert audit(key, gaps, 2)
        assert bool(audit(key, gaps, 3)) == (int(row["level"]) == 3)
        n += bool(audit(key, gaps, 3, exact=False))
    print("Final cases checked, surviving when allowing inconsistent cuts", n, flush=True)


@lru_cache(120000)
def compare(arms, gaps, n):
    from route_grid import fit

    result = audit(arms, gaps, n)
    original = fit(arms, gaps, n)
    assert bool(result) == bool(original), (arms, gaps, n, result, original)
    return bool(result)


def run(directory):
    stages = ("bodies", "with38", "with35", "with42")
    totals = []
    for row in read_tsv(directory / "four_grid.tsv"):
        book = row["book"]
        counts = Counter()
        for (arms, gaps), number, _ in read(directory / "four", book):
            counts["cases"] += 1
            counts["matches"] += number
            for n, label in enumerate(stages):
                if not compare(arms, gaps if n else (), n):
                    break
                counts[label] += 1
                counts[label + "_matches"] += number
        assert all(counts[k] == int(row[k]) for k in row if k not in ("book", "tables", "n"))
        totals.append(
            dict(book=book, compared=counts["cases"], placements=counts["matches"], **{k: counts[k] for k in stages})
        )
        if counts:
            print(book, counts["cases"], *(counts[k] for k in stages), flush=True)
    write(directory / "grid_audit.tsv", totals)
    for k in totals[0]:
        if k != "book":
            print(k, sum(r[k] for r in totals))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--controls", type=Path)
    parser.add_argument("--short", action="store_true")
    args = parser.parse_args()
    checks(args.controls or args.out)
    last(args.out)
    if not args.short:
        run(args.out)
