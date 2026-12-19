"""Check the possible moves through four routes and the short intervening words."""

import ctypes
import tempfile
import subprocess
import numpy as np
from common import steps
from common import write
from pathlib import Path
from common import output
from audit78 import details
from four_routes import read
from route_wheel import HOME
from route_wheel import NAMES
from route_wheel import build
from route_wheel import routes
from collections import Counter
from functools import lru_cache
from route_wheel import options
from anchor_spokes import PIECES
from bodies_next import read_tsv
from route_wheel import gap_slices

BLOCK = 14
ORDER = (1, 0, 2)


def choices():
    for tail in (False, True):
        for size in range(2, 7):
            marks = routes(size)
            entries = tuple(m + ("q",) for m in marks) if tail else marks
            yield ("x", size, tail), entries
    for gap in (0, 1, 2):
        for size in range(2, BLOCK + 1):
            entries = gap_slices(gap, size)
            if entries:
                yield ("g", gap, size), entries


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory(prefix="astra2-grid-") as work:
        source = Path(__file__).with_suffix(".cpp")
        so = Path(work) / "route.so"
        subprocess.run(
            ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", str(source), "-o", str(so)],
            check=True,
        )
        module = ctypes.CDLL(str(so))
    integer = ctypes.c_int
    array = ctypes.c_void_p
    module.steps_possible.argtypes = [array, array, integer, array, integer, array]
    module.steps_possible.restype = integer
    return module


@lru_cache(None)
def board():
    menus = dict(choices())
    index = {k: i for i, k in enumerate(menus)}
    symbols = {u for m in menus.values() for case in m for u in case}
    ok = {}
    for u in symbols:
        permitted = np.zeros((17, 17, 17), dtype=np.uint64)
        for h in HOME:
            for s in range(17):
                permitted[h - 1, s, list(options(u, s, h))] = 1
        ok[u] = permitted

    grid = np.zeros((len(index), BLOCK, 17, 17, 17), dtype=np.uint64)
    for i, menu in enumerate(menus.values()):
        assert len(menu) <= 64 and all(len(w) == len(menu[0]) <= BLOCK for w in menu)
        for j, marks in enumerate(menu):
            for r, u in enumerate(marks):
                grid[i, r] |= ok[u] << j
    mask = np.sum((grid != 0) * (1 << np.arange(17, dtype=np.uint32)), axis=-1, dtype=np.uint32)
    assert grid.flags.c_contiguous and mask.flags.c_contiguous
    return index, list(menus.values()), grid, mask


def program(key, gaps, level):
    order = sorted(range(len(key)), key=lambda i: (len(key[i][0]), not key[i][1], i))
    instructions = []
    for i in order:
        msg, tail = key[i]
        instructions.append((msg + tail, ("x", len(msg), bool(tail)), -1))
    for j in ORDER[:level]:
        k, word = gaps[j]
        instructions.append((word, ("g", j, len(word)), order.index(k)))
    return instructions


def confirm(instructions, h, digits, selected, verbose=False):
    first = board()
    index, menus, _, _ = first
    assert len(set(digits.values())) == len(digits)
    assert 1 <= h <= 17 and all(0 <= v <= 16 for v in digits.values())
    ends = []
    moves = []
    board68 = steps(h - 1, 0)[0]
    for j, (word, kind, ref) in enumerate(instructions):
        track = menus[index[kind]][selected[j]]
        if ref < 0:
            s = 53
        else:
            s = ends[ref]
        for c, u in zip(word, track, strict=True):
            previous = s
            for p in range((h + digits[c] - 1) % 17 + 1, 69, 17):
                target = board68[s - 1][p - 1] + 1
                if (1, target - 1) in PIECES[u] or (3, p - 1) in PIECES[u] or (4, p - 1) in PIECES[u]:
                    if verbose:
                        moves.append(dict(segment=j + 1, **details(s, c, p, h, u, target)))
                    s = target
                    break
            else:
                raise AssertionError((j, h, word, c, u, digits))
        if kind[0] == "g" or kind[-1]:
            assert s == 53
        ends.append(previous if kind[0] == "x" and kind[2] else s)
    return moves


