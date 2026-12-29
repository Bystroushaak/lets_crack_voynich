"""
The manuscript with the glued words cut apart: the corpus, its check, and what the text does then (RemoteFox, 4 Oct 2026)

A short piece (l, ol, r, or, al, ar...) is written together with the next word by a habit of spacing (docs/FACTS.md
A16, A17, scripts/glued_words.py), and all machines were measured against the glued text. Here the glued words are
cut back, the corpus is stored so that the other scripts read it the way they read the manuscript, and the
properties of the text are taken on it next to the text as written.

Two forms of the cut, both on the words as transcribed (EVA, nothing merged; the readers merge afterwards as they
always do: lines.voynich_paragraphs and pages.voynich_pages merge t->k, f->p, cth->ckh, cfh->cph, sh->ch and
ii/iii->i; label_pages.read and machines_labels.read_rows merge nothing):

careful   A word outside the pattern front piece + count of e + back piece (scripts/slot_rings.py) is cut in two
          when the shorter part is a piece and the longer part is a word that stands on its own at least
          REST_FLOOR times; of several cuts the one whose parts are commonest (product of the counts). A piece
          is a word that (1) stands on its own at least PIECE_SHARE of the words (39 times of 38 718) and (2) is
          also written apart: of the places where it meets a word it could be glued to (in front of it, or
          behind it as a tail; the two sides are kept apart), at least APART are written with a space. The
          second condition was added after the first look at the data, before any property was measured: with
          the first alone the form cut chek+y, chd+ar, qo+daiin, o+daiin, which the manuscript writes apart in
          0 to 2 % of the places (l 10 %, ol 25 %). When no cut in two holds, a piece is cut off a rest that
          itself can be cut in two. The pieces are learned from the text that is being cut (the check does
          that on its glued texts); a machine is cut with the pieces of the manuscript and the words of its
          own output (scripts/unglued_machines.py). This is the main form.
loose     The rule of scripts/glued_words.py: every word outside the pattern that can be cut into two words that
          fit the pattern is cut, at the cut with the shortest piece.
rest      The careful form with the cut-off pieces left out (the longest part of a cut word stays): the text
          among "full" words only.

Stored in unglued/<form>.txt in the format of the transliteration (page headers and locus tags as they are, the
text of a locus as its words with the spaces of the transliteration, sure "." and uncertain ","; a new cut is a
"."; paragraph marks <%> and <$> and inline comments kept, <-> and the alternative readings resolved as
q_marker.tokenize does). pages(form) and paragraphs(language, form) read it; read_as_manuscript(form) makes every
old reader of ZL3b-n.txt read it.

Modes:
corpus      Cut, store, and print: the pieces and the threshold, what depends on the threshold, how many words
            each form cuts by hand, the pairs made by the cuts that also stand apart as neighbours, and what the
            words are that stay outside the pattern.
check       The function on texts where the boundaries are known. Truth 1: the manuscript without the words
            outside the pattern (every word left is one word by the pattern), short pieces glued to the next word
            and short tails to the word before with the shares the manuscript has for that piece (from the loose
            cut). Truth 2: the careful corpus itself, glued again with the shares of the careful cut; it keeps the
            words outside the pattern that the careful form holds for one word, so it shows what the loose rule
            cuts beside, but it is circular for the careful form (the truth is its own output). Counted: glued
            boundaries given back at the right place, cut at a wrong place, missed; words cut that were not glued;
            and the vocabulary of the truth, of the glued text and of the text cut back. A glued word that still
            fits the pattern (o + kedy) cannot be seen by any rule and is counted apart.
properties  The properties of the manuscript as written and cut (both forms): the 21 facts of scripts/facts.py with
            their values on the halves of B and on A, and the ranges of the sieve moved by the shift of the halves
            (shifted_facts); the rows of the table "what the text asks of the device" of
            docs/archiv/hypotezy_agenti/mechanismus.md by hand 1 / 2 / 3 or A / B as each is kept in the project; the
            gain of the next word with the cut-off pieces left out and with every word of a piece type left out.
            The null of every measure is the one of the function that takes it (named in the print).

Predictions, written before the first run:
- corpus: the careful form cuts 16 % of the words of hands 2 and 3, the loose form 25 %; 30 pieces pass the
  threshold; 3 % of the words stay outside the pattern after the loose cut, half of them with a rare glyph.
- check, truth 1: the careful form gives back 85 % of the visible glued boundaries and cuts beside in under 2 %
  of the words; the loose form gives back 90 %. A fifth of the glued boundaries cannot be seen.
- properties, careful, B: different words in the first 20 000 from 3 290 to 2 300; once from 65 % to 55 %; length
  of the word from 4.5 to 3.9, spread 1.56 to 1.6; gain of the next word from 0.005 to 0.05, without the pieces
  at most 0.015; gain of the next core from 0.00 to 0.02; ending -> next core 0.082 to 0.10; four cores 53 % to
  55 %; seam of hands 2 and 3 from 0.25 to 0.30; own words and bound ratio unchanged (within 0.02 and 0.05);
  sheet -> back piece within 15 % of the value as written; bits per glyph and positional rigidity move by less
  than 0.05; the halves of the cut B pass 16 or 17 of the 21 facts with the old ranges (failing: hapax share,
  gain of the next word, top-10 coverage, type/token, word entropy).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/unglued.py [corpus] [check] [properties] > unglued/<mode>_run.txt
"""

from __future__ import annotations

