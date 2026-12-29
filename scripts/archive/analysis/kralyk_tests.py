"""
Tests K3 to K6 of docs/archiv/hypotezy_agenti/kralyk.md ("Co by rozhodlo"), 3 Oct 2026.

Two hypotheses by kralyk: a dense Naibbe-like cipher where the free choices are copied from the neighbours
(also from the line above), and a sparse cipher where one word in six to eleven is a word of the message, the
rest is filler and the number of filler words is told by the signal word (the paragraph is the unit).

Text everywhere: paragraph text of hands 1, 2 and 3 as read by fixed_offset.manuscript (ZL transliteration,
uncertain spaces are spaces, free variants merged t>k, f>p, sh>ch, cth>ckh, cfh>cph; ii and ee are NOT merged).
The planted sparse cipher is fixed_offset.planted (a Latin herbal written into the paragraphs and lines of the
hand, word types by rank of frequency), rewritten here as `sparse` so that the skip can follow a feature of the
word and the filler can be copied; with the original settings it gives the same text (checked on every run).
Copied filler: every filler word is with probability COPY a word written since the last signal word (the signal
word included), taken as it stands with probability EXACT and otherwise with one of its three parts (beginning,
core, ending) drawn anew from the hand; else it is drawn from the word frequencies of the hand.

k3  Is a part of a word copied from the word above it?
    Measure: the nine pairs of parts (beginning, core, ending of word_parts.py) between a word and the word
    above it, above left and above right; held-out bits of part_attention.gain (odd pages train, even test).
    "Above" two ways: the same place counted from the left, and the same relative place in the line. Lines are
    paired inside a paragraph; first lines of paragraphs are left out (p/f of the first line).
    Nulls: the upper lines dealt anew among the pairs of the page, no line above itself (keeps the place in the
    line and the page; the main one),
    and the words of the upper line shuffled (keeps which line is above).
    Control: the pairs with the upper lines dealt anew, where every part of a word is with a given probability
    taken from one of the three words above it; two strengths.
    Prediction (written before the run): the manuscript has no cell above both nulls (E15 found nothing for
    whole words); at most ending > ending above the null of shuffled words, which is the colour of the line and
    not a copy. The control shows the three copied cells at both strengths.

k4  Do the five words after the first word of a paragraph look like it?
    Under the sparse cipher the first word of a paragraph is a signal word and the next five are filler.
    Measure: the first word without its ornamental p/k (todo_anchors.base) and without its beginning against
    each of the five words after it: the same core, edit distance of core + ending at most 1, mean distance.
    Null: the same first word against the five words at the same places of the other paragraphs of the page
    (first words dealt anew among the paragraphs of the page). The echo of the core, which the manuscript has
    everywhere, is held by doing the same from the 7th and the 13th word of the paragraph.
    Control: the planted sparse cipher with filler drawn (must show nothing) and copied (two strengths).
    Prediction: the manuscript shows after the first word no more than after the 7th and the 13th word (a small
    echo of the core); the copied filler shows many deviations after the first word.

k5  Is there a chain from the first word of a paragraph with the skip told by a feature of the word?
    Features a reader can see: length in glyphs, first glyph, last glyph, ending, beginning, number of e, tall
    glyph or not; at most CLASSES classes (the commonest values and the rest). On the even paragraphs every
    assignment class > skip 5 to 10 is tried and the one whose chain has most repeated neighbouring pairs
    above chains of the same length with skips drawn at random is kept (first run, kralyk_tests/k5_first.txt:
    above what the counts of the chain's own words give; that score did not see the planted chain); on the odd paragraphs its chain is measured against chains of the same skips drawn
    at random (repeated pairs, and held-out bits a chain word gives about the next one). That this null holds
    is checked by DRAWN assignments drawn at random.
    Control: the planted sparse cipher where the skip follows that very feature, with 0 and 5 % of the skips
    miscounted; the chain must be found on the held-out half and the assignment returned.
    Prediction: the control is found for the features with several classes at both error rates (it adds up
    over the whole text and not word by word, as fixed_offset.py had to); the manuscript has no feature above
    3 deviations in both measures, and none in all three hands.

k6  Which of the measures the project already has tell the planted sparse cipher from the manuscript?
    Measures: gain of the word and of the core from the word before (lm_gain, core_gain), the seam and its
    reach to the tall glyph (machines_grille.seam_bits; tall glyph of the next word by the last glyph of the
    word, given its first glyph, above order_beyond_seam.seam_shuffle), runs of three words written twice
    (repeats), word every other place (facts.aba_ratio), own repeated words and words bound to a paragraph
    (topic_locality.locality), share of word types written once, share of the four commonest cores, gain from
    the word 1 place back and from the words 6 to 11 places back, summed (word_distance).
    Texts: the manuscript and SEEDS planted texts with filler drawn and with filler copied, by hand.
    A measure tells the cipher apart when the manuscript lies outside the range of the planted texts by more
    than the width of that range, in all three hands on the same side.
    Prediction: with filler drawn only the seam and its reach tell it apart (the filler has none; that is
    the filler, not the chain); gain of the word, runs, distance, cores and words written once do not. With
    filler copied also the word every other place and the own repeated words (far above the manuscript).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/kralyk_tests.py k3 k4 k6 k5 > kralyk_tests_run.txt
"""

