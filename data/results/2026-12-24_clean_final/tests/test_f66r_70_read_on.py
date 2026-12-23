import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import pytest
import wheel
import writing
import f66r_70_read_on as model

RINGS = model.join_items({ring: model.load_ring_items(ring) for ring in model.RINGS})
FREE = ("o", "k", "t", "e", "d", "y", "ch", "sh", "aiin", "ar", "q")


def test_random_messages_come_back() -> None:
    rng = random.Random(7)
    pairs = sorted(pair for pair in model.find_neighbours(RINGS) if not model.is_l(pair[1]))
    places = [model.find_place(*pair, RINGS) for pair in pairs]
    for _ in range(2000):
        steps = tuple(rng.choice(places if rng.random() < 0.3 else FREE) for _ in range(rng.randint(1, 12)))
        size = sum(2 if isinstance(step, model.Place) else 1 for step in steps)
        cuts = sorted(rng.sample(range(1, size), min(size - 1, rng.randint(0, 3))))
        lengths = tuple(end - start for start, end in zip([0, *cuts], [*cuts, size], strict=True))
        message = model.Message(steps, lengths)

        assert model.read(model.write(message, RINGS), RINGS) == message


def test_anchor_line_is_written_and_read() -> None:
    words = writing.split_words(wheel.load_lines("f66r")["f66r.70"])

    assert model.write(model.read(words, RINGS), RINGS) == words


def test_l_before_t_is_refused() -> None:
    with pytest.raises(ValueError):
        model.read(["ol", "tedy"], RINGS)
