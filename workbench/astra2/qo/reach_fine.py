"""
Use measured unrounded centres. All centres are multiples of 1/40 degree. Test all endpoints and open cells.
"""

import sys
import argparse
import numpy as np
from hold import FINE
from hold import HELD
from hold import RING
from hold import spell
from hold import decode
from common import write
from pathlib import Path
from common import PROJECT
from reach import measured
from itertools import product
from hold_physical import PICK
from look_angles import ANGLES
from reach_reverse import pack
from collections import Counter
from reach_reverse import mapped
from box.wheel import geometry_vm
from hold_physical import TARGETS
from reach_reverse import SAMPLES
from hold_physical import repeated
from hold_physical import table_at
from itertools import permutations
from reach_reverse import possible

SCALE = 160
N = 360 * SCALE
ALL = (1 << N) - 1
ODD = (ALL // 3) * 2
FINE_ANGLE = 202.26875


def cell(x):
    v = np.asarray(x) * SCALE
    assert np.all(abs(v - np.rint(v)) < 1e-6)
    return np.rint(v).astype(np.int64) % N


def lookup(pointer, gaps):
    outside, inside = measured(pointer, gaps)
    m, inner = cell(outside), cell(inside)
    assert np.all(m % 4 == 0) and np.all(inner % 4 == 0)
    assert np.all((np.roll(m, -1) - m) % N > 0) and np.sum((np.roll(m, -1) - m) % N) == N
    h = np.arange(N)
    order = np.argsort(m)
    nxt = np.searchsorted(m[order], h) % len(m)
    a = order[nxt - 1]
    b = order[nxt]
    previous = (h - m[a]) % N
    coming = (m[b] - h) % N
    idx = np.where(previous < coming, a, np.where(previous > coming, b, np.minimum(a, b)))
    occupied = np.zeros(N, dtype=bool)
    direct = np.full(N, -1, dtype=np.int64)
    j = 0
    for item in geometry_vm.wheel_items()[1]:
        left, right = cell([item.start, item.end])
        assert left % 4 == 0 and right % 4 == 0
        occupied |= (h - left) % N <= (right - left) % N
        for sign in item.signs:
            left, right = cell([sign.start, sign.end])
            assert (left + (right - left) % N // 2) % N == m[j]
            direct[((h - left) % N <= (right - left) % N) & (direct < 0)] = j
            j += 1
    assert j == 157
    _, _, _, clear, *_ = geometry_vm.cross_angles(1, h[1::2] / SCALE)
    assert np.all((clear >= 0) == occupied[1::2])
    item = np.repeat(np.arange(len(pointer.R.signs)), [len(t) for t in pointer.R.signs])
    edge = item[idx] != item[(idx + 1) % 157]
    clip = edge & ((h - m[idx] + N // 2) % N > N // 2) & ~occupied
    return m, inner, {"pair": idx, "clip": (idx + clip) % 157, "ink": np.where(direct < 0, idx, direct)}, direct


def domain(signs, positions):
    tables = []
    for row in positions:
        triples = [tuple(signs[(v + j) % 157] for j in range(3)) for v in row]
        freq = Counter(piece[:n] for piece in triples for n in (1, 2, 3))
        tables.append([[piece[:n] for n in (1, 2, 3) if freq[piece[:n]] == 1] for piece in triples])
    return tables


def tests():
    for table in (RING, FINE):
        assert not any(a.startswith(b) for row in table for a, b in permutations(row, 2))
        for mode, enabled in ((False, True), (True, True), (True, False)):
            for n in range(1, 4):
                for w in product(range(1, 18), repeat=n):
                    ink = "".join(a.copy for a in spell(w, mode, enabled, table))
                    assert decode(ink, mode, enabled, table) == w
        assert all(decode(w, m, ring=table) == decode(w, m) for pair in TARGETS for w in pair for m in (False, True))


def hold(folder, m, inner, lookup, direct, pointer, gaps):
    _, original = table_at(gaps, PICK)
    places = np.asarray(original)
    selected = {(a.arm - 1, a.place - 1) for pair in TARGETS for w in pair for a in spell(decode(w))}
    fine = lookup["pair"][(cell(FINE_ANGLE) + inner[:, [4]] - inner) % N]
    table = domain(pointer.SIGNS, fine)
    assert tuple(tuple("".join(c[0]) for c in row) for row in table) == FINE
    assert {(p + 1, x + 1) for p, x in repeated(table, fine, 1)} == HELD
    assert [(p + 1, x + 1) for p, row in enumerate(fine) for x, j in enumerate(row) if j != places[p, x]] == [(1, 16)]
    records = []
    for p, row in enumerate(places):
        for x, j in enumerate(row):
            l = (m[j - 1] + m[j]) // 2
            r = (m[j] + m[j + 1]) // 2
            dt = inner[p, 4] - inner[p, x]
            s = (cell(FINE_ANGLE) + dt) % N
            records.append(
                {
                    "arm": p + 1,
                    "slot": x + 1,
                    "cell": j,
                    "start": (l - dt) % N / SCALE,
                    "end": (r - dt) % N / SCALE,
                    "selected": int((p, x) in selected),
                    "fine": fine[p, x],
                    "aim": s / SCALE,
                    "ink": direct[s],
                    "tip": lookup["ink"][s],
                    "ordinary": RING[p][x],
                    "copy": FINE[p][x],
                }
            )
    for name, rows in (
        ("table", records),
        ("examples", [t for t in records if t["selected"]]),
        ("hold", [t for t in records if t["selected"] or (t["arm"], t["slot"]) == (4, 4)]),
    ):
        print(name, max(t["start"] for t in rows), min(t["end"] for t in rows), flush=True)
    save = []
    firsts = np.arange(N)[:, None, None]
    addressed = (firsts + inner[:, [4]] - inner) % N
    shell = np.zeros((4, 17), dtype=bool)
    for p, x in selected:
        shell[p, x] = True
    for rule, locations in lookup.items():
        contacts = locations[addressed]
        right = np.all(contacts[:, shell] == places[shell], axis=1)
        same = np.all(contacts == places, axis=(1, 2))
        alternative = np.all(contacts == fine, axis=(1, 2))
        last = right & (contacts[:, 3, 3] != contacts[:, 2, 3]) & (contacts[:, 0, 10] != contacts[:, 3, 10])
        for name, mask in (("table", same), ("fine", alternative), ("examples", right), ("both", last)):
            found = np.flatnonzero(mask)
            save.append(
                {
                    "kind": rule,
                    "test": name,
                    "samples": len(found),
                    "open_width": int(mask[1::2].sum()) / 80,
                    "first": found[0] / SCALE if len(found) else "",
                    "last": found[-1] / SCALE if len(found) else "",
                }
            )
            if name in ("table", "both"):
                print(save[-1], flush=True)
    write(folder / "reach_hold.tsv", records)
    write(folder / "reach_hold_ranges.tsv", save)


def sweep(folder, pointer, inner, choices):
    rows = []
    for rule, g, o in product(choices, ("follow", "fixed"), range(4)):
        solid, relaxed, good = pack(pointer.SIGNS, choices[rule], inner, g, o)
        for merge in (False, True):
            for name, raw in (("unique", solid), ("any", relaxed)):
                t = mapped(raw, merge)
                for d in (1, -1):
                    for key in ("pair", "carry", "exact", "left", "both", "shor", "begin"):
                        words, loose, reset = SAMPLES[key]
                        mask = possible(t, d, words, loose, reset, merge, ALL)
                        matching = mask & good
                        rows.append(
                            {
                                "rule": rule,
                                "schedule": g,
                                "offset": o,
                                "direction": d,
                                "merge": int(merge),
                                "table": name,
                                "test": key,
                                "any": mask.bit_count(),
                                "good": matching.bit_count(),
                                "first": ((mask & -mask).bit_length() - 1) / SCALE if mask else "",
                                "first_good": ((matching & -matching).bit_length() - 1) / SCALE if matching else "",
                                "angle": (mask & ODD).bit_count() / 80,
                                "angle_good": (matching & ODD).bit_count() / 80,
                            }
                        )
        if o == 3:
            print(rule, g, flush=True)
    write(folder / "reach_fine.tsv", rows)
    summary = []
    for rule, merge, kind in product(choices, (0, 1), ("unique", "any")):
        subset = [r for r in rows if (r["rule"], r["merge"], r["table"]) == (rule, merge, kind)]
        for field in ("good", "any"):
            numbers = {
                test: sum(r[field] for r in subset if r["test"] == test)
                for test in ("pair", "carry", "exact", "left", "both", "shor", "begin")
            }
            summary.append({"rule": rule, "merge": merge, "table": kind, "scope": field, **numbers})
    write(folder / "reach_fine_summary.tsv", summary)


def run(folder, root):
    tests()
    directory = root / "data" / "results" / ANGLES
    sys.path.insert(0, str(directory))
    import cost
    import gaps
    import pointer

    assert cost.HERE == directory
    m, inner, choices, direct = lookup(pointer, gaps)
    hold(folder, m, inner, choices, direct, pointer, gaps)
    sweep(folder, pointer, inner, choices)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=PROJECT)
    a = parser.parse_args()
    run(a.out, a.source.resolve())