from __future__ import annotations

import sys
import math
import numpy
import random
import argparse
import functools
import itertools
import statistics
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from facts import Context
from repeats import covered
from facts import aba_ratio
from word_parts import parts
from word_parts import split
from lm_gain import evaluate
from lm_gain import read_text
from q_marker import PAGE_VAR
from todo_anchors import base
from fixed_offset import Text
from collections import Counter
from null_readings import TALL
from fixed_offset import SOURCE
from q_marker import PAGE_HEADER
from dataclasses import dataclass
from fixed_offset import planted
from fixed_offset import distance
from multiprocessing import Pool
from lm_gain import voynich_class
from collections import defaultdict
from word_distance import profile
from fixed_offset import manuscript
from topic_locality import locality
from machines_grille import seam_bits
from core_gain import gain as core_gain
from machines_synthesis import split_begin
from order_beyond_seam import seam_shuffle
from part_attention import gain as slow_gain
from ending_channel import gain as chain_gain

HANDS = ("1", "2", "3")
ALPHA = 0.5
COPY = 0.75
WEAK_COPY = 0.25
EXACT = 0.25
LEAST_SKIP = 5
SPAN = 6

K3_NULLS = 40
TRIES = 50
K3_COPIED = (0.10, 0.30)
SLOTS = ("beginning", "core", "ending")
SHIFTS = ((-1, "above left"), (0, "above"), (1, "above right"))

FOLLOWERS = 5
ANCHORS = (0, 6, 12)
K4_DEALS = 1000

CLASSES = 6
K5_NULLS = 200
CALIBRATION = 400
DRAWN = 40
MISCOUNTED = (0.0, 0.05)
K5_CORPORA = ("1", "2", "3", "123")
FEATURES = ("length", "first glyph", "last glyph", "ending", "beginning", "number of e", "tall glyph")

SEEDS = 5
SIZE = 10_000
DOCUMENT = 90
TALL_SHUFFLES = 10
FAR_SHUFFLES = 5

Word = tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("tests", nargs="+", choices=("k3", "k4", "k5", "k6"))
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()

    check_planted_is_the_same()
    for test in args.tests:
        if test == "k3":
            k3()
        if test == "k4":
            k4()
        if test == "k5":
            k5(args.workers)
        if test == "k6":
            k6()
        sys.stdout.flush()


def check_planted_is_the_same() -> None:
    text = manuscript("1")
    theirs, _ = planted(text, 0.05, random.Random("check"))
    mine, _ = sparse(text, usual_skips(text), 0.05, random.Random("check"))
    if not numpy.array_equal(theirs.word, mine.word):
        raise ValueError("sparse() does not write the text of fixed_offset.planted()")


def k3() -> None:
    print("\nK3  parts of a word against the parts of the word above it")
    print("    cell: bits above the upper lines dealt anew (z against that null / z against the upper line shuffled)")
    check_fast_gain()
    for hand in HANDS:
        text = manuscript(hand)
        pairs = stacked(text, part_codes(text), line_pages(hand))
        rng = numpy.random.default_rng(int(hand))
        print(f"\n  hand {hand}: {len(pairs)} pairs of lines, {sum(len(p.lower) for p in pairs)} words with a line above them")
        k3_report("as written", pairs, rng)
        dealt = other_lines(pairs, rng)
        k3_report("upper lines dealt anew (must show nothing)", dealt, rng)
        for share in K3_COPIED:
            k3_report(f"planted: every part copied from one of the three words above with probability {share:.2f}", copied_from_above(dealt, share, rng), rng)


def check_fast_gain() -> None:
    rng = numpy.random.default_rng(0)
    a, b = rng.integers(0, 7, 400), rng.integers(0, 9, 400)
    slow = slow_gain([(str(x), str(y)) for x, y in zip(a[:200], b[:200])], [(str(x), str(y)) for x, y in zip(a[200:], b[200:])])
    if abs(gain(a[:200], b[:200], a[200:], b[200:]) - slow) > 1e-9:
        raise ValueError("gain() differs from part_attention.gain()")


def part_codes(text: Text) -> numpy.ndarray:
    """
    Beginning, core and ending of every token as numbers (each part numbered on its own); -1 for illegible.
    """
    numbers = [{}, {}, {}]
    by_type = numpy.full((len(text.names) + 1, 3), -1)
    for index, name in enumerate(text.names):
        for slot, value in enumerate(parts(glyphs(name))):
            by_type[index, slot] = numbers[slot].setdefault(value, len(numbers[slot]))
    return by_type[text.word]


def stacked(text: Text, codes: numpy.ndarray, page_of_line: numpy.ndarray) -> list[Stacked]:
    """
    Every line with the line above it: both in one paragraph, the upper one not the first line of the paragraph.
    """
    rows = rows_of(text)
    pairs = []
    for index in range(2, len(rows)):
        first, upper, lower = rows[index - 2], rows[index - 1], rows[index]
        if not text.paragraph[first[0]] == text.paragraph[upper[0]] == text.paragraph[lower[0]]:
            continue

        pairs.append(Stacked(int(page_of_line[text.line[lower[0]]]), codes[upper], codes[lower], index - 1, index))
    return pairs


