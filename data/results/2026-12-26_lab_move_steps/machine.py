"""
Move wheel with small turns: does it give the shape of B's core repeats along a line?

B's gallows/bench cores, same core k words later / in-line shuffle (adjacent_repeat, move_runs):
ZL 1.13 1.24 1.07 1.03 0.90 0.88 0.75 0.66 - the peak is at k = 2, not 1, and far pairs fall below 1.
Axiom of the hand: small turns. If frequent letters are small steps (+1, -1, +2, -2, ...), a return
after two words (+d then -d) is commoner than after one (step 0), and the place stays near itself
along the line. move_runs left `s` as the only Latin step-0 letter that fits B.

Machine: 17 places, place 0 at line start, place += key[letter]; reader: letter = inv[(new - old) mod 17].
SMALL_FREQ: s -> 0, the other 16 letters by frequency -> +1, -1, +2, -2, ..., +8, -8.
RANDOM: s -> 0, the 16 nonzero steps dealt at random (30 keys), the null of the same freedom.
"""

from __future__ import annotations

import sys
import random
import importlib.util
from pathlib import Path
from collections import Counter

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, RESULTS / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ar = load("adjacent_repeat", "2026-12-26_lab_adjacent_repeat/machine.py")


def core(w: str, _fresh=iter(range(10**9))) -> str:
    """
    Gallows/bench core as in move_runs/gallows_core.py; any other word gets a token of its own.
    """
    m = ar.probes.pme_split(w)[1]
    return m if any(g in m for g in ("k", "t", "p", "f", "ch", "sh")) else f"#{next(_fresh)}"

N = 17
SMALL = [0] + [s for d in range(1, 9) for s in (d, -d)]
S_LETTER = {"LAT": 14, "ITA": 2}


class KeyMove:
    def __init__(self, key: dict[int, int], n: int = N) -> None:
        self.n = n
        self.key = {l: s % n for l, s in key.items()}
        assert len(set(self.key.values())) == len(self.key) == N
        self.inv = {s: l for l, s in self.key.items()}

    def write(self, lines: list[list[int]]) -> list[list[int]]:
        out = []
        for ln in lines:
            pos, places = 0, []
            for letter in ln:
                pos = (pos + self.key[letter]) % self.n
                places.append(pos)
            out.append(places)
        return out

    def read(self, written: list[list[int]]) -> list[list[int]]:
        out = []
        for ln in written:
            pos, letters = 0, []
            for p in ln:
                letters.append(self.inv[(p - pos) % self.n])
                pos = p
            out.append(letters)
        return out


def small_freq_key(freq: Counter, stay: int) -> dict[int, int]:
    others = [l for l, _ in freq.most_common() if l != stay]
    others += [l for l in range(N) if l not in others and l != stay]
    return {stay: 0, **{l: s for l, s in zip(others, SMALL[1:])}}


def random_key(rng: random.Random, stay: int) -> dict[int, int]:
    steps = SMALL[1:]
    rng.shuffle(steps)
    letters = [l for l in range(N) if l != stay]
    return {stay: 0, **dict(zip(letters, steps))}


def dist(a: list[float], b: list[float]) -> float:
    return sum((x - y) ** 2 for x, y in zip(a, b))


def fmt(name: str, prof: list[float], target: list[float]) -> str:
    return (f"  {name:34} " + " ".join(f"{x:5.2f}" for x in prof)
            + f" | k2/k1 {prof[1] / prof[0]:4.2f}  dist {dist(prof, target):.3f}")


def ring_sizes(plain, freq, stay, target, rng, lang) -> None:
    """
    The same 17 steps (0, +-1 .. +-8) on a larger ring: 34 or 68 places (R2 is 68 items, 17 x 4).
    The place then drifts slowly along the line instead of mixing in a few words.
    """
    for n in (34, 68):
        wr = KeyMove(small_freq_key(freq, stay), n)
        written = wr.write(plain)
        assert wr.read(written) == plain
        p_small = ar.profile(written, rng)
        print(fmt(f"{lang} ring {n} SMALL_FREQ", p_small, target), flush=True)
        dists = []
        for seed in range(20):
            wr = KeyMove(random_key(random.Random(200 + seed), stay), n)
            written = wr.write(plain)
            assert wr.read(written) == plain
            p = ar.profile(written, rng, shuffles=6)
            dists.append((dist(p, target), p))
        dists.sort(key=lambda x: x[0])
        print(fmt(f"{lang} ring {n} RANDOM best of 20", dists[0][1], target), flush=True)
        print(fmt(f"{lang} ring {n} RANDOM median", dists[10][1], target), flush=True)


def main() -> None:
    rng = random.Random(1)
    print("== same unit k words later / in-line shuffle, k = 1..8; dist = squared distance to B ZL core", flush=True)
    target = None
    for reading in ("zl", "it"):
        lines = [[core(w) for w in ln] for ln in ar.b_lines(reading)]
        prof = ar.profile(lines, rng)
        target = target or prof
        print(fmt(f"B {reading} gallows core", prof, target), flush=True)
    shape = ar.b_lines("zl")
    units = ar.units()
    for lang in ("LAT", "ITA"):
        stream = units[f"{lang} letters"][0]
        plain = ar.lay(stream, shape)
        stay = S_LETTER[lang]
        freq = Counter(stream)
        wr = KeyMove(small_freq_key(freq, stay))
        written = wr.write(plain)
        assert wr.read(written) == plain
        p_small = ar.profile(written, rng)
        print(fmt(f"{lang} SMALL_FREQ (s/c = 0)", p_small, target), flush=True)
        dists, k21 = [], []
        for seed in range(30):
            wr = KeyMove(random_key(random.Random(100 + seed), stay))
            written = wr.write(plain)
            assert wr.read(written) == plain
            p = ar.profile(written, rng, shuffles=6)
            dists.append(dist(p, target))
            k21.append(p[1] / p[0])
            if seed < 2:
                print(fmt(f"{lang} RANDOM key {seed}", p, target), flush=True)
        ring_sizes(plain, freq, stay, target, rng, lang)
        dists.sort()
        print(f"  {lang} RANDOM 30 keys: dist median {dists[15]:.3f} min {dists[0]:.3f}; "
              f"k2/k1 median {sorted(k21)[15]:.2f} max {max(k21):.2f}; SMALL_FREQ beats "
              f"{sum(d > dist(p_small, target) for d in dists)}/30", flush=True)


if __name__ == "__main__":
    main()
