"""
Matched sizes: dependence D_u over its slot-shuffle D_u, and the sorted ratio over its shuffle ratio,
for B and for plants whose dominance gives B's number of top-17 pairs (~4100).
"""

import random

import numpy as np

import machine as sr


def row(name, lines, rng):
    r, du, ds, n = sr.stat(lines)
    sh = [sr.stat(sr.slot_shuffle(lines, rng)) for _ in range(10)]
    du0 = np.mean([s[1] for s in sh])
    r0 = np.mean([s[0] for s in sh])
    print(f"  {name:22} pairs {n:5} | D_u {du:.3f} vs shuffle {du0:.3f} (x{du / du0:.2f}) | ratio {r:.3f} vs shuffle"
          f" {r0:.3f} (x{r / r0:.2f})", flush=True)


def main() -> None:
    rng = random.Random(2)
    for reading in ("zl", "it"):
        row(f"B {reading}", sr.b_lines(reading), rng)
    for kind in ("MOVE", "FIXED"):
        for dom in (0.5, 0.35):
            row(f"{kind} dom {dom:.2f}", sr.plant(kind, dom, 1), rng)


if __name__ == "__main__":
    main()
