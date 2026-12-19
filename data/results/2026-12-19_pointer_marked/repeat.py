"""
Compare the visible marks of ch and sh at fixed within-line distances.

Keep initial benches at their observed locations. Condition on page
side and every following character in the same word. Compare mark
agreement on overlapping paths to all assignments with the same
counts. See repeat_plan.md for exclusions and alternative controls.
The input is a transcription. No table or inferred symbols are used.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-19_pointer_marked/repeat.py
"""

from __future__ import annotations

import re
import csv
import math
import argparse
import numpy as np

from box import sources
from pathlib import Path
from itertools import product
from typing import NamedTuple
from fractions import Fraction
from collections import Counter
from collections import defaultdict
from box.control.streams import np_rng

HERE = Path(__file__).resolve().parent
INSPECTED = {"f76v", "f77r", "f86v5", "f9r", "f46r", "f76r", "f54v"}
SKIP = {"f57v", "f66r", "fRos", "f108v"} | INSPECTED
DRAWS = 4999
Edge = tuple[int, int]
Group = tuple[str, ...]


class Line(NamedTuple):
    words: tuple[str, ...]
    breaks: tuple[str, ...]


class Bench(NamedTuple):
    loc: str
    i: int
    word: str
    before: str

    @property
    def mark(self) -> int:
        return int(self.word.startswith("sh"))

    @property
    def rest(self) -> str:
        return self.word[2:]

    def key(self, grouping: str) -> Group:
        page = self.loc.split(".")[0]
        if grouping == "page":
            return page, self.rest
        if grouping == "line":
            return self.loc, self.rest
        if grouping == "seam":
            return page, self.rest, self.before
        raise ValueError(grouping)


def paragraphs(src: str) -> dict[str, Line]:
    book = sources.pages(reading=src, kind="P")
    print(sources.banner(book))
    rows = {}
    for line in book.lines():
        side = line[0].page
        if side in SKIP or int(re.match(r"f(\d+)", side)[1]) in (40, 58, 80, 108):
            continue
        if any("?" in word.written for word in line):
            continue
        rows[line[0].locus] = Line(tuple(w.written for w in line), tuple(w.before for w in line))
    return rows


def collect(docs: dict[str, Line], other: dict[str, Line] | None) -> tuple[list[Bench], dict[int, list[Edge]]]:
    benches = []
    pairs = defaultdict(list)
    for loc, line in docs.items():
        alt = line if other is None else other.get(loc)
        if alt is None:
            continue
        seen = {}
        for i, word in enumerate(line.words):
            if not word.startswith(("ch", "sh")) or alt.words[i : i + 1] != (word,):
                continue
            before = "start" if not i else (line.words[i - 1][-1] if line.breaks[i] == " " else line.breaks[i])
            seen[i] = len(benches)
            benches.append(Bench(loc, i, word, before))
            for lag in (1, 2, 3, 4):
                j = i - lag
                if j not in seen:
                    continue
                if line.words[j : i + 1] != alt.words[j : i + 1]:
                    continue
                if line.breaks[j + 1 : i + 1] == alt.breaks[j + 1 : i + 1] == (" ",) * lag:
                    pairs[lag].append((seen[j], seen[i]))
    return benches, pairs


def components(edges: list[Edge]) -> tuple[int, ...]:
    """
    At one lag every component is an increasing path. Return vertex counts.
    """
    following = dict(edges)
    tails = set(following.values())
    assert len(edges) == len(following) == len(tails)
    assert all(a < b for a, b in edges)
    sizes = []
    for start in sorted(following.keys() - tails):
        length = 1
        while start in following:
            start = following[start]
            length += 1
        sizes.append(length)
    assert sum(sizes) - len(sizes) == len(edges)
    return tuple(sizes)


def placements(n: int, h: int, sizes: tuple[int, ...]) -> Counter[int]:
    """
    Count binary assignments by matches. Join consecutive edges on their
    common vertex. Free positions contribute the final binomial factor.
    """
    paths = Counter({(0, 0): 1})
    used = 0
    for length in sizes:
        step = Counter({(k, m, -1): z for (k, m), z in paths.items()})
        for _ in range(length):
            used += 1
            new = Counter()
            for (k, m, last), z in step.items():
                for x in (0, 1):
                    if k + x <= h <= k + x + n - used:
                        new[k + x, m + int(x == last), x] += z
            step = new
        paths = Counter()
        for (k, m, _), z in step.items():
            paths[k, m] += z
    totals = Counter()
    for (k, m), z in paths.items():
        totals[m] += z * math.comb(n - used, h - k)
    assert sum(totals.values()) == math.comb(n, h)
    return totals


