"""
The words of the wheel of f57v that stand inside longer words of the wheel: the scan with the transliteration
written over it (as in theory_page_figures.py), and over the ink every place where a word that stands by itself
on the wheel lies inside a longer word, as a run of whole glyphs (`ch`, `sh`, `ckh`, a run of `i` are one glyph).

A short word is an item of two glyphs or more that stands by itself in ring 1, 3 or 4, in an inscription of the
centre or outside the circle (single marks and the row of seventeen of ring 2 are left out). A longer word is
any such item with more glyphs that holds the short one. Of a longer word only the part of the ink where the
short word lies is marked over, the whole ink of a short word standing by itself; one short word is one colour.
The part is estimated from the order of the glyphs (the angle along a ring, the length along the three points
of CENTRE_INK in the centre, in proportion to the glyph, the space between two words of an inscription counting
as one), so it is approximate: glyphs are not equally wide.

To keep the picture readable every longer word is joined by one line to the nearest (by angle) place where the
short word stands by itself, never to the others. The word `ar`, which lies inside the most words, has a picture
of its own (SEPARATE); the first picture shows the other words. `dar` has one too, drawn with the `d` and `as` of
ring 4 joined to `dar` as the transliteration has it: since 2 Nov 2026 RemoteFox reads them apart, and `dar` then
stands nowhere by itself, so the other pictures and the table are without it.

Angles    From data/f57v_prstence.tsv through joined() of f57v_reading.py (the reading of RemoteFox: words joined
          and split, signs read otherwise); 0 degrees at the top, clockwise. The inscriptions of the centre and
          the word outside: CENTRE_INK and OUTSIDE of theory_page_figures.py, readings from CENTRE.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f57v_contained_words.py > f57v_contained_words_run.txt
"""

from __future__ import annotations

import math
import corpus
from figures import f57v_turntable as wheel

from PIL import Image
from f57v_reading import CENTRE
from f57v_reading import joined
from dataclasses import dataclass
from figures.theory_page_figures import at
from figures.theory_page_figures import BOW
from figures.theory_page_figures import code
from figures.theory_page_figures import apart
from figures.theory_page_figures import FOLDER
from figures.theory_page_figures import middle
from figures.theory_page_figures import single
from figures.theory_page_figures import OUTSIDE
from figures.theory_page_figures import RING_INK
from figures.theory_page_figures import overlaid
from figures.theory_page_figures import CENTRE_INK
from figures.theory_page_figures import marked_over
from figures.theory_page_figures import OUTSIDE_ANGLE

Point = tuple[float, float]

SEPARATE = ("ar",)
COLOURS = ("#e6007e", "#00a651", "#ff8c00", "#00a0c6", "#ffd400", "#111111", "#7b2cbf", "#8b4513")
CENTRE_WIDTH = 46
OPACITY = 0.4
HALF_WORD = 5


@dataclass(frozen=True)
class Place:
    """
    A word, or a part of one, where it stands on the wheel: an arc of a ring (start and end angle) or, in the
    centre and outside the circle, a line of points.
    """

    ring: str
    text: str
    start: float = 0.0
    end: float = 0.0
    path: tuple[Point, ...] = ()


def main() -> None:
    items = joined(wheel.ring_items())
    found = contained_pairs(collect_places(items))
    scan = Image.open(wheel.SCAN).convert("RGB")
    cx, cy = wheel.CENTRE
    crop = scan.crop((cx - wheel.OUTER, cy - wheel.OUTER, cx + wheel.OUTER, cy + wheel.OUTER))
    pictures = {"": [word for word in found if word not in SEPARATE]} | {f"_{word}": [word] for word in SEPARATE}
    for name, words in pictures.items():
        overlaid(crop, items, shapes_of({word: found[word] for word in words})).save(FOLDER / f"f57v_kolo_slova_v_slovech{name}.jpg", quality=88)
    transcribed = with_dar(items)
    shapes = shapes_of({"dar": contained_pairs(collect_places(transcribed))["dar"]})
    overlaid(crop, transcribed, shapes).save(FOLDER / "f57v_kolo_slova_v_slovech_dar.jpg", quality=88)

    print("### Slova uvnitř delších slov\n")
    print("| krátké slovo | kde stojí samostatně (prstenec, úhel) | ve kterých delších slovech (slovo, prstenec nebo střed, úhel) | počet: samostatně / v delších slovech |")
    print("|---|---|---|---|")
    for word, (alone, holders) in found.items():
        inside = "; ".join(f"{code(holder.text)} ({where(parts[0])}{', ' + str(len(parts)) + '×' if len(parts) > 1 else ''})" for holder, parts in holders)
        print(f"| {code(word)} | " + "; ".join(where(place) for place in alone) + f" | {inside} | {len(alone)} / {len(holders)} |")
    pairs = sum(len(holders) for _, holders in found.values())
    print(f"\nKrátkých slov: {len(found)}, dvojic (krátké slovo, delší slovo): {pairs}; bez `ar`: {pairs - len(found['ar'][1])}.")


