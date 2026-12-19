"""Replay both f78r passages with two ways of entering k and a fixed destination."""

import csv
import numpy as np
from anchor import FIRST
from common import write
from anchor import SECOND
from common import output
from mixed_k import Local
from mixed_k import valid
from mixed_k import matches
from steps_fast import find
from anchor_spokes import DA
from mixed_k import anchored
from itertools import product
from anchor_spokes import tree
from collections import Counter
from functools import lru_cache
from patterns import references
from return_reader import NAMES
from anchor_spokes import family
from anchor_spokes import splits
from anchor_spokes import ACTIONS
from anchor_spokes import physical
from collections import defaultdict

LEFT = "qokalotedy" + FIRST.replace(" ", "")
RIGHT = "qokchdy" + SECOND.replace(" ", "")
BEFORE = tuple(a + t for a, t in product(splits("al"), splits("otedy")))
PREV = tuple(splits("chdy"))


def pieces(s):
    out = []
    start = "Q"
    labels = []
    for unit in s:
        labels.append(unit)
        if family(unit) in ("Q", "K"):
            out.append((start, tuple(labels)))
            start = family(unit)
            labels = []
    if labels:
        out.append((start, tuple(labels)))
    return out


def attach(text, start, paths):
    for origin, labels in paths:
        msg = text[start : start + len(labels)]
        if len(msg) < len(labels):
            return
        yield origin, msg, labels
        start += len(labels)


@lru_cache(None)
def schedules(dims, path, left, right, head):
    p, a, b = dims
    i, t, j, u, c = path
    first = "qo" if p == 1 else "q"
    pos = (p, 3 - p)
    marker = tuple("qo" if n == 1 else "q" for n in pos)
    pre = ("k",) if p == 1 else ("o", "k")
    actions = tuple((k, r) for k, r in ACTIONS if k != "k" and len(r) == b)
    plain = next(r for k, r in ACTIONS if k == "k" and len(r) == a)
    plans = []
    for (long, rem), prefix, prior in product(actions, BEFORE, PREV):
        if len(prefix) + 1 != left or len(prior) + 1 != right:
            continue
        take = (pre + plain, ("o",) * (pos[1] - 1) + (long,) + rem)
        top = (
            pre
            + prefix
            + (marker[i],)
            + take[i]
            + (marker[t],)
            + take[t]
            + DA[c]
            + (marker[j],)
            + take[j]
            + (marker[u],)
            + take[u]
        )
        assert first + "".join(top) == LEFT
        for (next_k, after), last in product(ACTIONS, DA.values()):
            if (next_k == "k" and after != plain) or (next_k == long and after != rem):
                continue
            if (next_k == ("k", long)[t]) and last != DA[c]:
                continue
            bottom = pre + prior + (marker[head],) + take[head] + ("o", next_k) + after + last
            assert first + "".join(bottom) == RIGHT
            plans.append((tuple(pieces(top)), tuple(pieces(bottom))))
    return plans


@lru_cache(None)
def positions(labels):
    out = []
    n = 0
    for start, units in labels:
        out.append((start, n, n + len(units), units))
        n += len(units)
    return out


def admissible(seq, dims, path, x, y, left, right, head):
    a = x - left - dims[0]
    b = y - right - dims[0]
    assert 0 <= a < x < y
    for top, bottom in schedules(dims, path, left, right, head):
        if b + positions(bottom)[-1][2] > len(seq):
            continue
        p = tuple((s, seq[a + i : a + j], w) for s, i, j, w in positions(top))
        q = tuple((s, seq[b + i : b + j], w) for s, i, j, w in positions(bottom))
        if tree(p + q):
            yield p, q


def reduced(paths):
    """Reject inconsistent equations or two letters forced onto the same residue."""
    symbols = sorted({c for o, txt, labels in paths for c in txt})
    ordered = []
    for start, msg, labels in paths:
        f = family(labels[-1])
        if f not in ("K", "Q"):
            continue
        rhs = int(f == "Q") - int(start == "Q")
        ordered.append([msg.count(c) for c in symbols] + [rhs % 17])
    pivot = []
    for i in range(len(symbols)):
        n = len(pivot)
        k = next((k for k in range(n, len(ordered)) if ordered[k][i]), None)
        if k is None:
            continue
        ordered[n], ordered[k] = ordered[k], ordered[n]
        r = ordered[n]
        inverse = pow(r[i], -1, 17)
        ordered[n] = [a * inverse % 17 for a in r]
        for j, t in enumerate(ordered):
            if j != n and t[i]:
                ordered[j] = [(a - t[i] * b) % 17 for a, b in zip(t, ordered[n])]
        pivot.append(i)
    if any(v[-1] for v in ordered[len(pivot) :]):
        return False
    vectors = []
    for i in range(len(symbols)):
        if i not in pivot:
            vec = [int(i == k) for k in range(len(symbols))] + [0]
        else:
            row = ordered[pivot.index(i)]
            vec = [-b % 17 if k not in pivot else 0 for k, b in enumerate(row[:-1])] + [row[-1]]
        vectors.append(tuple(vec))
    return len(set(vectors)) == len(vectors)


