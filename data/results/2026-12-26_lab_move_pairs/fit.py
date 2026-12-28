"""
How close can one 17-place move wheel (Latin, s = 0, 8 inverse pairs) come to B's core curve?
Hill climbing over the key: swap two letters between pairs, or swap two step sizes; 3 starts
(MAX pairing, two random); score = squared distance of k = 1..8 to B ZL. Overfit warning: 8 numbers.
"""

import random

import machine as mp

ar = mp.ar


def key_of(pairs, d):
    key = {mp.S: 0}
    for (x, y), step in zip(pairs, d):
        key[x], key[y] = step, -step
    return key


def main() -> None:
    rng = random.Random(3)
    layout, runs = mp.laid()
    target = ar.profile([l for ls in mp.cm.b_core_folios("zl").values() for l in ls], rng)
    starts = [("MAX", mp.matching(runs, True)), ("RND1", mp.random_pairs(random.Random(1))),
              ("RND2", mp.random_pairs(random.Random(2)))]
    for name, pairs in starts:
        pairs = [list(p) for p in pairs]
        d = list(range(1, 9))
        cur = mp.ms.dist(mp.curve(layout, runs, key_of(pairs, d), rng), target)
        for it in range(120):
            np_, nd = [list(p) for p in pairs], list(d)
            if rng.random() < 0.6:
                i, j = rng.sample(range(8), 2)
                a, b = rng.randrange(2), rng.randrange(2)
                np_[i][a], np_[j][b] = np_[j][b], np_[i][a]
            else:
                i, j = rng.sample(range(8), 2)
                nd[i], nd[j] = nd[j], nd[i]
            sc = mp.ms.dist(mp.curve(layout, runs, key_of(np_, nd), rng), target)
            if sc < cur:
                pairs, d, cur = np_, nd, sc
        final = mp.curve(layout, runs, key_of(pairs, d), rng)
        again = mp.curve(layout, runs, key_of(pairs, d), random.Random(99))
        print(f"  start {name}: dist {cur:.3f} (re-scored {mp.ms.dist(again, target):.3f}) curve "
              + " ".join(f"{x:.2f}" for x in final) + f" | pairs {sorted(tuple(sorted(p)) for p in pairs)} d {d}",
              flush=True)
    print("  B zl / B it distance for scale: 0.006", flush=True)


if __name__ == "__main__":
    main()
