"""
Locate all joint e and i duplicates. Audit the literal physical rule at 202.3 degrees.
"""

import csv
import sys
import argparse
from hold import HELD
from hold import RING
from hold import spell
from hold import decode
from common import write
from pathlib import Path
from common import PROJECT
from look_angles import TWIN
from look_angles import scan
from itertools import product
from look_angles import ANGLES
from look_angles import DOUBLE
from look_angles import choices
from look_angles import describe
from look_angles import conflicts
from look_angles import common_change

PICK = ("pair", "follow", 0, 1, 2023)
TARGETS = DOUBLE + (TWIN,)


def label(t):
    return f"{t[0]+1}.{t[1]+1}"


def repeated(domain, starts, direction):
    """The first glyph is unique and doubled, and the next arm leaves that first glyph."""
    return {
        (p, x): pool[0][0]
        for p, row in enumerate(domain)
        for x, pool in enumerate(row)
        if len(pool[0]) == 1 and pool[0] * 2 in pool and starts[p][x] != starts[(p + direction) % 4][x]
    }


def match(table, direction):
    ways = scan(choices(table), direction)
    ee = [common_change(ways(a), ways(b)) for a, b in DOUBLE]
    ii = common_change(*(ways(w) for w in TWIN), "i")
    for e in sorted(set.intersection(*(set(g) for g in ee))):
        for i in sorted(ii):
            if i[:2] == e[:2]:
                continue
            for paths in product(*(s[e] for s in ee), ii[i]):
                strokes = sum((a + b for a, b in paths), ())
                changes = conflicts(strokes) - {i[:2], e[:2]}
                if len(changes) > 1 or any(w not in ("q", "qo", "qok") for p, x, w in strokes if (p, x) in changes):
                    continue
                if any(w not in (v, v + v) for (a, b, v) in (e, i) for p, x, w in strokes if (p, x) == (a, b)):
                    continue
                yield paths, e, i, changes


def table_at(gaps, key):
    rule, g, o, _d, h = key
    cells = [gaps.details(h, g, o, p) for p in range(4)]
    return cells, [gaps.raw_cells(c, rule)[0] for c in cells]


def report(folder, key, domain, starts, cells, gaps, pointer):
    assert [(p + 1, x + 1) for p, x in repeated(domain, starts, key[3])] == sorted(HELD)
    assert RING == tuple(tuple("".join(c[0]) for c in row) for row in domain)
    assert ("q", "o") in domain[0][0]
    contacts = []
    for p, row in enumerate(domain):
        for x, opts in enumerate(row):
            j = int(starts[p][x])
            assert int(cells[p][x]) == (key[-1] + pointer.PINK[p] - gaps.M[p, x]) % 3600
            contacts.append(
                {
                    "arm": p + 1,
                    "place": x + 1,
                    "pink": pointer.PINK[p],
                    "inner": gaps.M[p, x],
                    "target": cells[p][x],
                    "index0": j,
                    "middle": pointer.MID[j],
                    "copy": RING[p][x],
                    "options": " ".join("".join(w) for w in opts),
                    "hold": int((p + 1, x + 1) in HELD),
                }
            )
    write(folder / "hold_contacts.tsv", contacts)
    print("Selected contacts", [r for r in contacts if r["hold"]])


def check():
    simple = (((("e",), ("e", "e")),), ((("e",),),), ((("i",), ("i", "i")),), ((("i",), ("i", "i")),))
    assert repeated(simple, [[7], [8], [16], [16]], 1) == {(0, 0): "e", (3, 0): "i"}
    assert repeated(simple, [[7], [7], [16], [16]], 1) == {(3, 0): "i"}
    e = (((0, 0, "e"),),)
    assert not common_change(e, (((0, 0, "ee"),),), "i")
    for k in ("e", "i"):
        assert common_change((((0, 0, k),),), (((0, 0, k * 2),),), k)
        assert not common_change((((0, 0, k),),), (((0, 1, k * 2),),), k)


def clip_collision(folder, cost, gaps):
    """Use every eligible contact in the other setting, including the two ch contacts."""
    key = ("clip", "follow", 0, -1, 2009)
    t = cost.domain(*key[:3], key[-1])
    held = repeated(t, table_at(gaps, key)[1], -1)
    assert held == {(1, 10): "i", (1, 13): "ch", (2, 3): "e", (3, 13): "ch"}
    rows = []
    for end in (14, 13):
        stream = (5, 4, 14, end)
        i = 0
        p = 3
        trace = []
        while i < len(stream):
            x = stream[i] - 1
            k = 1 + int((p, x) in held and stream[i : i + 2] == (x + 1, x + 1))
            w = t[p][x][0] * k
            assert w in t[p][x]
            trace.append((p, x, "".join(w)))
            i += k
            p = (p - 1) % 4
        rows.append(
            {
                "input": " ".join(map(str, stream)),
                "actions": describe(tuple(trace)),
                "text": "".join(w for _, _, w in trace),
            }
        )
    assert all(r["text"] == "okechch" for r in rows)
    write(folder / "hold_collision.tsv", rows)


