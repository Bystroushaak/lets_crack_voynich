"""
Check whether known actions, exact visible sizes and the final setting suffice.

Inspect every short word under the I594 spelling and compare to the raw
table. Check active and explicitly marked gaps on manuscript spans.
Use same-position agreement only for intervening firm spaces. See
letters_plan.md. The writer is the original I594 implementation.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_plain_gap/letters.py
"""

from __future__ import annotations

import argparse

from box import sources
from motion import HERE
from motion import emit
from motion import read
from survey import Line
from survey import save
from motion import Words
from motion import write
from pathlib import Path
from motion import Reading
from motion import combine
from opposite import TABLE
from motion import contacts
from survey import excerpts
from survey import matching
from transfer import outside
from itertools import product
from survey import paragraphs
from collections import Counter
from itertools import combinations
from collections import defaultdict
from opposite import read as original


def short_words() -> list[str]:
    """With a constant spelling, each row alone is a prefix code."""
    assert all(not a.startswith(b) for row in TABLE for i, a in enumerate(row) for j, b in enumerate(row) if i != j)
    notes = ["Each raw row is prefix-free. The raw qok spelling therefore decodes with a known start."]
    for n in range(1, 5):
        collisions = set()
        for p in range(1, 5):
            seen = {}
            for xs in product(range(1, 18), repeat=n):
                key = emit(p, (xs,), "")
                if key in seen:
                    collisions.add((p, seen[key], xs))
                else:
                    seen[key] = xs

        notes.append(
            f"{n} contacts, {4*17**n} inputs. Repeated start, spelling, size and final state = {len(collisions)}"
        )
        expected = {(3, (1, 6, 12, x), (1, 16, 11, x)) for x in range(1, 18)} if n == 4 else set()
        assert collisions == expected

    for x in range(1, 18):
        for v in range(17):
            assert emit(3, ((1, 6, 12, x),), "", v) == emit(3, ((1, 16, 11, x),), "", v)

    notes.append("P3, 1 6 12 x = 1 16 11 x in output and end setting, all 17 final inputs and phases.")
    return notes


def pairs(paths: list[Reading]) -> list[tuple[Reading, Reading]]:
    return [
        (r, t) for r, t in combinations(paths, 2) if r.start == t.start and r.gaps == t.gaps and r.letters != t.letters
    ]


def strong(a: Reading, b: Reading) -> bool:
    return a.lengths == b.lengths and a.end == b.end


def record(src: str, loc: str, i: int, ws: Words, agree: bool, a: Reading, b: Reading) -> dict:
    assert emit(a.start, a.groups, a.gaps) == emit(b.start, b.groups, b.gaps) == (ws, a.end)
    return {
        "src": src,
        "loc": loc,
        "first": i + 1,
        "last": i + len(ws),
        "firm": int(agree),
        "words": " ".join(ws),
        "start": a.start,
        "actions": a.gaps,
        "a": a.show(),
        "b": b.show(),
        "same_histogram": int(Counter(a.letters) == Counter(b.letters)),
        "arm": a.end.arm,
        "slot": a.end.slot,
        "phase": a.end.disc,
    }


def inspect(src: str, docs: dict[str, Line], alt: dict[str, Line]) -> tuple[list[dict], list[dict]]:
    counts = defaultdict(Counter)
    examples = []
    for loc, line in docs.items():
        scope = "outside" if outside(loc) else "fitting"
        for i, w in enumerate(line.words):
            after = line.words[i + 1][0] if i + 1 < len(line.words) else ""
            candidates = contacts(w, after)
            many = len(candidates) > len({p for p, xs in candidates})
            assert not many or "q" in w
            counts[scope, "word"].update(tested=1, admitted=int(bool(candidates)), letters=int(many))

        for i, j, ws in excerpts(line):
            paths = list(read(ws))
            known = pairs(paths)
            active = [p for p in paths if "C" not in p.gaps]
            disagreements = [pair for pair in known if "C" not in pair[0].gaps]
            firm = matching(line, alt.get(loc), i, j)
            for mode, allowed, changes in (("active", active, disagreements), ("given", paths, known)):
                close = [(r, t) for r, t in changes if strong(r, t)]
                values = {
                    "tested": 1,
                    "admitted": int(bool(allowed)),
                    "letters": int(bool(changes)),
                    "no_q": int(bool(changes) and not any("q" in w for w in ws)),
                    "sizes": int(any(r.lengths == t.lengths for r, t in changes)),
                    "end": int(any(r.end == t.end for r, t in changes)),
                    "sizes_end": int(bool(close)),
                    "firm_sizes_end": int(firm and bool(close)),
                    "histogram": int(any(Counter(r.letters) == Counter(t.letters) for r, t in close)),
                }
                counts[scope, mode].update(values)
                if mode == "given" and close:
                    a, b = min(close, key=lambda k: (k[0].gaps.count("C"), k))
                    examples.append(record(src, loc, i, ws, firm, a, b))

    return [dict(src=src, scope=scope, mode=mode, **v) for (scope, mode), v in sorted(counts.items())], examples


