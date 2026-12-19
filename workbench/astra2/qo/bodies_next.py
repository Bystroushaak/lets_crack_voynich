"""Check the possible short readings on both sides of a following q."""

import csv
import numpy as np
from common import write
from common import output
from common import sources
from three_bodies import X
from itertools import product
from three_bodies import fast
from bisect import bisect_left
from itertools import pairwise
from three_bodies import NAMES
from functools import lru_cache
from patterns import references
from three_bodies import WIDTHS
from three_bodies import ranges
from three_bodies import sample
from three_bodies import verify
from anchor_spokes import PIECES
from anchor_spokes import splits
from three_bodies import STRAIGHT
from itertools import permutations

EXITS = (
    "chey",
    "oteedy",
    X,
    "chey",
    "qokedy",
    X,
    X,
    "qotey",
    "okeedy",
    "qoteedy",
    X,
    "qokey",
    "qokeey",
    "qokeey",
    "checkhy",
    X,
    "chedy",
)
BODIES = tuple(splits(X))
KMAX = max(len(c) for c in PIECES if c.isalpha())
SEED = 1083752


def show(data):
    return "".join(NAMES[c] for c in data)


@lru_cache(None)
def cost(text, extra=False):
    if not text:
        return 0
    return min(
        (1 + cost(text[n:], extra) for n in range(1, len(text) + 1) if text[:n] in PIECES or (extra and n == 1)),
        default=100000,
    )


