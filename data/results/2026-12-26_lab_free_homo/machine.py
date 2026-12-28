"""
Free homophones without a carrier (task 42): every core type of B belongs to one of 17 places, and a place
writes any of its cores with B's own frequencies. No core dominates a place.

Writer: Latin letters on B ZL core slots -> places (MOVE: the move wheel, the key changes on every boundary;
FIXED: place = letter) -> a core drawn from that place's pool. Reader: core -> place (each core has one
place) -> letters. Round trip on every line.

Expectation before the run: a reader that knows the place from the core keeps the whole dependence of
neighbouring places, I(core, next core) = I(place, next place); homophones only thin the sample. So free
homophones should not bring the move wheel down to B's x1.18 (sorted_rows).
"""

from __future__ import annotations

import sys
import math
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


sr = load("sorted_rows", "2026-12-26_lab_sorted_rows/machine.py")
mp = load("move_pairs", "2026-12-26_lab_move_pairs/machine.py")
cm, ms, ar = sr.cm, sr.ms, sr.ar
N = 17


class FreeHomo:
    def __init__(self, seed: int, packed: bool = False) -> None:
        freq = Counter(x for ls in cm.b_core_folios("zl").values() for ln in ls for x in ln if x[0] != "#")
        rng = random.Random(seed)
        types = sorted(freq, key=lambda c: (-freq[c], rng.random()))
        load_, self.place_of = [0] * N, {}
        self.pool = [[] for _ in range(N)]
        cap = sum(freq.values()) / N
        for i, c in enumerate(types):
            fit = [j for j in range(N) if load_[j] and load_[j] + freq[c] <= cap]
            if packed and i < N and fit:
                p = max(fit, key=lambda j: (load_[j], rng.random()))
            else:
                p = min(range(N), key=lambda j: (load_[j], rng.random()))
            load_[p] += freq[c]
            self.place_of[c] = p
            self.pool[p].append(c)
        self.w = [[freq[c] for c in pool] for pool in self.pool]
        self.rng = random.Random(seed + 1)

    def write(self, places: list[int]) -> list[str]:
        return [self.rng.choices(self.pool[p], self.w[p])[0] for p in places]

    def read(self, cores: list[str]) -> list[int]:
        return [self.place_of[c] for c in cores]


def plant(kind: str, seed: int, lang: str = "LAT", packed: bool = False) -> dict[str, list[list[str]]]:
    stream = ar.units()[f"{lang} letters"][0]
    if kind == "MOVE_FIT":
        pairs, d = sr.FIT_KEY
        key = {sr.S: 0}
        for (x, y), step in zip(pairs, d):
            key[x], key[y] = step, -step
    elif kind == "MOVE_RAND":
        rng = random.Random(700 + seed)
        key = mp.key_from_pairs(mp.random_pairs(rng), rng)
    else:
        key = None
    wheel = ms.KeyMove(key) if key else None
    homo, at, out = FreeHomo(seed, packed), 0, {}
    for f, lines in cm.b_core_folios("zl").items():
        rows = []
        for ln in lines:
            n = sum(x[0] != "#" for x in ln)
            letters = stream[at : at + n]
            at += n
            places = wheel.write([letters])[0] if wheel else list(letters)
            cores = homo.write(places)
            got = homo.read(cores)
            assert (wheel.read([got])[0] if wheel else got) == letters
            it = iter(cores)
            rows.append([next(it) if x[0] != "#" else x for x in ln])
        out[f] = rows
    return out


def measure(by_folio: dict, rng: random.Random, frac: float = 1.0) -> tuple[float, float, float, int]:
    lines = [l for ls in by_folio.values() for l in ls]
    lines = lines[: int(len(lines) * frac)]
    prof = ar.profile(lines, rng, shuffles=6)
    dip = prof[0] / (sum(prof[1:4]) / 3)
    _, du, _, pairs = sr.stat(lines)
    top = [c for c, _ in Counter(x for ln in lines for x in ln if x[0] != "#").most_common(N)]
    null = sum(sr.stat(sr.slot_shuffle(lines, rng), top)[1] for _ in range(8)) / 8
    gain = cm.holdout_gain(by_folio, rng, reps=4) if frac == 1.0 else float("nan")
    return dip, du / null, gain, pairs


def top17_cores() -> list[str]:
    freq = Counter(x for ls in cm.b_core_folios("zl").values() for ln in ls for x in ln if x[0] != "#")
    return [c for c, _ in freq.most_common(N)]


