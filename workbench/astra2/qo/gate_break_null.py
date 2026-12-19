"""
Refit the free-cut lower bound on 199 exchanges of right-hand fragments per stratum.
"""

import random
import numpy as np
from common import write
from common import output
from gate_copy import SEED
from gate_seam import Pair
from zero_words import ABC
from gate_break import Test
from gate_seam import buckets
from zero_test import mappings
from collections import Counter
from gate_extend import Setting
from bodies_next import read_tsv


def bits(q):
    return sum(1 << (p - 1) for p in q)


def mobilize(data, side, draws=199):
    rng = random.Random(SEED + 606 + int(side))
    bins = buckets(data, side)
    after = list(range(len(data)))
    for draw in range(draws + 1):
        if draw:
            for g in bins:
                for i, j in zip(g, rng.sample(g, len(g)), strict=True):
                    after[i] = j
        moved = sum(i != j for i, j in enumerate(after))
        changed = sum(data[i].right != data[j].right for i, j in enumerate(after))
        yield draw, after[:], moved, changed


def prepare(tests, data):
    to = np.array([[bits(t.through(p.left)) for t in tests] for p in data], np.uint32)
    starts = np.array([[bits(t.before(p.right)) for t in tests] for p in data], np.uint32)
    assert to.min() > 0 and starts.min() > 0
    shift = np.arange(17, dtype=np.uint32)[:, None, None]
    turns = ((to << shift) | (to >> (17 - shift))) & ((1 << 17) - 1)
    return turns, starts


def check(tests, data, arrangement, table):
    for j in (0, len(tests) // 2, len(tests) - 1):
        counts = Counter()
        for i, k in enumerate(arrangement):
            counts.update(tests[j].bound(data[i]._replace(right=data[k].right))[2])
        assert all(table[x, j] == len(data) - counts[x] for x in range(17))


def run(folder):
    all_pairs = [
        Pair(r["page"], r["first"], r["last"], tuple(r["left"].split()), tuple(r["right"].split()))
        for r in read_tsv(folder / "gate_break_sites.tsv")
    ]
    strict = {r["before"] for r in read_tsv(folder / "gate_seam.tsv")}
    base = mappings(ABC)
    answers = []
    for n, name in enumerate(("equal", "aligned", "sections")):
        data = [r for r in all_pairs if n or r.before in strict]
        cases = [r for r in read_tsv(folder / "gate_clean_turns.tsv") if r["panel"] == name]
        tests = [
            Test(Setting(*(int(r[q]) for q in Setting._fields)), tuple(map(int, base[int(r["row"])]))) for r in cases
        ]
        turns, starts = prepare(tests, data)
        for side in (0, 1):
            values = []
            for draw, after, moved, changed in mobilize(data, side):
                fail = np.count_nonzero((turns & starts[after]) == 0, axis=1)
                if draw <= 1:
                    check(tests, data, after, fail)
                if not draw:
                    assert [int(r["zero"]) for r in cases] == fail[0].tolist()
                    assert [int(r["miss"]) for r in cases] == fail.min(axis=0).tolist()
                s, i = np.unravel_index(fail.argmin(), fail.shape)
                row = {
                    "panel": name,
                    "side": side,
                    "draw": draw,
                    "n": len(data),
                    "moved": moved,
                    "changed": changed,
                    "zero": int(fail[0].min()),
                    "zero_ties": int((fail[0] == 0).sum()),
                    "best": int(fail.min()),
                    "perfect": int((fail == 0).sum()),
                    "keys": int((fail.min(axis=0) == 0).sum()),
                    "row": tests[i].k.row,
                    "step": int(s),
                }
                answers.append(row)
                values.append(row)
            for k in ("zero", "best", "perfect"):
                a = [r[k] for r in values[1:]]
                first = values[0][k]
                count = sum((b >= first if k == "perfect" else b <= first) for b in a)
                print(name, side, k, first, count, sorted(a)[99], min(a), max(a), flush=True)
    write(folder / "gate_break_null.tsv", answers)


if __name__ == "__main__":
    run(output(__doc__))
