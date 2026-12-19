"""
Intersect complete line paths with paragraph locations and common letter displacements.
"""

import ctypes
import tempfile
import subprocess
import numpy as np
from common import write
from pathlib import Path
from common import output
from scot_line import BOOK
from scot_line import LINE
from exit_states import ANY
from scot_line import INDEX
from bodies_next import show
from four_routes import SEED
from exit_states import FLAGS
from exit_states import JOINS
from four_routes import plant
from itertools import groupby
from exit_states import verify
from itertools import pairwise
from line_screen import ORDERS
from route_wheel import routes
from collections import Counter
from functools import lru_cache
from line_screen import options
from patterns import references
from anchor_spokes import PIECES
from bodies_next import read_tsv
from cross_spaces import revised
from four_routes import examples
from line_screen import physical
from four_routes import collected
from four_routes import signature
from four_routes import constraints
from route_wheel import walk_letters


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory(prefix="astra2-line-anchor-") as work:
        source = Path(__file__).with_suffix(".cpp")
        so = Path(work) / "anchor.so"
        subprocess.run(
            ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", str(source), "-o", str(so)],
            check=True,
        )
        module = ctypes.CDLL(str(so))
    integer = ctypes.c_int
    array = ctypes.c_void_p
    module.anchored.argtypes = [array, integer, array, array, array, integer, array, array, array, integer]
    module.anchored.restype = integer
    return module


def locate(text, limits, p, v, order, capacity=60000):
    low, high, flags = limits
    assert tuple(flags) == FLAGS and order in ORDERS
    lo, hi = (np.array(q, dtype=np.int32) for q in (low, high))
    assert len(lo) == len(hi) == 17 and np.all(lo >= 0) and np.all(lo <= hi)
    menu = np.array(ANY, dtype=np.int32)
    raw = np.frombuffer(text, dtype=np.uint8)
    literal = "".join(v)
    assert show(text[p + 1 : p + 1 + len(literal)]) == literal
    assert all(3 <= len(x) <= 7 for x in v)
    assert all(v[i] == v[j] for i, j in enumerate(order))
    seed = np.array([p + 1, *(len(w) - 1 for w in v), *order[1:]], dtype=np.int32)
    out = np.empty((capacity, 17, 3), dtype=np.int32)
    groups = np.zeros(capacity, dtype=np.uint64)
    found = kernel().anchored(
        raw.ctypes.data,
        len(text),
        lo.ctypes.data,
        hi.ctypes.data,
        menu.ctypes.data,
        len(menu),
        seed.ctypes.data,
        out.ctypes.data,
        groups.ctypes.data,
        capacity,
    )
    assert 0 <= found < capacity, found
    counts = Counter()
    for row, n in zip(out[:found], groups[:found], strict=True):
        path = tuple(map(tuple, row.tolist()))
        verify(text, path, limits, ANY, False, 4, 3)
        assert tuple(k for s, j, k in path[5:8]) == order and path[5][0] == p + 1
        key = signature(text, path)
        assert key not in counts
        counts[key] = int(n)
    return counts


def test_positions():
    rng = np.random.default_rng(SEED)
    gaps = [int(i not in JOINS) for i in range(16)] + [0]
    toy = (gaps, gaps, FLAGS)
    tests = 0
    for case in examples():
        data, path = plant(rng, case, toy, 0, (2,) * 4)
        v = tuple(show(data[i : i + n + 1]) for i, n, k in path[5:8])
        p = path[5][0] - 1
        result = locate(data, toy, p, v, case[1], 50)
        names = {}
        for i in [5, 6, 7, 2, 3, 4, *range(8, 17), 1, 0]:
            names.setdefault(path[i][2], len(names))
        canonical = tuple((a, b, names[k]) for a, b, k in path)
        assert result == {signature(data, canonical): 1}
        assert result == {k: n for k, (n, q) in collected(data, toy).items()}
        corrupt = bytearray(data)
        corrupt[path[8][0]] = 16
        assert not locate(bytes(corrupt), toy, p, v, case[1], 50)
        tests += 1
    print(tests, "anchored matches and corruptions verified", flush=True)


def complete(arms, h, digits, locked=()):
    # An absent q trigger means that this route never has to reach q next.
    order = sorted(range(len(arms)), key=lambda i: (len(arms[i][0]), not arms[i][1], i))

    def visit(i, key):
        if i == len(arms):
            return key
        k = order[i]
        word, q = arms[k]
        ways = (locked[k],) if k < len(locked) else routes(len(word))
        for marks in ways:
            for extended in walk_letters(h, word + q, marks + ("q",) * len(q), key):
                result = visit(i + 1, extended)
                if result is not None:
                    return result
        return None

    return visit(0, digits)


