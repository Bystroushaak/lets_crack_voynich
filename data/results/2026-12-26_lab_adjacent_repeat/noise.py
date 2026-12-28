"""
Bootstrap over lines: how sure is the dip k1 / mean(k2..k4) for B and for the nearest fixed-key writers?
"""

import random

import machine as mc


def boot(lines, rng, n=60):
    vals = []
    for _ in range(n):
        sample = [lines[rng.randrange(len(lines))] for _ in lines]
        p = mc.profile(sample, rng, shuffles=4)
        vals.append(p[0] / (sum(p[1:4]) / 3))
    vals.sort()
    mean = sum(vals) / n
    return mean, vals[int(0.05 * n)], vals[int(0.95 * n)]


rng = random.Random(7)
shape = mc.b_lines("zl")
rows = [("B zl", mc.b_lines("zl")), ("B it", mc.b_lines("it"))]
for r in ("zl", "it"):
    rows.append((f"B {r} middle M", [[mc.probes.pme_split(w)[1] for w in ln] for ln in mc.b_lines(r)]))
u = mc.units()
for name in ("ITA letters", "LAT letters"):
    s, n = u[name]
    lines = mc.lay(s, shape)
    rows.append((f"HOMO {name}", mc.Homo(random.Random(3), False).write(lines, n)))
four, _ = mc.fc.plant_folios(mc.VARIANTS)
rows.append(("FOUR LAT letters", [l for ls in four.values() for l in ls]))
for name, lines in rows:
    m, lo, hi = boot(lines, rng)
    print(f"  {name:20} k1/k2-4 {m:.2f}  90% [{lo:.2f}, {hi:.2f}]", flush=True)