import re
import sys
import math
import random
import functools
import contextlib
import statistics
import seam_depth
import machines_synthesis as ms
from pathlib import Path
from lines import GLYPHS
from facts import Fact
from facts import FACTS
from facts import score
from pages import Page
from facts import Context
from slot_rings import cut
from slot_rings import three
from typing import Iterator
from q_marker import LOCUS
from core_gain import gain
from core_gain import cores
from q_marker import PAGE_VAR
from q_marker import tokenize
from collections import Counter
from q_marker import RARE_GLYPH
from q_marker import INLINE_TAG
from q_marker import ALTERNATIVE
from q_marker import PAGE_HEADER
from pages import voynich_pages
from cipher_family import traces
from dataclasses import dataclass
from machines_labels import above
from collections import defaultdict
from cipher_family import variety
from q_marker import INLINE_COMMENT
from lines import voynich_paragraphs
from machines_labels import read_rows
from machines_appended import favour
from topic_locality import locality
from facts import word_bigram_gain
from machines_grille import seam_pages
from order_beyond_seam import respace
from order_beyond_seam import seam_shuffle
from machines_labels import manuscript_own
from machines_appended import after_beginning
from machines_grille import manuscript_lines
from order_beyond_seam import voynich as hands_pages
from order_beyond_seam import merge as merge_for_seam

STORE = Path("unglued")
SOURCE = Path("ZL3b-n.txt")
WRITTEN = "written"
FORMS = ("careful", "loose", "rest")
PIECE_SHARE = 0.001
REST_FLOOR = 2
APART = 0.05
SWEEP = (0.0005, 0.001, 0.002)
APART_SWEEP = (0.0, 0.025, 0.05, 0.1, 0.2)
RARE = set("gxvcbjzuhI")
RATE_FLOOR = 20
SIZE = 20000
HAND_SIZE = 10000
SHOWN = 70
NATURAL = (0.0, 1.0)
SIDES = ("front", "tail")
HANDS = ("1", "2", "3")
SHEET = 300
DOCUMENT = 90
DISC = 17
SHUFFLES = 20
SEAM_SHUFFLES = 30
SHOWN_FORMS = (WRITTEN, "careful", "loose")

Word = tuple[str, ...]
Line = list[Word]
Piece = tuple[str, Word]


def main() -> None:
    STORE.mkdir(exist_ok=True)
    wanted = sys.argv[1:] or ["corpus", "check", "properties"]
    if "corpus" in wanted:
        corpus()

    if "check" in wanted:
        check()

    if "properties" in wanted:
        properties()


def corpus() -> None:
    source = read_source()
    lines = standing_lines(source)
    words = [w for line in lines for w in line]
    cutter = Cutter(lines)
    print(f"{len(words)} words in all loci, {len(set(words))} different; outside the pattern {share(not fits(w) for w in words):.1%}")
    print(f"\npieces: words that stand on their own at least {PIECE_SHARE:.2%} of the words ({cutter.piece_floor} times) and could be cut off a word outside the pattern;")
    print(f"a piece is taken when at least {APART:.0%} of the places where it meets such a word are written apart (side: in front of the word, or behind it as a tail)")
    for (side, piece), (glued, alone) in sorted(cutter.met.items(), key=lambda item: -item[1][0])[:SHOWN]:
        taken = "taken" if (side, piece) in cutter.pieces else "-"
        print(f"    {side:<6}{''.join(piece):<8} on its own {cutter.counts[piece]:>4}   glued {glued:>5}   apart {alone:>4}   apart {alone / (alone + glued):>4.0%}   {taken}")
    print(f"    {len(cutter.pieces)} pieces taken of {len(cutter.met)} met: " + ", ".join(f"{''.join(piece)}{'-' if side == 'front' else ''}" if side == "front" else f"-{''.join(piece)}" for side, piece in sorted(cutter.pieces, key=lambda key: -cutter.met[key][0])))

    made = Counter()
    for word in words:
        parts = cutter.careful(word)
        made[len(parts)] += 1
    print(f"\nthe careful form cuts {made[2]} words in two and {made[3]} in three ({(made[2] + made[3]) / len(words):.1%} of the words); the loose form cuts {share(len(cutter.loose(w)) > 1 for w in words):.1%}")

    print("\nthreshold: the share of the words the careful form cuts, by the share a piece must stand on its own (rows) and the share it must be written apart (columns " + " / ".join(f"{a:.1%}" for a in APART_SWEEP) + ")")
    for piece_share in SWEEP:
        cells = []
        for apart_share in APART_SWEEP:
            other = Cutter(lines, piece_share, REST_FLOOR, apart_share)
            cells.append(f"{share(len(other.careful(w)) > 1 for w in words):.1%} ({len(other.pieces)} pieces)")
        print(f"    on its own {piece_share:.2%}: " + " / ".join(cells))

    for form in FORMS:
        path_of(form).write_text(in_form(source, cutter, form), encoding="latin-1")
    print(f"\nstored: {', '.join(str(path_of(form)) for form in FORMS)}")

    by_hand(source, cutter)
    apart(source, cutter)
    left_outside(words, cutter)


