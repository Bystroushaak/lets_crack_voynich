"""Plant and verify four independent routes in the seventeen-word paragraph."""

import csv
import gzip
import argparse
import numpy as np
from common import write
from pathlib import Path
from exit_states import ANY
from bodies_next import show
from exit_states import slow
from exit_states import EXITS
from exit_states import FLAGS
from exit_states import JOINS
from itertools import product
from exit_states import locate
from exit_states import panels
from exit_states import ranges
from exit_states import sample
from exit_states import verify
from itertools import pairwise
from collections import Counter
from patterns import references

SEED = 1083817


def plant(rng, example, limits, exits, sizes):
    abc, xyz = example
    steps = {i: j for i, j in pairwise(xyz)}
    assert steps.setdefault(abc[0], abc[1]) == abc[1]
    labels = [0, 3, *abc, *xyz, 2, 1, 1, steps.get(1, 2), 1, 0, 3, 3, steps.get(3, 0)]
    assert len(labels) == 17 and set(labels) == {0, 1, 2, 3}
    bodies = [bytes([j]) + rng.integers(4, 8, size=sizes[j] - 1, dtype=np.uint8).tobytes() for j in range(4)]
    raw = bytearray([16])
    path = []
    for i, k in enumerate(labels):
        word = bodies[k]
        path.append((len(raw), len(word), k))
        raw.extend(word)
        raw.append(8 + k if FLAGS[i] else 12 if EXITS[i][0] == "o" else 13)
        if i < 16:
            n = limits[exits][i]
            raw.extend(rng.integers(8, 17, size=n, dtype=np.uint8).tobytes())
    verify(bytes(raw), path, limits, ANY, False, 4, 3)
    return bytes(raw), tuple(path)


def examples():
    yield (0, 1, 3), (0, 1, 2)
    yield (1, 2, 3), (0, 1, 2)
    yield (2, 3, 3), (0, 1, 2)
    for j, k in product(range(4), repeat=2):
        yield (3, j, k), (0, 1, 2)
    for trio in ((0, 0, 0), (0, 1, 1), (0, 1, 0)):
        yield (2, 3, 2), trio


def controls(real):
    rng = np.random.default_rng(SEED)
    gaps = [int(i not in JOINS) for i in range(16)] + [0]
    toy = (gaps, gaps, FLAGS)
    total = 0
    for case in examples():
        for limits, low, sizes in ((toy, 0, (2,) * 4), (real, 0, (2, 3, 2, 4)), (real, 1, (4, 2, 6, 3))):
            data, trial = plant(rng, case, limits, low, sizes)
            found, _ = locate(data, limits, ANY, False, 4, 3)
            assert found, (case, limits, trial)
            if limits == toy:
                assert slow(data, limits, ANY, False, 4, 3)
                assert not locate(data, limits, ANY, False, 3, 3)[0]
                corrupt = bytearray(data)
                corrupt[trial[8][0]] = 16
                corrupt = bytes(corrupt)
                assert not slow(corrupt, limits, ANY, False, 4, 3)
                assert not locate(corrupt, limits, ANY, False, 4, 3)[0]
                # All bodies have unique initials here, so all four routes
                # are forced, including the two unanchored positions.
                paths, _ = locate(data, limits, ANY, False, 4, 3, capacity=64)
                assert len(paths) == 1
            total += 1
    print(total, "four-state plants and all broken controls checked", flush=True)


def constraints():
    rules = ranges([r for name in ("zl", "it") for r in sample(name)])
    return dict(panels(rules))["slice"]


def signature(text, path):
    words = {}
    q = {}
    for i, (p, n, k) in enumerate(path):
        words[k] = show(text[p : p + n])
        if FLAGS[i]:
            q[k] = show(text[p + n : p + n + 1])
    arms = tuple((words[k], q.get(k, "")) for k in range(len(words)))
    gaps = tuple((path[i][2], show(text[sum(path[i][:2]) : path[i + 1][0]])) for i in (0, 3, 8))
    return arms, gaps


def collected(text, real):
    unique, n = locate(text, real, ANY, cap=4, capacity=150000, compress=True)
    records = {}
    for row, count in zip(unique, n, strict=True):
        path = tuple(map(tuple, row.tolist()))
        verify(text, path, real, ANY, False, 4, 3)
        tag = signature(text, path)
        assert tag not in records
        records[tag] = (int(count), path)
    return records


def verify_small(text, real, records):
    full, _ = locate(text, real, ANY, cap=4, capacity=50000)
    raw = set()
    counts = Counter()
    for row in full:
        path = tuple(map(tuple, row.tolist()))
        verify(text, path, real, ANY, False, 4, 3)
        assert path not in raw
        raw.add(path)
        counts[signature(text, path)] += 1
    assert counts == {k: v[0] for k, v in records.items()}


FIELDS = ("arms", "gaps", "count", "start", "length", "route")


def row_for(tag, count, path):
    arms, gaps = tag
    return {
        "arms": " ".join(u + "+" + v for u, v in arms),
        "gaps": " ".join(str(k) + "+" + w for k, w in gaps),
        "count": count,
        "start": " ".join(str(p) for p, n, k in path),
        "length": "".join(str(n) for p, n, k in path),
        "route": "".join(str(k) for p, n, k in path),
    }


def unpack(row):
    arms = tuple(tuple(s.split("+")) for s in row["arms"].split())
    gaps = tuple((int(v[0]), v[2:]) for v in row["gaps"].split())
    path = tuple(zip(map(int, row["start"].split()), map(int, row["length"]), map(int, row["route"]), strict=True))
    return (arms, gaps), int(row["count"]), path


def save(directory, name, records):
    path = directory / (name + ".tsv.gz")
    with path.open("wb") as stream, gzip.GzipFile(fileobj=stream, mode="wb", mtime=0, compresslevel=5) as fp:
        fp.write(("\t".join(FIELDS) + "\n").encode())
        for tag, (count, route) in records.items():
            row = row_for(tag, count, route)
            assert unpack(row) == (tag, count, route)
            fp.write(("\t".join(str(row[k]) for k in FIELDS) + "\n").encode())


def read(directory, name):
    with gzip.open(directory / (name + ".tsv.gz"), "rt") as fp:
        for row in csv.DictReader(fp, delimiter="\t"):
            yield unpack(row)


def batch_number(name, i):
    if name == "italian_libro_di_sidrach":
        return 4
    if name.startswith("latin"):
        return int(i >= 12)
    return 2 + int(i >= 31)


def run(directory, batch, actual=None):
    if actual is None:
        actual = constraints()
    controls(actual)
    result = []
    folder = directory / "four"
    folder.mkdir(exist_ok=True, parents=True)
    for i, (name, text) in enumerate(references()):
        if batch_number(name, i) != batch:
            continue
        records = collected(text, actual)
        if "kempis" in name:
            verify_small(text, actual, records)
        save(folder, name, records)
        total = sum(v[0] for v in records.values())
        cases = len({k[0] for k in records})
        print(name, len(text), total, len(records), cases, flush=True)
        result.append({"book": name, "n": len(text), "matches": total, "cases": len(records), "tables": cases})
        assert total == sum(n for _, n, _ in read(folder, name))
    write(directory / f"four_batch_{batch}.tsv", result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--batch", type=int, choices=range(5), required=True)
    args = parser.parse_args()
    run(args.out, args.batch)