def k3_report(label: str, pairs: list[Stacked], rng: numpy.random.Generator) -> None:
    real = tables(pairs)
    lines = numpy.array([tables(other_lines(pairs, rng)) for _ in range(K3_NULLS)])
    words = numpy.array([tables(upper_shuffled(pairs, rng)) for _ in range(K3_NULLS)])
    z_lines = (real - lines.mean(axis=0)) / (lines.std(axis=0) + 1e-9)
    z_words = (real - words.mean(axis=0)) / (words.std(axis=0) + 1e-9)
    above = real - lines.mean(axis=0)
    print(f"\n    {label}")
    for k, place in enumerate(("counted from the left", "relative place")):
        for s, (_, side) in enumerate(SHIFTS):
            cells = "; ".join(f"{SLOTS[a][:3]}>{SLOTS[b][:3]} {above[k, s, a, b]:+.4f} ({z_lines[k, s, a, b]:+.1f} / {z_words[k, s, a, b]:+.1f})" for a in range(3) for b in range(3))
            print(f"      {place}, {side}: {cells}")
    both = (z_lines > 3) & (z_words > 3)
    print(f"      cells above 3 against both nulls: {int(both.sum())} of {both.size}; against the dealt lines {int((z_lines > 3).sum())}, against the shuffled upper line {int((z_words > 3).sum())}; highest z {z_lines.max():+.1f} and {z_words.max():+.1f}; lowest {z_lines.min():+.1f} and {z_words.min():+.1f}")
    for a in range(3):
        print(f"      {SLOTS[a]} > {SLOTS[a]}, directly above, from the left: {above[0, 1, a, a]:+.4f} bits, z {z_lines[0, 1, a, a]:+.1f} / {z_words[0, 1, a, a]:+.1f}")


def tables(pairs: list[Stacked]) -> numpy.ndarray:
    """
    The gain for [way of placing, side, part of the upper word, part of the lower word].
    """
    out = numpy.zeros((2, len(SHIFTS), 3, 3))
    for k, relative in enumerate((False, True)):
        for s, (shift, _) in enumerate(SHIFTS):
            upper, lower, train = facing(pairs, relative, shift)
            for a in range(3):
                for b in range(3):
                    out[k, s, a, b] = gain(upper[train, a], lower[train, b], upper[~train, a], lower[~train, b])
    return out


def facing(pairs: list[Stacked], relative: bool, shift: int) -> tuple[numpy.ndarray, numpy.ndarray, numpy.ndarray]:
    """
    The parts of the upper word and of the lower word for every legible word with a word above it at the given
    side, and whether the pair of lines is on a page used for training.
    """
    uppers, lowers, train = [], [], []
    for pair in pairs:
        many, few = len(pair.upper), len(pair.lower)
        place = numpy.arange(few)
        over = numpy.rint(place * (many - 1) / max(few - 1, 1)).astype(int) if relative else place
        over = over + shift
        keep = (over >= 0) & (over < many)
        upper, lower = pair.upper[over[keep]], pair.lower[keep]
        legible = (upper[:, 0] >= 0) & (lower[:, 0] >= 0)
        uppers.append(upper[legible])
        lowers.append(lower[legible])
        train.append(numpy.full(int(legible.sum()), pair.page % 2 == 1))
    return numpy.concatenate(uppers), numpy.concatenate(lowers), numpy.concatenate(train)


def gain(a_train: numpy.ndarray, b_train: numpy.ndarray, a_test: numpy.ndarray, b_test: numpy.ndarray) -> float:
    """
    part_attention.gain on numbered values: held-out bits the first value adds to guessing the second.
    """
    width = int(max(b_train.max(), b_test.max())) + 1
    height = int(max(a_train.max(), a_test.max())) + 1
    table = numpy.bincount(a_train * width + b_train, minlength=height * width).reshape(height, width)
    unigram = table.sum(axis=0)
    size = len(numpy.union1d(b_train, b_test))
    p_unigram = (unigram + ALPHA) / (unigram.sum() + ALPHA * size)
    rows = table.sum(axis=1)
    seen = rows[a_test] > 0
    p_bigram = (table[a_test, b_test] + ALPHA * size * p_unigram[b_test]) / (rows[a_test] + ALPHA * size)
    return float(numpy.log2(p_bigram / p_unigram[b_test])[seen].sum() / max(len(a_test), 1))


def other_lines(pairs: list[Stacked], rng: numpy.random.Generator) -> list[Stacked]:
    by_page = defaultdict(list)
    for index, pair in enumerate(pairs):
        by_page[pair.page].append(index)

    out = list(pairs)
    for indexes in by_page.values():
        for index, source in zip(indexes, dealt_without_own_line(pairs, indexes, rng)):
            out[index] = Stacked(pairs[index].page, pairs[source].upper, pairs[index].lower, pairs[source].upper_line, pairs[index].lower_line)
    return out


