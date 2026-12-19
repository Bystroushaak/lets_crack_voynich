"""
All 68 initial settings and all labelled orders at the selected f76r.56.
This is a post hoc comparison of the I602 example against initial marks.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-19_pointer_marked/folio.py
"""

from __future__ import annotations

import argparse

from meeting import HERE
from meeting import RULES
from meeting import check
from meeting import paths
from meeting import paragraphs

from box import sources
from pathlib import Path
from collections import Counter
from sequence_score import save
from itertools import permutations


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    loc = "f76r.56"
    line = paragraphs("zl")[loc]
    assert line == paragraphs("it")[loc] and line.breaks[1:] == (" ",) * 5
    ws = line.words
    initials = {w: sources.alphabet.units(w)[0] for w in ws}
    required = tuple(map(initials.get, ws))
    stats, readings = [], []
    for rule in RULES:
        original = paths(ws, rule)
        for v, r in original:
            check(r, v, rule)
            readings.append(
                {"loc": loc, "mode": rule, "start": r.starts[0], "phase": v, "inputs": r.show(), "end": r.end.phase}
            )

        counts = Counter()
        for order in permutations(ws):
            fixed = tuple(map(initials.get, order)) == required
            hits = paths(order, rule)
            zero = any(v == 0 for v, r in hits)
            counts.update(
                orders=1,
                admitted=int(bool(hits)),
                at_zero=int(zero),
                fixed=int(fixed),
                fixed_admitted=int(bool(hits) and fixed),
                fixed_zero=int(zero and fixed),
                as_many=int(len(hits) >= len(original)),
                fixed_as_many=int(fixed and len(hits) >= len(original)),
            )
        stats.append(
            {
                "loc": loc,
                "mode": rule,
                "settings": len(original),
                "inputs": len({r.inputs for v, r in original}),
                "original_zero": sum(v == 0 for v, r in original),
                **counts,
            }
        )

    save(args.out / "f76r.tsv", stats)
    save(args.out / "f76r_inputs.tsv", readings)


if __name__ == "__main__":
    main()
