"""
The manuscript by pages, hands and lines, every word in the alphabet of the wheel with its alternatives per
occurrence (canon point 2) and with its source.

Reading   "remotefox" (the default): the pages RemoteFox has read himself from the scan (remotefox/cteni/*.txt,
          page_readings.READ_BY_REMOTEFOX, today f49v and f66r) as he reads them, with every alternative {a|b} he
          wrote, not only the first; every other page as ZL. "zl": ZL everywhere (data/corpus/tokens.tsv, the
          table corpus.py builds from data/ZL3b-n.txt). "it": Takahashi's transcription everywhere
          (data/corpus/tokens_it.tsv from data/IT2a-n.txt, corpus.py build it), a second witness to check a result
          against the transcription. A ZL alternative [a:b] enters as its first, as in corpus.
Layers    The layers of corpus.py (noise, letters, careful ... merged) apply to ZL words exactly as corpus.words_of
          gives them. On his pages only the layers that leave a word out (unreadable, noise) apply for now: the
          others are learned on the whole text, and corpus learns them on the first variant of his words, which
          drops his alternatives. Asking for them on a page he has read is an error until box.sources learns
          them itself (step 4 of the design).
Shape     A Text is pages, a page paragraphs (the text of paragraphs as corpus.paragraph_tokens cuts it; with any
          other kind every locus is a paragraph of its own), a paragraph lines, a line Words. The paragraphs and
          the hand, language and kind of a locus come from ZL for his pages too: his loci are the loci of ZL
          (page_readings checks it).
Placement Every word knows where it stands (30 Oct 2026, data, not a reading): part is the piece of writing of
          its line it stands in (the line, or the part of a line on one side of a drawing: ZL's <-> and his /;
          corpus part, FAKTA A35); sign and sign_kind are the extra glyph in front of the line that corpus's layer
          letters takes off the first word ("L" in a line, "P" on the first line of a paragraph; FAKTA A23), on
          the first word the first token of the line gives, "" elsewhere; on his pages the sign ZL's layer gives
          that locus (his first word may not begin with it). locus_type is the type of the locus in ZL (P0, Pb,
          Lz, Lf, Cc, R1 ...: the kind and the letter after it; the labels' subtypes Lz Ln figure, Lt water, Ls
          star, Lf Lp plant, Lc vessel, L0 La Lx other). A Page carries its picture ($I of the page: H, A, Z, B ...).
Separators Every word carries the separator in front of it (8 Nov 2026, SEPARATORS): the edge of the line "|", a
          space " ", an uncertain space "," (his , and ZL's ,), a break by a drawing "/" (his / and ZL's <->, <~>).
          Where the source gives none it says so: "+" when a layer of corpus.py cut the word out of a written word
          or left out or moved a word before it, "?" on a Word built without one. divisions() gives a line in
          every division at its uncertain spaces (RemoteFox 8 Nov 2026: "ty mezery jsou ve voynichu dost ..
          ambigious"); cutting a word where nothing is written is an analysis, not a source.
Wraps     corpus (the table, the paragraphs, the layers), page_readings (his readings; on the pool the bundle
          scripts/page_readings.json), canon_alphabet (through box.sources.alphabet). Nothing in them changes.
"""

from __future__ import annotations

import re
import csv
import corpus
import functools
import itertools
import contextlib
import page_readings
from typing import Literal
from q_marker import LOCUS
from dataclasses import field
from dataclasses import replace
from dataclasses import dataclass
from collections.abc import Iterator
from collections.abc import Sequence

from box.sources import paths
from box.sources.alphabet import CANON
from box.sources.alphabet import Units
from box.sources.alphabet import Alphabet
from box.sources.provenance import Source
from box.sources.provenance import file_source
from box.sources.provenance import text_source

Reading = Literal["remotefox", "zl", "it"]
READINGS = ("remotefox", "zl", "it")
DROPPING = frozenset({"unreadable", "noise"})
ZL_NOTE = "built from data/ZL3b-n.txt by corpus.py"
IT_NOTE = "built from data/IT2a-n.txt (Takahashi) by corpus.py build it"
EDGE = "|"
SPACE = " "
UNSURE_SPACE = ","
DRAWING = "/"
BY_LAYER = "+"
NOT_GIVEN = "?"
SEPARATORS = {
    EDGE: "the edge of the line",
    SPACE: "a space",
    UNSURE_SPACE: "an uncertain space",
    DRAWING: "a break by a drawing",
    BY_LAYER: "none in the source: a layer cut the word out of a written word, or left out or moved a word before it",
    NOT_GIVEN: "not given by whoever built the Word",
}
ZL_SEPARATORS = {"|": EDGE, ".": SPACE, ",": UNSURE_SPACE, "/": DRAWING}