def run(folder, src):
    check()
    root = src / "data" / "results" / ANGLES
    sys.path.insert(0, str(root))
    import cost
    import gaps
    import pointer

    assert cost.HERE == root
    clip_collision(folder, cost, gaps)
    with (folder / "look_geometries.tsv").open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert [tuple(str(part) for part in key) for key in cost.geometries()] == [
        tuple(r[k] for k in cost.FIELDS) for r in rows
    ]
    selected = [key for key, r in zip(cost.geometries(), rows, strict=True) if int(r["same_e"])]
    assert len(selected) == 52 and PICK in selected
    earlier = []
    out = []
    expected = tuple(
        tuple(tuple((a.arm - 1, a.place - 1, a.copy) for a in spell(decode(w))) for w in pair) for pair in TARGETS
    )
    for key in selected:
        k, g, o, d, h = key
        t = cost.domain(k, g, o, h)
        cells, starts = table_at(gaps, key)
        if key == PICK:
            report(folder, key, t, starts, cells, gaps, pointer)
        held = repeated(t, starts, d)
        counted = 0
        for paths, e, i, changed in match(t, d):
            counted += 1
            q = next(iter(changed), None)
            short = all(w == "".join(t[p][x][0]) for left, right in paths for p, x, w in left if (p, x) != q)
            exact = held == {e[:2]: "e", i[:2]: "i"}
            both = all(held.get(y[:2]) == y[2] for y in (e, i))
            out.append(
                {
                    **dict(zip(cost.FIELDS, key, strict=True)),
                    "e": label(e),
                    "i": label(i),
                    "q": label(q) if q else "",
                    "short_other": int(short),
                    "last": int(both),
                    "exact": int(exact),
                    "chosen_paths": int(paths == expected),
                    **{w: describe(a) for (w, _), (a, b) in zip(TARGETS, paths, strict=True)},
                }
            )
        earlier.append(
            {
                **dict(zip(cost.FIELDS, key, strict=True)),
                "joint": counted,
                "held": " ".join(f"{label(a)}={b}" for a, b in held.items()),
            }
        )
    write(folder / "hold_geometry.tsv", earlier)
    write(folder / "hold_paths.tsv", out)
    for label0, chosen in (
        ("joint", out),
        ("short", [r for r in out if r["short_other"]]),
        ("last", [r for r in out if r["last"]]),
        ("both", [r for r in out if r["last"] * r["short_other"]]),
        ("selected", [r for r in out if r["chosen_paths"]]),
        ("literal", [r for r in out if r["chosen_paths"] * r["short_other"] * r["exact"]]),
    ):
        kept = sorted({tuple(r[k] for k in cost.FIELDS) for r in chosen})
        print(label0, len(chosen), len(kept), kept[:6])
    assert any(
        r["chosen_paths"] and r["short_other"] and r["exact"] and tuple(r[k] for k in cost.FIELDS) == PICK for r in out
    )
    neighbours = []
    for h in range(2011, 2036):
        key = (*PICK[:4], h)
        domain = cost.domain(key[0], key[1], key[2], h)
        _, starts = table_at(gaps, key)
        held = repeated(domain, starts, 1)

        def same(p, x, w, pool=domain):
            return any(w == "".join(chunk) for chunk in pool[p][x])

        fixed = all(same(p, x, w) for p, row in enumerate(RING) for x, w in enumerate(row))
        samples = all(same(p, x, w) for pair in expected for track in pair for p, x, w in track)
        shortest = sum(w != "".join(domain[p][x][0]) for p, row in enumerate(RING) for x, w in enumerate(row))
        neighbours.append(
            {
                "tenths": h,
                "changing": shortest,
                "fixed": int(fixed),
                "examples": int(samples),
                "held": " ".join(f"{label(a)}={b}" for a, b in held.items()),
            }
        )
    assert next(r for r in neighbours if r["tenths"] == 2023)["examples"] == 1
    assert next(r for r in neighbours if r["tenths"] == 2023)["fixed"] == 1
    write(folder / "hold_near.tsv", neighbours)
    print(
        "All 8 demonstrations",
        [r["tenths"] for r in neighbours if r["examples"]],
        "same table",
        [r["tenths"] for r in neighbours if r["fixed"]],
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=PROJECT)
    a = parser.parse_args()
    run(a.out, a.source.resolve())
