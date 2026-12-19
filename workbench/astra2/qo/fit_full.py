"""
Complete the surviving whole-line trails with one inner default per letter.
"""

import warnings
import numpy as np
from read68 import slot
from common import write
from read68 import cycle
from common import output
from read68 import LETTERS
from scot_key import trial
from scot_key import common
from scot_key import unpack
from functools import lru_cache
from scipy.optimize import milp
from anchor_spokes import PIECES
from bodies_next import read_tsv
from scipy.optimize import Bounds
from scipy.sparse import coo_array
from collections import defaultdict
from scipy.optimize import LinearConstraint

HABENT = 26
ITEM = 2


def alphabet(row):
    h, key, _, _ = unpack(row)
    known = {slot(h + d): c for c, d in key.items()}
    unknown = iter(sorted(set(LETTERS) - set(key)))
    return "".join(known[i] if i in known else next(unknown) for i in range(1, 18))


@lru_cache(None)
def inner(k):
    return tuple(
        sorted((p + 1, r, w) for w in PIECES if w.isalpha() for r, p in PIECES[w] if r != 1 and p % 17 == k - 1)
    )


@lru_cache(None)
def outer(k, q):
    return tuple(
        sorted(
            (cycle(j + 1 + q - 53), 1, w)
            for w in PIECES
            if w.isalpha() and w[0] != "q"
            for r, j in PIECES[w]
            if r == 1 and slot(j + 1 + q - 53) == k
        )
    )


def compatible(cells):
    for i, (_, _, u) in cells.items():
        for j, (_, _, v) in cells.items():
            if i < j and common(u, v):
                return False
    return True


def pins(path, absolute=False):
    locked = defaultdict(dict)
    commands = {}
    for s, h, c, p, r, w, j, nxt in path:
        q = cycle(53 + h - s)
        state = (s, h) if absolute else q
        k = slot(p)
        assert locked[state].setdefault(k, (p, r, w)) == (p, r, w)
        if k == slot(q):
            action = w if w.startswith("q") else "-"
            assert commands.setdefault(state, action) == action
        assert compatible(locked[state])
    for state, body in locked.items():
        q = cycle(53 + state[1] - state[0]) if absolute else state
        k = slot(q)
        if k not in body:
            body[k] = (q, 1, "qo")
    return dict(locked), commands


def objective(locked, k, option):
    count = 0
    for marks in locked.values():
        if k in marks:
            if marks[k][-1][0] != "q" and option != marks[k]:
                count += 1
        elif any(common(option[2], v[2]) for v in marks.values()):
            count += 1
    return count


def select(available):
    """
    Choose one mark per slot. Every root to leaf path in the spelling trie has capacity one.
    """
    flat = [(k, m, score) for k, options in available.items() for m, score in options]
    keys = sorted(available)
    vocab = {m[2] for i, m, s in flat}
    leaves = sorted(u for u in vocab if not any(w != u and w.startswith(u) for w in vocab))
    rows = []
    cols = []
    for j, (k, (_, _, word), score) in enumerate(flat):
        rows.append(keys.index(k))
        cols.append(j)
        for i, u in enumerate(leaves, len(keys)):
            if u.startswith(word):
                rows.append(i)
                cols.append(j)
    n = len(flat)
    size = len(keys) + len(leaves)
    a = coo_array((np.ones(len(cols)), (rows, cols)), shape=(size, n)).tocsc()
    low = np.zeros(size)
    low[: len(keys)] = 1
    goal = np.array([cost for _, _, cost in flat])
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Unrecognized options detected.*")
        sol = milp(
            goal,
            integrality=np.ones(n),
            constraints=LinearConstraint(a, low, 1),
            bounds=Bounds(0, 1),
            options={"threads": 1, "mip_rel_gap": 0.0},
        )
    if not sol.success:
        raise ValueError(sol.message)
    result = {k: m for i, (k, m, s) in enumerate(flat) if sol.x[i] > 0.5}
    assert sorted(result) == keys and compatible(result)
    return result


def base(locked):
    pool = {}
    for k in range(1, 18):
        pool[k] = [(m, objective(locked, k, m) * 1_000_000 + 1000 * len(m[-1]) + m[0]) for m in inner(k)]
    default = select(pool)
    return default, sum(objective(locked, k, m) for k, m in default.items())


def line(q, default, pinned):
    active = default | pinned
    if compatible(active):
        return active
    pool = {}
    for k in range(1, 18):
        if k in pinned:
            pool[k] = [(pinned[k], 0)]
        else:
            pool[k] = [
                (m, int(m != default[k]) * 1_000_000 + 1000 * len(m[2]) + 100 * int(m[1] == 1) + m[0])
                for m in inner(k) + outer(k, q)
            ]
    return select(pool)


def fill(default, locked, absolute=False):
    extra = {}
    for state, marks in sorted(locked.items()):
        q = cycle(53 + state[1] - state[0]) if absolute else state
        active = line(q, default, marks)
        for k, m in active.items():
            if m != default[k] and m[2][0] != "q":
                extra[state, k] = m
    return extra


def test(row, mode, absolute=False):
    rule = "absolute" if absolute else "prefix"
    path = trial(row, mode, rule)
    assert path
    locked, commands = pins(path, absolute)
    default, n = base(locked)
    extra = fill(default, locked, absolute)
    assert len(extra) >= n
    return path, commands, default, n, extra


def card(folder, index=HABENT, mode="same", absolute=False):
    row = read_tsv(folder / "scot_shift_paths.tsv")[index - 1]
    path, commands, default, n, extra = test(row, mode, absolute)
    labels = alphabet(row)
    name = "item" if index == ITEM else "habent"
    print(name, row["source"], labels, "start", path[0][:2], "minimum", n, "edits", len(extra), flush=True)
    elements = []
    for k, (p, r, w) in default.items():
        elements.append({"state": "*", "letter": labels[k - 1], "place": k, "p": p, "ring": r, "mark": w})
    for (state, k), (p, r, w) in extra.items():
        elements.append({"state": state, "letter": labels[k - 1], "place": k, "p": p, "ring": r, "mark": w})
    for state, w in commands.items():
        if w == "qo":
            continue
        q = cycle(53 + state[1] - state[0]) if absolute else state
        k = slot(q)
        elements.append({"state": state, "letter": labels[k - 1], "place": k, "p": q, "ring": 1, "mark": w})
    write(folder / (name + "_card.tsv"), elements)
    return row, path, commands, default, n, extra


def run(folder):
    card(folder)
    card(folder, ITEM, "same", True)


if __name__ == "__main__":
    run(output(__doc__))
