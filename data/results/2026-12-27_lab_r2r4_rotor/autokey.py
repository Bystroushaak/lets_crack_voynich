"""
Stage 0, cell 2: the R2 -> R1 + R4 rotor set by the last sign written (autokey on the ciphertext).

Condition 2 (ablation.py): whatever crosses the space may show only in the word's ending. So the disc is not stepped
by a hidden count: after a word the hand turns the inner disc forward to the nearest copy of the sign the word ended
with ("kolem otočíš na znak"). The reader sees that ending, so the setting is visible to him and to M150 alike.
Aim "nearest" lets the quarter of the copy ride along hidden (ring 1 stands and shows it); aim "first" sets the beak on
the copy in the first quarter, so the setting is a function of the ending alone.
An ending that is not a sign of the row (`n` of `aiin`, `a`, `sh`, `i`) cannot be set on: the disc goes one sign on,
as in stage 0. Letter -> pair and silent turns are machine.Rotor's (plant.AllowedRotor), the word layer is plant.Words.

Walls: M150 level 2 and the edges, against B and against the stage-0 cell; round trip on every paragraph.

Run from the repository root: timeout -s KILL 90 python3 data/results/2026-12-27_lab_r2r4_rotor/autokey.py
"""

from __future__ import annotations

import random

import plant
import machine
import harness


class Autokey:
    """aim "nearest": the nearest copy of the sign ahead of the disc; "first": always its copy in the first quarter."""

    def __init__(self, discs, rotor: plant.AllowedRotor, aim: str = "nearest") -> None:
        self.row = discs.row
        self.rotor = rotor
        self.aim = aim

    def setting_after(self, sign: str, at: int) -> int:
        last = sign.split("|")[1]
        if self.aim == "first":
            return self.row.index(last) if last in self.row[: machine.LETTERS] else (at + 1) % machine.TURNS
        for step in range(1, machine.TURNS + 1):
            if self.row[(at + step) % machine.TURNS] == last:
                return (at + step) % machine.TURNS
        return (at + 1) % machine.TURNS

    def write(self, letters: list[int], turn: int) -> tuple[list[str], int]:
        signs = []
        for letter in letters:
            got = self.rotor.write_one(letter, turn)
            if got is None:
                raise ValueError(f"letter {letter} cannot be written from turn {turn}")
            sign, at = got
            signs.append(sign)
            turn = self.setting_after(sign, at)
        return signs, turn

    def read(self, signs: list[str], turn: int) -> tuple[list[int], int]:
        out = []
        for sign in signs:
            letter, at = self.rotor.read_one(sign, turn)
            out.append(letter)
            turn = self.setting_after(sign, at)
        return out, turn


def write_corpus(b: dict, words: plant.Words, machine_: Autokey, plain: list[int], seed: int) -> tuple[dict, int]:
    rng = random.Random(seed)
    at, out, turn = 0, {}, 0
    for f, paras in b.items():
        out[f] = []
        for para in paras:
            lens = [len(line.words) for line in para]
            letters = plain[at : at + sum(lens)]
            at += len(letters)
            start = turn
            signs, turn = machine_.write(letters, turn)
            got, k = [], 0
            for li, n in enumerate(lens):
                line_words, prev = [], None
                for wi in range(n):
                    anchor, last = signs[k].split("|")
                    k += 1
                    line_words.append(words.choose(plant.key(anchor, last), plant.position(li, len(para), wi, n), prev, rng))
                    prev = last
                got.append(line_words)
            read_signs = [plant.key(*plant.pair_of(w)[:2]) for line in got for w in line]
            assert machine_.read(read_signs, start) == (letters, turn)
            out[f].append(got)
    return out, at


def main() -> None:
    drawn = machine.two_discs.Discs.drawn()
    b_zl = harness.load_b("zl")
    words = plant.Words(b_zl)
    rotor = plant.AllowedRotor(drawn, words.pairs)
    plain = [int(x) for x in machine.folded17.plain("latin", 40000)]
    shuffled = plain[:]
    random.Random(3).shuffle(shuffled)
    mod = plant.load("m150_mod", "../2026-12-27_lab_m150_fine_seam_residual_and_2tap/machine.py")
    rng = random.Random(7)
    sets = [("B ZL", plant.as_lines(b_zl))]
    runs = [(f"AUTOKEY {aim} {lname}", aim, letters) for aim in ("nearest", "first") for lname, letters in (("latin", plain), ("shuffled", shuffled))]
    for name, aim, letters in runs:
        corpus, used = write_corpus(b_zl, words, Autokey(drawn, rotor, aim), letters, seed=1)
        print(f"{name}: round trip OK on {used} letters", flush=True)
        sets.append((name, plant.as_lines(corpus)))
    stage0, _ = plant.Plant(drawn, b_zl, words, seed=1).write(b_zl, plain)
    sets.append(("STAGE0 +1 latin", plant.as_lines(stage0)))
    for name, lines in sets:
        print(f"  {name:26} edges: {plant.edges(lines)} | dip {plant.dip(lines, rng):.2f}", flush=True)
    print("-- M150 level 2 (fine ending + section + bench + near repeats dropped)", flush=True)
    for name, lines in sets:
        mod.run_peeling_test(name, [(f, ws) for f, ws, _, _ in lines if len(ws) >= 2], "fine_section", True, n_null=30, seed=1505)


if __name__ == "__main__":
    main()
