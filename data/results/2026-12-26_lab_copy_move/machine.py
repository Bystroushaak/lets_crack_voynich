"""
Copy + move: a 17-place move wheel for the letters plus fable's in-line copy. Does the pair give the whole
local signature of B's gallows/bench cores?

Walls so far (26 Dec): no dip at k = 1 (adjacent_repeat, M127) -> no fixed key; R/shuffle ~1 and Latin
`s` as the step-0 letter (move_runs); the fall of repeats at k = 5-8 is not one drifting ring (move_steps,
core_ring). fable (I394, line_setting_or_copy): about 1/5 of body returns in a line are the earlier word
written again, at distance >= 2, never next to it.

Writer: place += key[letter] on 17 places (Latin, s = 0, other steps dealt at random); B ZL's 2977 core types
are dealt to the 17 places, and a place writes one of its own cores with B's frequencies (so the plant's
core distribution is B's). Before a word, with probability c the hand writes again a word
already in the line at distance d = 2 + Geometric(1/2), not equal to the previous word. Reader: a word equal
to the previous word is a step 0; a word equal to an earlier one (distance >= 2) is a copy and is skipped;
otherwise it is a move. The writer keeps this unambiguous by changing the variant of a genuine word that would
equal an earlier word at distance >= 2. Words sit on the core slots of B ZL lines (other words are '#').
"""

from __future__ import annotations

import sys
import math
import random
import importlib.util
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

import harness


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, RESULTS / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ms = load("move_steps", "2026-12-26_lab_move_steps/machine.py")
mr = load("move_runs", "2026-12-26_lab_move_runs/machine.py")
cr = load("core_ring", "2026-12-26_lab_core_ring/machine.py")
ar = ms.ar
N, VARIANTS = 17, 175
W = [1 / (i + 1) for i in range(VARIANTS)]


class CopyMove:
    def __init__(self, key_seed: int, c: float, rng: random.Random) -> None:
        self.mv = ms.KeyMove(ms.random_key(random.Random(key_seed), 14))
        self.c, self.rng = c, rng
        freq = Counter(x for ls in b_core_folios("zl").values() for ln in ls for x in ln if x[0] != "#")
        types = sorted(freq)
        random.Random(key_seed).shuffle(types)
        self.pool = [types[p::N] for p in range(N)]
        self.weight = [[freq[t] for t in pool] for pool in self.pool]
        self.place_of = {t: p for p, pool in enumerate(self.pool) for t in pool}

    def variant(self, place: int) -> str:
        return self.rng.choices(self.pool[place], self.weight[place])[0]

    def write_line(self, letters: list[int], slots: int) -> tuple[list[str], int]:
        """
        Writes until `slots` words stand on the line; returns the words and how many letters it used.
        """
        words, pos, used, last_copy = [], 0, 0, False
        while len(words) < slots:
            if len(words) >= 2 and self.rng.random() < self.c:
                d = 2
                while self.rng.random() < 0.5 and d < len(words):
                    d += 1
                src = words[-d]
                if src != words[-1]:
                    words.append(src)
                    last_copy = True
                    continue
            if used == len(letters):
                break
            new = (pos + self.mv.key[letters[used]]) % N
            earlier = set(words[:-1])
            for _ in range(200):
                w = self.variant(new)
                if words and w == words[-1]:
                    if not last_copy:
                        break
                elif w not in earlier:
                    break
            else:
                raise RuntimeError("no free variant")
            words.append(w)
            pos, used, last_copy = new, used + 1, False
        return words, used

    def read_line(self, words: list[str]) -> list[int]:
        pos, letters = 0, []
        for i, w in enumerate(words):
            if i and w == words[i - 1]:
                letters.append(self.mv.inv[0])
                continue
            if w in words[: max(0, i - 1)]:
                continue
            p = self.place_of[w]
            letters.append(self.mv.inv[(p - pos) % N])
            pos = p
        return letters


