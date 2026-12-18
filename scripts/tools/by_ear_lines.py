"""Rebuild the pool of playable lines embedded in Voynich by ear.

The project reading, ZL and IT must agree on every word and separator.
At least one uninterrupted group must allow an audible change of order.
The pool is for listening, with no inference about the language.

Run from data/: PYTHONPATH=../scripts python ../scripts/tools/by_ear_lines.py
Pass --write to refresh the catalogue. The two fixed recordings stay intact.
"""

from __future__ import annotations

import argparse
import json
import re
from itertools import groupby
from pathlib import Path

from box import sources
from box.sources import paths

from tools.site.scans import Scans

PLAYER = paths.ROOT / "tools/by_ear/index.html"
BLOCK = re.compile(r'(<script type="application/json" id="catalogue">).*?(</script>)', re.DOTALL)


def groups(line):
    """Keep the original word slots on each side of a drawing."""
    return [list(words) for _, words in groupby(line, key=lambda w: w.part)]


def eligible(line, zl, it, pitches: set[str]) -> bool:
    spelling = [(w.before, w.written) for w in line]
    for reading in (line, zl, it):
        if any(w.uncertain or w.before not in ("|", "/", " ") for w in reading):
            return False
        if spelling != [(w.before, w.written) for w in reading]:
            return False
    if any(len(w.readings()) != 1 or not pitches.issuperset(w.readings()[0]) for w in line):
        return False
    return any(len({w.readings()[0] for w in group}) > 1 for group in groups(line))


def catalogue(lines, pitches: set[str]) -> dict:
    zl = {row[0].locus: row for row in sources.pages(reading="zl").lines()}
    it = {row[0].locus: row for row in sources.pages(reading="it").lines()}
    chosen = [row for row in lines if eligible(row, zl.get(row[0].locus, []), it.get(row[0].locus, []), pitches)]
    if not chosen:
        raise ValueError("No matching playable lines")

    vocabulary = sorted({(w.written, w.readings()[0]) for row in chosen for w in row})
    ids = {item: i for i, item in enumerate(vocabulary)}
    # The EVA form can usually be reconstructed by joining the musical units.
    words = [" ".join(notes) for _, notes in vocabulary]
    spelling = {str(i): text for i, (text, notes) in enumerate(vocabulary) if text != "".join(notes)}
    scans = {}
    gallery = Scans()
    for folio in sorted({row[0].page for row in chosen}):
        image = gallery.scan_of(folio)
        if image is None:
            raise ValueError(f"No scan for {folio}")
        if Path(image).stem != folio:
            scans[folio] = Path(image).stem

    rows = []
    for line in chosen:
        parts = [[ids[w.written, w.readings()[0]] for w in group] for group in groups(line)]
        rows.append([line[0].page, line[0].line, parts])
    return {"words": words, "spelling": spelling, "scans": scans, "rows": rows}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Update the offline player")
    args = parser.parse_args()
    book = sources.pages()
    print(sources.banner(book))
    html = PLAYER.read_text(encoding="utf-8")
    fixed = json.loads(html.split('<script type="application/json" id="music">', 1)[1].split("</script>", 1)[0])
    pitches = {unit for word in fixed["notes"] for unit in word}
    result = catalogue(book.lines(), pitches)
    text = json.dumps(result, separators=(",", ":")).replace("<", "\\u003c")
    updated, count = BLOCK.subn(lambda m: m[1] + text + m[2], html)
    if count != 1:
        raise ValueError("Expected one catalogue in the player")
    if updated != html:
        if not args.write:
            raise SystemExit("The catalogue differs. Use --write to refresh it.")
        PLAYER.write_text(updated, encoding="utf-8")
    print(f"{len(result['rows'])} playable lines on {len({row[0] for row in result['rows']})} pages.")


if __name__ == "__main__":
    main()
