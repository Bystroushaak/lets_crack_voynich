"""Check the fast f78r feasibility test against the literal four-copy solver."""

from common import write
from common import output
from random import Random
from steps_fast import find
from steps_fast import KINDS
from audit78 import positives
from itertools import product
from anchor_spokes import tree
from audit78 import program_for
from collections import Counter
from anchor_spokes import PLANTS
from anchor_spokes import family
from anchor_spokes import traces
from mixed_k_check import reduced
from anchor_spokes import physical


def random_case(rng):
    for _ in range(500):
        trails = []
        for _ in range(rng.randint(1, 3)):
            start = rng.choice(("K", "Q"))
            length = rng.randint(1, 4)
            labels = [rng.choice([x for x in KINDS if family(x) not in ("K", "Q")]) for _ in range(length - 1)]
            labels.append(rng.choice([x for x in KINDS if labels or family(x) != start]))
            inputs = "".join(rng.choices("abdegiosu", k=length))
            trails.append((start, inputs, tuple(labels)))
        if tree(trails):
            return trails
    raise AssertionError("no valid random example")


def run(directory):
    rng = Random(170078)
    cases = [random_case(rng) for _ in range(200)]
    cases.append(traces("k", ("e", "d", "y"), PLANTS[0]))
    for rec in positives(directory):
        paths = program_for(rec)
        cases.extend([paths[:2], paths[:4], paths[-4:]])
        assert reduced(paths)
        assert find(paths, False)
        if int(rec["forced_home"]):
            assert find(paths, True)
    items = []
    for i, paths in enumerate(cases):
        for fixed, forced in product((False, True), repeat=2):
            residue = 1 if i == 200 else 5 if i >= 201 else rng.randrange(17)
            result = physical(paths, 17, forced, range(residue, 68, 17), fixed)
            got = find(paths, forced, fixed, residue)
            assert bool(result) == bool(got), (paths, residue, forced, fixed, result, got)
            assert not got or reduced(paths)
            items.append(
                {
                    "case": i,
                    "residue": residue,
                    "fixed": int(fixed),
                    "forced": int(forced),
                    "direct": result,
                    "compiled": got,
                }
            )
    print("Verified", len(items), Counter((r["fixed"], r["forced"], bool(r["compiled"])) for r in items))
    write(directory / "spoke_checks.tsv", items)


if __name__ == "__main__":
    run(output(__doc__))
