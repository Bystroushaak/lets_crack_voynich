"""
Does the line start step on from the start above it, or does a disc keep turning under the paragraph?

Anchor: f85r1.14 to 16 (clean reading) start with `darar`, `qokeeodain`, `shoiin`: three lines in a row along the
order `y`, `d`, `q`, bench that line starts follow down a paragraph body (E20, I682). Two hands write those three
lines and differ in what they carry:

- `StepDown`: the hand looks at the start of the line above, goes some places on along a ring of signs and writes
  the sign there. Nothing is carried but what stands on the page.
- `TurningDisc`: a disc with the same signs turns one place every `pace` lines whatever was written; the line start
  is the sign some places from its pointer. The pointer is carried and the page shows it only through the starts.

Both are codecs: `write(*read(starts)) == starts` on every paragraph body of every text used here. They part two
and more lines lower: a step from the visible sign forgets what stood higher, a turning disc does not.

Counts, without any ring: for the lags 1 to 5 the table "start of a line, start of the line `lag` lower" inside a
paragraph body over the frequent signs, and how far it is from reading the same up and down (`one way`). Against

- `inside`: the starts dealt inside their paragraph body (no order down the page at all);
- `place`: the starts dealt between paragraphs among lines with the same place (first six lines from the top, last
  six from the bottom, third of the body), so everything the place in the paragraph writes is kept;
- `chain`: texts written line by line from the first-order table of the text itself, each body started as in the
  text: everything the start above writes is kept and nothing else. `far` is the sum of `one way` over lags 2 to 5.

Plants on the starts dealt inside the bodies, written by the writers of the two machines on a ring of the frequent
signs in the order of the text; the strength of each is the one that gives the `one way` of the text at lag 1.
A planted `StepDown` must not be seen beyond its own chain, a planted `TurningDisc` must.

Run from the repository root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_step_or_turning_disc/machine.py
"""

from __future__ import annotations

import re
import sys
import random
import argparse
from pathlib import Path
from dataclasses import dataclass
from collections import Counter

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

DEALS = 300
PLANTS = 12
PLANT_DRAWS = 100
LAGS = (1, 2, 3, 4, 5)
FAR = (2, 3, 4, 5)
FEWEST = 40
MOST = 9
EDGE = 6
STRENGTHS = (0.7, 0.5, 0.42, 0.35, 0.25, 0.15, 0.1, 0.07)
PACES = (1, 3)
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")

Starts = list[str]


