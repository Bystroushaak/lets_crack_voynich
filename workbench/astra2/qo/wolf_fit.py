"""
Look for a one-home fixed alphabet printing Sacchetti's three cries on f108v.40.
"""

from line40 import LINE
from read54 import slot
from common import write
from read54 import cycle
from common import output
from inner54 import inner
from fixed54 import encode
from qor_chain import fill
from qor_chain import safe
from qor_chain import guard
from qor_chain import copies
from collections import Counter

CALL = tuple("keedy")
GOAL = frozenset(["k", "e", "d", "y", "t", "o", "she", "aiin", "al", "ar"])
MARKS = (
    ("d", "aiin"),
    ("she", "e", "al"),
    *(("qo", *CALL),) * 3,
    ("qo", "t", "e", "y"),
    ("qo", "k", "e", "e", "y"),
    ("qo", "k", "e", "e", "y"),
    tuple("otedy"),
    ("qo", "t", "aiin"),
)
LEFT = sum(MARKS[:2], ())


def solve():
    assert " ".join("".join(v) for v in MARKS) == LINE
    assert safe(GOAL, True)
    mapped = {"t": 15}
    rules = ("k", "e", "d", "y", "o", "aiin", "she", "al", "ar")
    assert set(rules) | {"t"} == GOAL
    suffixes = (sum(MARKS[7:9], ())[1:], MARKS[5][1:], MARKS[6][1:], MARKS[9][1:])
    prefixes = (("d", "she", "d", "y"), ("k", "ar"))

    def assign(depth, taken, h, letter_o):
        if depth == 4:
            letter_o = guard(h, h, CALL, mapped)
            if letter_o is None or slot(letter_o) in {mapped[c] for c in "kedyt"}:
                return
            letter_o = slot(letter_o)
        if depth == 5 and any(guard(h, h, u, mapped) is None for u in suffixes[:3]):
            return
        if depth == 6 and guard(h, h, suffixes[3], mapped) is None:
            return
        if depth == 8:
            if mapped["al"] == letter_o:
                return
            initial = slot(mapped["t"] - sum(h - mapped[w] for w in LEFT))
            if guard(initial, h, LEFT, mapped) is None:
                return
        if depth == len(rules):
            if not all(any(guard(i, h, x, mapped) is not None for i in range(1, 18)) for x in prefixes):
                return
            extra = fill(GOAL, frozenset(range(1, 18)) - taken, True)
            if extra is None:
                return
            yield h, letter_o, mapped.copy(), dict(extra)
            return
        mark = rules[depth]
        for j in inner(mark):
            if j in taken:
                continue
            mapped[mark] = j
            yield from assign(depth + 1, taken | {j}, h, letter_o)

    for h in range(1, 18):
        if h == 15:
            continue
        yield from assign(0, {15}, h, None)


def evaluate(h, letter_o, positions, extra):
    for marks in copies(positions):
        for home in range(h, 69, 17):
            entry = cycle(53 + sum(home - marks[w] for w in LEFT) + home - marks["t"])
            p = guard(cycle(53 + home - entry), home, LEFT, marks)
            assert cycle(p) == marks["t"]
            under = cycle(guard(home, home, CALL, marks))
            assert slot(under) == letter_o
            yield {
                "home": home,
                "constant": slot(home),
                "outer": entry,
                "q1": marks["t"],
                "q2": under,
                "o": letter_o,
                "layout": encode(marks),
                "extra": encode(extra),
            }


def run(folder):
    scores = Counter()
    best = {}
    nn = 0
    for h, letter_o, positions, extra in solve():
        scores[h] += 1
        for record in evaluate(h, letter_o, positions, extra):
            nn += 1
            base = record["home"]
            key = (
                record["outer"] != base,
                record["outer"] != 53,
                record["outer"] > 17,
                record["outer"],
                record["layout"],
                record["extra"],
            )
            if base not in best or key < best[base][0]:
                best[base] = key, record
    print(scores, nn, flush=True)
    records = [v for j, (k, v) in sorted(best.items())]
    print(records[:2], flush=True)
    if records:
        write(folder / "wolf_best.tsv", records)
        write(folder / "wolf_counts.tsv", [{"home": h, "layouts": scores[h]} for h in range(1, 18)])


if __name__ == "__main__":
    run(output(__doc__))
