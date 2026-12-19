"""Check how readily the physical reader can fit other inputs to the same three spellings."""

import random
from herbal import CORE
from herbal import TAIL
from common import write
from herbal import HOMES
from herbal import NAMES
from herbal import solve
from common import output
from herbal import Writer
from herbal import verify
from collections import Counter
from patterns import references

PHRASE = "sucuseiuscumfulu"
SOURCE = "latin_herbarium_egerton747"


def setup(message):
    assert len(message) == 16
    return ((message[13:], TAIL[1]), (message[:6], CORE[0][1]), (message[6:13], CORE[1][1]))


def half_rule(writer):
    table = {}
    for s, row in writer.table.items():
        table[s] = {
            k: (p, j, ("qo" if p < 34 else "q") if text.startswith("q") else text) for k, (p, j, text) in row.items()
        }
    return Writer(writer.home, writer.perm, table, writer.count)


def try_set(message):
    routes = setup(message)
    assert len({message[j] for j in (0, 6, 13)}) == 3
    nodes = 0
    for rank, h in enumerate(HOMES, 1):
        info = {}
        variant = solve(h, routes, stats=info)
        nodes += info["nodes"]
        if variant:
            for m, steps in routes:
                assert variant.joined(m) == "".join(steps)
                assert variant.inverse("".join(steps)) == m
            if rank % 10 == 0 or message == PHRASE:
                verify(variant, routes)
            return {"home": h + 1, "rank": rank, "nodes": nodes}
    return {"home": 0, "rank": 0, "nodes": nodes}


def inputs(n):
    seq = next(raw for name, raw in references() if name == SOURCE)
    text = "".join(NAMES[i] for i in seq)
    assert text[36692:36716] == "detur" + PHRASE + "ere"
    assert text[36697 : 36697 + len(PHRASE)] == PHRASE
    yield "selected", 36697, PHRASE
    rng = random.Random(3669222)
    for mode in ("permuted", "excerpt"):
        used = set()
        while len(used) < n:
            if mode == "permuted":
                start = -1
                msg = "".join(rng.sample(PHRASE, len(PHRASE)))
                assert Counter(msg) == Counter(PHRASE)
            else:
                start = rng.randrange(len(text) + 1 - len(PHRASE))
                msg = text[start : start + len(PHRASE)]
            if msg == PHRASE or msg in used or len({msg[k] for k in (0, 6, 13)}) != 3:
                continue
            used.add(msg)
            yield mode, start, msg


def run(directory):
    rows = []
    for i, (mode, start, msg) in enumerate(inputs(199)):
        result = try_set(msg)
        rows.append(dict(mode=mode, start=start, text=msg, **result))
        if i % 50 == 0:
            print(i, result, flush=True)
    write(directory / "herbal_controls.tsv", rows)
    summary = []
    for mode in ("selected", "permuted", "excerpt"):
        pool = [r for r in rows if r["mode"] == mode]
        summary.append(
            {
                "mode": mode,
                "trials": len(pool),
                "passed": sum(r["rank"] > 0 for r in pool),
                "as_early": sum(0 < r["rank"] <= rows[0]["rank"] for r in pool),
            }
        )
    write(directory / "herbal_ease.tsv", summary)
    print(summary, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
