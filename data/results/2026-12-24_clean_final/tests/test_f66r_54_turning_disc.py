import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import f66r_54_turning_disc as model


def test_random_messages_come_back() -> None:
    rng = random.Random(7)
    tails = model.find_distinct_tails()
    for _ in range(1000):
        steps = tuple(rng.randint(0, model.LARGEST_STEP) for _ in range(rng.randint(1, 12)))
        message = model.Message(rng.randrange(len(tails)), steps)

        assert model.read(model.write(message, tails), tails) == message
