"""
Bound isolated-word coverage with arbitrary two-input lookahead at I586 contact (3,1).
"""

import warnings
import numpy as np
from common import write
from look_check import Q
from pathlib import Path
from common import output
from look_two import SLOTS
from look_two import TABLE
from look_two import command
from collections import deque
from itertools import product
from look_check import sample
from look_check import options
from collections import Counter
from functools import lru_cache
from scipy.optimize import milp
from look_check import POSITIONS
from scipy.optimize import Bounds
from itertools import combinations
from collections import defaultdict
from scipy.sparse import coo_matrix
from scipy.optimize import LinearConstraint

CONTEXTS = tuple(t for n in range(3) for t in product(POSITIONS, repeat=n))
INDEX = {t: i for i, t in enumerate(CONTEXTS)}
MUST = ("qokain", "qokaiin", "qokeedy")
Candidate = tuple[int, ...]
Alternatives = tuple[Candidate, ...]
Edge = tuple[int, int]


def following(context: SLOTS) -> tuple[str, str]:
    return (TABLE[1][context[0] - 1] if context else "", TABLE[0][context[1] - 1] if len(context) > 1 else "")


def cell(k: int) -> str:
    return Q[k % 3] + "".join(following(CONTEXTS[k // 3]))


def label(k: int) -> str:
    return ".".join(map(str, (1, *CONTEXTS[k // 3]))) + "=" + Q[k % 3]


def translate(code: tuple[int, ...], p: int, path: SLOTS) -> str:
    out = []
    for j, x in enumerate(path):
        arm = (p - 1 - j) % 4
        if arm == 2 and x == 1:
            out.append(Q[code[INDEX[path[j + 1 : j + 3]]]])
        else:
            out.append(TABLE[arm][x - 1])
    return "".join(out)


@lru_cache(None)
def alternatives(word: str) -> Alternatives:
    """A path needs one selected length per distinct variable context in the word."""
    ways = set()
    for p, path in options(word, "free"):
        active = {i: INDEX[path[i + 1 : i + 3]] for i, x in enumerate(path) if (p - i - 1) % 4 == 2 and x == 1}
        if not active:
            return ((),)
        loc = sorted(set(active.values()))
        for values in product(range(3), repeat=len(loc)):
            sel = dict(zip(loc, values, strict=True))
            ink = "".join(
                Q[sel[active[j]]] if j in active else TABLE[(p - j - 1) % 4][x - 1] for j, x in enumerate(path)
            )
            if ink == word:
                ways.add(tuple(3 * i + sel[i] for i in loc))
    return tuple(sorted(ways))


def hits(ways: Alternatives, code: tuple[int, ...]) -> bool:
    return any(all(code[k // 3] == k % 3 for k in joint) for joint in ways)


def totals(words: Counter[str], code: tuple[int, ...]) -> int:
    return sum(n for w, n in words.items() if hits(alternatives(w), code))


def conflict_edges() -> tuple[set[Edge], set[Edge]]:
    """Compare possible outputs including a terminator or one additional ordinary stroke."""
    phrases = defaultdict(list)
    for k in range(3 * len(CONTEXTS)):
        lead = cell(k)
        phrases[lead + "$"].append(k)
        if len(CONTEXTS[k // 3]) == 2:
            for w in TABLE[3]:
                phrases[lead + w].append(k)
    ends = set()
    longer = set()
    for w, starts in phrases.items():
        for i in range(1, len(w) + 1):
            for a, b in product(starts, phrases.get(w[:i], ())):
                if a // 3 == b // 3:
                    continue
                pair = min(a, b), max(a, b)
                longer.add(pair)
                if i == len(w):
                    ends.add(pair)
    return ends, longer


def join(a: int, b: int) -> tuple[SLOTS, SLOTS] | None:
    """After the two prepared letters, append only ordinary contacts until both texts match."""
    left, right = cell(a), cell(b)
    if not (left.startswith(right) or right.startswith(left)):
        return None
    initial = 4 if len(CONTEXTS[a // 3]) == 2 else 0
    other = 4 if len(CONTEXTS[b // 3]) == 2 else 0
    queue = deque([(left, right, initial, other, (), ())])
    seen = set()
    while queue:
        l, r, p, q, u, v = queue.popleft()
        if l == r:
            return u, v
        if not (l.startswith(r) or r.startswith(l)):
            continue
        side = len(l) < len(r)
        arm = p if side else q
        if not arm:
            continue
        state = (l[len(r) :], r[len(l) :], p, q)
        if state in seen:
            continue
        seen.add(state)
        nxt = arm - 1 if arm != 1 else 4
        for i, mark in enumerate(TABLE[arm - 1], 1):
            if arm == 3 and i == 1:
                continue
            if side:
                queue.append((l + mark, r, nxt, q, (*u, i), v))
            else:
                queue.append((l, r + mark, p, nxt, u, (*v, i)))
    return None


def witnesses(folder: Path) -> tuple[set[Edge], set[Edge], set[Edge]]:
    ends, sufficient = conflict_edges()
    necessary = set()
    rows = []
    for a, b in sorted(sufficient):
        extra = join(a, b)
        if extra is None:
            continue
        u, v = extra
        left = (1, *CONTEXTS[a // 3], *u)
        right = (1, *CONTEXTS[b // 3], *v)
        assert left != right
        code = [1] * len(CONTEXTS)
        code[a // 3], code[b // 3] = a % 3, b % 3
        ink = translate(tuple(code), 3, left)
        assert ink == translate(tuple(code), 3, right)
        assert all(j % 4 or x != 1 for path in (left, right) for j, x in enumerate(path) if j)
        necessary.add((a, b))
        rows.append(
            {
                "left": label(a),
                "right": label(b),
                "first": " ".join(map(str, left)),
                "second": " ".join(map(str, right)),
                "ink": ink,
                "same_end": int((len(left) - len(right)) % 4 == 0),
            }
        )
    assert ends <= necessary <= sufficient
    write(folder / "look_conflicts.tsv", rows)
    return ends, necessary, sufficient


def fit(
    weights: Counter[Alternatives], edges: set[Edge], prior: tuple[int, ...], pinned: tuple[str, ...]
) -> tuple[int, tuple[int, ...]]:
    """Primary objective: cover occurrences. Among ties keep as many prior choices as possible."""
    size = len(CONTEXTS)
    loss = [-int(k % 3 == prior[k // 3]) for k in range(size * 3)]
    rows = []
    cols = []
    data = []
    low = []
    high = []

    def limit(ids: list[int], lo: float, hi: float, negative: bool = False) -> None:
        for i, k in enumerate(ids):
            rows.append(len(low))
            cols.append(k)
            data.append(-1.0 if negative and i else 1.0)
        low.append(lo)
        high.append(hi)

    for i in range(size):
        limit([3 * i, 3 * i + 1, 3 * i + 2], 1, 1)
    for a, b in sorted(edges):
        limit([a, b], 0, 1)
    for w in pinned:
        use = alternatives(w)
        assert len(use) == len(use[0]) == 1
        limit([use[0][0]], 1, 1)
    for cases, n in sorted(weights.items()):
        if not cases or cases == ((),):
            continue
        ways = []
        for path in cases:
            if len(path) == 1:
                ways.append(path[0])
                continue
            index = len(loss)
            loss.append(0)
            for k in path:
                limit([index, k], -np.inf, 0, True)
            ways.append(index)
        claim = len(loss)
        loss.append(-n * (size + 1))
        limit([claim, *ways], -np.inf, 0, True)
    matrix = coo_matrix((data, (rows, cols)), shape=(len(low), len(loss))).tocsc()
    integers = np.array([1] * (3 * size) + [0] * (len(loss) - 3 * size))
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Unrecognized options detected.*threads")
        result = milp(
            np.array(loss, dtype=float),
            integrality=integers,
            bounds=Bounds(0, 1),
            constraints=LinearConstraint(matrix, low, high),
            options={"threads": 1, "mip_rel_gap": 0.0},
        )
    assert result.success and result.mip_gap == 0
    code = tuple(map(int, result.x[: 3 * size].reshape((-1, 3)).argmax(axis=1)))
    assert not any(code[a // 3] == a % 3 and code[b // 3] == b % 3 for a, b in edges)
    assert all(hits(alternatives(w), code) for w in pinned)
    total = sum(n for cases, n in weights.items() if hits(cases, code))
    saved = sum(x == y for x, y in zip(code, prior, strict=True))
    assert round(result.fun) == -(total - weights.get(((),), 0)) * (size + 1) - saved
    return total, code


def early(s: str, t: str) -> int:
    """First rule from the plan, used only to break ties."""
    if s.endswith("i") and t.startswith("i"):
        return 2
    return int(not (s.startswith("o") and not t.startswith("a")))


def separates(a: int, b: int) -> bool:
    """Compare four input pieces, then at most the initial sign of P3, including termination."""

    def forms(k: int) -> set[str]:
        prefix = cell(k)
        endings = {prefix + "$"}
        if len(CONTEXTS[k // 3]) == 2:
            tails = {w[0] for w in TABLE[2]} | {"$"}
            endings.update(prefix + w + z for w in TABLE[3] for z in tails)
        return endings

    left, right = forms(a), forms(b)
    return not any(x[:i] in ys for xs, ys in ((left, right), (right, left)) for x in xs for i in range(1, len(x) + 1))


def incompatible(a: Alternatives, b: Alternatives, hard: set[Edge]) -> bool:
    """Each disjunctive path on the left excludes every disjunctive path on the right."""
    return all(
        any(i != j and (i // 3 == j // 3 or (min(i, j), max(i, j)) in hard) for i in u for j in v) for u in a for v in b
    )


def limit_by_hand(folder: Path, train: Counter[str], weights: Counter[Alternatives], hard: set[Edge]) -> int:
    """Compute an independent upper bound by exhaustive search on small, disjoint word groups."""
    units = set(weights) - {(), ((),)}
    assert all(len(path) == 1 for a in units for path in a)
    graph = {a: {b for b in units if incompatible(a, b, hard)} for a in units}
    clusters = []
    todo = set(units)
    while todo:
        component = {min(todo)}
        while fresh := set().union(*(graph[a] for a in component)) - component:
            component |= fresh
        todo -= component
        if len(component) > 1:
            clusters.append(sorted(component))
    by = defaultdict(Counter)
    for w, n in train.items():
        by[alternatives(w)][w] = n
    loss = 0
    report = []
    for index, cl in enumerate(clusters, 1):
        assert len(cl) <= 10
        local = 0
        for n in range(1, len(cl) + 1):
            for subset in combinations(cl, n):
                if not any(x in graph[y] for x, y in combinations(subset, 2)):
                    local = max(local, sum(weights[x] for x in subset))
        full = sum(weights[x] for x in cl)
        loss += full - local
        for j, g in enumerate(cl, 1):
            report.append(
                {
                    "group": index,
                    "id": j,
                    "tokens": weights[g],
                    "example": by[g].most_common(1)[0][0],
                    "choices": " or ".join(label(k) for path in g for k in path),
                    "excludes": " ".join(str(i + 1) for i, z in enumerate(cl) if z in graph[g]),
                    "group_loss": full - local,
                    "words": " ".join(f"{w}={n}" for w, n in by[g].most_common()),
                }
            )
    write(folder / "look_groups.tsv", report)
    possible = sum(n for g, n in weights.items() if g)
    assert possible == sum(n for w, n in train.items() if options(w, "free"))
    print("Hand bound", len(clusters), "groups,", possible, "minus", loss, "=", possible - loss)
    return possible - loss


def run(folder: Path) -> None:
    ends, hard, firm = witnesses(folder)
    print("Pairs", len(ends), len(hard), len(firm))
    early_code = tuple(early(*following(t)) for t in CONTEXTS)
    brief = tuple(Q.index(command(*following(t))) for t in CONTEXTS)
    assert Counter(brief) == {0: 304, 1: 1, 2: 2}
    panels = {}
    for src in ("zl", "it"):
        data = list(sample(src))
        for fold in (1, 0):
            panels[src, ("even", "odd")[fold]] = Counter(w for _, f, line in data if f == fold for w in line)
    train = panels["zl", "odd"]
    weights = Counter()
    for word, n in train.items():
        weights[alternatives(word)] += n
    best, code = fit(weights, hard, early_code, MUST)
    fast, short = fit(weights, firm, early_code, MUST)
    assert fit(weights, hard, early_code, ())[0] == best == limit_by_hand(folder, train, weights, hard)
    assert fit(weights, firm, early_code, ())[0] == fast
    rows = []
    for name, key in (("initial", early_code), ("brief", brief), ("four", short), ("best", code)):
        residual = [(a, b) for a, b in sorted(firm) if key[a // 3] == a % 3 and key[b // 3] == b % 3]
        assert all(separates(a, b) for a, b in residual)
        assert not residual or name == "best"
        print(name, "additional follow-up", [(cell(a), cell(b)) for a, b in residual])
        for (src, fold), counter in panels.items():
            n = totals(counter, key)
            check = Counter()
            for word, weight in counter.items():
                paths = [(p, x) for p, x in options(word, "free") if translate(key, p, x) == word]
                assert len(paths) == len({p for p, x in paths})
                if name == "brief":
                    assert tuple(paths) == options(word, "two")
                if paths:
                    check["ok"] += weight
                    if word.startswith("q"):
                        check["q"] += weight
                    if len(paths) > 1:
                        check["unknown"] += weight
            assert check["ok"] == n
            rows.append(
                {
                    "variant": name,
                    "src": src,
                    "fold": fold,
                    "tokens": counter.total(),
                    "covered": n,
                    "q": check["q"],
                    "unknown_start_multiple": check["unknown"],
                    "extra_pairs": len(residual),
                }
            )
    write(folder / "look_max.tsv", rows)
    write(
        folder / "look_best.tsv",
        [
            {
                "context": " ".join(map(str, c)) or "$",
                "P2": following(c)[0] or "$",
                "P1": following(c)[1] or "$",
                "initial": Q[early_code[i]],
                "brief": Q[brief[i]],
                "four": Q[short[i]],
                "best": Q[code[i]],
            }
            for i, c in enumerate(CONTEXTS)
        ],
    )
    print("Full coverage counts", [(x["variant"], x["covered"]) for x in rows])


if __name__ == "__main__":
    run(output(__doc__))
