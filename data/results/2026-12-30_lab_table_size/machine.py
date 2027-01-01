"""
How many cells must a table of pieces have to write the clean pages, and what may its row depend on?

Astra's bound I539 (main repo, data/results/2026-12-16_pieces17) gave one point: one fixed table of 17 wheel pieces
writes at most 74 % of the words of Currier B. This machine asks the same for any size of table and on the clean
pages. A machine that carries a state and has N cells writes with at most N distinct pieces however the state
moves, so the bound for N pieces holds for every such machine, four pointers by seventeen inputs included.
It then gives the table rows of 17 and a rule that says which row a piece is taken from, and lets the solver fill
the rows: the rules are the states a reader sees without remembering anything (the place of the piece in the word).

Question: the most words that a table writes when a word is LEAST to MOST pieces, and the fewest pieces that write
a run of lines whole.
Measure: words written, as an interval. The lower side is a table the solver found, counted again by the reader of
this file. The upper side is the bound of the solver (scipy milp, HiGHS), exact when the two meet.
Pieces: any run of units (`any`), or the runs of units inside one item of ring 1, 3 or 4 of f57v (`wheel`).
Null for the wheel: the word items of the rings replaced by words of Currier B prose of the same lengths.
Check: a text written by a hidden table of 17 pieces must come back whole at 17; a text written by four rows of 17,
the row stepping after every input and across the spaces, must come back whole at 68 and must not at 17; a text
written by four rows taken by the place from the start must come back whole under that rule and not under the
rule that counts from the end.
Folded with the two steps undone: a gallows inside a bench is read as the gallows and then the bench, one `i`
before `n` or `r` as two (the two steps the table holds for what the wheel does not carry). The family of `a`
(`aiin`, `ar`, `al`, `am`), `ch` and `sh` are one unit each, as on the wheel. The two columns of f66r are left out.

Run from the repository root, each with python3 -B data/results/2026-12-30_lab_table_size/machine.py
    pages                   the size of the table
    rules                   what the row may depend on
    window --page f85r1     the shortest run of lines that 17 pieces do not write
    whole --seconds 12      the fewest pieces for a whole page
    check                   the planted texts and the null for the wheel
    corpus --reading zl     Currier B with the pieces of the wheel
"""

from __future__ import annotations

import re
import sys
import math
import time
import random
import argparse
import importlib.util
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict
from collections.abc import Callable

import numpy as np
from scipy.optimize import milp
from scipy.optimize import Bounds
from scipy.sparse import coo_matrix
from scipy.optimize import LinearConstraint

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB))

import harness
import table

BENCH_STATE = LAB.parent / "2026-12-28_lab_bench_state/machine.py"
PAGES = ("f66r", "f85r1")
RINGS = (1, 3, 4)
UNIT = re.compile(r"c[ktpf]h|ch|sh|ai*[nrlm]|.")
INSIDE = re.compile(r"c([ktpf])h")
ONE_STROKE = re.compile(r"ai[nr]")
INPUTS = 17
SIZES = (17, 34, 51, 68)
SEED = 20261230

Piece = tuple[str, ...]
Word = tuple[str, ...]
Cell = tuple[int, Piece]
Line = tuple[str, list[str]]
Rule = Callable[[int, int], int]

