"""
The numbers of STRANGE.md, SCRIBES.md and SIFRA.md (sections Jednotka, Tvar slova, Pořadí) measured again in the
alphabet of the wheel (RemoteFox, 23 Oct 2026: the documents of 5 and 6 Oct still count in EVA).

Question  which of the numbers measured on 5 and 6 Oct 2026 in EVA, with the free variants merged (t > k, f > p,
          sh > ch, cth > ckh, runs of i > i), change when the text is read in the canon
          (remotefox/remotefox_abeceda.md), and does any conclusion change with them.
Measure   the functions of the scripts that gave the numbers, imported, not rewritten: forward.fingerprint
          (bits per glyph, positional rigidity, hapax, boundary information; A2, A3, A6, C2), facts (word entropy,
          Zipf, ending agreement, couplings, last glyph against word, word-bigram gain, bursts; C1, C5, G1, E1,
          D5, F1, H3), machines_grille.seam_bits (D1, A19), the hand measures of hands.py (seam_rule.guess and
          start, ending_typology.features; H11), the depth of the seam of seam_languages (C16), the order above
          the seam of order_beyond_seam and the runs of repeats.covered (F18, the gain above the seam), the places
          of drawing_restart (A35: words beginning with d, y, s first in a line, behind a drawing, inside). Where a
          measure names EVA glyphs, the same question in the canon's units: a word ending in -n is a word
          ending in an a-family unit with n (ain, aiin ...) or in a bare n; -am is the unit am; the gallows are
          k t p f, with the letter of a bench; the beginning, core and ending of a word are cut by
          seam_table_canon.split (the canon's cut, an a-family unit at the end is an ending).
          Simplified here, no script of the original: the words drawn glyph by glyph from the two before (A46)
          as a trigram model of the text itself, hapax among the types of TRIGRAM_WORDS words. EVA goes through
          the same simplified code, so the change is the alphabet's. The letter in front of the first word of a
          line (A21, the rule of corpus.py) is not measured; what the canon does to words beginning with s or d
          is in the places of drawing_restart.
Readings  EVA merged: the corpus as the old measures read it (metrics.sample_text, merged). Canon: the same
          words unmerged (metrics.sample_text merged=False, order_beyond_seam.voynich for the hands), every
          word through canon_alphabet.unit_readings, ONE fixed reading for the whole book per column (a
          temporary bound, rule 2 of the canon: the readings per occurrence are the canon; a statistic of the
          whole text needs one text): the bench with the letter in order tee, ete or eet; sh as the bench
          with s or d; a bare c before a gallows read e + gallows. The four columns are the spread the choice
          makes. Bare r and s kept apart (rs_hook not taken: it is an alternative per occurrence, not a
          reading of the text).
Null      each measure's own (the shuffles of the original functions); EVA through the same code beside it.
Control   the EVA column reproduces the stored numbers (data/metrics/tables/written.tsv, FAKTA rows); a
          measure whose EVA column does not, is reported as such.
Merged    in EVA what the old readers merged; in the canon nothing but the canon's readings (g = m, bare h and
          c = e, j = d, b = i n, u = an, runs of i outside the a family = i).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/canon_recount.py > canon_recount_run.txt
"""

from __future__ import annotations

import math
import random
import facts
import corpus
import metrics
import statistics
import word_parts
import seam_languages
import drawing_restart
import seam_table_canon
import order_beyond_seam
import canon_alphabet as canon
from repeats import covered
from seam_rule import guess
from seam_rule import start
from collections import Counter
from collections import defaultdict
from ending_typology import features
from machines_grille import seam_bits

Word = tuple[str, ...]
Text = list[list[list[Word]]]

READINGS = {"canon tee s": ("tee", "s"), "canon tee d": ("tee", "d"), "canon ete s": ("ete", "s"), "canon eet s": ("eet", "s")}
COLUMNS = ("EVA merged", *READINGS)
EVA_GALLOWS = ("k", "p", "ckh", "cph")
CANON_GALLOWS = ("k", "t", "p", "f")
WINDOW = 500
TOP_WORDS = 50
TRIGRAM_WORDS = 9000
HERBAL_WORDS = 3358
SEED = 1


