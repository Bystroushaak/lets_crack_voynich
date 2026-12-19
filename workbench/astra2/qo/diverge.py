"""Check the exact point of departure from a repeated q spelling, with right censoring."""

import re
import numpy as np
from cycle import CASES
from cycle import CODES
from cycle import paths
from three import Index
from three import ORDER
from three import POWER
from common import write
from common import output
from cycle import triples
from three import LETTERS
from common import samples
from common import capacity
from collections import Counter
from functools import lru_cache
from patterns import references

WORDS = ("qokeedy", "qokedy")


def histogram():
    for src, book in samples():
        raw = ["".join(w["word"] for w in run) for run in capacity.runs(book)]
        for word in WORDS:
            exact = Counter()
            ends = Counter()
            for row in raw:
                for m in re.finditer(word, row):
                    s = row[m.start() :]
                    n = next((i for i, c in enumerate(s) if c != word[i % len(word)]), len(s))
                    (ends if n == len(s) else exact)[n] += 1
            for m in sorted(set(exact) | set(ends)):
                tail = sum(exact[k] + ends[k] for k in set(exact) | set(ends) if k >= m)
                yield {"sample": src, "word": word, "m": m, "exact": exact[m], "end": ends[m], "at_least": tail}


def demand(rows, word, src="agreement"):
    return {int(r["m"]): (int(r["exact"]), int(r["at_least"])) for r in rows if (r["sample"], r["word"]) == (src, word)}


def need_after(length, arcs, a, m):
    """What leading parts of which input blocks cover m written characters?"""
    n, r = divmod(m, length)
    runs = []
    for i in range(n):
        runs.append((a, a - int(i == n - 1 and r == 0)))
        a = arcs[a]
    if r > length + 1 - a:
        runs.append((a, r - (length + 1 - a)))
    return tuple(runs)


class Book(Index):
    def __init__(self, data):
        super().__init__(data)
        self.freq = lru_cache(120000)(self.literal)

    def locate(self, word):
        q = 0
        for c in word[:ORDER]:
            q = q * 18 + c + 1
        power = POWER[max(0, ORDER - len(word))]
        low, high = np.searchsorted(self.sorted, (q * power, (q + 1) * power))
        return int(low), int(high)

    def literal(self, word):
        lo, hi = self.locate(word)
        if len(word) <= ORDER:
            return hi - lo
        return sum(self.text.startswith(word, i) for i in self.order[lo:hi])

    def common(self, width, at_least):
        values = self.counts(width)
        order = self.order
        same = self.sorted // POWER[ORDER - width]
        keep = np.r_[True, same[1:] != same[:-1]]
        keep &= values[order] >= max(1, at_least)
        return order[keep]


def spell(data):
    return "".join(LETTERS[i] for i in data)


def capacities(book, arcs, widths, guesses, dims, length):
    for m in dims:
        total = 0
        for a in widths:
            bits = need_after(length, arcs, a, m)
            word = b"".join(guesses[k][:j] for k, j in bits)
            total += book.freq(word)
        yield total


def needs(bounds):
    return tuple(sorted(set(bounds) | {i + 1 for i in bounds}))


def gaps(bounds, observed):
    return {m: (max(0, x - observed[m] + observed[m + 1]), max(0, t - observed[m])) for m, (x, t) in bounds.items()}


def possible(bounds, observed):
    return all(x <= observed[m] - observed[m + 1] and t <= observed[m] for m, (x, t) in bounds.items())


def maximum_shortage(bounds, observed):
    return max(max(pair) for pair in gaps(bounds, observed).values())


def complete(tool, arcs, known, bounds):
    """Search one missing block. If the known part meets every closed requirement,
    a last letter that never actually closes is allowed as a looser upper bound.
    """
    length = min(bounds)
    dims = needs(bounds)
    partial = dict(zip(dims, capacities(tool, arcs, known, known, dims, length)))
    if len(known) == len(arcs):
        if possible(bounds, partial):
            yield known, partial
        return

    (a,) = set(arcs) - set(known)
    missing = gaps(bounds, partial)
    if possible(bounds, partial):
        yield known, partial

    closed = max((max(x, t) for m, (x, t) in missing.items() if m > length), default=0)
    # Exact divergence at or beyond length+1 requires the closed block.
    if not closed:
        for i in tool.common(a - 1, max(missing[length])):
            b = tool.text[i : i + a - 1]
            if b[0] in {v[0] for v in known.values()}:
                continue
            relaxed = partial.copy()
            relaxed[length] += tool.freq(b)
            if possible(bounds, relaxed):
                yield {**known, a: b}, relaxed
                break

        # A partial fit is already a permissive witness when only open sites remain.
        return
    ids = tool.common(a, closed)
    ids = ids[tool.counts(a - 1)[ids] >= missing[length][1]]
    ids = ids[(tool.counts(a - 1)[ids] - tool.counts(a)[ids]) >= missing[length][0]]
    for value in known.values():
        ids = ids[tool.raw[ids] != value[0]]
    for i in ids:
        trial = {**known, a: tool.text[i : i + a]}
        final = partial.copy()
        for m, v in zip(dims, capacities(tool, arcs, (a,), trial, dims, length)):
            final[m] += v
        if possible(bounds, final):
            yield trial, final


