"""
The texts for the grammar tests after the cut: the manuscript in four forms, real languages glued and cut again (RemoteFox, 5 Oct 2026)

Question: the grammar attempts (docs/gramatika/SYNTEZA.md) read the words as written. A fifth of the written
words may be two words (docs/FACTS.md A17, A18). The scripts cut_grammar_tests.py, cut_classes.py, cut_endings.py
and cut_parallels.py ask whether the verdicts hold on the text with the glued words cut apart. This module gives
them the texts, the controls and the nulls, so that every script cuts and shuffles the same way.

A text is pages of lines of units; a unit is one written word as the tuple of the words it is cut into (one
word when it is not cut). So every measure can tell a pair of neighbours inside one written word from a pair
across a written space, and a null can shuffle the written words and keep the cut.

Manuscript  corpus.tokens() read once, the layers of metrics.STACKS: written (only the unreadable words left
            out), clean (noise, letters), careful (clean + the careful cut; the main form), loose (clean + the
            loose cut). The form "cut to the end" (pieces) is not used: it cannot tell the manuscript from
            scrambled glyphs (docs/pozorovani/recenze_2026-10-06_b.md). Free variants merged on reading when
            asked (t->k, f->p, sh->ch, ii->i as corpus.py merges them).
Classes     shape_class: the five classes of SYNTEZA.md by the shape of the word (word_parts.split): K core
            begins with a tall glyph, C core begins with a bench, X a tall glyph grown into the bench, D d or s
            and an ending with no core, P a bare ending or one glyph, and the rest.
Languages   A text of data/period as written (W); with its short words glued to the next word by the habit of
            the manuscript (G): the short words of the language (at most SHORT letters, at least PIECE_SHARE of
            the words) get the gluing shares of the front pieces of the manuscript by rank of frequency, scaled
            so that GLUED of the written words are glued (the share the careful cut finds in the manuscript);
            glued and cut again by a rule that sees only the glued text (GC, the analogue of the careful cut:
            a piece that the text also writes apart, a rest that stands alone, and the whole word no commoner
            than the apart spelling allows; a language has many more different words than the manuscript, so
            the rest has to stand alone once, not twice, and the rule still gives back fewer boundaries than
            the careful cut does); glued and cut with the errors the careful cut has on its own check (GO,
            docs/FACTS.md A18: RIGHT of the glued boundaries given back, the others missed, BESIDE of the
            whole words cut at a random place; this form knows the truth and is the same damage by
            construction); and as written cut by the loose analogue (WL: every word that is a common short
            word and a standing word): nothing was glued there, so every cut makes two words out of one and
            the control shows what a cut alone makes of the inside of words.
            Only front pieces are glued (the manuscript also glues tails); a language word is a tuple of letters.
Nulls       line_shuffled (words shuffled inside the line), seam_kept (words of a page permuted among places
            with the same first and last glyph: keeps the seam and the page), and the same two on the written
            words with their cut kept (units_line_shuffled, units_seam_kept): what is left there is made by
            the cut and the seam, not by the order of the written words.

One more form serves the test of spacing in cut_classes.py (GH): glued by a habit that looks at the first letter
of the next word (HABIT times the share before half of the letters, 1 / HABIT before the others) and cut with
the errors of the careful cut. There the glued and the apart places differ, but only through that letter.

stored_print keeps what a block of a run printed in cut_cache/ and stored_value what it computed, so that a
long run can be stopped and started again; delete the file of a block to run it again.

The run prints the forms, the shape classes in every form, lines before and after the cut, and how well the
language rules give back the known boundaries.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/cut_texts.py > cut_texts_run.txt
"""

from __future__ import annotations

import io
import sys
import json
import corpus
import random
import metrics
import contextlib
from pathlib import Path
from typing import Callable
from word_parts import split
from lm_gain import read_text
from unglued import glue_rates
from collections import Counter
from collections import defaultdict
from unglued import manuscript_cutter

