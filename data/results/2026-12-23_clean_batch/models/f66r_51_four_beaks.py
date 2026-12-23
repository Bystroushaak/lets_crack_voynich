"""
Sixth model, for f66r.51: one beak of ring 2 sets a letter, the other three write one word.

Ring 2 carries the row of seventeen four times and a beak `v` in every quarter. The hand turns it to a letter. The next
three beaks then write the beginning, the middle and the end of the items they point at, each on its own ring. The
rings stand still against each other for a whole line. One word is one letter. The mode says which of the four copies
of the letter is used: the same quarter for the whole line, the next quarter for every word, or any.

Places are counted in signs of the row, not in degrees.
"""

import re
import sys
import random
import argparse
import numpy as np
from pathlib import Path
from itertools import product
from dataclasses import dataclass
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import wheel
import writing

ANCHORS = ("f66r.51", "f66r.54")
PAGES = ("f85r1", "f66r")
RINGS = (1, 3, 4)
ROW = 17
PLACES = 4 * ROW
MODES = ("same quarter", "next quarter", "any quarter")
MIDDLE = re.compile(r"[ktpf]|c[ktpf]h|ch|sh")

Parts = tuple[str, str, str]


@dataclass(frozen=True)
class Setting:
    """`rings` write the beginning, the middle and the end; `turns` is how far each stands turned, in places."""

    rings: tuple[int, int, int]
    turns: tuple[int, int, int]
    step: int
    first_quarter: int


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deals", type=int, default=300)
    parser.add_argument("--distinct", action="store_true", help="count a word repeated in its line once")
    args = parser.parse_args()

    lines = load_lines()
    if args.distinct:
        lines = {locus: list(dict.fromkeys(words)) for locus, words in lines.items()}
    with ProcessPoolExecutor() as pool:
        real = pool.submit(score_wheel, [lines], None)
        mixed = [
            pool.submit(score_wheel, [mix_words(lines, random.Random(seed)) for seed in range(first, first + 5)], None)
            for first in range(0, args.deals, 5)
        ]
        dealt = [pool.submit(score_wheel, [lines], seed) for seed in range(args.deals)]
        ever, (real,) = real.result()
        mixed = [score for job in mixed for score in job.result()[1]]
        dealt_ever = [job.result()[0] for job in dealt]
        dealt = [job.result()[1][0] for job in dealt]

    total = sum(len(words) for words in lines.values())
    print(f"{total} words in {len(lines)} lines; words written with the best setting for each line")
    for mode in MODES:
        print_mode(mode, real[mode], [score[mode] for score in dealt], [score[mode] for score in mixed])
    print(
        f"words some setting can write at all: {ever}; dealt wheels {mean(dealt_ever):.1f}, "
        f"{sum(count >= ever for count in dealt_ever)} of {len(dealt)} reach it"
    )

    parts = place_items(None)
    for locus in ANCHORS:
        for mode in MODES[:2]:
            show_line(locus, lines[locus], parts, mode)


def print_mode(mode: str, real: int, dealt: list[int], mixed: list[int]) -> None:
    print(
        f"  {mode:13} {real}; dealt wheels {mean(dealt):.1f} ({sum(n >= real for n in dealt)} of {len(dealt)} reach it); "
        f"words mixed between the lines of the page {mean(mixed):.1f} ({sum(n >= real for n in mixed)} of {len(mixed)})"
    )


def mean(values: list[int]) -> float:
    return sum(values) / len(values)


def load_lines() -> dict[str, list[str]]:
    lines = {locus: writing.split_words(text) for page in PAGES for locus, text in wheel.load_lines(page).items()}

    return {locus: words for locus, words in lines.items() if len(words) > 3}


def mix_words(lines: dict[str, list[str]], rng: random.Random) -> dict[str, list[str]]:
    mixed = {}
    for page in PAGES:
        loci = [locus for locus in lines if locus.startswith(f"{page}.")]
        words = [word for locus in loci for word in lines[locus]]
        rng.shuffle(words)
        rest = iter(words)
        mixed |= {locus: [next(rest) for _ in lines[locus]] for locus in loci}

    return mixed


