"""Check what a triple of the same spelling followed by q forces in any resetting reader."""

import re
import numpy as np
from common import write
from common import output
from common import latin17
from common import samples
from common import capacity
from patterns import blocks
from itertools import product
from collections import Counter
from functools import lru_cache
from patterns import references

NAMES = latin17.LETTERS17
CASES = {"qokeedy": (7, (1, 2)), "qokedy": (6, (1, 2, 3)), "qokEEdy": (6, (1, 2))}
CODES = ((1, 2), (2, 3), (1, 3))
WIDTHS = (4, 5, 6, 7)


def demand():
    records = []
    for sample, book in samples():
        raw = ["".join(w["word"] for w in run) for run in capacity.runs(book)]
        for word in ("qokeedy", "qokedy"):
            for n in (1, 2, 3):
                for closed in (0, 1):
                    pattern = "(?=" + word * n + "q" * closed + ")"
                    count = sum(len(re.findall(pattern, line)) for line in raw)
                    records.append({"sample": sample, "word": word, "n": n, "closed": closed, "sites": count})
    return records


def triples(data, counts):
    a, b, c = counts
    n = len(data) - a - b - c + 1
    if n < 1:
        return
    same = np.ones(n, dtype=bool)
    raw = np.frombuffer(data, dtype=np.uint8)
    for (i, p), (j, q) in (((0, a), (a, b)), ((0, a), (a + b, c)), ((a, b), (a + b, c))):
        if p == q:
            table = blocks(data, p)
            same &= table[i : i + n] == table[j : j + n]
        else:
            same &= raw[i : i + n] != raw[j : j + n]

    for i in np.flatnonzero(same):
        yield int(i), {x: data[i + k : i + k + x] for x, k in zip((a, b, c), (0, a, a + b))}


class Supply:
    def __init__(self, data):
        self.data = data
        self.positions = lru_cache(maxsize=40000)(self.all_positions)
        self.repeated = lru_cache(None)(self.tandem)
        self.highest = lru_cache(None)(self.commonest)
        self.before = lru_cache(None)(self.preceding)

    def all_positions(self, fragment):
        out = []
        start = 0
        while True:
            i = self.data.find(fragment, start)
            if i < 0:
                return out
            out.append(i)
            start = i + 1

    def tandem(self, width, trim):
        rows = blocks(self.data, width - trim)
        starts = np.flatnonzero(rows[:-width] == rows[width:])
        return Counter(self.data[j : j + width] for j in starts)

    def commonest(self, width):
        data = np.frombuffer(self.data, dtype=np.uint8)
        x = np.zeros(len(data) - width + 1, dtype=np.int64)
        for i in range(width):
            x = x * 17 + data[i : i + len(x)]
        x.sort()
        ends = np.flatnonzero(np.r_[True, x[:-1] != x[1:], True])
        return int(np.diff(ends).max())

    def preceding(self, width, fragment):
        return Counter(self.data[j - width : j] for j in self.positions(fragment) if j >= width)

    def bounds(self, arcs, known):
        """For the unused length, independently maximize each column."""
        answer = []
        for trim in (0, 1):
            pairs = single = 0
            for width, z in arcs.items():
                if width in known:
                    x = known[width]
                    y = known[z]
                    single += len(self.positions(x[: width - trim]))
                    pairs += len(self.positions(x + y[: z - trim]))
                else:
                    single += self.highest(width - trim)
                    if width == z:
                        candidates = self.repeated(width, trim)
                    else:
                        candidates = self.before(width, known[z][: z - trim])
                    pairs += max(candidates.values(), default=0)
            answer.extend((pairs, single))
        return tuple(answer)


def paths(length, cuts, ends):
    widths = tuple(length + 1 - c for c in cuts)
    for values in product(widths, repeat=len(widths)):
        arrows = dict(zip(widths, values))
        for x in widths:
            y = arrows[x]
            z = arrows[y]
            if length + 1 - arrows[z] in ends:
                yield (x, y, z), arrows


def direct(data, arcs, path):
    words = []
    for a in arcs:
        words.append({data[i : i + a] for i in range(len(data) - a + 1)})
    for assignment in product(*words):
        if assignment[0][0] == assignment[1][0]:
            continue
        key = dict(zip(arcs, assignment))
        s = b"".join(key[w] for w in path)
        if s not in data:
            continue
        for i in range(len(data) - len(s) + 1):
            if data.startswith(s, i):
                trials = []
                for trim in (0, 1):
                    for two in (True, False):
                        hits = set()
                        for k, letters in key.items():
                            p = letters + (key[arcs[k]] if two else b"")
                            hits.update(j for j in range(len(data)) if data.startswith(p[: len(p) - trim], j))
                        trials.append(len(hits))
                yield i, trials


