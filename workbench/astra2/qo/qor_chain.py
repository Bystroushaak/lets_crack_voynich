"""
Look for a continuous reading of the three marked lines of f66r.
"""

from read54 import slot
from common import WHEEL
from read54 import cycle
from inner54 import inner
from fixed54 import encode
from fixed54 import anchors
from qor_words import panel
from qor_words import COMMON
from inner54 import collision
from itertools import product
from qor_words import choices
from collections import Counter
from functools import lru_cache
from inner54 import prefix_free
from anchor_spokes import PIECES

SIGN = (15, 3, 1, 9)
MIN = frozenset(("dar", "ol", "she")) | COMMON
DIRECT = frozenset(("ar", "l", "she")) | COMMON


@lru_cache(None)
def cut(terms, short, bench="tch", it=False):
    def marks(word):
        return next(v for v in choices(terms, word) if v[0] == "qokar" or not v[0].startswith("q") or v[0] == short)

    return tuple(tuple(marks(u) for u in row) for row in panel(bench, it))


def groups(rows):
    a, b, _, c, d, _, e, f = rows[0]
    assert c == ("qokar",)
    yield a[1:]
    yield b[1:]
    yield d
    yield a[1:] + e + f
    yield sum(rows[1][:4], ())
    yield sum(rows[1][4:], ())[1:]
    yield sum(rows[2], ())


def target(h, j, indicator):
    return SIGN[j] if indicator == "q" else 53 + h - SIGN[j]


def guard(s, h, marks, layout):
    for w in marks:
        s += h - layout[w]
        if (s - h) % 17 == 0:
            return None
    return s


def base_cases(terms, short, indicator, bench="tch", it=False, fresh=False, guard15=False):
    rows = cut(terms, short, bench, it)
    a, b, d, tail, left, right, last = groups(rows)
    inv = pow(len(b) + 1, -1, 17)
    assert set(b) <= set("keody")
    assert set(b) | set(d) | set(tail) | set(left) | set(right) | set(last) == terms
    rank = sorted(
        terms,
        key=lambda m: (
            next(i for i, part in enumerate((b, d, tail, left, right, last)) if m in part),
            len(inner(m)),
            m,
        ),
    )
    lengths = []
    for part in (b, d, tail, left, right, last):
        lengths.append(max(rank.index(x) + 1 for x in part))
    ends = tuple(lengths)
    layout = {}

    def visit(i, taken, h):
        if i == ends[0]:
            h = slot((9 + sum(layout[w] for w in b)) * inv)
            if guard(h, h, a, layout) is None or guard(h, h, b, layout) is None:
                return
            assert slot(guard(h, h, b, layout)) == 9
        if i == ends[1] and guard(h, h, d, layout) is None:
            return
        if i == ends[2]:
            end = guard(h, h, tail, layout)
            if end is None or (not fresh and slot(end) != slot(target(h, 1, indicator))):
                return
        if i == ends[3]:
            at = guard(h, h, tail, layout) if fresh == "all" else target(h, 1, indicator)
            if guard(at, h, left, layout) is None:
                return
        if i == ends[4]:
            end = guard(h, h, right, layout)
            if end is None or (not fresh and slot(end) != slot(target(h, 2, indicator))):
                return
        if i == ends[5]:
            at = guard(h, h, right, layout) if fresh == "all" else target(h, 2, indicator)
            end = guard(at, h, last, layout)
            if end is None:
                return
            assert i == len(rank)
            yield h, layout.copy()
            return
        w = rank[i]
        for j in inner(w):
            if j in taken:
                continue
            if j == 15 and w != "t":
                continue
            if guard15 and w == "t" and j != 15:
                continue
            layout[w] = j
            yield from visit(i + 1, taken | {j}, h)

    yield from visit(0, set(), None)


@lru_cache(None)
def possible(k):
    return tuple(
        sorted(
            {(w, j + 1) for w, v in PIECES.items() if w.isalpha() for r, j in v if r != 1 and j % 17 + 1 == k},
            key=lambda item: (len(item[0]), item[1], item[0]),
        )
    )


