"""
Locate interior obstructions of the I601 table with all word edges free.

Allow arbitrary q lengths, partial first and last pieces and a free
initial row. A jump changes the scheduled row after a whole contact.
The counted cost is an optimistic bound. See ceiling_plan.md.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_first_read/ceiling.py
"""

from __future__ import annotations

import argparse

from sequence_score import save
from sequence_score import outside
from sequence_score import paragraphs

from q_copy import arm
from pathlib import Path
from q_copy import TABLE
from screen import SPLIT
from first_read import HERE
from first_read import emit
from first_read import THREE
from typing import NamedTuple
from itertools import pairwise
from collections import Counter
from first_read import readings
from functools import lru_cache
from q_copy import unrestricted
from itertools import combinations
from box.control.streams import rng
from collections import defaultdict

Signs = tuple[str, ...]
ROWS = range(1, 5)
CELLS = {p: tuple(row) + (("q", "qo") if p == 3 else ()) for p, row in enumerate(TABLE, 1)}
PIECES = {p: tuple(tuple(SPLIT.findall(t)) for t in row) for p, row in CELLS.items()}
SUFFIXES = {p: tuple(sorted({t[i:] for t in row for i in range(len(t))})) for p, row in PIECES.items()}
SIGNS = frozenset(a for row in PIECES.values() for piece in row for a in piece)


class Cost(NamedTuple):
    jumps: int
    possible: int
    forced: int


@lru_cache(maxsize=90000)
def minimum(seq: Signs, expected: int = 0) -> Cost | None:
    """
    Return the lowest number of jumps, union and intersection of their positions.
    A bit at index i means a change before sign i of this suffix, numbered from 0.
    """
    if not seq:
        return Cost(0, 0, 0)

    best = None
    for p, row in (PIECES if expected else SUFFIXES).items():
        change = int(bool(expected) and p != expected)
        if best and best.jumps < change:
            continue
        for t in row:
            n = min(len(t), len(seq))
            if t[:n] != seq[:n]:
                continue

            rest = minimum(seq[n:], arm(p, 1))
            if rest is None:
                continue

            trial = Cost(rest.jumps + change, (rest.possible << n) | change, (rest.forced << n) | change)
            if best is None or trial.jumps < best.jumps:
                best = trial
            elif trial.jumps == best.jumps:
                best = Cost(best.jumps, best.possible | trial.possible, best.forced & trial.forced)
    return best


# Independent character automaton. Keep ch and sh indivisible at a free edge.
Node = tuple[int, str, int]
ENTRIES = {p: tuple((p, w, 0) for w in CELLS[p]) for p in ROWS}
STARTS = sum(ENTRIES.values(), ())
INTERIOR = tuple((p, w, i) for p, w, _ in STARTS for i, ch in enumerate(w) if ch != "h")


@lru_cache(maxsize=85000)
def legal(text: str, left: bool = True, right: bool = True, free: bool = False) -> bool:
    """Follow single EVA characters through all possible contacts."""
    if not text:
        return True
    states = INTERIOR if left else STARTS
    for i, c in enumerate(text):
        more = set()
        for p, w, k in states:
            if w[k] != c:
                continue

            complete = k + 1 == len(w)
            if i + 1 == len(text):
                if complete or (right and w[k + 1] != "h"):
                    return True
                continue

            if complete:
                more.update(STARTS if free else ENTRIES[4 if p == 1 else p - 1])
            else:
                more.add((p, w, k + 1))
        if not more:
            return False

        states = tuple(more)

    return False


def brute(seq: Signs) -> Cost | None:
    """Try every set of places at which to abandon the scheduled rotation."""
    n = len(seq)
    for k in range(n):
        sites = []
        for cuts in combinations(range(1, n), k):
            edges = (0, *cuts, n)
            if all(legal("".join(seq[i:j]), i == 0, j == n) for i, j in pairwise(edges)):
                sites.append(sum(1 << j for j in cuts))

        if sites:
            every = some = sites[0]
            for mask in sites[1:]:
                every &= mask
                some |= mask
            return Cost(k, some, every)

    return None


def verify() -> str:
    draw = rng(601, "interiors")
    for _ in range(5000):
        xs = tuple(draw.randint(1, 17) for _ in range(draw.randint(1, 12)))
        w = emit(draw.randint(1, 4), xs, THREE)
        seq = tuple(SPLIT.findall(w))
        i = draw.randrange(len(seq))
        j = draw.randint(i + 1, len(seq))
        assert minimum(seq[i:j]) == Cost(0, 0, 0) and legal("".join(seq[i:j]))

    return "5000 randomly clipped substrings of known I600 output passed both readers."


def blocks(seq: Signs) -> frozenset[Signs]:
    """
    Exclusion persists under extension. Test the two immediate proper subwords.
    Use sign tuples throughout to keep a bare c or h distinct from the unit ch.
    """
    out = set()
    for i in range(len(seq)):
        for j in range(i + 1, len(seq) + 1):
            t = seq[i:j]
            if minimum(t) == Cost(0, 0, 0):
                continue

            if minimum(t[1:]) == Cost(0, 0, 0):
                out.add(t)
            break

    return frozenset(out)


