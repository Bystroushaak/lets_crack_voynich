"""
Can the instrument simply be left in place at a line break?
Test agreed suffixes joined to agreed prefixes in the same paragraph.
"""

import random
from common import write
from common import output
from gate_four import TOP
from gate_four import use
from gate_copy import SEED
from gate_four import NAMES
from gate_four import starts
from gate_rows import joined
from zero_words import split
from gate_rows import collect
from typing import NamedTuple
from collections import Counter
from functools import lru_cache
from bodies_next import read_tsv
from gate_four_check import kept
from collections import defaultdict


class Pair(NamedTuple):
    page: str
    before: str
    after: str
    left: tuple[str, ...]
    right: tuple[str, ...]


def shared(z, t):
    if len(z) != len(t) or any(r.part != 1 for r in z + t):
        return ()
    result = []
    for i, (a, b) in enumerate(zip(z, t, strict=True)):
        ok = a.written == b.written and a.written and "?" not in a.written
        ok = ok and all(not x.uncertain and len(x.variants) == 1 and x.before == (" " if i else "|") for x in (a, b))
        ok = ok and (i + 1 == len(z) or (z[i + 1].before == t[i + 1].before == " "))
        result.append(a.written if ok and split(a.written.removeprefix("q")) is not None else "")
    if joined(z) and joined(z) == joined(t):
        assert tuple(result) == tuple(w if split(w.removeprefix("q")) is not None else "" for w in joined(z))
    return result


def gather():
    z, za = collect("zl")
    t, ta = collect("it")
    clean = {line: shared(r, t[line]) for line, r in z.items() if line in t}
    for b, a in za.items():
        if ta.get(b) != a or a not in clean or b not in clean:
            continue
        if int(b.split(".")[-1]) != 1 + int(a.split(".")[-1]):
            continue
        assert z[a][0].page == z[b][0].page
        x = clean[a]
        y = clean[b]
        if not x or not y or not x[-1] or not y[0]:
            continue
        left = tuple(x[len(x) - x[::-1].index("") :] if "" in x else x)
        right = tuple(y[: y.index("")] if "" in y else y)
        assert left and right and all(left + right)
        yield Pair(z[a][0].page, a, b, left, right)


@lru_cache(None)
def pairs(w, cmd):
    return tuple(kept(w, cmd))


def possible(a, b):
    return {(r - e) % 68 for _, e in a for r, _ in b}


def record(row, i, card):
    a = pairs(row.left, card)
    b = pairs(row.right, card)
    shifts = possible(a, b)
    ok = 0 in shifts
    assert bool(pairs(row.left + row.right, card)) == ok
    if not ok or row.before in ("f88r.27", "f76v.36"):
        for words in [row.left, row.right, row.left + row.right]:
            lifted = tuple((s, e) for s, _, e in starts(" ".join(words), commands=card))
            assert lifted == pairs(words, card)
    return {
        "card": i,
        "page": row.page,
        "before": row.before,
        "after": row.after,
        "left": " ".join(row.left),
        "right": " ".join(row.right),
        "left_q": int(any(w.startswith("q") for w in row.left)),
        "right_q": int(any(w.startswith("q") for w in row.right)),
        "exit": " ".join(map(str, sorted({v for _, v in a}))),
        "entry": " ".join(str(s) for s, _ in b),
        "both": int(bool(a and b)),
        "passes": int(ok),
        "rotations": " ".join(map(str, sorted(shifts))),
    }


def buckets(data, side):
    result = defaultdict(list)
    for i, w in enumerate(data):
        result[
            (
                w.page if side else "*",
                any(t.startswith("q") for t in w.left),
                any(t.startswith("q") for t in w.right),
                len(w.right) > 1,
            )
        ].append(i)
    return list(result.values())


def shuffled(data, side, draws=199):
    rng = random.Random(SEED + 606 + int(side))
    left = [sum(1 << (e - 1) for e in {t for _, t in pairs(w.left, TOP)}) for w in data]
    right = [sum(1 << (a - 1) for a, _ in pairs(w.right, TOP)) for w in data]
    bins = buckets(data, side)
    after = list(range(len(data)))
    movable = sum(len(g) for g in bins if len(g) > 1)
    for draw in range(draws + 1):
        if draw:
            for g in bins:
                for i, j in zip(g, rng.sample(g, len(g)), strict=True):
                    after[i] = j
        failures = sum(not (x & right[j]) for x, j in zip(left, after, strict=True))
        moved = sum(i != j for i, j in enumerate(after))
        changed = sum(data[i].right != data[j].right for i, j in enumerate(after))
        yield {
            "side": int(side),
            "draw": draw,
            "pairs": len(data),
            "movable": movable,
            "moved": moved,
            "changed": changed,
            "fail": failures,
        }


def controls():
    rng = random.Random(SEED + 605)
    for k in range(68):
        s = rng.randint(1, 68)
        first = " ".join("".join(rng.choices(NAMES, k=rng.randint(1, 6))) for _ in range(3))
        second = " ".join("".join(rng.choices(NAMES, k=rng.randint(1, 6))) for _ in range(3))
        a, x = use(first, s)
        b, _ = use(second, 1 + (x + k - 1) % 68)
        assert k in possible(kept(a.split(), TOP), kept(b.split(), TOP))
    assert not possible([(1, 5), (3, 5)], [(4, 6), (2, 9)]) & {0, 1, 2}
    assert possible([(1, 5), (3, 5)], [(4, 6), (2, 9)]) == {65, 67}


def run(folder):
    controls()
    cards = [tuple(r["actions"].split()) for r in read_tsv(folder / "gate_cards.tsv")]
    data = list(gather())
    actual = []
    turns = []
    deals = []
    strict = {
        r["left"]
        for r in read_tsv(folder / "gate_row_joins.tsv")
        if int(r["right"].split(".")[-1]) == 1 + int(r["left"].split(".")[-1])
    }
    assert strict <= {r.before for r in data}
    for i, card in enumerate(cards, 1):
        bound = [row for row in data if pairs(row.left, card) and pairs(row.right, card)]
        cases = [record(r, i, card) for r in data]
        actual.extend(cases)
        counts = Counter(x for row in bound for x in possible(pairs(row.left, card), pairs(row.right, card)))
        print(
            i,
            len(data),
            len(bound),
            counts[0],
            max(counts.values()),
            "best",
            [x for x, v in counts.items() if v == max(counts.values())][:6],
            flush=True,
        )
        for t in range(68):
            turns.append({"card": i, "step": t, "joints": len(data), "testable": len(bound), "passes": counts[t]})
        if i == 1:
            for side in [0, 1]:
                sample = list(shuffled(bound, side))
                assert sample[0]["fail"] == len(bound) - counts[0]
                print("deals", side, Counter(t["fail"] for t in sample[1:]), flush=True)
                deals.extend(sample)
    write(folder / "gate_seam.tsv", actual)
    write(folder / "gate_seam_angles.tsv", turns)
    write(folder / "gate_seam_deals.tsv", deals)


if __name__ == "__main__":
    run(output(__doc__))
