"""
Move the first q anchoring f108v.40 and require exact turns on the complete line.
"""

import argparse
from common import write
from pathlib import Path
from scot_line import BOOK
from scot_line import HOME
from scot_line import LEFT
from scot_line import LINE
from scot_line import INDEX
from scot_free import search
from scot_free import extract
from patterns import references
from scot_starts import context
from bodies_next import read_tsv
from collections import defaultdict

WORDS = ("item", "animalium", "quedam", "habent", "corrium", "cum", "pillo")


def jobs(folder):
    requested = defaultdict(list)
    for r in read_tsv(folder / "scot_starts.tsv"):
        if r["spaces"] == "0":
            requested[r["book"], int(r["anchor"])].append(("survivors", 0))
    words = read_tsv(folder / "scot_context.tsv")[:7]
    assert tuple(w["word"] for w in words) == WORDS
    for w in words:
        for i in range(4, 8):
            requested[BOOK, int(w["at"]) + i].append((w["word"], i))
    for (name, p), labels in sorted(requested.items()):
        index = next((WORDS.index(x) // 2 for x, q in labels if q), 4)
        yield index, name, p, labels


def check(text, book, p, labels):
    nodes = 0
    witnesses = []
    for h in HOME:
        n, lines = search(h, text, capacity=60000)
        nodes += n[0]
        for line in lines:
            record, path = extract(h, text, line)
            assert record["level"] == 2
            assert "".join(w["mark"] for w in path) == "".join(LINE)
            left = next(i for i, w in enumerate(path) if w["mark"][0] == "q")
            assert "".join(w["mark"] for w in path[:left]) == "".join(LEFT)
            assert 4 <= left <= 7
            active = [tag for tag, length in labels if not length or length == left]
            compulsory = all((v["after"] % 17 == 2) == v["mark"].startswith("q") for v in path)
            witnesses.append(
                dict(book=book, anchor=p, start=p - left, word=" ".join(active), compulsory=int(compulsory), **record)
            )
    return {
        "book": book,
        "anchor": p,
        "targets": " ".join(f"{w}/{n}" for w, n in labels),
        "nodes": nodes,
        "paths": len(witnesses),
        "matched": sum(bool(v["word"]) for v in witnesses),
    }, witnesses


def path_for(folder, book, p):
    return folder / "offsets" / f"{book.split('_')[1]}-{p}.tsv"


def run(folder, group):
    planned = list(jobs(folder))
    base = folder / "offsets"
    base.mkdir(exist_ok=True, parents=True)
    if group is None:
        totals = []
        hits = []
        for i, name, p, labels in planned:
            loc = path_for(folder, name, p)
            rec = read_tsv(loc)
            assert len(rec) == 1 and rec[0]["book"] == name and int(rec[0]["anchor"]) == p
            totals.extend(rec)
            if int(rec[0]["paths"]):
                rows = read_tsv(loc.with_suffix(".paths.tsv"))
                assert len(rows) == int(rec[0]["paths"])
                hits.extend(rows)
        write(folder / "scot_shift.tsv", totals)
        if hits:
            write(folder / "scot_shift_paths.tsv", hits)
        print(len(totals), "anchors", len(hits), "paths", sum(bool(v["word"]) for v in hits), "match the start")
        return
    for book, raw in references():
        for i, name, p, labels in planned:
            if book != name or i != group:
                continue
            loc = path_for(folder, book, p)
            if loc.exists():
                assert read_tsv(loc)[0]["anchor"] == str(p)
                continue
            if name == BOOK and p == INDEX:
                previous = read_tsv(folder / "scot_free.tsv")
                assert len(previous) == 17 and not any(int(v["ten"]) for v in previous)
                assert labels == [("survivors", 0)]
                write(
                    loc,
                    [
                        {
                            "book": name,
                            "anchor": p,
                            "targets": "survivors/0",
                            "nodes": sum(int(r["nodes"]) for r in previous),
                            "paths": 0,
                            "matched": 0,
                        }
                    ],
                )
                continue
            text = context(raw, p)
            record, proof = check(text, book, p, labels)
            print(record, flush=True)
            if proof:
                write(loc.with_suffix(".paths.tsv"), proof)
            write(loc, [record])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--group", type=int, choices=range(5))
    args = parser.parse_args()
    run(args.out, args.group)
