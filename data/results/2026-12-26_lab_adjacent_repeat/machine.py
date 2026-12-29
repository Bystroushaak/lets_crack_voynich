"""
Adjacent repeats: does the same word stand next to itself as often as a fixed key would let it?

Anchor: f85r1.30 `chdy chdy`, f66r.54 `qokeody qokeody`, f66r.67 `shedy shedy`, f66r.68 `daiin daiin`
(clean readings). Under any fixed key that writes one unit of the plain text per word, the same word
twice needs the same unit twice. Homophones scale the repeats at every distance by the same factor, so
the shape of "same word k words later" over k is the shape of the plain text's own unit repeats; a
plain text that rarely repeats a unit next to itself (Latin letters: vowels and consonants alternate)
leaves a dip at k = 1 in the cipher, whatever the projection of the word onto the unit.

Measure: within each line, P(w_i == w_{i+k}) for k = 1..8, divided by the same under a shuffle of the
words inside the line (line lengths and line vocabularies kept). Writers (all with round trip):
  HOMO   fixed key, 12 Zipf homophones per unit;
  TURN   the key turns one place per word along the line (progressive wheel);
  FOUR   four_copies writer (hidden quarter pointed to by the ending, 12 stem variants per cell);
  PIECES pieces writer (front ring 24, middle ring 34, ring turn j per word).
Plain units are laid on the line lengths of B ZL prose.
"""

from __future__ import annotations

import re
import sys
import random
import importlib.util
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

import probes
import harness


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, RESULTS / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fc = load("four_copies", "2026-12-26_lab_four_copies/machine.py")
pc = load("pieces", "2026-12-26_lab_pieces/machine.py")
m109 = load("m109", "2026-12-26_lab_m109_digram_multilang/machine.py")

K = 8
VARIANTS = 12


def profile(lines: list[list], rng: random.Random, shuffles: int = 20) -> list[float]:
    def rep(ls):
        hit, tot = [0] * (K + 1), [0] * (K + 1)
        for ln in ls:
            for k in range(1, min(K, len(ln) - 1) + 1):
                for i in range(len(ln) - k):
                    tot[k] += 1
                    hit[k] += ln[i] == ln[i + k]
        return [h / max(1, t) for h, t in zip(hit, tot)]

    real, null = rep(lines), [0.0] * (K + 1)
    for _ in range(shuffles):
        sh = []
        for ln in lines:
            ln = list(ln)
            rng.shuffle(ln)
            sh.append(ln)
        null = [a + b / shuffles for a, b in zip(null, rep(sh))]
    return [real[k] / null[k] if null[k] else float("nan") for k in range(1, K + 1)]


class Homo:
    def __init__(self, rng: random.Random, turn: bool) -> None:
        self.rng, self.turn = rng, turn
        self.w = [1 / (i + 1) for i in range(VARIANTS)]

    def write(self, lines: list[list[int]], n_units: int) -> list[list[str]]:
        out = []
        for ln in lines:
            words = []
            for i, u in enumerate(ln):
                c = (u + i) % n_units if self.turn else u
                words.append(f"u{c}v{self.rng.choices(range(VARIANTS), self.w)[0]}")
            out.append(words)
        return out

    def read(self, written: list[list[str]], n_units: int) -> list[list[int]]:
        out = []
        for ln in written:
            out.append([(int(w[1:].split("v")[0]) - (i if self.turn else 0)) % n_units for i, w in enumerate(ln)])
        return out


class Stepping:
    """
    After each word the key turns by a step with probability p (uniform 1..n-1), 0 otherwise.
    The step is written in the word's ending, so the reader follows the key without a hidden state.
    The key starts at 0 on every line. The cell (unit + key) is the part compared with B's middle.
    """

    def __init__(self, rng: random.Random, p: float) -> None:
        self.rng, self.p = rng, p
        self.w = [1 / (i + 1) for i in range(VARIANTS)]

    def write(self, lines: list[list[int]], n: int) -> list[list[str]]:
        out = []
        for ln in lines:
            key, words = 0, []
            for u in ln:
                step = self.rng.randrange(1, n) if self.rng.random() < self.p else 0
                v = self.rng.choices(range(VARIANTS), self.w)[0]
                words.append(f"c{(u + key) % n}v{v}_{step}")
                key = (key + step) % n
            out.append(words)
        return out

    def read(self, written: list[list[str]], n: int) -> list[list[int]]:
        out = []
        for ln in written:
            key, units = 0, []
            for w in ln:
                cell, step = w[1:].split("_")
                units.append((int(cell.split("v")[0]) - key) % n)
                key = (key + int(step)) % n
            out.append(units)
        return out


