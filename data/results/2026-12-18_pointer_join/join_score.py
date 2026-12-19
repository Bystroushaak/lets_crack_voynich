"""
Can a locally recognizable omitted space extend the complete lines?

Use all outside excerpts at zero initial phase with free initial arm.
Count additional readings, newly ambiguous excerpts and singleton
costs. Verify every recorded route with the forward writer.
See plan.md for predictions and controls.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_join/join_score.py
"""

from __future__ import annotations

import argparse

from joined import HERE
from joined import Hand
from joined import Chunk
from joined import Route
from joined import Words
from joined import write
from joined import choices
from joined import permits
from joined import POLICIES
from joined import read_joined

from pathlib import Path
from collections import Counter
from functools import lru_cache
from sequence_score import Line
from sequence_score import save
from sequence_score import CASES
from sequence_score import outside
from collections import defaultdict
from sequence_score import paragraphs
from sequence_score import shuffle_line

ALL = frozenset(POLICIES)


@lru_cache(maxsize=60000)
def branch(h: Hand, w: str) -> tuple[tuple[Chunk, frozenset[str]], ...]:
    alternatives = choices(h, w)
    if not alternatives:
        return ()
    if len(alternatives[0].parts) == 1:
        return ((alternatives[0], ALL),)

    accepted = defaultdict(set)
    for rule in POLICIES:
        valid = [c for c in alternatives if permits(c, rule)]
        if len(valid) == 1:
            accepted[valid[0]].add(rule)
    return tuple((c, frozenset(rules)) for c, rules in accepted.items())


def paths(words: Words, verify: bool) -> dict:
    reached = defaultdict(lambda: defaultdict(list))
    for i in range(len(words)):
        for p in range(1, 5):
            work = [(i, Hand(p, 0, 0), ALL, (), (), ())]
            while work:
                j, h, active, parts, xs, arms = work.pop()
                for c, policies in branch(h, words[j]):
                    applicable = active & policies
                    if not applicable:
                        continue

                    r = Route(parts + c.parts, xs + c.inputs, arms + c.starts, c.end)
                    if verify:
                        assert write(r.inputs, p) == r

                    for rule in applicable:
                        reached[i, j + 1][rule].append(r)

                    if j + 1 < len(words):
                        work.append((j + 1, c.end, applicable, r.words, r.inputs, r.starts))

    return reached


def inspect(src: str, docs: dict[str, Line], seed: int | None) -> tuple[list[dict], list[dict]]:
    rows = []
    summary = defaultdict(Counter)
    tested = Counter()
    for loc, line in docs.items():
        if not outside(loc):
            continue
        words = line.words if seed is None else shuffle_line(line, loc, seed).words
        n = len(words)
        tested["word"] += n
        if n > 1:
            tested.update(all=n * (n - 1) // 2, lines=1)

        spans = paths(words, seed is None)
        for (i, j), hits in spans.items():
            size = j - i
            if seed is not None and size == 1:
                continue

            subsets = ("word",) if size == 1 else ("all", "lines") if size == n else ("all",)
            old = hits["plain"]
            for rule in POLICIES:
                rs = hits[rule]
                if not rs:
                    assert not old
                    continue

                assert len(rs) == len({r.starts[0] for r in rs})
                assert all(q in rs for q in old)
                data = {
                    "admitted": 1,
                    "unique": int(len(rs) == 1),
                    "gain": int(not old),
                    "new_unique": int(not old and len(rs) == 1),
                    "lost_unique": int(len(old) == 1 and len(rs) > 1),
                }
                if size == 1 and not old:
                    data.update(
                        requires_singleton=int(all(any(len(g) == 1 for g in r.inputs) for r in rs)),
                        starts=len(rs),
                        can_avoid_singleton=int(any(all(len(g) > 1 for g in r.inputs) for r in rs)),
                    )
                for subset in subsets:
                    summary[subset, rule].update(data)

                if seed is None and size == n and n > 1:
                    for r in rs:
                        assert read_joined(words, r.starts[0], 0, rule) == r
                        rows.append(
                            {
                                "src": src,
                                "loc": loc,
                                "rule": rule,
                                "n": n,
                                "words": " ".join(words),
                                "prior": len(old),
                                "count": len(rs),
                                "start": r.starts[0],
                                "separate": " ".join(r.words),
                                "splits": len(r.words) - n,
                                "singletons": sum(len(xs) == 1 for xs in r.inputs),
                                "inputs": r.show(),
                                "phase": r.end.phase,
                            }
                        )

    totals = [
        dict(
            src=src,
            order="recorded" if seed is None else seed,
            subset=kind,
            rule=rule,
            tested=tested[kind],
            **summary[kind, rule],
        )
        for kind in (("word", "all", "lines") if seed is None else ("all", "lines"))
        for rule in POLICIES
    ]
    return totals, rows


def examples() -> list[dict]:
    out = []
    for loc, good, bad in CASES:
        for label, text in (("original", good), ("moved", bad)):
            words = tuple(text.split())
            for rule in POLICIES:
                rs = [r for p in range(1, 5) if (r := read_joined(words, p, 0, rule))]
                for r in rs:
                    assert write(r.inputs, r.starts[0]) == r
                out.append(
                    {
                        "loc": loc,
                        "variant": label,
                        "rule": rule,
                        "n": len(rs),
                        "text": text,
                        "separate": "|".join(" ".join(r.words) for r in rs),
                    }
                )
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--draws", type=int, default=9)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    save(args.out / "examples.tsv", examples())
    report, lines = [], []
    for s in ("zl", "it"):
        docs = paragraphs(s)
        for seed in (None, *range(1, args.draws + 1)):
            data, hits = inspect(s, docs, seed)
            report.extend(data)
            lines.extend(hits)
            print(
                s, seed, [(r["rule"], r["admitted"], r["unique"]) for r in data if r["subset"] == "lines"], flush=True
            )

    save(args.out / "counts.tsv", report)
    save(args.out / "lines.tsv", lines)


if __name__ == "__main__":
    main()
