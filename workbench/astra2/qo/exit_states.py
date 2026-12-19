"""Check up to three fixed routes through qokeedy without a common post-q state."""

import ctypes
import tempfile
import subprocess
import numpy as np
from common import write
from pathlib import Path
from bodies_next import X
from common import output
from bodies_next import cost
from bodies_next import show
from bodies_next import EXITS
from bodies_next import legal
from itertools import product
from bodies_next import floors
from itertools import pairwise
from three_bodies import LINES
from bodies_next import sources
from functools import lru_cache
from patterns import references
from three_bodies import WIDTHS
from three_bodies import ranges
from three_bodies import sample
from bodies_delay import ceiling
from bodies_next import read_tsv
from three_bodies import STRAIGHT
from bodies_next import plant_next
from itertools import permutations

ANY = tuple(product(range(2, 7), repeat=3))
SEED = 1085238
FLAGS = tuple(int(u.startswith("q")) for u in EXITS)
JOINS = tuple(i for i, u in enumerate(EXITS) if u == X)


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory(prefix="astra2-routes-") as home:
        so = Path(home) / "routes.so"
        src = Path(__file__).with_suffix(".cpp")
        subprocess.run(
            ["g++", "-std=c++17", "-Wall", "-Wextra", "-Werror", "-O3", "-shared", "-fPIC", str(src), "-o", str(so)],
            check=True,
        )
        module = ctypes.CDLL(str(so))
    index = ctypes.c_int
    array = ctypes.c_void_p
    module.run_routes.argtypes = [
        array,
        index,
        array,
        array,
        array,
        index,
        index,
        index,
        index,
        array,
        array,
        index,
        array,
    ]
    module.run_routes.restype = index
    return module


def locate(text, limits, widths=WIDTHS, separate=False, cap=3, policy=3, capacity=1, compress=False):
    assert cap != 4 or (not separate and widths == ANY)
    low, high, flags = limits
    assert tuple(flags) == FLAGS and [i for i in range(16) if not high[i]] == list(JOINS)
    lo, hi = (np.array(q, dtype=np.int32) for q in (low, high))
    assert len(lo) == len(hi) == 17 and np.all(lo >= 0) and np.all(lo <= hi)
    menu = np.array(widths, dtype=np.int32)
    assert menu.shape == (len(widths), 3) and np.all(menu >= 2) and np.all(menu <= 6)
    raw = np.frombuffer(text, dtype=np.uint8)
    assert len(raw) and raw.max() < 17
    out = np.empty((capacity, 17, 3), dtype=np.int32)
    visits = np.zeros(21, dtype=np.uint64)
    groups = np.zeros(capacity, dtype=np.uint64) if compress else None
    found = kernel().run_routes(
        raw.ctypes.data,
        len(text),
        lo.ctypes.data,
        hi.ctypes.data,
        menu.ctypes.data,
        len(menu),
        separate,
        cap,
        policy,
        out.ctypes.data,
        visits.ctypes.data,
        capacity,
        groups.ctypes.data if compress else None,
    )
    if compress:
        assert 0 <= found < capacity, found
        return out[:found].copy(), groups[:found].copy()
    if capacity > 1:
        assert 0 <= found < capacity, found
        return out[:found].copy(), visits
    assert found in (0, 1)
    path = tuple(tuple(map(int, x)) for x in out[0]) if found else ()
    if path:
        verify(text, path, limits, widths, separate, cap, policy)
    return path, visits


def verify(text, path, limits, widths, separate, cap, policy):
    lo, hi, flags = limits
    readings = {}
    steps = {}
    starts = {}
    exits = {}
    for i, (p, n, k) in enumerate(path):
        assert 1 <= p and p + n + int(bool(flags[i] or policy)) <= len(text)
        mark = EXITS[i]
        body = text[p : p + n]
        assert readings.setdefault(k, body) == body
        if flags[i] or policy:
            c = text[p + n]
            if policy == 3 or flags[i]:
                init = "q" if flags[i] else mark
                assert starts.setdefault((k, init), c) == c
            sign = mark[0] if policy >= 2 else mark.startswith("q")
            assert exits.setdefault((k, c), sign) == sign
        if i < 16:
            r, _, after = path[i + 1]
            assert lo[i] <= r - p - n - 1 <= hi[i]
            if mark == X:
                assert steps.setdefault(k, after) == after
    assert 1 <= len(readings) <= cap
    assert not separate or len({s[0] for s in readings.values()}) == len(readings)
    assert cap == 4 and widths == ANY or legal(tuple(map(len, readings.values())), widths)
    # Four beginnings of X X, in addition to the second X of the triple.
    seen = {}
    for i in (2, 5, 10, 15):
        p, n, k = path[i]
        pair = text[p : p + n + 1 + path[i + 1][1]]
        assert len(pair) >= 5 and seen.setdefault(k, pair) == pair
    assert len(seen) <= cap


