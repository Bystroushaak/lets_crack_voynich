"""Check other inputs against the same physical family with a budget of 22 corrections."""

import csv
import numpy as np
from common import write
from compact import TEXT
from herbal import NAMES
from herbal import START
from sparse import SLOTS
from sparse import price
from common import output
from herbal import Writer
from sparse import LABELS
from compact import expand
from residues import lower
from itertools import islice
from compact import available
from itertools import product
from residues import patterns
from residues import possible
from residues import alphabets
from functools import lru_cache
from sparse import count_repairs
from herbal_controls import setup
from scipy.optimize import linear_sum_assignment


@lru_cache(None)
def locations(offset, k, w):
    return tuple(c for c in available(0, offset, k) if c[2] == w)


def half(message, perm, used, h):
    cells = [(offset, i) for (offset, i), w in used.items() if w != "q"]
    choices = [locations(off, i, used[off, i]) for off, i in cells]
    for selected in product(*choices):
        fixed = dict(zip(cells, selected))
        state = START
        for index, c in enumerate(message):
            off = (state - h) % 17
            k = perm[c]
            if index in (5, 12):
                p = (START - state + h) % 68
                assert p % 17 == k
                if (p < 34) != (index == 12):
                    break
                state = START
            else:
                r, v, _w = fixed[off, k]
                state = v if r == 1 else (state + v - h) % 68
        else:
            return fixed
    return None


def fill(message, h, perm, card, pins, matrices):
    defaults = {}
    for i, w in enumerate(card):
        prescribed = [v for (off, k), v in pins.items() if k == i and v[2] == LABELS[w] and v[0] != 1]
        defaults[i] = prescribed[0] if prescribed else locations(-1, i, LABELS[w])[0]
    changes = {}
    for off, matrix in matrices.items():
        costs = matrix.copy()
        costs[SLOTS, card] -= 1
        _, chosen = linear_sum_assignment(costs)
        for i, j in enumerate(chosen):
            w = LABELS[j]
            if w == "q":
                continue
            if (off, i) in pins:
                action = pins[off, i]
                assert action[2] == w
            elif w == LABELS[card[i]]:
                continue
            else:
                action = locations(off, i, w)[0]
            if action != defaults[i]:
                changes[(off + h) % 17, i] = action
    if len(changes) > 22:
        return None
    free = iter(sorted(set(range(17)) - set(perm.values())))
    names = {c: perm[c] if c in perm else next(free) for c in NAMES}
    guide = Writer(h, names, {}, 0)
    full = list(expand(guide, defaults, changes))
    trial = full.pop()
    assert len(full) == 1156
    for row in trial.table.values():
        words = [w for p, j, w in row.values()]
        assert len(set(words)) == 17 and sum(s.startswith("q") for s in words) == 1
    assert trial.joined(message) == TEXT[2:]
    assert trial.inverse(TEXT[2:]) == message
    return {
        "home": h + 1,
        "alphabet": "".join(sorted(NAMES, key=names.get)),
        "repairs": len(changes),
        "default": " ".join(f"{r}.{p+1}" for r, p, w in defaults.values()),
        "edits": " ".join(f"{s+1}.{i+1}.{r}.{p+1}" for (s, i), (r, p, w) in sorted(changes.items())),
    }


def candidates(message, legal):
    for h in range(17):
        yield from ((h, x, y) for x, y in patterns(h, setup(message), legal))


def evaluate(message, legal, cards, owners):
    extension = None
    seen = 0
    first = False
    for order, (home, perm, used) in enumerate(islice(candidates(message, legal), 64), 1):
        seen = order
        for h in range(home, 68, 17):
            pins = half(message, perm, used, h)
            if pins is not None:
                break
        else:
            continue
        limit = 48 if first else 1024
        first = True
        floor, rows = lower(used, cards, owners)
        if floor.min() > 22:
            continue
        matrices = {s: price(s, p) for s, p in rows.items()}
        for rank, i in enumerate(np.argsort(floor, kind="stable")[:limit], 1):
            if floor[i] > 22:
                break
            total = 0
            for m in matrices.values():
                total += count_repairs(m, cards[i])
                if total > 22:
                    break
            if total > 22:
                continue
            assignment = fill(message, h, perm, cards[i], pins, matrices)
            if assignment:
                result = dict(order=order, rank=rank, **assignment)
                if rank <= 48:
                    return result
                extension = result
                break
    if extension:
        return extension
    return {"order": seen, "rank": 0, "home": 0, "alphabet": "", "repairs": -1, "default": "", "edits": ""}


def run(directory):
    cards = alphabets()
    owners = np.argsort(cards, axis=1)
    legal = possible()
    with (directory / "herbal_controls.tsv").open() as handle:
        raw = list(csv.DictReader(handle, delimiter="\t"))
    results = []
    for i, r in enumerate(raw):
        hit = evaluate(r["text"], legal, cards, owners)
        if not i:
            print("selected", hit, flush=True)
            assert hit["home"] and hit["repairs"] == 22
        results.append(dict(id=i, mode=r["mode"], text=r["text"], **hit))
        if i % 50 == 0:
            print(i, sum(x["home"] > 0 for x in results), flush=True)
    write(directory / "card_controls.tsv", results)
    table = []
    for mode in ("selected", "permuted", "excerpt"):
        panel = [v for v in results if v["mode"] == mode]
        table.append(
            {
                "mode": mode,
                "total": len(panel),
                "early": sum(0 < v["rank"] <= 48 for v in panel),
                "fits": sum(v["home"] > 0 for v in panel),
                "cheaper": sum(0 <= v["repairs"] < 22 for v in panel),
                "fewest": min(v["repairs"] for v in panel if v["repairs"] >= 0),
            }
        )
    print(table, flush=True)
    write(directory / "card_ease.tsv", table)


if __name__ == "__main__":
    run(output(__doc__))
