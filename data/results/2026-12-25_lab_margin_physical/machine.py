"""
The step of the line start and the physical line (lab task 18, point 3).

Four questions, each against a machine:

`length`: a hand that steps along the line word by word and starts the next line from where it stands would make
the start of a line depend on how many words the line above has. Count: how much the number of words of the line
above (short, middle or long against the usual line of its page; and odd or even) tells about the start below,
given the start above. The length is taken against the page, because sections differ both in the length of
their lines and in the starts they like. Null: the lengths
dealt among lines with the same start above. Plant: with a strength the start below is the next sign in a round
after the start above when the line above has an even number of words, and the one before when odd.

`first line`: does the rule hold between the first line of a paragraph and the second? Counts on those pairs
where the first line starts with one of the frequent signs: pairs with the same start, and the sum of "over minus
under" from the table of paragraph bodies; null: second lines dealt among second lines.

`page half` and `drawing`: the avoidance (pairs with the same start against line starts dealt with places kept)
and the direction for pairs in the upper and the lower half of the page, and for pairs where one of the two lines
is broken by a drawing against the rest. A habit of the eye could weaken; a machine should not.

Machine as in `mark_or_word` (a line start = mark + base, the split of E14, checked on every row). Data: the main
repo table `starts.tsv` (Zandbergen-Landini).

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_margin_physical/machine.py
"""

from __future__ import annotations

import csv
import sys
import math
import random
import argparse
import importlib.util
from pathlib import Path
from collections import Counter

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

DEALS = 300
PLANTS = 20
STRENGTH = 0.2
SIGNS = ("d", "y", "s", "q", "o", "t", "sh", "ch", "l")

Pair = dict


