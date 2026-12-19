"""
Resolve separate rim decisions on a minimum set of residues, and compare the two f versus p halves.
"""

import argparse
from common import write
from pathlib import Path
from gate_172 import load
from gate_copy import BASE
from gate_copy import arms
from gate_copy import lift
from gate_few import slots
from zero_words import ABC
from gate_chain import need
from gate_copy import model
from gate_copy import paper
from gate_copy import plans
from gate_copy import copies
from gate_whole import exact
from gate_copy import as_list
from read_gate import SPECIAL
from gate_chain import compact
from collections import Counter
from functools import lru_cache
from gate_few import solve_wild
from bodies_next import read_tsv
from gate_chain import pair_rules


@lru_cache(None)
def mapper(selected, kind):
    groups = {}
    identities = []
    for p in range(68):
        slot = p % 17
        q = p // 17 if slot in selected else 0
        if kind == "fp":
            q //= 2
        if kind == "alternate":
            q %= 2
        if kind == "across":
            q = int(q in (1, 2))
        ident = (slot, q)
        identities.append(groups.setdefault(ident, len(groups)))
    return tuple(identities)


def reduce_paths(paths):
    """The last position in a chain has no successor. Retain the admissible commands only."""
    mapped = set()
    for path in paths:
        last = tuple(0 if x >= 0 else -1 for x in path[-1])
        mapped.add((*path[:-1], last))
    return sorted(mapped, key=lambda t: (-len(t), need(t[-1]), t))


def condensed(paths, positions):
    return [tuple(tuple(positions[p] if p >= 0 else -1 for p in menu) for menu in series) for series in paths]


def translate(clauses, positions):
    found = set()
    for c in clauses:
        mask = 0
        while c:
            p = ((c & -c).bit_length() - 1) // 4
            chunk = (c >> (4 * p)) & 15
            mask |= chunk << (4 * positions[p])
            c -= chunk << (4 * p)
        found.add(mask)
    return tuple(sorted(found, key=int.bit_count))


def cases(folder, paths, n):
    if n:
        for t in read_tsv(folder / "gate_few.tsv"):
            if int(t["n"]) == n and int(t["whole"]):
                subset = tuple(int(x) - 1 for x in t["slots"].split())
                yield "four", subset
        return
    base = tuple(range(17))
    for k in ("fp", "alternate", "across"):
        yield k, base
    for marks in ((10, 13, 14, 17), (5, 9, 10, 13, 14, 17), (9, 10, 13, 14, 17), (1, 5, 9, 10, 13, 14, 17)):
        subset = tuple(p - 1 for p in marks)
        a, b = solve_wild(paths, compact(list(pair_rules(paths))), set(subset))
        print("Special", marks, a, bool(b), flush=True)
        yield "four", subset


def run(folder: Path, n: int):
    places, chains, paths = load(folder)
    options = list(cases(folder, paths, n))
    assert options
    earlier = list(read_tsv(folder / "gate_whole.tsv"))
    saved = []
    current = None
    winners = 0
    done = 0
    for key, prior in zip(copies(places), earlier, strict=True):
        if key.after != BASE or not int(prior["resolved"]):
            continue
        if key.row != current:
            current = key.row
            data = plans(current, chains, paths)
        routes = lift(key, data)
        short = reduce_paths(routes)
        pair = compact(list(pair_rules(short)))
        assert [int(prior[k]) for k in ("k", "o", "t")] == [key.row[ABC.index(w)] for w in ("k", "o", "t")]
        assert [int(prior[k]) for k in ("home", "after", "gap")] == list(key[1:])
        for scheme, selected in options:
            image = mapper(selected, scheme)
            size = max(image) + 1
            lifted = translate(pair, image)
            ok = bool(model(lifted, size))
            resolved = False
            printed = ""
            if ok:
                tiny = condensed(short, image)
                code, _, _ = exact(tiny, size)
                if code:
                    values = as_list(code, size)
                    actions = tuple(values[k] for k in image)
                    assert all(arms(t, actions) for t in routes)
                    if winners == 0:
                        assert routes == [paper(key, chain) for chain in chains]
                    resolved = True
                    printed = " ".join(SPECIAL[q] for q in actions)
                    winners += 1
                else:
                    assert not exact(condensed(routes, image), size)[0] if not done else True
            if not done:
                assert bool(model(compact(list(pair_rules(condensed(routes, image)))), size)) == ok
            saved.append(
                {
                    **{k: prior[k] for k in ("k", "o", "t", "home", "after", "gap")},
                    "scheme": scheme,
                    "slots": slots(selected),
                    "size": size,
                    "pair": int(ok),
                    "resolved": int(resolved),
                    "actions": printed,
                }
            )
        done += 1
        if done % 12 == 0:
            print(done, len(saved), sum(r["pair"] for r in saved), winners, flush=True)
    assert done == 97
    write(folder / f"gate_min_{n}.tsv", saved)
    print("by group", Counter((r["scheme"], r["slots"]) for r in saved if r["resolved"]).most_common(10))
    print("total", len(saved), sum(r["pair"] for r in saved), winners, flush=True)
    if winners:
        print(next(r for r in saved if r["resolved"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--count", type=int, choices=(0, 3, 4), default=3)
    args = parser.parse_args()
    run(args.out, args.count)
