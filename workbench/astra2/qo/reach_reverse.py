"""
Independent backward scan. Batch all 3600 reference angles using bits, including positions outside I586.
"""

import re
import csv
import sys
import argparse
import numpy as np
from common import write
from pathlib import Path
from common import PROJECT
from reach_pair import PAIR
from reach_pair import TESTS
from itertools import product
from look_angles import ANGLES
from collections import Counter
from collections import defaultdict

ALL = (1 << 3600) - 1
SAMPLES = {
    "pair": (PAIR, True, True),
    "carry": (PAIR, True, False),
    "exact": (PAIR, False, True),
    **{k: (words, True, True) for k, words in TESTS.items()},
}


def bits(a):
    assert a.ndim == 1
    return int.from_bytes(np.packbits(a, bitorder="little").tobytes(), "little")


def tables(pointer, gaps, rule, g, o):
    h = np.arange(3600)
    middles = pointer.MID
    idx = np.argmin(abs((h[:, None] - middles[None, :] + 1800) % 3600 - 1800), axis=1)
    assert np.array_equal(idx, pointer.NEAR)
    if rule == "clip":
        item = np.repeat(np.arange(len(pointer.R.signs)), [len(t) for t in pointer.R.signs])
        edge = item[idx] != item[(idx + 1) % 157]
        after = (h - middles[idx] + 1800) % 3600 > 1800
        between = edge & after & (pointer.R.item < 0)
        assert np.array_equal(between, gaps.BETWEEN)
        idx = (idx + between) % 157
    return pack(pointer.SIGNS, idx, gaps.M, g, o)


def pack(signs, idx, inner, g, o):
    h = np.arange(len(idx))
    assert len(signs) == 157
    exact = []
    flexible = []
    good = (1 << len(idx)) - 1
    for p in range(4):
        k = (p + o) % 4 if g == "follow" else o
        pos = idx[(h[:, None] + inner[p, 4] - inner[k][None, :]) % len(idx)]
        solid = {}
        all_options = {}
        for size in (1, 2, 3):
            spellings = [tuple(signs[(i + s) % 157] for s in range(size)) for i in range(157)]
            labels = {w: j for j, w in enumerate(sorted(set(spellings)))}
            counts = np.zeros((len(labels), len(idx)), dtype=np.int8)
            values = np.array([labels[w] for w in spellings])[pos]
            for i in range(17):
                counts[values[:, i], h] += 1
            if size == 3:
                good &= bits(counts.max(axis=0) == 1)
            for w, j in labels.items():
                a = bits(counts[j] == 1)
                b = bits(counts[j] > 0)
                if a:
                    solid[w] = a
                if b:
                    all_options[w] = b
        exact.append(solid)
        flexible.append(all_options)
    return exact, flexible, good


def mapped(t, merged):
    result = []
    for r in t:
        row = defaultdict(int)
        for word, value in r.items():
            w = tuple("p" if merged and x == "f" else x for x in word)
            row[w] |= value
        result.append(row)
    return result


def split(text, merged):
    return tuple(re.findall("ch|sh|.", text.replace("f", "p") if merged else text))


def possible(table, d, words, loose=True, reset=True, merged=False, full=ALL):
    sections = [split(w, merged) for w in words]
    seq = sum(sections, ())
    gaps = set(np.cumsum([len(x) for x in sections])[:-1]) if reset else set()
    length = len(seq)
    suffix = [[0] * 4 for _ in range(length)] + [[full] * 4]
    for i in reversed(range(length)):
        for p, row in enumerate(table):
            reachable = 0
            for piece, mask in row.items():
                for j in range(len(piece) if loose and i == 0 else 1):
                    end = i + len(piece) - j
                    if end > length and not loose:
                        continue
                    if seq[i:end] != piece[j : j + length - i]:
                        continue
                    reachable |= mask & suffix[min(length, end)][(p + d) % 4]
            suffix[i][p] = reachable
        if i in gaps:
            a, b, c, e = suffix[i]
            suffix[i] = [a | b | c | e] * 4
    a, b, c, e = suffix[0]
    return a | b | c | e


