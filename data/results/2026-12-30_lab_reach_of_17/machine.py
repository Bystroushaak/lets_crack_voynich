"""
Does what the hand copied last pick the row of 17 pieces it copies from next?

The run table_size showed that the place of a piece in the word does not pick the row. Here the row is picked by
where the hand stands: by the piece it copied last, or only by the last sign of it, new at every word start or
carried across the space. The table may have any number of rows; every row holds at most 17 pieces, one for each
input. The solver fills the rows.

Question: the most words of the clean pages a table writes under each rule when a word is LEAST to MOST pieces.
Measure: words written, as an interval: the table found, counted again by the reader of this file, and the bound
of the solver (scipy milp, HiGHS).
Null: the words of every line in another order, same code. It moves only the rules that carry across the space.
Check: a text written by a hidden table whose row is picked by the piece before must come back whole under that
rule and must not under one row of 17 nor under the rule of the last sign.
Folded: the two steps of the table are undone (gallows out of the bench, one `i` read as two); units as in
table_size; the two columns of f66r are left out.

Run from the repository root, each with python3 -B data/results/2026-12-30_lab_reach_of_17/machine.py
    rules       what each rule writes
    check       the planted text
    null        the words of every line in another order
    others      the same rule on other stretches of Currier B
"""

from __future__ import annotations

import sys
import random
import argparse
import itertools
import importlib.util
from pathlib import Path
from collections import Counter
from collections import defaultdict
from collections.abc import Callable

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
TABLE_SIZE = LAB.parent / "2026-12-30_lab_table_size/machine.py"
INPUTS = 17
SEED = 20261230
LINE_START = "^"
WORD_START = "start"

Piece = tuple[str, ...]
Word = tuple[str, ...]
Cell = tuple[str, Piece]
Line = tuple[str, list[str]]
Rule = Callable[[str, tuple[Piece, ...]], list[str]]


def label(piece: Piece) -> str:
    return "+".join(piece)


# The row every piece of a word is copied from; `before` is the last sign of the word before, or LINE_START.
RULES: dict[str, Rule] = {
    "one row": lambda before, cut: [""] * len(cut),
    "the sign before, new at a word start": lambda before, cut: [WORD_START, *(piece[-1] for piece in cut[:-1])],
    "the sign before, across the space too": lambda before, cut: [before, *(piece[-1] for piece in cut[:-1])],
    "the piece before, new at a word start": lambda before, cut: [WORD_START, *(label(piece) for piece in cut[:-1])],
    "the piece before, the sign across the space": lambda before, cut: [
        f"after {before}",
        *(label(piece) for piece in cut[:-1]),
    ],
}
PIECE_RULE = "the piece before, new at a word start"
SIGN_RULE = "the sign before, new at a word start"
CARRIED_RULE = "the sign before, across the space too"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("rules", "sweep", "check", "null", "others"))
    parser.add_argument("--rule", default=CARRIED_RULE, choices=tuple(RULES))
    parser.add_argument("--inputs", default="5,7,9,11,13,15,17", help="row sizes for the sweep, comma separated")
    parser.add_argument("--least", type=int, default=1, help="fewest pieces in a word")
    parser.add_argument("--most", type=int, default=4, help="most pieces in a word")
    parser.add_argument("--seconds", type=float, default=10.0, help="time the solver gets for one table")
    parser.add_argument("--draws", type=int, default=6)
    args = parser.parse_args()

    size = loaded(TABLE_SIZE)
    lines = [line for page in size.PAGES for line in size.clean_lines(page)]
    if args.command == "rules":
        show_rules(size, lines, args.least, args.most, args.seconds)
    elif args.command == "sweep":
        inputs = [int(number) for number in args.inputs.split(",")]
        show_sweep(size, lines, args.rule, inputs, args.least, args.most, args.seconds)
    elif args.command == "check":
        show_check(size, lines, args.seconds)
    elif args.command == "others":
        show_others(size, len(lines), args.least, args.most, args.seconds)
    else:
        show_null(size, lines, args.least, args.most, args.seconds, args.draws)


def show_rules(size, lines: list[Line], least: int, most: int, seconds: float) -> None:
    texts = in_context(size, lines)
    words = sum(texts.values())
    print(f"Prose of f66r and f85r1: {len(lines)} lines, {words} words; a word is {least} to {most} pieces")
    print(
        "any number of rows, at most 17 pieces in a row, the row picked by the rule; any pieces, two steps undone\n",
        flush=True,
    )
    for name, rule in RULES.items():
        found, bound = size.most_written(problem_of(size, texts, least, most, rule), INPUTS, seconds)
        back = written(size, texts, found, rule, least, most)
        whole = sum(
            all(reads(size, before, word, found, rule, least, most) for before, word in row)
            for row in contexts(size, lines)
        )
        rows = Counter(row for row, _ in found)
        pieces = {piece for _, piece in found}
        print(
            f"  {name:<44} words {size.interval(back, bound):<9} lines whole {whole:>2} of {len(lines)};"
            f" table found: {len(rows)} rows, {len(pieces)} pieces, {len(found)} cells",
            flush=True,
        )
        if name == PIECE_RULE:
            show_table(size, lines, found, rule, least, most)


