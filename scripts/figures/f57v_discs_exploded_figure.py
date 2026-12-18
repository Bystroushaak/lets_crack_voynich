"""
The picture at the top of README.md: the wheel of f57v with our Latin reading over the scan on the left, and on
the right the same four rings drawn as four separate discs on one pivot, exploded upwards (ring 1, the largest,
at the bottom; ring 4 with the centre on top), each with its items at their measured angles and one thread
across all of them.

Schematic   The discs are an illustration of one possible layout (every ring its own disc), not a claim about
            how the wheel was built; the texts are RemoteFox's reading (box.sources.wheel.items), placed at the
            middle of each item's measured arc, so their order and spacing follow the scan.

Run from the repository root: PYTHONPATH=scripts python3 scripts/figures/f57v_discs_exploded_figure.py
"""

import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from PIL import Image

from box.sources import wheel

ROOT = Path(__file__).resolve().parents[2]
SCAN = ROOT / "images/teorie/f57v_kolo_sken_s_prepisem.jpg"
OUT = ROOT / "images/teorie/f57v_discs_exploded.png"
BACKGROUND = "#faf6ee"
PARCHMENT = "#efe4cc"
SIDE = "#e6d6b4"
CENTRE = "#f3ead6"
INK = "#3b2a1a"
ROW = "#8b1e1e"
EDGE = "#8a6d45"
PIVOT = "#5a4630"
THREAD = "#b0302a"
SQUASH = 0.36  # how flat a tilted disc looks
SCALE = 1 / 1200  # points of the scan to units of the drawing
THREAD_ANGLE = 135

# ring, height, outer and inner radius of the disc, radius of its text (points of the scan), font size, colour
DISCS = (
    (1, -0.80, 1464, 1030, 1128, 6.5, INK),
    (2, -0.05, 1010, 830, 922, 8, ROW),
    (3, 0.62, 815, 650, 734, 6.5, INK),
    (4, 1.22, 640, 480, 560, 6.5, INK),
)
LABELS = {
    1: "ring 1",
    2: "ring 2:\nthe 17-sign row,\nfour times (red)",
    3: "ring 3",
    4: "ring 4\nand the centre",
}


def ellipse(y: float, radius: float) -> list[tuple[float, float]]:
    return [(radius * math.sin(math.radians(t)), y + SQUASH * radius * math.cos(math.radians(t))) for t in range(360)]


def disc(ax, y: float, outer: float, inner: float, z: float) -> None:
    ax.add_patch(Polygon(ellipse(y - 0.03, outer), closed=True, fc=SIDE, ec=EDGE, lw=1.0, zorder=z - 0.2))
    ax.add_patch(Polygon(ellipse(y, outer), closed=True, fc=PARCHMENT, ec=EDGE, lw=1.2, zorder=z))
    ax.add_patch(Polygon(ellipse(y, inner), closed=True, fc="none", ec=EDGE, lw=0.8, zorder=z + 0.05))


def ring_text(ax, ring: int, y: float, radius: float, size: float, colour: str, z: float) -> None:
    for item in wheel.items(ring):
        angle = math.radians((item.start + ((item.end - item.start) % 360) / 2) % 360)
        text = item.text.replace("@", "").replace(";", "")
        ax.text(radius * math.sin(angle), y + SQUASH * radius * math.cos(angle), text, ha="center", va="center",
                fontsize=size, color=colour, family="DejaVu Sans Mono", zorder=z + 0.1)


def main() -> None:
    fig = plt.figure(figsize=(16, 8.4), dpi=110, facecolor=BACKGROUND)
    left = fig.add_axes([0.01, 0.02, 0.44, 0.96])
    left.imshow(Image.open(SCAN).convert("RGB"))
    left.axis("off")

    ax = fig.add_axes([0.45, 0.0, 0.55, 1.0])
    ax.set_xlim(-1.95, 1.3)
    ax.set_ylim(-1.38, 1.6)
    ax.set_aspect("equal")
    ax.axis("off")

    label = dict(fontsize=11, color="#2b2b2b", family="DejaVu Sans", va="center")
    thread = math.radians(THREAD_ANGLE)
    for level, (ring, y, outer, inner, text_radius, size, colour) in enumerate(DISCS):
        z = 1 + 2 * level
        disc(ax, y, outer * SCALE, inner * SCALE, z)
        if ring == 4:
            ax.add_patch(Polygon(ellipse(y, inner * SCALE), closed=True, fc=CENTRE, ec=EDGE, lw=0.8, zorder=z + 0.2))
        ring_text(ax, ring, y, text_radius * SCALE, size, colour, z + 0.2)
        reach = outer * SCALE * 1.02
        ax.plot([0, reach * math.sin(thread)], [y, y + SQUASH * reach * math.cos(thread)], color=THREAD, lw=1.4,
                zorder=z + 0.5)
        top = DISCS[level + 1][1] if level + 1 < len(DISCS) else y + 0.28
        ax.plot([0, 0], [y, top], color=PIVOT, lw=2.2, zorder=z + 1)
        ax.text(-1.9, y, LABELS[ring], **label)

    ax.text(0.05, DISCS[-1][1] + 0.25, "pivot", fontsize=10, color=PIVOT)
    ax.text(0.0, -1.32, "schematic, exploded; one possible layout (1|2|3|4)", fontsize=9, color="#7a6a55",
            style="italic", ha="center")
    fig.savefig(OUT, facecolor=BACKGROUND)
    print(OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
