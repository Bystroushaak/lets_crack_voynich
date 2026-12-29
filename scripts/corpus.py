"""
The normalized corpus: one table of the words of the manuscript with their place and with layers (RemoteFox, 4 Oct 2026)

The transliteration is kept as it is. Every word gets a row in corpus/tokens.tsv with where it stands and with
what each normalization makes of it, so that a script asks for the text with the layers it wants and nothing is
ever overwritten. The layers, in the order they are applied:

noise     A word with an unreadable or rare glyph (? g x v b j z u, a broken ligature c or h) is marked; the
          layer leaves the word out. The layer "unreadable" leaves out only the words with ?, as the old
          readers of the transliteration do.
letters   The glyph in front of the first word of a line or of a paragraph. A glyph counts when it starts the
          first word of the line (of the paragraph) at least ENRICHED times as often as a word inside the line.
          It is taken off when the rest of the word stands inside lines at least REST_FLOOR times and at least
          RATIO times as often as the whole word does. The same rule on the second word of the line shows how
          often it fires where there is no such glyph.
careful   The glued words cut apart by the careful rule of scripts/unglued.py (only pieces the manuscript also
loose     writes apart), or by the loose rule (every cut into two words of the pattern).
ends      The m that ends the last word of a line, read as r or l. A word is marked when it is the last of a line
          of the text of paragraphs, ends in m, and its forms in r and in l together stand before the last two
          words of lines at least REST_FLOOR times and at least RATIO times as often as the word itself. Which
          of the two m stands for cannot be read from the text (hidden on words inside lines it is guessed right
          six times in ten, scripts/line_end_m.py), so the mark says "m>r" or "m>l" only when one form is RATIO
          times as common as the other, and the layer changes only those words. Otherwise the mark carries both
          glyphs, the commoner first ("m>lr"), and the word stays as written. The layer replaces a glyph, so it
          has its own columns (end, restored and the two cuts of the restored word) and the columns of the
          other layers do not know about it. The same rule on the word before the last shows how often it
          fires where the habit is not.
pieces    Every word that is not one word of the pattern (scripts/slot_rings.py) cut into words of the pattern
standing  to the end: the fewest pieces, ties by the commonest pieces (the rule of scripts/words_once.py,
          PatternCut; the careful and the loose cut stop at two). The pattern is read on the word with the free
          variants merged and the cut is stored on the word as written. It is an upper bound of what gluing
          explains: it stands on one pattern and takes words in l- and forms like cheky for glued words
          (docs/pozorovani/slova_jednou.md). The layer "standing" is the cautious end: a word outside the
          pattern is cut only when it is wholly a chain of written words that stand COMMON times and more in
          the text of paragraphs, and stays whole otherwise. The truth lies between the two. Control printed by
          build: words of the pattern that stand next to each other, glued by two and by three and cut again.
bucket    Every unit one bucket beginning + core + ending (RemoteFox, 6 Oct 2026, docs/pozorovani/bucket_korpus.md): the cut into
          standing words, and then every piece glued to its neighbour. A piece is a word without a core (an
          ending alone, a beginning alone, or a beginning and an ending: l, ol, o, d) that the manuscript
          mostly writes together with the word behind it, measured the way scripts/glued_words.py measures
          its list, for every word: together are the written words outside the pattern that begin with it
          and whose rest is a word of the pattern, apart the places where it stands in front of a word of
          the pattern and the two would not be one word of the pattern. A word without a core met MET_FLOOR
          times and more and written together in more than MOSTLY of them is a piece (l, r, ol, al, o, d);
          or, ar, daiin, dy stay words. A word with a core is a bucket whatever its share: for che, cho,
          cheo the measure counts every word outside the pattern that begins with them (chodaiin, choky),
          and taken for pieces they glue lines of words written apart into one unit (build prints the rule
          without that condition). The pieces are learned on the text of paragraphs without noise, on the
          stems with the free variants merged. A piece goes to the unit behind it in its piece of writing,
          several pieces in a row to
          the same one; at the end of the piece of writing (the end of the line, a drawing) to the unit
          before it. The glued unit stands in the row of the word it was glued to and the row of the piece
          holds nothing, so the layer needs the layer noise (the neighbours are the words left without it)
          and reads back only over a whole piece of writing. What is one bucket is the model itself: the
          layer cannot test it. Controls printed by build: a text with known boundaries (words of the
          pattern glued with the shares of the manuscript, as scripts/unglued.py check), and the units
          glued across a space that the manuscript never writes as one word.
merged    The free variants merged as lines.voynich_paragraphs does (t->k, f->p, sh->ch, ii/iii->i...). Not
          stored, applied on reading.

Every row also says whether its line is broken by a drawing (broken: <-> between two words of the locus) and
where the word stands in its piece of writing, which is the line or the part of a line on one side of a drawing
(part, part_place, part_length; docs/FACTS.md A35: the scribe starts again behind a drawing).

Modes:
build   Write the table and print the rules: the glyphs of the line and of the paragraph, how often the rule
        fires, the control on the second word, examples.
table   Vocabulary and the words written once after every layer, on the whole text, on the text of paragraphs
        and on the first SIZE paragraph words of language B (the sample the machines are measured against).

Reading: tokens() gives the rows, words_of(token, layers) the words of one row, lines(layers, ...) the text by
lines and paragraphs(layers, ...) by paragraphs, cut the way lines.voynich_paragraphs cuts them;
paragraph_tokens(...) gives the same paragraphs as rows and in_layers(rows, layers) their words. letters_off(text)
is the rule of the letters for a text that is not in the table (a machine).

Source of the text (one place for every script that reads through this module): use_reading("zl") (the default,
the table as built from ZL) or use_reading("remotefox"): the pages RemoteFox has read from the scan
(page_readings.READ_BY_REMOTEFOX, today f49v) replace their ZL loci, the layers are learned again on the whole
text in memory (~5 s; on ZL the same code gives the table row for row), and only the rows of the read pages are
taken from it, every other page keeps its row of the table. use_reading("it"): the table built the same way from
Takahashi's transcription IT2a-n.txt (corpus/tokens_it.tsv), a second witness of the text for checking a result
against the transcription. A script takes the switch from its command line with reading_from_argv() (--reading
zl|remotefox|it). An alternative of his ({a|b}) enters as its first, as a ZL [a:b] does.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/corpus.py build > corpus/build_run.txt
            PYTHONPATH=../scripts uv run --project .. python ../scripts/corpus.py build it > corpus/build_it_run.txt
"""

