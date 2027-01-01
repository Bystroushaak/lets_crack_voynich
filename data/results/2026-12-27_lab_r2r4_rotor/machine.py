"""
R2 -> R4 rotor with silent turns (task 55 v2, RemoteFox 27 Dec 2026: "ok, tohle by mi davalo smysl").

Writer: the letter is a sign of the row (ring 2, any of its four copies); its spoke meets a sign of ring 4 at the
current turn of the inner disc (box.wheel.two_discs, the disc set on a sign of the row, never on degrees). That sign
is written as the core of the next word. After every word the disc turns one sign of the row on. Where the spoke of
the letter meets an unwritten sign (`v`, `x`, numbered signs) or a gap, or a sign that another letter's spoke meets
at the same turn, nothing is written and the disc turns one sign on (a silent turn). The writer also never writes a
sign that the reader would take earlier as another letter.
Reader: from the current turn, the first turn at which the seen sign belongs to one letter alone gives the letter.

The part of the letter that 11 written signs of ring 4 cannot carry against 17 letters is carried by the number of
silent turns, which the text does not show and the wheel does.

Null: the same machine on wheels dealt by box.wheel.two_discs.Discs.dealt (matched, rings 1, 3, 4).
Plaintext: box.plaintext.folded17 Latin, letters 0..16 put on the places of the row in the order of the row
(the order is the battery's to find, not this machine's).

Run from the repository root: timeout -s KILL 90 python3 data/results/2026-12-27_lab_r2r4_rotor/machine.py
"""

from __future__ import annotations

import sys
from pathlib import Path
from collections import Counter

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB))
import harness  # noqa: E402

harness.attach_voynich_box()

from box.wheel import two_discs  # noqa: E402
from box.plaintext import folded17  # noqa: E402

TURNS = two_discs.PLACES
LETTERS = two_discs.LETTERS
QUARTERS = two_discs.QUARTERS
INNER = 4


def unwritten(sign: str | None) -> bool:
    return sign is None or sign in ("v", "x") or sign.startswith("@")


def sign_on(standing: two_discs.Standing, ring: int, place: int) -> str | None:
    found = standing.outer[place] if ring == two_discs.OUTER_RING else standing.inner[ring][place]
    lying = next((l for l in found if l.on_spoke), None)
    return lying.signs[lying.under] if lying else None


class Rotor:
    def __init__(
        self, discs: two_discs.Discs, copies: tuple[int, ...] = tuple(range(QUARTERS)), rings: tuple[int, ...] = (INNER,)
    ) -> None:
        self.owner: list[dict[str, int]] = []
        self.targets: list[list[set[str]]] = []
        for turn in range(TURNS):
            standing = discs.standing(turn)
            per_letter = []
            for letter in range(LETTERS):
                met = set()
                for quarter in copies:
                    signs = [sign_on(standing, ring, quarter * LETTERS + letter) for ring in rings]
                    if not any(unwritten(s) for s in signs):
                        met.add("".join(signs))
                per_letter.append(met)
            count = Counter(s for met in per_letter for s in met)
            self.owner.append({s: l for l, met in enumerate(per_letter) for s in met if count[s] == 1})
            self.targets.append(per_letter)

    def read_one(self, sign: str, turn: int) -> tuple[int, int]:
        for wait in range(TURNS):
            at = (turn + wait) % TURNS
            if sign in self.owner[at]:
                return self.owner[at][sign], at
        raise ValueError(f"{sign!r} is no letter's from turn {turn}")

    def write_one(self, letter: int, turn: int) -> tuple[str, int] | None:
        for wait in range(TURNS):
            at = (turn + wait) % TURNS
            for sign in sorted(s for s, l in self.owner[at].items() if l == letter):
                if all(sign not in self.owner[(turn + w) % TURNS] for w in range(wait)):
                    return sign, at
        return None

    def write(self, letters: list[int], turn: int = 0) -> tuple[list[str], list[int]]:
        signs, waits = [], []
        for letter in letters:
            got = self.write_one(letter, turn)
            if got is None:
                raise ValueError(f"letter {letter} cannot be written from turn {turn}")
            sign, at = got
            signs.append(sign)
            waits.append((at - turn) % TURNS)
            turn = (at + 1) % TURNS
        return signs, waits

    def read(self, signs: list[str], turn: int = 0) -> list[int]:
        out = []
        for sign in signs:
            letter, at = self.read_one(sign, turn)
            out.append(letter)
            turn = (at + 1) % TURNS
        return out

    def writable(self) -> float:
        return sum(self.write_one(l, t) is not None for t in range(TURNS) for l in range(LETTERS)) / (TURNS * LETTERS)


def summary(name: str, rotor: Rotor, plain: list[int]) -> tuple[float, float]:
    share = rotor.writable()
    if share < 1.0:
        print(f"  {name:22} writable {share:.3f} (letter x turn), no round trip", flush=True)
        return share, float("nan")
    signs, waits = rotor.write(plain)
    assert rotor.read(signs) == plain
    mean = sum(waits) / len(waits)
    hist = Counter(min(w, 10) for w in waits)
    print(
        f"  {name:22} round trip OK on {len(plain)} letters | silent turns per letter {mean:.2f} | "
        f"0:{hist[0] / len(waits):.2f} 1:{hist[1] / len(waits):.2f} 2-4:{sum(hist[i] for i in (2, 3, 4)) / len(waits):.2f} "
        f">=5:{sum(v for k, v in hist.items() if k >= 5) / len(waits):.2f} | signs used {len(set(signs))}",
        flush=True,
    )
    return share, mean


def main() -> None:
    plain = [int(x) for x in folded17.plain("latin", 3000)]
    copies = tuple(range(QUARTERS))
    for rings in ((4,), (3, 4), (1, 4), (1, 3)):
        print(f"== output: signs on the spoke from rings {rings}, any copy", flush=True)
        real_share, real = summary("DRAWN f57v", Rotor(two_discs.Discs.drawn(), copies, rings), plain)
        shares, means = [], []
        for seed in range(12):
            rotor = Rotor(two_discs.Discs.dealt(seed), copies, rings)
            share = rotor.writable()
            shares.append(share)
            if share == 1.0:
                means.append(summary(f"DEALT s{seed}", rotor, plain)[1])
        print(
            f"  dealt writable mean {sum(shares) / len(shares):.3f} (drawn {real_share:.3f}, dealt higher in "
            f"{sum(s > real_share for s in shares)}/{len(shares)}); dealt with full round trip {len(means)}/{len(shares)}",
            flush=True,
        )
        if real == real and means:
            print(f"  silent turns drawn {real:.2f} vs dealt mean {sum(means) / len(means):.2f}", flush=True)


if __name__ == "__main__":
    main()
