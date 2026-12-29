"""
D_u of the 17 commonest cores split by what stands between the two cores of a pair: nothing (adjacent words)
or one or more words without a core. The free-homophone plant turns the wheel only on core slots, so the split
should not matter there; if B's non-core words also turn the wheel, B's gapped pairs lose the dependence.
"""

import random
from collections import Counter

import numpy as np

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("free_homo", Path(__file__).with_name("machine.py"))
fh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fh)
sr, cm, N = fh.sr, fh.cm, fh.N


def du(lines, top, gap):
    idx = {c: i for i, c in enumerate(top)}
    m = np.zeros((N, N))
    for ln in lines:
        pos = [i for i, x in enumerate(ln) if x[0] != "#"]
        for i, j in zip(pos, pos[1:]):
            if (j - i - 1 == 0) == (gap == 0) and ln[i] in idx and ln[j] in idx:
                m[idx[ln[i]], idx[ln[j]]] += 1
    p = (m + 0.5) / (m.sum(1, keepdims=True) + 0.5 * N)
    return np.mean([np.abs(p[i] - p[j]).sum() for i in range(N) for j in range(i + 1, N)]), int(m.sum())


def split(name, by_folio, rng):
    lines = [l for ls in by_folio.values() for l in ls]
    top = [c for c, _ in Counter(x for ln in lines for x in ln if x[0] != "#").most_common(N)]
    out = []
    for gap in (0, 1):
        d, n = du(lines, top, gap)
        null = sum(du(sr.slot_shuffle(lines, rng), top, gap)[0] for _ in range(10)) / 10
        out.append(f"{'adjacent' if gap == 0 else 'over #  '} x{d / null:.2f} ({n})")
    print(f"  {name:22} " + " | ".join(out), flush=True)


def main():
    rng = random.Random(3)
    print("== D_u / in-line slot shuffle, 17 commonest cores, by gap between the two cores (pairs)", flush=True)
    for r in ("zl", "it"):
        split(f"B {r}", cm.b_core_folios(r), rng)
    for kind, packed in (("MOVE_FIT", False), ("MOVE_RAND", True), ("FIXED", False)):
        split(f"{kind}{' packed' if packed else ''} s1", fh.plant(kind, 1, packed=packed), rng)


if __name__ == "__main__":
    main()
