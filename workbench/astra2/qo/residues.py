"""Enumerate row and input requirements without fixing a physical copy at each turn."""

import numpy as np
from common import write
from herbal import START
from common import output
from compact import available
from herbal_controls import setup
from herbal_controls import PHRASE
from collections import defaultdict

UNITS = tuple(sorted({w for i in range(17) for _, _, w in available(0, -1, i)}))
MARK = START % 17


def possible():
    result = defaultdict(set)
    for off in range(17):
        for i in range(17):
            for r, k, w in available(0, off, i):
                result[off, w].add(i)
    return {key: tuple(sorted(values)) for key, values in result.items()}


def patterns(home, routes, legal):
    assigned = {}
    digit = {}
    used = {}
    shown = {}

    def walk(path, index, state):
        if path == len(routes):
            yield dict(assigned), dict(used)
            return
        msg, units = routes[path]
        if index == len(msg):
            yield from walk(path + 1, 0, MARK)
            return
        c = msg[index]
        unit = units[index]
        if unit.startswith("q"):
            unit = "q"
        off = (state - home) % 17
        for i in legal.get((off, unit), ()):
            if digit.get(i, c) != c or assigned.get(c, i) != i:
                continue
            if used.get((off, i), unit) != unit or shown.get((off, unit), i) != i:
                continue
            bind = c not in assigned
            place = (off, i) not in used
            if bind:
                assigned[c] = i
                digit[i] = c
            if place:
                used[off, i] = unit
                shown[off, unit] = i
            yield from walk(path, index + 1, (off + i) % 17)
            if bind:
                del assigned[c], digit[i]
            if place:
                del used[off, i], shown[off, unit]

    yield from walk(0, 0, MARK)


def alphabets():
    options = {i: {UNITS.index(w) for _, _, w in available(0, -1, i)} for i in range(17)}
    labels = [None] * 17

    def visit(waiting, seen):
        if not waiting:
            yield tuple(labels)
            return
        k = min(sorted(waiting), key=lambda j: len(options[j] - seen))
        for w in sorted(options[k] - seen):
            labels[k] = w
            yield from visit(waiting - {k}, seen | {w})

    return np.array(sorted(visit(set(range(17)), set())), dtype=np.int16)


def lower(used, cards, owners):
    rows = defaultdict(dict)
    for (off, i), u in used.items():
        if u != "q":
            rows[off][i] = UNITS.index(u)
    score = np.zeros(len(cards), dtype=np.int16)
    for off, terms in rows.items():
        free = (MARK - off) % 17
        indices = tuple(terms)
        for i, n in terms.items():
            score += cards[:, i] != n
            old = owners[:, n]
            extra = old != free
            for k in indices:
                extra &= old != k
            score += extra
    return score, rows


def run(directory):
    cards = alphabets()
    assert cards.shape == (6785, 17)
    owners = np.argsort(cards, axis=1)
    legal = possible()
    routes = setup(PHRASE)
    results, summary = [], []
    for h in range(17):
        count = 0
        distinct = set()
        for perm, used in patterns(h, routes, legal):
            signature = tuple(sorted(perm.items()))
            assert signature not in distinct
            distinct.add(signature)
            count += 1
            floor, rows = lower(used, cards, owners)
            results.append(
                {
                    "home": h + 1,
                    "inputs": "".join(sorted(perm)),
                    "digits": " ".join(str(perm[c] + 1) for c in sorted(perm)),
                    "rows": len(rows),
                    "smallest": int(floor.min()),
                    "ties": int((floor == floor.min()).sum()),
                }
            )
        summary.append({"home": h + 1, "orders": count})
        print(h + 1, count, flush=True)
    write(directory / "residues.tsv", results)
    write(directory / "residues_homes.tsv", summary)


if __name__ == "__main__":
    run(output(__doc__))
