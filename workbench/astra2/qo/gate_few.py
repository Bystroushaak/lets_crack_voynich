"""
Lower bounds on slots requiring the physical copy. A wildcard at a slot allows a new choice on each visit.
"""

import random
from common import write
from pathlib import Path
from common import output
from gate_172 import load
from gate_chain import bit
from gate_copy import SEED
from gate_copy import model
from gate_whole import good
from gate_copy import as_list
from gate_copy import domains
from gate_whole import repair
from itertools import product
from read_gate import SPECIAL
from gate_chain import compact
from collections import Counter
from gate_chain import pair_rules
from itertools import combinations


def free_path(series, cuts, wild):
    options = set(range(4)) if wild else set(cuts)
    for menu in series:
        ends = {menu[j] for j in options if menu[j] >= 0}
        if not ends:
            return False
        options = set(range(4)) if ends.intersection(wild) else {cuts[p] for p in ends}
    return True


def terms(series, wild):
    reachable = {(v, 0) for v in series[0] if v >= 0}
    for menu in series[1:]:
        fresh = set()
        for p, mask in reachable:
            for q, v in enumerate(menu):
                if v < 0:
                    continue
                if p in wild:
                    fresh.add((v, mask))
                elif mask & (15 << (4 * p)) in (0, bit(p, q)):
                    fresh.add((v, mask | bit(p, q)))
        reachable = fresh
    return tuple((0, mask) for mask in sorted({mask for _, mask in reachable}))


def solve_wild(routes, clauses, wild, size=17):
    assert wild
    free = sum(domains(size)[p] for p in wild)
    keep = tuple(c for c in clauses if not c & free)
    code = model(keep, size)
    if not code:
        return 0, 0
    anywhere = ((1 << (4 * size)) - 1,) * 4
    while code:
        current = as_list(code, size)
        bad = [series for series in routes if not free_path(series, current, wild)]
        if not bad:
            return 1, code
        drop = []
        for series in bad:
            ways = terms(series, wild)
            if not ways:
                return 1, 0
            assert not good(ways, code, anywhere)
            drop.append(repair(ways, code, anywhere))
        keep = compact([*keep, *drop])
        code = model(keep, size)
    return 1, 0


def controls():
    rng = random.Random(SEED + 11)
    for n in range(2, 6):
        for _ in range(32):
            routes = [
                tuple(tuple(rng.randint(-3, n - 1) for _ in range(4)) for i in range(rng.randint(1, 5)))
                for j in range(8)
            ]
            wild = set(rng.sample(range(n), rng.randint(1, n)))
            possible = any(all(free_path(p, code, wild) for p in routes) for code in product(range(4), repeat=n))
            _, code = solve_wild(routes, compact(list(pair_rules(routes))), wild, n)
            assert bool(code) == possible
            if code:
                assert all(free_path(p, as_list(code, n), wild) for p in routes)
    print("128 independent wildcard comparisons passed.", flush=True)


def slots(wild):
    return " ".join(str(x + 1) for x in sorted(wild))


def run(folder: Path):
    controls()
    _, _, paths = load(folder)
    routes = sorted({p for p in paths if len(p) > 1}, key=lambda p: (-len(p), p))
    assert all(any(v >= 0 for v in p[0]) for p in paths)
    clauses = compact(list(pair_rules(routes)))
    assert not model(clauses, 17)
    assert len(clauses) == 46
    records = []
    for n in range(1, 5):
        for subset in combinations(range(17), n):
            wild = set(subset)
            pair, code = solve_wild(routes, clauses, wild)
            if code:
                assert all(free_path(p, as_list(code, 17), wild) for p in paths)
            records.append(
                {
                    "n": n,
                    "slots": slots(wild),
                    "pair": pair,
                    "whole": int(bool(code)),
                    "card": (
                        " ".join("*" if i in wild else SPECIAL[q] for i, q in enumerate(as_list(code, 17)))
                        if code
                        else ""
                    ),
                }
            )
        cases = [r for r in records if r["n"] == n]
        print(
            n,
            Counter((r["pair"], r["whole"]) for r in cases),
            [r["slots"] for r in cases if r["whole"]][:10],
            flush=True,
        )
        write(folder / "gate_few.tsv", records)
        if sum(r["whole"] for r in cases) > 60:
            break


if __name__ == "__main__":
    run(output(__doc__))