# What the row of the table depends on: the number of the piece in the word (from 0) and the pieces in the word.
RULES: dict[str, tuple[int, Rule]] = {
    "one row": (1, lambda place, pieces: 0),
    "first piece, the rest": (2, lambda place, pieces: min(place, 1)),
    "last piece, the rest": (2, lambda place, pieces: min(pieces - 1 - place, 1)),
    "first, middle, last": (3, lambda place, pieces: 0 if place == 0 else 2 if place == pieces - 1 else 1),
    "place from the start": (4, lambda place, pieces: min(place, 3)),
    "place from the end": (4, lambda place, pieces: min(pieces - 1 - place, 3)),
}
ONE_ROW = RULES["one row"][1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("pages", "rules", "window", "whole", "check", "corpus"))
    parser.add_argument("--page", default=PAGES[1], choices=PAGES)
    parser.add_argument("--rule", default="one row", choices=tuple(RULES))
    parser.add_argument("--least", type=int, default=1, help="fewest pieces in a word")
    parser.add_argument("--most", type=int, default=4, help="most pieces in a word")
    parser.add_argument("--seconds", type=float, default=4.0, help="time the solver gets for one table")
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--wheels", type=int, default=8)
    parser.add_argument("--sizes", default="68", help="table sizes for the corpus, comma separated")
    args = parser.parse_args()

    runs = wheel_runs(wheel_rings())
    if args.command == "pages":
        show_pages(runs, args.least, args.most, args.seconds)
    elif args.command == "rules":
        show_rules(args.least, args.most, args.seconds)
    elif args.command == "window" and args.rule == "one row":
        show_windows(args.page, args.least, args.most, args.seconds)
    elif args.command == "window":
        show_rule_windows(args.page, args.rule, args.least, args.most, args.seconds)
    elif args.command == "whole":
        show_whole(args.least, args.most, args.seconds)
    elif args.command == "check":
        show_check(runs, args.least, args.most, args.seconds, args.wheels)
    else:
        sizes = [int(size) for size in args.sizes.split(",")]
        show_corpus(runs, args.reading, sizes, args.least, args.most, args.seconds)


def show_pages(runs: frozenset[Piece], least: int, most: int, seconds: float) -> None:
    lines = [line for page in PAGES for line in clean_lines(page)]
    print(f"Prose of {' and '.join(PAGES)}: {len(lines)} lines; a word is {least} to {most} pieces")
    print("words written by the best table of N pieces, found..bound, `=` when they meet\n", flush=True)
    for undo in (False, True):
        counts = counted(lines, undo)
        for name, allowed in (("any", None), ("wheel", runs)):
            problem = problem_of(counts, allowed, least, most, ONE_ROW)
            cells = []
            for size in SIZES:
                found, bound = most_written(problem, size, seconds)
                cells.append(f"N={size} {interval(written(counts, found, ONE_ROW, least, most), bound)}")

            text = "two steps undone" if undo else "as written      "
            print(f"  {text} pieces {name:<5} can be cut {problem.cut_tokens:>3} of {problem.tokens}:  ", end="")
            print("   ".join(cells), flush=True)


def show_rules(least: int, most: int, seconds: float) -> None:
    """
    Rows of 17 pieces and a rule for the row, any pieces, the two steps undone: what each rule writes and where
    it breaks first.
    """
    lines = [line for page in PAGES for line in clean_lines(page)]
    counts = counted(lines, True)
    words = sum(counts.values())
    print(f"Prose of {' and '.join(PAGES)}: {len(lines)} lines, {words} words; a word is {least} to {most} pieces")
    print("rows of 17 pieces, the row taken by the rule; any pieces, two steps undone\n", flush=True)
    for name, (rows, rule) in RULES.items():
        problem = problem_of(counts, None, least, most, rule)
        found, bound = most_written(problem, INPUTS, seconds)
        whole = [
            locus for locus, row in lines if all(reads(units_of(word, True), found, rule, least, most) for word in row)
        ]
        print(
            f"  {name:<22} {rows} x 17: words {interval(written(counts, found, rule, least, most), bound):<9}"
            f" lines whole {len(whole)} of {len(lines)}",
            flush=True,
        )
        if name in ("one row", "place from the start"):
            show_table(lines, found, rows, rule, least, most)


def show_table(lines: list[Line], found: frozenset[Cell], rows: int, rule: Rule, least: int, most: int) -> None:
    """
    The table the solver found, the first line it breaks on, and the check that it reads back what it writes.
    """
    for row in range(rows):
        pieces = sorted("".join(piece) for number, piece in found if number == row)
        print(f"      row {row + 1}: {' '.join(pieces)}")

    for locus, words in lines:
        missing = [word for word in words if not reads(units_of(word, True), found, rule, least, most)]
        if missing:
            print(f"      breaks first on {locus} {' '.join(words)}; not written: {' '.join(missing)}")
            break

    check_both_ways(found, rows, rule, least, most)