def show_sweep(size, lines: list[Line], name: str, inputs: list[int], least: int, most: int, seconds: float) -> None:
    """
    How tight the 17 is: the same rule with fewer inputs, so with fewer pieces in every row.
    """
    texts = in_context(size, lines)
    words = sum(texts.values())
    rule = RULES[name]
    problem = problem_of(size, texts, least, most, rule)
    print(
        f"Rule `{name}`, a word is {least} to {most} pieces, {words} words: words written with N pieces in a row",
        flush=True,
    )
    for number in inputs:
        found, bound = size.most_written(problem, number, seconds)
        back = written(size, texts, found, rule, least, most, number)
        whole = sum(
            all(reads(size, before, word, found, rule, least, most) for before, word in row)
            for row in contexts(size, lines)
        )
        print(
            f"  N={number:<2} words {size.interval(back, bound):<9} lines whole {whole:>2} of {len(lines)}; cells {len(found)}",
            flush=True,
        )


def show_table(size, lines: list[Line], found: frozenset[Cell], rule: Rule, least: int, most: int) -> None:
    """
    The row of the word start, the fullest rows after a piece, the first line the table breaks on, and the check
    that it reads back what it writes.
    """
    rows = defaultdict(list)
    for row, piece in found:
        rows[row].append("".join(piece))

    print(f"      at a word start ({len(rows[WORD_START])}): {' '.join(sorted(rows[WORD_START]))}")
    full = sorted((row for row in rows if row != WORD_START), key=lambda row: (-len(rows[row]), row))
    for row in full[:6]:
        print(f"      after {row.replace('+', '')} ({len(rows[row])}): {' '.join(sorted(rows[row]))}")

    print(f"      rows with 17 pieces: {sum(len(pieces) == INPUTS for pieces in rows.values())} of {len(rows)}")
    for (locus, words), row in zip(lines, contexts(size, lines)):
        missing = [
            word
            for word, (before, units) in zip(words, row)
            if not reads(size, before, units, found, rule, least, most)
        ]
        if missing:
            print(f"      breaks first on {locus} {' '.join(words)}; not written: {' '.join(missing)}")
            break

    check_both_ways(size, found, least, most)


def show_check(size, lines: list[Line], seconds: float) -> None:
    shape = sum(len(words) for _, words in lines)
    rng = random.Random(SEED)
    runs = size.wheel_runs(size.wheel_rings())
    text = planted(rng, runs, shape)
    for name, passes in ((PIECE_RULE, "whole"), ("one row", "below"), (SIGN_RULE, "below")):
        rule = RULES[name]
        found, bound = size.most_written(problem_of(size, text, 2, 4, rule, runs), INPUTS, seconds)
        back = written(size, text, found, rule, 2, 4)
        passed = back == shape if passes == "whole" else bound < shape
        wanted = "comes back whole" if passes == "whole" else f"stays below {shape}"
        print(
            f"PLANT row picked by the piece before, {shape} words: under `{name}` {size.interval(back, bound)}: {size.verdict(passed)} ({wanted})",
            flush=True,
        )