def proof_examples(limits):
    text, group, path = plant_next(limits)
    verify(text, path, limits, WIDTHS, True, 3, 3)
    assert locate(text, limits, separate=True)[0]
    assert not locate(bytes(range(17)), limits)[0]
    rng = np.random.default_rng(SEED)
    for count in (1, 2, 3):
        for same in (True, False):
            group = tuple(bytes((0, 2, 3 if same else 3 + i)) for i in range(count))
            labels = [i % count for i in range(17)]
            raw = bytearray([16])
            path = []
            for i, k in enumerate(labels):
                path.append((len(raw), 3, k))
                raw.extend(group[k])
                raw.append(7 + k if FLAGS[i] else 11 if EXITS[i][0] == "c" else 12)
                if i < 16:
                    raw.extend(rng.integers(10, 17, size=limits[0][i], dtype=np.uint8).tobytes())
            text = bytes(raw)
            verify(text, path, limits, WIDTHS, False, count, 3)
            assert locate(text, limits, cap=count)[0]
            if count > 1:
                assert not locate(text, limits, ((3, 3, 3),), separate=True)[0]
        print("planted", count, flush=True)


def slow(text, limits, widths, separate, cap, policy):
    """Parse from the left with no anchor in rows 38 or 40."""
    low, high, flags = limits
    allowed = {v[:m] for menu in widths for v in permutations(menu) for m in range(1, cap + 1)}
    if cap == 4:
        assert widths == ANY
        allowed.update(product(range(2, 7), repeat=4))
    lengths = sorted({x for combo in widths for x in combo})
    end = len(text)
    cost = [0] * 17
    cost[-1] = lengths[0] + int(policy > 0)
    for i in reversed(range(16)):
        cost[i] = cost[i + 1] + lengths[0] + 1 + low[i]

    def read(i, p, defs, edges, previous):
        if p + cost[i] > end:
            return False
        for k in range(min(len(defs) + 1, cap)):
            if previous in edges and k != edges[previous]:
                continue
            mapping = {**edges, previous: k} if previous is not None else edges
            for n in lengths:
                if p + n + int(bool(flags[i] or policy)) > end:
                    continue
                targets = defs.copy()
                body = text[p : p + n]
                if k < len(defs):
                    word, after = defs[k]
                    if body != word:
                        continue
                else:
                    if tuple(len(b[0]) for b in defs) + (n,) not in allowed:
                        continue
                    if separate and any(u[0][0] == body[0] for u in defs):
                        continue
                    after = []
                    targets.append(None)
                first = text[p + n : p + n + 1]
                cond = True
                for m, z in after:
                    if flags[i] and flags[m] and z != first:
                        cond = False
                    if policy >= 1 and flags[i] != flags[m] and z == first:
                        cond = False
                    if policy >= 2 and EXITS[i][0] != EXITS[m][0] and z == first:
                        cond = False
                    if policy >= 3 and EXITS[i] == EXITS[m] and z != first:
                        cond = False
                if not cond:
                    continue
                if i == 16:
                    return True
                targets[k] = (body, [*after, (i, first)])
                for gap in range(low[i], high[i] + 1):
                    if read(i + 1, p + n + 1 + gap, targets, mapping, k if i in JOINS else None):
                        return True
        return False

    return any(read(0, p, [], {}, None) for p in range(1, end - cost[0] + 1))


