"""
Are the four initial positions really free? Compare two returns in the last Scot match.
"""

from common import write
from common import output
from common import latin17
from itertools import product
from pointer_four import before
from bodies_next import read_tsv
from itertools import permutations
from collections import defaultdict
from pointer_four import neighbours
from pointer_clear import contact_ids

LABELS = latin17.LETTERS17


def segments(events, raw):
    epoch = 0
    exposed = defaultdict(dict)
    for i, ((p, x), previous, letter) in enumerate(zip(events, before(events, "forget"), raw, strict=True)):
        if i and events[i - 1][0] % 4 + 1 != p:
            epoch += 1
        if previous is None:
            exposed[epoch][p, x] = LABELS[letter]
    return exposed


def rigid(source, target):
    """Try even a relabelling of all pointers, a reflection or a uniform change of scale."""
    best = 0
    hits = []
    straight = 0
    identity = tuple(range(1, 5))
    for perm in permutations(identity):
        for k in range(1, 17):
            for shift in range(17):
                n = sum((k * source[perm[p - 1]] + shift) % 17 == target[p] for p in target if perm[p - 1] in source)
                best = max(best, n)
                if n == min(len(source), len(target)):
                    hits.append(("".join(map(str, perm)), k, shift))
                if k == 1 and perm == identity:
                    straight = max(straight, n)
    return best, hits, straight


def inspect(case, path):
    events = contact_ids(path["whole"])
    text = case["before"] + case["body"] + case["after"]
    raw = bytes(latin17.fold(text))
    assert len(raw) == len(events) == 36
    n, states, moves = neighbours(raw, events, "forget", "arbitrary")
    assert n == 1 and path["changes"] in ("5 10 50", "5 10 51")
    scale = pow(moves[4, 1], -1, 17)
    key = {LABELS[c]: (pos - states[raw[5]]) * scale % 17 for c, pos in states.items()}
    turns = {k: v * scale % 17 for k, v in moves.items()}
    seen = segments(events, raw)
    assert sorted(seen) == [0, 1, 2, 3]
    assert set(seen[2]) & set(seen[3]) >= {(1, 8), (2, 1)}
    assert (seen[2][1, 8], seen[3][1, 8]) == ("o", "n")
    assert (seen[2][2, 1], seen[3][2, 1]) == ("u", "u")
    records = []
    shifts = {}
    for p in range(1, 5):
        _, a = next(v for v in seen[2] if v[0] == p)
        _, b = next(v for v in seen[3] if v[0] == p)
        c, d = seen[2][p, a], seen[3][p, b]
        start = (key[c] - turns[p, a]) % 17
        end = (key[d] - turns[p, b]) % 17 if (p, b) in turns else None
        value = (end - start) % 17 if end is not None else None
        if value is not None:
            shifts[p] = value
        records.append(
            {
                "path": path["id"],
                "changes": path["changes"],
                "pointer": p,
                "first": a,
                "second": b,
                "c": c,
                "d": d,
                "old": start,
                "new": end,
                "delta": value,
            }
        )
    assert shifts[2] == 0 and shifts[1] == 6 and shifts[3] == 15
    assert len(set(shifts.values())) == len(shifts)
    assert min(sum((v - u) % 17 != 0 for v in shifts.values()) for u in range(17)) == len(shifts) - 1
    assert not any((key["u"] + k) % 17 == key["u"] and (key["o"] + k) % 17 == key["n"] for k in range(17))
    assert (key["o"] + 6) % 17 == key["n"]
    for scale_check in range(1, 17):
        assert len({v * scale_check % 17 for v in shifts.values()}) == len(shifts)
    assert shifts.get(4) == (7 if path["id"] == "6" else None)
    start = {r["pointer"]: r["old"] for r in records}
    end = {r["pointer"]: r["new"] for r in records if r["new"] is not None}
    assert [start[i] for i in range(1, 5)] == [12, 5, 7, 14]
    assert len(set(start.values())) == 4 and end[2] == end[3] == key["i"]
    assert key["n"] == 12 and key["r"] == 7 and key["l"] == 14 and key["c"] == 1
    last = max(i for i in range(1, len(events)) if events[i][0] != events[i - 1][0] % 4 + 1)
    carried = {p: key[letter] for (p, _), letter in zip(events[5:last], text[5:last], strict=True)}
    assert list(map(carried.get, range(1, 5))) == ([5, 16, 5, 3] if path["id"] == "5" else [5, 16, 3, 3])
    previous = {p: key[letter] for (p, _), letter in zip(events[2:5], text[2:5], strict=True)}
    assert previous == {4: 13, 1: 0, 2: 12}
    extended = []
    witnesses = []
    for policy, prev, target in (("home", start, end), ("from_middle", previous, start), ("from_last", carried, end)):
        best, hits, straight = rigid(prev, target)
        row = {
            "path": path["id"],
            "policy": policy,
            "old": " ".join(str(prev.get(i, "-")) for i in range(1, 5)),
            "new": " ".join(str(target.get(i, "-")) for i in range(1, 5)),
            "known": min(len(prev), len(target)),
            "straight": straight,
            "arbitrary": best,
            "attempts": 24 * 16 * 17,
            "passes": len(hits),
            "rotations": sum(k == 1 for _, k, _ in hits),
            "reflections": sum(k == 16 for _, k, _ in hits),
        }
        print(row, flush=True)
        assert not row["rotations"] and not row["reflections"]
        if policy == "home":
            assert not hits
        if policy == "from_middle":
            assert hits == [("2134", 2, 5), ("3421", 15, 14)]
            earlier = {(p, k) for p, k, s in hits}
        if policy == "from_last":
            assert len(hits) == (4 if path["id"] == "5" else 0)
            assert not earlier & {(p, k) for p, k, s in hits}
        for order, scale, extra in hits:
            witnesses.append({"path": path["id"], "policy": policy, "order": order, "scale": scale, "extra": extra})
        extended.append(row)
    return records, extended, witnesses


def verify_translation():
    for a, b, shift in product(range(17), repeat=3):
        first = [(a + step) % 17 for step in (11, 12)]
        second = [(b + step) % 17 for step in (11, 12)]
        trial = [(v + shift) % 17 for v in first]
        assert (trial == second) == ((b - a) % 17 == shift)
        assert not (trial[1] == first[1] and trial[0] != first[0])


def run(folder):
    verify_translation()
    paths = {r["id"]: r for r in read_tsv(folder / "pointer_paths.tsv")}
    cases = [r for r in read_tsv(folder / "pointer_four_edges.tsv") if r["sample"] == "ordered" and r["full"] == "1"]
    assert [(r["id"], r["at"], r["mode"]) for r in cases] == [("5", "242857", "forget"), ("6", "242857", "forget")]
    results = []
    tests = []
    changes = []
    assert ("3142", 2, 1) in rigid({1: 2, 2: 4, 3: 7, 4: 7}, {1: 15, 2: 5, 3: 15, 4: 9})[1]
    for case in cases:
        rec, ext, witnesses = inspect(case, paths[case["id"]])
        results.extend(rec)
        tests.extend(ext)
        changes.extend(witnesses)
    write(folder / "pointer_rescales.tsv", changes)
    write(folder / "pointer_rigid.tsv", tests)
    write(folder / "pointer_reset.tsv", results)
    for r in results:
        print(r)


if __name__ == "__main__":
    run(output(__doc__))
