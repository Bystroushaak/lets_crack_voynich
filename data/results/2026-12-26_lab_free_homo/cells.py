"""
Where the dependence of adjacent common cores sits: per cell (core, next core) of the 17 commonest, the excess
c * log2(c / E) over the mean of in-line slot shuffles. Share of the positive excess held by the 10 strongest
of 289 cells: a move wheel spreads it over all rows, a few word pairs hold it in a handful of cells.
"""

import math
import random
from collections import Counter

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("free_homo", Path(__file__).with_name("machine.py"))
fh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fh)
sr, cm, N = fh.sr, fh.cm, fh.N


def counts(lines, top):
    s = set(top)
    c = Counter()
    for ln in lines:
        for a, b in zip(ln, ln[1:]):
            if a in s and b in s:
                c[a, b] += 1
    return c


def cells(name, by_folio, rng, show):
    lines = [l for ls in by_folio.values() for l in ls]
    top = [c for c, _ in Counter(x for ln in lines for x in ln if x[0] != "#").most_common(N)]
    obs = counts(lines, top)
    exp = Counter()
    for _ in range(20):
        for k, v in counts(sr.slot_shuffle(lines, rng), top).items():
            exp[k] += v / 20
    ex = {k: obs[k] * math.log2(obs[k] / exp[k]) for k in obs if exp[k] > 0}
    pos = sorted((v for v in ex.values() if v > 0), reverse=True)
    share = sum(pos[:10]) / sum(pos)
    print(f"  {name:22} positive excess {sum(pos):7.1f} bits, top-10 cells {share:.2f}, top-30 {sum(pos[:30]) / sum(pos):.2f}", flush=True)
    if show:
        best = sorted(ex, key=ex.get, reverse=True)[:12]
        print("    " + ", ".join(f"{a}>{b} {obs[a, b]}/{exp[a, b]:.0f}" for a, b in best), flush=True)


def main():
    rng = random.Random(4)
    print("== adjacent pairs of the 17 commonest cores: excess over the in-line shuffle by cell", flush=True)
    for r in ("zl", "it"):
        cells(f"B {r}", cm.b_core_folios(r), rng, True)
    for kind, packed in (("MOVE_FIT", False), ("MOVE_RAND", True), ("FIXED", False)):
        for seed in (1, 2):
            cells(f"{kind}{' packed' if packed else ''} s{seed}", fh.plant(kind, seed, packed=packed), rng, seed == 1)


if __name__ == "__main__":
    main()
