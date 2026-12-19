"""Check mixed lengths on f108v.38 and .40 and require compatible exits in one reading tree."""

import csv
import numpy as np
from near import bind
from near import Local
from common import write
from common import output
from itertools import product
from collections import Counter
from functools import lru_cache
from patterns import references

STARTS = (1, 2, 3)
LIMIT = 121
SCHEDULES = tuple("".join(s) for s in product("SEK", "SEK", "SE"))


def body(code, i):
    a = code[i - 1]
    return (("okee" if a == "S" else "okE")[i - 1 :] if a != "K" else "oKe"[i - 1 :]) + "dy"


def shared(a, b):
    return next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))


def transitions():
    for vals in product(STARTS, repeat=3):
        arcs = dict(zip(STARTS, vals))
        for x in STARTS:
            y = arcs[x]
            z = arcs[y]
            t = arcs[z]
            if t != 3:
                yield (x, y, z, t), arcs


def constraint(width, origins, last, n):
    total = 0
    cells = []
    for i in origins:
        cells.append((total, i, width[i]))
        total += width[i]
    if n:
        cells.append((total, last, n))
    return tuple(cells), total + n, (last, n)


@lru_cache(None)
def tables(code, arrows, head):
    arcs = dict(zip(STARTS, arrows))
    alpha = {i: body(code, i) for i in STARTS}
    width = {i: len(alpha[i]) + 1 for i in STARTS}
    x = head
    y = arcs[x]
    z = arcs[y]
    t = arcs[z]
    early = {i: constraint(width, [i], arcs[i], width[arcs[i]] - 1) for i in STARTS}
    middle = constraint(width, (x, y, z), t, 2 - t)
    more = {i: constraint(width, [i], arcs[i], shared(alpha[arcs[i]], "qokedy"[arcs[i] :])) for i in STARTS}
    last = {i: constraint(width, (), i, width[i] - 3) for i in STARTS}
    return early, middle, more, last, width


def equal_positions(book, parts):
    """Match the repeated initial labels of the triple. Different cuts can have equal lengths."""
    length = sum(v for _, _, v in parts)
    n = len(book.text) - length
    if n <= 0:
        return
    same = np.ones(n, dtype=bool)
    for (p, a, k), (q, b, m) in ((parts[0], parts[1]), (parts[0], parts[2]), (parts[1], parts[2])):
        if a == b:
            s = book.codes(k)
            same &= s[p : p + n] == s[q : q + n]
        else:
            same &= book.raw[p : p + n] != book.raw[q : q + n]
    yield from map(int, np.flatnonzero(same))


def left_starts(book, t, rule, known, width):
    parts, n, _ = rule
    if any(w in known for _, w, _ in parts):
        yield from book.starts(t - LIMIT, t - n - 1, rule, known)
    elif parts[0][1] == parts[1][1]:
        ids = book.repeated(width[parts[0][1]])
        yield from map(int, ids[np.searchsorted(ids, t - LIMIT) : np.searchsorted(ids, t - n)])
    else:
        yield from range(max(0, t - LIMIT), t - n)


def incomplete(book, code):
    for (x, y, z, t), arcs in transitions():
        n = len({x, y, z})
        if n == 3:
            continue
        early, middle, _more, _last, width = tables(code, tuple(arcs.values()), x)
        for anchor in equal_positions(book, middle[0][:3]):
            h = bind(book.text, anchor, middle, {}, ())
            if not h:
                continue
            for first, rule in early.items():
                for j in left_starts(book, anchor, rule, h[0], width):
                    if bind(book.text, j, rule, *h):
                        yield j, anchor, first, x, arcs


