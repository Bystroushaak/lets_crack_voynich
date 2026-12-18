"""
The places of the leaf f66r where the transliteration RemoteFox made himself from paper (papir_prepis.txt,
the page remotefox_f66r_alt_prepis.md) parts from the ZL transliteration, cut from the scan and enlarged, one
picture for each group of differences on the page; under every cut both readings.

Where     A word of the text is found on the scan from the ink with words_of_text of
          f66r_compound_signs_figure (the steps of f66r_figure); a word of the column of words with extent of
          f66r_figure. A place is named by its locus, the place of the word in the line as ZL parts it at
          certain spaces, and the number of such words the cut takes.
Readings  Typed here by hand from the two files: `ZL` as data/ZL3b-n.txt writes the place, `RF` as
          papir_prepis.txt does. Nothing is measured; the run prints what was cut and where.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f66r_paper_diff_figure.py > f66r_paper_diff_figure_run.txt
"""

from __future__ import annotations

from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from figures import f66r_figure as leaf
from figures import theory_page_figures as figures
from figures import f66r_compound_signs_figure as compounds

WIDE = 1400
EDGE = 16
GUTTER = 24
ENLARGED = 1
BESIDE = 16
ABOVE = 50
BELOW = 40
LETTERS = 18
LINE = 24
ZL_INK = "#1a4fa0"
RF_INK = "#c00000"
COLUMN = "column"
PICTURES = {
    "f66r_papir_hacek.jpg": (
        (COLUMN, 2, 1, "[r:s]als", "sals"),
        (COLUMN, 3, 1, "qo[r:n]", "qor"),
        ("f66r.63", 2, 1, "sholfordaiin", "(sh)olfosdaiin"),
        ("f66r.63", 5, 1, "fchedy[r:s]", "f(ch)edys"),
        ("f66r.59", 7, 1, "da[r:s]d", "dard"),
        ("f66r.65", 10, 1, "[r:s]y", "ry"),
        ("f66r.59", 4, 1, "cheta,r,sheod", "(ch)eta{r/s} (sh)eod"),
        ("f66r.67", 9, 1, "dair", "dai{r/s}"),
        ("f66r.71", 1, 1, "saiir", "{r/s}aiir"),
        ("f66r.58", 1, 1, "dsholdaiir", "d(sh)oldaii{r/n}"),
    ),
    "f66r_papir_lavice.jpg": (
        ("f66r.60", 5, 1, "qopchy", "qo{p/f}(ch)y"),
        ("f66r.58", 8, 1, "okeey", "ok{ee/(ch)}y"),
        ("f66r.57", 3, 1, "kchody", "k{a/(ch)}ody"),
        ("f66r.59", 6, 1, "ch{ckhh}y", "(ch)(ckh)ey"),
        ("f66r.52", 3, 1, "cthdy", "(cth)dy, vypadá jako etedy"),
        ("f66r.53", 6, 1, "chcpheor", "(ch)(cph)eor, jako (ch)epeeor"),
        ("f66r.62", 6, 1, "akar,{i'h},y", "akar,(sh),y"),
    ),
    "f66r_papir_samohlasky.jpg": (("f66r.64", 9, 1, "sheor,che[a:o]l", "(sh)eor (ch)e{a/y}l"),),
    "f66r_papir_mezery.jpg": (
        ("f66r.61", 8, 2, "lkar ol", "lkarol"),
        ("f66r.65", 1, 2, "dor shedy", "dor(sh)edy"),
        ("f66r.59", 3, 1, "dalalshedy", "dalal (sh)edy"),
        ("f66r.57", 7, 1, "dairykodas", "dair yko das"),
    ),
}


def main() -> None:
    sheet = Image.open(leaf.SCAN).convert("RGB")
    text = compounds.words_of_text(sheet)
    ink = leaf.inked(sheet, leaf.DARKER)
    column = leaf.read_rows()["slovo"]
    for name, places in PICTURES.items():
        print(f"== {name} ==")
        tiles = []
        for locus, place, count, theirs, his in places:
            if locus == COLUMN:
                row = column[place - 1]
                left, right = leaf.extent(ink, row, leaf.WORDS_COLUMN, leaf.WORD_ENDS, widest=True)
                box = (left, row.middle, right)
                found = row.text
            else:
                line = [word for word in text if word.locus == locus]
                taken = line[place - 1 : place - 1 + count]
                box = (taken[0].left, round(sum(word.height for word in taken) / count), taken[-1].right)
                found = " ".join(word.text for word in taken)

            print(f"  {locus:<8} place {place}: {found:<16} across {box[0]} to {box[2]}, height {box[1]}; ZL {theirs}; RF {his}")
            tiles.append(tile(sheet, box, theirs, his))

        flowed(tiles).save(figures.FOLDER / name, quality=90)


def tile(sheet: Image.Image, box: tuple[int, int, int], theirs: str, his: str) -> Image.Image:
    left, height, right = box
    cut = sheet.crop((left - BESIDE, height - ABOVE, right + BESIDE, height + BELOW))
    cut = cut.resize((cut.width * ENLARGED, cut.height * ENLARGED), Image.LANCZOS)
    font = ImageFont.truetype(figures.MONO, LETTERS)
    lines = ((f"ZL {theirs}", ZL_INK), (f"RF {his}", RF_INK))
    wide = max([cut.width] + [round(font.getlength(line)) for line, _ in lines])
    made = Image.new("RGB", (wide, cut.height + LINE * len(lines) + 8), "white")
    made.paste(cut, (0, 0))
    pen = ImageDraw.Draw(made)
    for place, (line, colour) in enumerate(lines):
        pen.text((0, cut.height + 6 + place * LINE), line, font=font, fill=colour)

    return made


def flowed(tiles: list[Image.Image]) -> Image.Image:
    rows: list[list[Image.Image]] = [[]]
    for made in tiles:
        if rows[-1] and sum(one.width + GUTTER for one in rows[-1]) + made.width > WIDE - 2 * EDGE:
            rows.append([])
        rows[-1].append(made)

    high = sum(max(one.height for one in row) + GUTTER for row in rows) + 2 * EDGE - GUTTER
    wide = max(sum(one.width + GUTTER for one in row) for row in rows) - GUTTER + 2 * EDGE
    sheet = Image.new("RGB", (wide, high), "white")
    down = EDGE
    for row in rows:
        across = EDGE
        for made in row:
            sheet.paste(made, (across, down))
            across += made.width + GUTTER
        down += max(one.height for one in row) + GUTTER

    return sheet


if __name__ == "__main__":
    main()
