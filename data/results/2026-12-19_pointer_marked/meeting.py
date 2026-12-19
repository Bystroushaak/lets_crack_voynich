"""
Check whether both versions of a marked pair force the very same hand.

Compare all 68 initial settings, then all 1156 possible incoming hands.
Retain two readings only when the two alternatives differ in the mark
and agree on every input, row and follower position. Compare the longer
contexts on f76v with both available transcriptions.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-19_pointer_marked/meeting.py
"""

from __future__ import annotations

import argparse

from marked import get
from marked import HERE
from marked import Hand
from marked import read
from marked import RULES
from marked import Route
from marked import Words
from marked import after
from marked import check
from marked import usual

from pathlib import Path
from first_read import THREE
from first_read import pieces
from itertools import product
from functools import lru_cache
from sequence_score import Line
from sequence_score import save
from sequence_score import outside
from collections import defaultdict
from sequence_score import paragraphs

CASES = (
    ("f76v.13", 4),
    ("f76v.14", 3),
    ("f77r.35", 5),
    ("f77r.37", 5),
    ("f86v5.2", 6),
    ("f86v5.10", 7),
    ("f9r.5", 2),
    ("f46r.3", 2),
)


@lru_cache(maxsize=6000)
def paths(ws: Words, mode: str = "optional") -> tuple[tuple[int, Route], ...]:
    return tuple((v, r) for p, v in product(range(1, 5), range(17)) if (r := read(ws, p, v, mode)))


def previous(ws: Words) -> dict[Hand, tuple]:
    found = {}
    for p, s, v in product(range(1, 5), range(1, 18), range(17)):
        prior = h = Hand(p, s, v)
        path = []
        for w in ws:
            step = get(h, w, "optional")
            if step is None:
                break
            h = after(*step, h.phase)
            path.append((step, h))

        if len(path) == len(ws):
            found[prior] = tuple(path)

    return found


def hands(h: Hand) -> str:
    return "/".join(map(str, h))


def trace(loc: str, first: int, v: int, r: Route) -> list[dict]:
    steps = []
    h = Hand(r.starts[0], 0, v)
    for i, (w, p, xs) in enumerate(zip(r.words, r.starts, r.inputs, strict=True)):
        start = h
        cells = pieces(p, xs, THREE)
        text = ""
        for j, t in enumerate(cells):
            visible = "sh" if not j and w.startswith("sh") else t
            h = after(p, xs[: j + 1], start.phase)
            text += visible
            steps.append(
                {
                    "loc": loc,
                    "word": first + i,
                    "text": w,
                    "piece": j + 1,
                    "written": visible,
                    "base": t,
                    "slot": h.slot,
                    "row": h.p,
                    "phase": h.phase,
                    "after": hands(h),
                    "first": int(not j),
                    "from_end": sum(map(len, r.inputs)) - len(steps),
                }
            )

        assert text == w

    assert h == r.end
    return steps


def compare_traces(docs: dict[str, Line]) -> list[dict]:
    left, right = CASES[:2]
    traces = []
    for loc, i in (left, right):
        ws = docs[loc].words[i - 3 : i]
        ((v, r),) = paths(ws)
        check(r, v, "optional")
        traces.append(trace(loc, i - 2, v, r))

    a, b = traces
    equal = []
    for j in range(1, min(len(a), len(b)) + 1):
        x, y = a[-j], b[-j]
        if (x["after"], x["first"]) != (y["after"], y["first"]):
            break
        equal.append(j)

    assert equal == list(range(1, 12))
    assert [j for j in equal if a[-j]["written"] != b[-j]["written"]] == [5]
    return [{**s, "common": int(s["from_end"] in equal)} for row in traces for s in row]