def pages(reading: Reading = "remotefox", *, hands: str | None = None, language: str | None = None, kind: str = "P", alphabet: Alphabet = CANON, layers: tuple[str, ...] = (), only: frozenset[str] | None = None, broken: bool | None = None, pictures: str | None = None, unsure: str = "defined") -> Text:
    """
    The manuscript as pages of paragraphs of lines of words.

    Args:
        reading: "remotefox" (his reading where he has read the page, ZL elsewhere), "zl" (ZL everywhere) or "it"
            (Takahashi's transcription everywhere, a second witness of the text).
        hands: the hands to keep ("23" keeps hands 2 and 3), as corpus filters them.
        language: "A" or "B".
        kind: the kind of locus, "P" the text of paragraphs, "L" labels, "C" "R" circles and radii.
        alphabet: the alphabet the words are read in.
        layers: the layers of corpus.py (see the module).
        only: the pages to keep.
        broken: only the lines broken by a drawing (True) or only the others (False); text of paragraphs only.
        pictures: only the pages of these kinds of picture ($I of the page, "STB"); text of paragraphs only.
        unsure: his `_` in braces (page_readings.UNSURE): "defined" drops those alternatives where there is another,
            "wildcard" reads every such `_` as one unknown unit `?` or nothing.

    Raises:
        ValueError: An unknown reading, or a layer that is learned on the text asked for on a page he has read.
    """
    if reading not in READINGS:
        raise ValueError(f"unknown reading {reading!r}: one of {', '.join(READINGS)}")

    out: dict[str, Page] = {}
    with paths.in_data(), transcription_corpus("it" if reading == "it" else "zl"):
        found = token_paragraphs(kind, hands, language, only, broken, pictures)
        present = {paragraph[0][0].page for paragraph in found}
        his = {page: {line.locus: line for line in page_readings.load(page, "remotefox", unsure)} for page in read_pages() if reading == "remotefox" and page in present}
        learned = set(layers) - DROPPING
        if his and learned:
            raise ValueError(f"layers {sorted(learned)} are learned on the text and would drop his alternatives on {', '.join(sorted(his))}: take reading='zl' or only {sorted(DROPPING)}")

        sources = {page: page_source(page, page in his, reading, unsure) for page in present}
        single = word_readings() if reading == "remotefox" else {}
        for page in {locus.split(".")[0] for locus, _ in single} & present - set(his):
            sources[page] = replace(sources[page], note="; ".join(x for x in (sources[page].note, f"single words read by RemoteFox from {paths.relative(paths.WORD_READINGS)} (sha256 {file_source(paths.WORD_READINGS, 'remotefox').sha256[:12]})") if x))
        for paragraph in found:
            lines = []
            for tokens in paragraph:
                first = tokens[0]
                if first.page in his:
                    words = his_words(his[first.page][f"{first.page}.{first.locus}"], first, sources[first.page], alphabet, layers)
                else:
                    words = zl_words(tokens, sources[first.page], alphabet, layers, single)
                if words:
                    lines.append(words)
            if not lines:
                continue

            first = paragraph[0][0]
            if first.page not in out:
                out[first.page] = Page(first.page, first.hand, first.language, sources[first.page], [], first.picture)
            out[first.page].paragraphs.append(lines)
    return Text(out.values(), reading, alphabet, tuple(layers))


def page(name: str, reading: Reading = "remotefox", *, kind: str = "P", alphabet: Alphabet = CANON, layers: tuple[str, ...] = (), unsure: str = "defined") -> Text:
    """
    One page (see pages).

    Raises:
        ValueError: When the page has no locus of the kind.
    """
    text = pages(reading, kind=kind, alphabet=alphabet, layers=layers, only=frozenset({name}), unsure=unsure)
    if not text:
        raise ValueError(f"page {name} has no locus of kind {kind}")
    return text


