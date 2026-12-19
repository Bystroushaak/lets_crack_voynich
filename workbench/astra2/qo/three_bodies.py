"""Search for three recurrent literal input strings behind seventeen identical words."""

import ctypes
import tempfile
import subprocess
import numpy as np
from common import UNIT
from common import write
from pathlib import Path
from common import output
from common import sources
from itertools import product
from functools import lru_cache
from patterns import references
from return_reader import NAMES
from anchor_spokes import splits
from itertools import permutations

X = "qokeedy"
SLOTS = ("q", "qo", "qok")
LINES = (35, 35, 38, 38, 38, 40, 40, 40, 42, 42, 45, 45, 47, 49, 50, 52, 52)
PLAIN = tuple(sorted({(head, len(t) - 1) for t in splits(X) for head in (t[0],)}))
WIDTHS = tuple(sorted(product(*(sorted({n for a, n in PLAIN if a == cut}) for cut in SLOTS))))
STRAIGHT = tuple(x for x in WIDTHS if x[0] >= 4 and x[1] >= 3)
SEED = 1084038


def sample(reading):
    page = sources.page("f108v", reading=reading)
    print(sources.banner(page), flush=True)
    words = [t for t in page.words() if 34 <= int(t.locus.split(".")[1]) <= 52]
    assert all("?" not in x.written for x in words)
    hits = [j for j, t in enumerate(words) if t.written == X]
    assert tuple(int(words[j].locus.split(".")[1]) for j in hits) == LINES
    for i, j in enumerate(hits):
        next_hit = hits[i + 1] if i + 1 < len(hits) else j + 1
        gap = words[j + 1 : next_hit]
        nxt = words[j + 1]
        assert nxt.locus == words[j].locus
        yield {
            "reading": reading,
            "number": i + 1,
            "line": LINES[i],
            "slot": words[j].index + 1,
            "word": nxt.written,
            "followed_q": int(nxt.written.startswith("q")),
            "words": len(gap),
            "chars": sum(len(w.written) for w in gap),
            "units": sum(len(UNIT.findall(w.written)) for w in gap),
        }


def ranges(rows):
    a, b = rows[:17], rows[17:34]
    assert len(a) == len(b) == 17
    assert [r["followed_q"] for r in a] == [r["followed_q"] for r in b]
    assert [r["word"] == X for r in a[:-1]] == [not r["words"] for r in a[:-1]]
    minimum = [min(u["words"], v["words"]) for u, v in zip(a, b, strict=True)]
    maximum = [max(u["chars"], v["chars"]) for u, v in zip(a, b, strict=True)]
    return minimum, maximum, [r["followed_q"] for r in a]


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory(prefix="astra2-bodies-") as scratch:
        src = Path(__file__).with_suffix(".cpp")
        so = Path(scratch) / "three.so"
        subprocess.run(
            ["g++", "-O3", "-std=c++17", "-Wall", "-Wextra", "-fPIC", "-shared", str(src), "-o", str(so)], check=True
        )
        lib = ctypes.CDLL(str(so))
    integer = ctypes.c_int
    array = ctypes.c_void_p
    lib.bodies.argtypes = [
        array,
        integer,
        array,
        array,
        array,
        array,
        integer,
        integer,
        integer,
        integer,
        array,
        array,
        array,
        integer,
    ]
    lib.bodies.restype = integer
    return lib


def decode(code):
    letters = []
    while code:
        code, digit = divmod(code, 18)
        assert 1 <= digit <= 17
        letters.append(digit - 1)
    return bytes(reversed(letters))


def fast(data, rules, combos=WIDTHS, cap=3, left=0, right=16, collect=0):
    raw = np.frombuffer(data, dtype=np.uint8)
    lo, hi, flag = [np.array(col, dtype=np.int32) for col in rules]
    assert len(lo) == len(hi) == len(flag) == 17 and flag[2] and all(flag[5:8])
    assert np.all((flag == 0) | (flag == 1)) and np.all(lo >= 0) and np.all(hi >= lo)
    assert not any(hi[i] for i in (2, 5, 6))
    menu = np.array(combos, dtype=np.int32)
    assert menu.shape == (len(combos), 3) and np.all(menu >= 2) and np.all(menu <= 6)
    out = np.full(52, -1, dtype=np.int32)
    counts = np.zeros(18, dtype=np.uint64)
    records = np.zeros((collect, 3), dtype=np.int32)
    assert len(data) and raw.max() < 17
    ok = kernel().bodies(
        raw.ctypes.data,
        len(data),
        lo.ctypes.data,
        hi.ctypes.data,
        flag.ctypes.data,
        menu.ctypes.data,
        len(combos),
        cap,
        left,
        right,
        out.ctypes.data,
        counts.ctypes.data,
        records.ctypes.data,
        collect,
    )
    assert ok >= 0
    if collect:
        assert ok < collect
        return {tuple(sorted(decode(int(t)) for t in row if t)) for row in records[:ok]}, counts
    hit = [tuple(map(int, item)) for item in out[:-1].reshape(17, 3)] if ok else []
    if hit:
        verify(data, hit, rules, combos, cap, left, right)
    return hit, counts


def verify(data, hit, rules, combos, cap, left, right):
    lo, hi, q = rules
    key = {}
    tails = {}
    follows = {}
    for i in range(left, right + 1):
        p, n, t = hit[i]
        assert p >= 1 and p + n + q[i] <= len(data)
        word = data[p : p + n]
        assert key.setdefault(t, word) == word
        if q[i]:
            assert tails.setdefault(t, data[p + n]) == data[p + n]
        if i < right:
            j, _, next_ = hit[i + 1]
            d = j - p - n - 1
            assert lo[i] <= d <= hi[i]
            if not hi[i]:
                assert follows.setdefault(t, next_) == next_
    assert len(key) == len({w[0] for w in key.values()}) <= cap
    assert any(
        all(len(a) == v for a, v in zip(key.values(), widths)) for combo in combos for widths in permutations(combo)
    )


