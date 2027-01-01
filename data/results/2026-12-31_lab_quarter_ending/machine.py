"""
Cell 3 of the R2 -> R1 + R4 rotor: the word ending says how many beaks the hand moved (opus_astrolab, 31 Dec 2026).

Conditions it starts from (data/results/2026-12-27_lab_r2r4_rotor): whatever crosses the space may show only in
the ending (M150 level 2), and B's endings are y / n / l / r in 90 % of words (H 2.35 bits), not the sign of a
turning ring.

Hand: the inner disc stands with its dial on the beak `v` of one quarter of the row (places 4, 21, 38, 55). The
letter is taken at its copy in the quarter of that beak; if the pair under its spoke there (ring-1 sign, ring-4
sign) is unwritten, or is the pair of another letter of that quarter, the hand moves on to the next beak, at most
three times. The disc is then set on the beak used, for the next word. Word: the anchor of the core is the ring-1
sign, the unit right after it the ring-4 sign (a gap or unwritten sign on ring 4: nothing, the ending follows the
anchor at once, `chy`, `oky`), the ending the number of beaks moved: `y` 0, `n` +1, `l` +2, `r` +3.
Reader: he knows the beak from the word before, the ending gives the quarter, the pair gives the letter in it.

Word layer as plant.Words: among B words that carry the triple (anchor, unit after it, ending), the scribe's
homophone by position in line and by the seam. Endings other than y n l r are not written by this cell.

Null: the same machine on dealt wheels (box.wheel.two_discs.Discs.dealt, matched).

Run from the repository root: timeout -s KILL 90 python3 data/results/2026-12-31_lab_quarter_ending/machine.py
"""

from __future__ import annotations

import itertools
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAB = HERE.parent / "2026-12-24_astrolab_lab"
ROTOR = LAB.parent / "2026-12-27_lab_r2r4_rotor"
sys.path.insert(0, str(ROTOR))
sys.path.insert(0, str(LAB))
import harness  # noqa: E402
import machine as rotor  # noqa: E402
import plant  # noqa: E402

ENDINGS = ["y", "n", "l", "r"]
BEAK = 4
QUARTERS = rotor.QUARTERS
LETTERS = rotor.LETTERS


def triple_of(word: str) -> tuple[str, str, int] | None:
    """(anchor, unit after the anchor, beaks moved) or None when the word cannot carry one."""
    us = plant.units(word)
    if len(us) < 2 or us[-1] not in ENDINGS:
        return None
    at = next((i for i, u in enumerate(us) if u in plant.GALLOWS or (len(u) == 3 and u[1] in plant.GALLOWS)), None)
    if at is None:
        at = next((i for i, u in enumerate(us) if u in ("ch", "sh")), 0)
    if at + 1 >= len(us):
        return None
    anchor = us[at][1] if len(us[at]) == 3 and us[at][1] in plant.GALLOWS else us[at]
    body = "-" if at + 1 == len(us) - 1 else us[at + 1]
    return anchor, body, ENDINGS.index(us[-1])


class Hand:
    def __init__(self, discs, carried: frozenset[tuple[str, str, int]]) -> None:
        self.table: dict[tuple[int, int], dict[int, tuple[str, str]]] = {}
        for beak in range(QUARTERS):
            standing = discs.standing(beak * LETTERS + BEAK)
            for move in range(QUARTERS):
                quarter = (beak + move) % QUARTERS
                found = {}
                for letter in range(LETTERS):
                    place = quarter * LETTERS + letter
                    a, b = rotor.sign_on(standing, 1, place), rotor.sign_on(standing, 4, place)
                    b = "-" if rotor.unwritten(b) else b
                    if not rotor.unwritten(a) and (a, b, move) in carried:
                        found[letter] = (a, b)
                count = Counter(found.values())
                self.table[(beak, move)] = {l: ab for l, ab in found.items() if count[ab] == 1}
        self.inverse = {k: {ab: l for l, ab in v.items()} for k, v in self.table.items()}

    def write_one(self, letter: int, beak: int) -> tuple[tuple[str, str, int], int] | None:
        for move in range(QUARTERS):
            if letter in self.table[(beak, move)]:
                a, b = self.table[(beak, move)][letter]
                return (a, b, move), (beak + move) % QUARTERS
        return None

    def read_one(self, triple: tuple[str, str, int], beak: int) -> tuple[int, int]:
        a, b, move = triple
        return self.inverse[(beak, move)][(a, b)], (beak + move) % QUARTERS

    def write(self, letters: list[int], beak: int) -> tuple[list[tuple[str, str, int]], int]:
        out = []
        for letter in letters:
            got = self.write_one(letter, beak)
            if got is None:
                raise ValueError(f"letter {letter} cannot be written at beak {beak}")
            triple, beak = got
            out.append(triple)
        return out, beak

    def read(self, triples: list[tuple[str, str, int]], beak: int) -> tuple[list[int], int]:
        out = []
        for t in triples:
            letter, beak = self.read_one(t, beak)
            out.append(letter)
        return out, beak

    def writable(self) -> float:
        return sum(self.write_one(l, b) is not None for b in range(QUARTERS) for l in range(LETTERS)) / (QUARTERS * LETTERS)