def dealt_without_own_line(pairs: list[Stacked], indexes: list[int], rng: numpy.random.Generator) -> list[int]:
    """
    The pairs of a page in another order such that no line gets itself as the line above it (a line is the
    lower line of one pair and the upper line of the next); after TRIES attempts the order is left as it was.
    """
    for _ in range(TRIES):
        sources = rng.permutation(indexes).tolist()
        if all(pairs[source].upper_line != pairs[index].lower_line for index, source in zip(indexes, sources)):
            return sources
    return indexes


def upper_shuffled(pairs: list[Stacked], rng: numpy.random.Generator) -> list[Stacked]:
    return [Stacked(p.page, rng.permutation(p.upper), p.lower, p.upper_line, p.lower_line) for p in pairs]


def copied_from_above(pairs: list[Stacked], share: float, rng: numpy.random.Generator) -> list[Stacked]:
    out = []
    for pair in pairs:
        few = len(pair.lower)
        over = numpy.arange(few)[:, None] + rng.integers(-1, 2, (few, 3))
        inside = (over >= 0) & (over < len(pair.upper))
        source = pair.upper[numpy.clip(over, 0, len(pair.upper) - 1), numpy.arange(3)]
        take = (rng.random((few, 3)) < share) & inside & (source >= 0) & (pair.lower >= 0)
        out.append(Stacked(pair.page, pair.upper, numpy.where(take, source, pair.lower), pair.upper_line, pair.lower_line))
    return out


def k4() -> None:
    print(f"\n\nK4  the {FOLLOWERS} words after the first word of a paragraph against that word (without ornament and beginning)")
    print("    own = with the words after it, other = with the words at the same places of the other paragraphs of the page; z over first words dealt anew inside the page")
    for hand in HANDS:
        text = manuscript(hand)
        rng = numpy.random.default_rng(int(hand))
        print(f"\n  hand {hand}")
        k4_report("as written", text, line_pages(hand), rng)
        for label, copy in (("planted, filler drawn", None), (f"planted, filler copied with probability {WEAK_COPY}", WEAK_COPY), (f"planted, filler copied with probability {COPY}", COPY)):
            made, _ = sparse(text, usual_skips(text), 0.0, random.Random(f"k4 {hand} {copy}"), copy)
            k4_report(label, made, line_pages(hand), rng)


def k4_report(label: str, text: Text, page_of_line: numpy.ndarray, rng: numpy.random.Generator) -> None:
    print(f"    {label}")
    words = [glyphs(name) for name in text.names]
    line_start = numpy.r_[True, text.line[1:] != text.line[:-1]]
    for anchor in ANCHORS:
        by_page = defaultdict(list)
        for at, end in spans_of(text.paragraph):
            place = at + anchor
            if place + FOLLOWERS >= end or text.word[place] < 0:
                continue

            head = base(words[text.word[place]], bool(line_start[place]) and anchor > 0, anchor == 0)
            tail = [base(words[text.word[i]], bool(line_start[i]), False) for i in range(place + 1, place + 1 + FOLLOWERS) if text.word[i] >= 0]
            if tail:
                by_page[page_of_line[text.line[at]]].append((head, tail))

        pages = [p for p in by_page.values() if len(p) >= 2]
        cells = []
        for name, likeness in (("same core", same_core), ("distance at most 1", close), ("mean distance", mean_distance)):
            squares = [numpy.array([[likeness(head, tail) for _, tail in page] for head, _ in page]) for page in pages]
            count = sum(len(s) for s in squares)
            own = sum(float(numpy.trace(s)) for s in squares) / count
            other = sum(float((s.sum() - numpy.trace(s)) / (len(s) - 1)) for s in squares) / count
            dealt = numpy.array([sum(float(s[rng.permutation(len(s)), numpy.arange(len(s))].sum()) for s in squares) / count for _ in range(K4_DEALS)])
            cells.append(f"{name} own {own:.3f}, other {other:.3f}, z {(own - dealt.mean()) / dealt.std():+.1f}")
        print(f"      from word {anchor + 1}: {sum(len(p) for p in pages)} paragraphs on {len(pages)} pages; " + "; ".join(cells))


def same_core(head: tuple[Word, Word], tail: list[tuple[Word, Word]]) -> float:
    return statistics.fmean(core == head[1] for _, core in tail)


def close(head: tuple[Word, Word], tail: list[tuple[Word, Word]]) -> float:
    return statistics.fmean(distance(head[0], form) <= 1 for form, _ in tail)


def mean_distance(head: tuple[Word, Word], tail: list[tuple[Word, Word]]) -> float:
    return statistics.fmean(distance(head[0], form) for form, _ in tail)


def k5(workers: int) -> None:
    print("\n\nK5  chain from the first word of a paragraph, the skip told by a feature of the word")
    print("    searched on the even paragraphs, measured on the odd ones against chains with the same skips drawn at random")
    with Pool(workers) as pool:
        for lines in pool.imap(k5_corpus, K5_CORPORA):
            print("\n".join(lines), flush=True)


