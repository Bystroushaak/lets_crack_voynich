"""
Test all occurrences of every physically admissible set of three returns on f108v.40.
"""

from common import write
from common import output
from route_grid import fit
from scot_line import BOOK
from scot_line import HOME
from scot_line import SPAN
from scot_free import plant
from scot_line import INDEX
from bodies_next import show
from four_routes import read
from scot_free import search
from scot_free import extract
from collections import Counter
from functools import lru_cache
from patterns import references
from bodies_next import read_tsv
from collections import defaultdict

ORDERS = ((0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 1, 2))
SAMPLES = ("eight", "nine", "ten")


@lru_cache(None)
def physical(arms):
    return fit(arms) is not None


def survivors(folder, rec):
    seen = set()
    total = 0
    count = 0
    for (a, g), n, path in read(folder / "four", rec["book"]):
        if not physical(a):
            continue
        order = tuple(k for p, z, k in path[5:8])
        assert order in ORDERS and all(a[k][1] for k in order)
        seen.add(a)
        total += n
        count += 1
    assert total == int(rec["bodies_matches"]) and count == int(rec["bodies"])
    return seen


def candidates(tables):
    out = defaultdict(set)
    for a in tables:
        for order in ORDERS:
            if max(order) >= len(a) or not all(a[i][1] for i in order):
                continue
            v = tuple("".join(a[k]) for k in order)
            out[v].add((a, order))
    return out


def starts(text, v):
    literal = "".join(v)
    i = 0
    while (i := text.find(literal, i + 1)) >= 0:
        yield i - 1


def context(text, p):
    return text[max(0, p - SPAN) : p].rjust(SPAN, "a") + text[p : p + SPAN].ljust(SPAN, "a")


def checks(folder, text):
    expected = defaultdict(Counter)
    for row in read_tsv(folder / "scot_paths.tsv"):
        anchor = tuple(map(int, row["q_positions"].split()[1:4]))
        expected[int(row["home"]), anchor][int(row["level"])] += 1
    for (h, anchor), group in expected.items():
        counts, _ = search(h, context(text, INDEX), locked=True, target=anchor)
        assert tuple(group[j] for j in range(3)) == counts[1:4] == counts[4:]
    for h in HOME:
        fake, msg, cuts = plant(h)
        qpos = [i for i, w in enumerate(cuts.split("|")) if w.startswith("q")]
        anchor = tuple(p - qpos[0] for p in qpos[1:4])
        counts, proof = search(h, fake, locked=True, target=anchor, capacity=35000)
        assert counts[3]
        rows = (extract(h, fake, v, anchor)[0] for v in proof)
        assert any(row["source"] == msg and row["cuts"] == cuts for row in rows)
        assert search(h, "a" * (2 * SPAN), locked=True, target=anchor)[0][1:] == (0,) * 6
    print(
        len(expected),
        "home and lock groups matched the free screen. All plants and broken controls checked.",
        flush=True,
    )


def options(folder):
    primary = {rec["book"]: rec for rec in read_tsv(folder / "four_grid.tsv")}
    broad = {rec["book"]: rec for rec in read_tsv(folder / "spaces" / "four_grid.tsv")}
    out = {}
    for book, record in broad.items():
        if not int(record["bodies"]):
            assert not int(primary[book]["bodies"])
            continue
        one = survivors(folder, primary[book])
        both = survivors(folder / "spaces", record)
        assert one <= both
        out[book] = (candidates(one), candidates(both))
    return out


def match(text, p, v):
    raw = context(text, p)
    anchor = tuple(sum(map(len, v[:i])) for i in range(1, 4))
    total = [0, 0, 0]
    complete = []
    for h in HOME:
        counts, _ = search(h, raw, locked=True, target=anchor)
        assert counts[1:4] == counts[4:]
        for j in range(3):
            total[j] += counts[1 + j]
        if counts[3]:
            _, proof = search(h, raw, locked=True, target=anchor, capacity=20000)
            for path in proof:
                row, trail = extract(h, raw, path, anchor)
                offset = next(i for i, t in enumerate(trail) if t["mark"][0] == "q")
                begin = p - offset
                if begin >= 0 and begin + len(row["source"]) <= len(text):
                    assert row["source"] == text[begin : begin + len(row["source"])]
                    complete.append(dict(begin=begin, **row))
    return total, complete


def run(folder):
    jobs = options(folder)
    assert len(jobs) == 18
    print("Physical tables in", len(jobs), "books", flush=True)
    records = []
    full = []
    for name, raw in references():
        if name not in jobs:
            continue
        seq = show(raw)
        if name == BOOK:
            checks(folder, seq)
        narrow, broad = jobs[name]
        rows = []
        for v in sorted(broad):
            for p in starts(seq, v):
                counts, cases = match(seq, p, v)
                ref = {"book": name, "at": p, "returns": " ".join(v), "standard": int(v in narrow)}
                rows.append(
                    dict(**ref, ways=len(broad[v]), eight=counts[0], nine=counts[1], ten=counts[2], legal=len(cases))
                )
                full.extend(dict(**ref, **row) for row in cases)
        records.extend(rows)
        print(name, len(rows), [sum(t[k] > 0 for t in rows) for k in SAMPLES], flush=True)
    write(folder / "line_screen.tsv", records)
    if full:
        write(folder / "line_survivors.tsv", full)
    for group in (records, [r for r in records if r["standard"]]):
        print(
            "Totals",
            len(group),
            len({(r["book"], r["returns"]) for r in group}),
            [sum(t[k] > 0 for t in group) for k in SAMPLES],
            [sum(t[k] for t in group) for k in SAMPLES],
        )
    print("Complete paths", len(full))


if __name__ == "__main__":
    run(output(__doc__))
