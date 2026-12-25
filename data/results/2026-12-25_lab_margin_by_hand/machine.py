"""
The margin by hand and by section (lab task 18, point 1): a rule of the aid, or a habit of one scribe?

Three things are known about the start of a line: it avoids the start above, the order "what stands under what"
has a direction (`y`, then `d`, then `q`, then a bench), and in Currier A the extra sign of E14 is put when the
word would repeat the start above (`mark_when_needed`). A rule of the aid should be the same in every hand; a
habit may differ.

Machines as in `mark_or_word` and `mark_when_needed` (a line start written as mark + base and read back by the
split of E14, checked on every row).

For every hand (Davis 1 to 5, from the main repo table `starts.tsv`, Zandbergen-Landini) and every kind of page
(the `picture` of the page in `box.sources`): the direction of the sign seen first (`one way`, against line starts
dealt among lines with the same place from the top and the bottom of the paragraph), the pairs that carry it, the
avoidance (pairs with the same start against the dealt), and the mark at a clash (against marks dealt inside the
base).

Plant, in the geometry of every group: line starts dealt, then with a strength a line takes a start whose sign is
the next in a fixed round after the sign above. It says where the count of the direction has any power.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_margin_by_hand/machine.py
"""

from __future__ import annotations

import csv
import sys
import random
import argparse
import importlib.util
from pathlib import Path
from itertools import pairwise
from collections import Counter

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

DEALS = 200
PLANTS = 10
STRENGTH = 0.15
FEWEST_LINES = 80
FEWEST_SIGN = 15
PAIRS = (("y", "d"), ("d", "q"), ("o", "q"), ("q", "ch"), ("q", "sh"))

Paragraph = list[tuple[str, str, str, str]]


def main() -> None:
    parser = argparse.ArgumentParser(description="Line starts by hand and by kind of page.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    ring = lab_machine("2026-12-24_line_start_ring_from_text", "line_start_ring_from_text")
    layers = lab_machine("2026-12-25_mark_or_word", "mark_or_word")
    need = lab_machine("2026-12-25_mark_when_needed", "mark_when_needed")
    harness.attach_voynich_box()
    from box import sources

    picture = {page.name: str(page.picture) for page in sources.pages(reading="zl", kind="P")}
    rows = list(csv.DictReader(layers.STARTS.open(), delimiter="\t"))
    for row in rows:
        assert not row["letter"] or row["letter"] + row["base"] == row["word"]

    groups = [(f"hand {hand}", lambda row, hand=hand: row["hand"] == hand) for hand in "12345"]
    groups += [
        (
            f"{language}, {kind}",
            lambda row, language=language, kind=kind: row["language"] == language and picture.get(row["page"]) == kind,
        )
        for language, kind in sorted({(row["language"], picture.get(row["page"], "?")) for row in rows})
    ]
    print(
        "group               lines   one way z  reach    planted round: z  seen   same start: text / dealt   "
        "marked at a clash: of clashes, dealt, z      " + "   ".join(f"{a} over {b}" for a, b in PAIRS)
    )
    for label, keep in groups:
        paragraphs = bodies_where(layers, rows, keep)
        lines = sum(len(paragraph) for paragraph in paragraphs)
        if lines < FEWEST_LINES:
            continue

        rng = random.Random(f"{args.seed}/{label}")
        own, draws = direction(ring, layers, paragraphs, rng, DEALS)
        found = []
        for _ in range(PLANTS):
            text = planted(layers, paragraphs, rng)
            mine, dealt = direction(ring, layers, text, rng, 50)
            found.append((ring.z_of(mine, dealt), sum(draw >= mine for draw in dealt) / len(dealt)))

        same = need.same_start(paragraphs)
        same_dealt = (
            sum(need.same_start(layers.dealt_layer(paragraphs, 0, lambda rank, line: rank, rng)) for _ in range(DEALS))
            / DEALS
        )
        clashes, marked = need.at_clash(paragraphs)
        marks = [
            need.at_clash(layers.dealt_layer(paragraphs, 1, lambda rank, line: (rank, line[2]), rng), above=paragraphs)[
                1
            ]
            for _ in range(DEALS)
        ]
        pairs = Counter((upper[0], lower[0]) for paragraph in paragraphs for upper, lower in pairwise(paragraph))
        print(
            f"{label:18s}  {lines:5d}   {ring.z_of(own, draws):+5.1f}   {sum(draw >= own for draw in draws):3d}/{DEALS}   "
            f"{sum(z for z, _ in found) / PLANTS:+5.1f}  {sum(reach <= 0.02 for _, reach in found):2d}/{PLANTS}        "
            f"{same:4d} / {same_dealt:6.1f}             {marked:3d} of {clashes:3d}, {sum(marks) / DEALS:5.1f}, {ring.z_of(marked, marks):+5.1f}        "
            + "     ".join(f"{pairs[a, b]:3d}:{pairs[b, a]:<3d}" for a, b in PAIRS),
            flush=True,
        )


def direction(ring, layers, paragraphs: list[Paragraph], rng: random.Random, deals: int) -> tuple[float, list[float]]:
    counts = Counter(line[0] for paragraph in paragraphs for line in paragraph)
    signs = [sign for sign, count in counts.most_common(9) if count >= FEWEST_SIGN]
    own = ring.one_way(ring.table_of(layers.column(paragraphs, 0), signs))
    draws = [
        ring.one_way(
            ring.table_of(layers.column(layers.dealt_layer(paragraphs, 0, lambda rank, line: rank, rng), 0), signs)
        )
        for _ in range(deals)
    ]

    return own, draws


def planted(layers, paragraphs: list[Paragraph], rng: random.Random) -> list[Paragraph]:
    """
    Line starts dealt (places kept), then with the strength a line takes a start of the group whose sign seen
    first is the next in a round of the five most frequent signs after the sign above.
    """
    dealt = layers.dealt_layers(paragraphs, rng)
    pool: dict[str, list] = {}
    for paragraph in dealt:
        for line in paragraph:
            pool.setdefault(line[0], []).append(line)

    order = [sign for sign, _ in Counter(line[0] for paragraph in dealt for line in paragraph).most_common(5)]
    out = []
    for paragraph in dealt:
        written: Paragraph = []
        for line in paragraph:
            if written and written[-1][0] in order and rng.random() < STRENGTH:
                line = rng.choice(pool[order[(order.index(written[-1][0]) + 1) % len(order)]])

            written.append(line)

        out.append(written)

    return out


def bodies_where(layers, rows: list[dict], keep) -> list[Paragraph]:
    """
    Paragraph bodies of the rows kept: lines after the first of every paragraph; a row that is not kept or not a
    plain line start breaks the paragraph.
    """
    paragraphs: list[Paragraph] = []
    current: Paragraph | None = None
    page = None
    for row in rows:
        plain = row["place"] == "1" and row["noise"] == "-" and layers.TOKEN.findall(row["word"])
        if not keep(row) or row["scope"] == "shifted" or not plain or row["page"] != page:
            current = None

        page = row["page"]
        if not keep(row) or not plain:
            continue

        if row["scope"] == "paragraph":
            current = []
            paragraphs.append(current)
        elif row["scope"] == "line" and current is not None:
            base = row["base"] if row["letter"] else row["word"]
            current.append(layers.whole(row["letter"] or "-", layers.TOKEN.findall(base)[0]))

    return [paragraph for paragraph in paragraphs if len(paragraph) > 1]


def lab_machine(run: str, name: str):
    date, rest = run.split("_", 1)
    path = Path(__file__).resolve().parent.parent / f"{date}_lab_{rest}" / "machine.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
