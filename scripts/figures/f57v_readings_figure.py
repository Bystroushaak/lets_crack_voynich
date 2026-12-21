"""
Every place where the project reads the wheel of f57v otherwise than the transliteration, cut from the scan
(remotefox_analyza_kola.md, "Kde čteme kolo jinak než přepis"; RemoteFox, 11. 10. 2026: the table with
examples, with cut-outs, e against c above all).

Blocks    One block per row of the table, numbered as the rows are. A block is the band of the ring
          straightened from the scan around the item (the item and a neighbour or two to each side, SPARE
          degrees of margin), the reading of every item under it, the item in question in red. The
          readings are the project's (f57v_reading.joined), so what is under the strip is what the page
          reads, and the title of the block says what the transliteration wrote.
          The row of seventeen is cut the same way (band ROW_BAND). The block of e against c holds the
          sixteenth place of the row in all four copies and the e of ring 4 cut upright (as in
          f66r_compound_signs_figure), the sign 22 of the column of f66r (read_rows of f66r_figure), and
          three words of the lines of f66r for the eye to compare: oteedy (two e), opchedy (a bench),
          cthdy (a gallows in a bench), found as f66r_compound_signs_figure finds words.
          The centre (ara?arar) is not cut here; its picture is on the page. Where the item in question was split
          (f57v_reading.SPLIT) all its pieces are red.

No null: a picture for the eye. Nothing is merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f57v_readings_figure.py > f57v_readings_figure_run.txt
"""

from __future__ import annotations

import numpy as np
import f57v_reading as reading
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from figures import f66r_figure as leaf
from figures import f57v_turntable as turntable
from figures import theory_page_figures as figures
from figures import f66r_compound_signs_figure as compound

PICTURE = Path("../images/teorie/f57v_cteni_jinak.jpg")
BANDS = {"prstenec1": (1190, 1066), "prstenec2": (985, 865), "prstenec3": (788, 672), "prstenec4": (620, 510)}
ROW = "prstenec2"
QUARTER = 17
SPARE = 1.0
STRIP_HIGH = 220
TITLE = 70
LABEL = 54
LETTERS = 34
SMALL = 28
EDGE = 30
GAP = 26
WIDE = 2600
RED = "#c62828"
BLOCKS = (
    ("1. vnější prstenec, začátek: přepis `sal`, `y`; čteme `saly`", "prstenec1", "saly", 1, 1),
    ("2. vnější prstenec: přepis `vs`, `ar` jako slova; čteme značky", "prstenec1", "vs", 1, 2),
    ("3. vnější prstenec: přepis `dy`, `das`; čteme `dydas`", "prstenec1", "dydas", 2, 2),
    ("4. vnější prstenec, konec: přepis `s`, `aiin`; čteme `saiin`", "prstenec1", "saiin", 2, 0),
    ("5. vnější prstenec, značka za `soefchees` a `l`: přepis `g`; čteme `m`", "prstenec1", "m", 3, 2),
    ("6. třetí prstenec: přepis `yf`, `vo` jako slova; čteme značky", "prstenec3", "yf", 1, 1),
    ("6. třetí prstenec: `vo`", "prstenec3", "vo", 1, 1),
    ("7. třetí prstenec: přepis `{ch'}`; čteme `sh`", "prstenec3", "sh", 1, 1),
    ("11. čtvrtý prstenec, 111° až 115°: přepis `[a:?]`; čteme `y`", "prstenec4", ("y", 111.0), 3, 2),
    ("12. čtvrtý prstenec, 104° až 108°: přepis `r`; od 2. 11. zkoušíme `s?`, dřív `r?`", "prstenec4", ("s", 106.0), 3, 2),
    ("13. třetí prstenec, 131° až 142°: přepis `eeety`; čteme `chety`", "prstenec3", "chety", 1, 1),
    ("14. čtvrtý prstenec, 160,6° až 172,4°: přepis `dar`; od 2. 11. čteme `d` a `as`", "prstenec4", ("d", 161.0), 2, 2),
    ("15. třetí prstenec, 207° až 220°: přepis `kedar`; čteme `tedar`", "prstenec3", "tedar", 2, 1),
)
ROW_PLACES = ((9, "9 a 10. šestnácté místo řady ve čtyřech kopiích a e čtvrtého prstence: přepis `I` a `c`, čteme `e`", 16), (12, "12. dvanácté místo řady ve čtyřech kopiích: přepis `r`, od 2. 11. zkoušíme `s?`, dřív `r?`", 12))
LEAF_WORDS = (("f66r.50", "oteedy"), ("f66r.50", "opchedy"), ("f66r.52", "cthdy"))
COLUMN_SIGN = 22
COLUMN_CUT = (25, 70, 40)
UPRIGHT = (60, 985, 865)
ENLARGED = 2


def main() -> None:
    scan = Image.open(turntable.SCAN).convert("RGB")
    pixels = np.asarray(scan)
    sheet = Image.open(leaf.SCAN).convert("RGB")
    items = reading.joined(turntable.ring_items())
    blocks = []
    for title, name, wanted, before, after in BLOCKS:
        blocks.append(strip_block(pixels, items, title, name, wanted, before, after))
        if title.startswith("7."):
            blocks.append(e_block(scan, sheet, items, ROW_PLACES[0]))
    blocks.append(upright_block(scan, items, ROW_PLACES[1]))
    stacked(blocks).save(PICTURE, quality=88)
    print(f"written {PICTURE}")


def find(ring: list[reading.Item], wanted) -> int:
    if isinstance(wanted, tuple):
        text, near = wanted
        return min((place for place, item in enumerate(ring) if item[0] == text), key=lambda place: abs(figures.middle(ring[place]) - near))
    return next(place for place, item in enumerate(ring) if item[0] == wanted)


