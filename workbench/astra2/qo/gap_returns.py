"""Independent modular count for the two local passages, including the intervening q."""

import numpy as np
from gap import gap
from gap import menus
from gap import routes
from gap import widths
from common import WHEEL
from common import steps
from common import write
from common import output
from gap import placements
from itertools import product
from functools import lru_cache
from return_reader import START


def kernel(letters, loops):
    """Express each letter as a linear combination of free displacements, modulo 17."""
    matrix = np.array([[word.count(c) for c in letters] for word in loops], dtype=np.int32) % 17
    pivot = []
    for j in range(len(letters)):
        i = len(pivot)
        choices = np.flatnonzero(matrix[i:, j])
        if not len(choices):
            continue
        r = i + choices[0]
        matrix[[i, r]] = matrix[[r, i]]
        row = (matrix[i] * pow(int(matrix[i, j]), -1, 17)) % 17
        matrix = (matrix - matrix[:, j, None] * row) % 17
        matrix[i] = row
        pivot.append(j)
    free = [j for j in range(len(letters)) if j not in pivot]
    combo = np.eye(len(letters), dtype=np.int32)[:, free]
    combo[pivot] = (-matrix[: len(pivot), free]) % 17
    return combo, free


def distinct(letters, loops):
    """Normalize the difference of two free coordinates to 1 under nonzero scaling."""
    combo, free = kernel(letters, loops)
    n = len(free)
    assert 2 <= n <= 8, n
    # Use free letters introducing many dependent letters early.
    remaining = set(range(n))
    seq = []
    while remaining:

        def score(j):
            left = sorted(remaining - {j})
            need = (combo[:, left] != 0).sum(axis=1)
            return tuple(int(np.count_nonzero(need == k)) for k in range(n)) + (-j,)

        step = max(remaining, key=score)
        seq.append(step)
        remaining.remove(step)
    combo = combo[:, seq]
    end = [tuple(j for j, row in enumerate(combo) if row[i] != 0 and not row[i + 1 :].any()) for i in range(n)]
    zero = [j for j, row in enumerate(combo) if not row.any()]
    if len(zero) > 1:
        return
    for start in range(17):
        out = np.zeros((1, len(letters)), dtype=np.int16)
        used = np.array([int(bool(zero))], dtype=np.int32)
        free_vals = np.empty((1, 0), dtype=np.int16)
        for i in range(n):
            if i < 2:
                digits = np.array([(start + i) % 17], dtype=np.int16)
            else:
                rows, digits = np.nonzero(((used[:, None] >> np.arange(17)) & 1) == 0)
                free_vals = free_vals[rows]
                used = used[rows]
                out = out[rows]
            free_vals = np.column_stack((free_vals, digits.astype(np.int16)))
            keep = np.ones(len(used), dtype=bool)
            for j in end[i]:
                val = (free_vals @ combo[j, : i + 1]) % 17
                bit = np.left_shift(np.int32(1), val)
                keep &= (used & bit) == 0
                used |= bit
                out[:, j] = val
            free_vals = free_vals[keep]
            out = out[keep]
            used = used[keep]
            if not len(used):
                break
        if len(used):
            assert all((sum(out[:, letters.index(c)] for c in word) % 17 == 0).all() for word in loops)
            yield out


def all_values(letters, loops):
    batches = list(distinct(letters, loops))
    if not batches:
        return np.empty((0, len(letters)), dtype=np.int16)
    return np.concatenate(batches)


def paths(row, n):
    msg = row["left"] + row["gap"] + row["last"]
    steps_a = row["units_a"] + "~" * n + "?" + (len(row["gap"]) - n - 1) * "~" + row["heads"][1]
    assert len(steps_a) == len(msg)
    groups = []
    for m, s in ((msg, steps_a), (row["right"], row["units_b"])):
        start = 0
        for i, u in enumerate(s):
            if u.isdigit() or u == "?":
                groups.append((m[start : i + 1], s[start : i + 1]))
                start = i + 1
        if start < len(m):
            groups.append((m[start:], s[start:]))
    return tuple(groups)


def forced(letters, groups, values):
    ok = np.ones(len(values), dtype=bool)
    for m, labels in groups:
        pos = 0
        for c, u in zip(m, labels):
            pos = (pos + values[:, letters.index(c)]) % 17
            if u.isdigit() or u == "?":
                assert np.all(pos == 0)
            else:
                ok &= pos != 0
    return ok


