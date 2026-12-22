import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import wheel
import pytest
import writing
import f66r_54_broken_joint as model

STEMS = ("okal", "otedy", "ockhy", "daiin", "shedy", "opchey", "okar", "chol", "sheky")


@pytest.mark.parametrize("rings", model.SETTINGS.values())
def test_random_messages_come_back(rings: tuple[int, ...]) -> None:
    rng = random.Random(7)
    joints = model.Joints(rings)
    for _ in range(500):
        stems = rng.choices(STEMS, k=rng.randint(1, 10))

        assert model.read(model.write(stems, joints), joints) == stems


def test_the_anchor_line_is_written_and_read() -> None:
    words = writing.split_words(wheel.load_lines("f66r")["f66r.51"])
    joints = model.Joints((1,))

    assert model.write(model.read(words, joints), joints) == words


def test_f66r_54_breaks_after_its_last_repeated_word() -> None:
    words = writing.split_words(wheel.load_lines("f66r")["f66r.54"])
    joints = model.Joints((1,))

    assert model.write(model.strip_q(words), joints)[6] == "qokedy"
    with pytest.raises(ValueError):
        model.read(words, joints)


def test_no_item_in_o_follows_y_on_ring_1() -> None:
    items = wheel.load_items(1)
    after_y = [following.text for item, following in zip(items, items[1:] + items[:1]) if item.text.endswith("y")]

    assert len(after_y) == 10
    assert not any(text.startswith("o") for text in after_y)


def test_dealt_ring_has_the_same_items() -> None:
    items = model.load_items(1)

    assert sorted(model.deal_items(items, random.Random(1))) == sorted(items)