def show_windows(page: str, least: int, most: int, seconds: float) -> None:
    """
    The shortest run of consecutive lines of a clean page that no table of 17 pieces writes whole, whatever the
    pieces are.
    """
    print(
        f"Shortest run of lines that 17 pieces do not write; any pieces, two steps undone, a word is {least} to {most} pieces"
    )
    lines = clean_lines(page)
    best = None
    for start in range(len(lines)):
        for size in range(1, len(lines) - start + 1):
            if best is not None and size > best[0]:
                break

            run = lines[start : start + size]
            counts = counted(run, True)
            if len(counts) <= INPUTS:
                continue

            found, bound = fewest_pieces(problem_of(counts, None, least, most, ONE_ROW), seconds)
            if bound > INPUTS:
                if best is None or size < best[0] or bound > best[3]:
                    best = (size, run, found, bound)

                break

    size, run, found, bound = best
    print(f"  {page}: {size} lines, need {interval(found, bound)} pieces")
    for locus, words in run:
        print(f"      {locus:<9} {' '.join(words)}")


def show_rule_windows(page: str, name: str, least: int, most: int, seconds: float) -> None:
    """
    The shortest run of consecutive lines of a clean page that no table of rows of 17 writes whole under a rule,
    whatever the pieces are. The search stops after 75 seconds and says how far it got.
    """
    rows, rule = RULES[name]
    lines = clean_lines(page)
    started = time.monotonic()
    print(f"Shortest run of lines that {rows} rows of 17 by `{name}` do not write; any pieces, two steps undone")
    for size in range(2, len(lines) + 1):
        hits = []
        for start in range(len(lines) - size + 1):
            if time.monotonic() - started > 75:
                print(f"  {page}: stopped inside runs of {size} lines; shorter runs are all written")
                return

            run = lines[start : start + size]
            counts = counted(run, True)
            words = sum(counts.values())
            if len(counts) <= INPUTS:
                continue

            found, bound = most_written(problem_of(counts, None, least, most, rule), INPUTS, seconds)
            if bound < words:
                hits.append((bound - words, run, written(counts, found, rule, least, most), bound, words))

        if hits:
            _, run, back, bound, words = min(hits, key=lambda hit: hit[0])
            print(
                f"  {page}: {size} lines, {words} words, the best table writes {interval(back, bound)}; {len(hits)} such runs"
            )
            for locus, row in run:
                print(f"      {locus:<9} {' '.join(row)}")

            return

    print(f"  {page}: every run of lines is written")


def show_whole(least: int, most: int, seconds: float) -> None:
    """
    The fewest pieces that write the prose of a clean page whole, whatever the pieces are: bound..found.
    """
    print(f"Fewest pieces that write the prose whole; any pieces, a word is {least} to {most} pieces", flush=True)
    pages = {page: clean_lines(page) for page in PAGES}
    pages["both"] = [line for page in PAGES for line in pages[page]]
    for name, lines in pages.items():
        for undo in (False, True):
            counts = counted(lines, undo)
            found, bound = fewest_pieces(problem_of(counts, None, least, most, ONE_ROW), seconds)
            text = "two steps undone" if undo else "as written      "
            words = sum(counts.values())
            print(
                f"  {name:<6} {text} {words} words, {len(counts)} different: {interval(found, bound)} pieces",
                flush=True,
            )


