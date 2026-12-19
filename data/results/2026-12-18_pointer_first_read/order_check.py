"""
How specific are complete lines and transitions to their recorded order?

Exact counts of labelled permutations within each side of an illustration,
plus matched successor controls on adjacent pairs. See controls_plan.md.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_first_read/order_check.py
"""

from __future__ import annotations

import math
import argparse

from first_read import HERE
from first_read import Hand
from first_read import read
from first_read import take
from first_read import THREE
from first_read import after
from first_read import choose
from first_read import decode
from first_read import ordinary
from first_read import proposal
from first_read import readings

import itertools
from box import sources
from pathlib import Path
from collections import Counter
from functools import lru_cache
from sequence_score import Line
from sequence_score import save
from sequence_score import solve
from sequence_score import outside
from collections import defaultdict
from sequence_score import paragraphs


def candidates(h: Hand, w: str) -> list[int]:
    """The only two exceptional arms with the same initial are the ch cases."""
    if w.startswith("o"):
        return [1]
    if w.startswith("d"):
        return [3]
    if w.startswith("q") and (h.p, h.slot) == (4, 8):
        return [2]
    if w.startswith("ch"):
        extra = {(2, 16): 4, (4, 8): 2}.get((h.p, h.slot))
        return [1, extra] if extra else [1]
    return []


def alternatives(h: Hand, w: str) -> list:
    return [
        (p, xs) for p in candidates(h, w) if p != ordinary(h) and (xs := read(p, w, THREE)) and proposal(h, xs) == p
    ]


@lru_cache(maxsize=60000)
def step(h: Hand, w: str) -> Hand | None:
    """A second reading procedure using only the ordinary arm and initial-sign candidates."""
    b = ordinary(h)
    xs = read(b, w, THREE)
    if xs:
        result = (b, xs) if choose(h, xs, "exact") == b else None
    else:
        moves = alternatives(h, w)
        result = moves[0] if len(moves) == 1 else None
    assert result == take(h, w, "exact")
    return after(*result, h.phase) if result else None


@lru_cache(maxsize=24000)
def starts(word: str) -> tuple[Hand, ...]:
    return tuple(after(p, xs, 0) for p, xs in readings(word))


def order(line: Line) -> tuple[int, int, int]:
    """Count all permitted labelled permutations, keeping duplicate hands for distinct starts."""
    n = len(line.words)
    bounds = [0] + [i for i in range(1, n) if line.breaks[i] == "/"] + [n]
    masks = []
    total = 1
    for a, b in itertools.pairwise(bounds):
        masks.extend([(1 << b) - (1 << a)] * (b - a))
        total *= math.factorial(b - a)

    @lru_cache(None)
    def visit(left: int, hands: tuple[Hand, ...]) -> tuple[int, int]:
        if not left:
            return 1, int(len(hands) == 1)

        i = n - left.bit_count()
        available = masks[i] & left
        ok = unique = 0
        while available:
            bit = available & -available
            available -= bit
            w = line.words[bit.bit_length() - 1]
            new = starts(w) if not i else tuple(sorted(h for old in hands if (h := step(old, w))))
            if not new:
                continue
            a, b = visit(left ^ bit, new)
            ok += a
            unique += b

        return ok, unique

    possible, unique = visit((1 << n) - 1, ())
    visit.cache_clear()
    return total, possible, unique


def tail(rows: list[dict], target: str) -> tuple[int, float, float]:
    distribution = [1.0]
    observed = 0
    mean = 0.0
    for r in rows:
        prob = r[target] / r["orders"]
        observed += r["recorded_" + target]
        mean += prob
        distribution = [
            x * (1 - prob) + y * prob for x, y in zip(distribution + [0.0], [0.0] + distribution, strict=True)
        ]
    return observed, round(mean, 5), round(sum(distribution[observed:]), 7)