def plant(bodies, labels, rules, tight=False, low=False):
    minimum, maximum, q = rules
    raw = bytearray([10])
    rng = np.random.default_rng(SEED + int(low))
    for i, t in enumerate(labels):
        raw.extend(bodies[t])
        if i < 16:
            n = (minimum[i] if low else maximum[i]) if tight else (maximum[i] + minimum[i]) // 2
            raw.append(7 + t if q[i] else 14)
            raw.extend(rng.integers(3, 17, size=n, dtype=np.uint8).tobytes())
    return bytes(raw)


def literal(data, rules, combos, cap, collect=False):
    """Exhaust positions of rows 38 and 40, assigning slots by first use."""
    lo, hi, q = rules
    result_sets = set()

    def visit(i, p, defs, tails, links, prior):
        if i == 8:
            if collect:
                result_sets.add(tuple(sorted(defs.values())))
                return False
            return True
        if p >= len(data):
            return False
        initial = data[p]
        if prior in links and links[prior] != initial:
            return False
        if initial not in defs and len(defs) == cap:
            return False
        linked = {**links, prior: initial} if prior is not None else links
        for n in range(2, 7):
            if p + n + q[i] > len(data):
                continue
            block = data[p : p + n]
            if initial in defs and defs[initial] != block:
                continue
            result = {**defs, initial: block}
            if not any(
                all(len(a) == v for a, v in zip(result.values(), widths))
                for combo in combos
                for widths in permutations(combo)
            ):
                continue
            tail = tails
            if q[i]:
                if initial in tails and tails[initial] != data[p + n]:
                    continue
                tail = {**tails, initial: data[p + n]}
            for gap in range(lo[i], hi[i] + 1):
                if visit(i + 1, p + n + gap + 1, result, tail, linked, initial if not hi[i] else None):
                    return True
        return False

    got = any(visit(2, p, {}, {}, {}, None) for p in range(1, len(data)))
    return result_sets if collect else got


def tests(rules):
    assert set(WIDTHS) == set(product(range(3, 7), range(2, 6), range(3, 5)))
    rng = np.random.default_rng(SEED)
    for count in range(1, 4):
        for sizes in ((3, 2, 3), (6, 5, 4), (4, 3, 4)):
            bodies = [bytes([j]) + bytes([3 + j]) * (n - 1) for j, n in enumerate(sizes)]
            for low in (False, True):
                seq = plant(bodies, [i % count for i in range(17)], rules, True, low)
                assert fast(seq, rules, (sizes,), count)[0]
    simple = [0, 0, 0, 1, 2, 0, 0, 0] + [0] * 9
    high = simple.copy()
    high[3] += 1
    high[4] += 1
    small = (simple, high, rules[2])
    observed = []
    for it in range(95):
        cap = int(rng.integers(1, 4))
        combo = tuple(map(int, rng.integers(2, 5, size=3)))
        if it % 3 == 0:
            bodies = [bytes([j]) + bytes([j + 3]) * (v - 1) for j, v in enumerate(combo)]
            labels = [i % cap for i in range(17)]
            if it % 6 == 0 and cap > 1:
                labels[5:8] = [0, 1, 1]
            if it % 12 == 0:
                labels[5:8] = [0, 0, 0]
            text = plant(bodies, labels, small)
            data = text[sum(len(bodies[i]) + 1 for i in labels[:2]) :]
        else:
            data = rng.integers(2 + it % 3, size=30, dtype=np.uint8).tobytes()
        got = bool(fast(data, small, (combo,), cap, 2, 7)[0])
        expected = literal(data, small, (combo,), cap, collect=True)
        groups = fast(data, small, (combo,), cap, 2, 7, collect=9000)[0]
        assert got == bool(expected) and groups == expected, (data, groups, expected, combo, cap)
        observed.append(got)
    assert any(observed) and not all(observed)
    broken = bytes(range(17))
    assert not fast(broken, small, WIDTHS, 3, 2, 7)[0]
    print("18 planted full trails and 95 literal cases, positives", sum(observed), flush=True)


def report(data, hit, rules):
    for i, (p, n, k) in enumerate(hit):
        if p < 0:
            continue
        after = rules[2][i]
        yield {
            "number": i + 1,
            "line": LINES[i],
            "at": p,
            "body": "".join(NAMES[c] for c in data[p : p + n]),
            "slot": k + 1,
            "following": NAMES[data[p + n]] if after else "",
            "gap": hit[i + 1][0] - p - n - 1 if i + 1 < len(hit) and hit[i + 1][0] >= 0 else "",
        }


def run(directory):
    rows = [r for name in ("zl", "it", "remotefox") for r in sample(name)]
    rules = ranges(rows)
    assert rules == ranges(rows[17:])
    tests(rules)
    write(directory / "bodies_gaps.tsv", rows)
    summary = []
    traces = []
    for name, b in references():
        hit, count = fast(b, rules)
        print(name, len(b), bool(hit), *map(int, count[:10]), flush=True)
        summary.append(dict(book=name, n=len(b), hit=int(bool(hit)), **{f"n{i}": int(v) for i, v in enumerate(count)}))
        traces.extend(dict(book=name, **m) for m in report(b, hit, rules))
    write(directory / "bodies.tsv", summary)
    if traces:
        write(directory / "bodies_traces.tsv", traces)


if __name__ == "__main__":
    run(output(__doc__))
