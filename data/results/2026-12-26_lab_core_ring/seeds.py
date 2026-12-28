"""
Power of the lambda2 test: three plants per ring size (68, 34, 17), lambda2 real against its in-line shuffle.
"""

import random

import machine as cr

rng = random.Random(2)
fl = cr.folio_lines("zl")
for n_ring in (68, 34, 17):
    for seed in (8, 9, 10):
        lines, _ = cr.plant(fl, round(2977 / n_ring), n_ring, seed)
        top, vals, _ = cr.spectrum(lines, rng)
        nv = [cr.spectrum(cr.shuffled(lines, rng), rng, top)[1][1] for _ in range(5)]
        print(f"  plant ring {n_ring} seed {seed}: lambda2 {vals[1]:.3f} vs shuffle {sum(nv) / 5:.3f} (max {max(nv):.3f})",
              flush=True)
