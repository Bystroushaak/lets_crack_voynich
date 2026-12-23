import sys
import random
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import pytest
import core_as_move as model

CORES = Counter({f"c{number}": 100 // (number + 1) + 1 for number in range(60)})


def test_letters_come_back_when_every_place_has_its_own_cores() -> None:
    rng = random.Random(3)
    wheel = model.lay_out(CORES, rng, one_core=True)
    for _ in range(300):
        letters = [rng.randint(1, 17) for _ in range(rng.randint(1, 9))]
        start = rng.randrange(17)

        assert model.read(model.write(letters, start, wheel, rng), wheel) == (start, letters)


def test_places_are_equally_heavy() -> None:
    weights = [sum(place.values()) for place in model.lay_out(CORES, random.Random(1)).places]

    assert max(weights) - min(weights) < 1e-3


def test_a_common_core_does_not_tell_its_place() -> None:
    wheel = model.lay_out(CORES, random.Random(1))
    with pytest.raises(ValueError):
        model.read(["c0"], wheel)


def test_front_is_taken_off() -> None:
    assert model.split_front("qokeedy") == ("qo", "keedy")
    assert model.split_front("otaiin") == ("o", "taiin")
    assert model.split_front("daiin") == ("", "daiin")
