"""
Discs in turn (lab task 03): does the hand keep a separate place for gallows words and for bench words?

Anchor: f66r.53 `shdy qotedy chdy chedy qotedal chcpheor ykady dar qotey kolar`, f85r1.5 `... okchy kedy tedy tdam`.
Words with a gallows stem and words with a `ch`/`sh` stem take turns (I429, I444), and near words share the gallows
and the length of the run of `e` (I394). If the two kinds of words come from two discs, each disc stays where it is
until it is used again.

Machine: a disc has 68 places, the row of seventeen four times. To write a letter the hand goes to the nearest of
its four copies from where the disc stands (with strength h; otherwise to a random copy) and writes the kind of the
word, the quarter and the letter; the reader takes the letter back. `two discs`: every kind of word (gallows, bench,
other) has its own disc. `one disc`: all words share one disc, so a word of another kind moves it too. Both start a
line at a random place.

Measure: pairs of words of the same kind up to six words apart inside a line (first and last word left out), and
whether they have the same mark (gallows letter, or bench kind) or the same run of `e`. Two slopes of that share:
`per use` = change with one more word of the same kind between them, at the same distance (two discs: falls; one
disc: flat); `per word` = change with one more word of distance, at the same number of words of the kind between
(one disc: falls; two discs: flat).

Null: the marks and runs of the words of one kind dealt among their places in the line (the kinds stay in place).

Control: both machines write Latin letters (`box.plaintext.folded17`) into the kinds of words of language B, at
full strength and at strengths that make neighbours agree about as little above the deals as in the manuscript.
A third text has no memory at all, only what changes along a line in the manuscript (lab run M35: the share of
`t` grows by 1.9 points a word, the share of long runs falls by 0.9); the measure must see nothing in it.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_discs_in_turn/machine.py
"""

from __future__ import annotations

import re
import sys
import random
import argparse
from pathlib import Path
from dataclasses import dataclass

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

harness.attach_voynich_box()

from box.plaintext import folded17

