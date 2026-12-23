"""Load the wheel of f57v and the lines read from the scans."""

import csv
from pathlib import Path
from dataclasses import dataclass

DATA = Path(__file__).resolve().parent / "data"


@dataclass(frozen=True)
class Item:
    """
    A group of signs written together on one ring.

    Angles are degrees clockwise from the top of the scan. An item that crosses the top has `end` below `start`.
    """

    ring: int
    place: int
    text: str
    start: float
    end: float
    kind: str

    def contains(self, angle: float) -> bool:
        return (angle - self.start) % 360 <= (self.end - self.start) % 360


@dataclass(frozen=True)
class Sign:
    """One sign of an item with its own arc."""

    ring: int
    item: int
    index: int
    text: str
    start: float
    end: float


def load_items(ring: int) -> list[Item]:
    return [
        Item(int(row["ring"]), int(row["place"]), row["text"], float(row["start"]), float(row["end"]), row["kind"])
        for row in read_table("wheel_items.tsv")
        if int(row["ring"]) == ring
    ]


def load_signs(ring: int) -> list[Sign]:
    return [
        Sign(
            int(row["ring"]),
            int(row["item"]),
            int(row["sign"]),
            row["text"],
            float(row["start"]),
            float(row["end"]),
        )
        for row in read_table("wheel_signs.tsv")
        if int(row["ring"]) == ring
    ]


def load_lines(page: str) -> dict[str, str]:
    return {row["locus"]: row["text"] for row in read_table(f"{page}.tsv")}


def read_table(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(newline="") as source:
        return list(csv.DictReader(source, delimiter="\t", quoting=csv.QUOTE_NONE))
