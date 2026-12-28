"""
Rigid line: is a line written with the two discs standing still against each other?

Question: if the turn of the inner disc is set once for a line and a word is the front and the rest under one
thread, a front that stands at few places takes few rests inside one line. Does the text do that?

Machine: 68 places around the wheel, one front on the outer disc and one rest on the inner disc at each place, both
taken from the fronts and rests of language B (not from the inscriptions of f57v). A line has a setting, the turn of
the inner disc in places (0 to 67). A letter is a place of the row of seventeen. The writer puts the thread on one of
the four copies of the letter, starting from the quarter given by the number of the word in the line, takes the first
copy whose front and rest name that letter only at this setting, and writes them. The reader finds the places that
carry that front and rest at the setting and gives the letter. Two kinds of rings: `text` draws the 68 fronts and 68
rests by how often they stand in the text (a frequent front stands at many places), `single` puts the 68 most frequent
fronts and rests once each.

Measure: among pairs of words with the same front, 3 to 9 words apart inside a paragraph, the share with the same
rest; pairs inside one line against pairs in two neighbouring lines, matched by distance (difference of the shares,
weighted over distances).

Null: the same count with the line breaks of every paragraph moved by a random number of words.

Control: text written by the machine into the lines of language B, for a share of the lines.

What is merged or left out: a word is cut after its first gallows (`k t p f`); words without one are left out; the
first and the last word of a line are left out; the first reading of an uncertain word is taken.

Run from the repository root (about 45 s):
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_rigid_line/machine.py
"""

from __future__ import annotations

import sys
import random
import argparse
from pathlib import Path
from statistics import median
from dataclasses import replace
from dataclasses import dataclass
from collections import Counter
from collections import defaultdict

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness  # noqa: E402

harness.attach_voynich_box()

from box import sources  # noqa: E402

ROW = 17
PLACES = 68
QUARTERS = 4
NEAREST = 3
FARTHEST = 9
TOP_FRONTS = 4
PLANT_SHUFFLES = 200
SEEN_BELOW = 0.05
GALLOWS = frozenset("ktpf")
SHARES = (1.0, 0.5, 0.25, 0.1)
KINDS = ("text", "single")
READINGS = ("remotefox", "zl", "it")
ANCHORS = ("f66r.51", "f85r1.5")
CLEAN_PAGES = ("f85r1", "f66r")


def main() -> None:
    parser = argparse.ArgumentParser(description="Rigid line: one setting of the discs for a line.")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--shuffles", type=int, default=1000)
    parser.add_argument("--plant-texts", type=int, default=20)
    args = parser.parse_args()

    book = load_book("remotefox")
    show_anchors(book)
    show_machine(book, args.seed)
    show_places_needed(book)
    show_text(args.shuffles, args.seed)
    show_plants(book, args.seed, args.plant_texts)


def show_anchors(book: Book) -> None:
    print("Anchors, words cut after the first gallows (first and last word of the line in brackets):")
    for locus in ANCHORS:
        print(f"  {locus}: {book.shown[locus]}")

    print()


def show_machine(book: Book, seed: int) -> None:
    message = list(range(ROW))
    for kind in KINDS:
        rings = rings_from_text(book, kind, random.Random(seed))
        settings = legal_settings(rings)
        for setting in settings:
            table = table_of(rings, setting)
            assert read_line(table, write_line(table, message + message)) == message + message

        table = table_of(rings, settings[0])
        words = write_line(table, message[:8])
        written = " ".join(front + ("" if rest == "-" else rest) for front, rest in words)
        fronts = len(set(rings.outer))
        print(
            f"Machine, rings `{kind}`: {fronts} different fronts at {PLACES} places, {len(settings)} of {PLACES} settings"
        )
        print(f"  write every letter; all of them read back what they wrote. Letters 0 to 7 at setting {settings[0]}:")
        print(f"  {written} -> {read_line(table, words)}")

    print()


def show_places_needed(book: Book) -> None:
    """
    A front with m different rests among the counted words of one line needs m places at one setting.
    """
    counted = Counter(int(code) for code in book.fronts if code >= 0)
    most = defaultdict(lambda: (0, ""))
    clean = defaultdict(lambda: (0, ""))
    for locus, words in zip(book.loci, book.counted):
        rests_of = defaultdict(set)
        for word in words:
            rests_of[int(book.fronts[word])].add(int(book.rests[word]))

        for front, rests in rests_of.items():
            most[front] = max(most[front], (len(rests), locus))
            if locus.split(".")[0] in CLEAN_PAGES:
                clean[front] = max(clean[front], (len(rests), locus))

    print("Places a front needs if a line is rigid (most different rests of that front inside one line):")
    print("  front   words   in the book          on f85r1 and f66r")
    total = 0
    for front, words in counted.most_common(10):
        total += most[front][0]
        in_book = f"{most[front][0]} ({most[front][1]})"
        on_clean = f"{clean[front][0]} ({clean[front][1]})" if clean[front][0] else "-"
        print(f"  {book.front_names[front]:6s} {words:6d}   {in_book:20s} {on_clean}")

    print(f"  the ten most frequent fronts together: {total} places; ring 1 of f57v has 51 items, the row 68 places")
    print()