def random_example(index, rng):
    low = [int(i not in JOINS) for i in range(16)] + [0]
    high = [int(a) + int(bool(a) and rng.random() < 0.45) for a in low]
    limits = (low, high, FLAGS)
    menu = tuple(map(int, rng.integers(2, 5, size=3)))
    count = 1 + index % 3
    labels = list(map(int, rng.integers(count, size=17)))
    seq = [(0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 1, 2)][index // 3 % 4]
    labels[5:8] = [k % count for k in seq]
    targets = {labels[5]: labels[6], labels[6]: labels[7]}
    for i in JOINS:
        labels[i + 1] = targets.setdefault(labels[i], labels[i + 1])
    starts = [0, 1, 2] if index % 5 else [2, 2, 2]
    base = [
        bytes([u]) + rng.integers(0, 4, size=n - 1, dtype=np.uint8).tobytes() for n, u in zip(menu, starts, strict=True)
    ]
    raw = bytearray(rng.integers(0, 12, size=1 + index % 2, dtype=np.uint8).tobytes())
    for i, k in enumerate(labels):
        raw.extend(base[k])
        raw.append({"q": 7 + k, "o": 11, "c": 12}[EXITS[i][0]])
        raw.extend(rng.integers(0, 16, size=rng.integers(low[i], high[i] + 1), dtype=np.uint8).tobytes())
    if index % 7 in (1, 2, 3):
        at = int(rng.integers(1, len(raw)))
        raw[at] = 14
    if index % 7 == 4:
        raw = raw[: int(rng.integers(len(raw) - 12, len(raw)))]
    if index % 7 == 5:
        raw[-1] = raw[-3]
    if index % 7 == 6:
        raw[-1] = 7 + labels[-1]
    return bytes(raw), limits, (menu,), bool(index // 2 % 2), count, index // 7 % 4


def checks(rules):
    proof_examples(rules)
    rng = np.random.default_rng(SEED)
    passed = []
    for i in range(210):
        case = random_example(i, rng)
        expected = slow(*case)
        hit, counts = locate(*case)
        assert bool(hit) == expected, (i, hit, expected, case, counts)
        passed.append(expected)
    assert 20 < sum(passed) < 190
    print(len(passed), "literal comparisons, positives", sum(passed), flush=True)


def two_floor(name):
    words = [t.written for t in sources.page("f108v", reading=name).words() if 34 <= int(t.locus.split(".")[1]) <= 52]
    where = [i for i, w in enumerate(words) if w == X]
    return [sum(1 + int(2 <= cost(w) < 100000) for w in words[j + 1 : k]) for j, k in pairwise(where)] + [0]


def panels(rules):
    base = floors(rules)
    high = list(map(max, zip(ceiling("zl"), ceiling("it"), strict=True))) + [0]
    two = list(map(min, zip(two_floor("zl"), two_floor("it"), strict=True)))
    assert all(
        w <= x <= a <= b <= r for w, x, a, b, r in zip(rules[0], two, base["slice"], high, rules[1], strict=True)
    )
    for title, lo, hi in (
        ("wide", rules[0], rules[1]),
        ("signs", rules[0], high),
        ("two", two, high),
        ("two_raw", two, rules[1]),
        ("slice_raw", base["slice"], rules[1]),
        ("slice", base["slice"], high),
    ):
        yield title, (lo, hi, FLAGS)


def experiments():
    for name in ("wide", "slice_raw"):
        for policy in (0, 3):
            yield "calibration", name, WIDTHS, True, policy, 3
    for name in ("wide", "signs", "two", "two_raw", "slice_raw", "slice"):
        for policy in (0, 1, 2, 3):
            yield "per_cut", name, WIDTHS, False, policy, 3
    for policy in (0, 1, 2, 3):
        yield "any", "slice", ANY, False, policy, 3
    for n in (0, 1, 2):
        yield f"short_at_most_{n}", "slice", tuple(t for t in ANY if t.count(2) <= n), False, 3, 3
    yield "only_short", "slice", ((2, 2, 2),), False, 3, 3
    yield "two_routes", "slice", ANY, False, 3, 2
    yield "without_kee", "wide", STRAIGHT, False, 3, 3


def detail(text, path):
    for i, (p, n, k) in enumerate(path):
        gap = path[i + 1][0] - p - n - 1 if i < 16 else ""
        yield {
            "number": i + 1,
            "line": LINES[i],
            "at": p,
            "slot": k + 1,
            "word": show(text[p : p + n]),
            "before": show(text[p - 1 : p]),
            "next_word": EXITS[i],
            "letter": show(text[p + n : p + n + 1]),
            "gap": gap,
        }


def run(directory):
    rules = ranges([r for name in ("zl", "it") for r in sample(name)])
    checks(rules)
    catalog = {r["book"]: r for r in read_tsv(directory / "bodies_books.tsv")}
    cases = dict(panels(rules))
    results = []
    examples = []
    for name, b in references():
        item = catalog.pop(name)
        trial = []
        for test, key, menu, separate, policy, cap in experiments():
            hit, counts = locate(b, cases[key], menu, separate, cap, policy)
            if test == "calibration":
                which = ("strict_" if policy else "") + ("words" if key == "wide" else "slice")
                assert bool(int(item[which])) == bool(hit), (name, which, hit)
            record = {"book": name, "test": test, "limits": key, "policy": policy}
            selected = [(k, show(b[p : p + n])) for p, n, k in hit]
            groups = sorted(set(selected))
            trial.append(
                dict(
                    **record,
                    match=int(bool(hit)),
                    routes=len(groups),
                    strings=" ".join(v for k, v in groups),
                    triple1=int(counts[18]),
                    triple2=int(counts[19]),
                    triple3=int(counts[20]),
                )
            )
            if hit:
                examples.extend(dict(**record, **w) for w in detail(b, hit))
        results.extend(trial)
        print(name, sum(r["match"] for r in trial), flush=True)
    assert not catalog
    summary = []
    for test, key, menu, separate, policy, cap in experiments():
        group = [r for r in results if (r["test"], r["limits"], r["policy"]) == (test, key, policy)]
        assert len(group) == 43
        summary.append(
            {
                "test": test,
                "limits": key,
                "policy": policy,
                "books": sum(r["match"] for r in group),
                "titles": " ".join(r["book"] for r in group if r["match"]),
            }
        )
    write(directory / "routes.tsv", results)
    write(directory / "routes_summary.tsv", summary)
    write(directory / "routes_examples.tsv", examples)
    write(
        directory / "routes_bounds.tsv",
        (
            {
                "number": i + 1,
                "line": LINES[i],
                "one": rules[0][i],
                "two": cases["two"][0][i],
                "slice": cases["slice"][0][i],
                "high": cases["slice"][1][i],
                "raw": rules[1][i],
            }
            for i in range(16)
        ),
    )
    print("books", [r["books"] for r in summary])


if __name__ == "__main__":
    run(output(__doc__))