def cut_item(signs: list[str]) -> Parts:
    """
    Cut an item before its first tall sign, bench, `ch` or `sh`, and after the run of `e` that follows.

    Without such a sign the first sign is the beginning and the rest the end; a single sign can be either.
    """
    places = [index for index, sign in enumerate(signs) if MIDDLE.fullmatch(sign)]
    if not places:
        return signs[0], "", "".join(signs[1:]) or signs[0]

    start = end = places[0]
    while end < len(signs) and MIDDLE.fullmatch(signs[end]):
        end += 1
    while end < len(signs) and signs[end] == "e":
        end += 1

    return "".join(signs[:start]), "".join(signs[start:end]), "".join(signs[end:])


def place_items(seed: int | None) -> dict[int, list[Parts]]:
    """Say for every ring and every place of the row which item stands there; with a seed the items are dealt."""
    rng = random.Random(seed)
    row = [item.start + (item.end - item.start) % 360 / 2 for item in wheel.load_items(2)]
    placed = {}
    for ring in RINGS:
        items = wheel.load_items(ring)
        texts = {item.place: [] for item in items}
        for sign in wheel.load_signs(ring):
            texts[sign.item].append(sign.text)
        parts = [cut_item(texts[item.place]) for item in items]
        nearest = [min(range(len(items)), key=lambda index: measure_gap(items[index], angle)) for angle in row]
        if seed is not None:
            parts = deal_same_lengths(parts, [len(texts[item.place]) for item in items], rng)
        placed[ring] = [parts[index] for index in nearest]

    return placed


def deal_same_lengths(parts: list[Parts], lengths: list[int], rng: random.Random) -> list[Parts]:
    """Deal the items only among places of items with as many signs: a long item covers more places of the row."""
    dealt = list(parts)
    for length in set(lengths):
        places = [index for index, here in enumerate(lengths) if here == length]
        for place, source in zip(places, rng.sample(places, len(places)), strict=True):
            dealt[place] = parts[source]

    return dealt


def measure_gap(item: wheel.Item, angle: float) -> float:
    return 0 if item.contains(angle) else min((item.start - angle) % 360, (angle - item.end) % 360)


def write(letters: list[int], setting: Setting, parts: dict[int, list[Parts]], mode: str) -> list[str]:
    return [
        write_word(letter, find_quarter(setting, index, mode), setting, parts) for index, letter in enumerate(letters)
    ]


def find_quarter(setting: Setting, index: int, mode: str) -> int:
    return (setting.first_quarter + (index if mode == "next quarter" else 0)) % 4


def write_word(letter: int, quarter: int, setting: Setting, parts: dict[int, list[Parts]]) -> str:
    place = quarter * ROW + letter

    return "".join(
        parts[ring][(place + turn + setting.step * ROW * part) % PLACES][part]
        for part, (ring, turn) in enumerate(zip(setting.rings, setting.turns, strict=True))
    )


def read(words: list[str], setting: Setting, parts: dict[int, list[Parts]], mode: str) -> list[int]:
    """
    Read the letters back.

    Raises:
        ValueError: When a word is written by no letter, or by several.
    """
    letters = []
    for index, word in enumerate(words):
        quarter = find_quarter(setting, index, mode)
        possible = [letter for letter in range(ROW) if write_word(letter, quarter, setting, parts) == word]
        if len(possible) != 1:
            raise ValueError(f"{word} is written by {len(possible)} letters")
        letters.append(possible[0])

    return letters


