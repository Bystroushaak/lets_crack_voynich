"""
An independent check on the minimum. Expand all source-to-sink cuts in each layered command graph.
Use a separate variable-based solver. Count all command tables on the smallest successful partition.
"""

import random
import argparse
import warnings
import numpy as np
from common import write
from pathlib import Path
from gate_172 import load
from gate_four import TOP
from gate_copy import BASE
from gate_copy import SEED
from gate_copy import arms
from gate_copy import lift
from gate_few import slots
from zero_words import ABC
from gate_copy import plans
from gate_copy import copies
from itertools import product
from gate_four import COMMANDS
from collections import Counter
from functools import lru_cache
from scipy.optimize import milp
from bodies_next import read_tsv
from itertools import combinations
from scipy.optimize import LinearConstraint


def trim(clauses):
    if not clauses:
        return ()
    if 0 in clauses:
        return (0,)
    found = []
    keyed = {}
    for c in sorted(set(clauses), key=lambda x: (x.bit_count(), x)):
        work = c
        while work:
            lowest = work & -work
            if lowest in keyed and any(t & c == t for t in keyed[lowest]):
                break
            work -= lowest
        else:
            found.append(c)
            keyed.setdefault(c & -c, []).append(c)
    return tuple(found)


def firsts(path):
    return sum(1 << j for j, v in enumerate(path[0]) if v >= 0)


def cuts(route, size, required):
    """Each action leads to its visible slot. An available path must cross every separation of its layers."""
    m = len(route)
    ok = [sum(1 << j for j, v in enumerate(menu) if v >= 0) for menu in route]

    @lru_cache(None)
    def paths(step, active):
        if not active:
            return (0,)
        if step == m - 1:
            return ()
        edges = sum(1 << (4 * p) for p in {v for j, v in enumerate(route[step]) if active & (1 << j)})
        required_here = []
        reachable = ok[step + 1]
        sub = reachable
        while True:
            crossing = edges * (reachable - sub)
            required_here.extend(crossing | mask for mask in paths(step + 1, sub))
            if not sub:
                break
            sub = (sub - 1) & reachable
        return trim(required_here)

    every = sum(1 << (4 * p) for p in range(size))
    found = []
    subset = options = ok[0] & ~required
    while True:
        opening = every * (options - subset)
        found.extend(opening | term for term in paths(0, (ok[0] & required) | subset))
        if not subset:
            break
        subset = (subset - 1) & options
    return trim(found)


def formulate(routes, size):
    # A singleton initial mask forces the corresponding command to appear somewhere.
    demanded = {firsts(t) for t in routes if firsts(t).bit_count() == 1}
    full = sum(1 << (4 * p) for p in range(size))
    needed = {full * val for val in demanded}
    for path in set(routes):
        if len(path) == 1 and firsts(path) & sum(demanded):
            continue
        needed.update(cuts(path, size, sum(demanded)))
    return trim(needed)


def project(clauses, image):
    projected = []
    for c in clauses:
        mask = 0
        while c:
            index = (c & -c).bit_length() - 1
            old = index // 4
            chunk = (c >> (4 * old)) & 15
            mask |= chunk << (4 * image[old])
            c ^= chunk << (4 * old)
        projected.append(mask)
    return tuple(sorted(set(projected), key=int.bit_count))


class SlowCase(Exception):
    pass


def deals(clauses, n, budget=None):
    """Produce all distinct cards. Branch on a whole variable of a short clause."""

    impossible = set()

    def solve(rows, assigned, locked):
        nonlocal budget
        if budget is not None:
            if budget <= 0:
                raise SlowCase
            budget -= 1
        if rows in impossible:
            return
        success = False
        if not rows:
            if len(assigned) == n:
                yield locked
                return
            pos = next(i for i in range(n) if i not in assigned)
        else:
            first = min(rows, key=int.bit_count)
            if not first:
                return
            pos = ((first & -first).bit_length() - 1) // 4
        field = 15 << (4 * pos)
        maybe = 15
        for r in rows:
            if r & field == r:
                maybe &= r >> (4 * pos)
        if maybe == 0:
            return
        while maybe:
            b = maybe & -maybe
            maybe -= b
            v = b << (4 * pos)
            rest = tuple(r & ~field for r in rows if not r & v)
            for result in solve(rest, assigned | {pos}, locked | v):
                success = True
                yield result
        if not success and len(impossible) < 2048:
            impossible.add(rows)

    yield from solve(clauses, set(), 0)


def identity(subset, rule="four"):
    names = {}
    out = []
    for p in range(68):
        j = p % 17
        q = p // 17 if j in subset else 0
        if rule == "fp":
            q = (0, 0, 1, 1)[q]
        if rule == "across":
            q = (0, 1, 1, 0)[q]
        if rule == "alternate":
            q = (0, 1, 0, 1)[q]
        out.append(names.setdefault((j, q), len(names)))
    return tuple(out)


def card(code, image):
    return tuple(((code >> (4 * i)) & 15).bit_length() - 1 for i in image)


def controls():
    rng = random.Random(SEED + 29)
    for n in range(2, 5):
        for _ in range(65):
            routes = [
                tuple(tuple(rng.randint(-3, n - 1) for _ in range(4)) for i in range(rng.randint(1, 5)))
                for j in range(6)
            ]
            clauses = formulate(routes, n)
            cards = list(deals(clauses, n))
            predicted = {card(c, tuple(range(n))) for c in cards}
            direct = {c for c in product(range(4), repeat=n) if all(arms(p, c) for p in routes)}
            assert predicted == direct and len(cards) == len(predicted)
            if _ < 6:
                assert feasible(clauses, n) == bool(direct)
    print("195 comparisons including every possible card on small examples passed.", flush=True)


