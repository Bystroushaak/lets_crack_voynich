"""
How concentrated is a line's choice of cores? P(two cores of the same line are equal), B against the fitted
17-place plant with B's pools, and against B with cores shuffled across the whole text (no line weather).
"""

import random
from collections import Counter

import machine as mp
import signature as sg
import fit

cm = mp.cm


def same_line_rate(lines):
    eq = tot = 0
    for ln in lines:
        c = Counter(x for x in ln if x[0] != "#")
        n = sum(c.values())
        tot += n * (n - 1) / 2
        eq += sum(v * (v - 1) / 2 for v in c.values())
    return eq / tot


def main() -> None:
    rng = random.Random(4)
    b = [l for ls in cm.b_core_folios("zl").values() for l in ls]
    allc = [x for ln in b for x in ln if x[0] != "#"]
    rng.shuffle(allc)
    it = iter(allc)
    glob = [[next(it) if x[0] != "#" else x for x in ln] for ln in b]
    pairs, d = sg.KEYS["fit MAX"]
    pl = [l for ls in sg.plant(fit.key_of([list(p) for p in pairs], d), 1).values() for l in ls]
    for name, lines in (("B zl", b), ("B zl cores shuffled across the text", glob), ("fit MAX plant, B pools", pl)):
        print(f"  {name:38} P(two cores of a line equal) {same_line_rate(lines):.4f}", flush=True)


if __name__ == "__main__":
    main()
