"""
Compare I601 with the I600 three-contact spelling and I599 guarded motion.

Count all active excerpts from two visible words onward, retaining
the four possible first arms. Include both transcriptions, the old
fitting contrasts and within-line order controls. See plan.md.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_first_read/sequence_score.py
"""

from __future__ import annotations

import argparse

from first_read import HERE
from first_read import take
from first_read import RULES
from first_read import Route
from first_read import Words
from first_read import after
from first_read import write
from first_read import Groups
from first_read import decode
from first_read import ordinary
from first_read import proposal
from first_read import readings

from joint import Line
from joint import save
from joint import solve
from narrow import CASES
from pathlib import Path
from joint import outside
from joint import paragraphs
from joint import shuffle_line
from collections import Counter
from collections import defaultdict

Trace = tuple[int, Groups]
Routes = dict[tuple[int, int], list[Trace]]


def check(r: Route, v: int, rule: str) -> None:
    assert decode(r.words, r.starts[0], v, rule) == r
    if rule != "optional":
        assert write(r.inputs, r.starts[0], v, rule) == r
        return

    h = after(r.starts[0], r.inputs[0], v)
    stay = set()
    for i, (p, xs) in enumerate(zip(r.starts[1:], r.inputs[1:], strict=True), 1):
        assert p in (ordinary(h), proposal(h, xs))
        if p == ordinary(h):
            stay.add(i)
        h = after(p, xs, h.phase)

    assert h == r.end
    assert write(r.inputs, r.starts[0], v, rule, frozenset(stay)) == r


def extend(words: Words, rule: str, verify: bool) -> Routes:
    """One running hand per possible starting arm. No branch or later correction."""
    reached = defaultdict(list)
    for i, w in enumerate(words[:-1]):
        for p, xs in readings(w):
            h = after(p, xs, 0)
            starts = (p,)
            inputs = (xs,)
            for j in range(i + 1, len(words)):
                step = take(h, words[j], rule)
                if step is None:
                    break

                a, ys = step
                starts += (a,)
                inputs += (ys,)
                h = after(a, ys, h.phase)
                reached[i, j + 1].append((p, inputs))
                if verify:
                    check(Route(words[i : j + 1], inputs, starts, h), 0, rule)

    return reached


def baseline(words: Words) -> Routes:
    result = {}
    for i in range(len(words) - 1):
        for j in range(i + 2, len(words) + 1):
            paths = solve(words[i:j], "three", True)
            if not paths:
                break

            result[i, j] = [(r.start, r.groups) for r in paths]
    return result


def compare(rs: list[Trace], old: list[Trace]) -> dict:
    return {
        "admitted": int(bool(rs)),
        "unique": int(len(rs) == 1),
        "clashes": int(len({p for p, xs in rs}) < len(rs)),
        "gain": int(not old and bool(rs)),
        "loss": int(bool(old) and not rs),
        "unique_gain": int(len(old) != 1 and len(rs) == 1),
        "unique_loss": int(len(old) == 1 and len(rs) != 1),
        "changed": int(len(old) == len(rs) == 1 and rs != old),
    }


def labels(i: int, j: int, size: int) -> list[str]:
    parts = ["all", "pairs" if j - i == 2 else "longer"]
    if i == 0:
        parts.append("prefixes")
        if j == size:
            parts.append("lines")
    return parts


def counts(src: str, docs: dict[str, Line], seed: int | None) -> tuple[list[dict], list[dict]]:
    stats = defaultdict(Counter)
    tested = Counter()
    complete = []
    for loc, line in docs.items():
        if not outside(loc):
            continue

        words = line.words if seed is None else shuffle_line(line, loc, seed).words
        n = len(words)
        if n < 2:
            continue

        tested.update(all=n * (n - 1) // 2, lines=1, prefixes=n - 1, pairs=n - 1, longer=(n - 1) * (n - 2) // 2)
        old = baseline(words)
        paths = {rule: extend(words, rule, seed is None) for rule in RULES}
        paths["joint"] = old
        for rule, seen in paths.items():
            for i, j in old.keys() | seen.keys():
                now = seen.get((i, j), [])
                before = old.get((i, j), [])
                values = compare(now, before)
                if rule != "joint":
                    assert not values["clashes"]

                for part in labels(i, j, n):
                    stats[rule, part].update(values)

        if seed is None:
            row = {rule: len(seen.get((0, n), [])) for rule, seen in paths.items()}
            if any(row.values()):
                complete.append(dict(src=src, loc=loc, words=" ".join(words), **row))

    totals = [
        dict(src=src, order="recorded" if seed is None else seed, rule=rule, subset=part, tested=tested[part], **c)
        for (rule, part), c in sorted(stats.items())
    ]
    return totals, complete


def cases(docs: dict[str, Line]) -> list[dict]:
    selected = [(loc, name, text, 0) for loc, good, bad in CASES for name, text in (("original", good), ("moved", bad))]
    for loc, i, j in (("f54v.4", 1, 8), ("f108r.7", 3, 9), ("f108r.8", 7, 9), ("f51v.7", 3, 4), ("f89r2.6", 1, 2)):
        selected.append((loc, f"{i}-{j}", " ".join(docs[loc].words[i - 1 : j]), 0))

    joined = docs["f107r.19"].words[-8:]
    selected.append(("f107r.19", "join_first", " ".join((joined[0] + joined[1],) + joined[2:]), 7))
    output = []
    for loc, label, text, v in selected:
        words = tuple(text.split())
        for rule in RULES:
            rs = [r for p in range(1, 5) if (r := decode(words, p, v, rule))]
            for r in rs:
                check(r, v, rule)
            output.append(
                {
                    "loc": loc,
                    "variant": label,
                    "text": text,
                    "phase": v,
                    "rule": rule,
                    "n": len(rs),
                    "arms": " ".join(map(str, rs[0].starts)) if len(rs) == 1 else "",
                    "inputs": rs[0].show() if len(rs) == 1 else "",
                    "final": rs[0].end.phase if len(rs) == 1 else "",
                }
            )
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--draws", type=int, default=9)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data, full = [], []
    for src in ("zl", "it"):
        docs = paragraphs(src)
        if src == "zl":
            save(args.out / "examples.tsv", cases(docs))

        for seed in (None, *range(1, args.draws + 1)):
            rows, lines = counts(src, docs, seed)
            data.extend(rows)
            full.extend(lines)
            print(
                src, seed, [(r["rule"], r["admitted"], r["unique"]) for r in rows if r["subset"] == "all"], flush=True
            )

    save(args.out / "spans.tsv", data)
    save(args.out / "lines.tsv", full)


if __name__ == "__main__":
    main()
