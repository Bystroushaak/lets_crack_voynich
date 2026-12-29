"""
Does the start of a line set which front a body takes in that line?

Anchor (clean reading): f66r.51 `okal okedy qokeedy qokal okedy`: inside one line `kedy` keeps its `o` and `kal`
changes it. `near_or_shared` found that a line ties the front to the body and that the tie ends at the line break;
`line_setting_or_copy` found no tie between the fronts of different bodies. A setting that the reader can see has
to stand somewhere on the page, and the one place a line owns is its start (RemoteFox, 13 Dec 2026, translated:
"I once suspected that at the start of a sentence / line there is always a sign that sets something"). Then two
lines that start alike share the setting and a body takes the same front in both; lines that start differently
do not.

Machine `SetAtStart`: the first word of the line is written out; every later word is a body with its front (cut
before the first gallows or bench), and the front is either written out or left to a table (start of the line,
body) -> front. `write(*read(x)) == x` on every line.

Starts (axes): `sign` first sign of the line, `front` what stands before the first gallows or bench of the first
word, `high` the first gallows or bench of the first word, `end` the last sign of the line, `above` the first sign
of the line above (a start the line does not own). The eight most frequent values, the rest merged.

Counted words: every word with a word before it in its line and with a gallows or bench; lines of paragraphs
without the first line. Three counts, each against the same text with the starts dealt among the lines of the
page (second lines of paragraphs among themselves), so every word, seam, line and copy inside a line stays:
- machine: the table learnt on every other page reads the fronts of the pages between (both ways); fronts read
  right above a table that knows only the body;
- pairs: two words with the same body in different lines of one page; pairs with the same front above the deal
  (fronts dealt among the words with the same body after the same last sign on the same page), per 100 pairs, in
  lines that start alike minus lines that start differently (`gap`); the same for pairs of different bodies and
  the difference of the two gaps (a level of fronts that goes with the start lifts both);
- book: one table for the whole language; G of the three-way table body x start x front against the fit without
  the three-way term (iterative proportional fitting), and G of start x front alone (the level).

Plants on a dealt text, judged the same way with the start `sign`: plain; `set by start` (a table for the book or
one per page, every word takes its front from it with a share); `copy in the line` (the line has one front for a
body, no table); `level by start` (the start names one front that every word whose body can take it takes with a
share).

Run from the repository root, one reading and one part at a time:
timeout -s KILL 90 python3 -B data/results/2026-12-26_lab_set_at_line_start/machine.py --reading zl --part text
(`--reading it`; `--part plants`; `--language A`)
"""

from __future__ import annotations

import re
import sys
import random
import argparse
from pathlib import Path
from itertools import combinations
from collections import Counter
from dataclasses import dataclass

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

HIGH = re.compile(r"c[ktpf]h|ch|sh|[ktpf]")
UNIT = re.compile(r"c[ktpf]h|ch|sh|.")
SAME = "="
REST = "other"
CLEAN = ("f85r1", "f66r")
KEPT = 8
KINDS = 6
MEET = 40
FREQUENT = 10
ROUNDS = 15
DEALS = 200
STEP = 20
TURNS = 200
TAIL = 2
PLANTS = 6
OTHER_PAIRS = 150_000
SET_SHARES = (0.2, 0.3, 0.45)
PAGE_SHARES = (0.3, 0.45)
COPY_SHARE = 0.3
LEVEL_SHARE = 0.15
MIN_LINES = 100
SHOWN_AXES = ("sign", "front")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--language", default="B", choices=("A", "B"))
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--part", default="text", choices=("text", "plants"))
    args = parser.parse_args()

    rows = body_rows(args.language, args.reading)
    layout = layout_of(rows)
    draws = numpy.random.default_rng(26)
    label = f"Currier {args.language} {args.reading.upper()}"
    if args.part == "plants":
        show_plants(layout, label, draws)
        return

    show_anchors()
    check_both_ways(rows)
    report(layout, label, draws)


