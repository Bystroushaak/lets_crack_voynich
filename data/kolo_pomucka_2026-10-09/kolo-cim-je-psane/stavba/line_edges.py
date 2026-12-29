"""
Does a run of words between two groups of marks on the wheel of f57v end the way a line of the book ends?

Found on the way, not predicted: places.py showed that the word right before a group of marks is one of the
wheel's own words 12 times of 21, the word right behind one 9 times. In the book the last word of a line is
the odd one (written once two to three times as often as a word inside, docs/FACTS.md A26, A27) and a glyph
is added before the first word of a line. If the marks of the wheel are that glyph written apart, a run of
words between two groups of marks is a line.

Measure   A word of rings 1 and 3 is last when marks follow it, first when marks stand before it and none
          after it, inside otherwise. The edge is the share of odd words among the last ones minus their
          share among the others. Odd is taken two ways: not one word of the pattern (unglued.fits), and a
          word the book does not have (for a word of the book: written once in the form).
Known     The book, where the edge of the line is known: the text of paragraphs by pieces of writing (a line,
answer    or the part of a line on one side of a drawing; pieces of two words and more). As many last words,
          first words and words inside as the wheel has are drawn DRAWS times, from hand 1 (the hand of the
          wheel) and from all hands. Printed: the edge of the book in such samples, where the wheel lies
          among them, and how often such a sample of the book is flagged against the null.
Null      The same number of words all drawn from the words inside pieces of writing: no edge. A sample is
          flagged when at most FLAGGED of the null has an edge as high. The deal of the labels inside the
          rings (places.py) is the other null and is printed again here for the two ways of odd.
Forms     The book as written and clean (the letter before the first word of a line taken off), nothing
          merged; "written once" is counted in the form over the whole book without f57v.
Length    Added after the first run: a longer word is odd more often. Printed: the length of the words before
          marks against the others (null: the words dealt anew in their ring), and the count of odd words
          before marks against the words dealt only among the places of words of their ring and of their
          length (up to four glyphs, LONG and more).

Prediction (poznamky.txt, before the first run): the book has an edge of 0.10 to 0.15 in samples of this
size and the wheel (0.43 by the pattern, 0.39 by the words it has for itself) lies in their upper twentieth;
the test sees the edge of the book in under 30 % of the samples.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/line_edges.py > <this folder>/line_edges_run.txt
"""

from __future__ import annotations

import bisect
import corpus
import places
import random
import unglued
import material
import statistics
from typing import Callable

DRAWS = 5000
FLAGGED = 0.05
PLACES = ("first", "inside", "last")
HANDS = {"hand 1": "1", "all hands": "12345-"}
BOOK_FORMS = ("written", "clean")
LONG = 5

Sample = dict[str, list[bool]]


