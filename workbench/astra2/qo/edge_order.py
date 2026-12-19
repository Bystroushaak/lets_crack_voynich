"""Check the locations of admissible transitions, even granting every line start."""

import numpy as np
from kq import A
from kq import K
from kq import keys
from kq import walk
from kq import NAMES
from edge import spans
from edge import upper
from kq import alphabet
from kq import original
from kq import sequence
from common import write
from kq import positions
from kq import positives
from common import output
from common import sources
from itertools import groupby
from itertools import product

PAGES = ("f75r", "f78r", "f108v", "f77r", "f115r")
E = NAMES.index("e")


def marks(word_rows, first):
    taken = set()
    for r in word_rows:
        if r["visible"] == "?":
            yield "?"
            continue
        free = first and r["locus"] not in taken
        taken.add(r["locus"])
        yield "." if free or r["kind"] != "excluded" else "-"


def page_name(r):
    return r["locus"].split(".")[0]


def pattern(rows, first=False, free=True):
    p = "".join(marks(rows, first))
    if free:
        p = p.lstrip("?")
        if p:
            p = "." + p[1:]
    return p


def allowed(bits, index):
    n = len(bits)
    assert 0 <= index <= n
    eligible = int.from_bytes(np.packbits(~bits[::-1], bitorder="little"), "little") << 1
    return eligible, (1 << (n + 1)) - 2 if not index else 1 << (n - index)


def prefix(p, good, live):
    """Bit zero means that the entire source has been consumed."""
    for i, c in enumerate(p):
        if c == "-":
            live = (live & good) >> 1
        elif c == "?":
            live |= live >> 1
        else:
            live >>= 1
        if not live:
            return i
    return len(p)


def naive(p, bits, starts):
    def visit(i, j):
        if i == len(p):
            return i
        best = i
        if p[i] == "?":
            best = max(best, visit(i + 1, j))
        if j < len(bits) and (p[i] != "-" or not bits[j]):
            best = max(best, visit(i + 1, j + 1))
        return best

    return max(visit(0, b) for b in starts)


def checks():
    for n in range(1, 5):
        for v in product((False, True), repeat=n):
            bits = np.array(v)
            for x in product("?-.", repeat=4):
                p = "".join(x)
                for j in (0, 1, n):
                    exact = naive(p, bits, range(n) if not j else (j,))
                    assert exact == prefix(p, *allowed(bits, j))
    rng = np.random.default_rng(10878)
    for _ in range(120):
        bits = rng.integers(2, size=190).astype(bool)
        planted = "".join("." if f else "-" for f in bits)
        assert prefix(planted, *allowed(bits, 0)) == len(bits)
        assert prefix("?" + planted, *allowed(bits, 0)) == len(bits) + 1
        perturbed = planted.replace(".", "-", 1)
        assert prefix(perturbed, *allowed(bits, 0)) < len(bits)
    print("Short literal placements, 120 plants and disrupted controls passed.", flush=True)


def schedule():
    tasks = {}
    pages = {}
    anchored = {}
    for name in ("zl", "it"):
        src = sources.pages(reading=name, kind="P")
        print(sources.banner(src), flush=True)
        for level in ("picture", "side"):
            raw = [r for g in spans(name, level, src) for r in upper(g, K)]
            if level == "picture":
                for first in (False, True):
                    for page in ("book", *PAGES):
                        if first and page != "book":
                            continue
                        k = 0 if page == "book" else next(i for i, v in enumerate(raw) if page_name(v) == page)
                        group = raw[k:]
                        while group[0]["visible"] == "?":
                            group = group[1:]
                        tasks[name, "first" if first else level, page] = group
            for page, grp in groupby(raw, key=page_name):
                records = list(grp)
                pages[name, level, page] = records
                if page == "f78r":
                    for line in (7, 15):
                        where = next(
                            i for i, r in enumerate(records) if r["locus"] == f"f78r.{line}" and r["visible"] == "q"
                        )
                        before = pattern(records[:where], free=False)[::-1]
                        after = pattern(records[where + 1 :], free=False)
                        anchored[name, level, line] = (before, after)
    return tasks, pages, anchored


def landed(pattern_text, bits):
    if not len(bits):
        return 0
    return prefix(pattern_text, allowed(bits, 0)[0], 1 << len(bits))