def strip_block(pixels: np.ndarray, items: dict, title: str, name: str, wanted, before: int, after: int) -> Image.Image:
    ring = items[name]
    place = find(ring, wanted)
    shown = ring[max(0, place - before) : place + after + 1]
    asked = reading.SPLIT.get((name, ring[place][1]), (ring[place],))
    first = shown[0][1] - SPARE
    span = (shown[-1][2] + SPARE - first) % 360
    outer, inner = BANDS[name]
    strip = figures.straightened_strip(pixels, first, span, outer, inner)
    strip = strip.resize((round(strip.width * STRIP_HIGH / strip.height), STRIP_HIGH), Image.LANCZOS)
    print(f"{title}: {' '.join(item[0] for item in shown)} from {first:.1f}° over {span:.1f}°")
    letters = ImageFont.truetype(figures.MONO, LETTERS)
    said = title.replace("`", "")
    block = Image.new("RGB", (round(max(strip.width, letters.getlength(said))) + EDGE, TITLE + STRIP_HIGH + LABEL), "white")
    pen = ImageDraw.Draw(block)
    pen.text((0, TITLE / 2), said, font=letters, fill="black", anchor="lm")
    block.paste(strip, (0, TITLE))
    for item in shown:
        across = (figures.middle(item) - first) % 360 / span * strip.width
        pen.text((across, TITLE + STRIP_HIGH + LABEL / 2), shown_text(name, item), font=ImageFont.truetype(figures.MONO, LETTERS), fill=RED if item in asked else "black", anchor="mm")
    return block


def shown_text(name: str, item: reading.Item) -> str:
    text = figures.code(item[0]).strip("`")
    return text + "?" if reading.doubted(name, item) else text


def upright_block(scan: Image.Image, items: dict, said: tuple) -> Image.Image:
    _, title, place = said
    half, far, near = UPRIGHT
    tiles = []
    for quarter in range(4):
        item = items[ROW][quarter * QUARTER + place - 1]
        tiles.append((compound.upright(scan, figures.middle(item), half, far, near), f"{shown_text(ROW, item)} ({quarter + 1}.)"))
    return flowed(title.replace("`", ""), tiles)


def e_block(scan: Image.Image, sheet: Image.Image, items: dict, said: tuple) -> Image.Image:
    _, title, place = said
    half, far, near = UPRIGHT
    tiles = []
    for quarter in range(4):
        item = items[ROW][quarter * QUARTER + place - 1]
        tiles.append((compound.upright(scan, figures.middle(item), half, far, near), f"řada, {quarter + 1}. kopie: e"))
    fourth = items["prstenec4"]
    item = fourth[find(fourth, "e")]
    outer, inner = BANDS["prstenec4"]
    tiles.append((compound.upright(scan, figures.middle(item), half, outer, inner), "4. prstenec: e"))
    tiles.append((column_tile(sheet), "sloupec f66r, znak 22: e"))
    found = compound.words_of_text(sheet)
    for locus, text in LEAF_WORDS:
        word = next((w for w in found if w.locus == locus and w.text == text), None)
        if word is None:
            print(f"  {locus} {text}: not found among the words of the leaf")
            continue
        tiles.append((compound.cut_word(sheet, word), f"text f66r: {text}"))
    print(f"{title}: {len(tiles)} tiles")
    return flowed(title.replace("`", "") + "; vpravo k porovnání z textu listu: dvě e, lavice (dvě e s čárkou), vysoký znak v lavici", tiles)


def column_tile(sheet: Image.Image) -> Image.Image:
    row = leaf.read_rows()["znak"][COLUMN_SIGN - 1]
    print(f"  the column of f66r, sign {COLUMN_SIGN}: {row.text}")
    left, right, around = COLUMN_CUT
    tile = sheet.crop((leaf.SIGNS_COLUMN[0] - left, row.top - around, leaf.SIGNS_COLUMN[1] + right, row.bottom + around))
    return tile.resize((tile.width * ENLARGED, tile.height * ENLARGED), Image.LANCZOS)


def flowed(title: str, tiles: list[tuple[Image.Image, str]]) -> Image.Image:
    letters = ImageFont.truetype(figures.MONO, LETTERS)
    small = ImageFont.truetype(figures.MONO, SMALL)
    high = max(tile.height for tile, _ in tiles)
    rows: list[list[tuple[Image.Image, str]]] = [[]]
    across = 0
    for tile, text in tiles:
        wide = max(tile.width, small.getlength(text)) + GAP
        if across + wide > WIDE and rows[-1]:
            rows.append([])
            across = 0
        rows[-1].append((tile, text))
        across += wide
    block = Image.new("RGB", (WIDE + EDGE, TITLE + len(rows) * (high + LABEL + GAP)), "white")
    pen = ImageDraw.Draw(block)
    pen.text((0, TITLE / 2), title, font=letters, fill="black", anchor="lm")
    top = TITLE
    for row in rows:
        across = 0
        for tile, text in row:
            wide = max(tile.width, small.getlength(text)) + GAP
            block.paste(tile, (round(across + (wide - GAP - tile.width) / 2), top + high - tile.height))
            pen.text((across + (wide - GAP) / 2, top + high + LABEL / 2), text, font=small, fill=RED if text.endswith(": e") else "black", anchor="mm")
            across += wide
        top += high + LABEL + GAP
    return block


def stacked(blocks: list[Image.Image]) -> Image.Image:
    wide = max(block.width for block in blocks)
    page = Image.new("RGB", (wide, sum(block.height + GAP for block in blocks)), "white")
    top = 0
    for block in blocks:
        page.paste(block, (0, top))
        top += block.height + GAP
    return page


if __name__ == "__main__":
    main()
