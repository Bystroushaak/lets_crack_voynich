import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import numpy as np
import f66r_54_least_effort as model

DRAWN = model.load_wheel()


def test_items_cost_nothing() -> None:
    for item in DRAWN.outer.items + DRAWN.inner[0].items:
        assert model.find_costs(item, DRAWN).min() == 0


def test_known_word_from_two_rings_costs_nothing() -> None:
    assert model.find_costs(("q", "o", "k", "e", "e", "o", "d", "y"), DRAWN).min() == 0
    assert model.find_costs(("x", "x", "x"), DRAWN).min() > 0


def test_spread_is_the_distance_on_a_circle() -> None:
    costs = np.full((model.SIZE, model.SIZE), model.NEVER, dtype=np.float32)
    costs[0, 0] = 0
    moved = model.move(costs, (1.0, 2.0))
    for finger, disc in ((1, 0), (0, 71), (36, 36), (50, 3)):
        apart = [min(n, model.SIZE - n) * model.STEP for n in (finger, disc)]

        assert moved[finger, disc] == 2 * apart[0] + apart[1]


def test_trace_costs_what_the_solver_says() -> None:
    line = model.load_lines()[model.ANCHOR]
    weights = (1.0, 1.0)
    path = model.trace(line, DRAWN, weights)
    work = model.EDIT * sum(changed for _, _, changed in path)
    for here, there in zip(path, path[1:], strict=False):
        work += sum(min((a - b) % 360, (b - a) % 360) for a, b in zip(here[:2], there[:2], strict=True))

    assert work == model.solve([[model.find_costs(word, DRAWN) for word in line]], weights)


def test_dealing_keeps_the_items() -> None:
    dealt = model.deal(DRAWN, random.Random(1))

    assert sorted(dealt.outer.items) == sorted(DRAWN.outer.items)
    assert np.isclose(dealt.outer.edges[-1][-1] - dealt.outer.edges[0][0], 357.85, atol=0.5)