def by_hand(source: list, cutter: Cutter) -> None:
    print("\ncut words by hand, paragraph text: words as written, cut by the careful form, cut by the loose form, outside the pattern before / after careful / after loose")
    groups = defaultdict(list)
    for locus in source:
        if isinstance(locus, Locus) and locus.kind == "P":
            groups[locus.hand] += [glyphs(w) for w in locus.words if "?" not in w]
    for hand in sorted(groups, key=str):
        text = groups[hand]
        careful = [p for w in text for p in cutter.careful(w)]
        loose = [p for w in text for p in cutter.loose(w)]
        print(
            f"    hand {hand}: {len(text):>6} words; careful cuts {share(len(cutter.careful(w)) > 1 for w in text):.1%} ({len(careful)} words after), "
            f"loose cuts {share(len(cutter.loose(w)) > 1 for w in text):.1%} ({len(loose)} after); "
            f"outside the pattern {share(not fits(w) for w in text):.1%} / {share(not fits(w) for w in careful):.1%} / {share(not fits(w) for w in loose):.1%}"
        )


def apart(source: list, cutter: Cutter) -> None:
    """
    A cut that gives back two words should give a pair that the manuscript also writes apart.
    """
    lines = [[glyphs(w) for w in locus.words if "?" not in w] for locus in source if isinstance(locus, Locus)]
    neighbours = Counter(pair for line in lines for pair in zip(line, line[1:]))
    print("\npairs made by a cut in two that also stand apart as neighbours somewhere in the transliteration (cut words / different pairs)")
    kinds = {"careful": [], "loose only": [], "loose, where careful cuts elsewhere": []}
    for line in lines:
        for word in line:
            careful, loose = cutter.careful(word), cutter.loose(word)
            if len(careful) == 2:
                kinds["careful"].append(tuple(careful))
            if len(loose) == 2 and len(careful) == 1:
                kinds["loose only"].append(tuple(loose))
            if len(loose) == 2 and len(careful) > 1 and careful != loose:
                kinds["loose, where careful cuts elsewhere"].append(tuple(loose))
    for label, pairs in kinds.items():
        different = set(pairs)
        print(f"    {label:<38} {len(pairs):>5} cut words, {share(neighbours[p] > 0 for p in pairs):.0%} stand apart too; {len(different):>5} different pairs, {share(neighbours[p] > 0 for p in different):.0%}")
    seen = Counter(kinds["loose only"])
    print("    commonest cut by the loose form only: " + ", ".join(f"{''.join(a)}+{''.join(b)} {n}" for (a, b), n in seen.most_common(24)))


def left_outside(words: list[Word], cutter: Cutter) -> None:
    for label, rule in (("careful", cutter.careful), ("loose", cutter.loose)):
        left = [w for w in words if not fits(w) and len(rule(w)) == 1]
        kinds = Counter(reason_outside(w, cutter) for w in left)
        print(f"\nwords outside the pattern that the {label} form leaves whole: {len(left)} ({len(left) / len(words):.1%} of the words), {len(set(left))} different, {share(n == 1 for n in Counter(left).values()):.0%} of the different ones once")
        for kind, n in kinds.most_common():
            mine = Counter(w for w in left if reason_outside(w, cutter) == kind)
            print(f"    {kind:<58} {n:>5} ({n / len(left):.0%}), {len(mine):>4} different: " + ", ".join(f"{''.join(w)} {c}" for w, c in mine.most_common(12)))


def reason_outside(word: Word, cutter: Cutter) -> str:
    if RARE & set(word):
        return "a rare glyph or a broken ligature (g x v c b j z u h)"

    if word[0] in ("ch", "sh") and len(word) > 2 and word[1] == "e" and fits(word[:1] + word[2:]):
        return "e between the bench and the tall glyph (cheky, checkhy)"

    if len(cutter.loose(word)) == 2:
        return "two words of the pattern, but not a piece and a word"

    if any(fits(word[:i]) and fits(word[i:j]) and fits(word[j:]) for i in range(1, len(word)) for j in range(i + 1, len(word))):
        return "three words of the pattern"

    return "other"


def check() -> None:
    source = read_source()
    cutter = Cutter(standing_lines(source))
    lines = [[glyphs(w) for w in locus.words if "?" not in w] for locus in source if isinstance(locus, Locus) and locus.kind == "P" and locus.hand in ("2", "3")]
    print(f"paragraph text of hands 2 and 3: {sum(map(len, lines))} words; the function learns its counts and its pieces from the glued text it is given (on its own {PIECE_SHARE:.2%}, apart {APART:.0%}, rest floor {REST_FLOOR})")

    print("\ntruth 1: the words of the pattern only (every word is one word), glued with the shares of the loose cut")
    pattern_only = [[w for w in line if fits(w)] for line in lines]
    rates = glue_rates(lines, cutter.loose)
    show_rates(rates)
    report_check(pattern_only, rates, random.Random(1))
    print("  the thresholds on truth 1 (truth 1 has no single words outside the pattern, so it cannot punish a low threshold):")
    glued, truth = glue(pattern_only, rates, random.Random(1))
    for piece_share in SWEEP:
        for apart_share in APART_SWEEP:
            other = Cutter(glued, piece_share, REST_FLOOR, apart_share)
            print(f"    on its own {piece_share:.2%}, apart {apart_share:.1%}: " + told(tally(glued, truth, other.careful)))

    print("\ntruth 2: the careful corpus (keeps the words outside the pattern held for one word), glued with the shares of the careful cut; circular for the careful form")
    careful_lines = [[p for w in line for p in cutter.careful(w)] for line in lines]
    rates = glue_rates(lines, cutter.careful)
    show_rates(rates)
    report_check(careful_lines, rates, random.Random(2))

    print("\ncontrol without glue: truth 1 as it is, nothing glued; every cut is a cut beside")
    whole = Cutter(pattern_only)
    plain_truth = [[(w,) for w in line] for line in pattern_only]
    for label, rule in (("careful", whole.careful), ("loose", whole.loose)):
        print(f"    {label:<8} " + told(tally(pattern_only, plain_truth, rule)))


