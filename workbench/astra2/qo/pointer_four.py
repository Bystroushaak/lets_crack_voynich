"""
Audit the two ordered four-step matches independently with one variable per source letter.
Test actual slot spacings and extension to all eleven line readings.
"""

import numpy as np
from common import write
from common import output
from bodies_next import show
from local54 import spelling
from itertools import product
from pointer_clear import CORE
from pointer_clear import SEED
from collections import Counter
from pointer_clear import books
from bodies_next import read_tsv
from itertools import combinations
from pointer_delta import possible
from pointer_clear import contact_ids

MODES = ("four", "pointer", "forget")
CLOCK = ("arbitrary", "shared", "ruler")


def before(events, mode):
    latest = {}
    for i, (p, x) in enumerate(events):
        if mode == "forget" and i and events[i - 1][0] % 4 + 1 != p:
            latest.clear()
        if mode == "four":
            j = i - 4 if i >= 4 else None
        else:
            j = latest.get(p)
        yield j
        latest[p] = i


def eliminate(lines, size):
    """Use columns for the original letters. Normalise and eliminate above and below each pivot."""
    a = np.asarray(lines, dtype=np.int64).reshape(-1, size) % 17
    pivots = []
    for j in range(size):
        k = len(pivots)
        hits = np.flatnonzero(a[k:, j])
        if not len(hits):
            continue
        row = k + int(hits[0])
        a[[k, row]] = a[[row, k]]
        z = (a[k] * pow(int(a[k, j]), -1, 17)) % 17
        a = (a - a[:, j, None] * z[None, :]) % 17
        a[k] = z
        pivots.append(j)
    free = [j for j in range(size) if j not in pivots]
    projection = np.zeros((size, len(free)), dtype=np.int64)
    projection[free] = np.eye(len(free), dtype=int)
    projection[pivots] = -a[: len(pivots), free] % 17
    assert not (a @ projection % 17).any()
    return projection


def neighbours(text, events, mode, kind, plant=None):
    assert len(text) == len(events)
    vocab = sorted(set(text))
    n = len(vocab)
    basis = np.eye(n, dtype=np.int64)
    vector = {v: basis[i] for i, v in enumerate(vocab)}
    equations = [vector[text[0]]]
    avoid = [a - b for a, b in combinations(basis, 2)]
    value = {}
    for c, (p, x), j in zip(text, events, before(events, mode), strict=True):
        if j is None:
            continue
        k = (p, x) if kind != "shared" else (0, x)
        v = vector[c] - vector[text[j]]
        if k in value:
            equations.append(v - value[k])
        else:
            value[k] = v
    slope = None
    for ((p, x), a), ((q, y), b) in combinations(value.items(), 2):
        if p != q:
            continue
        avoid.append(a - b)
        if kind == "ruler":
            scale = (a - b) * pow(x - y, -1, 17) % 17
            if slope is None:
                slope = scale
            else:
                equations.append(scale - slope)
    projection = eliminate(equations, n)
    restrictions = {tuple(map(int, v)) for v in np.asarray(avoid, dtype=np.int64).reshape(-1, n) @ projection % 17}
    if plant is None:
        free = possible(restrictions, projection.shape[1])
    else:
        expected = [(plant[k] - plant[text[0]]) % 17 for k in vocab]
        assert not (np.asarray(equations) @ expected % 17).any()
        free = tuple(
            expected[next(i for i, row in enumerate(projection) if row[j] == 1 and np.count_nonzero(row) == 1)]
            for j in range(projection.shape[1])
        )
        assert (projection @ free % 17).tolist() == expected
        assert all(sum(x * y for x, y in zip(row, free, strict=True)) % 17 for row in restrictions)
    if free is None:
        return None
    sol = projection @ np.asarray(free, dtype=np.int64) % 17
    states = {c: int(k) for c, k in zip(vocab, sol, strict=True)}
    turns = {k: int(v @ sol % 17) for k, v in value.items()}
    for c, (p, x), j in zip(text, events, before(events, mode), strict=True):
        if j is not None:
            k = (p, x) if kind != "shared" else (0, x)
            assert states[c] == (states[text[j]] + turns[k]) % 17
    assert len(set(states.values())) == n
    return projection.shape[1], states, turns