def b_lines(reading: str) -> list[list[str]]:
    return [list(l.words) for ps in harness.load_b(reading).values() for p in ps for l in p]


def lay(stream: list, shape: list[list[str]]) -> list[list]:
    out, at = [], 0
    for ln in shape:
        if at + len(ln) > len(stream):
            break
        out.append(stream[at : at + len(ln)])
        at += len(ln)
    return out


def latin_words() -> list[int]:
    words = []
    for name in ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt"):
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        words += re.findall(r"[a-z]+", txt)
    idx = {}
    return [idx.setdefault(w, len(idx)) for w in words]


def units() -> dict[str, tuple[list[int], int]]:
    out = {}
    for lang in ("LAT", "ITA", "GER"):
        s = m109.load_lang_stream(lang, 60000)
        out[f"{lang} letters"] = (s, 17)
    s = m109.load_lang_stream("LAT", 120000)
    out["LAT letter pairs"] = ([a * 17 + b for a, b in zip(s[0::2], s[1::2])], 289)
    w = latin_words()
    out["LAT words"] = (w, max(w) + 1)
    return out


def fmt(name: str, prof: list[float]) -> str:
    base = sum(prof[1:4]) / 3
    return f"  {name:28} " + " ".join(f"{x:5.2f}" for x in prof) + f" | k1/k2-4 {prof[0] / base:5.2f}"


def main() -> None:
    rng = random.Random(1)
    shape = b_lines("zl")
    print("== same word k words later, inside a line, / in-line shuffle (k = 1..8) | dip at k = 1", flush=True)
    for reading in ("zl", "it"):
        print(fmt(f"B {reading}", profile(b_lines(reading), rng)), flush=True)
    print("-- plain units themselves", flush=True)
    plain = {}
    for name, (stream, n) in units().items():
        plain[name] = (lay(stream, shape), n)
        print(fmt(name, profile(plain[name][0], rng)), flush=True)
    for label, turn in (("HOMO", False), ("TURN", True)):
        print(f"-- {label} writer", flush=True)
        for name, (lines, n) in plain.items():
            wr = Homo(random.Random(3), turn)
            written = wr.write(lines, n)
            assert wr.read(written, n) == lines
            print(fmt(f"{label} {name}", profile(written, rng)), flush=True)
    print("-- wheel writers from four_copies and pieces (Latin letters, round trip asserted inside)", flush=True)
    four, _ = fc.plant_folios(VARIANTS)
    print(fmt("FOUR LAT letters", profile([l for ls in four.values() for l in ls], rng)), flush=True)
    pieces, _ = pc.plant_folios()
    print(fmt("PIECES LAT letters", profile([l for ls in pieces.values() for l in ls], rng)), flush=True)
    print("-- B parts (prefix P follows the previous ending; M is the candidate carrier)", flush=True)
    for reading in ("zl", "it"):
        lines = b_lines(reading)
        for name, i in (("body M+E", None), ("middle M", 1)):
            part = [[probes.pme_split(w)[1] if i else "|".join(probes.pme_split(w)[1:]) for w in ln] for ln in lines]
            print(fmt(f"B {reading} {name}", profile(part, rng)), flush=True)
    print("-- STEPPING writer: key turns after a word with probability p, step written in the ending;"
          " cell part only", flush=True)
    for name in ("LAT letters", "ITA letters", "GER letters"):
        lines, n = plain[name]
        for p in (0.0, 0.25, 0.5, 0.75, 1.0):
            wr = Stepping(random.Random(4), p)
            written = wr.write(lines, n)
            assert wr.read(written, n) == lines
            cells = [[w.split("_")[0] for w in ln] for ln in written]
            print(fmt(f"STEP p={p:.2f} {name}", profile(cells, rng)), flush=True)


if __name__ == "__main__":
    main()
