"""Bound the variety of input letters needed after identical q contacts."""

import ctypes
import tempfile
import subprocess
import numpy as np
from kq import A
from kq import K
from kq import keys
from kq import walk
from kq import NAMES
from kq import plain
from kq import alphabet
from common import write
from kq import positives
from pathlib import Path
from common import output
from common import sources
from collections import Counter
from functools import lru_cache
from patterns import references
from anchor_spokes import PIECES
from anchor_spokes import splits

E = NAMES.index("e")
ORD = 0
TALLY = 1
PREV = 2


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory(prefix="astra2-next-") as scratch:
        src = Path(__file__).with_name("followers.cpp")
        so = Path(scratch) / "next.so"
        subprocess.run(
            ["g++", "-O3", "-std=c++17", "-Wall", "-Wextra", "-fPIC", "-shared", str(src), "-o", str(so)], check=True
        )
        lib = ctypes.CDLL(str(so))
    integer = ctypes.c_int
    array = ctypes.c_void_p
    lib.followers.argtypes = [array, integer, array, integer, integer, array, integer, integer, array]
    lib.followers.restype = integer
    return lib


def run_all(data, orders, tests):
    assert data.flags.c_contiguous and data.ndim == 1 and data.dtype == np.uint8 and data.max() < 17
    assert (
        orders.flags.c_contiguous
        and orders.shape == (len(orders), 17)
        and orders.dtype == np.uint8
        and orders.max() < 17
    )
    rules = np.zeros((len(tests), 3 + max(m[1] for m in tests)), dtype=np.int32)
    results = np.zeros((len(tests), 10), dtype=np.int64)
    for j, (mode, width, offsets) in enumerate(tests):
        if mode == ORD:
            assert list(offsets) == sorted(set(offsets)) and offsets[0] == 0 and offsets[-1] == width - 1
        if mode == PREV:
            assert len(offsets) == width and set(offsets) <= {0, 1}
        rules[j, :3] = width, len(offsets), mode
        rules[j, 3 : 3 + len(offsets)] = offsets
    ok = kernel().followers(
        data.ctypes.data,
        len(data),
        orders.ctypes.data,
        len(orders),
        E,
        rules.ctypes.data,
        rules.shape[1],
        len(tests),
        results.ctypes.data,
    )
    assert ok == 0
    return [list(map(int, r)) for r in results]


def brute(data, orders, test):
    mode, width, offsets = test
    best = 18 if mode == ORD else -1
    longest = -1
    wins = attempts = 0
    for order in orders:
        for i in range(17):
            at = [j for j, s in enumerate(walk(data, order)) if s == i]
            if mode == PREV:
                events = [data[j] for j in at]
            else:
                events = [data[j + 1] for j in at if j + 1 < len(data)]
            for j in range(len(events)):
                whole = j + width <= len(events)
                attempts += whole
                if mode == ORD:
                    values = [events[j + t] for t in offsets if j + t < len(events)]
                    k = next((k for k in range(len(values)) if len(set(values[: k + 1])) > 3), len(values))
                    longest = max(longest, k)
                    if whole:
                        best = min(best, len(set(values)))
                        wins += len(set(values)) <= 3
                if mode == TALLY and whole:
                    freq = Counter(events[j : j + width])
                    best = max(best, sum(n for _, n in freq.most_common(3)))
                if mode == PREV:
                    segment = events[j : j + width]
                    k = next((i for i, c in enumerate(segment) if c == E and not offsets[i]), len(segment))
                    best = max(best, k)
                    wins += k == width
    return best, longest, attempts, wins


