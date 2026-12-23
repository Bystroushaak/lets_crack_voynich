import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import pytest
import f66r_54_passing_q as model

STEMS = ("okal", "otedy", "ockhy", "daiin", "shedy", "opchey", "okar", "chol")


@pytest.mark.parametrize("step", [1, -1])
def test_random_messages_come_back(step: int) -> None:
    rng = random.Random(7)
    finger = model.Finger(step)
    for _ in range(500):
        stems = rng.choices(STEMS, k=rng.randint(1, 10))
        start = rng.randrange(len(finger.signs))

        assert model.read(model.write(stems, start, finger), start, finger) == stems


def test_q_is_passed_only_when_it_lies_on_the_way() -> None:
    finger = model.Finger(1)
    before_q = finger.q - 1
    behind_q = finger.q + 1

    assert model.write(["okal"], before_q, finger) == ["qokal"]
    assert model.write(["okal"], behind_q + 3, finger) == ["okal"]


def test_dealt_ring_has_the_same_items() -> None:
    items = model.load_items()

    assert sorted(model.deal_items(items, random.Random(1))) == sorted(items)
