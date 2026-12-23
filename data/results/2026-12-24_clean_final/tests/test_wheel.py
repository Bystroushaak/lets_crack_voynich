import wheel

import pytest

ITEMS_PER_RING = {1: 51, 2: 68, 3: 31, 4: 36}
K_HALF_START = 329.0
T_HALF_START = 130.0


@pytest.mark.parametrize("ring", ITEMS_PER_RING)
def test_every_ring_is_complete(ring: int) -> None:
    items = wheel.load_items(ring)

    assert [item.place for item in items] == list(range(ITEMS_PER_RING[ring]))


def test_row_repeats_four_times_with_f_and_p_as_one_place() -> None:
    row = [item.text.replace("p", "f") for item in wheel.load_items(2)]

    assert row == row[:17] * 4


def test_corrected_item_of_ring_3() -> None:
    texts = [item.text for item in wheel.load_items(3)]

    assert texts[23] == "tedar"
    assert "kedar" not in texts


def test_item_across_the_top_of_the_scan() -> None:
    item = next(item for item in wheel.load_items(1) if item.text == "soefchees")

    assert item.contains(359.0)
    assert item.contains(2.0)
    assert not item.contains(180.0)


def test_tall_signs_of_ring_3_split_into_two_halves() -> None:
    k_half = {"k", "f"}
    k_half_length = (T_HALF_START - K_HALF_START) % 360

    tall = [sign for sign in wheel.load_signs(3) if sign.text in {"k", "t", "f", "p"}]

    assert tall
    for sign in tall:
        in_k_half = (sign.start - K_HALF_START) % 360 < k_half_length
        assert (sign.text in k_half) == in_k_half, sign


def test_anchor_line() -> None:
    expected = "tchedy kchedy qodaiin olkeedy oraiin olshedy okchy kedy tedy tdam"

    assert wheel.load_lines("f85r1")["f85r1.5"] == expected
