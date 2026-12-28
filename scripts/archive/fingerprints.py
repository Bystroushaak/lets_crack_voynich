"""
Fingerprints of the mechanism (RemoteFox, 16 Oct 2026): numbers a cipher device leaves in the text whatever the
language under it, measured the same way on the manuscript and on a cipher, so that a wheel program with state
can be told from the same program without state. The 36 measures of the sieve see the shape of a language and
of its word division (data/sito_stateful_run.txt: the planted stateful cipher 27/36, its null 27/36); these see
what the turning of the wheel leaves along the line.

Alphabet  the wheel's (canon_alphabet.to_wheel) with one exception: `t` and `f` stay apart from `k` and `p`, and a
          bench gallows keeps its own letter (cth -> t e e). The wheel writes both `k` and `t` (ring 2), and the
          drift k -> t along the line (I96) is a fingerprint; merging them, as the sieve does, would erase it.
Lines     a fingerprint is measured on paragraphs of lines; a cipher is laid into the lines and paragraphs of B
          (metrics.shape_of_b, the line lengths of the book in turn) and its state starts anew on every line,
          so that every place in the line has as many words as in the book.

The fingerprints (name: definition; the row of docs/FACTS.md and the script it follows):
  seam bits                 metrics.seam_bits: last glyph -> first glyph of the next word in the line, bits
                            above the words shuffled inside blocks of lines (D1)
  q after -y                share of next words starting with `q` after a word ending in `y`, minus the same
                            after any other end (D1, D2: 31 % against 5 to 9 %)
  tall after -y -n vs -l    share of next words with a tall glyph (k t p f) after a word ending in `y` or `n`,
                            minus after a word ending in `l` (D18, seam_depth.tall_after)
  seam across line end      last glyph of a line -> first glyph of the next line of the paragraph, bits above
                            the first glyphs shuffled among the line starts (E1)
  A drift                   share of class A (family of `a`, no `e`) among the classed words (E, EA, A) at
                            places 6..8 minus places 1..3, lines of 9+ words (I95, line_position_profile)
  t drift                   share of `t` among words whose gallows is `k` or `t`, places 6..8 minus 1..3, lines
                            of 9+ words that do not open a paragraph (I96, line_position_profile.check_kt)
  t drift inside a class    the same inside class E and inside class A, the mean of the two (I96 check)
  t by run of a class       share of `t` at the 3rd and later word of a run of the same class minus at the 1st
                            word of a run, inner words of lines of 7+ words (I101: the fine counter goes with the
                            place in the line, not with the place in the run, 0.35 -> 0.38 against 0.29 -> 0.39)
  colour by paragraph: A    the colour of a line (share of class A among its inner words, lines of 5+ words) as
                            R squared between the paragraphs of the text, minus the same with the colours
                            permuted among the lines (I112, line_colour_sources; the cipher has no pages, so
                            the paragraph, which I112 gives the same 0.23 to 0.28, stands for the page)
  colour by paragraph: e    the same with the mean count of `e` of the inner words as the colour

Reference  the pages of B (careful stack, free variants not merged) in GROUPS groups by stride (page k goes to
           group k % GROUPS), some 3 400 words each, the size of a cipher of the sieve (3 000 units): the value
           of the manuscript is the mean of the groups, its spread their standard deviation.
Score      z of every fingerprint in units of that spread; the distance of a text is the root mean square of its
           z (a fingerprint the text or the reference cannot have, e.g. no word with `k` or `t`, or a value off
           a reference without spread, counts as |z| = NAN_Z; on a reference without spread 0). Lower is
           closer. A cipher is judged against its null and against the same program without state, never by a
           threshold.
"""

from __future__ import annotations

import sys
import math
import random
import itertools
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import canon_alphabet as canon  # noqa: E402
from rotating_web import mutual  # noqa: E402

GROUPS = 8
STACK = "careful"
NAN_Z = 10.0
SHUFFLES = 20
TALL = frozenset("ktpf")
EARLY = (1, 2, 3)
LATE = (6, 7, 8)
NAMES = (
    "seam bits",
    "q after -y",
    "tall after -y -n vs -l",
    "seam across line end",
    "A drift",
    "t drift",
    "t drift inside a class",
    "t by run of a class",
    "colour by paragraph: A",
    "colour by paragraph: e",
)

SH_READINGS = ("glyph", "bench")
BENCH_ORDERS = ("fixed", "open")
ALPHABETS = ("glyphs", "units")
MOST_READINGS = 81

Word = tuple[str, ...]
Text = list[list[list[Word]]]


