"""Look for a physical realization of the local three-block Egerton example on I564 contacts."""

import random
from common import ALL
from common import WHEEL
from common import steps
from alphabet import match
from alphabet import options
from collections import Counter
from functools import lru_cache
from return_reader import NAMES
from return_reader import START
from return_reader import decks
from dataclasses import dataclass
from collections import defaultdict
from return_reader import write_text

CORE = (
    ("sucuse", ("k", "e", "e", "d", "y", "q")),
    ("iuscumf", ("o", "k", "e", "e", "d", "y", "qo")),
    ("detur", ("e", "e", "d", "y", "qo")),
)
EXITS = (
    ("sucusa", ("k", "e", "e", "d", "y", "ch")),
    ("iuse", ("o", "k", "e", "y")),
    ("iuscumc", ("o", "k", "e", "e", "d", "y", "ch")),
)
TAIL = ("ulu", ("t", "e", "y"))
HOMES = (18, 31) + tuple(h for h in range(68) if h not in (18, 31))


@lru_cache(None)
def menu(offset):
    q = (START - offset) % 17
    row = options(offset)
    permitted = []
    by_unit = defaultdict(list)
    for k, cell in enumerate(row):
        ok = []
        for p, j, symbol in cell:
            if (k == q) != (symbol == "q") or symbol == "a":
                continue
            assert p % 17 == k
            if (p, j, symbol) not in ok:
                ok.append((p, j, symbol))
                by_unit[symbol].append((p, j, symbol))
        permitted.append(ok)
    assert match(permitted, ALL)
    return permitted, by_unit


@dataclass
class Writer:
    home: int
    perm: dict
    table: dict
    count: int

    def trace(self, message, start=START):
        state = start
        for c in message:
            k = self.perm[c]
            p, j, text = self.table[state][k]
            assert p % 17 == k and steps(self.home, 0)[0][state][p] == j
            unit = text[:1] if text.startswith("q") else text
            for ring in (1, 3, 4):
                point = j if ring == 1 else p
                entry = WHEEL.on_spoke(point)[ring]
                if not entry or entry.signs[entry.under] != unit:
                    continue
                if unit == "q":
                    assert ring == 1 and j == START and "".join(entry.signs).startswith(text)
                break
            else:
                raise AssertionError
            yield {
                "before": state + 1,
                "letter": c,
                "primary": k + 1,
                "spoke": p + 1,
                "ring": ring,
                "wrote": text,
                "after": j + 1,
            }
            state = j

    def joined(self, message, start=START):
        return "".join(r["wrote"] for r in self.trace(message, start))

    def inverse(self, text, start=START):
        names = {k: c for c, k in self.perm.items()}
        result = []
        state = start
        while text:
            possible = [(v, k) for k, v in self.table[state].items() if text.startswith(v[2])]
            if not possible:
                return None
            if len(possible) > 1:
                assert {v[2] for v, k in possible} == {"s", "sh"}
            (_, state, word), i = max(possible, key=lambda pair: len(pair[0][2]))
            text = text[len(word) :]
            result.append(names[i])
        return "".join(result)


def solve(home, routes, forced=None, stats=None):
    """Choose one copy, unit and destination at each state and input. Force q at every state."""
    perm = dict(forced or {})
    letters = {k: c for c, k in perm.items()}
    active = {}
    holds = {}
    marks = {}
    visits = Counter()

    def assemble():
        full = {}
        states = {s for s, c in active}
        for s in sorted(states) + sorted(ALL - states):
            row = menu((s - home) % 68)[0]
            choices = [
                ([active[s, letters[k]]] if k in letters and (s, letters[k]) in active else slot)
                for k, slot in enumerate(row)
            ]
            assigned = match(choices, ALL)
            if not assigned:
                return None
            full[s] = {k: (p, j, marks.get(s, "qo") if w == "q" else w) for k, (p, j, w) in assigned.items()}
        unused = iter(sorted(set(range(17)) - set(letters)))
        complete = {c: perm[c] if c in perm else next(unused) for c in NAMES}
        assert len(set(complete.values())) == 17
        return Writer(home, complete, full, len(active))

    def walk(i, k, s):
        if i == len(routes):
            return assemble()
        msg, desired = routes[i]
        assert len(msg) == len(desired)
        if k == len(msg):
            return walk(i + 1, 0, START)
        visits[i, k] += 1
        c, w = msg[k], desired[k]
        unit = "q" if w.startswith("q") else w
        if unit == "q" and marks.get(s, w) != w:
            return None
        if holds.get((s, unit), c) != c:
            return None
        put = (s, c) not in active
        choices = menu((s - home) % 68)[1][unit] if put else (active[s, c],)
        for p, j, shown in choices:
            digit = p % 17
            if shown != unit or perm.get(c, digit) != digit or letters.get(digit, c) != c:
                continue
            new = c not in perm
            if new:
                perm[c] = digit
                letters[digit] = c
            if put:
                active[s, c] = (p, j, unit)
                holds[s, unit] = c
                if unit == "q":
                    marks[s] = w
            answer = walk(i, k + 1, j)
            if answer is not None:
                return answer
            if put:
                del active[s, c], holds[s, unit]
                if unit == "q":
                    del marks[s]
            if new:
                del perm[c], letters[digit]
        return None

    result = walk(0, 0, START)
    if stats is not None:
        stats.update(nodes=sum(visits.values()), depth=max((100 * i + j for i, j in visits), default=0))
    return result


def verify(writer, routes):
    assert set(writer.table) == ALL
    for s, row in writer.table.items():
        assert set(row) == set(range(17))
        assert len({w for p, j, w in row.values()}) == 17
        assert sum(w.startswith("q") for p, j, w in row.values()) == 1
        for c in NAMES:
            word = writer.joined(c, s)
            assert writer.inverse(word, s) == c
    for message, target in routes:
        assert tuple(r["wrote"] for r in writer.trace(message)) == target
        assert writer.inverse("".join(target)) == message
    rng = random.Random(10866)
    for s in sorted(ALL):
        plain = "".join(rng.choices(NAMES, k=180))
        assert writer.inverse(writer.joined(plain, s), s) == plain


def check():
    routes = []
    for msg in ("beate", "saba", "sancte", "deus", "ueni", "ora", "solis", "salutem"):
        path = write_text(decks()[33], 2, START, msg, "direct")
        routes.append((msg, tuple(h.wrote for h in path)))
    writer = solve(2, routes, dict(zip(NAMES, range(17))))
    assert writer
    verify(writer, routes)
    assert not solve(2, (("b", ("q",)), ("b", ("qo",))))
    assert not solve(2, (("b", ("e",)), ("c", ("e",))))
    print("planted key paths, two impossible maps and 68 reverse runs passed", flush=True)


def first(routes):
    detail = []
    for h in HOMES:
        r = {"home": h + 1}
        result = solve(h, routes, stats=r)
        detail.append(dict(**r, found=int(bool(result))))
        if result:
            verify(result, routes)
            return result, detail
    return None, detail