ROW = 17
PLACES = 68
FARTHEST = 6
DEALS = 500
PLANT_DEALS = 200
PLANT_TEXTS = 10
SEEN = 0.01
STRENGTHS = (1.0, 0.3, 0.15)
T_SHARE = 0.265
T_STEP = 0.019
LONG_SHARE = 0.30
LONG_STEP = -0.009
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")
GALLOWS = frozenset("ktpf")
KINDS = ("gallows", "bench")
PROPERTIES = ("mark", "run")
ANCHORS = (("f66r", "f66r.53"), ("f85r1", "f85r1.5"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Discs in turn: one place of the hand, or one for every kind.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    show_anchors()
    show_machines(args.seed)
    show_plants(args.seed)
    show_gradient(args.seed)
    show_text(args.seed)


def show_anchors() -> None:
    print("Anchors, every word as kind:mark:run of e (G gallows, B bench, - other):")
    for page, locus in ANCHORS:
        line = next(line for line in harness.load_clean(page) if line.locus == locus)
        print(f"  {locus}: " + " ".join(f"{word}[{shown(describe(word))}]" for word in line.words))

    print()


def show_machines(seed: int) -> None:
    letters = [int(letter) for letter in folded17.plain("latin", 30000)]
    kinds = kinds_of(harness.load_b("zl"))
    for name, shared in (("two discs", False), ("one disc", True)):
        written = write(kinds, letters, shared, 1.0, random.Random(seed))
        count = sum(len(line) for line in written)
        assert read(written) == letters[:count]
        sample = " ".join(f"{word.kind[0].upper()}{word.mark}:{word.letter}" for word in written[0][:8])
        print(f"Machine `{name}`: {count} letters written into the kinds of words of language B and read back.")
        print(f"  first line, kind quarter:letter: {sample}")

    print()


def show_plants(seed: int) -> None:
    kinds = kinds_of(harness.load_b("zl"))
    letters = [int(letter) for letter in folded17.plain("latin", 30000)]
    print(
        f"Control: {PLANT_TEXTS} texts for each row, {PLANT_DEALS} deals each; the quarter is the mark. Means of the texts."
    )
    print(f"Seen = under {SEEN:.0%} of the deals fall as low as the text.")
    print(
        "  machine     strength  kind      neighbours above deals   per use   z       seen     per word   z       seen"
    )
    for name, shared in (("two discs", False), ("one disc", True)):
        for strength in STRENGTHS:
            texts = []
            for number in range(PLANT_TEXTS):
                rng = random.Random(f"{seed}/{name}/{strength}/{number}")
                start = rng.randrange(len(letters))
                texts.append(write(kinds, letters[start:] + letters[:start], shared, strength, rng))

            for kind in KINDS:
                rows = [
                    judge(text, kind, "mark", PLANT_DEALS, numpy.random.default_rng(seed + number))
                    for number, text in enumerate(texts)
                ]
                print(
                    f"  {name:10s}  {strength:<8.2f}  {kind:8s}  {mean(rows, 'neighbours'):+.4f}                   "
                    f"{mean(rows, 'per_use'):+.4f}   {mean(rows, 'use_z'):+5.1f}   {seen(rows, 'use_reach'):2d}/{len(rows)}    "
                    f"{mean(rows, 'per_word'):+.4f}    {mean(rows, 'word_z'):+5.1f}   {seen(rows, 'word_reach'):2d}/{len(rows)}"
                )

    print()


def show_text(seed: int) -> None:
    print(f"Language B, inner words of lines, pairs of one kind up to {FARTHEST} words apart, {DEALS} deals.")
    print("Low = deals in which the slope falls as low as in the text.")
    header = "  reading  pairs taken                              property   pairs    neighbours above deals   per use   z       low      per word   z       low"
    views = (
        ("gallows words", "gallows", {}),
        ("bench words", "bench", {}),
        ("gallows, only gallows or bench between", "gallows", {"between": KINDS}),
        ("gallows, no first lines of paragraphs", "gallows", {"first_lines": False}),
        ("gallows word with bench word", "gallows", {"across": True}),
    )
    for reading in ("zl", "it"):
        print(header)
        book = harness.load_b(reading)
        for label, kind, options in views:
            text = described(book, options.get("first_lines", True))
            chosen = {name: value for name, value in options.items() if name != "first_lines"}
            for property_name in PROPERTIES[1:] if "across" in options else PROPERTIES:
                row = judge(text, kind, property_name, DEALS, numpy.random.default_rng(seed), **chosen)
                print(
                    f"  {reading:7s}  {label:40s} {property_name:8s}   {row.pairs:6d}   {row.neighbours:+.4f}                   "
                    f"{row.per_use:+.4f}   {row.use_z:+5.2f}   {row.use_reach:3d}/{row.deals}  "
                    f"{row.per_word:+.4f}    {row.word_z:+5.2f}   {row.word_reach:3d}/{row.deals}"
                )

    print()


def show_gradient(seed: int) -> None:
    kinds = kinds_of(harness.load_b("zl"))
    print(f"Control without memory: only the change along a line, {PLANT_TEXTS} texts, {PLANT_DEALS} deals each.")
    print("  property   neighbours above deals   per use   z       seen     per word   z       seen")
    texts = [write_gradient(kinds, random.Random(f"{seed}/gradient/{number}")) for number in range(PLANT_TEXTS)]
    for property_name in PROPERTIES:
        rows = [
            judge(text, "gallows", property_name, PLANT_DEALS, numpy.random.default_rng(seed + number))
            for number, text in enumerate(texts)
        ]
        print(
            f"  {property_name:8s}   {mean(rows, 'neighbours'):+.4f}                   "
            f"{mean(rows, 'per_use'):+.4f}   {mean(rows, 'use_z'):+5.1f}   {seen(rows, 'use_reach'):2d}/{len(rows)}    "
            f"{mean(rows, 'per_word'):+.4f}    {mean(rows, 'word_z'):+5.1f}   {seen(rows, 'word_reach'):2d}/{len(rows)}"
        )

    print()


def write_gradient(kinds: list[list[str]], rng: random.Random) -> list[list[Word]]:
    """
    Words with no memory: `t` against `k` and a long run against a short one drawn anew for every word, their
    chances changing along the line as in the manuscript (place counted from the second word of the line).
    """
    text = []
    for line in kinds:
        written = []
        for place, kind in enumerate(line):
            mark = "t" if rng.random() < T_SHARE + T_STEP * place else "k"
            run = 2 if rng.random() < LONG_SHARE + LONG_STEP * place else 1
            written.append(Word(kind, mark, run, -1))

        text.append(written)

    return text


def mean(rows: list[Verdict], name: str) -> float:
    return sum(getattr(row, name) for row in rows) / len(rows)


def seen(rows: list[Verdict], name: str) -> int:
    return sum(getattr(row, name) < SEEN * row.deals for row in rows)


def judge(
    text: list[list[Word]],
    kind: str,
    property_name: str,
    deals: int,
    rng: numpy.random.Generator,
    between: tuple[str, ...] | None = None,
    across: bool = False,
) -> Verdict:
    """
    The two slopes of agreement for the words of one kind, each above its mean in the deals.

    Returns:
        Agreement of neighbours above the deals; the slope per use and per word above the deals, in spreads of the
        deals, and how many deals fall as low; the number of pairs.

    `between`: only pairs with nothing but these kinds of words between them. `across`: the words of both marked
    kinds are taken together and only pairs of a gallows word with a bench word are counted; the deals stay inside
    the kind, because the two kinds have different runs.
    """
    codes: dict = {}
    values = []
    line_of = []
    first = []
    second = []
    apart = []
    uses = []
    for number, line in enumerate(text):
        places = [place for place, word in enumerate(line) if (word.kind in KINDS if across else word.kind == kind)]
        base = len(values)
        for place in places:
            values.append(codes.setdefault(getattr(line[place], property_name), len(codes)))
            line_of.append(2 * number + (line[place].kind == KINDS[0]))

        for left in range(len(places)):
            for right in range(left + 1, len(places)):
                if places[right] - places[left] > FARTHEST:
                    break

                if across and line[places[left]].kind == line[places[right]].kind:
                    continue

                if between is not None and any(
                    word.kind not in between for word in line[places[left] + 1 : places[right]]
                ):
                    continue

                first.append(base + left)
                second.append(base + right)
                apart.append(places[right] - places[left])
                uses.append(right - left - 1)

    values = numpy.array(values)
    line_of = numpy.array(line_of)
    first = numpy.array(first)
    second = numpy.array(second)
    apart = numpy.array(apart, dtype=float)
    uses = numpy.array(uses, dtype=float)
    weights = numpy.stack([centred(apart == 1.0, numpy.ones(len(apart))), centred(uses, apart), centred(apart, uses)])
    weights[0] = (apart == 1.0) / max(1, int((apart == 1.0).sum()))

    own = weights @ (values[first] == values[second])
    places_by_group = numpy.argsort(line_of, kind="stable")
    dealt = numpy.empty((deals, 3))
    for deal in range(deals):
        shuffled = numpy.empty_like(values)
        shuffled[places_by_group] = values[numpy.lexsort((rng.random(len(values)), line_of))]
        dealt[deal] = weights @ (shuffled[first] == shuffled[second])

    centre = dealt.mean(axis=0)
    spread = dealt.std(axis=0)
    above = own - centre
    z = numpy.where(spread > 0, above / numpy.where(spread > 0, spread, 1.0), 0.0)
    low = (dealt - centre <= above).sum(axis=0)

    return Verdict(
        float(above[0]),
        float(above[1]),
        float(z[1]),
        int(low[1]),
        float(above[2]),
        float(z[2]),
        int(low[2]),
        deals,
        len(first),
    )


def centred(value: numpy.ndarray, stratum: numpy.ndarray) -> numpy.ndarray:
    """
    Weights that turn agreements into the slope on `value` inside the strata: (value - its stratum mean) / sum of squares.
    """
    out = numpy.zeros(len(value))
    for level in numpy.unique(stratum):
        here = stratum == level
        out[here] = value[here] - value[here].mean()

    total = float((out**2).sum())

    return out / total if total else out


def write(
    kinds: list[list[str]], letters: list[int], shared: bool, strength: float, rng: random.Random
) -> list[list[Word]]:
    """
    One letter into every word: with the given strength the nearest copy of the letter from where the disc of that
    word stands, otherwise any of the four copies.

    Raises:
        ValueError: When the letters run out before the words.
    """
    stream = iter(letters)
    text = []
    for line in kinds:
        discs = {kind: rng.randrange(PLACES) for kind in ("gallows", "bench", "other")}
        written = []
        for kind in line:
            letter = next(stream, None)
            if letter is None:
                raise ValueError("not enough letters for the words")

            disc = "gallows" if shared else kind
            copies = [letter + ROW * quarter for quarter in range(PLACES // ROW)]
            if rng.random() < strength:
                place = min(copies, key=lambda copy: distance(copy, discs[disc]))
            else:
                place = rng.choice(copies)

            discs[disc] = place
            written.append(Word(kind, place // ROW, 0, letter))

        text.append(written)

    return text


def read(text: list[list[Word]]) -> list[int]:
    return [word.letter for line in text for word in line]


def distance(first: int, second: int) -> int:
    return min((first - second) % PLACES, (second - first) % PLACES)


def kinds_of(book: dict) -> list[list[str]]:
    return [[word.kind for word in line] for line in described(book)]


def described(book: dict, first_lines: bool = True) -> list[list[Word]]:
    """
    The inner words (first and last left out) of every line of the book as kind, mark and run of `e`.
    """
    text = []
    for paragraphs in book.values():
        for paragraph in paragraphs:
            for line in paragraph:
                if not first_lines and line.line_in_para == 0:
                    continue

                inner = [describe(word) for word in line.words[1:-1]]
                if inner:
                    text.append(inner)

    return text


def describe(word: str) -> Word:
    """
    Kind by the first gallows or bench of the word; mark = which gallows, or `ch` / `sh` / `cXh`; run = number of
    `e` right after it, two and more together.
    """
    tokens = TOKEN.findall(word)
    for index, token in enumerate(tokens):
        if token in GALLOWS or token.endswith("h"):
            run = 0
            while index + 1 + run < len(tokens) and tokens[index + 1 + run] == "e":
                run += 1

            kind = "gallows" if token in GALLOWS else "bench"
            mark = token if token in GALLOWS or token in ("ch", "sh") else "cXh"
            return Word(kind, mark, min(run, 2), -1)

    return Word("other", "", 0, -1)


def shown(word: Word) -> str:
    return "-" if word.kind == "other" else f"{word.kind[0].upper()}:{word.mark}:{word.run}"


@dataclass(frozen=True)
class Word:
    kind: str
    mark: str | int
    run: int
    letter: int


@dataclass(frozen=True)
class Verdict:
    neighbours: float
    per_use: float
    use_z: float
    use_reach: int
    per_word: float
    word_z: float
    word_reach: int
    deals: int
    pairs: int


if __name__ == "__main__":
    main()
