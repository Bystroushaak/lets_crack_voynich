"""
Counter-test: a place drifting by small steps makes neighbouring cores predict each other. Mutual
information between adjacent cores in a line, minus the same under in-line shuffle (bias of the plug-in
estimate removed by the shuffle), B against the ring-68 small-step move wheel with 12 Zipf homophones
per place (816 types, B's density of cores).
"""

import math
import random
from collections import Counter

import machine as ms

ar = ms.ar


def mi(lines):
    pairs = Counter()
    for ln in lines:
        for a, b in zip(ln, ln[1:]):
            if not a.startswith("#") and not b.startswith("#"):
                pairs[(a, b)] += 1
    n = sum(pairs.values())
    left, right = Counter(), Counter()
    for (a, b), c in pairs.items():
        left[a] += c
        right[b] += c
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in pairs.items()), n


def gain(lines, rng, shuffles=10):
    real, n = mi(lines)
    null = sum(mi(ms.mr_shuffle(lines, rng))[0] for _ in range(shuffles)) / shuffles
    return real - null, real, n


def mr_shuffle(lines, rng):
    out = []
    for ln in lines:
        ln = list(ln)
        rng.shuffle(ln)
        out.append(ln)
    return out


ms.mr_shuffle = mr_shuffle


def main() -> None:
    rng = random.Random(3)
    for reading in ("zl", "it"):
        lines = [[ms.core(w) for w in ln] for ln in ar.b_lines(reading)]
        g, real, n = gain(lines, rng)
        print(f"  B {reading} gallows cores: MI gain {g:.4f} b (raw {real:.3f}, {n} pairs)", flush=True)
    shape = ar.b_lines("zl")
    from collections import Counter as C
    for lang in ("LAT",):
        stream = ar.units()[f"{lang} letters"][0]
        plain = ar.lay(stream, shape)
        freq = C(stream)
        w = [1 / (i + 1) for i in range(12)]
        for n_ring in (17, 34, 68):
            wr = ms.KeyMove(ms.small_freq_key(freq, ms.S_LETTER[lang]), n_ring)
            places = wr.write(plain)
            assert wr.read(places) == plain
            hrng = random.Random(8)
            words = [[f"p{p}v{hrng.choices(range(12), w)[0]}" for p in ln] for ln in places]
            g, real, n = gain(words, rng)
            print(f"  {lang} ring {n_ring} small-step move + 12 homophones: MI gain {g:.4f} b (raw {real:.3f}, {n} pairs)",
                  flush=True)


if __name__ == "__main__":
    main()
