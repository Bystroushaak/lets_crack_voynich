"""Require compatible ordinary input prefixes and a mixed row across the two triple tests."""

import csv
from common import folio
from common import write
from diverge import Book
from three import pieces
from common import output
from diverge import needs
from diverge import spell
from common import latin17
from diverge import demand
from diverge import capacities
from collections import Counter
from patterns import references
from diverge import literal_match
from collections import defaultdict


def keys(directory):
    bins = defaultdict(set)
    with (directory / "diverge_three_matches.tsv").open() as handle:
        for r in csv.DictReader(handle, delimiter="\t"):
            bins[r["book"], r["word"]].add((r["key"], r["order"], r["terminal"]))
    return bins


def describe(code):
    parts, path, last = code
    widths = tuple(map(int, path))
    transitions = dict(zip(widths, (*widths[1:], int(last))))
    size = max(widths)
    blocks = {size + 1 - c: bytes(latin17.fold(t)) for c, t in enumerate(parts.split(), 1)}
    assert all(len(s) == n for n, s in blocks.items())
    return blocks, transitions


def prefix(code):
    return tuple(s[:n] for s, n in zip(code[0].split(), (3, 2, 1)))


def fork(a, b):
    return all(x[n] != y[n] for x, y, n in zip(a[0].split(), b[0].split(), (3, 2, 1)))


def compatible(s, a):
    common = len(a) - 4
    return len(s) == len(a) - 1 and s[:common] == a[:common] and s[common] != a[common]


def matches(book, a_key, b_key=None):
    """Match AABBA with any legal B assignments, or a supplied pair of keys."""
    a, next_a = describe(a_key)
    if b_key:
        b, next_b = describe(b_key)
        assert all(compatible(b[j - 1], s) for j, s in a.items())

    for x in a:
        y = next_a[x]
        first = a[x] + a[y]
        if first not in book:
            continue
        z = next_a[y]
        index = -1
        while True:
            index = book.find(first, index + 1)
            if index < 0:
                break
            before = index + len(first)
            bz = book[before : before + z - 1]
            if not compatible(bz, a[z]):
                continue
            after = before + z - 1
            for w in a:
                bw = book[after : after + w - 1]
                if not compatible(bw, a[w]) or (w == z and bz != bw):
                    continue
                last = after + w - 1
                for u in a:
                    if w == z and u != w:
                        continue
                    if book[last : last + u - 1] != a[u][:-1]:
                        continue
                    if b_key and (bz != b[z - 1] or bw != b[w - 1] or next_b[z - 1] != w - 1 or next_b[w - 1] != u - 1):
                        continue
                    yield index, (x, y, z - 1, w - 1, u - 1)


def plant():
    a = ("abcdefg hilmno rstua", "765", "6")
    b = ("abcrst hirst ruct", "654", "5")
    assert prefix(a) == prefix(b) and fork(a, b)
    # 7 -> 6 -> 5. For B, 4 -> 5 -> 4. Finish on ordinary A at cut 3.
    text = bytes(latin17.fold("abcdefg hilmno ruct hirst rstu"))
    assert list(matches(text, a, b)) == [(0, (7, 6, 4, 5, 4))]
    assert list(matches(text, a))
    assert not list(matches(text[:-1] + bytes([0]), a, b))
    for tr in ("zl", "it"):
        row = folio("f75r", tr)["f75r.38"][:5]
        assert [w.written for w in row] == ["qokeedy"] * 2 + ["qokedy"] * 2 + ["qokeedy"]
    print("planted mixed chain, missing last letter and actual spellings checked", flush=True)


def example_table(data, hist):
    bounds = demand(hist, "qokeedy")
    dims = needs(bounds)
    book = Book(data)
    for start, abc, arcs in [(10745, (7, 6, 7), {7: 6, 6: 7}), (20982, (5, 6, 5), {6: 5, 5: 6})]:
        key = pieces(data, abc, start)
        scores = dict(zip(dims, capacities(book, arcs, key, key, dims, 7)))
        direct = Counter()
        for i, c in enumerate(data):
            for a, x in key.items():
                if c == x[0] and data.startswith(x[:-1], i):
                    direct[literal_match(data[i : i + 35], key, a, "qokeedy", arcs)] += 1
        for m, v in scores.items():
            assert v == sum(k for t, k in direct.items() if t >= m)
        if start == 10745:
            assert spell(data[start : start + 26]) == "uirtutemhabet" * 2
            assert scores[23] == scores[24] == 1
        for m, (x, total) in bounds.items():
            yield {
                "start": start,
                "block1": spell(key[abc[0]]),
                "block2": spell(key[abc[1]]),
                "m": m,
                "need_x": x,
                "exact": scores[m] - scores[m + 1],
                "need_total": total,
                "at_least": scores[m],
            }


def run(directory):
    plant()
    bins = keys(directory)
    with (directory / "diverge_demand.tsv").open() as handle:
        hist = list(csv.DictReader(handle, delimiter="\t"))
    summary, links, details = [], [], []
    for name, seq in references():
        if name == "latin_herbarium_egerton747":
            write(directory / "egerton.tsv", example_table(seq, hist))
        a_keys = bins[name, "qokeedy"]
        if not a_keys:
            continue
        b_keys = bins[name, "qokedy"]
        by_prefix = defaultdict(list)
        for k in sorted(b_keys):
            by_prefix[prefix(k)].append(k)
        agree = diverge = free = joint = 0
        for a in sorted(a_keys):
            any_b = list(matches(seq, a))
            free += bool(any_b)
            details.append(
                {
                    "book": name,
                    "blocks": a[0],
                    "order": a[1],
                    "terminal": a[2],
                    "any_b": len(any_b),
                    "first": any_b[0][0] if any_b else -1,
                }
            )
            for b in by_prefix[prefix(a)]:
                agree += 1
                ok = fork(a, b)
                diverge += ok
                mixed = list(matches(seq, a, b)) if ok else []
                joint += bool(mixed)
                links.append(
                    {"book": name, "a": " / ".join(a), "b": " / ".join(b), "fork": int(ok), "mixed": len(mixed)}
                )
        summary.append(
            {
                "book": name,
                "a": len(a_keys),
                "b": len(b_keys),
                "prefix": agree,
                "fork": diverge,
                "mixed": joint,
                "mixed_with_any_b": free,
            }
        )
        print(summary[-1], flush=True)
    write(directory / "cross.tsv", summary)
    write(directory / "cross_joint.tsv", links)
    write(directory / "cross_free.tsv", details)


if __name__ == "__main__":
    run(output(__doc__))
