"""
Eleventh model, for f66r.54: the laziest hand that could have written a line on the wheel.

Ring 1 lies still, rings 3 and 4 are one inner disc turned by an angle. The hand copies from ring 1 up to the finger,
goes down to the inner disc under the finger and copies to the end of the item there. Either part may be missing. The
state is the angle of the disc and the angle of the finger. Turning and moving cost their degrees, a sign added, left
out or changed costs a fixed number of degrees, and a line starts anywhere for nothing. The solver finds the cheapest
way through a whole line. It is no cipher: it asks whether the drawn order of the items saves the hand any work.
"""

import sys
import random
import argparse
import numpy as np
from pathlib import Path
from functools import partial
from dataclasses import dataclass
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import wheel
import writing

ANCHOR = "f66r.54"
PAGES = ("f85r1", "f66r")
STEP = 5
SIZE = 360 // STEP
EDIT = 90
PARTS = 4
MODES = {"disc and finger": (1.0, 1.0), "disc, finger free": (1.0, 0.0), "finger, disc free": (0.0, 1.0)}
NEVER = np.float32(1e6)

Signs = tuple[str, ...]


@dataclass(frozen=True)
class Ring:
    """Items as signs; `edges[i]` has the start angle of every sign of item i and the end angle of the last one."""

    items: tuple[Signs, ...]
    edges: tuple[np.ndarray, ...]