def show_text(shuffles: int, seed: int) -> None:
    print(f"Language B. Same front, same rest: pairs {NEAREST} to {FARTHEST} words apart, inside one line against")
    print(f"neighbouring lines; null = line breaks moved ({shuffles} times).")
    print(
        "  reading    fronts            pairs in/beside  same rest in/beside   excess    null mean  spread   z     reach"
    )
    for reading in READINGS:
        book = load_book(reading)
        pairs = pairs_of(book)
        for label, mask in (("all", None), (f"without top {TOP_FRONTS}", ~pairs.common)):
            verdict = judge(book, pairs, mask, shuffles, numpy.random.default_rng(seed))
            print(
                f"  {reading:10s} {label:16s} {verdict.pairs_inside:6d}/{verdict.pairs_beside:<6d}  "
                f"{verdict.inside:.4f}/{verdict.beside:.4f}      {verdict.own:+.4f}   {verdict.mean:+.4f}    "
                f"{verdict.spread:.4f}  {verdict.z:+.2f}  {verdict.reach}/{verdict.shuffles}"
            )

    print()


def show_plants(book: Book, seed: int, texts: int) -> None:
    latin = latin_letters()
    print(f"Control: lines written by the machine, {texts} texts for each row, null {PLANT_SHUFFLES} moves.")
    print(f"Seen = fewer than {SEEN_BELOW:.0%} of the moves reach the text. Fronts: all / without top {TOP_FRONTS}.")
    print("  rings    share of lines   excess (all)   z (all)   seen     excess (rare)  z (rare)  seen")
    for kind in KINDS:
        for share in SHARES:
            rows = []
            for number in range(texts):
                rng = random.Random(f"{seed}/{kind}/{share}/{number}")
                text = planted(book, share, kind, latin, rng)
                pairs = pairs_of(text)
                shuffler = numpy.random.default_rng(rng.getrandbits(32))
                rows.append(
                    (
                        judge(text, pairs, None, PLANT_SHUFFLES, shuffler),
                        judge(text, pairs, ~pairs.common, PLANT_SHUFFLES, shuffler),
                    )
                )

            cells = []
            for column in (0, 1):
                verdicts = [row[column] for row in rows]
                excess = sum(verdict.own for verdict in verdicts) / len(verdicts)
                z = sum(verdict.z for verdict in verdicts) / len(verdicts)
                seen = sum(verdict.reach < SEEN_BELOW * verdict.shuffles for verdict in verdicts)
                cells.append(f"{excess:+.4f}        {z:+6.1f}   {seen:2d}/{len(verdicts)}")

            print(f"  {kind:8s} {share:<16.2f} {cells[0]}    {cells[1]}")

    print()


def judge(book: Book, pairs: Pairs, mask: numpy.ndarray | None, shuffles: int, rng: numpy.random.Generator) -> Verdict:
    own, inside, beside, pairs_inside, pairs_beside = line_excess(pairs, book.line, mask)
    moved = [line_excess(pairs, moved_lines(book, rng), mask)[0] for _ in range(shuffles)]
    mean = float(numpy.mean(moved))
    spread = float(numpy.std(moved))
    z = (own - mean) / spread if spread else 0.0
    reach = sum(value >= own for value in moved)

    return Verdict(own, mean, spread, z, reach, shuffles, inside, beside, pairs_inside, pairs_beside)


def line_excess(pairs: Pairs, line: numpy.ndarray, mask: numpy.ndarray | None) -> tuple[float, float, float, int, int]:
    """
    Share of same rests among same-front pairs inside one line minus the share in neighbouring lines.

    Returns:
        The difference weighted over distances, the two pooled shares and the two numbers of pairs.
    """
    inside = line[pairs.first] == line[pairs.second]
    beside = line[pairs.second] == line[pairs.first] + 1
    if mask is not None:
        inside &= mask
        beside &= mask

    total = 0.0
    weights = 0.0
    for distance in range(NEAREST, FARTHEST + 1):
        at = pairs.distance == distance
        pairs_inside = int((at & inside).sum())
        pairs_beside = int((at & beside).sum())
        if not pairs_inside or not pairs_beside:
            continue

        same_inside = int((at & inside & pairs.same_rest).sum())
        same_beside = int((at & beside & pairs.same_rest).sum())
        weight = pairs_inside * pairs_beside / (pairs_inside + pairs_beside)
        total += weight * (same_inside / pairs_inside - same_beside / pairs_beside)
        weights += weight

    all_inside = int(inside.sum())
    all_beside = int(beside.sum())
    share_inside = float((inside & pairs.same_rest).sum() / all_inside) if all_inside else 0.0
    share_beside = float((beside & pairs.same_rest).sum() / all_beside) if all_beside else 0.0

    return (total / weights if weights else 0.0), share_inside, share_beside, all_inside, all_beside