def main() -> None:
    parser = argparse.ArgumentParser(description="A step from the start above against a disc turning on.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    anchor = [TOKEN.findall(line.words[0])[0] for line in harness.load_clean("f85r1")]
    print(f"f85r1 (clean reading), line starts 12 to 16: {' '.join(anchor[11:16])}")
    print()
    for reading in ("zl", "it"):
        for language in ("B", "A"):
            rng = random.Random(f"{args.seed}/{reading}/{language}")
            draws = numpy.random.default_rng(rng.getrandbits(32))
            show(reading, language, bodies_of(language, reading), rng, draws)


def show(reading: str, language: str, bodies: list[Starts], rng: random.Random, draws: numpy.random.Generator) -> None:
    signs = frequent(bodies)
    shape = shape_of(bodies)
    codes = codes_of(bodies, signs)
    own = profile(codes[None, :], shape, len(signs))[0]
    order = ordered(signs, tables_of(codes[None, :], shape.pairs[1], len(signs) + 1)[0])
    machines = {"StepDown": StepDown(order)} | {f"TurningDisc pace {pace}": TurningDisc(order, pace) for pace in PACES}
    kept = {
        name: sum(machine.write(*machine.read(body)) == body for body in bodies) for name, machine in machines.items()
    }
    print(
        f"{reading} {language}: {len(bodies)} paragraph bodies, {len(codes)} lines; signs in the order of the text "
        f"{' '.join(order)}; round trip " + ", ".join(f"{name} {count}/{len(bodies)}" for name, count in kept.items())
    )
    print("  lag                                   " + "".join(f"{lag:8d}" for lag in LAGS) + "     far: as high")
    print("  pairs                                 " + "".join(f"{len(shape.pairs[lag][0]):8d}" for lag in LAGS))
    print("  one way                               " + "".join(f"{value:8.1f}" for value in own))
    nulls = {
        "inside": dealt_inside(codes, shape, DEALS, draws),
        "place": dealt_by_place(codes, shape, DEALS, draws),
        "chain": chains_of(codes, shape, len(signs), DEALS, draws),
    }
    for name, texts in nulls.items():
        found = profile(texts, shape, len(signs))
        print(
            f"  one way, z against {name:7s}            " + cells(own, found) + f"     {as_high(own, found):3d}/{DEALS}"
        )

    same = same_way(codes[None, :], shape, len(signs))[0]
    dealt = same_way(nulls["inside"], shape, len(signs))
    print(
        "  the same pairs as at lag 1, r (z)     "
        + "        "
        + "".join(
            f"  {value:+.2f} ({(value - dealt[:, at].mean()) / dealt[:, at].std():+.1f})"
            for at, value in enumerate(same)
        )
    )

    target = z_of(own, profile(nulls["inside"], shape, len(signs)))[0]
    for name, machine in machines.items():
        strength, texts = fitted_plants(machine, bodies, signs, shape, target, rng, draws)
        if any(machine.write(*machine.read(body)) != body for text in texts for body in text):
            raise ValueError(f"{name}: a planted body does not come back")

        against = {"inside": [], "chain": []}
        seen = 0
        for text in texts:
            planted = codes_of(text, signs)
            value = profile(planted[None, :], shape, len(signs))[0]
            inside = profile(dealt_inside(planted, shape, PLANT_DRAWS, draws), shape, len(signs))
            chain = profile(chains_of(planted, shape, len(signs), PLANT_DRAWS, draws), shape, len(signs))
            against["inside"].append(z_of(value, inside))
            against["chain"].append(z_of(value, chain))
            seen += as_high(value, chain) <= PLANT_DRAWS // 100

        for null, found in against.items():
            middle = numpy.median(numpy.array(found), axis=0)
            tail = f"     seen (far at most 1 %) in {seen}/{PLANTS} texts" if null == "chain" else ""
            print(
                f"  planted {name:19s} {strength:4.2f}, {null:6s} "
                + "".join(f"{value:+8.1f}" for value in middle)
                + tail
            )

    print(flush=True)


class StepDown:
    """
    The hand looks at the nearest start above that stands on the ring, goes `step` places on and writes the sign
    there. A sign that is not on the ring is written as it is and the hand does not move.
    """

    def __init__(self, ring: Starts) -> None:
        self.ring = ring
        self.place = {sign: number for number, sign in enumerate(ring)}

    def read(self, starts: Starts) -> tuple[list[int | str]]:
        place = 0
        steps: list[int | str] = []
        for sign in starts:
            if sign not in self.place:
                steps.append(sign)
                continue

            steps.append((self.place[sign] - place) % len(self.ring))
            place = self.place[sign]

        return (steps,)

    def write(self, steps: list[int | str]) -> Starts:
        place = 0
        starts = []
        for step in steps:
            if isinstance(step, str):
                starts.append(step)
                continue

            place = (place + step) % len(self.ring)
            starts.append(self.ring[place])

        return starts

    def planted(self, base: Starts, strength: float, rng: random.Random) -> Starts:
        place = 0
        steps: list[int | str] = []
        for line, sign in enumerate(base):
            if line and rng.random() < strength:
                steps.append(rng.choice((1, 2)))
            elif sign in self.place:
                steps.append((self.place[sign] - place) % len(self.ring))
            else:
                steps.append(sign)
                continue

            place = (place + steps[-1]) % len(self.ring)

        return self.write(steps)


class TurningDisc:
    """
    The disc is set once for the paragraph body and turns one place every `pace` lines whatever was written; the
    line start is the sign `offset` places from the pointer. A sign that is not on the disc is written as it is.
    """

    def __init__(self, ring: Starts, pace: int) -> None:
        self.ring = ring
        self.pace = pace
        self.place = {sign: number for number, sign in enumerate(ring)}

    def read(self, starts: Starts) -> tuple[int, list[int | str]]:
        set_to = next(
            (self.place[sign] - line // self.pace for line, sign in enumerate(starts) if sign in self.place), 0
        ) % len(self.ring)
        offsets: list[int | str] = []
        for line, sign in enumerate(starts):
            if sign in self.place:
                offsets.append((self.place[sign] - set_to - line // self.pace) % len(self.ring))
            else:
                offsets.append(sign)

        return set_to, offsets

    def write(self, set_to: int, offsets: list[int | str]) -> Starts:
        return [
            offset if isinstance(offset, str) else self.ring[(set_to + line // self.pace + offset) % len(self.ring)]
            for line, offset in enumerate(offsets)
        ]

    def planted(self, base: Starts, strength: float, rng: random.Random) -> Starts:
        set_to = rng.randrange(len(self.ring))
        offsets: list[int | str] = []
        for line, sign in enumerate(base):
            if rng.random() < strength:
                offsets.append(rng.choice((0, 1)))
            elif sign in self.place:
                offsets.append((self.place[sign] - set_to - line // self.pace) % len(self.ring))
            else:
                offsets.append(sign)

        return self.write(set_to, offsets)


@dataclass
class Shape:
    """
    Where the lines of a text stand: the paragraph body of every line, the place cell of every line and, for
    every lag, the lines that have a line of the same body `lag` lower.
    """

    body: numpy.ndarray
    first: numpy.ndarray
    cells: numpy.ndarray
    pairs: dict[int, tuple[numpy.ndarray, numpy.ndarray]]


def shape_of(bodies: list[Starts]) -> Shape:
    body = numpy.array([number for number, starts in enumerate(bodies) for _ in starts])
    rank = numpy.array([line for starts in bodies for line in range(len(starts))])
    size = numpy.array([len(starts) for starts in bodies for _ in starts])
    keys = [
        (min(line, EDGE), min(count - 1 - line, EDGE), line * 3 // count)
        for line, count in zip(rank.tolist(), size.tolist())
    ]
    number = {key: at for at, key in enumerate(sorted(set(keys)))}
    pairs = {}
    for lag in LAGS:
        upper = numpy.flatnonzero(rank + lag < size)
        pairs[lag] = (upper, upper + lag)

    return Shape(body, rank == 0, numpy.array([number[key] for key in keys]), pairs)


def codes_of(bodies: list[Starts], signs: Starts) -> numpy.ndarray:
    place = {sign: number for number, sign in enumerate(signs)}

    return numpy.array([place.get(sign, len(signs)) for starts in bodies for sign in starts])


def dealt_inside(codes: numpy.ndarray, shape: Shape, count: int, draws: numpy.random.Generator) -> numpy.ndarray:
    order = numpy.argsort(shape.body[None, :] + draws.random((count, len(codes))), axis=1)

    return codes[order]


def dealt_by_place(codes: numpy.ndarray, shape: Shape, count: int, draws: numpy.random.Generator) -> numpy.ndarray:
    order = numpy.argsort(shape.cells[None, :] + draws.random((count, len(codes))), axis=1)
    out = numpy.empty((count, len(codes)), dtype=codes.dtype)
    out[:, numpy.argsort(shape.cells, kind="stable")] = codes[order]

    return out


def chains_of(
    codes: numpy.ndarray, shape: Shape, signs: int, count: int, draws: numpy.random.Generator
) -> numpy.ndarray:
    """
    Texts written line by line from the first-order table of the text; every body starts as in the text.
    """
    table = tables_of(codes[None, :], shape.pairs[1], signs + 1)[0] + 0.01
    upto = numpy.cumsum(table / table.sum(axis=1, keepdims=True), axis=1)
    drawn = draws.random((count, len(codes)))
    out = numpy.empty((count, len(codes)), dtype=codes.dtype)
    for line in range(len(codes)):
        if shape.first[line]:
            out[:, line] = codes[line]
        else:
            out[:, line] = numpy.minimum((drawn[:, line, None] > upto[out[:, line - 1]]).sum(axis=1), signs)

    return out


def tables_of(texts: numpy.ndarray, pair: tuple[numpy.ndarray, numpy.ndarray], states: int) -> numpy.ndarray:
    upper, lower = pair
    flat = numpy.arange(len(texts))[:, None] * states * states + texts[:, upper] * states + texts[:, lower]

    return (
        numpy.bincount(flat.ravel(), minlength=len(texts) * states * states)
        .reshape(len(texts), states, states)
        .astype(float)
    )


def profile(texts: numpy.ndarray, shape: Shape, signs: int) -> numpy.ndarray:
    """
    For every text and every lag how far the table of frequent signs is from reading the same up and down.
    """
    out = numpy.empty((len(texts), len(LAGS)))
    upper = numpy.triu(numpy.ones((signs, signs), dtype=bool), 1)
    for at, lag in enumerate(LAGS):
        table = tables_of(texts, shape.pairs[lag], signs + 1)[:, :signs, :signs]
        both = table + table.transpose(0, 2, 1)
        counted = upper[None, :, :] & (both >= 5)
        out[:, at] = (numpy.where(counted, (table - table.transpose(0, 2, 1)) ** 2 / numpy.maximum(both, 1), 0.0)).sum(
            axis=(1, 2)
        )

    return out


def same_way(texts: numpy.ndarray, shape: Shape, signs: int) -> numpy.ndarray:
    """
    For the lags after the first: the correlation, over the pairs of frequent signs, of "down minus up" at the lag
    with the same at lag 1.
    """
    upper = numpy.triu(numpy.ones((signs, signs), dtype=bool), 1)
    skews = []
    for lag in LAGS:
        table = tables_of(texts, shape.pairs[lag], signs + 1)[:, :signs, :signs]
        both = table + table.transpose(0, 2, 1)
        skews.append(((table - table.transpose(0, 2, 1)) / numpy.sqrt(both + 1.0))[:, upper])

    near = skews[0] - skews[0].mean(axis=1, keepdims=True)
    out = numpy.empty((len(texts), len(LAGS) - 1))
    for at, skew in enumerate(skews[1:]):
        far = skew - skew.mean(axis=1, keepdims=True)
        out[:, at] = (near * far).sum(axis=1) / numpy.sqrt((near**2).sum(axis=1) * (far**2).sum(axis=1) + 1e-12)

    return out


def z_of(own: numpy.ndarray, found: numpy.ndarray) -> numpy.ndarray:
    return (own - found.mean(axis=0)) / found.std(axis=0)


def cells(own: numpy.ndarray, found: numpy.ndarray) -> str:
    return "".join(f"{value:+8.1f}" for value in z_of(own, found))


def as_high(own: numpy.ndarray, found: numpy.ndarray) -> int:
    far = [LAGS.index(lag) for lag in FAR]

    return int((found[:, far].sum(axis=1) >= own[far].sum()).sum())


def fitted_plants(
    machine, bodies: list[Starts], signs: Starts, shape: Shape, target: float, rng: random.Random, draws
) -> tuple[float, list[list[Starts]]]:
    """
    The planted texts of the strength whose `one way` at lag 1 stands nearest to that of the text.
    """
    best = None
    for strength in STRENGTHS:
        texts = [
            [machine.planted(rng.sample(body, len(body)), strength, rng) for body in bodies] for _ in range(PLANTS)
        ]
        found = []
        for text in texts:
            planted = codes_of(text, signs)
            inside = profile(dealt_inside(planted, shape, PLANT_DRAWS, draws), shape, len(signs))
            found.append(z_of(profile(planted[None, :], shape, len(signs))[0], inside)[0])

        miss = abs(float(numpy.median(found)) - target)
        if best is None or miss < best[0]:
            best = (miss, strength, texts)

    return best[1], best[2]


def ordered(signs: Starts, table: numpy.ndarray) -> Starts:
    """
    The frequent signs from the one that stands above the others most to the one that stands below them most.
    """
    count = len(signs)
    block = table[:count, :count]
    pull = ((block - block.T) / numpy.sqrt(block + block.T + 1.0)).sum(axis=1)

    return [signs[at] for at in numpy.argsort(-pull)]


def frequent(bodies: list[Starts]) -> Starts:
    counts = Counter(sign for starts in bodies for sign in starts)

    return [sign for sign, count in counts.most_common(MOST) if count >= FEWEST]


def bodies_of(language: str, reading: str) -> list[Starts]:
    """
    The line starts of every paragraph of the language, the first line of the paragraph left out.
    """
    if language == "B":
        book = harness.load_b(reading, min_words=1)
        found = [[list(line.words) for line in paragraph] for _, pages in sorted(book.items()) for paragraph in pages]
    else:
        harness.attach_voynich_box()
        from box import sources

        found = []
        for page in sources.pages(reading=reading, kind="P"):
            if page.language == language:
                found.extend(
                    [[word.written for word in line if word.written and word.written.isalpha()] for line in paragraph]
                    for paragraph in page.paragraphs
                )

    out = []
    for paragraph in found:
        firsts = [[TOKEN.findall(word)[0] for word in line if TOKEN.findall(word)] for line in paragraph[1:]]
        starts = [line[0] for line in firsts if line]
        if len(starts) > 1:
            out.append(starts)

    return out


if __name__ == "__main__":
    main()
