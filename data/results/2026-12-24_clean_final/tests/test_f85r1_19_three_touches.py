import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import random
import f66r_54_least_effort as effort
import f85r1_19_three_touches as model

DRAWN = tuple(effort.load_ring(number) for number in model.RINGS)
ITEMS = tuple(ring.items for ring in DRAWN)


def test_every_way_gives_the_word_back() -> None:
    stock = model.find_stock(*ITEMS)
    for line in effort.load_lines().values():
        for word in line:
            assert all(front + middle + ending == word for front, middle, ending in model.find_ways(word, stock))


def test_angles_and_stock_agree() -> None:
    stock = model.find_stock(*ITEMS)
    for text in ("q o k e d y", "o t ch d y", "o k e d y", "q o t ch d y", "f f f"):
        word = tuple(text.split())

        assert (model.find_costs(word, DRAWN).min() == 0) == bool(model.find_ways(word, stock))


def test_exchange_keeps_lengths_and_items() -> None:
    dealt = model.exchange(ITEMS, random.Random(1))

    assert [[len(item) for item in ring] for ring in dealt] == [[len(item) for item in ring] for ring in ITEMS]
    assert sorted(item for ring in dealt for item in ring) == sorted(item for ring in ITEMS for item in ring)
