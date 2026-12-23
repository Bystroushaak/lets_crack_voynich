"""
Does the wheel turn while the text is written? Language B, words with a tall sign.

First, how long each part of a word is held: how much more often two words at a distance agree in it than two words of
the same paragraph taken at random. Second, whether the tails go round: the flow a -> b minus b -> a between
neighbouring words of a line, freed of any drift along the line, against lines turned round at random. A ring that
turns one way leaves such a flow; planted texts of the tenth model show how strong it must be to be seen.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_turning.py
"""

import re
import sys
import argparse
import numpy as np
from box import sources
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))

import f66r_54_turning_disc as turning_disc

WORD = re.compile(r"(q?)(o|[ldry]|ch|sh|)([ktpf])(e*)((?!h).+)")
PARTS = ("q", "front", "tall", "run", "back", "tail")
DISTANCES = ((1, 1), (2, 2), (3, 5), (6, 10), (11, 20), (21, 40))
STATES = 12
PLANTS = 20
SHARES = (1.0, 0.5, 0.25)

Word = dict[str, str]
Paragraph = list[tuple[int, Word]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=2000)
    args = parser.parse_args()

    for reading in ("remotefox", "it"):
        paragraphs = [found for page in sources.pages(reading, language="B") for found in map(find_words, page.paragraphs)]
        paragraphs = [paragraph for paragraph in paragraphs if len(paragraph) > 3]
        print(f"\nreading {reading}: {sum(map(len, paragraphs))} words in {len(paragraphs)} paragraphs")
        print_holding(paragraphs)
        for part in ("tail", "tall", "run", "back", "front"):
            print_flow(part, find_lines(paragraphs, part), np.random.default_rng(1), args.rounds)
        if reading == "remotefox":
            print_plants(find_lines(paragraphs, "tail"), np.random.default_rng(2), args.rounds)


def find_words(paragraph: list[list[sources.Word]]) -> Paragraph:
    """Return the words with a tall sign and the number of their line; the first line has its own tall signs."""
    found = []
    for number, line in enumerate(paragraph[1:]):
        for word in line:
            if match := WORD.fullmatch(word.written):
                q, front, tall, run, back = match.groups()
                parts = {"q": q, "front": front, "tall": tall, "run": run, "back": back, "tail": run + back}
                found.append((number, parts))

    return found


def find_lines(paragraphs: list[Paragraph], part: str) -> list[list[str]]:
    lines = {}
    for index, paragraph in enumerate(paragraphs):
        for number, word in paragraph:
            lines.setdefault((index, number), []).append(word[part])

    return [line for line in lines.values() if len(line) > 1]


def print_holding(paragraphs: list[Paragraph]) -> None:
    print("  agreement above that of the paragraph, in points; same line | over a line end, by distance in such words")
    for part in PARTS:
        cells = []
        for low, high in DISTANCES:
            same, over = [], []
            for paragraph in paragraphs:
                values = [word[part] for _, word in paragraph]
                count = len(values)
                expected = sum(n * (n - 1) for n in Counter(values).values()) / (count * (count - 1))
                for distance in range(low, min(high, count - 1) + 1):
                    for i in range(count - distance):
                        excess = (values[i] == values[i + distance]) - expected
                        (same if paragraph[i][0] == paragraph[i + distance][0] else over).append(excess)
            cells.append(f"{low}-{high}: {show_mean(same)}|{show_mean(over)}")
        print(f"    {part:5} {'  '.join(cells)}")


def show_mean(values: list[float]) -> str:
    if len(values) < 200:
        return "    -     "
    mean, error = 100 * np.mean(values), 100 * np.std(values) / len(values) ** 0.5

    return f"{mean:+5.1f}±{error:.1f}"


def print_flow(name: str, lines: list[list[str]], rng: np.random.Generator, rounds: int) -> None:
    states, flows, totals = find_flows(lines)
    real_round, real_drift = split_flow(flows.sum(0)[None], totals)
    turned = rng.choice((-1, 1), size=(rounds, len(flows))) @ flows.reshape(len(flows), -1)
    null_round, null_drift = split_flow(turned.reshape(rounds, *totals.shape), totals)
    print(
        f"  flow of {name:5} round {real_round[0]:.2f} (lines turned {null_round.mean():.2f},"
        f" {(null_round >= real_round[0]).sum()} of {rounds}); drift along the line {real_drift[0]:.2f}"
        f" ({null_drift.mean():.2f}, {(null_drift >= real_drift[0]).sum()} of {rounds})"
    )


def find_flows(lines: list[list[str]]) -> tuple[list[str], np.ndarray, np.ndarray]:
    states = [state for state, _ in Counter(value for line in lines for value in line).most_common(STATES)]
    index = {state: number for number, state in enumerate(states)}
    counts = np.zeros((len(lines), len(states), len(states)))
    for number, line in enumerate(lines):
        for a, b in zip(line, line[1:], strict=False):
            if a in index and b in index:
                counts[number, index[a], index[b]] += 1
    total = counts.sum(0)

    return states, counts - counts.transpose(0, 2, 1), total + total.T


def split_flow(flows: np.ndarray, totals: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Split flows into a drift (every state has a height, all flow goes down) and the rest, which goes round."""
    scaled = flows / np.sqrt(np.maximum(totals, 1))
    size = totals.shape[0]
    height = scaled.mean(2)
    drift = height[:, :, None] - height[:, None, :]
    pairs = size * (size - 1)

    return ((scaled - drift) ** 2).sum((1, 2)) / pairs, (drift**2).sum((1, 2)) / pairs


def print_plants(lines: list[list[str]], rng: np.random.Generator, rounds: int) -> None:
    tails = turning_disc.find_distinct_tails()
    for share in SHARES:
        seen = 0
        for _ in range(PLANTS):
            planted = [plant(line, tails, share, rng) for line in lines]
            _, flows, totals = find_flows(planted)
            real = split_flow(flows.sum(0)[None], totals)[0][0]
            turned = rng.choice((-1, 1), size=(200, len(flows))) @ flows.reshape(len(flows), -1)
            seen += (split_flow(turned.reshape(200, *totals.shape), totals)[0] >= real).sum() <= 1
        print(f"  planted turning ring in {share:.0%} of the lines: seen in {seen} of {PLANTS} texts")


def plant(line: list[str], tails: list[str], share: float, rng: np.random.Generator) -> list[str]:
    if rng.random() >= share:
        return line
    steps = tuple(int(step) for step in rng.integers(0, turning_disc.LARGEST_STEP + 1, len(line) - 1))

    return turning_disc.write(turning_disc.Message(int(rng.integers(len(tails))), steps), tails)


if __name__ == "__main__":
    main()
