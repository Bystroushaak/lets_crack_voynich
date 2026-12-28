"""
The same curve on the parts of B's words: body (word without the prefix P), middle M, ending E.
The prefix follows the previous ending (seam), so the body is the part free of it.
"""

import random

import machine as mc
import probes

rng = random.Random(5)
for reading in ("zl", "it"):
    lines = mc.b_lines(reading)
    parts = {
        "word": lambda w: w,
        "body M+E": lambda w: probes.pme_split(w)[1] + "|" + probes.pme_split(w)[2],
        "middle M": lambda w: probes.pme_split(w)[1],
        "ending E": lambda w: probes.pme_split(w)[2],
        "prefix P": lambda w: probes.pme_split(w)[0],
    }
    for name, f in parts.items():
        print(mc.fmt(f"B {reading} {name}", mc.profile([[f(w) for w in ln] for ln in lines], rng)), flush=True)