def show_check(runs: frozenset[Piece], least: int, most: int, seconds: float, wheels: int) -> None:
    lines = [line for page in PAGES for line in clean_lines(page)]
    counts = counted(lines, True)
    shape = sum(counts.values())
    rng = random.Random(SEED)
    start_rule = RULES["place from the start"][1]
    end_rule = RULES["place from the end"][1]

    one = planted(rng, runs, shape, rows=1, stepping=False)
    back, bound = came_back(one, runs, ONE_ROW, INPUTS, seconds)
    print(
        f"PLANT one table of 17, {shape} words: one row of 17 {interval(back, bound)}: {verdict(back == shape)}",
        flush=True,
    )

    four = planted(rng, runs, shape, rows=4, stepping=True)
    back, bound = came_back(four, runs, ONE_ROW, INPUTS, seconds)
    print(
        f"PLANT four rows stepping after every input: one row of 17 {interval(back, bound)}: {verdict(bound < shape)} (stays below {shape})"
    )
    back, bound = came_back(four, runs, ONE_ROW, 4 * INPUTS, seconds)
    print(
        f"PLANT four rows stepping after every input: one row of 68 {interval(back, bound)}: {verdict(back == shape)}",
        flush=True,
    )

    placed = planted(rng, runs, shape, rows=4, stepping=False)
    back, bound = came_back(placed, runs, start_rule, INPUTS, seconds)
    print(f"PLANT four rows by the place from the start: that rule {interval(back, bound)}: {verdict(back == shape)}")
    back, bound = came_back(placed, runs, end_rule, INPUTS, seconds)
    print(
        f"PLANT four rows by the place from the start: place from the end {interval(back, bound)}: {verdict(bound < shape)} (stays below {shape})"
    )
    back, bound = came_back(placed, runs, ONE_ROW, INPUTS, seconds)
    print(
        f"PLANT four rows by the place from the start: one row of 17 {interval(back, bound)}: {verdict(bound < shape)} (stays below {shape})",
        flush=True,
    )

    print(f"\nDrawn wheel against {wheels} wheels whose word items are words of Currier B prose of the same lengths")
    print(f"prose of the clean pages, two steps undone, a word is {least} to {most} pieces")
    drawn = problem_of(counts, runs, least, most, ONE_ROW)
    prose = sorted(counted(corpus_lines("zl"), True))
    others = [problem_of(counts, wheel_runs(refilled(prose, rng)), least, most, ONE_ROW) for _ in range(wheels)]
    cuts = sorted(problem.cut_tokens for problem in others)
    reach = sum(cut >= drawn.cut_tokens for cut in cuts)
    print(
        f"  can be cut at all: drawn {drawn.cut_tokens} of {shape}; refilled {cuts[0]} to {cuts[-1]}, {reach} of {wheels} reach the drawn"
    )
    for size in (INPUTS, 4 * INPUTS):
        found, bound = most_written(drawn, size, seconds)
        mine = written(counts, found, ONE_ROW, least, most)
        theirs = sorted(
            written(counts, most_written(problem, size, seconds)[0], ONE_ROW, least, most) for problem in others
        )
        reach = sum(other >= mine for other in theirs)
        print(
            f"  N={size}: drawn {interval(mine, bound)}; refilled tables found {theirs[0]} to {theirs[-1]}, {reach} of {wheels} reach the drawn",
            flush=True,
        )


def show_corpus(runs: frozenset[Piece], reading: str, sizes: list[int], least: int, most: int, seconds: float) -> None:
    lines = corpus_lines(reading)
    print(
        f"Currier B prose without the clean pages ({reading.upper()}): {len(lines)} lines; a word is {least} to {most} pieces"
    )
    for undo in (False, True):
        counts = counted(lines, undo)
        problem = problem_of(counts, runs, least, most, ONE_ROW)
        cells = []
        for size in sizes:
            found, bound = most_written(problem, size, seconds)
            cells.append(f"N={size} {interval(written(counts, found, ONE_ROW, least, most), bound)}")

        text = "two steps undone" if undo else "as written      "
        print(
            f"  {text} pieces wheel can be cut {problem.cut_tokens} of {problem.tokens}:  {'   '.join(cells)}",
            flush=True,
        )
        if undo:
            pieces = sorted("".join(piece) for _, piece in found)
            print(f"      the table of {len(pieces)} found: {' '.join(pieces)}")
            show_uncut(counts, runs, least, most)


