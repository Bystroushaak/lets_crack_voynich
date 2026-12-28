"""
The same three numbers on gallows/bench cores only: M must contain k, t, p, f, ch or sh; any other word
gets a token of its own, so the `a` family and empty middles (short-word pairs, M95/M97) drop out.
"""

import random
import itertools

import machine as mc
import probes
import run_lengths as rl

ar = mc.ar
fresh = itertools.count()


def core(w):
    m = probes.pme_split(w)[1]
    return m if any(g in m for g in ("k", "t", "p", "f", "ch", "sh")) else f"#{next(fresh)}"


def main() -> None:
    rng = random.Random(9)
    for reading in ("zl", "it"):
        lines = [[core(w) for w in ln] for ln in ar.b_lines(reading)]
        prof = ar.profile(lines, rng)
        rn, ge, nn, r4, r4n = mc.norm(lines, rng, 200)
        print(f"  B {reading} gallows core: k1/k2-4 {prof[0] / (sum(prof[1:4]) / 3):.2f}  curve "
              + " ".join(f"{x:.2f}" for x in prof) + f"  R/shuffle {rn:.2f} ({ge}/{nn})  runs 4+ {r4} vs {r4n:.1f}",
              flush=True)
        rl.show(f"B {reading} gallows core", lines)


if __name__ == "__main__":
    main()