from __future__ import annotations

import io
import re
import sys
import math
import random
import functools
import contextlib
import word_parts
from pathlib import Path
from lines import GLYPHS
from box.sources.slot_cut import cut
from q_marker import LOCUS
from variants import merge
from box.sources.glue import fits
from box.sources.glue import glue
from box.sources.glue import Cutter
from box.sources.glue import cut_by
from q_marker import tokenize
from q_marker import PAGE_VAR
from q_marker import INLINE_TAG
from q_marker import RARE_GLYPH
from lines import FREE_VARIANTS
from collections import Counter
from q_marker import ALTERNATIVE
from q_marker import PAGE_HEADER
from dataclasses import fields
from dataclasses import dataclass
from box.sources.glue import glue_rates
from q_marker import INLINE_COMMENT
from box.sources.glue import manuscript_cutter

SOURCE = Path("ZL3b-n.txt")
TABLE = Path("corpus/tokens.tsv")
TRANSCRIPTIONS = {"zl": (SOURCE, TABLE), "it": (Path("IT2a-n.txt"), Path("corpus/tokens_it.tsv"))}
READINGS = ("zl", "remotefox", "it")
READING = "zl"
LAYERS = ("unreadable", "noise", "letters", "careful", "loose", "pieces", "standing", "bucket", "ends", "merged")
CUTS = ("careful", "loose", "pieces", "standing", "bucket")
WHOLE_LINE = ("pieces", "standing", "bucket")
MOSTLY = 0.5
MET_FLOOR = 20
MOSTLY_SWEEP = (0.4, 0.5, 0.6)
CHECK_HANDS = "23"
RARE = set("gxvbjzuch")
ENRICHED = 1.5
GLYPH_FLOOR = 20
REST_FLOOR = 5
RATIO = 10
COMMON = 10
GLUED = (2, 3)
END = "m"
STANDS_FOR = ("r", "l")
SIZE = 20000
SHOWN = 12
BREAK = "/"
EDGE = "|"
STACKS = (
    ("as written", ()),
    ("without noise", ("noise",)),
    ("and without the letters", ("noise", "letters")),
    ("and cut carefully", ("noise", "letters", "careful")),
    ("and cut loosely", ("noise", "letters", "loose")),
    ("and cut into standing words", ("noise", "letters", "standing")),
    ("and cut into buckets", ("noise", "letters", "bucket")),
    ("and cut to the end", ("noise", "letters", "pieces")),
    ("cut carefully only", ("careful",)),
    ("cut loosely only", ("loose",)),
)

Word = tuple[str, ...]


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "build"
    if mode == "build":
        build(sys.argv[2] if len(sys.argv) > 2 else "zl")
    elif mode == "table":
        table()
    else:
        raise ValueError(f"unknown mode {mode}")


def build(transcription: str = "zl") -> None:
    """The table of a transcription (TRANSCRIPTIONS): `corpus.py build` for ZL, `corpus.py build it` for IT."""
    source, table = TRANSCRIPTIONS[transcription]
    rows = read_source(source=source)
    glued_pieces = layered(rows)
    table.parent.mkdir(exist_ok=True)
    names = [f.name for f in fields(Token)]
    table.write_text("\t".join(names) + "\n" + "".join("\t".join(str(getattr(row, name)) for name in names) + "\n" for row in rows))
    seen = Counter(row.noise for row in rows)
    print(f"{len(rows)} words written to {table}; unreadable {seen['unreadable']}, rare glyph {seen['rare']}")
    print(f"cut carefully {sum(' ' in row.careful for row in rows)}, loosely {sum(' ' in row.loose for row in rows)}")
    print(f"cut to the end {sum(' ' in row.pieces_stem for row in rows)} (in two {sum(row.pieces_stem.count(' ') == 1 for row in rows)}, in three {sum(row.pieces_stem.count(' ') == 2 for row in rows)}, in more {sum(row.pieces_stem.count(' ') > 2 for row in rows)}), into words standing {COMMON} times and more ({len(alone_of(rows))} words) {sum(' ' in row.standing_stem for row in rows)}")
    lines_of_text = {(row.page, row.locus): row.broken for row in rows if row.kind == "P"}
    print(f"lines of the text of paragraphs {len(lines_of_text)}, broken by a drawing {sum(lines_of_text.values())}; pieces of writing {len({(row.page, row.locus, row.part) for row in rows if row.kind == 'P'})}")
    text = [row for row in rows if row.kind == "P" and row.noise == "-"]
    check_pieces(pattern_of(rows), alone_of(rows), text)
    told_buckets(rows, glued_pieces)
    check_buckets(text)


def layered(rows: list[Token]) -> frozenset[Word]:
    """Every layer marked on the rows (the rules learned on them); the pieces the layer bucket glues."""
    mark_letters(rows)
    mark_ends(rows)
    cutter = manuscript_cutter()
    for row in rows:
        row.careful, row.loose = cuts(cutter, row.written, row.noise)
        row.careful_stem, row.loose_stem = cuts(cutter, row.stem, row.noise)
        row.careful_restored, row.loose_restored = cuts(cutter, row.restored, row.noise) if decided(row) else (row.careful, row.loose)

    pattern, alone = pattern_of(rows), alone_of(rows)
    for row in rows:
        row.pieces, row.standing = cuts_to_the_end(pattern, alone, row.written, row.noise)
        row.pieces_stem, row.standing_stem = cuts_to_the_end(pattern, alone, row.stem, row.noise)
    return mark_buckets(rows)


def pattern_of(rows: list[Token]) -> PatternCut:
    text = [row for row in rows if row.kind == "P" and row.noise == "-"]
    return PatternCut(Counter(glyphs_of(part, True) for row in text for part in row.loose_stem.split()))


def alone_of(rows: list[Token]) -> frozenset[Word]:
    return standing_alone([glyphs_of(row.stem, True) for row in rows if row.kind == "P" and row.noise == "-"])


def read_source(replaced: dict[str, str] | None = None, source: Path = SOURCE) -> list[Token]:
    """The rows of a transcription (ZL by default); a locus named in `replaced` (f49v.12 -> text in ZL notation) takes that text, its paragraph marks kept."""
    out, page, name = [], {}, ""
    for raw in source.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            name, page = header.group(1), dict(PAGE_VAR.findall(header.group(2)))
            continue

        locus = LOCUS.match(raw)
        if locus:
            key = f"{locus.group(1)}.{locus.group(2)}"
            if replaced and key in replaced:
                text = locus.group(6)
                new = ("<%>" if "<%>" in text else "") + replaced[key] + ("<$>" if "<$>" in text else "")
                locus = LOCUS.match(raw[: locus.start(6)] + new)
            out += locus_tokens(locus, name, page)
    return out