def fit(key, gaps=(), level=0):
    index, menus, grid, masks = board()
    parts = program(key, gaps, level)
    assert 1 <= len(parts) <= 7
    plan = np.zeros((len(parts), BLOCK + 4), dtype=np.int32)
    for i, (word, kind, previous) in enumerate(parts):
        if kind not in index:
            return None
        j = index[kind]
        assert len(word) == len(menus[j][0])
        plan[i, :4] = len(word), j, previous, kind[1] if kind[0] == "x" else len(word)
        plan[i, 4 : 4 + len(word)] = [NAMES.index(c) for c in word]
    out = np.full(25, -1, dtype=np.int32)
    got = kernel().steps_possible(
        grid.ctypes.data, masks.ctypes.data, len(index), plan.ctypes.data, len(parts), out.ctypes.data
    )
    assert got >= 0
    if not got:
        return None
    h = int(out[0])
    key = {c: int(v) for c, v in zip(NAMES, out[1:18], strict=True) if v >= 0}
    picks = list(map(int, out[18 : 18 + len(parts)]))
    confirm(parts, h, key, picks)
    return h, key, picks


def examples():
    # Build words by following actual addresses with an alphabet of known shifts.
    q = (("q", 1, 53),)
    choices_ = ((1, 8, 1, 46), (3, 12, 1, 46), (3, 16, 4, 62), (3, 12, 4, 62))
    legs = [(("kee", a, b), ("dy", c, d)) for a, b, c, d in choices_]
    for h in HOME:
        words = [build(h, m + q) for m in legs]
        key = tuple((s[:-1], s[-1]) for s in words)
        gaps = []
        for j in range(3):
            sets = [gap_slices(j, n) for n in range(2, BLOCK) if gap_slices(j, n)]
            group = sets[h % len(sets)]
            seg = group[h % len(group)]
            path = tuple((u, r, i + 1) for u in seg for r, i in [min(PIECES[u])])
            data = build(h, legs[j] + path)
            gaps.append((j, data[2:]))
        yield key, tuple(gaps)


def proofs(directory):
    for key, gaps in examples():
        assert fit(key, gaps, 3)
        assert fit(key, gaps, 2)
    for row in read_tsv(directory / "route_wheel.tsv"):
        key = tuple(tuple(s.split("+")) for s in row["returns"].split())
        gaps = tuple((int(v[0]) - 1, v[2:]) for v in row["gaps"].split())
        for j, tag in enumerate(("local", "with38", "with35", "with42")):
            assert bool(fit(key, gaps, j)) == bool(int(row[tag]))
    print("17 positive physical trails and 168 checks against the separate three-route solver passed.", flush=True)


def explain(key, gaps, answer, level):
    if answer is None:
        return "", "", ""
    h, digits, indices = answer
    menus = board()[1]
    units = board()[0]
    items = program(key, gaps, level)
    chosen = ["|".join(menus[units[case]][choice]) for (w, case, parent), choice in zip(items, indices, strict=True)]
    return h, " ".join(c + str(digits[c]) for c in sorted(digits)), " ".join(chosen)


def run(directory, controls=None):
    proofs(controls or directory)
    books = [r for i in range(5) for r in read_tsv(directory / f"four_batch_{i}.tsv")]
    assert len(books) == len({r["book"] for r in books}) == 43
    summary = []
    survivors = []
    for rec in books:
        name = rec["book"]
        counter = Counter()
        for index_, ((key, gaps), number, trial) in enumerate(read(directory / "four", name)):
            counter["cases"] += 1
            counter["matches"] += number
            last = None
            level = -1
            for j, name_ in enumerate(("bodies", "with38", "with35", "with42")):
                answer = fit(key, gaps, j)
                if answer is None:
                    break
                last = answer
                level = j
                counter[name_] += 1
                counter[name_ + "_matches"] += number
            if level >= 2:
                h, key_, marks = explain(key, gaps, last, level)
                survivors.append(
                    {
                        "book": name,
                        "case": index_ + 1,
                        "count": number,
                        "level": level,
                        "home": h,
                        "key": key_,
                        "segments": marks,
                        "arms": " ".join(u + "+" + v for u, v in key),
                        "gaps": " ".join(str(k) + "+" + g for k, g in gaps),
                        "starts": " ".join(str(p) for p, n, k in trial),
                    }
                )
        assert all(counter[col] == int(rec[col]) for col in ("cases", "matches"))
        added = {k: counter[k] for tag in ("bodies", "with38", "with35", "with42") for k in (tag, tag + "_matches")}
        summary.append(dict(**rec, **added))
        if counter["cases"]:
            print(name, rec["matches"], rec["cases"], *added.values(), flush=True)
    write(directory / "four_grid.tsv", summary)
    if survivors:
        write(directory / "four_last.tsv", survivors)
    for k in summary[0]:
        if k != "book":
            print(k, sum(int(v[k]) for v in summary), sum(int(v[k]) > 0 for v in summary))


if __name__ == "__main__":
    run(output(__doc__))
