"""
Read the marginal signs and the two versions of wheel row 2.
Audit the membership count and the retrospective equality at 3 and 20.
The exact distributions concern pairs of positions, not order on a wheel.
"""

import math
from common import write
from common import output
from common import sources
from fractions import Fraction
from collections import Counter
from itertools import permutations

VERSIONS = ("transliteration", "remotefox")


def exact(items, separate):
    """
    Return Pr(X = j) for equal labels in opposite halves.
    The coefficient of x^k enumerates sets of k disjoint, equally
    labelled pairs. Divide by the inverse chance of observing these k
    pairs under a random matching. This gives E[choose(X,k)].
    Invert the binomial moments to get the distribution of X.
    """
    n = len(items) // 2
    assert n and len(items) == 2 * n
    values = [1]
    left, right = Counter(items[:n]), Counter(items[n:])
    for label, count in sorted(Counter(items).items()):
        if separate:
            a, b = left[label], right[label]
            coeff = [math.comb(a, k) * math.comb(b, k) * math.factorial(k) for k in range(min(a, b) + 1)]
        else:
            coeff = [
                math.comb(count, k * 2) * math.factorial(k * 2) // (2**k * math.factorial(k))
                for k in range(count // 2 + 1)
            ]
        out = [0] * (len(values) + len(coeff) - 1)
        for i, v in enumerate(values):
            for j, c in enumerate(coeff):
                out[i + j] += v * c
        values = out
    moments = []
    denom = 1
    for k, v in enumerate(values):
        moments.append(Fraction(v, denom))
        denom *= n - k if separate else 2 * (n - k) - 1
    probs = [
        sum((-1) ** (k - j) * math.comb(k, j) * moments[k] for k in range(j, len(moments))) for j in range(len(moments))
    ]
    assert min(probs) >= 0 and sum(probs) == 1
    assert sum(j * x for j, x in enumerate(probs)) == sum(moments[1:2])
    return probs


def same(items):
    n = len(items) // 2
    return [i + 1 for i in range(n) if items[i] == items[i + n]]


def rotations(items):
    n = len(items) // 2
    right = items[n:]
    return [len(same(items[:n] + right[i:] + right[:i])) for i in range(n)]


def checks():
    for text in ("ab", "aa", "abcd", "aabb", "abab", "aaaaaaaa", "abbbac", "abcaab", "abcdabcd", "abbcddee"):
        n = len(text) // 2
        for separate in (False, True):
            universe = text[n:] if separate else text
            first = tuple(text[:n]) if separate else ()
            freq = Counter(len(same(first + p)) for p in permutations(universe))
            dist = exact(text, separate)
            assert all(
                Fraction(freq[j], math.factorial(len(universe))) == (dist[j] if j < len(dist) else 0)
                for j in range(n + 1)
            )
    first = "abcdefghijklmnopq"
    assert rotations(first * 2) == [17] + [0] * 16
    assert exact(first * 2, True)[17] == Fraction(1, math.factorial(17))
    assert exact(first + first.upper(), False) == [1]


def membership(signs):
    readings = []
    for mode in VERSIONS:
        rings = sources.wheel.rings(reading=mode)
        assert [sum(t.text.count("v") for t in ring) for ring in rings.values()] == [3, 8, 2, 1]
        wheel = rings[2]
        assert len(wheel) == 68 and all(
            sum(len(sources.wheel.pieces(w.text)) for w in wheel[i : i + 17]) == 18 for i in range(0, 68, 17)
        )
        assert [w.place + 1 for w in wheel if w.doubted] == [12, 29, 46, 63]
        for split in (False, True):
            forms = {x for w in wheel for x in (sources.wheel.pieces(w.text) if split else (w.text,))}
            for column, items in (("table", [s.table for s in signs]), ("remotefox", [s.word.written for s in signs])):
                missing = [j + 1 for j, t in enumerate(items) if t not in forms]
                readings.append(
                    {
                        "ring": mode,
                        "column": column,
                        "split": int(split),
                        "hits": len(signs) - len(missing),
                        "absent": " ".join(map(str, missing)),
                    }
                )
    assert [r["hits"] for r in readings] == [27, 26, 28, 27, 28, 29, 29, 30]
    assert set(readings[2]["absent"].split()) - set(readings[7]["absent"].split()) == {"3", "20"}
    return readings


def run(folder):
    checks()
    signs = [s for s in sources.f66r.column() if s.kind == "sign"]
    assert [s.order for s in signs] == list(range(1, 35))
    assert [(s.order, s.table, s.word.written) for s in signs if s.table != s.word.written] == [(22, "c", "e")]
    paper = sources.f66r.paper_rows()
    assert [j + 1 for j, w in enumerate(paper) if not w.text] == [18, 26]
    assert [paper[i].sign for i in (2, 19, 21)] == ["s", "s", "c"]
    copies = {
        version: {w.locus: w.written for w in sources.words(version, page="f66r", kind="L")} for version in ("zl", "it")
    }
    assert [copies["it"][signs[i].word.locus] for i in (2, 19)] == ["s", "r"]
    assert [copies["zl"][signs[i].word.locus] for i in (2, 19)] == ["s", "s"]
    col = []
    for j, w in enumerate(signs):
        loc = w.word.locus
        col.append(
            {
                "position": j + 1,
                "loc": loc,
                "table": w.table,
                "remotefox": w.word.written,
                "paper": paper[j].sign,
                "has_text": int(bool(paper[j].text)),
                "zl": copies["zl"].get(loc, ""),
                "it": copies["it"].get(loc, ""),
            }
        )
    reads = membership(signs)
    write(folder / "column_readings.tsv", col)
    write(folder / "column_membership.tsv", reads)
    results = []
    for change in (False, True):
        for together in (False, True):
            labels = [s.word.written for s in signs]
            if change:
                labels[19] = "r"
            if together:
                labels = ["f" if c == "p" else c for c in labels]
            hits = same(labels)
            turns = rotations(labels)
            assert hits == ([] if change else [3]) + ([16] if together else [])
            for method in ("whole", "halves", "rotate"):
                if method == "rotate":
                    probs = [Fraction(turns.count(k), 17) for k in range(max(turns) + 1)]
                else:
                    probs = exact(labels, method == "halves")
                at = sum(probs[len(hits) :])
                atleast = 1 - probs[0]
                results.append(
                    {
                        "sign20": labels[19],
                        "merge": int(together),
                        "method": method,
                        "positions": " ".join(map(str, hits)),
                        "count": len(hits),
                        "one_or_more": atleast,
                        "at_least_observed": at,
                        "mean": sum(i * p for i, p in enumerate(probs)),
                        "rotations": " ".join(map(str, turns)) if method == "rotate" else "",
                    }
                )
                print(
                    labels[19],
                    int(together),
                    method,
                    hits,
                    round(float(atleast), 6),
                    round(float(at), 6),
                    turns if method == "rotate" else "",
                )
    write(folder / "column_pairs.tsv", results)


if __name__ == "__main__":
    run(output(__doc__))
