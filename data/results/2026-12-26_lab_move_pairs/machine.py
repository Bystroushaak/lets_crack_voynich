"""
Move pairs: the return after two words as a turn there and back. Which inverse pairs of the key give B?

On a 17-place move wheel (place += key[letter]) the place returns after two moves iff the two letters have
opposite steps (+d, -d), or both are the step-0 letter (Latin `s`, move_runs). So the lag-2 return rate
depends only on which letters the key pairs as inverses, not on the sizes d; lag 3 and on depend on d.
B's gallows/bench cores: k = 1..3 at 1.12 1.26 1.07 of the in-line shuffle (copy_move), and fable's
"the whole word comes back one word later" (I394) is this peak.

Assumption: the letters sit on the core slots of B ZL lines (other words do not turn the wheel).
Machine (round trip): KeyMove of move_steps with key = s -> 0 and 8 inverse pairs (x -> +d, y -> -d).
Pairings: MAX / MIN weight matching of the 16 other letters on w(x, y) = n(xy) + n(yx), adjacent letters
in the laid text; RANDOM pairings (60). Step sizes d dealt at random (they do not touch lag 2).
"""

from __future__ import annotations

import sys
import random
import importlib.util
from pathlib import Path
from collections import Counter

import networkx as nx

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


def laid() -> tuple[list[list], list[list[int]]]:
    """
    Latin letters on the core slots of B ZL; returns the slot layout and the letter runs per line.
    """
    stream = ar.units()["LAT letters"][0]
    at, layout, runs = 0, [], []
    for lines in cm.b_core_folios("zl").values():
        for ln in lines:
            n = sum(x[0] != "#" for x in ln)
            runs.append(stream[at : at + n])
            layout.append(ln)
            at += n
    return layout, runs


def key_from_pairs(pairs: list[tuple[int, int]], rng: random.Random) -> dict[int, int]:
    d = list(range(1, 9))
    rng.shuffle(d)
    key = {S: 0}
    for (x, y), step in zip(pairs, d):
        key[x], key[y] = step, -step
    return key


def matching(runs: list[list[int]], maximum: bool) -> list[tuple[int, int]]:
    n = Counter()
    for r in runs:
        for a, b in zip(r, r[1:]):
            if a != S and b != S and a != b:
                n[frozenset((a, b))] += 1
    g = nx.Graph()
    top = max(n.values())
    for e, c in n.items():
        a, b = tuple(e)
        g.add_edge(a, b, weight=c if maximum else top + 1 - c)
    for a in range(N):
        for b in range(a + 1, N):
            if S not in (a, b) and not g.has_edge(a, b):
                g.add_edge(a, b, weight=0 if maximum else top + 1)
    m = nx.max_weight_matching(g, maxcardinality=True)
    assert len(m) == 8
    return [tuple(sorted(e)) for e in m]


def random_pairs(rng: random.Random) -> list[tuple[int, int]]:
    letters = [l for l in range(N) if l != S]
    rng.shuffle(letters)
    return [(letters[i], letters[i + 1]) for i in range(0, 16, 2)]


def curve(layout, runs, key, rng) -> list[float]:
    wr = ms.KeyMove(key)
    lines = []
    for ln, r in zip(layout, runs):
        places = wr.write([r])[0]
        assert wr.read([places]) == [r]
        it = iter(places)
        lines.append([f"p{next(it)}" if x[0] != "#" else x for x in ln])
    return ar.profile(lines, rng, shuffles=6)


def main() -> None:
    rng = random.Random(1)
    layout, runs = laid()
    target = ar.profile([l for ls in cm.b_core_folios("zl").values() for l in ls], rng)
    print("== curve k = 1..8 of the place / in-line shuffle (letters on B ZL core slots)", flush=True)
    print("  B zl cores        " + " ".join(f"{x:.2f}" for x in target), flush=True)
    for name, pairs in (("MAX pairing", matching(runs, True)), ("MIN pairing", matching(runs, False))):
        for seed in (1, 2):
            p = curve(layout, runs, key_from_pairs(pairs, random.Random(seed)), rng)
            print(f"  {name} d-seed {seed} " + " ".join(f"{x:.2f}" for x in p), flush=True)
        print(f"    pairs: {sorted(pairs)}", flush=True)
    k2 = []
    for seed in range(60):
        p = curve(layout, runs, key_from_pairs(random_pairs(random.Random(500 + seed)), random.Random(seed)), rng)
        k2.append(p[1])
    k2.sort()
    print(f"  RANDOM pairings (60): k2 median {k2[30]:.2f}, 5-95 % [{k2[3]:.2f}, {k2[56]:.2f}], max {k2[-1]:.2f}",
          flush=True)


if __name__ == "__main__":
    main()