FORMS = ("written", "clean", "careful", "loose")
CUT_FORMS = ("careful", "loose")
CONDITIONS = ("W", "G", "GC", "GO", "WL")
CONDITION_NAMES = {"W": "as written", "G": "glued", "GC": "glued, cut carefully", "GO": "glued, cut with the errors of the careful cut", "WL": "not glued, cut loosely"}
LANGUAGES = (
    "latin_platearius_practica",
    "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento",
    "me_lanfrank_science_of_cirurgie",
    "enhg_hortus_sanitatis_johann_wonnecke_von_cube_kaub",
    "oldczech_bible_kladrubska_pentateuch",
    "hungarian_muncheni_kodex",
    "hebrew_rashi_torah",
    "arabic_razi_mansuri",
)
SIZE = 24_000
LINE = 10
PAGE = 30
SHORT = 3
SHORT_GLYPHS = 2
PIECE_SHARE = 0.001
REST_FLOOR = 1
RIGHT = 0.85
BESIDE = 0.018
HABIT = 2.0
APART = 0.05
LEAST = 0.25
GLUED = 0.18
RATE_CAP = 0.90
TALL = ("k", "t", "p", "f")
BENCH = ("ch", "sh")
BENCH_TALL = ("ckh", "cth", "cph", "cfh")
CLASSES = ("K", "C", "X", "D", "P", "other")
CACHE = Path("cut_cache")
SHOWN = (("f34v", "6"), ("f50r", "4"), ("f58v", "20"), ("f3r", "3"), ("f15v", "11"), ("f75r", "13"), ("f80r", "13"), ("f84v", "8"), ("f106r", "30"), ("f107r", "9"), ("f111v", "39"), ("f113r", "38"))

Word = tuple[str, ...]
Unit = tuple[Word, ...]
Line = list[Unit]
Page = list[Line]


def main() -> None:
    print("the manuscript, text of paragraphs, free variants merged")
    print(f"  {'form':<10}{'language':>9}{'words':>8}{'different':>11}{'cut words':>11}   share of the words by shape class: " + " ".join(f"{name:>6}" for name in CLASSES))
    for language in "BA":
        for form in FORMS:
            pages = manuscript(form, language=language)
            words = [w for page in pages for line in page for unit in line for w in unit]
            cut = sum(len(unit) > 1 for page in pages for line in page for unit in line)
            seen = Counter(shape_class(w) for w in words)
            print(f"  {form:<10}{language:>9}{len(words):>8}{len(set(words)):>11}{cut:>11}   {'':<35}" + " ".join(f"{seen[name] / len(words):>6.1%}" for name in CLASSES))

    print("\nthe commonest words of every shape class, language B: form, class, share of the words, words")
    for form in ("written", "careful", "loose"):
        words = [w for page in manuscript(form, language="B") for line in page for unit in line for w in unit]
        for name in CLASSES:
            mine = Counter(w for w in words if shape_class(w) == name)
            print(f"  {form:<10}{name:<7}{sum(mine.values()) / len(words):>6.1%}  " + ", ".join(f"{''.join(w)} {n}" for w, n in mine.most_common(14)))

    print("\nlines before and after the cut (as transcribed, nothing merged)")
    for page, locus in SHOWN:
        print(f"  {page}.{locus}")
        for form in FORMS:
            print(f"    {form:<10}{' '.join(''.join(w) for w in locus_words(page, locus, form))}")

    print(f"\nlanguages: short words (at most {SHORT} letters, at least {PIECE_SHARE:.1%} of the words) glued to the next word with the shares of the front pieces of the manuscript, scaled to {GLUED:.0%} glued written words")
    rates = manuscript_rates()
    print("  shares of the manuscript by rank (hands 2 and 3, careful cut): " + " ".join(f"{rate:.0%}" for rate in rates[:24]))
    for name in LANGUAGES:
        report_language(name)


def stored_print(name: str, block: Callable[[], None]) -> None:
    path = CACHE / f"{name}.txt"
    if not path.exists():
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            block()

        CACHE.mkdir(exist_ok=True)
        path.write_text(printed.getvalue())
    print(path.read_text(), end="")
    sys.stdout.flush()