def with_dar(items: dict[str, list[tuple[str, float, float]]]) -> dict[str, list[tuple[str, float, float]]]:
    """
    The items with the neighbours `d` and `as` of ring 4 joined to the `dar` of the transliteration.
    """
    ring = items["prstenec4"]
    (at_d,) = [k for k in range(len(ring) - 1) if (ring[k][0], ring[k + 1][0]) == ("d", "as")]
    return items | {"prstenec4": ring[:at_d] + [("dar", ring[at_d][1], ring[at_d + 1][2])] + ring[at_d + 2 :]}


def collect_places(items: dict[str, list[tuple[str, float, float]]]) -> list[Place]:
    """
    Every word of rings 1, 3 and 4, the words of the inscriptions of the centre and the word outside the circle.
    """
    places = [Place(name, text, start, end) for name in RING_INK if name != "prstenec2" for text, start, end in items[name]]
    for text, ink, _, _ in CENTRE_INK:
        reading = CENTRE.get(text, text)
        line = tuple(at(radius, angle) for angle, radius in ink)
        slots = len(glyphs(reading))
        taken = 0
        for word in reading.split(" "):
            places.append(Place("stred", word, path=cut_line(line, taken / slots, (taken + len(glyphs(word))) / slots)))
            taken += len(glyphs(word)) + 1

    places.append(Place("vne", wheel.OUTSIDE[0], path=(at(OUTSIDE, OUTSIDE_ANGLE - HALF_WORD), at(OUTSIDE, OUTSIDE_ANGLE + HALF_WORD))))
    return places


def contained_pairs(places: list[Place]) -> dict[str, tuple[list[Place], list[tuple[Place, list[Place]]]]]:
    """
    For every word that stands by itself (two glyphs or more) and lies inside longer words: the places where
    it stands by itself, and the longer words with the part of each where it lies, once for every run.
    """
    alone: dict[str, list[Place]] = {}
    for place in places:
        if not single(place.text) and len(glyphs(place.text)) > 1:
            alone.setdefault(place.text, []).append(place)

    found = {}
    for word in sorted(alone, key=lambda word: (len(glyphs(word)), word)):
        holders = []
        for place in places:
            offsets = runs_of(glyphs(word), glyphs(place.text))
            if offsets:
                holders.append((place, [part_of(place, offset, len(glyphs(word))) for offset in offsets]))
        if holders:
            found[word] = (alone[word], holders)

    return found


def shapes_of(found: dict[str, tuple[list[Place], list[tuple[Place, list[Place]]]]]) -> list[str]:
    """
    The marks over the ink of the words in `found`, every word in a colour of its own, and a line from the
    first part of every longer word to the nearest place where the short word stands by itself.
    """
    if len(found) > len(COLOURS):
        raise ValueError(f"{len(found)} words, {len(COLOURS)} colours")

    marks = []
    lines = []
    for colour, (alone, holders) in zip(COLOURS, found.values()):
        marks += [mark_over(place, colour) for place in alone]
        for _, parts in holders:
            marks += [mark_over(part, colour) for part in parts]
            nearest = min(alone, key=lambda place: apart(angle_of(place), angle_of(parts[0])))
            lines += joining_line(nearest, parts[0], colour)

    return marks + lines


