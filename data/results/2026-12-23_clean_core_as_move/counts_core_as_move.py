"""
Does a core tell as much about the next one as the fifteenth model asks? Language B, words next to each other in a line.

Latin letters are not equally common, so a move by letters leaves a link between neighbouring places, whatever the order
of the places is. The link is measured in bits, less what remains when the words of a line are dealt again.

A seam at which only the last sign counts would leave a link too. If the whole core tells the place, the rest of the core
must add something once its last sign is known: cores are exchanged among words of about a page (30 lines) with
the same last sign.

And a move by letters goes one way more often than back, so that cores follow one another round a circle: the flow of
`counts_turning.py`, freed of the drift along the line, against lines turned round at random. A seam goes one way too, so texts
written with nothing but the seam of the manuscript stand beside it: every core is drawn from those that follow a core
with the same last sign (or the same last two signs) near by.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts OMP_NUM_THREADS=1 python3 counts_core_as_move.py
"""

import sys
import math
import random
import argparse
import numpy as np
import writing
from box import sources
from box.sources import corpora
from pathlib import Path
from functools import partial
from collections import Counter
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import counts_turning as turning
import core_as_move as model

KINDS = 40
PLANTS = 24
SHARES = (1.0, 0.5, 0.25)
BLOCK = 30
FLOWS = (12, 24)
SEAMS = 96

Lines = list[list[str]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=100)
    args = parser.parse_args()

    letters = load_letters()
    counts = Counter(letters)
    entropy = -sum(n / len(letters) * math.log2(n / len(letters)) for n in counts.values())
    print(f"17 commonest Latin letters: {entropy:.2f} bits of {math.log2(17):.2f}; link by a move {math.log2(17) - entropy:.3f}")
    with Pool(12) as pool:
        for reading in ("remotefox", "it"):
            words = [
                [word.written for word in line]
                for page in sources.pages(reading, language="B")
                for paragraph in page.paragraphs
                for line in paragraph[1:]
                if len(line) > 2
            ]
            cores = [[model.split_front(word)[1] for word in line] for line in words]
            fronts = [[model.split_front(word)[0] for word in line] for line in words]
            lasts = [[writing.split_signs(word)[-1] for word in line] for line in words]
            print(f"\nreading {reading}: {sum(map(len, words))} words in {len(words)} lines")
            jobs = {
                "core, next core": (cores, cores, 1),
                "core, next core but one": (cores, cores, 2),
                "last sign, next core": (lasts, cores, 1),
                "last sign, next front": (lasts, fronts, 1),
            }
            for name, (link, spread) in zip(jobs, pool.starmap(partial(measure, args.rounds), jobs.values()), strict=True):
                print(f"  {name:24} {link:+.3f} bits (sd of dealt lines {spread:.3f})")
            jobs = [(words, args.rounds, apart) for apart in (1, 2, 3)]
            for apart, (real, mean, reached) in enumerate(pool.starmap(measure_rest, jobs), 1):
                print(f"  rest of the core, word {apart} on: {real - mean:+.4f} bits, {reached} of {args.rounds} exchanges reach it")
            for states, (flow, usual, reached) in zip(FLOWS, pool.starmap(measure_flow, [(cores, s) for s in FLOWS]), strict=True):
                print(f"  flow round, {states} commonest cores: {flow:.2f}, lines turned {usual:.2f}, {reached} of 1000 reach it")
            for known in (1, 2):
                real, mean, reached = measure_rest(words, args.rounds, 1, known)
                print(f"  rest of the core beside its last {known}: {real - mean:+.4f} bits, {reached} of {args.rounds} exchanges reach it")
                texts = pool.starmap(write_seam, [(cores, known, seed) for seed in range(SEAMS)])
                for states in FLOWS:
                    flow = measure_flow(cores, states)[0]
                    flows = [found[0] for found in pool.starmap(measure_flow, [(text, states) for text in texts])]
                    print(
                        f"    texts with the seam of the last {known} only, flow of {states} cores: {np.mean(flows):.2f}"
                        f" (up to {max(flows):.2f}), {sum(f >= flow for f in flows)} of {SEAMS} reach {flow:.2f}"
                    )
                rests = pool.starmap(measure_rest, [(text, 20) for text in texts[:24]])
                print(f"    their rest beside the last sign: {np.mean([r - m for r, m, _ in rests]):+.4f} bits")
            if reading == "remotefox":
                for share in SHARES:
                    found = pool.map(partial(measure_plant, cores, letters, share), range(PLANTS))
                    print(f"  planted moves in {share:.0%} of the lines: {np.mean(found):+.3f} ({min(found):+.3f} to {max(found):+.3f})")
                    rests = pool.map(partial(measure_plant_rest, cores, letters, share), range(PLANTS))
                    gains = [real - mean for real, mean, _ in rests]
                    seen = sum(reached <= 1 for _, _, reached in rests)
                    print(f"    rest of the core: {np.mean(gains):+.4f}, seen in {seen} of {PLANTS} texts")
                    for states in FLOWS:
                        flows = pool.starmap(measure_flow, [(plant(cores, letters, share, s), states) for s in range(PLANTS)])
                        print(f"    flow round, {states} cores: seen in {sum(r <= 10 for _, _, r in flows)} of {PLANTS} texts")


