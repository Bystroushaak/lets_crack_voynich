"""
The wheel of f57v as an object: an exact copy of the page that can be turned and read.

Question. RemoteFox, 5 Oct 2026: can we build real rings that are an exact copy of the rings of f57v and try
the readings on them? This module is the object; the family of devices that use it is scripts/f57v_wheels.py.

What is read from where (nothing is typed in again):
  rings      box.sources.wheel.rings(): every item of the four rings in RemoteFox reading (saly, dydas, saiin one
             word each; marks and numbered signs by their kind), with the angle of its first and last ink
             (measured on the scan, 0 degrees at the top, clockwise; docs/pozorovani/f57v_kotouc.md)
  items      the groups "one to three marks + word" of rings 1 and 3 are found by one rule on any wheel (a run of
             single marks and the word after it, with the word before it) and compared with the measured list
             data/f57v_polozky.tsv
  centre     the eight inscriptions with their angles and the heads of the four figures from
             scripts/f57v_drawing.py (ALONG, RAYS, FIGURES), checked against the loci f57v.6 to 13 of ZL3b-n.txt
  typed here VIEWS (from which side each figure is drawn), HANDS (the two hands that reach the inner circle)
             and CANDIDATE (the order of the quarters read from who points at whom): one reader, unverified,
             remotefox_analyza_kola.md, sections "Co na listech je" and "Co se nepotvrdilo a co jsme stáhly". These are guesses and are named as such in the output.

The object. Ring 2 is the row: 68 marks, four passes of seventeen places; a quarter is a pass (its borders are
where the passes begin, 97.8, 89.1, 84.5 and 88.6 degrees wide, not 90). The passes differ: the places where
they differ are found from the table (place 9 is f in two quarters and p in two, which splits the wheel into
two halves; place 16 is another shape in the first pass). Any ring can be turned by any angle; under(ring,
angle) is the item standing at an angle of the page, against(mark, ring, tolerance) are all items of a ring
standing against a mark. Tolerance: half the median gap between neighbouring items of the ring that is read
(ring 1 0.95, ring 3 1.48, ring 4 1.55 degrees), so that a mark pointing into a gap takes both neighbours and a
mark pointing into a word takes that word only. turn_of(places) is the angle that brings the start of the row
to its mark number `places`: the rings are turned rigidly, by angles the page has, not by an even grid.

Control wheels (the point of the search; the same geometry, other content):
  shuffled   the items of rings 1, 3 and 4 dealt anew among their places
  replaced   every item of rings 1, 3 and 4 replaced by a word of the manuscript with as many glyphs (a single
             glyph by a single glyph that the manuscript writes alone)
  common     the row of seventeen replaced by the seventeen commonest glyphs of the manuscript in a random
             order, the ninth place with a second glyph in the last two quarters

The words of the picture are lettered in the reading of RemoteFox (READ of f57v_reading.py); the object keeps the
transliteration.

Run from data/ (prints the object and draws images/znacky/f57v_kolo.svg):
PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/f57v_wheel.py
"""

from __future__ import annotations

import re
import csv
import random
import statistics
from pathlib import Path
from figure_parts import svg
from f57v_drawing import RAYS
from f57v_reading import CENTRE as CENTRE_READ
from figure_parts import text
from f57v_drawing import ALONG
from f57v_drawing import BANDS
from figure_parts import polar
from figure_parts import sector
from figure_parts import turning
from f57v_drawing import CIRCLES
from f57v_drawing import FIGURES
from dataclasses import dataclass

GROUPS_TABLE = Path("f57v_polozky.tsv")
TRANSLITERATION = Path("ZL3b-n.txt")
PICTURE = Path("../images/znacky/f57v_kolo.svg")
GLYPHS = re.compile(r"@\d+;|c[ktpf]h|ch|sh|i+|[a-zA-Z?]")
ROW = 2
READ = (1, 3, 4)
PLACES = 17
QUARTERS = 4
VIEWS = ("back", "front", "facing left", "facing right")
HANDS = (37.0, 215.0)
CANDIDATE = (0, 3, 2, 1)
GROUP_MOST = 3
SCALE = 0.44
MIDDLE = 560
TINTS = ("#fde9c9", "#fbd9a0", "#d5e6f7", "#b9d4ef")
RUST = "#b3541e"
SOFT = "#6b7785"

