import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import pytest
import wheel
import writing
import f66r_51_q_home as model

STEMS = ("okal", "okedy", "ockhy", "daiin", "shedy", "opchey", "qodaiin", "okshd")


def test_random_messages_come_back() -> None:
    rng = random.Random(7)
    for _ in range(2000):
        stems = tuple(rng.choices(STEMS, k=rng.randint(1, 10)))
        start = rng.random() < 0.5 if model.DECIDED.match(stems[0]) else None
        message = model.Message(start, stems)

        assert model.read(model.write(message)) == message


def test_anchor_line_is_written_and_read() -> None:
    words = writing.split_words(wheel.load_lines("f66r")["f66r.51"])

    assert model.write(model.read(words)) == words


def test_no_q_after_a_lifted_hand_is_refused() -> None:
    with pytest.raises(ValueError):
        model.read(["shedy", "okal"])
