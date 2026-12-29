"""
Check of verdict (1): curves of the best random keys on 17 places (the tail k = 5..8 against B's).
"""

import random
from collections import Counter

import machine as ms

ar = ms.ar
rng = random.Random(1)
target = ar.profile([[ms.core(w) for w in ln] for ln in ar.b_lines("zl")], rng)
stream = ar.units()["LAT letters"][0]
plain = ar.lay(stream, ar.b_lines("zl"))
rows = []
for seed in range(60):
    wr = ms.KeyMove(ms.random_key(random.Random(100 + seed), 14))
    written = wr.write(plain)
    assert wr.read(written) == plain
    p = ar.profile(written, rng, shuffles=6)
    rows.append((ms.dist(p, target), p))
rows.sort(key=lambda r: r[0])
print("  B zl core tail k5-8: " + " ".join(f"{x:.2f}" for x in target[4:]), flush=True)
for d, p in rows[:5]:
    print(f"  ring 17 random key dist {d:.3f}: " + " ".join(f"{x:.2f}" for x in p) + f" | tail mean {sum(p[4:]) / 4:.2f}",
          flush=True)
tails = sorted(sum(p[4:]) / 4 for _, p in rows)
print(f"  ring 17, 60 keys: tail mean (k5-8) median {tails[30]:.2f}, min {tails[0]:.2f}; B {sum(target[4:]) / 4:.2f}",
      flush=True)
