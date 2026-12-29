"""
Null that keeps every pair slot: cores are permuted only among the core positions of the same line, so
the number of adjacent core pairs and the places of non-core words stay exactly as in the text.
"""

import random

import machine as ms
import mi_fair as mf

ar = ms.ar


def slot_shuffle(lines, rng):
    out = []
    for ln in lines:
        idx = [i for i, x in enumerate(ln) if not x.startswith("#")]
        vals = [ln[i] for i in idx]
        rng.shuffle(vals)
        new = list(ln)
        for i, v in zip(idx, vals):
            new[i] = v
        out.append(new)
    return out


def main() -> None:
    rng = random.Random(7)
    for reading in ("zl", "it"):
        lines = [[ms.core(w) for w in ln] for ln in ar.b_lines(reading)]
        real = mf.mi_of(mf.pairs(lines))
        nulls = sorted(mf.mi_of(mf.pairs(slot_shuffle(lines, rng))) for _ in range(40))
        print(f"  B {reading} cores: MI real {real:.4f} | slot shuffle {sum(nulls) / 40:.4f} [{nulls[2]:.4f}, {nulls[37]:.4f}]"
              f" | gain {real - sum(nulls) / 40:+.4f} b", flush=True)


if __name__ == "__main__":
    main()