def k5_corpus(hands: str) -> list[str]:
    text = manuscript(hands)
    lines = [f"\n  hand{'s' if len(hands) > 1 else ''} {', '.join(hands)}: {len(text.word)} tokens, {int(text.paragraph.max()) + 1} paragraphs"]
    for feature in FEATURES:
        by_type, labels = classes(text, feature)
        lines.append(f"\n    {feature}: classes {', '.join(labels)}")
        rng = numpy.random.default_rng(len(feature))
        lines.append("      as written: " + chain_found(text, None, by_type, len(labels), None, rng))
        lines.append("      as written, " + null_holds(text, by_type, len(labels), rng))
        for share in MISCOUNTED:
            plan = random.Random(f"k5 {hands} {feature} {share}")
            truth = tuple(plan.randrange(SPAN) for _ in labels)
            made, signal = sparse(text, LEAST_SKIP + numpy.array(truth)[by_type], share, plan)
            lines.append(f"      planted, {share:.0%} of skips miscounted: " + chain_found(made, signal, by_type, len(labels), truth, rng))
    return lines


def classes(text: Text, feature: str) -> tuple[numpy.ndarray, list[str]]:
    """
    The class of every word type by the feature: the commonest values (by tokens) and one class for the rest.
    """
    values = [seen_by_eye(glyphs(name))[feature] for name in text.names]
    counts = Counter()
    for value, count in zip(values, numpy.bincount(text.word[text.word >= 0], minlength=len(values))):
        counts[value] += int(count)

    kept = [v for v, _ in counts.most_common(CLASSES if len(counts) <= CLASSES else CLASSES - 1)]
    labels = kept + (["rest"] if len(counts) > CLASSES else [])
    number = {v: i for i, v in enumerate(kept)}
    return numpy.array([number.get(v, len(labels) - 1) for v in values]), labels


def seen_by_eye(word: Word) -> dict[str, str]:
    beginning, _, ending = split(word)
    return {
        "length": str(min(max(len(word), 2), 7)),
        "first glyph": word[0],
        "last glyph": word[-1],
        "ending": "".join(ending) or "-",
        "beginning": "".join(beginning) or "-",
        "number of e": str(min(word.count("e"), 3)),
        "tall glyph": "tall" if any(g in TALL for g in word) else "none",
    }


def chain_found(text: Text, signal: numpy.ndarray | None, by_type: numpy.ndarray, count: int, truth: tuple[int, ...] | None, rng: numpy.random.Generator) -> str:
    cls = numpy.where(text.word >= 0, by_type[text.word], count - 1)
    searched, held = halves(text, cls, signal)
    chance = repeats_by_chance(searched, count, rng)
    best, score = search(searched, count, chance)
    repeats, bits, length = held_out(held, best, rng)
    told = f"best skips {' '.join(str(LEAST_SKIP + s) for s in best)} (score on the searched half {score:+.1f}); held-out half: chain of {length}, repeated pairs z {repeats:+.1f}, bits from the chain word before z {bits:+.1f}"
    if truth is None:
        return told

    chain = walk(held, jumps(held, best))
    right = [a == b for a, b in zip(best, truth)]
    weight = numpy.bincount(held.cls[held.signal], minlength=count)
    return told + f"; true skips {' '.join(str(LEAST_SKIP + s) for s in truth)} (score {order(searched, walk(searched, jumps(searched, truth)), chance):+.1f}), {sum(right)} of {count} classes right, they cover {weight[numpy.array(right)].sum() / weight.sum():.0%} of the signal words; {held.signal[chain].mean():.0%} of the found chain are signal words"


def null_holds(text: Text, by_type: numpy.ndarray, count: int, rng: numpy.random.Generator) -> str:
    """
    The held-out measure for assignments drawn at random: it must give z around 0 with a spread around 1.
    """
    cls = numpy.where(text.word >= 0, by_type[text.word], count - 1)
    _, held = halves(text, cls, None)
    z = numpy.array([held_out(held, tuple(rng.integers(0, SPAN, count).tolist()), rng)[:2] for _ in range(DRAWN)])
    return f"{DRAWN} assignments drawn at random on the held-out half: repeated pairs z {z[:, 0].mean():+.2f} ± {z[:, 0].std():.2f}, bits z {z[:, 1].mean():+.2f} ± {z[:, 1].std():.2f}, highest {z[:, 0].max():+.1f} and {z[:, 1].max():+.1f}"


def halves(text: Text, cls: numpy.ndarray, signal: numpy.ndarray | None) -> tuple[Half, Half]:
    out = []
    for parity in (0, 1):
        keep = text.paragraph % 2 == parity
        paragraph = text.paragraph[keep]
        out.append(Half(text.word[keep], cls[keep], paragraph, spans_of(paragraph), len(text.names), None if signal is None else signal[keep]))
    return out[0], out[1]


def search(half: Half, count: int, chance: Chance) -> tuple[tuple[int, ...], float]:
    best, highest = None, -math.inf
    for skips in itertools.product(range(SPAN), repeat=count):
        score = order(half, walk(half, jumps(half, skips)), chance)
        if score > highest:
            best, highest = skips, score
    return best, highest


