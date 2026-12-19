"""Make one complete, reversible paper demonstration of the fitted Kempis trace."""

import csv
import numpy as np
from audit78 import TEXT
from common import WHEEL
from common import write
from common import output
from alphabet import under
from audit78 import replay
from audit78 import details
from audit78 import original
from audit78 import pointing
from audit78 import positions
from audit78 import positives
from itertools import product
from audit78 import sample_key
from functools import lru_cache
from return_reader import NAMES
from collections import defaultdict
from scipy.optimize import linear_sum_assignment

HOME = 6
ROWS = (*range(1, 18), 44)
OUTER = (("q", 53), ("k", 18))


def repeated(s):
    return (s - 1) % 17 + 1


def circle(s):
    return (s - 1) % 68 + 1


def row(s):
    return 44 if repeated(s) == 10 and s > 34 else repeated(s)


def head(unit):
    return unit if unit in ("al", "ar", "aiin", "am", "sh", "ch") else unit[0]


def priority(s, i):
    for w, n in OUTER:
        if (s + i - HOME - n) % 17 == 0:
            return w, n
    return None


def take(label, c):
    if label == "q":
        return "q" if c == "b" else "qo"
    assert label == "k"
    return {"s": "ke", "o": "ked"}.get(c, "k")


def fixed(entries, key):
    pinned = {}
    for m in entries:
        s = row(m["before"])
        c = m["letter"]
        i = key[c]
        u = m["mark"]
        if first := priority(s, i):
            assert take(first[0], c) == u and m["after"] == first[1] and m["ring"] == 1
        else:
            contact = (m["ring"], m["index"], u)
            assert pinned.setdefault((s, i), contact) == contact
    return pinned


@lru_cache(None)
def options(s, i):
    choices = []
    for r in ((3, 4) if not s else (3, 4, 1)):
        for t in range(repeated(s + i - HOME) if r == 1 else i, 69, 17):
            u = under(t - 1, r)
            if u and u not in ("q", "k", "a"):
                choices.append((r, t, u))
                if (r, t) == (3, 3):
                    choices.append((r, t, "te"))
                elif (r, t) == (4, 62):
                    choices.append((r, t, "dy"))
    return tuple(choices)


def optimum(pinned):
    """Count collisions in parallel across rows. Match each promising alphabet exactly."""
    slots = range(1, 18)
    alphabet = sorted({head(u) for s in ROWS for i in slots for _, _, u in options(s, i)})
    number = {w: i for i, w in enumerate(alphabet)}
    # All unpinned inner contacts with the same leading unit are interchangeable.
    # Among them, keep the one with the greatest number of exact pinned matches.
    menu = {}
    busy = [0] * len(alphabet)
    free = {}
    for i in slots:
        same = [v for (s, j), v in pinned.items() if j == i]
        candidates = defaultdict(list)
        for v in options(0, i):
            candidates[head(v[2])].append(v)
        choice = []
        for a, items in candidates.items():
            best = min(items, key=lambda v: (-same.count(v), len(v[2]), v))
            choice.append((len(same) - same.count(best), number[a], best))
        menu[i] = sorted(choice)
        free[i] = 0
        for bit, s in enumerate(ROWS):
            if priority(s, i):
                continue
            if (s, i) in pinned:
                a = number[head(pinned[s, i][2])]
                assert not busy[a] & (1 << bit)
                busy[a] |= 1 << bit
            else:
                free[i] |= 1 << bit

    # A default that survives on a row saves one lookup. A distinct free output
    # can save at most one lookup, even if several inputs want the same output.
    tables = {}
    for s in ROWS:
        cells = [i for i in slots if not priority(s, i)]
        cost = np.full((15, len(number)), 1000, dtype=np.int32)
        choices = {}
        for j, i in enumerate(cells):
            moves = options(s, i)
            if (s, i) in pinned:
                assert pinned[s, i] in moves
                moves = (pinned[s, i],)
            for v in moves:
                a = number[head(v[2])]
                cost[j, a] = 1
                choices.setdefault((j, a), v)
        tables[s] = cells, cost, choices

    def assign(draft, stop):
        corrections = {}
        for s, (cells, initial, choices) in tables.items():
            cost = initial.copy()
            for j, i in enumerate(cells):
                if draft[i] == pinned.get((s, i), draft[i]):
                    cost[j, number[head(draft[i][2])]] = 0
            js, columns = linear_sum_assignment(cost)
            assert cost[js, columns].max() <= 1
            for j, a in zip(js, columns):
                if cost[j, a]:
                    corrections[s, cells[j]] = choices[j, a]
            if len(corrections) >= stop:
                return None
        return corrections

    order = sorted(slots, key=lambda i: (len(menu[i]), free[i].bit_count(), i))
    base = {}
    optimum_edits = None
    objective = 271
    current = {}
    visited = [0, 0]

    def visit(k, total):
        nonlocal base, optimum_edits, objective
        if total >= objective:
            return
        visited[0] += 1
        if k == len(order):
            visited[1] += 1
            edits = assign(current, objective)
            if edits is not None:
                assert total <= len(edits) < objective
                objective = len(edits)
                base = current.copy()
                optimum_edits = edits
                print("improved", objective, "relaxed cost", total, visited, flush=True)
            return
        i = order[k]
        available = free[i]
        after = [(total + p + (busy[a] & available).bit_count(), a, v) for p, a, v in menu[i]]
        for subtotal, a, v in sorted(after):
            if subtotal >= objective:
                break
            before = busy[a]
            busy[a] |= available
            current[i] = v
            visit(k + 1, subtotal)
            busy[a] = before

    visit(0, 0)
    print("checked partial and full assignments", visited, "optimum", objective, flush=True)
    assert optimum_edits is not None
    return base, optimum_edits