def complete(book, code):
    width = {i: len(body(code, i)) + 1 for i in STARTS}
    shifts = [(p, a) for p, a in transitions() if len(set(p[:3])) == 3]
    for left, right in book.nearby(min(width.values()), LIMIT + 14):
        for first in STARTS:
            k = width[first]
            match = book.codes(k)
            ok = np.flatnonzero(match[left] == match[right])
            if not len(ok):
                continue
            l, r = left[ok], right[ok]
            for (x, y, z, t), arcs in shifts:
                a, b, c = width[x], width[y], width[z]
                offset = {x: 0, y: a, z: a + b}
                second = arcs[first]
                u = width[second]
                start = r - offset[first]
                end = start + a + b + c
                delta = 2 - t
                diff = start - l
                select = np.flatnonzero((diff <= LIMIT) & (diff >= k + u) & (end + delta < len(match)))
                if not len(select):
                    continue
                prev = l[select]
                anchor = start[select]
                other = anchor + offset[second]
                at = prev + k
                short = book.codes(u - 1)
                full = book.codes(u)
                same = (short[at] == short[other]) & (full[at] != full[other])
                for i, j in ((0, a), (0, a + b), (a, a + b)):
                    same &= book.raw[anchor + i] != book.raw[anchor + j]
                if delta:
                    same &= book.raw[end[select]] == book.raw[anchor + offset[t]]
                same &= book.raw[end[select] + delta] != book.raw[anchor + offset[t] + delta]
                for i, j in zip(prev[same], anchor[same]):
                    yield int(i), int(j), first, x, arcs


def consistent(text, observations):
    """Ordinary edges must be invertible. Every q edge has one input and copy length."""
    forward = {}
    reverse = {}
    for pos, sequence in observations:
        context = ""
        if pos + len(sequence) > len(text):
            return False
        for c, unit in zip(text[pos : pos + len(sequence)], sequence):
            symbol = "q" if unit.isdigit() else unit
            if forward.setdefault((context, c), unit) != unit or reverse.setdefault((context, symbol), c) != c:
                return False
            context = "" if symbol == "q" else context + unit
    return True


def check_trace(text, code, arcs, starts, lengths):
    (x, i), (t, j), (a, u), (b, v), (c, w) = starts
    q = arcs[j]
    r = arcs[q]
    s = arcs[r]
    word = {k: body(code, k) for k in STARTS}
    item = lambda k: word[k] + str(arcs[k])
    early = item(i) + word[arcs[i]]
    triple = item(j) + item(q) + item(r) + "qot"[s:]
    next_a = item(u)
    short = "qokedy"[arcs[u] :]
    n = shared(word[arcs[u]], short)
    first_c = word[v][:-2] + "y"
    last_c = word[w][:-2] + "y"
    base = [(x, early + "C"), (t, triple), (a, next_a + short[: n + 1]), (b, first_c + str(w)), (c, last_c)]
    if not consistent(text, base):
        return False, False
    fixed = lengths == (3, 3) and consistent(
        text,
        [(x, early + "Cey" + str(u) + next_a + short), (t, triple + "ey" + str(v) + first_c + str(w) + last_c + "o")],
    )
    return True, fixed


def checks():
    for code in SCHEDULES:
        assert len({body(code, i)[0] for i in STARTS}) == 3
        assert all("qok"[:i] + body(code, i).replace("E", "ee").replace("K", "ke") == "qokeedy" for i in STARTS)
    assert consistent(b"abcdab", [(0, "k2ye"), (4, "k2")])
    assert not consistent(b"abcdab", [(0, "k2ye"), (4, "k1")])
    assert not consistent(b"abcdac", [(0, "k2ye"), (4, "k2")])
    assert not consistent(b"abcdef", [(0, "k2ye"), (4, "k1")])
    assert not consistent(b"abcdef", [(0, "k2ye"), (4, "k2")])
    assert not consistent(b"abcdab", [(0, "k2ye"), (4, "o2")])
    print("e and ke schedules, contact and input collisions checked", flush=True)


def loop(site, code):
    yield from complete(site, code)
    yield from incomplete(site, code)


def right_positions(text, t, pattern, last, state):
    end = t + pattern[1]
    for b in range(end + 2, end + 5):
        for v, p in last.items():
            earlier = bind(text, b, p, *state)
            if not earlier:
                continue
            c = b + p[1] + 2
            for w, s in last.items():
                together = bind(text, c, s, *earlier)
                if together:
                    yield b, v, c, w, together


def constructed(code):
    o = {k: body(code, k) for k in STARTS}
    abc = {3: 2, 2: 1, 1: 2}
    word = lambda k: o[k] + str(abc[k])
    out1 = word(3) + o[2] + "Cey3" + word(3) + "kedy"
    out2 = word(3) + word(2) + word(1) + "tey3" + o[3][:-2] + "y2" + o[2][:-2] + "yo"

    def plain(s):
        return bytes("okedyEKtCq".index("q" if c.isdigit() else c) for c in s)

    return plain(out1) + b"\x0f" * 7 + plain(out2)


