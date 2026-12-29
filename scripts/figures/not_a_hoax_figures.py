"""
English overview figures for NOT_A_HOAX.md:
1. not_a_hoax_gibberish.png — human-invented gibberish vs. 481 real texts vs. Voynich (C9, C4) + 3 corrections in 38k words (P35);
2. not_a_hoax_word_lock.png — internal combination-lock slot grammar of Voynich words (A1, A3, A4, A7, A12, A30, I225);
3. not_a_hoax_grammar_rails.png — four-station word railway & forbidden neighbor moves illustrated with real parchment glyphs;
4. not_a_hoax_seam_paradox.png — zero word-to-word prediction vs. strong character seam that resets at every line end (F1, C14, D1, D2, D5, E1);
5. not_a_hoax_line_xray.png — X-ray of real manuscript line f76v.8 showing slot bricks and cross-word seams chaining on parchment;
6. not_a_hoax_drift_and_cipher.png — left-to-right line drift (I95, I96), page-to-page stroke drift (I202, I220), and why leaked structure characterizes a 15th-century mechanical cipher.

Run from the repository root:
  ~/voynich_venv/bin/python3 scripts/figures/not_a_hoax_figures.py
"""

from __future__ import annotations

import io
import argparse
from pathlib import Path

import numpy
import matplotlib
from PIL import Image
from matplotlib import pyplot
from matplotlib.patches import Rectangle
from matplotlib.offsetbox import OffsetImage
from matplotlib.patches import FancyBboxPatch
from matplotlib.offsetbox import AnnotationBbox
from matplotlib.patches import FancyArrowPatch

matplotlib.use("Agg")

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = REPO_ROOT / "images" / "teorie"
ABECEDA_DIR = REPO_ROOT / "images" / "abeceda"
LINE_F76V8_CROP = REPO_ROOT / "images" / "paralely" / "f76v.8.jpg"
CORRECTION_CROP = REPO_ROOT / "images" / "opravy" / "f81v.13.jpg"

INK = "#222222"
MUTED = "#5c574f"
PAPER = "#fbf8f1"
CARD_BG = "#ffffff"
BORDER = "#d8d0c3"
RED = "#c9182b"
BLUE = "#1f5fd1"
TEAL = "#0f766e"
GREEN = "#1e8449"
AMBER = "#c96a00"
VIOLET = "#7b2cbf"
SLATE = "#334155"


def main() -> None:
    """Generate all four English illustrations for NOT_A_HOAX.md."""
    parser = argparse.ArgumentParser(description="Generate English illustrations for NOT_A_HOAX.md.")
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR, help="output directory for PNG pictures")
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    paths = [
        draw_gibberish_figure(args.out_dir / "not_a_hoax_gibberish.png"),
        draw_word_lock_figure(args.out_dir / "not_a_hoax_word_lock.png"),
        draw_grammar_rails_figure(args.out_dir / "not_a_hoax_grammar_rails.png"),
        draw_seam_paradox_figure(args.out_dir / "not_a_hoax_seam_paradox.png"),
        draw_line_xray_figure(args.out_dir / "not_a_hoax_line_xray.png"),
        draw_drift_and_cipher_figure(args.out_dir / "not_a_hoax_drift_and_cipher.png"),
    ]
    for path in paths:
        print(f"wrote {path.relative_to(REPO_ROOT)}")


