import json

import pytest

from box.wheel import cut
from box.wheel import knife
from box.wheel import dialing
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import round_trip_prefix as rp

MARK_BASE = "mark|q1|dr4.7|hr3.30|pr4.17.whole|rr4.7.tail"
THREAD_BASE = "thread|q4+thread1+before|q4+thread4+item|none|f0"


def test_every_rule_takes_every_q_and_the_mark_has_no_place():
    mark, thread = rp.member_rules(rp.MARK), rp.member_rules(rp.THREAD)

    assert len(thread) == len({(rules.name, stretch) for rules, stretch in thread})
    assert {(rules.q_prefix, rules.q_aim) for rules, _ in thread} == set(rp.Q_AXIS)
    assert any(rules.aim == wr.AIM_PLACE for rules, _ in thread)
    assert not any(rules.aim == wr.AIM_PLACE for rules, _ in mark)
    assert len(thread) == len(mark) + 3 * len(rp.Q_AXIS) * 2


def test_a_member_name_reads_back():
    base, rules, stretch = rp.member_named(rp.PLANTED[rp.MARK])

    assert rp.member_name(base, rules, stretch) == rp.PLANTED[rp.MARK]
    assert (rules.q_prefix, rules.q_aim, rules.aim) == ("qo", True, "plain.q1")
    with pytest.raises(ValueError):
        rp.member_named(MARK_BASE + "|off|word")


def test_the_mark_book_cuts_what_the_dials_say():
    book = rp.bound_named(MARK_BASE).books[rp.FAMILY]
    _, quarter, dial, hold, _, rest = MARK_BASE.split("|")
    dial, hold = rp.marker_of(dial[1:]), rp.marker_of(hold[1:])
    rest_marker = rest[1:].rsplit(".", 1)[0]
    rest_marker = rp.marker_of(rest_marker)
    table = dialing.table(knife.Knife(rest_marker, hold.ring), dialing.TAIL, cut.Rule(cut.SIGN, cut.SKIP), dial, hold)
    pieces = rp.world().universe.pieces

    assert book.shape == (wr.FAMILY, 17, wr.ROLES)
    assert (book[:, :, 0] == book[:1, :, 0]).all()
    for letter, turn in ((0, 0), (5, 30), (16, 67)):
        place = letter + 17 * (int(quarter[1:]) - 1)
        got = book[turn, letter, 1]
        assert (None if got < 0 else pieces[got]) == table[place][turn]
    assert len({tuple(book[:, letter, 1].tolist()) for letter in range(17)}) > 1


def test_the_thread_book_puts_the_prefix_of_ring_1_first():
    book = rp.bound_named(THREAD_BASE).books[rp.FAMILY]
    pieces = rp.world().universe.pieces
    prefixes = {pieces[x] for x in book[:, :, 0].reshape(-1).tolist() if x >= 0}

    assert ("q",) in prefixes and ("q", "o", "k", "a") in prefixes
    assert (book[:, :, 0] == book[:1, :, 0]).all()


def test_a_batch_counts_its_marks_or_its_steps():
    assert rp.batch_of(MARK_BASE) == "mark3"
    assert rp.batch_of(THREAD_BASE) == "thread11"
    assert rp.batch_of("thread|q1+find4+thread1+sign|q1+below+thread4+item|none|f2") == "thread22"


def test_the_shape_cuts_the_q_prefix_off_a_word():
    assert rp.q_cut_of("qokaiin", "qo") == ("q", "o")
    assert rp.q_cut_of("qokaiin", "qok") == ("q", "o", "k")
    assert rp.q_cut_of("okaiin", "q") == ()
    shape, cuts = rp.shape_for("pages", "qo", True)
    plain, none = rp.shape_for("pages", None, False)
    flat = [c for page in cuts for row in page for c in row]
    assert none is None and any(flat)
    lengths = [n for _, rows in shape.pages for row in rows for n in row]
    full = [n for _, rows in plain.pages for row in rows for n in row]
    assert sum(full) - sum(lengths) == sum(len(c) for c in flat if c)