def show_anchors() -> None:
    """
    On the clean pages: for every body that comes four times or more, its fronts by the first sign of the line.
    """
    for folio in CLEAN:
        by_body: dict[str, dict[str, list[str]]] = {}
        for line in harness.load_clean(folio):
            words = [str(word) for word in line.words if str(word).isalpha()]
            if len(words) < 2:
                continue

            for word in words[1:]:
                front, body = before_high(word)
                if HIGH.search(body):
                    by_body.setdefault(body, {}).setdefault(first_unit(words[0]), []).append(front or "-")

        for body, starts in sorted(by_body.items(), key=lambda item: -sum(len(fronts) for fronts in item[1].values())):
            if sum(len(fronts) for fronts in starts.values()) < 4:
                continue

            shown = " | ".join(f"{start}: {' '.join(fronts)}" for start, fronts in sorted(starts.items()))
            print(f"{folio:6s} {body:10s} {shown}")


def check_both_ways(rows: list[Row]) -> None:
    counts: dict[tuple[str, str], Counter] = {}
    for row in rows:
        for word in row.words[1:]:
            front, body = before_high(word)
            counts.setdefault((first_unit(row.words[0]), body), Counter())[front] += 1

    machine = SetAtStart(before_high, first_unit, {key: fronts.most_common(1)[0][0] for key, fronts in counts.items()})
    marks = 0
    for row in rows:
        first, message = machine.read(row.words)
        assert machine.write(first, message) == row.words
        marks += sum(front == SAME for front, _ in message)

    print(f"\nboth ways: SetAtStart {len(rows)}/{len(rows)} lines, {marks} fronts left to the table of the text itself")


def report(layout: Layout, label: str, draws: numpy.random.Generator) -> None:
    above = pair_sums(layout, layout.fronts, draws)
    print(
        f"\n== {label}: {len(layout.pages)} lines, {len(layout.fronts)} counted words;"
        f" same body in the line, two or more apart: {len(above['line'])} pairs,"
        f" {100 * above['line'].mean():+.2f} per 100 pairs above the deal"
    )
    for axis, labels in layout.labels.items():
        found = judged(layout, layout.fronts, labels, above, draws)
        values = Counter(layout.label_names[axis][value] for value in labels.tolist())
        print(f"\n  start `{axis}`: " + ", ".join(f"{name} {count}" for name, count in values.most_common()))
        print(f"    machine, fronts read right above the body table: {found.machine.shown(1, 1)}")
        print(
            f"    pairs on the page, same body: alike {100 * found.alike:+.2f} per 100 ({found.pairs_alike} pairs),"
            f" differently {100 * found.unlike:+.2f} ({found.pairs_unlike}); gap {found.gap.shown(100, 2)}"
        )
        print(f"    pairs in one paragraph, same body: gap {found.paragraph.shown(100, 2)}")
        print(f"    pairs on the page, other body: gap {found.other.shown(100, 2)}")
        print(f"    same body minus other body: {found.body.shown(100, 2)}")
        print(f"    book table, body x start x front: G {found.three.shown(1, 1)}")
        print(f"    level, start x front: G {found.level.shown(1, 1)}")
        if axis in SHOWN_AXES:
            show_sections(layout, labels, above, draws)


def show_sections(layout: Layout, labels: numpy.ndarray, above: dict, draws: numpy.random.Generator) -> None:
    both = with_turned(labels, layout.strata, draws)
    first, second = layout.pair_lines["page"]
    for section in sorted(set(layout.sections)):
        inside = numpy.array([name == section for name in layout.sections])
        if inside.sum() < MIN_LINES:
            continue

        mask = inside[first]
        gap = Turned.of(gaps_of(both, first[mask], second[mask], above["page"][mask])[0])
        print(
            f"    section {section or '-'} ({int(inside.sum())} lines, {int(mask.sum())} pairs): gap {gap.shown(100, 2)}"
        )


