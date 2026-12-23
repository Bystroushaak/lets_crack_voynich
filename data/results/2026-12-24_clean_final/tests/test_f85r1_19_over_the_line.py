import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import pytest
import wheel
import writing
import f66r_51_q_home as q_home
import f85r1_19_over_the_line as model

STEMS = ("okal", "okedy", "ockhy", "daiin", "shedy", "opchey", "qodaiin", "dam")


@pytest.mark.parametrize("mode", model.MODES)
def test_random_messages_come_back(mode: str) -> None:
    rng = random.Random(7)
    for _ in range(1000):
        stems = tuple(tuple(rng.choices(STEMS, k=rng.randint(1, 8))) for _ in range(rng.randint(1, 5)))
        decided = [(n, p) for n, line in enumerate(stems) for p, stem in enumerate(line) if q_home.DECIDED.match(stem)]
        message = model.Message(stems, frozenset(place for place in decided if rng.random() < 0.3))

        assert model.read(model.write(message, mode), mode) == message


@pytest.mark.parametrize("mode", model.MODES)
@pytest.mark.parametrize("page", q_home.PAGES)
def test_pages_are_read_and_written(page: str, mode: str) -> None:
    lines = [writing.split_words(text) for text in wheel.load_lines(page).values()]

    assert model.write(model.read(lines, mode), mode) == lines


def test_only_the_line_start_tells_the_modes_apart() -> None:
    lines = [["dam"], ["okchy", "qokedy"]]

    assert model.read(lines, "carried").exceptions == frozenset()
    assert model.read(lines, "reset").exceptions == {(1, 0)}