def main() -> None:
    parser = argparse.ArgumentParser(description="The step of the line start against the physical line.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    ring = lab_machine("2026-12-24_line_start_ring_from_text", "line_start_ring_from_text")
    layers = lab_machine("2026-12-25_mark_or_word", "mark_or_word")
    rows = list(csv.DictReader(layers.STARTS.open(), delimiter="\t"))
    for row in rows:
        assert not row["letter"] or row["letter"] + row["base"] == row["word"]

    for language in ("B", "A"):
        rng = random.Random(f"{args.seed}/{language}")
        body, head = pairs_of(layers, rows, language)
        print(
            f"{language}: {len(body)} pairs of body lines one under the other, {len(head)} pairs first line -> second line"
        )
        for label, key in (("short / middle / long", "length"), ("odd / even", "parity")):
            own = told(body, key)
            draws = [told(dealt_key(body, key, rng), key) for _ in range(DEALS)]
            seen = []
            for _ in range(PLANTS):
                plant = planted(body, key, rng)
                mine = told(plant, key)
                again = [told(dealt_key(plant, key, rng), key) for _ in range(60)]
                seen.append(sum(value >= mine for value in again) <= 1)

            print(
                f"  length of the line above ({label}) tells about the start below: {own * 1000:5.1f} mbit, dealt "
                f"{sum(draws) / DEALS * 1000:5.1f}, z {ring.z_of(own, draws):+5.1f}, reach {sum(d >= own for d in draws)}/{DEALS}; "
                f"planted seen {sum(seen)}/{PLANTS}"
            )

        skew = skew_of(ring, body)
        for label, pairs in (
            ("first line -> second line", head),
            ("body, upper half of the page", [pair for pair in body if pair["half"] == 0]),
            ("body, lower half of the page", [pair for pair in body if pair["half"] == 1]),
            ("body, a drawing in one of the lines", [pair for pair in body if pair["drawing"]]),
            ("body, no drawing", [pair for pair in body if not pair["drawing"]]),
        ):
            same = sum(pair["upper"] == pair["lower"] for pair in pairs)
            way = sum(skew.get((pair["upper"], pair["lower"]), 0.0) for pair in pairs)
            sames = []
            ways = []
            for _ in range(DEALS):
                dealt = dealt_lower(pairs, rng)
                sames.append(sum(pair["upper"] == pair["lower"] for pair in dealt))
                ways.append(sum(skew.get((pair["upper"], pair["lower"]), 0.0) for pair in dealt))

            print(
                f"  {label:36s} {len(pairs):5d} pairs   same start {same:4d} against {sum(sames) / DEALS:6.1f} "
                f"(ratio {same / max(1e-9, sum(sames) / DEALS):.2f}, z {ring.z_of(same, sames):+5.1f})   direction of the "
                f"body table {way:+7.1f}, z {ring.z_of(way, ways):+5.1f}, reach {sum(value >= way for value in ways)}/{DEALS}"
            )

        print(flush=True)


def told(pairs: list[Pair], key: str) -> float:
    """
    How much the key of the line above tells about the start below, given the start above (bits).
    """
    joint = Counter((pair["upper"], pair[key], pair["lower"]) for pair in pairs)
    upper_key = Counter((pair["upper"], pair[key]) for pair in pairs)
    upper_lower = Counter((pair["upper"], pair["lower"]) for pair in pairs)
    upper = Counter(pair["upper"] for pair in pairs)
    total = len(pairs)

    return sum(
        count / total * math.log2(count * upper[a] / (upper_key[a, k] * upper_lower[a, b]))
        for (a, k, b), count in joint.items()
    )


def dealt_key(pairs: list[Pair], key: str, rng: random.Random) -> list[Pair]:
    """
    The key dealt among pairs with the same start above.
    """
    groups: dict[str, list] = {}
    for pair in pairs:
        groups.setdefault(pair["upper"], []).append(pair[key])

    for found in groups.values():
        rng.shuffle(found)

    return [{**pair, key: groups[pair["upper"]].pop()} for pair in pairs]


def dealt_lower(pairs: list[Pair], rng: random.Random) -> list[Pair]:
    """
    The starts below dealt among pairs with the same place of the lower line from the top and the bottom.
    """
    groups: dict[tuple, list] = {}
    for pair in pairs:
        groups.setdefault(pair["places"], []).append(pair["lower"])

    for found in groups.values():
        rng.shuffle(found)

    return [{**pair, "lower": groups[pair["places"]].pop()} for pair in pairs]


def planted(pairs: list[Pair], key: str, rng: random.Random) -> list[Pair]:
    out = []
    for pair in dealt_lower(pairs, rng):
        if pair["upper"] in SIGNS and rng.random() < STRENGTH:
            step = 1 if pair[key] in (0, 2) else -1
            pair = {**pair, "lower": SIGNS[(SIGNS.index(pair["upper"]) + step) % len(SIGNS)]}

        out.append(pair)

    return out


def skew_of(ring, pairs: list[Pair]) -> dict[tuple[str, str], float]:
    counts = Counter((pair["upper"], pair["lower"]) for pair in pairs)

    return {
        (a, b): (counts[a, b] - counts[b, a]) / math.sqrt(counts[a, b] + counts[b, a] + 1)
        for a in SIGNS
        for b in SIGNS
        if a != b
    }


def pairs_of(layers, rows: list[dict], language: str) -> tuple[list[Pair], list[Pair]]:
    """
    Pairs of lines one under the other inside paragraph bodies, and pairs first line -> second line; with the sign
    seen first in both, the length of the upper line and where the pair stands.
    """
    last_on_page = Counter()
    for row in rows:
        last_on_page[row["page"]] = max(last_on_page[row["page"]], int(row["locus_no"]))

    paragraphs: list[list[dict]] = []
    current: list[dict] | None = None
    page = None
    for row in rows:
        plain = row["place"] == "1" and row["noise"] == "-" and layers.TOKEN.findall(row["word"])
        if row["language"] != language or row["scope"] == "shifted" or not plain or row["page"] != page:
            current = None

        page = row["page"]
        if row["language"] != language or not plain:
            continue

        if row["scope"] == "paragraph":
            current = [row]
            paragraphs.append(current)
        elif row["scope"] == "line" and current is not None:
            current.append(row)

    on_page: dict[str, list[int]] = {}
    for paragraph in paragraphs:
        for row in paragraph:
            on_page.setdefault(row["page"], []).append(int(row["line_words"]))

    middle = {name: sorted(found)[len(found) // 2] for name, found in on_page.items()}
    body = []
    head = []
    for paragraph in paragraphs:
        for rank in range(1, len(paragraph)):
            upper, lower = paragraph[rank - 1], paragraph[rank]
            words = int(upper["line_words"])
            pair = {
                "upper": layers.TOKEN.findall(upper["word"])[0],
                "lower": layers.TOKEN.findall(lower["word"])[0],
                "length": 0 if words < middle[upper["page"]] - 1 else (2 if words > middle[upper["page"]] + 1 else 1),
                "parity": words % 2,
                "half": int(int(lower["locus_no"]) * 2 > last_on_page[lower["page"]]),
                "drawing": "<->" in upper["zl_line"] or "<->" in lower["zl_line"],
                "places": (min(rank - 1, 2), min(len(paragraph) - 1 - rank, 2)),
            }
            if rank == 1:
                if pair["upper"] in SIGNS:
                    head.append(pair)
            else:
                body.append(pair)

    return body, head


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
