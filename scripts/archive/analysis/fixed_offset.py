"""
Fixed-offset test for a sparse cipher with chained signal words (design by kralyk, 3 Oct 2026).

The design is in docs/archiv/hypotezy_agenti/kralyk_pevny_odstup.md. Hypothesis: a signal word stands for one word of
the message and is followed by 5 to 10 filler words, the number being a fixed function of the signal word; the
paragraph is the unit. Then the word after signal word A always stands at one offset d*(A), and pairs of words
of the message that come back show as pairs (A, B) at that one offset.

For every word type A written at least LEAST times and every offset d from 1 to 25 inside the paragraph:
G(A, d), the log-likelihood ratio of the words found at offset d after A against the words found after A at
the control offsets 12 to 25. Followers are the same common types plus one class for all the rest. The spike
score S(A) is the largest G over the test offsets 5 to 11 minus the median over the control offsets, in units
of their median absolute deviation; d*(A) is the offset of the largest G. The variant "unlike" leaves out
followers within edit distance 2 of A, since similar words stand near each other for other reasons.

The summed statistic drowns a signal carried by a few common pairs (first run, 3 Oct 2026: the planted cipher
was not seen, because a common signal word stands several times more often as filler). So pairs are measured
one by one too: for a pair of common types (A, B) and a test offset d, the count of B at offset d after A
against its mean count at the control offsets, in standard deviations of a count; the pair statistic is the
mean of the PAIRS highest such values, each pair counted once at its best offset.

Nulls: words shuffled inside every line (N2, the main one: keeps which words are on which line and smears an
exact offset) and inside every paragraph (N1). Global statistic: the sum of S(A) over the words; and how many
words have S(A) above the 95th percentile of their own N2 values.

Positive control: a Latin text written as the hypothesis says into the paragraphs and lines of the same hand.
Word types of the message get word types of the hand by rank of frequency; the skip of a signal word is
5 + (its rank mod 6); filler is drawn from the word frequencies of the hand; a share of the skips is miscounted
by one. Then the same analysis.

Departures from the design: one transliteration (ZL), uncertain spaces taken as spaces only, free variants
merged as elsewhere in the project, DEALS permutations and not 1000, filler by frequency only (no copying
filler), no stratification by line length (it is the follow-up if spikes are found).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/fixed_offset.py > fixed_offset_run.txt
"""

from __future__ import annotations

import re
import numpy
import random
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_VAR
from lm_gain import read_text
from collections import Counter
from q_marker import PAGE_HEADER
from dataclasses import dataclass

CORPORA = (("hand 1", "1"), ("hand 2", "2"), ("hand 3", "3"), ("hands 1, 2 and 3", "123"))
MERGE = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
OFFSETS = 25
TEST = range(5, 12)
CONTROL = range(12, 26)
LEAST = 30
UNLIKE = 2
DEALS = 120
PAIRS = 20
SMOOTH = 0.5
ERRORS = (0.0, 0.05, 0.10)
SOURCE = "latin_herbarium_egerton747"
SHOWN = 8


@dataclass
class Text:
    """
    A text as numbers: the word type of every token (-1 illegible), its paragraph and its line.
    """

    word: numpy.ndarray
    paragraph: numpy.ndarray
    line: numpy.ndarray
    names: list[str]


def main() -> None:
    for title, hands in CORPORA:
        text = manuscript(hands)
        rng = numpy.random.default_rng(len(hands))
        print(f"\n{title}: {len(text.word)} tokens, {int((text.word < 0).sum())} illegible, {int(text.paragraph.max()) + 1} paragraphs")
        report("as written", text, rng)
        for share in ERRORS:
            made, skips = planted(text, share, random.Random(f"{hands} {share}"))
            report(f"planted, {share:.0%} of skips miscounted", made, rng, skips)


def manuscript(hands: str) -> Text:
    words, paragraphs, lines = [], [], []
    hand, paragraph, line = None, -1, -1
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            hand = dict(PAGE_VAR.findall(header.group(2))).get("H")
            opened = False
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or hand is None or hand not in hands:
            continue

        body = locus.group(6)
        if "<%>" in body or locus.group(3) in "@*" or not opened:
            paragraph += 1
            opened = True
        line += 1
        for token in tokenize(re.sub(r"<![^>]*>", "", body)):
            if not token:
                continue

            words.append(None if "?" in token else "".join(MERGE.get(g, g) for g in GLYPHS.findall(token)) or None)
            paragraphs.append(paragraph)
            lines.append(line)
    return numbered(words, paragraphs, lines)


