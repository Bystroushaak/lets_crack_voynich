"""
Where the M150 wall of stage 0 comes from (plant.py: z +57 against B's +1.6).

Three plants of the same word layer (plant.Words: homophone by position and seam) over 40 000 letters of Latin:
1. the R2 -> R1 + R4 rotor on Latin in order (stage 0);
2. the same rotor on the same letters shuffled (Latin bigrams gone);
3. no rotor: pairs drawn independently with B's own pair frequencies (with and without the seam choice).
If 2 stays near 1, the wall is the rotor's turn showing through, not Latin. If 3 sits at B's level, the word layer is innocent.
Also checks that ring 1 under the spoke does not depend on the turn (ring 1 stands: its sign is a fixed substitution).

Run from the repository root: timeout -s KILL 90 python3 data/results/2026-12-27_lab_r2r4_rotor/ablation.py
"""

from __future__ import annotations

import random
from collections import Counter

import plant
import machine
import harness


def m150(name: str, corpus: dict, mod) -> None:
    lines = [(f, ws) for f, ws, _, _ in plant.as_lines(corpus) if len(ws) >= 2]
    mod.run_peeling_test(name, lines, "fine_section", True, n_null=30, seed=1505)


def iid_corpus(b: dict, words: plant.Words, seam: bool, rng: random.Random) -> dict:
    freq = Counter({p: sum(c.values()) for p, c in words.by_pair.items()})
    pairs, weights = zip(*freq.items())
    out = {}
    for f, paras in b.items():
        out[f] = []
        for para in paras:
            got = []
            for li, line in enumerate(para):
                n, prev, lw = len(line.words), None, []
                for wi in range(n):
                    p = rng.choices(pairs, weights)[0]
                    lw.append(words.choose(p, plant.position(li, len(para), wi, n), prev if seam else None, rng))
                    prev = p.split("|")[1]
                got.append(lw)
            out[f].append(got)
    return out


def main() -> None:
    drawn = machine.two_discs.Discs.drawn()
    moving = sum(len({machine.sign_on(drawn.standing(t), 1, p) for t in range(machine.TURNS)}) > 1 for p in range(68))
    print(f"places of the row where the ring-1 sign depends on the turn: {moving} of 68", flush=True)
    b = harness.load_b("zl")
    words = plant.Words(b)
    mod = plant.load("m150_mod", "../2026-12-27_lab_m150_fine_seam_residual_and_2tap/machine.py")
    plain = [int(x) for x in machine.folded17.plain("latin", 40000)]
    shuffled = plain[:]
    random.Random(3).shuffle(shuffled)
    for name, letters in (("ROTOR latin in order", plain), ("ROTOR latin shuffled", shuffled)):
        corpus, _ = plant.Plant(drawn, b, words, seed=1).write(b, letters)
        m150(name, corpus, mod)
    m150("NO ROTOR iid pairs + seam", iid_corpus(b, words, True, random.Random(5)), mod)
    m150("NO ROTOR iid pairs", iid_corpus(b, words, False, random.Random(5)), mod)


if __name__ == "__main__":
    main()
