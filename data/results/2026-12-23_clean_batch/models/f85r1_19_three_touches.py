"""
Twelfth model, for f85r1.19: a word is touched three times on the way inwards, front on ring 1, middle on ring 3,
ending on ring 4.

The front is a run of signs of one item, the middle one or two signs, the ending runs to the end of its item. Any of
the three may be missing. Rings 3 and 4 turn each by itself under a finger that stays on one ray for the whole word.
First the stock of pieces is judged without any angles: which words can be put together, with the three roles given to
the rings in all six ways and with other items on the rings. Then the work of the hand is judged as in the eleventh
model.
"""

import sys
import random
import argparse
import numpy as np
from pathlib import Path
from functools import partial
from itertools import permutations
from collections import Counter
from multiprocessing import Pool

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parent)]

import f66r_54_least_effort as effort
from f66r_54_least_effort import NEVER
from f66r_54_least_effort import Ring
from f66r_54_least_effort import Signs

RINGS = (1, 3, 4)
LONGEST_MIDDLE = 2
STEP = 10
SIZE = 360 // STEP
EDIT = 90
ANCHOR = "f85r1.19"

Items = tuple[Signs, ...]
Stock = tuple[set[Signs], set[Signs], set[Signs]]
Rings = tuple[Ring, Ring, Ring]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=36)
    parser.add_argument("--stocks", type=int, default=300)
    args = parser.parse_args()

    drawn = tuple(effort.load_ring(number) for number in RINGS)
    lines = effort.load_lines()
    print_line(lines[ANCHOR], drawn)
    print_stock(lines, drawn, args.stocks)
    print_work(list(lines.values()), drawn, args.rounds)


def find_stock(fronts: Items, middles: Items, endings: Items) -> Stock:
    return (
        {item[a:b] for item in fronts for a in range(len(item)) for b in range(a, len(item) + 1)},
        {item[a : a + n] for item in middles for a in range(len(item)) for n in range(LONGEST_MIDDLE + 1)},
        {item[a:] for item in endings for a in range(len(item) + 1)},
    )


def find_ways(word: Signs, stock: Stock) -> list[tuple[Signs, Signs, Signs]]:
    fronts, middles, endings = stock
    return [
        (word[:a], word[a:b], word[b:])
        for a in range(len(word) + 1)
        for b in range(a, min(a + LONGEST_MIDDLE, len(word)) + 1)
        if word[:a] in fronts and word[a:b] in middles and word[b:] in endings
    ]


def print_line(line: list[Signs], drawn: Rings) -> None:
    stock = find_stock(*(ring.items for ring in drawn))
    print(f"{ANCHOR}:")
    for word in line:
        ways = ["|".join("".join(piece) for piece in way) for way in find_ways(word, stock)]
        print(f"  {''.join(word):9} {len(ways)} ways: {'  '.join(ways[:6])}")


def print_stock(lines: dict[str, list[Signs]], drawn: Rings, rounds: int) -> None:
    pages = {page: [w for locus, line in lines.items() if locus.startswith(page) for w in line] for page in effort.PAGES}
    words = [word for page in pages.values() for word in page]
    items = tuple(ring.items for ring in drawn)
    print(f"\nwords put together, of {len(words)}; roles front, middle, ending:")
    for order in permutations(range(3)):
        stock = find_stock(*(items[number] for number in order))
        print(f"  rings {' '.join(str(RINGS[number]) for number in order)}: {count_words(words, stock)}")

    rng = random.Random(1)
    real = count_words(words, find_stock(*items))
    exchanged = [count_words(words, find_stock(*exchange(items, rng))) for _ in range(rounds)]
    print_control("items exchanged between the rings", real, exchanged)
    foreign = []
    for _ in range(rounds):
        foreign.append(
            sum(
                count_words(pages[page], find_stock(*replace_words(items, pages[other], rng)))
                for page, other in (effort.PAGES, effort.PAGES[::-1])
            )
        )
    print_control("words of the other page as items", real, foreign)
    stock = find_stock(*items)
    missing = Counter("".join(word) for word in words if not find_ways(word, stock))
    print("  not put together: " + " ".join(f"{word}{n if n > 1 else ''}" for word, n in missing.most_common(40)))


def print_control(name: str, real: int, values: list[int]) -> None:
    reached = sum(value >= real for value in values)
    print(f"  {name}: {np.mean(values):.0f} ({min(values)} to {max(values)}), {reached} of {len(values)} reach {real}")


def count_words(words: list[Signs], stock: Stock) -> int:
    return sum(bool(find_ways(word, stock)) for word in words)


def exchange(items: tuple[Items, ...], rng: random.Random) -> list[Items]:
    """Deal the items of all three rings among places of items with as many signs."""
    pools = {}
    for item in (item for ring in items for item in ring):
        pools.setdefault(len(item), []).append(item)
    for pool in pools.values():
        rng.shuffle(pool)

    return [tuple(pools[len(item)].pop() for item in ring) for ring in items]


def replace_words(items: tuple[Items, ...], words: list[Signs], rng: random.Random) -> list[Items]:
    """Put random words with as many signs in the place of every item of two or more signs."""
    pools = {}
    for word in words:
        pools.setdefault(len(word), []).append(word)

    return [tuple(rng.choice(pools[len(item)]) if len(item) > 1 else item for item in ring) for ring in items]


