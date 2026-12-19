"""
Find the shortest possible fixed inner contacts on the eight words of f66r.54.
"""

from short54 import A
from short54 import B
from short54 import C
from short54 import D
from short54 import E
from short54 import F
from common import steps
from common import write
from short54 import LINE
from short54 import ways
from common import output
from short54 import validate
from collections import deque
from itertools import product
from collections import Counter
from functools import lru_cache
from anchor_spokes import PIECES
from anchor_spokes import splits
from itertools import combinations

ORDER = (E, F, D, C, B, A)
OCCURS = Counter(LINE)


@lru_cache(None)
def inner(mark):
    return tuple(sorted({j % 17 + 1 for r, j in PIECES[mark] if r != 1}))


def footprint(piece):
    return frozenset(w for w in piece if not w.startswith("q"))


@lru_cache(None)
def cuts(word):
    return tuple(sorted((t for t in splits(word) if all(inner(w) for w in footprint(t))), key=lambda t: (len(t), t)))


@lru_cache(80000)
def restricted(terms):
    if not terms:
        return None
    match = {}

    def add(u, path):
        for slot in inner(u):
            if slot in path:
                continue
            path.add(slot)
            if slot not in match or add(match[slot], path):
                match[slot] = u
                return True
        return False

    for w in sorted(terms, key=lambda u: (len(inner(u)), u)):
        used = set()
        if not add(w, used):
            conflict = tuple(sorted([w] + [match[k] for k in used]))
            assert len({k for t in conflict for k in inner(t)}) < len(conflict)
            return conflict
    return None


def prefix_free(terms):
    return all(not a.startswith(b) and not b.startswith(a) for a, b in combinations(terms, 2))


@lru_cache(80000)
def collision(terms):
    """
    Return shortest total number of contacts giving two parses of the same inscription.
    """
    chunks = sorted(terms)
    seen = set()
    todo = deque()
    for x, y in combinations(chunks, 2):
        if y.startswith(x):
            todo.append((y[len(x) :], (x,), (y,)))

    while todo:
        extra, a, b = todo.popleft()
        if extra in seen:
            continue
        seen.add(extra)
        for u in chunks:
            if extra == u:
                assert a + (u,) != b and "".join(a + (u,)) == "".join(b)
                return a + (u,), b
            if extra.startswith(u):
                todo.append((extra[len(u) :], a + (u,), b))
            if u.startswith(extra):
                todo.append((u[len(extra) :], b, a + (u,)))
    return None


def all_sets(words=ORDER, limit=35):
    """
    Repeated words use the cheapest allowed cut to get a necessary bound.
    """
    cases = {frozenset(): (0, ())}
    counts = []
    for i, word in enumerate(words):
        bucket = {}
        tested = Counter()
        suffix = sum(len(cuts(w)[0]) * OCCURS[w] for w in words[i + 1 :])
        for old, (prior, history) in cases.items():
            for choice in cuts(word):
                cost = prior + len(choice) * OCCURS[word]
                if cost + suffix > limit:
                    break
                terms = old | footprint(choice)
                if terms not in bucket or bucket[terms][0] > cost:
                    bucket[terms] = cost, history + (choice,)
        cases = {}
        for terms, (cost, history) in bucket.items():
            clash = collision(terms)
            if clash and sum(map(len, clash)) <= 8:
                tested["collision"] += 1
                continue
            if restricted(terms):
                tested["slots"] += 1
                continue
            if clash:
                tested["long"] += 1
            cases[terms] = cost, history
        counts.append(
            {
                "last": word,
                "n": len(bucket),
                "blocked": tested["slots"],
                "clash": tested["collision"],
                "passed": len(cases),
                "long": tested["long"],
                "best": min((j + suffix for j, _ in cases.values()), default=-1),
            }
        )
    return cases, counts


def map_sites(terms):
    rank = sorted(terms, key=lambda u: (len(inner(u)), u))

    def visit(i, taken, assigned):
        if i == len(rank):
            yield dict(assigned)
            return
        w = rank[i]
        for k in inner(w):
            if k not in taken:
                yield from visit(i + 1, taken | {k}, {**assigned, w: k})

    yield from visit(0, set(), {})


