import random

import pytest
from box.sources import f66r
from box.sources import wheel as data
from box.wheel import thread
from box.wheel import readers
from box.wheel import envelope
from box.wheel import geometry_vm

PROTOTYPE_RINGS = (1, 3, 4)


@pytest.fixture(scope="module")
def paper() -> list:
    return f66r.lines("paper")


def item(ring: int, text: str) -> data.GlyphItem:
    return next(found for found in data.glyphs(ring) if found.text == text)


def spot_of(letters: str, ring: int, text: str, cut: str) -> thread.Spot:
    return next(
        spot for spot in thread.spots(tuple(letters)) if spot.ring == ring and spot.item == text and spot.cut == cut
    )


def compositions(word, cuts=thread.PROTOTYPE_CUTS, rings=thread.RINGS, same=thread.CLEAN) -> list[thread.Composition]:
    return [c for v in envelope.decompose(word, rings=rings).variants for c in thread.compositions(v, cuts, rings=rings, same=same)]


def test_left_right_whole_intervals_follow_the_glyph_convention() -> None:
    qokar = item(1, "qokar").glyphs
    left = spot_of("qok", 1, "qokar", thread.LEFT)
    right = spot_of("okar", 1, "qokar", thread.RIGHT)
    whole = spot_of("qokar", 1, "qokar", thread.WHOLE)

    assert left.arc == pytest.approx((qokar[2].start, qokar[3].end))
    assert right.arc == pytest.approx((qokar[0].start, qokar[1].end))
    assert whole.arc == pytest.approx((qokar[0].start, qokar[-1].end))


def test_sign_and_inner_take_their_span_and_inner_keeps_two_cuts() -> None:
    oteeody = item(4, "oteeody").glyphs
    sign = spot_of("t", 4, "oteeody", thread.SIGN)
    inner = spot_of("tee", 4, "oteeody", thread.INNER)

    assert sign.arc == pytest.approx((oteeody[1].start, oteeody[1].end))
    assert inner.arc == pytest.approx((oteeody[1].start, oteeody[3].end))
    assert [x for cut in inner.cuts for x in cut] == pytest.approx([oteeody[0].start, oteeody[1].end, oteeody[3].start, oteeody[4].end])


def test_one_letter_item_is_whole_only() -> None:
    assert {spot.cut for spot in thread.spots(("e",)) if spot.ring == 4 and spot.item == "e"} == {thread.WHOLE}


def test_centre_and_dairal_give_pieces() -> None:
    assert any(spot.item == "arkaldy" and spot.cut == thread.RIGHT for spot in thread.spots(tuple("kaldy")))
    assert any(spot.ring == data.OUTSIDE_RING and spot.cut == thread.LEFT for spot in thread.spots(tuple("dair")))


def test_i290_four_words_from_one_thread(paper) -> None:
    words = paper[4][:4]
    assert [w.written for w in words] == ["qokeeody", "qokeody", "qokeody", "qokar"]
    found = {w.written: compositions(w) for w in words}

    shapes = {
        w: {c.describe(v.letters) for v in envelope.decompose(word).variants for c in thread.compositions(v, thread.PROTOTYPE_CUTS) if c.size == 2}
        for w, word in zip(["qokeeody", "qokeody"], words[:2])
    }
    assert "qok(r1 qokar left) + eeody(r4 oteeody right)" in shapes["qokeeody"]
    assert "qok(r1 qokar left) + eody(r4 oteeody right)" in shapes["qokeody"]

    pairs = {w: thread.disc_pairs(found[w], thread.PROTOTYPE_CUTS) for w in found}
    common = None
    for w in ("qokeeody", "qokeody"):
        arcs = thread.turn_arcs(pairs[w])
        common = arcs if common is None else thread.arcs_meet(common, arcs)
    window = [a for a in common if thread.holds_at((a,), -30.0)]
    assert len(window) == 1
    assert (thread.signed(window[0][0]), thread.signed(window[0][1])) == pytest.approx((-32.65, -26.85), abs=0.01)

    theta = None
    for w in ("qokeeody", "qokeody", "qokeody", "qokar"):
        here = thread.thread_arcs(pairs[w], -30.0)
        theta = here if theta is None else thread.arcs_meet(theta, here)
    assert len(theta) == 1
    assert theta[0] == pytest.approx((226.05, 227.25), abs=0.01)
    assert 224.6 <= theta[0][0] and theta[0][1] <= 229.2


