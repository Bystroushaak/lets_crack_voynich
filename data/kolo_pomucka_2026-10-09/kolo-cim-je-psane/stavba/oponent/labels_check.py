"""
Do the words of the wheel of f57v look like labels in the shapes the documents already know labels by?
(Opponent's check of the finder's summary "by its own words the wheel is like the labels"; RemoteFox, 9 Oct
2026: are the words of the aid enciphered the same way as the labels.)

Question  The finder compares the wheel with the labels by one number, the share of words that stand nowhere
          else. The documents know labels by their shape (PROPERTIES.md, "Popisky a obrazky" and "Sev mezi
          slovy"; docs/FACTS.md I1, I2, D16, D9): a label mostly begins with o and a tall glyph (ok-, ot-),
          does not begin with q, ends in y twice as often as a word inside a line and almost never in ey or
          eey. Do the words of the wheel have those shapes, and its glyphs the share of the row of seventeen
          the labels have (build_check.py found the wheel under the labels there)?
Measures  For a set of words, the share that: begins with o and a tall glyph (k t p f or one of them in a
          bench); begins with q; ends in y; ends in ey or eey; and the share of the glyphs of the different
          words that are signs of the row of seventeen (o l d r k m f p t y).
          None of them was chosen after looking at the wheel but the last, which the finder printed.
Sets      the 65 words of the wheel; the 48 words of rings 1 and 3; the 10 of the centre and outside.
Null      As many units (two glyphs and more, without noise, f57v left out) drawn from one kind of text and
          one hand, DRAWS times: labels of hands 1, 2 and 4 and all labels, circles and rays, paragraphs of
          hand 1. Printed: the median and the range of the draws and the share of the draws as high as the
          wheel or higher.
Control   Known answer: draws of labels against the draws of circles and the other way round, how often a
          draw lies outside the middle 95 % of the other kind. That is what the size of the set can tell.

Prediction (written before the run): the rings do not look like labels: fewer words in o and a tall glyph
(under the 2.5 % bound of the labels), more in ey and eey; the ten words of the centre do (inside the labels
on all four shapes). Sets of 48 tell labels from circles on the beginning in o and a tall glyph in most
draws, sets of 10 seldom.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<the finder's folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/labels_check.py > <this folder>/labels_check_run.txt
"""

from __future__ import annotations

import corpus
import random
import material
import statistics
from collections import defaultdict

DRAWS = 3000
POWER = 1000
TALL = ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh")
ROW = frozenset("oldrkmfpty")
SETS = {"the whole wheel": ("1", "3", "4", material.CENTRE, material.OUTSIDE), "rings 1 and 3": ("1", "3"), "centre and the word outside": (material.CENTRE, material.OUTSIDE)}
POOLS = ("labels", "labels, hand 1", "labels, hand 2", "labels, hand 4", "circles and rays", "paragraphs of hand 1")

Glyphs = tuple[str, ...]


def main() -> None:
    words = material.wheel_words()
    pools = pools_of_the_book()
    dealer = random.Random("labels check")
    print("units of two glyphs and more, without noise, f57v left out: " + ", ".join(f"{name} {len(pools[name])}" for name in POOLS) + "\n")
    for said, rings in SETS.items():
        sample = [corpus.glyphs_of(word.text, False) for word in words if word.ring in rings]
        print(f"# {said}: {len(sample)} words\n")
        print(f"  {'shape':<34}{'wheel':>7}   " + "".join(f"{name:<34}" for name in POOLS))
        nulls = {name: {shape: sorted(measure(dealer.sample(pools[name], len(sample))) for _ in range(DRAWS)) for shape, measure in SHAPES.items()} for name in POOLS}
        for shape, measure in SHAPES.items():
            seen = measure(sample)
            cells = []
            for name in POOLS:
                null = nulls[name][shape]
                cells.append(f"{null[len(null) // 40]:.0%} / {statistics.median(null):.0%} / {null[-len(null) // 40]:.0%}; {sum(value >= seen for value in null) / len(null):>4.0%} as high")
            print(f"  {shape:<34}{seen:>7.1%}   " + "".join(f"{cell:<34}" for cell in cells))
        print("\n  known answer: how often a draw of one kind lies outside the middle 95 % of the draws of the other")
        for shape, measure in SHAPES.items():
            cells = []
            for one, other in (("labels", "circles and rays"), ("circles and rays", "labels"), ("labels", "paragraphs of hand 1")):
                null = nulls[other][shape]
                low, high = null[len(null) // 40], null[-len(null) // 40]
                values = [measure(dealer.sample(pools[one], len(sample))) for _ in range(POWER)]
                cells.append(f"{one} against {other}: {sum(value < low or value > high for value in values) / len(values):.0%}")
            print(f"    {shape:<34}" + "; ".join(cells))
        print()


def pools_of_the_book() -> dict[str, list[Glyphs]]:
    out: dict[str, list[Glyphs]] = defaultdict(list)
    for token in corpus.tokens():
        unit = corpus.glyphs_of(token.written, False)
        if token.page == material.WHEEL or token.noise != "-" or len(unit) < 2:
            continue

        if token.kind == "L":
            out["labels"].append(unit)
            out[f"labels, hand {token.hand}"].append(unit)
        elif token.kind in "CR":
            out["circles and rays"].append(unit)
        elif token.hand == "1":
            out["paragraphs of hand 1"].append(unit)
    return out


def begins_o_tall(units: list[Glyphs]) -> float:
    return sum(unit[0] == "o" and unit[1] in TALL for unit in units) / len(units)


def begins_q(units: list[Glyphs]) -> float:
    return sum(unit[0] == "q" for unit in units) / len(units)


def ends_y(units: list[Glyphs]) -> float:
    return sum(unit[-1] == "y" for unit in units) / len(units)


def ends_ey(units: list[Glyphs]) -> float:
    return sum(unit[-2:] == ("e", "y") for unit in units) / len(units)


def of_row(units: list[Glyphs]) -> float:
    glyphs = [glyph for unit in set(units) for glyph in unit]
    return sum(glyph in ROW for glyph in glyphs) / len(glyphs)


SHAPES = {
    "begins with o and a tall glyph": begins_o_tall,
    "begins with q": begins_q,
    "ends in y": ends_y,
    "ends in ey or eey": ends_ey,
    "glyphs of the row of seventeen": of_row,
}


if __name__ == "__main__":
    main()