def audit() -> str:
    tests = 0
    for n in range(1, 9):
        for active in product((0, 1), repeat=n - 1):
            edges = [(j, j + 1) for j, t in enumerate(active) if t]
            exact = defaultdict(Counter)
            for x in product((0, 1), repeat=n):
                exact[sum(x)][sum(x[a] == x[b] for a, b in edges)] += 1
            for h in range(n + 1):
                assert exact[h] == placements(n, h, components(edges))
                tests += 1
    planted = placements(20, 10, (2,) * 10)
    assert planted[10] == math.comb(10, 5)
    assert sum(planted.values()) == math.comb(20, 10)
    return (
        f"{tests} exact histograms checked on all subpaths through eight sites.\n"
        f"Ten deliberate equal pairs using ten marks. Tail {planted[10]}/{sum(planted.values())}.\n"
    )


def exact_count(
    groups: dict[Group, list[int]], keys: list[Group], marks: list[int], edges: list[Edge]
) -> tuple[dict, Counter[int]]:
    by_cell = defaultdict(list)
    for a, b in edges:
        assert keys[a] == keys[b]
        by_cell[keys[a]].append((a, b))
    variable = 0
    law = Counter({0: 1})
    for key, cell in by_cell.items():
        sites = groups[key]
        h = sum(marks[i] for i in sites)
        dist = placements(len(sites), h, components(cell))
        if len(dist) > 1:
            variable += len(cell)
        joint = Counter()
        for i, c in law.items():
            for j, d in dist.items():
                joint[i + j] += c * d
        law = joint
    observed = sum(marks[a] == marks[b] for a, b in edges)
    assert law[observed] > 0
    total = sum(law.values())
    upper = sum(c for i, c in law.items() if i >= observed)
    lower = sum(c for i, c in law.items() if i <= observed)
    mean = Fraction(sum(i * z for i, z in law.items()), total)
    row = {
        "n": len(edges),
        "match": observed,
        "miss": len(edges) - observed,
        "cells": len(by_cell),
        "edges_in_variable_cells": variable,
        "min": min(law),
        "max": max(law),
        "mean": round(float(mean), 6),
        "p_high": float(f"{upper/total:.9g}"),
        "p_low": float(f"{lower/total:.9g}"),
    }
    return row, law


def samples(src: str, grouping: str, marks: list[int], groups: dict[Group, list[int]]) -> np.ndarray:
    draws = np_rng(604, "repeat", src, grouping)
    data = np.broadcast_to(np.array(marks, dtype=np.int8), (DRAWS, len(marks))).copy()
    for sites in groups.values():
        if len(sites) > 1 and 0 < sum(marks[j] for j in sites) < len(sites):
            shuffled = draws.permuted(data[:, sites], axis=1)
            assert np.all(shuffled.sum(axis=1) == sum(marks[j] for j in sites))
            data[:, sites] = shuffled
    return data


def simulate(
    groups: dict[Group, list[int]], keys: list[Group], marks: list[int], edges: list[Edge], matrix: np.ndarray
) -> dict:
    parameters = {key: (len(ids), sum(marks[j] for j in ids)) for key, ids in groups.items()}
    chances = []
    for a, b in edges:
        n, h = parameters[keys[a]]
        m, k = parameters[keys[b]]
        if keys[a] != keys[b]:
            chances.append(Fraction(h * k + (n - h) * (m - k), n * m))
        else:
            chances.append(Fraction(h * (h - 1) + (n - h) * (n - h - 1), n * (n - 1)))
    observed = sum(marks[a] == marks[b] for a, b in edges)
    first = [a for a, _ in edges]
    second = [b for _, b in edges]
    counts = (matrix[:, first] == matrix[:, second]).sum(axis=1)
    above = int((counts >= observed).sum())
    below = int((counts <= observed).sum())
    return {
        "n": len(edges),
        "match": observed,
        "miss": len(edges) - observed,
        "variable_pairs": sum(0 < p < 1 for p in chances),
        "mean": round(float(sum(chances)), 6),
        "draw_mean": round(float(counts.mean()), 6),
        "draws": DRAWS,
        "p_high": (1 + above) / (1 + DRAWS),
        "p_low": (1 + below) / (1 + DRAWS),
    }