def show_plants(layout: Layout, label: str, draws: numpy.random.Generator) -> None:
    rng = random.Random(26)
    labels = layout.labels["sign"]
    hands = [("plain dealt text", lambda base: base)]
    for share in SET_SHARES:
        hands.append(
            (
                f"set by start, book {share}",
                lambda base, share=share: set_by_start(layout, base, labels, False, share, rng),
            )
        )
    for share in PAGE_SHARES:
        hands.append(
            (
                f"set by start, page {share}",
                lambda base, share=share: set_by_start(layout, base, labels, True, share, rng),
            )
        )
    hands.append((f"copy in the line {COPY_SHARE}", lambda base: copied_in_line(layout, base, COPY_SHARE, rng)))
    hands.append((f"level by start {LEVEL_SHARE}", lambda base: level_by_start(layout, base, labels, LEVEL_SHARE, rng)))

    bases = [dealt_fronts(layout.cells, layout.fronts, 1, draws)[0] for _ in range(PLANTS)]
    print(
        f"== {label}, plants with the start `sign`, {PLANTS} texts each (seen = at most {TAIL} of {TURNS} turns as high)"
    )
    print(
        f"  {'hand':28s} {'in line':>8s} {'alike':>7s} {'differ':>7s} {'machine':>8s}"
        f"   seen: machine  gap  body  three-way  level"
    )
    for name, hand in hands:
        texts = []
        for base in bases:
            fronts = hand(base)
            above = pair_sums(layout, fronts, draws)
            texts.append((100 * above["line"].mean(), judged(layout, fronts, labels, above, draws)))

        seen = [
            sum(getattr(found, kind).high <= TAIL for _, found in texts)
            for kind in ("machine", "gap", "body", "three", "level")
        ]
        print(
            f"  {name:28s} {numpy.mean([line for line, _ in texts]):+8.2f}"
            f" {numpy.mean([100 * found.alike for _, found in texts]):+7.2f}"
            f" {numpy.mean([100 * found.unlike for _, found in texts]):+7.2f}"
            f" {numpy.mean([found.machine.value - found.machine.mean for _, found in texts]):+8.1f}"
            f"         {seen[0]}/{PLANTS}    {seen[1]}/{PLANTS}   {seen[2]}/{PLANTS}      {seen[3]}/{PLANTS}        {seen[4]}/{PLANTS}"
        )


def judged(
    layout: Layout, fronts: numpy.ndarray, labels: numpy.ndarray, above: dict, draws: numpy.random.Generator
) -> Found:
    both = with_turned(labels, layout.strata, draws)
    first, second = layout.pair_lines["page"]
    gap, alike, unlike, pairs_alike = gaps_of(both, first, second, above["page"])
    near = layout.same_paragraph
    paragraph = gaps_of(both, first[near], second[near], above["page"][near])[0]
    other = gaps_of(both, *layout.pair_lines["other"], above["other"])[0]
    three, level = book_tables(layout, fronts, both)

    return Found(
        machine=Turned.of(saved_by_start(layout, fronts, both)),
        gap=Turned.of(gap),
        paragraph=Turned.of(paragraph),
        other=Turned.of(other),
        body=Turned.of(gap - other),
        three=Turned.of(three),
        level=Turned.of(level),
        alike=float(alike[0]),
        unlike=float(unlike[0]),
        pairs_alike=int(pairs_alike[0]),
        pairs_unlike=len(first) - int(pairs_alike[0]),
    )


def with_turned(labels: numpy.ndarray, strata: numpy.ndarray, draws: numpy.random.Generator) -> numpy.ndarray:
    """
    The starts as they stand (row 0) and `TURNS` times dealt among the lines of the same stratum.
    """
    order = numpy.argsort(strata, kind="stable")
    inside = numpy.argsort(strata[order][None, :] + draws.random((TURNS, len(order))), axis=1)
    turned = numpy.empty((TURNS, len(order)), dtype=labels.dtype)
    turned[:, order] = labels[order][inside]

    return numpy.vstack([labels[None, :], turned])


def gaps_of(both: numpy.ndarray, first: numpy.ndarray, second: numpy.ndarray, above: numpy.ndarray) -> tuple:
    """
    For every labelling: pairs above the deal per pair in lines that start alike, in lines that start differently,
    and their difference.
    """
    total = above.sum()
    alike = numpy.zeros(len(both))
    unlike = numpy.zeros(len(both))
    pairs = numpy.zeros(len(both))
    for number, labels in enumerate(both):
        same = labels[first] == labels[second]
        count = int(same.sum())
        inside = float(above[same].sum())
        pairs[number] = count
        alike[number] = inside / count if count else 0.0
        unlike[number] = (total - inside) / (len(first) - count) if len(first) > count else 0.0

    return alike - unlike, alike, unlike, pairs