def path_check(tool, word, cuts, bounds):
    size, ends = CASES[word]
    for path, arcs in paths(size, cuts, ends):
        for start, known in triples(tool.text, path):
            for solution, score in complete(tool, arcs, known, bounds):
                yield {
                    "start": start,
                    "trail": "".join(map(str, path)),
                    "arcs": "".join(map(str, arcs.values())),
                    "key": " ".join(spell(solution[w]) if w in solution else "?" for w in arcs),
                    "full": int(all(w in solution and len(solution[w]) == w for w in arcs)),
                    "supply": " ".join(str(score[m]) for m in needs(bounds)),
                }


def literal_match(raw, expected, mark, word, arcs):
    supplied = word[: len(word) + 1 - mark]
    width = mark
    while raw:
        token = expected[width]
        for j, c in enumerate(token):
            if not raw or raw[0] != c:
                return len(supplied)
            raw = raw[1:]
            if j < width - 1:
                supplied += word[len(word) + 1 - width + j]
            else:
                width = arcs[width]
                supplied += word[: len(word) + 1 - width]
    return len(supplied)


def checks():
    word = "qokeedy"
    abc = (5, 6, 7)
    assigned = {a: bytes((np.arange(a, dtype=np.uint8) + a) % 17) for a in abc}
    assert all(len(value) == width for width, value in assigned.items())
    text = b"".join(assigned[a] for a in abc) * 5 + b"".join(assigned[a][:3] for a in abc)
    book = Book(text)
    for trail, arcs in paths(7, (1, 2, 3), (1, 2)):
        if len(set(trail)) != 3:
            continue
        direct = Counter()
        for i, c in enumerate(text):
            for a, x in assigned.items():
                if c == x[0]:
                    direct[literal_match(text[i:], assigned, a, word, arcs)] += 1
        dims = tuple(range(7, 26))
        scores = list(capacities(book, arcs, abc, assigned, dims, 7))
        for m, n in zip(dims, scores):
            assert n == sum(k for j, k in direct.items() if j >= m)
        if trail[1] == 5:
            assert need_after(7, arcs, trail[0], 9) == need_after(7, arcs, trail[0], 10)
    assert possible({9: (0, 1)}, {9: 1, 10: 1})
    assert not possible({9: (1, 1)}, {9: 1, 10: 1})
    print("literal word paths, end of text and mismatch inside marker checked", flush=True)


def run(directory):
    checks()
    hist = list(histogram())
    write(directory / "diverge_demand.tsv", hist)
    winners, counts = [], []
    rng = np.random.default_rng(108755)
    for i, (name, seq) in enumerate(references(), 1):
        perm = rng.permutation(np.frombuffer(seq, dtype=np.uint8)).tobytes()
        for mode, raw in (("source", seq), ("shuffled", perm)):
            tool = Book(raw)
            for word in WORDS:
                bounds = demand(hist, word)
                for cuts in CODES:
                    sample = {"mode": mode, "book": name, "word": word, "cuts": "".join(map(str, cuts))}
                    hits = list(path_check(tool, word, cuts, bounds))
                    winners.extend(dict(**sample, **r) for r in hits)
                    counts.append(dict(**sample, paths=len(hits), complete=sum(r["full"] for r in hits)))
        if i % 10 == 0:
            print("books", i, flush=True)
    write(directory / "diverge_books.tsv", counts)
    if winners:
        write(directory / "diverge_matches.tsv", winners)
    print(Counter((r["mode"], r["word"], r["cuts"]) for r in counts if r["paths"]))


if __name__ == "__main__":
    run(output(__doc__))
