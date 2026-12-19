"""
Assign any distinct shifts to the ordinary alphabet, discarding the physical slots.
"""

import ctypes
import random
import tempfile
import subprocess
import numpy as np
from common import write
from pathlib import Path
from common import output
from zero_words import CORE
from zero_words import options
from bodies_next import read_tsv
from itertools import permutations

ORDER = ("o", "k", "e", "y", "d", "t", "ch", "l", "sh", "a", "r", "aiin", "s", "m")
SEED = 171418


def make(build):
    dll = Path(build) / "free.so"
    subprocess.run(
        [
            "g++",
            "-std=c++17",
            "-O3",
            "-shared",
            "-Wall",
            "-Wextra",
            "-Werror",
            "-fPIC",
            str(Path(__file__).with_suffix(".cpp")),
            "-o",
            str(dll),
        ],
        check=True,
    )
    func = ctypes.CDLL(str(dll)).enumerate_shifts
    func.argtypes = [ctypes.c_int] * 3 + [ctypes.c_void_p] * 3
    func.restype = None
    return func


def menus(rows):
    return {text: tuple(moves for q, moves in options(text)) for text in sorted({r["raw"] for r in rows})}


def simplify(paths):
    # In a disjunction, a shorter prefix already covers each longer path.
    return tuple(sorted({p for p in paths if not any(len(q) < len(p) and p[: len(q)] == q for q in paths)}))


def prefix(menu, order):
    table = {w: i for i, w in enumerate(order)}
    groups = []
    for path in menu:
        partial = []
        for w in path:
            if w not in table:
                break
            partial.append(table[w])
        if not partial:
            return ()
        groups.append(tuple(partial))
    return simplify(groups)


def groups(forms, order):
    levels = [{} for _ in order]
    for w, menu in forms.items():
        previous = ()
        for i in range(len(order)):
            terms = prefix(menu, order[: i + 1])
            if terms and terms != previous:
                levels[i].setdefault(terms, w)
            previous = terms
    return levels


def solve(func, forms, order, normalize=True):
    levels = groups(forms, order)
    compiled = []
    for i, level in enumerate(levels):
        for clause in sorted(level, key=lambda c: (len(c), -sum(map(len, c)), c)):
            compiled.extend((i, len(clause)))
            for path in clause:
                assert all(0 <= j <= i for j in path) and path
                compiled.extend((len(path), *path))
    data = np.array(compiled, dtype=np.int32)
    counts = np.zeros(len(order), dtype=np.uint64)
    example = np.full((len(order), 17), -1, dtype=np.int32)
    func(sum(map(len, levels)), len(order), int(normalize), data.ctypes.data, counts.ctypes.data, example.ctypes.data)
    return list(map(int, counts)), example, list(map(len, levels))


def early(path, rule):
    total = 0
    for v in path:
        if v not in rule:
            return False
        total = (total + rule[v]) % 17
        if not total:
            return True
    return False


def accepts(menu, rule):
    return any(not early(path, rule) for path in menu)


def controls(func):
    rng = random.Random(SEED)
    for k in range(1, 5):
        names = ORDER[:k]
        forms = {}
        while len(forms) < 10:
            forms[len(forms)] = tuple(
                tuple(rng.choices(ORDER[: k + 1], k=rng.randrange(1, 12))) for _ in range(rng.randrange(1, 5))
            )
        counts, _, _ = solve(func, forms, names, False)
        brute = sum(all(accepts(t, dict(zip(names, v))) for t in forms.values()) for v in permutations(range(17), k))
        assert counts[-1] == brute
    for _ in range(15):
        names = ORDER[:6]
        rule = dict(zip(names, rng.sample(range(17), len(names))))
        forms = {}
        while len(forms) < 70:
            menu = tuple(tuple(rng.choices(names, k=16)) for _ in range(3))
            if accepts(menu, rule):
                forms[len(forms)] = menu
        counts, _, _ = solve(func, forms, names)
        assert counts[-1]
    assert not solve(func, {0: ((ORDER[0],) * 17,)}, ORDER[:1])[0][0]
    print("Four literal enumerations, 15 drawings from planted writers, impossible repeat checked", flush=True)


def report(func, forms, order, tag):
    values, samples, lengths = solve(func, forms, order)
    table = []
    for i, count in enumerate(values):
        rule = dict(zip(order[: i + 1], map(int, samples[i])))
        if count:
            assert len(set(rule.values())) == i + 1
            assert all(accepts(menu, rule) for menu in forms.values())
        summary = {
            "sample": tag,
            "step": i + 1,
            "unit": order[i],
            "new": lengths[i],
            "survive": count,
            "witness": " ".join(f"{u}{v}" for u, v in rule.items()) if count else "",
        }
        table.append(summary)
    print(tag, values, flush=True)
    return table


def run(folder):
    assert set(ORDER) == set(CORE)
    rows = [r for r in read_tsv(folder / "zero_intervals.tsv") if r["core"] == "1"]
    forms = menus(rows)
    with tempfile.TemporaryDirectory() as temp:
        f = make(temp)
        controls(f)
        rows = report(f, forms, ORDER, "core")
        write(folder / "zero_free.tsv", rows)
        exact, _, _ = solve(f, forms, ORDER, False)
        assert any(w.startswith("qoo") for w in forms)
        for i, count in enumerate(exact):
            assert count == 16 * rows[i]["survive"]
        print("literal", exact, flush=True)
        proof = []
        for k, r in enumerate(rows):
            if r["survive"]:
                continue
            fixed = {w: menu for w, menu in forms.items() if set(sum(menu, ())) <= set(ORDER[: k + 1])}
            proof += report(f, fixed, ORDER[: k + 1], "complete")
            break
        if proof:
            write(folder / "zero_closed.tsv", proof)


if __name__ == "__main__":
    run(output(__doc__))
