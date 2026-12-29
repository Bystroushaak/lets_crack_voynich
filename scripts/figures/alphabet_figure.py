"""
One picture of every sign of the transliteration, cut from the scans, to be used as a reference.

The picture of the script in MANUSCRIPT.md (images/paralely/abeceda.png) holds the 22 common signs. The
transliteration writes 35 kinds of glyph and four signs by a number; the rest is added here under the old
picture, in its manner: the bench with the tall sign f written in it (cfh), the rare letters (c, h, x, v, b,
j, u, z), the runs of strokes (ii and iii, shown inside a word, as a stroke is told from a run only there)
and the four numbered signs that stand only on the wheel of f57v and in the column of f66r.

Places    The places of the rare signs on the scans were read by eye from enlarged lines (SIGNS: scan and
          box in the points of the scan); the signs of the wheel are turned upright by the angles of
          f57v_prstence.tsv. The numbered signs are the pictures made by theory_page_figures.py.
Counts    Every glyph of every word of the transliteration, all loci, the first of alternative readings;
          a run of strokes is one glyph. Printed for all kinds, the table for MANUSCRIPT.md.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs python ../scripts/figures/alphabet_figure.py > alphabet_figure_run.txt
"""

from __future__ import annotations

import re
import math
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from collections import Counter
from figures import f57v_turntable as wheel

COMMON = Path("../images/paralely/abeceda.png")
NUMBERED = Path("../images/teorie")
PICTURE = Path("../images/pismo/abeceda_uplna.png")
TRANSLITERATION = Path("ZL3b-n.txt")
SCANS = Path("scans")
ENLARGED = 5
SMALLER = 3
EDGE = 17
GAP = 13
MARGIN = 18
NARROWEST = 150
INK = "#1c3a6e"
FRAME = "#cfc4ae"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
GLYPH = re.compile(r"cfh|ckh|cth|cph|ch|sh|i+|@\d+;|.")
NUMBERS = ("169", "170", "171", "172")

Box = tuple[str, int, int, int, int]
Turned = tuple[int, int, int, int]

SIGNS: dict[str, Box] = {
    "cfh": ("f3v.jpg", 1228, 990, 1324, 1065),
    "c": ("f24v.jpg", 946, 1528, 994, 1572),
    "h": ("f7v.jpg", 786, 290, 805, 322),
    "x": ("f55r.jpg", 434, 503, 468, 541),
    "b": ("f7v.jpg", 464, 509, 491, 548),
    "j": ("f105r.jpg", 2272, 2622, 2306, 2664),
    "u": ("f100r.jpg", 1606, 1556, 1662, 1616),
    "z": ("f58r.jpg", 664, 1772, 730, 1824),
    "iii": ("f78v.jpg", 2052, 2765, 2185, 2832),
}
ON_WHEEL: dict[str, Turned] = {"v": (2, 22, 948, 874), "ii": (1, 54, 1170, 1084)}
SHOWN_AS = {"ii": "a ii n", "iii": "a iii n"}
NOT_A_SIGN_IN_COMMON = (705, 295, 950, 695)
ROWS = (
    ("Lavice s vepsaným vysokým znakem f (ckh, cth a cph jsou nahoře)", ("cfh",)),
    ("Vzácná písmena", ("x", "v", "z")),
    ("Běhy čárek: dvě a tři čárky jsou v přepisu jeden znak (ve slově mezi a a n)", ("ii", "iii")),
    ("Znaky bez písmene, jen na kole f57v a ve sloupci f66r (přepis je píše číslem)", NUMBERS),
)


def main() -> None:
    seen = counted()
    print("glyph kinds of the whole transliteration and how many times each stands")
    for glyph, count in seen.most_common():
        print(f"  {glyph:6} {count}")

    common = Image.open(COMMON).convert("RGB")
    paper = common.getpixel((2, 2))
    common.paste(paper, NOT_A_SIGN_IN_COMMON)
    rows = [row(title, [(name, tile(name), seen[code(name)]) for name in names], common.width, paper) for title, names in ROWS]
    sheet = Image.new("RGB", (common.width, common.height + sum(part.height for part in rows) + EDGE), paper)
    sheet.paste(common, (0, 0))
    down = common.height
    for part in rows:
        sheet.paste(part, (0, down))
        down += part.height

    PICTURE.parent.mkdir(exist_ok=True)
    sheet.save(PICTURE)
    print(f"\n{PICTURE}: {sheet.width} x {sheet.height}")


