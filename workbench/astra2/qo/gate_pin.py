"""
Resolve label freedom for the one-home wheel independently of the f66r example.
"""

import tempfile
import numpy as np
from common import write
from one_home import RIM
from common import output
from gate_joint import ANY
from one_home import SIGNS
from gate_joint import FULL
from gate_joint import Lift
from gate_joint import Test
from gate_joint import make
from one_home import LABELS
from gate_joint import cases
from gate_joint import query
from gate_transfer import IT
from gate_transfer import RF
from zero_words import split
from gate_joint import binary
from one_home import COMMANDS
from read_gate import SPECIAL
from gate_transfer import LINE
from collections import Counter
from functools import lru_cache
from gate_joint import physical
from gate_joint import sequences
from gate_refit import partitions
from gate_joint import compile_all
from itertools import combinations


class Context:
    def __init__(self, f, folder):
        k, row, d = next(t for t in cases(folder, False) if t[0].row == 66)
        self.key = Lift(tuple(RIM[j - 1] for j in row), 11, 11, 0)
        self.samples = sequences(folder, False)
        self.ix, self.allowed, valid, matrix = compile_all(Test(k, row), d, self.samples)
        self.table = make(self.key, 50, valid, matrix)
        self.binary = f
        self.witness = lru_cache(12000)(self.find)

    def solve(self, fixed, maps=ANY):
        if not fixed:
            return query(self.binary, self.ix, self.table, self.allowed, maps)
        n = len(fixed)
        tail = np.full((2 * n, 4), -1, dtype=np.int8)
        for i, (p, m) in enumerate(sorted(fixed)):
            assert 1 <= p <= 68 and 0 <= m <= 3
            tail[2 * i, :] = p - 1
            tail[2 * i + 1, m] = 0
        ix = np.concatenate([self.ix, self.ix[-1] + 2 * np.arange(1, n + 1, dtype=np.int32)])
        allowed = np.concatenate([self.allowed, np.full(n, FULL, np.int32)])
        result, data = query(self.binary, ix, np.vstack((self.table, tail)), allowed, maps)
        assert not data or all(data[p - 1] == m for p, m in fixed)
        return result, data

    def find(self, fixed):
        return self.solve(fixed)[1]


def freedom(ctx, folder):
    rows = []
    offer = {}
    for j in range(1, 69):
        good = tuple(m for m in range(4) if ctx.witness(frozenset({(j, m)})))
        offer[j] = good
        assert SPECIAL.index(COMMANDS[j - 1]) in good
        assert not ctx.witness(frozenset({(j, 0), (j, 1)}))
        rows.append({"top": j, "commands": " ".join(SPECIAL[m] for m in good), "selected": COMMANDS[j - 1]})
    write(folder / "gate_pin.tsv", rows)
    print("Fixed", sum(len(v) == 1 for v in offer.values()), "1,33", offer[1], offer[33], flush=True)
    return offer


def minimum(ctx, folder, offer):
    need = tuple(i for i in range(17) if not set.intersection(*(set(offer[1 + i + 17 * j]) for j in range(4))))
    remaining = sorted(set(range(17)) - set(need))
    print("Minimum split from forced labels", [i + 1 for i in need], flush=True)
    results = []
    for n in range(len(remaining) + 1):
        possible = [tuple(sorted((*need, *t))) for t in combinations(remaining, n)]
        maps = partitions(possible)
        got, key = ctx.solve((), maps)
        if got >= 0:
            s = possible[got]
            for p in (1, 33):
                for m in offer[p]:
                    where, _ = ctx.solve(((p, m),), maps)
                    results.append(
                        {
                            "count": len(s),
                            "top": p,
                            "command": SPECIAL[m],
                            "ok": int(where >= 0),
                            "example": " ".join(str(j + 1) for j in possible[where]) if where >= 0 else "",
                        }
                    )
            print("Min", results, flush=True)
            assert all(len(set(key[j::17])) == 1 for j in range(17) if j not in s)
            break
    assert results
    write(folder / "gate_pin_min.tsv", results)
    return maps


