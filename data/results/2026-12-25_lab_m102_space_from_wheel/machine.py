"""
M102: the space is forced by the wheel, not chosen.

A finger goes along a ring one way only. To write a sign it moves to the next copy of that sign;
when it passes the zero mark on the way, the quill leaves a space. The finger is never put back
inside a line, so where it stands after one word decides where the next space falls.
Anchor: f85r1.4 and .5 `olshedy`, f85r1.6 `ol shedy`.
"""

from __future__ import annotations

import re
import sys
import math
import random
from pathlib import Path
from collections import Counter
from collections import defaultdict
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"))

import harness

UNIT = re.compile(r"c[ktpf]h|ch|sh|ai*[nrlm]|.")
RING2 = "o l d r v x k m f 169 t s 170 171 y e 172".split()
RING_SIZE = 36
STEPS = 4500
RESTARTS = 6

Line = list[tuple[str, ...]]


def main() -> None:
    if sys.argv[1] == "literal":
        run_anchor_and_literal_row()
        return

    with Pool(RESTARTS) as pool:
        run_free_ring(sys.argv[1], pool)


def cut_units(word: str) -> tuple[str, ...]:
    """Cut a word into signs of the wheel; the `a` family keeps its last sign, not its strokes."""
    word = word.replace("g", "m").replace("p", "f").replace("cfh", "cXh")
    units = []
    for unit in UNIT.findall(word.replace("cXh", "cfh")):
        if len(unit) == 3 and unit[0] == "c":
            units.append("cXh")
        elif unit[0] == "a" and len(unit) > 1:
            units.append("a" + unit[-1])
        else:
            units.append(unit)
    return tuple(units)


def write(ring: list[str], signs: list[str]) -> str:
    """Write a stream of signs; spaces come only from the finger passing the zero mark."""
    out, place = [], -1
    for index, sign in enumerate(signs):
        place, passed = step(ring, place, sign)
        out.append((" " if passed and index else "") + sign)
    return "".join(f"{piece}." for piece in out)


def read(text: str) -> list[str]:
    """Read the stream back; the reader does not need the spaces."""
    return [piece.strip() for piece in text.split(".") if piece]


def step(ring: list[str], place: int, sign: str) -> tuple[int, bool]:
    if sign not in ring:
        return place, False

    for distance in range(1, len(ring) + 1):
        target = place + distance
        if ring[target % len(ring)] == sign:
            return target % len(ring), target >= len(ring)

    raise AssertionError(sign)


def run_anchor_and_literal_row() -> None:
    row = ["f" if sign == "p" else sign for sign in RING2]
    clean = [line for page in ("f85r1", "f66r") for line in harness.load_clean(page, 3)]
    lines = [[cut_units(w) for w in re.split(r"[ ,]+", " ".join(l.words))] for l in clean if "{" not in l.raw_text]

    print("== literal row of f57v, anchor f85r1.4-.6")
    for laps in (1, 2, 4):
        for line in lines[3:6]:
            signs = [u for word in line for u in word]
            text = write(row * laps, signs)
            assert read(text) == signs
            print(f"laps {laps}: {text.replace('.', '')}")

    rng = random.Random(1)
    letters = [s for s in row if s.isalpha() and s not in ("v", "x")]
    for laps in (1, 2, 4):
        real = f1_of(row * laps, lines)
        beaten = 0
        for _ in range(1000):
            dealt = dict(zip(letters, rng.sample(letters, len(letters))))
            beaten += f1_of([dealt.get(s, s) for s in row] * laps, lines) >= real
        print(f"laps {laps}: F1 of spaces {real:.3f}, dealt rows as good {beaten}/1000")


def f1_of(ring: list[str], lines: list[Line]) -> float:
    hit = made = true = 0
    for line in lines:
        place = -1
        for w, word in enumerate(line):
            for u, sign in enumerate(word):
                place, passed = step(ring, place, sign)
                if w == u == 0:
                    continue
                hit += passed and u == 0
                made += passed
                true += u == 0
    return 2 * hit / (made + true)


def load_lines(reading: str) -> tuple[list[Line], list[Line]]:
    folios = harness.load_b(reading)
    odd, _ = harness.odd_even_split(folios)
    halves: tuple[list[Line], list[Line]] = ([], [])
    for folio, paragraphs in folios.items():
        for line in (line for paragraph in paragraphs for line in paragraph):
            if "?" in "".join(line.words):
                continue
            halves[folio not in odd].append([cut_units(w) for w in line.words])
    return halves