class Reading(tuple):
    """
    A word with more than one reading in the alphabet: the tuple is the canonical (first) reading, which every
    consumer that knows nothing of alternatives sees; `alts` holds all of them, the canonical first. Equality
    and hash go by all the readings, so a sh word read s e e and the written word s e e stay two words in a
    Counter or a set.
    """

    alts: tuple[Word, ...]

    def __new__(cls, alts: tuple[Word, ...]) -> Reading:
        self = super().__new__(cls, alts[0])
        self.alts = tuple(alts)
        return self

    def __getnewargs__(self) -> tuple:
        return (self.alts,)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Reading) and self.alts == other.alts

    def __ne__(self, other: object) -> bool:
        return not self == other

    def __hash__(self) -> int:
        return hash(("reading", self.alts))


def alternatives(word: Word) -> tuple[Word, ...]:
    """Every reading of a word: its alts when it is a Reading, else the word itself."""
    return getattr(word, "alts", (word,))


def as_word(alts: tuple[Word, ...]) -> Word:
    """One reading as a plain tuple, more as a Reading; the alternatives deduplicated, their order kept."""
    alts = tuple(dict.fromkeys(alts))
    return tuple(alts[0]) if len(alts) == 1 else Reading(alts)


def glyph_readings(glyph: str, sh: str = "bench", bench_order: str = "open") -> tuple[Word, ...]:
    """
    The readings of one glyph in the alphabet of the fingerprints. A bench with a glyph X written into it is
    e + X + e (canon_alphabet.bench_with): the bench gallows with X its own letter (cth -> t), sh with X one of
    s, r, d (sh "bench"; "glyph" keeps sh one glyph, as before 19 Oct 2026). bench_order "open": the orders
    tee, ete, eet are alternatives; "fixed": canon_alphabet.DEFAULT_ORDER only (the reading before 19 Oct 2026).
    """
    if sh not in SH_READINGS or bench_order not in BENCH_ORDERS:
        raise ValueError(f"unknown reading: sh {sh}, bench order {bench_order}")
    orders = canon.ORDERS if bench_order == "open" else (canon.DEFAULT_ORDER,)
    if glyph in canon.BENCH_GALLOWS:
        return canon.bench_with(glyph[1], orders)
    if glyph == "sh" and sh == "bench":
        return tuple(r for letter in canon.SH_LETTERS for r in canon.bench_with(letter, orders))
    return (to_alphabet((glyph,)),)


def readings(glyphs: Word, sh: str = "bench", bench_order: str = "open", alphabet: str = "glyphs", merge_pf: bool = False) -> tuple[Word, ...]:
    """
    Every reading of a word (glyphs as lines.GLYPHS cuts it), the canonical first (the first reading of every
    glyph). A word with several benches has the product of their readings; it is cut at MOST_READINGS in the
    order of the product (the later readings of the first bench go before the readings of the later ones), which
    touches only words with two sh and a bench gallows or with three sh (two sh: 81 readings, kept whole).
    alphabet "glyphs" (the default, the reading of 19 Oct 2026): glyph by glyph as glyph_readings, the a family
    cut into a, i, n, a bare c e. alphabet "units" (20 Oct 2026): canon_alphabet.unit_readings, the a family one
    unit, a bare c before a gallows also a begun bench, f read as p only with merge_pf.
    """
    if alphabet not in ALPHABETS or (merge_pf and alphabet != "units"):
        raise ValueError(f"unknown reading: alphabet {alphabet}, merge_pf {merge_pf}")
    if alphabet == "units":
        if sh not in SH_READINGS or bench_order not in BENCH_ORDERS:
            raise ValueError(f"unknown reading: sh {sh}, bench order {bench_order}")
        orders = canon.ORDERS if bench_order == "open" else (canon.DEFAULT_ORDER,)
        per_glyph = canon.unit_readings("".join(glyphs), orders, sh == "bench", merge_pf)
    else:
        per_glyph = [glyph_readings(g, sh, bench_order) for g in glyphs]
    product = itertools.islice(itertools.product(*per_glyph), MOST_READINGS)
    return tuple(dict.fromkeys(tuple(g for part in combo for g in part) for combo in product))


def read_word(glyphs: Word, sh: str = "bench", bench_order: str = "open", alphabet: str = "glyphs", merge_pf: bool = False) -> Word:
    """A word in the alphabet with its alternatives (a Reading when there are several)."""
    return as_word(readings(glyphs, sh, bench_order, alphabet, merge_pf))


def piece_readings(piece: str, sh: str = "bench", bench_order: str = "open", alphabet: str = "glyphs", merge_pf: bool = False) -> tuple[Word, ...]:
    """Every reading of a piece the wheel writes (EVA as on the wheel), the canonical first."""
    return readings(tuple(canon.GLYPHS.findall(piece)), sh, bench_order, alphabet, merge_pf)