def repeats_by_chance(half: Half, count: int, rng: numpy.random.Generator) -> Chance:
    """
    How many repeated neighbouring pairs a chain of a given length has when its skips do not follow the words:
    chains with the skips of assignments drawn at random, drawn in random order; a parabola through their
    counts by the length of the chain, and the spread around it in square roots of the expected count.
    """
    lengths, counts = [], []
    for _ in range(CALIBRATION):
        skips = rng.integers(0, SPAN, count)
        steps = skips[half.cls[walk(half, jumps(half, tuple(skips.tolist())))]] + LEAST_SKIP + 1
        left, right = neighbours(half, random_chain(half, steps, rng))
        lengths.append(len(left))
        counts.append(repeated(half, left, right))

    curve = numpy.polyfit(lengths, counts, 2)
    expected = numpy.maximum(numpy.polyval(curve, lengths), 1)
    return Chance(curve, float(((numpy.array(counts) - expected) / numpy.sqrt(expected)).std()))


def jumps(half: Half, skips: tuple[int, ...]) -> list[int]:
    return (numpy.arange(len(half.word)) + 1 + LEAST_SKIP + numpy.array(skips)[half.cls]).tolist()


def walk(half: Half, jump: list[int]) -> list[int]:
    chain = []
    for start, end in half.spans:
        at = start
        while at < end:
            chain.append(at)
            at = jump[at]
    return chain


def order(half: Half, chain: list[int], chance: Chance) -> float:
    """
    Repeated neighbouring pairs of the chain above what a chain of that length with skips drawn at random
    has, in deviations of such chains.
    """
    left, right = neighbours(half, chain)
    expected = max(float(numpy.polyval(chance.curve, len(left))), 1.0)
    return (repeated(half, left, right) - expected) / (math.sqrt(expected) * chance.spread)


def neighbours(half: Half, chain: list[int]) -> tuple[numpy.ndarray, numpy.ndarray]:
    at = numpy.array(chain)
    left, right = half.word[at[:-1]], half.word[at[1:]]
    keep = (half.paragraph[at[:-1]] == half.paragraph[at[1:]]) & (left >= 0) & (right >= 0)
    return left[keep], right[keep]


def repeated(half: Half, left: numpy.ndarray, right: numpy.ndarray) -> int:
    return len(left) - len(numpy.unique(left * half.types + right))


def held_out(half: Half, skips: tuple[int, ...], rng: numpy.random.Generator) -> tuple[float, float, int]:
    """
    The chain of the assignment on the other half against chains whose skips are its own skips drawn at
    random: z of the repeated pairs, z of the bits a chain word gives about the next one, length of the chain.
    """
    chain = walk(half, jumps(half, skips))
    made = numpy.array(skips)[half.cls[chain]] + LEAST_SKIP + 1
    real = chain_measures(half, chain)
    null = numpy.array([chain_measures(half, random_chain(half, made, rng)) for _ in range(K5_NULLS)])
    z = (numpy.array(real) - null.mean(axis=0)) / (null.std(axis=0) + 1e-9)
    return float(z[0]), float(z[1]), len(chain)


def chain_measures(half: Half, chain: list[int]) -> tuple[float, float]:
    left, right = neighbours(half, chain)
    by_paragraph = defaultdict(list)
    for at in chain:
        by_paragraph[half.paragraph[at]].append(half.word[at])
    return repeated(half, left, right), chain_gain(list(by_paragraph.values()), 1)


def random_chain(half: Half, steps: numpy.ndarray, rng: numpy.random.Generator) -> list[int]:
    drawn = iter(rng.choice(steps, len(steps) + len(half.spans)).tolist())
    chain = []
    for start, end in half.spans:
        at = start
        while at < end:
            chain.append(at)
            at += next(drawn)
    return chain


def k6() -> None:
    print("\n\nK6  the measures the project has, on the manuscript and on the planted sparse cipher")
    print(f"    planted: {SEEDS} texts each, mean [lowest to highest]; filler copied with probability {COPY}, exactly with {EXACT}")
    table = {}
    for hand in HANDS:
        text = manuscript(hand)
        rows = {"manuscript": [measures(text, line_pages(hand))]}
        for label, copy in (("filler drawn", None), ("filler copied", COPY)):
            rows[label] = [measures(sparse(text, usual_skips(text), 0.0, random.Random(f"k6 {hand} {copy} {seed}"), copy)[0], line_pages(hand)) for seed in range(SEEDS)]
        table[hand] = rows
        print(f"\n  hand {hand}")
        print(f"    {'measure':<46}{'manuscript':>12}{'filler drawn':>32}{'filler copied':>32}")
        for name in rows["manuscript"][0]:
            cells = ""
            for label in ("filler drawn", "filler copied"):
                values = [r[name] for r in rows[label]]
                cells += f"{f'{statistics.fmean(values):.3f} [{min(values):.3f} to {max(values):.3f}]':>32}"
            print(f"    {name:<46}{rows['manuscript'][0][name]:>12.3f}{cells}", flush=True)

    print("\n  does the measure tell the planted cipher from the manuscript? (manuscript outside the planted range by more than its width; side by hand 1 / 2 / 3)")
    print(f"    {'measure':<46}{'manuscript':>32}{'filler drawn':>32}{'':>16}{'filler copied':>32}")
    for name in table["1"]["manuscript"][0]:
        cells = f"{' / '.join(f'{table[hand]['manuscript'][0][name]:.3f}' for hand in HANDS):>32}"
        for label in ("filler drawn", "filler copied"):
            sides = [side(table[hand]["manuscript"][0][name], [r[name] for r in table[hand][label]]) for hand in HANDS]
            verdict = "yes" if sides[0] != "=" and len(set(sides)) == 1 else "no" if set(sides) == {"="} else "partly"
            cells += f"{' / '.join(f'{statistics.fmean(r[name] for r in table[hand][label]):.3f}' for hand in HANDS):>32}{verdict + ' (' + ' '.join(sides) + ')':>16}"
        print(f"    {name:<46}{cells}")
    print("    + the manuscript is above the planted texts, - below, = inside or too near")


