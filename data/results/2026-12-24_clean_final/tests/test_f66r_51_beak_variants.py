import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import pytest
import f66r_51_beak_variants as model

ITEMS = model.load_items(None)


@pytest.mark.parametrize("name", model.ONE_SETTING)
def test_planted_units_are_found_and_read_back(name: str) -> None:
    rng = random.Random(5)
    items = model.strip_q(ITEMS) if name == "marks outside" else ITEMS
    read = 0
    for _ in range(30):
        setting = model.Setting(
            tuple(rng.sample(model.RINGS, 3)), (0, rng.randrange(68), rng.randrange(68)), rng.randrange(4), 1
        )
        quarter = rng.randrange(4)
        discs = [quarter * 17 + rng.randrange(17) for _ in range(8)]
        units = [model.write_unit(disc, setting, model.ROLES[name], items) for disc in discs]
        search = model.Search(items, setting, model.ROLES[name])

        assert model.four_beaks.score_line([search.find(unit) for unit in units], "same quarter")[0] == 8

        made = [model.write_unit(disc, setting, model.ROLES[name], items) for disc in range(68)]
        for disc, unit in zip(discs, units, strict=True):
            if made.count(unit) == 1:
                assert model.read_unit(unit, setting, model.ROLES[name], items) == disc
                read += 1

    assert read > 50


def test_units_across_the_space() -> None:
    assert model.make_units(["okedy", "qokal"], "across space") == [("dy", "qo", "k")]


def test_marks_are_left_out() -> None:
    assert model.make_units(["qokedy", "okal"], "marks outside") == [("o", "ke", None), ("o", "k", "al")]