def trial(site, codes, mode, name):
    counts = {c: Counter() for c in codes}
    text = site.text
    examples = []
    base = codes[0]
    anchors = 0
    for x, t, first, head, arcs in loop(site, base):
        anchors += 1
        arrow = tuple(arcs.values())
        early, middle, _, last, _width = tables(base, arrow, head)
        p = early[first]
        one = bind(text, t, middle, {}, ())
        state = bind(text, x, p, *one)
        assert state
        right = list(right_positions(text, t, middle, last, state))
        if not right:
            continue
        for code in codes:
            more = tables(code, arrow, head)[2]
            flags = Counter()
            one_record = None
            grade = 0
            for b, v, c, w, new in right:
                for a in range(x + p[1] + 2, x + p[1] + 6):
                    for u, rule in more.items():
                        if not bind(text, a, rule, *new):
                            continue
                        starts = ((x, first), (t, head), (a, u), (b, v), (c, w))
                        lengths = (a - x - p[1] - 1, b - t - middle[1] - 1)
                        strong, literal = check_trace(text, code, arcs, starts, lengths)
                        flags["loose"] = 1
                        if strong:
                            flags["trie"] = 1
                        if literal:
                            flags["literal"] = 1
                        size = 1 + int(strong) + int(literal)
                        if size > grade:
                            grade = size
                            one_record = {
                                "book": name,
                                "mode": mode,
                                "code": code,
                                "arcs": "".join(map(str, arrow)),
                                "locations": " ".join(str(i) for i, k in starts),
                                "heads": "".join(str(k) for i, k in starts),
                                "bridges": "".join(map(str, lengths)),
                                "trie": int(strong),
                                "literal": int(literal),
                            }
            counts[code].update(flags)
            if one_record:
                examples.append(one_record)
    rows = [
        {
            "book": name,
            "mode": mode,
            "code": code,
            "anchors": anchors,
            "loose": c["loose"],
            "trie": c["trie"],
            "literal": c["literal"],
        }
        for code, c in counts.items()
    ]
    return rows, examples


def grouped():
    bins = {}
    for code in SCHEDULES:
        sizes = tuple(len(body(code, i)) + 1 for i in STARTS)
        bins.setdefault(sizes, []).append(code)
    return list(bins.values())


def control():
    checks()
    for codes in grouped():
        for code in codes:
            site = Local(constructed(code))
            rows, _examples = trial(site, codes, "plant", "toy")
            assert next(r["literal"] for r in rows if r["code"] == code) > 0
    print("planted and recovered all 18 complete schedules", flush=True)


def run(directory):
    control()
    rows, examples = [], []
    rng = np.random.default_rng(108384052)
    with (directory / "duet.tsv").open() as handle:
        previous = list(csv.DictReader(handle, delimiter="\t"))
    for i, (name, seq) in enumerate(references(), 1):
        perm = rng.permutation(np.frombuffer(seq, dtype=np.uint8)).tobytes()
        for mode, raw in (("source", seq), ("shuffled", perm)):
            site = Local(raw)
            for codes in grouped():
                results, kept = trial(site, codes, mode, name)
                for r in results:
                    if r["code"] in ("SSS", "EEE"):
                        n = "7" if r["code"] == "SSS" else "6"
                        old = [
                            s
                            for s in previous
                            if s["mode"] == mode and s["book"] == name and s["limit"] == "121" and s["length"] == n
                        ]
                        assert sum(int(s["leftpair"]) for s in old) == r["anchors"], r
                        assert sum(int(s["both"]) for s in old) == r["loose"], r
                rows.extend(results)
                examples.extend(kept)
        if i % 5 == 0:
            print("books", i, "witnesses", len(examples), flush=True)
    write(directory / "mixed.tsv", rows)
    write(directory / "mixed_examples.tsv", examples)
    summary = []
    for mode in ("source", "shuffled"):
        for code in SCHEDULES:
            keep = [r for r in rows if r["mode"] == mode and r["code"] == code]
            assert len(keep) == 43
            line = {"mode": mode, "code": code}
            for k in ("anchors", "loose", "trie", "literal"):
                line[k] = sum(r[k] for r in keep)
                line[k + "_books"] = sum(r[k] > 0 for r in keep)
            summary.append(line)
    write(directory / "mixed_summary.tsv", summary)


if __name__ == "__main__":
    run(output(__doc__))