def check():
    assert not any(w.startswith(("ok", "ee", "ed")) for w in PIECES)
    assert {u for u in PIECES if u.startswith("q")} == {"q", "qo", "qok", "qokar"}
    next_pieces = {q: {s[1] for s in splits("qokeedy") if s[0] == q} for q in ("q", "qo", "qok")}
    assert next_pieces == {"q": {"o"}, "qo": {"k", "ke", "kee"}, "qok": {"e"}}
    for terms in (*next_pieces.values(), K):
        assert all(a.startswith(b) or b.startswith(a) for a in terms for b in terms)
    rng = np.random.default_rng(1087717)
    for _ in range(60):
        data = rng.integers(17, size=int(rng.integers(15, 370)), dtype=np.uint8)
        orders = np.array([rng.permutation(17) for num in range(3)], dtype=np.uint8)
        width = int(rng.integers(1, 22))
        offsets = sorted({0, *rng.choice(width, size=width), width - 1})
        tests = [(ORD, width, offsets), (TALLY, width, []), (PREV, width, rng.integers(2, size=width))]
        for trial, r in zip(tests, run_all(data, orders, tests), strict=True):
            assert (r[0], r[4], r[8], r[9]) == brute(data, orders, trial), (r, trial)
    # A data sequence of repeated two-step returns, with each return followed by one of three letters.
    digits = np.arange(17, dtype=np.uint8)[None, :]
    planted = np.array([c for _ in range(6) for i in (3, 4, 8) for c in (i, 17 - i)], dtype=np.uint8)
    slot = ORD, 16, list(range(16))
    got = run_all(planted, digits, [slot])[0]
    assert got[0] == 3 and got[9] > 0
    broken = planted.copy()
    broken[10:12] = (5, 12)
    miss = run_all(broken, digits, [slot])[0]
    assert miss[0] == 4 and not miss[9]
    print("180 exhaustive comparisons and explicit three- and four-letter controls passed.", flush=True)


def places(page, reading):
    src = sources.page(page, reading=reading)
    print(sources.banner(src), flush=True)
    for w in src.words():
        for i, c in enumerate(w.written):
            if c not in "q?":
                continue
            fixed = c == "q" and not i
            exact = fixed and w.written == "qokeedy"
            wide = fixed and w.written.startswith(("qokee", "qoked"))
            yield {
                "loc": w.locus,
                "slot": w.index + 1,
                "word": w.written,
                "unknown": c == "?",
                "exact": exact,
                "wide": wide,
            }


def shape(where):
    begin = where[0]
    return ORD, where[-1] - begin + 1, [i - begin for i in where]


def schedules():
    sources_ = {r: list(places("f108v", r)) for r in ("zl", "it", "remotefox")}
    assert sources_["zl"] == sources_["remotefox"]
    no_question = [v for v in sources_["zl"] if not v["unknown"]]
    other = sources_["it"]
    assert len(no_question) == len(other) == 122
    assert [v["loc"] for v in no_question] == [v["loc"] for v in other]
    table = {}
    for name in ("zl", "zl_plus", "it", "common", "common_plus"):
        chosen = sources_["zl"] if name.endswith("_plus") else other if name == "it" else no_question
        j = 0
        data = []
        for i, w in enumerate(chosen):
            if w["unknown"]:
                continue
            t = other[j]
            j += 1
            if name.startswith("common") and (t["loc"] != w["loc"] or t["word"] != w["word"]):
                continue
            data.append((i, w))
        for test in ("exact", "wide"):
            rows = [dict(position=i + 1, **w) for i, w in data if w[test]]
            table[name + "_" + test] = (shape([r["position"] - 1 for r in rows]), rows)
    for n in (122, 123):
        table["tally_" + str(n)] = ((TALLY, n, []), [])
    return table


def previous_77():
    # Build the same test from scratch without using the bitset alignment or its mask.
    result = []
    for name in ("zl", "it"):
        positions_ = []
        free = []
        for p in ("f77r", "f77v"):
            for line in sources.page(p, reading=name).lines():
                text = ""
                for word in line:
                    if word.before == "/":
                        text = ""
                    assert "?" not in word.written
                    for c in word.written:
                        if c == "q":
                            possible = any(text.endswith(w) or w.endswith(text) for w in K)
                            free.append(int(possible or not positions_))
                            positions_.append((word.locus, word.index + 1, word.written))
                        text += c
        assert positions_[169] == ("f77v.25", 8, "qokeedy") and len(positions_) == 215
        result.append(free)
    assert result[0] == result[1]
    return PREV, 215, result[0]