def test_a_member_goes_through_the_round_trip_and_stops_or_reads(monkeypatch):
    trial = rp.Trial(rp.DRAW_SEED, 5)
    base, rules, stretch = rp.member_named(rp.PLANTED[rp.MARK])
    monkeypatch.setattr(rp, "LEAST_PARSED", 2.0)

    one, parsed = trial.member(base, rules, stretch)
    off, _ = trial.member(base, wr.Rules(), "line")

    assert one["back"] >= rp.LEAST_BACK and one["policy"] in (rp.SHAPE, rp.STUCK)
    assert set(one["parsed_q"]) == set(rp.TEXTS) and one["battery"] is None
    assert any(form.startswith("qo") for form in parsed)
    assert off["policy"] == rp.SHAPE and "lost" in off


def test_the_job_lines_carry_the_batch(capsys):
    rp.jobs(type("A", (), {"batch": "mark3", "parts": 2})())

    lines = capsys.readouterr().out.splitlines()
    assert lines[1] == "round_trip_prefix: run --batch mark3 --part 1 --parts 2 --job round_trip_prefix_mark3_0001"


def test_the_summary_reads_a_made_up_checkpoint(tmp_path, capsys):
    shares = {text: 0.5 for text in rp.TEXTS}
    one = {"back": 0.97, "lost": 0.1, "policy": "shape", "parsed": shares, "parsed_q": shares, "parsed_other": shares, "unparsed": [], "battery": None, "latin": None}
    record = {
        "finished": True,
        "tokens": {"qokaiin": 3, "daiin": 2},
        "parsed_by": {"daiin": 1},
        "planted": None,
        "members": {MARK_BASE + "|aim:plain.q1,q:qo@|page": one, MARK_BASE + "|off|line": one | {"back": 0.2}},
        "envelope": {MARK_BASE: {"off": 0.6, "q": 0.2, "qo": 0.55, "qok": 0.1}, TWO_ONE: {"off": 0.1, "q": 0.1, "qo": 0.1, "qok": 0.1}},
        "envelope_by": {"qokaiin": 1, "shedy": 2},
        "cut": 7,
    }
    path = tmp_path / "a.json"
    path.write_text(json.dumps(record))

    rp.summary(type("A", (), {"files": [str(path)]})())

    out = capsys.readouterr().out
    assert "  members: 2" in out and "give their Latin back: 1" in out
    assert "qo@   1 / 1 / 1" in out and "qokaiin 3 0" in out
    assert "1 of 2 bases write at least 0.5 of them under some q; 7 members under it not run" in out
    assert "shedy 0 0 2" in out


def test_writes_plain_text_drops_a_role_that_copies_the_letter():
    bound = rp.bound_named("thread|q4+thread1+before|q4+find4+sign|none|f0")

    assert rp.writes_plain_text(bound)
    assert not rp.writes_plain_text(rp.bound_named(THREAD_BASE))


TWO_ONE = "two.near|one|q1|dr4.7|hr3.30|pr4.7.whole.1|ar4.7.tail.3|b-"
TWO_PAIR = "two.near|pair|q2|dr3.18|hr4.1|pr3.18.head.1|ar3.18.tail.4|br4.1.head.3"
TWO_NEXT = "two.near|next|q2|dr3.18|hr4.1|pr4.1.head.3|ar3.18.tail.4|br3.18.whole.1"


def test_a_cut_of_two_reads_the_book_of_mark():
    two = rp.bound_named(TWO_ONE).books[rp.FAMILY]
    mark = rp.bound_named("mark.near|q1|dr4.7|hr3.30|pr4.7.whole|rr4.7.tail").books[rp.FAMILY]

    assert (two == mark).all()
    assert rp.batch_of(TWO_PAIR) == "two1pair" and rp.batch_of(TWO_NEXT) == "two3next"
    with pytest.raises(ValueError):
        rp.Cut.named("r4.7.tail.4")