def show_uncut(counts: Counter, runs: frozenset[Piece], least: int, most: int) -> None:
    """
    The words no pieces of the wheel write once the two steps are undone: those with a unit no item holds, by
    the unit, and those that only take more pieces than a word may have.
    """
    units = frozenset(unit for run in runs for unit in run)
    absent = Counter()
    long = Counter()
    for word, tokens in counts.items():
        if parses(word, runs, least, most):
            continue

        strangers = {unit for unit in word if unit not in units}
        absent.update({unit: tokens for unit in strangers})
        if not strangers:
            long["".join(word)] += tokens

    shown = ", ".join(f"`{unit}` {tokens}" for unit, tokens in absent.most_common(10))
    print(f"      not cut for a unit no item holds, by words: {shown}")
    shown = ", ".join(f"{word} {tokens}" for word, tokens in long.most_common(8))
    print(f"      not cut for length alone: {sum(long.values())} words in {len(long)} forms: {shown}")


def check_both_ways(found: frozenset[Cell], rows: int, rule: Rule, least: int, most: int) -> None:
    """
    Whatever the table writes it must read back; how often it reads back one message only is shown, not asserted.
    A message is the cells of its pieces, so two inputs that write the same word count as two readings.
    """
    by_row = [sorted(piece for number, piece in found if number == row) for row in range(rows)]
    rng = random.Random(SEED)
    unique = 0
    messages = 200
    for _ in range(messages):
        size = rng.randint(max(least, 1), most)
        if any(not by_row[rule(place, size)] for place in range(size)):
            continue

        message = tuple(rng.choice(by_row[rule(place, size)]) for place in range(size))
        word = tuple(unit for piece in message for unit in piece)
        ways = readings(word, found, rule, least, most)
        assert message in ways
        unique += len(ways) == 1

    print(f"      both ways: {messages} random messages written and read back; {unique} have one reading only")


def came_back(text: Counter, runs: frozenset[Piece], rule: Rule, per_row: int, seconds: float) -> tuple[int, int]:
    """
    A planted text under a rule: (words the table found writes, bound). The planted words are two to four pieces.
    """
    found, bound = most_written(problem_of(text, runs, 2, 4, rule), per_row, seconds)
    return written(text, found, rule, 2, 4), bound


def most_written(problem: Problem, per_row: int, seconds: float) -> tuple[frozenset[Cell], int]:
    """
    The table of at most `per_row` pieces in every row that writes the most words: (table found, upper bound).
    """
    if not problem.words:
        return frozenset(), 0

    matrix, sums, columns = coupling(problem)
    cells = len(problem.cells)
    rows = sorted({row for row, _ in problem.cells})
    numbers = [number for number, _ in problem.cells]
    budget = coo_matrix(
        (np.ones(cells), ([rows.index(number) for number in numbers], np.arange(cells))), shape=(len(rows), columns)
    )
    upper = np.zeros(matrix.shape[0])
    upper[sums] = 1
    cost = np.zeros(columns)
    column = cells
    for tokens, cuts in problem.words:
        cost[column : column + len(cuts)] = -tokens
        column += len(cuts)

    solved = milp(
        cost,
        constraints=[
            LinearConstraint(matrix.tocsr(), -np.inf, upper),
            LinearConstraint(budget.tocsr(), -np.inf, per_row),
        ],
        integrality=integrality(cells, columns),
        bounds=Bounds(0, 1),
        options={"time_limit": seconds},
    )
    dual = -solved.mip_dual_bound
    bound = min(problem.cut_tokens, math.floor(dual + 1e-6)) if math.isfinite(dual) else problem.cut_tokens
    return chosen(problem, solved), bound


