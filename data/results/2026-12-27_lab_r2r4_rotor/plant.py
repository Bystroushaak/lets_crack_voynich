"""
Stage 0 of task 55 v2: the R2 -> R1 + R4 rotor (machine.py) written as words of Currier B, against the walls B holds.

Word layer (T, literal): the pair on the spoke is (sign of ring 1, sign of ring 4). A word of B carries the pair as
(anchor of its core, its last unit): the anchor is the first gallows (in a bench the gallows inside it, `p` = `f`),
else the first `ch` / `sh`, else the first unit; units are single glyphs except `ch`, `sh` and benches, as the wheel gives them (`daiin` ends in `n`). A pair
that no word of B carries is not written (a silent turn, as an unwritten sign). Which word of the pair is written is
the scribe's free choice of homophone: by B's own frequency at that position (first, inside, last of a line, last of
a paragraph) and by the seam (last unit of the word before -> what stands before the anchor). So the prefix and the
run of `e` are chosen, the gallows and the ending are the cipher.

Reader: word -> pair -> machine.Rotor.read. Round trip on every paragraph (the disc carries on across lines and
paragraphs; axis L = "continue").

Walls, plant against B (ZL, and IT for B):
- edges: gallows or bench in the last word of a line against inside words (I686), a run of `e` + `y`/`dy` at the
  line end (I685), `q` on the last word of a paragraph (I687), the second line of a paragraph starting with `q` (E13);
- pairs: M150 level 2 (fine ending + section + bench + near repeats dropped, 60 permutations);
- the same word next to itself in a line against in-line shuffles (dip, adjacent_repeat.profile).

Run from the repository root: timeout -s KILL 90 python3 data/results/2026-12-27_lab_r2r4_rotor/plant.py
"""

from __future__ import annotations

import re
import sys
import random
import importlib.util
from pathlib import Path
from collections import Counter, defaultdict

HERE = Path(__file__).resolve().parent
LAB = HERE.parent / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(LAB))
import harness  # noqa: E402
import machine  # noqa: E402

UNIT = re.compile(r"c[ktpf]h|ch|sh|.")
GALLOWS = set("ktpf")


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, LAB / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def units(word: str) -> list[str]:
    return UNIT.findall(word.replace("p", "f"))


def pair_of(word: str) -> tuple[str, str, str] | None:
    """(anchor, last unit, what stands before the anchor), or None for a word without units."""
    us = units(word)
    if not us:
        return None
    at = next((i for i, u in enumerate(us) if u in GALLOWS or (len(u) == 3 and u[1] in GALLOWS)), None)
    if at is None:
        at = next((i for i, u in enumerate(us) if u in ("ch", "sh")), 0)
    anchor = us[at][1] if len(us[at]) == 3 and us[at][1] in GALLOWS else us[at]
    return anchor, us[-1], "".join(us[:at])


def key(anchor: str, last: str) -> str:
    return f"{anchor}|{last}"


def position(li: int, n_lines: int, wi: int, n_words: int) -> str:
    if wi == n_words - 1:
        return "para_last" if li == n_lines - 1 else "last"
    return "first" if wi == 0 else "inside"


class Words:
    """B's words by pair, position and seam (module: word layer)."""

    def __init__(self, b: dict) -> None:
        self.by_pair: dict[str, Counter] = defaultdict(Counter)
        self.by_pos: dict[str, Counter] = defaultdict(Counter)
        seam = Counter()
        for paras in b.values():
            for para in paras:
                for li, line in enumerate(para):
                    prev = None
                    for wi, w in enumerate(line.words):
                        p = pair_of(w)
                        if p is None:
                            prev = None
                            continue
                        self.by_pair[key(p[0], p[1])][w] += 1
                        self.by_pos[position(li, len(para), wi, len(line.words))][w] += 1
                        if prev is not None:
                            seam[(prev, p[2])] += 1
                        prev = p[1]
        total = sum(seam.values())
        ends, fronts = Counter(), Counter()
        for (e, f), c in seam.items():
            ends[e] += c
            fronts[f] += c
        self.seam = {(e, f): c * total / (ends[e] * fronts[f]) for (e, f), c in seam.items()}
        self.pairs = frozenset(self.by_pair)

    def choose(self, pair: str, pos: str, prev_last: str | None, rng: random.Random) -> str:
        cands = list(self.by_pair[pair])
        weights = []
        for w in cands:
            base = self.by_pos[pos][w] + 0.1 * self.by_pair[pair][w]
            front = pair_of(w)[2]
            weights.append(base * (self.seam.get((prev_last, front), 0.05) if prev_last is not None else 1.0))
        return rng.choices(cands, weights)[0]


class Plant:
    def __init__(self, discs, b: dict, words: Words, seed: int) -> None:
        self.words = words
        self.rotor = AllowedRotor(discs, words.pairs)
        self.rng = random.Random(seed)

    def write(self, b: dict, plain: list[int]) -> tuple[dict, int]:
        at, out, turn = 0, {}, 0
        for f, paras in b.items():
            new_paras = []
            for para in paras:
                lens = [len(line.words) for line in para]
                letters = plain[at : at + sum(lens)]
                at += len(letters)
                signs, _ = self.rotor.write(letters, turn)
                got, k = [], 0
                for li, n in enumerate(lens):
                    line_words, prev = [], None
                    for wi in range(n):
                        anchor, last = signs[k].split("|")
                        k += 1
                        w = self.words.choose(key(anchor, last), position(li, len(para), wi, n), prev, self.rng)
                        line_words.append(w)
                        prev = last
                    got.append(line_words)
                flat = [w for line in got for w in line]
                read_signs = [key(*pair_of(w)[:2]) for w in flat]
                assert self.rotor.read(read_signs, turn) == letters
                turn = self.rotor.turn_after(signs, turn)
                new_paras.append(got)
            out[f] = new_paras
        return out, at