def print_work(lines: list[list[Signs]], drawn: Rings, rounds: int) -> None:
    texts = {"manuscript": lines, "planted": plant(lines, drawn, 20, 3)}
    print_work_of_hand("the finger moves by little", texts, drawn, 1.0, rounds)
    texts = {"manuscript": lines, "planted": plant(lines, drawn, 180, 3)}
    texts["every second planted"] = effort.mix(lines, texts["planted"])
    print_work_of_hand("the finger jumps to a letter, the rings move by little", texts, drawn, 0.0, rounds)


def print_work_of_hand(
    title: str, texts: dict[str, list[list[Signs]]], drawn: Rings, finger: float, rounds: int
) -> None:
    jobs = [(name, kind, seed) for name in texts for kind in ("drawn", "dealt", "mixed") for seed in range(rounds)]
    jobs = [job for job in jobs if job[1] != "drawn" or job[2] == 0]
    with Pool(12) as pool:
        found = pool.starmap(partial(measure, texts, drawn, finger), jobs, chunksize=1)
    print(f"\ndegrees of work per word, {title}:")
    for name in texts:
        values = {k: [v for job, v in zip(jobs, found, strict=True) if job[:2] == (name, k)] for k in ("drawn", "dealt", "mixed")}
        real = values["drawn"][0]
        shown = [f"{np.mean(values[k]):.1f}, {sum(v <= real for v in values[k])} of {rounds} as cheap" for k in ("dealt", "mixed")]
        print(f"  {name:20} {real:.1f} | items dealt {shown[0]} | words mixed in the line {shown[1]}")


def measure(
    texts: dict[str, list[list[Signs]]], drawn: Rings, finger: float, name: str, kind: str, seed: int
) -> float:
    rng, lines = random.Random(seed), texts[name]
    if kind == "mixed":
        lines = [rng.sample(line, len(line)) for line in lines]
    turned = tuple(effort.deal_ring(ring, rng) for ring in drawn) if kind == "dealt" else drawn
    maps = {word: find_costs(word, turned) for word in {word for line in lines for word in line}}
    total = 0.0
    for line in lines:
        state = maps[line[0]]
        for word in line[1:]:
            state = move(state, finger) + maps[word]
        total += float(state.min())

    return total / sum(map(len, lines))


def find_costs(word: Signs, turned: Rings) -> np.ndarray:
    """Return the price of changed signs for every angle of the finger, of ring 3 and of ring 4."""
    size = len(word) + 1
    fronts, endings = np.full((2, size, SIZE), NEVER, dtype=np.float32)
    middles = np.full((size, LONGEST_MIDDLE + 1, SIZE), NEVER, dtype=np.float32)
    middles[:, 0] = 0
    for item, edges in zip(turned[0].items, turned[0].edges, strict=True):
        distances = effort.match_ends(word, item)
        for place, angle in enumerate(edges):
            fronts[:, to_cell(angle)] = np.minimum(fronts[:, to_cell(angle)], distances[:, place])
    for item, edges in zip(turned[1].items, turned[1].edges, strict=True):
        for place, angle in enumerate(edges[:-1]):
            for length in range(1, min(LONGEST_MIDDLE, len(item) - place) + 1):
                for p in range(length, size):
                    if word[p - length : p] == item[place : place + length]:
                        middles[p, length, to_cell(angle)] = 0
    for item, edges in zip(turned[2].items, turned[2].edges, strict=True):
        distances = effort.match_rests(word, item)
        for place, angle in enumerate(edges[:-1]):
            endings[:, to_cell(angle)] = np.minimum(endings[:, to_cell(angle)], distances[:, place])
    fronts[0], endings[-1] = 0, 0

    under = (np.arange(SIZE)[:, None] - np.arange(SIZE)[None, :]) % SIZE
    costs = np.full((SIZE, SIZE, SIZE), NEVER, dtype=np.float32)
    for p in range(size):
        first = np.min([fronts[p - n][:, None] + middles[p, n][under] for n in range(min(LONGEST_MIDDLE, p) + 1)], 0)
        np.minimum(costs, first[:, :, None] + endings[p][under][:, None, :], out=costs)

    return EDIT * costs


def to_cell(angle: float) -> int:
    return round(angle / STEP) % SIZE


def move(costs: np.ndarray, finger: float) -> np.ndarray:
    """Spread costs over all moves; `finger` is the price of a degree for the finger, the rings pay 1."""
    if finger == 0:
        costs = np.broadcast_to(costs.min(0, keepdims=True), costs.shape)
    for axis in range(3) if finger else (1, 2):
        for width in (1, 2, 4, 8, 16):
            near = np.minimum(np.roll(costs, width, axis), np.roll(costs, -width, axis))
            costs = np.minimum(costs, near + np.float32(width * STEP))

    return costs


def plant(lines: list[list[Signs]], drawn: Rings, reach: int, seed: int) -> list[list[Signs]]:
    """Write lines of the same lengths; the finger moves by up to `reach` degrees, both rings by up to 20."""
    rng = random.Random(seed)
    planted = []
    for line in lines:
        angles, words = [rng.randrange(360) for _ in range(3)], []
        while len(words) < len(line):
            finger, middle, inner = angles = [
                (angle + rng.randint(-most, most)) % 360 for angle, most in zip(angles, (reach, 20, 20), strict=True)
            ]
            word = (
                effort.copy_front(drawn[0], finger)
                + effort.copy_tail(drawn[1], (finger - middle) % 360)[: rng.randint(0, LONGEST_MIDDLE)]
                + effort.copy_tail(drawn[2], (finger - inner) % 360)
            )
            if word:
                words.append(word)
        planted.append(words)

    return planted


if __name__ == "__main__":
    main()