def locus_tokens(locus: re.Match, name: str, page: dict[str, str]) -> list[Token]:
    text = locus.group(6)
    words, spaces = separated(text)
    if words != tokenize(text):
        raise ValueError(f"{name}.{locus.group(2)}: the words do not read as q_marker.tokenize reads them")

    opens, closes = int("<%>" in text), int("<$>" in text)
    broken = int(BREAK in spaces[1:-1])
    parts = [sum(space == BREAK for space in spaces[1 : k + 1]) + 1 for k in range(len(words))]
    sizes = Counter(parts)
    return [
        Token(name, locus.group(2), locus.group(4), locus.group(3), page.get("L", "-"), page.get("H", "-"), page.get("I", "-"), page.get("Q", "-"), k + 1, len(words), opens, closes, spaces[k], spaces[k + 1], word, noise_of(word), broken=broken, part=parts[k], part_place=parts[: k + 1].count(parts[k]), part_length=sizes[parts[k]])
        for k, word in enumerate(words)
    ]


def separated(text: str) -> tuple[list[str], list[str]]:
    """
    The words of a locus as q_marker.tokenize gives them, and the spaces around them: one more than the words,
    with the edge of the line at both ends and a break by a drawing kept apart from a space.
    """
    text = INLINE_COMMENT.sub("", text)
    text = text.replace("<->", BREAK).replace("<~>", BREAK)
    text = INLINE_TAG.sub("", text)
    text = ALTERNATIVE.sub(r"\1", text)
    text = RARE_GLYPH.sub("?", text)
    text = text.replace("{", "").replace("}", "").replace("'", "")
    parts = re.split(rf"([.,{BREAK}])", text)
    words, spaces = [], [EDGE]
    for word, space in zip(parts[0::2], parts[1::2] + [EDGE]):
        if word:
            words.append(word)
            spaces.append(space)
        elif space == BREAK:
            spaces[-1] = BREAK
    spaces[-1] = EDGE
    return words, spaces


def noise_of(word: str) -> str:
    if "?" in word:
        return "unreadable"
    return "rare" if RARE & set(GLYPHS.findall(word)) else "-"


def mark_letters(rows: list[Token]) -> None:
    text = [row for row in rows if row.kind == "P" and row.noise == "-" and row.length > 1]
    inside = Counter(row.written for row in text if row.place > 1)
    firsts = Counter(first_glyph(row.written) for row in text if row.place > 1)
    places = {
        "paragraph": [row for row in text if row.place == 1 and row.opens],
        "line": [row for row in text if row.place == 1 and not row.opens],
        "second word (control)": [row for row in text if row.place == 2],
    }
    print(f"letters: a glyph is taken off when the rest stands inside lines {REST_FLOOR} times and more and {RATIO} times as often as the whole word")
    for label, group in places.items():
        glyphs = enriched([row.written for row in (group if "control" not in label else places["line"])], firsts)
        hits = [(row, taken) for row in group if (taken := letter_of(row.written, glyphs, inside))]
        seen = Counter(taken for _, taken in hits)
        print(f"\n  {label}: {len(group)} words, glyphs " + " ".join(f"{g} x{ratio:.1f}" for g, ratio in sorted(glyphs.items(), key=lambda item: -item[1])))
        print(f"    taken off {len(hits)} ({len(hits) / len(group):.1%}): " + ", ".join(f"{g} {n}" for g, n in seen.most_common()))
        print("    " + ", ".join(f"{row.written} -> {row.written[len(taken):]} ({inside[row.written[len(taken):]]})" for row, taken in hits[:SHOWN]))
        if "control" in label:
            continue

        for row, taken in hits:
            row.letter, row.stem = f"{label[0].upper()}:{taken}", row.written[len(taken) :]


def first_glyph(word: str) -> str:
    return GLYPHS.match(word).group()


def enriched(group: list[str], firsts: Counter) -> dict[str, float]:
    seen = Counter(first_glyph(word) for word in group)
    whole = sum(firsts.values())
    ratios = {g: (n / len(group)) / max(firsts[g] / whole, 1 / whole) for g, n in seen.items() if n >= GLYPH_FLOOR}
    return {g: ratio for g, ratio in ratios.items() if ratio >= ENRICHED}


def letter_of(word: str, glyphs: dict[str, float], inside: Counter) -> str | None:
    glyph = first_glyph(word)
    rest = word[len(glyph) :]
    if glyph in glyphs and inside[rest] >= REST_FLOOR and inside[rest] >= RATIO * inside[word]:
        return glyph
    return None


def mark_ends(rows: list[Token]) -> None:
    text = [row for row in rows if row.kind == "P" and row.noise == "-" and row.length > 1]
    inside = Counter(row.stem for row in text if row.place < row.length - 1)
    places = {
        "last word": [row for row in text if row.place == row.length],
        "word before the last (control)": [row for row in text if row.place == row.length - 1 and row.length > 2],
    }
    print(f"\nends: a last word in {END} is marked when its forms in {' and '.join(STANDS_FOR)} stand before the last two words of lines {REST_FLOOR} times and more and {RATIO} times as often as the word itself")
    print(f"      the glyph is decided when one form is {RATIO} times as common as the other")
    for label, group in places.items():
        hits = [(row, found) for row in group if (found := end_of(row.stem, inside))]
        with_end = sum(row.stem.endswith(END) for row in group)
        sure = [(row, found) for row, found in hits if len(found) == 1]
        seen = Counter(found for _, found in sure)
        print(f"\n  {label}: {len(group)} words, {with_end} end in {END} ({with_end / len(group):.1%})")
        print(f"    marked {len(hits)} ({len(hits) / len(group):.1%} of the words, {len(hits) / max(with_end, 1):.0%} of those in {END}); decided {len(sure)}: " + ", ".join(f"{END}>{g} {n}" for g, n in seen.most_common()))
        print("    " + ", ".join(f"{row.stem} {END}>{found} ({' '.join(str(inside[row.stem[:-1] + g]) for g in found)})" for row, found in hits[:SHOWN]))
        if "control" in label:
            continue

        for row, found in hits:
            row.end = f"{END}>{found}"
            if len(found) == 1:
                row.restored = row.stem[: -len(END)] + found


