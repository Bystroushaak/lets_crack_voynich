import sys
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "models")]

import pytest
import writing
import f66r_rings_from_text as model

RINGS = (
    {("q", "o", "k"): 0.5, ("o", "t"): 0.3, (): 0.2},
    {("e",): 0.5, ("ch",): 0.3, (): 0.2},
    {("d", "y"): 0.6, ("aiin",): 0.4},
)


def test_every_word_is_read_and_written_back() -> None:
    for word in set(model.plant(RINGS, 500, 1)):
        assert model.write(model.read(word, RINGS)) == word


def test_clear_pieces_come_back() -> None:
    for front in RINGS[0]:
        for middle in RINGS[1]:
            for ending in RINGS[2]:
                assert model.is_clear((front, middle, ending), RINGS)


def test_unknown_word_is_refused() -> None:
    with pytest.raises(ValueError):
        model.read(("x", "x"), RINGS)


def test_planted_rings_of_a_real_size_are_found() -> None:
    fronts = ("qok", "ok", "ot", "qot", "ch", "sh", "d", "l", "yk", "")
    middles = ("e", "ee", "ch", "o", "eo", "")
    endings = ("dy", "y", "aiin", "ar", "al", "ol", "s", "am")
    rings = tuple(
        {tuple(writing.split_signs(piece)): 1 / (place + 2) for place, piece in enumerate(ring)}
        for ring in (fronts, middles, endings)
    )
    cuts = model.find_cuts(Counter(model.plant(rings, 6000, 2)), 3)
    found, _ = max((model.learn(cuts, 12, seed) for seed in range(3)), key=lambda result: result[1])
    written = sum(count for word, count in zip(cuts.words, cuts.counts, strict=True) if model.find_ways(word, found))

    assert written / cuts.counts.sum() > 0.97