def lines(reading: Reading = "remotefox", **filters) -> list[list[Word]]:
    """The lines of pages(reading, **filters), page after page."""
    return pages(reading, **filters).lines()


def words(reading: Reading = "remotefox", *, page: str | None = None, hand: str | None = None, **filters) -> list[Word]:
    """The words of pages(reading, ...) in order; page and hand narrow it to one page or to hands."""
    only = frozenset({page}) if page else filters.pop("only", None)
    return pages(reading, hands=hand or filters.pop("hands", None), only=only, **filters).words()


def divisions(line: Sequence[Word]) -> Iterator[list[Word]]:
    """
    Every division of a line at its uncertain spaces: each "," read as a space or as no space, the words on both
    sides of it then one word (joined). 2**n divisions for n uncertain spaces, the written one first (every ","
    a space), the one with every "," closed last; no other separator is ever closed.
    """
    places = [k for k, word in enumerate(line) if word.before == UNSURE_SPACE]
    for closed in itertools.product((False, True), repeat=len(places)):
        glued = {k for k, close in zip(places, closed) if close}
        groups: list[list[Word]] = []
        for k, word in enumerate(line):
            if k in glued:
                groups[-1].append(word)
            else:
                groups.append([word])
        yield [joined(group) if len(group) > 1 else group[0] for group in groups]


def joined(words: Sequence[Word]) -> Word:
    """
    Neighbouring words of a line split by uncertain spaces read as the one word written without them: every
    spelling is the spellings of the words joined in turn (the main ones first), the units are the alphabet's units
    of that EVA, as a word written so would be read. Place, separator in front, source and the marks of the line
    are the first word's; uncertain when any word is.

    Raises:
        ValueError: When the words are not neighbours of one locus with an uncertain space between each two.
    """
    first = words[0]
    for k, word in enumerate(words[1:], 1):
        if word.locus != first.locus or word.source != first.source or word.index != first.index + k or word.before != UNSURE_SPACE:
            raise ValueError(f"{word.written!r} ({word.locus}, {word.index}, before {word.before!r}) is not joined to {first.written!r} by an uncertain space")

    variants = tuple(dict.fromkeys("".join(spelling) for spelling in itertools.product(*(word.variants for word in words))))
    uncertain = any(word.uncertain for word in words)
    return Word(variants[0], variants, first.page, first.locus, first.kind, first.hand, first.language, first.index, uncertain, first.source, first.alphabet, first.part, first.sign, first.sign_kind, first.locus_type, first.before)


def locus_notes(page: str) -> dict[str, str]:
    """
    ZL's own note on a locus (the <!...> after the locus tag that is not a $-variable header), keyed by locus
    (fRos.14): on the rosettes map the group and position of a label (<!2:11>), elsewhere a placement word.
    """
    out: dict[str, str] = {}
    tag = re.compile(r"<(" + re.escape(page) + r"\.\d+),[^>]*>\s*(?:<!\$[^>]*>\s*)*<!([^$>][^>]*)>")
    for line in paths.ZL.read_text(encoding="utf-8").splitlines():
        found = tag.match(line)
        if found:
            out[found.group(1)] = found.group(2)
    return out


@functools.cache
def locus_types(it: bool = False) -> dict[str, str]:
    """The type of every locus of ZL (or IT) (f66r.12 -> P0, f67r1.3 -> Lz): the kind and the letter after it in the locus tag."""
    out: dict[str, str] = {}
    for line in (paths.IT if it else paths.ZL).read_text(encoding="latin-1").splitlines():
        found = LOCUS.match(line)
        if found:
            out[f"{found.group(1)}.{found.group(2)}"] = found.group(4) + found.group(5)
    return out


@functools.cache
def word_readings() -> dict[tuple[str, str], str]:
    """
    RemoteFox's readings of single words of the paragraph text from the scan (paths.WORD_READINGS), by locus and ZL
    word: where REVA reads his word instead of ZL's on a page he has not read whole (f6r.11 `olchaj` is `olcham`).
    """
    lines = (line for line in paths.WORD_READINGS.read_text(encoding="utf-8").splitlines() if not line.startswith("#"))
    return {(row["locus"], row["zl"]): row["remotefox"] for row in csv.DictReader(lines, delimiter="\t")}