def to_alphabet(glyphs: Word) -> Word:
    """One word in the alphabet of the wheel with `t`, `f` and the letter of a bench gallows kept."""
    out: list[str] = []
    for glyph in glyphs:
        if glyph in ("t", "f"):
            out.append(glyph)
        elif glyph in canon.BENCH_GALLOWS:
            out.extend(glyph[1] if c == "t" else "e" for c in canon.DEFAULT_ORDER)
        else:
            out.extend(canon.to_wheel((glyph,)))
    return tuple(out)


def piece_glyphs(piece: str) -> Word:
    """A piece the wheel writes (EVA as on the wheel) in the alphabet of the fingerprints."""
    return to_alphabet(tuple(canon.GLYPHS.findall(piece)))


def text_in_alphabet(text: Text) -> Text:
    return [[[to_alphabet(w) for w in line] for line in paragraph] for paragraph in text]


def as_wheel(text: Text) -> Text:
    """The text in the sieve's alphabet (t -> k, f -> p): what the gate of lamac_sito counts its kinds in."""
    return [[[tuple({"t": "k", "f": "p"}.get(g, g) for g in w) for w in line] for line in paragraph] for paragraph in text]


def measure(text: Text) -> dict[str, float]:
    """Every fingerprint of one text (paragraphs of lines of words in the alphabet of the fingerprints)."""
    lines = [line for paragraph in text for line in paragraph if line]
    inner_lines = [line for paragraph in text for line in paragraph[1:] if line]
    rng = random.Random(1)
    t_inside = [drift(t_shares(inner_lines, cls)) for cls in ("E", "A")]
    return {
        "seam bits": metrics.seam_bits(lines),
        "q after -y": start_after(lines, "q"),
        "tall after -y -n vs -l": tall_after(lines),
        "seam across line end": across_line_end(text, rng),
        "A drift": drift(a_shares(lines)),
        "t drift": drift(t_shares(inner_lines, None)),
        "t drift inside a class": statistics.fmean(t_inside) if not any(math.isnan(v) for v in t_inside) else math.nan,
        "t by run of a class": by_run(lines),
        "colour by paragraph: A": paragraph_colour(text, colour_a, rng),
        "colour by paragraph: e": paragraph_colour(text, colour_e, rng),
    }


def start_after(lines: list[list[Word]], first: str) -> float:
    after_y, after_other = [0, 0], [0, 0]
    for line in lines:
        for a, b in zip(line, line[1:]):
            cell = after_y if a[-1] == "y" else after_other
            cell[0] += b[0] == first
            cell[1] += 1
    return ratio(*after_y) - ratio(*after_other)


def tall_after(lines: list[list[Word]]) -> float:
    after_yn, after_l = [0, 0], [0, 0]
    for line in lines:
        for a, b in zip(line, line[1:]):
            if a[-1] == "y" or a[-1].endswith("n"):
                cell = after_yn
            elif a[-1].endswith("l"):
                cell = after_l
            else:
                continue

            cell[0] += any(g in TALL for g in b)
            cell[1] += 1
    return ratio(*after_yn) - ratio(*after_l)


def across_line_end(text: Text, rng: random.Random) -> float:
    pairs = [(line[-1][-1], below[0][0]) for paragraph in text for line, below in zip(paragraph, paragraph[1:]) if line and below]
    if len(pairs) < 2:
        return math.nan

    ends, starts = [a for a, _ in pairs], [b for _, b in pairs]
    shuffled = []
    for _ in range(SHUFFLES):
        rng.shuffle(starts)
        shuffled.append(mutual(Counter(zip(ends, starts))))
    return mutual(Counter(pairs)) - statistics.fmean(shuffled)


def klass(word: Word) -> str:
    has_e = "e" in word or "sh" in word
    has_a = any(g.startswith("a") for g in word)
    return "EA" if has_e and has_a else "E" if has_e else "A" if has_a else "N"


def a_shares(lines: list[list[Word]]) -> dict[int, float]:
    out = {}
    long = [line for line in lines if len(line) >= 9]
    for place in EARLY + LATE:
        classes = Counter(klass(line[place]) for line in long)
        classed = classes["E"] + classes["EA"] + classes["A"]
        out[place] = classes["A"] / classed if classed else math.nan
    return out


