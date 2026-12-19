"""Move the optional cut from k to o. Test both initial states on the same q triples."""

import numpy as np
from common import write
from common import output
from length_fit import fit
from length_fit import Pair
from length_fit import Paths
from length_fit import pairs
from itertools import product
from itertools import pairwise
from return_reader import FULL
from length_fit import evaluate
from length_fit import shuffled
from return_reader import BareQ
from return_reader import NAMES
from return_reader import START
from return_reader import decks
from return_reader import plain
from return_reader import joined
from return_reader import series
from return_reader import stroke
from return_reader import example
from return_reader import read_text

LABEL = {
    "short": "q",
    "long": "qo",
    "direct": "direct_qo",
    "half": "half_qo",
    "if_k": "if_o",
    "mask": "mask",
    "free_first": "free_then_q",
    "free_first_long": "free_then_qo",
    "free_all": "free_all",
}
BASE = ("short", "long", "free_first", "free_first_long")


def plant():
    d, h = decks()[52], 6
    secret = 0b10001010011001101
    rule = BareQ(secret)
    p = next(s for s in range(0, 68, 2) if stroke(d, h, s, (START - s + h) % 17, rule).wrote == "q")
    o = d.symbols.index("o")
    partner = (2 * h - o) % 17
    assert partner != o and partner != h
    targets = []
    for i in range(17):
        k = (2 * h - i) % 17
        route = () if k == h else (k,)
        if k == o:
            a = next(z for z in range(17) if z != h and z != o)
            route = (a, (k + h - a) % 17)
        path = ((START - p + h) % 17, *route, i, partner, o)
        encoded = example(d, h, p, rule, "".join(NAMES[j] for j in path))
        a, b = joined(encoded).split("q")[1:-1]
        assert not a.startswith("o") and b.startswith("o") == bool(secret & (1 << i))
        targets.append(Pair("plant", a, b, False, str(i)))

    paths = Paths(d, targets, extra="o")
    sums = paths.accumulate(np.arange(17)[None, :])
    found = next(iter(evaluate(paths, sums, np.array([o]), h, ("mask",))))
    assert found[1][0] == 17 and found[3][0] == secret
    print("short q plant recovered", secret, flush=True)


def permit(deck, h, policy, mask, bodies):
    if policy == "free_all":
        return all(permit(deck, h, "free_first", 0, (w,)) for w in bodies)
    if policy in ("free_first", "free_first_long"):
        rule = BareQ(FULL if policy == "free_first_long" else 0)
        text = "q".join(bodies)
        return any(
            read_text(deck, h, START, text[i:], rule) is not None for i in range(1 + int(bodies[0].startswith("o")))
        )

    recipe = {"short": 0, "long": FULL, "if_k": 1 << deck.symbols.index("o"), "mask": int(mask)}
    rule = BareQ(recipe.get(policy, policy))
    text = "q" + "q".join(bodies) + "q"
    seen = set()
    for before in range(0, 68, 2):
        i = (START - before + h) % 17
        mark = stroke(deck, h, before, i, rule).wrote
        if mark in seen:
            continue
        seen.add(mark)

        for tail in ("", "o"):
            trace = read_text(deck, h, before, text + tail, rule)
            if trace and trace[-1].wrote == "q" + tail:
                assert example(deck, h, before, rule, plain(trace)) == trace
                return True
    return False


def verify(winners, chains):
    for name, split in product(("zl", "agreement", "it"), (True, False)):
        strings = [c.bodies for c in chains if c.reading == name and c.held == split and len(c.bodies) >= 2]
        triples = [x for chain in strings for x in pairwise(chain)]
        panels = {
            "pairs": triples,
            "full": strings,
            "both_o": [t for t in triples if all(x.startswith("o") for x in t)],
            "forced_short": [t for t in triples if not t[0].startswith("o")],
        }
        for key, data in winners.items():
            train, held, number, home, mask = data[:, 0]
            deck = decks()[number]
            for label, inputs in panels.items():
                ok = sum(permit(deck, int(home) - 1, key, mask, text) for text in inputs)
                if name == "zl" and label == "pairs":
                    assert (held if split else train) == ok
                yield {
                    "sample": name,
                    "part": "held" if split else "train",
                    "panel": label,
                    "rule": LABEL[key],
                    "ok": ok,
                    "sites": len(inputs),
                }


def run(directory):
    plant()
    chains = list(series("q"))
    items = [row for row in pairs(chains) if row.source == "zl"]
    print("training and held", sum(not r.held for r in items), sum(r.held for r in items), flush=True)
    winners, records = fit(items, shuffled(), extra="o", policies=tuple(LABEL))
    for r in records:
        r["rule"] = LABEL[r["rule"]]
    write(directory / "q_keys.tsv", records)
    write(directory / "q_checks.tsv", verify(winners, chains))
    draws, summary = [], []
    for policy, values in winners.items():
        for i, (train, test, key, home, mask) in enumerate(values.T):
            draws.append(
                {"rule": LABEL[policy], "draw": i, "key": key, "home": home, "mask": mask, "train": train, "held": test}
            )
        for control in ("absolute", *BASE):
            v = values[1] if control == "absolute" else values[1] - winners[control][1]
            summary.append(
                {
                    "rule": LABEL[policy],
                    "key": values[2, 0],
                    "home": values[3, 0],
                    "mask": values[4, 0],
                    "train": values[0, 0],
                    "held": values[1, 0],
                    "control": LABEL.get(control, control),
                    "change": v[0],
                    "null_median": np.median(v[1:]),
                    "ge": (v[1:] >= v[0]).sum(),
                    "deals": len(v) - 1,
                }
            )
    write(directory / "q_draws.tsv", draws)
    write(directory / "q_summary.tsv", summary)


if __name__ == "__main__":
    run(output(__doc__))