def safe(terms, direct):
    if direct:
        return prefix_free(terms)
    # A longer option must never start a sequence of shorter ones,
    # including a prefix of the last mark.
    for a in terms:
        for b in terms:
            if a == b or not b.startswith(a):
                continue
            todo = [b[len(a) :]]
            while todo:
                suffix = todo.pop()
                for w in terms:
                    if w.startswith(suffix):
                        return False
                    if suffix.startswith(w):
                        todo.append(suffix[len(w) :])
    return True


@lru_cache(None)
def fill(terms, free, direct):
    if not free:
        assert not collision(terms)
        return ()
    rank = min(free, key=lambda k: len(possible(k)))
    for w, p in possible(rank):
        if w in terms or not safe(terms | {w}, direct):
            continue
        found = fill(terms | {w}, free - {rank}, direct)
        if found is not None:
            return ((w, p),) + found
    return None


def completion(slots):
    terms = frozenset(slots)
    return fill(terms, frozenset(range(1, 18)) - set(slots.values()), prefix_free(terms))


def copies(slots):
    names = tuple(slots)
    for choices_ in product(*(tuple(p for p in anchors(u) if slot(p) == j) for u, j in slots.items())):
        yield dict(zip(names, choices_, strict=True))


def trace(home, first, contact, parts, indicator, lead=False, mode="same", pair=(43, 60)):
    moves = []
    q = []
    p = cycle(target(home, 0, indicator) + 17 * first)
    for i, words in enumerate((*parts, ())):
        place = cycle(53 + home - p) if indicator == "arrow" else p
        moves.append(place)
        if lead == "all" or (lead and not i):
            if i < 3 and parts[0][0][0] == "qo":
                words = (("qo", "r"), *words)
            elif i < 3:
                return None
        for word in words:
            for w in word:
                if w[0] == "q":
                    if (w == "qokar") != (p in pair):
                        return None
                    q.append(p)
                    if mode == "same":
                        p = slot(home) + 17 * ((p - 1) // 17)
                    elif mode == "near":
                        p = cycle(home + 17 * ((p - home + 8) % 68 // 17))
                    else:
                        p = home
                else:
                    p = cycle(p + home - contact[w])
                    if (p - home) % 17 == 0:
                        return None
    return tuple(moves), tuple(q)


def pack(sequence):
    return " ".join(map(str, sequence))


def lifted(terms, short, indicator, bench="tch", it=False, guard15=False):
    rows = cut(terms, short, bench, it)
    count = sum(map(len, sum(rows, ())))
    name = pack(sorted(terms - COMMON))
    scores = Counter()
    for j, (h, slots) in enumerate(base_cases(terms, short, indicator, bench, it, guard15=guard15)):
        scores["base"] += 1
        extra = completion(slots)
        if extra is None:
            continue
        scores["filled"] += 1
        for marks in copies(slots):
            scores["maps"] += 1
            for home, beg in product(range(h, 69, 17), range(4)):
                scores["tries"] += 1
                for mode in ("fixed", "same", "near"):
                    for lead in (False, True, "all") if short == "qo" else (False,):
                        got = trace(home, beg, marks, rows, indicator, lead, mode)
                        if got is None:
                            continue
                        where, arrivals = got
                        if tuple(map(slot, where[:3])) != SIGN[:3]:
                            continue
                        assert mode != "fixed"
                        scores["visits"] += 1
                        same = len({(a - 1) // 17 for a in where[:3]}) == 1
                        yield {
                            "n": count,
                            "terms": name,
                            "short": short,
                            "indicator": indicator,
                            "bench": bench,
                            "it": int(it),
                            "base": j,
                            "home": home,
                            "starts": pack(where),
                            "q": pack(arrivals),
                            "mode": mode,
                            "lead": str(lead),
                            "quarter": int(same),
                            "f": int(WHEEL.row[where[3] - 1] == "f"),
                            "layout": encode(marks),
                            "extra": encode(dict(extra)),
                        }
    print(name, short, indicator, bench, it, scores, flush=True)
