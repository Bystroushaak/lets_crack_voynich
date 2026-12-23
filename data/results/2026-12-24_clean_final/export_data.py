"""
Rebuild `data/` from a checkout of the larger project.

Run with the scripts of that project on the path:
PYTHONPATH=<project>/scripts python3 export_data.py <project>
"""

import csv
import argparse
from box import sources
from pathlib import Path
from collections.abc import Iterable

DATA = Path(__file__).resolve().parent / "data"
RINGS = (1, 2, 3, 4)
PAGES = ("f85r1", "f66r")


def main() -> None:
    parser = argparse.ArgumentParser(description="Rebuild data/ from a checkout of the larger project.")
    parser.add_argument("project", type=Path, help="root of the checkout")
    args = parser.parse_args()

    write_table("wheel_items.tsv", ("ring", "place", "text", "start", "end", "kind"), wheel_items())
    write_table("wheel_signs.tsv", ("ring", "item", "sign", "text", "start", "end"), wheel_signs())
    for page in PAGES:
        lines = page_lines(args.project / "remotefox" / "cteni" / f"{page}.txt")
        write_table(f"{page}.tsv", ("locus", "text", "note"), lines)


def write_table(name: str, header: tuple[str, ...], rows: Iterable[tuple]) -> None:
    with (DATA / name).open("w", newline="") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None)
        writer.writerow(header)
        writer.writerows(rows)


def wheel_items() -> Iterable[tuple]:
    for ring in RINGS:
        for item in sources.wheel.items(ring):
            yield ring, item.place, item.text, item.start, item.end, item.kind


def wheel_signs() -> Iterable[tuple]:
    for ring in RINGS:
        for item in sources.wheel.glyphs(ring):
            for unit in item.units:
                yield ring, item.place, unit.index, unit.eva, unit.start, unit.end


def page_lines(path: Path) -> Iterable[tuple[str, str, str]]:
    for line in path.read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue

        locus, content = line.split("\t", 1)
        text, _, note = content.partition("#")
        yield locus, text.strip(), " ".join(note.split())


if __name__ == "__main__":
    main()
