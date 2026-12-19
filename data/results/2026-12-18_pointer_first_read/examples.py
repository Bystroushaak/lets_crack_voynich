"""
Recreate the visible alternatives at f54v.4 and several useful q examples.

Repeated words are labelled for the permutation counts and unlabelled
for the short list of actual orders. The matched test holds first units
in place and applies to the complete line, which contains no drawing.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_first_read/examples.py
"""

from __future__ import annotations

import argparse

from sequence_score import save
from sequence_score import paragraphs

from box import sources
from pathlib import Path
from first_read import HERE
from first_read import emit
from first_read import after
from first_read import decode
from first_read import pieces
from collections import Counter
from first_read import readings
from itertools import permutations
from motion import read as old_reader


def original() -> list[dict]:
    rows = []
    for src in ("zl", "it"):
        line = paragraphs(src)["f54v.4"]
        assert "/" not in line.breaks
        route = decode(line.words, 2)
        assert route and sum(map(len, route.inputs)) == 23
        marks = "".join("C" if t == "," else "A" for t in line.breaks[1:])
        for rule in ("I592", "I594"):
            for path in old_reader(line.words, narrow=rule == "I594"):
                rows.append(
                    {
                        "src": src,
                        "rule": rule,
                        "start": path.start,
                        "gaps": path.gaps,
                        "commas": marks,
                        "matches": int(marks == path.gaps),
                        "length": sum(path.lengths),
                        "inputs": path.show(),
                        "same": int(route.inputs == path.groups),
                        "end": path.end.disc,
                    }
                )

        rows.append(
            {
                "src": src,
                "rule": "I601",
                "start": 2,
                "gaps": "AAAAAAA",
                "commas": marks,
                "matches": int(marks == "AAAAAAA"),
                "length": 23,
                "inputs": route.show(),
                "same": 1,
                "end": route.end.phase,
            }
        )

    return rows


def matched() -> list[dict]:
    words = paragraphs("zl")["f54v.4"].words
    assert words == paragraphs("it")["f54v.4"].words
    signs = {w: sources.alphabet.units(w)[0] for w in set(words)}
    required = tuple(map(signs.get, words))
    orders = Counter(ws for ws in permutations(words) if tuple(map(signs.get, ws)) == required)
    rows = []
    for ws, n in orders.items():
        routes = [r for p in range(1, 5) if (r := decode(ws, p))]
        states = []
        for r in routes:
            start = r.starts[0]
            phase = 0
            steps = []
            for p, xs in zip(r.starts, r.inputs, strict=True):
                hand = after(p, xs, phase)
                steps.append(f"{hand.p}/{hand.slot}/{hand.phase}")
                phase = hand.phase

            states.append(f"P{start} " + " ".join(steps))

        rows.append(
            {
                "words": " ".join(ws),
                "recorded": int(ws == words),
                "labels": n,
                "admitted": int(bool(routes)),
                "unique": int(len(routes) == 1),
                "arms": " ".join(str(r.starts[0]) for r in routes),
                "settings": "|".join(states),
            }
        )

    return rows


def spellings() -> list[dict]:
    rows = []
    for w in ("qokcheody", "qokar", "qokeol", "qokeedy", "qokaiin", "qokain", "qokchedy", "qokal", "qokalar"):
        for p, xs in readings(w):
            rows.append(
                dict(
                    word=w,
                    start=p,
                    slots=" ".join(map(str, xs)),
                    parts=" ".join(pieces(p, xs, "three")),
                    **{m: emit(p, xs, m) for m in ("I586", "shared", "one", "two", "three", "rest")},
                )
            )

    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    save(args.out / "f54v.tsv", original())
    save(args.out / "lookahead.tsv", spellings())
    rows = matched()
    save(args.out / "f54v_orders.tsv", rows)
    print(sum(r["admitted"] for r in rows), "distinct orders admitted out of", len(rows))
    print(
        sum(r["labels"] * r["admitted"] for r in rows),
        "labelled orders admitted out of",
        sum(r["labels"] for r in rows),
    )


if __name__ == "__main__":
    main()