def t_shares(lines: list[list[Word]], cls: str | None) -> dict[int, float]:
    """Share of `t` among the k/t gallows at every place; the caller leaves out the first lines of paragraphs."""
    out = {}
    long = [line for line in lines if len(line) >= 9]
    for place in EARLY + LATE:
        seen = [gallows_kt(line[place]) for line in long if cls is None or klass(line[place]) == cls]
        letters = [g for g in seen if g]
        out[place] = letters.count("t") / len(letters) if letters else math.nan
    return out


def gallows_kt(word: Word) -> str | None:
    for g in word:
        if g in ("k", "t"):
            return g
        if g in TALL:
            return None
    return None


def drift(shares: dict[int, float]) -> float:
    return statistics.fmean(shares[p] for p in LATE) - statistics.fmean(shares[p] for p in EARLY)


def by_run(lines: list[list[Word]]) -> float:
    first, later = [0, 0], [0, 0]
    for line in lines:
        if len(line) < 7:
            continue

        run, before = 0, None
        for k, word in enumerate(line):
            cls = klass(word)
            run = run + 1 if cls == before else 1
            before = cls
            g = gallows_kt(word)
            if g is None or k == 0 or k == len(line) - 1 or run == 2:
                continue

            cell = first if run == 1 else later
            cell[0] += g == "t"
            cell[1] += 1
    return ratio(*later) - ratio(*first)


def paragraph_colour(text: Text, colour, rng: random.Random) -> float:
    """R squared of a line colour between paragraphs (2+ coloured lines), minus the same with colours permuted."""
    groups = []
    for paragraph in text:
        values = [colour(line[1:-1]) for line in paragraph if len(line) >= 5]
        values = [v for v in values if not math.isnan(v)]
        if len(values) >= 2:
            groups.append(values)
    if len(groups) < 2:
        return math.nan

    sizes = [len(g) for g in groups]
    flat = [v for g in groups for v in g]
    permuted = []
    for _ in range(SHUFFLES):
        rng.shuffle(flat)
        at, regrouped = 0, []
        for size in sizes:
            regrouped.append(flat[at : at + size])
            at += size
        permuted.append(r_squared(regrouped))
    return r_squared(groups) - statistics.fmean(permuted)


def r_squared(groups: list[list[float]]) -> float:
    flat = [v for g in groups for v in g]
    mean = statistics.fmean(flat)
    total = sum((v - mean) ** 2 for v in flat)
    between = sum(len(g) * (statistics.fmean(g) - mean) ** 2 for g in groups)
    return between / total if total else math.nan


def colour_a(words: list[Word]) -> float:
    return sum(klass(w) == "A" for w in words) / len(words)


def colour_e(words: list[Word]) -> float:
    return statistics.fmean(w.count("e") for w in words)


def ratio(hits: int, total: int) -> float:
    return hits / total if total else math.nan


@dataclass(frozen=True)
class Reference:
    """The fingerprints of a reference text in GROUPS pieces: mean and spread of every fingerprint."""

    mean: dict[str, float]
    spread: dict[str, float]
    groups: tuple[dict[str, float], ...]


def reference_of(texts: list[Text]) -> Reference:
    """Mean and spread of every fingerprint over `texts`; nan where a text cannot have the fingerprint."""
    values = [measure(t) for t in texts]
    mean, spread = {}, {}
    for n in NAMES:
        seen = [float(v[n]) for v in values]
        nan = any(math.isnan(x) for x in seen)
        mean[n] = math.nan if nan else statistics.fmean(seen)
        spread[n] = math.nan if nan else statistics.stdev(seen)
    return Reference(mean, spread, tuple(values))


def manuscript_texts() -> list[Text]:
    """The pages of B in GROUPS groups by stride, careful stack, free variants kept, in the alphabet of the fingerprints."""
    layers = metrics.LAYERS[STACK]
    pages = metrics.pages_of_b()
    groups = []
    for rest in range(GROUPS):
        chosen = frozenset(page for k, page in enumerate(pages) if k % GROUPS == rest)
        groups.append(text_in_alphabet(corpus.paragraphs(layers, language="B", pages=chosen)))
    return groups


def manuscript_reference() -> Reference:
    return reference_of(manuscript_texts())


def distance(values: dict[str, float], reference: Reference) -> tuple[float, dict[str, float]]:
    """Root mean square of the z of every fingerprint against the reference, and the z themselves."""
    z = {}
    for name in NAMES:
        value, spread = values[name], reference.spread[name]
        if math.isnan(value) or math.isnan(spread):
            z[name] = NAN_Z
            continue
        if not spread:
            z[name] = 0.0 if value == reference.mean[name] else NAN_Z
            continue

        z[name] = (value - reference.mean[name]) / spread
    return math.sqrt(statistics.fmean(v * v for v in z.values())), z