def end_of(word: str, inside: Counter) -> str | None:
    """
    What the m at the end of a word may stand for: one glyph when the family decides, both (the commoner first)
    when it does not, None when the word is not marked.
    """
    if not word.endswith(END):
        return None

    family = sorted(STANDS_FOR, key=lambda glyph: -inside[word[: -len(END)] + glyph])
    often, seldom = (inside[word[: -len(END)] + glyph] for glyph in family)
    if often + seldom < REST_FLOOR or often + seldom < RATIO * inside[word]:
        return None
    return family[0] if often >= REST_FLOOR and often >= RATIO * seldom else "".join(family)


def decided(token: Token) -> bool:
    return token.restored != token.written


def letters_off(text: list[list[list[Word]]]) -> list[list[list[Word]]]:
    """
    The rule of the letters on a text given as paragraphs of lines of words, learned from the text itself.
    """
    spelled = [[["".join(w) for w in line] for line in paragraph] for paragraph in text]
    long = [(k, line) for paragraph in spelled for k, line in enumerate(paragraph) if len(line) > 1]
    inside = Counter(w for _, line in long for w in line[1:])
    firsts = Counter(first_glyph(w) for _, line in long for w in line[1:])
    glyphs = {True: enriched([line[0] for k, line in long if k == 0], firsts), False: enriched([line[0] for k, line in long if k > 0], firsts)}
    out = []
    for paragraph in spelled:
        out.append([])
        for k, line in enumerate(paragraph):
            taken = letter_of(line[0], glyphs[k == 0], inside) if len(line) > 1 else None
            out[-1].append([tuple(GLYPHS.findall(w[len(taken) :] if taken and at == 0 else w)) for at, w in enumerate(line)])
    return out


def cuts(cutter, word: str, noise: str) -> tuple[str, str]:
    if noise == "unreadable":
        return word, word

    glyphs = tuple(GLYPHS.findall(word))
    return tuple(" ".join("".join(part) for part in cut_by(cutter, form, glyphs)) for form in ("careful", "loose"))


def cuts_to_the_end(pattern: PatternCut, alone: frozenset[Word], word: str, noise: str) -> tuple[str, str]:
    """
    The word cut to the end and cut into standing words, both spelled as written: the cut is found on the word
    with the free variants merged, which has a glyph for every glyph of the written word.
    """
    if noise == "unreadable":
        return word, word

    glyphs, merged = tuple(GLYPHS.findall(word)), glyphs_of(word, True)
    if len(glyphs) != len(merged):
        raise ValueError(f"{word}: merging the free variants changes the number of glyphs")
    return tuple(" ".join(spelled_as(glyphs, parts)) for parts in (pattern.to_the_end(merged), pattern.into_words(merged, alone)))


def spelled_as(glyphs: Word, parts: tuple[Word, ...]) -> list[str]:
    out, at = [], 0
    for part in parts:
        out.append("".join(glyphs[at : at + len(part)]))
        at += len(part)
    return out


def standing_alone(words: list[Word]) -> frozenset[Word]:
    return frozenset(word for word, n in Counter(words).items() if n >= COMMON)


def check_pieces(pattern: PatternCut, alone: frozenset[Word], text: list[Token]) -> None:
    """
    The known answer: written words of the pattern that stand next to each other in a line, glued by two and by
    three and cut again. A cut is right when it gives back the words that were glued.
    """
    lines: dict[tuple[str, str], list[Word]] = {}
    for row in text:
        lines.setdefault((row.page, row.locus), []).append(glyphs_of(row.stem, True))

    print("\npieces, standing: neighbours of the pattern glued and cut again (known answer)")
    print(f"  {'glued':<8}{'chains':>8}{'still one word of the pattern':>32}{'to the end: right':>20}{'other cut':>11}{'standing: right':>18}{'other cut':>11}{'left whole':>12}")
    for size in GLUED:
        chains = [tuple(line[at : at + size]) for line in lines.values() for at in range(0, len(line) - size + 1, size) if all(fits(w) for w in line[at : at + size])]
        glued = [sum(chain, ()) for chain in chains]
        hidden = sum(fits(word) for word in glued)
        ended = [pattern.to_the_end(word) for word in glued]
        stood = [pattern.into_words(word, alone) for word in glued]
        right_end = sum(cut == chain for cut, chain in zip(ended, chains))
        right_stood = sum(cut == chain for cut, chain in zip(stood, chains))
        whole = sum(len(cut) == 1 for cut in stood) - hidden
        n = len(chains)
        print(f"  {size:<8}{n:>8}{hidden / n:>32.1%}{right_end / n:>20.1%}{(n - hidden - right_end) / n:>11.1%}{right_stood / n:>18.1%}{(n - hidden - whole - right_stood) / n:>11.1%}{whole / n:>12.1%}")
    outside = [glyphs_of(row.stem, True) for row in text if not fits(glyphs_of(row.stem, True))]
    print(f"  words outside the pattern in the text of paragraphs: {len(outside)} of {len(text)} ({len(outside) / len(text):.1%}); the layer pieces cuts all of them, the layer standing {sum(len(pattern.into_words(w, alone)) > 1 for w in outside)}")


def mark_buckets(rows: list[Token]) -> frozenset[Word]:
    """
    The columns bucket and bucket_stem: the cut into standing words with every piece glued to its neighbour in
    its piece of writing. Gives the pieces.
    """
    kept = [row for row in rows if row.noise == "-"]
    pieces = pieces_of(glued_ahead(stems_of(writing([row for row in kept if row.kind == "P"]))))
    for row in rows:
        row.bucket, row.bucket_stem = row.standing, row.standing_stem

    for part in writing(kept):
        for column, source in (("bucket", "standing"), ("bucket_stem", "standing_stem")):
            for row, units in zip(part, into_buckets([getattr(row, source).split() for row in part], pieces)):
                setattr(row, column, " ".join(units))
    return pieces


def writing(rows: list[Token]) -> list[list[Token]]:
    """
    The rows by pieces of writing: the line, or the part of a line on one side of a drawing.
    """
    out: dict[tuple[str, str, int], list[Token]] = {}
    for row in rows:
        out.setdefault((row.page, row.locus, row.part), []).append(row)
    return list(out.values())