def budgets(reading):
    page = sources.page("f108v", reading=reading)
    seq = [w.written for w in page.words() if 34 <= int(w.locus.split(".")[1]) <= 52]
    hits = [j for j, t in enumerate(seq) if t == X]
    result = []
    for i, where in enumerate(hits):
        last = hits[i + 1] if i < 16 else where + 1
        skip = seq[where + 1 : last]
        assert seq[where + 1] == EXITS[i] or (i == 8 and seq[where + 1] == "okeody")
        result.append(
            (
                len(skip),
                sum((len(w) + KMAX - 1) // KMAX for w in skip),
                sum(cost(w) if cost(w) < 100000 else 1 for w in skip),
                sum(cost(w, True) for w in skip),
            )
        )
    return result


def floors(rules):
    base = {}
    for title, i in zip(("words", "eight", "slice", "extra"), range(4), strict=True):
        base[title] = [min(s[i], t[i]) for s, t in zip(budgets("zl"), budgets("it"), strict=True)]
    assert base["words"] == rules[0]
    assert all(1 <= n <= KMAX for n in [max(len(u) for u in PIECES)])
    return base


def read_sets(data, group, rules, strict=False):
    """Enumerate all runs of a dictionary by checking feasible starts from the right."""
    lo, hi, flag = rules
    start = {}
    for k, word in enumerate(group):
        p = data.find(word, 1)
        while p >= 1:
            assert p not in start
            start[p] = k
            p = data.find(word, p + 1)
    left = sorted(start)
    remaining = [None] * 17
    remaining[-1] = [p for p in left if p + len(group[start[p]]) + int(strict) <= len(data)]
    for i in range(15, -1, -1):
        next_ = remaining[i + 1]
        allowed = []
        for p in left:
            t = p + len(group[start[p]]) + 1
            j = bisect_left(next_, t + lo[i])
            if j < len(next_) and next_[j] <= t + hi[i]:
                allowed.append(p)
        if not allowed:
            return
        remaining[i] = allowed

    def visit(i, p, edges, links, obs):
        k = start[p]
        n = len(group[k])
        mark = EXITS[i]
        if strict or flag[i]:
            c = data[p + n]
            if flag[i] and k in edges and edges[k] != c:
                return
            if strict:
                if any((letter == c and mark[0] != u[0]) or (mark == u and letter != c) for u, letter in obs[k]):
                    return
                obs = obs.copy()
                obs[k] = obs[k] + ((mark, c),)
            if flag[i] and k not in edges:
                edges = {**edges, k: c}
        path[i] = (p, n, k)
        if i == 16:
            if len({v[2] for v in path}) == len(group):
                yield tuple(path)
            return
        t = p + n + 1
        other = remaining[i + 1]
        for j in range(bisect_left(other, t + lo[i]), bisect_left(other, t + hi[i] + 1)):
            u = other[j]
            prev = links
            if hi[i] == 0:
                if k in links and links[k] != start[u]:
                    continue
                prev = {**links, k: start[u]}
            yield from visit(i + 1, u, edges, prev, obs)

    path = [None] * 17
    for p in remaining[0]:
        yield from visit(0, p, {}, {}, [()] * len(group))


def legal(sizes, combos):
    return any(sizes == order[: len(sizes)] for m in combos for order in permutations(m))


def arrange(group, rules):
    menus = [[(terms[0], word, terms[1:]) for terms in BODIES if len(terms) - 1 == len(word)] for word in group]
    for roots in product(*menus):
        if len({r[0] for r in roots}) == len(roots):
            yield roots


def read_tsv(path):
    with path.open() as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def compatible(left, right):
    """Compare two ordinary paths from the same start, until the first branch."""
    data, marks = left
    plain, other = right
    assert len(data) == len(marks) and len(plain) == len(other)
    for a, b, x, y in zip(data, plain, marks, other):
        if x != y:
            return a != b and not x.startswith(y) and not y.startswith(x)
        if a != b:
            return False
    return True


def extend(data, group, path, rules):
    positions = [i for i in range(16) if EXITS[i].startswith("q") and EXITS[i] != X]
    choices = []
    for i in positions:
        p, n, _ = path[i]
        after = p + n + 1
        limit = path[i + 1][0] - after - (rules[0][i] - 1)
        options = [
            (terms[0], data[after : after + len(terms) - 1], terms[1:])
            for terms in splits(EXITS[i])
            if len(terms) <= limit
        ]
        if not options:
            return
        choices.append(options)

    def visit(i, links, prior):
        if i == len(positions):
            yield links, prior
            return
        k = path[positions[i]][2]
        for mark, word, terms in choices[i]:
            if k in links and links[k] != mark:
                continue
            if all(compatible((word, terms), x) for x in prior):
                yield from visit(i + 1, {**links, k: mark}, prior + [(word, terms)])

    for setup in arrange(group, rules):
        links = {path[i][2]: setup[path[i + 1][2]][0] for i in range(16) if EXITS[i] == X}
        root = [(w, t) for a, w, t in setup]
        for mapping, table in visit(0, links, root):
            yield setup, mapping, tuple(zip(positions, table[len(group) :], strict=True))


def plant_next(rules):
    def enc(text):
        return bytes(NAMES.index(c) for c in text)

    group = tuple(map(enc, ("oieedu", "ieedu", "eedu")))
    labels = (0, 0, 1, 1, 2, 0, 1, 1, 2, 1, 2, 1, 0, 1, 2, 0, 1)
    rng = np.random.default_rng(SEED)
    raw = bytearray(enc("a"))
    path = []
    for i, k in enumerate(labels):
        word = group[k]
        path.append((len(raw), len(word), k))
        raw.extend(word)
        if i == 16:
            raw.extend(enc("c"))
        elif EXITS[i] == X:
            assert labels[i + 1] == 1
            raw.extend(enc("b"))
        else:
            nxt = EXITS[i]
            spelled = "b" + nxt[2:].replace("k", "i").replace("y", "u") if nxt[0] == "q" else nxt[0]
            space = rules[0][i] + len(spelled) - 1
            assert space <= rules[1][i]
            filler = "".join(rng.choice(list("abcdfghlmnrstu"), size=space - len(spelled)))
            raw.extend(enc(spelled + filler + "b"))
    return bytes(raw), group, tuple(path)


def controls(rules):
    assert set(PIECES).issuperset(("d", "y", "e", "k", "t", "o", "qo", "qok", "q"))
    assert not compatible((b"a", ("ke",)), (b"b", ("kee",)))
    assert compatible((b"a", ("ked",)), (b"b", ("kee",)))
    data, group, path = plant_next(rules)
    assert path in read_sets(data, group, rules, True)
    assert next(extend(data, group, path, rules), None)
    assert tuple(sorted(group)) in fast(data, rules, collect=4096)[0]
    p, n, _ = path[0]
    first = bytearray(data)
    first[p + n] = NAMES.index("b")
    assert path in read_sets(bytes(first), group, rules)
    assert path not in read_sets(bytes(first), group, rules, True)
    p, n, _ = path[4]
    second = bytearray(data)
    second[p + n + 1] = NAMES.index("e")
    assert path in read_sets(bytes(second), group, rules, True)
    assert not list(extend(second, group, path, rules))
    assert KMAX == 8
    print("A planted reading recovered, one wrong exit and one wrong input after q rejected", flush=True)


def signature(group):
    return " ".join(map(show, group))


def inspect_book(name, data, rules, groups, lowers):
    summary = []
    traces = []
    sets = {}
    for title, minimum in lowers.items():
        if title == "words":
            sets[title] = groups
            continue
        sets[title] = fast(data, (minimum, *rules[1:]), collect=60000)[0]
        assert sets[title] <= groups

    for group in sorted(groups):
        plain = next(read_sets(data, group, rules))
        verify(data, plain, rules, WIDTHS, 3, 0, 16)
        counts = dict(
            book=name,
            group=signature(group),
            size=len(group),
            three=int(min(map(len, group)) >= 3),
            k18=int(legal(tuple(map(len, group)), STRAIGHT)),
            **{tag: int(group in result) for tag, result in sets.items()},
        )
        stricter = {name: 0 for name in lowers}
        passed = {name: 0 for name in lowers}
        specimen = None
        for trail in read_sets(data, group, rules, True):
            gaps = [b[0] - p - n - 1 for (p, n, k), b in pairwise(trail)]
            allowed = [title for title, values in lowers.items() if all(g >= v for g, v in zip(gaps, values))]
            for which in allowed:
                assert group in sets[which]
                stricter[which] += 1
            follow = next(extend(data, group, trail, rules), None)
            if follow:
                for which in allowed:
                    passed[which] += 1
            if specimen is None or (follow and not specimen[1]):
                specimen = (trail, follow)
        counts.update({"strict_" + k: v for k, v in stricter.items()})
        counts.update({"after_" + k: v for k, v in passed.items()})
        if specimen:
            trail, follow = specimen
            verify(data, trail, rules, WIDTHS, 3, 0, 16)
            for i, (p, n, k) in enumerate(trail):
                gap = trail[i + 1][0] - p - n - 1 if i < 16 else ""
                traces.append(
                    {
                        "book": name,
                        "group": signature(group),
                        "number": i + 1,
                        "start": p,
                        "body": show(group[k]),
                        "next_word": EXITS[i],
                        "letter": show(data[p + n : p + n + 1]),
                        "gap": gap,
                        "prefix": show(data[p + n : p + n + 7]),
                        "whole": int(bool(follow)),
                        "head": follow[0][k][0] if follow else "",
                    }
                )
        summary.append(counts)
    return summary, traces


def scan(directory):
    catalog = read_tsv(directory / "bodies.tsv")
    expected = {r["book"]: int(r["hit"]) for r in catalog}
    rows = [r for name in ("zl", "it", "remotefox") for r in sample(name)]
    rules = ranges(rows)
    assert rules == ranges(rows[17:])
    controls(rules)
    minimum = floors(rules)
    write(
        directory / "bodies_bounds.tsv",
        (
            dict(
                number=i + 1,
                line=rows[i]["line"],
                next=EXITS[i],
                **{k: v[i] for k, v in minimum.items()},
                high=rules[1][i],
            )
            for i in range(17)
        ),
    )
    rng = np.random.default_rng(SEED)
    by_book = []
    by_key = []
    examples = []
    for name, data in references():
        groups, _ = fast(data, rules, collect=60000)
        assert bool(groups) == expected.pop(name)
        relax = ([int(a > 0) for a in rules[0]], *rules[1:])
        wide = fast(data, relax, [w for w in WIDTHS if min(w) >= 3])[0]
        ctrl = rng.permutation(np.frombuffer(data, dtype=np.uint8)).tobytes()
        control = fast(ctrl, rules)[0]
        if groups:
            assert bool(fast(data, rules, cap=2)[0]) == any(len(group) <= 2 for group in groups)
            summary, paths = inspect_book(name, data, rules, groups, minimum)
        else:
            summary, paths = [], []
        by_key.extend(summary)
        examples.extend(paths)
        metrics = ("three", "k18", *minimum, *("strict_" + x for x in minimum), *("after_" + x for x in minimum))
        scores = {key: sum(row[key] > 0 for row in summary) for key in metrics}
        report = dict(
            book=name,
            n=len(data),
            groups=len(groups),
            two=sum(len(group) <= 2 for group in groups),
            **scores,
            relax_three=int(bool(wide)),
            shuffle=int(bool(control)),
        )
        by_book.append(report)
        print(
            name, len(groups), scores["strict_words"], scores["after_words"], scores["slice"], bool(control), flush=True
        )
    assert not expected
    write(directory / "bodies_books.tsv", by_book)
    write(directory / "bodies_keys.tsv", by_key)
    write(directory / "bodies_examples.tsv", examples)
    for field in list(by_book[0])[2:]:
        print(field, sum(r[field] > 0 for r in by_book), sum(r[field] for r in by_book))


if __name__ == "__main__":
    scan(output(__doc__))
