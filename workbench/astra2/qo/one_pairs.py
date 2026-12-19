"""
Audit the two four-way spelling collisions. Keep the one extra suffix
separate. No word on f66r belongs to the counting sample.
"""

import random
from common import write
from one_home import use
from common import output
from one_bench import pen
from gate_copy import SEED
from one_choice import read
from one_home import LABELS
from one_bench import ORDERS
from one_bench import SAMPLE
from one_spell import sample
from gate_rows import collect
from itertools import product
from one_choice import render
from collections import Counter
from one_bench import ALTERNATE
from one_bench_check import ALL
from one_choice import spelling
from one_choice import decisions

PAIRS = (
    ("tch", "f10r.4", 3, "f105v.14", 10),
    ("cht", "f10r.4", 3, "f78r.30", 8),
    ("t", "f10r.4", 3, "f10r.2", 4),
    ("tch", "f16v.10", 5, "f16v.11", 2),
    ("cht", "f76v.21", 4, "f76v.37", 6),
    ("t", "f46r.8", 3, "f46r.8", 6),
)


def controls():
    rng = random.Random(SEED + 377)
    checked = 0
    for order in ORDERS:
        for i in range(1, 7):
            for letters in product(("ch", "sh", "k", "t", "o"), repeat=i):
                raw = "".join(letters)
                for flag in (True, False):
                    ink = spelling(raw, order, lambda *a, flag=flag: flag)
                    assert ink == (pen(raw, order, True) if flag else raw)
                    back, choices = decisions(ink, order)
                    assert back == raw and all(f == flag for j, f in choices)
                    checked += 1
                toggled = spelling(raw, order, lambda p, j, m: rng.getrandbits(1))
                assert decisions(toggled, order)[0] == raw
        for start in ALL:
            for ink in (SAMPLE, ALTERNATE):
                src, end = read(ink, start, order)
                assert render(src, start, order) == (ink, end)
                assert render(src, start, order, ALL) == use(src, start, False, LABELS)
            for _ in range(12):
                text = " / ".join(
                    " ".join("".join(rng.choices(LABELS + "mmmmeerr", k=10)) for _ in range(4)) for i in range(2)
                )
                separate = rng.sample(ALL, rng.randrange(69))
                ink, end = render(text, start, order, separate)
                assert read(ink, start, order) == (text, end)
    print("Fixed decisions", checked, "and free choices tested", flush=True)


def check_word(z, t, loc, n, w):
    i = n - 1
    a, b = z[loc], t[loc]
    j = i + len(b) - len(a)
    for row, k in ((a, i), (b, j)):
        c = row[k]
        assert c.written == w and not c.uncertain and c.part == 1 and len(c.variants) == 1
        assert c.before == " " and (k == len(row) - 1 or row[k + 1].before == " ")
    if len(a) != len(b):
        assert (loc, i, j) == ("f16v.10", 4, 3)
        assert (
            tuple(u.written for u in a[i - 1 :])
            == tuple(u.written for u in b[j - 1 :])
            == ("ykchy", "chckhy", "otain", "cthor", "cthy")
        )
    return j + 1


def compare(order, joined, plain):
    same = 0
    for p in ALL:
        ways = []
        for ink in (joined, plain):
            try:
                ways.append(read(ink, p, order))
            except ValueError:
                ways.append(None)
        assert ways[0] == ways[1]
        if ways[0]:
            same += 1
            text, end = ways[0]
            assert render(text, p, order) == (joined, end)
            assert render(text, p, order, ALL) == (plain, end)
    assert same == 64
    return read(joined, 1, order)


def run(folder):
    controls()
    cells = [c for g in sample() for c in g]
    counts = Counter(c.ink for c in cells)
    where = {(c.locus, c.idx): c.ink for c in cells}
    z, t = collect("zl")[0], collect("it")[0]
    assert len(cells) == 16663
    out = []
    for i, (order, a, x, b, y) in enumerate(PAIRS):
        merged = "chcthy" if i < 3 else "chckhy"
        raw, flags = decisions(merged, order)
        assert flags == ((2, True),) and decisions(raw, order) == (raw, ((2, False),))
        first = check_word(z, t, a, x, merged)
        second = check_word(z, t, b, y, raw)
        assert where[b, y] == raw and (where.get((a, x)) == merged) == (a != "f16v.10")
        letters, end = compare(order, merged, raw)
        rec = {
            "order": order,
            "joined": merged,
            "plain": raw,
            "n_joined": counts[merged],
            "n_plain": counts[raw],
            "left": a,
            "zl": x,
            "it": first,
            "strict": int(first == x),
            "right": b,
            "other_zl": y,
            "other_it": second,
            "same_side": int(z[a][0].page == z[b][0].page),
            "input": letters,
            "after": end,
        }
        print(rec, flush=True)
        out.append(rec)
    assert all(row["same_side"] for row in out[3:])
    write(folder / "bench_pairs.tsv", out)


if __name__ == "__main__":
    run(output(__doc__))
