import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import pytest
import f85r1_22_close_with_dy as model

RINGS = model.load_rings()


def test_every_copy_comes_back_as_the_same_word() -> None:
    for ring, items in RINGS.items():
        for item in range(len(items)):
            for length in range(1, len(items[item]) + 1):
                word = model.write(model.Copy(ring, item, length), RINGS)

                assert model.write(model.read(word, RINGS), RINGS) == word


def test_reading_is_stable() -> None:
    copy = model.read(("o", "k", "e", "d", "y"), RINGS)

    assert model.read(model.write(copy, RINGS), RINGS) == copy


def test_unknown_beginning_is_refused() -> None:
    with pytest.raises(ValueError):
        model.read(("t", "t", "d", "y"), RINGS)
