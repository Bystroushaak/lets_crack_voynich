"""
The drawn margin columns against the margin of the prose (lab task 18, point 2).

`f66r`, `f49v`, `f76r` and `f75v` have a column of single signs down the left margin (lab run M63 took them from
Zandbergen-Landini and showed they are not coupled to the lines beside them). The starts of prose lines form a
column of their own with an order down the page (`y`, then `d`, then `q`, then a bench; `mark_or_word`). If the
drawn columns are the same thing made visible, they should (1) use the signs that prose lines start with, and (2)
follow the same order down.

Machine: a column is written sign by sign down the margin and read back the same way; the writer of the plant
draws every next sign from the signs that stand under the sign above at the starts of prose lines.

Counts for every column:
`signs`: how many of its signs are among the nine frequent line starts of the prose, how many are `q`, and how
often a sample of prose line starts of the same length has so few of either (10,000 samples, Currier B and A).
`order`: the sum, over neighbouring signs of the column that are both frequent line starts, of "over minus under"
in the table of prose line starts; against the column in a shuffled order (2,000 shuffles).

Plant: 300 columns of the same length written from the prose table; how many reach 2.5 % in the count of order.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_margin_columns/machine.py
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from itertools import pairwise

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

SAMPLES = 10000
SHUFFLES = 2000
PLANTS = 300


def main() -> None:
    parser = argparse.ArgumentParser(description="Drawn margin columns against the starts of prose lines.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    ring = lab_machine("2026-12-24_line_start_ring_from_text", "line_start_ring_from_text")
    lab_machine("2026-12-24_line_start_ring_walk", "line_start_ring_walk")
    lab_machine("2026-12-25_two_way_track", "two_way_track")
    mirror = lab_machine("2026-12-25_mirror_columns_and_a", "mirror_columns_and_a")
    m63 = lab_machine("2026-12-24_m63_margin_columns_and_firstline", "m63")
    f49v, f66r, _, f76r, f75v, _ = m63.parse_zl_columns()
    columns = {
        "f66r, his reading": [
            line.words[0] for line in harness.load_clean("f66r") if 16 <= int(line.locus.split(".")[1]) <= 49
        ],
        "f66r, ZL": list(f66r),
        "f49v, ZL": [sign for sign, _ in f49v],
        "f76r, ZL": [sign for sign, _ in f76r],
        "f75v, ZL": list(f75v),
    }
    prose = {language: mirror.column_of(mirror.firsts_of(language, "zl"), "first word") for language in ("B", "A")}
    rng = random.Random(args.seed)
    for name, column in columns.items():
        assert read(write(column)) == column
        print(f"{name} ({len(column)} signs): {' '.join(column)}")
        for language, starts in prose.items():
            signs = mirror.frequent(starts)
            pool = [sign for run in starts for sign in run]
            known = sum(sign in signs for sign in column)
            q = column.count("q")
            draws = [rng.choices(pool, k=len(column)) for _ in range(SAMPLES)]
            few_known = sum(sum(sign in signs for sign in draw) <= known for draw in draws)
            few_q = sum(draw.count("q") <= q for draw in draws)
            skew = ring.skew_of(ring.table_of(starts, signs))
            place = {sign: number for number, sign in enumerate(signs)}
            own, pairs = order_of(column, skew, place)
            shuffled = [order_of(rng.sample(column, len(column)), skew, place)[0] for _ in range(SHUFFLES)]
            below = follows(starts)
            seen = 0
            for _ in range(PLANTS):
                plant = written_from(below, pool, len(column), rng)
                mine = order_of(plant, skew, place)[0]
                again = [order_of(rng.sample(plant, len(plant)), skew, place)[0] for _ in range(200)]
                seen += sum(value >= mine for value in again) <= 5

            print(
                f"    against prose {language}: frequent line starts {known}/{len(column)} (as few in {few_known}/{SAMPLES} samples), "
                f"`q` {q} (as few in {few_q}/{SAMPLES}); order {own:+.1f} over {pairs} pairs, z {ring.z_of(own, shuffled):+.1f}, "
                f"reach {sum(value >= own for value in shuffled)}/{SHUFFLES}; planted columns seen {seen}/{PLANTS}"
            )

        print(flush=True)


def order_of(column: list[str], skew, place: dict[str, int]) -> tuple[float, int]:
    total = 0.0
    pairs = 0
    for upper, lower in pairwise(column):
        if upper in place and lower in place:
            total += float(skew[place[upper], place[lower]])
            pairs += 1

    return total, pairs


def follows(starts: list[list[str]]) -> dict[str, list[str]]:
    below: dict[str, list[str]] = {}
    for run in starts:
        for upper, lower in pairwise(run):
            below.setdefault(upper, []).append(lower)

    return below


def written_from(below: dict[str, list[str]], pool: list[str], length: int, rng: random.Random) -> list[str]:
    column = [rng.choice(pool)]
    while len(column) < length:
        column.append(rng.choice(below.get(column[-1]) or pool))

    return column


def write(column: list[str]) -> list[tuple[int, str]]:
    return list(enumerate(column))


def read(margin: list[tuple[int, str]]) -> list[str]:
    return [sign for _, sign in sorted(margin)]


def lab_machine(run: str, name: str):
    date, rest = run.split("_", 1)
    path = Path(__file__).resolve().parent.parent / f"{date}_lab_{rest}" / "machine.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