class Words:
    """B words by triple, position and seam (as plant.Words, keyed on the triple)."""

    def __init__(self, b: dict) -> None:
        self.by_triple: dict[tuple, Counter] = defaultdict(Counter)
        self.by_pos: dict[str, Counter] = defaultdict(Counter)
        self.seam = plant.Words(b).seam
        for paras in b.values():
            for para in paras:
                for li, line in enumerate(para):
                    for wi, w in enumerate(line.words):
                        t = triple_of(w)
                        if t is not None:
                            self.by_triple[t][w] += 1
                            self.by_pos[plant.position(li, len(para), wi, len(line.words))][w] += 1
        self.carried = frozenset(self.by_triple)

    def choose(self, triple, pos: str, prev_last: str | None, rng: random.Random) -> str:
        cands = list(self.by_triple[triple])
        weights = []
        for w in cands:
            base = self.by_pos[pos][w] + 0.1 * self.by_triple[triple][w]
            front = plant.pair_of(w)[2]
            weights.append(base * (self.seam.get((prev_last, front), 0.05) if prev_last is not None else 1.0))
        return rng.choices(cands, weights)[0]


def write_corpus(b: dict, words: Words, hand: Hand, plain: list[int], seed: int) -> tuple[dict, int, Counter]:
    rng = random.Random(seed)
    at, out, beak, moves = 0, {}, 0, Counter()
    for f, paras in b.items():
        out[f] = []
        for para in paras:
            lens = [len(line.words) for line in para]
            letters = plain[at : at + sum(lens)]
            at += len(letters)
            start = beak
            triples, beak = hand.write(letters, beak)
            moves.update(t[2] for t in triples)
            got, k = [], 0
            for li, n in enumerate(lens):
                line_words, prev = [], None
                for wi in range(n):
                    w = words.choose(triples[k], plant.position(li, len(para), wi, n), prev, rng)
                    k += 1
                    line_words.append(w)
                    prev = plant.units(w)[-1]
                got.append(line_words)
            assert hand.read([triple_of(w) for line in got for w in line], start) == (letters, beak)
            out[f].append(got)
    return out, at, moves


def endings(lines) -> str:
    c = Counter(plant.units(w)[-1] for _, ws, _, _ in lines for w in ws if plant.units(w))
    t = sum(c.values())
    h = -sum(v / t * math.log2(v / t) for v in c.values())
    return f"H={h:.2f} " + " ".join(f"{e}:{v / t:.3f}" for e, v in c.most_common(6))


def main() -> None:
    b_zl = harness.load_b("zl")
    words = Words(b_zl)
    carried_tokens = sum(sum(c.values()) for c in words.by_triple.values())
    print(f"word layer: {len(words.carried)} triples carried by {carried_tokens} B tokens", flush=True)
    drawn = rotor.two_discs.Discs.drawn()
    hand = Hand(drawn, words.carried)
    dealt = [Hand(rotor.two_discs.Discs.dealt(s), words.carried).writable() for s in range(12)]
    print(f"writable (letter x beak): drawn {hand.writable():.3f} | dealt {' '.join(f'{d:.3f}' for d in dealt)}", flush=True)
    if hand.writable() < 1.0:
        missing = [(l, bk) for bk in range(QUARTERS) for l in range(LETTERS) if hand.write_one(l, bk) is None]
        print(f"  drawn cannot write (letter, beak): {missing}", flush=True)
        print("-- every assignment of endings to moves 0..3 (writable, drawn | dealt mean / max of 8)", flush=True)
        rows = []
        for order in itertools.permutations("ynlr"):
            ENDINGS[:] = order
            w = Words(b_zl)
            dealt = [Hand(rotor.two_discs.Discs.dealt(s), w.carried).writable() for s in range(8)]
            rows.append((Hand(drawn, w.carried).writable(), "".join(order), sum(dealt) / len(dealt), max(dealt)))
        for dr, order, mean, top in sorted(rows, reverse=True):
            print(f"  {order}: drawn {dr:.3f} | dealt {mean:.3f} / {top:.3f}", flush=True)
        return
    plain = [int(x) for x in rotor.folded17.plain("latin", 40000)]
    corpus, used, moves = write_corpus(b_zl, words, hand, plain, seed=1)
    tot = sum(moves.values())
    print(f"PLANT round trip OK on {used} letters | moves " + " ".join(f"+{m}:{moves[m] / tot:.3f}" for m in range(4)), flush=True)
    rng = random.Random(7)
    sets = [("B ZL", plant.as_lines(b_zl)), ("B IT", plant.as_lines(harness.load_b("it"))), ("PLANT beak", plant.as_lines(corpus))]
    for name, lines in sets:
        print(f"  {name:11} endings {endings(lines)}", flush=True)
        print(f"  {name:11} edges: {plant.edges(lines)} | dip {plant.dip(lines, rng):.2f}", flush=True)
    mod = plant.load("m150_mod", "../2026-12-27_lab_m150_fine_seam_residual_and_2tap/machine.py")
    print("-- M150 level 2 (fine ending + section + bench + near repeats dropped)", flush=True)
    for name, lines in sets:
        mod.run_peeling_test(name, [(f, ws) for f, ws, _, _ in lines if len(ws) >= 2], "fine_section", True, n_null=30, seed=1505)


if __name__ == "__main__":
    main()
