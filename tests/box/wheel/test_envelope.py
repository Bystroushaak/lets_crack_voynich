import ast
import dataclasses
from pathlib import Path
from collections import Counter

import pytest
from box import sources
from box.sources import f66r
from box.wheel import envelope

PAGES_IN = {
    "f49v": lambda: sources.page("f49v").words(),
    "f58r": lambda: sources.page("f58r").words(),
    "f85r1": lambda: sources.page("f85r1").words(),
    "f66r": lambda: [word for line in f66r.lines("paper") for word in line],
}


def word_at(page: str, locus: str, written: str) -> envelope.Envelope:
    return next(word for word in envelope.catalog(page).words() if word.locus == locus and word.written == written)


def places(locations) -> set[tuple[int, int]]:
    return {(location.ring, location.place) for location in locations}


def test_ytaipom_takes_yt_from_yty_and_ai_only_as_an_a_family_cut() -> None:
    word = word_at("f58r", "f58r.34", "ytaipom")

    found = word.decompositions()

    with_yt = [decomposition for _, decomposition in found if decomposition.pieces[0].text == "yt"]
    assert with_yt
    yt = with_yt[0].pieces[0].locations
    assert [(location.ring, location.place, location.item, location.whole) for location in yt] == [
        (1, 21, "yty", False)
    ]
    assert 89 <= yt[0].angle_start < yt[0].angle_end <= 95
    for _, decomposition in found:
        for piece in decomposition.pieces:
            if "p" in piece.letters:
                assert places(piece.locations) <= {(2, 42), (2, 59), (1, 29), (1, 32)}
                assert {location.item for location in piece.locations if location.ring == 1} <= {"pchchy", "opaiin"}
            if piece.text == "ai":
                assert all(location.a_cut for location in piece.locations)


def test_daiin_is_a_whole_item_of_ring_3_and_d_plus_aiin() -> None:
    variant = envelope.decompose_spellings(("daiin",))[0]

    found = {decomposition.text: decomposition for decomposition in variant.decompositions()}

    whole = [location for location in found["daiin"].pieces[0].locations if location.whole]
    assert places(whole) == {(3, 0), (3, 26)}
    aiin = found["d+aiin"].pieces[1]
    assert {(3, 27), (4, 5)} <= places(location for location in aiin.locations if location.whole)
    assert found["d+aiin"].a_cuts == 0


def test_ain_is_no_item_and_rain_comes_only_through_a_cut() -> None:
    assert not envelope.index().locations(tuple("ain"))

    found = envelope.decompose_spellings(("rain",))[0].decompositions()

    assert found
    assert all(decomposition.cuts > 0 and decomposition.a_cuts > 0 for decomposition in found)


def test_two_sh_d_and_ar_are_four_whole_items() -> None:
    word = word_at("f85r1", "f85r1.26", "shshdar")

    whole = [
        decomposition
        for _, decomposition in word.decompositions()
        if decomposition.size == 4 and decomposition.wholes == 4
    ]

    assert any(
        decomposition.pieces[2].text == "d"
        and (4, 27) in places(location for location in decomposition.pieces[2].locations if location.whole)
        and decomposition.pieces[3].text == "ar"
        for decomposition in whole
    )
    sh_items = {(1, 17), (3, 22)}
    assert any(
        sh_items <= places(location for location in decomposition.pieces[0].locations if location.whole)
        for decomposition in whole
    )


def test_f_stands_in_quarters_1_and_2_and_p_in_3_and_4_and_never_meet() -> None:
    for piece, found in envelope.index().items():
        if "f" in piece:
            assert {location.quarter for location in found} <= {1, 2}, piece
            assert all("f" in location.item for location in found)
        if "p" in piece:
            assert {location.quarter for location in found} <= {3, 4}, piece
            assert all("p" in location.item for location in found)
    assert len(envelope.index().locations(("f",))) == 9
    assert len(envelope.index().locations(("p",))) == 4


def test_q_stands_once_on_the_wheel_in_qokar() -> None:
    found = envelope.index().locations(("q",))

    assert [(location.ring, location.place, location.item) for location in found] == [(1, 39, "qokar")]