def draw_gibberish_figure(out: Path) -> Path:
    """Compare human-invented gibberish, 481 historical books, and Voynich alongside scribal fluency."""
    figure = pyplot.figure(figsize=(12.8, 5.8), dpi=130, facecolor=PAPER)
    grid = figure.add_gridspec(
        1, 2, width_ratios=(1.32, 1.0), left=0.02, right=0.98, top=0.86, bottom=0.05, wspace=0.06
    )
    left_ax = figure.add_subplot(grid[0, 0], facecolor=PAPER)
    right_ax = figure.add_subplot(grid[0, 1], facecolor=PAPER)

    figure.suptitle(
        "1. Vocabulary Discipline & Scribal Fluency: Human Gibberish vs. 481 Texts vs. Voynich",
        fontsize=13.1,
        fontweight="bold",
        color=INK,
        x=0.02,
        ha="left",
        y=0.955,
    )
    figure.text(
        0.02,
        0.902,
        "Left: unique word share in 150-word windows (FAKTA C9, Gaskell & Bowern 2022 data vs. 481 texts).   Right: 5 scribes, 3 certain + 13 possible corrections in 5,225 loci (P35).",
        fontsize=8.75,
        color=MUTED,
    )

    left_ax.axis("off")
    left_ax.set_xlim(0, 10)
    left_ax.set_ylim(0, 10)
    left_ax.add_patch(
        FancyBboxPatch(
            (0.1, 0.2),
            9.8,
            9.5,
            boxstyle="round,pad=0.08,rounding_size=0.20",
            facecolor=CARD_BG,
            edgecolor=BORDER,
            linewidth=1.2,
        )
    )
    left_ax.text(
        0.42,
        9.10,
        "Unique words per 150-word window (40% = loops, 100% = all unique)",
        fontsize=9.0,
        fontweight="bold",
        color=INK,
    )

    def scale_x(pct: float) -> float:
        return 0.75 + (pct - 40.0) / 60.0 * 8.50

    for pct in (40, 50, 60, 70, 80, 90, 100):
        xx = scale_x(float(pct))
        left_ax.plot([xx, xx], [2.25, 8.35], color="#ebe6dc", linewidth=0.9, zorder=1)
        left_ax.text(xx, 1.88, f"{pct}%", fontsize=8.0, color=MUTED, ha="center", va="center")

    bands = (
        (
            "36 humans inventing gibberish",
            47.0,
            98.0,
            81.0,
            RED,
            "#fdecef",
            7.35,
            "47%–98% (median 81%; 16/36 in text band)",
        ),
        (
            "481 real historical texts",
            57.0,
            82.0,
            67.0,
            BLUE,
            "#eaf2ff",
            5.35,
            "Natural text band: 57%–82% (median 67%)",
        ),
        (
            "Voynich manuscript (C9)",
            57.0,
            72.0,
            None,
            TEAL,
            "#e6f7f5",
            3.35,
            "Voynich range: 57%–72% (inside text band)",
        ),
    )
    for label, lo, hi, med, colour, tint, yy, note in bands:
        x0, x1 = scale_x(lo), scale_x(hi)
        left_ax.text(0.75, yy + 0.66, label, fontsize=8.7, fontweight="bold", color=colour)
        left_ax.text(9.25, yy + 0.66, note, fontsize=7.85, color=MUTED, ha="right")
        left_ax.add_patch(
            FancyBboxPatch(
                (x0, yy - 0.25),
                x1 - x0,
                0.54,
                boxstyle="round,pad=0.02,rounding_size=0.12",
                facecolor=tint,
                edgecolor=colour,
                linewidth=1.5,
                zorder=2,
            )
        )
        if med is not None:
            xm = scale_x(med)
            left_ax.plot([xm, xm], [yy - 0.33, yy + 0.37], color=colour, linewidth=2.6, zorder=3)
            left_ax.scatter([xm], [yy + 0.02], color=colour, s=38, zorder=4)

    left_ax.add_patch(
        FancyBboxPatch(
            (0.55, 0.48),
            8.90,
            0.96,
            boxstyle="round,pad=0.04,rounding_size=0.12",
            facecolor="#faf7f0",
            edgecolor=BORDER,
            linewidth=0.9,
        )
    )
    left_ax.text(
        0.72,
        0.96,
        "Top 10 words share (C4):  Voynich 20–23%  ·  Italian 20%  ·  Castilian 24%  ·  Latin 16%",
        fontsize=7.85,
        fontweight="bold",
        color=INK,
        va="center",
    )

    right_ax.axis("off")
    right_ax.set_xlim(0, 10)
    right_ax.set_ylim(0, 10)
    right_ax.add_patch(
        FancyBboxPatch(
            (0.1, 0.2),
            9.8,
            9.5,
            boxstyle="round,pad=0.08,rounding_size=0.20",
            facecolor=CARD_BG,
            edgecolor=BORDER,
            linewidth=1.2,
        )
    )
    right_ax.text(
        0.48, 9.10, "Fluent multi-person execution, not hesitant doodling", fontsize=9.5, fontweight="bold", color=INK
    )

    stats = (
        ("5", "distinct scribes\n(Hands 1–5, Davis 2020)", BLUE, "#eef4ff", 0.50),
        ("35k–39k", "35,057 paragraph words\n(39,008 all loci, I235)", TEAL, "#e6f7f5", 3.68),
        ("3 (+13)", "certain (+possible)\ncorrections (P35)", RED, "#fdecef", 6.86),
    )
    for big, desc, colour, tint, sx in stats:
        right_ax.add_patch(
            FancyBboxPatch(
                (sx, 6.45),
                2.68,
                2.15,
                boxstyle="round,pad=0.04,rounding_size=0.14",
                facecolor=tint,
                edgecolor=colour,
                linewidth=1.1,
            )
        )
        right_ax.text(sx + 1.34, 7.82, big, fontsize=16.0, fontweight="bold", color=colour, ha="center", va="center")
        right_ax.text(sx + 1.34, 6.95, desc, fontsize=7.6, color=INK, ha="center", va="center")

    if CORRECTION_CROP.is_file():
        crop_img = Image.open(CORRECTION_CROP).convert("RGB")
        inset = right_ax.inset_axes([0.06, 0.23, 0.88, 0.35])
        inset.imshow(crop_img)
        inset.set_xticks([])
        inset.set_yticks([])
        for spine in inset.spines.values():
            spine.set_edgecolor(BORDER)
            spine.set_linewidth(1.0)

    right_ax.text(
        0.46,
        1.58,
        "Above: f81v.13 — 1 of 3 certain corrections (+13 possible) in 5,225 loci (opravy.md).",
        fontsize=7.35,
        fontweight="bold",
        color=MUTED,
    )
    right_ax.text(
        0.46,
        0.84,
        "Gaskell & Bowern volunteers also fail Voynich B's cross-word seam (volunteer median 73 mbit\nvs. Voynich B 207 mbit; only 3 of 35 people reach B's level, FACTS.md).",
        fontsize=7.35,
        color=INK,
        va="center",
    )
    return save_figure(figure, out)


def draw_word_lock_figure(out: Path) -> Path:
    """Draw the visual Lego / combination-lock internal slot grammar of Voynich words."""
    figure, axes = pyplot.subplots(figsize=(12.8, 6.1), dpi=130, facecolor=PAPER)
    figure.subplots_adjust(left=0.015, right=0.985, top=0.87, bottom=0.03)
    axes.set_facecolor(PAPER)
    axes.axis("off")
    axes.set_xlim(0, 26)
    axes.set_ylim(0, 12)

    figure.suptitle(
        "2. Inside Every Word: A Rigid Three-Slot Combination Lock Across the Corpus",
        fontsize=13.2,
        fontweight="bold",
        color=INK,
        x=0.02,
        ha="left",
        y=0.955,
    )
    figure.text(
        0.02,
        0.903,
        "Unlike natural European spelling—or keyboard mashing—characters cannot roam freely. Every word snaps together from fixed positional slots (FAKTA A1–A12, A30, I225).",
        fontsize=8.9,
        color=MUTED,
    )

    axes.add_patch(
        FancyBboxPatch(
            (0.25, 6.25),
            25.5,
            5.35,
            boxstyle="round,pad=0.08,rounding_size=0.22",
            facecolor=CARD_BG,
            edgecolor=BORDER,
            linewidth=1.2,
        )
    )
    axes.text(
        0.75,
        11.00,
        "Anatomy of a Voynich Word:   [ 1. PREFIX ]   +   [ 2. CORE ]   +   [ 3. ENDING ]   =   qokeedy",
        fontsize=10.4,
        fontweight="bold",
        color=INK,
    )

    slots = (
        (
            0.75,
            7.15,
            BLUE,
            "#eef4ff",
            "SLOT 1 · PREFIX (A4)",
            "qo",
            "Allowed: ∅, o-, qo-, q-, d-, y-, s- (FAKTA A4)\nq stands at position 1 in 99.4% of q-words (A1)",
        ),
        (
            8.95,
            7.15,
            VIOLET,
            "#f5edff",
            "SLOT 2 · CORE (4 cores = 45–54%)",
            "k",
            "Gallows (k, t, p, f) or bench (ch, sh, ckh, cth)\n4 cores: 46–49% wheel B (I171; EVA 54% B / 45% A, G11)",
        ),
        (
            17.15,
            7.15,
            TEAL,
            "#e6f7f5",
            "SLOT 3 · ENDING (16 main tails)",
            "eedy",
            "e-run (e, ee) + tail (-dy, -y, -ol, -ar, -or, -al, -am)\nor closed a-family (-ain, -aiin, -air)",
        ),
    )
    for x0, width, colour, tint, header, token, body in slots:
        axes.add_patch(
            FancyBboxPatch(
                (x0, 6.65),
                width,
                3.90,
                boxstyle="round,pad=0.06,rounding_size=0.18",
                facecolor=tint,
                edgecolor=colour,
                linewidth=1.6,
            )
        )
        axes.text(x0 + 0.35, 10.15, header, fontsize=8.5, fontweight="bold", color=colour)
        axes.add_patch(
            FancyBboxPatch(
                (x0 + 2.05, 8.55),
                width - 4.10,
                1.22,
                boxstyle="round,pad=0.04,rounding_size=0.14",
                facecolor="white",
                edgecolor=colour,
                linewidth=1.5,
            )
        )
        axes.text(
            x0 + width / 2,
            9.16,
            token,
            fontsize=18.5,
            fontweight="bold",
            color=colour,
            ha="center",
            va="center",
            family="DejaVu Sans Mono",
        )
        axes.text(x0 + 0.35, 7.45, body, fontsize=7.9, color=INK, va="center")

    for plus_x in (8.42, 16.62):
        axes.text(plus_x, 8.90, "+", fontsize=20, fontweight="bold", color=MUTED, ha="center", va="center")

    rules = (
        (
            0.25,
            RED,
            "#fff5f5",
            "'q' Is Pinned to Position 1",
            "99.4%",
            "of all 5,434 q-words have q as the very first letter.\nMiddle or end of a word: 0.6% (FAKTA A1).",
        ),
        (
            6.70,
            TEAL,
            "#eefbf8",
            "'n' & 'm' Are Pinned to the End",
            "98.8% / 96.2%",
            "word-final rate for n and m (A1). Words in -am sit\n27× more often at the end of a line than inside (A30).",
        ),
        (
            13.15,
            VIOLET,
            "#f8f2ff",
            "One Gallows & Strict Neighbors",
            "~99%",
            "have ≤ 1 gallows (2× is 1%, A7). After k, e is 39%;\nafter p, <1% (A12). i-runs: 95.4% in n/r (I225).",
        ),
        (
            19.60,
            AMBER,
            "#fff9ec",
            "Overall Positional Rigidity",
            "0.80",
            "Above European prose (0.58–0.71); matched by Viet.\n0.80 & Sanskrit 0.81; Chinese syllables 0.96 (A3).",
        ),
    )
    for x0, colour, tint, title, metric, detail in rules:
        axes.add_patch(
            FancyBboxPatch(
                (x0, 0.35),
                6.15,
                5.40,
                boxstyle="round,pad=0.06,rounding_size=0.20",
                facecolor=CARD_BG,
                edgecolor=colour,
                linewidth=1.4,
            )
        )
        axes.add_patch(
            FancyBboxPatch(
                (x0 + 0.06, 4.55),
                6.03,
                1.14,
                boxstyle="round,pad=0.03,rounding_size=0.16",
                facecolor=tint,
                edgecolor="none",
            )
        )
        axes.text(x0 + 0.32, 5.12, title, fontsize=8.8, fontweight="bold", color=colour, va="center")
        axes.text(x0 + 3.07, 3.35, metric, fontsize=16.5, fontweight="bold", color=colour, ha="center", va="center")
        axes.text(x0 + 0.28, 1.48, detail, fontsize=7.0, color=INK, va="center")

    return save_figure(figure, out)