def stems_of(pieces_of_writing: list[list[Token]]) -> list[list[Word]]:
    return [[glyphs_of(row.stem, True) for row in part] for part in pieces_of_writing]


def glued_ahead(lines: list[list[Word]]) -> dict[Word, tuple[int, int]]:
    """
    For every word of the pattern, how often it is written together with the word behind it and how often
    apart, where the two can be told: together are the written words outside the pattern that begin with it
    and whose rest is a word of the pattern, apart the places where it stands in front of a word of the pattern
    and the two glued would not be a word of the pattern. The measure of scripts/glued_words.py, for every word.
    """
    together, apart = Counter(), Counter()
    for word, n in Counter(word for line in lines for word in line).items():
        if fits(word):
            continue

        for k in range(1, len(word)):
            if fits(word[:k]) and fits(word[k:]):
                together[word[:k]] += n

    for line in lines:
        for first, second in zip(line, line[1:]):
            if fits(first) and fits(second) and not fits(first + second):
                apart[first] += 1
    return {word: (together[word], apart[word]) for word in together.keys() | apart.keys()}


def pieces_of(met: dict[Word, tuple[int, int]], mostly: float = MOSTLY) -> frozenset[Word]:
    return frozenset(word for word in mostly_glued(met, mostly) if without_core(word))


def mostly_glued(met: dict[Word, tuple[int, int]], mostly: float = MOSTLY) -> frozenset[Word]:
    return frozenset(word for word, (together, apart) in met.items() if together + apart >= MET_FLOOR and together > mostly * (together + apart))


def without_core(word: Word) -> bool:
    """
    An ending alone, a beginning alone, or a beginning and an ending. word_parts gives a beginning that stands
    alone to the core, because it takes a beginning only off a longer word.
    """
    return word in word_parts.PREFIXES or not word_parts.split(word)[1]


def buckets_of(written: list[list[str]], pieces: frozenset[Word]) -> list[Bucket]:
    """
    One piece of writing, given as its written words and each of them as its units, made into buckets: a piece
    goes to the next unit that is not a piece, the pieces left at the end to the last bucket; a piece of
    writing of nothing but pieces is one unit that is no bucket.
    """
    out: list[Bucket] = []
    waiting: list[tuple[int, str]] = []
    for at, units in enumerate(written):
        for unit in units:
            if glyphs_of(unit, True) in pieces:
                waiting.append((at, unit))
                continue

            out.append(Bucket("".join(piece for _, piece in waiting) + unit, at, [k for k, _ in waiting] + [at], len(waiting)))
            waiting = []

    if waiting and out:
        out[-1].text += "".join(piece for _, piece in waiting)
        out[-1].rows += [k for k, _ in waiting]
        out[-1].pieces += len(waiting)
        out[-1].back = len(waiting)
    elif waiting:
        out.append(Bucket("".join(piece for _, piece in waiting), waiting[0][0], [k for k, _ in waiting], len(waiting), hosted=False))
    return out


def into_buckets(written: list[list[str]], pieces: frozenset[Word]) -> list[list[str]]:
    """
    The buckets of one piece of writing as the units every written word holds: a bucket stands with the word
    its pieces were glued to, and a word whose units all went to a neighbour holds nothing.
    """
    out: list[list[str]] = [[] for _ in written]
    for bucket in buckets_of(written, pieces):
        out[bucket.row].append(bucket.text)
    return out


def told_buckets(rows: list[Token], pieces: frozenset[Word]) -> None:
    text = [row for row in rows if row.kind == "P" and row.noise == "-"]
    parts = writing(text)
    met = glued_ahead(stems_of(parts))
    print(f"\nbucket: a piece is a word without a core met in front of a word of the pattern {MET_FLOOR} times and more and written together with it in more than {MOSTLY:.0%} of them; learned on the text of paragraphs ({len(text)} words)")
    measured = sorted((word for word in met if sum(met[word]) >= MET_FLOOR and without_core(word)), key=lambda word: -shared(met, word))
    print(f"  the words without a core met {MET_FLOOR} times and more: {len(measured)}, of them pieces {len(pieces)} (together / apart / share together; beginning, core, ending as word_parts reads the word)")
    for word in measured:
        together, apart = met[word]
        print(f"    {''.join(word):<8}{together:>6}{apart:>6}{together / (together + apart):>6.0%}   {' '.join(word_parts.parts(word)):<12}{'piece' if word in pieces else 'stays a word'}")
    second = glued_ahead(stems_of(writing([row for row in text if row.hand in CHECK_HANDS])))
    named = [glyphs_of(name, True) for name in ("l", "r", "ol", "al", "or", "ar", "dy", "daiin")]
    print(f"  the pieces of docs/FACTS.md A17, text of paragraphs / hands {' and '.join(CHECK_HANDS)}: " + ", ".join(f"{''.join(word)} {shared(met, word):.0%} / {shared(second, word):.0%}" for word in named))

    standing = [[row.standing_stem.split() for row in part] for part in parts]
    units = sum(len(word) for part in standing for word in part)
    print(f"\n  what the choices do: pieces, units of the text of paragraphs, units of two pieces and more, the longest unit in glyphs (cut into standing words: {units} units, as written {len(text)})")
    variants = {f"more than {mostly:.0%}": pieces_of(met, mostly) for mostly in MOSTLY_SWEEP}
    variants[f"learned on hands {' and '.join(CHECK_HANDS)} only"] = pieces_of(second)
    variants["without the condition of no core (every word of the pattern)"] = mostly_glued(met)
    for label, other in variants.items():
        found = [bucket for part in standing for bucket in buckets_of(part, other)]
        print(f"    {label:<62}{len(other):>3} pieces{len(found):>7} units{sum(bucket.pieces > 1 for bucket in found):>6}{max(len(glyphs_of(bucket.text, True)) for bucket in found):>4}   {' '.join(sorted(''.join(piece) for piece in other)) if len(other) < 20 else ''}")

    made = [bucket for part in standing for bucket in buckets_of(part, pieces)]
    glued = [bucket for bucket in made if bucket.pieces]
    across = [bucket for bucket in glued if len(set(bucket.rows)) > 1]
    print(f"\n  what the layer does to the text of paragraphs: {len(made)} units; {sum(bucket.pieces for bucket in made)} pieces glued into {len(glued)} units")
    print(f"    units glued inside one written word (the cut into standing words taken back): {len(glued) - len(across)}")
    print(f"    units glued across a space: {len(across)}; pieces glued to the unit before them (end of the line, a drawing): {sum(bucket.back for bucket in made)}")
    print(f"    pieces of writing of nothing but pieces, left as one unit that is no bucket: {sum(not bucket.hosted for bucket in made)}")
    outside = sum(not fits(glyphs_of(bucket.text, True)) for bucket in made)
    print(f"    units outside the pattern: {outside} ({outside / len(made):.1%}); cut into standing words {sum(not fits(glyphs_of(unit, True)) for part in standing for word in part for unit in word) / units:.1%}, as written {sum(not fits(glyphs_of(row.stem, True)) for row in text) / len(text):.1%}")

    written = Counter(glyphs_of(row.stem, True) for row in text)
    print("\n  empty hits: a word in front of the next written word, the two glued; how often the manuscript writes the same two as one word, and how often the space between them is uncertain in the transliteration")
    often = frozenset(word for word in met if sum(met[word]) >= MET_FLOOR)
    groups = {
        "pieces": pieces,
        "words without a core that stay (control)": frozenset(measured) - pieces,
        "words with a core, mostly together (not taken)": mostly_glued(met) - pieces,
        "the other words (control)": often - mostly_glued(met) - frozenset(measured),
    }
    for label, kinds in groups.items():
        seen = pairs_ahead(parts, kinds, written)
        print(f"    {label:<48} {len(kinds):>4} types, in front of a word {seen['met']:>5}; written as one word somewhere {seen['as one'] / max(seen['met'], 1):>5.1%}, never {seen['met'] - seen['as one']:>5}; never and the word behind stands {COMMON} times and more {seen['never, common']:>5}; uncertain space {seen['uncertain'] / max(seen['met'], 1):>5.1%}")
    for piece in sorted(pieces, key=lambda piece: -sum(met[piece])):
        seen = pairs_ahead(parts, frozenset([piece]), written)
        print(f"      {''.join(piece):<6} in front of a word {seen['met']:>5}; written as one word somewhere {seen['as one'] / max(seen['met'], 1):>5.1%}, never {seen['met'] - seen['as one']:>5}; uncertain space {seen['uncertain'] / max(seen['met'], 1):>5.1%}")
    spaces = Counter(row.after for part in parts for row in part[:-1])
    print(f"    all spaces inside pieces of writing: uncertain {spaces[','] / sum(spaces.values()):.1%}")


