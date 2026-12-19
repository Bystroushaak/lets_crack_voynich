"""Minimize the number of printed corrections for the selected 17-contact demonstration."""

import numpy as np
from herbal import ALL
from common import write
from herbal import START
from herbal import first
from common import output
from herbal import Writer
from herbal import verify
from alphabet import under
from scipy.optimize import milp
from herbal_controls import setup
from scipy.optimize import Bounds
from herbal_controls import PHRASE
from collections import defaultdict
from scipy.sparse import coo_matrix
from herbal_controls import half_rule
from scipy.optimize import LinearConstraint

MESSAGE = "r" + PHRASE
TEXT = "qokeedyqokeedyqotey"
STATE = 41


def reference():
    key, _progress = first(setup(PHRASE))
    writer = half_rule(key)
    assert writer.home == 3
    assert writer.joined(MESSAGE, STATE) == TEXT
    return writer


def fixed(writer):
    pins = defaultdict(dict)
    for row in writer.trace(MESSAGE, STATE):
        s = (row["before"] - 1) % 17
        i = row["primary"] - 1
        r = row["ring"]
        w = row["wrote"]
        j = (row["after"] if r == 1 else row["spoke"]) - 1
        cell = (r, j, "q" if w.startswith("q") else w)
        assert pins[s].setdefault(i, cell) == cell
    return pins


def available(h, s, i):
    target = (s + i - h) % 17
    if s >= 0 and target == START % 17:
        yield (1, START, "q")
        return
    for ring in ((3, 4) if s < 0 else (3, 4, 1)):
        for position in range(target if ring == 1 else i, 68, 17):
            unit = under(position, ring)
            if unit and unit not in ("a", "q"):
                yield ring, position, unit


def best(writer):
    pinned = fixed(writer)
    index = {}
    eq = []
    constraints = []

    def bit(key):
        return index.setdefault(key, len(index))

    def row(coeffs, minimum, maximum):
        eq.append((minimum, maximum))
        constraints.extend((len(eq) - 1, k, v) for k, v in coeffs.items())

    states = [-1] + sorted(pinned)
    penalties = []
    for s in states:
        symbols = defaultdict(list)
        for i in range(17):
            menu = list(available(writer.home, s, i))
            if s >= 0 and i in pinned[s]:
                assert pinned[s][i] in menu
                menu = [pinned[s][i]]
            ids = []
            for contact in menu:
                j = bit((s, i, contact))
                symbols[contact[2]].append(j)
                ids.append(j)
            row({j: 1 for j in ids}, 1, 1)
            if s >= 0 and menu[0][2] != "q":
                charge = bit(("repair", s, i))
                penalties.append(charge)
                for contact in available(writer.home, -1, i):
                    coeffs = {index[-1, i, contact]: 1, charge: -1}
                    if contact in menu:
                        coeffs[index[s, i, contact]] = -1
                    row(coeffs, -np.inf, 0)
        for group in symbols.values():
            if len(group) > 1:
                row({j: 1 for j in group}, 0, 1)

    m = len(index)
    objective = np.zeros(m)
    objective[penalties] = 1
    r, c, v = zip(*constraints)
    lo, hi = zip(*eq)
    matrix = coo_matrix((v, (r, c)), shape=(len(eq), m)).tocsc()
    options = {"mip_rel_gap": 0, "time_limit": 50, "threads": 1}
    sol = milp(
        objective,
        integrality=np.ones(m),
        bounds=Bounds(0, 1),
        constraints=LinearConstraint(matrix, lo, hi),
        options=options,
    )
    assert sol.success and np.isclose(sol.fun, sol.mip_dual_bound), sol.message
    print(m, len(eq), "optimum", sol.fun, "bound", sol.mip_dual_bound, flush=True)
    table = defaultdict(dict)
    for (s, i, contact), j in index.items():
        if s != "repair" and sol.x[j] > 0.5:
            table[s][i] = contact
    defaults = table[-1]
    changes = {(s, i): w for s in states[1:] for i, w in table[s].items() if w[2] != "q" and defaults[i] != w}
    assert len(changes) == round(sol.fun)
    return defaults, changes


def expand(base, defaults, changes):
    rows = {}
    h = base.home
    keys = {v: k for k, v in base.perm.items()}
    for s in sorted(ALL):
        row = {}
        for i in range(17):
            if (s + i - h - START) % 17 == 0:
                contact = (1, START, "q")
            else:
                contact = changes.get((s % 17, i), defaults[i])
            r, k, w = contact
            assert contact in available(h, s % 17, i)
            p = (k + h - s) % 68 if r == 1 else k
            j = (s + p - h) % 68
            assert i == p % 17
            if w == "q":
                w = "qo" if p < 34 else "q"
            row[i] = (p, j, w)
            yield {
                "state": s + 1,
                "row": s % 17 + 1,
                "input": keys[i],
                "position": i + 1,
                "inner": p + 1,
                "outer": j + 1,
                "ring": r,
                "wrote": w,
            }
        rows[s] = row
    yield Writer(h, base.perm, rows, len(changes))


def card(key, defaults, changes):
    for (state, i), value in [*(((-1, i), p) for i, p in defaults.items()), *sorted(changes.items())]:
        r, k, w = value
        yield {
            "row": state + 1,
            "letter": next(c for c, n in key.perm.items() if n == i),
            "position": i + 1,
            "ring": r,
            "spoke": k + 1,
            "unit": w,
        }


def run(directory):
    base = reference()
    defaults, changes = best(base)
    print(defaults, changes, flush=True)
    table = list(expand(base, defaults, changes))
    writer = table.pop()
    verify(writer, setup(PHRASE))
    trace = list(writer.trace(MESSAGE, STATE))
    assert trace == list(base.trace(MESSAGE, STATE))
    assert writer.joined(MESSAGE, STATE) == TEXT
    assert writer.inverse(TEXT, STATE) == MESSAGE
    assert writer.joined("sucuseiuscum") == "keedyqokeedy"
    assert writer.inverse("keedyqokeedy") == "sucuseiuscum"
    print("verified", len(table), "entries and", len(trace), "pinned moves")
    write(directory / "card.tsv", card(writer, defaults, changes))
    write(directory / "compact.tsv", table)
    write(directory / "sucus.tsv", trace)
    print(
        "whole phrase",
        [
            (s + 1, writer.joined("detur" + PHRASE + "ere", s))
            for s in sorted(ALL)
            if TEXT in writer.joined("detur" + PHRASE + "ere", s)
        ],
    )


if __name__ == "__main__":
    run(output(__doc__))
