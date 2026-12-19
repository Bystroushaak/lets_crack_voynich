"""How much abbreviation does a common k destination require on the two f78r fragments?"""

import numpy as np
from near import Local
from anchor import check
from common import write
from common import output
from itertools import product
from collections import Counter
from patterns import references
from return_reader import NAMES
from collections import defaultdict

SPAN = 335
WIDTHS = (1, 2, 3)
CASES = tuple(product(WIDTHS, WIDTHS, WIDTHS, WIDTHS, (1, 2)))


def parts(seq, x, p):
    a, b, c, h, _d = p
    u = 2 * a + b
    v = u + c + h
    end = v + u
    if x < 0 or x + end > len(seq):
        return None
    aa = seq[x : x + a]
    bb = seq[x + a : x + a + b]
    cc = seq[x + u : x + u + c]
    hh = seq[x + u + c : x + v]
    if seq[x : x + end] != aa + bb + aa + cc + hh + aa + bb + aa or bb[0] == cc[0]:
        return None
    return aa, bb, cc, hh


def direct(seq, p, span):
    a, b, c, h, d = p
    length = 4 * a + 2 * b + c + h
    for x in range(len(seq)):
        found = parts(seq, x, p)
        if not found:
            continue
        aa, bb, cc, _hh = found
        one = []
        for y in range(len(seq) - 2 * a - d - c + 1):
            dd = seq[y + a : y + a + d]
            if dd[0] not in (bb[0], cc[0]) and seq[y : y + 2 * a + d + c] == aa + dd + aa + cc:
                one.append(y)
        yield x, tuple(one), tuple(y for y in one if length <= y - x <= span)


def right(book, a, d, c):
    total = 2 * a + d + c
    n = max(0, len(book.text) - total + 1)
    code = book.codes(a)
    k = a + d
    i = np.flatnonzero(code[:n] == code[k : k + n])
    i = i[book.raw[i + a] != book.raw[i + k + a]]
    tags = code[i] * (18**c) + book.codes(c)[i + k + a]
    order = tags.argsort(kind="stable")
    return tags[order], i[order]


def scan(book):
    for a in WIDTHS:
        right_table = {}
        for b in WIDTHS:
            u = 2 * a + b
            same = book.codes(a)
            block = book.codes(u)
            n = max(0, len(block) - u + 1)
            rows = np.flatnonzero(same[:n] == same[a + b : a + b + n])
            for bridge in range(2, 7):
                length = 2 * u + bridge
                candidate = rows[rows <= len(block) - length]
                candidate = candidate[
                    (block[candidate] == block[candidate + u + bridge])
                    & (book.raw[candidate + a] != book.raw[candidate + u])
                ]
                if not len(candidate):
                    continue
                for c in WIDTHS:
                    h = bridge - c
                    if h not in WIDTHS:
                        continue
                    keys = same[candidate] * (18**c) + book.codes(c)[candidate + u]
                    for d in (1, 2):
                        if (c, d) not in right_table:
                            right_table[c, d] = right(book, a, d, c)
                        tags, where = right_table[c, d]
                        lower = tags.searchsorted(keys)
                        upper = tags.searchsorted(keys, side="right")
                        p = (a, b, c, h, d)
                        for x, lo, hi in zip(candidate, lower, upper):
                            x = int(x)
                            ids = where[lo:hi]
                            ids = ids[book.raw[ids + a] != book.raw[x + a]]
                            yield p, x, length, ids


