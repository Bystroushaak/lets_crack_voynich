"""
Do the words right before a group of marks on the wheel of f57v end as the last words of lines of the book end?

Seen in the print of line_edges.py, not predicted: of the 21 words of rings 1 and 3 that stand right before
marks six end in s, of the other 27 two. If a run of words between two groups of marks is a line of the book,
the last glyph that marks the end of a run should be the last glyph that marks the end of a line.

Measure   The last glyph of a word (as transcribed; sh is a glyph of its own) by the place of the word: on the
          wheel right before marks against the other words of rings 1 and 3; in the book the last word of a
          piece of writing (a line, or the part of a line on one side of a drawing) against the words inside,
          text of paragraphs, pieces of two words and more, words of noise left out.
Null      Wheel: the words dealt anew among the places of their ring, DEALS times; printed for the glyph s
          (chosen after looking, so the share is no test) and for every last glyph the wheel has.
Known     The book: the ending m, which is known to stand at the end of lines (docs/FACTS.md E4), must come
answer    out many times as common in last words as inside.

Prediction (poznamky.txt, before the run): the ending s is about twice as common at the end of a piece of
writing as inside in the paragraphs of hand 1; if it is not, the reading "a run is a line" loses a support.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/endings_at_edges.py > <this folder>/endings_at_edges_run.txt
"""

from __future__ import annotations

import bisect
import corpus
import places
import random
import material
from collections import Counter

DEALS = 5000
HANDS = {"hand 1": "1", "hands 2 and 3": "23", "all hands": "12345-"}
SHOWN = ("s", "m", "y", "o", "d", "l", "r", "n")


def main() -> None:
    layout = places.Layout()
    words = {ring: [item.text for item in layout.words[ring]] for ring in places.TEXT_RINGS}
    last = {ring: [bool(after) for after in layout.marks_after[ring]] for ring in places.TEXT_RINGS}
    before = Counter(final(text) for ring in words for text, edge in zip(words[ring], last[ring]) if edge)
    others = Counter(final(text) for ring in words for text, edge in zip(words[ring], last[ring]) if not edge)
    dealer = random.Random("endings")
    deals = [{ring: dealer.sample(found, len(found)) for ring, found in words.items()} for _ in range(DEALS)]
    print("# The wheel: the last glyph of a word of rings 1 and 3, right before marks and elsewhere\n")
    print(f"  {'glyph':<7}{'before marks':>14}{'elsewhere':>11}{'dealt, mean before marks':>26}{'as many or more':>17}")
    for glyph in sorted(before | others, key=lambda glyph: -(before[glyph] + others[glyph])):
        null = sorted(sum(final(text) == glyph for ring in deal for text, edge in zip(deal[ring], last[ring]) if edge) for deal in deals)
        print(f"  {glyph:<7}{before[glyph]:>8} of {sum(before.values())}{others[glyph]:>5} of {sum(others.values())}{sum(null) / len(null):>26.2f}{(len(null) - bisect.bisect_left(null, before[glyph])) / len(null):>17.1%}")
    print()

    print("# The book: the last glyph of a word by its place in its piece of writing (text of paragraphs)\n")
    for said, hands in HANDS.items():
        by_place: dict[str, Counter] = {"inside": Counter(), "last": Counter(), "first": Counter()}
        for token in corpus.tokens():
            if token.kind != "P" or token.noise != "-" or token.hand not in hands or token.part_length < 2 or token.page == material.WHEEL:
                continue

            place = "last" if token.part_place == token.part_length else "first" if token.part_place == 1 else "inside"
            by_place[place][final(token.written)] += 1
        totals = {place: sum(found.values()) for place, found in by_place.items()}
        print(f"  {said}: last words {totals['last']}, words inside {totals['inside']}")
        print(f"    {'glyph':<7}{'last':>8}{'inside':>9}{'last over inside':>18}")
        for glyph in SHOWN:
            share_last, share_inside = by_place["last"][glyph] / totals["last"], by_place["inside"][glyph] / totals["inside"]
            print(f"    {glyph:<7}{share_last:>8.1%}{share_inside:>9.1%}{share_last / share_inside:>18.2f}")
        print()


def final(text: str) -> str:
    return corpus.glyphs_of(text, False)[-1]


if __name__ == "__main__":
    main()