def controls():
    keys = [(p, x) for p in range(1, 5) for x in range(1, 18)]
    rng = np.random.default_rng(SEED + 4)
    for mode, kind in product(MODES, CLOCK):
        for trial in range(32):
            stream = [keys[i] for i in rng.integers(len(keys), size=44)] if trial < 16 else CORE * 2
            order = rng.permutation(17)
            shifts = {p: rng.permutation(17) for p in range(5)}
            word = []
            for (p, x), j in zip(stream, before(stream, mode), strict=True):
                value = word[j] if j is not None else int(rng.integers(17))
                if kind == "ruler":
                    v = p + 3 * x
                else:
                    v = shifts[0 if kind == "shared" else p][x - 1]
                word.append((value + v) % 17)
            raw = bytes(int(order[v]) for v in word)
            origin = {int(k): i for i, k in enumerate(order)} if trial < 16 else None
            assert neighbours(raw, stream, mode, kind, origin)
    assert not neighbours(bytes(range(4)) + bytes([0, 1, 2, 3, 1]), CORE[:9], "four", "arbitrary")
    print("144 planted assignments and 144 blind recoveries verified", flush=True)


def limits(text, events, left, mode):
    def possible_part(a, b):
        return neighbours(text[a:b], events[a:b], mode, "arbitrary") is not None

    end = left + len(CORE)
    assert possible_part(left, end)
    first = left
    while first and possible_part(first - 1, end):
        first -= 1
    last = end
    while last < len(text) and possible_part(left, last + 1):
        last += 1
    return left - first, last - end, int(possible_part(0, len(text)))


def normalized(states, turns):
    scale = pow(turns[4, 1], -1, 17)
    labels = {show([v]): j * scale % 17 for v, j in states.items()}
    moves = {k: t * scale % 17 for k, t in turns.items()}
    jump1 = (moves[1, 15] - moves[1, 8]) * pow(7, -1, 17) % 17
    jump3 = (moves[3, 15] - moves[3, 4]) * pow(11, -1, 17) % 17
    abc = "".join(next((v for v, j in labels.items() if j == i), "-") for i in range(17))
    detail = " ".join(f"{p}.{x}={moves[p,x]}" for p, x in sorted(moves))
    return {"circle": abc, "moves": detail, "slope1": jump1, "slope3": jump3}


def run(folder):
    controls()
    cases = read_tsv(folder / "pointer_delta_examples.tsv")
    paths = [r for r in read_tsv(folder / "pointer_paths.tsv") if r["table"] == "free" and r["policy"] == "any"]
    assert len(paths) == 11
    words = []
    results = []
    detail = []
    rng = np.random.default_rng(SEED)
    for group, book, source in books():
        alt = rng.permutation(np.frombuffer(source, np.uint8)).tobytes()
        for case in cases:
            if book != case["book"]:
                continue
            at = int(case["at"])
            actual = case["sample"] == "ordered"
            data = source if actual else alt
            raw = data[at : at + len(CORE)]
            assert case["lag"] == "4" and show(raw) == case["word"]
            if actual:
                words.extend(spelling(book, at))
            info = {"book": book, "sample": case["sample"], "at": at, "body": case["word"]}
            n, labels, turns = neighbours(raw, CORE, "four", "arbitrary")
            fixed = int(neighbours(raw, CORE, "four", "ruler") is not None)
            shared = int(neighbours(raw, CORE, "four", "shared") is not None)
            note = normalized(labels, turns) if actual else {}
            if actual:
                assert n == 1 and note["slope1"] not in (note["slope3"], 17 - note["slope3"])
                assert not fixed and not shared
            row = dict(
                **info,
                n=n,
                shared=shared,
                ruler=fixed,
                **{k: note.get(k, "") for k in ("circle", "moves", "slope1", "slope3")},
            )
            results.append(row)
            print(row, flush=True)
            for path in paths:
                left = int(path["first"])
                events = contact_ids(path["whole"])
                assert events[left : left + 24] == CORE
                text = data[at - left : at - left + len(events)]
                for mode in MODES:
                    a, b, success = limits(text, events, left, mode)
                    v = dict(
                        **info,
                        id=path["id"],
                        changes=path["changes"],
                        mode=mode,
                        before=show(text[:left]),
                        after=show(text[left + 24 :]),
                        left=a,
                        right=b,
                        full=success,
                    )
                    detail.append(v)
                    if actual and path["changes"] == "5 10 48":
                        print(v, flush=True)
    assert len(results) == len(cases)
    write(folder / "pointer_four.tsv", results)
    write(folder / "pointer_four_words.tsv", words)
    write(folder / "pointer_four_edges.tsv", detail)
    print(Counter((z["sample"], z["mode"], z["full"]) for z in detail), flush=True)


if __name__ == "__main__":
    run(output(__doc__))
