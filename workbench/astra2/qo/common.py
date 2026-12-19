"""Use the published I571 sample, I567 key and project sources from the same checkout."""

import csv
import sys
import argparse
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
RESULTS = PROJECT / "data" / "results"
sys.path[:0] = [
    str(PROJECT / "scripts"),
    str(RESULTS / "2026-12-17_contact_budget"),
    str(RESULTS / "2026-12-17_inner_key"),
]

import capacity
from box import sources
from counts import UNIT
from alphabet import ALL
from counts import corpus
from alphabet import WHEEL
from alphabet import steps
from box.plaintext import latin17

__all__ = [
    "ALL",
    "RESULTS",
    "UNIT",
    "WHEEL",
    "capacity",
    "folio",
    "latin17",
    "output",
    "readings",
    "samples",
    "sources",
    "steps",
    "write",
]


def output(description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--out", type=Path, required=True)
    directory = parser.parse_args().out
    directory.mkdir(exist_ok=True, parents=True)
    return directory


def write(path, rows):
    rows = list(rows)
    with path.open("w", newline="", encoding="utf-8") as handle:
        table = csv.DictWriter(handle, list(rows[0]), delimiter="\t", lineterminator="\n")
        table.writeheader()
        table.writerows(rows)


def samples():
    yield from capacity.books()
    yield "it", corpus("it")


def readings(number: str) -> tuple[str, ...]:
    """Use a separate RemoteFox text only on a page he actually transcribed."""
    return ("zl", "it", "remotefox") if number in sources.read_pages() else ("zl", "it")


def folio(number, reading):
    lines = sources.f66r.lines("paper") if reading == "paper" else sources.page(number, reading=reading).lines()
    return {line[0].locus: line for line in lines}