def read_pages() -> tuple[str, ...]:
    """The pages RemoteFox has read himself (page_readings.READ_BY_REMOTEFOX)."""
    return tuple(page_readings.READ_BY_REMOTEFOX)


def diff(page: str) -> list[Change]:
    """His reading of a page against ZL, line by line of the text of paragraphs (page_readings.line_changes)."""
    with paths.in_data():
        zl, his = page_readings.load(page, "zl"), page_readings.load(page, "remotefox")
        return [Change(a.locus, *change) for a, b in zip(zl, his) if a.kind == "P" for change in page_readings.line_changes(a, b)]


@contextlib.contextmanager
def transcription_corpus(name: str) -> Iterator[None]:
    """
    corpus.tokens() as the table of the transcription `name` ("zl" or "it") whatever reading a script switched
    corpus to (corpus.use_reading); the switch is put back after.
    """
    before = corpus.READING
    if before != name:
        corpus.use_reading(name)
    try:
        yield
    finally:
        if before != name:
            corpus.use_reading(before)


def token_paragraphs(kind: str, hands: str | None, language: str | None, only: frozenset[str] | None, broken: bool | None, pictures: str | None) -> list[list[list[corpus.Token]]]:
    if kind == "P":
        return corpus.paragraph_tokens(language, hands, only, broken, pictures)

    if broken is not None or pictures:
        raise ValueError("broken and pictures cut the text of paragraphs only (kind P)")

    out: dict[tuple[str, str], list[corpus.Token]] = {}
    for token in corpus.tokens():
        if token.kind not in kind or (hands and token.hand not in hands) or (language and token.language != language) or (only is not None and token.page not in only):
            continue
        out.setdefault((token.page, token.locus), []).append(token)
    return [[tokens] for tokens in out.values()]


def page_source(page: str, by_him: bool, reading: str, unsure: str = "defined") -> Source:
    if by_him:
        local = paths.READINGS / f"{page}.txt"
        note = "" if local.exists() else f"from the bundle {paths.relative(paths.READINGS_BUNDLE)}"
        if unsure != "defined":
            note = "; ".join(x for x in (note, f"his _ in braces read as {unsure}") if x)
        return text_source(paths.relative(local), page_readings.read_text(page), "remotefox", note)

    if reading == "it":
        return file_source(paths.TOKENS_IT, "it", IT_NOTE)
    if reading == "remotefox" and page in page_readings.TEMPLATE_PAGES:
        return file_source(paths.TOKENS, "zl", f"{ZL_NOTE}; remotefox/cteni/{page}.txt not filled yet (= ZL)")
    return file_source(paths.TOKENS, "zl", ZL_NOTE)


def zl_words(tokens: list[corpus.Token], source: Source, alphabet: Alphabet, layers: tuple[str, ...], single: dict[tuple[str, str], str] | None = None) -> list[Word]:
    """The words of one ZL line; a word RemoteFox read himself from the scan (`single`, by locus and ZL word) is his."""
    single = single or {}
    out: list[Word] = []
    locus = f"{tokens[0].page}.{tokens[0].locus}"
    locus_type = locus_types(source.reading == "it").get(locus, "")
    gave = True
    for token in tokens:
        sign, kind = line_sign(token)
        pieces = corpus.words_of(token, layers)
        for k, glyphs in enumerate(pieces):
            his = single.get((locus, "".join(glyphs)))
            variants = page_readings.parse_word(his).variants if his else ("".join(glyphs),)
            written = variants[0]
            marked = k == 0 and sign
            before = ZL_SEPARATORS[token.before] if k == 0 and gave else BY_LAYER
            out.append(Word(written, variants, token.page, locus, token.kind, token.hand, token.language, len(out), False, source, alphabet, token.part, sign if marked else "", kind if marked else "", locus_type, before))
        gave = bool(pieces)
    return out


