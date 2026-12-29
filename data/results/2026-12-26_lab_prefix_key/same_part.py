"""
Sharp test of a key-stream part: two adjacent words with the same P (or E) have the same rotation, so for them the
key-stream collapses to a fixed key and their cores carry the letter bigram. Cross-word residual of the 17 commonest
cores (adjacent pairs), split by whether the two words share the part; excess beyond the first mode (the seam) per
1000 pairs, against the in-line shuffle of whole words (the part travels with its core).
"""

import random
from collections import Counter

import numpy as np

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("prefix_key", Path(__file__).with_name("machine.py"))
pk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pk)
N = pk.N


def mat(lines, top, part, same):
    idx = {c: i for i, c in enumerate(top)}
    m = np.zeros((N, N))
    for ln in lines:
        for a, b in zip(ln, ln[1:]):
            if a[1] in idx and b[1] in idx and (a[part] == b[part]) == same:
                m[idx[a[1]], idx[b[1]]] += 1
    return m


def shuffled(lines, rng):
    out = []
    for ln in lines:
        pos = [i for i, w in enumerate(ln) if pk.is_core(w[1])]
        vals = [ln[i] for i in pos]
        rng.shuffle(vals)
        new = list(ln)
        for i, v in zip(pos, vals):
            new[i] = v
        out.append(new)
    return out


def split(name, by_folio, part, rng):
    lines = [l for ls in by_folio.values() for l in ls]
    top = [c for c, _ in Counter(w[1] for ln in lines for w in ln if pk.is_core(w[1])).most_common(N)]
    out = []
    for same in (True, False):
        exp = np.maximum(sum(mat(shuffled(lines, rng), top, part, same) for _ in range(30)) / 30, 0.5)
        sv = lambda m: np.linalg.svd((m - exp) / np.sqrt(exp), compute_uv=False) ** 2
        real = mat(lines, top, part, same)
        ex = np.clip(sv(real) - sum(sv(mat(shuffled(lines, rng), top, part, same)) for _ in range(10)) / 10, 0, None)
        n = real.sum()
        out.append(f"{'same' if same else 'diff'} {int(n):4} pairs, beyond s1 {ex[1:].sum() / n * 1000:5.1f}/1000")
    print(f"  {name:12} {'PE'[part // 2]}: " + " | ".join(out), flush=True)


def main():
    rng = random.Random(2)
    print("== cross-word cores split by shared part; excess beyond s1 per 1000 pairs", flush=True)
    texts = [("B zl", pk.b_words("zl")), ("B it", pk.b_words("it")), ("CHECK rot 0", pk.plant(None, 1))]
    for seed in (1, 2):
        texts += [(f"KEY_P s{seed}", pk.plant(0, seed)), (f"KEY_E s{seed}", pk.plant(2, seed))]
    for name, bf in texts:
        for part in (0, 2):
            split(name, bf, part, rng)


if __name__ == "__main__":
    main()