def fewest_pieces(problem: Problem, seconds: float) -> tuple[int, int]:
    """
    The fewest pieces that write every word of the problem: (table found, lower bound).
    """
    assert problem.cut_tokens == problem.tokens, "a word that cannot be cut at all"
    matrix, sums, columns = coupling(problem)
    cells = len(problem.cells)
    upper = np.zeros(matrix.shape[0])
    lower = np.full(matrix.shape[0], -np.inf)
    upper[sums] = 1
    lower[sums] = 1
    cost = np.zeros(columns)
    cost[:cells] = 1
    solved = milp(
        cost,
        constraints=LinearConstraint(matrix.tocsr(), lower, upper),
        integrality=integrality(cells, columns),
        bounds=Bounds(0, 1),
        options={"time_limit": seconds},
    )
    found = len(chosen(problem, solved)) if solved.x is not None else cells
    dual = solved.mip_dual_bound
    return found, math.ceil(dual - 1e-6) if math.isfinite(dual) else 0


def coupling(problem: Problem) -> tuple[coo_matrix, list[int], int]:
    """
    The rows that tie the cuts of the words to the cells of the table. Columns are the cells, then every cut of
    every word. Per word one row sums its cuts, and per word and cell one row says that the cuts of the word
    using the cell count only when the cell is in the table.
    """
    rows, columns, values = [], [], []
    sums = []
    row = 0
    column = len(problem.cells)
    for _, cuts in problem.words:
        using = defaultdict(list)
        for cut in cuts:
            rows.append(row)
            columns.append(column)
            values.append(1)
            for cell in set(cut):
                using[cell].append(column)

            column += 1

        sums.append(row)
        row += 1
        for cell, cut_columns in using.items():
            rows.extend([row] * (len(cut_columns) + 1))
            columns.extend([*cut_columns, cell])
            values.extend([1] * len(cut_columns) + [-1])
            row += 1

    return coo_matrix((values, (rows, columns)), shape=(row, column)), sums, column


def integrality(cells: int, columns: int) -> np.ndarray:
    whole = np.zeros(columns)
    whole[:cells] = 1
    return whole


def chosen(problem: Problem, solved) -> frozenset[Cell]:
    if solved.x is None:
        return frozenset()

    return frozenset(cell for cell, value in zip(problem.cells, solved.x) if value > 0.5)


@dataclass(frozen=True)
class Problem:
    """
    The words of a text with every way to cut each into pieces: `words` holds (tokens, cuts as cell numbers),
    a cell being a row of the table and a piece.
    """

    cells: tuple[Cell, ...]
    words: tuple[tuple[int, tuple[tuple[int, ...], ...]], ...]
    tokens: int
    cut_tokens: int


def problem_of(counts: Counter, allowed: frozenset[Piece] | None, least: int, most: int, rule: Rule) -> Problem:
    numbers: dict[Cell, int] = {}
    words = []
    for word, tokens in sorted(counts.items()):
        cuts = [
            tuple(numbers.setdefault((rule(place, len(cut)), piece), len(numbers)) for place, piece in enumerate(cut))
            for cut in parses(word, allowed, least, most)
        ]
        if cuts:
            words.append((tokens, tuple(cuts)))

    return Problem(tuple(numbers), tuple(words), sum(counts.values()), sum(tokens for tokens, _ in words))


def written(counts: Counter, found: frozenset[Cell], rule: Rule, least: int, most: int) -> int:
    """
    The reader of this file: words of the text that the table writes, counted without the solver.
    """
    return sum(tokens for word, tokens in counts.items() if reads(word, found, rule, least, most))


def reads(word: Word, found: frozenset[Cell], rule: Rule, least: int, most: int) -> bool:
    return bool(readings(word, found, rule, least, most))


def readings(word: Word, found: frozenset[Cell], rule: Rule, least: int, most: int) -> list[tuple[Piece, ...]]:
    """
    Every message that writes the word: its cuts into pieces that stand in the row the rule names.
    """
    pieces = frozenset(piece for _, piece in found)
    return [
        cut
        for cut in parses(word, pieces, least, most)
        if all((rule(place, len(cut)), piece) in found for place, piece in enumerate(cut))
    ]