def draw_seam_paradox_figure(out: Path) -> Path:
    """Draw the zero word-prediction vs. strong cross-word character seam paradox and line-end shutoff."""
    figure = pyplot.figure(figsize=(12.8, 6.2), dpi=130, facecolor=PAPER)
    grid = figure.add_gridspec(
        2,
        2,
        height_ratios=(1.05, 1.15),
        width_ratios=(1.15, 1.0),
        left=0.02,
        right=0.98,
        top=0.86,
        bottom=0.05,
        hspace=0.18,
        wspace=0.06,
    )
    top_ax = figure.add_subplot(grid[0, :], facecolor=PAPER)
    bot_left = figure.add_subplot(grid[1, 0], facecolor=PAPER)
    bot_right = figure.add_subplot(grid[1, 1], facecolor=PAPER)

    figure.suptitle(
        "3. The Seam Paradox: Near-Zero Word Prediction Paired With a Strong Last-Letter Seam",
        fontsize=13.0,
        fontweight="bold",
        color=INK,
        x=0.02,
        ha="left",
        y=0.955,
    )
    figure.text(
        0.02,
        0.903,
        "Across 84 language groups, no text combines Voynich's near-zero word gain with a large last-sign seam that collapses to 4–5 mbit at every line break.",
        fontsize=8.85,
        color=MUTED,
    )

    top_ax.axis("off")
    top_ax.set_xlim(0, 24)
    top_ax.set_ylim(0, 6)
    top_ax.add_patch(
        FancyBboxPatch(
            (0.1, 0.15),
            23.8,
            5.65,
            boxstyle="round,pad=0.08,rounding_size=0.20",
            facecolor=CARD_BG,
            edgecolor=BORDER,
            linewidth=1.2,
        )
    )

    top_ax.add_patch(
        FancyBboxPatch(
            (1.3, 1.55),
            5.6,
            2.20,
            boxstyle="round,pad=0.06,rounding_size=0.16",
            facecolor="#f4f6fa",
            edgecolor=SLATE,
            linewidth=1.4,
        )
    )
    top_ax.text(
        3.55,
        2.65,
        "shed",
        fontsize=20,
        fontweight="bold",
        color=SLATE,
        ha="right",
        va="center",
        family="DejaVu Sans Mono",
    )
    top_ax.add_patch(
        FancyBboxPatch(
            (5.35, 1.82),
            1.25,
            1.66,
            boxstyle="round,pad=0.03,rounding_size=0.12",
            facecolor="#fdecef",
            edgecolor=RED,
            linewidth=1.6,
        )
    )
    top_ax.text(
        5.97, 2.65, "y", fontsize=20, fontweight="bold", color=RED, ha="center", va="center", family="DejaVu Sans Mono"
    )
    top_ax.text(4.10, 1.05, "WORD 1", fontsize=8.2, fontweight="bold", color=MUTED, ha="center")

    top_ax.add_patch(
        FancyBboxPatch(
            (10.9, 1.55),
            6.9,
            2.20,
            boxstyle="round,pad=0.06,rounding_size=0.16",
            facecolor="#f4f6fa",
            edgecolor=SLATE,
            linewidth=1.4,
        )
    )
    top_ax.add_patch(
        FancyBboxPatch(
            (11.15, 1.82),
            1.95,
            1.66,
            boxstyle="round,pad=0.03,rounding_size=0.12",
            facecolor="#fdecef",
            edgecolor=RED,
            linewidth=1.6,
        )
    )
    top_ax.text(
        12.12,
        2.65,
        "qo",
        fontsize=20,
        fontweight="bold",
        color=RED,
        ha="center",
        va="center",
        family="DejaVu Sans Mono",
    )
    top_ax.text(
        13.25,
        2.65,
        "keedy",
        fontsize=20,
        fontweight="bold",
        color=SLATE,
        ha="left",
        va="center",
        family="DejaVu Sans Mono",
    )
    top_ax.text(14.35, 1.05, "WORD 2", fontsize=8.2, fontweight="bold", color=MUTED, ha="center")

    top_ax.add_patch(
        FancyArrowPatch(
            (4.1, 3.84),
            (14.3, 3.84),
            connectionstyle="arc3,rad=-0.08",
            arrowstyle="-|>",
            mutation_scale=14,
            color="#94a3b8",
            linewidth=1.8,
            linestyle="--",
        )
    )
    top_ax.text(
        9.2,
        5.28,
        "Whole Word 1  →  Whole Word 2:   0.003–0.005 bits  (NEAR ZERO)",
        fontsize=9.1,
        fontweight="bold",
        color=SLATE,
        ha="center",
    )
    top_ax.text(
        9.2,
        4.76,
        "503 texts in 84 language groups: median 0.250, lowest 0.020 (0.012 in C14; 0 of 84 reach Voynich, F1)",
        fontsize=7.75,
        color=MUTED,
        ha="center",
    )

    top_ax.add_patch(
        FancyArrowPatch((6.65, 2.65), (11.08, 2.65), arrowstyle="-|>", mutation_scale=16, color=RED, linewidth=2.5)
    )
    top_ax.text(8.86, 3.12, "SEAM: 0.24–0.26 bits (B)", fontsize=8.5, fontweight="bold", color=RED, ha="center")
    top_ax.text(
        8.86,
        2.08,
        "Last sign / word = 1.38 in B\n(1.54–1.61 in I171; Greek\nmovable ν = 1.37, FAKTA D5)",
        fontsize=7.3,
        color=RED,
        ha="center",
        va="top",
    )

    top_ax.add_patch(
        FancyBboxPatch(
            (18.45, 0.95),
            4.95,
            3.95,
            boxstyle="round,pad=0.06,rounding_size=0.16",
            facecolor="#fff9ec",
            edgecolor=AMBER,
            linewidth=1.2,
        )
    )
    top_ax.text(20.92, 4.35, "Three constraints at once", fontsize=8.6, fontweight="bold", color=AMBER, ha="center")
    top_ax.text(
        18.68,
        2.58,
        "• Word gain 0.003–0.005 bits;\n  lags 2–24 ≤ 0.0164 bits (F26)\n• Last sign steers next prefix\n  (0 of 83 languages in C14)\n• Collapses to 4–5 mbit across\n  every line break (E1).",
        fontsize=7.45,
        color=INK,
        va="center",
    )

    bot_left.axis("off")
    bot_left.set_xlim(0, 10)
    bot_left.set_ylim(0, 6.2)
    bot_left.add_patch(
        FancyBboxPatch(
            (0.1, 0.15),
            9.8,
            5.9,
            boxstyle="round,pad=0.08,rounding_size=0.20",
            facecolor=CARD_BG,
            edgecolor=BORDER,
            linewidth=1.2,
        )
    )
    bot_left.text(
        0.45,
        5.45,
        "Core 'k' prefixes in wheel alphabet (I171; EVA merged in D2)",
        fontsize=9.0,
        fontweight="bold",
        color=INK,
    )

    morph_rows = (
        ("After  …-y  (shedy)", "qok…  (EVA 59%)", 68.0, "68%", RED, 3.95),
        ("After  …-n  (daiin)", "ok…   (EVA 74%)", 66.5, "66–67%", BLUE, 2.45),
        ("After  …-o  (cheo)", "k…    (EVA 53%)", 56.0, "54–58%", TEAL, 0.95),
    )
    for cond, form, pct, pct_label, colour, yy in morph_rows:
        bot_left.text(0.45, yy + 0.42, cond, fontsize=8.1, fontweight="bold", color=INK, family="DejaVu Sans Mono")
        bot_left.text(
            4.25, yy + 0.42, f"→ {form}", fontsize=8.1, fontweight="bold", color=colour, family="DejaVu Sans Mono"
        )
        bot_left.add_patch(Rectangle((0.45, yy - 0.25), 7.65, 0.40, facecolor="#f1efe9", edgecolor="none"))
        bot_left.add_patch(
            Rectangle((0.45, yy - 0.25), 7.65 * (pct / 100.0), 0.40, facecolor=colour, alpha=0.85, edgecolor="none")
        )
        bot_left.text(8.25, yy - 0.05, pct_label, fontsize=8.2, fontweight="bold", color=colour, va="center")

    bot_right.axis("off")
    bot_right.set_xlim(0, 10)
    bot_right.set_ylim(0, 6.2)
    bot_right.add_patch(
        FancyBboxPatch(
            (0.1, 0.15),
            9.8,
            5.9,
            boxstyle="round,pad=0.08,rounding_size=0.20",
            facecolor=CARD_BG,
            edgecolor=BORDER,
            linewidth=1.2,
        )
    )
    bot_right.text(
        0.45,
        5.45,
        "Across every line end, the seam collapses (FAKTA E1)",
        fontsize=9.2,
        fontweight="bold",
        color=INK,
    )
    bot_right.text(
        0.45,
        4.88,
        "Sign → sign linkage in millibits (inside line vs. across line break):",
        fontsize=7.85,
        color=MUTED,
    )

    bars = (
        ("Voynich B: inside a line", 247.0, RED, 3.70, "247 mbit  (A: 138 mbit)"),
        ("Voynich B: across line break", 5.0, RED, 2.70, "5 mbit  (A: 4 mbit)"),
        ("Wrapped Italian: inside line", 67.0, BLUE, 1.55, "67 mbit"),
        ("Wrapped Italian: across break", 44.0, BLUE, 0.65, "44 mbit  (continues)"),
    )
    for label, val, colour, yy, tag in bars:
        bot_right.text(
            0.45, yy + 0.16, label, fontsize=8.0, fontweight="bold" if "5 mbit" in tag else "normal", color=INK
        )
        bar_w = max(0.08, 2.70 * (val / 260.0))
        bot_right.add_patch(Rectangle((4.35, yy - 0.05), bar_w, 0.42, facecolor=colour, alpha=0.85))
        bot_right.text(4.35 + bar_w + 0.14, yy + 0.16, tag, fontsize=7.85, fontweight="bold", color=colour, va="center")

    return save_figure(figure, out)


