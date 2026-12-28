"""
Is the extra dependence of same-prefix neighbours a repeat (diagonal) or a letter bigram? Repeat ratio of the core
(adjacent words, both with a core) = observed / in-line shuffle, split by shared P. A key-stream P predicts
avoidance for same-P pairs (a fixed key: Latin rarely doubles a letter); repeated words predict attraction.
Also the same-P excess beyond s1 without the diagonal (diagonal cells set to their expectation).
"""

import random
from collections import Counter

import numpy as np

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("same_part", Path(__file__).with_name("same_part.py"))
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)
pk, N = sp.pk, sp.N


def rep(lines, same):
    hit = tot = 0
    for ln in lines:
        for a, b in zip(ln, ln[1:]):
            if pk.is_core(a[1]) and pk.is_core(b[1]) and (a[0] == b[0]) == same:
                tot += 1
                hit += a[1] == b[1]
    return hit, tot


def off_diag(lines, rng):
    top = [c for c, _ in Counter(w[1] for ln in lines for w in ln if pk.is_core(w[1])).most_common(N)]
    exp = np.maximum(sum(sp.mat(sp.shuffled(lines, rng), top, 0, True) for _ in range(30)) / 30, 0.5)

    def sv(m):
        r = (m - exp) / np.sqrt(exp)
        np.fill_diagonal(r, 0)
        return np.linalg.svd(r, compute_uv=False) ** 2

    real = sp.mat(lines, top, 0, True)
    ex = np.clip(sv(real) - sum(sv(sp.mat(sp.shuffled(lines, rng), top, 0, True)) for _ in range(10)) / 10, 0, None)
    return ex[1:].sum() / real.sum() * 1000


def main():
    rng = random.Random(3)
    print("== core repeat ratio of adjacent words (obs / in-line shuffle), by shared P; same-P excess beyond s1 "
          "without the diagonal, per 1000", flush=True)
    texts = [("B zl", pk.b_words("zl")), ("B it", pk.b_words("it")), ("CHECK rot 0", pk.plant(None, 1)),
             ("KEY_P s1", pk.plant(0, 1)), ("KEY_P s2", pk.plant(0, 2))]
    for name, bf in texts:
        lines = [l for ls in bf.values() for l in ls]
        cells = []
        for same in (True, False):
            h, t = rep(lines, same)
            null = [rep(sp.shuffled(lines, rng), same) for _ in range(20)]
            nh = sum(x[0] for x in null) / sum(x[1] for x in null) * t
            cells.append(f"{'same' if same else 'diff'} P {h}/{nh:.0f} = x{h / nh:.2f}")
        print(f"  {name:12} " + " | ".join(cells) + f" | same-P off-diagonal beyond s1 {off_diag(lines, rng):5.1f}", flush=True)


if __name__ == "__main__":
    main()