def shared(met: dict[Word, tuple[int, int]], word: Word) -> float:
    together, apart = met.get(word, (0, 0))
    return together / max(together + apart, 1)


def pairs_ahead(parts: list[list[Token]], kinds: frozenset[Word], written: Counter) -> Counter:
    """
    The written words of the given kinds that have a word behind them in their piece of writing: how many of
    the pairs the text also writes as one word, and the kind of the space between the two.
    """
    seen = Counter()
    for part in parts:
        for row, after in zip(part, part[1:]):
            first, second = glyphs_of(row.stem, True), glyphs_of(after.stem, True)
            if first not in kinds:
                continue

            seen["met"] += 1
            seen["as one"] += written[first + second] > 0
            seen["never, common"] += written[first + second] == 0 and written[second] >= COMMON
            seen["uncertain"] += row.after == ","
    return seen


def check_buckets(text: list[Token]) -> None:
    """
    The known answer of the layer bucket, made as scripts/unglued.py check makes its first truth: the words of
    the pattern of hands CHECK_HANDS, glued to their neighbours with the shares the manuscript has for every
    word (unglued.glue_rates over the loose cut). The true pieces are the words glued to the next word with a
    share over MOSTLY that have no core, a true unit is a word with the pieces in front of it (the pieces at
    the end of a line with the word before them). The layer is learned on the glued text alone: the words
    standing alone, the pieces, the cut. The shares that glue the text are counted over every place a word
    stands in, the shares the layer learns only over the places where the two words can be told apart, so
    the two lists of pieces need not agree.
    """
    lines: dict[tuple[str, str], list[Word]] = {}
    for row in text:
        if row.hand in CHECK_HANDS:
            lines.setdefault((row.page, row.locus), []).append(glyphs_of(row.stem, True))

    loose = manuscript_cutter().loose
    rates = glue_rates(list(lines.values()), loose)
    glued, truth = glue([[word for word in line if fits(word)] for line in lines.values()], rates, random.Random(1))
    true_pieces = frozenset(piece for (side, piece), rate in rates.items() if side == "front" and rate > MOSTLY and without_core(piece))
    words = [word for line in glued for word in line]
    pattern = PatternCut(Counter(part for word in words for part in loose(word)))
    alone = standing_alone(words)
    pieces = pieces_of(glued_ahead(glued))

    seen = Counter()
    for line, parts_of in zip(glued, truth):
        true_words = ["".join(word) for parts in parts_of for word in parts]
        true_units = [unit for units in into_buckets([[word] for word in true_words], true_pieces) for unit in units]
        found_units = [unit for units in into_buckets([cuts_to_the_end(pattern, alone, "".join(word), "-")[1].split() for word in line], pieces) for unit in units]
        joints, spaces = ends_of(true_words), set(ends_of(["".join(word) for word in line]))
        true, found = spans_of(true_units), spans_of(found_units)
        true_ends, found_ends = {end for _, end in true[:-1]}, {end for _, end in found[:-1]}
        for joint in joints:
            kind = ("boundary" if joint in true_ends else "piece") + (", apart" if joint in spaces else ", together")
            seen[kind] += 1
            seen[kind, joint in found_ends] += 1
        seen["cut inside a word"] += len(found_ends - set(joints))
        seen["true units"] += len(true)
        seen["found units"] += len(found)
        seen["units right"] += len(set(true) & set(found))
        for word, start, end in zip(true_words, [0, *joints], [*joints, len("".join(true_words))]):
            if glyphs_of(word, True) not in true_pieces:
                continue

            seen["pieces"] += 1
            unit = next(span for span in true if span[0] <= start and end <= span[1])
            if unit in found:
                seen["piece, right"] += 1
            elif (start in found_ends or start == 0) and (end in found_ends or end == true[-1][1]):
                seen["piece, alone"] += 1
            else:
                seen["piece, elsewhere"] += 1

    kinds = Counter(word for parts_of in truth for parts in parts_of for word in parts)
    print(f"\nbucket: a text with known boundaries (hands {' and '.join(CHECK_HANDS)}, the words of the pattern glued with the shares of the manuscript; the layer learned on the glued text)")
    print(f"  true words {sum(kinds.values())}, written words {len(words)}, true units {seen['true units']}, units of the layer {seen['found units']}; true units given back whole {seen['units right'] / seen['true units']:.1%}, units of the layer that are true units {seen['units right'] / seen['found units']:.1%}")
    print(f"  pieces: true {len(true_pieces)} types ({sum(kinds[piece] for piece in true_pieces)} words), learned {len(pieces)} types; true and learned {len(true_pieces & pieces)} ({sum(kinds[piece] for piece in true_pieces & pieces)} words); learned and not true {len(pieces - true_pieces)} ({sum(kinds[piece] for piece in pieces - true_pieces)} words): {' '.join(sorted(''.join(piece) for piece in pieces - true_pieces))}")
    print(f"    true and not learned: {' '.join(sorted(''.join(piece) for piece in true_pieces - pieces if kinds[piece]))}")
    for kind, right, label in (
        ("boundary, together", True, "boundaries of units written together (the cut must find them): found"),
        ("boundary, apart", True, "boundaries of units written with a space (must stay): kept"),
        ("piece, apart", False, "pieces written apart from their word (must be glued): glued"),
        ("piece, together", False, "pieces written together with their word (must stay): kept"),
    ):
        print(f"  {label} {seen[kind, right]} of {seen[kind]} ({seen[kind, right] / max(seen[kind], 1):.1%})")
    print(f"  cuts inside a true word: {seen['cut inside a word']} ({seen['cut inside a word'] / sum(kinds.values()):.2%} of the true words)")
    print(f"  true pieces: {seen['pieces']}; in the right unit {seen['piece, right'] / seen['pieces']:.1%}, left standing alone {seen['piece, alone'] / seen['pieces']:.1%}, in another unit {seen['piece, elsewhere'] / seen['pieces']:.1%}")