def checks():
    # The two I575 home-19 keys, starting immediately after k.
    plants = (("ibfiogibfbbiogibfiogibf", "ibffdibfbb"), ("imnmogimnesnogimnmogimn", "imnicimnes"))
    for left, tail in plants:
        raw = (left + "abcd" + tail).encode()
        sites = list(direct(raw, (3, 3, 2, 3, 2), SPAN))
        assert sites == [(0, (27,), (27,))]
    rng = np.random.default_rng(5787)
    for seq in [bytes(rng.integers(0, 4, r, dtype=np.uint8)) for r in (2, 9, 25, 79, 107)] + [
        bytes(NAMES.index(c) for c in a + "abcd" + b) for a, b in plants
    ]:
        data = Local(seq)
        fast = defaultdict(list)
        for p, x, n, ids in scan(data):
            fast[p].append((x, tuple(ids), tuple(ids[(ids >= x + n) & (ids <= x + SPAN)])))
        for p in CASES:
            assert fast[p] == list(direct(seq, p, SPAN))
    print("both I575 paths and all 162 cut patterns checked against the direct search", flush=True)


def spell(text):
    return "".join(NAMES[c] for c in text)


def book_rows(text):
    counts = defaultdict(Counter)
    examples = {}
    for p, x, n, ids in scan(Local(text)):
        a, b, c, h, d = p
        keep = counts[p]
        keep["left"] += 1
        aa, bb, cc, hh = parts(text, x, p)
        q = b == h and b > 1 and bb[1:] == hh[1:]
        keep["left_q"] += int(q)
        if not len(ids):
            continue
        keep["anywhere"] += 1
        after = ids[ids >= x + n]
        keep["ordered"] += int(bool(len(after)))
        near = after[after <= x + SPAN]
        rotated = (ids + len(text) // 2) % len(text)
        keep["rotate"] += int(np.any((rotated >= x + n) & (rotated <= x + SPAN)))
        keep["anywhere_q"] += int(q)
        if not len(near):
            continue
        keep["close"] += 1
        keep["close_q"] += int(q)
        y = int(near[0])
        dd = text[y + a : y + a + d]
        assert text[y : y + 2 * a + c + d] == aa + dd + aa + cc and len({bb[0], dd[0], cc[0]}) == 3
        if p not in examples or q > examples[p]["q"]:
            examples[p] = {
                "x": x,
                "y": y,
                "q": int(q),
                "A": spell(aa),
                "B": spell(bb),
                "C": spell(cc),
                "other_qok": spell(hh),
                "D": spell(dd),
            }
    return counts, examples


def run(directory):
    check()
    checks()
    rng = np.random.default_rng(780715)
    rows = []
    examples = []
    fields = ("left", "left_q", "anywhere", "anywhere_q", "ordered", "close", "close_q", "rotate")
    for j, (name, seq) in enumerate(references(), 1):
        for mode, raw in (("source", seq), ("shuffled", rng.permutation(np.frombuffer(seq, dtype=np.uint8)).tobytes())):
            counts, found = book_rows(raw)
            for p in CASES:
                a, b, c, h, d = p
                meta = {
                    "book": name,
                    "mode": mode,
                    "edy": a,
                    "qok": b,
                    "dal": c,
                    "next_qok": h,
                    "ok": d,
                    "one_step_conflict": int(b == d == 1),
                }
                rows.append(dict(**meta, **{k: counts[p][k] for k in fields}))
                if p in found:
                    examples.append(dict(**meta, **found[p]))
        if j % 5 == 0:
            print("books", j, flush=True)
    write(directory / "anchor_books.tsv", rows)
    write(directory / "anchor_matches.tsv", examples)
    grouped = defaultdict(list)
    for r in rows:
        grouped[r["mode"], *(r[k] for k in ("edy", "qok", "dal", "next_qok", "ok"))].append(r)
    summary = []
    for key, vals in grouped.items():
        assert len(vals) == 43
        m, a, b, c, h, d = key
        row = {"mode": m, "edy": a, "qok": b, "dal": c, "next_qok": h, "ok": d, "one_step_conflict": int(b == d == 1)}
        for k in fields:
            row[k] = sum(v[k] for v in vals)
            row[k + "_books"] = sum(v[k] > 0 for v in vals)
        summary.append(row)
    write(directory / "anchor_summary.tsv", summary)


if __name__ == "__main__":
    run(output(__doc__))