def controls():
    simple = [{tuple(k): b} for k, b in zip(("ra", "f", "aa", "ob"), (7, 3, 7, 5), strict=True)]
    assert possible(simple, 1, ("af", "a")) == 3
    assert possible(simple, 1, ("af", "a"), False) == 0
    assert possible(simple, 1, ("ra", "o")) == 5
    assert possible(simple, 1, ("ra", "o"), reset=False) == 0
    assert possible(simple, 1, ("ap", "a")) == 0
    assert possible(mapped(simple, True), 1, ("ap", "a"), merged=True) == 3
    assert possible(simple, -1, ("raf",)) == 0
    assert split("qopchypcho", False) == ("q", "o", "p", "ch", "y", "p", "ch", "o")


def run(folder, root):
    controls()
    directory = root / "data" / "results" / ANGLES
    sys.path.insert(0, str(directory))
    import cost
    import gaps
    import pointer

    assert cost.HERE == directory
    expected = defaultdict(Counter)
    with (folder / "reach_pair.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            key = (r["rule"], r["kind"], int(r["offset"]), int(r["d"]))
            angle = 1 << int(r["tenths"])
            expected[key]["valid"] |= angle
            for t in tuple(r)[5:]:
                if r[t] == "1":
                    expected[key][t] |= angle
    assert sum(c["valid"].bit_count() for c in expected.values()) == 11148
    summary = []
    result = []
    small = defaultdict(Counter)
    for rule, g, o in product(("pair", "clip"), ("follow", "fixed"), range(4)):
        solid, relaxed, good = tables(pointer, gaps, rule, g, o)
        for merge in (False, True):
            mode = "merged" if merge else "literal"
            for name, table in (("unique", solid), ("any", relaxed)):
                t = mapped(table, merge)
                for d in (1, -1):
                    group = (rule, g, o, d)
                    exp = expected[group]
                    assert good == exp["valid"]
                    for test, (words, loose, reset) in SAMPLES.items():
                        mask = possible(t, d, words, loose, reset, merge)
                        active = mask & good
                        if name == "unique":
                            assert active == exp[mode + "_" + test], (
                                group,
                                test,
                                mode,
                                active.bit_count(),
                                exp[mode + "_" + test].bit_count(),
                            )
                        result.append(
                            {
                                "rule": rule,
                                "kind": g,
                                "offset": o,
                                "d": d,
                                "mode": mode,
                                "domain": name,
                                "test": test,
                                "original": active.bit_count(),
                                "all": mask.bit_count(),
                                "tenths": (mask & -mask).bit_length() - 1,
                            }
                        )
                    if name == "unique" and not merge:
                        a, b = (split(s, False) for s in PAIR)
                        for i, j in product(range(1, len(a) + 1), range(1, len(b) + 1)):
                            parts = ("".join(a[-i:]), "".join(b[:j]))
                            m = possible(t, d, parts)
                            small[parts][g] += (m & good).bit_count()
                            small[parts]["expanded"] += m.bit_count()
    for mode, name, g in product(("literal", "merged"), ("unique", "any"), ("fixed", "follow")):
        for field in ("original", "all"):
            select = [r for r in result if r["domain"] == name and r["mode"] == mode and r["kind"] == g]
            c = {k: sum(r[field] for r in select if r["test"] == k) for k in SAMPLES}
            print(mode, name, g, field, *[c[k] for k in ("pair", "exact", "both", "shor", "begin")], flush=True)
            summary.append({"mode": mode, "domain": name, "kind": g, "scope": field, **c})
    compact = [
        {
            "left": a,
            "right": b,
            "n": len(split(a + b, False)),
            "follow": c["follow"],
            "fixed": c["fixed"],
            "total": c["fixed"] + c["follow"],
            "expanded": c["expanded"],
        }
        for (a, b), c in small.items()
    ]
    compact.sort(key=lambda t: (t["n"], t["left"]))
    print("first empty", [r for r in compact if not r["total"]][:2])
    write(folder / "reach_reverse.tsv", result)
    write(folder / "reach_bound.tsv", summary)
    write(folder / "reach_min.tsv", compact)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=PROJECT)
    a = parser.parse_args()
    run(a.out, a.source.resolve())
