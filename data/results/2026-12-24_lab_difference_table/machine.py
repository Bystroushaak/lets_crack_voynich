"""
Difference table: is the letter of a word the turn between the place of its front and the place of its rest?

Question: no unit longer than the word holds the pairing of a front with a rest (page, paragraph, line). If the word
itself names the turn, the front is a place of one disc, the rest a place of the other, and the letter is the
difference of the two places in the row of seventeen. Does the table of fronts against rests of language B have that
shape?

Machine: every front has a class 0 to 16, every rest has a class 0 to 16. The writer takes any front, adds the letter
to its class and writes a rest of the class that comes out; the reader subtracts the class of the front from the
class of the rest. The classes are not taken from f57v, they are learned from the text.

Measure: the classes and the letter frequencies are fitted on one half of the pages; counted is how much better the
fitted machine foretells the rest of a word from its front on the other half than the frequencies of the rests alone
(bits per word, both halves in turn). Three machines with the same freedom of classes are fitted by the same code:
`cyclic` (the difference), `latin` (a random Latin square in place of the subtraction, seventeen letters as well) and
`block` (a free table of 17 by 17 classes, which holds the other two as special cases).

Beside it, without fitting halves: the bits a front tells about the rest among the words of the eight most frequent
fronts, and how many classes the machine fitted on all words gives those eight (a difference machine has them at
different places); and for neighbouring words of a line the tie over the cut inside the word against the ties over
the space.

Null: the same count with the rests dealt among the words.

Control: two planted texts in the fronts of language B: one written by the difference machine from Latin letters,
one written from a free table of classes with no difference in it.

What is merged or left out: a word is cut after its first gallows (`k t p f`); words without one, and the first and
last word of a line, are left out; fronts and rests seen fewer than five times in the fitted half are left out.

Run from the repository root. The full run takes about 15 minutes, over the 90 s of the lab; a short one:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_difference_table/machine.py --restarts 2 --plant-texts 2 --plant-restarts 2
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import importlib.util
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from collections.abc import Callable

import numpy
from scipy.special import xlogy

# the cut of a word and the loading of language B are the ones of the rigid line machine, the run beside this one
RIGID_LINE = Path(__file__).resolve().parent.parent / "2026-12-24_lab_rigid_line" / "machine.py"
spec = importlib.util.spec_from_file_location("rigid_line", RIGID_LINE)
rigid_line = importlib.util.module_from_spec(spec)
sys.modules["rigid_line"] = rigid_line
spec.loader.exec_module(rigid_line)

CLASSES = 17
SWEEPS = 40
DRAWN_SWEEPS = 15
MINIMUM = 5
SMOOTH = 0.5
LUMP = 30
BLOCK_SPREAD = 4.0
KINDS = ("cyclic", "latin", "block")
TABLE_WEIGHTS = (1.0, 3.0, 10.0, 30.0, 100.0)
READINGS = ("remotefox", "it")
ANCHOR = "f66r.51"
PLANTS = ("difference", "free table")
TOP = 8


def main() -> None:
    parser = argparse.ArgumentParser(description="Difference table of fronts and rests.")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--restarts", type=int, default=20)
    parser.add_argument("--plant-texts", type=int, default=20)
    parser.add_argument("--plant-restarts", type=int, default=10)
    parser.add_argument("--links-only", action="store_true")
    args = parser.parse_args()
    if args.links_only:
        show_links(args.seed)
        return

    book = rigid_line.load_book("remotefox")
    words = words_of(book)
    show_machine(book, words, args.seed, args.restarts)
    show_frequent_fronts(words, args.seed, args.restarts, args.plant_texts, args.plant_restarts)
    show_links(args.seed)
    show_text(args.seed, args.restarts)
    show_plants(words, args.seed, args.plant_texts, args.plant_restarts)


def show_machine(book: rigid_line.Book, words: Words, seed: int, restarts: int) -> None:
    """
    Fit the difference machine on all counted words, write letters with it, read them back, read the anchor.
    """
    rng = numpy.random.default_rng(seed)
    counts, front_at, rest_at = table_of_counts(words, numpy.ones(len(words.fronts), dtype=bool))
    fitted = fit(counts, "cyclic", rng, restarts)
    members = [numpy.nonzero(fitted.rest_class == number)[0] for number in range(CLASSES)]
    rest_totals = counts.sum(axis=0)
    front_totals = counts.sum(axis=1)

    used = set(fitted.front_class.tolist())
    writable = [
        letter for letter in range(CLASSES) if any(len(members[(number + letter) % CLASSES]) for number in used)
    ]
    letters = [int(letter) for letter in rng.choice(writable, 200)]
    written = []
    for letter in letters:
        able = numpy.array([len(members[(number + letter) % CLASSES]) > 0 for number in fitted.front_class])
        front = int(rng.choice(len(front_totals), p=front_totals * able / (front_totals * able).sum()))
        options = members[(fitted.front_class[front] + letter) % CLASSES]
        written.append((front, int(rng.choice(options, p=rest_totals[options] / rest_totals[options].sum()))))

    read = [int((fitted.rest_class[rest] - fitted.front_class[front]) % CLASSES) for front, rest in written]
    assert read == letters

    front_names = {int(index): book.front_names[code] for code, index in enumerate(front_at) if index >= 0}
    rest_names = {int(index): book.rest_names[code] for code, index in enumerate(rest_at) if index >= 0}
    sample = " ".join(front_names[front] + rest_names[rest].replace("-", "") for front, rest in written[:8])
    print(
        f"Machine fitted on all {int(counts.sum())} counted words ({counts.shape[0]} fronts, {counts.shape[1]} rests)."
    )
    print(f"  It can write {len(writable)} of {CLASSES} letters; 200 of them written and read back.")
    print(f"  Letters {letters[:8]} -> {sample}")
    order = numpy.argsort(-front_totals)[:8]
    print(
        "  classes of the frequent fronts: "
        + ", ".join(f"{front_names[int(i)]} {fitted.front_class[i]}" for i in order)
    )

    line = book.loci.index(ANCHOR)
    cells = []
    for word in book.counted[line]:
        front = front_at[book.fronts[word]]
        rest = rest_at[book.rests[word]]
        name = f"{book.front_names[book.fronts[word]]}|{book.rest_names[book.rests[word]]}"
        letter = "?" if front < 0 or rest < 0 else str((fitted.rest_class[rest] - fitted.front_class[front]) % CLASSES)
        cells.append(f"{name}={letter}")

    print(f"  {ANCHOR} read by these classes: " + " ".join(cells))
    print()


def show_text(seed: int, restarts: int) -> None:
    print("Language B. Bits per word by which the rest is foretold from the front on the other half of the pages,")
    print("above the frequencies of the rests alone. `table` = the counted table of the fitted half, smoothed.")
    print(
        "  text                 words read   front-rest   cyclic    latin     block     table    cyclic-latin  cyclic-block"
    )
    for reading in READINGS:
        words = words_of(rigid_line.load_book(reading))
        print_row(
            reading, dependence(words, random.Random(seed)), score(words, numpy.random.default_rng(seed), restarts)
        )
        dealt = deal_rests(words, numpy.random.default_rng(seed + 1))
        print_row(
            f"{reading}, rests dealt",
            dependence(dealt, random.Random(seed)),
            score(dealt, numpy.random.default_rng(seed), restarts),
        )

    print()


def show_plants(words: Words, seed: int, texts: int, restarts: int) -> None:
    latin = numpy.array(rigid_line.latin_letters())
    print(f"Control: {texts} planted texts of each kind in the fronts of language B, means, lowest and highest.")
    print(
        "  text                 words read   front-rest   cyclic    latin     block     table    cyclic-latin  cyclic-block"
    )
    for kind in PLANTS:
        rows = []
        tied = []
        for number in range(texts):
            rng = numpy.random.default_rng([seed, number, PLANTS.index(kind)])
            text = planted(words, kind, latin, rng)
            tied.append(dependence(text, random.Random(number)))
            rows.append(score(text, rng, restarts))

        mean = Gains(*(float(numpy.mean([getattr(row, name) for row in rows])) for name in Gains.__dataclass_fields__))
        print_row(f"planted {kind}", sum(tied) / len(tied), mean)
        against_latin = [row.cyclic - row.latin for row in rows]
        against_block = [row.cyclic - row.block for row in rows]
        print(
            f"    cyclic-latin {min(against_latin):+.4f} to {max(against_latin):+.4f}, cyclic-block {min(against_block):+.4f} to {max(against_block):+.4f}"
        )

    print()


def show_frequent_fronts(words: Words, seed: int, restarts: int, texts: int, plant_restarts: int) -> None:
    latin = numpy.array(rigid_line.latin_letters())
    print(f"The {TOP} most frequent fronts: bits the front tells about the rest among their words, and how many")
    print("classes the difference machine fitted on all counted words gives them.")
    print("  text                 words    front-rest          classes")
    for reading in READINGS:
        text = words_of(rigid_line.load_book(reading))
        count, tied, classes = frequent_fronts(text, numpy.random.default_rng(seed), restarts)
        print(f"  {reading:20s} {count:6d}   {tied:.3f}               {len(set(classes))}  {classes}")

    for kind in PLANTS:
        rows = []
        for number in range(texts):
            rng = numpy.random.default_rng([seed, number, PLANTS.index(kind)])
            rows.append(frequent_fronts(planted(words, kind, latin, rng), rng, plant_restarts))

        tied = [row[1] for row in rows]
        classes = [len(set(row[2])) for row in rows]
        print(
            f"  planted {kind:12s} {rows[0][0]:6d}   {sum(tied) / len(tied):.3f} ({min(tied):.3f} to {max(tied):.3f})   "
            f"{sum(classes) / len(classes):.1f} ({min(classes)} to {max(classes)}), {texts} texts"
        )

    print()


def frequent_fronts(words: Words, rng: numpy.random.Generator, restarts: int) -> tuple[int, float, list[int]]:
    """
    Words of the TOP most frequent fronts, bits their front tells about the rest, their fitted classes.
    """
    counts, front_at, _ = table_of_counts(words, numpy.ones(len(words.fronts), dtype=bool))
    order = numpy.argsort(-counts.sum(axis=1))[:TOP]
    fitted = fit(counts, "cyclic", rng, restarts)
    among = numpy.isin(front_at[words.fronts], order)
    top = Words(words.fronts[among], words.rests[among], words.half[among])

    return int(among.sum()), dependence(top, random.Random(0)), fitted.front_class[order].tolist()


def show_links(seed: int) -> None:
    """
    Neighbouring counted words of a line: the tie over the cut inside the word against the ties over the space.

    For the frequent fronts the front is also taken without its `q`, and as `q` or no `q` alone: after `-y` a `q`
    follows more often, a seam that is known.
    """
    print("Neighbouring counted words of a line: bits one piece tells about another (above the same count dealt).")
    print(
        "  text        fronts                       pairs   front|rest inside   rest > next front   front > next front   rest > next rest"
    )
    for reading in READINGS:
        book = rigid_line.load_book(reading)
        pairs = [(first, first + 1) for counted in book.counted for first in counted[:-1] if first + 1 in counted]
        codes, totals = numpy.unique(book.fronts[book.fronts >= 0], return_counts=True)
        top = set(codes[numpy.argsort(-totals)[:TOP]].tolist())
        frequent = [
            (first, second) for first, second in pairs if book.fronts[first] in top and book.fronts[second] in top
        ]
        for label, top_only, view in front_views(book.front_names):
            chosen = frequent if top_only else pairs
            first = numpy.array([pair[0] for pair in chosen])
            second = numpy.array([pair[1] for pair in chosen])
            own = numpy.array([view(int(code)) for code in book.fronts[first]])
            following = numpy.array([view(int(code)) for code in book.fronts[second]])
            ties = (
                tie(own, book.rests[first], seed),
                tie(book.rests[first], following, seed),
                tie(own, following, seed),
                tie(book.rests[first], book.rests[second], seed),
            )
            print(
                f"  {reading:10s}  {label:26s} {len(chosen):6d}   "
                + "               ".join(f"{value:.3f}" for value in ties)
            )

    print()


def front_views(names: list[str]) -> tuple[tuple[str, bool, Callable[[int], int]], ...]:
    """
    Ways to look at a front code: as written, without its `q`, and as `q` or no `q` alone.

    Returns:
        Label, whether only pairs of frequent fronts are taken, and the view of a front code.
    """
    bare: dict[str, int] = {}

    def as_written(code: int) -> int:
        return code

    def without_q(code: int) -> int:
        return bare.setdefault(names[code].removeprefix("q"), len(bare))

    def only_q(code: int) -> int:
        return int(names[code].startswith("q"))

    return (
        ("all", False, as_written),
        (f"both in top {TOP}", True, as_written),
        (f"top {TOP}, q taken off", True, without_q),
        (f"top {TOP}, only q or not", True, only_q),
    )


def tie(left: numpy.ndarray, right: numpy.ndarray, seed: int) -> float:
    return dependence(Words(left, right, numpy.zeros(len(left), dtype=int)), random.Random(seed))


def print_row(label: str, tied: float, gains: Gains) -> None:
    print(
        f"  {label:20s} {gains.read:8.0f}     {tied:.3f}       {gains.cyclic:+.4f}   {gains.latin:+.4f}   {gains.block:+.4f}   "
        f"{gains.table:+.4f}   {gains.cyclic - gains.latin:+.4f}       {gains.cyclic - gains.block:+.4f}"
    )


def score(words: Words, rng: numpy.random.Generator, restarts: int) -> Gains:
    """
    Fit on one half of the pages, foretell the rests of the other half, both ways; gains weighted by words read.
    """
    totals = dict.fromkeys((*KINDS, "table"), 0.0)
    read = 0
    for half in (0, 1):
        counts, front_at, rest_at = table_of_counts(words, words.half == half)
        fronts = front_at[words.fronts]
        rests = rest_at[words.rests]
        other = (words.half != half) & (fronts >= 0) & (rests >= 0)
        fronts = fronts[other]
        rests = rests[other]
        for kind in KINDS:
            totals[kind] += float(gain(fit(counts, kind, rng, restarts), counts, fronts, rests).sum())

        totals["table"] += max(float(table_gain(counts, fronts, rests, weight).sum()) for weight in TABLE_WEIGHTS)
        read += len(fronts)

    return Gains(totals["cyclic"] / read, totals["latin"] / read, totals["block"] / read, totals["table"] / read, read)


def gain(fitted: Fit, counts: numpy.ndarray, fronts: numpy.ndarray, rests: numpy.ndarray) -> numpy.ndarray:
    """
    Bits by which the fitted machine foretells each rest better than the frequencies of the rests alone.
    """
    rest_totals = counts.sum(axis=0)
    sizes = numpy.bincount(fitted.rest_class, weights=rest_totals, minlength=CLASSES)
    members = numpy.bincount(fitted.rest_class, minlength=CLASSES)
    share = (rest_totals + SMOOTH) / (sizes[fitted.rest_class] + SMOOTH * members[fitted.rest_class])
    machine = numpy.log2(fitted.table[fitted.front_class[fronts], fitted.rest_class[rests]]) + numpy.log2(share[rests])

    return machine - numpy.log2(alone(counts))[rests]


def table_gain(counts: numpy.ndarray, fronts: numpy.ndarray, rests: numpy.ndarray, weight: float) -> numpy.ndarray:
    frequencies = alone(counts)
    told = (counts[fronts, rests] + weight * frequencies[rests]) / (counts.sum(axis=1)[fronts] + weight)

    return numpy.log2(told) - numpy.log2(frequencies)[rests]


def alone(counts: numpy.ndarray) -> numpy.ndarray:
    rest_totals = counts.sum(axis=0)

    return (rest_totals + SMOOTH) / (rest_totals.sum() + SMOOTH * len(rest_totals))


def fit(counts: numpy.ndarray, kind: str, rng: numpy.random.Generator, restarts: int) -> Fit:
    """
    Classes of fronts and rests with the highest likelihood found in `restarts` climbs from random classes.

    A `latin` fit takes a new random square for every climb.
    """
    best = None
    for _ in range(restarts):
        found = climb(counts, square_of(kind, rng), rng)
        if best is None or found.likelihood > best.likelihood:
            best = found

    return best


def climb(counts: numpy.ndarray, square: numpy.ndarray | None, rng: numpy.random.Generator) -> Fit:
    """
    One climb from random classes: pieces are taken out and put back one at a time.

    The first sweeps draw the new class by its likelihood, the later ones take the best class until nothing moves.
    """
    search = Search(counts, square, rng)
    for _ in range(DRAWN_SWEEPS):
        search.sweep(drawn=True)

    for _ in range(SWEEPS):
        if not search.sweep(drawn=False):
            break

    table = table_of(search.classes, square)
    likelihood = likelihood_of(counts, search.front_class, search.rest_class, table)

    return Fit(search.front_class.copy(), search.rest_class.copy(), table, likelihood)


def table_of(class_counts: numpy.ndarray, square: numpy.ndarray | None) -> numpy.ndarray:
    """
    Chance of a rest class after a front class: free rows for `block`, one row of letters laid by the square else.
    """
    if square is None:
        rows = class_counts + SMOOTH
        return rows / rows.sum(axis=1, keepdims=True)

    letters = numpy.bincount(square.ravel(), weights=class_counts.ravel(), minlength=CLASSES) + SMOOTH

    return (letters / letters.sum())[square]


def likelihood_of(
    counts: numpy.ndarray, front_class: numpy.ndarray, rest_class: numpy.ndarray, table: numpy.ndarray
) -> float:
    eye = numpy.eye(CLASSES)
    rest_totals = counts.sum(axis=0)
    sizes = numpy.bincount(rest_class, weights=rest_totals, minlength=CLASSES)
    classes = (eye[front_class].T @ counts @ eye[rest_class] * numpy.log(table)).sum()

    return float(classes + (rest_totals * numpy.log(rest_totals / sizes[rest_class])).sum())


def square_of(kind: str, rng: numpy.random.Generator) -> numpy.ndarray | None:
    if kind == "block":
        return None

    if kind == "cyclic":
        return (numpy.arange(CLASSES)[None, :] - numpy.arange(CLASSES)[:, None]) % CLASSES

    return random_latin_square(random.Random(int(rng.integers(2**32))))


def random_latin_square(rng: random.Random) -> numpy.ndarray:
    """
    A Latin square filled row by row, each row a random matching of columns to the symbols they still lack.
    """
    square = numpy.zeros((CLASSES, CLASSES), dtype=int)
    free = [set(range(CLASSES)) for _ in range(CLASSES)]
    for row in range(CLASSES):
        for column, symbol in random_matching(free, rng).items():
            square[row, column] = symbol
            free[column].discard(symbol)

    return square


def random_matching(free: list[set[int]], rng: random.Random) -> dict[int, int]:
    column_of: dict[int, int] = {}

    def place(column: int, seen: set[int]) -> bool:
        options = sorted(free[column])
        rng.shuffle(options)
        for symbol in options:
            if symbol in seen:
                continue

            seen.add(symbol)
            if symbol not in column_of or place(column_of[symbol], seen):
                column_of[symbol] = column
                return True

        return False

    columns = list(range(CLASSES))
    rng.shuffle(columns)
    for column in columns:
        if not place(column, set()):
            raise ValueError("no matching for a row of the Latin square")

    return {column: symbol for symbol, column in column_of.items()}


def planted(words: Words, kind: str, latin: numpy.ndarray, rng: numpy.random.Generator) -> Words:
    """
    The fronts of the book with rests written by a machine with random classes.

    `difference`: the class of the rest is the class of the front plus a Latin letter. `free table`: every front
    class has its own random chances of the rest classes.
    """
    codes, totals = numpy.unique(words.rests, return_counts=True)
    front_class = rng.integers(0, CLASSES, int(words.fronts.max()) + 1)
    rest_class = rng.integers(0, CLASSES, len(codes))
    if kind == "difference":
        start = int(rng.integers(len(latin)))
        letters = latin[(start + numpy.arange(len(words.fronts))) % len(latin)]
        wanted = (front_class[words.fronts] + letters) % CLASSES
    else:
        rows = rng.dirichlet(numpy.full(CLASSES, BLOCK_SPREAD), CLASSES)
        wanted = numpy.zeros(len(words.fronts), dtype=int)
        for number in range(CLASSES):
            here = front_class[words.fronts] == number
            wanted[here] = rng.choice(CLASSES, int(here.sum()), p=rows[number])

    rests = numpy.zeros(len(words.fronts), dtype=int)
    for number in range(CLASSES):
        here = wanted == number
        options = numpy.nonzero(rest_class == number)[0]
        rests[here] = codes[rng.choice(options, int(here.sum()), p=totals[options] / totals[options].sum())]

    return Words(words.fronts, rests, words.half)


def deal_rests(words: Words, rng: numpy.random.Generator) -> Words:
    return Words(words.fronts, rng.permutation(words.rests), words.half)


def dependence(words: Words, rng: random.Random) -> float:
    """
    Bits a front tells about the rest above the same count with the rests dealt (pieces under 30 lumped).
    """
    pairs = list(zip(words.fronts.tolist(), words.rests.tolist()))
    rests = [rest for _, rest in pairs]
    dealt = []
    for _ in range(10):
        rng.shuffle(rests)
        dealt.append(information([(front, rest) for (front, _), rest in zip(pairs, rests)]))

    return information(pairs) - sum(dealt) / len(dealt)


def information(pairs: list[tuple[int, int]]) -> float:
    fronts = Counter(front for front, _ in pairs)
    rests = Counter(rest for _, rest in pairs)
    lumped = [(front if fronts[front] >= LUMP else -1, rest if rests[rest] >= LUMP else -1) for front, rest in pairs]
    joint = Counter(lumped)
    left = Counter(front for front, _ in lumped)
    right = Counter(rest for _, rest in lumped)
    total = len(lumped)

    return sum(
        count / total * math.log2(count * total / (left[front] * right[rest])) for (front, rest), count in joint.items()
    )


def table_of_counts(words: Words, fitted: numpy.ndarray) -> tuple[numpy.ndarray, numpy.ndarray, numpy.ndarray]:
    """
    Counts of front against rest among the fitted words, pieces seen fewer than MINIMUM times left out.

    Returns:
        The table, and for every front code and rest code its row and column in it (-1 when left out).
    """
    front_at = kept(words.fronts[fitted], int(words.fronts.max()) + 1)
    rest_at = kept(words.rests[fitted], int(words.rests.max()) + 1)
    while True:
        rows = front_at[words.fronts[fitted]]
        columns = rest_at[words.rests[fitted]]
        known = (rows >= 0) & (columns >= 0)
        counts = numpy.zeros((int(front_at.max()) + 1, int(rest_at.max()) + 1))
        numpy.add.at(counts, (rows[known], columns[known]), 1)
        full_rows = counts.sum(axis=1) > 0
        full_columns = counts.sum(axis=0) > 0
        if full_rows.all() and full_columns.all():
            return counts, front_at, rest_at

        front_at = renumbered(front_at, full_rows)
        rest_at = renumbered(rest_at, full_columns)


def kept(codes: numpy.ndarray, size: int) -> numpy.ndarray:
    seen = numpy.bincount(codes, minlength=size)
    place = numpy.full(size, -1)
    place[seen >= MINIMUM] = numpy.arange(int((seen >= MINIMUM).sum()))

    return place


def renumbered(place: numpy.ndarray, full: numpy.ndarray) -> numpy.ndarray:
    new = numpy.full(len(full), -1)
    new[full] = numpy.arange(int(full.sum()))

    return numpy.where(place >= 0, new[numpy.maximum(place, 0)], -1)


def words_of(book: rigid_line.Book) -> Words:
    """
    The counted words of the book, with the half of the pages (alternating in the order of the book) of each.
    """
    pages: dict[str, int] = {}
    fronts = []
    rests = []
    half = []
    for locus, counted in zip(book.loci, book.counted):
        page = pages.setdefault(locus.split(".")[0], len(pages))
        for word in counted:
            fronts.append(int(book.fronts[word]))
            rests.append(int(book.rests[word]))
            half.append(page % 2)

    return Words(numpy.array(fronts), numpy.array(rests), numpy.array(half))


class Search:
    """
    Classes of fronts and rests during one climb, with the counts that make one move cheap to judge.

    The likelihood of a state is the sum of n log n over the letter counts (or over the cells of the free table,
    less the same over its rows), less the sum of n log n over the sizes of the rest classes.
    """

    def __init__(self, counts: numpy.ndarray, square: numpy.ndarray | None, rng: numpy.random.Generator) -> None:
        eye = numpy.eye(CLASSES)
        self.counts = counts
        self.square = square
        self.rng = rng
        self.front_class = rng.integers(0, CLASSES, counts.shape[0])
        self.rest_class = rng.integers(0, CLASSES, counts.shape[1])
        self.by_rest_class = counts @ eye[self.rest_class]
        self.by_front_class = eye[self.front_class].T @ counts
        self.classes = eye[self.front_class].T @ self.by_rest_class
        self.rest_totals = counts.sum(axis=0)
        self.sizes = numpy.bincount(self.rest_class, weights=self.rest_totals, minlength=CLASSES)
        if square is not None:
            # row_inverse[a][s]: the rest class that gives letter s after front class a; column_inverse likewise
            self.row_inverse = numpy.argsort(square, axis=1)
            self.column_inverse = numpy.argsort(square, axis=0).T
            self.letters = numpy.bincount(square.ravel(), weights=self.classes.ravel(), minlength=CLASSES)

    def sweep(self, drawn: bool) -> bool:
        moved = False
        for front in self.rng.permutation(self.counts.shape[0]):
            moved |= self.place_front(int(front), drawn)

        for rest in self.rng.permutation(self.counts.shape[1]):
            moved |= self.place_rest(int(rest), drawn)

        return moved

    def place_front(self, front: int, drawn: bool) -> bool:
        old = int(self.front_class[front])
        profile = self.by_rest_class[front]
        if self.square is None:
            rows = self.classes.copy()
            rows[old] -= profile
            scores = row_value(rows + profile) - row_value(rows)
        else:
            spread = profile[self.row_inverse]
            letters = self.letters - spread[old]
            scores = xlogy(letters + spread, letters + spread).sum(axis=1)

        new = self.pick(scores, drawn)
        if new == old:
            return False

        if self.square is not None:
            self.letters = letters + spread[new]

        self.classes[old] -= profile
        self.classes[new] += profile
        self.by_front_class[old] -= self.counts[front]
        self.by_front_class[new] += self.counts[front]
        self.front_class[front] = new

        return True

    def place_rest(self, rest: int, drawn: bool) -> bool:
        old = int(self.rest_class[rest])
        profile = self.by_front_class[:, rest].copy()
        total = self.rest_totals[rest]
        sizes = self.sizes.copy()
        sizes[old] -= total
        if self.square is None:
            columns = self.classes.copy()
            columns[:, old] -= profile
            grown = columns + profile[:, None]
            scores = (xlogy(grown, grown) - xlogy(columns, columns)).sum(axis=0)
        else:
            spread = profile[self.column_inverse]
            letters = self.letters - spread[old]
            scores = xlogy(letters + spread, letters + spread).sum(axis=1)

        new = self.pick(scores - xlogy(sizes + total, sizes + total) + xlogy(sizes, sizes), drawn)
        if new == old:
            return False

        if self.square is not None:
            self.letters = letters + spread[new]

        self.classes[:, old] -= profile
        self.classes[:, new] += profile
        self.by_rest_class[:, old] -= self.counts[:, rest]
        self.by_rest_class[:, new] += self.counts[:, rest]
        self.sizes[old] -= total
        self.sizes[new] += total
        self.rest_class[rest] = new

        return True

    def pick(self, scores: numpy.ndarray, drawn: bool) -> int:
        if not drawn:
            return int(numpy.argmax(scores))

        chances = numpy.exp(scores - scores.max())

        return int(self.rng.choice(CLASSES, p=chances / chances.sum()))


def row_value(rows: numpy.ndarray) -> numpy.ndarray:
    totals = rows.sum(axis=1)

    return xlogy(rows, rows).sum(axis=1) - xlogy(totals, totals)


@dataclass(frozen=True)
class Words:
    fronts: numpy.ndarray
    rests: numpy.ndarray
    half: numpy.ndarray


@dataclass(frozen=True)
class Fit:
    front_class: numpy.ndarray
    rest_class: numpy.ndarray
    table: numpy.ndarray
    likelihood: float


@dataclass(frozen=True)
class Gains:
    cyclic: float
    latin: float
    block: float
    table: float
    read: float


if __name__ == "__main__":
    main()
