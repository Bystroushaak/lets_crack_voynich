"""
Eight pictures for trial 27 of the working page: what the wheel of f57v shows of seven regularities of the
text, and the count of every one of them on the items of the wheel.

Question  Seven agents each looked on the wheel for one measured regularity of the text (the extra sign at
          the start of a line, the first line of a paragraph, the end of a line, the tall signs, the counts
          of e, the build of a word, what the seam leaves out). What of it stands on the wheel, item by item?
Pictures  1  f57v_slova_bez_znacky.jpg         words with no written mark before them, by their first glyph
          2  f57v_rada_zacina_konci.jpg        the seventeen signs of one copy of the row cut from the scan,
                                               with the shares of words of the book that begin and end with each
          3  f57v_hranice_kopii_rady.jpg       the four places where a copy of the row ends and the next begins,
                                               every ring straightened round them
          4  f57v_o_l_d_r.jpg                  rings 1 to 3 straightened from 355 to 66 degrees
          5  f57v_prstenec3_dvakrat.jpg        the words of ring 3 by their count of e, a bench counted as two
          6  f57v_prstenec3_vysoke_znaky.jpg   the eight words of ring 3 with k or t, cut out and enlarged
          7  f57v_slova_s_e_a_s_a.jpg          the words of rings 1 and 3 with e, with a, with both
          8  f57v_smycky_vysokych_znaku.jpg    every item with a tall sign: one loop (k, f) or two (t, p)
          Pictures 1, 5, 7 and 8 are the wheel on the scan with our reading (theory_page_figures.overlaid);
          in pictures 3 and 4 the angle runs to the right and the outer edge is at the top.
Counts    Printed under the number of each picture; they are counts on the items of the wheel, and for
          picture 2 shares of the words of the book.
Reading   The wheel as the project reads it (f57v_reading.joined). An item is a word when it has three
          glyphs or more and is no numbered sign; anything else is a mark. A written mark is a mark that is
          none of UNWRITTEN, the signs the book does not write with. The book is the paragraph text of all
          hands as written (corpus.paragraphs with no layer).

A look and counts, no null. Nothing is merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/wheel_as_manual_figures.py > wheel_as_manual_figures_run.txt
"""

from __future__ import annotations

import corpus
import numpy as np
import f57v_reading as reading
from PIL import Image
from lines import GLYPHS
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from collections import Counter
from f57v_reading import NUMBERED
from figures.f57v_turntable import WORD_INK
from figures.f57v_turntable import MARKED_INK
from figures import f57v_turntable as turntable
from figures.f57v_virtual_wheel import Standing
from figures import f57v_virtual_wheel as virtual
from figures import theory_page_figures as figures

FOLDER = Path("../images/teorie")
COPY = 17
WORD_RINGS = ("prstenec1", "prstenec3", "prstenec4")
TEXT_RINGS = ("prstenec1", "prstenec3")
LINE_SIGNS = ("d", "y", "s", "t", "p")
UNWRITTEN = ("v", "x", "172", "vo")
BENCHES = ("ch", "sh")
ONE_LOOP = ("k", "f")
TWO_LOOPS = ("t", "p")
SERIES = (3, 3, 2, 2, 1, 0)
WRITTEN_PLACES = {1: ("o",), 2: ("l",), 3: ("d",), 4: ("r",), 7: ("k",), 8: ("m",), 9: ("f", "p"), 11: ("t",), 12: ("s",), 15: ("y",)}
EXPLAINED = "zelený rámeček: liché místo řady; modrý: sudé místo; tečka: znak, kterým kniha nepíše; čísla: podíl slov knihy"
NINTH = 9
TENTH = 10
GREEN = "#00843d"
GREY = "#6f6f6f"
ORANGE = "#e07000"
BLUE = "#0a2f9c"
RED = "#c00000"
VIOLET = "#7b1fa2"
BLACK = "#111111"
COUNT_INK = {3: "#b71c1c", 2: "#ef6c00", 1: "#f9c80e", 0: "#607d8b"}
PANEL = 760
LETTERS = 26
PAD = 22
ROW_GAP = 12
TILE = (150, 130)
ROW_BAND = (990, 860)
LABELS_WIDE = 560
LINE = 38
ASIDE = 15.0
BOUND_EDGES = (1330, 520)
BOUND_WIDTH = 700
NEAR = 6.0
WALK = (355.0, 71.0)
WALK_EDGES = (1195, 672)
STRIP_LETTERS = 24
BRIM = 20
HEAD = 44
RING_THREE_BAND = (805, 655)
RING_THREE_INK = 730
ENLARGED = 3
TILES_A_ROW = 4
GUTTER = 24