def main() -> None:
    print(__doc__.split("Run from")[0])
    print("== 1. The book, as written: languages A and B (DIVNE, SIFRA Jednotka, Tvar slova, Pořadí)")
    for sample in ("B", "A"):
        show(f"written {sample}", {column: book_measures(text, column != "EVA merged") for column, text in readings_of("written", sample).items()})

    print("\n== 2. Hands as written (PISARI, H11; hands 4 and 5 have little paragraph text)")
    for hand in "12345":
        show(f"written hand {hand}", {column: hand_measures(text, column != "EVA merged") for column, text in readings_of("written", f"hand {hand}").items()})

    print("\n== 3. Cut carefully (A19: the split words)")
    show("careful B", {column: book_measures(text, column != "EVA merged") for column, text in readings_of("careful", "B").items()})
    for hand in "123":
        show(f"careful hand {hand}", {column: {"seam (bits)": seam_bits([line for paragraph in text for line in paragraph])} for column, text in readings_of("careful", f"hand {hand}").items()})

    print(f"\n== 4. Herbal A against herbal B, clean text, the first {HERBAL_WORDS} words (A48)")
    for language in "AB":
        raw = herbal(language, merged=False)
        texts = {"EVA merged": herbal(language, merged=True), **{column: in_canon(raw, *reading) for column, reading in READINGS.items()}}
        show(
            f"clean herbal {language}",
            {
                column: {
                    "seam (bits)": seam_bits([line for paragraph in text for line in paragraph]),
                    "word length": statistics.fmean(len(w) for paragraph in text for line in paragraph for w in line),
                }
                for column, text in texts.items()
            },
        )

    print("\n== 5. Order above the seam and repeated runs, hands 1 to 3, spaces made regular (order_beyond_seam, F18)")
    hands = order_beyond_seam.voynich()
    for hand in "123":
        respaced = order_beyond_seam.respace(hands[hand])
        texts = {"EVA merged": [[[order_beyond_seam.merge(w) for w in line] for line in page] for page in respaced]}
        texts.update({column: [[[canon_word("".join(w), *reading) for w in line] for line in page] for page in respaced] for column, reading in READINGS.items()})
        show(f"hand {hand}", {column: order_measures(text) for column, text in texts.items()})
        show(f"hand {hand}, first and last word of the line dropped", {column: order_measures([[line[1:-1] for line in page if len(line) >= 4] for page in text]) for column, text in texts.items()})

    raw = corpus.paragraphs(metrics.LAYERS["written"])
    texts = {"EVA merged": corpus.paragraphs(metrics.LAYERS["written"] + ("merged",)), **{column: in_canon(raw, *reading) for column, reading in READINGS.items()}}
    print("\n== 6. What follows p and f (A12, raw EVA against the canon), and the endings (A4)")
    for column, text in texts.items():
        words = [w for paragraph in text for line in paragraph for w in line]
        print(f"  {column:<14} after p: {followers(words, 'p')}   after f: {followers(words, 'f')}")
    raw_words = [w for paragraph in raw for line in paragraph for w in line]
    print(f"  {'raw EVA':<14} after p: {followers(raw_words, 'p')}   after f: {followers(raw_words, 'f')}")
    for column, text in texts.items():
        endings = Counter(split_of(w, column != "EVA merged")[2] for paragraph in text for line in paragraph for w in line)
        total = sum(endings.values())
        top = endings.most_common(17)
        print(f"  {column:<14} endings: {len(endings)} kinds, none {endings[()] / total:.1%}; " + " ".join(f"{''.join(e) or '-'} {n / total:.1%}" for e, n in top))

    print("\n== 7. Words beginning with d, y or s by place in the line, behind a drawing too (drawing_restart, A35)")
    tokens = list(corpus.tokens())
    hand_of = {token.page: token.hand for token in tokens}
    lines = drawing_restart.read_lines({(token.page, token.locus) for token in tokens if token.opens})
    firsts = {"EVA (first glyph)": drawing_restart.first_glyph, **{column: first_unit(*reading) for column, reading in READINGS.items()}}
    for label, wanted in (("all hands", "12345-"), ("hand 1", "1"), ("hand 2", "2"), ("hand 3", "3")):
        mine = [line for line in lines if hand_of.get(line[0], "-") in wanted]
        broken = [line for line in mine if len(line[2]) > 1]
        places = drawing_restart.placed(mine)
        places["inside broken lines"] = drawing_restart.placed(broken)["inside"]
        shown_places = ("first of a line", "first behind a drawing", "inside broken lines", "inside")
        show(
            label,
            {column: {f"{place} ({len(places[place])})": sum(first(w) in ("d", "y", "s") for w in places[place]) / len(places[place]) for place in shown_places} for column, first in firsts.items()},
        )


