"""Check residue and contact conditions on the four remaining source books."""

import numpy as np
from common import steps
from common import write
from bodies_next import X
from common import output
from audit78 import details
from exit_states import ANY
from bodies_next import show
from exit_states import FLAGS
from itertools import product
from exit_states import locate
from exit_states import panels
from exit_states import ranges
from exit_states import sample
from exit_states import verify
from collections import Counter
from functools import lru_cache
from patterns import references
from anchor_spokes import PIECES
from anchor_spokes import splits
from bodies_next import read_tsv
from collections import defaultdict

Q = 53 % 17
HOME = range(1, 18)
ORDER = (0, 3, 8)
NAMES = "abcdefghilmnorstu"


def book_groups(directory):
    rules = ranges([row for reading in ("zl", "it") for row in sample(reading)])
    limits = dict(panels(rules))["slice"]
    reference = read_tsv(directory / "routes_summary.tsv")
    wanted = next(
        w["titles"].split() for w in reference if (w["test"], w["limits"], w["policy"]) == ("any", "slice", "3")
    )
    assert len(wanted) == 4
    for name, b in references():
        if name not in wanted:
            continue
        hits, _ = locate(b, limits, ANY, capacity=60000)
        first, _ = locate(b, limits, ANY)
        assert tuple(map(tuple, hits[0].tolist())) == first
        raw = set()
        records = defaultdict(Counter)
        sample_cases = {}
        for hit in hits:
            path = tuple(map(tuple, hit.tolist()))
            verify(b, path, limits, ANY, False, 3, 3)
            assert path not in raw
            raw.add(path)
            body = {}
            exits = {}
            for i, (p, n, k) in enumerate(path):
                body[k] = show(b[p : p + n])
                if FLAGS[i]:
                    exits[k] = NAMES[b[p + n]]
            assert len(body) == 3 and sum(len(s) == 2 for s in body.values()) >= 2
            key = tuple((body[k], exits.get(k, "")) for k in range(3))
            gaps = []
            for j in ORDER:
                p, n, k = path[j]
                q = path[j + 1][0]
                gaps.append((k, show(b[p + n : q])))
            records[key][tuple(gaps)] += 1
            sample_cases.setdefault((key, tuple(gaps)), path)
        assert sum(sum(c.values()) for c in records.values()) == len(hits)
        print(name, len(hits), len(records), sum(len(h) for h in records.values()), flush=True)
        yield name, records, sample_cases


@lru_cache(None)
def options(mark, outer, h):
    return tuple(sorted({(j + 1 - (outer if ring == 1 else h)) % 17 for ring, j in PIECES[mark]}))


def walk_letters(h, word, marks, digits):
    if len(word) != len(marks):
        return

    def visit(i, pos, key):
        if i == len(word):
            yield key
            return
        c = word[i]
        for d in options(marks[i], pos, h):
            if c in key:
                if key[c] == d:
                    yield from visit(i + 1, (pos + d) % 17, key)
            elif d not in key.values():
                yield from visit(i + 1, (pos + d) % 17, {**key, c: d})

    yield from visit(0, Q, digits)


@lru_cache(None)
def routes(length):
    return tuple(s[1:] for s in splits(X) if len(s) - 1 == length)


def solve_routes(h, key):
    by_size = sorted(range(3), key=lambda j: len(key[j][0]))

    def visit(i, digits, choices):
        if i == 3:
            yield digits, tuple(choices[j] for j in range(3))
            return
        j = by_size[i]
        word, trigger = key[j]
        assert len(trigger) == 1
        for marks in routes(len(word)):
            for out in walk_letters(h, word + trigger, marks + ("q",), digits):
                yield from visit(i + 1, out, {**choices, j: marks})

    yield from visit(0, {}, {})


@lru_cache(None)
def gap_slices(i, n):
    candidates = ((("chey", "qokeey"),), (("chey",),), (("okeedy", "qokey"), ("okeody", "qokey")))
    ways = set()
    for words in candidates[i]:
        for parts in product(*(list(splits(w)) for w in words)):
            joined = sum(parts, ()) + ("q",)
            if len(joined) == n:
                ways.add(joined)
    return tuple(sorted(ways))


