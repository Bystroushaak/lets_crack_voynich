"""
Read whole unbroken ZL and IT agreement lines with the eight minimum discs.
Compare an arbitrary start per row, a common home, and continuing inside a paragraph.
"""

import random
from common import write
from common import output
from gate_four import TOP
from gate_four import use
from common import sources
from gate_copy import SEED
from gate_four import NAMES
from gate_four import starts
from zero_words import split
from typing import NamedTuple
from gate_four import SELECTED
from itertools import pairwise
from collections import Counter
from bodies_next import read_tsv
from gate_four_check import kept
from itertools import combinations
from collections import defaultdict
from gate_four_check import absolute


class Row(NamedTuple):
    page: str
    name: str
    words: tuple[str, ...]
    previous: str
    own: str

    def covered(self):
        return all(split(w.removeprefix("q")) is not None for w in self.words)

    def has_q(self):
        return any(w.startswith("q") for w in self.words)


def collect(reading):
    lines = {}
    previous = {}
    for page in sources.pages(reading, kind="P"):
        if page.name in ("f57v", "f66r", "fRos"):
            continue
        for para in page.paragraphs:
            for a, b in pairwise(para):
                previous[b[0].locus] = a[0].locus
            for row in para:
                assert row[0].locus not in lines
                lines[row[0].locus] = row
    return lines, previous


def joined(row):
    words = tuple(w.written for w in row)
    clear = all(w and "?" not in w for w in words)
    if not clear or any(w.uncertain or len(w.variants) != 1 or w.part != 1 for w in row):
        return ()
    if row[0].before != "|" or any(w.before != " " for w in row[1:]):
        return ()
    return words


def rows():
    z, za = collect("zl")
    t, ta = collect("it")
    own = {r[0].locus: joined(r) for r in sources.lines("remotefox", kind="P", only=frozenset(sources.read_pages()))}
    for name, row in z.items():
        w = joined(row)
        if len(w) < 2 or name not in t or joined(t[name]) != w:
            continue
        prev = za.get(name, "")
        if ta.get(name, "") != prev:
            prev = ""
        yield Row(row[0].page, name, w, prev, "" if name not in own else ("same" if own[name] == w else "other"))


def easy(row, commands):
    return dict(kept(row.words, commands))


def physical(row, commands):
    text = " ".join(row.words)
    return {i: j for i, _, j in starts(text, commands=commands)}


def controls(cards):
    assert TOP == cards[0] and len(set(cards)) == 8
    rng = random.Random(SEED + 512)
    for card in cards:
        for i in range(1, 69):
            a = NAMES[(i - 1) % 17]
            msg = a + " " + "".join(rng.choices(NAMES, k=10))
            ink, j = use(msg, i, commands=card)
            assert absolute(msg, i, card) == (ink, j)
            for s in (ink, "chq " + ink, ink[::-1]):
                r = Row("test", "test", tuple(s.split()), "", "")
                assert easy(r, card) == physical(r, card)
            assert easy(Row("test", "test", tuple(ink.split()), "", ""), card)[i] == j
            assert not easy(Row("test", "test", ("chq",), "", ""), card)


def count_top(items):
    counts = Counter(p for a in items for p in a)
    if not counts:
        return 0, ""
    best = max(counts.values())
    return best, " ".join(str(p) for p in sorted(counts) if counts[p] == best)


def short(seen, maps):
    # A conflict in this search must hold for every common choice of card and top.
    witnesses = []
    for page, rs in seen.items():
        ordered = sorted(rs, key=lambda r: (len(r.words), len("".join(r.words)), r.name))
        for n in (2, 3):
            good = []
            for sample in combinations(ordered, n):
                if not all(all(results[r.name] for results in maps) for r in sample):
                    continue
                if any(set.intersection(*(set(results[r.name]) for r in sample)) for results in maps):
                    continue
                good.append(sample)
            if good:
                best = min(good, key=lambda g: (sum(len(r.words) for r in g), sum(len("".join(r.words)) for r in g)))
                for r in best:
                    witnesses.append(
                        dict(
                            page=page,
                            line=r.name,
                            size=n,
                            words=" ".join(r.words),
                            **{f"card_{j}": " ".join(map(str, results[r.name])) for j, results in enumerate(maps, 1)},
                        )
                    )
                break
    return witnesses