def first_unit(order: str, sh: str):
    return lambda written: canon_word(written, order, sh)[0]


def readings_of(stack: str, sample: str) -> dict[str, Text]:
    """The sample as the old measures read it and in every fixed reading of the canon."""
    raw = metrics.sample_text(stack, sample, merged=False)
    return {"EVA merged": metrics.sample_text(stack, sample), **{column: in_canon(raw, *reading) for column, reading in READINGS.items()}}


def in_canon(text: Text, order: str, sh: str) -> Text:
    return [[[canon_word("".join(w), order, sh) for w in line] for line in paragraph] for paragraph in text]


def canon_word(written: str, order: str, sh: str) -> Word:
    """A word in the units of the canon, one fixed reading: the benches in `order`, sh as the bench with `sh`."""
    benches = tuple(canon.bench_with(letter, (order,))[0] for letter in canon.SH_LETTERS)
    out: list[str] = []
    for alternatives in canon.unit_readings(written, orders=(order,)):
        out.extend(alternatives[canon.SH_LETTERS.index(sh)] if alternatives == benches else alternatives[0])
    return tuple(out)


def book_measures(text: Text, in_units: bool) -> dict[str, float]:
    context = facts.Context(text)
    words = context.words
    printed = context.fingerprint
    length = statistics.fmean(len(w) for w in words)
    entropy = facts.word_entropy(context)
    cores = Counter(split_of(w, in_units)[1] for w in words)
    out = {
        "words": len(words),
        "types in the first 20000": len(set(words[:20_000])),
        "once among types (9000 words)": once_among_types(words[:9000]),
        "word entropy (bits)": entropy,
        "bits per glyph": printed["bits_per_glyph"],
        "positional rigidity": printed["positional_rigidity"],
        "word length": length,
        "word length spread": statistics.pstdev(len(w) for w in words),
        "glyph rule x (length+1) / word entropy": printed["bits_per_glyph"] * (length + 1) / entropy,
        "Zipf top-20 length ratio": facts.zipf_abbreviation_ratio(context),
        "ending agreement (last glyph)": facts.ending_agreement(context),
        "seam (bits)": seam_bits(context.lines),
        "coupling inside line (mbit)": facts.inside_line_coupling(context),
        "coupling across line (mbit)": facts.across_line_coupling(context),
        "last glyph / word as predictor": facts.last_glyph_versus_word(context),
        "word-bigram gain (bits)": facts.word_bigram_gain(context),
        "frequent words in bursts": facts.frequent_word_burstiness(context),
        "four commonest cores": sum(n for _, n in cores.most_common(4)) / len(words),
        "four commonest cores are": " ".join("".join(c) or "-" for c, _ in cores.most_common(4)),
        "two gallows in a word": sum(sum(g in gallows_of(in_units) for g in w) >= 2 for w in words) / len(words),
        "trigram words: once among types": once_among_types(trigram_words(words, len(words[:TRIGRAM_WORDS]), random.Random(SEED))),
    }
    for gallows in ("k", "t", "kt") if in_units else ("k",):
        for final, form, name in (("y", 0, "q o g after -y"), ("n", 1, "o g after -n"), ("o", 2, "bare g after -o")):
            out[f"{name.replace('g', gallows)}"] = stem_form_share(context.lines, final, form, gallows, in_units)
    return out