def draw_drift_and_cipher_figure(out: Path) -> Path:
    """Draw left-to-right line drift + page dial drift and the 3-stage cipher structure comparison."""
    figure = pyplot.figure(figsize=(12.8, 6.1), dpi=130, facecolor=PAPER)
    grid = figure.add_gridspec(
        1, 2, width_ratios=(1.05, 1.18), left=0.055, right=0.985, top=0.84, bottom=0.11, wspace=0.06
    )
    left_ax = figure.add_subplot(grid[0, 0], facecolor=PAPER)
    right_ax = figure.add_subplot(grid[0, 1], facecolor=PAPER)

    figure.suptitle(
        "4. Line-Position Shift, Page Drift, and Why Leaked Structure Points to a Period Mechanism",
        fontsize=12.8,
        fontweight="bold",
        color=INK,
        x=0.02,
        ha="left",
        y=0.955,
    )
    figure.text(
        0.02,
        0.903,
        "Left: measured start-vs-end shift across Hands 1–3 (FAKTA I95 ⚠, I96 ⚠).   Right: page-level state (I202, I219, I220) and cipher structure regimes.",
        fontsize=8.75,
        color=MUTED,
    )

    left_ax.set_facecolor(CARD_BG)
    for spine in ("top", "right"):
        left_ax.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        left_ax.spines[spine].set_color(BORDER)

    positions = [1, 2]
    pos_labels = ["Line start\n(Word 1 in I95 / Word 2 in I96)", "Near line end\n(2nd-to-last word)"]
    a_share = [33.0, 52.0]
    t_share = [27.0, 38.0]

    left_ax.plot(
        positions,
        a_share,
        marker="o",
        markersize=7,
        linewidth=2.6,
        color=RED,
        label="Words with 'a'-family (aiin, ar, al): 33% → 52% (I95 ⚠)",
    )
    left_ax.plot(
        positions,
        t_share,
        marker="s",
        markersize=7,
        linewidth=2.6,
        color=BLUE,
        label="Share of 't' vs 'k' gallows: 27% → 38% (I96 ⚠)",
    )
    left_ax.set_xlim(0.75, 2.25)
    left_ax.set_xticks(positions)
    left_ax.set_xticklabels(pos_labels, fontsize=8.0, color=INK)
    left_ax.set_ylim(20, 62)
    left_ax.set_ylabel("Measured endpoint share across Hands 1–3 (%)", fontsize=8.4, color=INK)
    left_ax.set_title(
        "Measured line-start vs. line-end endpoints (resets on newline)",
        fontsize=9.2,
        fontweight="bold",
        color=INK,
        loc="left",
        pad=10,
    )
    left_ax.grid(axis="y", color="#eee9df", linewidth=0.8)
    left_ax.legend(loc="upper left", fontsize=7.75, frameon=True, facecolor="#fffdf9", edgecolor=BORDER)
    left_ax.annotate(
        "New line: back to 33% & 27%\n(I95 ⚠: tied to place in line,\nnot cumulative state from prior words)",
        xy=(1.03, 32.6),
        xytext=(1.23, 22.3),
        fontsize=7.35,
        fontweight="bold",
        color=TEAL,
        bbox={"boxstyle": "round,pad=0.22", "facecolor": "#e6f7f5", "edgecolor": TEAL},
        arrowprops={"arrowstyle": "->", "color": TEAL, "lw": 1.3},
    )

    right_ax.axis("off")
    right_ax.set_xlim(0, 10)
    right_ax.set_ylim(0, 10)
    right_ax.add_patch(
        FancyBboxPatch(
            (0.05, 0.05),
            9.9,
            9.8,
            boxstyle="round,pad=0.08,rounding_size=0.20",
            facecolor=CARD_BG,
            edgecolor=BORDER,
            linewidth=1.2,
        )
    )
    right_ax.text(
        0.45,
        9.28,
        'Page-level dial drift + Why ciphertext looks like "rule-bound nonsense"',
        fontsize=9.3,
        fontweight="bold",
        color=INK,
    )

    right_ax.add_patch(
        FancyBboxPatch(
            (0.40, 7.15),
            9.20,
            1.75,
            boxstyle="round,pad=0.05,rounding_size=0.14",
            facecolor="#f5edff",
            edgecolor=VIOLET,
            linewidth=1.2,
        )
    )
    right_ax.text(
        0.65, 8.48, "Page-Level State Shift (FAKTA I202, I219, I220):", fontsize=8.4, fontweight="bold", color=VIOLET
    )
    right_ax.text(
        0.65,
        7.70,
        "Counts of 'e' (z = 10–11, Hands 1–3, I219) and 'i' in a-family (z = 32–49 in Hands 2–3; Hand 1 z = 3.1\nundecided, I220) shift by page. Post hoc r(1) = +0.31 to +0.40, r(16) ≈ 0 (I202).",
        fontsize=7.45,
        color=INK,
        va="center",
    )

    tiers = (
        (
            4.85,
            BLUE,
            "#eef4ff",
            "Natural Language (plain prose)",
            "Word grammar: YES   ·   Word-to-word prediction: STRONG (median 0.25 bits, F1)\nResult: directly readable as sentences.",
        ),
        (
            2.65,
            SLATE,
            "#f1f5f9",
            "Modern Cipher (AES / One-Time Pad)",
            "Word grammar: NONE   ·   Word-to-word prediction: ZERO\nResult: flat white noise — hides structure so well you cannot reverse-engineer the device.",
        ),
        (
            0.35,
            GREEN,
            "#ecf9f0",
            "15th-Century Mechanical Cipher (working hypothesis — no tested rule reads it yet)",
            "Word-to-word gain: NEAR ZERO (0.003–0.005 bits, F1 — hides sentence order, as a cipher should)\nInternal structure: HIGH (slot lock, last-sign seam, line reset, page shift = reverse-engineering handle).",
        ),
    )
    for y0, colour, tint, head, desc in tiers:
        h = 1.95 if y0 == 0.35 else 1.80
        right_ax.add_patch(
            FancyBboxPatch(
                (0.40, y0),
                9.20,
                h,
                boxstyle="round,pad=0.05,rounding_size=0.14",
                facecolor=tint,
                edgecolor=colour,
                linewidth=1.4 if y0 == 0.35 else 1.0,
            )
        )
        right_ax.text(0.65, y0 + h - 0.38, head, fontsize=8.5, fontweight="bold", color=colour)
        right_ax.text(0.65, y0 + (h - 0.42) / 2, desc, fontsize=7.3, color=INK, va="center")

    return save_figure(figure, out)


