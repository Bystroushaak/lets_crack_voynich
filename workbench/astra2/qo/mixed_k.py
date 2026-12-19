"""Locate all central f78r.7 patterns when k may absorb e or ed in one q mode."""

import csv
import numpy as np
from near import Local
from common import write
from common import output
from itertools import product
from anchor_books import spell
from collections import Counter
from patterns import references
from collections import defaultdict

BINARY = (0, 1)
DIMS = tuple(product((1, 2), (2, 3), (1, 2)))
PATTERNS = tuple((i, t, j, u, c) for i, t, j, u in product(BINARY, repeat=4) if i != j or t == u for c in (1, 2, 3))


def lengths(dims):
    p, a, b = dims
    return (p + a, 3 - p + b)


def domains(dims, pattern):
    i, t, j, u, c = pattern
    w = lengths(dims)
    take = (i, t, j, u)
    at = (0, w[i] + 1, w[i] + w[t] + 2 + c, w[i] + w[t] + w[j] + 3 + c)
    end = at[-1] + w[u]
    return take, at, w, end


def conditions(dims, pattern):
    take, at, w, _end = domains(dims, pattern)
    comparisons = []
    for v in set(take):
        rows = [i for i in range(4) if take[i] == v]
        for j in rows[1:]:
            a, b = rows[0], j
            comparisons.append((w[v] + int(a == 0 and b == 2), at[a], at[b]))
    assert len(comparisons) >= 2
    return tuple(sorted(comparisons, reverse=True))


def valid(seq, x, dims, pattern):
    p = dims[0]
    take, at, w, n = domains(dims, pattern)
    if x < 0 or x + n > len(seq):
        return False
    known = {}
    after = {}
    for index, (v, j) in enumerate(zip(take, at)):
        fragment = seq[x + j : x + j + w[v]]
        if known.setdefault(v, fragment) != fragment:
            return False
        if index in (0, 2):
            marker = seq[x + j + w[v]]
            if after.setdefault(v, marker) != marker:
                return False
    if len(known) == 2 and (known[0][0] == known[1][0] or known[0][p] == known[1][3 - p]):
        return False
    # After the second word dal begins, in contrast to a q contact after the same mode.
    cpos = x + at[1] + w[take[1]]
    return after.get(take[1]) != seq[cpos]


def matches(book):
    hit = {}
    # Reuse equal block pairs across alternative spellings.
    for dims, pattern in product(DIMS, PATTERNS):
        tests = conditions(dims, pattern)
        first, i, j = tests[0]
        if (first, j - i) not in hit:
            vals = book.codes(first)
            d = j - i
            m = max(0, len(vals) - d - first + 1)
            hit[first, d] = np.flatnonzero(vals[:m] == vals[d : d + m])
        rows = hit[first, j - i] - i
        take, at, w, n = domains(dims, pattern)
        rows = rows[(rows >= 0) & (rows + n <= len(book.text))]
        for width, l, r in tests[1:]:
            codes = book.codes(width)
            rows = rows[codes[rows + l] == codes[rows + r]]
        if not len(rows):
            continue
        if len(set(take)) == 2:
            p = dims[0]
            a, b = at[take.index(0)], at[take.index(1)]
            rows = rows[
                (book.raw[rows + a] != book.raw[rows + b]) & (book.raw[rows + a + p] != book.raw[rows + b + 3 - p])
            ]
        if take[1] in (take[0], take[2]):
            end = at[1] + w[take[1]]
            v = 0 if take[1] == take[0] else 2
            rows = rows[book.raw[rows + end] != book.raw[rows + at[v] + w[take[v]]]]
        for x in rows:
            yield int(x), dims, pattern


def check():
    rng = np.random.default_rng(780715)
    for n in (1, 13, 35, 111):
        seq = rng.integers(0, 3, n, dtype=np.uint8).tobytes()
        expected = {
            (x, dims, pattern)
            for x in range(n)
            for dims, pattern in product(DIMS, PATTERNS)
            if valid(seq, x, dims, pattern)
        }
        assert set(matches(Local(seq))) == expected
    seqs = []
    seeds = []
    size = 0
    for dims, pattern in product(DIMS, PATTERNS):
        w = lengths(dims)
        i, t, j, u, c = pattern
        frags = [bytes(range(1, 1 + w[0])), bytes(range(8, 8 + w[1]))]
        piece = frags[i] + bytes([14 + i]) + frags[t] + bytes([16] * c + [0]) + frags[j] + bytes([14 + j]) + frags[u]
        assert valid(piece, 0, dims, pattern)
        seqs.append(piece)
        seeds.append((size, dims, pattern))
        size += len(piece)
    assert set(seeds) <= set(matches(Local(b"".join(seqs))))
    print("planted", len(seeds), "and compared full candidate sets with direct scans", flush=True)