def hand_measures(text: Text, in_units: bool) -> dict[str, float]:
    lines = [line for paragraph in text for line in paragraph]
    words = [w for line in lines for w in line]
    inside = [(a, b) for line in lines for a, b in zip(line, line[1:])]
    windows = [words[at : at + WINDOW] for at in range(0, len(words) - WINDOW + 1, WINDOW)]
    first = [line[0] for line in lines if len(line) > 2]
    last = [line[-1] for line in lines if len(line) > 2]
    inner = [w for line in lines if len(line) > 2 for w in line[1:-1]]
    after_y = [start(b) == "qo" for a, b in inside if a[-1] == "y"]
    train = [((a[-1],), start(b)) for a, b in inside[::2]]
    test = [((a[-1],), start(b)) for a, b in inside[1::2]]
    seam = guess(train, test) - guess([((), o) for _, o in train], [((), o) for _, o in test])
    units = [u for w in words for u in w]
    ending_n = [ends_in_n(u, in_units) for u in units]
    context = facts.Context(text)
    stream = seam_languages.Stream("manuscript", "manuscript", [w for line in lines for w in line], gaps_of(text))
    depth = seam_languages.depth(stream)
    return {
        "words": len(words),
        "bits per glyph (windows of 500)": statistics.fmean(bits_per_glyph(window) for window in windows),
        "endings for 90 % (windows of 500)": statistics.fmean(features(window)[0] for window in windows),
        "cut endings for 90 % (windows of 500)": statistics.fmean(endings_for_most(window, in_units) for window in windows),
        "q at word start": sum(w[0] == "q" for w in words) / units.count("q"),
        "n at word end": sum(ends_in_n(w[-1], in_units) for w in words) / sum(ending_n),
        "words with two gallows": sum(sum(g in gallows_of(in_units) for g in w) >= 2 for w in words) / len(words),
        "qo- after -y": sum(after_y) / len(after_y),
        "seam: accuracy gained (points)": 100 * seam,
        "seam (bits)": seam_bits(lines),
        "line start with y/s/d": sum(w[0] in ("y", "s", "d") for w in first) / len(first),
        "inner word with y/s/d": sum(w[0] in ("y", "s", "d") for w in inner) / len(inner),
        "-am at line end": sum(ends_in_am(w, in_units) for w in last) / len(last),
        "-am inside line": sum(ends_in_am(w, in_units) for w in inner) / len(inner),
        "once among types (9000 words)": once_among_types(words[:9000]),
        "types in the first 10000": len(set(words[:10_000])),
        "word-bigram gain (bits)": facts.word_bigram_gain(context),
        "frequent words in bursts": facts.frequent_word_burstiness(context),
        "seam depth: second / first glyph": depth["second"] / depth["first"],
        f"seam left without the {TOP_WORDS} commonest words": seam_left(stream),
    }


def order_measures(pages: list) -> dict[str, float]:
    """The gain above the seam (order_beyond_seam.measure) and the repeated runs of 4 to 6 words, written and with the seam kept."""
    rng = random.Random(113)
    found = order_beyond_seam.measure(pages, rng)
    pages = order_beyond_seam.truncate(pages)
    kept = [order_beyond_seam.seam_shuffle(pages, rng) for _ in range(order_beyond_seam.SHUFFLES)]
    flat = lambda text: ["".join(w) for page in text for line in page for w in line]
    out = {"gain written (bits)": found[3], "gain, seam kept (bits)": found[4], "gain above the seam (bits)": found[3] - found[4]}
    for n in (3, 4, 5, 6):
        out[f"runs of {n} per 1000, written"] = covered(flat(pages), n)
        out[f"runs of {n} per 1000, seam kept"] = statistics.fmean(covered(flat(text), n) for text in kept)
    return out


def herbal(language: str, merged: bool) -> Text:
    layers = metrics.LAYERS["clean"] + (("merged",) if merged else ())
    out, count = [], 0
    for paragraph in corpus.paragraphs(layers, language=language, pictures="H"):
        if count >= HERBAL_WORDS:
            break
        out.append(paragraph)
        count += sum(map(len, paragraph))
    return out


def split_of(word: Word, in_units: bool) -> tuple[Word, Word, Word]:
    return seam_table_canon.split(word) if in_units else word_parts.split(word)


def endings_for_most(words: list[Word], in_units: bool) -> int:
    """ending_typology.features with the ending of the word's cut instead of its last two glyphs: how many endings make 90 % of words."""
    counts = Counter(split_of(w, in_units)[2] for w in words)
    covered_words = 0
    for kinds, (_, n) in enumerate(counts.most_common(), 1):
        covered_words += n
        if covered_words >= 0.9 * len(words):
            return kinds
    return len(counts)


def gallows_of(in_units: bool) -> tuple[str, ...]:
    return CANON_GALLOWS if in_units else EVA_GALLOWS