def plant():
    rng = np.random.default_rng(10875)
    for _ in range(50):
        text = rng.integers(0, 3, size=20, dtype=np.uint8).tobytes()
        tool = Supply(text)
        for path, arcs in paths(3, (1, 2), (1, 2)):
            scores = {i: tool.bounds(arcs, x) for i, x in triples(text, path)}
            for i, ns in direct(text, arcs, path):
                assert i in scores and all(a >= b for a, b in zip(scores[i], ns))
                if len(set(path)) == 2:
                    assert scores[i] == tuple(ns)
    a = bytes(latin17.fold("melior"))
    b = bytes(latin17.fold("sanct"))
    data = (b + a) * 20
    tool = Supply(data)
    for path, arcs in paths(7, (2, 3), (1, 2)):
        if path == (5, 6, 5):
            i, known = next(triples(data, path))
            assert i == 0 and tool.bounds(arcs, known) == (39, 40, 39, 40)
            print("anchored plant and 400 small exhaustive tests checked", flush=True)
            return
    raise AssertionError


def records_for(name, mode, seq, need):
    data = Supply(seq)
    located = {}
    for word, (length, ends) in CASES.items():
        required = need[word.lower()]
        for cuts in CODES:
            best = [0] * 4
            winner = ""
            value = -1
            count = passed = 0
            for path, arcs in paths(length, cuts, ends):
                if path not in located:
                    located[path] = list(triples(seq, path))
                for start, x in located[path]:
                    metrics = data.bounds(arcs, x)
                    count += 1
                    passed += all(m >= n for m, n in zip(metrics, required))
                    best = [max(v, u) for v, u in zip(best, metrics)]
                    rank = sum(min(m, n) for m, n in zip(metrics, required))
                    if rank > value:
                        value = rank
                        spellings = ["".join(NAMES[k] for k in x[a]) if a in x else "?" for a in arcs]
                        winner = f"{start} {','.join(spellings)} {''.join(map(str,path))} {''.join(map(str,arcs.values()))} {' '.join(map(str,metrics))}"
            yield {
                "book": name,
                "mode": mode,
                "word": word,
                "cuts": "".join(map(str, cuts)),
                "anchors": count,
                "passing": passed,
                "pairs": best[0],
                "singles": best[1],
                "open_pairs": best[2],
                "visible": best[3],
                "example": winner,
            }


def run(directory):
    plant()
    targets = demand()
    write(directory / "cycle_demand.tsv", targets)
    need = {
        word: [
            next(
                r["sites"]
                for r in targets
                if r["sample"] == "agreement" and (r["word"], r["n"], r["closed"]) == (word, n, c)
            )
            for c in (1, 0)
            for n in (2, 1)
        ]
        for word in ("qokeedy", "qokedy")
    }
    print(need, flush=True)
    assert need["qokeedy"][0] == 10 and need["qokedy"][0] == 6
    rng = np.random.default_rng(108755)
    all_rows = []
    for i, (name, seq) in enumerate(references(), 1):
        perm = rng.permutation(np.frombuffer(seq, dtype=np.uint8)).tobytes()
        for mode, raw in (("source", seq), ("shuffled", perm)):
            all_rows.extend(records_for(name, mode, raw, need))
        if i % 10 == 0:
            print("books", i, flush=True)
    write(directory / "cycle_books.tsv", all_rows)
    rows = []
    for mode, word, cuts in product(("source", "shuffled"), CASES, ("12", "23", "13")):
        selected = [r for r in all_rows if (r["mode"], r["word"], r["cuts"]) == (mode, word, cuts)]
        assert len(selected) == 43
        demand_pair = need[word.lower()][0]
        rows.append(
            {
                "mode": mode,
                "word": word,
                "cuts": cuts,
                "with_triple": sum(r["anchors"] > 0 for r in selected),
                "required": demand_pair,
                "pair_max": max(r["pairs"] for r in selected),
                "with_pairs": sum(r["pairs"] >= demand_pair for r in selected),
                "passing": sum(r["passing"] > 0 for r in selected),
            }
        )
    write(directory / "cycle_summary.tsv", rows)


if __name__ == "__main__":
    run(output(__doc__))
