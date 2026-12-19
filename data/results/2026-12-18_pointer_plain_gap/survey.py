"""Count all visible fragments under I594 with active or unmarked continuous motion."""

from __future__ import annotations

import csv
import argparse

from box import sources
from motion import HERE
from motion import emit
from motion import read
from motion import Words
from pathlib import Path
from motion import Reading
from narrow import minimal
from transfer import outside
from typing import NamedTuple
from collections import Counter
from box.control.streams import rng
from collections import defaultdict
from collections.abc import Iterator


class Line(NamedTuple):
    words: Words
    breaks: tuple[str, ...]


def paragraphs(src: str) -> dict[str, Line]:
    """The same complete paragraph lines as I594, from the project source interface."""
    book = sources.pages(reading=src, kind="P")
    print(sources.banner(book))
    rows = {}
    for line in book.lines():
        if line[0].page in {"f57v", "f66r", "fRos", "f108v"} or any("?" in word.written for word in line):
            continue

        rows[line[0].locus] = Line(tuple(w.written for w in line), tuple(w.before for w in line))

    return rows


def excerpts(line: Line) -> Iterator[tuple[int, int, Words]]:
    for start in range(len(line.words) - 1):
        for stop in range(start + 2, len(line.words) + 1):
            yield start, stop, line.words[start:stop]


def shuffle_line(line: Line, locus: str, seed: int) -> Line:
    """Preserve the word inventory on each side of an illustration."""
    draw = rng(597, "within", seed, locus)
    words = list(line.words)
    start = 0
    for i, sep in enumerate(line.breaks + ("/",)):
        if i and sep in ("/", "|"):
            group = words[start:i]
            draw.shuffle(group)
            words[start:i] = group
            start = i

    return Line(tuple(words), line.breaks)


def matching(line: Line, other: Line | None, start: int, stop: int) -> bool:
    """Check the same positions, including unambiguous spaces inside the excerpt."""
    if other is None or line.words[start:stop] != other.words[start:stop]:
        return False

    wanted = (" ",) * (stop - start - 1)
    return line.breaks[start + 1 : stop] == other.breaks[start + 1 : stop] == wanted


def record(locus: str, start: int, words: Words, left: Reading, right: Reading, agree: bool) -> dict:
    assert emit(left.start, left.groups, left.gaps) == (words, left.end)
    assert emit(right.start, right.groups, right.gaps) == (words, right.end)
    return {
        "loc": locus,
        "pos": start + 1,
        "agree": int(agree),
        "words": " ".join(words),
        "start": left.start,
        "original": left.show(),
        "alternative": right.show(),
        "actions": right.gaps,
        "end_arm": left.end.arm,
        "end_slot": left.end.slot,
        "end_disc": left.end.disc,
    }


def measure(words: Words, routes: list[Reading], active: list[Reading]) -> tuple[dict, Reading | None]:
    counts = {
        "tested": 1,
        "fixed": int(bool(active)),
        "optional": int(bool(routes)),
        "fixed_unique": int(len(active) == 1),
        "optional_unique": int(len(routes) == 1),
        "added_unique": int(not active and len(routes) == 1),
        "optional_one_input": int(bool(routes) and len({p.letters for p in routes}) == 1),
    }
    if len(active) != 1:
        return counts, None

    known = active[0]
    others = [p for p in routes if p.start == known.start and p != known]
    changed = [p for p in others if p.letters != known.letters]
    equal_sizes = [p for p in changed if p.lengths == known.lengths]
    strong = [p for p in equal_sizes if p.end == known.end]
    one = [p for p in strong if p.gaps.count("C") == 1]
    counts.update(
        other_routes_same_letters_only=int(bool(others) and not changed),
        letter_change=int(bool(changed)),
        same_sizes=int(bool(equal_sizes)),
        same_sizes_end=int(bool(strong)),
        same_sizes_end_one=int(bool(one)),
    )
    return counts, min(strong, key=lambda p: (p.gaps.count("C"), p), default=None)


def survey(src: str, docs: dict[str, Line], other: dict[str, Line], seed: int | None) -> tuple[list[dict], list[dict]]:
    samples = defaultdict(Counter)
    examples = []
    for loc, line in docs.items():
        if seed is not None:
            line = shuffle_line(line, loc, seed)

        scope = "outside" if outside(loc) else "fitting"
        for start, stop, words in excerpts(line):
            routes = list(read(words))
            active = [p for p in routes if "C" not in p.gaps]
            if seed is None:
                assert minimal(words) == len(active), (loc, words, active)
                assert len(routes) == len(set(routes))
                for p in routes:
                    assert emit(p.start, p.groups, p.gaps) == (words, p.end)

            counts, witness = measure(words, routes, active)
            agreed = seed is None and matching(line, other.get(loc), start, stop)
            samples[scope, "all"].update(counts)
            if start == 0 and stop == len(line.words):
                samples[scope, "lines"].update(counts)

            if seed is not None:
                continue

            samples[scope, "pairs" if len(words) == 2 else "longer"].update(counts)
            if agreed:
                samples[scope, "agreed"].update(counts)

            if start == 0:
                samples[scope, "prefixes"].update(counts)

            if witness:
                examples.append(dict(src=src, **record(loc, start, words, active[0], witness, agreed)))

    totals = [
        dict(src=src, order="recorded" if seed is None else str(seed), scope=scope, subset=kind, **tally)
        for (scope, kind), tally in sorted(samples.items())
    ]
    return totals, examples


def save(path: Path, rows: list[dict]) -> None:
    fields = list(dict.fromkeys(key for row in rows for key in row))
    with path.open("w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fields, delimiter="\t", lineterminator="\n", restval=0)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--draws", type=int, default=9, help="Within-line controls per source")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    books = {src: paragraphs(src) for src in ("zl", "it")}
    results, examples = [], []
    for src, alt in (("zl", "it"), ("it", "zl")):
        for seed in (*range(1, args.draws + 1), None):
            rows, hits = survey(src, books[src], books[alt], seed)
            results.extend(rows)
            examples.extend(hits)
            print(src, seed, next(r for r in rows if r["scope"] == "outside" and r["subset"] == "all"), flush=True)

    save(args.out / "spans.tsv", results)
    save(args.out / "witnesses.tsv", examples)


if __name__ == "__main__":
    main()