def whole_lines(src: str, docs: dict[str, Line]) -> tuple[list[dict], list[dict]]:
    rows = []
    counts = Counter()
    for loc, line in docs.items():
        n = len(line.words)
        if n < 2 or not outside(loc):
            continue
        counts[n] += 1
        if not all(map(readings, line.words)):
            continue

        total, ok, unique = order(line)
        rs = [p for p in range(1, 5) if decode(line.words, p)]
        assert 0 <= unique <= ok <= total
        assert not rs or ok
        if total == 1:
            assert ok == bool(rs) and unique == (len(rs) == 1)
        rows.append(
            {
                "src": src,
                "loc": loc,
                "n": n,
                "words": " ".join(line.words),
                "recorded_admitted": int(bool(rs)),
                "recorded_unique": int(len(rs) == 1),
                "orders": total,
                "admitted": ok,
                "unique": unique,
            }
        )

    summary = []
    for length in (2, 4, 6):
        group = [r for r in rows if r["n"] >= length]
        for goal in ("admitted", "unique"):
            observed, mean, ge = tail(group, goal)
            summary.append(
                {
                    "src": src,
                    "min_words": length,
                    "goal": goal,
                    "lines": sum(k for n, k in counts.items() if n >= length),
                    "eligible": len(group),
                    "observed": observed,
                    "expected": mean,
                    "tail": ge,
                }
            )
    return rows, summary


@lru_cache(maxsize=46000)
def pair(a: str, b: str) -> tuple[int, ...]:
    hands = starts(a)
    if not hands or not starts(b):
        return 0, 0, 0, 0

    exact = int(sum(step(h, b) is not None for h in hands) == 1)
    joint = int(len(solve((a, b), "three", True)) == 1)
    plain = int(sum(any(ordinary(h) == p for p, xs in readings(b)) for h in hands) == 1)
    return exact, joint, plain, exact - joint


def moments(values: list[list[int]]) -> tuple[int, float, float]:
    """Mean and variance of the score under a uniform assignment in this stratum."""
    n = len(values)
    observed = sum(row[i] for i, row in enumerate(values))
    rows = [sum(row) for row in values]
    cols = list(map(sum, zip(*values, strict=True)))
    mean = sum(rows) / n
    if n == 1:
        return observed, mean, 0.0
    residual = (
        sum(x * x for row in values for x in row) - (sum(x * x for x in rows) + sum(x * x for x in cols)) / n + mean**2
    )
    return observed, mean, max(residual / (n - 1), 0.0)


def matched(src: str, docs: dict[str, Line]) -> list[dict]:
    result = []
    for kind in ("line", "page", "page_arms"):
        groups = defaultdict(list)
        for loc, row in docs.items():
            if not outside(loc):
                continue
            for i, b in enumerate(row.words[1:], 1):
                if row.breaks[i] == "/":
                    continue
                group = loc if kind == "line" else loc.split(".")[0]
                arms = tuple(p for p, xs in readings(b)) if kind == "page_arms" else ()
                groups[group, sources.alphabet.units(b)[0], arms].append((row.words[i - 1], b))

        tallies = defaultdict(Counter)
        for group in groups.values():
            cells = [[pair(a, b) for _, b in group] for a, _ in group]
            for k, what in enumerate(("exact", "joint", "ordinary", "difference")):
                data = [[v[k] for v in row] for row in cells]
                obs, mean, var = moments(data)
                tallies[what].update(
                    n=len(group), variable=len(group) if var > 1e-8 else 0, observed=obs, expected=mean, variance=var
                )
        for what, v in tallies.items():
            result.append(
                {
                    "src": src,
                    "match": kind,
                    "measure": what,
                    "pairs": v["n"],
                    "variable": v["variable"],
                    "observed": v["observed"],
                    "expected": round(v["expected"], 4),
                    "sd": round(math.sqrt(v["variance"]), 4),
                }
            )
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    full, orders, pairs = [], [], []
    for s in ("zl", "it"):
        docs = paragraphs(s)
        rows, counts = whole_lines(s, docs)
        full.extend(rows)
        orders.extend(counts)
        print(s, [r for r in rows if r["loc"] == "f54v.4"])
        pairs.extend(matched(s, docs))
    save(args.out / "eligible.tsv", full)
    save(args.out / "orders.tsv", orders)
    save(args.out / "matched.tsv", pairs)


if __name__ == "__main__":
    main()