def score(subset, selected, mode, card_id, possible):
    each = Counter()
    sides = defaultdict(list)
    for r in selected:
        a = possible[r.name]
        sides[r.page].append(a)
        each["passed"] += bool(a)
        each["unique"] += len(a) == 1
        each["starts"] += len(a)
    best, where = count_top(possible[r.name] for r in selected)
    per = [(len(a), count_top(a)[0], sum(map(bool, a))) for a in sides.values()]
    return {
        "panel": subset,
        "mode": mode,
        "card": card_id,
        "rows": len(selected),
        "passed": each["passed"],
        "unique": each["unique"],
        "starts": each["starts"],
        "same": best,
        "where": where,
        "by_page": sum(b for _, b, _ in per),
        "pages": len(per),
        "conflict": sum(b < c for _, b, c in per),
    }


def allowed(arcs):
    return " ".join(map(str, arcs))


def run(folder):
    cards = [tuple(r["actions"].split()) for r in read_tsv(folder / "gate_cards.tsv")]
    controls(cards)
    data = list(rows())
    options = [r for r in data if r.covered()]
    lines = {r.name: r for r in options}
    maps = [{r.name: easy(r, card) for r in options} for card in cards]
    fixed = maps[0]
    assert len(lines) == len(options) and lines["f88r.27"].words == tuple(SELECTED.split())
    for r in options:
        assert physical(r, TOP) == fixed[r.name]
    detail = []
    joins = []
    sides = defaultdict(list)
    for r in data:
        if r.covered():
            sides[r.page].append(r)
        starts_here = [m.get(r.name, {}) for m in maps]
        detail.append(
            {
                "page": r.page,
                "line": r.name,
                "previous": r.previous,
                "custom": r.own,
                "has_q": int(r.has_q()),
                "covered": int(r.covered()),
                "cards": sum(map(bool, starts_here)),
                "least": min(map(len, starts_here)),
                "most": max(map(len, starts_here)),
                "top": allowed(starts_here[0]),
                "words": " ".join(r.words),
            }
        )
        if not r.covered() or r.previous not in lines:
            continue
        prev = lines[r.previous]
        for j, (card, m) in enumerate(zip(cards, maps, strict=True), 1):
            a = m[prev.name]
            b = m[r.name]
            good = {p: b[t] for p, t in a.items() if t in b}
            assert dict(kept(prev.words + r.words, card)) == good
            if j == 1 or (not good and a and b):
                combined = r._replace(words=prev.words + r.words)
                assert physical(combined, card) == good
            joins.append(
                {
                    "card": j,
                    "page": r.page,
                    "left": prev.name,
                    "right": r.name,
                    "has_q": int(prev.has_q() or r.has_q()),
                    "apart": int(bool(a and b)),
                    "joined": int(bool(good)),
                    "starts": len(good),
                    "exit": allowed(sorted(set(a.values()))),
                    "entry": allowed(b),
                    "first": " ".join(prev.words),
                    "second": " ".join(r.words),
                }
            )
    clashes = short(sides, maps)
    for x in clashes:
        for m, c in zip(maps, cards, strict=True):
            assert physical(lines[x["line"]], c) == m[x["line"]]
    report = []
    for which in ("main", "f108v", "all"):
        batch = [r for r in data if which == "all" or (r.page == "f108v") == (which == "f108v")]
        print(
            which,
            "complete",
            len(batch),
            "covered",
            sum(r.covered() for r in batch),
            "including q",
            sum(r.covered() and r.has_q() for r in batch),
            flush=True,
        )
        for i, m in enumerate(maps, 1):
            for mode in ("covered", "q", "ordinary"):
                selected = [r for r in batch if r.covered() and (mode == "covered" or (mode == "q") == r.has_q())]
                s = score(which, selected, mode, i, m)
                report.append(s)
                if which == "all" and i == 1:
                    print(s)
    summary = Counter((x["apart"], x["joined"]) for x in joins if x["card"] == 1)
    print("joined", summary, "contradictions", len({x["page"] for x in clashes}))
    write(folder / "gate_rows.tsv", report)
    write(folder / "gate_rows_detail.tsv", detail)
    if joins:
        write(folder / "gate_row_joins.tsv", joins)
    if clashes:
        write(folder / "gate_rows_conflict.tsv", clashes)


if __name__ == "__main__":
    run(output(__doc__))
