"""Reconstruct every literal pair, measure its gap and test permissive spoke constraints."""

import re
import csv
from mixed import body
from common import UNIT
from common import folio
from common import write
from mixed import STARTS
from common import output
from common import latin17
from common import sources
from alphabet import options
from mixed import consistent
from itertools import product
from mixed import check_trace
from functools import lru_cache
from return_reader import NAMES
from return_reader import START

MARK = START % 17
EXTEND = dict(zip("123CEK", ("q", "qo", "qok", "ch", "ee", "ke")))
LEFT = "qokeedy" * 2 + "cheyqokeedyqokedy"
RIGHT = "qokeedy" * 3 + "qoteyqokeeyqokeeyo"


@lru_cache(None)
def source(name):
    language = name.split("_")[0]
    seq = bytes(
        i
        for line in sources.corpora.words(language, tokenizer="model", only=name)
        for w in line
        for i in latin17.fold(w)
    )
    return seq, "".join(NAMES[c] for c in seq)


def text(units):
    return "".join(EXTEND.get(k, k) for k in units)


def gap():
    lines = []
    for reading in ("zl", "it", "remotefox"):
        data = folio("f108v", reading)
        a, b, c = ("".join(w.written for w in data["f108v." + str(k)]) for k in (38, 39, 40))
        start = a.index(LEFT)
        before = c.index(RIGHT)
        assert len(a) - start + len(b) + before == 121
        lines.append(a[start + len(LEFT) :] + b + c[:before])
    assert len(set(lines)) == 1 and len(lines[0]) == 90 and lines[0].count("q") == 1
    return lines[0]


def widths(s):
    """I571 contacts with optional single qo, ee and ke. The gap contains no qok."""
    tokens = UNIT.findall(s)
    assert "".join(tokens) == s and "qok" not in s
    bounds = [set() for _ in range(len(tokens) + 1)]
    bounds[0].add(0)
    for i, unit in enumerate(tokens):
        bounds[i + 1].update(k + 1 for k in bounds[i])
        if i + 1 < len(tokens) and unit + tokens[i + 1] in ("qo", "ee", "ke"):
            bounds[i + 2].update(k + 1 for k in bounds[i])
    return bounds[-1]


def placements(directory):
    with (directory / "mixed_examples.tsv").open() as handle:
        rows = [r for r in csv.DictReader(handle, delimiter="\t") if r["literal"] == "1"]
    for row in rows:
        name = row["book"]
        assert row["mode"] == "source"
        seq, plain = source(name)
        code = row["code"]
        arcs = dict(zip(STARTS, map(int, row["arcs"])))
        x, t = map(int, row["locations"].split()[:2])
        i, j = map(int, row["heads"][:2])
        unit = {k: body(code, k) for k in STARTS}
        word = {k: unit[k] + str(arcs[k]) for k in STARTS}
        p = arcs[j]
        q = arcs[p]
        early = word[i] + unit[arcs[i]]
        triple = word[j] + word[p] + word[q] + "qot"[arcs[q] :]
        found = 0
        for u, v, w in product(STARTS, repeat=3):
            a = x + len(early) + 4
            b = t + len(triple) + 3
            c = b + len(unit[v])
            spots = ((x, i), (t, j), (a, u), (b, v), (c, w))
            aa = early + "Cey" + str(u) + word[u] + "qokedy"[arcs[u] :]
            bb = triple + "ey" + str(v) + unit[v][:-2] + "y" + str(w) + unit[w][:-2] + "yo"
            assert text(str(i) + aa) == LEFT and text(str(j) + bb) == RIGHT
            ok = consistent(seq, [(x, aa), (t, bb)])
            assert check_trace(seq, code, arcs, spots, (3, 3))[1] == ok
            if ok:
                found += 1
                yield {
                    "book": name,
                    "code": code,
                    "arcs": row["arcs"],
                    "heads": "".join(map(str, (i, j, u, v, w))),
                    "x": x,
                    "t": t,
                    "left": plain[x : x + len(aa)],
                    "units_a": aa,
                    "gap": plain[x + len(aa) : t - 1],
                    "last": plain[t - 1],
                    "right": plain[t : t + len(bb)],
                    "units_b": bb,
                }
        assert found