def run_free_ring(reading: str, pool: Pool) -> None:
    train, test = load_lines(reading)
    signs = sorted({u for line in train + test for word in line for u in word})
    print(f"\n== {reading}: free ring of {RING_SIZE} places, learned on ODD, judged on EVEN")
    ring = learn(train, signs, pool)
    report("manuscript", ring, train, test)

    planted_train, planted_test = [[respace(ring, line) for line in half] for half in (train, test)]
    for half in (planted_train, planted_test):
        for line in half:
            stream = [u for word in line for u in word]
            assert read(write(ring, stream)) == stream
    report("PLANT, relearned from scratch", learn(planted_train, signs, pool, seed=50), planted_train, planted_test)

    rng = random.Random(3)
    dealt = [f1_of(rng.sample(ring, len(ring)), test) for _ in range(200)]
    print(f"  same ring with places dealt: best of 200 {max(dealt):.3f}")


def report(name: str, ring: list[str], train: list[Line], test: list[Line]) -> None:
    table = pair_table_f1(train, test, 1)
    longer = pair_table_f1(train, test, 2)
    whole = sum(respace(ring, line) == line for line in test)
    print(f"  {name}: ring F1 {f1_of(ring, test):.3f} | table of last sign, next sign {table:.3f} | two last signs {longer:.3f} | lines with every space right {whole}/{len(test)}")
    print(f"    ring: {' '.join(ring)}")


def respace(ring: list[str], line: Line) -> Line:
    words: list[list[str]] = []
    place = -1
    for sign in (u for word in line for u in word):
        place, passed = step(ring, place, sign)
        if passed or not words:
            words.append([])
        words[-1].append(sign)
    return [tuple(word) for word in words]


def pair_table_f1(train: list[Line], test: list[Line], left: int) -> float:
    counts: dict[tuple, Counter] = defaultdict(Counter)
    for context, spaced in gaps(train, left):
        counts[context][spaced] += 1

    hit = made = true = 0
    for context, spaced in gaps(test, left):
        guess = counts[context][True] > counts[context][False]
        hit += guess and spaced
        made += guess
        true += spaced
    return 2 * hit / (made + true)


def gaps(lines: list[Line], left: int):
    for line in lines:
        stream = ["^"] * left + [u for word in line for u in word]
        starts, at = set(), left
        for word in line:
            starts.add(at)
            at += len(word)
        for index in range(left + 1, len(stream)):
            yield tuple(stream[index - left : index + 1]), index in starts


def learn(train: list[Line], signs: list[str], pool: Pool, seed: int = 0) -> list[str]:
    jobs = [(train, signs, seed + n) for n in range(RESTARTS)]
    return max(pool.starmap(climb, jobs), key=lambda found: found[0])[1]


def climb(train: list[Line], signs: list[str], seed: int) -> tuple[float, list[str]]:
    rng = random.Random(seed)
    sample = rng.sample(train, min(len(train), 170))
    common = Counter(u for line in train for word in line for u in word)
    weights = [math.sqrt(common[s] + 1) for s in signs]
    ring = signs + rng.choices(signs, weights, k=RING_SIZE - len(signs))
    rng.shuffle(ring)
    best = f1_of(ring, sample)
    for turn in range(STEPS):
        trial = change(ring, signs, weights, rng)
        if set(trial) != set(signs):
            continue

        score = f1_of(trial, sample)
        heat = 0.004 * (1 - turn / STEPS) + 1e-6
        if score >= best or rng.random() < math.exp((score - best) / heat):
            ring, best = trial, score
    return f1_of(ring, train), ring


def change(ring: list[str], signs: list[str], weights: list[float], rng: random.Random) -> list[str]:
    trial = ring[:]
    kind = rng.random()
    a, b = rng.randrange(len(ring)), rng.randrange(len(ring))
    if kind < 0.4:
        trial[a], trial[b] = trial[b], trial[a]
    elif kind < 0.7:
        trial[a] = rng.choices(signs, weights)[0]
    else:
        trial.insert(b, trial.pop(a))
    return trial


def information(cases: list[tuple[tuple, str, bool]]) -> float:
    """Conditional information I(last sign before; space | signs), in bits per occurrence."""
    joint = Counter(cases)
    by_pair = Counter(c[0] for c in cases)
    by_before = Counter(c[:2] for c in cases)
    by_space = Counter((c[0], c[2]) for c in cases)
    return sum(
        n / len(cases) * math.log2(n * by_pair[s] / (by_before[s, b] * by_space[s, x])) for (s, b, x), n in joint.items()
    )


if __name__ == "__main__":
    main()