def original_checks(docs: dict[str, Line]) -> tuple[list[str], list[dict]]:
    notes = []
    cells = []
    relations = set()
    for loc, i, j, gaps, goal in (
        ("f108r.7", 3, 9, "AAAAAA", 6),
        ("f108r.8", 7, 9, "AA", 2),
        ("f58v.23", 7, 8, "C", 0),
    ):
        ws = docs[loc].words[i - 1 : j]
        n = original(ws, narrow=True)[0]
        all_paths = list(read(ws))
        assert n == sum("C" not in r.gaps for r in all_paths) == goal
        paths = [r for r in all_paths if r.gaps == gaps and r.start == 3]
        a, b = next((r, t) for r, t in pairs(paths) if strong(r, t))
        phases = []
        for v in range(17):
            alternatives = [r for r in read(ws, v, 3) if r.gaps == gaps]
            if any(strong(r, t) for r, t in pairs(alternatives)):
                phases.append(v)

        notes.append(
            f"{loc} words {i}-{j}, {' '.join(ws)}. {n} active paths. P3 and {gaps}, collision at phases {phases}."
        )
        for label, r in (("a", a), ("b", b)):
            blocks = combine(r.groups, r.gaps)
            trace = iter(c for row in write(r.start, blocks, narrow=True) for c in row)
            for k, (w, xs) in enumerate(zip(ws, r.groups, strict=True), i):
                row = [next(trace) for _ in xs]
                assert "".join(c[3] for c in row) == w
                cells.append(
                    {
                        "loc": loc,
                        "path": label,
                        "pos": k,
                        "word": w,
                        "slots": " ".join(map(str, xs)),
                        "arms": " ".join(str(c[0]) for c in row),
                        "pieces": " ".join(c[3] for c in row),
                        "marks": " ".join(str(c[2]) for c in row),
                    }
                )

        if loc.startswith("f108r."):
            relations.update(equalities(a, b))

    assert relations == {(11, 6), (13, 12)}
    shifts = [(a, b) for a, b in product((1, -1), range(17)) if all((a * x + b - y) % 17 == 0 for x, y in relations)]
    assert not shifts
    notes.append(
        "P1 to P4, required equalities 11 to 6 and 13 to 12. None of the 34 rotations and reflections meets both."
    )
    after = docs["f108r.7"].words[2:10]
    assert original(after, narrow=True)[0] == 0
    notes.append("Adding chkaiin at f108r.7.10 gives zero active readings at the same initial phase.")
    return notes, cells


def equalities(a: Reading, b: Reading) -> set[tuple[int, int]]:
    """Slot correspondences necessary for the two readings to give identical letters."""
    same = set()
    for left, right in zip(write(a.start, a.groups, narrow=True), write(b.start, b.groups, narrow=True), strict=True):
        for x, y in zip(left, right, strict=True):
            if (x[0], y[0]) == (1, 4):
                same.add((x[1], y[1]))
            if (x[0], y[0]) == (4, 1):
                same.add((y[1], x[1]))
    return same


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    notes = short_words()
    docs = {s: paragraphs(s) for s in ("zl", "it")}
    observations, hits = [], []
    for s, t in (("zl", "it"), ("it", "zl")):
        results, examples = inspect(s, docs[s], docs[t])
        observations.extend(results)
        hits.extend(examples)
        count = sum("qokya" in w.written for line in sources.pages(reading=s).lines() for w in line)
        notes.append(f"{s} words containing qokya across all line types = {count}")

    checks, trace = original_checks(docs["zl"])
    notes.extend(checks)
    save(args.out / "letters.tsv", observations)
    save(args.out / "same_actions.tsv", hits)
    save(args.out / "replay.tsv", trace)
    (args.out / "letters.txt").write_text("\n".join(notes) + "\n")
    print(*notes, sep="\n")


if __name__ == "__main__":
    main()
