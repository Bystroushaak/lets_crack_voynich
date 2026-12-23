import sys
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import pytest
import f66r_51_four_beaks as model

PARTS = model.place_items(None)


@pytest.mark.parametrize(
    "item, parts",
    [
        (["o", "k", "e", "e", "y"], ("o", "kee", "y")),
        (["q", "o", "k", "ar"], ("qo", "k", "ar")),
        (["t", "ch", "o", "r"], ("", "tch", "or")),
        (["d", "aiin"], ("d", "", "aiin")),
        (["y"], ("y", "", "y")),
        (["k"], ("", "k", "")),
    ],
)
def test_cut(item: list[str], parts: model.Parts) -> None:
    assert model.cut_item(item) == parts


@pytest.mark.parametrize("mode", model.MODES[:2])
def test_letters_come_back_when_the_words_differ(mode: str) -> None:
    rng = random.Random(7)
    done = 0
    for _ in range(3000):
        setting = random_setting(rng)
        letters = rng.choices(range(model.ROW), k=6)
        words = model.write(letters, setting, PARTS, mode)
        choices = [
            [model.write_word(letter, model.find_quarter(setting, index, mode), setting, PARTS) for letter in range(17)]
            for index in range(6)
        ]
        if all(choice.count(word) == 1 for choice, word in zip(choices, words, strict=True)):
            assert model.read(words, setting, PARTS, mode) == letters
            done += 1

    assert done > 100


@pytest.mark.parametrize("mode", model.MODES[:2])
def test_planted_line_is_found_whole(mode: str) -> None:
    rng = random.Random(3)
    for _ in range(10):
        setting = random_setting(rng)
        words = model.write(rng.choices(range(model.ROW), k=8), setting, PARTS, mode)
        search = model.Tables(PARTS, setting.rings, setting.step)
        tables = [search.find(word) for word in words]

        assert model.score_line(tables, mode)[0] == 8


def random_setting(rng: random.Random) -> model.Setting:
    rings = (1, 3, 4)
    return model.Setting(
        tuple(rng.sample(rings, 3)), (0, rng.randrange(68), rng.randrange(68)), rng.choice((1, -1)), rng.randrange(4)
    )