def pair_sums(layout: Layout, fronts: numpy.ndarray, draws: numpy.random.Generator) -> dict[str, numpy.ndarray]:
    """
    For every pair: same front (1 or 0) minus the share of deals in which the pair has the same front.
    """
    dealt = dealt_fronts(layout.cells, fronts, DEALS, draws)
    out = {}
    for name, (first, second) in layout.pairs.items():
        expected = numpy.zeros(len(first))
        for start in range(0, DEALS, STEP):
            part = dealt[start : start + STEP]
            expected += (part[:, first] == part[:, second]).sum(axis=0)

        out[name] = (fronts[first] == fronts[second]) - expected / DEALS

    return out


def dealt_fronts(
    cells: numpy.ndarray, fronts: numpy.ndarray, count: int, draws: numpy.random.Generator
) -> numpy.ndarray:
    """
    Fronts dealt inside their cells: `count` texts at once, every body stays where it is.
    """
    order = numpy.argsort(cells, kind="stable")
    inside = numpy.argsort(cells[order][None, :] + draws.random((count, len(order))), axis=1)
    out = numpy.empty((count, len(order)), dtype=fronts.dtype)
    out[:, order] = fronts[order][inside]

    return out


def book_tables(layout: Layout, fronts: numpy.ndarray, both: numpy.ndarray) -> tuple[numpy.ndarray, numpy.ndarray]:
    """
    For every labelling the G of body x start x front against the fit without the three-way term, and the G of
    start x front alone. Bodies that come `MEET` times or more; fronts as the most frequent ones and the rest.
    """
    tokens = layout.common
    frequent = numpy.argsort(-numpy.bincount(fronts[tokens]))[: KINDS - 1]
    kind_of = numpy.full(int(fronts.max()) + 1, KINDS - 1)
    kind_of[frequent] = numpy.arange(len(frequent))
    kinds = kind_of[fronts[tokens]]
    bodies = layout.common_bodies
    starts = int(both.max()) + 1
    size = (int(bodies.max()) + 1) * starts * KINDS
    index = (bodies[None, :] * starts + both[:, layout.lines[tokens]]) * KINDS + kinds[None, :]
    index = index + numpy.arange(len(both))[:, None] * size
    tables = numpy.bincount(index.ravel(), minlength=len(both) * size).astype(float)
    tables = tables.reshape(len(both), -1, starts, KINDS)

    fitted = numpy.ones_like(tables)
    for _ in range(ROUNDS):
        for axis in (3, 2, 1):
            target = tables.sum(axis=axis, keepdims=True)
            now = fitted.sum(axis=axis, keepdims=True)
            fitted *= numpy.divide(target, now, out=numpy.zeros_like(target), where=now > 0)

    flat = tables.sum(axis=1)
    independent = (
        flat.sum(axis=2, keepdims=True) * flat.sum(axis=1, keepdims=True) / flat.sum(axis=(1, 2), keepdims=True)
    )

    return g_of(tables, fitted), g_of(flat, independent)


def g_of(seen: numpy.ndarray, fitted: numpy.ndarray) -> numpy.ndarray:
    filled = (seen > 0) & (fitted > 0)
    ratio = numpy.divide(seen, fitted, out=numpy.ones_like(seen), where=filled)

    return 2 * (seen * numpy.log(ratio)).reshape(len(seen), -1).sum(axis=1)