def load_glyph_tile(name: str, target_height: int = 34) -> Image.Image:
    """
    Extract the first clean parchment tile from images/abeceda/<name>.png and scale it to target_height.
    """
    sheet = Image.open(ABECEDA_DIR / f"{name}.png").convert("RGB")
    arr = numpy.array(sheet)
    non_white_cols = numpy.where((arr < 252).any(axis=(0, 2)))[0]
    breaks = numpy.where(numpy.diff(non_white_cols) > 1)[0] + 1
    first_span = numpy.split(non_white_cols, breaks)[0]
    x0, x1 = int(first_span[0]), int(first_span[-1]) + 1
    sub = arr[:, x0:x1, :]
    non_white_rows = numpy.where((sub < 252).any(axis=(1, 2)))[0]
    y0, y1 = int(non_white_rows[0]), int(non_white_rows[-1]) + 1
    tile = Image.fromarray(sub[y0:y1, :, :])
    scale = target_height / max(tile.height, 1)
    new_width = max(round(tile.width * scale), 10)
    return tile.resize((new_width, target_height), Image.Resampling.LANCZOS)


def place_glyph_strip(ax, names: tuple[str, ...], x: float, y: float, height_px: int = 30, zoom: float = 0.62) -> None:
    """
    Composite one or more parchment glyph tiles side by side with a 3px parchment gap and place at (x, y).
    """
    tiles = [load_glyph_tile(name, target_height=height_px) for name in names]
    gap = 4
    total_w = sum(tile.width for tile in tiles) + gap * max(len(tiles) - 1, 0)
    strip = Image.new("RGB", (total_w, height_px), (233, 224, 208))
    cursor = 0
    for tile in tiles:
        strip.paste(tile, (cursor, 0))
        cursor += tile.width + gap
    box = AnnotationBbox(
        OffsetImage(strip, zoom=zoom),
        (x, y),
        frameon=True,
        pad=0.14,
        bboxprops={"edgecolor": "#c8bca6", "facecolor": "#efe8da", "linewidth": 0.8, "boxstyle": "round,pad=0.10"},
    )
    ax.add_artist(box)


