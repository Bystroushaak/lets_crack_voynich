"""How many settings are needed when only one input at a time can reach q?"""

import random
from common import WHEEL
from common import folio
from common import steps
from common import write
from common import output
from common import samples
from common import capacity
from itertools import product
from statistics import median
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

POLICIES = {
    "qo": ("qo",),
    "k": ("qok", "qo"),
    "k_ar": ("qokar", "qok", "qo"),
    "k_t": ("qok", "qot", "qo"),
    "ar": ("qokar", "qo"),
}


@dataclass(frozen=True)
class Word:
    line: str
    slot: int
    word: str


def geometry():
    inventory = []
    for pos, ring in product(range(68), (1, 3, 4)):
        hit = WHEEL.on_spoke(pos)[ring]
        if hit and "q" in hit.signs:
            inventory.append((pos + 1, ring, hit.signs, hit.under))

    assert inventory == [(j, 1, ("q", "o", "k", "ar"), i) for j, i in [(53, 0), (54, 3), (55, 3)]]
    print("q contacts", inventory)

    for home in (7, 19, 32):
        for state, row in enumerate(steps(home - 1, 0)[0]):
            direct = [p for p, j in enumerate(row) if j == 52]
            both = [p for p, j in enumerate(row) if j in (52, 18)]
            on_item = [p for p, j in enumerate(row) if j in (52, 53, 54)]
            assert direct == [(52 + home - 1 - state) % 68]
            assert len(both) == 2 and {p % 17 for p in both} == {direct[0] % 17}
            assert len({p % 17 for p in on_item}) == 3


def chains(book):
    for group in capacity.runs(book):
        chain = []
        for record in group:
            w = record["word"]
            if w.startswith("qo") and "q" not in w[1:]:
                chain.append(Word(record["locus"], record["position"], w))
                continue

            if chain:
                yield chain
            chain = []

        if chain:
            yield chain


def cut(word, policy):
    return next(piece for piece in POLICIES[policy] if word.startswith(piece))


def trace(chain, policy):
    marks = [cut(w.word, policy) for w in chain]
    bodies = [w.word[len(m) :] for w, m in zip(chain, marks)]
    events = tuple(zip(bodies, marks[1:]))
    for i, word in enumerate(chain[:-1]):
        yield marks[i], word, events[i:]


def split(rows):
    by_input = defaultdict(lambda: defaultdict(list))
    for word, events in rows:
        if events:
            body, mark = events[0]
            by_input[body][mark].append((word, events[1:]))
    return by_input


def incompatible(rows):
    """Choose a largest set of paths that pairwise force distinct initial settings."""
    winner = [rows[0][0]]
    for children in split(rows).values():
        candidate = [w for group in children.values() for w in incompatible(group)]
        if len(candidate) > len(winner):
            winner = candidate
    return winner


def clash(a, b):
    for (x, u), (y, v) in zip(a, b):
        if x != y:
            return False
        if u != v:
            return True
    return False


def measure(groups, policy, crosscheck=False):
    by_mark = defaultdict(list)
    by_line = defaultdict(list)
    pairs = defaultdict(Counter)
    locs = defaultdict(list)

    for chain in groups:
        for i, (start, word, events) in enumerate(trace(chain, policy)):
            by_mark[start].append((word, events))
            by_line[start, word.line].append((word, events))
            target = events[0][1]
            pairs[word.word][target] += 1
            locs[word.word, target].append((word, chain[i + 1]))

    def bound(rows):
        result = incompatible(rows)
        if crosscheck:
            paths = dict(rows)
            assert all(clash(paths[a], paths[b]) for a in result for b in result if a != b)
            data = [seq for _, seq in rows]
            assert capacity.fit(data, cap=100000, n=1)[0] == len(result)
        return result

    selected = {k: bound(rows) for k, rows in by_mark.items()}
    at_line = {k: bound(rows) for k, rows in by_line.items()}
    conflicts = {k[1] for k, w in at_line.items() if len(w) > 1}
    totals = {
        "events": sum(c.total() for c in pairs.values()),
        "words": len(pairs),
        "branching": sum(len(c) > 1 for c in pairs.values()),
        "minorities": sum(c.total() - max(c.values()) for c in pairs.values()),
        "max_outputs": max(len(c) for c in pairs.values()),
        "fixed_start_min": max(map(len, selected.values())),
        "conflicting_lines": len(conflicts),
        "per_line_min": max(map(len, at_line.values())),
    }
    return totals, selected, locs, at_line