def anchor_record(conditions, data, record, sums, id_):
    for line in (7, 15):
        first = positions(record, line)[0]
        residue = sums[first]
        ids = np.flatnonzero(sums == residue)
        i = int(np.searchsorted(ids, first))
        assert ids[i] == first
        events = data[ids] == E
        assert not events[i]
        for (r, level, num), (left, right) in conditions.items():
            if num != line:
                continue
            n = len(left)
            m = len(right)
            a = landed(left, events[i - 1 : i - 1 - n : -1])
            b = landed(right, events[i + 1 : i + 1 + m])
            yield {
                "reading": r,
                "edge": level,
                "line": line,
                "id": id_,
                "source": first,
                "phase": int((2 - residue) % 17) or 17,
                "need_left": n,
                "need_right": m,
                "got_left": a,
                "got_right": b,
                "full": int(a == n and b == m),
            }


def best_for_all(table, data, record, tasks, pages, anchored):
    planned = {k: pattern(rows, k[1] == "first") for k, rows in tasks.items()}
    active = {k: pattern(rows) for k, rows in pages.items()}
    passed = {}
    maxima = {}
    blank = (0, 0, 0, 0, 0)
    anchor = []
    for id_, key in enumerate(table, 1):
        states = walk(data, alphabet(key))
        anchor.extend(anchor_record(anchored, data, record, states, id_))
        for residue in range(17):
            start = (2 - residue) % 17 or 17
            at = np.flatnonzero(states == residue)
            events = data[at] == E
            slots = np.flatnonzero(events)
            stops = np.r_[-1, slots, len(events)]
            widths = np.diff(stops)
            widths[0] -= 1
            j = int(np.argmax(widths))
            length = int(widths[j])
            lo = max(0, int(stops[j]))
            assert not events[lo + 1 : lo + length].any()
            blank = max(blank, (length, id_, start, int(at[lo]), int(at[lo + length - 1])))
            good, live = allowed(events, 0)
            for name, p in planned.items():
                score = prefix(p, good, live)
                if name not in maxima or score > maxima[name][0]:
                    maxima[name] = (score, id_, start)
            if active:
                for name, p in tuple(active.items()):
                    if prefix(p, good, live) == len(p):
                        passed[name] = id_, start
                        del active[name]
    return maxima, blank, passed, anchor


def run(directory):
    checks()
    tasks, pages, anchors = schedule()
    record = positives(directory)[1]
    table = list(keys(record))
    data = sequence(original(A))
    maxima, blank, passed, conditions = best_for_all(table, data, record, tasks, pages, anchors)
    results = []
    for (name, level, page), rows in tasks.items():
        score, id_, start = maxima[name, level, page]
        text = pattern(rows, level == "first")
        assert len(text) == len(rows)
        results.append(
            {
                "reading": name,
                "edge": level,
                "page": page,
                "id": id_,
                "phase": start,
                "matched": score,
                "visible": score - text[:score].count("?"),
                "fail": rows[score]["locus"] if score < len(text) else "",
                "slot": rows[score]["word"] if score < len(text) else "",
                "pattern": text[: score + 1],
            }
        )
        print(name, level, page, score, results[-1]["visible"], results[-1]["fail"], flush=True)
    write(directory / "edge_order.tsv", results)
    sites = []
    for k, rows in pages.items():
        name, level, page = k
        n = pattern(rows)
        id_, phase = passed.get(k, (0, 0))
        sites.append(
            {
                "reading": name,
                "edge": level,
                "page": page,
                "visible": n.count(".") + n.count("-"),
                "optional": n.count("?"),
                "id": id_,
                "phase": phase,
                "mask": n,
            }
        )
    print("unreachable sides", [v for v in sites if not v["id"]], flush=True)
    write(directory / "edge_sides.tsv", sites)
    write(directory / "edge_anchor.tsv", conditions)
    report = []
    for k, (left, right) in anchors.items():
        rows = [r for r in conditions if (r["reading"], r["edge"], r["line"]) == k]
        report.append(
            {
                "reading": k[0],
                "edge": k[1],
                "line": k[2],
                "before": left[::-1],
                "after": right,
                "total": len(rows),
                "left": sum(r["got_left"] == len(left) for r in rows),
                "right": sum(r["got_right"] == len(right) for r in rows),
                "complete": sum(r["full"] for r in rows),
                "best": max(r["got_left"] + r["got_right"] for r in rows),
            }
        )
    write(directory / "edge_around.tsv", report)
    for r in report:
        print(r, flush=True)
    print("longest with no interior KQ", blank, flush=True)
    write(directory / "edge_longest.tsv", [dict(zip(("q", "id", "phase", "first", "last"), blank, strict=True))])


if __name__ == "__main__":
    run(output(__doc__))
