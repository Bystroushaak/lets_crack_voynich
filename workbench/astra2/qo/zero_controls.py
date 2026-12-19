"""
Controls on nine ordinary shifts. Keep the end of each known prefix under shuffling.
"""

import random
import tempfile
from common import write
from inner54 import cuts
from common import output
from zero_free import make
from zero_free import ORDER
from zero_free import menus
from zero_free import solve
from zero_words import CORE
from inner54 import footprint
from zero_words import gather
from zero_words import options
from collections import Counter
from zero_verify import EXCLUDE
from bodies_next import read_tsv
from zero_words import consensus

NINE = ORDER[:9]
SEED = 905384


def deal(rng, text):
    source = list(options(text))
    longest, seq = source[-1]
    pool = [u for u in seq if u in NINE]
    if len(set(pool)) < 2:
        return tuple(v for q, v in source)
    for _ in range(500):
        rng.shuffle(pool)
        queue = iter(pool)
        changed = longest + "".join(next(queue) if c in NINE else c for c in seq)
        sample = list(options(changed))
        if [q for q, v in sample] == [q for q, v in source]:
            assert all(
                tuple(x in NINE for x in path) == tuple(x in NINE for x in new)
                for (_, path), (_, new) in zip(source, sample, strict=True)
            )
            return tuple(v for q, v in sample)
    raise RuntimeError(text)


def settings(f, forms, tag):
    values, x, _ = solve(f, forms, NINE)
    best = " ".join(map(str, x[-1, :9])) if values[-1] else ""
    return {
        "test": tag,
        "forms": len(forms),
        "survive": values[-1],
        "steps": " ".join(map(str, values)),
        "example": best,
    }


def popular(folder):
    _, _, pool = gather(consensus())
    rows = []
    for unit in CORE:
        choices = [w for w in pool if all(unit in footprint(t) for t in cuts(w))]
        if not choices:
            print("No simple witness", unit, flush=True)
            continue
        w = min(choices, key=lambda w: (-len(pool[w]), len(w), w))
        pages = {x.split(".")[0] for x in pool[w]}
        rows.append(
            {
                "unit": unit,
                "word": w,
                "sites": len(pool[w]),
                "pages": len(pages),
                "locations": " ".join(pool[w]),
                "options": " ".join("|".join(p) for p in cuts(w)),
            }
        )
    assert len(rows) == len(CORE)
    write(folder / "zero_common.tsv", rows)


def run(folder):
    all_rows = [r for r in read_tsv(folder / "zero_intervals.tsv") if r["core"] == "1"]
    rows = [r for r in all_rows if r["page"] not in EXCLUDE]
    forms = menus(rows)
    assert len(forms) == 635
    rng = random.Random(SEED)
    with tempfile.TemporaryDirectory() as temp:
        f = make(temp)
        results = [settings(f, forms, "actual")]
        for j in range(199):
            mixed = {w: deal(rng, w) for w in forms}
            results.append(settings(f, mixed, j))
            if j % 40 == 39:
                print(j + 1, Counter(r["survive"] for r in results[1:]).most_common(7), flush=True)
        write(folder / "zero_deals.tsv", results)
        print("deals", Counter(r["survive"] for r in results[1:]).most_common(15), flush=True)
    popular(folder)


if __name__ == "__main__":
    run(output(__doc__))