Word = tuple[str, ...]


def main() -> None:
    wheel = page_wheel()
    describe(wheel)
    PICTURE.write_text(drawing(wheel), encoding="utf-8")
    print(f"\npicture: {PICTURE}")


def describe(wheel: Wheel) -> None:
    print(f"the wheel of f57v: {', '.join(f'ring {ring} {len(items)} items' for ring, items in wheel.rings.items())}")
    for quarter in range(QUARTERS):
        marks = wheel.row[quarter * PLACES : (quarter + 1) * PLACES]
        width = (wheel.row[(quarter + 1) * PLACES % len(wheel.row)].start - marks[0].start) % 360
        print(f"  quarter {quarter + 1}: from {marks[0].start:6.1f}, {width:5.1f} wide, half {'B' if wheel.second_half[quarter] else 'A'}, figure drawn {wheel.views[quarter]:<13} row: {' '.join(''.join(mark.glyphs) for mark in marks)}")
    print("  places where the four passes differ: " + "; ".join(f"place {place + 1}: {' / '.join(shapes)}" for place, shapes in wheel.differences().items()))
    print("  tolerance of 'against' (half the median gap of the ring read): " + ", ".join(f"ring {ring} {wheel.tolerance(ring):.2f}" for ring in READ))
    print(f"  centre: along the circle {' '.join(label for label, *_ in ALONG)}; as a cross {' / '.join(label for label, *_ in RAYS)}")
    print(f"  axis of the two hands that reach the inner circle: {wheel.axis:.1f} and {wheel.axis + 180:.1f} degrees")
    print(f"  order of the quarters read from the hands (guess): {' -> '.join(str(q + 1) for q in CANDIDATE)}")
    groups, listed = wheel.groups(), measured_groups()
    same = [g for g in groups if (g.ring, "".join(sum(g.marks, ())), "".join(g.word)) in listed]
    print(f"  groups 'marks + word' found by the rule on rings 1 and 3: {len(groups)}; of the {len(listed)} measured in {GROUPS_TABLE} the rule finds {len(same)}")
    print("    " + "; ".join(f"{g.ring}: {' '.join(''.join(m) for m in g.marks)} + {''.join(g.word)}" for g in groups))
    mark = wheel.row[9]
    print(f"  example: against the mark {''.join(mark.glyphs)} (place 10 of quarter 1) stand " + ", ".join(f"ring {ring}: {' '.join(''.join(i.glyphs) for i in wheel.against(mark, ring)) or '-'}" for ring in READ))
    turned = wheel.turned(1, wheel.turn_of(PLACES))
    print(f"  the same with ring 1 turned by a quarter ({wheel.turn_of(PLACES):.1f} degrees): {' '.join(''.join(i.glyphs) for i in turned.against(mark, 1)) or '-'}")


def page_wheel() -> Wheel:
    from box.sources import wheel as wheel_source

    items = [
        Item(ring, item.place + 1, glyphs_of(item.text), item.start, item.end, item.kind)
        for ring, ring_items in wheel_source.rings().items()
        for item in ring_items
    ]
    check_centre()
    return Wheel(items, "page")


def check_centre() -> None:
    """
    The eight inscriptions of the drawing must be the loci f57v.6 to 13 of the transliteration.
    """
    found = re.findall(r"^<f57v\.(?:[6-9]|1[0-3]),@..>\s+(\S+)", TRANSLITERATION.read_text(encoding="latin-1"), re.M)
    read = sorted(re.sub(r"\[(\w*):[^\]]*\]", r"\1", word).replace(",", " ").replace("g", "m") for word in found)
    drawn = sorted(label for label, *_ in ALONG + RAYS)
    if read != drawn:
        raise ValueError(f"centre of f57v: transliteration {read} against drawing {drawn}")


def measured_groups() -> set[tuple[int, str, str]]:
    rows = csv.DictReader(GROUPS_TABLE.open(encoding="utf-8"), delimiter="\t")
    return {(int(r["prstenec"]), "".join("".join(glyphs_of(m)) for m in r["znacky"].split()), "".join(glyphs_of(r["slovo"]))) for r in rows}


def glyphs_of(written: str) -> Word:
    return tuple(GLYPHS.findall(written))


