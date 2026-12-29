"""
The middle M as the wheel's position, the letter as the move: do runs of the same M avoid lengthening?

Anchor (clean): f85r1.30 `chdy chdy`, f66r.54 `qokeody qokeody`, f66r.68 `daiin daiin`; elsewhere
f75r.13 `qokedy` four times. adjacent_repeat (26 Dec) left M without the plain text's dip at k = 1, as
a move cipher would. Under a move cipher (RemoteFox: "the message is in the movement"), the same M twice
is the letter that maps to step 0; the same M three times is that letter twice in a row, which a plain
text avoids. So after AA the next repeat must be rarer than repeats in general:

    R = P(x_{i+2} == x_{i+1} | x_{i+1} == x_i) / P(x_{i+2} == x_{i+1})     (inside a line)

R is divided by R under in-line shuffle (`norm`): raw R is inflated by lines with a concentrated
vocabulary (B raw 3.76, shuffled 3.79). Normalised R < 1 for a move cipher with a non-doubling step-0
letter, > 1 for sequential copying. Writers (round trip): MOVE (position on 17 places, step = key[letter], 12 Zipf homophones per
place, position 0 at line start), HOMO (fixed key), COPY (with prob c the previous word is written again; a null, not a cipher: the copy drops the unit).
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

import probes


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, RESULTS / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ar = load("adjacent_repeat", "2026-12-26_lab_adjacent_repeat/machine.py")
N, VARIANTS = 17, 12


def run_ratio(lines: list[list]) -> tuple[float, int, int]:
    aa = aaa = rep = tot = 0
    for ln in lines:
        for i in range(len(ln) - 2):
            tot += 1
            rep += ln[i + 2] == ln[i + 1]
            if ln[i + 1] == ln[i]:
                aa += 1
                aaa += ln[i + 2] == ln[i + 1]
    base = rep / max(1, tot)
    return (aaa / aa) / base if aa and base else float("nan"), aa, aaa


def shuffled(lines: list[list], rng: random.Random) -> list[list]:
    out = []
    for ln in lines:
        ln = list(ln)
        rng.shuffle(ln)
        out.append(ln)
    return out


def runs4(lines: list[list]) -> int:
    n = 0
    for ln in lines:
        i = 0
        while i < len(ln):
            j = i
            while j + 1 < len(ln) and ln[j + 1] == ln[i]:
                j += 1
            n += j - i + 1 >= 4
            i = j + 1
    return n


def norm(lines: list[list], rng: random.Random, n: int = 100) -> tuple[float, int, int, float, float]:
    """
    R / R under in-line shuffle (line vocabulary kept), the share of shuffles with R >= real,
    and runs of 4+ real against the shuffle mean. Without this, lines with a concentrated vocabulary
    make R > 1 by selection alone.
    """
    real = run_ratio(lines)[0]
    rs, r4 = [], []
    for _ in range(n):
        sh = shuffled(lines, rng)
        rs.append(run_ratio(sh)[0])
        r4.append(runs4(sh))
    rs = [x for x in rs if x == x]
    mean = sum(rs) / len(rs)
    return real / mean, sum(x >= real for x in rs), len(rs), runs4(lines), sum(r4) / n


def boot(lines: list[list], rng: random.Random, n: int = 400) -> tuple[float, float, float]:
    vals = []
    for _ in range(n):
        r, _, _ = run_ratio([lines[rng.randrange(len(lines))] for _ in lines])
        vals.append(r)
    vals.sort()
    return run_ratio(lines)[0], vals[int(0.05 * n)], vals[int(0.95 * n)]


class Move:
    def __init__(self, rng: random.Random, stay_letter: int) -> None:
        steps = list(range(1, N))
        rng.shuffle(steps)
        self.key = {}
        for letter in range(N):
            self.key[letter] = 0 if letter == stay_letter else steps.pop()
        self.inv = {s: l for l, s in self.key.items()}
        self.rng = rng
        self.w = [1 / (i + 1) for i in range(VARIANTS)]

    def write(self, lines: list[list[int]]) -> list[list[str]]:
        out = []
        for ln in lines:
            pos, words = 0, []
            for letter in ln:
                pos = (pos + self.key[letter]) % N
                words.append(f"p{pos}v{self.rng.choices(range(VARIANTS), self.w)[0]}")
            out.append(words)
        return out

    def read(self, written: list[list[str]]) -> list[list[int]]:
        out = []
        for ln in written:
            pos, letters = 0, []
            for w in ln:
                new = int(w[1:].split("v")[0])
                letters.append(self.inv[(new - pos) % N])
                pos = new
            out.append(letters)
        return out


class Copy:
    def __init__(self, rng: random.Random, c: float) -> None:
        self.rng, self.c = rng, c
        self.homo = ar.Homo(rng, False)

    def write(self, lines: list[list[int]]) -> list[list[str]]:
        out = []
        for ln in lines:
            words = []
            for u in ln:
                if words and self.rng.random() < self.c:
                    words.append(words[-1] + "'")
                else:
                    words.append(self.homo.write([[u]], N)[0][0])
            out.append(words)
        return out

    def read(self, written: list[list[str]]) -> list[list[str]]:
        return [[w.rstrip("'") for w in ln] for ln in written]


def main() -> None:
    rng = random.Random(1)
    print("== R = P(AAA | AA) / P(repeat), inside lines; 90 % bootstrap over lines", flush=True)
    for reading in ("zl", "it"):
        lines = ar.b_lines(reading)
        for name, f in (("word", lambda w: w), ("middle M", lambda w: probes.pme_split(w)[1]),
                        ("body M+E", lambda w: "|".join(probes.pme_split(w)[1:]))):
            part = [[f(w) for w in ln] for ln in lines]
            rn, ge, nn, r4, r4n = norm(part, rng)
            _, aa, aaa = run_ratio(part)
            k1 = ar.profile(part, rng, shuffles=5)[0]
            print(f"  B {reading} {name:9} R/shuffle {rn:.2f} (shuffles >= real {ge}/{nn})  AA {aa}  AAA {aaa}  "
                  f"runs 4+ {r4} vs {r4n:.1f}  k1 {k1:.2f}", flush=True)
    shape = ar.b_lines("zl")
    units = ar.units()
    for lang in ("LAT", "ITA", "GER"):
        stream, _ = units[f"{lang} letters"]
        freq = Counter(stream)
        plain = ar.lay(stream, shape)
        by_freq = [l for l, _ in freq.most_common()]
        share = {l: freq[l] / len(stream) for l in by_freq}
        near = min(by_freq, key=lambda l: abs(share[l] * N - 1.09))
        for label, stay in (("stay = most frequent", by_freq[0]), ("stay matched to B k1", near)):
            wr = Move(random.Random(3), stay)
            written = wr.write(plain)
            assert wr.read(written) == plain
            places = [[w.split("v")[0] for w in ln] for ln in written]
            rn, ge, nn, r4, r4n = norm(places, rng)
            k1 = ar.profile(places, rng, shuffles=5)[0]
            print(f"  MOVE {lang} {label:22} (share {share[stay]:.3f}) R/shuffle {rn:.2f} ({ge}/{nn})  runs 4+ {r4} "
                  f"vs {r4n:.1f}  k1 {k1:.2f}", flush=True)
        homo = ar.Homo(random.Random(3), False)
        hw = homo.write(plain, N)
        assert homo.read(hw, N) == plain
        rn, ge, nn, _, _ = norm([[w.split("v")[0] for w in ln] for ln in hw], rng)
        print(f"  HOMO {lang} fixed key, letter part       R/shuffle {rn:.2f} ({ge}/{nn})", flush=True)
    plain = ar.lay(units["LAT letters"][0], shape)
    for c in (0.02, 0.05):
        wr = Copy(random.Random(5), c)
        written = wr.write(plain)
        rn, ge, nn, r4, r4n = norm([[w.rstrip("'") for w in ln] for ln in written], rng)
        print(f"  COPY LAT c={c:.2f} (previous word again)    R/shuffle {rn:.2f} ({ge}/{nn})  runs 4+ {r4} vs {r4n:.1f}",
              flush=True)


if __name__ == "__main__":
    main()
