"""
Can a reader recover the omitted space and all slots from a supplied setting?

Exhaust all two-singleton messages at every phase and replay the
I601 plant. Repeat with shuffled labels at the same word lengths.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_join/verify_joins.py
"""

from __future__ import annotations

import csv
import argparse

from joined import HERE
from joined import Route
from joined import write
from joined import Groups
from joined import POLICIES
from joined import read_joined
from joined import write_joined

from pathlib import Path
from itertools import product
from collections import Counter
from verify_first import plaintext
from box.control.streams import rng
from collections import defaultdict


def trial(words: Groups, p: int, v: int, out: Route, counts: dict) -> None:
    for rule in POLICIES:
        visible = write_joined(words, p, v, rule)
        recovered = read_joined(visible, p, v, rule)
        assert recovered == out
        counts[rule].update(
            messages=1,
            words=len(words),
            gaps=len(words) - 1,
            omitted=len(words) - len(visible),
            used=int(len(words) != len(visible)),
        )


def short() -> list[dict]:
    counts = defaultdict(Counter)
    for p, v in product(range(1, 5), range(17)):
        for a, b in product(range(1, 18), repeat=2):
            words = ((a,), (b,))
            out = write(words, p, v)
            trial(words, p, v, out, counts)

    return [dict(text="singleton_pair", rule=k, **c) for k, c in counts.items()]


def control() -> list[dict]:
    data = plaintext()
    tallies = {k: defaultdict(Counter) for k in ("Latin", "shuffled")}
    for i in range(1000):
        draw = rng(601, "first", i)
        p, v = draw.randint(1, 4), draw.randrange(17)
        words = tuple(next(data) for _ in range(5))
        for label, bucket in tallies.items():
            if label == "shuffled":
                pile = list(sum(words, ()))
                draw.shuffle(pile)
                it = iter(pile)
                words = tuple(tuple(next(it) for _ in w) for w in words)
            out = write(words, p, v)
            trial(words, p, v, out, bucket)

    return [dict(text=label, rule=rule, **c) for label, group in tallies.items() for rule, c in group.items()]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data = short() + control()
    with (args.out / "plant.tsv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(data[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(data)
    for row in data:
        if row["rule"] in ("l", "any"):
            print(row)


if __name__ == "__main__":
    main()