def glue_rates(lines: list[Line], rule) -> dict[tuple[str, Word], float]:
    """
    How often a piece is written together with its neighbour: cuts of the rule with that piece in front (or as a
    tail) against the places where it stands apart before (or after) a word of the line.
    """
    together, alone = Counter(), Counter()
    for line in lines:
        for word in line:
            parts = rule(word)
            if len(parts) != 2:
                continue

            side = "front" if len(parts[0]) <= len(parts[1]) else "tail"
            together[side, parts[0] if side == "front" else parts[1]] += 1
        for a, b in zip(line, line[1:]):
            alone["front", a] += 1
            alone["tail", b] += 1
    return {key: n / (n + alone[key]) for key, n in together.items() if n + alone[key] >= RATE_FLOOR and alone[key]}


def show_rates(rates: dict[tuple[str, Word], float]) -> None:
    for side in ("front", "tail"):
        mine = sorted(((rate, piece) for (s, piece), rate in rates.items() if s == side), reverse=True)
        print(f"    {side} pieces glued ({len(mine)}): " + ", ".join(f"{''.join(piece)} {rate:.0%}" for rate, piece in mine[:24]))


def glue(lines: list[Line], rates: dict[tuple[str, Word], float], rng: random.Random) -> tuple[list[Line], list[list[tuple[Word, ...]]]]:
    """
    The lines with pieces glued to their neighbours, and for every written word the true words it is made of.
    """
    glued, truth = [], []
    for line in lines:
        out: list[tuple[Word, ...]] = []
        joined = False
        for word in line:
            before = out[-1][-1] if out else None
            rate = 0.0
            if before is not None and not joined:
                short_front = len(before) <= len(word)
                rate = rates.get(("front", before), 0.0) if short_front else rates.get(("tail", word), 0.0)
            if rate and rng.random() < rate:
                out[-1] = out[-1] + (word,)
                joined = True
            else:
                out.append((word,))
                joined = False
        truth.append(out)
        glued.append([sum(parts, ()) for parts in out])
    return glued, truth


def report_check(lines: list[Line], rates: dict[tuple[str, Word], float], rng: random.Random) -> None:
    glued, truth = glue(lines, rates, rng)
    learned = Cutter(glued)
    flat_truth = [w for line in lines for w in line]
    flat_glued = [w for line in glued for w in line]
    print(f"    truth {vocabulary(flat_truth)}")
    print(f"    glued {vocabulary(flat_glued)}; outside the pattern {share(not fits(w) for w in flat_glued):.1%}")
    for label, rule in (("careful", learned.careful), ("loose", learned.loose)):
        back = [p for w in flat_glued for p in rule(w)]
        print(f"    {label:<8} {told(tally(glued, truth, rule))}")
        print(f"             cut back {vocabulary(back)}")


def tally(glued: list[Line], truth: list[list[tuple[Word, ...]]], rule) -> Counter:
    seen = Counter()
    for line, parts_of in zip(glued, truth):
        for word, parts in zip(line, parts_of):
            found = tuple(rule(word))
            if len(parts) == 1:
                seen["whole"] += 1
                seen["whole, cut"] += len(found) > 1
                continue

            seen["glued"] += 1
            if fits(word):
                seen["glued, fits the pattern"] += 1
            if found == parts:
                seen["right"] += 1
            elif len(found) > 1:
                seen["wrong place"] += 1
            else:
                seen["missed"] += 1
    return seen


def told(seen: Counter) -> str:
    if not seen["glued"]:
        return f"{seen['whole']} whole words, cut beside {seen['whole, cut']} ({seen['whole, cut'] / seen['whole']:.2%})"

    visible = seen["glued"] - seen["glued, fits the pattern"]
    return (
        f"{seen['glued']} glued words, {seen['glued, fits the pattern']} of them fit the pattern and cannot be seen ({seen['glued, fits the pattern'] / seen['glued']:.0%}); "
        f"of the {visible} visible: right {seen['right'] / visible:.1%}, wrong place {seen['wrong place'] / visible:.1%}, missed {(seen['missed'] - seen['glued, fits the pattern']) / visible:.1%}; "
        f"whole words cut beside {seen['whole, cut']} of {seen['whole']} ({seen['whole, cut'] / seen['whole']:.2%})"
    )


def vocabulary(words: list[Word], size: int = SIZE) -> str:
    text = words[:size]
    seen = Counter(text)
    lengths = [len(w) for w in text]
    return f"{len(text)} words, {len(seen)} different, {share(n == 1 for n in seen.values()):.0%} once, length {statistics.fmean(lengths):.2f} ± {statistics.pstdev(lengths):.2f}"


def properties() -> None:
    sieve()
    measured = {form: by_form(form) for form in SHOWN_FORMS}
    print("\nproperties by hand 1 / 2 / 3 or by language A / B; " + " | ".join(SHOWN_FORMS))
    for label in measured[WRITTEN]:
        print(f"  {label:<58}" + "".join(f"{measured[form][label]:<34}" for form in SHOWN_FORMS))
    without_pieces()
    for form in SHOWN_FORMS:
        depth(form)


