"""Look for required repeated plaintext blocks anywhere in the I563 reference texts."""

import csv
import numpy as np
from common import write
from repeats import fold
from common import output
from common import RESULTS
from common import sources
from itertools import product
from return_reader import FULL
from collections import Counter
from return_reader import START
from return_reader import decks
from return_reader import joined
from return_reader import example
from collections import defaultdict

SIZE = 8
CASES = {
    "q": (7, 6, 3),
    "qo": (6, 5, 2),
    "qok": (5, 4, 1),
    "qo_ke": (5, 5, 0),
    "qo_ee": (5, 5, 1),
    "qok_ee": (4, 4, 0),
    "whole_group": (1, 1, 0),
}


def references():
    registry = RESULTS / "2026-12-17_unit_reset" / "books.tsv"
    with registry.open() as handle:
        lengths = {r["book"]: int(r["n"]) for r in csv.DictReader(handle, delimiter="\t") if r["mode"] != "equal"}

    assert len(lengths) == 43 and sum(n >= 131500 for n in lengths.values()) == 21
    for language in ("latin", "italian"):
        for book in sources.corpora.texts(language):
            if book.name not in lengths:
                continue
            data = bytes(fold(book, language))
            assert len(data) == lengths.pop(book.name)
            yield book.name, data
    assert not lengths


def blocks(data, w):
    if len(data) < w:
        return np.empty(0, dtype=f"V{w}")
    return np.ndarray(len(data) - w + 1, buffer=data, dtype=f"V{w}", strides=(1,))


def squares(data, width):
    pieces = blocks(data, width)
    return pieces[:-width] == pieces[width:]


def lcp(x, y):
    return next((i for i, (a, b) in enumerate(zip(x, y)) if a != b), min(len(x), len(y)))


def scan(data, size=SIZE):
    square = {w: squares(data, w) for w in range(1, size + 1)}
    triples = {}
    counts = defaultdict(Counter)
    for b, s in square.items():
        hits = np.flatnonzero(s[b:] & s[:-b])
        triples[b] = {data[int(i) : int(i) + b] for i in hits}
        counts[0, b, 0]["points"] = len(hits)
        counts[0, b, 0]["types"] = len(triples[b])

    for a, b in product(square, repeat=2):
        n = len(data) - 2 * a - 2 * b + 1
        if n < 1:
            continue
        hits = np.flatnonzero(square[a][:n] & square[b][2 * a :])
        for i in map(int, hits):
            x = data[i : i + a]
            y = data[i + 2 * a : i + 2 * a + b]
            if x == y:
                continue
            pos = i + 2 * (a + b)
            tail = data[pos : pos + a - 1] == x[:-1]
            above = y in triples[b]
            c = counts[a, b, lcp(x, y)]
            c["loose"] += 1
            c["suffix"] += int(tail)
            c["shared_y"] += int(above)
            c["both"] += int(tail and above)
    return counts


def literal(data, size):
    counts = defaultdict(Counter)
    for a, b in product(range(1, size + 1), repeat=2):
        for i in range(len(data) - 2 * (a + b) + 1):
            x, y = data[i : i + a], data[i + 2 * a : i + 2 * a + b]
            if x == y or not data.startswith(x + x + y + y, i):
                continue
            tail = data.startswith(x + x + y + y + x[:-1], i)
            shared = y + y + y in data
            counts[a, b, lcp(x, y)].update(loose=1, suffix=int(tail), shared_y=int(shared), both=int(tail and shared))

    for b in range(1, size + 1):
        strings = [data[i : i + b] for i in range(len(data) - 3 * b + 1) if data.startswith(data[i : i + b] * 3, i)]
        counts[0, b, 0].update(points=len(strings), types=len(set(strings)))
    return counts


def checks():
    rng = np.random.default_rng(10875)
    for turn in range(80):
        sample = rng.integers(0, 1 + turn % 7, turn + 1, dtype=np.uint8).tobytes()
        assert literal(sample, 5) == scan(sample, 5)

    for policy, home, mask, x, y in (("qo", 6, 0, "tiicgs", "ticgu"), ("qok", 18, FULL, "iicgt", "icgf")):
        top, lower = y * 3, x * 2 + y * 2 + x[:-1]
        for msg, target in ((top, "qokedy" * 3 + policy), (lower, "qokeedy" * 2 + "qokedy" * 2 + "qokeedy")):
            trail = example(decks()[52], home, START, mask, msg)
            assert policy + joined(trail) == target
        key = CASES[policy]
        data = (lower + "zz" + top).encode()
        assert scan(data)[key]["both"] >= 1
        assert scan(data) == literal(data, SIZE)

    print("Fixed-piece plants reproduced, 80 direct scans agree", flush=True)


def profile(counts):
    for (a, b, c), tally in sorted(counts.items()):
        yield {
            "a": a,
            "b": b,
            "common": c,
            "loose": tally["loose"],
            "suffix": tally["suffix"],
            "same_y": tally["shared_y"],
            "both": tally["both"],
            "triples": tally["points"],
            "triple_types": tally["types"],
        }


def run(directory):
    checks()
    rng = np.random.default_rng(77538)
    rows, totals, catalog = [], defaultdict(lambda: defaultdict(Counter)), []
    for name, text in references():
        panel = "long" if len(text) >= 131500 else "short"
        catalog.append({"book": name, "panel": panel, "length": len(text)})
        perm = rng.permutation(np.frombuffer(text, dtype=np.uint8)).tobytes()
        for mode, data in (("source", text), ("shuffled", perm)):
            counts = scan(data)
            for record in profile(counts):
                rows.append(dict(book=name, panel=panel, mode=mode, **record))
            for key, tally in counts.items():
                totals["all", mode][key] += tally
                if panel == "long":
                    totals["long", mode][key] += tally

    write(directory / "books.tsv", catalog)
    write(directory / "fixed_by_book.tsv", rows)
    full, selected = [], []
    for (panel, mode), counts in sorted(totals.items()):
        for entry in profile(counts):
            full.append(dict(panel=panel, mode=mode, **entry))

        for label, (a, b, c) in CASES.items():
            relaxed = sum((counts[a, b, k] for k in range(min(a, b) + 1)), Counter())
            strict = counts[a, b, c]
            selected.append(
                {
                    "panel": panel,
                    "mode": mode,
                    "policy": label,
                    "x": a,
                    "y": b,
                    "common": c,
                    "top": counts[0, b, 0]["points"],
                    "loose": relaxed["loose"],
                    "loose_tail": relaxed["suffix"],
                    "loose_both": relaxed["both"],
                    "exact": strict["loose"],
                    "exact_tail": strict["suffix"],
                    "exact_both": strict["both"],
                }
            )

    write(directory / "fixed.tsv", full)
    write(directory / "fixed_summary.tsv", selected)
    print("Scanned", len(catalog), "books,", sum(r["length"] for r in catalog), "letters")


if __name__ == "__main__":
    run(output(__doc__))
