"""
Does an admissible omitted space predict a real neighbour or a second split?

Keep the side of the folio and the final character of the left half.
Reassign right halves within groups, optionally including their first unit.
Use the exact assignment moments from the sequence controls. Check the
second transcription at identical concatenated line spellings.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_join/compare_cuts.py
"""

from __future__ import annotations

import math
import argparse

from joined import HERE
from joined import Hand
from joined import pair
from joined import consume
from joined import segment
from joined import readings

from box import sources
from pathlib import Path
from join_score import Line
from join_score import save
from join_score import outside
from collections import Counter
from functools import lru_cache
from order_check import moments
from itertools import accumulate
from join_score import paragraphs
from collections import defaultdict

HANDS = tuple(Hand(p, 0, 0) for p in range(1, 5))
SIGNS = ("l", "y", "r", "s")


def cuts(w: str) -> list[int]:
    """All literal EVA boundaries except inside ch and sh."""
    return [i for i in range(1, len(w)) if w[i - 1 : i + 1] not in ("ch", "sh")]


@lru_cache(maxsize=60000)
def link(left: str, right: str) -> tuple[int, ...]:
    separate = bool(readings(left) and readings(right))
    valid = [h for h in HANDS if pair(h, left, right)]
    free = [h for h in valid if segment(h, left + right) is None]
    return int(separate), int(bool(valid)), int(bool(free)), int(bool(free) and not readings(left + right))


def assignment(src: str, docs: dict[str, Line]) -> list[dict]:
    result = []
    for level in ("page", "page_initial"):
        groups = defaultdict(list)
        for loc, line in docs.items():
            if not outside(loc):
                continue
            for w in line.words:
                for i in cuts(w):
                    if w[i - 1] in SIGNS:
                        first = sources.alphabet.units(w[i:])[0] if level == "page_initial" else ()
                        groups[loc.split(".")[0], w[i - 1], first].append((w[:i], w[i:]))

        totals = defaultdict(Counter)
        for (_, sign, _), items in groups.items():
            cells = [[link(a, b) for _, b in items] for a, _ in items]
            for k, what in enumerate(("independent", "linked", "needs_gap", "no_whole_arm")):
                data = [[v[k] for v in row] for row in cells]
                obs, mean, var = moments(data)
                totals[sign, what].update(
                    n=len(items), variable=len(items) if var > 1e-8 else 0, observed=obs, expected=mean, variance=var
                )

        for (sign, what), v in sorted(totals.items()):
            result.append(
                {
                    "src": src,
                    "match": level,
                    "sign": sign,
                    "measure": what,
                    "cuts": v["n"],
                    "variable": v["variable"],
                    "observed": v["observed"],
                    "expected": round(v["expected"], 4),
                    "sd": round(math.sqrt(v["variance"]), 4),
                }
            )
    return result


def compare(src: str, docs: dict[str, Line], alt: dict[str, Line]) -> tuple[list[dict], list[dict]]:
    counts = defaultdict(Counter)
    examples = []
    for loc, line in docs.items():
        other = alt.get(loc)
        if not outside(loc) or other is None or "/" in line.breaks or "/" in other.breaks:
            continue
        if "".join(line.words) != "".join(other.words):
            continue

        edges = {0, *accumulate(map(len, other.words))}
        end = 0
        for index, w in enumerate(line.words, 1):
            start = end
            end += len(w)
            sites = cuts(w)
            if start not in edges or end not in edges or not sites:
                continue

            for rule in ("any", *SIGNS):
                available = [i for i in sites if rule == "any" or w[i - 1] == rule]
                if not available:
                    continue

                actual = {i for i in available if start + i in edges}
                choices = {len(c.parts[0]) for h in HANDS if (c := consume(h, w, rule)) and len(c.parts) == 2}
                assert choices <= set(available)
                common = actual & choices
                for subset in ("all", "has_whole" if readings(w) else "no_whole"):
                    counts[rule, subset].update(
                        tokens=1,
                        positions=len(available),
                        predicted=len(choices),
                        observed=len(actual),
                        both=len(common),
                        other_sites=len(available) - len(choices),
                        other_hits=len(actual) - len(common),
                        random_in_token=len(actual) * len(choices) / len(available),
                    )

                if common:
                    examples.append(
                        {
                            "src": src,
                            "loc": loc,
                            "word_index": index,
                            "word": w,
                            "rule": rule,
                            "positions": " ".join(map(str, sorted(common))),
                            "whole": int(bool(readings(w))),
                        }
                    )
    data = [
        dict(src=src, rule=rule, subset=kind, **dict(v, random_in_token=round(v["random_in_token"], 4)))
        for (rule, kind), v in sorted(counts.items())
    ]
    return data, examples


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data = {s: paragraphs(s) for s in ("zl", "it")}
    tests, agreements, hits = [], [], []
    for s, t in (("zl", "it"), ("it", "zl")):
        tests.extend(assignment(s, data[s]))
        report, examples = compare(s, data[s], data[t])
        agreements.extend(report)
        hits.extend(examples)
        print(s, [r for r in report if r["subset"] == "all" and r["rule"] in ("l", "any")])
    save(args.out / "matched.tsv", tests)
    save(args.out / "second.tsv", agreements)
    save(args.out / "shared_cuts.tsv", hits)


if __name__ == "__main__":
    main()
