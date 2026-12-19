"""
Refit a single cut table at up to four split residues after each matched shuffle.
The earliest screen and its unique ordinary assignment are unchanged by every shuffle.
"""

import ctypes
import random
import argparse
import tempfile
import subprocess
import numpy as np
from common import write
from pathlib import Path
from gate_172 import load
from gate_copy import SEED
from gate_copy import arms
from gate_cuts import card
from gate_deal import deal
from gate_deal import pool
from gate_few import slots
from gate_copy import paper
from gate_cuts import deals
from gate_leave import OMIT
from itertools import chain
from gate_deal import counts
from gate_leave import panel
from gate_deal import permute
from gate_leave import lifted
from itertools import product
from read_gate import SPECIAL
from gate_cuts import identity
from gate_leave import details
from gate_min import condensed
from collections import Counter
from functools import lru_cache
from gate_cuts import formulate
from bodies_next import read_tsv
from itertools import combinations
from collections import defaultdict


def binary(root):
    lib = Path(root) / "refit.so"
    source = Path(__file__).with_suffix(".cpp")
    subprocess.run(
        [
            "g++",
            "-std=c++17",
            "-Wall",
            "-Wextra",
            "-Werror",
            "-O3",
            "-march=native",
            "-shared",
            "-fPIC",
            str(source),
            "-o",
            str(lib),
        ],
        check=True,
    )
    func = ctypes.CDLL(str(lib)).gate_refit
    i = ctypes.c_int

    def ptr(t):
        return np.ctypeslib.ndpointer(dtype=t, flags="C_CONTIGUOUS")

    func.argtypes = [i, i, ptr(np.int32), ptr(np.int8), i, ptr(np.uint8), ptr(np.uint8)]
    func.restype = i
    return func


def offsets(lengths):
    return np.cumsum([0, *lengths], dtype=np.int32)


def query(func, idx, rows, maps):
    out = np.empty(68, dtype=np.uint8)
    assert rows.ndim == 2 and rows.shape[1] == 4 and maps.ndim == 2 and maps.shape[1] == 68
    which = func(len(idx) - 1, len(rows), idx, rows, len(maps), maps, out)
    assert -1 <= which < len(maps)
    if which < 0:
        return -1, ()
    groups = defaultdict(set)
    for k, v in zip(maps[which], out, strict=True):
        groups[k].add(v)
    assert all(len(s) == 1 for s in groups.values()) and max(out) < 4
    return which, tuple(map(int, out))


def controls(f):
    rng = random.Random(SEED + 927)
    positive = negative = 0
    for n in (1, 2, 3, 4, 5):
        for i in range(120):
            values = tuple(rng.randrange(4) for _ in range(n))
            index = tuple(range(n)) + tuple(rng.randrange(n) for _ in range(68 - n))
            key = tuple(values[k] for k in index)
            routes = []
            for _ in range(7):
                x = rng.randrange(68)
                path = []
                for _ in range(rng.randint(1, 6)):
                    row = [rng.randrange(-45, 68) for _ in range(4)]
                    if i % 3 == 0:
                        target = rng.randrange(68)
                        row[key[x]] = target
                        x = target
                    path.append(tuple(row))
                routes.append(tuple(path))
            if i % 7 == 1 and i % 3 != 0:
                routes.append(((-1, -1, -1, -1),))
            trial = [tuple(index[j] for j in range(68)), tuple(j % 2 for j in range(68)), (0,) * 68]
            rng.shuffle(trial)
            if i % 3 == 0:
                assert all(arms(p, key) for p in routes)
            first = -1
            for m, pattern in enumerate(trial):
                available = (tuple(v[k] for k in pattern) for v in product(range(4), repeat=max(pattern) + 1))
                if any(all(arms(t, a) for t in routes) for a in available):
                    first = m
                    break
            got, w = query(
                f,
                offsets(map(len, routes)),
                np.array(list(chain.from_iterable(routes)), np.int8),
                np.array(trial, np.uint8),
            )
            assert first == got
            if got >= 0:
                assert all(arms(t, w) for t in routes)
                positive += 1
            else:
                negative += 1
    assert min(positive, negative) > 30
    print("Exact small comparisons", positive, negative, flush=True)


def precompute(places, chains, paths):
    keys = []
    matrix = []
    for key, routes in lifted(places, chains, paths):
        keys.append(key)
        matrix.append(np.array(list(chain.from_iterable(routes)), dtype=np.int8))
    assert len(keys) == 128
    return keys, np.stack(matrix), offsets(map(len, chains))


@lru_cache(None)
def image(group):
    return identity(group)


def partitions(subsets):
    return np.array([image(s) for s in subsets], dtype=np.uint8).reshape((-1, 68))


