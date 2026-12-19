"""Check exact divergence for paths using all three marker lengths in the same triple."""

import csv
import itertools
import numpy as np
from cycle import CASES
from cycle import paths
from three import ORDER
from three import POWER
from common import write
from diverge import Book
from three import pieces
from common import output
from diverge import WORDS
from diverge import needs
from diverge import spell
from diverge import demand
from three import read_need
from diverge import possible
from diverge import capacities
from diverge import need_after
from collections import Counter
from patterns import references


def digits(book, path, arcs, ids, length, m):
    """Count the prefixes along each orbit. Beyond the index, finish with literal checks."""
    a, b, c = path
    shifts = {a: 0, b: a, c: a + b}
    total = np.zeros(len(ids), dtype=np.int64)
    for k in path:
        parts = need_after(length, arcs, k, m)
        size = sum(y for x, y in parts)
        if size > ORDER:
            return None
        contiguous = all(shifts[x] + x == shifts[y] for (x, _), (y, _) in itertools.pairwise(parts))
        if contiguous:
            total += book.counts(size)[ids + shifts[k]]
            continue
        key = np.zeros(len(ids), dtype=np.int64)
        for w, n in parts:
            key = key * POWER[n] + book.keys[ids + shifts[w]] // POWER[ORDER - n]
        unit = POWER[ORDER - size]
        total += np.searchsorted(book.sorted, (key + 1) * unit) - np.searchsorted(book.sorted, key * unit)
    return total


def screen(book, path, arcs, ids, bounds):
    length = min(bounds)
    for m, (x, n) in sorted(bounds.items()):
        if not len(ids):
            break
        total = digits(book, path, arcs, ids, length, m)
        later = digits(book, path, arcs, ids, length, m + 1)
        if total is None or later is None:
            break
        ids = ids[(total >= n) & (total - later >= x)]
    return ids


def exact(book, path, arcs, ids, bounds):
    dims = needs(bounds)
    for i in ids:
        known = pieces(book.text, path, i)
        values = dict(zip(dims, capacities(book, arcs, known, known, dims, min(bounds))))
        if possible(bounds, values):
            yield {
                "start": i,
                "order": "".join(map(str, path)),
                "terminal": arcs[path[-1]],
                "key": " ".join(spell(known[w]) for w in sorted(path, reverse=True)),
                "supply": " ".join(str(values[m]) for m in dims),
            }


def plant():
    rng = np.random.default_rng(10857)
    for length in (7, 6):
        for path, arcs in paths(length, (1, 2, 3), (1, 2)):
            if len(set(path)) < 3:
                continue
            sequence = rng.integers(0, 5, size=sum(path), dtype=np.uint8)
            text = sequence.tobytes() * 10
            tool = Book(text)
            ids = np.arange(len(text) - sum(path) + 1)
            for m in range(length, 3 * length + 3):
                fast = digits(tool, path, arcs, ids, length, m)
                if fast is None:
                    continue
                for j in (0, 1, 7, 9, 12, 25):
                    known = pieces(text, path, j)
                    assert fast[j] == next(capacities(tool, arcs, known, known, (m,), length))
    print("both lengths, every orbit visiting all three states, compared with literal lookup", flush=True)


def run(directory):
    plant()
    targets = read_need(directory)
    with (directory / "diverge_demand.tsv").open() as handle:
        hist = list(csv.DictReader(handle, delimiter="\t"))
    with (directory / "three_all.tsv").open() as handle:
        earlier = {
            (r["mode"], r["book"], r["word"], r["order"], int(r["terminal"])): int(r["passing"])
            for r in csv.DictReader(handle, delimiter="\t")
        }
    winners, counts = [], []
    for i, (name, seq) in enumerate(references(), 1):
        book = Book(seq)
        for word in WORDS:
            bounds = demand(hist, word)
            length, ends = CASES[word]
            for path, arcs in paths(length, (1, 2, 3), ends):
                if len(set(path)) != 3:
                    continue
                label = "".join(map(str, path))
                last = arcs[path[-1]]
                assert earlier["shuffled", name, word, label, last] == 0
                n = earlier["source", name, word, label, last]
                if not n:
                    continue
                ids = book.candidates(path, last, targets[word])
                assert len(ids) == n
                final = screen(book, path, arcs, ids, bounds)
                kept = list(exact(book, path, arcs, final, bounds))
                counts.append(
                    {
                        "book": name,
                        "word": word,
                        "order": label,
                        "terminal": last,
                        "previous": n,
                        "screened": len(final),
                        "passing": len(kept),
                    }
                )
                winners.extend(dict(book=name, word=word, **r) for r in kept)
        if i % 10 == 0:
            print("books", i, flush=True)
    write(directory / "diverge_three.tsv", counts)
    if winners:
        write(directory / "diverge_three_matches.tsv", winners)
    print(Counter(r["word"] for r in winners), flush=True)


if __name__ == "__main__":
    run(output(__doc__))