def test_i290_line_walks_in_few_positions(paper) -> None:
    line = [envelope.decompose(w).variants for w in paper[4][:4]]
    walk = readers.line_walk(line, turns=(-30.0,), cuts=thread.PROTOTYPE_CUTS)
    assert walk.positions == 1 and walk.skipped == ()


@pytest.mark.parametrize("line,clicks,one", [
    (1, 24.3, ["okal", "okedy", "okedy"]),
    (4, 9.5, ["qokeeody", "qokar", "sheky", "qokeeody", "okedy"]),
])
def test_agrees_with_the_prototype_at_minus_24(paper, line, clicks, one) -> None:
    words = paper[line]
    variants = [envelope.decompose(w, rings=PROTOTYPE_RINGS).variants for w in words]
    cost, skipped, _ = readers.movement_walk(variants, -24.0, rings=PROTOTYPE_RINGS)
    assert round(cost / thread.CLICK, 1) == clicks and skipped == ()

    found = []
    for w in words:
        sized = [c for c in compositions(w, rings=PROTOTYPE_RINGS, same=thread.ANY_SAME) if 2 <= c.size <= 4]
        if thread.holds_at(thread.turn_arcs(thread.disc_pairs(sized, thread.PROTOTYPE_CUTS)), -24.0):
            found.append(w.written)
    assert found == one


def between_signs(found: data.GlyphItem, at: int) -> bool:
    """A cut before glyph `at` falls between two signs of the wheel (not inside ch or sh)."""
    return not (found.glyphs[at].text == "h" and found.glyphs[at - 1].text in ("c", "s"))


def plant_word(rng: random.Random, delta: float) -> str | None:
    """A word written by the I290 shape at the turn delta: the left part of a ring-1 item up to a thread, the right
    part of the ring-3 or ring-4 item under the same thread; cuts between signs of the wheel."""
    theta = rng.uniform(0, 360)
    point = thread.arc(theta, theta + 1e-6)
    outer = [(i, g) for i in data.glyphs(1) for g in range(1, len(i.glyphs)) if between_signs(i, g) and thread.meet(thread.arc(i.glyphs[g - 1].start, i.glyphs[g].end), point)]
    inner = [(i, g) for r in (3, 4) for i in data.glyphs(r) for g in range(1, len(i.glyphs)) if between_signs(i, g) and thread.meet(thread.arc(i.glyphs[g - 1].start + delta, i.glyphs[g].end + delta), point)]
    if not outer or not inner:
        return None
    (top, b), (bottom, a) = rng.choice(outer), rng.choice(inner)
    left = "".join(g.text for g in top.glyphs[:b])
    right = "".join(g.text for g in bottom.glyphs[a:])
    if "@" in left + right:
        return None
    return left + right


def test_small_plant_finds_its_turn() -> None:
    rng = random.Random(8)
    delta = -40.0
    lines = []
    while len(lines) < 3:
        line = []
        while len(line) < 6:
            word = plant_word(rng, delta)
            if word:
                line.append(word)
        lines.append(line)

    page = []
    for line in lines:
        sets = []
        for written in line:
            variants = envelope.decompose_spellings((written,))
            found = [c for v in variants for c in thread.compositions(v, thread.PROTOTYPE_CUTS)]
            sets.append(thread.turn_arcs(thread.disc_pairs(found, thread.PROTOTYPE_CUTS)))
        profile = thread.count_profile(sets)
        best = max(count for _, _, count in profile)
        assert best == len(line)
        assert any(lo <= delta <= hi for lo, hi, count in profile if count == best)
        page.append(sets)
    total = thread.count_profile([s for sets in page for s in sets])
    best = max(count for _, _, count in total)
    winners = [(lo, hi) for lo, hi, count in total if count == best]
    assert best == 18 and len(winners) == 1 and winners[0][0] <= delta <= winners[0][1]