def controls():
    geometry()
    rng = random.Random(570071)
    for _ in range(100):
        sample = [
            (i, tuple((rng.randrange(2), rng.randrange(3)) for _ in range(rng.randrange(1, 5)))) for i in range(7)
        ]
        chosen = incompatible(sample)
        edges = [(i, j) for i in range(7) for j in range(i) if not clash(sample[i][1], sample[j][1])]
        largest = max(
            sum(bits) for bits in product(range(2), repeat=7) if all(not (bits[a] and bits[b]) for a, b in edges)
        )
        assert len(chosen) == largest

    for size in range(1, 7):
        words = ["qokeedy"] * size + ["qotey"]
        chain = [Word("plant.1", i + 1, w) for i, w in enumerate(words)]
        assert measure([chain], "k", True)[0]["fixed_start_min"] == size
        assert measure([chain], "qo", True)[0]["fixed_start_min"] == 1

    # Start on either setting, then write the same eedy followed by an alternating q mark.
    words = ["qokeedy", "qoteedy"] * 5
    chain = [Word("plant.2", i + 1, w) for i, w in enumerate(words)]
    assert measure([chain], "k_t", True)[0]["fixed_start_min"] == 1


def deals(groups, n):
    rng = random.Random(577108)
    sides = defaultdict(list)
    shapes = []
    for chain in groups:
        side = chain[0].line.split(".")[0]
        sides[side].extend(w.word for w in chain)
        if len(chain) > 1:
            shapes.append((side, chain))

    for _ in range(n):
        positions = Counter()
        for words in sides.values():
            rng.shuffle(words)

        shuffled = []
        for side, chain in shapes:
            j = positions[side]
            shuffled.append([Word(w.line, w.slot, sides[side][j + i]) for i, w in enumerate(chain)])
            positions[side] += len(chain)
        yield shuffled


def check_page():
    for reading in ("zl", "it", "remotefox", "paper"):
        line = folio("f66r", reading)["f66r.54"]
        words = [w.written for w in line[:4]]
        assert words == ["qokeeody", "qokeody", "qokeody", "qokar"]
        assert all(w.before == " " and not w.uncertain for w in line[1:4])

    chain = [Word("f66r.54", i + 1, w) for i, w in enumerate(words)]
    assert measure([chain], "k_ar", True)[0]["fixed_start_min"] == 2
    assert measure([chain], "k", True)[0]["fixed_start_min"] == 1


def ids(words):
    return " ".join(f"{w.line}.{w.slot}" for w in words)


def run(directory):
    controls()
    check_page()
    totals, examples, details, lines, null = [], [], [], [], []

    for name, book in samples():
        groups = list(chains(book))
        actual = {}
        for policy in POLICIES:
            counts, chosen, pairs, same = measure(groups, policy, True)
            actual[policy] = counts
            totals.append(dict(sample=name, policy=policy, **counts))

            for mark, words in sorted(chosen.items()):
                examples.append(
                    {"sample": name, "policy": policy, "first": mark, "settings": len(words), "starts": ids(words)}
                )

            for (mark, loc), words in sorted(same.items()):
                if len(words) > 1:
                    lines.append(
                        {
                            "sample": name,
                            "policy": policy,
                            "line": loc,
                            "first": mark,
                            "settings": len(words),
                            "starts": ids(words),
                        }
                    )

            for (prev, mark), sites in sorted(pairs.items()):
                a, b = sites[0]
                details.append(
                    {
                        "sample": name,
                        "policy": policy,
                        "previous": prev,
                        "next_mark": mark,
                        "count": len(sites),
                        "example": ids([a]),
                        "following": b.word,
                    }
                )

        if name != "agreement":
            continue

        runs = list(deals(groups, 199))
        for policy in ("k", "k_ar", "k_t"):
            shuffled = [measure(x, policy)[0] for x in runs]
            for metric in ("minorities", "fixed_start_min", "conflicting_lines", "per_line_min"):
                vals = [row[metric] for row in shuffled]
                val = actual[policy][metric]
                null.append(
                    {
                        "policy": policy,
                        "metric": metric,
                        "actual": val,
                        "deals": len(vals),
                        "median": median(vals),
                        "low": min(vals),
                        "high": max(vals),
                        "le": sum(n <= val for n in vals),
                        "ge": sum(n >= val for n in vals),
                    }
                )

    write(directory / "arrival.tsv", totals)
    write(directory / "witness.tsv", examples)
    write(directory / "arrivals_by_word.tsv", details)
    write(directory / "line_conflicts.tsv", lines)
    write(directory / "arrival_controls.tsv", null)


if __name__ == "__main__":
    run(output(__doc__))
