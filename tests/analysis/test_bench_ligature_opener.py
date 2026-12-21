import random
from collections import Counter

from box.wheel import envelope
from analysis.kolo import bench_ligature_opener as blo

ROW = envelope.RINGS
INPUT = (1, 3, 4)


def real_pieces(rings: tuple[int, ...] = ROW) -> frozenset:
    return blo.pieces_of(blo.wheel_items(rings))


def test_a_bench_is_one_unit_with_its_gallows_and_sh_ch_are_letters() -> None:
    assert blo.manuscript_word("qocthy") == (("q",), ("o",), (blo.BENCH, "t"), ("y",))
    assert blo.manuscript_word("shckhy") == (("sh",), (blo.BENCH, "k"), ("y",))
    assert blo.manuscript_word("chedaiin") == (("ch",), ("e",), ("d",), ("a", "i", "i", "n"))
    assert blo.tokens_of([blo.manuscript_word("qocthy"), blo.manuscript_word("cthckhy")]) == [
        blo.Token("t", "o", "y"),
        blo.Token("t", None, None),
        blo.Token("k", None, "y"),
    ]


def test_the_ligature_of_tchor_and_okeey_runs_on_into_the_word() -> None:
    pieces = real_pieces()

    cthor = blo.joins("t", None, "o", pieces)
    okeey = blo.joins("k", "o", "y", pieces)
    ckhedar = blo.joins("k", None, "e", pieces)

    assert cthor["J2 right"] and not cthor["J1x"]
    assert okeey["J2 left"] and okeey["J2 right"]
    assert ckhedar["J1"] and ckhedar["J1x"] and not ckhedar["J2"]


def test_one_gallows_has_no_excess_over_its_own_deal() -> None:
    tokens = [blo.Token("t", "o", "o"), blo.Token("t", None, "y"), blo.Token("t", "q", "e")]

    found = blo.measure((tokens, real_pieces()), random.Random(0))

    assert found["E2"] == 0 and found["E1x"] == 0
    assert found["tokens"] == 3


def test_the_wheel_null_keeps_items_units_and_ligatures_and_order_moves_nothing() -> None:
    items = blo.wheel_items(ROW)

    dealt = blo.dealt_again(items, random.Random(1))

    for ring, found in items.items():
        assert [len(item) for item in dealt[ring]] == [len(item) for item in found]
        assert Counter(unit for item in dealt[ring] for unit in item) == Counter(
            unit for item in found for unit in item
        )
        for old, new in zip(found, dealt[ring], strict=True):
            assert all(new[at] == old[at] for at in blo.ligature_slots(old))
    assert dealt != items
    assert blo.pieces_of(blo.items_reordered(items, random.Random(2))) == blo.pieces_of(items)
    assert {("k", "e", "e"), ("t", "ch"), ("p", "ch"), ("f", "ch"), ("t", "e", "e")} <= blo.pieces_of(dealt)


def test_ring_2_holds_no_run_the_measure_reads() -> None:
    assert real_pieces(ROW) == real_pieces(INPUT)


def test_planted_scribes_write_what_their_explanation_says() -> None:
    items = blo.wheel_items(ROW)
    pieces = blo.pieces_of(items)
    shapes = [(5, 1, gallows) for gallows in "ktpf" for _ in range(120)]

    shares = {
        mechanism: blo.measure(
            (blo.tokens_of(blo.plant_text(mechanism, shapes, items, random.Random(3))), pieces), None
        )
        for mechanism in ("ligature", "opener", "canon")
    }

    assert shares["ligature"]["J2"] > 0.8
    assert shares["opener"]["J1x"] > 0.4 > shares["opener"]["J2"]
    assert shares["canon"]["J2"] < 0.4 and shares["canon"]["J1x"] < 0.3
    for mechanism in ("ligature", "opener", "canon"):
        words = blo.plant_text(mechanism, shapes, items, random.Random(4))
        assert len(words) == len(shapes)
        assert sum(len(word) == 5 for word in words) > 0.7 * len(words)


def test_the_battery_takes_the_ligature_on_the_four_pages_as_its_word(monkeypatch) -> None:
    def setting_of(verdict: str, passed: bool) -> dict:
        row = {"z rank": 3.09, "J2": 0.5, "J1x": 0.2}
        return {"verdict": verdict, "control passed": passed, "manuscript": {null: row for null in blo.NULLS}}

    found = {
        "banner": "box.sources: test",
        "runs": {
            text: {
                name: {"ligature": setting_of("holds", True), "opener": setting_of("undecided", False)}
                for name in blo.SETTINGS
            }
            for text in (blo.FOUR_PAGES, blo.BOOK)
        },
    }
    monkeypatch.setattr(blo, "measure_all", lambda *args: found)

    said = blo.run(None)

    assert said.verdict == "holds"
    assert said.check.passed
    assert "opener four pages: undecided (check failed)" in said.sentence
    assert said.number("z rank ligature X null book").value == 3.09


def test_z_rank_holds_at_both_ends() -> None:
    assert round(blo.z_rank(1 / 1001, 1000), 2) == 3.09
    assert blo.z_rank(1.0, 1000) < -3
