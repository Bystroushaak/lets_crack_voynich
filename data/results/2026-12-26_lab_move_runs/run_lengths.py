"""
Run lengths of the same unit inside a line: B's middle M against the move cipher with an Italian
doubling consonant (l, t) as the step-0 letter, the closest letters of stay_scan.
"""

import random
from collections import Counter

import machine as mc
import probes

ar = mc.ar


def runs(lines):
    c = Counter()
    for ln in lines:
        i = 0
        while i < len(ln):
            j = i
            while j + 1 < len(ln) and ln[j + 1] == ln[i]:
                j += 1
            c[j - i + 1] += 1
            i = j + 1
    return c


def show(name, lines):
    c = runs(lines)
    words = sum(n * k for k, n in c.items())
    print(f"  {name:24} words {words}  runs of 2: {c[2]}  3: {c[3]}  4+: {sum(n for k, n in c.items() if k >= 4)}"
          f"  | 3/2 {c[3] / max(1, c[2]):.3f}  4+/3 {sum(n for k, n in c.items() if k >= 4) / max(1, c[3]):.3f}",
          flush=True)


def main() -> None:
    for reading in ("zl", "it"):
        show(f"B {reading} middle M", [[probes.pme_split(w)[1] for w in ln] for ln in ar.b_lines(reading)])
    shape = ar.b_lines("zl")
    stream, _ = ar.units()["ITA letters"]
    plain = ar.lay(stream, shape)
    for stay, name in ((8, "l"), (15, "t")):
        wr = mc.Move(random.Random(3), stay)
        written = wr.write(plain)
        assert wr.read(written) == plain
        show(f"MOVE ITA stay {name}", [[w.split("v")[0] for w in ln] for ln in written])
        show(f"MOVE ITA stay {name} +homoph", written)


if __name__ == "__main__":
    main()