def main() -> None:
    layout = places.Layout()
    by_place = wheel_by_place(layout)
    print("# The runs of rings 1 and 3 between groups of marks\n")
    for place in PLACES:
        print(f"  {place:<7}{len(by_place[place]):>3} words: " + " ".join(by_place[place]))
    sizes = {place: len(found) for place, found in by_place.items()}
    print()

    dealer = random.Random("line edges")
    for form in BOOK_FORMS:
        text_of = (lambda token: token.written) if form == "written" else (lambda token: token.stem)
        counts = material.counts(form, False)
        odd_of: dict[str, tuple[Callable[[str], bool], Callable[[str], bool]]] = {
            "not of the pattern": (lambda text: not unglued.fits(corpus.glyphs_of(text, True)), lambda text: not unglued.fits(corpus.glyphs_of(text, True))),
            "the book does not have it": (lambda text, counts=counts: counts[text] == 0, lambda text, counts=counts: counts[text] == 1),
        }
        for said, (odd_on_wheel, odd_in_book) in odd_of.items():
            wheel = {place: [odd_on_wheel(text) for text in found] for place, found in by_place.items()}
            print(f"# Form {form}; odd: {said}\n")
            print("  wheel: " + ", ".join(f"{place} {sum(wheel[place])} of {len(wheel[place])}" for place in PLACES) + f"; edge {edge(wheel):+.3f}")
            for hands, wanted in HANDS.items():
                book = book_by_place(text_of, odd_in_book, wanted)
                shares = ", ".join(f"{place} {sum(book[place]) / len(book[place]):.1%} of {len(book[place])}" for place in PLACES)
                with_edge = sorted(edge(drawn(book, sizes, dealer)) for _ in range(DRAWS))
                inside = {place: book["inside"] for place in PLACES}
                null = sorted(edge(drawn(inside, sizes, dealer)) for _ in range(DRAWS))
                fresh = [edge(drawn(inside, sizes, dealer)) for _ in range(DRAWS // 5)]
                seen = edge(wheel)
                print(f"  book, {hands}: {shares}")
                print(f"    edge in samples of the book of the size of the wheel: 2.5 % {with_edge[len(with_edge) // 40]:+.3f}, median {statistics.median(with_edge):+.3f}, 97.5 % {with_edge[-len(with_edge) // 40]:+.3f}; samples with an edge as high as the wheel's or higher {as_much(seen, with_edge):.1%}")
                print(f"    null (all words from inside): 2.5 % {null[len(null) // 40]:+.3f}, median {statistics.median(null):+.3f}, 97.5 % {null[-len(null) // 40]:+.3f}; as high as the wheel's or higher {as_much(seen, null):.2%}; fresh null samples flagged {sum(as_much(found, null) <= FLAGGED for found in fresh) / len(fresh):.1%}; samples of the book flagged {sum(as_much(found, null) <= FLAGGED for found in with_edge) / len(with_edge):.1%}")
            print()
    length_at_the_edge(layout, dealer)


def length_at_the_edge(layout: places.Layout, dealer: random.Random) -> None:
    """
    Is the edge only the length of the word? A longer word is more often odd, and the words before marks may
    simply be the longer ones.
    """
    print("# Is it the length of the word?\n")
    words = {ring: [item.text for item in layout.words[ring]] for ring in places.TEXT_RINGS}
    last = {ring: [bool(after) for after in layout.marks_after[ring]] for ring in places.TEXT_RINGS}
    length = lambda text: len(corpus.glyphs_of(text, False))
    gap = lambda found: statistics.fmean(length(text) for ring in found for text, edge in zip(found[ring], last[ring]) if edge) - statistics.fmean(length(text) for ring in found for text, edge in zip(found[ring], last[ring]) if not edge)
    seen = gap(words)
    null = sorted(gap({ring: dealer.sample(found, len(found)) for ring, found in words.items()}) for _ in range(DRAWS))
    before = [length(text) for ring in words for text, edge in zip(words[ring], last[ring]) if edge]
    others = [length(text) for ring in words for text, edge in zip(words[ring], last[ring]) if not edge]
    print(f"  glyphs in a word right before marks {statistics.fmean(before):.2f}, in the other words {statistics.fmean(others):.2f}; difference {seen:+.2f}; the words dealt anew in their ring give as much or more in {as_much(seen, null):.1%}")

    odd_ways = {"not of the pattern": lambda text: not unglued.fits(corpus.glyphs_of(text, True)), "the book does not have it": lambda text: material.stands_elsewhere(text) == 0}
    for said, odd in odd_ways.items():
        cells = []
        for label, wanted in (("up to four glyphs", lambda size: size <= LONG - 1), (f"{LONG} glyphs and more", lambda size: size >= LONG)):
            mine = [(odd(text), edge) for ring in words for text, edge in zip(words[ring], last[ring]) if wanted(length(text))]
            cells.append(f"{label}: before marks {sum(found for found, edge in mine if edge)} of {sum(edge for _, edge in mine)}, elsewhere {sum(found for found, edge in mine if not edge)} of {sum(not edge for _, edge in mine)}")
        count = lambda found: sum(odd(text) for ring in found for text, edge in zip(found[ring], last[ring]) if edge)
        null = sorted(count({ring: dealt_by_length(found, length, dealer) for ring, found in words.items()}) for _ in range(DRAWS))
        print(f"  odd: {said}; " + "; ".join(cells))
        print(f"    odd words right before marks {count(words)}; the words dealt anew among the places of words of their ring and of their length (short or long) {sum(null) / len(null):.2f}, as many or more {as_much(count(words), null):.1%}")
    print()


def dealt_by_length(found: list[str], length: Callable[[str], int], dealer: random.Random) -> list[str]:
    out = list(found)
    for long in (False, True):
        at = [place for place, text in enumerate(found) if (length(text) >= LONG) == long]
        mixed = [found[place] for place in at]
        dealer.shuffle(mixed)
        for place, text in zip(at, mixed):
            out[place] = text
    return out


def wheel_by_place(layout: places.Layout) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {place: [] for place in PLACES}
    for ring in places.TEXT_RINGS:
        for item, before, after in zip(layout.words[ring], layout.marks_before[ring], layout.marks_after[ring]):
            out["last" if after else "first" if before else "inside"].append(item.text)
    return out


def book_by_place(text_of: Callable[[corpus.Token], str], odd: Callable[[str], bool], hands: str) -> Sample:
    """
    Whether a word of the text of paragraphs is odd, by its place in its piece of writing; pieces of one
    word and words of noise are left out.
    """
    out: Sample = {place: [] for place in PLACES}
    for token in corpus.tokens():
        if token.kind != "P" or token.noise != "-" or token.hand not in hands or token.part_length < 2 or token.page == material.WHEEL:
            continue

        place = "last" if token.part_place == token.part_length else "first" if token.part_place == 1 else "inside"
        out[place].append(odd(text_of(token)))
    return out


def drawn(book: Sample, sizes: dict[str, int], dealer: random.Random) -> Sample:
    return {place: dealer.choices(book[place], k=size) for place, size in sizes.items()}


def edge(sample: Sample) -> float:
    others = sample["first"] + sample["inside"]
    return sum(sample["last"]) / len(sample["last"]) - sum(others) / len(others)


def as_much(seen: float, null: list[float]) -> float:
    return (len(null) - bisect.bisect_left(null, seen)) / len(null)


if __name__ == "__main__":
    main()