def shuffled(wheel: Wheel, rng: random.Random) -> Wheel:
    places = [item for item in wheel.items if item.ring != ROW]
    contents = [item.glyphs for item in places]
    rng.shuffle(contents)
    dealt = [Item(item.ring, item.order, glyphs, item.start, item.end) for item, glyphs in zip(places, contents)]
    return Wheel(wheel.row + dealt, "shuffled")


def replaced(wheel: Wheel, rng: random.Random, words: list[Word], alone: list[Word]) -> Wheel:
    """
    Words: the different words of the manuscript; alone: the single glyphs it writes as words, as often as it
    writes them.
    """
    by_length: dict[int, list[Word]] = {}
    for word in words:
        by_length.setdefault(len(word), []).append(word)

    dealt = []
    for item in wheel.items:
        if item.ring == ROW:
            dealt.append(item)
            continue

        other = rng.choice(alone) if item.single else rng.choice(by_length[len(item.glyphs)])
        dealt.append(Item(item.ring, item.order, other, item.start, item.end))
    return Wheel(dealt, "replaced")


def with_common_row(wheel: Wheel, rng: random.Random, common: list[str]) -> Wheel:
    """
    Common: the glyphs of the manuscript from the commonest; the first seventeen make the row, the next one
    stands at the ninth place of the second half.
    """
    row = common[:PLACES]
    rng.shuffle(row)
    dealt = []
    for item in wheel.items:
        if item.ring != ROW:
            dealt.append(item)
            continue

        quarter, place = divmod(item.order - 1, PLACES)
        glyph = common[PLACES] if place == 8 and quarter >= 2 else row[place]
        dealt.append(Item(ROW, item.order, (glyph,), item.start, item.end))
    return Wheel(dealt, "common")