@pytest.mark.parametrize("page", envelope.PAGES)
def test_every_word_of_the_page_is_decomposed_or_listed(page: str) -> None:
    catalog = envelope.catalog(page)

    expected = [(word.locus, word.index, word.written) for word in PAGES_IN[page]()]

    assert [(word.locus, word.index, word.written) for word in catalog.words()] == expected
    for word in catalog.words():
        assert word.decomposable or all(variant.fewest() is None for variant in word.variants)
        assert word.count() == sum(variant.count() for variant in word.variants)


def test_pieces_spell_their_variant_on_a_whole_page() -> None:
    for word in envelope.catalog("f49v").words():
        for variant in word.variants:
            found = variant.decompositions()
            assert len(found) == variant.count()
            for decomposition in found:
                assert tuple(letter for piece in decomposition.pieces for letter in piece.letters) == variant.letters
                assert all(piece.locations for piece in decomposition.pieces)


def test_decompositions_go_cheapest_first() -> None:
    found = envelope.decompose_spellings(("qokeedy",))[0].decompositions()

    costs = [decomposition.cost for decomposition in found]
    assert costs == sorted(costs)


def test_no_grouping_of_rings_into_discs() -> None:
    tree = ast.parse(Path(envelope.__file__).read_text(encoding="utf-8"))
    imported = {node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)} | {
        alias.name for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names
    }

    assert not {name for name in imported if name and (name.startswith("box.wheel.") or name == "box.wheel")}
    assert not [
        field.name for field in dataclasses.fields(envelope.Location) if "disc" in field.name or "turn" in field.name
    ]


def bench_tokens(page: str, gallows: str, mode: str = envelope.MODE) -> list[envelope.Envelope]:
    return [word for word in envelope.catalog(page, mode).words() if f"c{gallows}h" in word.written]


def test_wheel_mode_takes_sh_and_ch_as_signs_of_the_wheel() -> None:
    variants = envelope.decompose_spellings(("shshdar",))
    chedy = envelope.decompose_spellings(("chedy",))

    assert [variant.letters for variant in variants] == [("sh", "sh", "d", "a", "r")]
    cheapest = variants[0].decompositions()[0]
    assert (cheapest.text, cheapest.size, cheapest.wholes) == ("sh+sh+dar", 3, 2)
    assert {(1, 17), (3, 22)} <= places(location for location in cheapest.pieces[0].locations if location.whole)
    assert [variant.letters for variant in chedy] == [("ch", "e", "d", "y")]
    ch_items = {location.item for location in envelope.index().locations(("ch",))}
    assert ch_items == {"pchchy", "ofchey", "soefchees", "chedaiin", "chety", "tchor"}


@pytest.mark.parametrize("page", envelope.PAGES)
def test_the_canon_of_box_sources_is_the_wheel_mode_word_for_word(page: str) -> None:
    """T139: per unit of every spelling, the wheel mode's canon readings (no opener, no ligature) are box.sources'."""
    for word in PAGES_IN[page]():
        for spelling, units in zip(word.variants, word.alternatives, strict=True):
            options = envelope.unit_options(spelling, "wheel")
            canon = tuple(
                tuple(option.signs for option in unit if envelope.reading_class(option.reading) in ("", envelope.CANON_READING))
                for unit in options
            )
            assert canon == units, (page, word.locus, spelling)
    assert envelope.unit_options("chedy", "wheel")[0] == (envelope.Option(("ch",)),)
    assert envelope.unit_options("chedy", "bench")[0] == (envelope.Option(("e", "e")),)


def test_a_bench_gallows_is_a_sign_off_the_wheel_and_its_word_is_not_written() -> None:
    """RemoteFox 9 Nov 2026: "nechci cth nadále rozkládat na ete a tak podobně"; nothing on the wheel stands in for cth."""
    (chcthy,) = envelope.decompose_spellings(("chcthy",))
    (chedy,) = envelope.decompose_spellings(("chedy",))

    assert chcthy.letters == ("ch", "cth", "y") and chcthy.readings == ()
    assert chcthy.fewest() is None and chcthy.off_wheel() == ("cth",)
    assert all(not location.opener for found in envelope.index().values() for location in found)
    assert chedy.fewest() is not None and chedy.off_wheel() == ()
    assert envelope.off_wheel((chcthy,)) == ("cth",) and envelope.off_wheel((chcthy, chedy)) == ()
    assert [variant.letters for variant in envelope.decompose_spellings(("ctaiin",))] == [("ct", "a", "i", "i", "n")]

    tokens = [word for page in envelope.PAGES for word in bench_tokens(page, "t")]
    assert len(tokens) == 23
    assert all(not word.decomposable and "cth" in word.off_wheel for word in tokens)
    chedy_word = next(word for page in envelope.PAGES for word in envelope.catalog(page).words() if word.written == "chedy")
    assert chedy_word.decomposable and chedy_word.off_wheel == ()