def parses(word: Word, allowed: frozenset[Piece] | None, least: int, most: int) -> list[tuple[Piece, ...]]:
    """
    Every way to cut the word into `least` to `most` pieces of the allowed set; None allows any run of units.
    """
    found: list[tuple[Piece, ...]] = []

    def cut(start: int, path: tuple[Piece, ...]) -> None:
        if start == len(word):
            if len(path) >= least:
                found.append(path)

            return

        if len(path) == most:
            return

        for end in range(start + 1, len(word) + 1):
            piece = word[start:end]
            if allowed is None or piece in allowed:
                cut(end, (*path, piece))

    cut(0, ())
    return found


def planted(rng: random.Random, runs: frozenset[Piece], shape: int, rows: int, stepping: bool) -> Counter:
    """
    A text of `shape` words written by a hidden table of `rows` rows of 17 distinct pieces of the wheel, two to
    four inputs a word. With `stepping` the row steps back after every input and across the spaces; without it
    the row is the place of the piece in the word.
    """
    short = sorted(piece for piece in runs if len(piece) <= 3)
    cells = rng.sample(short, rows * INPUTS)
    counts = Counter()
    row = 0
    for _ in range(shape):
        word = []
        for place in range(rng.randint(2, 4)):
            row = (row - 1) % rows if stepping else place % rows
            word.extend(cells[row * INPUTS + rng.randrange(INPUTS)])

        counts[tuple(word)] += 1

    return counts


def refilled(prose: list[Word], rng: random.Random) -> dict[int, list[Piece]]:
    """
    The wheel with every item of more than one unit replaced by a word of Currier B prose of the same length.
    """
    by_size = defaultdict(list)
    for word in prose:
        by_size[len(word)].append(word)

    return {
        ring: [rng.choice(by_size[len(item)]) if len(item) > 1 and by_size[len(item)] else item for item in items]
        for ring, items in wheel_rings().items()
    }


def wheel_rings() -> dict[int, list[Piece]]:
    wheel = harness.load_wheel()
    return {ring: [tuple(item["units"]) for item in wheel["rings"][str(ring)] if item["units"]] for ring in RINGS}


def wheel_runs(rings: dict[int, list[Piece]]) -> frozenset[Piece]:
    return frozenset(
        item[start:end]
        for items in rings.values()
        for item in items
        for start in range(len(item))
        for end in range(start + 1, len(item) + 1)
    )


def counted(lines: list[Line], undo: bool) -> Counter:
    return Counter(units_of(word, undo) for _, words in lines for word in words)


def units_of(word: str, undo: bool) -> Word:
    units: list[str] = []
    for unit in UNIT.findall(word):
        inside = INSIDE.fullmatch(unit)
        if undo and inside:
            units.extend([inside.group(1), "ch"])
        elif undo and ONE_STROKE.fullmatch(unit):
            units.append("aii" + unit[-1])
        else:
            units.append(unit)

    return tuple(units)


def clean_lines(page: str) -> list[Line]:
    """
    The prose of a clean page: the lines of one word are the two columns of f66r and are left out.
    """
    lines = [(line.locus, table.readings_of(line.raw_text)[0]) for line in harness.load_clean(page)]
    return [(locus, words) for locus, words in lines if len(words) > 1]


def corpus_lines(reading: str) -> list[Line]:
    leaves = loaded(BENCH_STATE).prose_leaves(reading)
    return [(folio, list(words)) for folio, rows in sorted(leaves.items()) for words in rows]


def interval(found: int, bound: int) -> str:
    if found == bound:
        return f"={found}"

    low, high = sorted((found, bound))
    return f"{low}..{high}"


def verdict(passed: bool) -> str:
    return "passes" if passed else "FAILS"


def loaded(path: Path):
    spec = importlib.util.spec_from_file_location("bench_state", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
