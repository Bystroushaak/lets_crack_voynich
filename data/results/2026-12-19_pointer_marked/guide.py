"""
Render the I604 paths and a separate comparison of two line beginnings.

All photographs retain their original proportions. Highlights
are approximate guides placed by eye, independent of the inference.
Use --embed-scan with an external output folder for a portable copy.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-19_pointer_marked/guide.py
"""

from __future__ import annotations

import csv
import json
import base64
import argparse

from PIL import Image
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCANS = HERE.parents[1] / "scans"
FRAME = (680, 1130, 710, 138)
PLATES = (
    ("f76v", (2823, 3712), FRAME, ""),
    ("f21r", (2649, 3743), (359, 1507, 453, 102), "21"),
    ("f42r", (1500, 1975), (247, 1377, 287, 65), "42"),
)
TOP = (
    (336, 25),
    (365, 26),
    (389, 28),
    (413, 24),
    (481, 66),
    (526, 29),
    (599, 57),
    (637, 22),
    (662, 26),
    (689, 31),
    (720, 29),
)
BOTTOM = (
    (217, 24),
    (236, 22),
    (258, 25),
    (283, 27),
    (359, 63),
    (404, 27),
    (453, 54),
    (492, 24),
    (514, 23),
    (540, 28),
    (567, 28),
)


def table(source: Path) -> list[dict]:
    with source.open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    left, right = ([r for r in rows if r["loc"] == loc and r["common"] == "1"] for loc in ("f76v.13", "f76v.14"))
    values = []
    for i, (a, b) in enumerate(zip(left, right, strict=True)):
        assert a["after"] == b["after"] and a["first"] == b["first"]
        assert (a["written"] != b["written"]) == (i == 6)
        pair = [TOP[i], BOTTOM[i]]
        guides = []
        for (c, w), y in zip(pair, (35, 99), strict=True):
            x = c + 610 - FRAME[0]
            assert 0 <= x - w / 2 < x + w / 2 <= FRAME[2]
            guides.append([x, y, w])

        values.append(
            {
                "top": a["written"],
                "bottom": b["written"],
                "hand": list(map(int, a["after"].split("/"))),
                "first": a["first"] == "1",
                "guides": guides,
            }
        )
    assert len(values) == 11
    return values


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--embed-scan", action="store_true")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    if args.embed_scan and args.out.resolve() == HERE:
        parser.error("Use --out outside the results folder for an embedded photograph.")

    data = json.dumps(table(HERE / "meeting.tsv"), separators=(",", ":"))
    html = (HERE / "guide.template").read_text()
    assert html.count("@DATA@") == 1
    html = html.replace("@DATA@", data)
    for name, size, frame, key in PLATES:
        path = SCANS / (name + ".jpg")
        with Image.open(path) as im:
            width, height = im.size
        assert (width, height) == size
        x, y, w, h = frame
        assert 0 <= x < x + w <= width and 0 <= y < y + h <= height
        style = f"width:{100*width/w:.7f}%;left:{-100*x/w:.7f}%;top:{-100*y/h:.7f}%"
        source = "../../scans/" + path.name
        if args.embed_scan:
            source = "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode("ascii")
        for tag, value in ((f"@PHOTO{key}@", source), (f"@PLACEMENT{key}@", style)):
            assert html.count(tag) == 1
            html = html.replace(tag, value)
    (args.out / "meeting.html").write_text(html)


if __name__ == "__main__":
    main()
