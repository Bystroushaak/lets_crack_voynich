"""
Fair MI gain: real adjacent core pairs against in-line shuffled pairs, both subsampled to the same number
of pairs (the plug-in estimate's bias depends on it), 20 subsamples each.
"""

import math
import random
from collections import Counter

import machine as ms
import mi_check as mc

ar = ms.ar


def pairs(lines):
    out = []
    for ln in lines:
        for a, b in zip(ln, ln[1:]):
            if not a.startswith("#") and not b.startswith("#"):
                out.append((a, b))
    return out


def mi_of(pl):
    c = Counter(pl)
    n = len(pl)
    left, right = Counter(a for a, _ in pl), Counter(b for _, b in pl)
    return sum(v / n * math.log2(v * n / (left[a] * right[b])) for (a, b), v in c.items())


def fair(lines, rng, reps=20):
    real = pairs(lines)
    sh = [pairs(mc.mr_shuffle(lines, rng)) for _ in range(reps)]
    m = min(len(real), min(len(s) for s in sh))
    r = sum(mi_of(rng.sample(real, m)) for _ in range(reps)) / reps
    s = sum(mi_of(rng.sample(x, m)) for x in sh) / reps
    return r - s, len(real), sum(len(x) for x in sh) / reps, m


def main() -> None:
    rng = random.Random(5)
    for reading in ("zl", "it"):
        lines = [[ms.core(w) for w in ln] for ln in ar.b_lines(reading)]
        g, nr, ns, m = fair(lines, rng)
        print(f"  B {reading} cores: MI gain {g:+.4f} b at {m} pairs (real pairs {nr}, shuffled {ns:.0f})", flush=True)
    stream = ar.units()["LAT letters"][0]
    plain = ar.lay(stream, ar.b_lines("zl"))
    freq = Counter(stream)
    w = [1 / (i + 1) for i in range(12)]
    for n_ring in (17, 34, 68):
        wr = ms.KeyMove(ms.small_freq_key(freq, ms.S_LETTER["LAT"]), n_ring)
        places = wr.write(plain)
        assert wr.read(places) == plain
        hrng = random.Random(8)
        words = [[f"p{p}v{hrng.choices(range(12), w)[0]}" for p in ln] for ln in places]
        for keep in (1.0, 0.53):
            thin = [[x if hrng.random() < keep else f"#{hrng.random()}" for x in ln] for ln in words]
            g, nr, ns, m = fair(thin, rng)
            print(f"  LAT ring {n_ring} small-step + 12 homophones, core share {keep:.2f}: MI gain {g:+.4f} b at {m} pairs",
                  flush=True)


if __name__ == "__main__":
    main()
