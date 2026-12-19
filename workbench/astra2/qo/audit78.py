"""Check both f78r witnesses independently and enumerate all necessary wheel residues."""

import csv
from gap import source
from common import WHEEL
from common import folio
from common import steps
from common import write
from common import output
from itertools import chain
from steps_fast import KINDS
from steps_fast import verify
from mixed_k_check import LEFT
from steps_fast import program
from functools import lru_cache
from mixed_k_check import RIGHT
from return_reader import NAMES
from anchor_spokes import PIECES
from anchor_spokes import family

BASE = {"K": 18, "Q": 53}
LINES = ((7, "top", "msg7", "x", "before_7"), (15, "bottom", "msg15", "y", "before_15"))
TEXT = {7: "qokal otedy " + LEFT[10:16] + " qokedy dal qokedy qokedy", 15: "qokchdy qokedy okedy dal"}
assert TEXT[7].replace(" ", "") == LEFT and TEXT[15].replace(" ", "") == RIGHT


def positives(directory):
    with (directory / "mixed_k_cases.tsv").open() as handle:
        return [r for r in csv.DictReader(handle, delimiter="\t") if int(r["home"])]


def routes(row, line):
    _, k, m, _, _ = next(r for r in LINES if r[0] == line)
    first = "Q"
    for raw, msg in zip(row[k].split(), row[m].split(), strict=True):
        labels = tuple(raw.split("/"))
        yield first, msg, labels
        first = family(labels[-1])


def program_for(row):
    return tuple(chain.from_iterable(routes(row, n) for n, *_ in LINES))


@lru_cache(None)
def original(book):
    return source(book)[1]


def positions(row, n):
    _, _, m, pos, before = next(r for r in LINES if r[0] == n)
    at = int(row[pos]) - int(row[before]) - int(row["dims"][0]) - 1
    end = at + 1 + len(row[m].replace(" ", ""))
    return at, end


def missing(digits):
    return sorted(set(range(1, 18)) - set(digits.values()))


def sample_key(row):
    digits = dict(zip(NAMES, map(int, row["input"].split()), strict=True))
    for c, num in zip([c for c in digits if not digits[c]], missing(digits), strict=True):
        digits[c] = num
    assert sorted(digits.values()) == list(range(1, 18))
    return digits


def pointing(before, p, h):
    return 1 + steps(h - 1, 0)[0][before - 1][p - 1]


def details(before, c, p, h, label, after):
    assert pointing(before, p, h) == after == (before + p - h - 1) % 68 + 1
    for ring, j in ((1, after), (3, p), (4, p)):
        if (ring, j - 1) not in PIECES[label]:
            continue
        a = WHEEL.on_spoke(j - 1)[ring]
        text = "".join(a.signs)
        i = len("".join(a.signs[: a.under]))
        assert text[i : i + len(label)] == label
        marked = text[:i] + "[" + label + "]" + text[i + len(label) :]
        return {
            "before": before,
            "letter": c,
            "spoke": p,
            "ring": ring,
            "index": j,
            "item": marked,
            "mark": label,
            "after": after,
        }
    raise AssertionError((before, c, p, h, label, after))


def replay(row):
    h = int(row["home"])
    key = sample_key(row)
    states = list(map(int, row["trace"].split()))
    seq = original(row["book"])
    paths = program_for(row)
    nodes, _edges, seen = program(paths)
    assert len(states) == nodes
    verify(h, paths, [i - 1 for i in key.values()] + [n - 1 for n in states], seen, bool(int(row["forced_home"])))
    for n, *_ in LINES:
        at, end = positions(row, n)
        marker = "qo" if row["dims"][0] == "1" else "q"
        first = seq[at]
        before = (53 + h - key[first] - 1) % 68 + 1
        moves = [details(before, first, key[first], h, marker, 53)]
        state = 53
        for start, msg, labels in routes(row, n):
            assert state == BASE[start]
            node = {"K": 0, "Q": 1}[start]
            for c, u in zip(msg, labels, strict=True):
                node = seen[node, u]
                after = states[node]
                p = (after - state + h - 1) % 68 + 1
                assert (p - key[c]) % 17 == 0
                moves.append(details(state, c, p, h, u, after))
                state = after
        assert seq[at:end] == "".join(m["letter"] for m in moves)
        assert "".join(m["mark"] for m in moves) == TEXT[n].replace(" ", "")
        words = TEXT[n].split()
        w = 0
        remaining = words[0]
        for j, m in enumerate(moves):
            if not remaining:
                w += 1
                remaining = words[w]
            assert remaining.startswith(m["mark"])
            remaining = remaining[len(m["mark"]) :]
            yield dict(line=n, word=w + 1 + (n == 15), step=j + 1, source=at + j, **m)
        assert not remaining and w + 1 == len(words)


def lead(u):
    return u[:2] if u.startswith(("ch", "sh")) else u[0]


