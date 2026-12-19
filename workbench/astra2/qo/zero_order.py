"""
Keep whole words, every initial q word, and the number of words at a site.
"""

import random
from common import write
from common import output
from zero_free import make
from zero_gaps import NINE
from zero_gaps import data
from zero_gaps import menu
from zero_free import solve
from zero_gaps import FROZEN
from zero_free import accepts
from collections import Counter
from functools import lru_cache
from zero_words import consensus
from collections import defaultdict
from tempfile import TemporaryDirectory

SEED = 905385
cached_menu = lru_cache(None)(menu)


def deal(items, rng, mode):
    if mode == "actual":
        return items
    if mode == "inside":
        return [(seq[0], *rng.sample(seq[1:], len(seq) - 1)) for seq in items]
    groups = defaultdict(list)
    for seq in items:
        groups[len(seq)].append(seq[1:])
    for group in groups.values():
        rng.shuffle(group)
    return [(v[0], *groups[len(v)].pop()) for v in items]


def check(func, items, rng, mode, seed):
    mixed = deal(items, rng, mode)
    assert Counter(w for v in items for w in v) == Counter(w for v in mixed for w in v)
    assert all(v[0] == u[0] and len(v) == len(u) for u, v in zip(items, mixed, strict=True))
    forms = {"".join(v): cached_menu("".join(v)) for v in mixed}
    assert all(forms.values())
    failed = {w for w, t in forms.items() if not accepts(t, FROZEN)}
    counts = solve(func, forms, NINE)[0]
    assert counts[-1] > 0 or failed
    return {
        "test": mode,
        "trial": seed,
        "n": len(items),
        "different": sum(x != y for x, y in zip(items, mixed, strict=True)),
        "unique": len(forms),
        "frozen": sum("".join(v) in failed for v in mixed),
        "survivors": counts[-1],
        "steps": " ".join(map(str, counts)),
    }


def run(folder):
    rng = random.Random(SEED)
    items = list(data(folder, consensus()))
    with TemporaryDirectory() as temp:
        f = make(temp)
        rows = [check(f, items, rng, "actual", 0)]
        print(rows[0], flush=True)
        for mode in ("between", "inside"):
            for j in range(199):
                rows.append(check(f, items, rng, mode, j))
            cases = [r for r in rows if r["test"] == mode]
            print(
                mode,
                Counter(x["survivors"] for x in cases).most_common(10),
                sum(x["frozen"] == 0 for x in cases),
                min(x["frozen"] for x in cases),
                flush=True,
            )
    write(folder / "zero_order.tsv", rows)


if __name__ == "__main__":
    run(output(__doc__))