def drawing(wheel: Wheel) -> str:
    cx, cy = MIDDLE, MIDDLE + 40
    items = [text(MIDDLE, 26, "The wheel built from f57v: what stands at which angle and what turns", 18, weight="bold")]
    for quarter in range(QUARTERS):
        start = wheel.row[quarter * PLACES].start - 0.8
        end = start + (wheel.row[(quarter + 1) * PLACES % len(wheel.row)].start - wheel.row[quarter * PLACES].start) % 360
        inner, outer = BANDS[ROW]
        items.append(sector(cx, cy, inner * SCALE, outer * SCALE, start, end, TINTS[quarter], SOFT, 0.5))
        middle = ((start + end) / 2) % 360
        x, y = polar(cx, cy, (CIRCLES[-1] + 45) * SCALE, middle)
        items.append(text(x, y, f"quarter {quarter + 1} (half {'B' if wheel.second_half[quarter] else 'A'})", 11, fill=RUST, weight="bold", turn=middle if not 90 < middle < 270 else middle + 180))
    for radius in CIRCLES:
        items.append(f'<circle cx="{cx}" cy="{cy}" r="{radius * SCALE:.1f}" fill="none" stroke="{SOFT}" stroke-width="0.8"/>')
    for item in wheel.items:
        inner, outer = BANDS[item.ring]
        x, y = polar(cx, cy, (inner + outer) / 2 * SCALE, item.centre)
        turn = item.centre if not 90 < item.centre < 270 else item.centre + 180
        written = "".join(item.glyphs)
        label = re.sub(r"@(\d+);", r"‹\1›", written)
        if item.single or item.ring == ROW:
            fill = "#ffd98a" if item.ring != ROW else "#ffffff"
            items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{fill}" stroke="{RUST if item.ring == ROW else SOFT}" stroke-width="0.7"/>')
        room = item.width * (inner + outer) / 2 * SCALE * 0.01745
        items.append(text(x, y, label, 12 if room > len(label) * 7.4 else 10 if room > len(label) * 6 else 8, weight="bold" if item.single else "normal", mono=True, turn=turn))
    differing = wheel.differences()
    for mark in wheel.row:
        place = (mark.order - 1) % PLACES
        x, y = polar(cx, cy, BANDS[ROW][1] * SCALE + 8, mark.centre)
        turn = mark.centre if not 90 < mark.centre < 270 else mark.centre + 180
        items.append(text(x, y, str(place + 1), 8, fill="#c0182b" if place in differing else RUST, weight="bold" if place in differing else "normal", turn=turn))
    for (angle, _), view, quarter in zip(FIGURES, wheel.views_by_figure, range(QUARTERS)):
        x, y = polar(cx, cy, 330 * SCALE, angle)
        items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="27" fill="#eef1f4" stroke="{SOFT}" stroke-width="1"/>')
        items.append(text(x, y - 6, "figure", 8, fill=SOFT))
        items.append(text(x, y + 5, {"back": "from behind", "front": "from the front", "facing left": "facing left", "facing right": "facing right"}[view], 9, weight="bold"))
        items.append(text(x, y + 15, f"quarter {wheel.quarter_at(angle) + 1}", 8, fill=RUST))
    for k in range(QUARTERS):
        a, b = FIGURES[CANDIDATE[k]][0], FIGURES[CANDIDATE[(k + 1) % QUARTERS]][0]
        if b > a:
            b -= 360
        items.append(turning(cx, cy, 72 * SCALE, a - 14, b + 14, stroke="#1f6f43"))
    for label, start, end, radius in ALONG:
        label = CENTRE_READ.get(label, label)
        step = (end - start) / max(len(label) - 1, 1)
        flipped = 90 < (start + end) / 2 < 270
        for k, glyph in enumerate(label[::-1] if flipped else label):
            angle = start + k * step
            x, y = polar(cx, cy, radius * SCALE, angle)
            items.append(text(x, y, glyph, 12, weight="bold", fill=RUST, mono=True, turn=angle if not 90 < angle < 270 else angle + 180))
    for label, angle, inner, outer in RAYS:
        label = CENTRE_READ.get(label, label)
        step = (outer - inner) / max(len(label) - 1, 1)
        for k, glyph in enumerate(label[::-1] if angle > 180 else label):
            x, y = polar(cx, cy, (inner + k * step) * SCALE, angle)
            items.append(text(x, y, glyph, 10, weight="bold", fill="#1f6f43", mono=True, turn=angle - 90 if angle <= 180 else angle + 90))
    for hand in HANDS:
        a, b = polar(cx, cy, 380 * SCALE, hand), polar(cx, cy, CIRCLES[0] * SCALE, hand)
        items.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#c0182b" stroke-width="2.5"/>')
        x, y = polar(cx, cy, 400 * SCALE, hand + 9)
        items.append(text(x, y, "hand", 9, fill="#c0182b"))
    items.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#ffffff" stroke="{SOFT}" stroke-width="1"/><circle cx="{cx}" cy="{cy}" r="2" fill="{SOFT}"/>')
    for ring in READ:
        inner, outer = BANDS[ring]
        items.append(turning(cx, cy, (outer + 16) * SCALE, 286, 300))
    bottom = cy + CIRCLES[-1] * SCALE + 60
    notes = (
        "Ring 2 (white dots): the row of 17 marks four times around. Outside: the place in the row; in red where the passes differ.",
        "Rings 1, 3 and 4 are read against a mark of the row and each can be turned (rust arrows): single marks in yellow, the rest are words.",
        "The colour of the band of the row = quarter; half A has f at the ninth place, half B has p. Red segments = two hands that reach to the inner circle (the axis of the mirror).",
        "Green arrows inside: the order of the quarters read from the hands (1 → 4 → 3 → 2); one reader's guess, the machines try all 24 orders.",
        "The angles are from measuring the scan (data/f57v_prstence.tsv); nothing is aligned to a regular grid.",
    )
    for k, note in enumerate(notes):
        items.append(text(40, bottom + 18 * k, note, 12, anchor="start", fill=SOFT))
    return svg(2 * MIDDLE, int(bottom + 18 * len(notes) + 10), items)