def draw_grammar_rails_figure(out: Path) -> Path:
    """
    Draw the four-station word railway map and allowed-vs-forbidden transition cards with real parchment glyphs.
    """
    figure = pyplot.figure(figsize=(13.2, 7.6), dpi=130, facecolor=PAPER)
    ax = figure.add_axes([0.015, 0.02, 0.97, 0.86], facecolor=PAPER)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 62)

    figure.suptitle(
        "Visual Grammar Map: The Four-Station Word Railway & Hard Forbidden Moves",
        fontsize=13.4,
        fontweight="bold",
        color=INK,
        x=0.02,
        ha="left",
        y=0.955,
    )
    figure.text(
        0.02,
        0.908,
        "Actual parchment signs (from the manuscript alphabet) mapped onto the left-to-right positional word grammar across the corpus.",
        fontsize=8.9,
        color=MUTED,
    )

    ax.add_patch(
        FancyBboxPatch(
            (0.6, 24.4),
            98.8,
            36.8,
            boxstyle="round,pad=0.15,rounding_size=0.9",
            facecolor=CARD_BG,
            edgecolor=BORDER,
            linewidth=1.2,
        )
    )
    ax.text(
        2.0,
        59.0,
        "Every Voynich Word Rides Four Positional Stations Left → Right (A1, A4):",
        fontsize=9.8,
        fontweight="bold",
        color=INK,
    )

    stations = (
        (
            1.8,
            22.4,
            BLUE,
            "#eef4ff",
            "1 · PREFIX BUMPER",
            "Steered by previous word's tail",
            (
                (("o",), "o- · default on labels (92%, D9)"),
                (("q", "o"), "qo- · q = 99.4% initial (A1)"),
                (("d", "y", "s"), "d- / y- / s- · line openers (E3)"),
            ),
            "Ø bare start (A4)",
        ),
        (
            26.4,
            23.6,
            VIOLET,
            "#f6effe",
            "2 · CORE / GALLOWS",
            "2× gallows in a word: ~1% (A7)",
            (
                (("k", "t", "p", "f"), "k, t, p, f · tall free gallows"),
                (("ch", "sh"), "ch, sh · bench (bans qo-!)"),
                (("ckh", "cth"), "ckh, cth · gallows IN bench"),
            ),
            "Ø empty core → daiin, dar, ol",
        ),
        (
            52.2,
            22.4,
            AMBER,
            "#fff8eb",
            "3 · VOWEL / STROKES",
            "e (Hands 1–3) & i (Hands 2–3) shift by page",
            (
                (("e", "e"), "e / ee / eo · z = 10–11 by page"),
                (("a", "ii"), "a + 1–3 i · 95.4% in n/r (I225)"),
                (("d",), "-d- link · che-d-y, che-d-ar"),
            ),
            "Ø direct to tail → okal, chor",
        ),
        (
            76.8,
            21.4,
            TEAL,
            "#eaf8f6",
            "4 · TAIL & LINE LOCK",
            "Sets the seam for the next word",
            (
                (("y", "l", "r"), "-y, -l, -r · open line tails"),
                (("n",), "-n · 98.8% final (closes i-runs)"),
                (("m",), "-m · 96.2% final (27× line end!)"),
            ),
            "Ø bare core+e → chee, qokeey",
        ),
    )

    for x0, w, colour, tint, title, sub, rows, bypass in stations:
        ax.add_patch(
            FancyBboxPatch(
                (x0, 26.0),
                w,
                31.4,
                boxstyle="round,pad=0.12,rounding_size=0.8",
                facecolor=tint,
                edgecolor=colour,
                linewidth=1.5,
            )
        )
        ax.text(x0 + 1.1, 55.3, title, fontsize=8.8, fontweight="bold", color=colour)
        ax.text(x0 + 1.1, 53.3, sub, fontsize=7.3, color=MUTED)

        row_ys = (47.8, 39.8, 31.8)
        for (glyphs, label), ry in zip(rows, row_ys):
            ax.add_patch(
                FancyBboxPatch(
                    (x0 + 0.9, ry - 2.7),
                    w - 1.8,
                    6.4,
                    boxstyle="round,pad=0.08,rounding_size=0.55",
                    facecolor=CARD_BG,
                    edgecolor=BORDER,
                    linewidth=0.9,
                )
            )
            place_glyph_strip(ax, glyphs, x0 + w / 2, ry + 1.05, height_px=28, zoom=0.56)
            ax.text(x0 + w / 2, ry - 1.75, label, fontsize=7.25, fontweight="bold", color=INK, ha="center")

        ax.text(x0 + 1.1, 27.2, bypass, fontsize=7.2, style="italic", color=SLATE)

    for arrow_x in (24.35, 50.15, 74.75):
        ax.add_patch(
            FancyArrowPatch(
                (arrow_x, 41.8),
                (arrow_x + 1.9, 41.8),
                arrowstyle="-|>,head_length=5.5,head_width=3.5",
                linewidth=2.0,
                color=SLATE,
            )
        )

    rules = (
        (
            0.6,
            32.0,
            VIOLET,
            "Rule A · Same Slot, Opposite Law (A12)",
            ("k", "e"),
            "k + e  →  keedy (39%)",
            ("p", "e"),
            "p + e  →  *peedy (<1% in EVA)",
            "Both k and p are tall gallows in Station 2, yet k loves e while p demands a bench (pchedy) or o/a.",
        ),
        (
            34.0,
            32.0,
            BLUE,
            "Rule B · Bench Refuses qo- Bumper (D3)",
            ("q", "o", "k"),
            "qo + k  →  qokeedy (standard)",
            ("q", "o", "ch"),
            "qo + ch  →  *qochedy (0–1%, D3)",
            "Plain ch/sh cores stand 99–100% without qo-. To take qo-, a tall gallows must sit in the core.",
        ),
        (
            67.4,
            32.0,
            AMBER,
            "Rule C · The i-Stroke Cage (I225)",
            ("a", "ii", "n"),
            "a + ii + n  →  aiin (95.4% in n/r)",
            ("a", "ii", "k"),
            "a + ii + k/y  →  *aiik (TRAPPED)",
            "Minim runs (i, ii, iii) cannot roam like normal vowels: they are locked inside -ain / -aiin / -air.",
        ),
    )

    for x0, w, colour, title, ok_glyphs, ok_text, bad_glyphs, bad_text, note in rules:
        ax.add_patch(
            FancyBboxPatch(
                (x0, 0.8),
                w,
                22.2,
                boxstyle="round,pad=0.12,rounding_size=0.8",
                facecolor=CARD_BG,
                edgecolor=colour,
                linewidth=1.4,
            )
        )
        ax.text(x0 + 1.2, 20.9, title, fontsize=8.5, fontweight="bold", color=colour)

        ax.add_patch(
            FancyBboxPatch(
                (x0 + 1.0, 14.2),
                w - 2.0,
                5.3,
                boxstyle="round,pad=0.06,rounding_size=0.45",
                facecolor="#ecf9f0",
                edgecolor=GREEN,
                linewidth=1.0,
            )
        )
        ax.text(x0 + 1.5, 16.85, "OK", fontsize=7.5, fontweight="bold", color=GREEN, va="center")
        place_glyph_strip(ax, ok_glyphs, x0 + 7.9, 16.85, height_px=26, zoom=0.46)
        ax.text(x0 + 12.6, 16.85, ok_text, fontsize=7.25, fontweight="bold", color=GREEN, va="center")

        ax.add_patch(
            FancyBboxPatch(
                (x0 + 1.0, 8.0),
                w - 2.0,
                5.3,
                boxstyle="round,pad=0.06,rounding_size=0.45",
                facecolor="#fdf0f2",
                edgecolor=RED,
                linewidth=1.0,
            )
        )
        ax.text(x0 + 1.5, 10.65, "NO", fontsize=7.5, fontweight="bold", color=RED, va="center")
        place_glyph_strip(ax, bad_glyphs, x0 + 7.9, 10.65, height_px=26, zoom=0.46)
        ax.text(x0 + 12.6, 10.65, bad_text, fontsize=7.25, fontweight="bold", color=RED, va="center")

        ax.text(x0 + 1.2, 4.3, "\n".join(wrap_manual(note, 50)), fontsize=7.15, color=INK, va="center")

    return save_figure(figure, out, colors=192)