def mark_over(place: Place, colour: str) -> str:
    if place.ring in RING_INK:
        return marked_over(place.ring, (place.text, place.start, place.end), colour)

    points = " ".join(f"{x:.1f},{y:.1f}" for x, y in place.path)
    return f'<polyline points="{points}" fill="none" stroke="{colour}" stroke-width="{CENTRE_WIDTH}" stroke-opacity="{OPACITY}"/>'


def joining_line(first: Place, second: Place, colour: str) -> list[str]:
    """
    A line between two places, coloured with a white edge, from the edge of the ink that faces the other place;
    between two places of one ring it bows toward the centre, so that it does not run along the ink.
    """
    x1, y1 = anchor(first, second)
    x2, y2 = anchor(second, first)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    if first.ring == second.ring:
        chord = math.hypot(x2 - x1, y2 - y1)
        inward = math.hypot(wheel.OUTER - mx, wheel.OUTER - my)
        mx, my = mx + (wheel.OUTER - mx) / inward * BOW * chord, my + (wheel.OUTER - my) / inward * BOW * chord

    path = f'd="M {x1:.1f} {y1:.1f} Q {mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke-linecap="round"'
    return [f'<path {path} stroke="#ffffff" stroke-width="13" stroke-opacity="0.85"/>', f'<path {path} stroke="{colour}" stroke-width="7"/>']


def anchor(place: Place, toward: Place) -> Point:
    if place.ring not in RING_INK:
        return centre_of(place)

    inner, outer = RING_INK[place.ring]
    facing = outer if place.ring != toward.ring and radius_of(centre_of(toward)) > (inner + outer) / 2 else inner
    return at(facing, middle((place.text, place.start, place.end)))


def centre_of(place: Place) -> Point:
    if place.ring in RING_INK:
        return at(sum(RING_INK[place.ring]) / 2, middle((place.text, place.start, place.end)))

    return point_on(place.path, 0.5)


def angle_of(place: Place) -> float:
    x, y = centre_of(place)
    return math.degrees(math.atan2(x - wheel.OUTER, wheel.OUTER - y)) % 360


def radius_of(point: Point) -> float:
    return math.hypot(point[0] - wheel.OUTER, point[1] - wheel.OUTER)


def where(place: Place) -> str:
    named = f"prstenec {place.ring[-1]}" if place.ring in RING_INK else "střed" if place.ring == "stred" else "vně kruhu"
    return f"{named}, {angle_of(place):.0f}°"


def part_of(place: Place, offset: int, length: int) -> Place:
    """
    The part of a word that holds `length` glyphs from the glyph number `offset`, in proportion to the glyphs.
    """
    total = len(glyphs(place.text))
    if place.ring in RING_INK:
        span = (place.end - place.start) % 360
        return Place(place.ring, place.text, place.start + span * offset / total, place.start + span * (offset + length) / total)

    return Place(place.ring, place.text, path=cut_line(place.path, offset / total, (offset + length) / total))


def cut_line(points: tuple[Point, ...], first: float, last: float) -> tuple[Point, ...]:
    """
    The part of a broken line between two fractions of its length, the corners between them kept.
    """
    lengths = [math.dist(a, b) for a, b in zip(points, points[1:])]
    total = sum(lengths)
    kept = [point_on(points, first)]
    walked = 0.0
    for point, length in zip(points[1:], lengths):
        walked += length
        if first < walked / total < last:
            kept.append(point)

    return tuple(kept + [point_on(points, last)])


def point_on(points: tuple[Point, ...], fraction: float) -> Point:
    lengths = [math.dist(a, b) for a, b in zip(points, points[1:])]
    left = fraction * sum(lengths)
    for (a, b), length in zip(zip(points, points[1:]), lengths):
        if left <= length:
            return a[0] + (b[0] - a[0]) * left / length, a[1] + (b[1] - a[1]) * left / length
        left -= length

    return points[-1]


def runs_of(short: tuple[str, ...], long: tuple[str, ...]) -> list[int]:
    if len(long) <= len(short):
        return []

    return [offset for offset in range(len(long) - len(short) + 1) if long[offset : offset + len(short)] == short]


def glyphs(text: str) -> tuple[str, ...]:
    return corpus.glyphs_of(text.replace("'", ""), False)


if __name__ == "__main__":
    main()
