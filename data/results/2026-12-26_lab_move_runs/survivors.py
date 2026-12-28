"""
The step-0 letters that survive both numbers (Latin s, Italian c): their runs of 4+ against B's 9 / 8.
"""

import random

import machine as mc

ar = mc.ar
rng = random.Random(6)
shape = ar.b_lines("zl")
units = ar.units()
for lang, stay, name in (("LAT", 14, "s"), ("ITA", 2, "c"), ("ITA", 8, "l")):
    plain = ar.lay(units[f"{lang} letters"][0], shape)
    for seed in (3, 4, 5):
        wr = mc.Move(random.Random(seed), stay)
        written = wr.write(plain)
        assert wr.read(written) == plain
        places = [[w.split("v")[0] for w in ln] for ln in written]
        rn, ge, nn, r4, r4n = mc.norm(places, rng, 100)
        k1 = ar.profile(places, rng, shuffles=5)[0]
        print(f"  MOVE {lang} stay {name} key seed {seed}: k1 {k1:.2f}  R/shuffle {rn:.2f}  runs 4+ {r4} vs {r4n:.1f}",
              flush=True)
