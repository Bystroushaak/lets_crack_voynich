"""
Does the link over a line break (M101 `ee`, M84 `k/t`) survive a null that keeps every word in its place?

`lines`: whole body lines shuffled in the paragraph (M84, M101). It lets the last line of the paragraph,
which has its own endings, stand in the middle. `places`: only the first words of the lines below are
dealt among the breaks of the same paragraph, so both sides keep exactly their own words.
"""

from __future__ import annotations

import re
import sys
import math
import random
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"))

import harness

DEALS = 400

Breaks = list[list[tuple[str, str]]]


def main() -> None:
    for reading in ("zl", "it"):
        paragraphs = [
            [list(line.words) for line in paragraph[1:]]
            for folio in harness.load_b(reading).values()
            for paragraph in folio
            if len(paragraph) >= 4
        ]
        for name in ("ee", "kt"):
            plain = breaks(paragraphs, name)
            print(f"{reading} {name}: {sum(map(len, plain))} breaks")
            for title, measure in (("agreement", agreement), ("information, mbit", information)):
                if name == "ee" and title != "agreement":
                    continue
                real = measure(plain)
                print(f"  {title}: {real:.1f} | lines {compare(real, [measure(shuffled_lines(paragraphs, name, s)) for s in range(DEALS)])}"
                      f" | places {compare(real, [measure(dealt_places(plain, s)) for s in range(DEALS)])}")

        plain = breaks(paragraphs, "ee")
        for share in (0.1, 0.2):
            seen = 0
            for seed in range(12):
                planted = plant(dealt_places(plain, 900 + seed), share, seed)
                real = agreement(planted)
                seen += sum(agreement(dealt_places(planted, s)) >= real for s in range(60)) == 0
            print(f"  PLANT ee held at {share:.0%} of breaks, null places: seen {seen}/12")


def long_run(word: str) -> str:
    return "ee" if "ee" in word else "-"


def gallows(words: list[str]) -> list[str]:
    return [g for w in words for g in re.findall(r"(?<!c)[kt]", w)]


def breaks(paragraphs: list[list[list[str]]], name: str) -> Breaks:
    out = []
    for lines in paragraphs:
        pairs = []
        for above, below in zip(lines, lines[1:]):
            if name == "ee" and above[-1] != below[0]:
                pairs.append((long_run(above[-1]), long_run(below[0])))
            if name == "kt" and gallows(above) and gallows(below):
                pairs.append((gallows(above)[-1], gallows(below)[0]))
        out.append(pairs)
    return out


def shuffled_lines(paragraphs: list[list[list[str]]], name: str, seed: int) -> Breaks:
    rng = random.Random(seed)
    return breaks([rng.sample(lines, len(lines)) for lines in paragraphs], name)


def dealt_places(plain: Breaks, seed: int) -> Breaks:
    rng = random.Random(seed)
    out = []
    for pairs in plain:
        below = [b for _, b in pairs]
        rng.shuffle(below)
        out.append([(a, b) for (a, _), b in zip(pairs, below)])
    return out


def plant(plain: Breaks, share: float, seed: int) -> Breaks:
    rng = random.Random(seed)
    return [[(a, a if rng.random() < share else b) for a, b in pairs] for pairs in plain]


def agreement(plain: Breaks) -> float:
    pairs = [p for paragraph in plain for p in paragraph]
    return 100 * sum(a == b for a, b in pairs) / len(pairs)


def information(plain: Breaks) -> float:
    joint = Counter(p for paragraph in plain for p in paragraph)
    total = sum(joint.values())
    left, right = Counter(), Counter()
    for (a, b), n in joint.items():
        left[a] += n
        right[b] += n
    return 1000 * sum(n / total * math.log2(n * total / (left[a] * right[b])) for (a, b), n in joint.items())


def compare(real: float, dealt: list[float]) -> str:
    mean = sum(dealt) / len(dealt)
    deviation = (sum((d - mean) ** 2 for d in dealt) / len(dealt)) ** 0.5
    return f"{mean:.1f} z {(real - mean) / deviation:+.1f} {sum(d >= real for d in dealt)}/{len(dealt)}"


if __name__ == "__main__":
    main()
