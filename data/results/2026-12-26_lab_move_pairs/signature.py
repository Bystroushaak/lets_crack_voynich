"""
The fitted 17-place keys against the rest of B's core signature (copy_move.signature): R/shuffle, runs of 4+,
lambda2, neighbour gain. Cores from B's own pools (B ZL core types dealt to places, B's frequencies), no copies.
"""

import random

import machine as mp
import fit

cm = mp.cm
KEYS = {
    "fit MAX": ([(0, 9), (1, 3), (2, 8), (4, 6), (5, 15), (7, 10), (11, 12), (13, 16)], [5, 7, 3, 4, 6, 1, 2, 8]),
    "fit RND1": ([(0, 15), (1, 16), (2, 12), (3, 4), (5, 6), (7, 13), (8, 9), (10, 11)], [1, 2, 3, 8, 5, 6, 7, 4]),
}


def plant(key, seed):
    pools = cm.CopyMove(300 + seed, 0.0, random.Random(seed))
    wr = mp.ms.KeyMove(key)
    stream = mp.ar.units()["LAT letters"][0]
    at, out, rng = 0, {}, random.Random(seed)
    for f, lines in cm.b_core_folios("zl").items():
        rows = []
        for ln in lines:
            n = sum(x[0] != "#" for x in ln)
            letters = stream[at : at + n]
            at += n
            places = wr.write([letters])[0]
            assert wr.read([places]) == [letters]
            it = iter(places)
            rows.append([pools.variant(next(it)) if x[0] != "#" else x for x in ln])
        out[f] = rows
    return out


def main() -> None:
    rng = random.Random(1)
    target = cm.signature("B zl", cm.b_core_folios("zl"), rng, None)
    for name, (pairs, d) in KEYS.items():
        for seed in (1, 2):
            cm.signature(f"{name} s{seed}", plant(fit.key_of([list(p) for p in pairs], d), seed), rng, target)


if __name__ == "__main__":
    main()