def save(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def starts(zl: dict[str, Line], it: dict[str, Line]) -> list[dict]:
    """
    Post hoc census of agreed beginnings which could show a choice.
    Hold the entire preceding line prefix and target remainder fixed.
    """
    matched = defaultdict(lambda: defaultdict(list))
    for loc, line in zl.items():
        alt = it.get(loc)
        if alt is None:
            continue
        for i, word in enumerate(line.words):
            if line.words[: i + 1] != alt.words[: i + 1]:
                break
            if i and not line.breaks[i] == alt.breaks[i] == " ":
                break
            if i and word.startswith(("ch", "sh")):
                matched[line.words[:i], word[2:]][word[:2]].append(loc)
    rows = []
    for (prefix, rest), sites in sorted(matched.items(), key=lambda x: (len(x[0][0]), x[0])):
        n = sum(len(v) for v in sites.values())
        if n < 2:
            continue
        rows.append(
            {
                "prior_words": len(prefix),
                "prefix": " ".join(prefix),
                "rest": rest,
                "n": n,
                "both": int(len(sites) == 2),
                "bare": " ".join(sites["ch"]),
                "marked": " ".join(sites["sh"]),
            }
        )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "repeat_checks.txt").write_text(audit())
    zl = paragraphs("zl")
    it = paragraphs("it")
    save(args.out / "prefixes.tsv", starts(zl, it))
    totals, examples, distributions, controls = [], [], [], []
    for name, docs, alt in (("firm", zl, it), ("zl", zl, None), ("it", it, None)):
        positions, edges = collect(docs, alt)
        marks = [p.mark for p in positions]
        if name == "firm":
            reverse, pairs = collect(it, zl)

            def signature(seq: list[Bench], links: dict[int, list[Edge]]) -> tuple:
                return (
                    sorted(x[:3] for x in seq),
                    sorted((k, seq[a][:3], seq[b][:3]) for k in links for a, b in links[k]),
                )

            assert signature(positions, edges) == signature(reverse, pairs)
        equal = {k: [(a, b) for a, b in edges[k] if positions[a].rest == positions[b].rest] for k in range(1, 5)}
        other = [(a, b) for a, b in edges[2] if positions[a].rest != positions[b].rest]
        for a, b in equal[2]:
            x, y = positions[a], positions[b]
            examples.append(
                {
                    "source": name,
                    "loc": x.loc,
                    "first": x.i + 1,
                    "last": y.i + 1,
                    "text": " ".join(docs[x.loc].words[x.i : y.i + 1]),
                    "match": int(x.mark == y.mark),
                }
            )
        for grouping in ("page", "line", "seam"):
            keys = [p.key(grouping) for p in positions]
            groups = defaultdict(list)
            for i, key in enumerate(keys):
                groups[key].append(i)
            header = {"source": name, "group": grouping, "positions": len(positions)}
            if grouping != "seam":
                for lag in ((1, 2, 3, 4) if grouping == "page" else (1, 2)):
                    record, law = exact_count(groups, keys, marks, equal[lag])
                    row = {**header, "lag": lag, **record}
                    totals.append(row)
                    distributions.extend({**header, "lag": lag, "match": k, "ways": v} for k, v in sorted(law.items()))
                    if lag == 2:
                        print(row, flush=True)
            if grouping == "line":
                continue
            matrix = samples(name, grouping, marks, groups)
            for tail, links in (("same", equal[2]), ("different", other)):
                record = simulate(groups, keys, marks, links, matrix)
                controls.append({**header, "lag": 2, "rest": tail, **record})
                if grouping == "page" and tail == "same":
                    direct, _ = exact_count(groups, keys, marks, links)
                    assert all(record[k] == direct[k] for k in ("match", "mean", "n"))
            # The lag-one control was added after observing repeat.tsv.
            record = simulate(groups, keys, marks, equal[1], matrix)
            controls.append({**header, "lag": 1, "rest": "same", **record})
            del matrix
    save(args.out / "repeat.tsv", totals)
    save(args.out / "repeat_sites.tsv", examples)
    save(args.out / "repeat_laws.tsv", distributions)
    save(args.out / "repeat_controls.tsv", controls)


if __name__ == "__main__":
    main()
