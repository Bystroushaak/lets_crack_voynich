"""
Prefix as key (hypothesis from free_homo): the word's own prefix P (or ending E) picks the rotation, and the core is
read against it. Then nothing chains from word to word but the seam, and the letter's dependence sits inside the word.

Writer: for each B ZL word with a core, keep its real P and E; a Latin letter l goes to place (l + rot[P]) mod 17
and a core is drawn from that place's pool (free_homo's dealing: every core type in one place, B's frequencies).
P types are dealt to 17 rotations of equal weight. Reader: l = (place(core) - rot[P]) mod 17. KEY_E: the same with
E. CHECK: rot = 0 for every P (the core alone carries the letter; P and the core must come out independent).

Forced: under a key-stream P the rows P(place | P) are shifts of one vector (the letter frequencies), so the P x core
table is a circulant seen through the dealing: its residual spreads over many singular values. A grammar of the
word (P and M that suit each other) is a few modes.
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


fh = load("free_homo", "2026-12-26_lab_free_homo/machine.py")
rk = load("free_homo_rank", "2026-12-26_lab_free_homo/rank.py")
cm, ar, harness = fh.cm, fh.ar, fh.cm.harness
probes = ar.probes
N, TOP_P = 17, 10


def b_words(reading: str) -> dict[str, list[list[tuple[str, str, str]]]]:
    return {f: [[probes.pme_split(w) for w in l.words] for p in ps for l in p] for f, ps in harness.load_b(reading).items()}


def is_core(m: str) -> bool:
    return any(g in m for g in ("k", "t", "p", "f", "ch", "sh"))


class KeyPart:
    def __init__(self, seed: int, part: int | None) -> None:
        self.part, self.homo = part, fh.FreeHomo(seed)
        self.rot: dict[str, int] = {}
        if part is None:
            return
        freq = Counter(w[part] for ls in b_words("zl").values() for ln in ls for w in ln if is_core(w[1]))
        rng, load_ = random.Random(seed + 7), [0] * N
        for t in sorted(freq, key=lambda t: (-freq[t], rng.random())):
            r = min(range(N), key=lambda j: (load_[j], rng.random()))
            load_[r] += freq[t]
            self.rot[t] = r

    def r(self, word: tuple[str, str, str]) -> int:
        return 0 if self.part is None else self.rot[word[self.part]]

    def write(self, letter: int, word: tuple[str, str, str]) -> str:
        return self.homo.write([(letter + self.r(word)) % N])[0]

    def read(self, core: str, word: tuple[str, str, str]) -> int:
        return (self.homo.read([core])[0] - self.r(word)) % N


def plant(part: int | None, seed: int) -> dict[str, list[list[tuple[str, str, str]]]]:
    stream = ar.units()["LAT letters"][0]
    key, at, out = KeyPart(seed, part), 0, {}
    for f, lines in b_words("zl").items():
        rows = []
        for ln in lines:
            new = []
            for w in ln:
                if not is_core(w[1]):
                    new.append(w)
                    continue
                l = stream[at]
                at += 1
                nw = (w[0], key.write(l, w), w[2])
                assert key.read(nw[1], nw) == l
                new.append(nw)
            rows.append(new)
        out[f] = rows
    return out


def table(lines, tops, part, rng=None):
    tp, tm = tops
    ip, im = {t: i for i, t in enumerate(tp)}, {t: i for i, t in enumerate(tm)}
    m = np.zeros((len(tp), len(tm)))
    for ln in lines:
        ws = [w for w in ln if is_core(w[1])]
        ps = [w[part] for w in ws]
        if rng:
            rng.shuffle(ps)
        for p, w in zip(ps, ws):
            if p in ip and w[1] in im:
                m[ip[p], im[w[1]]] += 1
    return m


def within(name: str, by_folio: dict, part: int, rng: random.Random) -> str:
    lines = [l for ls in by_folio.values() for l in ls]
    cw = [w for ln in lines for w in ln if is_core(w[1])]
    tops = ([t for t, c in Counter(w[part] for w in cw).most_common(TOP_P) if c >= 50],
            [t for t, _ in Counter(w[1] for w in cw).most_common(N)])
    exp = np.maximum(sum(table(lines, tops, part, rng) for _ in range(30)) / 30, 0.5)
    sv = lambda m: np.linalg.svd((m - exp) / np.sqrt(exp), compute_uv=False) ** 2
    real = sv(table(lines, tops, part))
    noise = sum(sv(table(lines, tops, part, rng)) for _ in range(10)) / 10
    ex = np.clip(real - noise, 0, None)
    tot = ex.sum()
    return (f"{'PE'[part // 2]}({len(tops[0])}) x core: excess {tot:6.1f}, s1..s4 " + " ".join(f"{x / tot:.2f}" for x in ex[:4])
            + f", beyond s2 {ex[2:].sum():5.1f}")


def across(by_folio: dict, rng: random.Random) -> str:
    lines = [[w[1] if is_core(w[1]) else "#" + str(i) for i, w in enumerate(l)] for ls in by_folio.values() for l in ls]
    top = [c for c, _ in Counter(x for ln in lines for x in ln if x[0] != "#").most_common(N)]
    exp = sum(rk.matrix(fh.sr.slot_shuffle(lines, rng), top) for _ in range(30)) / 30
    real = rk.spectrum(lines, top, exp)
    noise = sum(rk.spectrum(fh.sr.slot_shuffle(lines, rng), top, exp) for _ in range(10)) / 10
    ex = np.clip(real - noise, 0, None)
    return f"core > next core: s1 {ex[0] / ex.sum():.2f}, beyond s1 {ex[1:].sum():5.1f}"


def main() -> None:
    rng = random.Random(1)
    print("== P x core and E x core within the word (P / E types with >= 50 core words, top 10, x 17 commonest cores, in-line shuffle of the part)",
          flush=True)
    print("== core > next core as in free_homo/rank.py", flush=True)
    texts = [("B zl", b_words("zl")), ("B it", b_words("it")), ("CHECK rot 0", plant(None, 1))]
    for seed in (1, 2):
        texts += [(f"KEY_P s{seed}", plant(0, seed)), (f"KEY_E s{seed}", plant(2, seed))]
    for name, bf in texts:
        print(f"  {name:12} {within(name, bf, 0, rng)} | {within(name, bf, 2, rng)} | {across(bf, rng)}", flush=True)


if __name__ == "__main__":
    main()