def numbered(words: list[str | None], paragraphs: list[int], lines: list[int]) -> Text:
    names = [w for w, _ in Counter(w for w in words if w).most_common()]
    index = {w: i for i, w in enumerate(names)}
    return Text(numpy.array([index[w] if w else -1 for w in words]), numpy.array(paragraphs), numpy.array(lines), names)


def report(label: str, text: Text, rng: numpy.random.Generator, skips: dict[int, int] | None = None) -> None:
    counts = numpy.bincount(text.word[text.word >= 0])
    common = int((counts >= LEAST).sum())
    names = text.names[:common]
    masks = {"all followers": None, "unlike followers": unlike(names)}
    print(f"\n  {label}: {common} word types written {LEAST}+ times")
    for variant, mask in masks.items():
        real, offsets, pairs, best = scores(text.word, text.paragraph, common, mask)
        nulls = {}
        for null, key in (("N2 inside lines", text.line), ("N1 inside paragraphs", text.paragraph)):
            runs = [scores(shuffled(text.word, key, rng), text.paragraph, common, mask) for _ in range(DEALS)]
            nulls[null] = numpy.array([r[0] for r in runs])
            if null.startswith("N2"):
                pair_null = numpy.array([r[2] for r in runs])

        main_null = nulls["N2 inside lines"]
        over = real > numpy.percentile(main_null, 95, axis=0)
        cells = []
        for null, values in nulls.items():
            sums = values.sum(axis=1)
            cells.append(f"{null} {sums.mean():.0f} ± {sums.std():.0f} (z {(real.sum() - sums.mean()) / sums.std():+.1f})")
        print(f"    {variant}: sum of spike scores {real.sum():.0f}; " + "; ".join(cells) + f"; words above the 95th percentile of their own N2: {int(over.sum())} of {common} ({common * 0.05:.0f} by chance)")
        print(f"      offsets of the spikes of those words: " + ", ".join(f"{d}: {int((offsets[over] == d).sum())}" for d in TEST))
        print(f"      pairs: mean of the {PAIRS} highest pair spikes {pairs:.2f}; N2 {pair_null.mean():.2f} ± {pair_null.std():.2f} (z {(pairs - pair_null.mean()) / pair_null.std():+.1f}); highest: " + "; ".join(f"{names[a]} {names[b]} at {d} ({count:.0f}, {value:+.1f})" for a, b, d, count, value in best[:SHOWN]))
        if skips:
            signal = [(a, d) for a, _, d, _, _ in best if a in skips]
            print(f"      of the {PAIRS} highest pairs {len(signal)} begin with a signal word, {sum(d == skips[a] + 1 for a, d in signal)} at its true offset")
        top = numpy.argsort(-(real - main_null.mean(axis=0)) / (main_null.std(axis=0) + 1e-9))[:SHOWN]
        print("      highest: " + "; ".join(f"{names[a]} S {real[a]:.1f} at {offsets[a]} (N2 {main_null[:, a].mean():.1f} ± {main_null[:, a].std():.1f})" for a in top))
        if skips:
            known = [a for a in range(common) if a in skips]
            right = sum(offsets[a] == skips[a] + 1 for a in known)
            marked = sum(bool(over[a]) for a in known)
            print(f"      signal words among them {len(known)}: offset found right for {right}, above their N2 for {marked}")


def unlike(names: list[str]) -> numpy.ndarray:
    """
    For every pair of common types whether the follower is far enough from the word to count (edit distance
    above UNLIKE); the class of all other words always counts.
    """
    mask = numpy.ones((len(names), len(names) + 1), dtype=bool)
    for a, first in enumerate(names):
        for b, second in enumerate(names):
            if abs(len(first) - len(second)) <= UNLIKE and distance(first, second) <= UNLIKE:
                mask[a, b] = False
    return mask