def saved_by_start(layout: Layout, fronts: numpy.ndarray, both: numpy.ndarray) -> numpy.ndarray:
    """
    For every labelling: the table (start, body) -> front learnt on one half of the pages reads the other half
    (both ways); fronts read right minus fronts read right by the table that knows only the body.
    """
    tokens = layout.usual
    bodies = layout.usual_bodies
    written = fronts[tokens]
    many = int(fronts.max()) + 1
    starts = int(both.max()) + 1
    count = int(bodies.max()) + 1
    learnt_on = layout.odd[layout.lines[tokens]]
    out = numpy.zeros(len(both))
    for learn in (learnt_on, ~learnt_on):
        plain = numpy.bincount(bodies[learn] * many + written[learn], minlength=count * many).reshape(count, many)
        plain_guess = numpy.where(plain.sum(axis=1) > 0, plain.argmax(axis=1), -1)
        by_body = int((plain_guess[bodies[~learn]] == written[~learn]).sum())
        for number, labels in enumerate(both):
            keys = bodies * starts + labels[layout.lines[tokens]]
            table = numpy.bincount(keys[learn] * many + written[learn], minlength=count * starts * many)
            table = table.reshape(count * starts, many)
            guess = numpy.where(table.sum(axis=1) > 0, table.argmax(axis=1), plain_guess.repeat(starts))
            out[number] += int((guess[keys[~learn]] == written[~learn]).sum()) - by_body

    return out


def set_by_start(
    layout: Layout, base: numpy.ndarray, labels: numpy.ndarray, by_page: bool, share: float, rng: random.Random
) -> numpy.ndarray:
    """
    A text where a table (start of the line, body) -> front, one for the book or one per page, gives the front of
    every word with the given share. The table takes for every body one of the fronts the body takes in the text.
    """
    fronts = base.copy()
    table: dict[tuple, int] = {}
    for token in range(len(fronts)):
        line = layout.lines[token]
        key = (labels[line], layout.bodies[token], layout.pages[line] if by_page else -1)
        if key not in table:
            table[key] = rng.choice(layout.options[layout.bodies[token]])

        if rng.random() < share:
            fronts[token] = table[key]

    return fronts


def copied_in_line(layout: Layout, base: numpy.ndarray, share: float, rng: random.Random) -> numpy.ndarray:
    """
    A text where the line has one front for a body (the front of one of its words with that body) and every word
    of the line with that body takes it with the given share. No table and nothing that another line could share.
    """
    fronts = base.copy()
    for members in layout.in_line:
        favourite = base[rng.choice(members)]
        for member in members:
            if rng.random() < share:
                fronts[member] = favourite

    return fronts


def level_by_start(
    layout: Layout, base: numpy.ndarray, labels: numpy.ndarray, share: float, rng: random.Random
) -> numpy.ndarray:
    """
    A text where the start of the line names one front for all words, and every word whose body takes that front
    somewhere in the text takes it with the given share, whatever its body.
    """
    fronts = base.copy()
    named = {label: int(rng.choice(base.tolist())) for label in sorted(set(labels.tolist()))}
    can_take = [set(options) for options in layout.options]
    for token in range(len(fronts)):
        favourite = named[int(labels[layout.lines[token]])]
        if favourite in can_take[layout.bodies[token]] and rng.random() < share:
            fronts[token] = favourite

    return fronts


