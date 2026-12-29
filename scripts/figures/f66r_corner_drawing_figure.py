"""
The drawing in the bottom left corner of f66r, the leaf that shares its sheet with the wheel of f57v: a lying
figure, two circles and a cylinder (the chapter "Kolo je dešifrovací pomůcka" of
remotefox_analyza_spojeni_dokumentu.md, trial 18; RemoteFox, 10. 10. 2026: the picture speaks for a missing
wheel, it is a lying man with two wheels and a pot beside him).

Picture   images/teorie/f66r_kresba_dole.jpg: the corner of the scan enlarged, with a name at each thing.
Sizes     The extent of the ink of each of the three things: the box around the points darker than DARK of
          the paper inside the window of the thing (the windows are set by eye, between the thing and its
          neighbours; single dark points are dropped). Printed: width and height in points of the scan, and
          the widths beside each other.

Nothing is tested. The things are 50 to 80 points across, so what is drawn inside them cannot be told.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f66r_corner_drawing_figure.py > f66r_corner_drawing_figure_run.txt
"""

from __future__ import annotations

import numpy as np
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from scipy import ndimage
from figures import theory_page_figures as figures

SCAN = Path("scans/f66r.jpg")
PICTURE = "f66r_kresba_dole.jpg"
CORNER = (40, 3170, 790, 3590)
ENLARGED = 2.4
DARK = 0.8
THINGS = (
    ("the smaller circle", "smaller circle", (210, 3374, 270, 3442), (250, 3452)),
    ("the larger circle", "larger circle", (271, 3334, 352, 3410), (330, 3418)),
    ("the cylinder", "cylindrical vessel", (112, 3438, 200, 3528), (60, 3540)),
)
NAMED = (("lying figure", (520, 3545)), ("four words in the script of the book", (300, 3176)), ("words in another script", (44, 3222)))
NAME_INK = "#c2185b"


def main() -> None:
    scan = Image.open(SCAN).convert("RGB")
    for said, (left, top, right, bottom) in boxes().items():
        print(f"{said}: {right - left} points wide, {bottom - top} tall (from {left}, {top} to {right}, {bottom})")

    smaller, larger, cylinder = widths()
    print(f"the smaller circle is {smaller / larger:.2f} of the larger one across; the cylinder is {cylinder / larger:.2f} of the larger circle")

    left, top, right, bottom = CORNER
    corner = scan.crop(CORNER).resize((int((right - left) * ENLARGED), int((bottom - top) * ENLARGED)), Image.LANCZOS)
    pen = ImageDraw.Draw(corner)
    font = ImageFont.truetype(figures.MONO, 30)
    for name, (x, y) in [(name, at) for _, name, _, at in THINGS] + list(NAMED):
        pen.text(((x - left) * ENLARGED, (y - top) * ENLARGED), name, font=font, fill=NAME_INK, stroke_width=4, stroke_fill="white")
    corner.save(figures.FOLDER / PICTURE, quality=90)


def boxes() -> dict[str, tuple[int, int, int, int]]:
    grey = np.asarray(Image.open(SCAN).convert("L"), dtype=float) / 255
    return {said: extent(grey, window) for said, _, window, _ in THINGS}


def widths() -> list[int]:
    """
    How wide the smaller circle, the larger circle and the cylinder are, in points of the scan.
    """
    return [right - left for left, _, right, _ in boxes().values()]


def extent(grey: np.ndarray, window: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    left, top, right, bottom = window
    part = grey[top:bottom, left:right]
    rows, columns = np.nonzero(ndimage.binary_opening(part < DARK * np.median(part), structure=np.ones((2, 2))))
    return left + int(columns.min()), top + int(rows.min()), left + int(columns.max()) + 1, top + int(rows.max()) + 1


if __name__ == "__main__":
    main()
