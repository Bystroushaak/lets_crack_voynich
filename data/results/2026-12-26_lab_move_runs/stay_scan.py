"""
Every letter as the step-0 letter (R normalised by in-line shuffle) of the move cipher: which give B's middle M (k1 ~ 1.10, R ~ 2.7)?
"""

import random
from collections import Counter

import machine as mc

ar = mc.ar
rng = random.Random(2)
shape = ar.b_lines("zl")
units = ar.units()
for lang in ("LAT", "ITA", "GER"):
    stream, _ = units[f"{lang} letters"]
    plain = ar.lay(stream, shape)
    freq = Counter(x for ln in plain for x in ln)
    total = sum(freq.values())
    rows = []
    for stay in sorted(freq, key=lambda l: -freq[l]):
        wr = mc.Move(random.Random(3), stay)
        written = wr.write(plain)
        assert wr.read(written) == plain
        places = [[w.split("v")[0] for w in ln] for ln in written]
        r = mc.norm(places, rng, 40)[0]
        k1 = ar.profile(places, rng, shuffles=3)[0]
        rows.append(f"{stay}:{freq[stay] / total:.3f} k1 {k1:.2f} R {r:.2f}")
    print(f"  {lang}: " + " | ".join(rows), flush=True)