def stored_value(name: str, compute: Callable[[], dict]) -> dict:
    path = CACHE / f"{name}.json"
    if not path.exists():
        value = compute()
        CACHE.mkdir(exist_ok=True)
        path.write_text(json.dumps(value))
    return json.loads(path.read_text())


def manuscript(form: str, language: str | None = None, hands: str | None = None, merged: bool = True) -> list[Page]:
    """
    The text of paragraphs in one form as pages of lines of units; lines that are left empty are dropped.
    """
    layers = metrics.STACKS[form] + (("merged",) if merged else ())
    pages: dict[str, dict[str, Line]] = {}
    for token in corpus.tokens():
        if token.kind != "P" or (language and token.language != language) or (hands and token.hand not in hands):
            continue

        unit = tuple(corpus.words_of(token, layers))
        if unit:
            pages.setdefault(token.page, {}).setdefault(token.locus, []).append(unit)
    return [list(lines.values()) for lines in pages.values()]


def locus_words(page: str, locus: str, form: str) -> list[Word]:
    return [w for token in corpus.tokens() if token.page == page and token.locus == locus for w in corpus.words_of(token, metrics.STACKS[form])]


def shape_class(word: Word) -> str:
    """
    The class of docs/gramatika/SYNTEZA.md (section 2) by the shape of the word.
    """
    prefix, core, _ = split(word)
    if len(word) == 1:
        return "P"

    if any(glyph in BENCH_TALL for glyph in core):
        return "X"

    if not core:
        return "D" if prefix in (("d",), ("s",)) else "P"

    if core[0] in TALL:
        return "K"
    return "C" if core[0] in BENCH else "other"


def words_of(pages: list[Page]) -> list[list[list[Word]]]:
    return [[[w for unit in line for w in unit] for line in page] for page in pages]


def inside_flags(pages: list[Page]) -> list[list[list[bool]]]:
    """
    For every word but the first of a line: does it stand in one written word with the word before it?
    """
    return [[[k > 0 for unit in line for k in range(len(unit))][1:] for line in page] for page in pages]


def short_frequent(words: list[Word], longest: int) -> set[Word]:
    seen = Counter(words)
    return {w for w, n in seen.items() if len(w) <= longest and n >= PIECE_SHARE * len(words)}


def line_shuffled(pages: list[list[list]], rng: random.Random) -> list[list[list]]:
    """
    The items of every line (words, or units) in a random order.
    """
    return [[rng.sample(line, len(line)) for line in page] for page in pages]


def seam_kept(pages: list[list[list[Word]]], rng: random.Random) -> list[list[list[Word]]]:
    """
    The words of a page permuted among the places whose word has the same first and the same last glyph.
    """
    out = []
    for page in pages:
        pools = defaultdict(list)
        for line in page:
            for word in line:
                pools[word[0], word[-1]].append(word)
        for pool in pools.values():
            rng.shuffle(pool)
        out.append([[pools[word[0], word[-1]].pop() for word in line] for line in page])
    return out


def units_seam_kept(pages: list[Page], rng: random.Random) -> list[Page]:
    """
    The written words of a page permuted among the places whose written word has the same first and last glyph;
    every written word keeps its cut.
    """
    out = []
    for page in pages:
        pools = defaultdict(list)
        for line in page:
            for unit in line:
                pools[unit[0][0], unit[-1][-1]].append(unit)
        for pool in pools.values():
            rng.shuffle(pool)
        out.append([[pools[unit[0][0], unit[-1][-1]].pop() for unit in line] for line in page])
    return out


def manuscript_rates() -> list[float]:
    """
    How often the manuscript glues its front pieces to the next word, the commonest piece first.
    """
    cutter = manuscript_cutter()
    lines = corpus.lines(("unreadable",), kind="P", hands="23")
    found = {piece: rate for (side, piece), rate in glue_rates(lines, cutter.careful).items() if side == "front"}
    return [rate for _, rate in sorted(found.items(), key=lambda item: -cutter.counts[item[0]] / (1 - item[1]))]