def routes(pair):
    seen = set()
    for msg, units in ((pair["left"], pair["units_a"]), (pair["right"], pair["units_b"])):
        for part in re.finditer(r"\D+\d?", units):
            route = msg[part.start() : part.end()], part.group()
            if route not in seen:
                yield route
                seen.add(route)


@lru_cache(None)
def menus(force):
    """Union at each residue. Ignore all correlations between physical copies."""
    menu = {}
    for off in range(17):
        for i, contacts in enumerate(options(off)):
            if (i + off) % 17 == MARK:
                menu.setdefault((off, "q"), set()).add(i)
                if force:
                    continue
            for _, _, u in contacts:
                if u not in ("q", "a"):
                    menu.setdefault((off, "C" if u == "ch" else u), set()).add(i)
            for u in "EK":
                menu.setdefault((off, u), set()).add(i)
    return {k: tuple(sorted(v)) for k, v in menu.items()}


def spokes(pieces, force):
    """Only enforce the immutable mapping of letters to the 17 spokes."""
    allowed = menus(force)
    letter = {}
    used = set()

    def walk(k, j, state):
        if k == len(pieces):
            return True
        msg, labels = pieces[k]
        if j == len(msg):
            return walk(k + 1, 0, MARK)
        c = msg[j]
        u = "q" if labels[j].isdigit() else labels[j]
        off = (state - home) % 17
        ok = allowed.get((off, u), ())
        if c in letter:
            i = letter[c]
            return i in ok and walk(k, j + 1, (off + i) % 17)
        for i in ok:
            if i in used:
                continue
            used.add(i)
            letter[c] = i
            if walk(k, j + 1, (off + i) % 17):
                return True
            used.remove(i)
            del letter[c]
        return False

    seq = []
    for home in range(17):
        letter.clear()
        used.clear()
        if walk(0, 0, MARK):
            for m, labels in pieces:
                s = MARK
                for c, u in zip(m, labels):
                    s = (s + letter[c] - home) % 17
                    assert (s == MARK) if u.isdigit() else (not force or s != MARK)
            seq.append(home + 1)
    return seq


def ordered(pair):
    rest = list(routes(pair))
    seen = set()
    while rest:
        choice = min(rest, key=lambda p: (len(set(p[0]) - seen), not p[1][-1].isdigit(), len(p[0])))
        rest.remove(choice)
        seen.update(choice[0])
        yield choice


def checks():
    assert widths("keeqo") == {3, 4, 5} and widths("chedaiin") == {4}
    planted = [("sucuse", "keedy1"), ("iuscumf", "okeedy2"), ("ulu", "tey")]
    assert 4 in spokes(planted, True)
    assert not spokes([("ab", "11")], False)
    print("checked planted physical phrase, impossible two zero letters and unit counts", flush=True)


def run(directory):
    checks()
    missing = gap()
    sizes = widths(missing)
    first, rest = missing.split("q")
    print(first, rest, sorted(sizes), flush=True)
    records = []
    for row in placements(directory):
        g = len(row["gap"])
        pieces = list(ordered(row))
        forced = spokes(pieces, True)
        free = spokes(pieces, False)
        assert set(forced) <= set(free)
        row.update(
            distance=row["t"] - row["x"],
            missing=g,
            minimum_four=(len(missing) + 3) // 4,
            unit_min=min(sizes),
            unit_max=max(sizes),
            unit_ok=int(g in sizes),
            free_homes=" ".join(map(str, free)),
            forced_homes=" ".join(map(str, forced)),
        )
        print(row["book"][:12], row["code"], row["arcs"], g, g in sizes, free, forced, flush=True)
        records.append(row)
    write(directory / "gap.tsv", records)


if __name__ == "__main__":
    run(output(__doc__))
