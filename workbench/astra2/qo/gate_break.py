"""
Necessary transitions at line breaks, with an independent choice of length at every q.
The reported rotation is added after the ordinary word boundary step.
"""

import random
from common import write
from common import output
from gate_copy import SEED
from gate_seam import Pair
from word_gate import card
from zero_words import ABC
from zero_words import split
from gate_extend import FIRST
from gate_rows import collect
from zero_test import mappings
from zero_words import options
from collections import Counter
from functools import lru_cache
from gate_extend import Setting
from bodies_next import read_tsv
from collections import defaultdict

ALL = frozenset(range(1, 18))


def valid(row, i):
    a = row[i]
    return (
        a.written
        and "?" not in a.written
        and not a.uncertain
        and len(a.variants) == 1
        and a.before == (" " if i else "|")
        and (i + 1 == len(row) or row[i + 1].before == " ")
        and split(a.written.removeprefix("q")) is not None
    )


def part(z, t, end):
    clean = []
    for j in range(min(len(z), len(t))):
        x = len(z) - 1 - j if end else j
        y = len(t) - 1 - j if end else j
        if not (valid(z, x) and valid(t, y) and z[x].written == t[y].written):
            break
        clean.append(z[x].written)
    return tuple(reversed(clean)) if end else tuple(clean)


def data():
    z, za = collect("zl")
    t, ta = collect("it")
    same = {}
    for line, row in z.items():
        if line not in t or any(w.part != 1 for w in row + t[line]):
            continue
        same[line] = (part(row, t[line], False), part(row, t[line], True), len(row) == len(t[line]))
    whole = {l for l, (a, b, eq) in same.items() if eq and len(a) == len(z[l])}
    joined = []
    for b, a in za.items():
        if ta.get(b) != a or a not in same or b not in same:
            continue
        if int(b.split(".")[-1]) != 1 + int(a.split(".")[-1]):
            continue
        left = same[a][1]
        right = same[b][0]
        if left and right:
            joined.append(Pair(z[b][0].page, a, b, left, right))
    strict = [p for p in joined if same[p.before][2] and same[p.after][2]]
    return strict, joined, whole


def settings(folder):
    base = mappings(ABC)
    out = {}
    for r in read_tsv(folder / "gate_roster.tsv"):
        if r["panel"] != "full":
            continue
        k = Setting(*(int(r[q]) for q in Setting._fields))
        row = tuple(map(int, base[k.row]))
        assert not k.row in out
        out[k.row] = (k, row)
    assert len(out) == 27
    return [(FIRST, tuple(map(int, base[FIRST.row]))), *list(out.values())]


@lru_cache(None)
def terms(w):
    if not w.startswith("q"):
        return (tuple(ABC.index(t) for t in split(w)),)
    return tuple(tuple(ABC.index(t) for t in words) for _, words in options(w))


def shift(p, n):
    return (p - 1 + n) % 17 + 1


class Test:
    def __init__(self, k, rim):
        self.k = k
        self.rim = rim
        self.commands = card(rim, k.home, k.after, k.gap, "q")
        self.memo = {}

    def word(self, w):
        if w not in self.memo:
            moves = tuple(sum(self.k.home - self.rim[i] for i in t) - self.k.gap for t in terms(w))
            self.memo[w] = (-1 if w.startswith("q") else self.rim[terms(w)[0][0]], moves)
        return self.memo[w]

    def through(self, words, tops=ALL):
        for w in words:
            if not tops:
                break
            hit, ds = self.word(w)
            if hit < 0:
                tops = {shift(self.k.after, d) for d in ds}
            else:
                tops = {shift(p, ds[0]) for p in tops if p != hit}
        return tops

    def before(self, words):
        good = ALL
        for w in reversed(words):
            hit, ds = self.word(w)
            if hit < 0:
                good = ALL if any(shift(self.k.after, d) in good for d in ds) else frozenset()
            else:
                good = {shift(p, -ds[0]) for p in good} - {hit}
        return good

    def paper(self, words, tops=ALL):
        for w in words:
            final = set()
            for u in tops:
                for t in terms(w):
                    p = u
                    if w.startswith("q"):
                        m = self.commands.turn(p, p, True)
                        assert m.written == "q"
                        p = m.after
                    for j, i in enumerate(t):
                        v = self.commands.turn(p, self.rim[i], not j and not w.startswith("q"))
                        if v.written != ABC[i]:
                            assert v.written == "q"
                            break
                        p = v.after
                    else:
                        p = shift(p, -self.commands.space)
                        final.add(p)
            tops = final
        return tops

    def bound(self, r):
        a, b = self.through(r.left), self.before(r.right)
        return a, b, {(v - u) % 17 for u in a for v in b}


