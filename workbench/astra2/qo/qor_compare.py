"""
Refit the 88-contact passage on every mark for the three line beginnings.
"""

from read54 import slot
from common import WHEEL
from common import write
from read54 import cycle
from common import output
from qor_chain import MIN
from qor_chain import cut
from qor_chain import pack
from qor_chain import trace
from qor_chain import DIRECT
from qor_chain import copies
from qor_chain import encode
from qor_chain import lifted
from itertools import product
from collections import Counter
from qor_chain import base_cases
from qor_chain import completion


def refit(bench="tch", it=False):
    terms = MIN
    short = "qok"
    rows = cut(terms, short, bench, it)
    count = Counter()
    for i, (h, positions) in enumerate(base_cases(terms, short, "q", bench, it, fresh="all")):
        count["positions"] += 1
        extra = completion(positions)
        if extra is None:
            continue
        count["filled"] += 1
        for marks in copies(positions):
            count["maps"] += 1
            for home, beg in product(range(h, 69, 17), range(4)):
                count["tries"] += 1
                for mode in ("fixed", "same", "near"):
                    got = trace(home, beg, marks, rows, "q", False, mode)
                    if got is None:
                        continue
                    assert mode != "fixed"
                    where, arrivals = got
                    assert where[0] == 15 + 17 * beg
                    assert arrivals[0] == where[0] and arrivals[2] in (9, 26) and arrivals[3] in (43, 60)
                    count[mode] += 1
                    yield {
                        "home": home,
                        "copy": beg + 1,
                        "places": where,
                        "mode": mode,
                        "arrivals": arrivals,
                        "base": i,
                        "mapping": marks,
                    }
    print("refit", it, bench, count, flush=True)


def markers(row, kind):
    p = row["places"]
    if kind == "q":
        return p
    h = row["home"]
    return tuple(cycle(53 + h - x) for x in p)


def grid(records):
    # First q is short for all y. The other sixteen positions
    # in the same quarter give the same post-q state except long p.
    for indicator, mode in product(("q", "arrow"), ("same", "near")):
        full = Counter()
        same = Counter()
        first = Counter()
        following = Counter()
        for row in records:
            if row["mode"] != mode:
                continue
            h = row["home"]
            _, b, c, d = markers(row, indicator)
            for place in range(17 * (row["copy"] - 1) + 1, 17 * row["copy"] + 1):
                if place in (43, 60):
                    continue
                a = place if indicator == "q" else cycle(53 + h - place)
                cell = tuple(slot(x) for x in (a, b, c))
                full[cell] += 1
                following[cell, WHEEL.row[d - 1]] += 1
                if len({(i - 1) // 17 for i in (a, b, c)}) == 1:
                    same[cell] += 1
                    if a <= 17:
                        first[cell] += 1
        for cell in product(range(1, 18), repeat=3):
            yield {
                "indicator": indicator,
                "mode": mode,
                "i": cell[0],
                "j": cell[1],
                "k": cell[2],
                "different": int(len(set(cell)) == 3),
                "paths": full[cell],
                "same": same[cell],
                "first": first[cell],
                "f": following[cell, "f"],
                "m": following[cell, "m"],
            }


def tally(rows):
    for indicator, mode in product(("q", "arrow"), ("same", "near")):
        sub = [r for r in rows if r["indicator"] == indicator and r["mode"] == mode]
        assert len(sub) == 17**3
        true = next(r for r in sub if (r["i"], r["j"], r["k"]) == (15, 3, 1))
        print(indicator, mode, true, flush=True)
        for choice in ("paths", "same", "first"):
            for kind in ("different", "all", "after_y"):
                pick = [
                    r[choice] for r in sub if kind == "all" or r["different"] and (kind != "after_y" or r["i"] == 15)
                ]
                yield {
                    "indicator": indicator,
                    "mode": mode,
                    "condition": choice,
                    "panel": kind,
                    "actual": true[choice],
                    "cases": len(pick),
                    "passed": sum(v > 0 for v in pick),
                    "at_least": sum(v >= true[choice] for v in pick),
                    "maximum": max(pick),
                }


def run(folder):
    visits = list(refit())
    details = []
    for row in visits:
        kept = {k: v for k, v in row.items() if k not in ("places", "arrivals", "mapping")}
        kept.update(where=pack(row["places"]), q=pack(row["arrivals"]), layout=encode(row["mapping"]))
        details.append(kept)
    write(folder / "qor_refit.tsv", details)
    cells = list(grid(visits))
    tests = list(tally(cells))
    write(folder / "qor_cells.tsv", cells)
    write(folder / "qor_null.tsv", tests)
    matched = []
    for indicator in ("q", "arrow"):
        for it in (False, True):
            for bench in ("tch", "cht"):
                subset = list(lifted(MIN, "qok", indicator, bench, it))
                matched.extend(subset)
                if it or bench != "tch":
                    continue
                for mode in ("same", "near"):
                    observed = next(
                        r
                        for r in cells
                        if r["indicator"] == indicator and r["mode"] == mode and (r["i"], r["j"], r["k"]) == (15, 3, 1)
                    )
                    locations = [r for r in subset if r["mode"] == mode]
                    assert len(locations) == observed["paths"]
                    assert sum(r["quarter"] for r in locations) == observed["same"]
                    assert sum(r["starts"].startswith("15 3 1 ") for r in locations) == observed["first"]
    write(folder / "qor_continuous.tsv", matched)
    # The required prefix-free vocabulary has no other fill for slot 15.
    for indicator, short in product(("arrow", "q"), ("qok", "qo")):
        print("Prefix", indicator, short, len(list(lifted(DIRECT, short, indicator, guard15=True))))


if __name__ == "__main__":
    run(output(__doc__))