def side(value: float, planted_values: list[float]) -> str:
    low, high = min(planted_values), max(planted_values)
    width = high - low
    if value > high + width:
        return "+"

    if value < low - width:
        return "-"

    return "="


def measures(text: Text, page_of_line: numpy.ndarray) -> dict[str, float]:
    rows = [row[text.word[row] >= 0] for row in rows_of(text)]
    rows = [row for row in rows if len(row)]
    tuples = [glyphs(name) for name in text.names]
    lines = [[tuples[w] for w in text.word[row]] for row in rows]
    named = [[text.names[w] for w in text.word[row]] for row in rows]
    flat = [w for line in named for w in line]

    paragraphs, pages = defaultdict(list), defaultdict(list)
    for row, line in zip(rows, lines):
        paragraphs[text.paragraph[row[0]]].append(line)
        pages[page_of_line[text.line[row[0]]]].append(line)

    blocks = [named[i : i + 20] for i in range(0, len(named), 20)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    _, by_class, by_word = evaluate(train, test, voynich_class)

    bodies = [split_begin(w)[1] for w in flat]
    documents = [bodies[i : i + DOCUMENT] for i in range(0, len(bodies) - DOCUMENT + 1, DOCUMENT)]
    local = locality(documents, random.Random(1))

    counts = Counter(flat[:SIZE])
    cores = Counter("".join(split(w)[1]) for line in lines for w in line)
    units = [[w for line in page for w in ("".join(g) for g in line)] for page in pages.values()]
    units = [u for u in units if len(u) >= 30]
    back, _ = profile(units)
    return {
        "gain of the word from the word before": by_class - by_word,
        "gain of the core from the core before": core_gain([["".join(split(w)[1]) or "-" for w in line] for line in lines]),
        "seam: last glyph > first glyph (bits)": seam_bits(lines),
        "seam reaches the tall glyph (mbit)": 1000 * tall_reach(list(pages.values())),
        "runs of 3 words written twice (per 1000)": covered(flat[:SIZE], 3),
        "word every other place (ratio)": aba_ratio(Context(list(paragraphs.values()))),
        "own repeated words per 90 words": local["own"],
        "own repeated words, z in blocks": local["own z block"],
        "words bound to a paragraph (ratio)": local["bound ratio"],
        f"types written once in {SIZE} words": sum(c == 1 for c in counts.values()) / len(counts),
        f"word types in {SIZE} words": float(len(counts)),
        "four commonest cores (share of words)": sum(c for _, c in cores.most_common(4)) / sum(cores.values()),
        "gain from the word 1 place back": back[0],
        "gain from the words 6 to 11 places back (sum)": far_gain(units),
    }


def far_gain(units: list[list[str]]) -> float:
    """
    word_distance.profile summed over the places where the next signal word stands: bits the word 6 to 11
    places back adds, as written minus the words shuffled inside the page.
    """
    rng = random.Random(1)
    reach = range(LEAST_SKIP + 1, LEAST_SKIP + SPAN + 1)
    written = sum(chain_gain(units, gap) for gap in reach)
    mixed = [sum(chain_gain([rng.sample(u, len(u)) for u in units], gap) for gap in reach) for _ in range(FAR_SHUFFLES)]
    return written - statistics.fmean(mixed)


def tall_reach(pages: list[list[list[Word]]]) -> float:
    """
    What the last glyph of a word says about whether the next word has a tall glyph, given the first glyph
    of that word; bits above the words dealt among places with the same first and last glyph.
    """
    rng = random.Random(1)
    return tall_information(pages) - statistics.fmean(tall_information(seam_shuffle(pages, rng)) for _ in range(TALL_SHUFFLES))


def tall_information(pages: list[list[list[Word]]]) -> float:
    joint = Counter((b[0], a[-1], any(g in TALL for g in b)) for page in pages for line in page for a, b in zip(line, line[1:]))
    total = sum(joint.values())
    first, first_last, first_tall = Counter(), Counter(), Counter()
    for (start, last, tall), count in joint.items():
        first[start] += count
        first_last[start, last] += count
        first_tall[start, tall] += count
    return sum(count / total * math.log2(count * first[start] / (first_last[start, last] * first_tall[start, tall])) for (start, last, tall), count in joint.items())


def sparse(text: Text, skips: numpy.ndarray, miscounted: float, rng: random.Random, copy: float | None = None) -> tuple[Text, numpy.ndarray]:
    """
    fixed_offset.planted with the skip of every word type given and the filler drawn or copied; returns the
    text and which tokens are signal words.
    """
    rank = message_ranks()
    counts = numpy.bincount(text.word[text.word >= 0])
    types = list(range(len(counts)))
    heap = list(itertools.accumulate(counts.tolist()))
    scribe = Copyist(text.names, types, heap, copy, rng) if copy else None
    feed = iter(read_message())

    out = numpy.empty(len(text.word), dtype=int)
    signal = numpy.zeros(len(text.word), dtype=bool)
    for at, end in spans_of(text.paragraph):
        place = at
        while place < end:
            word = min(rank[next(feed)], len(types) - 1)
            out[place] = word
            signal[place] = True
            skip = int(skips[word]) + (rng.choice((-1, 1)) if rng.random() < miscounted else 0)
            fill = min(skip, end - place - 1)
            out[place + 1 : place + 1 + fill] = scribe.fill(word, fill) if scribe else rng.choices(types, cum_weights=heap, k=fill)
            place += 1 + fill
    return Text(out, text.paragraph, text.line, scribe.names if scribe else text.names), signal


def usual_skips(text: Text) -> numpy.ndarray:
    return LEAST_SKIP + numpy.arange(len(text.names)) % SPAN


@functools.lru_cache
def read_message() -> tuple[str, ...]:
    return tuple(read_text(SOURCE))


@functools.lru_cache
def message_ranks() -> dict[str, int]:
    return {w: i for i, (w, _) in enumerate(Counter(read_message()).most_common())}


def spans_of(paragraph: numpy.ndarray) -> list[tuple[int, int]]:
    edges = [0] + (numpy.flatnonzero(paragraph[1:] != paragraph[:-1]) + 1).tolist() + [len(paragraph)]
    return list(zip(edges, edges[1:]))


def rows_of(text: Text) -> list[numpy.ndarray]:
    """
    The places of the tokens of every line, line by line.
    """
    return numpy.split(numpy.arange(len(text.line)), numpy.flatnonzero(text.line[1:] != text.line[:-1]) + 1)


def line_pages(hands: str) -> numpy.ndarray:
    """
    The page of every line number of fixed_offset.manuscript(hands), counted off the same way it counts lines.
    """
    return numpy.array(pages_of_lines(hands))


@functools.lru_cache
def pages_of_lines(hands: str) -> tuple[int, ...]:
    pages, hand, page = [], None, -1
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            hand = dict(PAGE_VAR.findall(header.group(2))).get("H")
            page += 1
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or hand is None or hand not in hands:
            continue

        pages.append(page)
    return tuple(pages)


def glyphs(name: str) -> Word:
    return tuple(GLYPHS.findall(name))


class Copyist:
    """
    Writes filler by copying the words written since the last signal word and changing one part of them.
    """

    def __init__(self, names: list[str], types: list[int], heap: list[int], copy: float, rng: random.Random):
        self.names = list(names)
        self.number = {name: index for index, name in enumerate(names)}
        self.types = types
        self.heap = heap
        self.copy = copy
        self.rng = rng
        counts = numpy.diff([0] + heap)
        stock = [Counter(), Counter(), Counter()]
        for name, count in zip(names, counts):
            for slot, part in enumerate(split(glyphs(name))):
                stock[slot][part] += int(count)
        self.stock = [(list(s), list(itertools.accumulate(s.values()))) for s in stock]

    def fill(self, signal: int, count: int) -> list[int]:
        recent, out = [signal], []
        for _ in range(count):
            if self.rng.random() < self.copy:
                word = self.changed(self.rng.choice(recent))
            else:
                word = self.rng.choices(self.types, cum_weights=self.heap)[0]
            recent.append(word)
            out.append(word)
        return out

    def changed(self, word: int) -> int:
        if self.rng.random() < EXACT:
            return word

        pieces = list(split(glyphs(self.names[word])))
        slot = self.rng.randrange(3)
        values, heap = self.stock[slot]
        pieces[slot] = self.rng.choices(values, cum_weights=heap)[0]
        name = "".join(g for piece in pieces for g in piece)
        if not name:
            return word

        if name not in self.number:
            self.number[name] = len(self.names)
            self.names.append(name)
        return self.number[name]


@dataclass
class Stacked:
    """
    A line and the line above it as parts of words (rows are words, columns beginning, core, ending) and the
    numbers of the two lines.
    """

    page: int
    upper: numpy.ndarray
    lower: numpy.ndarray
    upper_line: int
    lower_line: int


@dataclass
class Chance:
    """
    The count of repeated pairs of a chain with random skips by its length (a parabola) and its spread.
    """

    curve: numpy.ndarray
    spread: float


@dataclass
class Half:
    """
    Every second paragraph of a text: word type and class of every token, its paragraph, the paragraphs as
    spans, the number of word types, and which tokens are signal words when the text is planted.
    """

    word: numpy.ndarray
    cls: numpy.ndarray
    paragraph: numpy.ndarray
    spans: list[tuple[int, int]]
    types: int
    signal: numpy.ndarray | None


if __name__ == "__main__":
    main()
