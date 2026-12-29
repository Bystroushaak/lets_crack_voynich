"""
holdout.py with the plant's homophones matched to B: as many core types as B's gallows cores
(Zipf weights over types-per-place variants), ODD -> EVEN bigram gain over the slot shuffle.
"""

import random
from collections import Counter

import machine as ms
import mi_slots as msl
import holdout as ho

rng = random.Random(13)
fl = ho.folio_lines("zl")
b_types = len({x for ls in fl.values() for ln in ls for x in ln if x[0] != "#"})
b_tokens = Counter(x for ls in fl.values() for ln in ls for x in ln if x[0] != "#")
print(f"  B zl gallows core types: {b_types}; top-10 share {sum(c for _, c in b_tokens.most_common(10)) / sum(b_tokens.values()):.2f}",
      flush=True)
stream = ms.ar.units()["LAT letters"][0]
freq = Counter(stream)
for n_ring, keyname in ((17, "random"), (17, "small"), (34, "small"), (68, "small")):
    v = max(1, round(b_types / n_ring))
    w = [1 / (i + 1) for i in range(v)]
    key = ms.small_freq_key(freq, 14) if keyname == "small" else ms.random_key(random.Random(100), 14)
    wr = ms.KeyMove(key, n_ring)
    hrng, at, plant = random.Random(8), 0, {}
    for f, lines in fl.items():
        out = []
        for ln in lines:
            if at + len(ln) > len(stream):
                break
            letters = stream[at: at + len(ln)]
            at += len(ln)
            places = wr.write([letters])[0]
            assert wr.read([places]) == [letters]
            out.append([f"p{p}v{hrng.choices(range(v), w)[0]}" if x[0] != "#" else x for p, x in zip(places, ln)])
        plant[f] = out
    tr, te = ho.split(plant)
    g, n = ho.gain(tr, te)
    nulls = sorted(ho.gain(msl.slot_shuffle(tr, rng), msl.slot_shuffle(te, rng))[0] for _ in range(10))
    types = len({x for ls in plant.values() for ln in ls for x in ln if x[0] != "#"})
    print(f"  LAT ring {n_ring} {keyname}-step, {v} variants/place ({types} types): saves {g:+.4f} | slot shuffle "
          f"{sum(nulls) / 10:+.4f} | over shuffle {g - sum(nulls) / 10:+.4f}", flush=True)