def counted() -> Counter:
    seen: Counter = Counter()
    for line in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        if not re.match(r"<f\w+\.\d+", line):
            continue

        text = re.sub(r"<[^>]*>", "", line)
        text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", text)
        for word in re.split(r"[.,\s]+", text):
            seen.update(GLYPH.findall(re.sub(r"[{}'?!*\-]", "", word)))
    return seen


def code(name: str) -> str:
    return f"@{name};" if name in NUMBERS else name


def tile(name: str) -> Image.Image:
    if name in NUMBERS:
        cut = Image.open(NUMBERED / f"znak_{name}.jpg").convert("RGB")
    elif name in ON_WHEEL:
        cut = upright(*ON_WHEEL[name])
    else:
        scan, left, top, right, bottom = SIGNS[name]
        cut = Image.open(SCANS / scan).convert("RGB").crop((left, top, right, bottom))
    by = SMALLER if name in NUMBERS else ENLARGED
    return cut.resize((cut.width * by, cut.height * by), Image.LANCZOS)


def upright(ring: int, place: int, outer: int, inner: int) -> Image.Image:
    """
    The item of that ring and place of the wheel of f57v turned to the top of the wheel and cut out.
    """
    _, start, end = wheel.ring_items()[f"prstenec{ring}"][place - 1]
    cx, cy = wheel.CENTRE
    span = (end - start) % 360
    half = round(math.radians(span) / 2 * (outer + inner) / 2) + MARGIN
    turned = Image.open(wheel.SCAN).convert("RGB").rotate(start + span / 2, center=(cx, cy), resample=Image.BICUBIC)
    return turned.crop((cx - half, cy - outer, cx + half, cy - inner))


def row(title: str, tiles: list[tuple[str, Image.Image, int]], width: int, paper: tuple[int, int, int]) -> Image.Image:
    """
    A heading and under it the tiles, as many on a line as fit; under each its letter and how many times it is
    written in the whole manuscript.
    """
    heading = ImageFont.truetype(PLAIN, 27)
    letter = ImageFont.truetype(BOLD, 34)
    number = ImageFont.truetype(PLAIN, 24)
    lines: list[list[tuple[str, Image.Image, int]]] = [[]]
    for found in tiles:
        taken = sum(max(cut.width, NARROWEST) + GAP for _, cut, _ in lines[-1])
        if lines[-1] and taken + max(found[1].width, NARROWEST) > width - 2 * EDGE:
            lines.append([])
        lines[-1].append(found)

    talls = [max(cut.height for _, cut, _ in line) for line in lines]
    sheet = Image.new("RGB", (width, 88 + sum(tall + 102 for tall in talls)), paper)
    pen = ImageDraw.Draw(sheet)
    pen.line((EDGE, 22, width - EDGE, 22), fill=FRAME, width=2)
    pen.text((EDGE, 38), title, fill=INK, font=heading)
    down = 88
    for line, tall in zip(lines, talls):
        across = EDGE
        for name, cut, count in line:
            wide = max(cut.width, NARROWEST)
            left = across + (wide - cut.width) // 2
            sheet.paste(cut, (left, down + tall - cut.height))
            pen.rectangle((left, down + tall - cut.height, left + cut.width - 1, down + tall - 1), outline=FRAME)
            pen.text((across + wide / 2, down + tall + 28), SHOWN_AS.get(name, name), fill=INK, font=letter, anchor="mm")
            pen.text((across + wide / 2, down + tall + 68), f"{count}×", fill=INK, font=number, anchor="mm")
            across += wide + GAP
        down += tall + 102
    return sheet


if __name__ == "__main__":
    main()