def layout_of(rows: list[Row]) -> Layout:
    """
    The counted words as arrays, the lines with their starts, and the pairs of words by body and line.
    """
    names: dict[str, int] = {}
    body_ids: dict[str, int] = {}
    cell_ids: dict[tuple, int] = {}
    page_ids: dict[str, int] = {}
    fronts, cells, bodies, lines, places = [], [], [], [], []
    on_page: dict[tuple[int, int], list[int]] = {}
    for number, row in enumerate(rows):
        page = page_ids.setdefault(row.page, len(page_ids))
        for place in range(1, len(row.words)):
            front, body = before_high(row.words[place])
            if not HIGH.search(body):
                continue

            body_id = body_ids.setdefault(body, len(body_ids))
            on_page.setdefault((page, body_id), []).append(len(fronts))
            fronts.append(names.setdefault(front, len(names)))
            bodies.append(body_id)
            cells.append(cell_ids.setdefault((body, row.words[place - 1][-1], row.page), len(cell_ids)))
            lines.append(number)
            places.append(place)

    pairs = {"page": ([], []), "line": ([], [])}
    in_line: dict[tuple[int, int], list[int]] = {}
    for (_, body_id), members in on_page.items():
        for member in members:
            in_line.setdefault((lines[member], body_id), []).append(member)

        for first, second in combinations(members, 2):
            if lines[first] != lines[second]:
                pairs["page"][0].append(first)
                pairs["page"][1].append(second)
            elif places[second] - places[first] > 1:
                pairs["line"][0].append(first)
                pairs["line"][1].append(second)

    fronts, cells, bodies, lines = (numpy.array(values) for values in (fronts, cells, bodies, lines))
    pages = numpy.array([page_ids[row.page] for row in rows])
    pairs = {
        name: (numpy.array(first, dtype=int), numpy.array(second, dtype=int)) for name, (first, second) in pairs.items()
    }
    pairs["other"] = other_bodies(bodies, lines, pages)
    paragraphs = numpy.array([row.paragraph for row in rows])
    first, second = pairs["page"]
    options: list[list[int]] = [[] for _ in body_ids]
    for front, body in zip(fronts.tolist(), bodies.tolist()):
        options[body].append(front)

    seen = numpy.bincount(bodies)
    common = numpy.flatnonzero(seen[bodies] >= MEET)
    usual = numpy.flatnonzero(seen[bodies] >= FREQUENT)
    labels, label_names = {}, {}
    for axis, start in AXES.items():
        labels[axis], label_names[axis] = labelled([start(row) for row in rows])

    return Layout(
        fronts=fronts.astype(numpy.int16),
        cells=cells,
        bodies=bodies,
        lines=lines,
        pages=pages,
        strata=pages * 2 + numpy.array([row.depth == 1 for row in rows]),
        odd=pages % 2 == 0,
        sections=[row.section for row in rows],
        labels=labels,
        label_names=label_names,
        pairs=pairs,
        pair_lines={name: (lines[one], lines[two]) for name, (one, two) in pairs.items()},
        same_paragraph=paragraphs[lines[first]] == paragraphs[lines[second]],
        in_line=[members for members in in_line.values() if len(members) > 1],
        options=options,
        common=common,
        common_bodies=numpy.unique(bodies[common], return_inverse=True)[1],
        usual=usual,
        usual_bodies=numpy.unique(bodies[usual], return_inverse=True)[1],
    )


def other_bodies(
    bodies: numpy.ndarray, lines: numpy.ndarray, pages: numpy.ndarray
) -> tuple[numpy.ndarray, numpy.ndarray]:
    """
    A fixed sample of pairs of words with different bodies in different lines of one page.
    """
    draws = numpy.random.default_rng(7)
    token_pages = pages[lines]
    sizes = numpy.bincount(token_pages).astype(float)
    wanted = OTHER_PAIRS * sizes**2 / (sizes**2).sum()
    first, second = [], []
    for page, want in enumerate(wanted):
        members = numpy.flatnonzero(token_pages == page)
        if len(members) < 2:
            continue

        one = draws.choice(members, size=int(want) + 1)
        two = draws.choice(members, size=int(want) + 1)
        keep = (bodies[one] != bodies[two]) & (lines[one] != lines[two])
        first.append(one[keep])
        second.append(two[keep])

    return numpy.concatenate(first), numpy.concatenate(second)


def labelled(values: list[str]) -> tuple[numpy.ndarray, list[str]]:
    kept = [value for value, _ in Counter(values).most_common(KEPT)]
    names = kept + [REST]
    ids = {value: number for number, value in enumerate(kept)}

    return numpy.array([ids.get(value, len(kept)) for value in values]), names


def body_rows(language: str, reading: str) -> list[Row]:
    """
    Lines of paragraphs without the first line of each; language B from the lab data, language A from the main repo.
    """
    out = []
    for number, (page, section, paragraph) in enumerate(paragraphs_of(language, reading)):
        for depth in range(1, len(paragraph)):
            out.append(Row(page, number, depth, paragraph[depth], paragraph[depth - 1][0], section))

    return out