class Tables:
    """
    Tables of the settings that write a word, for one wheel, one choice of rings and one direction.

    A table is quarter x turn of the middle ring x turn of the end ring, against the ring of the beginning.
    """

    def __init__(self, parts: dict[int, list[Parts]], rings: tuple[int, int, int], step: int) -> None:
        self.rings = rings
        self.beginnings = find_places(parts[rings[0]], 0)
        self.middles = turn_ring(find_places(parts[rings[1]], 1), step * ROW)
        self.ends = turn_ring(find_places(parts[rings[2]], 2), 2 * step * ROW)

    def find(self, word: str) -> np.ndarray | None:
        found = np.zeros((4, PLACES, PLACES), dtype=bool)
        for first in range(len(word) + 1):
            if word[:first] not in self.beginnings:
                continue

            for second in range(first, len(word) + 1):
                middle, end = self.middles.get(word[first:second]), self.ends.get(word[second:])
                if middle is None or end is None:
                    continue

                for place in np.flatnonzero(self.beginnings[word[:first]]):
                    found[place // ROW][middle[place]] |= end[place]

        found = limit_turns(found, self.rings)

        return found if found.any() else None


def find_places(ring: list[Parts], part: int) -> dict[str, np.ndarray]:
    """Say for every piece in which places of the row it stands."""
    texts = np.array([item[part] for item in ring])

    return {text: texts == text for text in set(texts.tolist())}


def turn_ring(pieces: dict[str, np.ndarray], offset: int) -> dict[str, np.ndarray]:
    """For every piece a table place x turn: does the piece stand under the beak?"""
    places = np.arange(PLACES)

    return {text: mask[(places[:, None] + places[None] + offset) % PLACES] for text, mask in pieces.items()}


def limit_turns(found: np.ndarray, rings: tuple[int, int, int]) -> np.ndarray:
    """Two parts written from the same ring cannot be turned against each other."""
    turns = np.arange(PLACES)
    allowed = np.ones((PLACES, PLACES), dtype=bool)
    if rings[0] == rings[1]:
        allowed &= (turns == 0)[:, None]
    if rings[0] == rings[2]:
        allowed &= (turns == 0)[None]
    if rings[1] == rings[2]:
        allowed &= turns[:, None] == turns[None]

    return found & allowed


def score_line(tables: list[np.ndarray | None], mode: str) -> tuple[int, tuple[int, int, int]]:
    """Return the most words one setting writes, and that setting as quarter and two turns."""
    votes = np.zeros((4, PLACES, PLACES), dtype=np.int16)
    for index, table in enumerate(tables):
        if table is None:
            continue
        if mode == "same quarter":
            votes += table
        elif mode == "next quarter":
            votes += np.roll(table, -index, axis=0)
        else:
            votes += table.any(axis=0)
    best = np.unravel_index(votes.argmax(), votes.shape)

    return int(votes[best]), tuple(int(value) for value in best)


def score_wheel(texts: list[dict[str, list[str]]], seed: int | None) -> tuple[int, list[dict[str, int]]]:
    """Return how many words of the first text the wheel can write at all, and the scores of every text by mode."""
    parts = place_items(seed)
    best = [{(mode, locus): 0 for mode in MODES for locus in lines} for lines in texts]
    words = [word for line in texts[0].values() for word in line]
    writable = set()
    for rings, step in product(product(RINGS, repeat=3), (1, -1)):
        tables = Tables(parts, rings, step)
        found = {word: tables.find(word) for word in set(words)}
        writable |= {word for word, table in found.items() if table is not None}
        for lines, scores in zip(texts, best, strict=True):
            for (mode, locus), score in scores.items():
                scores[mode, locus] = max(score, score_line([found[word] for word in lines[locus]], mode)[0])

    totals = [
        {mode: sum(scores[mode, locus] for locus in lines) for mode in MODES}
        for lines, scores in zip(texts, best, strict=True)
    ]

    return sum(word in writable for word in words), totals


def show_line(locus: str, words: list[str], parts: dict[int, list[Parts]], mode: str) -> None:
    best = (-1, None)
    for rings, step in product(product(RINGS, repeat=3), (1, -1)):
        tables = Tables(parts, rings, step)
        score, (quarter, middle, end) = score_line([tables.find(word) for word in words], mode)
        best = max(best, (score, Setting(rings, (0, middle, end), step, quarter)), key=lambda option: option[0])
    score, setting = best

    shown = []
    for index, word in enumerate(words):
        quarter = find_quarter(setting, index, mode)
        letters = [letter + 1 for letter in range(ROW) if write_word(letter, quarter, setting, parts) == word]
        shown.append(f"{word}={'/'.join(map(str, letters))}" if letters else f"[{word}]")
    print(f"\n{locus}, {mode}: {score} of {len(words)}; {setting}\n  {' '.join(shown)}")


if __name__ == "__main__":
    main()