def round_trip(moves):
    """Use only the current outer position and the next visible sign for the inverse."""
    direct = {}
    inverse = {}
    for m in moves:
        s, c, u, p, j = [m[k] for k in ("before", "letter", "mark", "spoke", "after")]
        assert direct.setdefault((s, c), (u, p, j)) == (u, p, j)
        assert inverse.setdefault((s, lead(u)), (c, u, p, j)) == (c, u, p, j)
    for n, *_ in LINES:
        trace = [m for m in moves if m["line"] == n]
        s = trace[0]["before"]
        msg = "".join(m["letter"] for m in trace)
        written = ""
        for c in msg:
            u, p, s = direct[s, c]
            written += u
        assert written == TEXT[n].replace(" ", "")
        s = trace[0]["before"]
        read = ""
        while written:
            c, u, p, s = inverse[s, lead(written)]
            read += c
            assert written.startswith(u)
            written = written[len(u) :]
        assert read == msg
    return direct, inverse


@lru_cache(None)
def allowed(u, h):
    """Enumerate local triples of residues directly. A residue denotes a spoke minus one."""
    out = set()
    for ring, j in PIECES[u]:
        if family(u) in BASE and (ring != 1 or j + 1 != BASE[family(u)]):
            continue
        for a in range(17):
            b = (j if ring == 1 else a + j - h) % 17
            out.add((a, b, (b - a) % 17))
    return tuple(sorted(out))


def assignments(paths, h, force):
    """Project to 17 places. Independently enumerate a superset of all physical rows."""
    nodes, edges, _ = program(paths)
    active = sorted({int(t[2]) for t in edges})
    tests = []
    for a, b, i, u, _ in edges:
        tests.append(((int(a), int(b), nodes + int(i)), allowed(KINDS[u], h)))
    whole = set(range(17))
    base = [{0}, {1}] + [whole - {0, 1} if force else whole for _ in range(nodes - 2)] + [whole] * 17

    def visit(dom):
        changed = True
        while changed:
            changed = False
            singles = [next(iter(dom[i + nodes])) for i in active if len(dom[i + nodes]) == 1]
            if len(set(singles)) != len(singles):
                return
            used = set(singles)
            for i in active:
                j = nodes + i
                if len(dom[j]) > 1 and (dom[j] & used):
                    dom[j] = dom[j] - used
                    changed = True
                    if not dom[j]:
                        return
            for (a, b, i), triples in tests:
                aa, bb, ii = dom[a], dom[b], dom[i]
                keep = [t for t in triples if t[0] in aa and t[1] in bb and t[2] in ii]
                if not keep:
                    return
                for j, col in zip((a, b, i), zip(*keep)):
                    choices = set(col)
                    if dom[j] != choices:
                        dom[j] = choices
                        changed = True
        free = [i + nodes for i in active if len(dom[i + nodes]) > 1]
        if free:
            i = min(free, key=lambda j: len(dom[j]))
            for v in sorted(dom[i]):
                temp = dom.copy()
                temp[i] = {v}
                yield from visit(temp)
            return
        assert all(len(s) == 1 for s in dom[:nodes])
        digits = {NAMES[i]: (next(iter(dom[i + nodes])) + h) % 17 + 1 for i in active}
        yield digits, tuple(next(iter(t)) for t in dom[:nodes])

    yield from visit(base)


def solutions(row, force):
    paths = program_for(row)
    for h in range(17):
        for key, states in assignments(paths, h, force):
            yield h + 1, key, states


def verify_pages():
    for reading in ("zl", "it", "remotefox"):
        data = folio("f78r", reading)
        for n, i, j in ((7, 0, 7), (15, 1, 5)):
            line = data[f"f78r.{n}"]
            assert " ".join(w.written for w in line[i:j]) == TEXT[n]
            assert " ".join(w.written for w in line[j:]) in (("s ?am", "s kam") if n == 7 else ("or okeed olkain",))


def run(directory):
    verify_pages()
    traces = []
    classes = []
    for num, row in enumerate(positives(directory), 1):
        moves = list(replay(row))
        direct, _inverse = round_trip(moves)
        traces.extend(dict(case=num, **m) for m in moves)
        refkey = sample_key(row)
        for mode in (False, True):
            found = 0
            seen = False
            for h, digits, states in solutions(row, mode):
                good = all(refkey[k] == v for k, v in digits.items()) and h == (int(row["home"]) - 1) % 17 + 1
                if good:
                    assert [(int(i) - 1) % 17 for i in row["trace"].split()] == list(states)
                    seen = True
                found += 1
                classes.append(
                    {
                        "case": num,
                        "force": int(mode),
                        "home": h,
                        "inputs": " ".join(str(digits.get(c, 0)) for c in NAMES),
                        "states": " ".join(str(s + 1) for s in states),
                        "witness": int(good),
                    }
                )
            assert seen or (mode and not int(row["forced_home"]))
            print(num, row["book"], "compulsory", mode, "traced", len(moves), len(direct), "classes", found, flush=True)
    write(directory / "audit_trace.tsv", traces)
    write(directory / "audit_classes.tsv", classes)


if __name__ == "__main__":
    run(output(__doc__))