def load_letters() -> list[int]:
    """Return a Latin text as the ranks 1 to 17 of its letters, the rarer letters left out."""
    text = [c for part in corpora.words("latin") for word in part for c in word if c.isalpha()]
    ranks = {letter: rank for rank, (letter, _) in enumerate(Counter(text).most_common(model.PLACES), 1)}

    return [ranks[c] for c in text if c in ranks]


def measure(rounds: int, left: Lines, right: Lines, apart: int) -> tuple[float, float]:
    codes_left, codes_right = encode(left), encode(right)
    rng = np.random.default_rng(1)
    real = find_link(codes_left, codes_right, apart)
    dealt = []
    for _ in range(rounds):
        orders = [rng.permutation(len(line)) for line in codes_left]
        mixed = [[line[order] for line, order in zip(codes, orders, strict=True)] for codes in (codes_left, codes_right)]
        dealt.append(find_link(*mixed, apart))

    return real - float(np.mean(dealt)), float(np.std(dealt))


def encode(lines: Lines) -> list[np.ndarray]:
    common = {kind: n for n, (kind, _) in enumerate(Counter(k for line in lines for k in line).most_common(KINDS))}

    return [np.array([common.get(kind, KINDS) for kind in line]) for line in lines]


def find_link(left: list[np.ndarray], right: list[np.ndarray], apart: int) -> float:
    a = np.concatenate([line[:-apart] for line in left])
    b = np.concatenate([line[apart:] for line in right])
    table = np.bincount(a * (KINDS + 1) + b, minlength=(KINDS + 1) ** 2).reshape(KINDS + 1, KINDS + 1) / len(a)
    alone = table.sum(1, keepdims=True) * table.sum(0, keepdims=True)
    known = table > 0

    return float((table[known] * np.log2(table[known] / alone[known])).sum())


def measure_rest(words: Lines, rounds: int, apart: int = 1, known: int = 1) -> tuple[float, float, int]:
    """Return the link of core and next core, its mean after the exchange and how many exchanges reach it."""
    cores = [[model.split_front(word)[1] for word in line] for line in words]
    codes = encode(cores)
    left = np.concatenate([line[:-apart] for line in codes])
    right = np.concatenate([line[apart:] for line in codes])
    signs = ["".join(writing.split_signs(word)[-known:]) for line in cores for word in line[:-apart]]
    blocks = np.concatenate([np.full(max(len(line) - apart, 0), number // BLOCK) for number, line in enumerate(cores)])
    groups = np.unique([f"{block} {sign}" for block, sign in zip(blocks, signs, strict=True)], return_inverse=True)[1]
    order = np.argsort(groups, kind="stable")
    rng = np.random.default_rng(1)
    dealt = []
    for _ in range(rounds):
        mixed = np.empty_like(left)
        mixed[order] = left[np.lexsort((rng.random(len(left)), groups))]
        dealt.append(find_link([np.append(mixed, 0)], [np.insert(right, 0, 0)], 1))
    real = find_link([np.append(left, 0)], [np.insert(right, 0, 0)], 1)

    return real, float(np.mean(dealt)), sum(value >= real for value in dealt)


def write_seam(cores: Lines, known: int, seed: int) -> Lines:
    """Write lines in which a core depends on the last signs of the one before and on nothing else."""
    rng = random.Random(seed)
    ends = {core: "".join(writing.split_signs(core)[-known:]) for line in cores for core in line}
    near = {}
    for number, line in enumerate(cores):
        for left, right in zip(line, line[1:], strict=False):
            near.setdefault((number // BLOCK, ends[left]), []).append(right)
    written = []
    for number, line in enumerate(cores):
        new = [line[0]]
        for _ in line[1:]:
            stock = near.get((number // BLOCK, ends[new[-1]]))
            if not stock:
                break
            new.append(rng.choice(stock))
        written.append(new)

    return written


def measure_flow(cores: Lines, states: int) -> tuple[float, float, int]:
    """Return the flow round a circle, its mean when lines are turned round, and how many of 1000 reach it."""
    common = {core for core, _ in Counter(core for line in cores for core in line).most_common(states)}
    turning.STATES = states
    lines = [[core if core in common else "" for core in line] for line in cores]
    _, flows, totals = turning.find_flows([line for line in lines if len(line) > 1])
    real = turning.split_flow(flows.sum(0)[None], totals)[0][0]
    signs = np.random.default_rng(1).choice((-1.0, 1.0), size=(1000, len(flows)))
    turned = turning.split_flow((signs @ flows.reshape(len(flows), -1)).reshape(1000, *totals.shape), totals)[0]

    return float(real), float(turned.mean()), int((turned >= real).sum())


def plant(cores: Lines, letters: list[int], share: float, seed: int) -> Lines:
    rng = random.Random(seed)
    wheel = model.lay_out(Counter(core for line in cores for core in line), rng)
    at, planted = rng.randrange(len(letters) // 2), []
    for line in cores:
        if rng.random() < share:
            message = letters[at : at + len(line) - 1]
            at += len(message)
            line = model.write(message, rng.randrange(model.PLACES), wheel, rng)
        planted.append(line)

    return planted


def measure_plant_rest(cores: Lines, letters: list[int], share: float, seed: int) -> tuple[float, float, int]:
    return measure_rest(plant(cores, letters, share, seed), 40)


def measure_plant(cores: Lines, letters: list[int], share: float, seed: int) -> float:
    planted = plant(cores, letters, share, seed)

    return measure(10, planted, planted, 1)[0]


if __name__ == "__main__":
    main()