def b_core_folios(reading: str) -> dict[str, list[list[str]]]:
    return {f: [[ms.core(w) for w in l.words] for p in ps for l in p] for f, ps in harness.load_b(reading).items()}


def plant(c: float, seed: int) -> dict[str, list[list[str]]]:
    stream = ar.units()["LAT letters"][0]
    wr, at, out = CopyMove(300 + seed, c, random.Random(seed)), 0, {}
    for f, lines in b_core_folios("zl").items():
        rows = []
        for ln in lines:
            slots = sum(x[0] != "#" for x in ln)
            letters = stream[at : at + slots]
            words, used = wr.write_line(letters, slots)
            assert wr.read_line(words) == letters[:used]
            at += used
            it = iter(words)
            rows.append([next(it, f"#e{at}") if x[0] != "#" else x for x in ln])
        out[f] = rows
    return out


def holdout_gain(by_folio: dict, rng: random.Random, reps: int = 10) -> float:
    def gain(train, test):
        pairs = [(a, b) for ln in train for a, b in zip(ln, ln[1:]) if a[0] != "#" and b[0] != "#"]
        uni = Counter(b for _, b in pairs)
        big = defaultdict(Counter)
        for a, b in pairs:
            big[a][b] += 1
        n, v = sum(uni.values()), len(uni) + 1
        bu = bb = t = 0.0
        for ln in test:
            for a, b in zip(ln, ln[1:]):
                if a[0] == "#" or b[0] == "#":
                    continue
                u = (uni[b] + 0.5) / (n + 0.5 * v)
                cnt = big.get(a)
                p = (cnt[b] + len(cnt) * u) / (sum(cnt.values()) + len(cnt)) if cnt else u
                bu -= math.log2(u)
                bb -= math.log2(p)
                t += 1
        return (bu - bb) / t

    odd, even = harness.odd_even_split(by_folio)
    tr = [l for f in odd for l in by_folio[f]]
    te = [l for f in even for l in by_folio[f]]
    slot = lambda ls: [_slot(l, rng) for l in ls]
    return gain(tr, te) - sum(gain(slot(tr), slot(te)) for _ in range(reps)) / reps


def _slot(ln, rng):
    idx = [i for i, x in enumerate(ln) if x[0] != "#"]
    vals = [ln[i] for i in idx]
    rng.shuffle(vals)
    new = list(ln)
    for i, v in zip(idx, vals):
        new[i] = v
    return new


def signature(name: str, by_folio: dict, rng: random.Random, target: list[float] | None) -> list[float]:
    lines = [l for ls in by_folio.values() for l in ls]
    prof = ar.profile(lines, rng, shuffles=10)
    try:
        rn, _, _, r4, r4n = mr.norm(lines, rng, 60)
    except ZeroDivisionError:
        rn, r4, r4n = float("nan"), mr.runs4(lines), float("nan")
    top, vals, _ = cr.spectrum(lines, rng)
    nl = max(cr.spectrum(cr.shuffled(lines, rng), rng, top)[1][1] for _ in range(3))
    g = holdout_gain(by_folio, rng)
    d = ms.dist(prof, target) if target else 0.0
    print(f"  {name:22} " + " ".join(f"{x:.2f}" for x in prof) + f" | dist {d:.3f} | R/sh {rn:.2f} | 4+ {r4} vs {r4n:.1f}"
          f" | l2 {vals[1]:.2f} (sh max {nl:.2f}) | nbr gain {g:+.3f}", flush=True)
    return prof


def main() -> None:
    rng = random.Random(1)
    print("== core signature: curve k = 1..8 | dist to B ZL | R/shuffle | runs 4+ vs shuffle | lambda2 | neighbour gain",
          flush=True)
    target = signature("B zl", b_core_folios("zl"), rng, None)
    signature("B it", b_core_folios("it"), rng, target)
    for c in (0.0, 0.1, 0.2, 0.3):
        for seed in (1, 2):
            signature(f"COPY+MOVE c={c:.1f} s{seed}", plant(c, seed), rng, target)


if __name__ == "__main__":
    main()