def ends_of(words: list[str]) -> list[int]:
    """
    The places in a line, counted in characters of the transliteration, where a word ends and another begins.
    """
    out, at = [], 0
    for word in words[:-1]:
        at += len(word)
        out.append(at)
    return out


def spans_of(units: list[str]) -> list[tuple[int, int]]:
    out, at = [], 0
    for unit in units:
        out.append((at, at + len(unit)))
        at += len(unit)
    return out


def table() -> None:
    rows = tokens()
    samples = {
        "the whole manuscript": rows,
        "text of paragraphs": [row for row in rows if row.kind == "P"],
        f"language B, first {SIZE} paragraph words": [row for row in rows if row.kind == "P" and row.language == "B"],
    }
    for label, sample in samples.items():
        print(f"\n{label}")
        print(f"  {'':<26} {'as transcribed':^40}   {'free variants merged':^31}")
        print(f"  {'':<26} {'words':>7} {'different':>9} {'once':>5} {'of words':>8} {'outside':>8}   {'different':>9} {'once':>5} {'of words':>8}")
        for name, layers in STACKS:
            limit = SIZE if "first" in label else None
            plain = [w for row in sample for w in words_of(row, layers)][:limit]
            merged = [w for row in sample for w in words_of(row, layers + ("merged",))][:limit]
            outside = sum(1 for w in plain if not cut(w)) / len(plain)
            print(f"  {name:<26} {len(plain):>7} {vocabulary(plain)} {outside:>8.1%}   {vocabulary(merged)}")


def vocabulary(words: list[Word]) -> str:
    seen = Counter(words)
    once = sum(1 for n in seen.values() if n == 1)
    return f"{len(seen):>9} {once / len(seen):>5.0%} {once / len(words):>8.1%}"


def use_reading(name: str) -> None:
    """The source of the text for tokens() and everything built on it (see the module): "zl", "remotefox" or "it"."""
    global READING
    if name not in READINGS:
        raise ValueError(f"unknown reading {name!r}: one of {', '.join(READINGS)}")
    READING = name
    tokens.cache_clear()


def reading_from_argv(argv: list[str] | None = None) -> str:
    """Take --reading NAME (or --reading=NAME) out of the command line (sys.argv by default), switch to it, return the reading in force (and say it on stdout when it is not ZL)."""
    argv = sys.argv if argv is None else argv
    for k, arg in enumerate(argv):
        if arg == "--reading" or arg.startswith("--reading="):
            name = arg.partition("=")[2] if "=" in arg else argv[k + 1] if k + 1 < len(argv) else ""
            del argv[k : k + (1 if "=" in arg else 2)]
            use_reading(name)
            break
    if READING == "it":
        print("reading: it (Takahashi's transcription, corpus/tokens_it.tsv; corpus.use_reading)", flush=True)
    elif READING != "zl":
        import page_readings

        print(f"reading: {READING} (pages read by RemoteFox from the scan replace ZL: {', '.join(page_readings.READ_BY_REMOTEFOX)}; corpus.use_reading)", flush=True)
    return READING


@functools.lru_cache
def tokens() -> tuple[Token, ...]:
    lines = TRANSCRIPTIONS["it" if READING == "it" else "zl"][1].read_text().splitlines()
    kinds = [f.type for f in fields(Token)]
    table = tuple(Token(*(int(value) if kind == "int" else sys.intern(value) for kind, value in zip(kinds, line.split("\t")))) for line in lines[1:])
    if READING != "remotefox":
        return table
    return with_readings(table)


def with_readings(table: tuple[Token, ...]) -> tuple[Token, ...]:
    """The table with the rows of the pages RemoteFox has read replaced by rows learned on the text with his readings."""
    import page_readings

    pages = set(page_readings.READ_BY_REMOTEFOX)
    replaced = {line.locus: line.zl_text() for page in pages for line in page_readings.load(page, "remotefox")}
    rows = read_source(replaced)
    with contextlib.redirect_stdout(io.StringIO()):
        layered(rows)
    fresh = [row for row in rows if row.page in pages]
    out: list[Token] = []
    for row in table:
        if row.page in pages:
            if fresh and fresh[0].page == row.page:
                page = row.page
                while fresh and fresh[0].page == page:
                    out.append(fresh.pop(0))
        else:
            out.append(row)
    return tuple(out)