@lru_cache(None)
def move(p, w, m):
    letters = []
    if m >= 0:
        q = SPECIAL[m]
        if not w.startswith(q):
            return None
        w = w[len(q) :]
        letters.append(LABELS[(p - 1) % 17])
        p = 11
    for a in split(w):
        j = SIGNS.index(a)
        if not letters and (p - 1) % 17 == j:
            return None
        p = (p - 1 + 11 - RIM[j]) % 68 + 1
        letters.append(LABELS[j])
    return p, "".join(letters)


def paths(ctx, offer, text, top, fixed):
    if not text:
        yield top, fixed, ()
        return
    w = text[0]
    if w == "/":
        yield from paths(ctx, offer, text[1:], (top - 19) % 68 + 1, fixed)
        return
    trial = offer[top] if w.startswith("q") else (-1,)
    known = dict(fixed)
    for m in trial:
        if m >= 0 and top in known and m != known[top]:
            continue
        answer = move(top, w, m)
        if not answer:
            continue
        pos, word = answer
        need = fixed if m < 0 else fixed | {(top, m)}
        if need != fixed and not ctx.witness(need):
            continue
        for end, pins, body in paths(ctx, offer, text[1:], pos, need):
            yield end, pins, ((top, m, word), *body)


def both(ctx, folder, offer, maps):
    rows = []
    for start in range(1, 69):
        for end, pins, prior in paths(ctx, offer, LINE + ("/",), start, frozenset()):
            for u, extra, first in paths(ctx, offer, RF, end, pins):
                for v, full, second in paths(ctx, offer, IT, end, extra):
                    digits = ctx.witness(full)
                    cmd = tuple(SPECIAL[a] for a in digits)
                    for text, reading in ((RF, first), (IT, second)):
                        slots = physical(ctx.key, 50, cmd, (LINE, text), start)
                        assert slots
                        assert tuple("".join(LABELS[t - 1] for t in w) for group in slots for w in group) == tuple(
                            t[2] for t in prior + reading
                        )
                    rows.append(
                        {
                            "start": start,
                            "line55": end,
                            "rf": first[4][0],
                            "rf_word": first[4][2],
                            "it": second[4][0],
                            "it_word": second[4][2],
                            "end_rf": u,
                            "end_it": v,
                            "pins": " ".join(f"{p}={SPECIAL[m]}" for p, m in sorted(full)),
                        }
                    )
    small = Counter()
    for r in rows:
        forced = tuple((int(v.split("=")[0]), SPECIAL.index(v.split("=")[1])) for v in r["pins"].split())
        where, digits = ctx.solve(forced, maps)
        r["minimum"] = int(where >= 0)
        if where >= 0:
            small[r["rf_word"], r["it_word"]] += 1
            for alt in (RF, IT):
                assert physical(ctx.key, 50, tuple(SPECIAL[a] for a in digits), (LINE, alt), r["start"])
    print("Minimum projections", small, len({r["start"] for r in rows if r["minimum"]}), flush=True)
    print("Printed split count", sum(len(set(COMMANDS[j::17])) > 1 for j in range(17)), flush=True)
    report = Counter((r["rf_word"], r["it_word"]) for r in rows)
    print("Joint paths", len(rows), "starts", len({r["start"] for r in rows}), "labels", report, flush=True)
    write(folder / "gate_pin_pairs.tsv", rows)
    ctx.witness.cache_clear()


def run(folder):
    with tempfile.TemporaryDirectory() as root:
        ctx = Context(binary(root), folder)
        offer = freedom(ctx, folder)
        maps = minimum(ctx, folder, offer)
        both(ctx, folder, offer, maps)


if __name__ == "__main__":
    run(output(__doc__))
