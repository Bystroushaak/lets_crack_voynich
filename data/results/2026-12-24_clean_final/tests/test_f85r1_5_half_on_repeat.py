import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import pytest
import wheel
import writing
import f85r1_5_half_on_repeat as model

STEMS = ("Hchedy", "oHedy", "daiin", "Hedy", "qocHhy", "ol")


def test_signs_of_a_word() -> None:
    assert writing.split_signs("qockhedaiin") == ["q", "o", "ckh", "e", "d", "aiin"]


def test_random_messages_come_back() -> None:
    rng = random.Random(7)
    for _ in range(2000):
        stems = tuple(rng.choices(STEMS, k=rng.randint(1, 10)))
        has_tall = any("H" in stem for stem in stems)
        message = model.Message(rng.choice("kt") if has_tall else None, stems)

        assert model.read(model.write(message)) == message


def test_anchor_line_is_written_and_read() -> None:
    words = writing.split_words(wheel.load_lines("f85r1")["f85r1.5"])

    assert model.write(model.read(words)) == words


def test_repeat_without_change_is_refused() -> None:
    with pytest.raises(ValueError):
        model.read(["kedy", "kedy"])