@lru_cache(None)
def on_wheel(unit):
    """All project positions, without the reduced menu or a fixed copy."""
    table = np.zeros((17, 17), dtype=bool)
    for off in range(68):
        end = steps(0, 0)[0][off]
        for p, j in enumerate(end):
            assert j == (p + off) % 68
            for r in (1, 3, 4):
                hit = WHEEL.on_spoke(j if r == 1 else p)[r]
                if hit and hit.signs[hit.under] == ("ch" if unit == "C" else unit):
                    table[off % 17, p % 17] = True
                    break
    assert {(off, i) for off, i in zip(*np.where(table))} == {
        (off, i) for off in range(17) for i in menus(False).get((off, unit), ())
    }
    return table


def physical(letters, pieces, values):
    """Return all home/scale choices with feasible single contacts on both fragments."""
    stops = set()
    if not len(values):
        return 0, "-"
    # Shrink early. No tests on the unseen ordinary contacts in line 39.
    tests = []
    for m, units in pieces:
        for i, (c, u) in enumerate(zip(m, units)):
            if u.isdigit() or u in "EK~?":
                continue
            t = (m[:i], c, u)
            if t not in stops:
                tests.append(t)
                stops.add(t)
    count = 0
    homes = []
    for home in range(17):
        v = np.tile(values, (16, 1))
        v = v * np.repeat(np.arange(1, 17, dtype=np.int16), len(values))[:, None] % 17
        for prefix, c, u in tests:
            off = (START + sum((v[:, letters.index(a)] for a in prefix), 0) - home) % 17
            i = (v[:, letters.index(c)] + home) % 17
            v = v[on_wheel(u)[off, i]]
            if not len(v):
                break
        if len(v):
            homes.append(str(home + 1))
        count += len(v)
    return count, ",".join(homes) or "-"


def checks():
    toy = "abcde"
    for loops in (["abc", "cd"], ["abc", "cde", "ade"], ["a", "bb", "de"], ["ab", "cde", "cd"]):
        raw = all_values(toy, loops)
        keys = set()
        for row in raw:
            for i in range(1, 17):
                keys.add(tuple(i * row % 17))
        assert len(keys) == 16 * len(raw)
        brute = {
            v
            for v in product(range(17), repeat=len(toy))
            if len(set(v)) == len(v) and all(sum(v[toy.index(c)] for c in word) % 17 == 0 for word in loops)
        }
        assert keys == brute
    for w in "okedyCt":
        on_wheel(w)
    print("full five-letter enumeration and uncollapsed wheel contacts checked", flush=True)


def run(directory):
    checks()
    first, later = gap().split("q")
    sizes = widths(first)
    rest = widths("q" + later)
    active = {}
    for row in placements(directory):
        if 4 * len(row["gap"]) >= len(gap()):
            active.setdefault((row["book"], row["arcs"]), []).append(row)
    result = []
    analyzed = {}
    for (book, arcs), items in active.items():
        row = items[0]
        g = len(row["gap"])
        for n in range((len(first) + 3) // 4, len(first) + 1):
            if not 1 + len(later) <= 4 * (g - n) or g - n > 1 + len(later):
                continue
            groups = paths(row, n)
            loops = tuple(sorted({m for m, u in groups if u[-1].isdigit() or u[-1] == "?"}))
            letters = "".join(sorted(set("".join(m for m, u in groups))))
            if (letters, loops) not in analyzed:
                v = all_values(letters, loops)
                analyzed[letters, loops] = v
            values = analyzed[letters, loops]
            force = forced(letters, groups, values)
            row_unit = n in sizes and g - n in rest
            unique = set()
            for item in items:
                other = paths(item, n)
                assert [m for m, s in groups] == [m for m, s in other]
                for k, v in routes(item):
                    assert any(m.startswith(k) and s.startswith(v) for m, s in other)
                count, hs = physical(letters, other, values)
                if count:
                    unique.add(item["code"])
                result.append(
                    {
                        "book": book,
                        "arcs": arcs,
                        "code": item["code"],
                        "gap": g,
                        "pre_q": n,
                        "i571": int(row_unit),
                        "letters": letters,
                        "normalized": len(values),
                        "first_return": int(force.sum()),
                        "physical": count,
                        "homes": hs,
                    }
                )
            print(arcs, g, n, int(row_unit), len(values), int(force.sum()), sorted(unique), flush=True)
    write(directory / "gap_returns.tsv", result)


if __name__ == "__main__":
    run(output(__doc__))
