"""
Geometry of cell 3 without the word layer: with the dial only on the four beaks `v` of the row (places 4, 21, 38,
55), what share of (letter, beak) can the hand write within at most three beak moves, when the word is the signs
under the letter's spoke on the given rings (unique in the quarter)? Strict: every ring written. Gap: a gap or an
unwritten sign on one ring writes nothing from it (not on all). Drawn wheel against 12 dealt wheels (matched).

Run from the repository root: timeout -s KILL 90 python3 data/results/2026-12-31_lab_quarter_ending/geometry.py
"""

from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB.parent / "2026-12-27_lab_r2r4_rotor"))
sys.path.insert(0, str(LAB))
import machine as rotor  # noqa: E402


def share(discs, rings: tuple[int, ...], gap: bool) -> float:
    ok = 0
    for beak in range(4):
        standing = discs.standing(beak * 17 + 4)
        per_quarter = []
        for q in range(4):
            found = {}
            for letter in range(17):
                signs = [rotor.sign_on(standing, r, q * 17 + letter) for r in rings]
                blank = [rotor.unwritten(s) for s in signs]
                if not any(blank) or (gap and not all(blank)):
                    found[letter] = tuple("-" if b else s for s, b in zip(signs, blank))
            count = Counter(found.values())
            per_quarter.append({l for l, v in found.items() if count[v] == 1})
        ok += sum(any(l in per_quarter[(beak + m) % 4] for m in range(4)) for l in range(17))
    return ok / 68


def main() -> None:
    for gap in (False, True):
        print(f"-- {'gap writes nothing from that ring' if gap else 'strict: every ring written'}", flush=True)
        for rings in ((1,), (3,), (4,), (1, 3), (1, 4), (3, 4)):
            drawn = share(rotor.two_discs.Discs.drawn(), rings, gap)
            dealt = [share(rotor.two_discs.Discs.dealt(s), rings, gap) for s in range(12)]
            print(f"  rings {rings}: drawn {drawn:.3f} | dealt mean {sum(dealt) / len(dealt):.3f} max {max(dealt):.3f}", flush=True)


if __name__ == "__main__":
    main()
