"""Allow a stroke to cross ordinary spaces in the f108v gap budget."""

import argparse
import itertools
from common import write
from pathlib import Path
from bodies_next import X
from common import sources
from four_routes import run
from grid_audit import grid
from bodies_next import cost
from functools import lru_cache
from four_routes import constraints
from route_grid import run as physical


@lru_cache(None)
def inventory():
    return frozenset(grid())


def budget(words):
    text = "".join(words)
    options = inventory()
    n = len(text)
    longest = max(map(len, options))
    special = [0] * n
    start = 0
    for word in words:
        stop = start + len(word)
        if cost(word) >= 100000:
            special[start:stop] = [stop] * len(word)
        start = stop
    best = [0] + [1 + n] * n
    path = [()] * (1 + n)
    for i in range(n):
        for j in range(i + 1, 1 + max(special[i], min(n, i + longest))):
            if (j <= special[i] or text[i:j] in options) and best[j] > best[i] + 1:
                best[j] = best[i] + 1
                path[j] = path[i] + (text[i:j],)
    assert "".join(path[n]) == text and len(path[n]) == best[n]
    return best[n], path[n]


def series(name):
    seq = [w.written for w in sources.page("f108v", reading=name).words() if 34 <= int(w.locus.split(".")[1]) <= 52]
    hits = [j for j, t in enumerate(seq) if t == X]
    for i, j in itertools.pairwise(hits):
        w = seq[i + 1 : j]
        prev = sum(cost(v) if cost(v) < 100000 else 1 for v in w)
        new, marks = budget(w)
        yield w, prev, new, marks


def revised(directory, record):
    lower, upper, flags = constraints()
    assert budget(["y", "d"])[0] == 1
    assert budget(["qokeedy"])[0] == 3
    assert budget(["ain"])[0] == 1 and "ain" not in inventory()
    rows = []
    for name in ("zl", "it"):
        for i, (w, old, new, path) in enumerate(series(name)):
            assert new <= old
            rows.append(
                {
                    "reading": name,
                    "after": i + 1,
                    "word_floor": old,
                    "across_floor": new,
                    "text": " ".join(w),
                    "witness": "|".join(path),
                }
            )
    assert len(rows) == 32
    if record:
        write(directory / "spaces.tsv", rows)
    base = [min(a["word_floor"], b["word_floor"]) for a, b in zip(rows[:16], rows[16:], strict=True)] + [0]
    low = [min(a["across_floor"], b["across_floor"]) for a, b in zip(rows[:16], rows[16:], strict=True)] + [0]
    assert base == lower
    assert [i for i in range(len(base)) if base[i] != low[i]] == [7, 11]
    assert all(lo <= hi for lo, hi in zip(low, upper, strict=True))
    return low, upper, flags


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--controls", type=Path)
    parser.add_argument("--batch", type=int, choices=range(5))
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    if args.batch is None:
        physical(args.out, args.controls or args.out.parent)
    else:
        run(args.out, args.batch, revised(args.out, args.batch == 0))
