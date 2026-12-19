"""What can intervene between q and a gallows? Literal counts and conditional comparisons."""

import re
import math
import numpy as np
from common import UNIT
from common import write
from common import output
from common import samples
from common import capacity
from itertools import product
from dataclasses import asdict
from collections import Counter
from functools import lru_cache
from dataclasses import dataclass
from itertools import combinations
from collections import defaultdict

GALL = "ktpf"
FORM = re.compile(r"(q?)(o?)(e?|l|c)([ktpf])(.*)")
SHAPES = ("-", "o", "e", "oe", "C", "oC", "l", "ol")
OMIT = {"f107v", "f107r", "f108v", "f76r", "f85r1", "f115v", "f75v", "f83r", "f78r"}
SCALES = ("pool", "X", "side_X", "side_body", "line_body", "ending_body", "prev_body")
TESTS = (
    ("-", "o"),
    ("e", "o"),
    ("oe", "o"),
    ("e+oe", "o"),
    ("ol", "o"),
    ("oC", "o"),
    ("oC", "ol"),
    ("C", "oC"),
    ("C", "-"),
    ("drop", "q"),
    ("drop", "plain"),
)


@dataclass(frozen=True)
class Word:
    page: str
    locus: str
    slot: int
    prev: str
    word: str
    nxt: str
    q: int
    shape: str
    x: str
    body: str

    def uid(self):
        return f"{self.locus}.{self.slot}"

    def key(self, scale):
        if scale == "pool":
            return ()
        if scale == "X":
            return (self.x,)
        if scale == "side_X":
            return self.page, self.x
        base = self.page, self.body
        if scale == "side_body":
            return base
        if scale == "line_body":
            return base + (self.slot == 1,)
        if not self.prev:
            return None
        if scale == "ending_body":
            return base + (UNIT.findall(self.prev)[-1],)
        if scale == "prev_body":
            return base + (self.prev,)
        raise ValueError(scale)


def observations(book):
    for group in capacity.runs(book):
        for i, t in enumerate(group):
            w = t["word"]
            m = FORM.fullmatch(w)
            if not m:
                continue
            q, o, mid, x, after = m.groups()
            if mid == "c":
                if not after.startswith("h"):
                    continue
                after = after[1:]
                mid = "C"
            shape = (o + mid) or "-"
            assert shape in SHAPES
            prev = group[i - 1]["word"] if i else ""
            nxt = group[i + 1]["word"] if i + 1 < len(group) else ""
            yield Word(t["page"], t["locus"], t["position"], prev, w, nxt, int(bool(q)), shape, x, x + after)


def menu(book):
    full = Counter()
    for group in capacity.runs(book):
        for t in group:
            w = t["word"]
            q = int(w.startswith("q"))
            body = w[q:]
            if not body or body[0] not in "oe":
                continue
            first = body[0]
            nxt = UNIT.findall(body[1:])[:1]
            kind = "X" if nxt and nxt[0] in tuple(GALL) else "other"
            full[first, kind, q] += 1
    for first, kind in product(("e", "o"), ("X", "other")):
        yield {"first": first, "following": kind, "plain": full[first, kind, 0], "marked": full[first, kind, 1]}


def select(w, test, against):
    if test == "drop":
        if w.q != int(against == "q") or w.shape not in ("-", "o", "e", "oe"):
            return None
        return int("e" in w.shape), int("o" not in w.shape)
    if w.shape in test.split("+"):
        return 1, w.q
    if w.shape == against:
        return 0, w.q
    return None


def strata(words, test, against, scale):
    results = defaultdict(lambda: [[], []])
    for w in words:
        t = select(w, test, against)
        if t is None:
            continue
        key = w.key(scale)
        if key is not None:
            i, n = t
            results[key][i].append((n, w))
    return {k: g for k, g in results.items() if all(g)}


@lru_cache(None)
def conditional(a, b, k):
    """Fixed group sizes a and b. Shuffle k positive observations between them."""
    ways = math.comb(a + b, k)
    return tuple(math.comb(a, i) * math.comb(b, k - i) / ways if 0 <= k - i <= b else 0 for i in range(min(a, k) + 1))


def binomial(a, b):
    if not a + b:
        return 1.0
    return min(1.0, 2 * sum(math.comb(a + b, i) for i in range(min(a, b) + 1)) / (1 << (a + b)))