def uniform(directory):
    with (directory / "anchor_spokes.tsv").open() as handle:
        rows = [r for r in csv.DictReader(handle, delimiter="\t") if r["target"] != "0" and len(r["B"]) == len(r["H"])]
    items = defaultdict(list)
    for r in rows:
        items[r["book"], r["mode"]].append(r)
    return items


def previous(text, rows):
    for r in rows:
        p = r["B"][1:]
        x, y = int(r["x"]), int(r["y"])
        a = text[max(0, x - len(p)) : x]
        b = text[max(0, y - len(p)) : y]
        yield {
            "book": r["book"],
            "mode": r["mode"],
            "k": r["k"],
            "x": x,
            "y": y,
            "gap": y - x,
            "need": p,
            "first": a,
            "second": b,
            "both": int(p == a == b),
            "A": r["A"],
            "B": r["B"],
            "C": r["C"],
            "H": r["H"],
            "D": r["D"],
        }


def inner(text, x, dims, pattern):
    take, at, w, n = domains(dims, pattern)
    xc = {v: text[x + j : x + j + w[v]] for v, j in zip(take, at)}
    marks = {take[i]: text[x + at[i] + w[take[i]]] for i in (0, 2)}
    cpos = x + at[1] + w[take[1]]
    extra = text[cpos : x + at[2] - 1]
    return xc, marks, extra, n


def anchored(text, x, dims, pattern):
    """Require the bare q route before both opening k contacts on the same side."""
    p = dims[0]
    xc, _marks, _extra, n = inner(text, x, dims, pattern)
    for left in range(4, 9):
        early = x - p - left
        if early < 0:
            continue
        prefix = text[early : early + p]
        if 0 in xc and xc[0][:p] != prefix:
            continue
        if 1 in xc and xc[1][0] == prefix[0]:
            continue
        pos = x + n
        # The second q contact is before chdy. The displacement bound refers to the later q before kedy.
        while True:
            pos = text.find(prefix, pos, x + 336 - 2)
            if pos < 0:
                break
            for right in (3, 4):
                y = pos + p + right
                if y - x > 336:
                    continue
                for k, chunk in xc.items():
                    if text.startswith(chunk, y):
                        yield left, right, k, y
                if len(xc) == 1:
                    k = 1 - next(iter(xc))
                    if y + lengths(dims)[k] > len(text):
                        continue
                    short = 2 if p == 1 else 1
                    if k == 0:
                        if not text.startswith(prefix, y):
                            continue
                        if text[y + p] == xc[1][short]:
                            continue
                    else:
                        if text[y] == prefix[0] or text[y + short] == xc[0][p]:
                            continue
                    yield left, right, k, y
            pos += 1


def run(directory):
    check()
    old = uniform(directory)
    seed = np.random.default_rng(780715)
    keeps = []
    rows = []
    previous_hits = []
    for j, (name, seq) in enumerate(references(), 1):
        for mode, raw in (
            ("source", seq),
            ("shuffled", seed.permutation(np.frombuffer(seq, dtype=np.uint8)).tobytes()),
        ):
            earlier = old[name, mode]
            if earlier:
                previous_hits.extend(previous(spell(raw), earlier))
            counts = Counter()
            for x, dims, pat in matches(Local(raw)):
                assert valid(raw, x, dims, pat)
                counts["middle"] += 1
                seen = False
                for left, right, k, y in anchored(raw, x, dims, pat):
                    counts["anchored"] += 1
                    seen = True
                    keeps.append(
                        {
                            "book": name,
                            "mode": mode,
                            "x": x,
                            "y": y,
                            "dims": "".join(map(str, dims)),
                            "path": "".join(map(str, pat)),
                            "before_7": left,
                            "before_15": right,
                            "head": k,
                        }
                    )
                counts["any"] += int(seen)
            rows.append(
                {
                    "book": name,
                    "mode": mode,
                    "middle": counts["middle"],
                    "any": counts["any"],
                    "anchored": counts["anchored"],
                }
            )
        if j % 5 == 0:
            print("books", j, "placements", len(keeps), flush=True)
    write(directory / "anchor_prior.tsv", previous_hits)
    write(directory / "mixed_k.tsv", rows)
    write(directory / "mixed_k_pairs.tsv", keeps)


if __name__ == "__main__":
    run(output(__doc__))
