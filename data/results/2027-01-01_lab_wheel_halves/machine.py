"""
Is a page written from one half of the drawn wheel, and does `f` against `p` tell which half?

Question: the row of ring 2 has `f` on its ninth place in quarters 1 and 2 (308.55 over 0 to 135.2 degrees) and
`p` in quarters 3 and 4 (135.2 to 308.55). The items of rings 1, 3 and 4 that hold `f` lie only in the half with
`f` (`soefchees`, `defo`, `f`, `ofol`, `ofchey`, `yf`), those that hold `p` only in the half with `p` (`pchchy`,
`opaiin`); that is I392. Theory (fable_astrolab, 1 Jan 2027): the two halves are two sets, the hand writes a page
from one of them, and whether the page writes `p` or `f` tells which. Language B writes `p`, language A writes
`f` three times as often, so pages of B should be written better from the half with `p` than from the half with
`f`, and pages of A the other way round or at least much less so.

Machine (HalfWheel): the wheel is the drawn f57v (box.sources.wheel through box.wheel.envelope; nothing on a
ring is picked by a solver). Writer: a page has a half; a word is 1 to `most` pieces, each a run of signs of one
item of rings 1, 3, 4 whose middle lies in that half (the pieces and the writer are those of the run
para_aperture, imported; the window here is a fixed half, not a free arc). Reader: the half that writes more
words of the page, and for every word its items and runs; what the reader finds the writer writes again
(asserted).
Measure: the lean of a set of words = (words written from the half with `p` minus words written from the half
with `f`) / words. The contrast = lean of language B minus lean of language A (a difference of differences; it
does not depend on the unit). By unit (page, paragraph, section): the mean of the units' leans, and the share of
units whose better half is the one with `p`, B minus A. By page inside one language: the rank correlation of the
page's share of `p` among its words with `p` or `f` with the page's lean.
Circularity, and what judges: on rings 1, 3, 4 the sign `p` stands only in the half with `p` and `f` only in the
half with `f`, so a word with `p` is never written from the other half, and B holds more `p`. Over all words the
contrast would only say I392 again. The judging class is therefore `plain`: words with neither `p` nor `f`. The
classes `p` and `f` are words with that sign, read with a joker: the sign itself is written for free from either
half and no other piece may hold `p` or `f`, so only the rest of the word is judged (theory: the rest of a word
with `f` comes from the half with `f` more than the rest of a word with `p`).
Nulls, all by the same code in one pass (a null is another assignment of pieces to the two halves):
(1) `dealt`: the items dealt among the places of their ring with as many signs (box.wheel.dealt_items, matched);
ends which item lies in which half; (2) `free`: rings 1, 3 and 4 each turned against the row by its own random
angle, the order of items kept; keeps clusters of neighbours on a ring, ends only the boundary lying on the
change of `f` to `p`; (3) `rigid`: rings 1, 3 and 4 turned together by 1 to 67 places of the row, which keeps the
whole wheel and moves only the boundary: the profile over all 68 diameters; (4) `other`: the halves quarters 2+3
against 4+1 on the drawn wheel, with its own dealt wheels.
Language A is outside the lab's rule "Currier B only"; it is here only as the other side of the contrast.
Check (`plant`): the book's pages and words written through a hidden half by language (A from the half with `f`,
B from the half with `p`), the lengths of the pieces of every word as the book has them, at strengths 1.0, 0.5,
0.25 and 0.1 (the share of words taken from the hidden half, the others from the whole wheel); the contrast must
come back above every null and the reader must return the hidden halves. A text with the halves by a coin must
give no contrast. If the planted text at 0.5 does not pass, the verdict is "not judged", not "no".
Redrawing: the measure stands on the middles of items; `redrawn` moves every middle by up to half a place of the
row, 20 times, and reports the range.
Merged: a gallows inside a bench is read as the gallows and the bench (`--bench undone`, the forced cell
gallows-into-bench-after-bench); with `--bench kept` such a word is never written. The a family is spelled by its
glyphs as the envelope does. The text is the prose (kind P) of box.sources in ZL or IT, all pages of language A
and B without f57v itself; `show` reads the clean pages of the lab and his reading of f49v and f58r.
Inscriptions: drawn.
Expected before the run (written 1 Jan 2027 about 09:35 CET, before this machine first read the text): over all words
the contrast of the drawn wheel is above the dealt wheels, because of I392 and the share of `f` in A, and says
nothing new. On the class `plain` it is not above them: three earlier measures saw no difference between the
drawn wheel and dealt ones, the items of the two halves do not differ in shape (f57v-2d-axes), and that B leans
to the half with `p` also holds for a third of dealt wheels; I expect the drawn contrast at or below 20 to 180 of
200 dealt wheels and the boundary `f`/`p` not among the best three of 68 diameters. The rest of words with `p`
against the rest of words with `f` shows no lean either. The planted text passes at 1.0 and 0.5.
Threshold, fixed before the run: the theory stands when the contrast on `plain` (at most 3 pieces, bench undone)
has at most 5 of 200 dealt wheels and at most 5 of 200 freely turned rings at or above it and the drawn boundary
is among the best 3 of 68 diameters, in ZL and in IT. It falls when 20 or more of 200 dealt wheels are at or
above it in either transcription. Between the two the cell stays open.
Added after the first run (1 Jan 2027 09:40 CET; the prediction and the threshold above are untouched): a text
written through halves only is the same language on every page but for the half, so its nulls are ten times
narrower than the book's, where A and B differ in words and any split of any wheel gives a contrast of about
0.1. The check that says what the judgement can see is therefore `plant --into`: the book as it is, with a share
of its words replaced by words written from the hidden half. A coin per page is not a control (an uneven coin
between the languages is a true contrast); `balanced` gives the halves in turn inside each language. `share`
hides the half with `p` under the pages of a language with the larger share of `p`, for the link by page.
`items` is a look without a null: for every inscription of the wheel the share of words of B and of A that the
whole wheel writes and the wheel without that inscription does not.

Run from the repository root: python3 -B data/results/2027-01-01_lab_wheel_halves/machine.py
text --reading zl
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from typing import NamedTuple
from dataclasses import dataclass
from collections import Counter
from collections import defaultdict
from collections.abc import Callable

import numpy as np
from box import sources
from scipy.stats import rankdata
from scipy.sparse import csr_matrix
from box.wheel import envelope
from box.sources import wheel as drawing

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
PARA_APERTURE = LAB.parent / "2027-01-01_lab_para_aperture/machine.py"
WHEEL_PAGE = "f57v"
HIS_PAGES = ("f49v", "f58r")
ANCHOR = "f66r.54"
OPENINGS = "f85r1"
LANGUAGES = ("B", "A")
JOKERS = ("p", "f")
CLASSES = ("all", "plain", "p", "f")
UNITS = ("page", "para", "section")
PIECES = (2, 3)
SHARES = (1.0, 0.5, 0.25, 0.1)
F_HALF = 0
P_HALF = 1
REDRAWINGS = 20
SMALLEST_UNIT = 10
FEWEST_MARKED = 5


def loaded(path: Path):
    spec = importlib.util.spec_from_file_location(path.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    return module


base = loaded(PARA_APERTURE)

Word = tuple[str, ...]
Wheel = tuple[str, ...]


def main() -> None:
    global PIECES
    global SHARES

    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("show", "text", "plant", "items"))
    parser.add_argument("--bench", default="undone", choices=("undone", "kept"))
    parser.add_argument("--reading", default="zl", choices=("zl", "it"), help="the transcription of the book")
    parser.add_argument("--pieces", default="2,3", help="the most pieces a word may have, each judged")
    parser.add_argument("--draws", type=int, default=200, help="draws of the dealt wheels and of the turned rings")
    parser.add_argument("--plants", type=int, default=2, help="planted texts of every strength")
    parser.add_argument("--shares", default="1,0.5,0.25,0.1", help="plant: shares of words from the hidden half")
    parser.add_argument("--brief", action="store_true", help="text: only the judging lines")
    parser.add_argument("--into", action="store_true", help="plant: into the book, the other words stay as written")
    args = parser.parse_args()

    PIECES = tuple(int(most) for most in args.pieces.split(","))
    SHARES = tuple(float(share) for share in args.shares.split(","))
    if args.command == "show":
        show_places(args.bench)
        return

    book = book_text(args.reading, args.bench)
    if args.command == "items":
        show_items(book)
        return

    worlds = all_worlds(args.draws)
    if args.command == "text":
        show_text(book, worlds, args.brief)
    else:
        show_plants(book, worlds, args.plants, args.into)


def show_places(bench: str) -> None:
    """
    The places in the text: what each half of the drawn wheel writes of the anchor line, of the paragraph openings
    of f85r1 and of the four pages read from the scan, and from which items.
    """
    wheel = base.drawn_wheel()
    halves = halves_of(F_AGAINST_P, middles())
    clean = base.clean_text(bench)
    print("drawn wheel, rings 1, 3, 4; items by their middle")
    for half in (P_HALF, F_HALF):
        inside = sorted(slot for slot, side in enumerate(halves) if side == half)
        print(f"  half with {NAMES[half]}: " + " ".join(f"r{RING_OF[slot]}:{wheel[slot]}" for slot in inside))

    near = [
        f"r{RING_OF[slot]}:{wheel[slot]} ({middle:.1f})"
        for slot, middle in enumerate(middles())
        if min(abs((middle - edge + 180) % 360 - 180) for edge in F_AGAINST_P.edges) < base.PLACE / 2
    ]
    print("  middles within half a place of the boundary: " + " ".join(near))

    first_lines = opening_lines(clean)
    for most in PIECES:
        print(f"\na word is at most {most} pieces")
        for locus, words in clean.lines:
            if locus != ANCHOR and locus not in first_lines:
                continue

            taken = words if locus == ANCHOR else words[:1]
            for half in (P_HALF, F_HALF):
                ways = base.read(taken, clean.spell, wheel, inside_of(halves, half), most)
                shown = "  ".join(base.shown_way(word, way, wheel, RINGS_SHOWN) for word, way in zip(taken, ways))
                print(f"  {locus} half {NAMES[half]}: {shown}")

        pages: dict[str, list[Word]] = defaultdict(list)
        for locus, words in clean.lines:
            pages[locus.split(".")[0]] += words

        for page in sources.pages(only=frozenset(HIS_PAGES)):
            name = f"{page.name} (language {page.language}, hand {page.hand}, his reading)"
            pages[name] = [base.signs_of(word.written, bench) for word in page.words()]

        for name, words in pages.items():
            print(f"  {name}: {len(words)} words")
            for half in (P_HALF, F_HALF):
                ways = base.read(words, base.spelled, wheel, inside_of(halves, half), most)
                used = Counter(f"r{RING_OF[slot]}:{wheel[slot]}" for way in ways if way for slot, _, _ in way)
                items = " ".join(f"{item}x{count}" for item, count in used.most_common(12))
                print(f"    half {NAMES[half]} writes {sum(way is not None for way in ways):>3}: {items}")


def show_text(book: Book, worlds: Worlds, brief: bool) -> None:
    counted = Counted(book, worlds)
    print(book.shown())
    print(worlds.shown())
    for most in PIECES:
        print(f"\n== a word is at most {most} pieces ==")
        for kind in ("plain", "all"):
            print(f"class {kind}:")
            show_shares(counted, kind, most)
            show_judged("contrast B - A", counted.contrast(kind, most), worlds)
            if brief:
                continue

            for language in LANGUAGES:
                show_judged(f"lean of {language}", counted.lean(kind, most, counted.of(language=language)), worlds)

            for unit in UNITS:
                show_judged(f"by {unit}: mean lean, B - A", counted.mean_contrast(kind, most, unit), worlds)
                show_judged(f"by {unit}: share of units on p, B - A", counted.vote_contrast(kind, most, unit), worlds)

            for language in LANGUAGES:
                pages, values = counted.rank_link(kind, most, language)
                show_judged(f"pages of {language}: share of p with lean (rho, {pages} pages)", values, worlds)

            for hand in counted.hands():
                rows = counted.of(hand=hand)
                words = int(counted.sizes[kind][rows].sum())
                show_judged(f"lean of hand {hand} ({words} words)", counted.lean(kind, most, rows), worlds)

        print("classes p and f with the joker (the rest of the word):")
        for language in LANGUAGES:
            rows = counted.of(language=language)
            sizes = {kind: int(counted.sizes[kind][rows].sum()) for kind in JOKERS}
            rest = counted.lean("p", most, rows) - counted.lean("f", most, rows)
            show_judged(f"{language}: lean of p words - f words ({sizes['p']} and {sizes['f']})", rest, worlds)
            over = counted.lean("p", most, rows) - counted.lean("plain", most, rows)
            show_judged(f"{language}: lean of p words - plain words", over, worlds)
            under = counted.lean("f", most, rows) - counted.lean("plain", most, rows)
            show_judged(f"{language}: lean of f words - plain words", under, worlds)

        profile = counted.contrast("plain", most)[worlds.family("rigid")]
        print("contrast on plain by the turn of rings 1, 3, 4 together, in places of the row (0 = drawn):")
        print("  " + " ".join(f"{value:+.3f}" for value in profile))

    checked = round_trip(book, counted)
    print(f"round trip: holds for {checked} words written from the better half of their page")


def show_shares(counted: Counted, kind: str, most: int) -> None:
    drawn = counted.worlds.first("drawn")
    whole = counted.worlds.first("whole")
    for language in LANGUAGES:
        rows = counted.of(language=language)
        size = counted.sizes[kind][rows].sum()
        written = counted.written[kind, most][rows].sum(axis=0)
        units = counted.grouped(kind, most, "page", rows)
        better = (units[:, drawn, :].max(axis=1)).sum()
        print(
            f"  {language}: {size} words; written from the half with p {written[drawn, P_HALF] / size:.3f},"
            f" with f {written[drawn, F_HALF] / size:.3f}, from the better half of every page {better / size:.3f},"
            f" from the whole wheel {written[whole, P_HALF] / size:.3f}"
        )
        names = list(dict.fromkeys(place.page for place, taken in zip(counted.rows, rows) if taken))
        lean = units[:, drawn, P_HALF] - units[:, drawn, F_HALF]
        on_f = [f"{name} ({-gap})" for name, gap in zip(names, lean) if gap < 0]
        print(
            f"     pages better from the half with p {(lean > 0).sum()}, level {(lean == 0).sum()},"
            f" better from the half with f {len(on_f)} (by how many words): {' '.join(on_f)}"
        )


def show_judged(name: str, values: np.ndarray, worlds: Worlds) -> None:
    """
    One number on the drawn wheel against every family of nulls: how many of them are at or above it.
    """
    drawn = values[worlds.first("drawn")]
    parts = [f"  {name:<58} {drawn:+.4f}"]
    for family in ("dealt", "free"):
        null = values[worlds.family(family)]
        parts.append(f"{family} {null.mean():+.4f} +- {null.std():.4f}, {(null >= drawn).sum():>3} of {len(null)}")

    rigid = values[worlds.family("rigid")]
    parts.append(f"diameters: place {(rigid > drawn).sum() + 1} of {len(rigid)}, best at {rigid.argmax():+d}")
    other = values[worlds.first("other")]
    null = values[worlds.family("dealt_other")]
    parts.append(f"other split {other:+.4f}, {(np.abs(null) >= abs(other)).sum():>3} of {len(null)} (two-sided)")
    redrawn = values[worlds.family("redrawn")]
    parts.append(f"redrawn {redrawn.min():+.4f} to {redrawn.max():+.4f}")
    print(" | ".join(parts), flush=True)


def show_plants(book: Book, worlds: Worlds, plants: int, into: bool) -> None:
    """
    Planted texts in the shape of the book: the contrast must come back and the reader must return the halves.
    """
    others = "stay as the book has them" if into else "are written from the whole wheel"
    print(f"planted texts in the shape of: {book.shown()}; the words not from the hidden half {others}")
    print(worlds.shown())
    kinds = [(by, share) for by in ("language", "share") for share in SHARES] + [("balanced", 1.0)]
    for by, share in kinds:
        for plant in range(1, plants + 1):
            rng = random.Random(base.SEED + 1000 * plant + int(100 * share))
            planted, hidden = planted_book(book, rng, share, by, into)
            counted = Counted(planted, worlds)
            print(f"\nplant {plant}: halves by {by}, {share:.0%} of the words from the hidden half", flush=True)
            for most in PIECES:
                found = counted.halves_found("all", most, hidden)
                print(f" at most {most} pieces: hidden halves returned for {found[0]} of {found[1]} pages")
                show_judged("plain: contrast B - A", counted.contrast("plain", most), worlds)
                if by != "share":
                    continue

                for language in LANGUAGES:
                    pages, values = counted.rank_link("plain", most, language)
                    show_judged(f"plain: pages of {language}, share of p with lean ({pages})", values, worlds)

            if by == "language" and share == 1.0 and plant == 1:
                print(f" round trip: holds for {round_trip(planted, counted)} words")


def show_items(book: Book) -> None:
    """
    A look without a null: which inscriptions the two languages need. For every inscription of rings 1, 3, 4 the
    share of plain words that the whole wheel writes and the wheel without it (all its copies) does not.
    """
    wheel = base.drawn_wheel()
    halves = halves_of(F_AGAINST_P, middles())
    texts = [text for text in dict.fromkeys(wheel) if any(base.pieces_by_text()[text])]
    worlds = [World("whole", wheel, (1,) * len(wheel))]
    worlds += [World("without", wheel, tuple(int(item != text) for item in wheel)) for text in texts]
    counted = Counted(book, Worlds(tuple(worlds)))
    print(book.shown())
    for most in PIECES:
        needs = {}
        for language in LANGUAGES:
            rows = counted.of(language=language)
            written = counted.written["plain", most][rows].sum(axis=0)[:, 1]
            needs[language] = (written[0] - written[1:]) / counted.sizes["plain"][rows].sum()

        order = np.argsort(needs["A"] - needs["B"])
        print(f"\nat most {most} pieces: share of plain words lost without the inscription, B / A (B - A)")
        for name, picked in (("needed more by B", order[:14]), ("needed more by A", order[::-1][:14])):
            print(f"  {name}:")
            for number in picked:
                slots = [slot for slot, item in enumerate(wheel) if item == texts[number]]
                where = " ".join(f"r{RING_OF[slot]} {middles()[slot]:.0f} {NAMES[halves[slot]]}" for slot in slots)
                print(
                    f"    {texts[number]:<10} {needs['B'][number]:.4f} / {needs['A'][number]:.4f}"
                    f" ({needs['B'][number] - needs['A'][number]:+.4f})  {where}"
                )

        for half in (P_HALF, F_HALF):
            inside = [number for number, text in enumerate(texts) if halves[wheel.index(text)] == half]
            print(
                f"  inscriptions of the half with {NAMES[half]} (by the first copy): summed B - A"
                f" {sum(needs['B'][number] - needs['A'][number] for number in inside):+.4f}"
            )


def round_trip(book: Book, counted: Counted) -> int:
    """
    The reader's half and ways of every page given to the writer must write the same words, as many as counted.

    Raises:
        ValueError: A word the writer writes differently, or a count that differs from the reader's.
    """
    wheel = base.drawn_wheel()
    halves = halves_of(F_AGAINST_P, middles())
    drawn = counted.worlds.first("drawn")
    most = max(PIECES)
    units = counted.grouped("all", most, "page", np.ones(len(counted.rows), dtype=bool))[:, drawn, :]
    names = list(dict.fromkeys(place.page for place in counted.rows))
    pages: dict[str, list[Word]] = defaultdict(list)
    for word, place in zip(book.words, book.where):
        pages[place.page].append(word)

    checked = 0
    for name, count in zip(names, units):
        half = int(count.argmax())
        inside = inside_of(halves, half)
        ways = base.read(pages[name], book.spell, wheel, inside, most)
        back = base.write(ways, wheel, inside)
        for word, letters in zip(pages[name], back):
            if letters is not None and letters not in {spelling.letters for spelling in book.spell(word)}:
                raise ValueError(f"{''.join(word)} is written back as {''.join(letters)}")

        found = sum(way is not None for way in ways)
        if found != count[half]:
            raise ValueError(f"the reader writes {found} words of {name}, the count says {count[half]}")

        checked += found

    return checked


def planted_book(book: Book, rng: random.Random, share: float, by: str, into: bool) -> tuple[Book, dict[str, int]]:
    """
    The book's pages written through a hidden half of the drawn wheel.

    Args:
        book: The text whose shape is kept: pages, paragraphs and for every word the lengths of its pieces.
        rng: The source of the runs and of the ties.
        share: The share of words taken from the hidden half.
        by: `language` hides the half with `f` under pages of A and the half with `p` under pages of B; `share`
            hides the half with `p` under the pages of each language with the larger share of `p`; `balanced`
            gives the halves in turn inside each language.
        into: The other words stay as the book has them; otherwise they are written from the whole wheel.

    Returns:
        The planted text and the hidden half of every page.
    """
    wheel = base.drawn_wheel()
    halves = halves_of(F_AGAINST_P, middles())
    everywhere = frozenset(range(len(wheel)))
    stock = {half: runs_by_length(wheel, inside_of(halves, half)) for half in (F_HALF, P_HALF)}
    stock[None] = runs_by_length(wheel, everywhere)
    whole = base.read(book.words, book.spell, wheel, everywhere, 4)
    hidden = hidden_halves(book, rng, by)
    kept: set[Word] = set()
    words = []
    for word, place, way in zip(book.words, book.where, whole):
        planted = rng.random() < share
        if into and not planted:
            kept.add(word)
            words.append(word)
            continue

        source = stock[hidden[place.page] if planted else None]
        pattern = [end - start for _, start, end in way] if way else [2] * (len(word) // 2) + [1] * (len(word) % 2)
        words.append(tuple(sign for length in pattern for sign in rng.choice(source[min(length, max(source))])))

    def spell(word: Word) -> tuple:
        return base.spelled(word) if word in kept else base.lettered(word)

    return Book(f"planted text, halves by {by}, {share:.0%}", words, book.where, spell), hidden


def hidden_halves(book: Book, rng: random.Random, by: str) -> dict[str, int]:
    """
    The hidden half of every page of the book.
    """
    sizes: dict[str, Counter] = defaultdict(Counter)
    language = {}
    for word, place in zip(book.words, book.where):
        sizes[place.page][class_of(word)] += 1
        language[place.page] = place.language

    if by == "language":
        return {page: int(language[page] == "B") for page in sizes}

    hidden = {}
    for one in LANGUAGES:
        pages = [page for page in sizes if language[page] == one]
        if by == "balanced":
            pages.sort(key=lambda page: -sum(sizes[page].values()))
            hidden.update({page: (number + 1) // 2 % 2 for number, page in enumerate(pages)})
            continue

        marked = [page for page in pages if sizes[page]["p"] + sizes[page]["f"] >= FEWEST_MARKED]
        marked.sort(key=lambda page: (sizes[page]["p"] / (sizes[page]["p"] + sizes[page]["f"]), rng.random()))
        hidden.update({page: int(number >= len(marked) / 2) for number, page in enumerate(marked)})
        hidden.update({page: rng.randrange(2) for page in pages if page not in hidden})

    return hidden


def runs_by_length(wheel: Wheel, inside: frozenset[int]) -> dict[int, list[Word]]:
    found: dict[int, list[Word]] = defaultdict(list)
    for slot in sorted(inside):
        for piece in base.runs_by_text()[wheel[slot]].values():
            found[len(piece)].append(piece)

    return dict(found)


def book_text(reading: str, bench: str) -> Book:
    """
    The prose of languages A and B in one transcription, without the page of the wheel.
    """
    words = []
    where = []
    for page in sources.pages(reading=reading):
        if page.language not in LANGUAGES or page.name == WHEEL_PAGE:
            continue

        for number, paragraph in enumerate(page.paragraphs):
            for line in paragraph:
                for word in line:
                    words.append(base.signs_of(word.written, bench))
                    where.append(Place(page.name, number, page.language, page.hand, page.picture))

    return Book(f"prose of A and B, {reading.upper()}, bench {bench}", words, where, base.spelled)


def all_worlds(draws: int) -> Worlds:
    """
    The drawn wheel with its two halves, and every null as another wheel or another membership of its places.
    """
    wheel = base.drawn_wheel()
    drawn = middles()
    worlds = [World("drawn", wheel, halves_of(F_AGAINST_P, drawn))]
    worlds.append(World("other", wheel, halves_of(OTHER_SPLIT, drawn)))
    worlds.append(World("whole", wheel, (P_HALF,) * len(wheel)))
    for turn in range(base.PLACES):
        turned = [(middle + turn * base.PLACE) % 360 for middle in drawn]
        worlds.append(World("rigid", wheel, halves_of(F_AGAINST_P, turned)))

    for draw in range(1, draws + 1):
        rng = random.Random(base.SEED + draw)
        angle = {ring: rng.uniform(0, 360) for ring in base.RINGS}
        turned = [(middle + angle[ring]) % 360 for middle, ring in zip(drawn, RING_OF)]
        worlds.append(World("free", wheel, halves_of(F_AGAINST_P, turned)))

    for draw in range(1, draws + 1):
        dealt = base.dealt_wheel(random.Random(base.SEED + draw))
        worlds.append(World("dealt", dealt, halves_of(F_AGAINST_P, drawn)))
        worlds.append(World("dealt_other", dealt, halves_of(OTHER_SPLIT, drawn)))

    for draw in range(1, REDRAWINGS + 1):
        rng = random.Random(base.SEED + 77 * draw)
        moved = [(middle + rng.uniform(-base.PLACE / 2, base.PLACE / 2)) % 360 for middle in drawn]
        worlds.append(World("redrawn", wheel, halves_of(F_AGAINST_P, moved)))

    return Worlds(tuple(worlds))


def middles() -> list[float]:
    return [envelope.middle(item.start, item.end) for ring in base.RINGS for item in drawing.glyphs(ring)]


def halves_of(split: Split, angles: list[float]) -> tuple[int, ...]:
    """
    For every place the half its middle lies in: 1 inside the arc of the split, 0 outside.
    """
    return tuple(int((angle - split.start) % 360 < split.width) for angle in angles)


def inside_of(halves: tuple[int, ...], half: int) -> frozenset[int]:
    return frozenset(slot for slot, side in enumerate(halves) if side == half)


def opening_lines(text) -> set[str]:
    """
    The loci of the first lines of the paragraphs of f85r1.
    """
    seen: set[tuple] = set()
    found = set()
    for locus, _ in text.lines:
        key = text.units["para"][locus]
        if key not in seen and key[0] == OPENINGS:
            found.add(locus)

        seen.add(key)

    return found


def class_of(word: Word) -> str:
    marks = {sign for sign in JOKERS if any(sign in unit for unit in word)}
    if not marks:
        return "plain"

    return marks.pop() if len(marks) == 1 else "both"


def reach(spellings: tuple, masks: dict[Word, int], full: int, joker: bool) -> list[int]:
    """
    For k = 0 to the most pieces, the (world, half) pairs that write the word in at most k pieces, as bits.

    Args:
        spellings: The readings of the word with the pieces of the wheel that start at every letter.
        masks: For every piece the (world, half) pairs that hold it.
        full: The mask of all pairs.
        joker: The signs `p` and `f` are written for free from any half, and no other piece may hold them.
    """
    most = max(PIECES)
    found = [0] * (most + 1)
    for spelling in spellings:
        at = [[0] * (len(spelling.letters) + 1) for _ in range(most + 1)]
        at[0][0] = full
        for start, end in spelling.edges:
            piece = spelling.letters[start:end]
            if joker and any(sign in JOKERS for sign in piece):
                if len(piece) == 1:
                    for k in range(most + 1):
                        at[k][end] |= at[k][start]

                continue

            mask = masks.get(piece, 0)
            for k in range(1, most + 1):
                at[k][end] |= at[k - 1][start] & mask

        for k in range(most + 1):
            found[k] |= at[k][-1] | (found[k - 1] if k else 0)

    return found


class Counted:
    """
    A text read in every world: for every paragraph, world and half the words written, by class of word.
    """

    def __init__(self, book: Book, worlds: Worlds) -> None:
        self.worlds = worlds
        self.rows = list(dict.fromkeys(book.where))
        row_of = {place: row for row, place in enumerate(self.rows)}
        index = {word: column for column, word in enumerate(dict.fromkeys(book.words))}
        kinds = [class_of(word) for word in index]
        masks = worlds.piece_masks()
        full = (1 << worlds.bits) - 1
        strict = [reach(book.spell(word), masks, full, False) for word in index]
        joked = [
            reach(book.spell(word), masks, full, True) if kind in JOKERS else found
            for word, kind, found in zip(index, kinds, strict)
        ]
        tables = {
            (name, most): self.table(reached, most)
            for name, reached in (("strict", strict), ("joked", joked))
            for most in PIECES
        }
        self.sizes: dict[str, np.ndarray] = {}
        self.written: dict[tuple[str, int], np.ndarray] = {}
        for kind in CLASSES:
            rows = []
            columns = []
            for word, place in zip(book.words, book.where):
                if kind == "all" or kinds[index[word]] == kind:
                    rows.append(row_of[place])
                    columns.append(index[word])

            shape = (len(self.rows), len(index))
            counts = csr_matrix((np.ones(len(rows), dtype=np.int32), (rows, columns)), shape=shape)
            self.sizes[kind] = np.asarray(counts.sum(axis=1)).ravel()
            for most in PIECES:
                table = tables["joked" if kind in JOKERS else "strict", most]
                self.written[kind, most] = (counts @ table).reshape(len(self.rows), len(worlds.all), 2)

    def table(self, reached: list[list[int]], most: int) -> np.ndarray:
        width = (self.worlds.bits + 7) // 8
        raw = b"".join(found[most].to_bytes(width, "little") for found in reached)
        bits = np.frombuffer(raw, dtype=np.uint8).reshape(len(reached), width)

        return np.unpackbits(bits, axis=1, bitorder="little")[:, : self.worlds.bits]

    def of(self, language: str | None = None, hand: str | None = None) -> np.ndarray:
        return np.array(
            [
                (language is None or place.language == language) and (hand is None or place.hand == hand)
                for place in self.rows
            ]
        )

    def hands(self) -> list[str]:
        return sorted({place.hand for place in self.rows})

    def lean(self, kind: str, most: int, rows: np.ndarray) -> np.ndarray:
        """
        For every world, the words of the rows written from the half with `p` minus from the half with `f`, per
        word.
        """
        written = self.written[kind, most][rows].sum(axis=0)

        return (written[:, P_HALF] - written[:, F_HALF]) / max(self.sizes[kind][rows].sum(), 1)

    def contrast(self, kind: str, most: int) -> np.ndarray:
        return self.lean(kind, most, self.of(language="B")) - self.lean(kind, most, self.of(language="A"))

    def grouped(self, kind: str, most: int, unit: str, rows: np.ndarray) -> np.ndarray:
        """
        The words written summed over the paragraphs of every unit: units x worlds x halves.
        """
        keys = [self.key(place, unit) for place, taken in zip(self.rows, rows) if taken]
        order = {key: number for number, key in enumerate(dict.fromkeys(keys))}
        units = np.zeros((len(order),) + self.written[kind, most].shape[1:], dtype=np.int64)
        np.add.at(units, [order[key] for key in keys], self.written[kind, most][rows])

        return units

    def unit_sizes(self, kind: str, unit: str, rows: np.ndarray) -> np.ndarray:
        keys = [self.key(place, unit) for place, taken in zip(self.rows, rows) if taken]
        order = {key: number for number, key in enumerate(dict.fromkeys(keys))}
        sizes = np.zeros(len(order), dtype=np.int64)
        np.add.at(sizes, [order[key] for key in keys], self.sizes[kind][rows])

        return sizes

    def key(self, place: Place, unit: str) -> tuple:
        if unit == "page":
            return (place.page,)

        if unit == "para":
            return (place.page, place.para)

        return (place.section, place.language)

    def unit_leans(self, kind: str, most: int, unit: str, language: str) -> np.ndarray:
        """
        The lean of every unit of the language with enough words: units x worlds.
        """
        rows = self.of(language=language)
        units = self.grouped(kind, most, unit, rows)
        sizes = self.unit_sizes(kind, unit, rows)
        enough = sizes >= (SMALLEST_UNIT if unit != "section" else 1)

        return (units[enough, :, P_HALF] - units[enough, :, F_HALF]) / sizes[enough, None]

    def mean_contrast(self, kind: str, most: int, unit: str) -> np.ndarray:
        leans = {language: self.unit_leans(kind, most, unit, language) for language in LANGUAGES}

        return leans["B"].mean(axis=0) - leans["A"].mean(axis=0)

    def vote_contrast(self, kind: str, most: int, unit: str) -> np.ndarray:
        """
        The share of units written better from the half with `p` (a tie is half a unit), B minus A.
        """
        votes = {}
        for language in LANGUAGES:
            leans = self.unit_leans(kind, most, unit, language)
            votes[language] = ((leans > 0) + 0.5 * (leans == 0)).mean(axis=0)

        return votes["B"] - votes["A"]

    def rank_link(self, kind: str, most: int, language: str) -> tuple[int, np.ndarray]:
        """
        Over the pages of a language with enough words holding `p` or `f`: the rank correlation of the share of
        `p` among them with the page's lean, for every world.
        """
        rows = self.of(language=language)
        marked = {sign: self.unit_sizes(sign, "page", rows) for sign in JOKERS}
        sizes = self.unit_sizes(kind, "page", rows)
        enough = (marked["p"] + marked["f"] >= FEWEST_MARKED) & (sizes >= SMALLEST_UNIT)
        share = marked["p"][enough] / (marked["p"] + marked["f"])[enough]
        units = self.grouped(kind, most, "page", rows)[enough]
        leans = (units[:, :, P_HALF] - units[:, :, F_HALF]) / sizes[enough, None]
        ranks = rankdata(share)
        ranked = np.apply_along_axis(rankdata, 0, leans)
        centred = ranked - ranked.mean(axis=0)
        spread = np.sqrt((centred**2).sum(axis=0) * ((ranks - ranks.mean()) ** 2).sum())
        rho = ((ranks - ranks.mean())[:, None] * centred).sum(axis=0) / np.where(spread > 0, spread, 1)

        return int(enough.sum()), rho

    def halves_found(self, kind: str, most: int, hidden: dict[str, int]) -> tuple[int, int]:
        drawn = self.worlds.first("drawn")
        units = self.grouped(kind, most, "page", np.ones(len(self.rows), dtype=bool))[:, drawn, :]
        names = list(dict.fromkeys(place.page for place in self.rows))
        found = sum(count[hidden[name]] > count[1 - hidden[name]] for name, count in zip(names, units))

        return found, len(names)


@dataclass(frozen=True)
class Worlds:
    all: tuple[World, ...]

    @property
    def bits(self) -> int:
        return 2 * len(self.all)

    def family(self, name: str) -> np.ndarray:
        return np.array([number for number, world in enumerate(self.all) if world.family == name])

    def first(self, name: str) -> int:
        return int(self.family(name)[0])

    def piece_masks(self) -> dict[Word, int]:
        """
        For every piece of the wheel the (world, half) pairs in which an item holding it lies.
        """
        masks: dict[Word, int] = defaultdict(int)
        for number, world in enumerate(self.all):
            for item, half in zip(world.wheel, world.halves):
                bit = 1 << (2 * number + half)
                for piece in base.pieces_by_text()[item]:
                    masks[piece] |= bit

        return dict(masks)

    def shown(self) -> str:
        sizes = Counter(world.family for world in self.all)

        return "worlds: " + ", ".join(f"{family} {count}" for family, count in sizes.items())


@dataclass(frozen=True)
class World:
    """
    A wheel (the text of the item at every place of rings 1, 3, 4) and the half every place lies in. In the
    family `rigid` the first world is the drawn one (turn 0).
    """

    family: str
    wheel: Wheel
    halves: tuple[int, ...]


@dataclass(frozen=True)
class Split:
    """
    Two halves of the wheel: the arc from `start` of `width` degrees is half 1, the rest half 0.
    """

    start: float
    width: float

    @property
    def edges(self) -> tuple[float, float]:
        return (self.start, (self.start + self.width) % 360)


@dataclass(frozen=True)
class Book:
    name: str
    words: list[Word]
    where: list[Place]
    spell: Callable[[Word], tuple]

    def shown(self) -> str:
        sizes = Counter(place.language for place in self.where)
        pages = Counter(language for _, language in {(place.page, place.language) for place in self.where})

        return f"{self.name}: " + ", ".join(
            f"{language} {sizes[language]} words on {pages[language]} pages" for language in LANGUAGES
        )


class Place(NamedTuple):
    page: str
    para: int
    language: str
    hand: str
    section: str


@dataclass(frozen=True)
class Rings:
    rings: tuple[int, ...]


QUARTERS = drawing.geometry().quarters
F_AGAINST_P = Split(QUARTERS[2], (QUARTERS[0] - QUARTERS[2]) % 360)
OTHER_SPLIT = Split(QUARTERS[1], (QUARTERS[3] - QUARTERS[1]) % 360)
RING_OF = tuple(item.ring for ring in base.RINGS for item in drawing.glyphs(ring))
RINGS_SHOWN = Rings(RING_OF)
NAMES = {P_HALF: "p", F_HALF: "f"}

if __name__ == "__main__":
    main()