def sieve() -> None:
    """
    The 21 facts on the halves of B and on A in every form, the old ranges and the ranges moved for the cut forms.
    """
    halves = {form: halves_scores(form) for form in SHOWN_FORMS}
    whole = {form: score(paragraphs("A", form)) for form in SHOWN_FORMS}
    moved = {form: {fact.name: fact for fact in shifted_facts(form)} for form in SHOWN_FORMS}
    print("the sieve: value on the first half of B, the second half of B and A; the old range, and the range moved for the cut form")
    print(f"  {'fact':<32}{'old range':>16}" + "".join(f"{form + ' B1 / B2 / A':>34}" for form in SHOWN_FORMS) + f"{'range careful':>20}{'range loose':>20}")
    for fact in FACTS:
        cells = "".join(f"{' / '.join(shown(v[fact.name][0]) for v in (*halves[form], whole[form])):>34}" for form in SHOWN_FORMS)
        ranges = "".join(f"{shown(moved[form][fact.name].low) + ' to ' + shown(moved[form][fact.name].high):>20}" for form in ("careful", "loose"))
        print(f"  {fact.name:<32}{shown(fact.low) + ' to ' + shown(fact.high):>16}{cells}{ranges}")
    for form in SHOWN_FORMS:
        old = [sum(fact.low <= half[fact.name][0] <= fact.high for fact in FACTS) for half in halves[form]]
        failed = sorted({fact.name for fact in FACTS for half in halves[form] if not fact.low <= half[fact.name][0] <= fact.high})
        new = [sum(moved[form][name].low <= half[name][0] <= moved[form][name].high for name in half) for half in halves[form]]
        a_old = sum(fact.low <= whole[form][fact.name][0] <= fact.high for fact in FACTS)
        a_new = sum(moved[form][name].low <= whole[form][name][0] <= moved[form][name].high for name in whole[form])
        print(f"  {form}: the halves of B pass {old[0]} and {old[1]} of {len(FACTS)} with the old ranges (fail: {', '.join(failed) or 'none'}), {new[0]} and {new[1]} with the ranges of the form; A passes {a_old} with the old and {a_new} with the ranges of the form")


def shown(value: float) -> str:
    return f"{value:.0f}" if abs(value) >= 30 else f"{value:.2f}" if abs(value) >= 1 else f"{value:.3f}"


