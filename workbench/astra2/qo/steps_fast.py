"""Finite domains for f78r. Verify every positive path on the full VM2 transition table."""

import ctypes
import tempfile
import subprocess
import numpy as np
from common import steps
from pathlib import Path
from anchor_spokes import tree
from functools import lru_cache
from return_reader import NAMES
from anchor_spokes import PIECES
from anchor_spokes import family

ROOTS = {"K": 0, "Q": 1}
TARGETS = (17, 52)
KINDS = ("k", "ke", "ked", "q", "qo", "a", "l", "al", "o", "t", "ot", "te", "ote", "e", "d", "y", "dy", "dal", "ch")
FAMILIES = tuple(sorted({family(k) for k in KINDS}))


@lru_cache(None)
def board():
    menu = np.zeros((len(KINDS), 136), dtype=np.uint8)
    for i, word in enumerate(KINDS):
        for ring, j in PIECES[word]:
            dest = ROOTS.get(family(word))
            if dest is not None and (ring != 1 or j != TARGETS[dest]):
                continue
            menu[i, j + (68 if ring != 1 else 0)] = 1
    assert np.all(menu.any(axis=1))
    return menu


@lru_cache(None)
def library():
    with tempfile.TemporaryDirectory(prefix="astra2-k-") as directory:
        source = Path(__file__).with_name("steps17.cpp")
        so = Path(directory) / "steps17.so"
        subprocess.run(
            ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-fPIC", "-shared", str(source), "-o", str(so)], check=True
        )
        handle = ctypes.CDLL(str(so))
    integer = ctypes.c_int
    array = ctypes.c_void_p
    handle.feasible.argtypes = [integer, integer, integer, array, array, integer, integer, integer, array, array]
    handle.feasible.restype = integer
    return handle


def program(paths):
    assert tree(paths)
    states = 2
    seen = {}
    edges = []
    for start, msg, labels in paths:
        s = ROOTS[start]
        for c, u in zip(msg, labels):
            if (s, u) in seen:
                s = seen[s, u]
                continue
            f = family(u)
            end = ROOTS.get(f, states)
            if end == states:
                states += 1
            seen[s, u] = end
            edges.append((s, end, NAMES.index(c), KINDS.index(u), FAMILIES.index(f)))
            s = end
    return states, np.array(edges, dtype=np.int32, order="C"), seen


def verify(home, paths, result, seen, forced):
    state = list(map(int, result[17:]))
    assert tuple(state[:2]) == TARGETS
    letters = {c: int(result[NAMES.index(c)]) for _, msg, _ in paths for c in msg}
    assert len(letters) == len(set(letters.values())) and all(0 <= v < 17 for v in letters.values())
    forward = {}
    reverse = {}
    for start, msg, labels in paths:
        node = ROOTS[start]
        for c, u in zip(msg, labels):
            before = state[node]
            node = seen[node, u]
            after = state[node]
            p = (after - before + home - 1) % 68
            assert p % 17 == letters[c] and steps(home - 1, 0)[0][before][p] == after
            assert (1, after) in PIECES[u] or (3, p) in PIECES[u] or (4, p) in PIECES[u]
            f = family(u)
            if f in ROOTS:
                assert after == TARGETS[ROOTS[f]] and (1, after) in PIECES[u]
            elif forced:
                assert after % 17 not in (0, 1)
            assert forward.setdefault((before, c), (u, after)) == (u, after)
            assert reverse.setdefault((before, f), c) == c


def find(paths, forced, fixed=False, residue=-1, details=None):
    nodes, edges, seen = program(paths)
    result = np.zeros(nodes + 17, dtype=np.int32)
    count = np.zeros(3, dtype=np.uint64)
    menu = board()
    h = library().feasible(
        len(edges),
        nodes,
        len(KINDS),
        edges.ctypes.data,
        menu.ctypes.data,
        forced,
        fixed,
        residue,
        result.ctypes.data,
        count.ctypes.data,
    )
    assert h >= 0
    if h:
        verify(h, paths, result, seen, forced)
        if fixed:
            assert all(i == v or v == -1 for i, v in enumerate(result[:17]))
    if details is not None:
        details.update(
            home=h,
            visits=int(count[0]),
            plain=int(count[1]),
            turns=int(count[2]),
            input=" ".join(str(int(v) + 1) for v in result[:17]) if h else "",
            trace=" ".join(str(int(v) + 1) for v in result[17:]) if h else "",
        )
    return h
