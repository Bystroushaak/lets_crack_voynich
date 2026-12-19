"""
Check the cost of one-contact words and matched order in I602.

The alternative rejects splits containing a one-contact word before
testing uniqueness. Plain words are unaffected. See stress_plan.md.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_join/stress.py
"""

from __future__ import annotations

import math
import argparse

from joined import HERE
from joined import Hand
from joined import Chunk
from joined import Words
from joined import write
from joined import choices
from joined import readings

from box import sources
from pathlib import Path
from join_score import Line
from join_score import save
from itertools import islice
from join_score import outside
from collections import Counter
from functools import lru_cache
from join_score import paragraphs
from verify_first import plaintext
from box.control.streams import rng
from collections import defaultdict


@lru_cache(maxsize=72000)
def step(h: Hand, w: str, strict: bool) -> Chunk | None:
    opts = choices(h, w)
    if strict:
        opts = tuple(c for c in opts if len(c.parts) == 1 or min(map(len, c.inputs)) >= 2)
    return opts[0] if len(opts) == 1 else None


@lru_cache(maxsize=15000)
def available(w: str) -> bool:
    return bool(readings(w) or any(readings(w[:i]) and readings(w[i:]) for i in range(1, len(w))))


def result(ws: Words, strict: bool) -> int:
    n = 0
    for p in range(1, 5):
        h = Hand(p, 0, 0)
        for w in ws:
            c = step(h, w, strict)
            if c is None:
                break
            h = c.end
        else:
            n += 1
    return n


def inspect(src: str, loc: str, ws: Words, strict: bool) -> list[dict]:
    rows = []
    for p in range(1, 5):
        h = Hand(p, 0, 0)
        path = []
        for w in ws:
            c = step(h, w, strict)
            if c is None:
                break
            path.append(c)
            h = c.end

        if len(path) != len(ws):
            continue

        words = sum((c.parts for c in path), ())
        xs = sum((c.inputs for c in path), ())
        check = write(xs, p)
        assert check.words == words and check.end == h
        joined = [c for c in path if len(c.parts) == 2]
        short = sum(len(t) == 1 for c in joined for t in c.inputs)
        rows.append(
            {
                "src": src,
                "loc": loc,
                "rule": "min2" if strict else "any",
                "n": len(ws),
                "words": " ".join(ws),
                "start": p,
                "inputs": check.show(),
                "input_words": len(xs),
                "singletons": sum(len(t) == 1 for t in xs),
                "joins": len(joined),
                "short_halves": short,
                "parts": " ".join(words),
            }
        )
    return rows


def groups(line: Line, fixed: bool) -> list[tuple[int, ...]]:
    seen = defaultdict(list)
    part = 0
    for i, w in enumerate(line.words):
        part += line.breaks[i] == "/"
        key = sources.alphabet.units(w)[0] if fixed else ()
        seen[part, key].append(i)
    return [tuple(index) for index in seen.values()]


def shuffle(ws: Words, buckets: list[tuple[int, ...]], loc: str, seed: int, mode: str) -> Words:
    draw = rng(602, mode, seed, loc)
    output = list(ws)
    for indices in buckets:
        if len(indices) < 2:
            continue
        moved = [ws[i] for i in indices]
        draw.shuffle(moved)
        for i, w in zip(indices, moved, strict=True):
            output[i] = w

    return tuple(output)


def orders(line: Line, fixed: bool, strict: bool) -> tuple[int, int, int]:
    n = len(line.words)
    masks = [0] * n
    total = 1
    for bucket in groups(line, fixed):
        mask = sum(1 << i for i in bucket)
        total *= math.factorial(len(bucket))
        for i in bucket:
            masks[i] = mask

    @lru_cache(None)
    def visit(left: int, hands: tuple[Hand, ...]) -> tuple[int, int]:
        if not left:
            return 1, int(len(hands) == 1)

        available = masks[n - left.bit_count()] & left
        ok = unique = 0
        while available:
            bit = available & -available
            available -= bit
            w = line.words[bit.bit_length() - 1]
            new = tuple(sorted(c.end for h in hands if (c := step(h, w, strict))))
            if not new:
                continue
            a, b = visit(left ^ bit, new)
            ok += a
            unique += b

        return ok, unique

    possible, unique = visit((1 << n) - 1, tuple(Hand(p, 0, 0) for p in range(1, 5)))
    visit.cache_clear()
    return total, possible, unique


def evaluate(src: str, docs: dict[str, Line], draws: int) -> tuple[list[dict], list[dict], list[dict]]:
    counts = defaultdict(Counter)
    samples, examples = [], []
    for loc, line in docs.items():
        ws = line.words
        if not outside(loc) or len(ws) < 2 or not all(map(available, ws)):
            continue

        for strict in (False, True):
            rows = inspect(src, loc, ws, strict)
            assert result(ws, strict) == len(rows)
            samples.extend(dict(routes=len(rows), **r) for r in rows)

        for mode, fixed in (("shuffle", False), ("initials", True)):
            buckets = groups(line, fixed)
            if loc in ("f42r.20", "f54v.4"):
                for strict in (False, True):
                    n, ok, unique = orders(line, fixed, strict)
                    examples.append(
                        {
                            "src": src,
                            "loc": loc,
                            "mode": mode,
                            "rule": "min2" if strict else "any",
                            "orders": n,
                            "admitted": ok,
                            "unique": unique,
                        }
                    )

            for seed in range(draws + 1):
                order = shuffle(ws, buckets, loc, seed, mode) if seed else ws
                for strict in (False, True):
                    routes = result(order, strict)
                    c = counts[mode, seed, strict]
                    c["possible"] += 1
                    if routes:
                        c["admitted"] += 1
                        c["unique"] += routes == 1
                        c["long"] += len(order) >= 4
                        c["long_unique"] += len(order) >= 4 and routes == 1
    report = [
        dict(src=src, mode=m, seed=k, rule="min2" if strict else "any", **v)
        for (m, k, strict), v in sorted(counts.items())
    ]
    return report, samples, examples


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--draws", type=int, default=199)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    stats, lines, examples = [], [], []
    for src in ("zl", "it"):
        data, hits, orders = evaluate(src, paragraphs(src), args.draws)
        stats.extend(data)
        lines.extend(hits)
        examples.extend(orders)
        print(src, [r for r in data if r["mode"] == "shuffle" and not r["seed"]], flush=True)

    save(args.out / "stress.tsv", stats)
    save(args.out / "stress_lines.tsv", lines)
    save(args.out / "stress_examples.tsv", examples)
    n = sum(len(t) == 1 for t in islice(plaintext(), 5000))
    (args.out / "plant_length.txt").write_text(f"Singletons in the first 5000 input words of the Latin control = {n}\n")


if __name__ == "__main__":
    main()
