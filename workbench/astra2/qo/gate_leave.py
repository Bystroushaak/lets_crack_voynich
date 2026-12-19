"""
Remove f88r.27. Refit all minimum readers in the same 128 rotation classes.
Check the longer panels with a fully independent cut at every position.
"""

import random
import argparse
from common import write
from pathlib import Path
from gate_172 import load
from gate_copy import BASE
from gate_copy import SEED
from gate_copy import arms
from gate_copy import lift
from gate_cuts import card
from gate_few import slots
from zero_words import ABC
from common import capacity
from gate_copy import model
from gate_copy import paper
from gate_copy import plans
from gate_cuts import deals
from gate_copy import copies
from gate_cuts import screen
from gate_whole import exact
from gate_chain import groups
from gate_copy import as_list
from gate_cuts import project
from gate_extend import FIRST
from itertools import product
from read_gate import SPECIAL
from gate_chain import compact
from gate_cuts import feasible
from gate_cuts import identity
from gate_min import condensed
from gate_min import translate
from collections import Counter
from gate_cuts import formulate
from zero_words import consensus
from gate_chain import pair_rules
from gate_min import reduce_paths
from gate_chain import transitions
from itertools import combinations

OMIT = "f88r.27"
SPECIALS = ("fp", "alternate", "across")
ALL_SLOTS = tuple(range(17))


def details(key):
    return {**{t: key.row[ABC.index(t)] for t in ("k", "o", "t")}, "home": key.home, "after": key.after, "gap": key.gap}


def panel(folder, places, name):
    known = {(r["locus"], r["position"]) for g in capacity.runs(consensus()) for r in g[1:]}
    chains = groups(folder, name, known)
    paths = [tuple(transitions(FIRST, places, s) for s in g) for g in chains]
    assert all(len(p) == len(g) for g, p in zip(chains, paths, strict=True))
    return chains, paths


def lifted(places, chains, paths):
    previous = None
    for key in copies(places):
        if key.after != BASE:
            continue
        if key.row != previous:
            previous = key.row
            prepared = plans(previous, chains, paths)
        routes = lift(key, prepared)
        assert all(r == paper(key, g) for r, g in zip(routes[:3], chains[:3], strict=True))
        yield key, routes


def choices_for_test(path, values):
    out = []
    for a, b, c in product(range(4), repeat=3):
        if a not in values or min(path[0][a], path[1][b], path[2][c]) < 0:
            continue
        if b == values[path[0][a]] and c == values[path[1][b]]:
            move = tuple(SPECIAL[x] for x in (a, b, c))
            out.append(".".join(move))
    assert bool(out) == bool(arms(path, values))
    return out


def allowed(cnf, n):
    for group in combinations(ALL_SLOTS, n):
        skip = sum(15 << (4 * k) for k in group)
        hit = model(tuple(c for c in cnf if not c & skip), 17)
        if hit:
            yield group


def selected(places, chains, paths, index, combos):
    found = []
    cards = []
    hits = Counter()
    for number, (key, routes) in enumerate(lifted(places, chains, paths), 1):
        if number % 16 == 0:
            print("lifts", number, "models", len(cards), flush=True)
        excluded = routes[index]
        sample = routes[:index] + routes[index + 1 :]
        short = reduce_paths(sample)
        clauses = formulate(short, 68)
        # Equating some commands can only restrict a free 68-position table.
        if not feasible(clauses, 68):
            continue
        for kind, g in combos:
            image = identity(g, kind)
            size = max(image) + 1
            if not screen(project(clauses[:98], image), size):
                continue
            hits[kind] += 1
            if not screen(project(clauses[:260], image), size):
                continue
            compiled = project(clauses, image)
            if not screen(compiled, size):
                continue
            if feasible(compiled, size):
                readings = Counter()
                amount = 0
                rejected = 0
                for assignment in deals(compiled, size):
                    values = card(assignment, image)
                    if amount == 0:
                        assert all(arms(p, values) for p in sample)
                    accepted = choices_for_test(excluded, values)
                    if not accepted:
                        rejected += 1
                    readings.update(accepted)
                    amount += 1
                    cards.append(
                        {
                            **details(key),
                            "slots": slots(g),
                            "actions": " ".join(SPECIAL[q] for q in values),
                            "accept": " ".join(accepted),
                        }
                    )
                assert amount > 0
                cards[-amount:] = sorted(cards[-amount:], key=lambda row: row["actions"])
                found.append(
                    {
                        **details(key),
                        "rule": kind,
                        "slots": slots(g),
                        "N": amount,
                        "reject": rejected,
                        "readings": str(dict(readings)),
                    }
                )
    print(
        "Subsets", len(combos), "initial survivors", hits, "lift and set", len(found), "cards", len(cards), flush=True
    )
    return found, cards


