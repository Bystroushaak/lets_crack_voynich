"""
How many unique I594 pairs demand conflicting left readings?

Keep the same left word, starting arm and initial phase zero. Even the
best lookup must miss the less common input strings. Include the first
sign or entire next word as side information. Compare shuffled word
orders. These are lower bounds on losses, not a fitted language rule.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_q_copy/neighbours.py
"""

from __future__ import annotations

import argparse

from copy_score import HERE
from copy_score import Line
from copy_score import save
from copy_score import outside
from copy_score import paragraphs
from copy_score import shuffle_line

from box import sources
from pathlib import Path
from q_copy import Slots
from q_copy import Words
from motion import Reading
from q_copy import options
from typing import NamedTuple
from collections import Counter
from functools import lru_cache
from q_copy import unrestricted
from motion import read as traces
from collections import defaultdict


class Case(NamedTuple):
    loc: str
    i: int
    left: str
    right: str
    arm: int
    xs: Slots
    firm: bool
    strict: bool
    alternatives: int


@lru_cache(maxsize=60000)
def active(words: Words) -> tuple[Reading, ...]:
    return tuple(p for p in traces(words) if "C" not in p.gaps)


def sites(docs: dict[str, Line], alt: dict[str, Line], seed: int | None) -> list[Case]:
    rows = []
    for loc, line in docs.items():
        if not outside(loc):
            continue

        if seed is not None:
            line = shuffle_line(line, loc, seed)

        other = alt.get(loc)
        for i in range(len(line.words) - 1):
            pair = line.words[i : i + 2]
            left, right = pair
            rs = active(pair)
            if len(rs) != 1:
                continue

            r = rs[0]
            firm = bool(
                seed is None
                and other
                and pair == other.words[i : i + 2]
                and line.breaks[i + 1] == other.breaks[i + 1] == " "
            )
            after = i + 2
            strict = bool(
                firm
                and (
                    after == len(line.words) == len(other.words)
                    or (
                        after < len(line.words)
                        and after < len(other.words)
                        and line.breaks[after] == other.breaks[after] == " "
                    )
                )
            )
            a = sum(p == r.start for p, x in options(left, "I586", right[0]))
            rows.append(Case(loc, i + 1, left, right, r.start, r.groups[0], firm, strict, a))

    return rows


def first(word: str) -> str:
    return sources.alphabet.units(word)[0][0][0]


def report(rows: list[Case]) -> tuple[list[dict], list[dict]]:
    summary, examples = [], []
    for name, key in (
        ("left", lambda c: ""),
        ("first_sign", lambda c: first(c.right)),
        ("right", lambda c: c.right),
    ):
        buckets = defaultdict(Counter)
        for c in rows:
            buckets[c.left, c.arm, key(c)][c.xs] += 1

        clashes = {k: v for k, v in buckets.items() if len(v) > 1}
        losses = sum(sum(v.values()) - max(v.values()) for v in clashes.values())
        summary.append(
            {
                "key": name,
                "unique_pairs": len(rows),
                "several_left": sum(c.alternatives > 1 for c in rows),
                "conflicts": len(clashes),
                "sites": sum(sum(v.values()) for v in clashes.values()),
                "minimum_loss": losses,
            }
        )
        if name == "left":
            for c in rows:
                if (c.left, c.arm, "") in clashes:
                    examples.append(
                        {
                            "loc": c.loc,
                            "pos": c.i,
                            "firm": int(c.firm),
                            "strict": int(c.strict),
                            "word": c.left,
                            "arm": c.arm,
                            "slots": " ".join(map(str, c.xs)),
                            "right": c.right,
                            "first_sign": first(c.right),
                        }
                    )
        if name == "right":
            assert not clashes

    return summary, examples


def observed_pair() -> list[str]:
    w = "qokcheody"
    a = (1, 6, 13, 1, 8, 16)
    b = (1, 15, 2, 5)
    assert {(p, xs) for p in range(1, 5) for xs in unrestricted(w, p)} == {(3, a), (3, b)}
    lines = []
    results = {}
    for right in ("cho", "chor", "cheodal", "choke", "cheodar"):
        assert "q" not in right
        by_phase = {}
        for v in range(17):
            paths = tuple(traces((w, right), v))
            labels = {p.groups[0] for p in paths if p.gaps == "A"}
            assert all(p.start == 3 for p in paths)
            if right in ("cho", "chor", "cheodal"):
                assert all(p.gaps == "A" for p in paths)

            by_phase[v] = labels

        results[right] = by_phase
        valid_a = [v for v, x in by_phase.items() if a in x]
        valid_b = [v for v, x in by_phase.items() if b in x]
        lines.append(f"{w} {right}, first split at {valid_a}, second at {valid_b}.")

    for right in ("cho", "chor"):
        assert results[right][0] == {a} and results["cheodal"][0] == {b}
        shared = [v for v in range(17) if results[right][v] and results["cheodal"][v]]
        assert all(results[right][v].isdisjoint(results["cheodal"][v]) for v in shared)
        lines.append(f"Common phases for {right} and cheodal = {shared}. No common input on the left.")

    assert results["choke"][0] == results["cheodar"][0] == {a, b}
    return lines


def context(docs: dict[str, Line]) -> list[str]:
    lines = []
    for name, n in (("f51v.7", 5), ("f51v.7", 6), ("f51v.7", 7), ("f89r2.6", 3)):
        words = docs[name].words[:n]
        paths = [(v, p.start, p.gaps) for v in range(17) for p in traces(words, v)]
        lines.append(f"{name} first {n} words, phase, arm, actions = {paths}")

    assert docs["f51v.7"].breaks[6] == "/"
    assert not options("dair", "I586")
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--draws", type=int, default=9)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data = {s: paragraphs(s) for s in ("zl", "it")}
    counts, table = [], []
    for s, t in (("zl", "it"), ("it", "zl")):
        for seed in (None, *range(1, args.draws + 1)):
            rows = sites(data[s], data[t], seed)
            groups = {"all": rows}
            if seed is None:
                groups.update(
                    firm=[c for c in rows if c.firm],
                    strict=[c for c in rows if c.strict],
                    initial=[c for c in rows if c.i == 1],
                    initial_firm=[c for c in rows if c.i == 1 and c.firm],
                )

            for scope, selected in groups.items():
                scores, examples = report(selected)
                counts.extend(dict(src=s, order="recorded" if seed is None else seed, scope=scope, **r) for r in scores)
                if seed is None and scope == "all":
                    table.extend(dict(src=s, **r) for r in examples)

    notes = observed_pair() + context(data["zl"])
    save(args.out / "neighbours.tsv", counts)
    save(args.out / "conflicts.tsv", table)
    (args.out / "context.txt").write_text("\n".join(notes) + "\n")
    print(*notes[:7], sep="\n")


if __name__ == "__main__":
    main()
