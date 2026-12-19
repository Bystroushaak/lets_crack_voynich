"""
Prove feasibility or failure of a fixed command at all 68 physical positions over the full chains.
"""

import random
from gate_copy import C
from common import write
from pathlib import Path
from common import output
from gate_172 import load
from gate_chain import bit
from gate_copy import BASE
from gate_copy import Lift
from gate_copy import SEED
from gate_copy import arms
from gate_copy import lift
from zero_words import ABC
from gate_copy import model
from gate_copy import paper
from gate_copy import plans
from gate_chain import Route
from gate_copy import copies
from gate_copy import as_list
from itertools import product
from read_gate import SPECIAL
from gate_chain import compact
from collections import Counter
from functools import lru_cache
from bodies_next import read_tsv
from gate_chain import pair_rules

Terms = tuple[tuple[int, int], ...]


@lru_cache(None)
def arranged(n: int) -> C:
    return tuple(sum(bit(i, t) for i in range(n)) for t in range(4))


def choices(path: Route) -> Terms:
    """A first action must be available anywhere. Later actions are pinned to reached positions."""
    candidates = {(q, z, 0) for q, z in enumerate(path[0]) if z >= 0}
    for menu in path[1:]:
        live = set()
        for first, p, code in candidates:
            occupied = code & (15 << (4 * p))
            for q, v in enumerate(menu):
                literal = bit(p, q)
                if v >= 0 and occupied in (0, literal):
                    live.add((first, v, code | literal))
        candidates = live
    return tuple(sorted({(q, m) for q, p, m in candidates}))


def good(terms: Terms, code: int, anywhere: C) -> bool:
    return any(need_mask & ~code == 0 and code & anywhere[first] for first, need_mask in terms)


def repair(terms: Terms, code: int, anywhere: C) -> int:
    """A necessary clause missed by this code. Every term entails at least one of its literals."""
    missed = [mask & ~code or anywhere[first] for first, mask in terms]
    assert not any(code & row for row in missed)
    cover = 0
    while missed:
        # A first-cut condition that mentions all positions must be included as a whole.
        first = min(missed, key=int.bit_count)
        if first in anywhere:
            cover |= first
            missed.remove(first)
            continue
        options = []
        while first:
            literal = first & -first
            options.append((sum(bool(row & literal) for row in missed), -literal))
            first -= literal
        chosen = -max(options)[1]
        cover |= chosen
        missed = [row for row in missed if row in anywhere or not row & chosen]
    assert not code & cover
    assert all(mask & cover or not anywhere[q] & ~cover for q, mask in terms)
    return cover


def exact(routes: list[Route], size: int = 68) -> tuple[int, int, int]:
    anywhere = arranged(size)
    clauses = compact(list(pair_rules(routes)))
    if not (code := model(clauses, size)):
        return 0, 0, 0
    alternatives = []
    for path in routes:
        offered = choices(path)
        if not offered:
            return 0, 1, 1
        alternatives.append(offered)
    clauses = tuple(clauses)
    rounds = 0
    added = 0
    while code:
        current = as_list(code, size)
        bad = [ts for ts in alternatives if not good(ts, code, anywhere)]
        if not bad:
            assert all(arms(p, current) for p in routes)
            return code, rounds, added
        fresh = compact([repair(terms, code, anywhere) for terms in bad])
        clauses = tuple(sorted((*fresh, *clauses), key=int.bit_count))
        added += len(fresh)
        rounds += 1
        code = model(clauses, size)
    return 0, rounds, added


def controls() -> None:
    rng = random.Random(SEED + 1)
    for size in (2, 3, 4):
        for _ in range(55):
            routes = []
            for _ in range(6):
                series = tuple(tuple(rng.randint(-2, size - 1) for _ in range(4)) for _ in range(rng.randint(1, 5)))
                routes.append(series)
            valid = [c for c in product(range(4), repeat=size) if all(arms(p, c) for p in routes)]
            code, _, _ = exact(routes, size)
            assert bool(code) == bool(valid)
            if code:
                assert as_list(code, size) in valid
    # Planted chains using all four commands.
    for _ in range(5):
        row = tuple(rng.randrange(4) for _ in range(68))
        routes = []
        for _ in range(120):
            start = rng.randrange(68)
            series = []
            for _ in range(6):
                menu = [rng.randrange(-25, 68) for _ in range(4)]
                q = row[start]
                start = menu[q] = rng.randrange(68)
                series.append(tuple(menu))
            routes.append(tuple(series))
        truth = sum(bit(i, x) for i, x in enumerate(row))
        assert all(good(choices(path), truth, arranged(68)) and arms(path, row) for path in routes)
    print("165 independent exhaustive comparisons and 600 planted four-command chains agree.", flush=True)


def amount(rotation: int, code: int) -> C:
    previous = as_list(code)
    return tuple(previous[(i - rotation) % 68] for i in range(68))


def run(folder: Path) -> None:
    controls()
    places, chains, paths = load(folder)
    phase = list(read_tsv(folder / "gate_phase.tsv"))
    saved = []
    memo = {}
    current = None
    for i, key in enumerate(copies(places)):
        if key.row != current:
            current = key.row
            data = plans(current, chains, paths)
        canonical = Lift(key.row, key.home, BASE, key.gap)
        if canonical not in memo:
            routes = lift(key, data)
            assert key == canonical
            memo[canonical] = exact(routes)
        code, rounds, added = memo[canonical]
        old = phase[i]
        assert list(map(int, (old[t] for t in ("k", "o", "t")))) == [key.row[ABC.index(w)] for w in ("k", "o", "t")]
        assert (key.home, key.after, key.gap) == tuple(int(old[t]) for t in ("home", "after", "gap"))
        assert bool(int(old["pair"])) == bool(rounds or code)
        record = {**old, "resolved": int(bool(code)), "rounds": rounds, "added": added, "actions": ""}
        if code:
            new = amount(key.after - BASE, code)
            routes = lift(key, data)
            assert all(arms(t, new) for t in routes)
            if not any(t["resolved"] for t in saved):
                assert routes == [paper(key, chain) for chain in chains]
            record["actions"] = " ".join(SPECIAL[q] for q in new)
        saved.append(record)
        if len(saved) % 64 == 0:
            print(
                len(saved),
                Counter((t["pair"], t["resolved"]) for t in saved),
                max(t["rounds"] for t in saved),
                flush=True,
            )
    assert len(memo) == 128 and len(saved) == 512
    write(folder / "gate_whole.tsv", saved)


if __name__ == "__main__":
    run(output(__doc__))