def kinds_of(written: str) -> set[frozenset[str]]:
    variants = envelope.decompose_spellings((written,))
    return {c.same for v in variants for c in thread.compositions(v, thread.PROTOTYPE_CUTS, same=thread.ANY_SAME, groupings=("12|34",)) if c.same}


def test_two_pieces_of_one_item_are_named() -> None:
    assert thread.same_item_kind((0, 4), (5, 7), True) == thread.SKIP
    assert thread.same_item_kind((0, 3), (3, 4), False) == thread.SANDWICH
    assert thread.same_item_kind((0, 1), (1, 5), True) == thread.DEGENERATE
    assert thread.same_item_kind((3, 4), (0, 3), True) == thread.REVERSED
    assert thread.same_item_kind((0, 3), (2, 4), True) is None
    assert frozenset({thread.SKIP}) in kinds_of("oteedy")
    assert frozenset({thread.SANDWICH}) in kinds_of("okedy")
    assert frozenset({thread.DEGENERATE}) in kinds_of("qokar")


def test_clean_keeps_one_piece_of_an_item() -> None:
    variants = envelope.decompose_spellings(("qokar",))
    clean = [c for v in variants for c in thread.compositions(v, thread.PROTOTYPE_CUTS, groupings=("12|34",))]
    assert clean and all(len({(s.ring, s.place) for s in c.spots}) == c.size for c in clean)


def test_four_discs_are_a_default_grouping_and_nothing_is_cut_silently() -> None:
    def count(word: str, groupings: tuple[str, ...]) -> int:
        variants = envelope.decompose_spellings((word,), rings=thread.RINGS)
        return sum(len(thread.compositions(v, thread.PROTOTYPE_CUTS, groupings=groupings)) for v in variants)

    assert thread.BASIC in thread.GROUPINGS
    assert count("okal", (thread.BASIC,)) == count("okal", thread.GROUPINGS) == 12845
    assert count("ltsholy", thread.GROUPINGS) == 1044
    assert count("ykchdy", ("12|34", *thread.TWO_TURN_GROUPINGS)) == 0
    assert count("ykchdy", thread.GROUPINGS) == 656
    assert count("sholfosdaiin", thread.GROUPINGS) == 0


def test_a_place_of_the_row_is_found_by_its_name() -> None:
    assert thread.row_place_named("170 q4") == 63
    assert all(thread.row_place_named(thread.row_place(p)) == p for p in range(data.ROW_ITEMS))
    with pytest.raises(ValueError):
        thread.row_place_named("170 q5")


@pytest.mark.parametrize(("ring", "layout"), [(3, "12|34"), (4, "123|4")])
def test_the_beak_is_named_by_the_place_its_v_lies_on(ring: int, layout: str) -> None:
    anchor = next(found for found in geometry_vm.ANCHORS if (found.ring, found.place) in ((3, 30), (4, 1)) and found.ring == ring)
    for place in (0, 13, 30, 46, 63, 67):
        aimed = geometry_vm.aim(layout, anchor, (data.ROW_RING, place)).turn
        assert thread.turn_of(place, ring) == pytest.approx(aimed, abs=1e-6)
        assert thread.beak(aimed, ring) == thread.row_place(place)


def test_the_beak_is_the_v_not_the_line_of_the_start() -> None:
    assert thread.beak_tip(3) == pytest.approx(293.975, abs=0.01)
    assert thread.beak_tip(4) == pytest.approx(307.125, abs=0.01)
    assert thread.beak_ring((3, 4, data.CENTRE_RING)) == 3
    assert thread.beak_ring((4, data.CENTRE_RING)) == 4
    assert thread.beak_ring((2, 3, 4, data.CENTRE_RING)) is None

    assert thread.beak(-24.0, 4) == "171 q4"
    assert thread.beak(-24.0) == thread.beak(-24.0, 3) == "~t q4"
    assert thread.beak(-30.0, 3) == "~169v q4"


def test_point_at_says_the_glyph_its_quarter_its_edge_or_the_gap() -> None:
    on = thread.point_at(2, thread.ROW_ZERO - 30)
    assert thread.row_place(on.place) == "170 q4" and on.centred and on.within == (on.place, 0)

    gap = thread.point_at(2, thread.ROW_ZERO - 160)
    assert gap.within is None and abs(gap.quarters) == 2

    edge = thread.point_at(2, thread.ROW_ZERO - 110)
    assert thread.row_place(edge.place) == "171 q3" and edge.within == (edge.place, 0) and abs(edge.quarters) == 2

    item = thread.glyph_item(3, 26)
    a = item.glyphs[0]
    assert thread.point_at(3, (a.start + ((a.end - a.start) % 360) / 2)).centred