def main() -> None:
    items = reading.joined(turntable.ring_items())
    wheel = virtual.Wheel(items)
    rings = {name: wheel.standing(name) for name in figures.RINGS}
    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER))
    pixels = np.asarray(scan)
    bounds = bounds_of_copies(rings[virtual.ROW])

    nothing_before(square, items, rings)
    starts_and_ends(scan, rings[virtual.ROW])
    at_the_bounds(pixels, rings, bounds)
    first_four_places(pixels, rings)
    ring_three_twice(square, items, rings)
    tall_signs_of_ring_three(scan, rings["prstenec3"])
    words_with_e_and_a(square, items, rings, bounds)
    loops(square, items, rings)


def bounds_of_copies(row: list[Standing]) -> list[float]:
    """
    The four angles where one copy of the row ends and the next begins: the middle of the gap between the
    last sign of a copy and the first sign of the next one.
    """
    found = []
    for copy in range(len(row) // COPY):
        last = row[copy * COPY - 1]
        first = row[copy * COPY]
        found.append((last.end + (first.start - last.end) % 360 / 2) % 360)
    return found


def nothing_before(square: Image.Image, items: dict, rings: dict[str, list[Standing]]) -> None:
    """
    Picture 1. Every word of rings 1, 3 and 4 by what stands right before it (a written mark, or a word, the
    start bar or a sign the book does not write with) and by whether it begins with a sign that the book puts
    before the first word of a line. The word outside the wheel stands with nothing before it.
    """
    found: dict[tuple[bool, bool], list[str]] = {(marked, like): [] for marked in (False, True) for like in (True, False)}
    shapes = []
    for name in WORD_RINGS:
        ring = rings[name]
        for place, item in enumerate(ring):
            if not is_word(item.text):
                continue

            before = ring[place - 1]
            marked = not is_word(before.text) and before.text not in UNWRITTEN
            like = GLYPHS.findall(item.text)[0] in LINE_SIGNS
            found[marked, like].append(item.text)
            shapes.append(figures.marked_over(name, as_item(item), ORANGE if marked else GREEN if like else GREY))
    found[False, True].append(turntable.OUTSIDE[0])

    bare = len(found[False, True]) + len(found[False, False])
    after = len(found[True, True]) + len(found[True, False])
    print("1  words by what stands right before them")
    print(f"   no written mark before, begins with one of {' '.join(LINE_SIGNS)}: {len(found[False, True])} of {bare}: {' '.join(found[False, True])}")
    print(f"   no written mark before, begins otherwise: {len(found[False, False])}: {' '.join(found[False, False])}")
    print(f"   right after a written mark, begins with one of {' '.join(LINE_SIGNS)}: {len(found[True, True])} of {after}: {' '.join(found[True, True])}")
    print(f"   right after a written mark, begins otherwise: {len(found[True, False])}: {' '.join(found[True, False])}")

    rows = [
        ("Slova, před kterými nestojí", BLACK),
        ("psaná značka", BLACK),
        ("", BLACK),
        ("zeleně: začínají na d, y, s, t, p,", GREEN),
        ("jako první slovo řádku v knize:", GREEN),
        (f"{len(found[False, True])} slov z {bare} (i s dairal venku)", GREEN),
        ("", BLACK),
        ("šedě: bez značky, začínají jinak:", GREY),
        (f"{len(found[False, False])} slov", GREY),
        ("", BLACK),
        ("oranžově: slova hned za psanou", ORANGE),
        ("značkou; na d, y, s, t, p z nich", ORANGE),
        (f"začínají {len(found[True, True])} z {after}", ORANGE),
        ("", BLACK),
        ("Psaná značka je značka, kterou", BLACK),
        ("kniha píše. Za čárou začátku a za", BLACK),
        ("v, x, 172 a vo se počítá, že před", BLACK),
        ("slovem nestojí nic.", BLACK),
    ]
    saved(with_legend(figures.overlaid(square, items, shapes), rows), "f57v_slova_bez_znacky.jpg")


def starts_and_ends(scan: Image.Image, row: list[Standing]) -> None:
    """
    Picture 2. The seventeen signs of the second copy of the row, each turned upright and cut from the scan,
    odd places framed green and even places blue; under the nine signs the book writes with, the share of
    words of the book that begin with the sign inside a line, that end with it, and the share of first words
    of lines and of paragraphs that begin with it.
    """
    shares, sizes = shares_in_the_book()
    kinds = ("slovo uvnitř řádku jím začíná", "slovo jím končí", "první slovo řádku jím začíná", "první slovo odstavce jím začíná")
    said = ["místo řady", "znak"] + list(kinds)
    cx, cy = turntable.CENTRE
    letters = ImageFont.truetype(figures.MONO, LETTERS)
    sheet = Image.new("RGB", (LABELS_WIDE + COPY * TILE[0] + PAD, 2 * PAD + TILE[1] + (len(said) + 1) * LINE), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    pen.text((PAD, PAD + TILE[1] + len(said) * LINE + LINE / 2), EXPLAINED, font=letters, fill=GREY, anchor="lm")
    for number, text in enumerate(said):
        pen.text((PAD, PAD + TILE[1] + number * LINE + LINE / 2), text, font=letters, fill=BLACK, anchor="lm")

    print("\n2  the row, place by place; the book: " + ", ".join(f"{size} {name}" for name, size in sizes.items()))
    print("   place sign   begins a word inside a line / ends a word / begins the first word of a line / of a paragraph")
    for place, item in enumerate(row[COPY : 2 * COPY], 1):
        colour = GREEN if place % 2 else BLUE
        left = LABELS_WIDE + (place - 1) * TILE[0]
        turned = scan.rotate(item.middle, center=(cx, cy), resample=Image.BICUBIC)
        sheet.paste(turned.crop((cx - TILE[0] // 2, cy - ROW_BAND[0], cx + TILE[0] // 2, cy - ROW_BAND[1])), (left, PAD))
        pen.rectangle((left + 2, PAD + 2, left + TILE[0] - 3, PAD + TILE[1] - 3), outline=colour, width=4)

        glyphs = WRITTEN_PLACES.get(place, ())
        shown = "f / p" if place == NINTH else item.shown
        cells = [str(place), shown] + [percent(sum(shares[kind][glyph] for glyph in glyphs)) if glyphs else "." for kind in shares]
        for number, cell in enumerate(cells):
            pen.text((left + TILE[0] / 2, PAD + TILE[1] + number * LINE + LINE / 2), cell, font=letters, fill=colour if number < 2 else BLACK, anchor="mm")
        print(f"   {place:5} {shown:6} " + " / ".join(cells[2:]))

    saved(sheet, "f57v_rada_zacina_konci.jpg")


def shares_in_the_book() -> tuple[dict[str, Counter], dict[str, int]]:
    """
    For every glyph: the share of words inside lines that begin with it, of all words that end with it, of
    first words of lines that begin with it (first lines of paragraphs left out) and of first words of
    paragraphs that begin with it; and how many words each share is taken of.
    """
    counted = {"inside": Counter(), "end": Counter(), "line": Counter(), "paragraph": Counter()}
    sizes = Counter()
    for paragraph in corpus.paragraphs(()):
        for number, line in enumerate(paragraph):
            for place, word in enumerate(line):
                if not word:
                    continue

                kind = "inside" if place else "line" if number else "paragraph"
                counted[kind][word[0]] += 1
                counted["end"][word[-1]] += 1
                sizes[kind] += 1
                sizes["end"] += 1

    shares = {kind: Counter({glyph: times / sizes[kind] for glyph, times in found.items()}) for kind, found in counted.items()}
    return shares, {"words inside lines": sizes["inside"], "words": sizes["end"], "first words of lines": sizes["line"], "first words of paragraphs": sizes["paragraph"]}


def at_the_bounds(pixels: np.ndarray, rings: dict[str, list[Standing]], bounds: list[float]) -> None:
    """
    Picture 3. Round each of the four places where a copy of the row ends and the next begins, the wheel from
    outside ring 1 down to ring 4, ASIDE degrees to either side, straightened; the reading of every item over
    it and a line on the ray of the bound.
    """
    outer, inner = BOUND_EDGES
    letters = ImageFont.truetype(figures.MONO, LETTERS)
    strips = []
    print("\n3  what stands within " + f"{NEAR:.0f} degrees of the bounds of the copies of the row")
    for bound in bounds:
        strip = strip_with_readings(pixels, rings, bound - ASIDE, 2 * ASIDE, outer, inner, BOUND_WIDTH)
        ImageDraw.Draw(strip).line((BOUND_WIDTH / 2, 0, BOUND_WIDTH / 2, strip.height), fill=RED, width=2)
        strips.append(strip)
        print(f"   bound at {bound:.1f}")
        for name in figures.RINGS:
            near = [item for item in rings[name] if item.covers(bound) or min(virtual.apart(item.start, bound), virtual.apart(item.end, bound)) <= NEAR]
            print(f"      {name}: " + ", ".join(f"{item.shown} {item.start:.1f} to {item.end:.1f}" for item in near))

    sheet = Image.new("RGB", (len(strips) * BOUND_WIDTH + (len(strips) - 1) * GUTTER, HEAD + strips[0].height), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    for number, (bound, strip) in enumerate(zip(bounds, strips)):
        left = number * (BOUND_WIDTH + GUTTER)
        title = f"hranice kopií řady na {bound:.0f}°" + (" (čára začátku)" if not number else "")
        pen.text((left + 4, HEAD / 2), title, font=letters, fill=BLACK, anchor="lm")
        sheet.paste(strip, (left, HEAD))
    saved(sheet, "f57v_hranice_kopii_rady.jpg")


def first_four_places(pixels: np.ndarray, rings: dict[str, list[Standing]]) -> None:
    """
    Picture 4. Rings 1 to 3 from WALK[0] degrees over WALK[1] degrees, straightened, with the reading of
    every item: okeeod, lkeeol and dkedar of ring 3, rkedam of ring 1 and the start of the second copy of the
    row between them.
    """
    first, span = WALK
    outer, inner = WALK_EDGES
    saved(strip_with_readings(pixels, rings, first, span, outer, inner, figures.STRIP), "f57v_o_l_d_r.jpg")
    print(f"\n4  rings 1 to 3 from {first:.0f} degrees over {span:.0f} degrees")
    for name in figures.RINGS[:3]:
        inside = [item for item in rings[name] if (item.middle - first) % 360 <= span]
        print(f"   {name}: " + " ".join(f"{item.shown}@{item.middle:.0f}" for item in inside))


def strip_with_readings(pixels: np.ndarray, rings: dict[str, list[Standing]], first: float, span: float, outer: float, inner: float, width: int) -> Image.Image:
    """
    The band of the wheel between two distances from the centre, from `first` over `span` degrees,
    straightened and `width` points wide, with the reading of every item of every ring in the band written at
    the distance where the project writes its labels, and the word outside the wheel over its ink.
    """
    strip = figures.straightened_strip(pixels, first, span, outer, inner)
    strip = strip.resize((width, round(strip.height * width / strip.width)), Image.LANCZOS)
    pen = ImageDraw.Draw(strip)
    letters = ImageFont.truetype(figures.MONO, STRIP_LETTERS)
    text, angle, _ = turntable.OUTSIDE
    placed = [(turntable.OUTSIDE_LABEL, [Standing(text, angle - 4, angle + 4)])] + [(turntable.LABELS[name], rings[name]) for name in figures.RINGS]
    for distance, found in placed:
        if not inner < distance < outer:
            continue

        down = (outer - distance) / (outer - inner) * strip.height
        for item in found:
            across = (item.middle - first) % 360 / span * width
            if not BRIM <= across <= width - BRIM:
                continue

            colour = NUMBERED if item.text[0].isdigit() else WORD_INK if is_word(item.text) else MARKED_INK
            pen.rectangle(pen.textbbox((across, down), item.shown, font=letters, anchor="mm"), fill="#ffffff")
            pen.text((across, down), item.shown, font=letters, fill=colour, anchor="mm")
    return strip


def ring_three_twice(square: Image.Image, items: dict, rings: dict[str, list[Standing]]) -> None:
    """
    Picture 5. The words of ring 3 that stand in a run of six with the counts SERIES, in the colour of their
    count: an e counts one, a bench two. The counts of the words of every ring in order are printed.
    """
    print("\n5  count of e in the words of a ring, a bench counted as two, clockwise from the start bar")
    for name in WORD_RINGS:
        found = [item for item in rings[name] if is_word(item.text)]
        counts = [arcs(item.text) for item in found]
        steps = [after - before for before, after in zip(counts, counts[1:])]
        print(f"   {name}: " + " ".join(f"{item.text} {count}" for item, count in zip(found, counts)))
        print(f"      one down {steps.count(-1)}, one up {steps.count(1)}, of {len(steps)} steps")

    words = [item for item in rings["prstenec3"] if is_word(item.text)]
    counts = [arcs(item.text) for item in words]
    starts = [at for at in range(len(words) - len(SERIES) + 1) if tuple(counts[at : at + len(SERIES)]) == SERIES]
    shapes = [figures.marked_over("prstenec3", as_item(words[at + step]), COUNT_INK[count]) for at in starts for step, count in enumerate(SERIES)]
    print(f"   ring 3: the run {' '.join(map(str, SERIES))} begins at word " + " and ".join(str(at + 1) for at in starts) + f" of {len(words)}")

    rows = [("Třetí prstenec: počet e ve slově,", BLACK), ("lavice (ch, sh) počítaná za dvě", BLACK), ("", BLACK)]
    for step, count in enumerate(SERIES):
        rows.append(("   ".join(f"{words[at + step].text:9}{count}" for at in starts), COUNT_INK[count]))
    rows += [
        ("", BLACK),
        ("Po směru hodin jde počet dvakrát", BLACK),
        ("3 3 2 2 1 0. První řada má vysoké", BLACK),
        ("znaky f, k, k, k, druhá t, t, t.", BLACK),
        ("", BLACK),
        ("Mimo řady: daiin 0 a otey 1 na", BLACK),
        ("začátku, daiin aiin otal daro (0)", BLACK),
        ("na konci.", BLACK),
    ]
    saved(with_legend(figures.overlaid(square, items, shapes), rows), "f57v_prstenec3_dvakrat.jpg")


def tall_signs_of_ring_three(scan: Image.Image, ring: list[Standing]) -> None:
    """
    Picture 6. The words of ring 3 with k or t, each turned upright, cut from the scan and enlarged ENLARGED
    times, in the order of the ring, with the project's reading under each.
    """
    cx, cy = turntable.CENTRE
    letters = ImageFont.truetype(figures.MONO, LETTERS)
    tiles = []
    for item in ring:
        if not is_word(item.text) or not set(GLYPHS.findall(item.text)) & {"k", "t"}:
            continue

        half = round(np.radians((item.end - item.start) % 360 / 2) * RING_THREE_INK) + PAD
        turned = scan.rotate(item.middle, center=(cx, cy), resample=Image.BICUBIC)
        tile = turned.crop((cx - half, cy - RING_THREE_BAND[0], cx + half, cy - RING_THREE_BAND[1]))
        tiles.append((item, tile.resize((tile.width * ENLARGED, tile.height * ENLARGED), Image.LANCZOS)))
    print("\n6  words of ring 3 with k or t: " + " ".join(f"{item.text}@{item.middle:.0f}" for item, _ in tiles))

    rows = [tiles[at : at + TILES_A_ROW] for at in range(0, len(tiles), TILES_A_ROW)]
    wide = max(sum(tile.width for _, tile in row) + GUTTER * (len(row) - 1) for row in rows)
    tall = tiles[0][1].height + LINE
    sheet = Image.new("RGB", (wide, len(rows) * tall + (len(rows) - 1) * GUTTER), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    for number, row in enumerate(rows):
        left = 0
        for item, tile in row:
            top = number * (tall + GUTTER)
            sheet.paste(tile, (left, top))
            pen.text((left + tile.width / 2, top + tile.height + LINE / 2), f"{item.text} ({item.start:.0f}° až {item.end:.0f}°)", font=letters, fill=WORD_INK, anchor="mm")
            left += tile.width + GUTTER
    saved(sheet, "f57v_prstenec3_vysoke_znaky.jpg")


def words_with_e_and_a(square: Image.Image, items: dict, rings: dict[str, list[Standing]], bounds: list[float]) -> None:
    """
    Picture 7. The words of rings 1 and 3 that hold an e, an a, or both, and the four rays where a copy of the
    row ends; the counts by quarter of the row, the quarter of a word being that of its middle.
    """
    shapes = [ray(bound) for bound in bounds]
    quarters = [{"words": [], "e": [], "a": []} for _ in bounds]
    both = []
    for name in TEXT_RINGS:
        for item in rings[name]:
            if not is_word(item.text):
                continue

            glyphs = GLYPHS.findall(item.text)
            quarter = quarters[max(range(len(bounds)), key=lambda number: -((item.middle - bounds[number]) % 360))]
            quarter["words"].append(item.text)
            for glyph in ("e", "a"):
                if glyph in glyphs:
                    quarter[glyph].append(item.text)
            if "e" in glyphs and "a" in glyphs:
                both.append(item.text)
            if "e" in glyphs or "a" in glyphs:
                shapes.append(figures.marked_over(name, as_item(item), VIOLET if item.text in both else BLUE if "e" in glyphs else RED))

    print("\n7  words of rings 1 and 3 with e and with a, by quarter of the row from the start bar")
    for number, quarter in enumerate(quarters, 1):
        print(f"   quarter {number}: {len(quarter['words'])} words; with e {len(quarter['e'])}: {' '.join(quarter['e'])}; with a {len(quarter['a'])}: {' '.join(quarter['a'])}")
    print(f"   with both: {len(both)}: {' '.join(both)}")

    rows = [("Slova prstenců 1 a 3", BLACK), ("", BLACK), ("modře: slovo s e", BLUE), ("červeně: slovo s a", RED), ("fialově: slovo s obojím", VIOLET), ("", BLACK), ("Po čtvrtinách řady, od čáry začátku", BLACK), ("(čárkované paprsky):", BLACK), ("", BLACK), ("čtvrtina   slov   s e   s a", BLACK)]
    rows += [(f"{number}.         {len(quarter['words']):<6} {len(quarter['e']):<5} {len(quarter['a'])}", BLACK) for number, quarter in enumerate(quarters, 1)]
    saved(with_legend(figures.overlaid(square, items, shapes), rows), "f57v_slova_s_e_a_s_a.jpg")


def loops(square: Image.Image, items: dict, rings: dict[str, list[Standing]]) -> None:
    """
    Picture 8. Every item of every ring that holds a tall sign: blue when the sign has one loop (k, f), red
    when it has two (t, p); the four rays of the tenth place of the row (the sign 169). Printed: the items in
    the order of each ring, and for every item with f or p the ninth sign of the copy of the row over it.
    """
    row = rings[virtual.ROW]
    shapes = [ray(row[copy * COPY + TENTH - 1].middle) for copy in range(len(row) // COPY)]
    print("\n8  items with a tall sign, clockwise from the start bar (1 = one loop: k, f; 2 = two loops: t, p)")
    under_the_ninth = []
    for name in figures.RINGS:
        found = []
        for item in rings[name]:
            tall = [glyph for glyph in GLYPHS.findall(item.text) if glyph in ONE_LOOP + TWO_LOOPS]
            if not tall or item.text[0].isdigit():
                continue

            two = [glyph in TWO_LOOPS for glyph in tall]
            shapes.append(figures.marked_over(name, as_item(item), VIOLET if any(two) and not all(two) else RED if all(two) else BLUE))
            found.append(f"{item.shown}@{item.middle:.0f}:{''.join('2' if loop else '1' for loop in two)}")
            if name != virtual.ROW and set(tall) & {"f", "p"}:
                ninth = min((row[copy * COPY + NINTH - 1] for copy in range(len(row) // COPY)), key=lambda sign: virtual.apart(sign.middle, item.middle))
                under_the_ninth.append((item.text, ninth.text, ninth.text in tall))
        print(f"   {name}: " + " ".join(found))
    same = sum(agrees for _, _, agrees in under_the_ninth)
    print(f"   f or p of an item and the nearest ninth sign of the row: the same in {same} of {len(under_the_ninth)}: " + ", ".join(f"{text} under {ninth}" for text, ninth, _ in under_the_ninth))

    rows = [
        ("Položky s vysokým znakem", BLACK),
        ("", BLACK),
        ("modře: jedna smyčka (k, f)", BLUE),
        ("červeně: dvě smyčky (t, p)", RED),
        ("", BLACK),
        ("Čárkované paprsky: čtyři znaky 169", BLACK),
        ("řady (desáté místo každé kopie).", BLACK),
        ("", BLACK),
        ("První prstenec má t a p jen mezi", BLACK),
        ("druhým a třetím z nich (90° a 181°).", BLACK),
        ("", BLACK),
        ("f nebo p položky a deváté místo", BLACK),
        (f"řady nad ní: stejné u {same} z {len(under_the_ninth)}.", BLACK),
    ]
    saved(with_legend(figures.overlaid(square, items, shapes), rows), "f57v_smycky_vysokych_znaku.jpg")


def ray(angle: float) -> str:
    """
    A dashed line from the middle of the wheel to its outer edge on one ray, as a shape for the overlay.
    """
    (x1, y1), (x2, y2) = turntable.at(turntable.HUB, angle), turntable.at(turntable.OUTER, angle)
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BLACK}" stroke-width="4" stroke-dasharray="18 14" stroke-opacity="0.7"/>'


def with_legend(picture: Image.Image, rows: list[tuple[str, str]]) -> Image.Image:
    sheet = Image.new("RGB", (picture.width + PANEL, picture.height), "#ffffff")
    sheet.paste(picture, (0, 0))
    pen = ImageDraw.Draw(sheet)
    letters = ImageFont.truetype(figures.MONO, LETTERS)
    for number, (text, colour) in enumerate(rows):
        pen.text((picture.width + PAD, PAD + number * (LETTERS + ROW_GAP)), text, font=letters, fill=colour)
    return sheet


def saved(picture: Image.Image, name: str) -> None:
    picture.save(FOLDER / name, quality=88)
    print(f"   picture {name}")


def is_word(text: str) -> bool:
    return len(GLYPHS.findall(text)) >= 3 and not text[0].isdigit()


def arcs(text: str) -> int:
    glyphs = GLYPHS.findall(text)
    return glyphs.count("e") + 2 * sum(glyphs.count(bench) for bench in BENCHES)


def as_item(item: Standing) -> tuple[str, float, float]:
    return item.text, item.start, item.end


def percent(share: float) -> str:
    return f"{100 * share:.1f} %".replace(".", ",")


if __name__ == "__main__":
    main()
