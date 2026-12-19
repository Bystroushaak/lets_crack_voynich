"""
Can each of the six recurring pointer contacts mean a fixed movement from a previous letter?
All labels on the source circle and all contact movements are free modulo 17.
"""

import random
import numpy as np
from common import write
from common import output
from bodies_next import show
from itertools import product
from pointer_clear import CORE
from pointer_clear import SEED
from collections import Counter
from pointer_clear import audit
from pointer_clear import books
from itertools import combinations
from collections import defaultdict

LAGS = (1, 2, 4)
IDS = tuple(sorted(set(CORE)))
SIZE = len(CORE)
INVERSE = {i: pow(i, -1, 17) for i in range(1, 17)}


def unit(k, n):
    return tuple(int(i == k) for i in range(n))


def difference(x, y):
    return tuple((a - b) % 17 for a, b in zip(x, y, strict=True))


def zero(v):
    return not any(v)


def normal(v):
    if zero(v):
        return v
    scale = INVERSE[next(x for x in v if x)]
    return tuple((x * scale) % 17 for x in v)


def positions(lag):
    """First position zero by translation. The other initial places are arbitrary."""
    width = len(IDS) + lag - 1
    moves = {pair: unit(i + lag - 1, width) for i, pair in enumerate(IDS)}
    rows = []
    for i, contact in enumerate(CORE):
        if i < lag:
            rows.append(unit(i - 1, width))
        else:
            rows.append(tuple((a + b) % 17 for a, b in zip(rows[i - lag], moves[contact], strict=True)))
    return rows, moves


def equivalent(rows):
    groups = defaultdict(list)
    for i, j in combinations(range(len(rows)), 2):
        v = normal(difference(rows[i], rows[j]))
        assert not zero(v)
        groups[v].append((i, j))
    return sorted([g for g in groups.values() if len(g) > 1], key=len, reverse=True)


def candidates(text, groups):
    """Proportional differences vanish together. Test that directly on the source."""
    a = np.frombuffer(text, np.uint8)
    n = len(text) - SIZE + 1
    if n < 1:
        return np.empty(0, np.int32)
    result = np.arange(n, dtype=np.int32)
    for (i, j), *others in groups:
        same = a[result + i] == a[result + j]
        for x, y in others:
            ok = (a[result + x] == a[result + y]) == same
            same = same[ok]
            result = result[ok]
        if not len(result):
            break
    return result


def reduce_row(row, base):
    for j, key in base:
        if row[j]:
            m = row[j]
            row = tuple((a - m * b) % 17 for a, b in zip(row, key, strict=True))
    return row


def restrictions(phrase, rows):
    """Eliminate every equality implied by the proposed source, in echelon order."""
    seen = {}
    base = []
    for c, v in zip(phrase, rows, strict=True):
        if c in seen:
            row = reduce_row(difference(v, seen[c]), base)
            if not zero(row):
                j = next(i for i, w in enumerate(row) if w)
                base.append((j, normal(row)))
                if len(base) == len(v):
                    return base, seen
        else:
            seen[c] = v
    return base, seen


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True)) % 17


def possible(conditions, n):
    """Every condition has to be nonzero. Fix the scale by the first nonzero variable."""
    if any(zero(v) for v in conditions):
        return None
    blocked = [[] for _ in range(n)]
    for v in conditions:
        j = max(i for i, x in enumerate(v) if x)
        blocked[j].append(v)
    value = [0] * n

    def search(i, start):
        if i == n:
            return tuple(value)
        forbidden = {(-INVERSE[v[i]] * sum(v[j] * value[j] for j in range(i))) % 17 for v in blocked[i]}
        for k in range(17 if start else 2):
            if k not in forbidden:
                value[i] = k
                answer = search(i + 1, start or bool(k))
                if answer is not None:
                    return answer
        return None

    return search(0, False)


def solve(phrase, rows, moves):
    base, seen = restrictions(phrase, rows)
    n = len(rows[0])
    if len(base) == n and len(seen) > 1:
        return "full", None
    indices = sorted(set(range(n)) - {i for i, _ in base})

    def project(row):
        v = reduce_row(row, base)
        return tuple(v[i] for i in indices)

    result = [project(v) for v in seen.values()]
    if len(set(result)) != len(result):
        return "same", None
    different = {normal(difference(a, b)) for a, b in combinations(result, 2)}
    for ((p, _), v), ((q, _), w) in combinations(moves.items(), 2):
        if p == q:
            z = project(difference(v, w))
            if zero(z):
                return "contact", None
            different.add(normal(z))
    free = possible(different, len(indices))
    if free is None:
        return "finite", None
    x = [0] * n
    for j, v in zip(indices, free, strict=True):
        x[j] = v
    for j, row in reversed(base):
        x[j] = -dot(row, x) % 17
    return "possible", tuple(x)


