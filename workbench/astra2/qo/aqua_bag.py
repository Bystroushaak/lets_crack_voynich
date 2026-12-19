"""
Look for a shared dictionary for all three pairs, with a duplicated letter in each long form.
"""

import numpy as np
from common import write
from pathlib import Path
from common import output
from common import sources
from look_source import SEED
from itertools import product
from look_source import corpus
from collections import Counter
from look_source import LETTERS
from bodies_next import read_tsv
from look_source import LANGUAGES
from collections import defaultdict

LABELS = ("k", "t", "ch")
FIELDS = ("start", "schedule", "offset", "direction", "tenths")
Cell = tuple[str, str]
Term = tuple[tuple[Cell, ...], int]
Shape = tuple[Term, ...]


def layout(r: dict, marker: bool, local: bool) -> Shape:
    out = []
    for family in LABELS:
        code = r[family]
        skip = int(marker and r[family + "_first"].startswith("q"))
        start = int(r[family + "_index"]) - skip
        cells = tuple((code[i] if local else "-", code[i + 1]) for i in range(skip * 2, len(code), 2))
        assert start >= 0 and len(cells) > start + 1 and len(cells) <= 5
        out.append((cells, start))
    assert len({c[i:] for c, i in out}) == 1
    return tuple(out)


def doubled(t: str, i: int) -> str:
    return t[: i + 1] + t[i:]


def stamp(cells: tuple[Cell, ...], token: str, prior: dict) -> dict | None:
    mapping = prior.copy()
    for (p, x), letter in zip(cells, token, strict=True):
        if mapping.setdefault((p, x, 0), letter) != letter or mapping.setdefault((p, letter, 1), x) != x:
            return None
    return mapping


def index(words: Counter[str], sizes: set[tuple[int, int]]) -> dict:
    possible = {k: defaultdict(list) for k in sorted(sizes)}
    for t in words:
        for i in range(len(t) - 1):
            tag = len(t) - 1, i
            if t[i] != t[i + 1] or tag not in possible:
                continue
            u = t[:i] + t[i + 1 :]
            if u in words:
                possible[tag][u[i:]].append(u)
    for (size, i), parts in possible.items():
        for ends in parts.values():
            ends.sort(key=lambda t: (-min(words[t], words[doubled(t, i)]), t))
    return possible


def first(pattern: Shape, lookup: dict) -> tuple[str, ...]:
    """The common end is fixed. Explore every possible first word, then the second and the third."""
    lists = [lookup[len(c), i] for c, i in pattern]
    common = set.intersection(*(set(d) for d in lists))
    order = sorted(range(3), key=lambda j: sum(len(lists[j][s]) for s in common))

    def visit(step: int, previous: dict, words: dict) -> dict:
        if step == 3:
            return words
        j = order[step]
        for word in lists[j][end]:
            assignment = stamp(pattern[j][0], word, previous)
            if assignment is None:
                continue
            answer = visit(step + 1, assignment, {**words, j: word})
            if answer:
                return answer
        return {}

    for end in sorted(common):
        chosen = visit(0, {}, {})
        if chosen:
            return tuple(w for j, (c, i) in enumerate(pattern) for w in (chosen[j], doubled(chosen[j], i)))
    return ()


def verify(pattern: Shape, examples: tuple[str, ...], words: Counter[str]) -> None:
    circles = defaultdict(set)
    assert len(examples) == 6 and all(w in words for w in examples)
    for j, (cells, i) in enumerate(pattern):
        a, b = examples[2 * j : 2 * j + 2]
        assert a[:i] + a[i] + a[i:] == b
        for (p, x), t in zip(cells, a, strict=True):
            circles[p].add((x, t))
    for pairs in circles.values():
        assert len(pairs) == len({x for x, t in pairs}) == len({t for x, t in pairs})


def tests(shapes: set[Shape], sizes: set) -> None:
    rng = np.random.default_rng(SEED + 156)
    for pattern in sorted(shapes):
        names = {p: rng.permutation(list(LETTERS)).tolist() for p in "-1234"}
        chosen = Counter()
        for cells, i in pattern:
            base = "".join(names[p][ord(x) - 97] for p, x in cells)
            chosen[base] += 1
            chosen[doubled(base, i)] += 1
        found = first(pattern, index(chosen, sizes))
        verify(pattern, found, chosen)
        broken = Counter({t: n for t, n in chosen.items() if len(t) < max(map(len, chosen))})
        assert not first(pattern, index(broken, sizes))
    print("Physical joint assignments, plants and damaged words agree", len(shapes), flush=True)


def run(folder: Path) -> None:
    rows = list(read_tsv(folder / "aqua_paths.tsv"))
    assert len(rows) == 93
    tags = {(m, l): [layout(r, m, l) for r in rows] for m, l in product((False, True), repeat=2)}
    shapes = {s for values in tags.values() for s in values}
    sizes = {(len(c), i) for s in shapes for c, i in s}
    tests(shapes, sizes)
    records = []
    examples = []

    def evaluate(book, sample, words, raw):
        lookup = index(words, sizes)
        hits = {s: first(s, lookup) for s in sorted(shapes)}
        for s, forms in hits.items():
            if forms:
                verify(s, forms, words)
        for (marker, local), patterns in tags.items():
            found = set()
            for j, s in enumerate(patterns):
                if not hits[s]:
                    continue
                geom = " ".join(rows[j][k] for k in FIELDS)
                found.add(geom)
                if sample == "ordered":
                    examples.append(
                        {
                            "book": book,
                            "header": int(marker),
                            "separate": int(local),
                            "setting": geom,
                            "trace": j + 1,
                            "folded": " ".join(hits[s]),
                            "raw": " ".join(raw[w].most_common(1)[0][0] for w in hits[s]) if raw else "-",
                            "counts": " ".join(str(words[t]) for t in hits[s]),
                        }
                    )
            records.append(
                {
                    "book": book,
                    "sample": sample,
                    "header": int(marker),
                    "separate": int(local),
                    "settings": len(found),
                    "paths": sum(bool(hits[s]) for s in patterns),
                }
            )

    combined = defaultdict(Counter)
    rng = np.random.default_rng(SEED)
    for lang in LANGUAGES:
        for b in sources.corpora.texts(lang):
            for name, words, raw, _, _ in corpus(lang, b.name, rng):
                combined[name].update(words)
                evaluate(b.name, name, words, raw)
    for name, c in combined.items():
        evaluate("pooled", name, c, {})
    write(folder / "aqua_angles.tsv", records)
    if examples:
        write(folder / "aqua_angle_hits.tsv", examples)
    for name in sorted(combined):
        for marker, local in tags:
            selected = [r for r in records if r["sample"] == name and r["header"] == marker and r["separate"] == local]
            print(
                name,
                marker,
                local,
                "books",
                sum(r["settings"] > 0 for r in selected[:-1]),
                "pooled",
                selected[-1]["settings"],
                flush=True,
            )


if __name__ == "__main__":
    run(output(__doc__))