def summarize(groups, sim=0):
    dist = np.array([1.0])
    observed = 0
    expected = 0.0
    total = other = other_yes = 0
    positive = negative = useful = 0
    scores = Counter()
    rng = np.random.default_rng(1078318)
    draws = np.zeros(sim, dtype=int)
    for k, (base, trial) in groups.items():
        a, b = len(trial), len(base)
        x = sum(v for v, w in trial)
        y = sum(v for v, w in base)
        total += a
        other += b
        observed += x
        other_yes += y
        expected += a * (x + y) / (a + b)
        dist = np.convolve(dist, np.array(conditional(a, b, x + y)))
        if sim:
            draws += rng.hypergeometric(x + y, a + b - x - y, a, size=sim)
        positive += x * (b - y)
        negative += y * (a - x)
        if 0 < x + y < a + b:
            useful += 1
        if len(k) >= 2:
            scores[k[0]] += x * b - y * a
    assert np.isclose(dist.sum(), 1.0) and np.isclose(expected, np.dot(np.arange(len(dist)), dist))
    high = sum(v > 0 for v in scores.values())
    low = sum(v < 0 for v in scores.values())
    data = {
        "cells": len(groups),
        "informative": useful,
        "trial": total,
        "yes": observed,
        "expected": round(expected, 5),
        "base": other,
        "base_yes": other_yes,
        "plus": positive,
        "minus": negative,
        "conditional_p": f"{min(1.,2*min(dist[:observed+1].sum(),dist[observed:].sum())):.5g}",
        "sides": len(scores),
        "higher": high,
        "lower": low,
        "side_p": f"{binomial(high,low):.5g}",
        "draws": sim,
        "as_far": "",
        "deal_mean": "",
    }
    if sim:
        data.update(
            as_far=int((np.abs(draws - expected) >= abs(observed - expected) - 1e-9).sum()),
            deal_mean=round(float(draws.mean()), 4),
        )
    return data


def checks():
    for a, b in product(range(1, 6), repeat=2):
        for k in range(a + b + 1):
            counts = Counter(sum(j < a for j in c) for c in combinations(range(a + b), k))
            p = conditional(a, b, k)
            assert all(math.isclose(v, counts[i] / counts.total()) for i, v in enumerate(p))
    planted = {(f"p{i}", "K"): ([(0, None)] * 3, [(1, None)] * 3) for i in range(10)}
    hit = summarize(planted, 999)
    assert hit["higher"] == 10 and hit["as_far"] == 0 and hit["yes"] == 30
    neutral = summarize({k: ([(1, None), (0, None)], [(0, None), (1, None)]) for k in planted}, 999)
    assert neutral["conditional_p"] == "1" and neutral["as_far"] == 999
    print("subset enumerations, planted 10-side difference and balanced control passed", flush=True)


def cells(items):
    for shape, x in product(SHAPES, ("*", *GALL)):
        rows = [w for w in items if w.shape == shape and (x == "*" or w.x == x)]
        n = len(rows)
        k = sum(w.q for w in rows)
        yield {"shape": shape, "x": x, "plain": n - k, "marked": k, "rate": f"{100*k/n:.3f}" if n else ""}


def run(directory):
    checks()
    cases = []
    summaries = []
    units = []
    examples = []
    for name, book in samples():
        raw = list(observations(book))
        units.extend(dict(sample=name, **r) for r in menu(book))
        if name == "agreement":
            write(directory / "loops_tokens.tsv", (asdict(w) for w in raw))
        for zone in ("all", "rest"):
            if zone == "rest" and name != "agreement":
                continue
            subset = [w for w in raw if zone == "all" or w.page not in OMIT]
            core = {"sample": name, "zone": zone}
            cases.extend(dict(**core, **r) for r in cells(subset))
            for test, against in TESTS:
                for scale in SCALES:
                    groups = strata(subset, test, against, scale)
                    details = name == "agreement" and zone == "all" and scale == "side_body"
                    v = summarize(groups, 999 if details else 0)
                    summaries.append(dict(**core, test=test, reference=against, scale=scale, **v))
                    if details:
                        print(
                            test,
                            against,
                            v["yes"],
                            v["trial"],
                            v["expected"],
                            v["higher"],
                            v["lower"],
                            v["as_far"],
                            flush=True,
                        )
                        for (side, body), (ref, other) in groups.items():
                            examples.append(
                                {
                                    "test": test,
                                    "against": against,
                                    "side": side,
                                    "body": body,
                                    "trial": " ".join(w.uid() + "/" + w.word for m, w in other),
                                    "reference": " ".join(w.uid() + "/" + w.word for m, w in ref),
                                }
                            )
    write(directory / "loops_counts.tsv", cases)
    write(directory / "loops_comparisons.tsv", summaries)
    write(directory / "loops_unit.tsv", units)
    write(directory / "loops_matches.tsv", examples)


if __name__ == "__main__":
    run(output(__doc__))
