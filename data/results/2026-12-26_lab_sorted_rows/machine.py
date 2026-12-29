"""
Sorted rows: a test of the move wheel that needs neither a language model nor the order of the places.

move_pairs (26 Dec) left a 17-place move wheel (Latin, s = 0) able to write B's core curve, with each place
writing one dominant core about 2/3 of the time. Under a move wheel, P(next place | place) depends only on
the difference, so every row of the transition matrix is a shift of the same vector (the letter
frequencies): sorted, all rows agree, unsorted they differ. Under a fixed key (place = letter), the rows are
the plain text's bigram rows, which differ in shape even sorted. Under no dependence, both agree.

Statistic on the 17 commonest cores, pairs of consecutive core slots in a line (other words do not turn the
wheel): D_u = mean L1 distance between conditional rows, D_s = the same after sorting each row;
ratio = D_s / D_u. Small for a move wheel, larger for a fixed key, ~1 for independence.
Plants (round trip): letters on B ZL core slots; MOVE = move_pairs' fitted key; FIXED = place = letter;
place p writes B's p-th commonest core with probability `dom`, otherwise a rare core of its own pool.
"""

from __future__ import annotations

import sys
import random
import importlib.util
from pathlib import Path
from collections import Counter

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, RESULTS / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cm = load("copy_move", "2026-12-26_lab_copy_move/machine.py")
ms, ar = cm.ms, cm.ar
N, S = 17, 14
FIT_KEY = ([(0, 15), (1, 16), (2, 12), (3, 4), (5, 6), (7, 13), (8, 9), (10, 11)], [1, 2, 3, 8, 5, 6, 7, 4])


def b_lines(reading: str) -> list[list[str]]:
    return [l for ls in cm.b_core_folios(reading).values() for l in ls]


def stat(lines: list[list[str]], top: list[str] | None = None) -> tuple[float, float, float, int]:
    if top is None:
        top = [c for c, _ in Counter(x for ln in lines for x in ln if x[0] != "#").most_common(N)]
    idx = {c: i for i, c in enumerate(top)}
    m = np.zeros((N, N))
    for ln in lines:
        cores = [x for x in ln if x[0] != "#"]
        for a, b in zip(cores, cores[1:]):
            if a in idx and b in idx:
                m[idx[a], idx[b]] += 1
    p = (m + 0.5) / (m.sum(1, keepdims=True) + 0.5 * N)
    ps = np.sort(p, axis=1)
    du = np.mean([np.abs(p[i] - p[j]).sum() for i in range(N) for j in range(i + 1, N)])
    ds = np.mean([np.abs(ps[i] - ps[j]).sum() for i in range(N) for j in range(i + 1, N)])
    return ds / du, du, ds, int(m.sum())


def slot_shuffle(lines, rng):
    return [cm._slot(l, rng) for l in lines]


class Pools:
    def __init__(self, seed: int, dom: float) -> None:
        freq = Counter(x for ln in b_lines("zl") for x in ln if x[0] != "#")
        ranked = [c for c, _ in freq.most_common()]
        self.dominant = ranked[:N]
        rest = ranked[N:]
        random.Random(seed).shuffle(rest)
        self.rare = [rest[p::N] for p in range(N)]
        self.rare_w = [[freq[t] for t in pool] for pool in self.rare]
        self.dom, self.rng = dom, random.Random(seed + 1)

    def core(self, place: int) -> str:
        if self.rng.random() < self.dom:
            return self.dominant[place]
        return self.rng.choices(self.rare[place], self.rare_w[place])[0]


def plant(kind: str, dom: float, seed: int) -> list[list[str]]:
    if kind == "MOVE":
        pairs, d = FIT_KEY
        key = {S: 0}
        for (x, y), step in zip(pairs, d):
            key[x], key[y] = step, -step
    else:
        key = None
    wr = ms.KeyMove(key) if key else None
    pools = Pools(seed, dom)
    stream = ar.units()["LAT letters"][0]
    at, out = 0, []
    for ln in b_lines("zl"):
        n = sum(x[0] != "#" for x in ln)
        letters = stream[at : at + n]
        at += n
        if wr:
            places = wr.write([letters])[0]
            assert wr.read([places]) == [letters]
        else:
            places = list(letters)
        it = iter(places)
        out.append([pools.core(next(it)) if x[0] != "#" else x for x in ln])
    return out


def main() -> None:
    rng = random.Random(1)
    print("== 17 commonest cores, consecutive core slots: D_sorted / D_unsorted (small = shifted rows = move wheel)",
          flush=True)
    for reading in ("zl", "it"):
        lines = b_lines(reading)
        r, du, ds, n = stat(lines)
        nulls = [stat(slot_shuffle(lines, rng))[0] for _ in range(10)]
        print(f"  B {reading}: ratio {r:.3f} (D_u {du:.3f}, D_s {ds:.3f}, {n} pairs) | slot shuffle ratio "
              f"{np.mean(nulls):.3f} [{min(nulls):.3f}, {max(nulls):.3f}]", flush=True)
    for kind in ("MOVE", "FIXED"):
        for dom in (1.0, 0.67):
            for seed in (1, 2):
                r, du, ds, n = stat(plant(kind, dom, seed))
                print(f"  {kind:5} dom {dom:.2f} s{seed}: ratio {r:.3f} (D_u {du:.3f}, D_s {ds:.3f}, {n} pairs)", flush=True)


if __name__ == "__main__":
    main()
