"""
How many rings does the text want? The thirteenth model on Currier language B.

Rings are learned on every second leaf and tried on the others and on f85r1 and f66r. Wheels with one to four rings get
the same number of places in all. The price of a word is in bits; a word the rings cannot write is paid by a plain
table of which sign follows which. Planted texts show whether the number of rings can be seen: rings turned at random,
and Latin written three letters to a word, every letter on its own ring.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts OMP_NUM_THREADS=1 python3 counts_rings_from_text.py
"""

import re
import sys
import math
import argparse
import writing
from box import sources
from box.sources import corpora
from pathlib import Path
from functools import partial
from collections import Counter
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_rings_from_text as model

CLEAN = ("f85r1", "f66r")
PLACES = (48, 72, 120)
NUMBERS = (1, 2, 3, 4)
SEEDS = 4
EDGE = "|"

Words = Counter[model.Signs]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    learned, tried, clean = load_words()
    print(f"learned on {learned.total()} words, tried on {tried.total()} and on {clean.total()} read from the scan")
    with Pool(12) as pool:
        texts = {"manuscript": (learned, {"other leaves": tried, "clean pages": clean})}
        rings = {}
        for number in (2, 3):
            found = pool.map(partial(learn_one, learned, number, 72 // number), range(SEEDS))
            rings[number] = max(found, key=lambda result: result[1])[0]
            size = learned.total() + tried.total()
            planted = model.plant(rings[number], size, 5)
            half = learned.total()
            texts[f"planted, {number} rings"] = (Counter(planted[:half]), {"other half": Counter(planted[half:])})
        latin = write_latin(rings[3], learned.total() + tried.total())
        half = learned.total()
        texts["Latin, 3 letters a word"] = (Counter(latin[:half]), {"other half": Counter(latin[half:])})
        jobs = [(name, places, number, seed) for name in texts for places in PLACES for number in NUMBERS for seed in range(SEEDS)]
        found = pool.starmap(partial(learn_job, texts), jobs, chunksize=1)
    best = {}
    for (name, places, number, _), result in zip(jobs, found, strict=True):
        best[name, places, number] = max(best.get((name, places, number), result), result, key=lambda pair: pair[1])
    for name, (known, others) in texts.items():
        print(f"\n{name}: bits a word (share of words the rings write)")
        for places in PLACES:
            for title, words in others.items():
                cells = []
                for number in NUMBERS:
                    bits, share = price(words, best[name, places, number][0], known)
                    cells.append(f"{number} ring{'s' if number > 1 else ' '} {bits:5.2f} ({share:.2f})")
                print(f"  {places:3} places, {title:12} " + "   ".join(cells))
    show(best["manuscript", 72, 3][0])


def load_words() -> tuple[Words, Words, Words]:
    halves = (Counter(), Counter(), Counter())
    for page in sources.pages(language="B"):
        leaf = re.match(r"f(\d+)", page.name)
        half = 2 if page.name in CLEAN else int(leaf[1]) % 2 if leaf else 0
        halves[half].update(tuple(writing.split_signs(word.written)) for word in page.words())

    return halves


def write_latin(rings: model.Rings, count: int) -> list[model.Signs]:
    """Give the commonest letters the commonest pieces of every ring and write three letters a word."""
    letters = [letter for text in corpora.words("latin") for word in text for letter in word if letter.isalpha()]
    letters = letters[: 3 * count]
    order = [letter for letter, _ in Counter(letters).most_common()]
    tables = [dict(zip(order, ring, strict=False)) for ring in rings]
    words = [
        model.write(tuple(table[letter] for table, letter in zip(tables, letters[at : at + 3], strict=True)))
        for at in range(0, len(letters) - 2, 3)
        if all(letter in table for table, letter in zip(tables, letters[at : at + 3], strict=True))
    ]

    return [word for word in words if word]


def learn_one(words: Words, number: int, places: int, seed: int) -> tuple[model.Rings, float]:
    return model.learn(model.find_cuts(words, number), places, seed)


def learn_job(texts: dict, name: str, places: int, number: int, seed: int) -> tuple[model.Rings, float]:
    return learn_one(texts[name][0], number, places // number, seed)


def price(words: Words, rings: model.Rings, known: Words) -> tuple[float, float]:
    """Return the bits a word costs and the share of words the rings can write."""
    follow, before = Counter(), Counter()
    for word, count in known.items():
        for a, b in zip((EDGE, *word), (*word, EDGE), strict=True):
            follow[a, b] += count
            before[a] += count
    kinds = len(before) + 1
    missed = sum(count for word, count in known.items() if not model.find_ways(word, rings)) / known.total()
    missed = min(max(missed, 0.02), 0.98)
    bits = written = 0.0
    for word, count in words.items():
        plain = math.prod(
            (follow[a, b] + 0.5) / (before[a] + 0.5 * kinds) for a, b in zip((EDGE, *word), (*word, EDGE), strict=True)
        )
        by_rings = sum(model.weigh(way, rings) for way in model.find_ways(word, rings))
        bits -= count * math.log2(missed * plain + (1 - missed) * by_rings)
        written += count * (by_rings > 0)

    return bits / words.total(), written / words.total()


def show(rings: model.Rings) -> None:
    print("\nthe rings found, three with 24 places:")
    for ring in rings:
        print("  " + "  ".join(f"{''.join(piece) or '-'} {share:.2f}" for piece, share in ring.items()))


if __name__ == "__main__":
    main()