@dataclass(frozen=True)
class Wheel:
    outer: Ring
    inner: tuple[Ring, Ring]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=40)
    args = parser.parse_args()

    drawn = load_wheel()
    lines = load_lines()
    for mode in MODES:
        print_trace(lines[ANCHOR], drawn, mode)

    written = list(lines.values())
    planted = plant(written, drawn, 3)
    texts = {"manuscript": written, "planted": planted, "every second planted": mix(written, planted)}
    jobs = [(name, mode) for name in texts for mode in MODES]
    parts = [(name, mode, seed) for name, mode in jobs for seed in range(PARTS)]
    with Pool(12) as pool:
        found = pool.starmap(partial(measure, texts, drawn, args.rounds // PARTS), parts, chunksize=1)
    results = [
        (found[i][0], np.concatenate([part[1] for part in found[i : i + PARTS]]), np.concatenate([part[2] for part in found[i : i + PARTS]]))
        for i in range(0, len(found), PARTS)
    ]
    print("\ndegrees of work per word, two pages:")
    for (name, mode), (real, dealt, mixed) in zip(jobs, results, strict=True):
        print(
            f"  {name:21} {mode:18} {real:6.1f} | items dealt {dealt.mean():6.1f}, {(dealt <= real).sum():3} of"
            f" {len(dealt)} as cheap | words mixed in the line {mixed.mean():6.1f}, {(mixed <= real).sum():3} of {len(mixed)}"
        )


def load_wheel() -> Wheel:
    return Wheel(load_ring(1), (load_ring(3), load_ring(4)))


def load_ring(number: int) -> Ring:
    items = {}
    for sign in wheel.load_signs(number):
        items.setdefault(sign.item, []).append(sign)
    return Ring(
        tuple(tuple(sign.text for sign in signs) for signs in items.values()),
        tuple(np.array([sign.start for sign in signs] + [signs[-1].end]) for signs in items.values()),
    )


def load_lines() -> dict[str, list[Signs]]:
    lines = {
        locus: [tuple(writing.split_signs(word)) for word in writing.split_words(text)]
        for page in PAGES
        for locus, text in wheel.load_lines(page).items()
    }

    return {locus: words for locus, words in lines.items() if len(words) > 2}


def deal(drawn: Wheel, rng: random.Random) -> Wheel:
    return Wheel(deal_ring(drawn.outer, rng), tuple(deal_ring(ring, rng) for ring in drawn.inner))


def deal_ring(ring: Ring, rng: random.Random) -> Ring:
    """Lay the items out in a new order, each with its own width; the gaps between places stay as drawn."""
    count = len(ring.items)
    gaps = [(ring.edges[(i + 1) % count][0] - ring.edges[i][-1]) % 360 for i in range(count)]
    order = rng.sample(range(count), count)
    angle, edges = ring.edges[0][0], []
    for number, gap in zip(order, gaps, strict=True):
        offsets = (ring.edges[number] - ring.edges[number][0]) % 360
        edges.append(angle + offsets)
        angle += offsets[-1] + gap

    return Ring(tuple(ring.items[number] for number in order), tuple(edges))


def find_costs(word: Signs, turned: Wheel) -> np.ndarray:
    """Return the cheapest number of changed signs for every pair of finger and disc angle, in degrees of work."""
    fronts = np.full((len(word) + 1, SIZE), NEVER, dtype=np.float32)
    for item, edges in zip(turned.outer.items, turned.outer.edges, strict=True):
        distances = match_ends(word, item)
        for place, angle in enumerate(edges):
            cell = to_cell(angle)
            fronts[:, cell] = np.minimum(fronts[:, cell], distances[:, place])
    fronts[0] = 0
    tails = np.full((len(word) + 1, SIZE), NEVER, dtype=np.float32)
    for ring in turned.inner:
        for item, edges in zip(ring.items, ring.edges, strict=True):
            distances = match_rests(word, item)
            for place, angle in enumerate(edges[:-1]):
                cell = to_cell(angle)
                tails[:, cell] = np.minimum(tails[:, cell], distances[:, place])
    tails[len(word)] = 0
    under = (np.arange(SIZE)[:, None] - np.arange(SIZE)[None, :]) % SIZE

    return EDIT * (fronts[:, :, None] + tails[:, under]).min(0)


def match_ends(word: Signs, item: Signs) -> np.ndarray:
    """Return the changes between word[:p] and the best run of the item that ends before its sign i."""
    table = np.zeros((len(word) + 1, len(item) + 1), dtype=np.float32)
    table[:, 0] = np.arange(len(word) + 1)
    for p, sign in enumerate(word, 1):
        for i, other in enumerate(item, 1):
            table[p, i] = min(table[p - 1, i] + 1, table[p, i - 1] + 1, table[p - 1, i - 1] + (sign != other))

    return table


def match_rests(word: Signs, item: Signs) -> np.ndarray:
    """Return the changes between word[p:] and item[i:]."""
    table = np.zeros((len(word) + 1, len(item) + 1), dtype=np.float32)
    table[:, -1] = np.arange(len(word), -1, -1)
    table[-1, :] = np.arange(len(item), -1, -1)
    for p in range(len(word) - 1, -1, -1):
        for i in range(len(item) - 1, -1, -1):
            table[p, i] = min(
                table[p + 1, i] + 1, table[p, i + 1] + 1, table[p + 1, i + 1] + (word[p] != item[i])
            )

    return table


def to_cell(angle: float) -> int:
    return round(angle / STEP) % SIZE


def move(costs: np.ndarray, weights: tuple[float, float]) -> np.ndarray:
    """Spread costs over all moves; the last two axes are the finger and the disc."""
    disc, finger = weights
    turned = spread(costs, -1, disc)

    return spread(turned, -2, finger)


def spread(costs: np.ndarray, axis: int, weight: float) -> np.ndarray:
    if weight == 0:
        return np.broadcast_to(costs.min(axis, keepdims=True), costs.shape)
    for width in (1, 2, 4, 8, 16, 32):
        price = np.float32(weight * width * STEP)
        costs = np.minimum(costs, np.minimum(np.roll(costs, width, axis), np.roll(costs, -width, axis)) + price)

    return costs


def solve(lines: list[list[np.ndarray]], weights: tuple[float, float]) -> float:
    """Return the work for all lines."""
    total = 0.0
    for line in lines:
        state = line[0]
        for costs in line[1:]:
            state = move(state, weights) + costs
        total += float(state.min())

    return total


def measure(
    texts: dict[str, list[list[Signs]]], drawn: Wheel, rounds: int, name: str, mode: str, seed: int
) -> tuple[float, np.ndarray, np.ndarray]:
    lines, weights, rng = texts[name], MODES[mode], random.Random(seed)
    count = sum(map(len, lines))
    maps = map_words(lines, drawn)
    real = solve([[maps[word] for word in line] for line in lines], weights) / count
    mixed = [
        solve([[maps[word] for word in rng.sample(line, len(line))] for line in lines], weights) / count
        for _ in range(rounds)
    ]
    dealt = []
    for _ in range(rounds):
        maps = map_words(lines, deal(drawn, rng))
        dealt.append(solve([[maps[word] for word in line] for line in lines], weights) / count)

    return real, np.array(dealt), np.array(mixed)


def map_words(lines: list[list[Signs]], turned: Wheel) -> dict[Signs, np.ndarray]:
    return {word: find_costs(word, turned) for word in {word for line in lines for word in line}}


def plant(lines: list[list[Signs]], drawn: Wheel, seed: int) -> list[list[Signs]]:
    """Write lines of the same lengths with a hand that turns the disc and moves the finger by little."""
    rng = random.Random(seed)
    planted = []
    for line in lines:
        finger, disc, words = rng.randrange(360), rng.randrange(360), []
        while len(words) < len(line):
            finger, disc = (finger + rng.randint(-25, 25)) % 360, (disc + rng.randint(-25, 25)) % 360
            word = copy_front(drawn.outer, finger) + copy_tail(rng.choice(drawn.inner), (finger - disc) % 360)
            if word:
                words.append(word)
        planted.append(words)

    return planted


def mix(written: list[list[Signs]], planted: list[list[Signs]]) -> list[list[Signs]]:
    """Take every second word from the planted text and the others from the manuscript."""
    return [[pair[place % 2] for place, pair in enumerate(zip(*lines, strict=True))] for lines in zip(written, planted, strict=True)]


def copy_front(ring: Ring, angle: float) -> Signs:
    for item, edges in zip(ring.items, ring.edges, strict=True):
        if (angle - edges[0]) % 360 <= (edges[-1] - edges[0]) % 360:
            return item[: sum((angle - edge) % 360 <= (angle - edges[0]) % 360 for edge in edges[1:])]

    return ()


def copy_tail(ring: Ring, angle: float) -> Signs:
    for item, edges in zip(ring.items, ring.edges, strict=True):
        if (angle - edges[0]) % 360 <= (edges[-1] - edges[0]) % 360:
            return item[sum((angle - edge) % 360 <= (angle - edges[0]) % 360 for edge in edges[1:]) :]

    return ()


def trace(line: list[Signs], turned: Wheel, weights: tuple[float, float]) -> list[tuple[int, int, float]]:
    """Return the finger angle, the disc angle and the price of changed signs for every word of the cheapest way."""
    maps = [find_costs(word, turned) for word in line]
    states = [maps[0]]
    for costs in maps[1:]:
        states.append(move(states[-1], weights) + costs)
    cells = np.arange(SIZE)
    finger, disc = np.unravel_index(states[-1].argmin(), states[-1].shape)
    path = [(finger, disc)]
    for state in states[-2::-1]:
        apart = [np.minimum((cells - here) % SIZE, (here - cells) % SIZE) * STEP for here in path[-1]]
        whole = state + weights[1] * apart[0][:, None] + weights[0] * apart[1][None, :]
        path.append(np.unravel_index((whole + 0.001 * (apart[0][:, None] + apart[1][None, :])).argmin(), whole.shape))
    path.reverse()

    return [(int(f) * STEP, int(d) * STEP, float(costs[f, d]) / EDIT) for (f, d), costs in zip(path, maps, strict=True)]


def print_trace(line: list[Signs], turned: Wheel, mode: str) -> None:
    print(f"\n{ANCHOR}, {mode}:")
    for word, (finger, disc, changed) in zip(line, trace(line, turned, MODES[mode]), strict=True):
        print(f"  {''.join(word):10} finger {finger:3}  disc {disc:3}  signs changed {changed:.0f}")


if __name__ == "__main__":
    main()
