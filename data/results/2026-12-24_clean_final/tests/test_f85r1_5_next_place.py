import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import pytest
import f85r1_5_next_place as model

STEMS = ("Hchedy", "olHeedy", "qodaiin", "Hedy", "qocHhy", "oHam")


@pytest.mark.parametrize("variant", model.VARIANTS)
def test_random_messages_come_back(variant: model.Variant) -> None:
    rng = random.Random(7)
    ring = model.Ring(model.load_ring_items(), variant.step)
    for _ in range(300):
        stems = rng.choices(STEMS, k=rng.randint(1, 10))
        start = rng.randrange(ring.size)
        words = model.write(stems, start, ring, variant.longest_piece)

        assert model.read(words, start, ring, variant.longest_piece) == stems


@pytest.mark.parametrize("step", [1, -1])
def test_repeat_goes_to_the_other_place(step: int) -> None:
    ring = model.Ring(model.load_ring_items(), step)

    assert set(model.write(["Hed", "Hed"], 0, ring, model.LONGEST)) == {"ked", "ted"}


def test_planted_line_is_found() -> None:
    ring = model.Ring(model.load_ring_items(), 1)
    words = model.write(["Hchedy", "Hedy", "Hedy", "oHal", "olHeedy"], 17, ring, 2)
    hits, _ = model.find_best_start(words, ring, 2)

    assert hits == 5