def by_form(form: str) -> dict[str, str]:
    """
    The rows of the table of docs/archiv/hypotezy_agenti/mechanismus.md, each by the function that made the number there.
    """
    rng = random.Random(1)
    with read_as_manuscript(form):
        rows = read_rows()
        merged = manuscript_lines()
        own = manuscript_own(rows, rng)
        text = {language: voynich_paragraphs(language) for language in "AB"}
    out = {}
    raw = {hand: [row for row in rows if row.hand == hand and row.kind.startswith("P") and row.words] for hand in HANDS}
    words = {hand: [w for row in raw[hand] for w in row.words] for hand in HANDS}
    per_hand = lambda f, form_: " / ".join(format(f(hand), form_) for hand in HANDS)
    fitting = {hand: [three(c) for c in (cut(glyphs(w)) for w in words[hand]) if c] for hand in HANDS}

    out["words of paragraph text"] = per_hand(lambda h: len(words[h]), "d")
    out["words that fit the pattern"] = per_hand(lambda h: len(fitting[h]) / len(words[h]), ".1%")
    out["front pieces above 1 % of the fitting words"] = per_hand(lambda h: sum(n >= 0.01 * len(fitting[h]) for n in Counter(w[0] for w in fitting[h]).values()), "d")
    out[f"the {DISC} commonest front pieces cover"] = per_hand(lambda h: sum(n for _, n in Counter(w[0] for w in fitting[h]).most_common(DISC)) / len(fitting[h]), ".1%")
    out["back pieces above 1 %"] = per_hand(lambda h: sum(n >= 0.01 * len(fitting[h]) for n in Counter(w[2] for w in fitting[h]).values()), "d")
    out[f"the {DISC} commonest back pieces cover"] = per_hand(lambda h: sum(n for _, n in Counter(w[2] for w in fitting[h]).most_common(DISC)) / len(fitting[h]), ".1%")
    out["fitting words without e"] = per_hand(lambda h: share(not w[1] for w in fitting[h]), ".0%")
    out["front ~ back piece (bits above the page shuffled)"] = per_hand(lambda h: tied(raw[h], 0, 2, rng), ".3f")
    out["count of e ~ back piece (bits above the page shuffled)"] = per_hand(lambda h: tied(raw[h], 1, 2, rng), ".3f")
    out["bits of a fitting word"] = per_hand(lambda h: entropy(Counter(fitting[h])), ".2f")
    out["cells of the table 17 x 3 x 17 used"] = per_hand(lambda h: own[h]["cells used"], ".0%")
    out["words in the cells closed by the three stops"] = per_hand(lambda h: own[h]["in closed cells"], ".1%")
    out[f"different words in the first {HAND_SIZE} (as transcribed)"] = per_hand(lambda h: len(set(words[h][:HAND_SIZE])), "d")
    out["of them once"] = per_hand(lambda h: share(n == 1 for n in Counter(words[h][:HAND_SIZE]).values()), ".0%")
    out["length of the word in glyphs"] = per_hand(lambda h: statistics.fmean(len(glyphs(w)) for w in words[h]), ".2f")
    out["spread of the length"] = per_hand(lambda h: statistics.pstdev(len(glyphs(w)) for w in words[h]), ".2f")
    out["sheet -> back piece (bits)"] = per_hand(lambda h: own[h]["sheet bits"], ".3f")
    out["sheet -> first glyph after the beginning (bits)"] = per_hand(lambda h: sheet_first(raw[h], h), ".3f")
    out["sheet -> word (bits above the quire)"] = per_hand(lambda h: own[h]["word sheet bits"], ".3f")
    out["rank correlation of back pieces between sheets"] = per_hand(lambda h: own[h]["sheet rank"], ".2f")
    out["seam, last glyph -> first glyph (bits above the page)"] = per_hand(lambda h: seam_pages(merged[h]), ".3f")
    out["same front piece in neighbours, above the line shuffled"] = per_hand(lambda h: own[h]["front held"], "+.3f")
    lines = {hand: [line for page in merged[hand] for paragraph in page for line in paragraph] for hand in HANDS}
    out["gain of the next word (bits)"] = per_hand(lambda h: word_bigram_gain(Context([lines[h]])), ".3f")
    out["gain of the next core (bits)"] = per_hand(lambda h: gain(cores([lines[h]])), ".3f")
    locals_ = {hand: locality(documents(words[hand]), random.Random(hand)) for hand in HANDS}
    out["own repeated words a document of 90 words"] = per_hand(lambda h: locals_[h]["own"], ".2f")
    out["words bound to a paragraph, ratio to the deal"] = per_hand(lambda h: locals_[h]["bound ratio"], ".2f")

    per_language = lambda f, form_: " / ".join(format(f(language), form_) for language in "AB")
    seam = {language: traces(text[language]) for language in "AB"}
    strings = {language: [[["".join(w) for w in line] for line in p] for p in text[language]] for language in "AB"}
    edges = {language: ms.edges(strings[language], rng) for language in "AB"}
    flat = {language: [w for p in strings[language] for line in p for w in line] for language in "AB"}
    out["A / B: words"] = per_language(lambda l: len(flat[l]), "d")
    out[f"A / B: different words in the first {SIZE} (merged)"] = per_language(lambda l: variety(flat[l])[1][1], "d")
    out["A / B: of them once"] = per_language(lambda l: variety(flat[l])[1][2], ".0%")
    out["A / B: gain of the next word (bits)"] = per_language(lambda l: word_bigram_gain(Context(text[l])), ".3f")
    out["A / B: gain of the next core (bits)"] = per_language(lambda l: gain(cores(text[l])), ".3f")
    out["A / B: ending -> next core (bits)"] = per_language(lambda l: seam[l][0], ".3f")
    out["A / B: four commonest cores"] = per_language(lambda l: seam[l][2], ".0%")
    out["A / B: front ~ back piece (bits above blocks of 300)"] = per_language(lambda l: ms.binding([line for p in strings[l] for line in p], rng), ".3f")
    out["A / B: first word of a line without a beginning"] = per_language(lambda l: edges[l]["first bare"], ".0%")
    out["A / B: words inside the line without a beginning"] = per_language(lambda l: edges[l]["inside bare"], ".0%")
    out["A / B: last word of a line without e"] = per_language(lambda l: edges[l]["last no e"], ".0%")
    out["A / B: words inside the line without e"] = per_language(lambda l: edges[l]["inside no e"], ".0%")
    out["A / B: last word of a line ends in m"] = per_language(lambda l: edges[l]["last m"], ".0%")
    out["A / B: words inside the line end in m"] = per_language(lambda l: edges[l]["inside m"], ".1%")
    out["A / B: first word of a paragraph on a tall glyph"] = per_language(lambda l: edges[l]["paragraph p t"], ".0%")
    out["A / B: same first glyph one line below, ratio"] = per_language(lambda l: edges[l]["same below"], ".2f")
    out["A / B: repeated runs of three words, ratio to shuffled"] = per_language(lambda l: repeated_runs(flat[l], 3, rng), ".2f")
    return out


def tied(rows: list, a: int, b: int, rng: random.Random) -> float:
    by_page = defaultdict(list)
    for row in rows:
        by_page[row.page] += [(w[a], w[b]) for w in (three(c) for c in (cut(glyphs(w)) for w in row.words) if c)]
    real, mixed, *_ = above(list(by_page.values()), rng, SHUFFLES)
    return real - mixed


