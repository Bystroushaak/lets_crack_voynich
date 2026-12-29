"""Tests for scripts/wheel_syllable_table.py (4 x 17 abugida over box.wheel.two_discs)."""

from __future__ import annotations

import wheel_syllable_table as wst
from box.wheel import two_discs


def test_syllable_to_slot_bounds() -> None:
    for sy in ("a", "ba", "pre", "tri", "con", "sum", "plur", "e"):
        o, vq, cl = wst.syllable_to_slot(sy)
        assert 0 <= o < 17
        assert 0 <= vq < 4
        assert cl in (0, 1)


def test_abugida_code_uniqueness() -> None:
    drawn = two_discs.Discs.drawn()
    st = drawn.standing(0, dial="drawn", reach=0)
    tbl = st.table(two_discs.Shape("head.with", "tail.with", 0), None)
    code = wst.AbugidaCode.from_tables((tbl,))
    assert code.unique_types <= code.total_types
    for word, triple in code.word_to_code.items():
        assert word in code.code_to_words[triple]


def test_plant_round_trip_both_edge_modes() -> None:
    tiny = {"f75r": [["a", "b", "c", "d", "e"], ["f", "g", "h", "i"]]}
    for edge_op in (False, True):
        enc, slots, _ = wst.build_plant_abugida_corpus(tiny, "latin", edge_close_op=edge_op, seed=7)
        assert len(enc["f75r"]) == 2
        assert len(slots["f75r"][0]) == 5
