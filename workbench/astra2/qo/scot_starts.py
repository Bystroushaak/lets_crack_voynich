"""
Recover exact f108v.40 starts from the compressed 599 and score conditioned neighbours.
"""

import random
from common import write
from common import output
from scot_free import data
from scot_line import BOOK
from scot_line import HOME
from scot_line import SPAN
from four_routes import ANY
from scot_line import INDEX
from bodies_next import show
from four_routes import read
from scot_free import search
from scot_line import TARGET
from four_routes import locate
from collections import Counter
from patterns import references
from bodies_next import read_tsv
from cross_spaces import revised
from four_routes import signature
from four_routes import constraints

SEED = 1084013
TRIALS = 199


def context(raw, p):
    return show(raw[p - SPAN : p + SPAN])


def positions(folder, raw, book):
    for subdir, limits in ((folder, constraints()), (folder / "spaces", revised(folder / "spaces", False))):
        keep = {int(v["case"]): int(v["count"]) for v in read_tsv(subdir / "four_last.tsv") if v["book"] == book}
        wanted = {s: n for i, (s, n, _) in enumerate(read(subdir / "four", book), 1) if i in keep}
        assert sorted(keep.values()) == sorted(wanted.values())
        rows, _ = locate(raw, limits, ANY, cap=4, capacity=60000)
        counts = Counter()
        hits = Counter()
        for row in rows:
            path = tuple(map(tuple, row.tolist()))
            tag = signature(raw, path)
            if tag in wanted:
                counts[tag] += 1
                hits[path[5][0] - 1] += 1
        assert counts == wanted
        for p, n in hits.items():
            yield {
                "book": book,
                "spaces": int(subdir != folder),
                "anchor": p,
                "letter": show(raw[p : p + 1]),
                "count": n,
            }


def panels(raw):
    rng = random.Random(SEED)
    other_rng = random.Random(SEED)
    text = context(raw, INDEX)
    prefix = text[:SPAN]
    suffix = text[SPAN + len(TARGET) :]
    assert data(prefix, suffix) == text
    yield "actual", 0, INDEX, text
    # Keep offsets equal to the first pilot, which permuted all 44
    # letters in the buffer before sampling unrelated contexts.
    for _ in range(TRIALS):
        other_rng.shuffle(list(range(7)))
        other_rng.shuffle(list(range(len(suffix))))
    for i in range(1, TRIALS + 1):
        left = list(prefix[-7:])
        right = list(suffix[:39])
        rng.shuffle(left)
        rng.shuffle(right)
        test = data(prefix[:-7] + "".join(left), "".join(right) + suffix[39:])
        assert test[SPAN : SPAN + 11] == TARGET and len(test) == 2 * SPAN
        assert Counter(test[SPAN + 11 : SPAN + 50]) == Counter(suffix[:39])
        assert test[SPAN + 50 :] == text[SPAN + 50 :]
        yield "shuffle", i, INDEX, test
    for i in range(1, TRIALS + 1):
        j = INDEX
        while abs(j - INDEX) <= 2 * SPAN:
            j = other_rng.randrange(SPAN, len(raw) - SPAN)
        test = context(raw, j)
        yield "other", i, j, data(test[:SPAN], test[SPAN + len(TARGET) :])


def compare(folder, raw):
    rows = []
    for mode, i, p, text in panels(raw):
        counts = [search(h, text, locked=True)[0] for h in HOME]
        assert all(r[1:4] == r[4:] for r in counts)
        totals = [sum(t[x] for t in counts) for x in range(1, 4)]
        rows.append(
            {
                "mode": mode,
                "trial": i,
                "where": p,
                "before": text[SPAN - 7 : SPAN],
                "after": text[SPAN + 11 :],
                "eight": totals[0],
                "nine": totals[1],
                "ten": totals[2],
            }
        )
    assert rows[0]["eight"] == 2 and not rows[0]["nine"]
    write(folder / "scot_controls.tsv", rows)
    for mode in ("actual", "shuffle", "other"):
        tests = [r for r in rows if r["mode"] == mode]
        print(
            mode,
            len(tests),
            [sum(r[k] > 0 for r in tests) for k in ("eight", "nine", "ten")],
            sum(r["eight"] >= 2 for r in tests),
            flush=True,
        )


def run(folder):
    books = {r["book"] for r in read_tsv(folder / "four_last.tsv")}
    assert len(books) == 2
    rows = []
    for book, raw in references():
        if book not in books:
            continue
        rows.extend(positions(folder, raw, book))
        print(book, [row for row in rows if row["book"] == book], flush=True)
        if book == BOOK:
            scot = raw
    assert sum(r["count"] for r in rows) == 1198
    write(folder / "scot_starts.tsv", rows)
    compare(folder, scot)


if __name__ == "__main__":
    run(output(__doc__))