class Card:
    def __init__(self, key, base, edits):
        self.key = key
        self.base = base
        self.edits = edits
        self.latin = {i: c for c, i in self.key.items()}
        assert sorted(self.latin) == list(range(1, 18))
        self.rows = {}
        self.inverse = {}
        for s, c in product(range(1, 69), NAMES):
            p, j, r, w = self.move(s, c)
            self.rows[s, c] = (p, j, r, w)
            a = head(w)
            assert (s, a) not in self.inverse
            self.inverse[s, a] = c, w, j

    def move(self, s, c):
        i = self.key[c]
        if first := priority(s, i):
            letter, n = first
            r, t, w = 1, n, take(letter, c)
        else:
            r, t, w = self.edits.get((row(s), i), self.base[i])
        if r == 1:
            j = t
            p = circle(j + HOME - s)
        else:
            p = t
            j = circle(s + p - HOME)
        assert repeated(p) == i
        return p, j, r, w

    def expand(self):
        for (s, c), (p, j, r, u) in self.rows.items():
            details(s, c, p, HOME, u, j)
            assert pointing(s, p, HOME) == j
            idx = j if r == 1 else p
            a = WHEEL.on_spoke(idx - 1)[r]
            assert "".join(a.signs[a.under :]).startswith(u)
            yield {
                "before": s,
                "code": row(s),
                "letter": c,
                "spoke": p,
                "ring": r,
                "index": idx,
                "mark": u,
                "after": j,
                "compulsory": int(bool(priority(s, self.key[c]))),
            }

    def encode(self, s, msg):
        stream = []
        for c in msg:
            _, s, _, w = self.rows[s, c]
            stream.append(w)
        return "".join(stream), s

    def decode(self, s, text):
        at = 0
        output = []
        while at < len(text):
            if text[at] == "a":
                a = next((v for v in ("aiin", "al", "am", "ar") if text.startswith(v, at)), None)
            elif text.startswith(("sh", "ch"), at):
                a = text[at : at + 2]
            else:
                a = text[at]
            v = self.inverse.get((s, a))
            if not v:
                return None
            c, w, s = v
            if not text.startswith(w, at):
                return None
            output.append(c)
            at += len(w)
        return "".join(output), s

    def entries(self):
        for i, (r, t, w) in sorted(self.base.items()):
            yield {"row": 0, "input": self.latin[i], "position": i, "ring": r, "spoke": t, "wrote": w}
        for (s, i), (r, t, w) in sorted(self.edits.items()):
            yield {"row": s, "input": self.latin[i], "position": i, "ring": r, "spoke": t, "wrote": w}

    @classmethod
    def load(cls, directory):
        base = {}
        overrides = {}
        key = {}
        with (directory / "audit_card.tsv").open() as handle:
            for line in csv.DictReader(handle, delimiter="\t"):
                s = int(line["row"])
                i = int(line["position"])
                c = line["input"]
                assert key.setdefault(c, i) == i
                contact = (int(line["ring"]), int(line["spoke"]), line["wrote"])
                if not s:
                    base[i] = contact
                else:
                    overrides[s, i] = contact
        return cls(key, base, overrides)


def validate(card, record, moves):
    for m in moves:
        assert card.move(m["before"], m["letter"]) == (m["spoke"], m["after"], m["ring"], m["mark"])
    seq = original(record["book"])
    examples = []
    for line, outer, ext in ((7, 58, "skam"), (15, 49, "orokeedolkain")):
        a, b = positions(record, line)
        msg = seq[a:b]
        want = TEXT[line].replace(" ", "")
        text, after = card.encode(outer, msg)
        assert text == want
        assert card.decode(outer, text) == (msg, after)
        assert card.decode(outer, text + ext) == (
            None if card.decode(after, ext) is None else (msg + card.decode(after, ext)[0], card.decode(after, ext)[1])
        )
        following = seq[b : b + 15]
        produced = card.encode(after, following)[0]
        cross = card.decode(after, ext)
        assert not produced.startswith(ext)
        examples.append(
            {
                "line": line,
                "outer": outer,
                "msg": msg,
                "written": text,
                "after": after,
                "continuation": following,
                "produced": produced,
                "expected": ext,
                "reads": cross[0] if cross else "",
            }
        )
    count = 0
    for s, c, d in product(range(1, 69), NAMES, NAMES):
        text, j = card.encode(s, c + d)
        assert card.decode(s, text) == (c + d, j)
        count += 1
    rng = np.random.default_rng(780715)
    raw = []
    for s in range(1, 69):
        for n in (33, 255):
            msg = "".join(NAMES[c] for c in rng.integers(17, size=n))
            t, j = card.encode(s, msg)
            assert card.decode(s, t) == (msg, j)
            raw.append(t)
    print("verified two steps", count, "long passages", len(raw), "examples", examples, flush=True)
    return examples


def run(directory):
    record = positives(directory)[1]
    assert record["book"] == "latin_kempis_imitatio_christi" and record["bottom"].endswith("d/al")
    moves = list(replay(record))
    key = sample_key(record)
    pinned = fixed(moves, key)
    base, edits = optimum(pinned)
    draft = Card(key, base, edits)
    write(directory / "audit_card.tsv", draft.entries())
    card = Card.load(directory)
    assert draft.rows == card.rows
    write(directory / "audit_board.tsv", card.expand())
    write(directory / "audit_examples.tsv", validate(card, record, moves))


if __name__ == "__main__":
    run(output(__doc__))