def inspect_short():
    assert inner("kee") == inner("keeo") == inner("ke") == (12, 16) and inner("keeod") == (12,)
    assert inner("dar") == (11, 16) and inner("dy") == (11,)
    assert not inner("ked")
    cases = []
    for a, e, f in product(ways(A), ways(E), ways(F)):
        terms = footprint(a + e + f)
        if "ked" in terms:
            assert restricted(terms)
            verdict = "ked"
        elif "dar" in terms:
            assert restricted(terms)
            verdict = "dar"
        else:
            assert {"o", "od", "dy", "y"} <= terms and collision(terms)
            verdict = "ody"
        cases.append({"start": "|".join(a), "seventh": "|".join(e), "eighth": "|".join(f), "cause": verdict})
    assert len(cases) == 12
    return cases


def controls():
    assert not collision(frozenset(("k", "ke", "o")))
    assert collision(frozenset(("k", "ke", "e"))) == (("k", "e"), ("ke",))
    assert not restricted(frozenset(("ke", "kee", "dar")))
    assert restricted(frozenset(("ke", "kee", "dar", "dy")))
    assert all(not collision(terms) for terms in (frozenset("abcd"), frozenset(["o", "aiin", "al"])))
    pool = ["d", "dy", "y", "o", "od", "ke", "e", "k"]
    for m in range(1, 5):
        for sub in combinations(pool, m):
            possible = set()
            samples = {}
            for n in range(1, 5):
                for v in product(sub, repeat=n):
                    w = "".join(v)
                    if w in samples:
                        possible.add(len(samples[w]) + len(v))
                    samples.setdefault(w, v)
            answer = collision(frozenset(sub))
            if possible:
                assert answer and sum(map(len, answer)) <= min(possible)
            else:
                assert not answer or max(map(len, answer)) > 4
            assert bool(restricted(frozenset(sub))) == (next(map_sites(sub), None) is None)
    print("162 small vocabularies checked by literal enumeration", flush=True)


def swap():
    pair = ("o", "dy"), ("od", "y")
    keys = {w: sorted(j + 1 for r, j in PIECES[w] if r != 1) for w in sum(pair, ())}
    valid = Counter()
    for values in product(*keys.values()):
        choice = dict(zip(keys, values, strict=True))
        if len({j % 17 for j in values}) != 4:
            continue
        a, b = pair
        assert "".join(a + b) == "".join(b + a) == "odyody"
        for h in range(1, 18):
            board = steps(h - 1, 0)[0]
            paths = []
            for trail in (a + b, b + a):
                s = 1
                order = []
                for u in trail:
                    s = board[s - 1][choice[u] - 1] + 1
                    order.append(s)
                paths.append(order)
            assert paths[0][-1] == paths[1][-1]
            barred = {(53 - s + 1) % 17 for path in paths for s in path}
            assert len(barred) <= 7
            for origin in range(1, 18):
                if origin % 17 in barred:
                    continue
                ends = []
                for trail in (a + b, b + a):
                    s = origin
                    for u in trail:
                        s = board[s - 1][choice[u] - 1] + 1
                        assert (s - 53) % 17
                    ends.append(s)
                assert ends[0] == ends[1]
            valid[17 - len(barred)] += 1
    return [{"free": k, "trials": n} for k, n in sorted(valid.items())]


def run(folder):
    validate()
    controls()
    write(folder / "inner54_short.tsv", inspect_short())
    verified = swap()
    write(folder / "inner54_swap.tsv", verified)
    print("Free residues", verified, flush=True)
    passing, counts = all_sets()
    write(folder / "inner54_stage.tsv", counts)
    rows = []
    for terms, (cost, takes) in sorted(passing.items(), key=lambda kv: (kv[1][0], sorted(kv[0]))):
        words = dict(zip(ORDER, takes, strict=True))
        conflict = collision(terms)
        rows.append(
            {
                "length": cost,
                "prefix": int(prefix_free(terms)),
                "used": len(terms),
                "long": int(bool(conflict)),
                "terms": " ".join(sorted(terms)),
                "witness": " ".join("|".join(words[w]) for w in LINE),
            }
        )
    print("Stages", counts, flush=True)
    if rows:
        write(folder / "inner54_sets.tsv", rows)
        print(Counter((r["length"], r["prefix"]) for r in rows), rows[:4], flush=True)


if __name__ == "__main__":
    run(output(__doc__))
