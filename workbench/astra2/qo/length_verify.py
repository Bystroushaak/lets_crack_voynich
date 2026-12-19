"""Check the physical score, a fully identified plant, and exhaustive mask optimization."""

import csv
import numpy as np
from common import write
from common import output
from length_fit import Pair
from length_fit import Paths
from length_fit import pairs
from length_fit import score
from itertools import product
from return_reader import FULL
from collections import Counter
from length_fit import evaluate
from length_fit import shuffled
from return_reader import HOMES
from return_reader import NAMES
from return_reader import START
from return_reader import decks
from return_reader import plain
from return_reader import joined
from return_reader import series
from return_reader import stroke
from return_reader import example
from return_reader import ordinary
from return_reader import read_text


def direct(deck, p, h, word, long):
    if long and not word.startswith("k"):
        return -1
    route = ordinary(deck.symbols, word[int(long) :])
    if route is None:
        return -1

    state = START
    for i in route:
        state = (state + deck.spokes[p[i]] - h) % 68
        if state in (START, 18):
            return -1
    return (START - state + h) % 17


def exhaust(deck, p, home, rows):
    counts = Counter()
    for r in rows:
        a, b = [direct(deck, p, home, r.left, long) for long in (False, True)]
        right = [direct(deck, p, home, r.right, long) >= 0 for long in (False, True)]
        counts[a, b, *right] += 1

    masks = np.arange(FULL + 1)
    result = np.zeros(len(masks), dtype=int)
    for (a, b, short, long), n in counts.items():
        first = (masks != FULL) & (a >= 0) & np.where((masks >> max(a, 0)) & 1, long, short)
        other = (masks != 0) & (b >= 0) & np.where((masks >> max(b, 0)) & 1, long, short)
        result += n * (first | other)

    best = np.flatnonzero(result == result.max())
    return min(map(int, best), key=lambda x: (x.bit_count(), x)), int(result.max()), len(best)


def planting(deck, h, mask):
    """Make every middle mark informative by returning exactly on t if a required k is read separately."""
    assert deck.k != h % 17 and 0 < mask < FULL
    j = (2 * h - deck.k) % 17
    assert deck.symbols[j] == "t"
    leg = deck.symbols[j]
    start = next(s for s in range(0, 68, 2) if stroke(deck, h, s, (START - s + h) % 17, mask).wrote == "qo")
    result = []
    for i in range(17):
        r = (2 * h - i) % 17
        body = () if r == h % 17 else (r,)
        if r == deck.k:
            f = next(z for z in range(17) if z != r and z != h % 17)
            body = (f, (r + h - f) % 17)

        left = "".join(deck.symbols[k] for k in body)
        assert not left.startswith("k")
        right = ("k" if (mask >> i) & 1 else "") + leg
        initial = (START - start + h) % 17
        seq = (initial, *body, i, j, deck.k)
        path = example(deck, h, start, mask, "".join(NAMES[z] for z in seq))
        assert joined(path).split("qo")[1:-1] == [left, right]
        result.append(Pair("plant", left, right, False, str(i)))
    return result


def compare(rows, deck, home, perm):
    paths = Paths(deck, rows)
    sums = paths.accumulate(perm[None, :])
    results = list(evaluate(paths, sums, perm[[deck.k]], home))
    _, count, _, chosen = next(row for row in results if row[0] == "mask")
    scan = exhaust(deck, perm, home, [r for r in rows if not r.held])
    assert (chosen[0], count[0]) == scan[:2]
    return scan


def check_plant():
    deck = decks()[52]
    mask = 0b10101101000100111
    planted = planting(deck, 6, mask)
    assert compare(planted, deck, 6, np.arange(17)) == (mask, 17, 1)
    print("planted", mask, "unique optimum on 17 informative pairs")


def assignment(deck, method, mask):
    if method == "short":
        return 0
    if method == "if_k":
        return 1 << deck.k
    if method == "mask":
        return mask
    return method


def can_open(rule, long):
    return rule != (0 if long else FULL)


