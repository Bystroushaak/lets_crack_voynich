import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import f85r1_19_line_below as model

ROW = model.load_row()


def test_row_has_seventeen_different_signs() -> None:
    assert len(set(ROW)) == 17


def test_random_messages_come_back() -> None:
    rng = random.Random(7)
    for _ in range(1000):
        message = model.Message(rng.choice(ROW), tuple(rng.randrange(17) for _ in range(rng.randint(1, 9))))

        assert model.read(model.write(message, ROW), ROW) == message
