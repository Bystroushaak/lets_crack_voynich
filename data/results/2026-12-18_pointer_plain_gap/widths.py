"""
Check the I597 space hypothesis against ink in the I45 column projection.

Only compare firm spaces with one another, in clear one-piece lines.
Use the page pitch and the local median separately. See cue_plan.md.
This is a check on boundaries, not a reconstruction of scribal motions.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_plain_gap/widths.py
"""

from __future__ import annotations

import sys
import json
import numpy
import argparse

from PIL import Image
from cues import pair
from cues import sample
from motion import HERE
from survey import Line
from survey import save
from pathlib import Path
from statistics import median
from survey import paragraphs
from collections import defaultdict

DATA = HERE.parents[1]
sys.path.append(str(DATA.parent / "scripts" / "archive" / "analysis"))

from glyph_gaps import measure
from glyph_gaps import empty_runs


def inspect(lines: dict[str, Line]) -> tuple[dict, list[str]]:
    chosen = sample(lines)
    measured = {}
    notes = []
    for path in sorted((DATA / "line_boxes").glob("*.json")):
        info = json.loads(path.read_text())
        scan = None
        for page in info["pages"]:
            if page["status"] != "ok":
                continue

            for loc in page["lines"]:
                name = loc["locus"]
                if name not in chosen and name != "f54v.4":
                    continue

                row = lines[name]
                if len(row.words) < 3 or len(loc["polygons"]) != 1 or "/" in row.breaks:
                    continue

                if scan is None:
                    with Image.open(DATA / "scans" / info["scan"]) as image:
                        scan = numpy.asarray(image.convert("L"), dtype=float)

                poly = loc["polygons"][0]
                pitch = page["pitch"]
                tokens = [
                    (w, "." if b == " " else ",") for w, b in zip(row.words, row.breaks[1:] + (" ",), strict=True)
                ]
                widths = measure(scan, poly, pitch, tokens)
                if name == "f54v.4":
                    runs = empty_runs(scan, poly)
                    notes.append(f"{name} pitch {pitch} px. I45 empty column runs from polygon left, in pixels")
                    notes.append(" ".join(f"{x}+{w}" for x, w in runs))
                    notes.append(f"Clear alignment according to I45 = {widths is not None and widths[2]}")
                    continue

                if not widths or not widths[2]:
                    continue

                gaps = widths[0]
                assert len(gaps) == len(row.words) - 1
                middle = median(width for width, firm in gaps if firm)
                for i, (width, firm) in enumerate(gaps, 1):
                    if firm:
                        assert (name, i) not in measured and row.breaks[i] == " "
                        measured[name, i] = width, width / middle

    return measured, notes


def summary(chosen: dict[str, Line], measured: dict, narrow: bool, any_phase: bool) -> list[dict]:
    by_action = defaultdict(list)
    by_line = defaultdict(lambda: defaultdict(list))
    for (name, i), widths in measured.items():
        words = chosen[name].words
        next_sign = words[i + 1][0] if i + 1 < len(words) else ""
        status = pair(words[i - 1], words[i], next_sign, narrow)[any_phase]
        by_action[status].append(widths)
        by_line[name][status].append(widths[1])

    output = []
    for status in ("A", "C", "AC", "-"):
        sites = by_action[status]
        output.append(
            {
                "action": status,
                "sites": len(sites),
                "pitch": round(median(v[0] for v in sites), 4) if sites else "",
                "local": round(median(v[1] for v in sites), 4) if sites else "",
            }
        )

    contrasts = [median(g["C"]) - median(g["A"]) for g in by_line.values() if "C" in g and "A" in g]
    output.append(
        {
            "action": "within_line_C_minus_A",
            "sites": len(contrasts),
            "local": round(median(contrasts), 4) if contrasts else "",
            "smaller": sum(x < 0 for x in contrasts),
            "larger": sum(x > 0 for x in contrasts),
            "tied": sum(x == 0 for x in contrasts),
        }
    )
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    lines = paragraphs("zl")
    measured, notes = inspect(lines)
    assert measured and notes
    notes.append(f"Firm spaces in clear lines outside the excluded folios = {len(measured)}")
    notes.append(f"Distinct lines = {len({key[0] for key in measured})}")
    readings = []
    for narrow in (False, True):
        for any_phase in (False, True):
            label = {"rule": "I594" if narrow else "I592", "phases": "all" if any_phase else "zero"}
            readings.extend(dict(**label, **r) for r in summary(lines, measured, narrow, any_phase))

    save(args.out / "widths.tsv", readings)
    (args.out / "scan.txt").write_text("\n".join(notes) + "\n")
    print(*notes, sep="\n")


if __name__ == "__main__":
    main()
