"""
Checks of M102: `row` (order of the f57v row against dealt orders), `collisions`
(same signs from the line start, other spaces), `state` (space decided by the sign before).
"""

from __future__ import annotations

import sys
import random
from collections import Counter
from collections import defaultdict

import harness_path  # noqa: F401
import harness
from machine import RING2
from machine import cut_units
from machine import information

LETTERS = [s for s in RING2 if s.isalpha() and s not in ("v", "x")]


def main() -> None:
    {"row": check_row, "collisions": find_collisions, "state": check_state, "joints": count_joints}[sys.argv[1]]()


def lines_by_folio(reading: str) -> dict[str, list[tuple[str, list[tuple[str, ...]]]]]:
    return {
        folio: [
            (line.locus, [cut_units(w) for w in line.words])
            for paragraph in paragraphs
            for line in paragraph
            if "?" not in "".join(line.words)
        ]
        for folio, paragraphs in harness.load_b(reading).items()
    }


def check_row() -> None:
    order = ["f" if s == "p" else s for s in RING2]
    drawn = {s: order.index(s) for s in LETTERS}
    rng = random.Random(1)
    for reading in ("zl", "it"):
        pairs = Counter()
        for lines in lines_by_folio(reading).values():
            for _, words in lines:
                pairs.update(row_pairs(words, drawn))

        real = one_lap_f1(pairs, drawn)
        dealt, dealt_ends = [], []
        middle = [s for s in LETTERS if s not in ("o", "y")]
        for _ in range(5000):
            dealt.append(one_lap_f1(pairs, {s: drawn[t] for s, t in zip(LETTERS, rng.sample(LETTERS, len(LETTERS)))}))
            kept = dict(drawn)
            kept.update({s: drawn[t] for s, t in zip(middle, rng.sample(middle, len(middle)))})
            dealt_ends.append(one_lap_f1(pairs, kept))
        turned = [one_lap_f1(pairs, {s: (p - k) % 17 for s, p in drawn.items()}) for k in range(17)]
        better = sum(t > real for t in turned)
        print(f"{reading}: drawn row {real:.3f}, dealt {sum(dealt) / 5000:.3f} best {max(dealt):.3f}, as good {sum(d >= real for d in dealt)}/5000")
        print(f"  o and y kept, the rest dealt: mean {sum(dealt_ends) / 5000:.3f}, as good {sum(d >= real for d in dealt_ends)}/5000")
        print(f"  zero at each of 17 places: {' '.join(f'{order[k]}={t:.3f}' for k, t in enumerate(turned))}; better than the drawn zero {better}")
        rises = {s: rise_share(pairs, drawn, s) for s in ("inside", "across")}
        print(f"  steps going forward: inside words {rises['inside']:.3f}, across spaces {rises['across']:.3f}")


def row_pairs(words: list[tuple[str, ...]], drawn: dict[str, int]):
    before = None
    for word in words:
        for index, sign in enumerate(word):
            if sign not in drawn:
                continue
            if before is not None:
                yield before, sign, index == 0
            before = sign


def one_lap_f1(pairs: Counter, place: dict[str, int]) -> float:
    hit = made = true = 0
    for (a, b, spaced), n in pairs.items():
        passed = place[b] <= place[a]
        hit += n * (passed and spaced)
        made += n * passed
        true += n * spaced
    return 2 * hit / (made + true)


def rise_share(pairs: Counter, place: dict[str, int], where: str) -> float:
    chosen = {k: n for k, n in pairs.items() if k[2] == (where == "across")}
    return sum(n for (a, b, _), n in chosen.items() if place[b] > place[a]) / sum(chosen.values())


def find_collisions() -> None:
    found = {}
    for reading in ("zl", "it"):
        starts = defaultdict(lambda: defaultdict(list))
        for lines in lines_by_folio(reading).values():
            for locus, words in lines:
                signs, cuts = [], set()
                for word in words:
                    signs += word
                    cuts.add(len(signs))
                for size in range(4, min(len(signs), 25)):
                    inside = tuple(sorted(c for c in cuts if c < size))
                    starts[tuple(signs[:size])][inside].append(locus)
        found[reading] = {s: v for s, v in starts.items() if len(v) > 1}
        print(reading, "starts of lines with the same signs and other spaces:", len(found[reading]))

    both = [s for s in found["zl"] if s in found["it"]]
    print("in both readings:", len(both))
    for signs in sorted(both, key=len, reverse=True)[:14]:
        shown = [spell(signs, cuts) + " " + ",".join(loci[:3]) for cuts, loci in found["zl"][signs].items()]
        print("  " + "  |  ".join(shown))