def show_others(size, lines: int, least: int, most: int, seconds: float) -> None:
    """
    The rule of the last sign across the space with 17 pieces in a row on other stretches of Currier B prose of
    the size of the clean prose (ZL, so with its doubtful signs).
    """
    rule = RULES[CARRIED_RULE]
    corpus = size.corpus_lines("zl")
    print(f"Rule `{CARRIED_RULE}`, 17 pieces in a row, on stretches of {lines} lines of Currier B prose (ZL)")
    for start in range(0, len(corpus) - lines, len(corpus) // 5):
        stretch = corpus[start : start + lines]
        texts = in_context(size, stretch)
        found, bound = size.most_written(problem_of(size, texts, least, most, rule), INPUTS, seconds)
        back = written(size, texts, found, rule, least, most)
        words = sum(texts.values())
        followers = defaultdict(set)
        for row in contexts(size, stretch):
            for before, word in row:
                followers[before].add(word[0])
                for sign, following in itertools.pairwise(word):
                    followers[sign].add(following)

        most_followed = max(followers, key=lambda sign: len(followers[sign]))
        print(
            f"  from {stretch[0][0]:<7} {words} words: written {size.interval(back, bound)};"
            f" most different signs after one sign: {len(followers[most_followed])} after `{most_followed}`",
            flush=True,
        )


def show_null(size, lines: list[Line], least: int, most: int, seconds: float, draws: int) -> None:
    rng = random.Random(SEED)
    print(f"Words of every line in another order, {draws} draws; tables found by the solver, {seconds:g} s each")
    for name in (CARRIED_RULE,):
        rule = RULES[name]
        texts = in_context(size, lines)
        found, bound = size.most_written(problem_of(size, texts, least, most, rule), INPUTS, seconds)
        mine = written(size, texts, found, rule, least, most)
        others = []
        bounds = []
        for _ in range(draws):
            mixed = in_context(size, [(locus, rng.sample(words, len(words))) for locus, words in lines])
            found, limit = size.most_written(problem_of(size, mixed, least, most, rule), INPUTS, seconds)
            others.append(written(size, mixed, found, rule, least, most))
            bounds.append(limit)

        others.sort()
        reach = sum(limit >= mine for limit in bounds)
        print(
            f"  {name}: text {size.interval(mine, bound)}; mixed found {others[0]} to {others[-1]},"
            f" bounds {min(bounds)} to {max(bounds)}; {reach} of {draws} may reach the text",
            flush=True,
        )


def check_both_ways(size, found: frozenset[Cell], least: int, most: int) -> None:
    """
    Whatever the table writes it must read back under the rule of the piece before; how often it reads back one
    message only is shown, not asserted.
    """
    rule = RULES[PIECE_RULE]
    rows = defaultdict(list)
    for row, piece in sorted(found):
        rows[row].append(piece)

    rng = random.Random(SEED)
    unique = 0
    messages = 0
    while messages < 200:
        message = [rng.choice(rows[WORD_START])]
        while len(message) < most and label(message[-1]) in rows and rng.random() < 0.6:
            message.append(rng.choice(rows[label(message[-1])]))

        word = tuple(unit for piece in message for unit in piece)
        ways = readings(size, LINE_START, word, found, rule, least, most)
        assert tuple(message) in ways
        unique += len(ways) == 1
        messages += 1

    print(f"      both ways: {messages} random messages written and read back; {unique} have one reading only")


def problem_of(size, texts: Counter, least: int, most: int, rule: Rule, allowed: frozenset[Piece] | None = None):
    """
    The words of a text, each with the last sign of the word before it, with every cut into pieces and the row
    the rule gives each piece.
    """
    numbers: dict[Cell, int] = {}
    words = []
    for (before, word), tokens in sorted(texts.items()):
        cuts = [
            tuple(numbers.setdefault(cell, len(numbers)) for cell in zip(rule(before, cut), cut))
            for cut in size.parses(word, allowed, least, most)
        ]
        if cuts:
            words.append((tokens, tuple(cuts)))

    return size.Problem(tuple(numbers), tuple(words), sum(texts.values()), sum(tokens for tokens, _ in words))


def written(
    size, texts: Counter, found: frozenset[Cell], rule: Rule, least: int, most: int, inputs: int = INPUTS
) -> int:
    """
    The reader of this file: words the table writes, counted without the solver. No row may hold more than `inputs`.
    """
    assert max(Counter(row for row, _ in found).values(), default=0) <= inputs
    return sum(
        tokens for (before, word), tokens in texts.items() if reads(size, before, word, found, rule, least, most)
    )


def reads(size, before: str, word: Word, found: frozenset[Cell], rule: Rule, least: int, most: int) -> bool:
    return bool(readings(size, before, word, found, rule, least, most))


def readings(
    size, before: str, word: Word, found: frozenset[Cell], rule: Rule, least: int, most: int
) -> list[tuple[Piece, ...]]:
    pieces = frozenset(piece for _, piece in found)
    return [
        cut
        for cut in size.parses(word, pieces, least, most)
        if all(cell in found for cell in zip(rule(before, cut), cut))
    ]


def planted(rng: random.Random, runs: frozenset[Piece], shape: int) -> Counter:
    """
    A text written by a hidden table: 40 pieces of the wheel, after each of them and at a word start a row of 17
    of them; a word is two to four inputs.
    """
    pieces = rng.sample(sorted(piece for piece in runs if len(piece) <= 2), 40)
    rows = {row: rng.sample(pieces, INPUTS) for row in (WORD_START, *pieces)}
    text = Counter()
    for _ in range(shape):
        message = [rng.choice(rows[WORD_START])]
        for _ in range(rng.randint(1, 3)):
            message.append(rng.choice(rows[message[-1]]))

        text[(LINE_START, tuple(unit for piece in message for unit in piece))] += 1

    return text


def in_context(size, lines: list[Line]) -> Counter:
    return Counter(pair for row in contexts(size, lines) for pair in row)


def contexts(size, lines: list[Line]) -> list[list[tuple[str, Word]]]:
    """
    Every word of every line as units, with the last sign of the word before it.
    """
    result = []
    for _, words in lines:
        before = LINE_START
        row = []
        for word in words:
            units = size.units_of(word, True)
            row.append((before, units))
            before = units[-1]

        result.append(row)

    return result


def loaded(path: Path):
    spec = importlib.util.spec_from_file_location("table_size", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules["table_size"] = module
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