def fits(f, storage, chains, subsets, order=None):
    if not subsets:
        return
    keys, matrix, indices = storage
    tests = partitions(subsets)
    if order is not None:
        take = np.fromiter((indices[s] + t for group in order for s, t in group), dtype=np.int32)
        assert np.array_equal(np.sort(take), np.arange(indices[-1]))
        assert all(len(g) == len(a) for g, a in zip(chains, order, strict=True))
    for k, (key, data) in enumerate(zip(keys, matrix, strict=True)):
        samples = data if order is None else data[take]
        start = 0
        while start < len(subsets):
            offset, labels = query(f, indices, samples, tests[start:])
            if offset < 0:
                break
            start += offset
            groups = chains if order is None else permute(chains, order)
            assert all(arms(paper(key, g), labels) for g in groups)
            yield k, key, subsets[start], labels
            start += 1


def describe(i, key, g, actions):
    return {"lift": i, **details(key), "slots": slots(g), "actions": " ".join(SPECIAL[a] for a in actions)}


def verify(f, folder, places, chains, paths):
    reports = []
    for held in (False, True):
        ids = [j for j, t in enumerate(chains) if not held or t[0].locus != OMIT]
        gs = [chains[i] for i in ids]
        ps = [paths[i] for i in ids]
        data = precompute(places, gs, ps)
        prior = list(read_tsv(folder / ("gate_leave_cards.tsv" if held else "gate_cards.tsv")))
        expected = Counter(r["actions"] for r in prior)
        actual = Counter()
        for size in (3, 4):
            groups = list(combinations(range(17), size))
            found = 0
            for k, key, s, v in fits(f, data, gs, groups):
                found += 1
                assert size == 4 and " ".join(SPECIAL[j] for j in v) in expected
                m = image(s)
                n = max(m) + 1
                short = condensed([paper(key, g) for g in gs], m)
                formula = formulate(short, n)
                count = 0
                for code in deals(formula, n):
                    actual[" ".join(SPECIAL[i] for i in card(code, m))] += 1
                    count += 1
                reports.append({"excluded": int(held), **describe(k, key, s, v), "tables": count})
            print("excluded", held, "split", size, "lifts and sets", found, "cards", sum(actual.values()), flush=True)
        assert actual == expected
    write(folder / "gate_refit_check.tsv", reports)


def longer(f, folder, places):
    gs, ps = panel(folder, places, "closed")
    storage = precompute(places, gs, ps)
    results = []
    for size in (4, 5):
        sets = list(combinations(range(17), size))
        hit = next(fits(f, storage, gs, sets), None)
        print("Closed, splits", size, "admits", describe(*hit) if hit else "-", flush=True)
        results.append(
            {
                "size": size,
                "possible": int(bool(hit)),
                "test": "all" if not hit else "first",
                **(
                    describe(*hit)
                    if hit
                    else dict.fromkeys(("lift", "k", "o", "t", "home", "after", "gap", "slots", "actions"), "")
                ),
            }
        )
        if hit:
            break
    write(folder / "gate_refit_closed.tsv", results)


def sample(f, folder, places, chains, paths, low, high):
    data = precompute(places, chains, paths)
    for within, tag in enumerate(("across", "same_side")):
        previous = {int(r["draw"]): r for r in read_tsv(folder / "gate_links.tsv") if r["type"] == tag}
        sets = defaultdict(list)
        for r in read_tsv(folder / "gate_links_sets.tsv"):
            j = int(r["draw"])
            if r["type"] == tag and low <= j <= high:
                sets[j].append(tuple(int(t) - 1 for t in r["slots"].split()))
        rng = random.Random(SEED + 213 + within)
        bins = pool(chains, bool(within))
        records = []
        for j in range(1, high + 1):
            order = deal(chains, bins, rng)
            if j < low:
                continue
            current = previous[j]
            assert counts(chains, order) == tuple(int(current[k]) for k in ("moved", "changed", "links"))
            assert len(sets[j]) == int(current["relaxed4"])
            hit = next(fits(f, data, chains, sets[j], order), None)
            result = (
                describe(*hit)
                if hit
                else dict.fromkeys(("lift", "k", "o", "t", "home", "after", "gap", "slots", "actions"), "")
            )
            records.append({**current, "feasible": int(bool(hit)), **result})
            if len(records) in (1, 5) or j % 20 == 0 or j == high:
                print(tag, j, "fit", sum(t["feasible"] for t in records), "tested", len(records), flush=True)
        write(folder / f"gate_refit_{tag}_{low}_{high}.tsv", records)


def run(args):
    with tempfile.TemporaryDirectory() as root:
        f = binary(root)
        controls(f)
        places, chains, paths = load(args.out)
        if args.check:
            verify(f, args.out, places, chains, paths)
        if args.closed:
            longer(f, args.out, places)
        if args.high:
            sample(f, args.out, places, chains, paths, args.low, args.high)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--closed", action="store_true")
    parser.add_argument("--low", type=int, default=1)
    parser.add_argument("--high", type=int, default=0)
    run(parser.parse_args())