def distance(first: str, second: str) -> int:
    row = list(range(len(second) + 1))
    for i, a in enumerate(first, 1):
        new = [i]
        for j, b in enumerate(second, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (a != b)))
        row = new
    return row[-1]


def shuffled(words: numpy.ndarray, inside: numpy.ndarray, rng: numpy.random.Generator) -> numpy.ndarray:
    order = numpy.lexsort((rng.random(len(words)), inside))
    return words[order]


def scores(words: numpy.ndarray, paragraph: numpy.ndarray, common: int, mask: numpy.ndarray | None) -> tuple[numpy.ndarray, numpy.ndarray, float, list[tuple]]:
    """
    The spike score and the offset of the spike for every common word type, the pair statistic and its pairs.
    """
    follower = numpy.where(words >= common, common, words)
    table = numpy.zeros((OFFSETS + 1, common, common + 1))
    for d in range(1, OFFSETS + 1):
        a, b = words[:-d], follower[d:]
        keep = (paragraph[:-d] == paragraph[d:]) & (a >= 0) & (a < common) & (b >= 0)
        table[d] = numpy.bincount(a[keep] * (common + 1) + b[keep], minlength=common * (common + 1)).reshape(common, common + 1)
    if mask is not None:
        table *= mask

    pooled = table[list(CONTROL)].sum(axis=0) + SMOOTH
    share = pooled / pooled.sum(axis=1, keepdims=True)
    expected = table.sum(axis=2, keepdims=True) * share
    with numpy.errstate(divide="ignore", invalid="ignore"):
        g = 2 * numpy.where(table > 0, table * numpy.log(table / expected), 0.0).sum(axis=2)

    control = g[list(CONTROL)]
    median = numpy.median(control, axis=0)
    spread = numpy.median(numpy.abs(control - median), axis=0) + 1e-9
    test = g[list(TEST)]
    pairs, best = pair_spikes(table, common)
    return (test.max(axis=0) - median) / spread, numpy.array(list(TEST))[test.argmax(axis=0)], pairs, best


def pair_spikes(table: numpy.ndarray, common: int) -> tuple[float, list[tuple]]:
    """
    For every pair of common types its count at each test offset against its mean count at the control
    offsets; the mean of the PAIRS highest values and those pairs (word, follower, offset, count, value).
    """
    counts = table[:, :, :common]
    expected = counts[list(CONTROL)].mean(axis=0)
    test = counts[list(TEST)]
    value = (test - expected) / numpy.sqrt(expected + 0.5)
    at = value.argmax(axis=0)
    highest = value.max(axis=0)
    order = numpy.argsort(-highest, axis=None)[:PAIRS]
    rows = []
    for flat in order:
        a, b = divmod(int(flat), common)
        d = int(at[a, b])
        rows.append((a, b, list(TEST)[d], float(test[d, a, b]), float(highest[a, b])))
    return float(numpy.mean([r[4] for r in rows])), rows


def planted(text: Text, miscounted: float, rng: random.Random) -> tuple[Text, dict[int, int]]:
    """
    A Latin text written into the paragraphs and lines of the text as the hypothesis says; returns the text and
    the skip of every word type that stands for a word of the message.
    """
    message = read_text(SOURCE)
    rank = {w: i for i, (w, _) in enumerate(Counter(message).most_common())}
    counts = numpy.bincount(text.word[text.word >= 0])
    types = list(range(len(counts)))
    skip_of = lambda t: 5 + t % 6
    feed = iter(message)

    out = numpy.empty(len(text.word), dtype=int)
    used = {}
    at = 0
    while at < len(out):
        end = at
        while end < len(out) and text.paragraph[end] == text.paragraph[at]:
            end += 1

        place = at
        while place < end:
            signal = min(rank[next(feed)], len(types) - 1)
            out[place] = signal
            used[signal] = skip_of(signal)
            skip = skip_of(signal) + (rng.choice((-1, 1)) if rng.random() < miscounted else 0)
            fill = min(skip, end - place - 1)
            out[place + 1 : place + 1 + fill] = rng.choices(types, weights=counts.tolist(), k=fill)
            place += 1 + fill
        at = end
    return Text(out, text.paragraph, text.line, text.names), used


if __name__ == "__main__":
    main()
