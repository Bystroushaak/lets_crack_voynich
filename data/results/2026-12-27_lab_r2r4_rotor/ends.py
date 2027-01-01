"""
Two diagnostics of the autokey cell (autokey.py).
1. Distribution of the last unit of words: B (ZL, IT) against the plants of stage 0 and of the autokey, with entropy.
2. M150 level 2 keyed on the exact last unit instead of its 18 fine-ending classes, for B and for the autokey "first"
   plant on shuffled Latin: does the setting carried by the ending leave anything else between neighbours?

Run from the repository root: timeout -s KILL 90 python3 data/results/2026-12-27_lab_r2r4_rotor/ends.py
"""

from __future__ import annotations

import math
import random
from collections import Counter

import plant
import machine
import harness
import autokey


def dist(lines) -> str:
    c = Counter(plant.units(w)[-1] for _, ws, _, _ in lines for w in ws if plant.units(w))
    t = sum(c.values())
    h = -sum(v / t * math.log2(v / t) for v in c.values())
    return f"H={h:.2f} bits | " + " ".join(f"{e}:{v / t:.3f}" for e, v in c.most_common(9))


def main() -> None:
    drawn = machine.two_discs.Discs.drawn()
    b = harness.load_b("zl")
    words = plant.Words(b)
    rotor = plant.AllowedRotor(drawn, words.pairs)
    plain = [int(x) for x in machine.folded17.plain("latin", 40000)]
    shuffled = plain[:]
    random.Random(3).shuffle(shuffled)
    auto, _ = autokey.write_corpus(b, words, autokey.Autokey(drawn, rotor, "first"), plain, seed=1)
    auto_sh, _ = autokey.write_corpus(b, words, autokey.Autokey(drawn, rotor, "first"), shuffled, seed=1)
    stage0, _ = plant.Plant(drawn, b, words, seed=1).write(b, plain)
    print("-- last unit of words", flush=True)
    for name, corpus in (("B ZL", b), ("B IT", harness.load_b("it")), ("STAGE0 +1", stage0), ("AUTOKEY first", auto)):
        print(f"  {name:14} {dist(plant.as_lines(corpus))}", flush=True)
    print("-- M150 level 2 keyed on the exact last unit", flush=True)
    mod = plant.load("m150_mod", "../2026-12-27_lab_m150_fine_seam_residual_and_2tap/machine.py")
    mod.end_fine = lambda w: plant.units(w)[-1] if plant.units(w) else ""
    for name, corpus in (("B ZL", b), ("AUTOKEY first shuffled", auto_sh)):
        lines = [(f, ws) for f, ws, _, _ in plant.as_lines(corpus) if len(ws) >= 2]
        mod.run_peeling_test(name, lines, "fine_section", True, n_null=30, seed=1505)


if __name__ == "__main__":
    main()
