"""
Robust counter-test: bits saved on blind EVEN folios when the next core is predicted from the previous core
(Witten-Bell bigram fitted on ODD) instead of from the core unigram. Text against its slot shuffle (cores
permuted among core positions inside each line) and against the move-wheel plants.
"""

import math
import random
from collections import Counter, defaultdict

import machine as ms
import mi_slots as msl
import harness

ar = ms.ar


def folio_lines(reading):
    return {f: [[ms.core(w) for w in l.words] for p in ps for l in p] for f, ps in harness.load_b(reading).items()}


def gain(train, test):
    pairs = [(a, b) for ln in train for a, b in zip(ln, ln[1:]) if a[0] != "#" and b[0] != "#"]
    uni = Counter(b for _, b in pairs)
    big = defaultdict(Counter)
    for a, b in pairs:
        big[a][b] += 1
    n, v = sum(uni.values()), len(uni) + 1
    pu = lambda b: (uni[b] + 0.5) / (n + 0.5 * v)
    tot = bits_u = bits_b = 0.0
    for ln in test:
        for a, b in zip(ln, ln[1:]):
            if a[0] == "#" or b[0] == "#":
                continue
            u = pu(b)
            c = big.get(a)
            if c:
                na, ta = sum(c.values()), len(c)
                p = (c[b] + ta * u) / (na + ta)
            else:
                p = u
            bits_u -= math.log2(u)
            bits_b -= math.log2(p)
            tot += 1
    return (bits_u - bits_b) / tot, int(tot)


def split(by_folio):
    odd, even = harness.odd_even_split(by_folio)
    return [l for f in odd for l in by_folio[f]], [l for f in even for l in by_folio[f]]


def main() -> None:
    rng = random.Random(11)
    for reading in ("zl", "it"):
        fl = folio_lines(reading)
        tr, te = split(fl)
        g, n = gain(tr, te)
        nulls = sorted(gain(msl.slot_shuffle(tr, rng), msl.slot_shuffle(te, rng))[0] for _ in range(20))
        print(f"  B {reading} cores: bigram saves {g:+.4f} b/core on EVEN ({n} pairs) | slot shuffle "
              f"{sum(nulls) / 20:+.4f} [{nulls[1]:+.4f}, {nulls[18]:+.4f}]", flush=True)
    stream = ar.units()["LAT letters"][0]
    shape_folios = folio_lines("zl")
    freq = Counter(stream)
    w = [1 / (i + 1) for i in range(12)]
    for n_ring, keyname in ((17, "small"), (17, "random"), (34, "small"), (68, "small")):
        key = ms.small_freq_key(freq, 14) if keyname == "small" else ms.random_key(random.Random(100), 14)
        wr = ms.KeyMove(key, n_ring)
        hrng, at, plant = random.Random(8), 0, {}
        for f, lines in shape_folios.items():
            out = []
            for ln in lines:
                if at + len(ln) > len(stream):
                    break
                letters = stream[at: at + len(ln)]
                at += len(ln)
                places = wr.write([letters])[0]
                assert wr.read([places]) == [letters]
                out.append([f"p{p}v{hrng.choices(range(12), w)[0]}" if x[0] != "#" else x for p, x in zip(places, ln)])
            plant[f] = out
        tr, te = split(plant)
        g, n = gain(tr, te)
        nulls = sorted(gain(msl.slot_shuffle(tr, rng), msl.slot_shuffle(te, rng))[0] for _ in range(10))
        print(f"  LAT ring {n_ring} {keyname}-step move, 12 homophones, B's core slots: saves {g:+.4f} b ({n} pairs)"
              f" | slot shuffle {sum(nulls) / 10:+.4f}", flush=True)


if __name__ == "__main__":
    main()
