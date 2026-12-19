"""Check the repair cost across all residue assignments for the selected cuts and filled input."""

import csv
import numpy as np
from herbal import ALL
from herbal import CORE
from common import write
from compact import TEXT
from herbal import START
from herbal import check
from herbal import first
from common import output
from residues import MARK
from residues import UNITS
from residues import lower
from compact import available
from compact import reference
from itertools import product
from residues import patterns
from residues import possible
from residues import alphabets
from herbal_controls import setup
from herbal_controls import PHRASE
from itertools import combinations
from scipy.optimize import linear_sum_assignment

LABELS = UNITS + ("am", "q")
SLOTS = np.arange(17)


def price(off, pins):
    costs = np.full((17, len(LABELS)), 100, dtype=int)
    positions = [[(r, k, w) for r, k, w in available(0, off, i)] for i in SLOTS]
    for i, contacts in enumerate(positions):
        for r, k, w in contacts:
            j = LABELS.index(w)
            if pins.get(i, j) == j:
                costs[i, j] = int(w != "q")
    return costs


def count_repairs(matrix, card):
    costs = matrix.copy()
    costs[SLOTS, card] -= 1
    r, c = linear_sum_assignment(costs)
    score = costs[r, c]
    return int(sum(score)) if score.max() < 50 else 1000


def optimize(used, cards, owners):
    floor, rows = lower(used, cards, owners)
    costs = [price(off, pins) for off, pins in rows.items()]
    winner = 1000
    chosen = 0
    tried = 0
    for j in np.argsort(floor, kind="stable"):
        if floor[j] >= winner:
            break
        tried += 1
        score = sum(count_repairs(matrix, cards[j]) for matrix in costs)
        assert score >= floor[j]
        if score < winner:
            chosen = int(j)
            winner = score
    return {"bound": int(floor.min()), "optimum": winner, "checked": tried, "card": chosen}


def physical(perm, used, h):
    cells = [(offset, i) for (offset, i), w in used.items() if w != "q"]
    choices = []
    for off, i in cells:
        choices.append([p for p in available(0, off, i) if p[2] == used[off, i]])
    for selected in product(*choices):
        fixed = dict(zip(cells, selected))
        state = START
        text = ""
        for c in PHRASE:
            off = (state - h) % 17
            k = perm[c]
            if (off + k) % 17 == MARK:
                p = (START - state + h) % 68
                state = START
                text += "qo" if p < 34 else "q"
            else:
                r, v, w = fixed[off, k]
                state = v if r == 1 else (state + v - h) % 68
                text += w
        yield text, selected


def crosscheck(directory):
    case = reference()
    marker = case.joined("r" + PHRASE, 41)
    assert marker == TEXT
    left = []
    for state in sorted(ALL):
        for r, p, w in available(case.home, state % 17, case.perm["u"]):
            if w == "y":
                after = p if r == 1 else (state + p - case.home) % 68
                if (after + case.perm["r"] - case.home - START) % 17 == 0:
                    left.append((state, r, p))
    assert not left
    last = list(case.trace("r" + PHRASE, 41))[-1]["after"] - 1
    required = (START - last + case.home) % 17
    assert required != case.perm["e"]
    print("flanks", len(left), "left moves, next q would require", required + 1, "rather than", case.perm["e"] + 1)
    with (directory / "card.tsv").open() as handle:
        card = list(csv.DictReader(handle, delimiter="\t"))
    changed = [r for r in card if r["row"] != "0"]
    used = {((r["before"] - 1) % 17 + 1, r["letter"]) for r in case.trace("r" + PHRASE, 41)}
    print("repairs", len(changed), "directly used", sum((int(r["row"]), r["letter"]) in used for r in changed))


def run(directory):
    check()
    crosscheck(directory)
    legal = possible()
    cards = alphabets()
    owners = np.argsort(cards, axis=1)
    scores = []
    for h in range(17):
        for perm, used in patterns(h, setup(PHRASE), legal):
            v = optimize(used, cards, owners)
            for actual in range(h, 68, 17):
                fits = [text for text, _ in physical(perm, used, actual)]
                n = fits.count(TEXT[2:])
                scores.append(
                    dict(
                        home=actual + 1,
                        letters="".join(sorted(perm)),
                        slots=" ".join(str(perm[c] + 1) for c in sorted(perm)),
                        **v,
                        paths=len(fits),
                        right_half=n,
                    )
                )
            print(perm, v, flush=True)
    write(directory / "sparse.tsv", scores)
    tests = []
    for k in (1, 2, 3):
        tests.extend(combinations(CORE, k))
    for k in range(1, 5):
        tests.append(CORE[:2] + ((CORE[-1][0][:k], CORE[-1][1][:k]),))
    results = []
    for trial in tests:
        count = sum(1 for h in range(17) for _ in patterns(h, trial, legal))
        fit, details = first(trial)
        assert count > 0 or not fit
        results.append(
            {
                "words": " ".join(w for w, x in trial),
                "residues": count,
                "universal": int(bool(fit)),
                "home": fit.home + 1 if fit else 0,
                "checked": len(details),
            }
        )
    write(directory / "detur.tsv", results)
    print("cheapest lower bound among paths with correct halves", min(r["optimum"] for r in scores if r["right_half"]))


if __name__ == "__main__":
    run(output(__doc__))