def moved_lines(book: Book, rng: numpy.random.Generator) -> numpy.ndarray:
    """
    Line of every word after the breaks of each paragraph are moved later by a random number of words.

    The words pushed in front of the first break make a short line of their own; the move of a paragraph is 1 to
    one less than its median line length.
    """
    moves = rng.integers(1, book.widest_move, endpoint=True)[book.paragraph]
    stays = book.position >= moves
    source = numpy.where(stays, numpy.arange(len(moves)) - moves, 0)

    return numpy.where(stays, book.line[source], book.before)


def pairs_of(book: Book) -> Pairs:
    counted = Counter(int(code) for code in book.fronts if code >= 0)
    top = numpy.array([front for front, _ in counted.most_common(TOP_FRONTS)])
    first = []
    distance = []
    for apart in range(NEAREST, FARTHEST + 1):
        left = book.fronts[:-apart]
        right = book.fronts[apart:]
        same_front = (left >= 0) & (left == right) & (book.paragraph[:-apart] == book.paragraph[apart:])
        found = numpy.nonzero(same_front)[0]
        first.append(found)
        distance.append(numpy.full(len(found), apart))

    first = numpy.concatenate(first)
    distance = numpy.concatenate(distance)
    second = first + distance

    return Pairs(first, second, distance, book.rests[first] == book.rests[second], numpy.isin(book.fronts[first], top))


def planted(book: Book, share: float, kind: str, latin: list[int], rng: random.Random) -> Book:
    """
    The book with the counted words of a share of its lines written by the machine from Latin letters.
    """
    rings = rings_from_text(book, kind, rng)
    settings = legal_settings(rings)
    tables = {}
    fronts = book.fronts.copy()
    rests = book.rests.copy()
    at = rng.randrange(len(latin))
    for words in book.counted:
        if not len(words) or rng.random() >= share:
            continue

        setting = rng.choice(settings)
        if setting not in tables:
            tables[setting] = table_of(rings, setting)

        letters = [latin[(at + offset) % len(latin)] for offset in range(len(words))]
        at += len(words)
        for word, (front, rest) in zip(words, write_line(tables[setting], letters)):
            fronts[word] = book.front_codes[front]
            rests[word] = book.rest_codes[rest]

    return replace(book, fronts=fronts, rests=rests)


def rings_from_text(book: Book, kind: str, rng: random.Random) -> Rings:
    """
    Fronts for the outer disc and rests for the inner disc, taken from the counted words of the book.

    Raises:
        ValueError: When the kind is unknown or twenty draws give no ring with a setting that writes every letter.
    """
    fronts = Counter(book.front_names[code] for code in book.fronts if code >= 0)
    rests = Counter(book.rest_names[code] for code in book.rests[book.fronts >= 0])
    if kind == "single":
        outer = [front for front, _ in fronts.most_common(PLACES)]
        inner = [rest for rest, _ in rests.most_common(PLACES)]
        rng.shuffle(outer)
        rng.shuffle(inner)
        return Rings(tuple(outer), tuple(inner))

    if kind != "text":
        raise ValueError(f"unknown kind of rings: {kind}")

    for _ in range(20):
        outer = rng.choices(list(fronts), weights=list(fronts.values()), k=PLACES)
        inner = rng.choices(list(rests), weights=list(rests.values()), k=PLACES)
        rings = Rings(tuple(outer), tuple(inner))
        if legal_settings(rings):
            return rings

    raise ValueError("no ring with a setting that writes every letter")


def legal_settings(rings: Rings) -> list[int]:
    """
    Settings at which every letter of the row has a copy whose front and rest name that letter only.
    """
    return [setting for setting in range(PLACES) if write_line(table_of(rings, setting), list(range(ROW))) is not None]


def table_of(rings: Rings, setting: int) -> Table:
    words = tuple((rings.outer[place], rings.inner[(place + setting) % PLACES]) for place in range(PLACES))
    letters = defaultdict(set)
    for place, word in enumerate(words):
        letters[word].add(place % ROW)

    return Table(words, {word: frozenset(named) for word, named in letters.items()})