def accepts(deck, home, bodies, rule):
    if rule == "free_all":
        return all(accepts(deck, home, (body,), "free_first") for body in bodies)

    actual = 0 if rule == "free_first" else rule
    for first in (0, 1):
        if not can_open(rule, first) or (first and not bodies[0].startswith("k")):
            continue
        text = "qo".join(bodies)[first:]
        path = read_text(deck, home, START, text, actual)
        if path is not None:
            return True
    return False


def literal(deck, h, bodies, rule):
    text = "qo" + "qo".join(bodies) + "qo"
    seen = set()
    for state in range(0, 68, 2):
        i = (START - state + h) % 17
        lead = stroke(deck, h, state, i, rule).wrote
        if lead in seen:
            continue
        seen.add(lead)
        for end in ("", "k"):
            trace = read_text(deck, h, state, text + end, rule)
            if trace is not None and trace[-1].wrote == "qo" + end:
                assert example(deck, h, state, rule, plain(trace)) == trace
                return True
    return False


def verify_decks(rows):
    shuffles = shuffled()
    inspected = 0
    for i, deck in enumerate(decks().values()):
        for perm in (shuffles[0], shuffles[37 + i]):
            compare(rows, deck, (i * 6 + 4) % 34, perm)

        paths = Paths(deck, rows)
        sums = paths.accumulate(shuffles[:1])
        for h in HOMES:
            values = paths.inputs(paths.arrivals(sums, h))
            baseline = values[0] >= 0
            compared = np.array([direct(deck, shuffles[0], h, r.left, False) != -1 for r in rows])
            assert np.array_equal(baseline[0], compared)

            for method in ("half", "direct", "if_k", "short", np.array([101075])):
                rule = method if isinstance(method, str) else method[0]
                chosen = assignment(deck, rule, 0)
                expected = score(*values, method, np.array([deck.k]))[0]
                for r, ok in zip(rows, expected):
                    assert accepts(deck, h, (r.left, r.right), chosen) == ok
                    inspected += 1

    print("12 exhaustive searches and", inspected, "individual pairs compared with a physical reader")


def stats(chains, rows, directory):
    with (directory / "length_draws.tsv").open() as handle:
        best = [r for r in csv.DictReader(handle, delimiter="\t") if r["draw"] == "0"]

    output_rows = []
    for info in best:
        method = info["rule"]
        deck = decks()[int(info["key"])]
        h = int(info["home"]) - 1
        rule = assignment(deck, method, int(info["mask"]))
        for name, held in product(("zl", "agreement", "it"), (False, True)):
            subset = [c for c in chains if c.reading == name and c.held == held]
            observed = [(r.left, r.right) for r in rows if r.source == name and r.held == held]
            panels = {
                "pairs": observed,
                "forced_short": [x for x in observed if not x[0].startswith("k")],
                "full": [c.bodies for c in subset if len(c.bodies) >= 2],
                "single": [(w,) for c in subset for w in c.bodies],
            }
            for panel, bodies in panels.items():
                ok = [accepts(deck, h, words, rule) for words in bodies]
                if name == "zl" and panel == "pairs":
                    assert sum(ok) == int(info["held" if held else "train"])
                    if not method.startswith("free"):
                        for words, good in zip(bodies, ok):
                            assert literal(deck, h, words, rule) == good

                output_rows.append(
                    {
                        "rule": method,
                        "key": deck.number,
                        "home": h + 1,
                        "sample": name,
                        "part": "held" if held else "train",
                        "panel": panel,
                        "ok": sum(ok),
                        "sites": len(ok),
                    }
                )

    write(directory / "length_checks.tsv", output_rows)


def run(directory):
    check_plant()
    chains = list(series())
    rows = list(pairs(chains))
    zl = [r for r in rows if r.source == "zl"]
    verify_decks(zl)
    deck = decks()[52]
    assert sum(accepts(deck, 6, (b,), 0) for c in chains if c.reading == "zl" for b in c.bodies) == 1355
    stats(chains, rows, directory)


if __name__ == "__main__":
    run(output(__doc__))