def places(mask: int) -> str:
    return " ".join(str(i) for i in range(mask.bit_length()) if mask & (1 << i))


class Word(NamedTuple):
    signs: Signs
    levels: dict[str, bool]
    cost: Cost | None
    excluded: frozenset[Signs]


@lru_cache(maxsize=30000)
def classify(w: str) -> Word:
    seq = tuple(SPLIT.findall(w))
    assert "".join(seq) == w
    complete = any(unrestricted(w, p) for p in ROWS)
    result = minimum(seq)
    ordered = result == Cost(0, 0, 0)
    free = result is not None
    assert legal(w, False, False) == complete
    assert legal(w) == ordered
    assert legal(w, free=True) == free
    if len(seq) <= 6:
        assert brute(seq) == result, (w, brute(seq), result)

    levels = {
        "ordinary": bool(readings(w)),
        "free_q": complete,
        "open": ordered,
        "at_most_one": free and result.jumps <= 1,
        "arbitrary_rows": free,
        "inventory": set(seq) <= SIGNS,
    }
    assert sorted(levels.values()) == list(levels.values())
    factors = blocks(seq) if not ordered else frozenset()
    assert bool(factors) != ordered
    return Word(seq, levels, result, factors)


def agreed(line, other, i: int) -> bool:
    if other is None or i >= len(other.words) or line.words[i] != other.words[i]:
        return False

    for j in (i, i + 1):
        if j == 0 or j == len(line.words) == len(other.words):
            continue
        if j >= min(len(line.words), len(other.words)) or not line.breaks[j] == other.breaks[j] == " ":
            return False

    return True


def measure(src: str, docs: dict, other: dict) -> tuple[list[dict], list[dict], list[dict]]:
    totals = defaultdict(Counter)
    obstruction = defaultdict(Counter)
    examples = {}
    locations = []
    for loc, line in docs.items():
        if not outside(loc):
            continue

        words = [classify(w) for w in line.words]
        n = len(words)
        if n >= 2:
            totals["lines"].update(tested=1, **{k: int(all(t.levels[k] for t in words)) for k in words[0].levels})
        for i, (w, t) in enumerate(zip(line.words, words, strict=True)):
            firm = agreed(line, other.get(loc), i)
            cut = t.cost
            for sample in ("words", "firm" if firm else "other"):
                totals[sample].update(tested=1, **t.levels)
                if cut:
                    totals[sample].update(
                        min_jumps=cut.jumps,
                        one_site=int(cut.jumps == 1 and cut.possible.bit_count() == 1),
                        any_forced=int(bool(cut.forced)),
                    )
            for f in t.excluded:
                obstruction[f].update(
                    tokens=1,
                    firm=int(firm),
                    alone=int(len(t.excluded) == 1),
                    in_inventory_word=int(t.levels["inventory"]),
                )
                examples.setdefault(f, (loc, i + 1, w))

            if loc in ("f10r.1", "f76r.56", "f78r.24"):
                locations.append(
                    {
                        "src": src,
                        "loc": loc,
                        "index": i + 1,
                        "text": w,
                        "signs": " ".join(t.signs),
                        **{k: int(v) for k, v in t.levels.items()},
                        "jumps": cut.jumps if cut else "-",
                        "can_change_before": places(cut.possible) if cut else "",
                        "must_change_before": places(cut.forced) if cut else "",
                        "excluded": "|".join(" ".join(f) for f in sorted(t.excluded)),
                    }
                )

    counts = [{"src": src, "subset": k, **v} for k, v in totals.items()]
    hits = []
    for f, row in sorted(obstruction.items(), key=lambda z: (-z[1]["tokens"], z[0])):
        cost = minimum(f)
        kind = "missing_sign" if not set(f) <= SIGNS else "rows" if cost else "pieces"
        loc, index, w = examples[f]
        hits.append(
            {
                "src": src,
                "fragment": " ".join(f),
                "n": len(f),
                "kind": kind,
                **row,
                "example": f"{loc}.{index}",
                "word": w,
                "possible": places(cost.possible) if cost else "",
                "forced": places(cost.forced) if cost else "",
            }
        )
    return counts, hits, locations


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    note = verify()
    zl, it = paragraphs("zl"), paragraphs("it")
    totals, fragments, examples = [], [], []
    for s, a, b in (("zl", zl, it), ("it", it, zl)):
        rows, items, hits = measure(s, a, b)
        totals.extend(rows)
        fragments.extend(items)
        examples.extend(hits)
        print(*rows[:2], sep="\n", flush=True)

    save(args.out / "ceiling.tsv", totals)
    save(args.out / "excluded.tsv", fragments)
    save(args.out / "interior_examples.tsv", examples)
    (args.out / "ceiling_check.txt").write_text(note + "\n")


if __name__ == "__main__":
    main()