def test_a_pair_writes_both_pieces_of_a_cell_as_one_extra_piece():
    bound = rp.bound_named(TWO_PAIR)
    _, _, quarter, dial, hold, _, first, second = TWO_PAIR.split("|")
    dial, hold = rp.marker_of(dial[1:]), rp.marker_of(hold[1:])
    a = rp.role_cells(rp.Cut.named(first[1:]), 2, dial, hold, True)
    b = rp.role_cells(rp.Cut.named(second[1:]), 2, dial, hold, True)
    own = rp.world().universe.pieces
    book = bound.books[rp.FAMILY]

    assert book.shape == (wr.FAMILY, 17, 2) and len(bound.pieces) > len(own)
    for turn, letter in ((0, 0), (20, 5), (67, 16)):
        if a[turn, letter] >= 0 and b[turn, letter] >= 0:
            assert bound.pieces[book[turn, letter, 1]] == own[a[turn, letter]] + own[b[turn, letter]]
    extra = bound.pieces[len(own) :]
    assert list(extra) == sorted(extra) and not set(extra) & set(own)


def test_next_has_three_roles_and_a_split_prefix_takes_ring_1_by_the_quarter_of_the_turn():
    book = rp.bound_named(TWO_NEXT).books[rp.FAMILY]
    split = "two.near|one|q2|dr3.18|hr4.1|pr3.18.head.1/r4.1.head.3/1010|ar3.18.tail.4|b-"
    ring1 = rp.bound_named("two.near|one|q2|dr3.18|hr4.1|pr3.18.head.1|ar3.18.tail.4|b-").books[rp.FAMILY][:, :, 0]
    ring3 = rp.bound_named("two.near|one|q2|dr3.18|hr4.1|pr4.1.head.3|ar3.18.tail.4|b-").books[rp.FAMILY][:, :, 0]
    both = rp.bound_named(split).books[rp.FAMILY][:, :, 0]

    assert book.shape == (wr.FAMILY, 17, 3)
    assert (both[:17] == ring1[:17]).all() and (both[17:34] == ring3[17:34]).all() and (both[34:51] == ring1[34:51]).all()
    assert rp.batch_of(split) == "two13one"


