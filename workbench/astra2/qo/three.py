"""Check all orders in which every allowed marker length occurs in the anchored triple."""

import csv
import numpy as np
from cycle import CASES
from cycle import paths
from common import write
from cycle import Supply
from common import output
from common import latin17
from patterns import references
from itertools import permutations

ORDER = 14
BASE = 18
POWER = tuple(BASE**k for k in range(ORDER + 1))
LETTERS = latin17.LETTERS17


class Index:
    """Pack 14 symbols with zeros for end of text. Each leading substring is an integer interval."""

    def __init__(self, text):
        self.text = text
        self.raw = np.frombuffer(text, dtype=np.uint8)
        size = len(text)
        padded = np.r_[self.raw.astype(np.int64) + 1, np.zeros(ORDER, dtype=np.int64)]
        keys = np.zeros(size, dtype=np.int64)
        for i in range(ORDER):
            keys *= BASE
            keys += padded[i : i + size]
        self.keys = keys
        self.order = np.argsort(keys)
        self.sorted = keys[self.order]
        self.saved = {}

    def counts(self, width):
        if width not in self.saved:
            forms = self.sorted // POWER[ORDER - width]
            change = np.r_[True, forms[:-1] != forms[1:]]
            ends = np.r_[np.flatnonzero(change), len(forms)]
            limits = np.diff(ends).astype(np.int32)
            scores = np.empty(len(forms), dtype=np.int32)
            scores[self.order] = limits[change.cumsum() - 1]
            scores[len(forms) - width + 1 :] = 0
            self.saved[width] = scores
        return self.saved[width]

    def count_pair(self, i, a, j, b):
        x = self.keys[i] // POWER[ORDER - a]
        y = self.keys[j] // POWER[ORDER - b]
        z = x * POWER[b] + y
        step = POWER[ORDER - a - b]
        return np.searchsorted(self.sorted, (z + 1) * step) - np.searchsorted(self.sorted, z * step)

    def candidates(self, abc, last, need):
        a, b, c = abc
        n = len(self.keys) - sum(abc) + 1
        if n <= 0:
            return np.array([], dtype=int)
        hits = np.ones(n, dtype=bool)
        for trim, bound in ((0, need[1]), (1, need[3])):
            supply = (
                self.counts(a - trim)[:n] + self.counts(b - trim)[a : a + n] + self.counts(c - trim)[a + b : a + b + n]
            )
            hits &= supply >= bound
        for i, j in ((0, a), (a, a + b), (0, a + b)):
            hits &= self.raw[i : i + n] != self.raw[j : j + n]
        starts = np.flatnonzero(hits)
        skip = (0, a, a + b)[abc.index(last)]
        for trim, bound in ((0, need[0]), (1, need[2])):
            score = self.counts(a + b - trim)[starts] + self.counts(b + c - trim)[starts + a]
            score += self.count_pair(starts + a + b, c, starts + skip, last - trim)
            starts = starts[score >= bound]
        return starts


def pieces(text, abc, start):
    a, b, _c = abc
    return {w: text[start + i : start + i + w] for w, i in zip(abc, (0, a, a + b))}


def check():
    rng = np.random.default_rng(855)
    for _ in range(20):
        data = rng.integers(0, 4, size=60, dtype=np.uint8).tobytes()
        tool = Index(data)
        direct = Supply(data)
        for width in range(1, ORDER + 1):
            ns = tool.counts(width)
            for i, n in enumerate(ns):
                assert n == (len(direct.positions(data[i : i + width])) if i + width <= len(data) else 0)
        for i in range(len(data) - 14):
            a, b = rng.integers(1, 8, size=2)
            j = i + 7
            t = data[i : i + a] + data[j : j + b]
            assert tool.count_pair(i, a, j, b) == len(direct.positions(t))
        for abc in permutations((2, 3, 4)):
            for last in abc:
                need = (1, 3, 2, 3)
                found = set(tool.candidates(abc, last, need))
                target = set()
                for j in range(len(data) - sum(abc) + 1):
                    known = pieces(data, abc, j)
                    if len({s[0] for s in known.values()}) != 3:
                        continue
                    bounds = direct.bounds(dict(zip(abc, (*abc[1:], last))), known)
                    if all(n >= m for n, m in zip(bounds, need)):
                        target.add(j)
                assert found == target

    data = bytes(latin17.fold("meliora" "sancta" "beati")) * 25
    accepted = Index(data).candidates((7, 6, 5), 7, (10, 65, 15, 66))
    assert 0 in accepted
    print("checked every leading length, 360 small path tests and a planted three-cut cycle", flush=True)


def read_need(directory):
    with (directory / "cycle_demand.tsv").open() as handle:
        counts = {
            (r["word"], int(r["n"]), int(r["closed"])): int(r["sites"])
            for r in csv.DictReader(handle, delimiter="\t")
            if r["sample"] == "agreement"
        }
    return {word: tuple(counts[word.lower(), n, c] for c in (1, 0) for n in (2, 1)) for word in CASES}


def records(name, mode, text, need):
    tool = Index(text)
    for word, (length, ends) in CASES.items():
        for abc, arcs in paths(length, (1, 2, 3), ends):
            if len(set(abc)) != 3:
                continue
            terminal = arcs[abc[-1]]
            found = tool.candidates(abc, terminal, need[word])
            label = "".join(map(str, abc))
            start = -1
            witness = ""
            if len(found) > 0:
                start = int(found[0])
                known = pieces(text, abc, start)
                alternative = Supply(text).bounds(arcs, known)
                assert all(n >= m for n, m in zip(alternative, need[word]))
                witness = " ".join("".join(LETTERS[i] for i in x) for x in known.values())
            yield {
                "mode": mode,
                "book": name,
                "word": word,
                "order": label,
                "terminal": terminal,
                "passing": len(found),
                "example": start,
                "blocks": witness,
            }


def run(directory):
    check()
    need = read_need(directory)
    rng = np.random.default_rng(108755)
    all_rows = []
    for i, (name, seq) in enumerate(references(), 1):
        perm = rng.permutation(np.frombuffer(seq, dtype=np.uint8)).tobytes()
        for mode, raw in (("source", seq), ("shuffled", perm)):
            all_rows.extend(records(name, mode, raw, need))
        if i % 10 == 0:
            print("books", i, flush=True)
    write(directory / "three_all.tsv", all_rows)
    for mode in ("source", "shuffled"):
        for word in CASES:
            match = [r for r in all_rows if r["mode"] == mode and r["word"] == word and r["passing"]]
            print(mode, word, sum(r["passing"] for r in match), len({r["book"] for r in match}))


if __name__ == "__main__":
    run(output(__doc__))