def paragraphs_of(language: str, reading: str):
    if language == "B":
        for folio, paragraphs in sorted(harness.load_b(reading, min_words=3).items()):
            for paragraph in paragraphs:
                yield folio, str(paragraph[0].section), [list(line.words) for line in paragraph]

        return

    harness.attach_voynich_box()
    from box import sources

    for page in sources.pages(reading=reading, kind="P"):
        if page.language != language:
            continue

        for paragraph in page.paragraphs:
            lines = [[word.written for word in line if word.written and word.written.isalpha()] for line in paragraph]
            yield page.name, "", [line for line in lines if len(line) >= 3]


def before_high(word: str) -> tuple[str, str]:
    found = HIGH.search(word)
    if found is None:
        return "", word

    return word[: found.start()], word[found.start() :]


def first_unit(word: str) -> str:
    return UNIT.match(word).group()


def front_of_first(row: Row) -> str:
    front, body = before_high(row.words[0])
    if not HIGH.search(body):
        return "~"

    return front or "-"


def high_of_first(row: Row) -> str:
    found = HIGH.search(row.words[0])

    return found.group() if found else "~"


AXES = {
    "sign": lambda row: first_unit(row.words[0]),
    "front": front_of_first,
    "high": high_of_first,
    "end": lambda row: row.words[-1][-1],
    "above": lambda row: first_unit(row.above),
}


class SetAtStart:
    """
    The first word of the line is written out. Every later word is a body with its front; the front is written out
    or left to the table: the front this body takes in a line that starts the way this line starts.
    """

    def __init__(self, cut, start, table: dict[tuple[str, str], str]) -> None:
        self.cut = cut
        self.start = start
        self.table = table

    def read(self, words: list[str]) -> tuple[str, list[tuple[str, str]]]:
        label = self.start(words[0])
        out = []
        for word in words[1:]:
            front, body = self.cut(word)
            out.append((SAME if self.table.get((label, body)) == front else front, body))

        return words[0], out

    def write(self, first: str, message: list[tuple[str, str]]) -> list[str]:
        label = self.start(first)
        words = [first]
        for front, body in message:
            if front == SAME:
                front = self.table[(label, body)]

            words.append(front + body)

        return words


@dataclass(frozen=True)
class Row:
    page: str
    paragraph: int
    depth: int
    words: list[str]
    above: str
    section: str


@dataclass(frozen=True)
class Layout:
    fronts: numpy.ndarray
    cells: numpy.ndarray
    bodies: numpy.ndarray
    lines: numpy.ndarray
    pages: numpy.ndarray
    strata: numpy.ndarray
    odd: numpy.ndarray
    sections: list[str]
    labels: dict[str, numpy.ndarray]
    label_names: dict[str, list[str]]
    pairs: dict[str, tuple[numpy.ndarray, numpy.ndarray]]
    pair_lines: dict[str, tuple[numpy.ndarray, numpy.ndarray]]
    same_paragraph: numpy.ndarray
    in_line: list[list[int]]
    options: list[list[int]]
    common: numpy.ndarray
    common_bodies: numpy.ndarray
    usual: numpy.ndarray
    usual_bodies: numpy.ndarray


@dataclass(frozen=True)
class Turned:
    """
    A count on the text as it stands against the same count with the starts dealt among the lines.
    """

    value: float
    mean: float
    spread: float
    high: int

    @classmethod
    def of(cls, values: numpy.ndarray) -> Turned:
        return cls(
            value=float(values[0]),
            mean=float(values[1:].mean()),
            spread=float(values[1:].std()),
            high=int((values[1:] >= values[0]).sum()),
        )

    @property
    def z(self) -> float:
        return (self.value - self.mean) / self.spread if self.spread else 0.0

    def shown(self, scale: float, digits: int) -> str:
        return (
            f"{scale * self.value:+.{digits}f} against {scale * self.mean:+.{digits}f} +- {scale * self.spread:.{digits}f}"
            f" with the starts dealt, z {self.z:+.1f}, {self.high}/{TURNS} as high"
        )


@dataclass(frozen=True)
class Found:
    machine: Turned
    gap: Turned
    paragraph: Turned
    other: Turned
    body: Turned
    three: Turned
    level: Turned
    alike: float
    unlike: float
    pairs_alike: int
    pairs_unlike: int


if __name__ == "__main__":
    main()