def ends_in_n(unit: str, in_units: bool) -> bool:
    return unit == "n" or (in_units and bool(canon.A_FAMILY.fullmatch(unit)) and unit.endswith("n"))


def ends_in_am(word: Word, in_units: bool) -> bool:
    return word[-1:] == ("am",) if in_units else word[-2:] == ("a", "m")


def stem_form_share(lines: list, final: str, form: int, gallows: str, in_units: bool) -> float:
    """Among the next words whose stem starts with the gallows (g-, o g-, q o g-), the share of one form after a word ending in `final` (facts.k_stem_form_share)."""
    found = []
    for line in lines:
        for a, b in zip(line, line[1:]):
            if not (ends_in_n(a[-1], in_units) if final == "n" else a[-1] == final):
                continue
            shape = next((k for k, size in enumerate((3, 2, 1)) if len(b) >= size and b[size - 1] in gallows and b[: size - 1] == ("q", "o")[3 - size :]), None)
            if shape is not None:
                found.append(shape == form)
    return sum(found) / len(found) if found else math.nan


def once_among_types(words: list[Word]) -> float:
    counts = Counter(words)
    return sum(n == 1 for n in counts.values()) / len(counts)


def trigram_words(words: list[Word], count: int, rng: random.Random) -> list[Word]:
    """Words drawn glyph by glyph from the two glyphs before, as the text itself has them."""
    table: dict[tuple[str, str], Counter] = defaultdict(Counter)
    for w in words:
        padded = ("^", "^", *w, "$")
        for a, b, c in zip(padded, padded[1:], padded[2:]):
            table[a, b][c] += 1
    options = {key: (list(c), list(c.values())) for key, c in table.items()}
    out = []
    for _ in range(count):
        a, b, drawn = "^", "^", []
        while True:
            c = rng.choices(*options[a, b])[0]
            if c == "$":
                break
            drawn.append(c)
            a, b = b, c
        out.append(tuple(drawn))
    return out


def bits_per_glyph(words: list[Word]) -> float:
    """hands.measure: the next glyph given the one before, word start and end as glyphs."""
    glyphs, pairs = Counter(), Counter()
    for w in words:
        padded = ("^", *w, "$")
        for a, b in zip(padded, padded[1:]):
            pairs[a, b] += 1
            glyphs[a] += 1
    total = sum(pairs.values())
    return -sum(c / total * math.log2(c / glyphs[a]) for (a, _), c in pairs.items())


def gaps_of(text: Text) -> list[str]:
    """seam_languages.manuscript_stream: the kind of every boundary."""
    gaps: list[str] = []
    for paragraph in text:
        for line in paragraph:
            gaps += ["space"] * (len(line) - 1) + ["line"]
        gaps[-1] = "paragraph"
    return gaps[:-1]


def seam_left(stream: seam_languages.Stream) -> float:
    """seam_languages.told_removed: the seam among the boundaries touching none of the commonest words, over the seam of all."""
    rng = random.Random(6)
    pairs = stream.pairs(stream.inside)
    common = {w for w, _ in Counter(stream.words).most_common(TOP_WORDS)}
    rest = [(pair, at) for pair, at in pairs if stream.words[at] not in common and stream.words[at + 1] not in common]
    return seam_languages.excess(rest, rng) / seam_languages.excess(pairs, rng)


def followers(words: list[Word], glyph: str) -> str:
    after = Counter(w[k + 1] if k + 1 < len(w) else "$" for w in words for k, g in enumerate(w) if g == glyph)
    total = sum(after.values())
    return f"n {total}: " + " ".join(f"{g} {n / total:.0%}" for g, n in after.most_common(5))


def show(label: str, rows: dict[str, dict[str, float]]) -> None:
    print(f"\n  {label}")
    print(f"    {'':<44}" + "".join(f"{column:>15}" for column in rows))
    names = dict.fromkeys(name for row in rows.values() for name in row)
    for name in names:
        print(f"    {name:<44}" + "".join(f"{shown(rows[column].get(name, '')):>15}" for column in rows))


def shown(value) -> str:
    if isinstance(value, str):
        return value[:14]
    if isinstance(value, int) or (isinstance(value, float) and value.is_integer() and abs(value) >= 100):
        return f"{value:.0f}"
    return f"{value:.4g}"


if __name__ == "__main__":
    main()