def verify(phrase, key, lag):
    """Rebuild the assignment by actual circular addition and check one-to-one reading."""
    seq = [0, *key[: lag - 1]]
    moves = dict(zip(IDS, key[lag - 1 :], strict=True))
    for i in range(lag, SIZE):
        seq.append((seq[i - lag] + moves[CORE[i]]) % 17)
    assert len(set(phrase)) == len(set(seq)) == len(set(zip(phrase, seq, strict=True)))
    assert all(len({v for (p, x), v in moves.items() if p == a}) == sum(p == a for p, x in IDS) for a in range(1, 5))
    return dict(zip(phrase, seq, strict=True)), moves


def plant(rng, lag, physical):
    alphabet = rng.sample(range(17), 17)
    choices = {p: rng.sample(range(17), 17) for p in range(1, 5)}
    home = rng.randrange(17)
    out = [rng.randrange(17) for _ in range(lag)]
    for i, (p, x) in enumerate(CORE):
        turn = x - home if physical else choices[p][x - 1]
        out.append((out[i] + turn) % 17)
    return bytes(alphabet[i] for i in out[lag:])


def validate(rng):
    for n in range(1, 4):
        for size in (1, 5, 20, 40):
            for _ in range(3):
                v = [tuple(rng.randrange(17) for _ in range(n)) for _ in range(size)]
                got = possible(v, n)
                check = any(all(dot(x, y) for y in v) for x in product(range(17), repeat=n))
                assert (got is not None) == check
                if got is not None:
                    assert all(dot(got, y) for y in v)
    for lag in LAGS:
        rows, moves = positions(lag)
        groups = equivalent(rows)
        for k in range(200):
            message = plant(rng, lag, k % 2)
            tag, key = solve(message, rows, moves)
            assert tag == "possible" and key is not None
            verify(message, key, lag)
            assert 5 in candidates(b"abcde" + message + b"zz", groups)
        for _ in range(30):
            data = bytes(rng.randrange(17) for _ in range(48))
            selected = set(map(int, candidates(data, groups)))
            for index in range(len(data) - SIZE + 1):
                word = data[index : index + SIZE]
                tag, key = solve(word, rows, moves)
                if tag == "possible":
                    assert index in selected
                    verify(word, key, lag)
    print("600 planted settings and exhaustive small nullspaces verified", flush=True)


def run(folder):
    rng = random.Random(SEED + 2)
    validate(rng)
    audit(folder)
    rand = np.random.default_rng(SEED)
    hypotheses = {lag: (*positions(lag), equivalent(positions(lag)[0])) for lag in LAGS}
    records = []
    examples = []
    for lang, book, text in books():
        for sample, raw in (("ordered", text), ("shuffled", rand.permutation(np.frombuffer(text, np.uint8)).tobytes())):
            for lag, (rows, moves, groups) in hypotheses.items():
                selected = candidates(raw, groups)
                counts = Counter()
                for pos in selected:
                    word = raw[pos : pos + SIZE]
                    reason, key = solve(word, rows, moves)
                    counts[reason] += 1
                    if key is not None:
                        abc, jumps = verify(word, key, lag)
                        examples.append(
                            {
                                "sample": sample,
                                "book": book,
                                "at": pos,
                                "lag": lag,
                                "word": show(word),
                                "state": " ".join(map(str, key)),
                                "labels": str(abc),
                                "contacts": str(jumps),
                            }
                        )
                assert sum(counts.values()) == len(selected)
                record = dict(
                    sample=sample,
                    language=lang,
                    book=book,
                    lag=lag,
                    n=len(raw) - SIZE + 1,
                    partial=len(selected),
                    **{tag: counts[tag] for tag in ("full", "same", "contact", "finite", "possible")},
                )
                records.append(record)
        if len(records) % 30 == 0:
            print(len(records) // 6, book, len(examples), "matches", flush=True)
    write(folder / "pointer_delta.tsv", records)
    if examples:
        write(folder / "pointer_delta_examples.tsv", examples)
    for sample in ("ordered", "shuffled"):
        for lag in LAGS:
            cases = [r for r in records if r["sample"] == sample and r["lag"] == lag]
            print(
                sample, lag, {k: sum(r[k] for r in cases) for k in cases[0] if isinstance(cases[0][k], int)}, flush=True
            )


if __name__ == "__main__":
    run(output(__doc__))