def test_every_batch_of_two_names_its_own_bases():
    names = rp.two_names("two3next")

    assert names and all(rp.batch_of(name) == "two3next" for name in names[:: max(1, len(names) // 50)])
    for name in names[:: max(1, len(names) // 200)]:
        hold = rp.marker_of(name.split("|")[4][1:])
        second = rp.Cut.named(name.split("|")[7][1:])
        assert not (second.marker == hold and second.ring == rp.PREFIX_RING)
    assert rp.planted_of("two3next") == rp.PLANTED["two.next"] and rp.planted_of("marknear2") == rp.PLANTED[rp.MARK]


def test_the_envelope_bounds_what_a_member_reads(monkeypatch):
    monkeypatch.setattr(rp, "LEAST_BACK", 0.9)  # the bound is tested, not the gate: this member gives 0.944 of its Latin back
    trial = rp.Trial(rp.DRAW_SEED, 5)
    base = "mark.near|q3|dr4.1|hr3.18|pr4.1.head|rr4.1.tail"
    shares, spelled = trial.envelope(base)
    one, parsed = trial.member(base, wr.rules_named("aim:lastrow.near,q:q"), "page")

    assert set(shares) == {"off", "q", "qo", "qok"}
    assert one["parsed"]["pages"] <= shares["q"] < rp.LEAST_PARSED
    pages = {word.written for _, lines in rt_pages() for line in lines for word in line}
    assert parsed & pages <= spelled


def rt_pages():
    from bruteforcers.short_programs import round_trip as rt

    return rt.manuscript("pages")


def test_a_pair_base_gets_a_world_of_its_own_and_the_wheel_back_after_it():
    trial = rp.Trial(rp.DRAW_SEED, 5)
    pair = trial.world_of(trial.bound(TWO_PAIR))
    shares, _ = trial.envelope(TWO_PAIR)

    assert pair is not trial.world and len(pair.universe.pieces) == len(trial.bound(TWO_PAIR).pieces)
    assert all(0 <= share <= 1 for share in shares.values())
    assert trial.world_of(trial.bound(TWO_ONE)) is trial.world


def test_a_batch_of_two_is_kept_as_a_mask_over_its_names():
    names = rp.two_names("two3one")
    kept = names[3::7]

    assert rp.bases_of_mask("two3one", rp.its_mask("two3one", kept)) == kept


PAIR_BEST = "two.near|pair|q1|dr4.33|hr3.20|pr4.33.head.3|ar3.20.head.4|br3.20.tail.1"


def test_describe_base_tells_every_rest_without_cutting_a_piece_it_lacks():
    told = {rest: rp.describe_base(PAIR_BEST.replace("|pair|", f"|{rest}|")) for rest in rp.PAIRS}

    assert rp.describe_base(TWO_ONE).count("every later letter") == 1 and ", then" not in rp.describe_base(TWO_ONE)
    assert "the second letter" in rp.describe_base(TWO_NEXT)
    assert all(", then tail of ring 1" in one for one in told.values())
    assert len(set(told.values())) == len(rp.PAIRS)


def pieces_of(base: str) -> tuple[list, list, list, object]:
    _, _, quarter, dial, hold, _, first, second = base.split("|")
    quarter, dial, hold = int(quarter[1:]), rp.marker_of(dial[1:]), rp.marker_of(hold[1:])
    a = rp.role_cells(rp.Cut.named(first[1:]), quarter, dial, hold, True)
    b = rp.role_cells(rp.Cut.named(second[1:]), quarter, dial, hold, True)
    far = rp.role_cells(rp.Cut.named(second[1:]), quarter, dial, hold, False)
    return a, b, far, rp.bound_named(base)


def test_a_short_rest_writes_the_first_piece_alone_where_its_rule_says_and_the_pair_elsewhere():
    own = rp.world().universe.pieces
    for rest, alone_where in ((rp.PAIR_ONE, lambda a, b, far: len(own[a]) == 1), (rp.PAIR_GAP, lambda a, b, far: far < 0)):
        a, b, far, bound = pieces_of(PAIR_BEST.replace("|pair|", f"|{rest}|"))
        book = bound.books[rp.FAMILY]
        alone = paired = 0
        for turn in range(0, wr.FAMILY, 3):
            for letter in range(17):
                x, y, z = int(a[turn, letter]), int(b[turn, letter]), int(far[turn, letter])
                if x < 0 or y < 0:
                    continue
                if alone_where(x, y, z):
                    alone += 1
                    assert bound.pieces[book[turn, letter, 1]] == own[x]
                else:
                    paired += 1
                    assert bound.pieces[book[turn, letter, 1]] == own[x] + own[y]
        assert alone and paired
        assert rp.batch_of(bound.program) == f"two3{rest}" and rp.planted_of(f"two13{rest}") == rp.PLANTED[f"two.{rest}"]


def test_pairsecond_writes_the_second_letter_by_the_first_piece_and_every_later_one_by_the_pair():
    a, _, _, bound = pieces_of(PAIR_BEST.replace("|pair|", f"|{rp.PAIR_SECOND}|"))
    book = bound.books[rp.FAMILY]
    pair = rp.bound_named(PAIR_BEST)

    assert book.shape == (wr.FAMILY, 17, 3)
    assert (book[:, :, 1] == a).all()
    later, paired = book[:, :, 2].reshape(-1), pair.books[rp.FAMILY][:, :, 1].reshape(-1)
    assert ((later < 0) == (paired < 0)).all()
    assert [bound.pieces[x] for x in later if x >= 0] == [pair.pieces[x] for x in paired if x >= 0]


def test_the_envelope_command_reports_a_batch(capsys):
    rp.envelopes(type("A", (), {"batch": ["two3one"], "bases": 2})())

    out = capsys.readouterr().out
    assert out.startswith("two3one: 1728 bases, 2 tried") and "watched words" in out
