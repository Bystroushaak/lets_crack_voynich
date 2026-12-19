"""Give each line one vote, flip complete folios and inspect the four local readings."""

import re
from math import comb
from head import blocks
from same import places
from common import write
from head import compare
from common import output
from same import examples
from common import samples
from common import sources
from itertools import product
from fractions import Fraction
from collections import Counter
from collections import defaultdict


def indices(key):
    page, number = key.split(".", 1)
    return page, int(number)


def sides(name, book):
    sites = list(places(book, "q"))
    groups = blocks(sites, {}, "full", "all")
    votes = defaultdict(Fraction)
    all_groups = all_a = all_b = 0
    q_a = q_b = 0
    pool = []
    for (page, word, r, _), values in groups.items():
        a = [s for h, s in values if h]
        b = [s for h, s in values if not h]
        if not (a and b):
            continue
        all_groups += 1
        all_a += len(a)
        all_b += len(b)
        ka = sum(s.mark for s in a)
        kb = sum(s.mark for s in b)
        q_a += ka
        q_b += kb
        votes[page] += Fraction(ka * len(b) - kb * len(a), len(a) + len(b))
        for x, y in product(a, b):
            if x.locus == y.locus:
                continue
            distance = abs(indices(x.locus)[1] - indices(y.locus)[1])
            pool.append((distance, x.where, y.where, x, y))
    used = set()
    pairs = []
    for dist, _, _, a, b in sorted(pool, key=lambda p: p[:3]):
        if {a.locus, b.locus} & used:
            continue
        used.update((a.locus, b.locus))
        assert a.left[-1].startswith(("ch", "sh")) and a.word == b.word
        pairs.append(
            {
                "sample": name,
                "side": a.page,
                "distance": dist,
                "first": a.where,
                "second": b.where,
                "ch": a.left[-1],
                "tall": b.left[-1],
                "word": a.word,
                "mark_ch": a.mark,
                "mark_tall": b.mark,
            }
        )
    assert len(used) == 2 * len(pairs)
    check = compare(groups)
    assert abs(float(sum(votes.values())) - check["excess"]) < 0.0001
    folios = defaultdict(Fraction)
    for side, val in votes.items():
        folios[re.match("f[0-9]+", side)[0]] += val
    up = sum(row["mark_ch"] > row["mark_tall"] for row in pairs)
    down = sum(row["mark_ch"] < row["mark_tall"] for row in pairs)
    return {
        "sample": name,
        "sites": len(sites),
        "groups": all_groups,
        "q_after_ch": q_a,
        "ch_total": all_a,
        "q_after_tall": q_b,
        "tall_total": all_b,
        "informative": check["blocks"],
        "distinct_sides": len(votes),
        "positive": sum(v > 0 for v in folios.values()),
        "negative": sum(v < 0 for v in folios.values()),
        "p_flip": flip(tuple(folios.values())),
        "pairs": len(pairs),
        "up": up,
        "down": down,
        "ties": len(pairs) - up - down,
        "p_line": binom(up, down),
        "mixed_prev": sum(1 for _ in examples(sites)),
    }, pairs


def binom(a, b):
    return min(1.0, 2 * sum(comb(a + b, i) for i in range(min(a, b) + 1)) / (2 ** (a + b)))


def flip(vals):
    actual = abs(sum(vals))
    weights = Counter({0: 1})
    n = 0
    for v in vals:
        if not v:
            continue
        new = Counter()
        for k, m in weights.items():
            new[k + v] += m
            new[k - v] += m
        weights = new
        n += 1
    assert sum(weights.values()) == 2**n
    return sum(weight for k, weight in weights.items() if abs(k) >= actual) / 2**n


def remote():
    layers = sources.pages("remotefox")
    picked = {p.name for p in layers if p.source.reading == "remotefox"}
    assert picked == {"f49v", "f58r", "f66r", "f85r1"}
    print("personal readings", sorted(picked), flush=True)
    return {
        line[0].locus: [
            {
                "word": w.written,
                "locus": w.locus,
                "page": w.page,
                "position": i + 1,
                "space": w.before == " ",
                "clean": "?" not in w.written and not w.uncertain,
            }
            for i, w in enumerate(line)
        ]
        for p in layers
        if p.name in picked
        for line in p.lines()
    }


def run(directory):
    assert flip([1, -1, 1, 1]) == binom(3, 1) and flip([0, 2, 2, 0]) == 0.5
    rows = []
    pairs = []
    for name, book in list(samples()) + [("remotefox_only", remote())]:
        summary, chosen = sides(name, book)
        print(summary, flush=True)
        rows.append(summary)
        pairs.extend(chosen)
    write(directory / "head_check.tsv", rows)
    write(directory / "head_disjoint.tsv", pairs)


if __name__ == "__main__":
    run(output(__doc__))