def location_docs(docs: dict[str, Line], alt: dict[str, Line]) -> list[dict]:
    rows = []
    for loc, i in CASES:
        line = docs[loc]
        ws = line.words[i - 2 : i]
        assert ws == alt[loc].words[i - 2 : i]
        assert line.breaks[i - 1] == alt[loc].breaks[i - 1] == " "
        rs = paths(ws)
        before = previous(ws)
        assert before and rs
        if len(rs) == 1:
            v, r = rs[0]
            assert len(set(before.values())) == 1
            ch = previous((ws[0], "ch" + ws[1][2:]))
            sh = previous((ws[0], "sh" + ws[1][2:]))
            assert ch == sh == before
            (a, h), (b, end) = next(iter(before.values()))
            assert h == after(r.starts[0], r.inputs[0], v)
            assert end == r.end and (a[1], b[1]) == r.inputs

        for tag, l, u in (("pair", i - 2, i), ("left", i - 3, i), ("right", i - 2, i + 1), ("both", i - 3, i + 1)):
            if l < 0 or u > len(line.words):
                continue

            clip = line.words[l:u]
            routes = paths(clip)
            for phase, route in routes:
                check(route, phase, "optional")
            only = len(routes) == 1
            fields = {}
            if only:
                phase, route = routes[0]
                h = Hand(route.starts[0], 0, phase)
                for k in range(i - l - 1):
                    h = after(route.starts[k], route.inputs[k], h.phase)
                fields = {
                    "start": hands(Hand(route.starts[0], 0, phase)),
                    "before_bench": hands(h),
                    "ordinary": usual(h),
                    "actual": route.starts[i - l - 1],
                    "inputs": route.show(),
                    "end": hands(route.end),
                }
            item = {
                "loc": loc,
                "index": i,
                "context": tag,
                "words": " ".join(clip),
                "agree": int(clip == alt[loc].words[l:u]),
                **{rule: len(paths(clip, rule)) for rule in RULES},
                "prior_hands": len(before) if tag == "pair" else "-",
                **fields,
            }
            rows.append(item)

    return rows


def forced_pairs(docs: dict[str, Line], other: dict[str, Line]) -> list[dict]:
    groups = defaultdict(lambda: defaultdict(list))
    for loc, line in docs.items():
        alt = other.get(loc)
        if not outside(loc) or not alt:
            continue
        for i, b in enumerate(line.words[1:], 1):
            a = line.words[i - 1]
            if a.startswith(("ch", "sh")) or not b.startswith(("ch", "sh")):
                continue
            if (a, b) != alt.words[i - 1 : i + 1] or not line.breaks[i] == alt.breaks[i] == " ":
                continue

            groups[a, b[2:]][b[:2]].append(f"{loc}.{i+1}")

    results = []
    for (a, tail), sites in sorted(groups.items()):
        if len(sites) < 2:
            continue
        first, second = (paths((a, t + tail)) for t in ("ch", "sh"))
        if len(first) != 1 or len(second) != 1:
            continue
        v, r = first[0]
        u, b = second[0]
        if v != u or r._replace(words=b.words) != b:
            continue

        assert previous(r.words) == previous(b.words)
        same_page = {x.split(".")[0] for x in sites["ch"]} & {x.split(".")[0] for x in sites["sh"]}
        mid = after(r.starts[0], r.inputs[0], v)
        results.append(
            {
                "left": a,
                "bare": r.words[1],
                "raised": b.words[1],
                "bare_sites": " ".join(sites["ch"]),
                "raised_sites": " ".join(sites["sh"]),
                "same_page": " ".join(sorted(same_page)),
                "p": r.starts[0],
                "phase": v,
                "mid": hands(mid),
                "inputs": r.show(),
                "end": hands(r.end),
            }
        )

    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    zl, it = paragraphs("zl"), paragraphs("it")
    trace_rows = compare_traces(zl)
    assert trace_rows == compare_traces(it)
    save(args.out / "meeting.tsv", trace_rows)
    examples = location_docs(zl, it)
    assert examples == location_docs(it, zl)
    save(args.out / "contexts.tsv", examples)
    pairs = forced_pairs(zl, it)
    assert sorted(pairs, key=str) == sorted(forced_pairs(it, zl), key=str)
    save(args.out / "forced.tsv", pairs)
    print(len(pairs), "forced pairs,", sum(bool(r["same_page"]) for r in pairs), "on the same page side")


if __name__ == "__main__":
    main()