def test_a_cth_token_has_a_ligature_decomposition_through_tchor_or_oteeody() -> None:
    tokens = [word for page in envelope.PAGES for word in bench_tokens(page, "t", envelope.SPLIT_MODE)]

    assert len(tokens) == 23
    for word in tokens:
        ligatures = [
            (variant, decomposition)
            for variant, decomposition in word.decompositions()
            if variant.readings == (envelope.LIGATURE_FIRST,)
        ]
        assert ligatures, word.written
        for variant, decomposition in ligatures:
            ((start, end),) = variant.joined
            holder = next(piece for piece in decomposition.pieces if piece.start <= start and end <= piece.end)
            assert {location.item for location in holder.locations} <= {"tchor", "oteeody"}
    cthor = envelope.decompose_spellings(("cthor",), envelope.SPLIT_MODE)
    whole = [variant for variant in cthor if variant.readings == (envelope.LIGATURE_FIRST,) and variant.fewest() == 1]
    assert [variant.text for variant in whole] == ["tchor"]
    assert places(whole[0].decompositions()[0].pieces[0].locations) == {(3, 21)}


def test_the_opener_is_row_place_16_and_ring_4_place_8_a_variant() -> None:
    variant = next(variant for variant in envelope.decompose_spellings(("ckhy",), envelope.SPLIT_MODE) if variant.readings == ("opener",))

    opener = variant.decompositions()[0].pieces[0]

    assert opener.text == "c"
    assert [(location.ring, location.place, location.opener) for location in opener.locations] == [
        (2, 15, envelope.ROW_OPENER),
        (2, 32, envelope.ROW_OPENER),
        (2, 49, envelope.ROW_OPENER),
        (2, 66, envelope.ROW_OPENER),
        (4, 8, f"{envelope.RING_4_OPENER}, variant"),
    ]
    assert all(location.item == "e" for location in opener.locations)
    assert 30 < opener.locations[0].angle_start < 38


def test_without_ring_2_ring_4_place_8_is_the_opener_and_p_stands_whole_nowhere() -> None:
    pieces = envelope.index(envelope.SPLIT_MODE, (1, 3, 4))

    assert all(location.ring != 2 for found in pieces.values() for location in found)
    assert [(location.ring, location.place, location.opener) for location in pieces.locations(("c",))] == [
        (4, 8, envelope.RING_4_OPENER)
    ]
    assert not any(location.whole for location in pieces.locations(("p",)))
    assert any(location.whole for location in envelope.index().locations(("p",)))


def test_no_gallows_stands_after_ch_or_e_e_so_a_ligature_is_always_x_first() -> None:
    for gallows in "ktpf":
        assert not envelope.index().locations(("e", "e", gallows))
        assert not envelope.index().locations(("ch", gallows))
    assert envelope.index().locations(("k", "e", "e"))
    assert envelope.index().locations(("f", "ch"))


def test_bench_mode_reproduces_the_catalogue_of_1_november() -> None:
    pieces = envelope.index("bench")
    words = [word for page in envelope.PAGES for word in envelope.catalog(page, "bench").words()]

    assert (len(pieces), sum(map(len, pieces.values()))) == (602, 1480)  # 599 before ring 3's `kedar` read `tedar` (21 Dec)
    assert len(words) == 1135
    assert sum(len(word.variants) for word in words) == 4286  # 4300 before his `_` in braces read as "defined" (2 Nov)
    assert sum(word.count() for word in words) == 408744
    fewest = Counter(word.fewest() for word in words)
    assert fewest == {1: 270, 2: 584, 3: 243, 4: 31, 5: 6, 6: 1}