def wrap_manual(text: str, limit: int) -> list[str]:
    """Wrap a short caption cleanly on word boundaries without importing extra helpers."""
    words = text.split()
    lines: list[str] = []
    current: list[str] = []
    length = 0
    for word in words:
        extra = len(word) + (1 if current else 0)
        if current and length + extra > limit:
            lines.append(" ".join(current))
            current = [word]
            length = len(word)
        else:
            current.append(word)
            length += extra
    if current:
        lines.append(" ".join(current))
    return lines


def draw_line_xray_figure(out: Path) -> Path:
    """
    X-ray six consecutive real words on parchment line f76v.8 into color-coded slot bricks and live seam arrows.
    """
    figure = pyplot.figure(figsize=(13.2, 7.1), dpi=130, facecolor=PAPER)
    ax = figure.add_axes([0.015, 0.02, 0.97, 0.86], facecolor=PAPER)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 58)

    figure.suptitle(
        "X-Ray of a Real Manuscript Line (f76v.8): Slots & Seams Chaining Together on Parchment",
        fontsize=13.3,
        fontweight="bold",
        color=INK,
        x=0.02,
        ha="left",
        y=0.955,
    )
    figure.text(
        0.02,
        0.908,
        "Folio f76v, line 8 (Hand 2): every word snaps into the 4-station grammar while its ending letter steers the next word's opening bumper.",
        fontsize=8.9,
        color=MUTED,
    )

    ax.add_patch(
        FancyBboxPatch(
            (0.6, 17.6),
            98.8,
            39.6,
            boxstyle="round,pad=0.15,rounding_size=0.9",
            facecolor=CARD_BG,
            edgecolor=BORDER,
            linewidth=1.2,
        )
    )
    ax.text(
        2.0,
        54.9,
        "Actual parchment scan (f76v.8, first 6 words) aligned directly above its slot-by-slot decomposition:",
        fontsize=9.3,
        fontweight="bold",
        color=INK,
    )

    strip = Image.open(LINE_F76V8_CROP).convert("RGB").crop((48, 0, 1002, 67))
    strip_ax = figure.add_axes([0.035, 0.635, 0.93, 0.145])
    strip_ax.imshow(strip, aspect="auto")
    strip_ax.set_xticks([])
    strip_ax.set_yticks([])
    for spine in strip_ax.spines.values():
        spine.set_edgecolor("#b8ab96")
        spine.set_linewidth(1.1)

    cut_pixels = (182, 314, 439, 594, 798)
    for cut in cut_pixels:
        strip_ax.axvline(cut, color=RED, linestyle="--", linewidth=1.1, alpha=0.75)

    bounds_px = (0, 182, 314, 439, 594, 798, 954)
    words_spec = (
        (
            "WORD 1",
            "qokeedy",
            (("qo", BLUE, "#eef4ff"), ("k", VIOLET, "#f6effe"), ("ee", AMBER, "#fff8eb"), ("dy", TEAL, "#eaf8f6")),
        ),
        (
            "WORD 2",
            "ochedy",
            (("o", BLUE, "#eef4ff"), ("ch", VIOLET, "#f6effe"), ("e", AMBER, "#fff8eb"), ("dy", TEAL, "#eaf8f6")),
        ),
        ("WORD 3", "roiin", (("r", VIOLET, "#f6effe"), ("o+ii", AMBER, "#fff8eb"), ("n", TEAL, "#eaf8f6"))),
        ("WORD 4", "sheedy", (("sh", VIOLET, "#f6effe"), ("ee", AMBER, "#fff8eb"), ("dy", TEAL, "#eaf8f6"))),
        (
            "WORD 5",
            "qokeedy",
            (("qo", BLUE, "#eef4ff"), ("k", VIOLET, "#f6effe"), ("ee", AMBER, "#fff8eb"), ("dy", TEAL, "#eaf8f6")),
        ),
        (
            "WORD 6",
            "okeedy",
            (("o", BLUE, "#eef4ff"), ("k", VIOLET, "#f6effe"), ("ee", AMBER, "#fff8eb"), ("dy", TEAL, "#eaf8f6")),
        ),
    )

    centers_x: list[float] = []
    left_edges: list[float] = []
    right_edges: list[float] = []
    for idx, (tag, eva, bricks) in enumerate(words_spec):
        x_left = 2.0 + (bounds_px[idx] / 954.0) * 96.0
        x_right = 2.0 + (bounds_px[idx + 1] / 954.0) * 96.0
        cx = (x_left + x_right) / 2
        centers_x.append(cx)
        if idx > 0:
            ax.plot([x_left, x_left], [24.2, 41.2], linestyle="--", linewidth=0.9, color="#d5cbb8")

        ax.text(cx, 39.6, f"{tag}:  {eva}", fontsize=8.3, fontweight="bold", color=INK, ha="center", family="monospace")

        pad = 0.7
        usable_w = (x_right - x_left) - 2 * pad
        gap = 0.45
        brick_w = (usable_w - gap * (len(bricks) - 1)) / len(bricks)
        bx = x_left + pad
        left_edges.append(bx + brick_w * 0.5)
        for b_idx, (b_text, b_col, b_tint) in enumerate(bricks):
            ax.add_patch(
                FancyBboxPatch(
                    (bx, 30.8),
                    brick_w,
                    6.4,
                    boxstyle="round,pad=0.06,rounding_size=0.45",
                    facecolor=b_tint,
                    edgecolor=b_col,
                    linewidth=1.5,
                )
            )
            ax.text(
                bx + brick_w / 2,
                34.0,
                b_text,
                fontsize=8.8 if len(b_text) <= 2 else 7.7,
                fontweight="bold",
                color=b_col,
                ha="center",
                va="center",
                family="monospace",
            )
            if b_idx == len(bricks) - 1:
                right_edges.append(bx + brick_w * 0.5)
            bx += brick_w + gap

    seams = (
        (3, 4, "-y → qok- (68% tendency, I171)", RED),
        (4, 5, "-y → ok- (minority, 1 of 2 here; D2: 29%)", BLUE),
    )
    for i_from, i_to, label, col in seams:
        x_start = right_edges[i_from]
        x_end = left_edges[i_to]
        ax.add_patch(
            FancyArrowPatch(
                (x_start, 30.4),
                (x_end, 30.4),
                connectionstyle="arc3,rad=0.36",
                arrowstyle="-|>,head_length=5,head_width=3",
                linewidth=1.7,
                color=col,
            )
        )
        ax.text((x_start + x_end) / 2, 25.8, label, fontsize=7.3, fontweight="bold", color=col, ha="center")

    ax.text(
        centers_x[1],
        26.3,
        "ochedy: rare <1%\no+ch exception (D3)",
        fontsize=7.1,
        fontweight="bold",
        color=VIOLET,
        ha="center",
        va="center",
    )

    legend_items = (
        (2.4, BLUE, "#eef4ff", "Station 1: Prefix (qo-, o-)"),
        (26.0, VIOLET, "#f6effe", "Station 2: Core (k, ch, sh, r)"),
        (51.5, AMBER, "#fff8eb", "Station 3: Bridge (e, ee, o+ii)"),
        (77.0, TEAL, "#eaf8f6", "Station 4: Tail (-dy, -n)"),
    )
    for lx, lcol, ltint, ltext in legend_items:
        ax.add_patch(
            FancyBboxPatch(
                (lx, 19.0),
                20.5,
                3.4,
                boxstyle="round,pad=0.05,rounding_size=0.4",
                facecolor=ltint,
                edgecolor=lcol,
                linewidth=1.1,
            )
        )
        ax.text(lx + 10.25, 20.7, ltext, fontsize=7.6, fontweight="bold", color=lcol, ha="center", va="center")

    ax.add_patch(
        FancyBboxPatch(
            (0.6, 0.8),
            98.8,
            15.0,
            boxstyle="round,pad=0.15,rounding_size=0.9",
            facecolor="#fffaf0",
            edgecolor=AMBER,
            linewidth=1.3,
        )
    )
    ax.text(
        2.0,
        13.5,
        'Why Linguists Get Tricked: "Three Words" on This Line Are Actually ONE Core Wearing Seam Bumpers (SYNTEZA 1.1)',
        fontsize=9.3,
        fontweight="bold",
        color=AMBER,
    )

    variants = (
        (2.2, "After -y (68% I171 / 59% D2):", "qo", BLUE, "#eef4ff", "k + eedy = qokeedy"),
        (35.0, "After -n (66–67% I171; label 92% D9):", "o", BLUE, "#eef4ff", "k + eedy = okeedy"),
        (69.2, "After -o (54–58% I171 / 53% D2):", "Ø", SLATE, "#f1f5f9", "k + eedy = keedy"),
    )
    for vx, vhead, vpref, vcol, vtint, vrest in variants:
        ax.text(vx, 10.1, vhead, fontsize=7.7, fontweight="bold", color=MUTED)
        ax.add_patch(
            FancyBboxPatch(
                (vx, 5.2),
                4.8,
                3.8,
                boxstyle="round,pad=0.05,rounding_size=0.35",
                facecolor=vtint,
                edgecolor=vcol,
                linewidth=1.3,
            )
        )
        ax.text(
            vx + 2.4,
            7.1,
            vpref,
            fontsize=8.4,
            fontweight="bold",
            color=vcol,
            ha="center",
            va="center",
            family="monospace",
        )
        ax.add_patch(
            FancyBboxPatch(
                (vx + 5.3, 5.2),
                21.8,
                3.8,
                boxstyle="round,pad=0.05,rounding_size=0.35",
                facecolor="#f6effe",
                edgecolor=VIOLET,
                linewidth=1.2,
            )
        )
        ax.text(
            vx + 16.2,
            7.1,
            vrest,
            fontsize=8.1,
            fontweight="bold",
            color=VIOLET,
            ha="center",
            va="center",
            family="monospace",
        )

    ax.text(
        2.2,
        2.7,
        "If qo- and o- were prepositions or articles in a language, the whole previous word would trigger them. Instead, the previous word's final letter\ndecides (qo- after -y holds even on 1x hapaxes: 14% vs 7%, D7)—while whole words have near-zero gain (0.003–0.005 bits, F1; lags 2–24 ≤ 0.0164, F26)!",
        fontsize=7.35,
        color=INK,
        va="center",
    )

    return save_figure(figure, out, colors=192)


def save_figure(figure, out: Path, colors: int = 128) -> Path:
    """Rasterize a matplotlib figure into an optimized quantized PNG."""
    buffer = io.BytesIO()
    figure.savefig(buffer, dpi=figure.dpi, format="png")
    pyplot.close(figure)
    buffer.seek(0)
    Image.open(buffer).convert("RGB").quantize(colors=colors).save(out, optimize=True)
    return out


if __name__ == "__main__":
    main()