def write_line(table: Table, letters: list[int]) -> list[tuple[str, str]] | None:
    """
    Front and rest for every letter; None when a letter has no copy that reads as that letter only.
    """
    written = []
    for number, letter in enumerate(letters):
        copies = [((number + step) % QUARTERS) * ROW + letter for step in range(QUARTERS)]
        readable = [table.words[place] for place in copies if table.letters[table.words[place]] == {letter}]
        if not readable:
            return None

        written.append(readable[0])

    return written


def read_line(table: Table, words: list[tuple[str, str]]) -> list[int]:
    letters = []
    for word in words:
        (letter,) = table.letters[word]
        letters.append(letter)

    return letters


def latin_letters() -> list[int]:
    """
    Latin text as places of the row: the sixteen most frequent letters one place each, the rest the seventeenth.
    """
    letters = [
        sign
        for text in sources.corpora.words("latin")
        for word in text
        for sign in word.lower()
        if sign.isascii() and sign.isalpha()
    ]
    place_of = {sign: min(rank, ROW - 1) for rank, (sign, _) in enumerate(Counter(letters).most_common())}

    return [place_of[sign] for sign in letters]


def load_book(reading: str) -> Book:
    front_codes: dict[str, int] = {}
    rest_codes: dict[str, int] = {}
    fronts = []
    rests = []
    paragraph = []
    position = []
    line = []
    before = []
    widest_move = []
    counted = []
    loci = []
    shown = {}
    line_id = 0
    for page in sources.pages(reading=reading, language="B"):
        for lines in page.paragraphs:
            lines = [words for words in lines if words]
            if not lines:
                continue

            line_id += 3
            base = line_id - 1
            widest_move.append(max(1, int(median(len(words) for words in lines)) - 1))
            at = 0
            for words in lines:
                inner = []
                cells = []
                for index, word in enumerate(words):
                    parts = cut(word.readings()[0])
                    edge = index in (0, len(words) - 1)
                    if parts is None or edge:
                        fronts.append(-1)
                        rests.append(-1)
                        cells.append(f"[{word.written}]" if edge else word.written)
                    else:
                        inner.append(len(fronts))
                        fronts.append(front_codes.setdefault(parts[0], len(front_codes)))
                        rests.append(rest_codes.setdefault(parts[1], len(rest_codes)))
                        cells.append(f"{parts[0]}|{parts[1]}")

                    paragraph.append(len(widest_move) - 1)
                    position.append(at)
                    line.append(line_id)
                    before.append(base)
                    at += 1

                counted.append(numpy.array(inner, dtype=int))
                loci.append(words[0].locus)
                shown[words[0].locus] = " ".join(cells)
                line_id += 1

    return Book(
        fronts=numpy.array(fronts),
        rests=numpy.array(rests),
        paragraph=numpy.array(paragraph),
        position=numpy.array(position),
        line=numpy.array(line),
        before=numpy.array(before),
        widest_move=numpy.array(widest_move),
        counted=counted,
        loci=loci,
        shown=shown,
        front_codes=front_codes,
        rest_codes=rest_codes,
        front_names=list(front_codes),
        rest_names=list(rest_codes),
    )


def cut(units: tuple[str, ...]) -> tuple[str, str] | None:
    for index, unit in enumerate(units):
        if unit in GALLOWS:
            return "".join(units[: index + 1]), "".join(units[index + 1 :]) or "-"

    return None


@dataclass(frozen=True)
class Book:
    fronts: numpy.ndarray
    rests: numpy.ndarray
    paragraph: numpy.ndarray
    position: numpy.ndarray
    line: numpy.ndarray
    before: numpy.ndarray
    widest_move: numpy.ndarray
    counted: list[numpy.ndarray]
    loci: list[str]
    shown: dict[str, str]
    front_codes: dict[str, int]
    rest_codes: dict[str, int]
    front_names: list[str]
    rest_names: list[str]


@dataclass(frozen=True)
class Pairs:
    first: numpy.ndarray
    second: numpy.ndarray
    distance: numpy.ndarray
    same_rest: numpy.ndarray
    common: numpy.ndarray


@dataclass(frozen=True)
class Rings:
    outer: tuple[str, ...]
    inner: tuple[str, ...]


@dataclass(frozen=True)
class Table:
    words: tuple[tuple[str, str], ...]
    letters: dict[tuple[str, str], frozenset[int]]


@dataclass(frozen=True)
class Verdict:
    own: float
    mean: float
    spread: float
    z: float
    reach: int
    shuffles: int
    inside: float
    beside: float
    pairs_inside: int
    pairs_beside: int


if __name__ == "__main__":
    main()