def words_of(token: Token, layers: tuple[str, ...]) -> list[Word]:
    """
    The words one row gives under the layers: none when the noise layer drops it, several when it is cut. Under
    the layer bucket a row gives the units glued to its word and none when its word was glued to a neighbour.
    """
    form = [layer for layer in CUTS if layer in layers]
    if len(form) > 1 or (form and form[0] in WHOLE_LINE and "ends" in layers) or ("bucket" in form and "noise" not in layers):
        raise ValueError(f"layers {layers} do not go together")

    if "noise" in layers and token.noise != "-":
        return []

    if "unreadable" in layers and token.noise == "unreadable":
        return []

    kept = "restored" if "ends" in layers and decided(token) else "stem" if "letters" in layers else ""

    text = getattr(token, f"{form[0]}_{kept}" if kept else form[0]) if form else getattr(token, kept or "written")
    return [glyphs_of(part, "merged" in layers) for part in text.split()]


@functools.lru_cache(maxsize=None)
def glyphs_of(word: str, merged: bool) -> Word:
    return tuple(GLYPHS.findall(merge(word, VARIANTS) if merged else word))


def lines(layers: tuple[str, ...] = (), kind: str = "P", hands: str | None = None, language: str | None = None) -> list[list[Word]]:
    """
    The text as lines of words under the layers; kind is the kind of locus (P text, L labels, C R circles).
    """
    out: dict[tuple[str, str], list[Word]] = {}
    for token in tokens():
        if token.kind not in kind or (hands and token.hand not in hands) or (language and token.language != language):
            continue
        out.setdefault((token.page, token.locus), []).extend(words_of(token, layers))
    return [line for line in out.values() if line]


def paragraphs(layers: tuple[str, ...] = (), language: str | None = None, hands: str | None = None, pages: frozenset[str] | None = None, broken: bool | None = None, pictures: str | None = None) -> list[list[list[Word]]]:
    """
    The text of paragraphs as paragraphs of lines of words, cut the way lines.voynich_paragraphs cuts it.
    broken keeps only the lines broken by a drawing (True) or only the others (False), pictures only the pages
    of the given kinds ($I of the page); a paragraph keeps the lines that are left.
    """
    found = paragraph_tokens(language, hands, pages, broken, pictures)
    return in_layers(found, layers)


def in_layers(found: list[list[list[Token]]], layers: tuple[str, ...]) -> list[list[list[Word]]]:
    out = [[[word for token in line for word in words_of(token, layers)] for line in paragraph] for paragraph in found]
    return [kept for kept in ([line for line in paragraph if line] for paragraph in out) if kept]


def paragraph_tokens(language: str | None = None, hands: str | None = None, pages: frozenset[str] | None = None, broken: bool | None = None, pictures: str | None = None) -> list[list[list[Token]]]:
    """
    The rows of the text of paragraphs as paragraphs of lines, before any layer.
    """
    out: list[list[list[Token]]] = []
    here, open_paragraph, closing = None, False, False
    for token in tokens():
        if token.kind != "P" or (language and token.language != language) or (hands and token.hand not in hands) or (pages is not None and token.page not in pages):
            continue

        if (broken is not None and bool(token.broken) != broken) or (pictures and token.picture not in pictures):
            continue

        if (token.page, token.locus) != here:
            if here is None or token.page != here[0] or closing:
                open_paragraph = False
            if token.opens or token.mark in "@*" or not open_paragraph:
                out.append([])
                open_paragraph = True
            out[-1].append([])
            here, closing = (token.page, token.locus), bool(token.closes)
        out[-1][-1].append(token)
    return out


@dataclass(slots=True)
class Token:
    page: str
    locus: str
    kind: str
    mark: str
    language: str
    hand: str
    picture: str
    quire: str
    place: int
    length: int
    opens: int
    closes: int
    before: str
    after: str
    written: str
    noise: str
    letter: str = "-"
    stem: str = ""
    careful: str = ""
    loose: str = ""
    careful_stem: str = ""
    loose_stem: str = ""
    end: str = "-"
    restored: str = ""
    careful_restored: str = ""
    loose_restored: str = ""
    broken: int = 0
    part: int = 1
    part_place: int = 0
    part_length: int = 0
    pieces: str = ""
    standing: str = ""
    pieces_stem: str = ""
    standing_stem: str = ""
    bucket: str = ""
    bucket_stem: str = ""

    def __post_init__(self) -> None:
        self.stem = self.stem or self.written
        self.restored = self.restored or self.written


@dataclass
class Bucket:
    """
    One unit of the layer bucket in a piece of writing: its text, the written word it stands with, the written
    words its units came from, how many of its units are pieces and how many of those were glued to it from
    behind. A unit made of pieces alone is not hosted.
    """

    text: str
    row: int
    rows: list[int]
    pieces: int = 0
    back: int = 0
    hosted: bool = True


class PatternCut:
    """
    The cut of a word into words of the pattern to the end, and into words of a given set; the rule of
    scripts/words_once.py (tests/test_corpus.py holds the two together). Another test of what one word is
    (belongs) makes the same cut for another script.
    """

    def __init__(self, counts: Counter, belongs=fits) -> None:
        self.counts = counts
        self.fits = belongs
        self.cache: dict[Word, tuple[Word, ...]] = {}

    def to_the_end(self, word: Word) -> tuple[Word, ...]:
        """
        A glyph that the pattern does not know (the rare glyphs of the corpus as written) stays a piece of its own.
        """
        if word in self.cache:
            return self.cache[word]

        if self.fits(word) or len(word) == 1:
            self.cache[word] = (word,)
        else:
            places = [k for k in range(1, len(word)) if self.fits(word[:k])] or [1]
            self.cache[word] = min((self.to_the_end(word[:k]) + self.to_the_end(word[k:]) for k in places), key=self.cost)
        return self.cache[word]

    def into_words(self, word: Word, alone: frozenset[Word]) -> tuple[Word, ...]:
        """
        The fewest words of the set that the word is a chain of; a word of the pattern, and a word that is no
        such chain, stays whole.
        """
        if self.fits(word):
            return (word,)

        best: dict[int, tuple[Word, ...]] = {0: ()}
        for end in range(1, len(word) + 1):
            found = [best[start] + (word[start:end],) for start in best if start < end and word[start:end] in alone]
            if found:
                best[end] = min(found, key=self.cost)
        return best.get(len(word)) or (word,)

    def cost(self, parts: tuple[Word, ...]) -> tuple[int, float]:
        return len(parts), -sum(math.log(self.counts[p] + 0.5) for p in parts)


VARIANTS = dict(FREE_VARIANTS, sh="ch")


if __name__ == "__main__":
    main()