def remove(folder, places, chains, paths):
    (index,) = [i for i, g in enumerate(chains) if g[0].locus == OMIT]
    assert paths[index] == ((-1, 0, 5, -1), (10, 11, 16, -1), (-1, -1, 0, -1))
    cnf = formulate(paths[:index] + paths[index + 1 :], 17)
    assert not model(cnf, 17)
    summary = []
    batches = {n: list(allowed(cnf, n)) for n in range(1, 5)}
    options = [("four", g) for batch in batches.values() for g in batch]
    # Build the independent 68-position cuts only once per physical setting.
    results, candidates = selected(places, chains, paths, index, options)
    for n, sets in batches.items():
        found = [r for r in results if len(r["slots"].split()) == n]
        cards = [r for r in candidates if len(r["slots"].split()) == n]
        summary.append(
            {
                "n": n,
                "wildcards": len(sets),
                "groups": len(found),
                "cards": len(cards),
                "accept": sum(bool(r["accept"]) for r in cards),
            }
        )
        print(summary[-1], flush=True)
        if found:
            break
    assert found
    assert all(r["accept"] == "" for r in cards) if n < 4 else sum(bool(r["accept"]) for r in cards) == 8
    write(folder / "gate_leave.tsv", summary)
    write(folder / "gate_leave_keys.tsv", found)
    write(folder / "gate_leave_cards.tsv", cards)
    print("Sample", found[0], flush=True)


def coarse(folder, places, chains, paths):
    results = []
    train = [i for i, g in enumerate(chains) if g[0].locus != OMIT]
    for key, routes in lifted(places, chains, paths):
        test = reduce_paths([routes[i] for i in train])
        pair = compact(list(pair_rules(test)))
        for rule in SPECIALS:
            image = identity(ALL_SLOTS, rule)
            assert max(image) == 33
            satisfy = bool(model(translate(pair, image), 34))
            code = exact(condensed(test, image), 34)[0] if satisfy else 0
            actions = ""
            succeeds = ""
            if code:
                values = card(code, image)
                assert all(arms(routes[i], values) for i in train)
                actions = " ".join(SPECIAL[q] for q in values)
                succeeds = int(all(arms(p, values) for p in routes))
                assert not succeeds
            results.append(
                {
                    **details(key),
                    "rule": rule,
                    "pair": int(satisfy),
                    "fit": int(bool(code)),
                    "example_pass": succeeds,
                    "actions": actions,
                }
            )
    write(folder / "gate_leave_pairs.tsv", results)
    print("Two classes", Counter(r["rule"] for r in results if r["fit"]), flush=True)


def complete(folder, places):
    saved = []
    for name in ("closed", "full"):
        chains, paths = panel(folder, places, name)
        manual = [
            (g[0].locus, i)
            for i, (g, p) in enumerate(zip(chains, paths, strict=True))
            if any(max(menu) < 0 for menu in p)
        ]
        print(name, "unreachable", manual, flush=True)
        for key, routes in lifted(places, chains, paths):
            if manual:
                assert all(any(max(menu) < 0 for menu in routes[i]) for _, i in manual)
                code = 0
            else:
                code, _, _ = exact(reduce_paths(routes), 68)
                if code:
                    assert all(arms(p, as_list(code)) for p in routes)
            values = " ".join(SPECIAL[q] for q in as_list(code)) if code else ""
            saved.append({"panel": name, **details(key), "passes": int(bool(code)), "actions": values})
        print(name, "solutions", sum(r["passes"] for r in saved if r["panel"] == name), flush=True)
    assert len(saved) == 256
    write(folder / "gate_closed.tsv", saved)


def control():
    rng = random.Random(SEED + 512)
    for n in (2, 3, 4):
        for _ in range(20):
            data = [tuple(tuple(rng.randint(-3, n - 1) for _ in range(4)) for i in range(3)) for _ in range(4)]
            for f in (0, 1, 2, 3):
                rest = data[:f] + data[f + 1 :]
                actual = {card(v, tuple(range(n))) for v in deals(formulate(rest, n), n)}
                wanted = {v for v in product(range(4), repeat=n) if all(arms(p, v) for p in rest)}
                assert actual == wanted
                assert {v for v in actual if choices_for_test(data[f], v)} == {v for v in wanted if arms(data[f], v)}
    print("240 independent deletions checked.", flush=True)


def run(folder, part="all"):
    control()
    places, chains, paths = load(folder)
    if part in ("all", "cards"):
        remove(folder, places, chains, paths)
    if part in ("all", "pairs"):
        coarse(folder, places, chains, paths)
    if part in ("all", "free"):
        complete(folder, places)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--part", choices=("all", "cards", "pairs", "free"), default="all")
    args = parser.parse_args()
    run(args.out, args.part)
