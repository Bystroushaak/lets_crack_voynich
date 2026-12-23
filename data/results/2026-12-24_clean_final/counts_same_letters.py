"""
Are the cores after `-y` and after `-n` the same letters counted from two places? Language B, neighbours in a line.

If the ending of a word shows where the wheel was left and the next core is a letter of the scribe's cleartext counted
from there, the letters are equally common after every ending and only fall on other cores. No core can then stand after
an ending much more often than the commonest letter asks: 17 times its share, about twice the usual for Latin. Usual is
what the same lines give with their words dealt again. An uncertain space may lie inside a word (`s,aiin`), so lines are
also counted cut at such spaces, with the pieces shorter than three words left out.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts OMP_NUM_THREADS=1 python3 counts_same_letters.py
"""

import sys
import random
import argparse
import numpy as np
import writing
from box import sources
from pathlib import Path
from functools import partial
from collections import Counter
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import core_as_move as model
from counts_core_as_move import load_letters

ENDINGS = 10
CORES = 40
PLANTS = 24
DEALS = 40
LEAST = 8
UNCERTAIN = ","

Lines = list[list[str]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()

    letters = load_letters()
    shares = np.sort(np.bincount(letters, minlength=18)[1:] / len(letters))[::-1]
    print("Latin, times the usual: " + " ".join(f"{17 * share:.2f}" for share in shares))
    with Pool(12) as pool:
        for reading in ("remotefox", "it"):
            for sure in (False, True):
                cores = load_cores(reading, sure)
                print(f"\nreading {reading}{', certain spaces only' if sure else ''}: {sum(map(len, cores))} words")
                spreads = show(cores)
                if reading == "it":
                    continue
                for in_a_row in (False, True):
                    found = pool.map(partial(judge_plant, cores, letters, in_a_row), range(PLANTS))
                    plants = np.array([f[2] for f in found])
                    name = "side by side" if in_a_row else "anywhere"
                    print(f"  Latin planted, places of an ending {name}: largest sure ratio up to {max(f[0] for f in found):.2f}")
                    print(f"    unevenness, mean {' '.join(f'{v:.2f}' for v in plants.mean(0))}")
                    print(f"    unevenness, most {' '.join(f'{v:.2f}' for v in plants.max(0))}")
                    print(f"    manuscript       {' '.join(f'{v:.2f}' for v in spreads)}")


def load_cores(reading: str, sure: bool) -> Lines:
    lines = []
    for page in sources.pages(reading, language="B"):
        for paragraph in page.paragraphs:
            for line in paragraph[1:]:
                parts = [[]]
                for word in line:
                    if sure and word.before == UNCERTAIN:
                        parts.append([])
                    parts[-1].append(model.split_front(word.written)[1])
                lines += [part for part in parts if len(part) > 2]

    return lines


def show(cores: Lines) -> np.ndarray:
    bound = find_bound()
    endings, kinds, seen, usual, spreads = count(cores)
    print("  ending, words before, unevenness of the next core, cores most above and below the usual (seen/usual)")
    for i, ending in enumerate(endings):
        ratio = seen[i] / np.maximum(usual[i], 1e-9)
        known = np.flatnonzero(usual[i] >= LEAST)
        order = known[np.argsort(-ratio[known])]
        cells = [f"{kinds[k]} {ratio[k]:.1f} ({seen[i, k]:.0f}/{usual[i, k]:.0f})" for k in [*order[:4], *order[-2:]]]
        print(f"    -{ending:5} {seen[i].sum():5.0f}  {spreads[i]:5.2f}  {'  '.join(cells)}")
    above = find_above(seen, usual, bound)
    pairs = [f"-{endings[i]} {kinds[k]} {seen[i, k] / usual[i, k]:.1f}" for i, k in zip(*np.nonzero(above), strict=True)]
    print(f"  surely above {bound:.2f} times the usual: {len(pairs)}: {', '.join(pairs)}")

    return spreads


def find_bound() -> float:
    letters = load_letters()

    return 17 * max(Counter(letters).values()) / len(letters)


def count(cores: Lines) -> tuple[list[str], list[str], np.ndarray, np.ndarray, np.ndarray]:
    """Return endings, cores, what is seen and usual for each pair, and the unevenness from two halves of the lines."""
    ends = {core: writing.split_signs(core)[-1] for line in cores for core in line}
    endings = [e for e, _ in Counter(ends[c] for line in cores for c in line[:-1]).most_common(ENDINGS)]
    kinds = [k for k, _ in Counter(c for line in cores for c in line).most_common(CORES)]
    row, column = {e: i for i, e in enumerate(endings)}, {k: i for i, k in enumerate(kinds)}
    rng = random.Random(1)
    seen, usual = np.zeros((2, ENDINGS, CORES)), np.zeros((2, ENDINGS, CORES))
    for number, line in enumerate(cores):
        add(seen[number % 2], line, ends, row, column, 1)
        for _ in range(DEALS):
            add(usual[number % 2], rng.sample(line, len(line)), ends, row, column, 1 / DEALS)
    apart = seen / np.maximum(usual, 1e-9) - 1
    known = (usual >= LEAST / 2).all(0)
    weights = usual.sum(0) * known
    spreads = (weights * apart[0] * apart[1]).sum(1) / np.maximum(weights.sum(1), 1e-9)

    return endings, kinds, seen.sum(0), usual.sum(0), spreads


def add(table: np.ndarray, line: list[str], ends: dict, row: dict, column: dict, weight: float) -> None:
    for left, right in zip(line, line[1:], strict=False):
        if ends[left] in row and right in column:
            table[row[ends[left]], column[right]] += weight


def find_above(seen: np.ndarray, usual: np.ndarray, bound: float) -> np.ndarray:
    """Tell the pairs that stay above the bound with three standard deviations taken off."""
    return (usual >= LEAST) & (seen - 3 * np.sqrt(np.maximum(seen, 1)) > bound * usual)


def judge_plant(cores: Lines, letters: list[int], in_a_row: bool, seed: int) -> tuple[float, int, np.ndarray]:
    rng = random.Random(seed)
    ends = {core: writing.split_signs(core)[-1] for line in cores for core in line}
    wheel = model.lay_out(Counter(core for line in cores for core in line), rng, endings=ends, in_a_row=in_a_row)
    at, planted = rng.randrange(len(letters) // 2), []
    for line in cores:
        message = letters[at : at + len(line) - 1]
        at += len(message)
        planted.append(model.write(message, rng.randrange(model.PLACES), wheel, rng))
    _, _, seen, usual, spreads = count(planted)
    sure = np.where(usual >= LEAST, (seen - 3 * np.sqrt(np.maximum(seen, 1))) / np.maximum(usual, 1e-9), 0)

    return float(sure.max()), int(find_above(seen, usual, find_bound()).sum()), spreads


if __name__ == "__main__":
    main()