def strict(row, order):
    parts = row["cuts"].split("|")
    indices = [i for i, w in enumerate(parts) if w[0] == "q"][:4]
    labels = {}
    copies = {}
    for i, k in enumerate(order):
        a, b = indices[i : i + 2]
        cuts = tuple(parts[a:b])
        assert "".join(cuts) == LINE[2]
        if labels.setdefault(k, cuts) != cuts:
            return None
        if copies.setdefault(k, parts[b]) != parts[b]:
            return None
    return tuple(labels[k][1:] for k in range(len(labels)))


def digest(record):
    return record["book"], int(record["at"]), tuple(record["returns"].split())


def screen(name, data, group, version, limits, jobs):
    narrow, broad = jobs
    for (book, p, v), cases in groupby(sorted(group, key=digest), digest):
        assert book == name
        cases = list(cases)
        active = broad if version == "spaces" else narrow
        owners = active.get(v, set())
        if not owners:
            continue
        for order in sorted({k for a, k in owners}):
            available = {a for a, k in owners if k == order}
            counts = locate(data, limits, p, v, order)
            tables = Counter()
            for (a, g), n in counts.items():
                if physical(a):
                    assert a in available
                    tables[a] += n
            data_row = {
                "version": version,
                "book": name,
                "at": p,
                "returns": " ".join(v),
                "order": "".join("ABCD"[k] for k in order),
                "paths": len(cases),
                "owners": len(available),
                "locations": sum(counts.values()),
                "tables": len(tables),
                "placed": sum(tables.values()),
            }
            any_fit = locked_fit = repeat_fit = repeat_q = 0
            proofs = set()
            for row in cases:
                h = int(row["home"])
                digits = {s[0]: int(s[1:]) for s in row["key"].split()}
                cuts = strict(row, order)
                repeat_q += int(cuts is not None)
                possible = {a for a in available if complete(a, h, digits) is not None}
                any_fit += int(bool(possible))
                placed = possible.intersection(tables)
                locked_fit += int(bool(placed))
                if cuts is None:
                    continue
                final = {a for a in placed if complete(a, h, digits, cuts) is not None}
                repeat_fit += int(bool(final))
                for a in final:
                    proofs.add((a, h, row["key"], row["cuts"]))
            data_row.update(cuts=repeat_q, shared_any=any_fit, shared_here=locked_fit, shared_cuts=repeat_fit)
            print(name, p, v, data_row, flush=True)
            yield data_row, proofs


def run(folder):
    for a, b in pairwise(LINE):
        assert not any(a.endswith(v[:i]) and b.startswith(v[i:]) for v in PIECES for i in range(1, len(v)))
    test_positions()
    limits = {"standard": constraints(), "spaces": revised(folder, False)}
    rows = read_tsv(folder / "line_survivors.tsv")
    wanted = {r["book"] for r in rows}
    jobs = options(folder)
    answers = []
    witness = []
    for name, data in references():
        if name not in wanted:
            continue
        if name == BOOK:
            local = locate(data, limits["standard"], INDEX, ("cue", "damh", "abe"), (0, 1, 2))
            assert local and any(physical(a) for a, g in local)
            print("Original reference anchor", sum(local.values()), "placements", flush=True)
        group = [r for r in rows if r["book"] == name]
        for version, limit in limits.items():
            for row, proofs in screen(name, data, group, version, limit, jobs[name]):
                answers.append(row)
                for a, h, key, cuts in sorted(proofs):
                    witness.append(
                        {
                            "version": version,
                            "book": name,
                            "at": row["at"],
                            "returns": row["returns"],
                            "order": row["order"],
                            "home": h,
                            "key": key,
                            "cuts": cuts,
                            "arms": " ".join(x + "+" + q for x, q in a),
                        }
                    )
    write(folder / "line_anchor.tsv", answers)
    if witness:
        write(folder / "line_proof.tsv", witness)
    for version in limits:
        subset = [r for r in answers if r["version"] == version]
        print(version, len(subset), "rows", len(witness), "proofs")
        for k in ("paths", "locations", "tables", "placed", "cuts", "shared_any", "shared_here", "shared_cuts"):
            print(k, sum(r[k] for r in subset), sum(bool(r[k]) for r in subset))


if __name__ == "__main__":
    run(output(__doc__))
