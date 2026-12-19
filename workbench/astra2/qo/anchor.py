"""Test what two alternative single contacts ending on the same gallows would permit."""

from common import UNIT
from same import places
from common import folio
from common import steps
from common import write
from common import output
from fourth import verify
from same import examples
from common import samples
from collections import defaultdict

FIXED = {"k": (18, 35), "t": (37,), "p": (38,), "f": (11,), "ch": (39,)}
FIRST = "qokedy qokedy dal qokedy qokedy"
SECOND = "qokedy okedy dal"


def check():
    for reading in ("zl", "it", "remotefox"):
        data = folio("f78r", reading)
        left = data["f78r.7"]
        right = data["f78r.15"]
        assert " ".join(w.written for w in left[2:7]) == FIRST
        assert " ".join(w.written for w in right[2:5]) == SECOND
        assert all(w.before == " " and not w.uncertain for w in left[2:7] + right[2:5])
        between = "".join(w.written for n in range(7, 15) for w in data["f78r." + str(n)])
        start = len("".join(w.written for w in left[:3])) - 3
        stop = len("".join(w.written for w in right[:3])) - 3
        assert len(between) - start + stop == 335
    assert len(list(verify())) == 27
    hits = 0
    for home in range(68):
        for state, row in enumerate(steps(home, 0)[0]):
            assert sorted(row) == list(range(68))
            for positions in FIXED.values():
                inputs = {p % 17 for p, j in enumerate(row) if j + 1 in positions}
                assert inputs == {(positions[0] - 1 + home - state) % 17}
                hits += 1
    assert hits == 68 * 68 * 5
    print("both excerpts, printed escape, all", hits, "start/home/target combinations checked", flush=True)


def previous(word):
    parts = UNIT.findall(word)
    for i in range(len(parts) - 1, -1, -1):
        if parts[i] in FIXED:
            return tuple(parts[i:])
    return ()


def next_mark(site):
    body = UNIT.findall(site.word)
    return body[1] if len(body) > 1 and body[1] in FIXED else None


def counts(items, panel):
    for isolate in ("book", "side", "line"):
        for context in ("previous", "from_reset"):
            for keep in ("whole", "contact"):
                cells = defaultdict(list)
                for s in items:
                    last = previous(s.left[-1])
                    unit = next_mark(s)
                    if not unit or not last:
                        continue
                    a = {"book": "", "side": s.page, "line": s.locus}[isolate]
                    b = s.left[-1] if context == "previous" else last
                    c = s.word if keep == "whole" else unit
                    cells[a, b, c].append(s)
                conflicts = 0
                changes = 0
                comparisons = 0
                pairs = 0
                for rows in cells.values():
                    k = sum(s.mark for s in rows)
                    n = len(rows)
                    conflicts += int(0 < k < n)
                    changes += min(k, n - k)
                    comparisons += k * (n - k)
                    pairs += n * (n - 1) // 2
                yield {
                    "panel": panel,
                    "scope": isolate,
                    "context": context,
                    "end": keep,
                    "events": sum(map(len, cells.values())),
                    "types": len(cells),
                    "mixed": conflicts,
                    "minimum": changes,
                    "opposite": comparisons,
                    "possible": pairs,
                }


def run(directory):
    check()
    rows = []
    local = []
    for name, book in samples():
        raw = list(places(book, "q"))
        rows.extend(counts(raw, name))
        if name == "agreement":
            lookup = {s.where: s for s in raw}
            for p in examples(raw):
                s = lookup[p["short"]]
                if previous(s.left[-1]) and next_mark(s) and p["same_page"]:
                    local.append(dict(**p, reset=previous(s.left[-1])[0], target=next_mark(s)))
    assert any(p["short"] == "f78r.15.4" and p["long"] == "f78r.7.4" for p in local)
    write(directory / "anchor.tsv", rows)
    write(directory / "anchor_examples.tsv", local)


if __name__ == "__main__":
    run(output(__doc__))