def his_words(line: page_readings.ReadLine, first: corpus.Token, source: Source, alphabet: Alphabet, layers: tuple[str, ...]) -> list[Word]:
    out: list[Word] = []
    locus_type = locus_types().get(line.locus, "")
    sign, kind = line_sign(first)
    part = 1
    gave = True
    for k, word in enumerate(line.words):
        part += line.spaces[k] == DRAWING
        noise = corpus.noise_of(word.eva)
        if ("noise" in layers and noise != "-") or ("unreadable" in layers and noise == "unreadable"):
            gave = False
            continue
        marked = k == 0 and sign
        before = line.spaces[k] if gave else BY_LAYER
        out.append(Word(word.eva, word.variants, first.page, line.locus, line.kind, first.hand, first.language, len(out), word.uncertain, source, alphabet, part, sign if marked else "", kind if marked else "", locus_type, before))
        gave = True
    return out


def line_sign(token: corpus.Token) -> tuple[str, str]:
    """The extra glyph corpus's layer letters takes off in front of a line ("L:y" -> ("y", "L")), on the line's first token only."""
    if token.place != 1 or token.letter == "-":
        return "", ""
    kind, _, glyph = token.letter.partition(":")
    return glyph, kind


@dataclass(frozen=True, slots=True)
class Word:
    """
    One word of the manuscript where it stands. written is its main EVA (his reading translated back to EVA as
    page_readings does it), variants every EVA spelling of it, the main first (his {a|b}; one for ZL). units are
    the units of the main spelling with all their readings (the alphabet), alternatives the units of every
    spelling. index is the place in the line from 0; uncertain is his ? after the word. part, sign, sign_kind
    and locus_type say where it stands (the module, Placement); before is the separator in front of it
    (SEPARATORS; the module, Separators).
    """

    written: str
    variants: tuple[str, ...]
    page: str
    locus: str
    kind: str
    hand: str
    language: str
    index: int
    uncertain: bool
    source: Source
    alphabet: Alphabet
    part: int = 1
    sign: str = ""
    sign_kind: str = ""
    locus_type: str = ""
    before: str = NOT_GIVEN
    alternatives: tuple[Units, ...] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        object.__setattr__(self, "alternatives", tuple(self.alphabet.units(variant) for variant in self.variants))

    @property
    def units(self) -> Units:
        return self.alternatives[0]

    @property
    def line(self) -> int:
        return int(self.locus.split(".", 1)[1])

    def readings(self, limit: int | None = None) -> tuple[tuple[str, ...], ...]:
        """
        Every reading of the word in the letters of the wheel, the canonical first: the product of the readings
        of its units for every spelling in turn, each cut at `limit` (None: the alphabet's most_readings) in the
        order of the product as fingerprints.readings cuts it.
        """
        limit = self.alphabet.most_readings if limit is None else limit
        out: dict[tuple[str, ...], None] = {}
        for units in self.alternatives:
            for combo in itertools.islice(itertools.product(*units), limit):
                out[tuple(letter for unit in combo for letter in unit)] = None
        return tuple(out)

    def canonical(self) -> str:
        return "".join(self.readings(1)[0])


@dataclass(slots=True)
class Page:
    name: str
    hand: str
    language: str
    source: Source
    paragraphs: list[list[list[Word]]]
    picture: str = ""

    def lines(self) -> list[list[Word]]:
        return [line for paragraph in self.paragraphs for line in paragraph]

    def words(self) -> list[Word]:
        return [word for line in self.lines() for word in line]


class Text(list):
    """Pages (a list of Page) with the reading, the alphabet and the layers they were made with, and their sources."""

    def __init__(self, found, reading: str, alphabet: Alphabet, layers: tuple[str, ...]) -> None:
        super().__init__(found)
        self.reading = reading
        self.alphabet = alphabet
        self.layers = layers

    @property
    def provenance(self) -> tuple[Source, ...]:
        return tuple(dict.fromkeys(page.source for page in self))

    def lines(self) -> list[list[Word]]:
        return [line for page in self for line in page.lines()]

    def words(self) -> list[Word]:
        return [word for page in self for word in page.words()]

    def describe(self) -> str:
        by_him = [page.name for page in self if page.source.reading == "remotefox"]
        layers = " ".join(self.layers) or "none"
        return f"{len(self)} pages, {len(self.lines())} lines, {len(self.words())} words; reading {self.reading} (his pages: {', '.join(by_him) or 'none'}); layers {layers}"


@dataclass(frozen=True, slots=True)
class Change:
    """One difference of his reading against ZL on a line: its kind (glyphs, joined, split ...) and the words of both."""

    locus: str
    change: str
    zl: str
    his: str