def problems(folder, paths):
    data = list(read_tsv(folder / "gate_few.tsv"))
    rules = formulate(paths, 17)
    info = []
    i = 0
    for n in range(1, 5):
        for subset in combinations(range(17), n):
            entry = data[i]
            assert entry["slots"] == slots(subset)
            mask = sum(15 << (4 * j) for j in subset)
            possible = next(deals(tuple(r for r in rules if not r & mask), 17), 0)
            assert bool(possible) == bool(int(entry["whole"]))
            if possible:
                info.append((n, "four", subset))
            i += 1
    assert i == len(data) == 3213
    for r in list(read_tsv(folder / "gate_min_0.tsv"))[:7]:
        info.append((0, r["scheme"], tuple(int(x) - 1 for x in r["slots"].split())))
    print("Wildcards", len(rules), Counter(t[0] for t in info), flush=True)
    return info


def feasible(clauses, n):
    matrix = np.zeros((len(clauses) + n, 4 * n))
    for j in range(n):
        matrix[j, j * 4 : j * 4 + 4] = 1
    for j, c in enumerate(clauses, n):
        while c:
            bit = c & -c
            matrix[j, bit.bit_length() - 1] = 1
            c -= bit
    upper = np.full(len(matrix), np.inf)
    upper[:n] = 1
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Unrecognized options detected.*threads")
        solved = milp(
            np.zeros(4 * n),
            integrality=np.ones(4 * n),
            constraints=LinearConstraint(matrix, 1, upper),
            options={"threads": 1, "mip_rel_gap": 0.0},
        )
    assert solved.status in (0, 2)
    if solved.status == 0:
        result = np.rint(solved.x)
        assert np.all(matrix @ result >= 1) and np.all(matrix @ result <= upper)
    return solved.status == 0


def screen(clauses, n):
    try:
        return bool(next(deals(clauses, n, 180), 0))
    except SlowCase:
        return True


def run(folder, verify, batch=-1):
    controls()
    places, chains, paths = load(folder)
    options = problems(folder, paths)
    selected = []
    current = None
    winners = []
    if not verify:
        options = [(4, "four", (10, 14, 15, 16))]
    index = 0
    candidate = 0
    known = list(read_tsv(folder / "gate_whole.tsv"))
    for key, prior in zip(copies(places), known, strict=True):
        if key.after != BASE:
            continue
        candidate += 1
        if batch >= 0 and (candidate - 1) // 16 != batch:
            continue
        if not verify and (
            key.home != 45
            or key.gap != 34
            or key.row[ABC.index("o")] != 46
            or key.row[ABC.index("t")] != 49
            or key.row[ABC.index("k")] != 16
        ):
            continue
        if key.row != current:
            current = key.row
            plan = plans(current, chains, paths)
        routes = lift(key, plan)
        clauses = formulate(routes, 68)
        possible = bool(int(prior["resolved"]))
        if possible:
            witness = sum(1 << (4 * i + COMMANDS.index(t)) for i, t in enumerate(prior["actions"].split()))
            assert all(witness & c for c in clauses)
        else:
            assert not feasible(clauses, 68)
        index += 1
        if index % 4 == 0:
            print("lifts", index, "clauses", len(clauses), "solutions", len(selected), flush=True)
        if not possible:
            continue
        for n, scheme, subset in options:
            image = identity(subset, scheme)
            size = max(image) + 1
            if not screen(project(clauses[:95], image), size):
                continue
            if not screen(project(clauses[:260], image), size):
                continue
            bound = project(clauses, image)
            try:
                if next(deals(bound, size, 220), None) is None:
                    continue
            except SlowCase:
                if not feasible(bound, size):
                    continue
            goods = deals(bound, size)
            witness = next(goods, None)
            if witness is None:
                continue
            determined = tuple(int(prior[s]) for s in ("k", "o", "t", "home", "after", "gap"))
            assert (n, scheme, subset, determined) == (4, "four", (10, 14, 15, 16), (16, 46, 49, 45, 11, 34))
            winners.append(determined)
            for code in (witness, *goods):
                actions = card(code, image)
                assert all(arms(p, actions) for p in routes)
                selected.append(actions)
            print("Unique lift", key, "command tables", len(selected), flush=True)
    if batch >= 0:
        assert index == 16
        write(
            folder / f"gate_cut_batch_{batch}.tsv",
            [
                {
                    "batch": batch,
                    "lifts": index,
                    "subsets": len(options),
                    "wildcards": 3213,
                    "winner": len(winners),
                    "tables": len(selected),
                }
            ],
        )
        return
    assert len(winners) == 1
    assert len(selected) == len(set(selected))
    assert tuple(COMMANDS.index(q) for q in TOP) in selected
    print("forced", sum(len(set(col)) == 1 for col in zip(*selected, strict=True)))
    for i, group in enumerate(zip(*selected, strict=True)):
        if len(set(group)) > 1:
            print(i + 1, Counter(group))
    write(
        folder / "gate_cards.tsv",
        [{"id": i + 1, "actions": " ".join(COMMANDS[q] for q in row)} for i, row in enumerate(sorted(selected))],
    )
    if verify:
        assert index == 128
        write(
            folder / "gate_cut_check.tsv",
            [
                {
                    "lifts": index,
                    "subsets": len(options),
                    "wildcards": 3213,
                    "winner": len(winners),
                    "tables": len(selected),
                }
            ],
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--check-all", action="store_true")
    parser.add_argument("--batch", type=int, choices=range(8), default=None)
    args = parser.parse_args()
    run(args.out, args.check_all or args.batch is not None, -1 if args.batch is None else args.batch)