def language(name: str, condition: str, seed: int = 1) -> list[Page]:
    """
    A text of data/period in one of the CONDITIONS, as pages of PAGE lines of LINE written words.
    """
    words = [tuple(w) for w in read_text(name)[:SIZE]]
    if condition in ("W", "WL"):
        truth = [(w,) for w in words]
    else:
        firsts = [letter for letter, _ in Counter(w[0] for w in words).most_common()]
        habit = frozenset(firsts[::2]) if condition == "GH" else None
        truth = glued_units(words, language_rates(words), random.Random(f"{name} {seed}"), habit)

    written = [sum(parts, ()) for parts in truth]
    units = truth
    if condition == "G":
        units = [(w,) for w in written]
    elif condition in ("GO", "GH"):
        units = cut_with_known_errors(truth, random.Random(f"{name} {seed} errors"))
    elif condition != "W":
        cutter = LanguageCutter(chunked(written, LINE))
        rule = cutter.careful if condition == "GC" else cutter.loose
        units = [tuple(rule(w)) for w in written]
    return chunked(chunked(units, LINE), PAGE)


def cut_with_known_errors(truth: list[Unit], rng: random.Random) -> list[Unit]:
    """
    The glued text cut the way the careful cut cuts its own check: RIGHT of the glued words cut at the true
    place, the others left glued, BESIDE of the whole words of two letters and more cut at a random place.
    """
    out = []
    for parts in truth:
        word = sum(parts, ())
        if len(parts) > 1:
            out.append(parts if rng.random() < RIGHT else (word,))
        elif len(word) > 1 and rng.random() < BESIDE:
            at = rng.randrange(1, len(word))
            out.append((word[:at], word[at:]))
        else:
            out.append(parts)
    return out


def language_rates(words: list[Word]) -> dict[Word, float]:
    """
    The gluing share of every short word of the language: the shares of the manuscript by rank of frequency,
    scaled by one factor so that GLUED of the written words are glued.
    """
    seen = Counter(words)
    short = sorted(short_frequent(words, SHORT), key=lambda w: -seen[w])
    base = dict(zip(short, manuscript_rates()))
    low, high = 0.0, 20.0
    for _ in range(30):
        factor = (low + high) / 2
        rates = {w: min(RATE_CAP, rate * factor) for w, rate in base.items()}
        units = glued_units(words, rates, random.Random(0))
        if sum(len(u) > 1 for u in units) / len(units) < GLUED:
            low = factor
        else:
            high = factor
    return {w: min(RATE_CAP, rate * high) for w, rate in base.items()}


def glued_units(words: list[Word], rates: dict[Word, float], rng: random.Random, habit: frozenset[str] | None = None) -> list[Unit]:
    """
    A short word is glued to the word after it with its share; a glued word is not glued again. With a habit
    the share is HABIT times as high before a word that begins with a letter of the habit, and 1 / HABIT
    times before the others.
    """
    out: list[Unit] = []
    for word in words:
        before = out[-1][0] if out and len(out[-1]) == 1 else None
        turn = 1.0 if habit is None else HABIT if word[0] in habit else 1 / HABIT
        if before is not None and len(before) <= len(word) and rng.random() < min(RATE_CAP, turn * rates.get(before, 0.0)):
            out[-1] = (before, word)
        else:
            out.append((word,))
    return out


def chunked(items: list, size: int) -> list[list]:
    return [items[at : at + size] for at in range(0, len(items), size)]


def tally(truth: list[Unit], found: list[Unit]) -> Counter:
    seen = Counter()
    for parts, cut in zip(truth, found):
        if len(parts) == 1:
            seen["whole"] += 1
            seen["whole, cut"] += len(cut) > 1
        else:
            seen["glued"] += 1
            seen["right" if cut == parts else "wrong place" if len(cut) > 1 else "missed"] += 1
    return seen


