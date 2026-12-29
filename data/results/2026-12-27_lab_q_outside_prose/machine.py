"""
Is `q` missing from every unit that stands outside a prose paragraph?

Anchor: f85r1.19 `okchy okchdy otchedy dam lam`, a line of five words that stands alone, flush right, with three
words in `o` and no `qo`. The run q_counts_neighbours fitted one model and found that labels and lines standing
alone carry far fewer `q` than prose gives. This run checks that claim with another kind of null and on units the
first run never saw: circles of text and blocks of text standing free of the margin.

Machine: RunningMark of the first run. A word in `o` gets `q` in front with a chance; the reader takes it off.

Nulls for a word in `o` / `qo`, each taken from words inside prose (third or later line of a paragraph at the
left margin, not among the first two words after a start or a drawing, not last in its line, seven or more words
before the end of the paragraph):

    the page   share of `q` among such words of the same page (pages with too few are left out)
    the word   share of `q` among such occurrences of the same word anywhere in the language
    both       base of the first run: the same word after the same end of the word before, times the page level

Check: the machine marks the whole text again so that no place is special (the test must stay quiet) and so that
labels, circles and lines standing alone keep a third of their `q` (the test must speak).

Run from the repository root:
    python3 -B data/results/2026-12-27_lab_q_outside_prose/machine.py --reading zl --language B
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import itertools
import statistics
import importlib.util
from pathlib import Path
from collections import Counter
from dataclasses import replace
from dataclasses import dataclass
from collections.abc import Callable

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB))

import harness

FIRST_RUN = Path(__file__).resolve().parents[1] / "2026-12-27_lab_q_counts_neighbours" / "machine.py"
ANCHOR = "f85r1.19"
SEED = 20261227
FAR = 7
MIN_PAGE = 10
MIN_WORD = 5
CHECKS = 20
FITS = 0.025
KEPT = 1 / 3
SHUFFLES = 200
BENCHES = ("ch", "sh")
FRONTS = ("q", "o", "bench", "other")
PAGE = "the page"
WORD = "the word"
BOTH = "both"
MARKED = "with q"
NULLS = (PAGE, WORD, BOTH)
LABEL_GROUPS = {"f66r": "column of f66r", "fRos": "labels of the map"}
OTHER_LABELS = "labels by figures"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl")
    parser.add_argument("--language", default="B")
    args = parser.parse_args()
    rng = random.Random(SEED)
    places = load_places(args.reading, args.language)
    print(f"reading {args.reading}, Currier language {args.language}: {len(places)} words")
    check_both_ways(places, rng)
    show_anchor(args.reading)
    show_lines_alone(places)

    nulls = Nulls(places)
    show_nulls(nulls, places)
    show_sets("Edges inside a prose paragraph (known, counted again)", EDGES, places, nulls)
    show_sets("Units outside a prose paragraph", OUTSIDE, places, nulls)
    show_sets("Circles page by page", circle_pages(places), places, nulls)
    show_lines_with_edges(places, nulls)
    show_marked(places, "circle")
    show_same_page(places)
    show_seam(places, rng)
    check_the_test(places, nulls, rng)


def check_both_ways(places: list[Place], rng: random.Random) -> None:
    writer = first.RunningMark(first.MARK)
    words = [place.spot.word for place in places]
    plain = writer.read(words)
    as_written = [1.0 if word != bare else 0.0 for word, bare in zip(words, plain)]
    assert writer.write(plain, as_written, rng) == words

    coin = [0.5 if bare.startswith(first.OPEN) else 0.0 for bare in plain]
    assert writer.read(writer.write(plain, coin, rng)) == plain
    kept = sum(word.startswith(first.MARK) and word == bare for word, bare in zip(words, plain))
    print(f"round trip: {len(words)} words written and read back; {kept} words in q + another sign left alone")


def show_anchor(reading: str) -> None:
    from box import sources

    for name, pages in (("his reading", sources.pages(kind="P")), (reading, sources.pages(reading=reading, kind="P"))):
        for page in pages:
            if page.name != ANCHOR.split(".")[0]:
                continue

            line = [word.written for paragraph in page.paragraphs for row in paragraph for word in row]
            chosen = [
                word.written
                for paragraph in page.paragraphs
                for row in paragraph
                for word in row
                if word.locus == ANCHOR
            ]
            print(f"anchor {ANCHOR} in {name}: {' '.join(chosen)}   (page of {len(line)} words)")


def show_lines_alone(places: list[Place]) -> None:
    print("\nLines standing alone (flush right Pr, centred Pc, title Pt), words in o / qo in capitals:")
    lines: dict[str, list[Place]] = {}
    for place in places:
        if place.spot.kind == "alone":
            lines.setdefault(place.spot.locus, []).append(place)

    for locus, row in lines.items():
        shown = " ".join(place.spot.word.upper() if place.spot.eligible else place.spot.word for place in row)
        marked = sum(place.spot.marked for place in row if place.spot.eligible)
        opened = sum(place.spot.eligible for place in row)
        print(f"  {locus:<11} {row[0].type}  {marked} of {opened}   {shown}")

    print(f"  {len(lines)} lines")


def show_nulls(nulls: Nulls, places: list[Place]) -> None:
    inside = [place for place in places if is_inside(place) and place.spot.eligible]
    marked = sum(place.spot.marked for place in inside)
    print(f"\nInside prose: {len(inside)} words in o / qo, {marked} with q ({marked / len(inside):.1%})")
    print(f"  pages with a null of their own ({MIN_PAGE} or more such words): {len(nulls.pages)}")
    print(f"  words with a null of their own ({MIN_WORD} or more occurrences): {len(nulls.words)}")
    seen, expected, _, _ = judged(nulls, BOTH, inside)
    print(f"  the null 'both' on these words themselves: expects {expected:.0f}, seen {seen}")


def show_sets(title: str, sets: dict[str, Callable[[Place], bool]], places: list[Place], nulls: Nulls) -> None:
    print(f"\n{title}")
    print(f"  {'':<42} {'words':>5} {'q':>5}  | {'page: n':>7} {'q':>4} {'exp':>6} {'few':>6}", end="")
    print(f" | {'word: exp':>9} {'few':>6} | {'both: exp':>9} {'few':>6} {'many':>6} {'ratio':>6}")
    for name, belongs in sets.items():
        chosen = [place for place in places if place.spot.eligible and belongs(place)]
        if not chosen:
            print(f"  {name:<42} {0:>5}")
            continue

        marked = sum(place.spot.marked for place in chosen)
        covered = [place for place in chosen if place.spot.page in nulls.pages]
        on_page = judged(nulls, PAGE, covered)
        by_word = judged(nulls, WORD, chosen)
        by_both = judged(nulls, BOTH, chosen)
        print(f"  {name:<42} {len(chosen):>5} {marked:>5}  |", end="")
        print(f" {len(covered):>7} {on_page[0]:>4} {on_page[1]:>6.1f} {on_page[2]:>6.3f} |", end="")
        print(f" {by_word[1]:>9.1f} {by_word[2]:>6.3f} |", end="")
        print(f" {by_both[1]:>9.1f} {by_both[2]:>6.3f} {by_both[3]:>6.3f} {marked / by_both[1]:>6.2f}")


def show_lines_with_edges(places: list[Place], nulls: Nulls) -> None:
    """
    What the lines standing alone would carry if their first and their last word lost what the edges of prose lose
    (first word of the second line of a paragraph, last word of a paragraph) and the words between lost nothing.
    """
    eligible = [place for place in places if place.spot.eligible]
    lost = {}
    for name in ("first word of the second line", "last word of a paragraph"):
        seen, expected, _, _ = judged(nulls, BOTH, [place for place in eligible if EDGES[name](place)])
        lost[name] = seen / expected

    chances = []
    lines = [place for place in eligible if is_alone(place)]
    for place in lines:
        chance = nulls.chance(BOTH, place)
        if place.first_in_line:
            chance *= lost["first word of the second line"]
        elif place.to_line_end == 1:
            chance *= lost["last word of a paragraph"]

        chances.append(chance)

    seen = sum(place.spot.marked for place in lines)
    few, _ = first.tails(chances, seen)
    print("\nLines standing alone, if their first and last word lost what the edges of prose lose")
    print(f"  ratios taken from prose: first word {lost['first word of the second line']:.2f}, last word ", end="")
    print(
        f"{lost['last word of a paragraph']:.2f}; expected {sum(chances):.1f}, seen {seen}, chance of so few {few:.3f}"
    )


def show_marked(places: list[Place], kind: str) -> None:
    found = [place for place in places if place.spot.kind == kind and place.spot.marked]
    print(f"\nWords with q in units of the kind '{kind}': {len(found)}")
    for place in found:
        position = f"word {place.spot.since}, {place.spot.left} to the end"
        print(f"  {place.spot.locus:<11} {place.spot.word:<12} after {place.spot.before or '-':<10} {position}")


def show_same_page(places: list[Place]) -> None:
    """
    A circle, a label or a line standing alone against the running text (prose and blocks) of the same page.
    """
    print("\nSame page, different unit: q among words in o / qo; 'chance' = of so few outside when q falls evenly")
    found = same_page(places)
    for page, (seen, outside, rest, running, chance) in found.items():
        print(
            f"  {page:<7} outside {seen:>3} of {outside:<4} running text {rest:>3} of {running:<4} chance {chance:.4f}"
        )

    lower = sum(seen / outside < rest / running for seen, outside, rest, running, _ in found.values())
    print(f"  pages with both: {len(found)}; outside lower on {lower}")


def same_page(places: list[Place]) -> dict[str, tuple[int, int, int, int, float]]:
    counts: Counter = Counter()
    for place in places:
        if place.spot.eligible:
            side = "running" if place.spot.kind == "text" else "outside"
            counts[place.spot.page, side] += 1
            counts[place.spot.page, side, MARKED] += place.spot.marked

    found = {}
    for page in sorted({key[0] for key in counts}):
        outside, running = counts[page, "outside"], counts[page, "running"]
        if min(outside, running) < MIN_PAGE:
            continue

        seen, rest = counts[page, "outside", MARKED], counts[page, "running", MARKED]
        found[page] = (seen, outside, rest, running, fewer_by_chance(seen, outside, seen + rest, outside + running))

    return found


def fewer_by_chance(seen: int, drawn: int, marked: int, total: int) -> float:
    ways = math.comb(total, drawn)
    return sum(math.comb(marked, few) * math.comb(total - marked, drawn - few) for few in range(seen + 1)) / ways


def show_seam(places: list[Place], rng: random.Random) -> None:
    """
    Does the end of the word before still choose the front of a word inside a circle? Bits between the end of the
    word before and the front of the word (q, o, bench, other), against the same words shuffled inside their row.
    Counted on the text as written and as the reader leaves it (q taken off), so that the missing q alone cannot
    make the answer. Prose rows with as many pairs show what the count can see.
    """
    circles = rows_of(places, is_circle)
    if not circles:
        print("\nSeam inside circles: no circles in this language")
        return

    reader = first.RunningMark(first.MARK).read
    views = (("as written", lambda row: row), ("q taken off", reader))
    prose = rows_of(places, is_prose)
    pairs = sum(len(row) - 1 for row in circles)
    print(
        f"\nSeam inside a row: end of the word before -> front of the word, bits against {SHUFFLES} shuffles in the row"
    )
    for name, rows in (("circles of text", circles), ("blocks standing free (Pb)", rows_of(places, is_block))):
        for title, view in views:
            bits, mean, spread = seam_against_shuffle([view(row) for row in rows], rng)
            size = sum(len(row) - 1 for row in rows)
            print(
                f"  {name:<26} {title:<12} {size:>5} pairs  {bits:.4f} vs {mean:.4f} +- {spread:.4f}  z {(bits - mean) / spread:+.1f}"
            )

    for title, view in views:
        scores = []
        for _ in range(CHECKS):
            sample = [view(row) for row in same_size(prose, pairs, rng)]
            bits, mean, spread = seam_against_shuffle(sample, rng)
            scores.append((bits - mean) / spread)

        seen = sum(score >= 2 for score in scores)
        print(
            f"  prose rows with {pairs} pairs      {title:<12} z median {statistics.median(scores):+.1f}, least {min(scores):+.1f}; {seen} of {CHECKS} at +2 or more"
        )

    show_fronts(places)


def show_fronts(places: list[Place]) -> None:
    print("  Front of a word (shares of q, o, bench, other; q and o together):")
    for name, belongs in FRONT_SETS.items():
        fronts = Counter(front_of(place.spot.word) for place in places if belongs(place))
        total = sum(fronts.values())
        if not total:
            continue

        shares = "  ".join(f"{front} {fronts[front] / total:.2f}" for front in FRONTS)
        print(f"    {name:<44} {total:>6} words   {shares}   q+o {(fronts['q'] + fronts['o']) / total:.2f}")


def seam_against_shuffle(rows: list[list[str]], rng: random.Random) -> tuple[float, float, float]:
    shuffled = [seam_bits([rng.sample(row, len(row)) for row in rows]) for _ in range(SHUFFLES)]
    return seam_bits(rows), statistics.mean(shuffled), statistics.pstdev(shuffled)


def seam_bits(rows: list[list[str]]) -> float:
    pairs = Counter((first.end_of(before), front_of(word)) for row in rows for before, word in itertools.pairwise(row))
    total = sum(pairs.values())
    ends: Counter = Counter()
    fronts: Counter = Counter()
    for (end, front), count in pairs.items():
        ends[end] += count
        fronts[front] += count

    return sum(
        count / total * math.log2(count * total / (ends[end] * fronts[front])) for (end, front), count in pairs.items()
    )


def front_of(word: str) -> str:
    if word.startswith(first.MARK):
        return "q"

    if word.startswith(first.OPEN):
        return "o"

    return "bench" if word.startswith(BENCHES) else "other"


def rows_of(places: list[Place], belongs: Callable[[Place], bool]) -> list[list[str]]:
    rows: dict[tuple[str, int], list[str]] = {}
    for place in places:
        if belongs(place):
            rows.setdefault((place.spot.locus, place.piece), []).append(place.spot.word)

    return [row for row in rows.values() if len(row) >= 2]


def same_size(rows: list[list[str]], pairs: int, rng: random.Random) -> list[list[str]]:
    chosen = []
    have = 0
    for row in rng.sample(rows, len(rows)):
        chosen.append(row)
        have += len(row) - 1
        if have >= pairs:
            break

    return chosen


def check_the_test(places: list[Place], nulls: Nulls, rng: random.Random) -> None:
    """
    The writer is the base fitted on the manuscript. It marks every word in o again, once with no special place
    and once with labels, circles and lines alone keeping a third (blocks standing free stay as prose, which is
    what the manuscript shows); the nulls are then taken again from the marked text.
    """
    names = [name for name in OUTSIDE if any(OUTSIDE[name](place) and place.spot.eligible for place in places)]
    in_manuscript = {
        name: sum(place.spot.marked for place in places if place.spot.eligible and OUTSIDE[name](place))
        for name in names
    }
    print(f"\nCheck of the test, {CHECKS} texts each; a set is flagged when 'few' is at most {FITS}")
    for title, kept in (("no place is special", 1.0), (f"labels, circles and lines alone keep {KEPT:.2f} of q", KEPT)):
        flagged: Counter = Counter()
        as_few: Counter = Counter()
        on_page: Counter = Counter()
        for _ in range(CHECKS):
            planted = marked_again(places, nulls, kept, rng)
            again = Nulls(planted)
            for page, found in same_page(planted).items():
                on_page[page] += found[-1] <= FITS

            for name in names:
                chosen = [place for place in planted if place.spot.eligible and OUTSIDE[name](place)]
                seen = sum(place.spot.marked for place in chosen)
                as_few[name] += seen <= in_manuscript[name]
                for null in NULLS:
                    used = [place for place in chosen if place.spot.page in again.pages] if null == PAGE else chosen
                    flagged[name, null] += bool(used) and judged(again, null, used)[2] <= FITS

        print(f"  Text where {title}: flagged by page / word / both; as few q as the manuscript")
        for name in names:
            marks = " / ".join(f"{flagged[name, null]:>2}" for null in NULLS)
            print(f"    {name:<42} {marks}   {as_few[name]:>2} of {CHECKS}   (manuscript {in_manuscript[name]})")

        pages = "  ".join(f"{page} {on_page[page]}" for page in same_page(places))
        print(f"    same page, different unit, flagged of {CHECKS}: {pages}")


def marked_again(places: list[Place], nulls: Nulls, kept: float, rng: random.Random) -> list[Place]:
    writer = first.RunningMark(first.MARK)
    chances = []
    for place in places:
        chance = nulls.base.chance(place.spot) if place.spot.eligible else 0.0
        chances.append(chance * kept if is_thinned(place) else chance)

    plain = [place.spot.plain if place.spot.eligible else place.spot.word for place in places]
    written = writer.write(plain, chances, rng)
    return [replace(place, spot=replace(place.spot, word=word)) for place, word in zip(places, written)]


def judged(nulls: Nulls, null: str, chosen: list[Place]) -> tuple[int, float, float, float]:
    chances = [nulls.chance(null, place) for place in chosen]
    seen = sum(place.spot.marked for place in chosen)
    few, many = first.tails(chances, seen)
    return seen, sum(chances), few, many


def circle_pages(places: list[Place]) -> dict[str, Callable[[Place], bool]]:
    pages = sorted({place.spot.page for place in places if place.spot.kind == "circle"})
    return {
        f"circles of {page}": (lambda place, page=page: is_circle(place) and place.spot.page == page) for page in pages
    }


def is_prose(place: Place) -> bool:
    return place.spot.kind == "text" and place.type == "P0"


def is_inside(place: Place) -> bool:
    return (
        is_prose(place)
        and place.line >= 3
        and place.spot.since >= 3
        and place.to_line_end >= 2
        and place.spot.left >= FAR
    )


def is_thinned(place: Place) -> bool:
    return place.spot.kind in ("alone", "label", "circle")


def is_alone(place: Place) -> bool:
    return place.spot.kind == "alone"


def is_circle(place: Place) -> bool:
    return place.spot.kind == "circle"


def is_block(place: Place) -> bool:
    return place.spot.kind == "text" and place.type == "Pb"


def has_both_neighbours(place: Place) -> bool:
    return place.spot.since >= 2 and place.to_line_end >= 2


def in_group(group: str) -> Callable[[Place], bool]:
    return lambda place: place.spot.kind == "label" and place.spot.group == group


EDGES: dict[str, Callable[[Place], bool]] = {
    "last word of a paragraph": lambda place: is_prose(place) and place.spot.left == 1,
    "last word of a line, paragraph goes on": lambda place: (
        is_prose(place) and place.to_line_end == 1 and place.spot.left > 1 and place.spot.since >= 3
    ),
    "first word of a paragraph": lambda place: is_prose(place) and place.line == 1 and place.first_in_line,
    "first word of the second line": lambda place: is_prose(place) and place.line == 2 and place.first_in_line,
    "first word of a third or later line": lambda place: is_prose(place) and place.line >= 3 and place.first_in_line,
    "first word after a drawing": lambda place: is_prose(place) and place.piece >= 1 and place.spot.since == 1,
    "second word after a drawing": lambda place: is_prose(place) and place.piece >= 1 and place.spot.since == 2,
}

OUTSIDE: dict[str, Callable[[Place], bool]] = {
    "lines standing alone": is_alone,
    "  their first word": lambda place: is_alone(place) and place.first_in_line,
    "  their last word": lambda place: is_alone(place) and place.to_line_end == 1,
    "  the words between": lambda place: is_alone(place) and not place.first_in_line and place.to_line_end >= 2,
    OTHER_LABELS: in_group(OTHER_LABELS),
    "labels of the map": in_group("labels of the map"),
    "column of f66r": in_group("column of f66r"),
    "circles of text": is_circle,
    "  their words with a word on both sides": lambda place: is_circle(place) and has_both_neighbours(place),
    "blocks standing free (Pb)": is_block,
    "  their words far from every edge": lambda place: (
        is_block(place)
        and place.line >= 3
        and place.spot.since >= 3
        and place.to_line_end >= 2
        and place.spot.left >= FAR
    ),
    "lines not at the left margin (P1)": lambda place: place.spot.kind == "text" and place.type == "P1",
}


def after(kind: Callable[[Place], bool], in_y: bool) -> Callable[[Place], bool]:
    return lambda place: kind(place) and bool(place.spot.before) and (first.end_of(place.spot.before) == "y") == in_y


FRONT_SETS: dict[str, Callable[[Place], bool]] = {
    "circles, after a word in -y": after(is_circle, True),
    "circles, after another end": after(is_circle, False),
    "prose, after a word in -y": after(is_prose, True),
    "prose, after another end": after(is_prose, False),
    "blocks standing free, after a word in -y": after(is_block, True),
    "blocks standing free, after another end": after(is_block, False),
    "labels, first word": lambda place: place.spot.kind == "label" and not place.spot.before,
    "lines standing alone, all words": is_alone,
    "prose, first word after a drawing": lambda place: is_prose(place) and place.piece >= 1 and place.spot.since == 1,
    "prose, first word of the second line": lambda place: is_prose(place) and place.line == 2 and place.first_in_line,
    "prose, first word of a third or later line": lambda place: (
        is_prose(place) and place.line >= 3 and place.first_in_line
    ),
}


def load_places(reading: str, language: str) -> list[Place]:
    harness.attach_voynich_box()
    from box import sources

    places = []
    for page in sources.pages(reading=reading, kind="P"):
        if page.language == language:
            places.extend(text_places(page))

    for page in sources.pages(reading=reading, kind="L"):
        if page.language == language:
            places.extend(row_places(page, "label", LABEL_GROUPS.get(page.name, OTHER_LABELS)))

    for page in sources.pages(reading=reading, kind="C"):
        if page.language == language:
            places.extend(row_places(page, "circle", page.name))

    return places


def text_places(page) -> list[Place]:
    places = []
    for paragraph in page.paragraphs:
        lines = [[word for word in line if first.is_word(word)] for line in paragraph]
        for alone, unit in first.units_of([line for line in lines if line]):
            total = sum(len(line) for line in unit)
            passed = 0
            for number, line in enumerate(unit, start=1):
                in_line = 0
                for piece_number, piece in enumerate(first.pieces_of(line)):
                    for index, word in enumerate(piece):
                        before = piece[index - 1].written if index else ""
                        kind = "alone" if alone else "text"
                        spot = first.Spot(
                            word.written, before, page.name, kind, None, index + 1, total - passed, word.locus, ""
                        )
                        places.append(Place(spot, word.locus_type, number, piece_number, len(line) - in_line))
                        passed += 1
                        in_line += 1

    return places


def row_places(page, kind: str, group: str) -> list[Place]:
    """
    A label or a circle: every line of the transcription is a unit of its own.
    """
    places = []
    for paragraph in page.paragraphs:
        for line in paragraph:
            words = [word for word in line if first.is_word(word)]
            for index, word in enumerate(words):
                before = words[index - 1].written if index else ""
                left = len(words) - index
                spot = first.Spot(word.written, before, page.name, kind, None, index + 1, left, word.locus, group)
                places.append(Place(spot, word.locus_type, 1, 0, left))

    return places


def loaded_first_run():
    spec = importlib.util.spec_from_file_location("q_counts_neighbours", FIRST_RUN)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


first = loaded_first_run()


class Nulls:
    """
    Three chances of `q` for a word in `o`, all from words inside prose.
    """

    def __init__(self, places: list[Place]) -> None:
        inside = [place for place in places if is_inside(place) and place.spot.eligible]
        self.overall = sum(place.spot.marked for place in inside) / len(inside)
        self.pages = shares(inside, lambda place: place.spot.page, MIN_PAGE)
        self.words = shares(inside, lambda place: place.spot.plain, MIN_WORD)
        self.shapes = shares(inside, shape_of, MIN_WORD)
        self.base = first.Base([place.spot for place in inside])

    def chance(self, null: str, place: Place) -> float:
        if null == PAGE:
            return self.pages[place.spot.page]

        if null == WORD:
            return self.words.get(place.spot.plain, self.shapes.get(shape_of(place), self.overall))

        return self.base.chance(place.spot)


def shares(places: list[Place], key: Callable[[Place], object], least: int) -> dict:
    marked: Counter = Counter()
    total: Counter = Counter()
    for place in places:
        marked[key(place)] += place.spot.marked
        total[key(place)] += 1

    return {name: marked[name] / count for name, count in total.items() if count >= least}


def shape_of(place: Place) -> tuple[str, str]:
    found = first.CORE.search(place.spot.plain)
    return (found.group() if found else "", place.spot.plain[-1])


@dataclass(frozen=True)
class Place:
    spot: first.Spot
    type: str
    line: int
    piece: int
    to_line_end: int

    @property
    def first_in_line(self) -> bool:
        return self.piece == 0 and self.spot.since == 1


if __name__ == "__main__":
    main()
