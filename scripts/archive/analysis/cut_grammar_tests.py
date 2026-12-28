"""
The grammar tests that exist, run again on the text with the glued words cut apart (RemoteFox, 5 Oct 2026)

Question: the tests behind docs/gramatika/SYNTEZA.md (docs/FACTS.md P9 to P14) and the class scripts read the
words as written. Do their numbers hold when a fifth of the written words is cut in two?

Method: nothing is measured here in a new way. The functions of scripts/grammar_tests.py, grammar_tests2.py,
class_search.py, hidden_class.py and stable_classes.py are called as they are; only the words they are given
come from scripts/corpus.py in four forms (cut_texts.FORMS: written, clean, careful, loose). Pages are handed
over in the shape of label_pages.read (raw EVA, all loci), lines in the shape of lines.voynich_paragraphs
(free variants merged) where the original read them so.

Controls:
- the form "written" is first compared word by word with label_pages.read and with lines.voynich_paragraphs;
  its numbers must be the numbers of the originals (the seeds of the originals are fixed), so a difference
  in another form is the form and not this wrapper;
- every test keeps its own null and planted signal (shuffles, plants, period texts); the period texts are
  printed once, with the form "written" (they do not depend on the form). What the same tests give on real
  languages glued and cut is in cut_endings.py and cut_classes.py.

Tests, by the names of SYNTEZA.md: T2 and T2b (chol daiin, hand 1), T1 (labels of the bath section), T7 (do word
classes keep to pages), T4 and T4b (does the ending say where a word belongs), T5 (d as one layer), T6 (a word
of one entry in the recipes); class_search (held-out gain of the best 20 classes, language B and A),
hidden_class (classes two words apart, hands 1 to 3), stable_classes (quiet directions of endings and prefixes).
class_seam.py is not run: it makes the spaces regular by a vote of the glyphs around them, which undoes the
cut; cut_classes.py measures the same thing with the spaces of the form.

The blocks are stored in cut_cache/ (cut_texts.stored_print); a stopped run goes on where it was.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/cut_grammar_tests.py > cut_grammar_tests_run.txt
"""

from __future__ import annotations

import corpus
import random
import metrics
import class_search
import hidden_class
import grammar_tests
import grammar_tests2
import stable_classes
from cut_texts import FORMS
from label_pages import Line
from label_pages import Page
from label_pages import read
from word_parts import parts
from cut_texts import stored_print
from lines import voynich_paragraphs

HANDS = ("1", "2", "3")
PLANTS = (0.1, 0.3)

Word = tuple[str, ...]


def main() -> None:
    compare_with_old_readers()
    for form in FORMS:
        pages = pages_in(form)
        print(f"\n=== {form} ===")
        stored_print(f"grammar_t2_t1_t7_{form}", lambda: old_tests(pages))
        stored_print(f"grammar_t4_{form}", lambda: endings(pages, form == "written"))
        stored_print(f"grammar_t5_{form}", lambda: grammar_tests2.layer(pages, grammar_tests2.languages()))
        stored_print(f"grammar_t6_{form}", lambda: entries(pages, form == "written"))
        stored_print(f"grammar_class_search_{form}", lambda: best_classes(form))
        stored_print(f"grammar_hidden_class_{form}", lambda: classes_two_apart(form))
        stored_print(f"grammar_stable_classes_{form}", lambda: quiet_directions(form))


def compare_with_old_readers() -> None:
    old, new = read(), pages_in("written")
    different = 0
    loci = 0
    for name, page in old.items():
        mine = {line.locus: line.words for line in new[name].lines} if name in new else {}
        for line in page.lines:
            if line.words:
                loci += 1
                different += mine.get(line.locus) != line.words
    print(f"the form written against label_pages.read: {loci} loci with words, {different} read differently")
    for language in "BA":
        old_lines = [line for paragraph in voynich_paragraphs(language) for line in paragraph]
        new_lines = [line for paragraph in corpus.paragraphs(metrics.STACKS["written"] + ("merged",), language=language) for line in paragraph]
        print(f"the form written against lines.voynich_paragraphs, language {language}: {len(old_lines)} lines, {sum(a != b for a, b in zip(old_lines, new_lines)) + abs(len(old_lines) - len(new_lines))} read differently")


def pages_in(form: str) -> dict[str, Page]:
    """
    The whole transliteration in one form, in the shape label_pages.read gives: every locus, raw EVA.
    """
    pages: dict[str, Page] = {}
    for token in corpus.tokens():
        page = pages.setdefault(token.page, Page(token.page, token.picture, token.hand, token.quire))
        locus = f"{token.page}.{token.locus}"
        if not page.lines or page.lines[-1].locus != locus:
            page.lines.append(Line(locus, token.kind, []))
        page.lines[-1].words += corpus.words_of(token, metrics.STACKS[form])
    return pages


def old_tests(pages: dict[str, Page]) -> None:
    grammar_tests.order(pages)
    grammar_tests.placed(pages)
    grammar_tests.labels(pages)
    grammar_tests.spread(pages)


