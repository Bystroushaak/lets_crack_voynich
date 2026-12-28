"""
Does the ending, or the beginning, sort a word into a class after the cut? (RemoteFox, 5 Oct 2026)

Question: docs/FACTS.md P12 (scripts/grammar_tests2.py, T4) said on the words as written: words with the same
ending keep similar company mainly on the right, which is the seam; real languages have it on the left; the
ending does not sort a word into a class. A fifth of the written words may be two words, and the cut takes many
endings off as words of their own. Does P12 hold on the cut text, and what do real languages show after the
same damage?

Method: the functions of grammar_tests2.py as they are (row: cosine of the PPMI vectors of the left and of the
right neighbours, pairs of frequent word types with the same ending and another core against pairs that share
neither; "same start": the beginning of the word held fixed, since the left neighbour sees the beginning
through the seam; bits: what the ending of a word says about the ending of the word before it once its own
beginning is known). Parts of the word by word_parts.split; in a language the last two letters stand for the
ending and the first two for the beginning.

beginning  The same test turned round: pairs with the same beginning and another core against pairs that
           share neither, and with the end of the word held fixed (ending and last core glyph), since the
           right neighbour sees the end through the seam. Here the seam is on the left (the end of the word
           before steers the beginning), so a beginning that sorts words would show on the right.

Texts: language B and A of the manuscript in the forms of cut_texts.FORMS (as transcribed, nothing merged, as
the original read them), and the texts of cut_texts.LANGUAGES in its CONDITIONS (as written, glued by the habit
of the manuscript, glued and cut by the analogous rule, glued and cut with the errors of the careful cut, not
glued but cut).

permuted   For the cut forms of the manuscript one more row: the written words of every page permuted among
           places whose written word has the same first and last glyph, each with its cut kept
           (cut_texts.units_seam_kept). The order of the written words is gone there; what the row still
           shows is made by the seam and by the inside of the written words that the cut laid open.

Controls: the shuffle of the original (words shuffled inside the page among places of the same kind: first,
inner, last of a line) stands in brackets as mean ± sd; the languages are the known answer (the ending sorts
words there) and show how much of it is left after gluing and cutting; the planted signal of the original is
run on every form of the manuscript by cut_grammar_tests.py.

Rows are stored in cut_cache/; a stopped run goes on where it was.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/cut_endings.py > cut_endings_run.txt
"""

from __future__ import annotations

import random
import grammar_tests2
from cut_texts import FORMS
from typing import Callable
from word_parts import split
from cut_texts import language
from cut_texts import words_of
from cut_texts import CUT_FORMS
from cut_texts import LANGUAGES
from cut_texts import CONDITIONS
from cut_texts import manuscript
from cut_texts import stored_print
from cut_texts import units_seam_kept

SHUFFLES = 30
LANGUAGE_SHUFFLES = 5

Text = list[list[list]]


def main() -> None:
    texts = list(all_texts())
    header = f"     {'':<28}{'left':>22}{'right':>22}{'left, same start':>24}{'right, same start':>24}   types"
    print(f"ending: cosine of contexts, same ending / nothing shared; real (mean ± sd of the page shuffles: {SHUFFLES} for the manuscript, {LANGUAGE_SHUFFLES} for a language)")
    print(header)
    for name, read, keys, _, shuffles in texts:
        stored_print(f"endings ending {name}", lambda: grammar_tests2.row(name[:27], read(), keys, shuffles))

    print("\nbeginning: cosine of contexts, same beginning / nothing shared; \"same start\" here holds the end of the word fixed")
    print(header.replace("same start", "same end  "))
    for name, read, _, keys, shuffles in texts:
        stored_print(f"endings beginning {name}", lambda: grammar_tests2.row(name[:27], read(), keys, shuffles))

    print("\nending in bits: what the ending says about a neighbour, in thousandths of a bit: real (permuted mean ± sd)")
    print(f"     {'':<28}{'prev ending':>16}{'prev ending | start':>22}{'prev ending | stem':>22}{'two places apart':>22}{'prev core | start':>22}{'next start (seam)':>20}")
    for name, read, keys, _, shuffles in texts:
        stored_print(f"endings bits {name}", lambda: grammar_tests2.bits(name[:27], read(), keys, shuffles))


def all_texts() -> list[tuple[str, Callable[[], Text], Callable, Callable, int]]:
    out = []
    for name in "BA":
        for form in FORMS:
            out.append((f"Voynich {name} {form}", lambda name=name, form=form: long_lines(words_of(manuscript(form, language=name, merged=False))), grammar_tests2.glyph_keys, beginning_of_glyphs, SHUFFLES))
            if form in CUT_FORMS:
                out.append((f"  {name} {form}, permuted", lambda name=name, form=form: long_lines(words_of(units_seam_kept(manuscript(form, language=name, merged=False), random.Random(1)))), grammar_tests2.glyph_keys, beginning_of_glyphs, SHUFFLES))
    for name in LANGUAGES:
        for condition in CONDITIONS:
            label = f"{name.split('_')[0]} {name.split('_')[1][:12]} {condition}"
            out.append((label, lambda name=name, condition=condition: spelled(language(name, condition)), grammar_tests2.letter_keys, beginning_of_letters, LANGUAGE_SHUFFLES))
    return out


def long_lines(pages: Text) -> Text:
    return [[line for line in page if len(line) > 1] for page in pages]


def spelled(pages: list) -> Text:
    return long_lines([[["".join(w) for w in line] for line in page] for page in words_of(pages)])


def beginning_of_glyphs(word: tuple) -> tuple:
    """
    The keys of grammar_tests2.glyph_keys with the two ends of the word changed over: the beginning stands
    where the ending stood, and the end of the word where the start stood.
    """
    prefix, core, ending = split(word)
    return core[-1:] + ending, core, prefix, bool(prefix), core + ending


def beginning_of_letters(word: str) -> tuple:
    return word[-2:], word[2:], word[:2], len(word) > 3, word[2:]


if __name__ == "__main__":
    main()
