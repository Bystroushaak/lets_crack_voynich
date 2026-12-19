"""Physically replay a third q cut by marking only two of the four copies of b."""

from forced_k import W
from common import folio
from common import steps
from common import write
from common import output
from audit78 import replay
from common import samples
from forced_k import FIRST
from audit78 import details
from audit_card import Card
from audit_card import HOME
from common import capacity
from forced_k import SECOND
from audit_card import NAMES
from audit78 import positives
from itertools import product
from audit_card import validate
from collections import Counter

FACES = {1: "q", 2: "qo", 3: "qok"}
BASE = (1, 1, 1, 1)
TRIAL = (3, 2, 1, 1)
REPEATED = FIRST + " qoty"
MORE = (
    ("f80v", 8, 5, "sheol " + REPEATED + " dy"),
    ("f50r", 5, 3, FIRST + " okar ar y qokchdy"),
    ("f107v", 18, 2, "qokchey qekchdy"),
    ("f107v", 38, 3, "qokchey qokaiin"),
    ("f115v", 2, 9, "okchdy qokam"),
    ("f78r", 15, 2, SECOND + " okedy dal"),
    ("f75v", 7, 1, W + " qokal"),
    ("f66v", 8, 3, W + " qokol"),
    ("f66r", 54, 1, "qokeeody qokeody qokeody qokar"),
)
POOL = (
    FIRST,
    SECOND,
    REPEATED,
    REPEATED + " dy",
    "sheol " + REPEATED,
    "sheol " + REPEATED + " dy",
    FIRST + " okar",
    FIRST + " okar ar",
    *(s for _, _, _, s in MORE[1:]),
)