def bridge(h, key, options_, gaps, order=(1, 0, 2)):
    def add(i, digits):
        if i == len(order):
            return digits
        j = order[i]
        k, skip = gaps[j]
        body = key[k][0]
        for segments in gap_slices(j, len(skip)):
            for out in walk_letters(h, body + skip, options_[1][k] + segments, digits):
                answer = add(i + 1, out)
                if answer is not None:
                    return answer
        return None

    return add(0, options_[0])


def candidate(h, letters, marks, key):
    """Lift a residue witness to real VM2 contact addresses."""
    before = 53
    for c, u in zip(letters, marks, strict=True):
        hits = []
        for spoke in range((h + key[c] - 1) % 17 + 1, 69, 17):
            after = 1 + steps(h - 1, 0)[0][before - 1][spoke - 1]
            if any((r, i - 1) in PIECES[u] for r, i in ((1, after), (3, spoke), (4, spoke))):
                hits.append(details(before, c, spoke, h, u, after))
        assert hits
        hit = hits[0]
        before = hit["after"]
        yield hit
    assert before == 53


def solve(key, gaps):
    solutions = []
    for h in HOME:
        for answer in solve_routes(h, key):
            d, paths = answer
            for (s, c), marks in zip(key, paths, strict=True):
                list(candidate(h, s + c, marks + ("q",), d))
            solutions.append((h, answer))
    active = solutions
    counts = [len(solutions)]
    for checks_ in ((1,), (1, 0), (1, 0, 2)):
        active = [(h, a) for h, a in active if bridge(h, key, a, gaps, checks_) is not None]
        counts.append(len(active))
    return counts, solutions


def signed(text):
    return tuple(text.count(c) for c in NAMES)


def classify(key, gaps):
    # A signed difference of two closed words gives equal shifts for
    # their different letters. Zero is also available to just one letter.
    closed = [s + c for s, c in key]
    if all(len(w) == 3 for w in closed) and len({w[1] for w in closed}) == 3 and len({w[2] for w in closed}) == 3:
        return "dy"
    if {"iii", "uii"} <= set(closed):
        return "same"
    j, letters = gaps[1]
    if set(closed) == {"amor", "amo", "ret"} and key[j][0] + letters == "reamo":
        return "zero"
    return "inspect"


def build(h, contacts):
    pos = 53
    result = ""
    for mark, ring, j in contacts:
        assert (ring, j - 1) in PIECES[mark]
        aimed = j if ring != 1 else (h + j - pos - 1) % 68 + 1
        after = steps(h - 1, 0)[0][pos - 1][aimed - 1] + 1
        if ring == 1:
            assert after == j
        result += NAMES[(aimed - h) % 17]
        pos = after
    assert pos == 53
    return result


def control():
    assert PIECES["kee"] == {(1, 7), (3, 11), (3, 15)}
    assert PIECES["dy"] == {(1, 45), (4, 61)}
    assert PIECES["q"] == {(1, 52)}
    assert routes(2) == (("kee", "dy"),)
    assert len(tuple(splits(X))) == 14
    h = 3
    q = ("q", 1, 53)
    end = (q,)
    arms = [(("kee", a, b), ("dy", c, d)) for a, b, c, d in ((1, 8, 1, 46), (3, 12, 1, 46), (3, 16, 4, 62))]
    words = [build(h, m + end) for m in arms]
    assert len(set(words)) == 3
    key = tuple((s[:-1], s[-1]) for s in words)
    gaps = []
    for j in range(3):
        ways = next(gap_slices(j, n) for n in range(1, 15) if gap_slices(j, n))
        path = tuple((u, r, i + 1) for u in ways[0] for r, i in [min(PIECES[u])])
        data = build(h, arms[j] + path)
        gaps.append((j, data[2:]))
    scores, solutions = solve(key, tuple(gaps))
    assert scores[-1] and any(x == h and all(NAMES[v] == c for c, v in a[0].items()) for x, a in solutions)
    assert not solve((("ii", "i"), ("ui", "i"), ("no", "m")), gaps)[0][0]
    shuffled = (("ic", "a"), ("id", "e"), ("st", "i"))
    assert not solve(shuffled, gaps)[0][0]
    print("planted", key, gaps, scores, flush=True)


