"""Check return equations and illustrate the three matched lines from Torrella."""

import numpy as np
from common import write
from pathlib import Path
from common import output
from common import latin17
from common import sources
from route_grid import fit
from bodies_next import show
from four_routes import read
from grid_audit import audit
from itertools import product
from collections import Counter
from functools import lru_cache
from bodies_next import read_tsv
from route_wheel import gap_slices


def last_cases(directory=Path("out")):
    for row in read_tsv(directory / "four_last.tsv"):
        key = tuple(tuple(s.split("+")) for s in row["arms"].split())
        gaps = tuple((int(v[0]), v[2:]) for v in row["gaps"].split())
        yield row["book"].split("_")[1], int(row["case"]), int(row["count"]), key, gaps


@lru_cache(None)
def valid(key, gaps, which, exact):
    return bool(audit(key, gaps, 3, exact, which))


def selected(key, gaps, keep, which, exact=True):
    ids = sorted(set(keep) | {gaps[j][0] for j in which})
    parts = tuple(key[i] for i in ids)
    subset = tuple((ids.index(k), s) if j in which else None for j, (k, s) in enumerate(gaps))
    return valid(parts, subset, tuple(which), exact)


BOOK = "latin_torrella_imaginibus_astrologicis"


def possibilities(key, gap):
    base = [s + c for s, c in key if c] + [key[k][0] + w for k, w in gap]
    internal = []
    for j in (0, 2):
        k, w = gap[j]
        lens = {next(i for i, c in enumerate(m) if c[0] == "q") + 1 for m in gap_slices(j, len(w))}
        internal.append([key[k][0] + w[:n] for n in sorted(lens)])
    for a, b in product(*internal):
        yield base + [a, b]


def distinct(words):
    names = sorted(set("".join(words)))
    a = np.array([[w.count(c) for c in names] for w in words], dtype=np.int32)
    pivot = []
    k = 0
    for j in range(len(names)):
        r = next((x for x in range(k, len(a)) if a[x, j]), None)
        if r is None:
            continue
        pivot.append(j)
        a[[r, k]] = a[[k, r]]
        a[k] = a[k] * pow(int(a[k, j]), -1, 17) % 17
        factor = a[:, j].copy()
        factor[k] = 0
        a = (a - factor[:, None] * a[k]) % 17
        k += 1
    free = [j for j in range(len(names)) if j not in pivot]
    vec = np.eye(len(names), dtype=np.int32)
    vec[pivot] = -a[:k]
    expr = vec[:, free] % 17
    return len(np.unique(expr, axis=0)) == len(names), len(free)


def cancel(books):
    for name, i, n, key, gaps in books:
        if name != "torrella" or i not in (1370, 1478, 1594):
            continue
        x = key[0][0] + key[0][1]
        a = key[gaps[1][0]][0] + gaps[1][1]
        b = key[gaps[2][0]][0] + gaps[2][1]
        assert a == "abelsu" and b == "abetsu" + x and x in ("bordina", "bordin", "bordi")
        assert Counter(a + x) - Counter(b) == Counter("l")
        assert Counter(b) - Counter(a + x) == Counter("t")
        yield {"case": i, "count": n, "row38": a, "row40": x, "row42": b, "forced": "l=t"}


def source_data(folder):
    raw = []
    positions = {}
    n = 0
    for line in sources.corpora.words("latin", tokenizer="model", only=BOOK):
        for word in line:
            data = show(bytes(latin17.fold(word)))
            if 136689 <= n <= 136716 or 136751 <= n <= 136778 or 136840 <= n <= 136864:
                raw.append({"at": n, "word": word, "folded": data})
                for i, c in enumerate(data):
                    positions[n + i] = c
            n += len(data)
        if n > 136870:
            break
    assert {r["at"]: r["word"] for r in raw if r["at"] in (136697, 136759, 136840)} == {
        136697: "alzabel",
        136759: "subordinatur",
        136840: "alzurgalabet",
    }
    write(folder / "torrella_words.tsv", raw)
    return positions


def verify_three(folder):
    positions = source_data(folder)
    by_id = {v["case"]: v for v in cancel(last_cases(folder))}
    assert len(by_id) == 3 and sum(r["count"] for r in by_id.values()) == 99
    for i, (_, n, path) in enumerate(read(folder / "four", BOOK), 1):
        if i not in by_id:
            continue
        row = by_id[i]
        assert n == row["count"]
        for j, k in ((3, "row38"), (5, "row40"), (8, "row42")):
            start, end = path[j][0], path[j + 1][0]
            assert "".join(positions[z] for z in range(start, end)) == row[k]
            row[k + "_start"] = start
            row[k + "_prior"] = positions[start - 1]
    assert all(r["row38_prior"] == "s" and r["row40_prior"] == "u" and r["row42_prior"] == "l" for r in by_id.values())
    for name in ("zl", "it", "remotefox"):
        page = sources.page("f108v", reading=name)
        for ln, head, target in (
            (38, 2, "qokeedy chey qokeedy"),
            (40, 2, "qokeedy qokeedy"),
            (42, 5, "qokeedy okeedy qokey qokeedy"),
        ):
            row = [w.written for w in page.words() if w.locus == f"f108v.{ln}"]
            got = " ".join(row[head : head + len(target.split())])
            assert got == target or ln == 42 and got == target.replace(" okeedy ", " okeody ")
    write(folder / "torrella_cancellation.tsv", by_id.values())


def screen(folder):
    # Not every visit has to be read. Remove one of the two short crossings.
    rows = []
    for rec in read_tsv(folder / "four_grid.tsv"):
        if int(rec["with38"]) == 0:
            continue
        hits = Counter()
        for (arms, gaps), number, _ in read(folder / "four", rec["book"]):
            if fit(arms, gaps, 1) is None:
                continue
            hits["with38"] += number
            if selected(arms, gaps, range(len(arms)), (1, 2)):
                hits["with42"] += number
        assert hits["with38"] == int(rec["with38_matches"])
        rows.append({"book": rec["book"], "with38": hits["with38"], "with38_and_42": hits["with42"]})
    write(folder / "without35.tsv", rows)
    print("Passing 38 and 42, without 35", sum(r["with38_and_42"] for r in rows), flush=True)


def run(folder):
    verify_three(folder)
    rows = []
    for name, i, n, key, gaps in last_cases(folder):
        alternatives = list(possibilities(key, gaps))
        status = any(distinct(w)[0] for w in alternatives)
        coarse = selected(key, gaps, range(len(key)), (0, 1, 2), False)
        assert not coarse or status
        assert not selected(key, gaps, range(len(key)), (0, 1, 2))
        rows.append(
            {
                "book": name,
                "case": i,
                "count": n,
                "returns": len(alternatives),
                "linear": int(status),
                "any_at_slot": int(coarse),
            }
        )
    write(folder / "short_core.tsv", rows)
    print("Last groups", len(rows), sum(r["linear"] for r in rows), sum(r["any_at_slot"] for r in rows), flush=True)
    screen(folder)
    other = folder / "spaces"
    if other.is_dir():
        a = list(last_cases(folder))
        b = list(last_cases(other))
        assert [(name, n, k, g) for name, _, n, k, g in a] == [(name, n, k, g) for name, _, n, k, g in b]
        screen(other)


if __name__ == "__main__":
    run(output(__doc__))
