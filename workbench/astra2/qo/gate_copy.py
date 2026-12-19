"""
Resolve the physical copy at each of the 68 positions. Check the first card against the earlier panel.
"""

import random
from common import write
from pathlib import Path
from common import output
from gate_172 import load
from gate_chain import bit
from zero_words import ABC
from gate_chain import need
from gate_chain import Chain
from gate_chain import Route
from gate_extend import FIRST
from itertools import product
from typing import NamedTuple
from gate_chain import combine
from gate_chain import compact
from gate_chain import prepare
from itertools import pairwise
from collections import Counter
from functools import lru_cache
from anchor_spokes import PIECES
from gate_chain import pair_rules
from collections.abc import Iterator

BASE = FIRST.home
HOMES = tuple(BASE + 17 * i for i in range(4))
GAPS = (0, 17, 34, 51)
SEED = 175368
C = tuple[int, ...]
Pen = tuple[tuple[int, int, int], ...]


class Lift(NamedTuple):
    row: C
    home: int
    after: int
    gap: int


def copies(places: C) -> Iterator[Lift]:
    slots = [
        sorted({i + 1 for r, i in PIECES[t] if i % 17 + 1 == p and r != 1}) for t, p in zip(ABC, places, strict=True)
    ]
    assert {w for w, s in zip(ABC, slots, strict=True) if len(s) > 1} == {"k", "o", "t"}
    for row in product(*slots):
        for h, b, d in product(HOMES, HOMES, GAPS):
            yield Lift(row, h, b, d)


def paper(key: Lift, chain: Chain) -> Route:
    """Directly move the selected physical spoke under the nail for each ordinary stroke."""
    result = []
    for site in chain:
        row = prepare(site.words)
        n = len(row) - len(site.words) + 1
        turns = []
        for head in row[:n]:
            pos = key.after - 1
            ok = True
            for j, word in enumerate((head, *row[n:])):
                if j and (pos + 1 - key.row[word[0]]) % 17 == 0:
                    ok = False
                    break
                for index in word:
                    finger = (key.row[index] - 1 - pos) % 68
                    pos = (key.home - 1 - finger) % 68
                pos = (pos - key.gap) % 68
            turns.append(pos if ok else -1)
        result.append(tuple(turns + [-1] * (4 - len(turns))))
    return tuple(result)


def plans(row: C, chains: list[Chain], paths: list[Route]) -> list[tuple[Pen, ...]]:
    result = []
    for group, route in zip(chains, paths, strict=True):
        here = []
        for site, menu in zip(group, route, strict=True):
            raw = prepare(site.words)
            n = len(raw) - len(site.words) + 1
            tail = sum(raw[n:], ())
            next_step = []
            for j, v in enumerate(menu):
                if v < 0:
                    next_step.append((-1, 0, 0))
                    continue
                moves = raw[j] + tail
                turn = sum(row[z] for z in moves)
                assert (BASE - 1 + len(moves) * BASE - turn) % 17 == v
                next_step.append((turn, len(moves), len(site.words)))
            here.append(tuple(next_step))
        result.append(tuple(here))
    return result


def lift(key: Lift, data: list[tuple[Pen, ...]]) -> list[Route]:
    return [
        tuple(
            tuple((key.after - 1 + n * key.home - s - m * key.gap) % 68 if s >= 0 else -1 for s, n, m in menu)
            for menu in series
        )
        for series in data
    ]


@lru_cache(None)
def domains(size: int) -> C:
    return tuple(15 << (4 * k) for k in range(size))