def report_language(name: str) -> None:
    words = [tuple(w) for w in read_text(name)[:SIZE]]
    rates = language_rates(words)
    truth = glued_units(words, rates, random.Random(f"{name} 1"))
    written = [sum(parts, ()) for parts in truth]
    cutter = LanguageCutter(chunked(written, LINE))
    plain = LanguageCutter(chunked(words, LINE))
    shown = sorted(rates.items(), key=lambda item: -item[1])[:12]
    print(f"\n  {name[:46]}: {len(words)} words, {len(set(words))} different; {len(rates)} short words glued: " + ", ".join(f"{''.join(w)} {rate:.0%}" for w, rate in shown))
    print(f"    glued: {len(written)} written words, {len(set(written))} different, {sum(len(u) > 1 for u in truth) / len(truth):.1%} of them glued; pieces taken by the careful rule: {len(cutter.pieces)}")
    for label, rule in (("careful", cutter.careful), ("loose", cutter.loose)):
        seen = tally(truth, [tuple(rule(w)) for w in written])
        back = [p for w in written for p in rule(w)]
        print(f"    {label:<8} of {seen['glued']} glued words: right {seen['right'] / seen['glued']:.1%}, wrong place {seen['wrong place'] / seen['glued']:.1%}, missed {seen['missed'] / seen['glued']:.1%}; whole words cut beside {seen['whole, cut']} of {seen['whole']} ({seen['whole, cut'] / seen['whole']:.1%}); {len(back)} words after, {len(set(back))} different")
    false = [tuple(plain.loose(w)) for w in words]
    made = Counter(cut for cut in false if len(cut) > 1)
    print(f"    not glued, cut loosely: {sum(made.values()) / len(words):.1%} of the words cut in two (every cut is a cut beside): " + ", ".join(f"{''.join(a)}+{''.join(b)} {n}" for (a, b), n in made.most_common(10)))


class LanguageCutter:
    """
    The analogue of unglued.Cutter for a text without a pattern of the word. It sees only the text it is given.
    A piece is a word that stands on its own at least PIECE_SHARE of the words and, of the places where it meets
    a standing word it could be glued to, is written apart in at least APART.
    """

    def __init__(self, lines: list[list[Word]]) -> None:
        self.counts = Counter(w for line in lines for w in line)
        self.neighbours = Counter(pair for line in lines for pair in zip(line, line[1:]))
        self.floor = max(2, round(PIECE_SHARE * sum(self.counts.values())))
        self.rate = self.gluing_shares()
        self.pieces = frozenset(piece for piece, rate in self.rate.items() if 1 - rate >= APART)
        self.cache: dict[Word, list[Word]] = {}

    def gluing_shares(self) -> dict[Word, float]:
        glued, alone = Counter(), Counter()
        for word, n in self.counts.items():
            for piece, rest in self.cuts(word):
                glued[piece] += n
                alone[piece] += self.neighbours[piece, rest]
        return {piece: n / (n + alone[piece]) for piece, n in glued.items()}

    def cuts(self, word: Word) -> list[tuple[Word, Word]]:
        """
        Every cut into a common word in front and a standing word behind it that is at least as long.
        """
        found = [(word[:k], word[k:]) for k in range(1, len(word) // 2 + 1)]
        return [(piece, rest) for piece, rest in found if self.counts[piece] >= self.floor and self.counts[rest] >= REST_FLOOR]

    def careful(self, word: Word) -> list[Word]:
        """
        Cut when the piece is one the text also writes apart and the whole word is not commoner than LEAST
        of what the apart spelling of the pair and the gluing share of the piece allow (inde is not in + de).
        """
        if word not in self.cache:
            found = []
            for piece, rest in self.cuts(word):
                if piece not in self.pieces:
                    continue

                expected_apart = self.counts[word] * (1 - self.rate[piece]) / self.rate[piece]
                if self.neighbours[piece, rest] + 1 >= LEAST * expected_apart:
                    found.append((self.counts[piece] * self.counts[rest], [piece, rest]))
            self.cache[word] = max(found)[1] if found else [word]
        return self.cache[word]

    def loose(self, word: Word) -> list[Word]:
        found = self.cuts(word)
        return list(min(found, key=lambda cut: len(cut[0]))) if found else [word]


if __name__ == "__main__":
    main()
