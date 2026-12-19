"""
Find quarter rules for the two minimal inner vocabularies on f66r.54.
"""

from short54 import A
from short54 import B
from short54 import C
from short54 import D
from short54 import E
from short54 import F
from read68 import slot
from common import WHEEL
from common import steps
from common import write
from inner54 import cuts
from read68 import cycle
from short54 import LINE
from common import output
from inner54 import ORDER
from scot_key import after
from inner54 import all_sets
from inner54 import footprint
from itertools import product
from collections import Counter
from functools import lru_cache
from inner54 import prefix_free
from anchor_spokes import PIECES

NUMBER = tuple(range(1, 69))
Y = (15, 32, 49, 66)
MODES = ("fixed", "same", "near")


@lru_cache(None)
def options():
    passing, _ = all_sets(limit=50)
    assert len(passing) == 51
    selected = {}
    for prefix in (False, True):
        low = min(n for t, (n, chosen) in passing.items() if not prefix or prefix_free(t))
        best = [(t, chosen) for t, (n, chosen) in passing.items() if n == low and (not prefix or prefix_free(t))]
        assert len(best) == 1
        terms, takes = best[0]
        paths = dict(zip(ORDER, takes, strict=True))
        for w in set(LINE):
            assert [v for v in cuts(w) if footprint(v) <= terms and len(v) <= len(paths[w])] == [paths[w]]
        assert paths[B][0] == paths[A][0] and paths[C] == (C,)
        selected[low] = terms, paths
    assert sorted(selected) == [26, 28]
    return selected


def anchors(mark):
    return tuple(sorted({j + 1 for r, j in PIECES[mark] if r != 1}))


def layouts(terms):
    rank = sorted(terms, key=lambda t: (len(anchors(t)), t))

    def visit(i, taken, cells):
        if i == len(rank):
            yield dict(cells)
            return
        word = rank[i]
        for j in anchors(word):
            if slot(j) in taken:
                continue
            yield from visit(i + 1, taken | {slot(j)}, {**cells, word: j})

    yield from visit(0, set(), {})


def word_sums(paths, contact):
    """
    Return first q resets, before q following D, and the final run.
    """
    for words in ((A,), (B,), (B,), (D,), (A, E, F)):
        yield tuple(contact[m] for w in words for m in paths[w] if not m.startswith("q"))


def route(blocks, home):
    offsets = []
    for group in blocks:
        delta = 0
        for p in group:
            delta += home - p
            if delta % 17 == 0:
                return None
        offsets.append(delta)
    return tuple(offsets)


def following(deltas, home, mode, h):
    observed = []
    for change in deltas[:4]:
        p = cycle(h + change)
        observed.append(p)
        h = after(p, "q", home, mode)[0]
    return tuple(observed)


def pairs(contacts, home, mode, deltas):
    for h in range(slot(home), 69, 17):
        b1, b2, c, a = following(deltas, home, mode, h)
        for start in (c, cycle(c - 17)):
            long = (start, cycle(start + 17))
            if b1 in long or b2 in long or a in long:
                continue
            choices = tuple(p for p in NUMBER if p not in long and after(p, "q", home, mode)[0] == h)
            arrow = tuple(p for p in choices if cycle(53 + home - p) in Y)
            under = tuple(p for p in choices if p in Y)
            assert choices
            yield start, (b1, b2, c, a), choices, arrow, under


def verify(home, mode, long, mark, contact, words, tracked):
    s, h = cycle(53 + home - mark), home
    points = []
    for w in LINE:
        for u in words[w]:
            target = cycle(53 + h - s)
            if u[0] == "q":
                p = target
                assert (u == C) == (target in (long, cycle(long + 17)))
                points.append(target)
            else:
                p = contact[u]
                assert p % 17 != target % 17
            s = steps(h - 1, 0)[0][s - 1][p - 1] + 1
            if u[0] == "q":
                assert s == 53
            if mode == "near" and u[0] == "q":
                h = min(range(slot(home), 69, 17), key=lambda j: min((j - p) % 68, (p - j) % 68))
            elif mode == "same" and u[0] == "q":
                h = slot(home) + 17 * ((p - 1) // 17)
            else:
                h = home
    assert tuple(points) == (mark, *tracked)


def encode(contact):
    return " ".join(f"{w}.{p}" for w, p in sorted(contact.items()))


def witness(n, mode, kind, start, home, p, contact, events):
    return {
        "n": n,
        "mode": mode,
        "indicator": kind,
        "long": start,
        "home": home,
        "outer": cycle(53 + home - p),
        "q": p,
        "layout": encode(contact),
        "visits": " ".join(map(str, (p, *events))),
    }


def investigate(n, terms, words):
    totals = Counter()
    best = {}
    checked = set()
    trials = Counter()
    for contact in layouts(terms):
        trials["layouts"] += 1
        blocks = tuple(word_sums(words, contact))
        assert blocks[1] == blocks[2]
        for home in NUMBER:
            deltas = route(blocks, home)
            if deltas is None:
                continue
            trials["safe"] += 1
            for mode in MODES:
                for start, hits, free, arrow, under in pairs(contact, home, mode, deltas):
                    for tag, group in (("free", free), ("arrow", arrow), ("under", under)):
                        if not group:
                            continue
                        label = mode, tag, start
                        totals[label] += len(group)
                        p = group[0]
                        k = (int(slot(home) not in (1, 17)), int(home > 17), home, p, encode(contact))
                        if label not in best or k < best[label][0]:
                            best[label] = k, witness(n, mode, tag, start, home, p, contact, hits)
                        if label not in checked:
                            verify(home, mode, start, p, contact, words, hits)
                            checked.add(label)
    print(n, trials, flush=True)
    counts = []
    by_mode = Counter()
    for mode, name, p in product(MODES, ("free", "arrow", "under"), NUMBER):
        count = totals[mode, name, p]
        by_mode[mode, name] += count
        counts.append(
            {
                "n": n,
                "mode": mode,
                "indicator": name,
                "start": p,
                "second": cycle(p + 17),
                "sign": WHEEL.row[p - 1],
                "settings": count,
            }
        )
    print(n, by_mode, flush=True)
    assert not any(by_mode["fixed", kind] for kind in ("free", "arrow", "under"))
    return counts, [best[k][1] for k in sorted(best)]


def run(folder):
    tallies = []
    examples = []
    for length, (terms, words) in sorted(options().items()):
        result, subset = investigate(length, terms, words)
        tallies.extend(result)
        examples.extend(subset)
    write(folder / "fixed54_counts.tsv", tallies)
    write(folder / "fixed54_cases.tsv", examples)
    for r in examples:
        if r["long"] in (43, 9, 14, 48) and r["indicator"] != "free":
            print(r, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