class Extension(Card):
    def __init__(self, card, cuts, other=None):
        self.cuts = cuts
        self.other = other or {}
        super().__init__(card.key, card.base, card.edits)

    def move(self, s, c):
        p, j, r, w = super().move(s, c)
        if j == 53:
            assert r == 1 and w in ("q", "qo")
            if c == "b":
                assert p % 17 == 13
                w = FACES[self.cuts[(p - 1) // 17]]
            if p in self.other:
                w = FACES[self.other[p]]
        return p, j, r, w


def begins(card, text):
    raw = text.replace(" ", "")
    return [s for s in range(1, 69) if card.decode(s, raw) is not None]


def verify(card, moves):
    for m in moves:
        assert card.move(m["before"], m["letter"]) == (m["spoke"], m["after"], m["ring"], m["mark"])
    for s, c in product(range(1, 69), NAMES):
        text, j = card.encode(s, c)
        p, k, r, w = card.move(s, c)
        assert k == j and w == text and card.decode(s, text) == (c, j)
        assert steps(HOME - 1, 0)[0][s - 1][p - 1] == j - 1
        if w.startswith("q"):
            assert r == 1 and j == 53
            details(s, c, p, HOME, w, j)


def verify_words():
    for reading in ("zl", "it", "remotefox"):
        for page, n, i, text in MORE:
            row = folio(page, reading)[f"{page}.{n}"]
            got = " ".join(x.written for x in row[i - 1 : i - 1 + len(text.split())])
            assert got == text, (reading, page, n, got, text)


def trace(card, s, text):
    for i, w in enumerate(text.split()):
        msg, finish = card.decode(s, w)
        assert card.encode(s, msg) == (w, finish)
        for a in msg:
            p, j, _r, u = card.move(s, a)
            yield dict(word=i + 1, text=w, **details(s, a, p, HOME, u, j))
            s = j
        assert s == finish


def neighbours(card, words):
    """Test readout both with and without requiring alignment of printed spaces."""
    text = "".join(words)
    for start in range(1, 69):
        v = card.decode(start, text)
        if not v:
            continue
        msg, end = v
        assert card.encode(start, msg) == (text, end)
        state = start
        clear = []
        for w in words:
            hit = card.decode(state, w)
            if hit is None:
                break
            clear.append(hit[0])
            state = hit[1]
        yield {
            "start": start,
            "whole": int(len(clear) == len(words)),
            "decoded": " ".join(clear),
            "plain": msg,
            "end": end,
        }


def panel():
    book = next(b for n, b in samples() if n == "agreement")
    for group in capacity.runs(book):
        for i, v in enumerate(group[:-1]):
            if not v["word"].startswith("qok"):
                continue
            for n in (2, 3):
                if i + n > len(group):
                    break
                msg = " ".join(t["word"] for t in group[i : i + n])
                yield v["page"], v["locus"], n, msg


def label(cuts):
    return "".join(map(str, cuts))


def possibilities(card, items):
    words = {w for *_, w in items}
    passing = {w: bool(begins(card, w)) for w in words}
    for scope in ("all", "other", "qokchdy"):
        for n in (2, 3):
            rows = [
                w
                for p, l, m, w in items
                if m == n
                and (
                    scope == "all"
                    or (scope == "other" and p not in {x[0] for x in MORE} and not w.startswith(W + " "))
                    or (scope == "qokchdy" and w.startswith(W + " "))
                )
            ]
            yield {
                "scope": scope,
                "width": n,
                "sites": len(rows),
                "passed": sum(passing[w] for w in rows),
                "unique": len(set(rows)),
                "types_read": sum(passing[w] for w in set(rows)),
            }


def run(directory):
    verify_words()
    record = positives(directory)[1]
    moves = list(replay(record))
    base = Card.load(directory)
    chosen = Extension(base, TRIAL)
    assert Extension(base, BASE).rows == base.rows
    table = []
    for cuts in product((1, 2, 3), repeat=3):
        case = cuts + (1,)
        card = Extension(base, case)
        verify(card, moves)
        for text in dict.fromkeys(POOL):
            valid = list(neighbours(card, text.split()))
            ids = [v["start"] for v in valid if v["whole"]]
            table.append(
                {
                    "cuts": label(case),
                    "edits": sum(v != 1 for v in case),
                    "text": text,
                    "joined": len(valid),
                    "split": len(ids),
                    "starts": " ".join(map(str, ids)),
                    "sample": valid[0]["decoded"] if ids else "",
                }
            )
    write(directory / "third_cut.tsv", table)
    for t in dict.fromkeys(POOL):
        entries = [r for r in table if r["text"] == t and r["split"]]
        costs = Counter(r["edits"] for r in entries)
        here = [(r["starts"], r["sample"]) for r in entries if r["cuts"] == label(TRIAL)]
        print(t, costs, here, flush=True)
    lengths = [r["edits"] for r in table if r["text"] == REPEATED and r["split"]]
    assert min(lengths) == 2
    for c in set(NAMES) - {"a", "n", "r", "t", "b"}:
        other = {p: 3 for p in range(base.key[c], 69, 17)}
        variant = Extension(base, BASE, other)
        verify(variant, moves)
        assert not begins(variant, REPEATED)
    validate(chosen, record, moves)
    trail = list(trace(chosen, 46, REPEATED))
    write(directory / "third_trace.tsv", trail)
    assert [(v["before"], v["letter"], v["spoke"], v["mark"]) for v in trail if v["after"] == 53] == [
        (46, "b", 13, "qok"),
        (29, "b", 30, "qo"),
        (63, "b", 64, "q"),
    ]
    items = list(panel())
    coverage = []
    for case in (BASE, TRIAL, (3, 1, 2, 1), (2, 3, 1, 1), (2, 1, 3, 1), (1, 3, 2, 1), (1, 2, 3, 1)):
        card = Extension(base, case)
        coverage.extend(dict(cuts=label(case), **r) for r in possibilities(card, items))
    write(directory / "third_coverage.tsv", coverage)


if __name__ == "__main__":
    run(output(__doc__))