def plant():
    # Key 1, home 19 of I575. Extend k reached from 47 to ked, leave k bare from 53.
    left = "aalrnrgh" + "aibfi" + "ogmesn" + "ogmm" + "aibf"
    right = "afldf" + "ogmicibfbb"
    seq = left + "l" * 74 + right
    x = 8
    y = len(seq) - 10
    dims = (1, 3, 1)
    path = (0, 1, 1, 0, 2)
    raw = bytes(NAMES.index(c) for c in seq)
    assert valid(raw, x, dims, path)
    assert (x, dims, path) in set(matches(Local(raw)))
    assert (7, 4, 1, y) in set(anchored(raw, x, dims, path))
    divisions = set()
    hit = False
    for top, bottom in admissible(seq, dims, path, x, y, 7, 4, 1):
        assert tuple(attach(seq, 0, [(s, t) for s, m, t in top])) == top
        assert tuple(attach(seq, y - 5, [(s, t) for s, m, t in bottom])) == bottom
        paths = top + bottom
        if not reduced(paths):
            continue
        if physical(paths, 17, True, (18,)) == 19:
            assert find(paths, True, residue=1)
            divisions.update(unit for s, m, units in paths for unit in units if unit in ("ke", "ked"))
            if any("ked" in units for s, m, units in paths) and physical(paths, 17, True, (18,), fixed=True) == 19:
                assert find(paths, True, fixed=True, residue=1)
                hit = True
            assert all(("q" if start == "Q" else "k") not in u[:-1] for start, m, u in paths)
    assert divisions == {"ke", "ked"}
    assert hit
    assert not reduced([("K", "a", ("q",)), ("K", "b", ("q",))])
    assert not reduced([("K", "a", ("q",)), ("K", "a", ("k",))])
    print("planted mixed k trace found from .7 and .15 with both cuts, direct home 19 verified", flush=True)


def trace(entries):
    return " ".join("/".join(labels) for start, txt, labels in entries)


def collect(row, seq, examples):
    dims = tuple(map(int, row["dims"]))
    path = tuple(map(int, row["path"]))
    left, right, head = (int(row[k]) for k in ("before_7", "before_15", "head"))
    x, y = int(row["x"]), int(row["y"])
    assert valid(seq, x, dims, path)
    counts = Counter()
    for top, bottom in admissible(seq, dims, path, x, y, left, right, head):
        counts["trie"] += 1
        paths = top + bottom
        if not reduced(paths):
            continue
        counts["algebra"] += 1
        details = {}
        home = find(paths, False, details=details)
        if home:
            counts["physical"] += 1
        strict = {}
        forced = find(paths, True, details=strict) if home else 0
        if forced:
            counts["forced"] += 1
        examples.append(
            dict(
                **row,
                top=trace(top),
                msg7=" ".join(m for s, m, t in top),
                bottom=trace(bottom),
                msg15=" ".join(m for s, m, t in bottom),
                **details,
                forced_home=forced,
                forced_input=strict.get("input", ""),
                forced_trace=strict.get("trace", ""),
            )
        )
    return dict(
        **row,
        length=y - x,
        trie=counts["trie"],
        algebra=counts["algebra"],
        physical=counts["physical"],
        forced=counts["forced"],
    )


def run(directory):
    plant()
    selected = defaultdict(list)
    with (directory / "mixed_k_pairs.tsv").open() as handle:
        for r in csv.DictReader(handle, delimiter="\t"):
            selected[r["book"], r["mode"]].append(r)
    seed = np.random.default_rng(780715)
    rows = []
    examples = []
    for i, (name, seq) in enumerate(references(), 1):
        dealt = seed.permutation(np.frombuffer(seq, dtype=np.uint8)).tobytes()
        for mode, raw in (("source", seq), ("shuffled", dealt)):
            sample = selected[name, mode]
            if sample:
                text = "".join(NAMES[c] for c in raw)
                rows.extend(collect(row, text, examples) for row in sample)
        if i % 5 == 0:
            print("books", i, "considered", len(rows), "after algebra", len(examples), flush=True)
    write(directory / "mixed_k_checks.tsv", rows)
    if examples:
        write(directory / "mixed_k_cases.tsv", examples)
    out = []
    for mode in ("source", "shuffled"):
        for least in (0, 56):
            active = [r for r in rows if r["mode"] == mode and r["length"] >= least]
            summary = {"mode": mode, "minimum": least, "candidates": len(active)}
            for field in ("trie", "algebra", "physical", "forced"):
                keep = [r for r in active if r[field]]
                summary[field] = len(keep)
                summary[field + "_positions"] = len({(r["book"], r["x"], r["y"]) for r in keep})
            out.append(summary)
            print(summary, flush=True)
    write(directory / "mixed_k_summary.tsv", out)


if __name__ == "__main__":
    run(output(__doc__))