def verify(data, orders, test, answer):
    mode, width, offsets = test
    best, index, residue, start, depth, tied, p0, k0, count, wins = answer
    result = {
        "value": best,
        "id": index + 1,
        "phase": (2 - residue) % 17 or 17,
        "index": start,
        "attempts": count,
        "passing": wins,
    }
    if mode == ORD:
        result.update(prefix=depth, prefix_id=tied + 1, prefix_phase=(2 - p0) % 17 or 17, prefix_index=k0)
        ids = np.flatnonzero(walk(data, orders[tied])[:-1] == p0)[k0 : k0 + width]
        part = [NAMES[data[ids[t] + 1]] for t in offsets[:depth]]
        assert len(set(part)) <= 3
        if depth < len(offsets) and offsets[depth] < len(ids):
            fail = NAMES[data[ids[offsets[depth]] + 1]]
            assert len(set(part + [fail])) == 4
    if mode == PREV:
        ids = np.flatnonzero(walk(data, orders[index]) == residue)[start : start + width]
        values = [NAMES[data[i]] for i in ids]
        assert all(c != "e" or offsets[k] for k, c in enumerate(values[:best]))
        if best < len(values):
            assert values[best] == "e" and not offsets[best]
    else:
        ids = np.flatnonzero(walk(data, orders[index])[:-1] == residue)[start : start + width]
        if mode == ORD:
            values = [NAMES[data[ids[t] + 1]] for t in offsets]
            assert len(set(values)) == best
        else:
            values = [NAMES[data[i + 1]] for i in ids]
            assert sum(n for _, n in Counter(values).most_common(3)) == best
    result.update(at=int(ids[0]), last=int(ids[-1]), trace="".join(values))
    return result


def run(directory):
    check()
    table = schedules()
    table["edge_77"] = previous_77(), []
    table_rows = [dict(name=name, **w) for name, (_, words) in table.items() for w in words]
    write(directory / "followers_hits.tsv", table_rows)
    letters = list(keys(positives(directory)[1]))
    orders = np.array([alphabet(key) % 17 for key in letters], dtype=np.uint8)
    data = plain(next(b for name, b in references() if name == A))
    distinct = {}
    mapping = {}
    for name, (test, words) in table.items():
        key = repr(test)
        distinct[key] = test
        mapping[name] = key
    results = run_all(data, orders, list(distinct.values()))
    cert = {s: verify(data, orders, test, row) for (s, test), row in zip(distinct.items(), results, strict=True)}
    out = []
    for name, (test, words) in table.items():
        v = cert[mapping[name]]
        after = words[v["prefix"]] if words and v["prefix"] < len(words) else None
        row = {
            "name": name,
            "width": test[1],
            "sites": len(words) or test[1],
            "value": v["value"],
            "attempts": v["attempts"],
            "passing": v["passing"],
            "first_fail": after["loc"] + "." + str(after["slot"]) if after else "",
            "id": v["id"],
            "phase": v["phase"],
            "index": v["index"],
            "at": v["at"],
            "last": v["last"],
            "trace": v["trace"],
            "prefix": v.get("prefix", ""),
            "prefix_id": v.get("prefix_id", ""),
            "prefix_phase": v.get("prefix_phase", ""),
            "prefix_index": v.get("prefix_index", ""),
        }
        print(name, row["sites"], v["value"], v["passing"], row["prefix"], row["first_fail"], flush=True)
        out.append(row)
    write(directory / "followers.tsv", out)


if __name__ == "__main__":
    run(output(__doc__))
