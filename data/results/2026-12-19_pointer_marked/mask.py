"""
Does sh coincide with a departure from the I601 ordinary row?

Mask the current first sign before selecting sites. Match the rest
of the word on the same page side. Calculate the exact upper and
lower permutation tails for the number of marked moves. See plan.md.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-19_pointer_marked/mask.py
"""

from __future__ import annotations

import math
import argparse

from marked import get
from marked import HERE
from marked import after
from marked import usual
from marked import permit
from marked import literal
from marked import readings

from pathlib import Path
from collections import Counter
from functools import lru_cache
from sequence_score import Line
from sequence_score import save
from sequence_score import outside
from collections import defaultdict
from sequence_score import paragraphs


@lru_cache(maxsize=48000)
def predict(left: str, rest: str, free: bool) -> tuple[str, str]:
    """No argument identifies the observed right-hand sign."""
    results = set()
    for p, xs in readings(left):
        for v in (range(17) if free else (0,)):
            h = after(p, xs, v)
            ch = literal(h, "ch" + rest)
            sh = literal(h, "sh" + rest)
            assert bool(sh) == bool(ch and ch[0] == usual(h) == 4)
            if not ch:
                continue

            a = ch[0]
            b = usual(h)
            if not permit(b, a, "optional"):
                return "occupied", ""

            assert get(h, "sh" + rest, "optional") == get(h, "ch" + rest, "optional") == ch
            assert bool(get(h, "sh" + rest, "move")) == bool(get(h, "ch" + rest, "stay")) == (a != b)
            assert bool(get(h, "ch" + rest, "move")) == bool(get(h, "sh" + rest, "stay")) == (a == b)
            results.add((b, a))

    if not results:
        return "absent", ""
    decisions = {int(b != a) for b, a in results}
    links = " ".join(f"{b}>{a}" for b, a in sorted(results))
    if len(decisions) > 1:
        return "mixed", links
    return ("move" if 1 in decisions else "stay"), links


def sites(src: str, docs: dict[str, Line], other: dict[str, Line], free: bool) -> tuple[list[dict], dict]:
    counts = Counter()
    rows = []
    for loc, line in docs.items():
        if not outside(loc):
            continue

        alt = other.get(loc)
        for i, w in enumerate(line.words[1:], 1):
            if line.breaks[i] == "/" or not w.startswith(("ch", "sh")):
                continue

            left = line.words[i - 1]
            decision, links = predict(left, w[2:], free)
            counts[decision] += 1
            if decision not in ("move", "stay"):
                continue

            firm = bool(
                alt and alt.words[i - 1 : i + 1] == line.words[i - 1 : i + 1] and line.breaks[i] == alt.breaks[i] == " "
            )
            rows.append(
                {
                    "src": src,
                    "phase": "free" if free else "zero",
                    "loc": loc,
                    "index": i + 1,
                    "firm": int(firm),
                    "left": left,
                    "form": w,
                    "move": int(decision == "move"),
                    "mark": int(w.startswith("sh")),
                    "rows": links,
                }
            )

    return rows, {"src": src, "phase": "free" if free else "zero", "all": sum(counts.values()), **counts}


def convolve(dist: list[float], chances: list[float]) -> list[float]:
    result = [0.0] * (len(dist) + len(chances) - 1)
    for i, x in enumerate(dist):
        for j, y in enumerate(chances):
            result[i + j] += x * y
    return result


def compare(rows: list[dict], match: str) -> dict:
    groups = defaultdict(list)
    for r in rows:
        rest = r["form"][2:]
        side = r["loc"].split(".")[0] if "page" in match else ""
        key = (side, rest, r["index"] == 2 if match == "page_first" else False)
        groups[key].append(r)

    steps = marked = observed = offset = variable = variable_n = 0
    dist = [1.0]
    for cell in groups.values():
        n = len(cell)
        m = sum(r["move"] for r in cell)
        h = sum(r["mark"] for r in cell)
        k = sum(r["move"] * r["mark"] for r in cell)
        steps += m
        marked += h
        observed += k
        lo = max(0, m + h - n)
        hi = min(m, h)
        assert lo <= k <= hi
        offset += lo
        if lo == hi:
            continue

        variable += 1
        variable_n += n
        denom = math.comb(n, h)
        law = [math.comb(m, z) * math.comb(n - m, h - z) / denom for z in range(lo, hi + 1)]
        dist = convolve(dist, law)

    assert abs(sum(dist) - 1.0) < 1e-8
    mean = offset + sum(i * p for i, p in enumerate(dist))
    return {
        "n": len(rows),
        "moves": steps,
        "stays": len(rows) - steps,
        "sh_moves": observed,
        "sh_stays": marked - observed,
        "move_correct": len(rows) - steps - marked + 2 * observed,
        "always_ch": len(rows) - marked,
        "cells": len(groups),
        "variable_cells": variable,
        "variable_n": variable_n,
        "mean": round(mean, 5),
        "min": offset,
        "max": offset + len(dist) - 1,
        "p_high": float(f"{sum(dist[observed-offset:]):.9g}"),
        "p_low": float(f"{sum(dist[:observed-offset+1]):.9g}"),
        "best_possible_tail": float(f"{dist[-1]:.9g}"),
    }


def conflicts(rows: list[dict]) -> list[dict]:
    evidence = defaultdict(dict)
    for r in rows:
        if not r["firm"]:
            continue

        key = r["left"], r["form"][2:], r["move"]
        evidence[key].setdefault(r["mark"], f"{r['loc']}.{r['index']}")

    return [
        {"left": a, "ch": "ch" + b, "sh": "sh" + b, "move": move, "ch_site": v[0], "sh_site": v[1]}
        for (a, b, move), v in sorted(evidence.items())
        if len(v) == 2
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data, details, logs, examples = [], [], [], []
    zl, it = paragraphs("zl"), paragraphs("it")
    for s, docs, alt in (("zl", zl, it), ("it", it, zl)):
        for free in (False, True):
            rows, summary = sites(s, docs, alt, free)
            logs.append(summary)
            details.extend(rows)
            phase = summary["phase"]
            examples.extend({"src": s, "phase": phase, **e} for e in conflicts(rows))
            for key, subset in (
                ("all", rows),
                ("firm", [r for r in rows if r["firm"]]),
                ("first", [r for r in rows if r["index"] == 2]),
            ):
                for match in ("rest", "page", "page_first"):
                    record = {"src": s, "phase": phase, "scope": key, "match": match, **compare(subset, match)}
                    data.append(record)
                    if key == "all" and match == "page":
                        print(record, flush=True)

    save(args.out / "masked.tsv", data)
    save(args.out / "selection.tsv", logs)
    save(args.out / "sites.tsv", details)
    save(args.out / "conflicts.tsv", examples)


if __name__ == "__main__":
    main()