def sheet_first(rows: list, hand: str) -> float:
    blocks, count = defaultdict(list), defaultdict(int)
    for row in rows:
        blocks[(row.sheet, count[row.sheet] // SHEET)] += row.words
        count[row.sheet] += len(row.words)
    units = [unit for unit in blocks.values() if len(unit) >= 200]
    return favour([[after_beginning(w) for w in unit] for unit in units], random.Random(hand))


def documents(words: list[str]) -> list[list[str]]:
    bodies = [ms.split_begin(w)[1] for w in words]
    return [bodies[at : at + DOCUMENT] for at in range(0, len(bodies) - DOCUMENT + 1, DOCUMENT)]


def repeated_runs(words: list[str], size: int, rng: random.Random) -> float:
    def rate(sequence: list[str]) -> float:
        seen, repeats = set(), 0
        for run in zip(*(sequence[k:] for k in range(size))):
            repeats += run in seen
            seen.add(run)
        return repeats / len(sequence)

    mixed = statistics.fmean(rate(rng.sample(words, len(words))) for _ in range(5))
    return rate(words) / max(mixed, 1 / len(words))


def entropy(seen: Counter) -> float:
    total = sum(seen.values())
    return -sum(n / total * math.log2(n / total) for n in seen.values())


def without_pieces() -> None:
    """
    Does the gain of the next word rise only because a cut-off piece is a word tied to the next one? The gain on
    the careful form, on the careful form with the cut-off pieces left out (rest), and on the text as written and
    cut with every word of a piece type left out (also where it stands apart in the manuscript).
    """
    kinds = {"".join(merge_free(piece)) for _, piece in manuscript_cutter().pieces}
    print(f"\ngain of the next word and of the next core, A / B; piece types left out: {len(kinds)}")
    for label, form, drop in (
        ("as written", WRITTEN, False),
        ("careful", "careful", False),
        ("loose", "loose", False),
        ("careful, cut-off pieces left out (rest)", "rest", False),
        ("as written, words of a piece type left out", WRITTEN, True),
        ("careful, words of a piece type left out", "careful", True),
    ):
        cells = []
        for language in "AB":
            text = paragraphs(language, form)
            if drop:
                text = [[[w for w in line if "".join(w) not in kinds] for line in p] for p in text]
            count = sum(len(line) for p in text for line in p)
            cells.append(f"{language}: {count} words, word {word_bigram_gain(Context(text)):.3f}, core {gain(cores(text)):.3f}")
        print(f"  {label:<46}" + "   ".join(cells))


def merge_free(word: Word) -> Word:
    variants = {"t": "k", "f": "p", "cth": "ckh", "cfh": "cph", "sh": "ch", "ii": "i", "iii": "i", "iiii": "i"}
    return tuple(variants.get(g, g) for g in word)


def depth(form: str) -> None:
    """
    scripts/seam_depth.py makes the spaces regular by the vote of the glyphs around them, which would undo the
    cut; so the text as written goes its way (spaces made regular) and every form also with its spaces as they are.
    """
    with read_as_manuscript(form):
        hands = hands_pages()
    for regular in (True, False) if form == WRITTEN else (False,):
        print(f"\nhow deep the seam reaches (scripts/seam_depth.py), {form}, spaces {'made regular' if regular else 'as they are'}")
        for hand in HANDS:
            text = [[[merge_for_seam(w) for w in line] for line in page] for page in (respace(hands[hand]) if regular else hands[hand])]
            rng = random.Random(hand)
            nulls = [seam_shuffle(text, rng) for _ in range(SEAM_SHUFFLES)]
            print(f" hand {hand}")
            seam_depth.tall(text, nulls)


def share(flags) -> float:
    flags = list(flags)
    return sum(flags) / max(len(flags), 1)


def fits(word: Word) -> bool:
    return bool(word) and cut(word) is not None


def glyphs(word: str) -> Word:
    return tuple(GLYPHS.findall(word))


def longest(parts: list[Word]) -> Word:
    return max(parts, key=len)


def read_source(path: Path = SOURCE) -> list:
    """
    The transliteration line by line: a Locus for every locus, the raw line for everything else.
    """
    out, hand = [], None
    for raw in path.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            hand = dict(PAGE_VAR.findall(header.group(2))).get("H")

        locus = LOCUS.match(raw)
        if not locus:
            out.append(raw)
            continue

        text = locus.group(6)
        words, spaces = separated(text)
        marks = "".join(INLINE_COMMENT.findall(text)) + ("<%>" if "<%>" in text else "")
        out.append(Locus(raw[: locus.start(6)], marks, "<$>" if "<$>" in text else "", words, spaces, locus.group(4), hand))
    return out


def separated(text: str) -> tuple[list[str], list[str]]:
    """
    The words of a locus as q_marker.tokenize gives them, and the space after each word but the last.
    """
    text = INLINE_COMMENT.sub("", text)
    text = text.replace("<->", ".").replace("<~>", ".")
    text = INLINE_TAG.sub("", text)
    text = ALTERNATIVE.sub(r"\1", text)
    text = RARE_GLYPH.sub("?", text)
    text = text.replace("{", "").replace("}", "").replace("'", "")
    parts = re.split(r"([.,])", text)
    words, spaces = [], []
    for word, space in zip(parts[0::2], parts[1::2] + ["."]):
        if not word:
            continue

        words.append(word)
        spaces.append(space)
    return words, spaces[:-1]


def standing_lines(source: list) -> list[Line]:
    return [[glyphs(w) for w in locus.words if "?" not in w] for locus in source if isinstance(locus, Locus)]


@functools.lru_cache
def manuscript_cutter() -> Cutter:
    return Cutter(standing_lines(read_source()))


def in_form(source: list, cutter: Cutter, form: str) -> str:
    """
    The transliteration with the words of every locus cut by the form.
    """
    out = []
    for locus in source:
        if not isinstance(locus, Locus):
            out.append(locus)
            continue

        body, expected = [], []
        for word, space in zip(locus.words, locus.spaces + [""]):
            parts = [word] if "?" in word else ["".join(p) for p in cut_by(cutter, form, glyphs(word))]
            expected += parts
            body.append(".".join(parts) + space)
        text = "".join(body)
        if tokenize(text) != expected:
            raise ValueError(f"{locus.tag}: the stored words do not read back")

        out.append(locus.tag + locus.marks + text + locus.close)
    return "\n".join(out) + "\n"


def cut_by(cutter: Cutter, form: str, word: Word) -> list[Word]:
    if form == "loose":
        return cutter.loose(word)

    parts = cutter.careful(word)
    return [longest(parts)] if form == "rest" else parts


def path_of(form: str) -> Path:
    return SOURCE if form == WRITTEN else STORE / f"{form}.txt"


def pages(form: str) -> list[Page]:
    return voynich_pages(path_of(form))


def paragraphs(language: str, form: str) -> list[list[Line]]:
    with read_as_manuscript(form):
        return voynich_paragraphs(language)


@contextlib.contextmanager
def read_as_manuscript(form: str) -> Iterator[None]:
    """
    Inside the block every reader of the transliteration (they all open ZL3b-n.txt by name) reads the form.
    Functions that cache what they read (machines_words.manuscript, machines_synthesis.sheet) must not be
    called first inside the block.
    """
    original = Path.read_text

    def read_text(self: Path, *args, **kwargs) -> str:
        return original(path_of(form) if self.name == SOURCE.name else self, *args, **kwargs)

    Path.read_text = read_text
    try:
        yield
    finally:
        Path.read_text = original


def shifted_facts(form: str) -> list[Fact]:
    """
    The facts of the sieve with ranges for a cut form: every range moved by the shift of the two halves of B
    (mean of the halves cut minus mean of the halves as written), widened where a half would fall out, and a
    bound that is the natural limit of a share (0 or 1) left where it is. The same halves as scripts/facts.py.
    """
    if form == WRITTEN:
        return list(FACTS)

    old, new = halves_scores(WRITTEN), halves_scores(form)
    out = []
    for fact in FACTS:
        before = [half[fact.name][0] for half in old]
        after = [half[fact.name][0] for half in new]
        shift = statistics.fmean(after) - statistics.fmean(before)
        low = fact.low if fact.low in NATURAL else fact.low + shift
        high = fact.high if fact.high in NATURAL else fact.high + shift
        out.append(Fact(fact.name, fact.measure, min(low, *after), max(high, *after)))
    return out


_HALVES: dict[str, list[dict]] = {}


def halves_scores(form: str) -> list[dict[str, tuple[float, bool]]]:
    if form not in _HALVES:
        text = paragraphs("B", form)
        half = len(text) // 2
        _HALVES[form] = [score(text[:half]), score(text[half:])]
    return _HALVES[form]


class Cutter:
    """
    The words that stand on their own in one text, the pieces it glues, and the two rules that cut a glued word.
    """

    def __init__(self, lines: list[Line], piece_share: float = PIECE_SHARE, rest_floor: int = REST_FLOOR, apart_share: float = APART, pieces: frozenset[Piece] | None = None) -> None:
        self.counts = Counter(w for line in lines for w in line)
        self.piece_floor = max(2, round(piece_share * sum(self.counts.values())))
        self.rest_floor = rest_floor
        self.cache: dict[Word, list[Word]] = {}
        self.met = self.meetings(lines)
        self.pieces = pieces if pieces is not None else frozenset(key for key, (glued, alone) in self.met.items() if alone / (alone + glued) >= apart_share)

    def meetings(self, lines: list[Line]) -> dict[Piece, tuple[int, int]]:
        """
        For every word common enough to be a piece, on each side: how many written words it could be cut off
        (the rest attested), and how often the same piece and rest stand apart as neighbours.
        """
        neighbours = Counter(pair for line in lines for pair in zip(line, line[1:]))
        glued, alone = Counter(), Counter()
        for word, n in self.counts.items():
            if fits(word):
                continue

            for side, piece, rest, a, b in self.cuts(word):
                if self.counts[piece] >= self.piece_floor and self.counts[rest] >= self.rest_floor:
                    glued[side, piece] += n
                    alone[side, piece] += neighbours[a, b]
        return {key: (n, alone[key]) for key, n in glued.items()}

    def cuts(self, word: Word) -> Iterator[tuple[str, Word, Word, Word, Word]]:
        """
        Every cut in two as (side of the shorter part, shorter part, longer part, first part, second part);
        parts of the same length give both sides.
        """
        for k in range(1, len(word)):
            a, b = word[:k], word[k:]
            if len(a) <= len(b):
                yield "front", a, b, a, b
            if len(b) <= len(a):
                yield "tail", b, a, a, b

    def careful(self, word: Word) -> list[Word]:
        if word not in self.cache:
            self.cache[word] = [word] if fits(word) else self.in_two(word) or self.in_three(word) or [word]
        return self.cache[word]

    def in_two(self, word: Word) -> list[Word] | None:
        found = [(self.counts[a] * self.counts[b], [a, b]) for side, piece, rest, a, b in self.cuts(word) if (side, piece) in self.pieces and self.counts[rest] >= self.rest_floor]
        return max(found)[1] if found else None

    def in_three(self, word: Word) -> list[Word] | None:
        found = []
        for side, piece, rest, _, _ in self.cuts(word):
            if (side, piece) not in self.pieces or fits(rest):
                continue

            inner = self.in_two(rest)
            if inner:
                parts = [piece] + inner if side == "front" else inner + [piece]
                found.append((min(self.counts[p] for p in parts), parts))
        return max(found)[1] if found else None

    def loose(self, word: Word) -> list[Word]:
        if fits(word):
            return [word]

        found = [k for k in range(1, len(word)) if fits(word[:k]) and fits(word[k:])]
        if not found:
            return [word]

        k = min(found, key=lambda k: min(k, len(word) - k))
        return [word[:k], word[k:]]


@dataclass
class Locus:
    tag: str
    marks: str
    close: str
    words: list[str]
    spaces: list[str]
    kind: str
    hand: str | None


if __name__ == "__main__":
    main()