class Wheel:
    """
    The four rings with their items at their angles, the turn of every ring, and what the page says round them.
    """

    def __init__(self, items: list[Item], label: str, turns: dict[int, float] | None = None) -> None:
        self.items = items
        self.label = label
        self.turns = turns or {}
        self.rings = {ring: sorted((i for i in items if i.ring == ring), key=lambda i: i.order) for ring in (1, 2, 3, 4)}
        self.row = self.rings[ROW]
        if len(self.row) != PLACES * QUARTERS:
            raise ValueError(f"the row has {len(self.row)} marks, not {PLACES * QUARTERS}")

        ninth = [self.row[q * PLACES + 8].glyphs for q in range(QUARTERS)]
        self.second_half = tuple(shape != ninth[0] for shape in ninth)
        self.axis = HANDS[0]
        self.views_by_figure = VIEWS
        self.views = tuple(VIEWS[min(range(QUARTERS), key=lambda f: abs((FIGURES[f][0] - self.quarter_centre(q) + 180) % 360 - 180))] for q in range(QUARTERS))
        self.found: dict[tuple[int, float], Item] = {}
        self.places: dict[str, int] = {}
        for mark in self.row:
            if len(mark.glyphs) == 1:
                self.places.setdefault(mark.glyphs[0], (mark.order - 1) % PLACES)

    def turned(self, ring: int, angle: float) -> Wheel:
        return Wheel(self.items, self.label, {**self.turns, ring: (self.turns.get(ring, 0.0) + angle) % 360})

    def turn_of(self, places: int) -> float:
        """
        The angle that brings what stood at the first mark of the row to its mark number `places`.
        """
        return (self.row[places % len(self.row)].centre - self.row[0].centre) % 360

    def under(self, ring: int, angle: float) -> Item:
        """
        The item of a ring standing at an angle of the page; in a gap the item with the nearer edge.
        """
        at = round((angle - self.turns.get(ring, 0.0)) % 360, 2)
        if (ring, at) not in self.found:
            self.found[ring, at] = min(self.rings[ring], key=lambda item: item.distance(at))
        return self.found[ring, at]

    def against(self, mark: Item, ring: int, tolerance: float | None = None) -> list[Item]:
        """
        Every item of a ring that stands against a mark of the row, within the tolerance in degrees.
        """
        reach = self.tolerance(ring) if tolerance is None else tolerance
        at = (mark.centre - self.turns.get(ring, 0.0)) % 360
        return [item for item in self.rings[ring] if item.distance(at) <= reach]

    def tolerance(self, ring: int) -> float:
        items = self.rings[ring]
        gaps = [(b.start - a.end) % 360 for a, b in zip(items, items[1:] + items[:1])]
        return statistics.median(gaps) / 2

    def quarter_centre(self, quarter: int) -> float:
        first = self.row[quarter * PLACES].start
        return (first + ((self.row[(quarter + 1) * PLACES % len(self.row)].start - first) % 360) / 2) % 360

    def quarter_at(self, angle: float) -> int:
        return min(range(QUARTERS), key=lambda q: abs((angle - self.quarter_centre(q) + 180) % 360 - 180))

    def differences(self) -> dict[int, list[str]]:
        passes = [[("".join(self.row[q * PLACES + place].glyphs)) for q in range(QUARTERS)] for place in range(PLACES)]
        return {place: shapes for place, shapes in enumerate(passes) if len(set(shapes)) > 1}

    def groups(self) -> list[Group]:
        """
        One to three single marks and the word written after them, on rings 1 and 3, by one rule for every
        wheel: a run of single marks followed by a word (of a longer run the last three).
        """
        out = []
        for ring in (1, 3):
            items = self.rings[ring]
            run: list[Item] = []
            before = items[-1]
            for item in items + items[:1]:
                if item.single:
                    run.append(item)
                    continue

                if run:
                    out.append(Group(ring, tuple(mark.glyphs for mark in run[-GROUP_MOST:]), item.glyphs, run[-1].start, before.glyphs))
                run, before = [], item
        return out


@dataclass(frozen=True)
class Item:
    ring: int
    order: int
    glyphs: Word
    start: float
    end: float
    kind: str = ""

    @property
    def width(self) -> float:
        return (self.end - self.start) % 360

    @property
    def centre(self) -> float:
        return (self.start + self.width / 2) % 360

    @property
    def single(self) -> bool:
        return self.kind in ("mark", "sign") if self.kind else len(self.glyphs) == 1

    def distance(self, angle: float) -> float:
        """
        Degrees from an angle to the item; 0 inside it.
        """
        along = (angle - self.start) % 360
        return 0.0 if along <= self.width else min(along - self.width, 360 - along)


@dataclass(frozen=True)
class Group:
    ring: int
    marks: tuple[Word, ...]
    word: Word
    angle: float
    before: Word


if __name__ == "__main__":
    main()