def extended(groups, whole):
    table = {r.before: r for r in groups}
    reached = {r.after for r in groups if r.after in whole}
    for r in groups:
        if r.before in reached:
            continue
        seq = [r]
        while r.after in whole and r.after in table:
            r = table[r.after]
            assert seq[-1].right == r.left
            seq.append(r)
        yield tuple(seq)


def stops(test, chain, step):
    state = test.through(chain[0].left)
    if not state:
        return chain[0].before
    for p in chain:
        state = test.through(p.right, {shift(x, step) for x in state})
        if not state:
            return p.after
    return ""


def brief(q):
    return " ".join(map(str, sorted(q)))


def controls(test, groups, rng):
    for p in rng.sample(groups, 15):
        assert test.paper(p.left) == test.through(p.left)
        assert test.before(p.right) == {n for n in ALL if test.paper(p.right, {n})}
        n = rng.randrange(17)
        now = {shift(x, n) for x in test.paper(p.left)}
        assert bool(test.paper(p.right, now)) == (n in test.bound(p)[2])
    for n in range(1, 18):
        w = test.commands.rim[n - 1]
        assert n not in test.before((w,))
        assert test.paper((w,), {n}) == set()


def run(folder):
    strict, all_edges, whole = data()
    got = {r.before: r for r in strict}
    assert got == {
        u["before"]: Pair(u["page"], u["before"], u["after"], tuple(u["left"].split()), tuple(u["right"].split()))
        for u in read_tsv(folder / "gate_seam.tsv")
        if u["card"] == "1"
    }
    print("equal", len(strict), "aligned", len(all_edges), "full", len(whole), flush=True)
    write(
        folder / "gate_break_sites.tsv",
        [
            {
                "page": r.page,
                "first": r.before,
                "last": r.after,
                "strict": int(r.before in got),
                "link": int(r.after in whole),
                "left": " ".join(r.left),
                "right": " ".join(r.right),
            }
            for r in all_edges
        ],
    )
    report = []
    trouble = []
    rng = random.Random(SEED + 607)
    for k, row in settings(folder):
        test = Test(k, row)
        controls(test, all_edges, rng)
        for tag, group in (("equal", strict), ("aligned", all_edges)):
            chains = list(extended(group, whole))
            assert sum(map(len, chains)) == len(group)
            score = Counter()
            reset = Counter()
            page = defaultdict(Counter)
            for p in group:
                a, b, steps = test.bound(p)
                score.update(steps)
                reset.update(b if a else [])
                page[p.page].update(steps)
                if 0 not in steps or k.row in (199, 300) and (15 if k.row == 199 else 13) not in steps:
                    assert test.paper(p.left) == a
                    assert {n for n in ALL if test.paper(p.right, {n})} == b
                    trouble.append(
                        {
                            "panel": tag,
                            "row": k.row,
                            "before": p.before,
                            "after": p.after,
                            "left": " ".join(p.left),
                            "right": " ".join(p.right),
                            "exits": brief(a),
                            "entries": brief(b),
                            "steps": brief(steps),
                        }
                    )
            for n in range(17):
                remaining = [c for c in chains if len(c) > 1 and stops(test, c, n)]
                fail = len(remaining) + sum(bool(stops(test, c, n)) for c in chains if len(c) == 1)
                report.append(
                    dict(
                        panel=tag,
                        **k._asdict(),
                        step=n,
                        edges=len(group),
                        matched=score[n],
                        restart=reset[n + 1],
                        page_best=sum(max(v.values(), default=0) for v in page.values()),
                        runs=len(chains),
                        failed=fail,
                        first_long=" ".join(stops(test, c, n) for c in remaining[:4])
                    )
                )
            if score[0] == len(group) or max(score.values()) == len(group) or k.row in (199, 200, 300):
                print(
                    k,
                    tag,
                    score[0],
                    max(score.values()),
                    [i for i in range(17) if score[i] == len(group)],
                    "resets",
                    max(reset.values()),
                    "runs",
                    len(chains),
                    "miss",
                    min(r["failed"] for r in report[-17:]),
                    flush=True,
                )
    write(folder / "gate_break.tsv", report)
    write(folder / "gate_break_missed.tsv", trouble)


if __name__ == "__main__":
    run(output(__doc__))