class AllowedRotor(machine.Rotor):
    """machine.Rotor with output (R1 sign | R4 sign), only pairs some word of B carries."""

    def __init__(self, discs, allowed: frozenset[str]) -> None:
        self.owner, self.targets = [], []
        for turn in range(machine.TURNS):
            standing = discs.standing(turn)
            per_letter = []
            for letter in range(machine.LETTERS):
                met = set()
                for quarter in range(machine.QUARTERS):
                    place = quarter * machine.LETTERS + letter
                    s1, s4 = machine.sign_on(standing, 1, place), machine.sign_on(standing, 4, place)
                    if not machine.unwritten(s1) and not machine.unwritten(s4) and key(s1, s4) in allowed:
                        met.add(key(s1, s4))
                per_letter.append(met)
            count = Counter(s for met in per_letter for s in met)
            self.owner.append({s: l for l, met in enumerate(per_letter) for s in met if count[s] == 1})
            self.targets.append(per_letter)

    def turn_after(self, signs: list[str], turn: int) -> int:
        for sign in signs:
            _, at = self.read_one(sign, turn)
            turn = (at + 1) % machine.TURNS
        return turn


def as_lines(corpus: dict) -> list[tuple[str, list[str], int, int]]:
    """(folio, words, line index in paragraph, lines in paragraph) for every line."""
    out = []
    for f, paras in corpus.items():
        for para in paras:
            for li, line in enumerate(para):
                words = list(line.words) if hasattr(line, "words") else list(line)
                out.append((f, words, li, len(para)))
    return out


def has_core(w: str) -> bool:
    return any(g in w for g in ("k", "t", "p", "f", "ch", "sh"))


def edges(lines) -> str:
    def rate(pairs):
        return sum(pairs) / max(1, len(pairs))

    last_core = [has_core(ws[-1]) for _, ws, _, _ in lines if len(ws) >= 3]
    in_core = [has_core(w) for _, ws, _, _ in lines if len(ws) >= 3 for w in ws[1:-1]]
    erun = re.compile(r"e+d?y$")
    last_e = [bool(erun.search(ws[-1])) for _, ws, _, _ in lines if len(ws) >= 3]
    in_e = [bool(erun.search(w)) for _, ws, _, _ in lines if len(ws) >= 3 for w in ws[1:-1]]
    para_q = [ws[-1].startswith("q") for _, ws, li, n in lines if li == n - 1 and ws]
    in_q = [w.startswith("q") for _, ws, _, _ in lines for w in ws[1:-1]]
    second_q = [ws[0].startswith("q") for _, ws, li, _ in lines if li == 1 and ws]
    other_q = [ws[0].startswith("q") for _, ws, li, _ in lines if li >= 2 and ws]
    return (
        f"core last/in {rate(last_core):.3f}/{rate(in_core):.3f} | e-run+y last/in {rate(last_e):.3f}/{rate(in_e):.3f} | "
        f"q para-last/in {rate(para_q):.3f}/{rate(in_q):.3f} | q at start of line 2 / lines 3+ {rate(second_q):.3f}/{rate(other_q):.3f}"
    )


def dip(lines, rng) -> float:
    ar = load("adjacent_repeat", "../2026-12-26_lab_adjacent_repeat/machine.py")
    prof = ar.profile([ws for _, ws, _, _ in lines], rng, shuffles=6)
    return prof[0] / (sum(prof[1:4]) / 3)


def main() -> None:
    rng = random.Random(7)
    b_zl, b_it = harness.load_b("zl"), harness.load_b("it")
    words = Words(b_zl)
    cover = sum(c for p in words.by_pair.values() for c in p.values())
    print(f"word layer: {len(words.pairs)} pairs carried by B words ({cover} tokens with a pair)", flush=True)
    plain = [int(x) for x in machine.folded17.plain("latin", 40000)]
    plant = Plant(machine.two_discs.Discs.drawn(), b_zl, words, seed=1)
    p_corpus, used = plant.write(b_zl, plain)
    print(f"PLANT drawn f57v: round trip OK on {used} letters", flush=True)

    m150 = load("m150_mod", "../2026-12-27_lab_m150_fine_seam_residual_and_2tap/machine.py")
    sets = [("B ZL", as_lines(b_zl)), ("B IT", as_lines(b_it)), ("PLANT R1+R4", as_lines(p_corpus))]
    for name, lines in sets:
        print(f"  {name:12} edges: {edges(lines)} | dip {dip(lines, rng):.2f}", flush=True)
    print("-- M150 level 2 (fine ending + section + bench + near repeats dropped)", flush=True)
    for name, lines in sets:
        m150.run_peeling_test(name, [(f, ws) for f, ws, _, _ in lines if len(ws) >= 2], "fine_section", True, n_null=60, seed=1505)


if __name__ == "__main__":
    main()