def model(clauses: C, size: int = 68, domain: int | None = None) -> int:
    """Each position takes precisely one value. A clause lists the permitted position/action pairs."""
    full = (1 << (size * 4)) - 1
    blocks = domains(size)
    if domain is None:
        domain = full
    while True:
        before = domain
        best = 0
        length = 4 * size + 1
        for clause in clauses:
            active = clause & domain
            if not active:
                return 0
            remaining = active
            while remaining:
                pos = ((remaining & -remaining).bit_length() - 1) // 4
                block = blocks[pos]
                if not (domain & block & ~active):
                    break
                remaining &= ~block
            else:
                if not active & ~block:
                    domain = (domain & ~block) | active
                elif active.bit_count() < length:
                    best = active
                    length = active.bit_count()
        if domain == before:
            break
    if not best:
        result = sum((block & domain) & -(block & domain) for block in blocks)
        assert all(result & c for c in clauses)
        return result
    while best:
        x = best & -best
        pos = (x.bit_length() - 1) // 4
        if hit := model(clauses, size, (domain & ~blocks[pos]) | x):
            return hit
        best -= x
    return 0


def as_list(code: int, size: int = 68) -> C:
    labels = tuple(((code >> (4 * i)) & 15).bit_length() - 1 for i in range(size))
    assert min(labels) >= 0 and code == sum(bit(i, q) for i, q in enumerate(labels))
    return labels


def arms(series: Route, cuts: C) -> set[int]:
    """The first position may be any one of the 68. Every following position is fixed."""
    current = set(cuts)
    for menu in series:
        ends = {menu[j] for j in current if menu[j] >= 0}
        if not ends:
            return set()
        current = {cuts[v] for v in ends}
    return ends


def constraints(routes: list[Route], translate: C) -> C:
    values = set()
    for series in routes:
        for a, b in pairwise(series):
            demand = need(b)
            c = combine([demand << (4 * translate[p]) for p in a if p >= 0])
            values.add(c)
    return compact(list(values))


def test() -> None:
    rng = random.Random(SEED)
    for size in (2, 3, 4):
        for _ in range(100):
            clauses = tuple(rng.randrange(1 << (4 * size)) for _ in range(11))
            valid = any(
                all(code & c for c in clauses)
                for code in (sum(bit(i, q) for i, q in enumerate(a)) for a in product(range(4), repeat=size))
            )
            assert valid == bool(model(clauses, size))
    for _ in range(10):
        row = tuple(rng.randrange(4) for _ in range(68))
        pinned = tuple(bit(i, q) for i, q in enumerate(row))
        assert as_list(model(pinned)) == row
        assert not model((*pinned, bit(12, (row[12] + 1) % 4)))
    print("Random small tables, pinning and a changed action agree.", flush=True)


def phase(folder: Path) -> None:
    test()
    places, chains, paths = load(folder)
    old = compact(list(pair_rules(paths)))
    current = None
    records = []
    rng = random.Random(SEED)
    for k, key in enumerate(copies(places)):
        if key.row != current:
            current = key.row
            data = plans(current, chains, paths)
        routes = lift(key, data)
        for i in rng.sample(range(len(chains)), 8):
            assert routes[i] == paper(key, chains[i])
        if k % 64 == 0:
            assert constraints(routes, tuple(i % 17 for i in range(68))) == old
        result = {
            "k": key.row[ABC.index("k")],
            "o": key.row[ABC.index("o")],
            "t": key.row[ABC.index("t")],
            "home": key.home,
            "after": key.after,
            "gap": key.gap,
        }
        for slot in (17, 9):
            named = tuple(
                i if i % 17 != slot - 1 and i < 17 else i % 17 if i % 17 != slot - 1 else 17 + i // 17
                for i in range(68)
            )
            check = constraints(routes, named)
            result[f"split_{slot}"] = int(bool(model(check, 21)))
        pairs = compact(list(pair_rules(routes)))
        choice = model(pairs)
        result["pair"] = int(bool(choice))
        if choice:
            cuts = as_list(choice)
            result["fail_at_first"] = sum(not arms(t, cuts) for t in routes)
        else:
            result["fail_at_first"] = -1
        records.append(result)
        if k % 128 == 127:
            print(k + 1, Counter((r["pair"], r["fail_at_first"]) for r in records).most_common(10), flush=True)
    assert len(records) == 512
    print("single", sum(r["split_17"] for r in records), sum(r["split_9"] for r in records))
    write(folder / "gate_phase.tsv", records)


if __name__ == "__main__":
    phase(output(__doc__))