def endings(pages: dict[str, Page], with_period_texts: bool) -> None:
    """
    T4 and T4b as grammar_tests2.affinity runs them, on the manuscript; the period texts only when asked.
    """
    language = grammar_tests2.languages()
    texts = {name: [[line.words for line in page.lines if line.kind.startswith("P") and len(line.words) > 1] for page in pages.values() if language[page.name] == name] for name in "BA"}
    print(f"  T4: cosine of contexts, same ending / nothing shared; real, then mean and sd of {grammar_tests2.SHUFFLES} page shuffles")
    print(f"     {'':<28}{'left':>22}{'right':>22}{'left, same start':>24}{'right, same start':>24}   types")
    for name, text in texts.items():
        grammar_tests2.row(f"Voynich {name}", text, grammar_tests2.glyph_keys, grammar_tests2.SHUFFLES)
        rng = random.Random(11)
        base = grammar_tests2.mixed(text, rng)
        for share in PLANTS:
            grammar_tests2.row(f"  shuffled {name} + plant {share}", grammar_tests2.planted(base, share, rng), grammar_tests2.glyph_keys, 0)
    if with_period_texts:
        for name in grammar_tests2.period_texts():
            grammar_tests2.row(name[:27], period_pages(name), grammar_tests2.letter_keys, 5)

    print("\n  T4b: what the ending says about a neighbour, in thousandths of a bit: real (permuted mean ± sd)")
    print(f"     {'':<28}{'prev ending':>16}{'prev ending | start':>22}{'prev ending | stem':>22}{'two places apart':>22}{'prev core | start':>22}{'next start (seam)':>20}")
    for name, text in texts.items():
        grammar_tests2.bits(f"Voynich {name}", text, grammar_tests2.glyph_keys, grammar_tests2.SHUFFLES)
        rng = random.Random(11)
        base = grammar_tests2.mixed(text, rng)
        grammar_tests2.bits(f"  shuffled {name}", base, grammar_tests2.glyph_keys, grammar_tests2.SHUFFLES)
        for share in PLANTS:
            grammar_tests2.bits(f"  shuffled {name} + plant {share}", grammar_tests2.planted(base, share, rng), grammar_tests2.glyph_keys, grammar_tests2.SHUFFLES)
    if with_period_texts:
        for name in grammar_tests2.period_texts():
            grammar_tests2.bits(name[:27], period_pages(name), grammar_tests2.letter_keys, 5)


def period_pages(name: str) -> list[list[list[str]]]:
    words = grammar_tests2.read_text(name)[: grammar_tests2.SAMPLE]
    lines = [words[at : at + 10] for at in range(0, len(words), 10)]
    return [lines[at : at + 30] for at in range(0, len(lines), 30)]


def entries(pages: dict[str, Page], with_period_texts: bool) -> None:
    kept = grammar_tests2.ENTRIES
    if not with_period_texts:
        grammar_tests2.ENTRIES = ()

    try:
        grammar_tests2.entries(pages)
    finally:
        grammar_tests2.ENTRIES = kept


def best_classes(form: str) -> None:
    """
    class_search.report on the manuscript; the original draws all its texts from one stream of random numbers
    starting with language B, so only the first row of the form written is the stored number to the digit.
    """
    rng = random.Random(21)
    print(f"  class_search: {'':<20}{'train MI':>10}{'held-out gain':>15}   (bits/word; K={class_search.K}, word types seen {class_search.MIN_COUNT} times and more)")
    for language in "BA":
        lines = [["".join(w) for w in line] for paragraph in corpus.paragraphs(metrics.STACKS[form] + ("merged",), language=language) for line in paragraph]
        class_search.report(f"Voynich {language}", lines, rng)
        class_search.report(f"Voynich {language} interior", [line[1:-1] for line in lines if len(line) > 4], rng)


def classes_two_apart(form: str) -> None:
    print(f"  hidden_class: dependence two words apart under the best split into {hidden_class.CLASSES} classes, held out, above the shuffled line (mbit): total = same class + different classes")
    for hand in HANDS:
        lines = [["".join(w) for w in line] for line in corpus.lines(metrics.STACKS[form] + ("merged",), kind="P", hands=hand)]
        hidden_class.show(f"Voynich hand {hand}", hidden_class.measure(lines, random.Random(137)))


def quiet_directions(form: str) -> None:
    rng = random.Random(53)
    print(f"  stable_classes: blocks of {stable_classes.SIZE} words; quiet = eigenvalue inside the band of the shuffled stream")
    print(f"  {'':<44}{'blocks':>7}{'quiet':>7}{'of':>4}   swing of the 5 quietest and 3 loudest directions (x shuffled)")
    for language in "BA":
        words = [parts(w) for paragraph in corpus.paragraphs(metrics.STACKS[form] + ("merged",), language=language) for line in paragraph for w in line]
        for index, slot in ((2, "endings"), (0, "prefixes")):
            stable_classes.report(f"Voynich {language} {slot}", [word[index] for word in words], rng)


if __name__ == "__main__":
    main()
