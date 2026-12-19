"""
Stop carrying the angle at a word boundary. Check the nine shifts on unused endings.
"""

import numpy as np
from common import write
from common import output
from common import samples
from zero_free import make
from zero_test import mask
from common import capacity
from zero_free import ORDER
from zero_free import solve
from zero_words import CORE
from zero_test import lookup
from zero_words import split
from zero_free import accepts
from zero_words import bridge
from zero_test import mappings
from zero_words import options
from collections import Counter
from bodies_next import read_tsv
from tempfile import TemporaryDirectory

NINE = ORDER[:9]
VALUES = (1, 14, 7, 0, 4, 12, 10, 13, 6)
FROZEN = dict(zip(NINE, VALUES, strict=True))


def menu(word):
    return tuple(body for q, body in options(word))


def data(folder, book):
    units = {(s["locus"], s["position"]): s["word"] for g in capacity.runs(book) for s in g}
    for r in read_tsv(folder / "zero_intervals.tsv"):
        if r["core"] != "1" or r["offset"] != "0" or r["end_offset"] != "0":
            continue
        pieces = tuple(units[r["line"], i] for i in range(int(r["start"]), int(r["stop"])))
        assert pieces and "".join(pieces) == r["raw"]
        assert all(split(v) is not None for v in (pieces[0][1:],) + pieces[1:])
        assert len(menu(pieces[0])) == len(menu(r["raw"]))
        assert all(accepts(menu("".join(pieces[:j])), FROZEN) for j in range(1, len(pieces) + 1))
        yield pieces


def extra(book):
    for line in capacity.runs(book):
        for i, s in enumerate(line):
            if not s["word"].startswith("q"):
                continue
            trail = []
            for later in line[i:]:
                v = later["word"]
                if not trail:
                    v = v[1:]
                basic = split(v)
                if basic is None or not set(basic) <= set(CORE):
                    break
                trail.append(later["word"])
            while trail:
                rest = "".join(r["word"] for r in line[i + len(trail) :])
                written = "".join(trail)
                if not bridge(written, rest, True):
                    break
                trail.pop()
            if not trail:
                continue
            variants = menu(written)
            assert variants
            hit = int(not accepts(variants, FROZEN))
            closed = int(rest.startswith("q"))
            if not closed:
                assert not any("q" in w for w in trail[1:])
            yield {
                "page": s["page"],
                "line": s["locus"],
                "start": s["position"],
                "n": len(trail),
                "closed": closed,
                "fail": hit,
                "words": " ".join(trail),
                "after": rest[:8],
            }


def errors(func, folder):
    rows = []
    for label, book in samples():
        check = list(extra(book))
        stats = Counter((r["closed"], r["fail"]) for r in check)
        print(label, len(check), stats, flush=True)
        for r in check:
            if r["fail"] or label == "agreement":
                rows.append(dict(sample=label, **r))
        if label == "agreement":
            keys = sorted({r["words"].replace(" ", "") for r in check})
            totals = solve(func, {w: menu(w) for w in keys}, NINE)[0]
            print("Maximal", len(keys), totals, flush=True)
    write(folder / "zero_extended.tsv", rows)


def limited(func, folder, book):
    items = list(data(folder, book))
    assert len(items) == 1250
    table = mappings(CORE)
    lut = lookup(90)
    memo = {}
    rows = []
    for n in (8, 4, 3, 2, 1):
        unique = sorted({"".join(seq[:n]) for seq in items})
        forms = {w: menu(w) for w in unique}
        assert any(w.startswith("qoo") for w in unique)
        bad = np.zeros(len(table), dtype=np.uint32)
        for raw in unique:
            if raw not in memo:
                memo[raw] = mask(table, raw, lut)
            bad |= memo[raw]
        physical = int(len(table) * 17 - np.bitwise_count(bad).sum())
        counts, trial, _ = solve(func, forms, NINE)
        print(n, len(forms), physical, counts, flush=True)
        rows.append(
            {
                "words": n,
                "n": len(items),
                "unique": len(unique),
                "physical": physical,
                "nine": counts[-1],
                "steps": " ".join(map(str, counts)),
                "example": " ".join(map(str, trial[-1, :9])) if counts[-1] else "",
            }
        )
    write(folder / "zero_gaps.tsv", rows)


def run(folder):
    with TemporaryDirectory() as temp:
        f = make(temp)
        errors(f, folder)
        limited(f, folder, next(book for label, book in samples() if label == "agreement"))


if __name__ == "__main__":
    run(output(__doc__))
