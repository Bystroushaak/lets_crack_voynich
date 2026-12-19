"""
Find and verify small incompatible subsets of the pooled word examples on f82r and f84v.
"""

from common import write
from pathlib import Path
from common import output
from look_source import SLOTS
from look_check import options
from look_pool import physical
from collections import Counter
from functools import lru_cache
from look_pool import book_data
from look_source import LETTERS
from look_source import TARGETS
from itertools import combinations
from collections import defaultdict
from collections.abc import Iterator

EXTRA = {"f82r": ("raiin",), "f84v": ("qoeedy", "ykedy")}
KEY = "liraeoug"
W = TARGETS + sum(EXTRA.values(), ())
X = tuple(tuple(SLOTS.index(x) for x in options(w, "free")[0][1]) for w in W)
for w in W:
    assert len(options(w, "free")) == 1


def form(key: str, i: int) -> str:
    return "".join(key[x] for x in X[i])


def signature(xs) -> tuple[int, ...]:
    order = {}
    return tuple(order.setdefault(x, len(order)) for x in xs)


def finder(words: Counter[str]):
    """Index words on the letter positions already fixed by the rest of the constraint."""
    matches = defaultdict(list)
    for w, n in words.most_common():
        if 2 <= len(w) <= 6:
            matches[signature(w)].append(w)
    lists = tuple(tuple(matches[signature(x)]) for x in X)

    @lru_cache(None)
    def project(i: int, indices: tuple[int, ...]):
        result = defaultdict(list)
        for word in lists[i]:
            result["".join(word[j] for j in indices)].append(word)
        return dict(result)

    def extend(todo: tuple[int, ...], given: dict[int, str]) -> str:
        if not todo:
            return "".join(given.get(i, "_") for i in range(len(SLOTS)))
        smallest = None
        for i in todo:
            cols = tuple(j for j, k in enumerate(X[i]) if k in given)
            fixed = "".join(given[X[i][j]] for j in cols)
            choices = project(i, cols).get(fixed, ())
            if not choices:
                return ""
            if smallest is None or len(choices) < len(smallest[1]):
                smallest = (i, choices)
        current, choices = smallest
        remaining = tuple(i for i in todo if i != current)
        for word in choices:
            key = given | dict(zip(X[current], word, strict=True))
            if len(set(key.values())) != len(key):
                continue
            if hit := extend(remaining, key):
                return hit
        return ""

    def search(indices):
        solution = extend(tuple(indices), {})
        if solution:
            assert all(form(solution, i) in words for i in indices)
        return solution

    return search


def checks() -> None:
    assert len(set(KEY)) == 8
    for extra in EXTRA.values():
        idx = tuple(W.index(w) for w in TARGETS + extra)
        plant = Counter(form(KEY, i) for i in idx)
        assert finder(plant)(idx) == KEY
        for w in plant:
            smaller = Counter({t: 1 for t in plant if t != w})
            assert not finder(smaller)(idx)
    assert len(LETTERS) == 17


def minimize(label: str, words: Counter[str], pages: dict, examples: list[dict]) -> Iterator[dict]:
    search = finder(words)
    for page, extra in EXTRA.items():
        subset = tuple(W.index(t) for t in TARGETS + extra)
        assert all(pages[1, page][W[i]] for i in subset)
        conflicts = []
        for n in range(1, len(subset) + 1):
            for ix in combinations(subset, n):
                known = any(bad <= set(ix) for bad in conflicts)
                result = "" if known else search(ix)
                minimal = not known and not result
                local = [
                    p for (s, p), counts in pages.items() if s == 1 and p != "all" and all(counts[W[i]] for i in ix)
                ]
                info = {
                    "source": label,
                    "page": page,
                    "size": n,
                    "words": " ".join(W[i] for i in ix),
                    "possible": int(bool(result)),
                    "minimal": int(minimal),
                    "strict_pages": len(local),
                }
                if minimal:
                    conflicts.append(set(ix))
                    print(label, page, "minimal", n, info["words"], "on", len(local), "sides", flush=True)
                    for dropped in ix:
                        key = search(tuple(j for j in ix if j != dropped))
                        assert key
                        kept = [form(key, k) for k in ix]
                        assert not words[form(key, dropped)]
                        examples.append(
                            {
                                **info,
                                "omit": W[dropped],
                                "key": key,
                                "forms": " ".join(kept),
                                "n": " ".join(str(words[t]) for t in kept),
                            }
                        )
                yield {**info, "key": result, "forms": " ".join(form(result, i) for i in ix) if result else ""}


def run(folder: Path) -> None:
    checks()
    pages = physical()
    pool, origins = book_data()
    raw = Counter()
    for data in origins.values():
        for counter in data.values():
            raw.update(counter)
    assert sum(pool.values()) == sum(raw.values())
    examples = []
    rows = []
    for group, words in (("folded", pool), ("literal", raw)):
        print(group, len(words), sum(words.values()), flush=True)
        rows.extend(minimize(group, words, pages, examples))
    write(folder / "look_min.tsv", rows)
    write(folder / "look_min_examples.tsv", examples)


if __name__ == "__main__":
    run(output(__doc__))
