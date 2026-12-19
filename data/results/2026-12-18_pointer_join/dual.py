"""
Can the recovered motion distinguish an omitted space from a final pair?

Both readings must agree at the same initial arm, on each input, and
at the end of every visible word. Compare min2 with compulsory endings.
An ordinary reading is common to both rules whenever both admit it.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_join/dual.py
"""

from __future__ import annotations

import argparse

from joined import HERE
from joined import Hand
from joined import consume
from joined import choices
from joined import permits
from joined import read_joined
from joined import write_joined

from tails import Form
from pathlib import Path
from tail_score import save
from tail_score import paths
from tails import write_words
from tail_score import outside
from collections import Counter
from tail_score import paragraphs
from collections import defaultdict


def replay(route: tuple[Form, ...]) -> tuple[bool, str]:
    initial = Hand(route[0].start, 0, 0)
    h = initial
    merged = []
    omit = set()
    for f in route:
        c = consume(h, f.text, "min2")
        if c is None:
            allowed = [x for x in choices(h, f.text) if permits(x, "min2")]
            assert f.cut and len(allowed) > 1
            assert any(x.parts == (f.text[: f.cut], f.text[f.cut :]) and f.xs == sum(x.inputs, ()) for x in allowed)
            return False, " or ".join(" ".join(a.parts) for a in allowed)

        assert c.starts[0] == f.start and sum(c.inputs, ()) == f.xs and c.end == f.end
        assert (len(c.parts) == 2) == bool(f.cut)
        if f.cut:
            assert c.parts == (f.text[: f.cut], f.text[f.cut :])
            omit.add(len(merged) + 1)
        merged.extend(c.inputs)
        h = f.end

    ws = tuple(f.text for f in route)
    assert write_words(tuple(f.xs for f in route), initial, "both") == route
    assert write_joined(tuple(merged), initial.p, 0, "min2", frozenset(omit)) == ws
    recovered = read_joined(ws, initial.p, 0, "min2")
    assert recovered.inputs == tuple(merged) and recovered.end == h
    return True, ""


def audit(src: str) -> tuple[list[dict], list[dict]]:
    counts = defaultdict(Counter)
    examples = []
    for loc, line in paragraphs(src).items():
        if not outside(loc):
            continue

        for (i, j), routes in paths(line.words, "both").items():
            if j - i < 2:
                continue

            joined = []
            for r in routes:
                extra = sum(bool(f.cut) for f in r)
                ok, why = replay(r)
                if extra:
                    joined.append(ok)
                    if i == 0 and j == len(line.words):
                        examples.append(
                            {
                                "src": src,
                                "loc": loc,
                                "words": " ".join(f.text for f in r),
                                "start": r[0].start,
                                "count": len(routes),
                                "same": int(ok),
                                "extra_words": extra,
                                "conflict": why,
                                "slots": " / ".join(" ".join(map(str, f.xs)) for f in r),
                                "hands": " ".join("/".join(map(str, f.end)) for f in r),
                            }
                        )
                else:
                    assert ok

            for subset in (("all", "lines") if j - i == len(line.words) else ("all",)):
                counts[subset].update(
                    admitted=1,
                    uses_ending=int(bool(joined)),
                    shared=int(any(joined)),
                    no_shared=int(bool(joined) and not any(joined)),
                    unique_ending=int(len(routes) == 1 and bool(joined)),
                    unique_ending_shared=int(len(routes) == 1 and any(joined)),
                )

    return [{"src": src, "subset": k, **v} for k, v in counts.items()], examples


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data, lines = [], []
    for src in ("zl", "it"):
        rows, hits = audit(src)
        data.extend(rows)
        lines.extend(hits)
        print(*rows, sep="\n")

    save(args.out / "dual.tsv", data)
    save(args.out / "dual_lines.tsv", lines)


if __name__ == "__main__":
    main()