def spell(signs: tuple[str, ...], cuts: tuple[int, ...]) -> str:
    return "".join((" " if i in cuts else "") + s for i, s in enumerate(signs))


def check_state() -> None:
    for reading in ("zl", "it"):
        folios = lines_by_folio(reading)
        glued = {w for lines in folios.values() for _, words in lines for w in words}
        joints = {
            a + b
            for lines in folios.values()
            for _, words in lines
            for a, b in zip(words[1:], words[2:])
            if a + b in glued
        }
        cases = []
        for folio, lines in folios.items():
            for _, words in lines:
                cases += [(folio, a + b, c[-1], True) for c, a, b in zip(words, words[1:], words[2:]) if a + b in joints]
                cases += [(folio, b, a[-1], False) for a, b in zip(words, words[1:]) if b in joints]

        mixed = {s for s, n in Counter(s for s, _ in {(c[1], c[3]) for c in cases}).items() if n == 2}
        cases = [c for c in cases if c[1] in mixed]
        judge(f"{reading} manuscript", cases)
        for share in (0.0, 0.05, 0.1, 0.2):
            judge(f"{reading} PLANT, {share:.0%} of spaces set by the sign before", plant(cases, share))


def plant(cases: list[tuple], share: float) -> list[tuple]:
    rng = random.Random(9)
    base = deal(cases, lambda c: (c[0], c[1]), rng)
    side = {s: rng.random() < 0.5 for s in sorted({c[2] for c in cases})}
    return [(f, s, b, side[b] if rng.random() < share else x) for (f, _, _, _), (s, b, x) in zip(cases, base)]


def judge(name: str, cases: list[tuple]) -> None:
    rng = random.Random(5)
    real = information([c[1:] for c in cases])
    words = []
    for key in (lambda c: c[1], lambda c: (c[0], c[1])):
        dealt = [information(deal(cases, key, rng)) for _ in range(120)]
        words.append(f"{1000 * sum(dealt) / 120:.1f}, as high {sum(d >= real for d in dealt)}/120")
    print(f"{name}: {len(cases)} cases, {1000 * real:.1f} mbit | dealt within the pair {words[0]} | within pair and folio {words[1]}")


def deal(cases: list[tuple], key, rng: random.Random) -> list[tuple]:
    groups = defaultdict(list)
    for index, case in enumerate(cases):
        groups[key(case)].append(index)

    out = [c[1:] for c in cases]
    for members in groups.values():
        spaced = [cases[i][3] for i in members]
        rng.shuffle(spaced)
        for i, x in zip(members, spaced):
            out[i] = (*cases[i][1:3], x)
    return out


def count_joints() -> None:
    """
    After which sign is the space fixed? For each pair of neighbouring signs written both ways,
    the share of its occurrences that have the rarer of the two spacings.
    """
    for reading in ("zl", "it"):
        gaps = defaultdict(lambda: [0, 0])
        for lines in lines_by_folio(reading).values():
            for _, words in lines:
                stream = [(sign, index == 0) for word in words for index, sign in enumerate(word)]
                for (a, _), (b, spaced) in zip(stream, stream[1:]):
                    gaps[a, b][spaced] += 1

        print(f"{reading}: last sign, all gaps, share spaced, share in the rarer spacing of its pair")
        for sign in ("y", "an", "am", "ar", "al", "r", "l", "s", "o", "d", "e"):
            own = [n for (a, _), n in gaps.items() if a == sign]
            total = sum(map(sum, own))
            print(f"  {sign:3} {total:6} {sum(n[1] for n in own) / total:.3f} {sum(map(min, own)) / total:.3f}")


if __name__ == "__main__":
    main()