def gain_by_class(by_folio: dict, rng: random.Random, reps: int = 4) -> list[float]:
    """
    cm.holdout_gain split by the pair (previous core, core): both among the 17 commonest, one of them, neither.
    Each part is a sum over its pairs divided by all pairs, so the three add up to the whole gain.
    """
    allc = Counter(x for ls in by_folio.values() for ln in ls for x in ln if x[0] != "#")
    top = {c for c, _ in allc.most_common(N)}

    def gain(train, test):
        pairs = [(a, b) for ln in train for a, b in zip(ln, ln[1:]) if a[0] != "#" and b[0] != "#"]
        uni = Counter(b for _, b in pairs)
        big = {}
        for a, b in pairs:
            big.setdefault(a, Counter())[b] += 1
        n, v = sum(uni.values()), len(uni) + 1
        out, t = [0.0, 0.0, 0.0], 0
        for ln in test:
            for a, b in zip(ln, ln[1:]):
                if a[0] == "#" or b[0] == "#":
                    continue
                u = (uni[b] + 0.5) / (n + 0.5 * v)
                cnt = big.get(a)
                p = (cnt[b] + len(cnt) * u) / (sum(cnt.values()) + len(cnt)) if cnt else u
                out[2 - (a in top) - (b in top)] += math.log2(p / u)
                t += 1
        return [x / t for x in out]

    odd, even = cm.harness.odd_even_split(by_folio)
    tr = [l for f in odd for l in by_folio[f]]
    te = [l for f in even for l in by_folio[f]]
    real = gain(tr, te)
    null = [0.0, 0.0, 0.0]
    for _ in range(reps):
        g = gain(sr.slot_shuffle(tr, rng), sr.slot_shuffle(te, rng))
        null = [a + b / reps for a, b in zip(null, g)]
    return [a - b for a, b in zip(real, null)]


def row(name: str, vals: tuple) -> str:
    dip, d, g, pairs = vals
    return f"  {name:24} dip {dip:.2f} | D_u/shuffle x{d:.2f} | nbr gain {g:+.3f} | pairs {pairs}"


def main() -> None:
    rng = random.Random(1)
    h = FreeHomo(1)
    sizes = sorted(len(p) for p in h.pool)
    top17 = Counter(h.place_of[c] for c in top17_cores())
    print(f"== dealing: {len(h.place_of)} core types, pool sizes {sizes[0]}..{sizes[-1]}, "
          f"places holding the 17 commonest: {len(top17)} (max {max(top17.values())} in one)", flush=True)
    print("== B", flush=True)
    for r in ("zl", "it"):
        print(row(f"B {r}", measure(cm.b_core_folios(r), rng)), flush=True)
    print("== free-homophone plants (LAT unless marked)", flush=True)
    for kind in ("MOVE_FIT", "MOVE_RAND", "FIXED"):
        for seed in (1, 2):
            print(row(f"{kind} s{seed}", measure(plant(kind, seed), rng)), flush=True)
    for kind in ("MOVE_RAND", "FIXED"):
        print(row(f"{kind} ITA s1", measure(plant(kind, 1, "ITA"), rng)), flush=True)
    print("== packed dealing: the 17 commonest cores share places (capacity = 1/17 of all cores)", flush=True)
    hp = FreeHomo(1, packed=True)
    held = Counter(hp.place_of[c] for c in top17_cores())
    print(f"  places holding the 17 commonest: {len(held)} (max {max(held.values())} in one)", flush=True)
    for kind in ("MOVE_FIT", "MOVE_RAND"):
        for seed in (1, 2):
            print(row(f"{kind} packed s{seed}", measure(plant(kind, seed, packed=True), rng)), flush=True)
    print("== neighbour gain by pair class (top-top, top-rare, rare-rare; adds up to the whole)", flush=True)
    for name, bf in (("B zl", cm.b_core_folios("zl")), ("B it", cm.b_core_folios("it")),
                     ("MOVE_FIT s1", plant("MOVE_FIT", 1)), ("MOVE_RAND packed s1", plant("MOVE_RAND", 1, packed=True)),
                     ("FIXED s1", plant("FIXED", 1))):
        print(f"  {name:24} " + " ".join(f"{x:+.3f}" for x in gain_by_class(bf, rng)), flush=True)
    print("== power: D_u/shuffle on the first part of the lines", flush=True)
    b = cm.b_core_folios("zl")
    for frac in (0.125, 0.25, 0.5):
        print(row(f"B zl {frac}", measure(b, rng, frac)), flush=True)
        for kind in ("MOVE_FIT", "FIXED"):
            print(row(f"{kind} s1 {frac}", measure(plant(kind, 1), rng, frac)), flush=True)


if __name__ == "__main__":
    main()