def signature(composition: thread.Composition) -> tuple:
    return (composition.variant, composition.bounds, tuple(spot.key for spot in composition.spots))


@pytest.mark.parametrize("side", readers.GREEDY_SIDES)
@pytest.mark.parametrize("word", ["qokeeody", "kodary", "okedy", "sheky"])
def test_greedy_keeps_exactly_the_compositions_of_the_greatest_key(paper, word, side) -> None:
    found = next(w for line in paper for w in line if w.written == word)
    variants = envelope.decompose(found).variants
    every = [c for v in variants for c in thread.compositions(v, thread.PROTOTYPE_CUTS, groupings=(thread.BASIC,))]
    best = max(readers.greedy_key(c, side) for c in every)

    kept = readers.greedy(variants, side)

    assert {signature(c) for c in kept} == {signature(c) for c in every if readers.greedy_key(c, side) == best}


def test_greedy_from_the_left_gives_i290(paper) -> None:
    qokeeody = next(w for w in paper[4] if w.written == "qokeeody")
    variants = envelope.decompose(qokeeody).variants

    [kept] = readers.greedy(variants, thread.LEFT)

    assert [spot.label() for spot in kept.spots] == ["r1 qokar left", "r4 oteeody right"]
    assert [envelope.render(spot.letters) for spot in kept.spots] == ["qok", "eeody"]


@pytest.mark.parametrize("word", ["kodary", "okedy", "qokeeody"])
def test_row_singles_keep_the_greedy_ties_whose_single_letters_are_row_signs(paper, word) -> None:
    found = next(w for line in paper for w in line if w.written == word)
    variants = envelope.decompose(found).variants
    lazy = readers.greedy(variants, thread.LEFT)

    kept = readers.greedy(variants, thread.LEFT, ties=readers.ROW_SINGLES)

    assert {signature(c) for c in kept} == {signature(c) for c in lazy if readers.singles_from_row(c)}
    assert all(spot.ring == 2 for c in kept for spot in c.spots if len(spot.letters) == 1)
    assert all(spot.ring != 2 for c in kept for spot in c.spots if len(spot.letters) > 1)


def test_row_singles_pin_the_row_in_qokedy_and_crack_kodary_and_qokeedy(paper) -> None:
    def kept(word: str) -> list[thread.Composition]:
        found = next(w for line in paper for w in line if w.written == word)
        return readers.greedy(envelope.decompose(found).variants, thread.LEFT, ties=readers.ROW_SINGLES)

    assert kept("qokedy") and all(c.basic[1] is not None for c in kept("qokedy"))
    assert kept("kodary") == []
    assert kept("qokeedy") == []  # q + okee + dy, and q is no sign of the row; `ke` began an item only in the misread `kedar`


def test_a_thread_through_the_middle_of_the_arc_of_any_piece_cuts_that_piece() -> None:
    """
    Every piece the module offers on rings 1 to 4 as whole, left or right, against the core of the cut: a thread
    laid in the middle of the piece's arc crosses its item and, under the module's rule (a glyph under the thread
    goes either way), cuts out exactly its glyphs.
    """
    from box.wheel import arcs
    from box.wheel import cut

    checked = 0
    for spots in thread.spot_index(envelope.MODE, thread.RINGS).values():
        for spot in spots:
            if spot.ring not in cut.ROUND_RINGS or spot.cut not in thread.PROTOTYPE_CUTS:
                continue

            (crossing,) = cut.cross(spot.ring, arcs.middle(spot.arc), cut.GLYPH)
            wanted = "".join(one.text for one in crossing.atoms[spot.glyph_start : spot.glyph_end])
            assert crossing.place == spot.place, spot.label()
            assert wanted in {piece.text for piece in cut.pieces(crossing, thread.CUT_RULE)}, spot.label()
            checked += 1
    assert checked > 500
