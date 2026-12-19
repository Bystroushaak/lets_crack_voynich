"""
Coverage of reversible initial sh marking, with and without a mandate.

Keep all visible gaps active, a free first pointer and initial phase
zero. Compare I601 to marking a move or a stay, or allowing choices.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-19_pointer_marked/coverage_marks.py
"""

from __future__ import annotations

import csv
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
from marked import write

from pathlib import Path
from collections import Counter
from sequence_score import Line
from sequence_score import save
from sequence_score import CASES
from sequence_score import labels
from sequence_score import compare
from sequence_score import outside
from collections import defaultdict
from sequence_score import paragraphs
from sequence_score import shuffle_line


def paths(words: Words, mode: str, verify: bool) -> dict:
    reached = defaultdict(list)
    for i in range(len(words)):
        for p in range(1, 5):
            h = Hand(p, 0, 0)
            arms = inputs = ()
            for j in range(i, len(words)):
                step = get(h, words[j], mode)
                if step is None:
                    break
                a, xs = step
                arms += (a,)
                inputs += (xs,)
                h = after(a, xs, h.phase)
                reached[i, j + 1].append((p, inputs))
                if verify:
                    check(Route(words[i : j + 1], inputs, arms, h), 0, mode)
    return reached


def measure(s: str, docs: dict[str, Line], seed: int | None) -> tuple[list[dict], list[dict]]:
    totals = defaultdict(Counter)
    tested = Counter()
    full = []
    for loc, line in docs.items():
        if not outside(loc):
            continue
        ws = line.words if seed is None else shuffle_line(line, loc, seed).words
        n = len(ws)
        tested["word"] += n
        if n > 1:
            tested.update(all=n * (n - 1) // 2, lines=1, prefixes=n - 1, pairs=n - 1, longer=(n - 1) * (n - 2) // 2)

        old = paths(ws, "plain", seed is None)
        for mode in RULES:
            new = paths(ws, mode, seed is None) if mode != "plain" else old
            for i, j in sorted(set(old) | set(new)):
                a = old.get((i, j), [])
                b = new.get((i, j), [])
                if mode in ("local", "optional"):
                    assert set(a) <= set(b)
                assert all(xs == ys for p, xs in a for q, ys in b if p == q)
                data = compare(b, a)
                for label in (["word"] if j - i == 1 else labels(i, j, n)):
                    totals[mode, label].update(data)

                if seed is None and j - i == n and n > 1:
                    for p, xs in b:
                        r = write(xs, p)
                        full.append(
                            {
                                "src": s,
                                "loc": loc,
                                "mode": mode,
                                "count": len(b),
                                "prior": len(a),
                                "n": n,
                                "start": p,
                                "text": " ".join(ws),
                                "underlying": " ".join(r.words),
                                "inputs": r.show(),
                                "end": r.end.phase,
                            }
                        )

    report = [
        {"src": s, "order": seed or "recorded", "mode": m, "subset": k, "tested": tested[k], **v}
        for (m, k), v in sorted(totals.items())
    ]
    return report, full


def verify_baseline(rows: list[dict]) -> None:
    with (HERE.parent / "2026-12-18_pointer_first_read" / "spans.tsv").open() as stream:
        old = {
            (r["src"], r["order"], r["subset"]): r
            for r in csv.DictReader(stream, delimiter="\t")
            if r["rule"] == "exact"
        }
    for r in rows:
        if r["mode"] == "plain" and r["subset"] != "word":
            previous = old[r["src"], str(r["order"]), r["subset"]]
            assert all(int(previous[k]) == r[k] for k in ("tested", "admitted", "unique", "clashes"))


def examples(docs: dict[str, Line]) -> list[dict]:
    cases = [(l, tag, tuple(t.split())) for l, g, b in CASES for tag, t in (("original", g), ("moved", b))]
    for loc, first, last in (
        ("f54v.4", 1, 8),
        ("f108r.8", 7, 9),
        ("f76r.56", 1, 6),
        ("f76r.56", 2, 4),
        ("f51v.7", 3, 4),
        ("f89r2.6", 1, 2),
        ("f76v.13", 3, 4),
        ("f76v.14", 2, 3),
    ):
        cases.append((loc, f"{first}-{last}", docs[loc].words[first - 1 : last]))

    rows = []
    for loc, variant, ws in cases:
        for mode in RULES:
            rs = [r for p in range(1, 5) if (r := read(ws, p, 0, mode))]
            for r in rs:
                check(r, 0, mode)
            rows.append(
                {
                    "loc": loc,
                    "variant": variant,
                    "text": " ".join(ws),
                    "mode": mode,
                    "phase": 0,
                    "n": len(rs),
                    "inputs": "|".join(r.show() for r in rs),
                }
            )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--draws", type=int, default=9, choices=range(10))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    stats, lines = [], []
    for s in ("zl", "it"):
        docs = paragraphs(s)
        if s == "zl":
            save(args.out / "examples.tsv", examples(docs))
        for seed in (None, *range(1, args.draws + 1)):
            data, hits = measure(s, docs, seed)
            stats.extend(data)
            lines.extend(hits)
            print(s, seed, [(r["mode"], r["admitted"], r["unique"]) for r in data if r["subset"] == "all"], flush=True)

    verify_baseline(stats)
    save(args.out / "spans.tsv", stats)
    save(args.out / "lines.tsv", lines)


if __name__ == "__main__":
    main()
