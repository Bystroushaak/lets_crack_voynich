"""
Ask which first and second q cuts on f88r.27 can be imposed on a refit.
The third q is forced by the subsequent ordinary openings at residues 11 and 12.
"""

import tempfile
from common import write
from common import output
from gate_172 import load
from gate_copy import arms
from gate_rows import rows
from gate_seven import one
from gate_copy import paper
from gate_four import SIGNS
from gate_leave import OMIT
from gate_refit import fits
from gate_leave import panel
from gate_whole import exact
from gate_copy import as_list
from gate_leave import lifted
from gate_refit import binary
from gate_seven import extend
from itertools import product
from read_gate import SPECIAL
from gate_four import SELECTED
from gate_leave import details
from collections import Counter
from gate_refit import controls
from gate_refit import describe
from gate_min import reduce_paths
from gate_refit import precompute
from itertools import combinations


def force(route, a, b):
    return tuple(tuple(v if i == j else -1 for i, v in enumerate(row)) for row, j in zip(route, (a, b, 2), strict=True))


def alter(storage, i, a, b):
    keys, table, idx = storage
    out = table.copy()
    assert idx[i + 1] == idx[i] + 3
    for z, j in enumerate((a, b, 2)):
        for t in range(4):
            if t != j:
                out[:, idx[i] + z, t] = -1
    return (keys, out, idx)


def walk(key, v, a, b):
    cmd = tuple(SPECIAL[x] for x in v)
    now = [(i, i, ()) for i in range(68) if v[i] == a]
    for j, w in enumerate(SELECTED.split(), 1):
        if j == 3:
            now = [e for e in now if v[e[1]] == b]
        now = extend(key, cmd, now, w)
    assert now
    start, _, words = now[0]
    assert words[1] == words[4] == (11, 12, 4)
    assert words[3] == ((11, 12, 17)[b], 12, 4)
    assert all(t[3] == words[3] for _, _, t in now)
    return {
        "start": start + 1,
        "count": len(now),
        "slots4": " ".join(map(str, words[3])),
        "reading": " / ".join(" ".join(map(str, row)) for row in words),
    }


def displacement(key, words):
    total = 0
    for w in words:
        result = None
        for top in range(68):
            if ok := one(key, top, "q", w):
                next_pos, slots = ok
                if result is None:
                    result = (next_pos - top) % 68
                assert (next_pos - top) % 68 == result
                assert slots
        assert result is not None
        total += result
    return total % 68


def trace_case(key, cmd, row):
    now = [(i, i, ()) for i in range(68)]
    for w in row:
        now = extend(key, cmd, now, w)
    return {start + 1 for start, _, _ in now}


def compare(disc, v, example):
    a = example["f76v.36"]
    b = example["f113r.38"]
    left = displacement(disc, a[:5])
    right = displacement(disc, b[:2])
    assert (left - right) % 17 == 0
    cmd = tuple(SPECIAL[t] for t in v)
    starts_a = trace_case(disc, cmd, a)
    starts_b = trace_case(disc, cmd, b)
    for s in starts_a:
        assert cmd[(s - 1 + left) % 68] == "q"
    for s in starts_b:
        assert cmd[(s - 1 + right) % 68] == "qo"
    assert left != right or not starts_a & starts_b
    return {"a": left, "b": right, "together": len(starts_a & starts_b)}


def run(folder):
    examples = {r.name: r.words for r in rows() if r.name in ("f76v.36", "f113r.38")}
    assert SIGNS[16] == "d"
    places, initial, path = load(folder)
    wide = []
    narrow = []
    with tempfile.TemporaryDirectory() as root:
        f = binary(root)
        controls(f)
        for group in ("earlier", "closed"):
            gs, ps = (initial, path) if group == "earlier" else panel(folder, places, group)
            (i,) = [j for j, t in enumerate(gs) if t[0].locus == OMIT]
            assert ps[i] == ((-1, 0, 5, -1), (10, 11, 16, -1), (-1, -1, 0, -1))
            for k, (key, routes) in enumerate(lifted(places, gs, ps)):
                target = routes[i]
                other = reduce_paths(routes[:i] + routes[i + 1 :])
                for a, b in product((1, 2), range(3)):
                    restricted = force(target, a, b)
                    code = exact([restricted, *other], 68)[0]
                    description = {
                        "panel": group,
                        "first": SPECIAL[a],
                        "third": SPECIAL[b],
                        "lift": k,
                        **details(key),
                        "ok": int(bool(code)),
                    }
                    if code:
                        v = as_list(code)
                        assert all(arms(t, v) for t in routes) and arms(restricted, v)
                        r = walk(key, v, a, b)
                        note = compare(key, v, examples)
                    else:
                        v = ()
                        r = {"start": "", "count": 0, "slots4": "", "reading": ""}
                        note = {"a": "", "b": "", "together": 0}
                    wide.append({**description, **r, **note, "actions": " ".join(SPECIAL[t] for t in v)})
                if k % 32 == 31:
                    print(group, k + 1, "settings", flush=True)
            print(
                "wide",
                group,
                Counter((r["first"], r["third"]) for r in wide if r["panel"] == group and r["ok"]),
                flush=True,
            )
            data = precompute(places, gs, ps)
            for size in ([4, 5] if group == "earlier" else [5]):
                sets = list(combinations(range(17), size))
                for a, b in product((1, 2), range(3)):
                    item = {"panel": group, "n": size, "first": SPECIAL[a], "third": SPECIAL[b]}
                    result = next(fits(f, alter(data, i, a, b), gs, sets), None)
                    if result:
                        k, key, s, v = result
                        assert arms(force(paper(key, gs[i]), a, b), v)
                        narrow.append(
                            {
                                **item,
                                "ok": 1,
                                **describe(k, key, s, v),
                                **walk(key, v, a, b),
                                **compare(key, v, examples),
                            }
                        )
                    else:
                        narrow.append(
                            {
                                **item,
                                "ok": 0,
                                **dict.fromkeys(
                                    (
                                        "lift",
                                        "k",
                                        "o",
                                        "t",
                                        "home",
                                        "after",
                                        "gap",
                                        "slots",
                                        "actions",
                                        "start",
                                        "count",
                                        "slots4",
                                        "reading",
                                        "a",
                                        "b",
                                        "together",
                                    ),
                                    "",
                                ),
                            }
                        )
                    print(item, bool(result), flush=True)
            write(folder / "gate_extra_wide.tsv", wide)
            write(folder / "gate_extra.tsv", narrow)
    assert sum(r["ok"] for r in narrow if r["n"] == 4) == 1
    print(Counter((r["panel"], r["n"]) for r in narrow if r["ok"]))


if __name__ == "__main__":
    run(output(__doc__))
