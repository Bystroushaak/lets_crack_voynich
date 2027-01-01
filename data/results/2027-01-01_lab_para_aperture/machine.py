"""
Does the hand set an arc of the wheel for a paragraph and write its words from the items lying in that arc?

Question: the run held_pair_seam_null showed that the one unit whose words are alike above the seam and the page
is the paragraph, not the line. On f66r.54 (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`) every
word can be put together from pieces of items of one arc of the drawn wheel between 182 and 269 degrees (ring 1
`karody` `okeey` `daram` `qokar` `okal`, ring 3 `tchor` `tedar` `dal` `daiin` `aiin`, ring 4 `teodar` `otodal`
`sheky` `oteeody`). Theory (fable_astrolab, 1 Jan 2027): at the start of a paragraph the hand sets a window, an
arc of the wheel, and until the paragraph ends it takes the pieces of its words only from the items of rings 1, 3
and 4 that lie in it; at a paragraph break the window is set anew.

Machine: the wheel is the drawn f57v (box.sources.wheel through box.wheel.envelope; nothing on a ring is picked by
a solver). Writer: a paragraph has a window; a word is 1 to `most` pieces, each a run of signs of one item whose
middle lies in the window (the pieces are those of box.wheel.envelope over rings 1, 3, 4). Reader: for a paragraph
the window that writes most of its words, and for every word the items and runs it is made of; what the reader
finds the writer writes again (asserted).
Axes: the window is a quarter of the row or a free arc of 60, 90 or 120 degrees starting at any of the 68 places
of the row; the rings as drawn (standing) or the inner disc (rings 3 and 4) turned by one turn for the whole text,
the best of 68 (turned); a word of at most 2, 3 or 4 pieces; the unit a paragraph, and a line and a page by the
same code. The family `whole` (the window is the whole wheel) is the ceiling.
Measure: the words of each unit written from its best window, summed over the units.
Nulls, all by the same code: (1) the wheel with its items dealt among the places of their ring with as many signs
(box.wheel.dealt_items, matched); (2) the words dealt among the paragraphs of their page so that the seam stays
(seam_dealt of held_pair_seam_null: a place keeps the first and the last sign, line edges stay, repeats travel
together; for the page as the unit the words are dealt over all pages); (3) the gain of the text over its own
dealt words, on the drawn wheel against the dealt wheels. A free window picks its best arc on any wheel and the
words of a paragraph are alike on any wheel, so only the differences judge.
Check: a text of the same lines and paragraphs written through hidden windows of the drawn wheel (arcs of 90
degrees, the lengths of the pieces of every word as the text has them) must come back (windows found) and must
fall on dealt wheels and once its words are dealt; the same with only a half and a quarter of the words taken from
the window (`plant`; `--shape book --shares 0.25,0.1` plants into the shape of the book). If the planted text does
not pass, the verdict is "not judged", not "no".
Known bias of null (2): a word repeated in a line travels as one, so a dealt text holds slightly other numbers of
each word than the text; the family `whole` shows how much that alone makes (no window is involved there). The
gain (3) carries the same bias on every wheel.
Redrawing: the measure stands on the middles of items only; `redrawn` moves every middle by up to half a place of
the row and judges again.
Look without a null (`first`): the first lines of paragraphs and the other lines as two units, the best window of
each.
Merged: a gallows inside a bench is read as the gallows and the bench (`--bench undone`, the forced cell
gallows-into-bench-after-bench); the wheel holds no bench with a gallows, so with `--bench kept` such a word is
never written. The a family is spelled by its glyphs as the envelope does; `ain` stays `ain`.
Inscriptions: drawn.
Expected before the run (written 1 Jan 2027, before this machine first read the text): the drawn wheel is not
above the matched dealt wheels in any family (what stands where has not counted in three earlier measures, and
the window of five items of ring 1 per page in I404 was at the null); the text is above its own dealt words by a
few words, on the drawn wheel and on the dealt wheels alike (words of a paragraph are alike), so the gain is not
above the dealt wheels either; the arc of f66r.54 stays a thing of that line. The planted text passes whole and
at half strength.

Run from the repository root: python3 -B data/results/2027-01-01_lab_para_aperture/machine.py
text
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import functools
import importlib.util
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass
from collections import defaultdict
from collections.abc import Callable

import numpy as np
from scipy.sparse import csr_matrix
from box.wheel import envelope
from box.wheel import dealt_items
from box.sources import wheel as drawing

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
HELD_PAIR = LAB.parent / "2027-01-01_lab_held_pair_seam_null/machine.py"
PAGES = ("f66r", "f85r1")
RINGS = (1, 3, 4)
INNER = (3, 4)
MODE = "wheel"
PLACES = 68
PLACE = 360 / PLACES
WIDTHS = (60, 90, 120)
PLANTED = "arc90"
SHARES = (1.0, 0.5, 0.25)
STANDING = (0,)
TURNED = tuple(range(-PLACES // 2, PLACES // 2))
UNITS = ("para", "line", "page")
ANCHOR = "f66r.54"
SEED = 20270101
BENCH = re.compile(r"c([ktpf])h")
PIECES = (2, 3, 4)

sys.path.insert(0, str(LAB))

import table
import harness

Word = tuple[str, ...]
Line = tuple[str, list[Word]]
Run = tuple[int, int, int]
Way = tuple[Run, ...]


def main() -> None:
    global PIECES
    global SHARES

    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("show", "first", "plant", "text", "redrawn", "book"))
    parser.add_argument("--bench", default="undone", choices=("undone", "kept"))
    parser.add_argument("--reading", default="zl", choices=("zl", "it"), help="the transcription of the book")
    parser.add_argument("--units", default=",".join(UNITS), help="units judged, of para, line, page")
    parser.add_argument("--discs", default="standing,turned", help="standing, turned or both")
    parser.add_argument("--pieces", default="2,3,4", help="the most pieces a word may have, each judged")
    parser.add_argument("--wheels", type=int, default=200, help="draws of the dealt wheel")
    parser.add_argument("--texts", type=int, default=200, help="draws of the dealt words")
    parser.add_argument("--inner", type=int, default=5, help="dealt texts read on every dealt wheel for the gain")
    parser.add_argument("--plants", type=int, default=3, help="planted texts of every kind")
    parser.add_argument("--shape", default="clean", choices=("clean", "book"), help="plant, first: the text taken")
    parser.add_argument("--shares", default="1,0.5,0.25", help="plant: the shares of words taken from the window")
    parser.add_argument("--turn", type=int, default=0, help="show: the turn of the inner disc, in places of the row")
    args = parser.parse_args()

    PIECES = tuple(int(most) for most in args.pieces.split(","))
    SHARES = tuple(float(share) for share in args.shares.split(","))
    frames = {name: framed(STANDING if name == "standing" else TURNED) for name in args.discs.split(",")}
    draws = Draws(args.wheels, args.texts, args.inner)
    if args.command == "show":
        show_windows(clean_text(args.bench), framed((args.turn,)))
    elif args.command == "first":
        shape = clean_text(args.bench) if args.shape == "clean" else book_text(args.reading, args.bench)
        show_first_lines(shape, frames["standing"])
    elif args.command == "plant":
        shape = clean_text(args.bench) if args.shape == "clean" else book_text(args.reading, args.bench)
        show_plants(shape, frames, draws, args.plants)
    elif args.command == "text":
        show_text(clean_text(args.bench), frames, draws, args.units.split(","))
    elif args.command == "redrawn":
        show_redrawn(clean_text(args.bench), draws, args.discs.split(","), args.plants)
    else:
        show_text(book_text(args.reading, args.bench), frames, draws, args.units.split(","))


def show_windows(text: Text, frame: Frame) -> None:
    """
    The window the reader finds for every paragraph on the drawn wheel, and the anchor's paragraph word by word.
    """
    wheel = drawn_wheel()
    reading = Reading(text, "para", frame, wheel)
    turn = frame.turns[0]
    print(
        f"{text.name}: {text.size} words, {len(reading.rows)} paragraphs;"
        f" inner disc turned by {turn} places ({turn * PLACE:+.1f} degrees)"
    )
    for most in PIECES:
        print(f"\na word is at most {most} pieces; best window of every paragraph (words written of its words)")
        for family in FAMILIES:
            found = reading.best_windows(most, family)
            shown = " ".join(f"{WINDOWS[window].shown()}:{count}" for window, count in found.values())
            print(f"  {family:<8} {sum(count for _, count in found.values()):>4}  {shown}")

    anchor = text.units["para"][ANCHOR]
    for most in PIECES:
        for family in FAMILIES:
            if family == "whole":
                continue

            window, count = reading.best_windows(most, family)[anchor]
            inside = frame.inside(0, window)
            print(f"\nparagraph of {ANCHOR}, at most {most} pieces, {family}: window {WINDOWS[window].shown()}")
            print("  items in it: " + " ".join(f"r{frame.rings[slot]}:{wheel[slot]}" for slot in sorted(inside)))
            for locus, words in text.lines:
                if text.units["para"][locus] != anchor:
                    continue

                ways = read(words, text.spell, wheel, inside, most)
                print(f"  {locus}: " + "  ".join(shown_way(word, way, wheel, frame) for word, way in zip(words, ways)))

    line = Reading(text, "line", frame, wheel)
    for most in PIECES:
        for family in FAMILIES:
            window, count = line.best_windows(most, family)[text.units["line"][ANCHOR]]
            print(f"line {ANCHOR} alone, at most {most} pieces, {family}: {WINDOWS[window].shown()} writes {count}")


def show_first_lines(text: Text, frame: Frame) -> None:
    """
    The first lines of paragraphs and the other lines as two units: the best window of each and what it writes of
    both. A look without a null: does the first line of a paragraph take another arc than its body?
    """
    started: set[tuple] = set()
    role = {}
    for locus, _ in text.lines:
        role[locus] = ("body",) if text.units["para"][locus] in started else ("first",)
        started.add(text.units["para"][locus])

    reading = Reading(Text(text.name, text.lines, {"role": role}, text.spell), "role", frame, drawn_wheel())
    sizes = {key: int(reading.own[row].sum()) for key, row in reading.rows.items()}
    print(f"{text.name}: words in first lines of paragraphs {sizes[('first',)]}, in the other lines {sizes[('body',)]}")
    for most in PIECES:
        per_unit = reading.per_unit(most)[:, 0, :]
        for family in FAMILIES:
            shown = []
            for key, (window, _) in reading.best_windows(most, family).items():
                shares = ", ".join(
                    f"{other[0]} {per_unit[row, window] / sizes[other]:.3f}" for other, row in reading.rows.items()
                )
                shown.append(f"best for {key[0]} {WINDOWS[window].shown()}: writes of {shares}")

            print(f"  <={most} {family:<8} " + " | ".join(shown))


def show_plants(text: Text, frames: dict[str, Frame], draws: Draws, plants: int) -> None:
    """
    Planted texts: the reader must find the hidden windows and the text must fall under both nulls.
    """
    print(f"planted texts in the shape of {text.name}: hidden windows are arcs of 90 degrees of the drawn wheel")
    for share in SHARES:
        for plant in range(1, plants + 1):
            rng = random.Random(SEED + 1000 * plant)
            planted, hidden = planted_text(text, framed(STANDING), rng, share)
            print(f"\nplant {plant}, {share:.0%} of the words from the window of their paragraph", flush=True)
            show_found(planted, hidden, frames["standing"])
            for name, frame in frames.items():
                show_judged("para", name, frame, judge(planted, "para", frame, draws))

    if "turned" not in frames:
        return

    for turn in (-5, 9):
        rng = random.Random(SEED + turn)
        planted, hidden = planted_text(text, framed((turn,)), rng, 1.0)
        print(f"\nplant with the inner disc turned by {turn} places ({turn * PLACE:+.1f} degrees)", flush=True)
        for name, frame in frames.items():
            show_judged("para", name, frame, judge(planted, "para", frame, draws))


def show_found(planted: Text, hidden: dict[tuple, int], frame: Frame) -> None:
    """
    How many hidden windows the reader finds: a best window within two places of the row of the hidden one.
    """
    wheel = drawn_wheel()
    reading = Reading(planted, "para", frame, wheel)
    for most in PIECES:
        near = 0
        per_unit = reading.per_unit(most)[:, 0, slice(*FAMILIES[PLANTED])]
        for key, row in reading.rows.items():
            best = np.flatnonzero(per_unit[row] == per_unit[row].max())
            steps = min(min((place - hidden[key]) % PLACES, (hidden[key] - place) % PLACES) for place in best)
            near += steps <= 2

        checked = round_trip(planted, reading, most, PLANTED)
        print(
            f"  at most {most} pieces: hidden windows found {near} of {len(reading.rows)};"
            f" round trip holds for {checked} words written"
        )


def show_text(text: Text, frames: dict[str, Frame], draws: Draws, units: list[str]) -> None:
    missing = sum(not any(spelling.edges for spelling in text.spell(word)) for _, words in text.lines for word in words)
    print(f"{text.name}: {text.size} words in {len(text.lines)} lines; words with no piece on the wheel {missing}")
    for unit in units:
        for name, frame in frames.items():
            show_judged(unit, name, frame, judge(text, unit, frame, draws))

    reading = Reading(text, "para", framed(STANDING), drawn_wheel())
    for most in PIECES:
        checked = sum(round_trip(text, reading, most, family) for family in FAMILIES)
        print(f"round trip, at most {most} pieces: holds for {checked} words written over all families")


def show_redrawn(text: Text, draws: Draws, discs: list[str], redrawings: int) -> None:
    """
    The judgement on wheels redrawn with every item's middle moved by up to half a place of the row.
    """
    print(f"{text.name}: every item's middle moved by up to {PLACE / 2:.2f} degrees")
    for redrawing in range(1, redrawings + 1):
        for name in discs:
            rng = random.Random(SEED + 77 * redrawing)
            frame = framed(STANDING if name == "standing" else TURNED, rng)
            print(f"redrawing {redrawing}", flush=True)
            show_judged("para", name, frame, judge(text, "para", frame, draws))


def show_judged(unit: str, discs: str, frame: Frame, judged: Judged) -> None:
    print(f"unit {unit}, rings {discs}: {len(judged.rows)} units", flush=True)
    for most in PIECES:
        for k, family in enumerate(FAMILIES):
            wheels, texts, gains = judged.wheels[most][:, k], judged.texts[most][:, k], judged.gains[most][:, k]
            total, gain = judged.text[most][k], judged.gain[most][k]
            turn = frame.turns[judged.turn[most][k]]
            print(
                f"  <={most} {family:<8} text {total:>5}"
                f" | turn {turn:+3d} pl"
                f" | dealt wheels {wheels.mean():7.1f} +- {wheels.std():4.1f} max {wheels.max():>5},"
                f" {(wheels >= total).sum():>3} of {len(wheels)} at or above"
                f" | dealt words {texts.mean():7.1f} +- {texts.std():4.1f}, {(texts >= total).sum():>3} of {len(texts)}"
                f" | gain {gain:+6.1f} against {gains.mean():+6.1f} +- {gains.std():4.1f},"
                f" {(gains >= gain).sum():>3} of {len(gains)}",
                flush=True,
            )


def judge(text: Text, unit: str, frame: Frame, draws: Draws) -> Judged:
    """
    The text against the three nulls, for every family of windows and every most number of pieces.

    Args:
        text: The text read.
        unit: What holds one window: `para`, `line` or `page`.
        frame: The places of the wheel and the turns of the inner disc tried.
        draws: How many dealt wheels and dealt texts.

    Returns:
        The words written from the best windows for the text and for every draw of every null.
    """
    drawn = Reading(text, unit, frame, drawn_wheel())
    areas = text.areas(unit)
    dealt = [
        drawn.counts_of(seam.seam_dealt(text.lines, random.Random(SEED + draw), "both", areas))
        for draw in range(1, draws.texts + 1)
    ]
    judged = Judged(drawn.rows)
    for most in PIECES:
        judged.text[most], judged.turn[most] = drawn.totals(most, drawn.own)
        judged.texts[most] = np.array([drawn.totals(most, counts)[0] for counts in dealt])
        judged.gain[most] = judged.text[most] - judged.texts[most][: draws.inner].mean(axis=0)

    wheels = defaultdict(list)
    gains = defaultdict(list)
    for draw in range(1, draws.wheels + 1):
        other = Reading(text, unit, frame, dealt_wheel(random.Random(SEED + draw)))
        for most in PIECES:
            total = other.totals(most, other.own)[0]
            inner = np.mean([other.totals(most, counts)[0] for counts in dealt[: draws.inner]], axis=0)
            wheels[most].append(total)
            gains[most].append(total - inner)

    for most in PIECES:
        judged.wheels[most] = np.array(wheels[most])
        judged.gains[most] = np.array(gains[most])

    return judged


def round_trip(text: Text, reading: Reading, most: int, family: str) -> int:
    """
    The reader's windows and ways given to the writer must write the same words, and as many as the count says.

    Raises:
        ValueError: A word the writer writes differently, or a count that differs from the reader's.
    """
    checked = 0
    for key, (window, count) in reading.best_windows(most, family).items():
        inside = reading.frame.inside(0, window)
        words = [word for locus, line in text.lines if text.units[reading.unit][locus] == key for word in line]
        ways = read(words, text.spell, reading.wheel, inside, most)
        back = write(ways, reading.wheel, inside)
        for word, letters in zip(words, back):
            if letters is not None and letters not in {spelling.letters for spelling in text.spell(word)}:
                raise ValueError(f"{''.join(word)} is written back as {''.join(letters)}")

        found = sum(way is not None for way in ways)
        if found != count:
            raise ValueError(f"the reader writes {found} words of {key}, the count says {count}")

        checked += found

    return checked


def read(
    words: list[Word], spell: Callable[[Word], tuple[Spelling, ...]], wheel: Wheel, inside: frozenset[int], most: int
) -> list[Way | None]:
    """
    Every word as the fewest runs of items of the window, or None when the window does not write it.
    """
    stands: dict[Word, Run] = {}
    for slot in sorted(inside):
        for (start, end), piece in runs_by_text()[wheel[slot]].items():
            stands.setdefault(piece, (slot, start, end))

    return [fewest(spell(word), stands, most) for word in words]


def fewest(spellings: tuple[Spelling, ...], stands: dict[Word, Run], most: int) -> Way | None:
    best = None
    for spelling in spellings:
        ways: list[Way | None] = [()] + [None] * len(spelling.letters)
        for start, end in spelling.edges:
            run = stands.get(spelling.letters[start:end])
            if run is None or ways[start] is None:
                continue

            if ways[end] is None or len(ways[start]) + 1 < len(ways[end]):
                ways[end] = ways[start] + (run,)

        way = ways[-1]
        if way is not None and len(way) <= most and (best is None or len(way) < len(best)):
            best = way

    return best


def write(ways: list[Way | None], wheel: Wheel, inside: frozenset[int]) -> list[Word | None]:
    """
    The words the runs spell on the wheel, every run taken from an item of the window.

    Raises:
        ValueError: A run of an item that does not lie in the window.
    """
    words: list[Word | None] = []
    for way in ways:
        if way is None:
            words.append(None)
            continue

        if any(slot not in inside for slot, _, _ in way):
            raise ValueError("a piece taken from outside the window")

        words.append(tuple(sign for slot, start, end in way for sign in runs_by_text()[wheel[slot]][(start, end)]))

    return words


def planted_text(text: Text, frame: Frame, rng: random.Random, share: float) -> tuple[Text, dict[tuple, int]]:
    """
    A text of the same lines and paragraphs written through a hidden window of every paragraph.

    Args:
        text: The text whose shape is kept: lines, paragraphs, and for every word the lengths of its pieces.
        frame: The places with one turn of the inner disc, the hidden turn.
        rng: The source of the windows and the runs.
        share: The share of words taken from the window; the others are taken from the whole wheel.

    Returns:
        The planted text and the hidden place of the row where every paragraph's arc starts.
    """
    wheel = drawn_wheel()
    everywhere = frozenset(range(len(wheel)))
    whole = read([word for _, words in text.lines for word in words], text.spell, wheel, everywhere, max(PIECES))
    lengths = iter([end - start for _, start, end in way] if way else None for way in whole)
    first, _ = FAMILIES[PLANTED]
    hidden: dict[tuple, int] = {}
    lines = []
    for locus, words in text.lines:
        key = text.units["para"][locus]
        hidden.setdefault(key, rng.randrange(PLACES))
        inside = frame.inside(0, first + hidden[key])
        new = []
        for word in words:
            source = inside if rng.random() < share else everywhere
            pattern = next(lengths) or [2] * (len(word) // 2) + [1] * (len(word) % 2)
            way = tuple(drawn_run(wheel, source, length, rng) for length in pattern)
            new.append(write([way], wheel, source)[0])

        lines.append((locus, new))

    return Text(f"planted text ({share:.0%})", lines, text.units, lettered), hidden


def drawn_run(wheel: Wheel, source: frozenset[int], length: int, rng: random.Random) -> Run:
    """
    A run of `length` signs of an item of the source at random, or the longest shorter one it has.
    """
    runs = [(slot, start, end) for slot in sorted(source) for start, end in runs_by_text()[wheel[slot]]]
    longest = max(end - start for _, start, end in runs)

    return rng.choice([run for run in runs if run[2] - run[1] == min(length, longest)])


def clean_text(bench: str) -> Text:
    """
    The prose of the clean pages in his reading; the lines of one word (the columns of f66r) are left out.
    """
    lines = []
    units: dict[str, dict[str, tuple]] = {unit: {} for unit in UNITS}
    for page in PAGES:
        for line in harness.load_clean(page):
            words = table.readings_of(line.raw_text)[0]
            if len(words) < 2:
                continue

            lines.append((line.locus, [signs_of(word, bench) for word in words]))
            units["para"][line.locus] = (page, line.para_idx)
            units["line"][line.locus] = (line.locus,)
            units["page"][line.locus] = (page,)

    return Text(f"clean pages f66r and f85r1, bench {bench}", lines, units, spelled)


def book_text(reading: str, bench: str) -> Text:
    """
    The prose of language B without the clean pages, paragraphs as the lab's source has them.
    """
    lines = []
    units: dict[str, dict[str, tuple]] = {unit: {} for unit in UNITS}
    for folio, paragraphs in harness.load_b(reading, min_words=1).items():
        if folio in PAGES:
            continue

        for number, paragraph in enumerate(paragraphs):
            for line in paragraph:
                lines.append((line.locus, [signs_of(word, bench) for word in line.words]))
                units["para"][line.locus] = (folio, number)
                units["line"][line.locus] = (line.locus,)
                units["page"][line.locus] = (folio,)

    return Text(f"language B without the clean pages, {reading.upper()}, bench {bench}", lines, units, spelled)


def signs_of(word: str, bench: str) -> Word:
    """
    The word as signs of the canon; a gallows inside a bench as the gallows and the bench when undone.
    """
    written = BENCH.sub(r"\1ch", word) if bench == "undone" else word

    return tuple("".join(unit[0].signs) for unit in envelope.unit_options(written, MODE))


@functools.cache
def spelled(word: Word) -> tuple[Spelling, ...]:
    """
    The readings of a word of the book as letters with the pieces of the wheel that start at every letter.
    """
    variants = envelope.decompose_spellings(("".join(word),), MODE, RINGS)

    return tuple(Spelling(variant.letters, edges_of(variant.edges)) for variant in variants)


@functools.cache
def lettered(word: Word) -> tuple[Spelling, ...]:
    """
    A planted word is its letters as they are.
    """
    return (Spelling(word, edges_of(envelope.lattice(word, envelope.index(MODE, RINGS)))),)


def edges_of(lattice: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, int], ...]:
    return tuple(sorted(((start, end) for start, ends in enumerate(lattice) for end in ends), key=lambda edge: edge[1]))


def drawn_wheel() -> Wheel:
    return tuple(item.text for ring in RINGS for item in drawing.glyphs(ring))


def dealt_wheel(rng: random.Random) -> Wheel:
    """
    The items dealt among the places of their ring with as many signs; items holding a mark no book writes stay.
    """
    dealt = dealt_items.dealt_rings({ring: tuple(drawing.glyphs(ring)) for ring in RINGS}, rng, matched=True)

    return tuple(item.text for ring in RINGS for item in dealt[ring])


@functools.cache
def pieces_by_text() -> dict[str, frozenset[Word]]:
    return {text: frozenset(runs.values()) for text, runs in runs_by_text().items()}


@functools.cache
def runs_by_text() -> dict[str, dict[tuple[int, int], Word]]:
    """
    For the text of an item, its runs of signs as the envelope cuts them.

    Raises:
        ValueError: Two readings of an item that spell the same run differently.
    """
    found: dict[str, dict[tuple[int, int], Word]] = defaultdict(dict)
    for piece, places in envelope.index(MODE, RINGS).items():
        for place in places:
            known = found[place.item].setdefault((place.start, place.end), piece)
            if known != piece:
                raise ValueError(f"{place.item}: the run {place.start} to {place.end} has two spellings")

    return dict(found)


def framed(turns: tuple[int, ...], rng: random.Random | None = None) -> Frame:
    """
    The places of rings 1, 3 and 4 and the windows each lies in at every turn of the inner disc.

    Args:
        turns: The turns of the inner disc tried, in places of the row.
        rng: When given, every middle is moved by up to half a place of the row (a wheel redrawn by hand).
    """
    items = [item for ring in RINGS for item in drawing.glyphs(ring)]
    middles = [envelope.middle(item.start, item.end) for item in items]
    if rng is not None:
        middles = [(middle + rng.uniform(-PLACE / 2, PLACE / 2)) % 360 for middle in middles]

    starts = np.array([window.start for window in WINDOWS])
    widths = np.array([window.width for window in WINDOWS])
    masks = []
    for item, middle in zip(items, middles):
        turned = np.array(turns) * PLACE if item.ring in INNER else np.zeros(len(turns))
        lies = ((middle + turned)[:, None] - starts[None, :]) % 360 < widths[None, :]
        masks.append(int.from_bytes(np.packbits(lies.ravel(), bitorder="little").tobytes(), "little"))

    return Frame(tuple(item.ring for item in items), turns, tuple(masks))


def windows() -> tuple[Window, ...]:
    quarters = drawing.geometry().quarters
    found = [Window("quarters", start, (quarters[(k + 1) % 4] - start) % 360) for k, start in enumerate(quarters)]
    for width in WIDTHS:
        found += [Window(f"arc{width}", (quarters[0] + place * PLACE) % 360, width) for place in range(PLACES)]

    found.append(Window("whole", 0.0, 360.0))

    return tuple(found)


def families(found: tuple[Window, ...]) -> dict[str, tuple[int, int]]:
    spans: dict[str, tuple[int, int]] = {}
    for number, window in enumerate(found):
        first, _ = spans.get(window.family, (number, number))
        spans[window.family] = (first, number + 1)

    return spans


def shown_way(word: Word, way: Way | None, wheel: Wheel, frame: Frame) -> str:
    if way is None:
        return f"{''.join(word)}=--"

    pieces = [
        f"{''.join(runs_by_text()[wheel[slot]][(start, end)])}<r{frame.rings[slot]}:{wheel[slot]}"
        for slot, start, end in way
    ]

    return f"{''.join(word)}={'+'.join(pieces)}"


def loaded(path: Path):
    spec = importlib.util.spec_from_file_location(path.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    return module


class Reading:
    """
    A text read on one wheel: for every word and every (turn, window) whether the window writes it.
    """

    def __init__(self, text: Text, unit: str, frame: Frame, wheel: Wheel) -> None:
        self.unit = unit
        self.frame = frame
        self.wheel = wheel
        self.units = text.units[unit]
        self.words = {word: k for k, word in enumerate(dict.fromkeys(word for _, line in text.lines for word in line))}
        self.rows = {key: k for k, key in enumerate(dict.fromkeys(self.units[locus] for locus, _ in text.lines))}
        self.own = self.counts_of(text.lines)
        masks: dict[Word, int] = defaultdict(int)
        for mask, item in zip(frame.masks, wheel):
            for piece in pieces_by_text()[item]:
                masks[piece] |= mask

        self.reached = [self.reach(text.spell(word), masks) for word in self.words]
        self.tables: dict[int, np.ndarray] = {}

    def reach(self, spellings: tuple[Spelling, ...], masks: dict[Word, int]) -> list[int]:
        """
        For k = 0 to the most pieces, the (turn, window) pairs that write the word in at most k pieces, as bits.
        """
        most = max(PIECES)
        found = [0] * (most + 1)
        for spelling in spellings:
            at = [[0] * (len(spelling.letters) + 1) for _ in range(most + 1)]
            at[0][0] = (1 << self.frame.size) - 1
            for start, end in spelling.edges:
                mask = masks.get(spelling.letters[start:end], 0)
                if not mask:
                    continue

                for k in range(1, most + 1):
                    at[k][end] |= at[k - 1][start] & mask

            for k in range(1, most + 1):
                found[k] |= found[k - 1] | at[k][-1]

        return found

    def table(self, most: int) -> np.ndarray:
        if most not in self.tables:
            width = (self.frame.size + 7) // 8
            raw = b"".join(row[most].to_bytes(width, "little") for row in self.reached)
            bits = np.frombuffer(raw, dtype=np.uint8).reshape(len(self.reached), width)
            self.tables = {most: np.unpackbits(bits, axis=1, bitorder="little")[:, : self.frame.size].astype(np.uint16)}

        return self.tables[most]

    def counts_of(self, lines: list[Line]) -> csr_matrix:
        """
        How many times every unit holds every word, for a text of the same words and loci.
        """
        rows = [self.rows[self.units[locus]] for locus, words in lines for _ in words]
        columns = [self.words[word] for _, words in lines for word in words]
        shape = (len(self.rows), len(self.words))

        return csr_matrix((np.ones(len(rows), dtype=np.uint16), (rows, columns)), shape=shape, dtype=np.uint16)

    def per_unit(self, most: int, counts: csr_matrix | None = None) -> np.ndarray:
        counts = self.own if counts is None else counts

        return (counts @ self.table(most)).reshape(len(self.rows), len(self.frame.turns), len(WINDOWS))

    def totals(self, most: int, counts: csr_matrix) -> tuple[np.ndarray, np.ndarray]:
        """
        For every family, the words written from the best windows at the best turn, and that turn.
        """
        per_unit = self.per_unit(most, counts).astype(np.int64)
        by_turn = np.stack([per_unit[:, :, first:last].max(axis=2).sum(axis=0) for first, last in FAMILIES.values()])

        return by_turn.max(axis=1), by_turn.argmax(axis=1)

    def best_windows(self, most: int, family: str) -> dict[tuple, tuple[int, int]]:
        """
        For every unit its best window of the family at the first turn and the words it writes.
        """
        first, last = FAMILIES[family]
        counts = self.per_unit(most)[:, 0, first:last]

        return {key: (first + int(counts[row].argmax()), int(counts[row].max())) for key, row in self.rows.items()}


@dataclass(frozen=True)
class Frame:
    """
    The ring of every place, the turns of the inner disc tried (in places of the row) and for every place the
    (turn, window) pairs it lies in, as bits.
    """

    rings: tuple[int, ...]
    turns: tuple[int, ...]
    masks: tuple[int, ...]

    @property
    def size(self) -> int:
        return len(self.turns) * len(WINDOWS)

    def inside(self, turn: int, window: int) -> frozenset[int]:
        bit = 1 << (turn * len(WINDOWS) + window)

        return frozenset(slot for slot, mask in enumerate(self.masks) if mask & bit)


@dataclass(frozen=True)
class Window:
    family: str
    start: float
    width: float

    def shown(self) -> str:
        return f"{self.start:.0f}-{(self.start + self.width) % 360:.0f}"


@dataclass(frozen=True)
class Spelling:
    """
    One reading of a word as letters and the (start, end) of every piece of the wheel in it, by end.
    """

    letters: Word
    edges: tuple[tuple[int, int], ...]


@dataclass(frozen=True)
class Text:
    name: str
    lines: list[Line]
    units: dict[str, dict[str, tuple]]
    spell: Callable[[Word], tuple[Spelling, ...]]

    @property
    def size(self) -> int:
        return sum(len(words) for _, words in self.lines)

    def areas(self, unit: str) -> dict[str, tuple]:
        """
        How far a dealt word may travel: its page, or for the page as the unit the whole text.
        """
        if unit == "page":
            return {locus: () for locus in self.units[unit]}

        return self.units["page"]


@dataclass(frozen=True)
class Draws:
    wheels: int
    texts: int
    inner: int


@dataclass
class Judged:
    rows: dict[tuple, int]
    text: dict[int, np.ndarray] = field(default_factory=dict)
    turn: dict[int, np.ndarray] = field(default_factory=dict)
    gain: dict[int, np.ndarray] = field(default_factory=dict)
    texts: dict[int, np.ndarray] = field(default_factory=dict)
    wheels: dict[int, np.ndarray] = field(default_factory=dict)
    gains: dict[int, np.ndarray] = field(default_factory=dict)


Wheel = tuple[str, ...]
WINDOWS = windows()
FAMILIES = families(WINDOWS)
seam = loaded(HELD_PAIR)

if __name__ == "__main__":
    main()