def exhaustive():
    """Compare every relevant one-step residue option to direct VM2 turns."""
    total = 0
    used = {u for w in (X, "chey", "qokeey", "okeedy", "okeody", "qokey") for q in splits(w) for u in q}
    for h in HOME:
        board = steps(h - 1, 0)[0]
        for s in range(68):
            observed = defaultdict(set)
            for p, dst in enumerate(board[s]):
                assert dst == (s + p - h + 1) % 68
                for mark in used:
                    if (1, dst) in PIECES[mark] or (3, p) in PIECES[mark] or (4, p) in PIECES[mark]:
                        observed[mark].add((p + 1 - h) % 17)
            for mark in used:
                assert observed[mark] == set(options(mark, (s + 1) % 17, h))
                total += 1
    for h in (1, 3, 7, 12, 16, 17):
        got = {tuple(row[c] for c in "abc") for row in walk_letters(h, "abc", ("kee", "dy", "q"), {})}
        literal = set()
        board = steps(h - 1, 0)[0]
        for p, start in enumerate(board[52]):
            if (1, start) not in PIECES["kee"] and (3, p) not in PIECES["kee"]:
                continue
            for y, stop in enumerate(board[start]):
                if (1, stop) not in PIECES["dy"] and (4, y) not in PIECES["dy"]:
                    continue
                q = next(j for j, u in enumerate(board[stop]) if u == 52)
                block = tuple((u + 1 - h) % 17 for u in (p, y, q))
                if len(set(block)) == 3:
                    literal.add(block)
        assert literal == got
    print(total, "domains checked at every outer position and six independent short-route sets", flush=True)


def differences(key, gaps, reason):
    words = [u + c for u, c in key]
    if reason == "dy":
        assert len({c[1] for c in words}) == len({c[2] for c in words}) == 3
        assert all(routes(len(w) - 1) == (("kee", "dy"),) for w in words)
        return " ".join(words)
    if reason == "same":
        assert sorted(y - x for y, x in zip(signed("iii"), signed("uii"), strict=True) if x != y) == [-1, 1]
        return "iii uii"
    assert reason == "zero"
    k, g = gaps[1]
    across = key[k][0] + g
    assert across == "reamo" and words == ["amor", "amo", "ret"]
    assert np.array_equal(np.subtract(signed("amor"), signed("amo")), signed("r"))
    assert np.array_equal(np.subtract(signed("ret"), np.subtract(signed(across), signed("amo"))), signed("t"))
    return "amor amo ret reamo"


def run(directory):
    control()
    exhaustive()
    traces = []
    table = []
    fits = []
    nkeys = 0
    for name, records, cases in book_groups(directory):
        for key, rs in sorted(records.items()):
            nkeys += 1
            for gaps, n in sorted(rs.items()):
                condition = classify(key, gaps)
                certificate = differences(key, gaps, condition)
                scores, solutions = solve(key, gaps)
                assert scores[0] == (3 if condition == "zero" else 0) and not scores[1]
                row = {
                    "book": name,
                    "group": nkeys,
                    "count": n,
                    "reason": condition,
                    "equations": certificate,
                    "returns": " ".join(s + "+" + c for s, c in key),
                    "gaps": " ".join(str(k + 1) + "+" + t for k, t in gaps),
                    "local": scores[0],
                    "with38": scores[1],
                    "with35": scores[2],
                    "with42": scores[3],
                }
                table.append(row)
                for j, (p, w, k) in enumerate(cases[key, gaps]):
                    traces.append(
                        {
                            "case": len(table),
                            "number": j + 1,
                            "at": p,
                            "body": key[k][0],
                            "route": k + 1,
                            "q": key[k][1] if FLAGS[j] else "",
                        }
                    )
                for h, (digits, terms) in solutions:
                    assert condition == "zero"
                    value = sum(digits[c] for c in "reamo") % 17
                    assert value and not digits["r"] and (value + digits["t"]) % 17 == 0
                    fits.append(
                        {
                            "case": len(table),
                            "home": h,
                            "steps": " ".join(c + str(digits[c]) for c in sorted(digits)),
                            "marks": " ".join("|".join(p) for p in terms),
                            "miss": value,
                        }
                    )
    totals = Counter()
    for r in table:
        totals[r["reason"]] += r["count"]
    assert totals == {"dy": 178, "same": 30892, "zero": 256}
    assert nkeys == 11 and len(table) == 42 and sum(totals.values()) == 31326
    write(directory / "route_wheel.tsv", table)
    write(directory / "route_traces.tsv", traces)
    write(directory / "route_settings.tsv", fits)
    print(nkeys, len(table), totals, sum(totals.values()), flush=True)


if __name__ == "__main__":
    run(output(__doc__))
