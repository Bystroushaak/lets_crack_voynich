"""
Check of the gallows clock of lab run M60: how much of its slope is the make-up of the lines, not their order?

M60 fits the share of `t` and of long runs of `e` on the number of gallows words and of other words before a word,
with the means of the groups (folio, line length) taken off. Lines of one group differ in what they are made of. If
lines rich in gallows words are also rich in `t`, the fit shows a slope per gallows word although nothing steps
inside any line.

Check: the same fit on the text with the gallows words of every line dealt among their places in that line. That
text keeps what every line is made of and has no order inside lines, so both slopes should be zero. Next to it the
fit with the mean of the line taken off (as in run `drift_clock`), on the same words.

Second check, for every clock found along a line (this run, `drift_clock`, M61): a text with the seam and no clock.
Every line is written as a chain: the first word is drawn from the first words of lines, every next word from the
words that follow a word with the same last sign (`last sign`), or that follow the same word (`whole word`), or
from all words (`nothing`). Such a text has no state beyond one word and no place in the line. A word that ends in
`y` is followed by a gallows word more often, and words in `y` are the ones with long runs of `e`, so a word that
still has gallows words after it in the line is a chosen kind of word. Whatever slope the chain text shows is that
choice, not a clock.

Third check: the two memories of run `discs_in_turn` (agreement of pairs of gallows words fading per use or per
word) counted by its own code on the same chain texts.

No machine is written here: the controls are the dealt text, which must give zero, and the chain texts.

What is counted: `k` and `t` words whose first tall sign is a bare gallows, at places w2 to w-3 of lines of seven and
more words (the words of M60); long run = two and more `e` after the gallows; `-edy` = the word ends in `edy`.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_clock_null_check/machine.py
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import importlib.util
from pathlib import Path
from itertools import pairwise

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

DEALS = 40
CHAINS = 30
MEMORY_CHAINS = 8
MEMORY_DEALS = 60
ORDERS = ("nothing", "last sign", "whole word")
SHORTEST = 7
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")
GALLOWS = frozenset("ktpf")
TARGETS = (("t", 5), ("long run", 6), ("-edy", 7))
FITS = (("inside (folio, line length), as M60", (0, 1)), ("inside the line", (2,)))

Cut = tuple[str, int, bool] | None
Line = tuple[int, int, list[Cut]]


def main() -> None:
    parser = argparse.ArgumentParser(description="How much of the gallows clock is the make-up of lines.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    for reading in ("zl", "it"):
        lines = lines_of(harness.load_b(reading))
        own = rows_of(lines)
        rng = random.Random(args.seed)
        dealt = [rows_of(dealt_inside_lines(lines, rng)) for _ in range(DEALS)]
        print(
            f"{reading}: {len(own)} words; slopes in points of share per gallows word before / per other word before;"
        )
        print(
            f"dealt = mean and spread over {DEALS} texts with the gallows words dealt inside their lines (should be zero)."
        )
        print(
            "  property   fit                                     text              dealt, per gallows   dealt, per other"
        )
        for label, target in TARGETS:
            for name, group in FITS:
                text = slopes(own, target, group)
                nulls = numpy.array([slopes(data, target, group) for data in dealt])
                print(
                    f"  {label:8s}   {name:38s}  {text[0]:+.2f} / {text[1]:+.2f}     "
                    f"{nulls[:, 0].mean():+.2f} ± {nulls[:, 0].std():.2f}         {nulls[:, 1].mean():+.2f} ± {nulls[:, 1].std():.2f}"
                )

        print()
        show_chains(harness.load_b(reading), own, args.seed)
        show_memory(harness.load_b(reading), args.seed)


def show_chains(book: dict, own: numpy.ndarray, seed: int) -> None:
    """
    The fit inside lines on chain texts: mean and spread of both slopes, and where the manuscript stands in them.
    """
    words = [
        (folio, list(line.words))
        for folio, paragraphs in enumerate(book.values())
        for paragraph in paragraphs
        for line in paragraph
        if len(line.words) >= SHORTEST
    ]
    print(f"  Chain texts ({CHAINS} for each row), fit inside the line; z = manuscript against the chain texts.")
    print("  property   next word by    text              chain, per gallows   z        chain, per other    z")
    fits = {}
    for order in ORDERS:
        rng = random.Random(f"{seed}/{order}")
        texts = [rows_of(chain_of(words, order, rng)) for _ in range(CHAINS)]
        for label, target in TARGETS:
            fits[(label, order)] = numpy.array([slopes(data, target, (2,)) for data in texts])

    for label, target in TARGETS:
        text = slopes(own, target, (2,))
        for order in ORDERS:
            mean = fits[(label, order)].mean(axis=0)
            spread = fits[(label, order)].std(axis=0)
            print(
                f"  {label:8s}   {order:12s}    {text[0]:+.2f} / {text[1]:+.2f}     {mean[0]:+.2f} ± {spread[0]:.2f}         "
                f"{(text[0] - mean[0]) / spread[0]:+5.1f}    {mean[1]:+.2f} ± {spread[1]:.2f}        {(text[1] - mean[1]) / spread[1]:+5.1f}"
            )

    print()


def show_memory(book: dict, seed: int) -> None:
    """
    The slopes of agreement of run `discs_in_turn` on the manuscript and on chain texts, by its own judge.
    """
    turn = discs_in_turn()
    words = [(0, list(line.words)) for paragraphs in book.values() for paragraph in paragraphs for line in paragraph]
    own = [[turn.describe(word) for word in line[1:-1]] for _, line in words]
    print(
        f"  Memory of gallows words (`discs_in_turn`): slopes of agreement above deals; {MEMORY_CHAINS} chain texts for each row."
    )
    print("  property   text or chain       neighbours   per use              per word")
    for property_name in turn.PROPERTIES:
        row = turn.judge([line for line in own if line], "gallows", property_name, 200, numpy.random.default_rng(seed))
        print(
            f"  {property_name:8s}   manuscript          {row.neighbours:+.4f}      {row.per_use:+.4f}              {row.per_word:+.4f}"
        )
        for order in ORDERS[1:]:
            rng = random.Random(f"{seed}/memory/{order}")
            rows = []
            for number in range(MEMORY_CHAINS):
                text = [[turn.describe(word) for word in line[1:-1]] for line in chain_words(words, order, rng)]
                rows.append(
                    turn.judge(
                        [line for line in text if line],
                        "gallows",
                        property_name,
                        MEMORY_DEALS,
                        numpy.random.default_rng(number),
                    )
                )

            use = numpy.array([one.per_use for one in rows])
            word = numpy.array([one.per_word for one in rows])
            near = numpy.mean([one.neighbours for one in rows])
            print(
                f"  {property_name:8s}   chain, {order:10s}   {near:+.4f}      {use.mean():+.4f} ± {use.std():.4f}     {word.mean():+.4f} ± {word.std():.4f}"
            )

    print()


def discs_in_turn():
    """
    The machine of run `discs_in_turn`, loaded from the run beside this one.
    """
    spec = importlib.util.spec_from_file_location(
        "discs_in_turn", Path(__file__).resolve().parent.parent / "2026-12-24_lab_discs_in_turn" / "machine.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules["discs_in_turn"] = module
    spec.loader.exec_module(module)

    return module


def chain_of(words: list[tuple[int, list[str]]], order: str, rng: random.Random) -> list[Line]:
    """
    Chain lines described for the fits: folio, length, and the cut of every word.
    """
    return [
        (folio, len(line), [describe(word) for word in line])
        for (folio, _), line in zip(words, chain_words(words, order, rng))
    ]


def chain_words(words: list[tuple[int, list[str]]], order: str, rng: random.Random) -> list[list[str]]:
    """
    Lines of the same lengths, every next word drawn from the words that follow the same key in the book.
    """
    firsts = [line[0] for _, line in words]
    everything = [word for _, line in words for word in line]
    after: dict[str, list[str]] = {}
    for _, line in words:
        for left, right in pairwise(line):
            after.setdefault(key_of(left, order), []).append(right)

    lines = []
    for _, line in words:
        word = rng.choice(firsts)
        written = [word]
        for _ in range(len(line) - 1):
            word = rng.choice(after.get(key_of(word, order)) or everything)
            written.append(word)

        lines.append(written)

    return lines


def key_of(word: str, order: str) -> str:
    if order == "nothing":
        return ""

    return word[-1] if order == "last sign" else word


def slopes(data: numpy.ndarray, target: int, group: tuple[int, ...]) -> numpy.ndarray:
    """
    Least-squares slopes of the target on gallows words before and other words before, the group means taken off.
    """
    keys = numpy.unique(data[:, list(group)], axis=0, return_inverse=True)[1].ravel()
    sizes = numpy.bincount(keys)
    columns = []
    for column in (3, 4, target):
        means = numpy.bincount(keys, weights=data[:, column]) / sizes
        columns.append(data[:, column] - means[keys])

    return numpy.linalg.lstsq(numpy.stack(columns[:2], axis=1), columns[2], rcond=None)[0] * 100


def rows_of(lines: list[Line]) -> numpy.ndarray:
    """
    One row for every counted word: folio, line length, line, gallows words before, other words before, t, long run,
    -edy.
    """
    rows = []
    for number, (folio, length, words) in enumerate(lines):
        before = 0
        for place, cut in enumerate(words):
            if cut is None:
                continue

            if 2 <= place <= length - 3 and cut[0] in "kt":
                rows.append(
                    (
                        folio,
                        length,
                        number,
                        before,
                        place - before,
                        float(cut[0] == "t"),
                        float(cut[1] >= 2),
                        float(cut[2]),
                    )
                )

            before += 1

    return numpy.array(rows, dtype=float)


def dealt_inside_lines(lines: list[Line], rng: random.Random) -> list[Line]:
    out = []
    for folio, length, words in lines:
        places = [place for place, cut in enumerate(words) if cut is not None]
        cuts = [words[place] for place in places]
        rng.shuffle(cuts)
        new = list(words)
        for place, cut in zip(places, cuts):
            new[place] = cut

        out.append((folio, length, new))

    return out


def lines_of(book: dict) -> list[Line]:
    lines = []
    for folio, paragraphs in enumerate(book.values()):
        for paragraph in paragraphs:
            for line in paragraph:
                if len(line.words) >= SHORTEST:
                    lines.append((folio, len(line.words), [describe(word) for word in line.words]))

    return lines


def describe(word: str) -> Cut:
    tokens = TOKEN.findall(word)
    for index, token in enumerate(tokens):
        if token.endswith("h"):
            return None

        if token in GALLOWS:
            run = 0
            while index + 1 + run < len(tokens) and tokens[index + 1 + run] == "e":
                run += 1

            return token, run, word.endswith("edy")

    return None


if __name__ == "__main__":
    main()
