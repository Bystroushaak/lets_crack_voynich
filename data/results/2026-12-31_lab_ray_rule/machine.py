"""
The drawn wheel f57v, a disc set on a letter: does what lies on the ray say what the hand copies?

Question: on the wheel as it is drawn (layout 12|3|4: rings 1 and 2 stand, ring 3 and ring 4 turn each by itself) a
disc is turned until its dial lies on a sign of the row: the letter. What is copied then is not looked up in a table
of the hand's own (dial_table, knife_between: such tables are either too poor or so free that wheels with dealt
items write the same). It is read off the wheel: the hand looks at one place of the ray and what kind of thing lies
there says what to copy. RemoteFox, 8 Nov 2026 (main repo, remotefox/loupani_obalky.md L16, translated there): "if
there is something here in this circle at the beaks, then you take single signs. if not, then you copy the right
part. if yes, then you omit a sign". The main repo measured it as a cut rule in one form, a second knife as a
fallback where the first cuts nothing (I326: a full alphabet only as a fixed table), and left the choice by what
lies at another mark uncomputed; as what picks the next disc it counted written words, which no condition on a free
position can lose (dial_sieve README). The uncomputed part is computed here, on the wheel alone: can a reader read
the letters back?

Machine: inscriptions, angles and marks are constants read from box.wheel (the drawn f57v); nothing on the rings is
chosen by the solver. A step: disc 3 or disc 4 is set with its dial (the bare `v` of its ring) on one of the 68
signs of the row; the letter is the sign (place % 17). The discs take turns, so the other disc stands where its last
letter left it. Four places of the wheel are in sight (views):
  above    the dial's own line on standing ring 1 (the item over the letter; the same whatever the other disc does)
  across   the dial's own line on the ring of the other turning disc
  back     the line of the other disc's dial on the ring of the disc just set
  state    the line of the other disc's dial on standing ring 1 (says nothing of the letter: a condition only)
Rule: the hand's program. One view is looked at (`look`); the thing under the line there is a gap between two items,
an item with a sign the text never writes (mark), a single written sign, or a word (with `--classes fine` a word by
whether the line lies on its first sign, its last, or inside). For each class the rule names one view to copy from
and the piece (whole, the sign on the line, before or after the line with the sign under the line before, after,
nearer or skipped). `shared`: one rule for both discs; `each`: a rule per disc. The look `none` is one piece for
everything: one knife and one kind per disc (main repo I325). The look `free` (asked for by name) is no rule but
the ceiling of all of them: every pair of places picks its own view and piece, as the finest sorting of what lies
under the two dial lines would. Between the two, also by name: `column`, the sign the other disc stands on picks
the view and the piece (17 rows: the state alone says what is copied), and `letter`, the letter itself picks them
(the table of dial_table with the two dial lines as its only knives).
Reader: knows where both discs stand before a step. `distinct`: in every used column (place of the other disc) no
two used places of the disc give the same piece, a condition any reader needs. `prefix`: no piece begins another
either, so the reader reads a line sign by sign with no spaces given and never chooses.
Survey: per look and per pair of quarters the discs are held in, the solver picks the rule and the letters; the
count is the letters (of 17) carried on the poorer disc: a letter is carried when in every used column its place
cuts a piece of written signs. `changing` counts the carried letters whose piece is not the same in all used
columns: the share of the alphabet that depends on the state.
Null: the same solver on the wheel with the items of rings 1, 3 and 4 dealt among places of items of the same
length (box.wheel.dealt_items, matched; the marks stay).
Check: every rule is applied again outside the solver and the reader's condition asserted; a writer writes random
messages; a reader given the pieces one by one and the first standing must read the message back, and a reader
given the signs with no piece marked is counted (`prefix` must read every message in one way).
Gap: a line that falls between two items cuts `nothing`, or the `nearest` item as if it lay on its edge sign
(box.wheel.dialing, Nearest); the class under a line follows the same choice.
Control: `--unique` takes every item as an inscription of its own (a piece carries the name of its item); the same
solver must then carry more letters, or the count says nothing about the inscriptions.
Expected before the run (written 31 Dec 2026 before the first solve): with pieces copied from the turning rings only
no rule carries more than the tables of knife_between with a knife per letter (7 to 8 of 17 when a gap cuts
nothing, 9 to 11 with the nearer item); with ring 1 allowed as the source a shared rule carries 10 to 13 and no full
alphabet; the dealt wheels stay within two letters of the drawn one.
Merged: a gallows inside a bench is read as the gallows and the bench (`--bench undone`, the forced cell
gallows-into-bench-after-bench).

Run from the repository root: python3 -B
data/results/2026-12-31_lab_ray_rule/machine.py survey --wheel drawn
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from dataclasses import dataclass

from ortools.sat.python import cp_model

from box.wheel import cut
from box.wheel import knife
from box.wheel import dialing

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
DIAL_TABLE = LAB.parent / "2026-12-31_lab_dial_table/machine.py"
DISCS = (3, 4)
STANDING_RING = 1
PLACES = dialing.PLACES
SIGNS = dialing.QUARTER
QUARTERS = PLACES // SIGNS
ABOVE = "above"
ACROSS = "across"
BACK = "back"
STATE = "state"
NONE = "none"
SOURCES = (ABOVE, ACROSS, BACK)
FREE = "free"
COLUMN = "column"
LETTER = "letter"
LOOKS = (NONE, ABOVE, ACROSS, BACK, STATE)
CUTS = {"any": SOURCES, "turning": (ACROSS, BACK), "above": (ABOVE,)}
GAP = "gap"
MARK = "mark"
SIGN = "sign"
WORD = "word"
WORD_START = "word, line on its first sign"
WORD_INSIDE = "word, line inside"
WORD_END = "word, line on its last sign"
ANYTHING = "anything"
CODES = ("prefix", "distinct")
GAPS = ("nothing", "nearest")
WEIGHT = 2 * SIGNS + 1
MESSAGES = 200
MESSAGE_STEPS = 30

Word = tuple[str, ...]
Action = tuple[str, int]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("survey",))
    parser.add_argument("--wheel", default="drawn", help="drawn, or matched.<seed> for the wheel with its items dealt")
    parser.add_argument("--code", default="prefix", choices=CODES, help="what the reader needs (module, Reader)")
    parser.add_argument("--rule", default="shared", choices=("shared", "each"), help="one rule, or one per disc")
    parser.add_argument("--cut", default="any", choices=tuple(CUTS), help="the views a piece may be copied from")
    parser.add_argument("--classes", default="coarse", choices=("coarse", "fine"), help="module, Rule")
    parser.add_argument("--look", help="only these looks, comma separated; also free, column, letter (module, Rule)")
    parser.add_argument("--quarters", help="only this pair of quarters, as 1,3")
    parser.add_argument("--bench", default="undone", choices=("undone", "kept"))
    parser.add_argument(
        "--gap", default="nothing", choices=GAPS, help="what a line between two items cuts (module, Gap)"
    )
    parser.add_argument("--unique", action="store_true", help="control: every item an inscription of its own")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--seconds", type=float, default=60.0)
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()

    dial_table().installed(args.wheel)
    show_survey(args)


def show_survey(args: argparse.Namespace) -> None:
    """Per look and pair of quarters: the rule and the letters a reader reads back, most letters on the poorer disc."""
    seen = Seen.looked(written_signs(args.bench), args.gap == "nearest", args.unique, args.classes == "fine")
    control = ", CONTROL: every item an inscription of its own" if args.unique else ""
    print(
        f"wheel {args.wheel}, reader {args.code}, rule {args.rule}, pieces copied from {args.cut}, classes"
        f" {args.classes}, a line in a gap cuts {args.gap}{control}: the most letters a rule read off the wheel carries"
    )
    looks = args.look.split(",") if args.look else LOOKS
    pairs = [(first, second) for first in range(QUARTERS) for second in range(QUARTERS)]
    if args.quarters:
        first, second = (int(quarter) - 1 for quarter in args.quarters.split(","))
        pairs = [(first, second)]

    for look in looks:
        found = []
        for first, second in pairs:
            places = {3: quarter_places(first), 4: quarter_places(second)}
            hand, bound, proved = most_letters(seen, look, places, args)
            check_hand(seen, hand, args.code)
            found.append((hand, bound, proved))
            print(
                f"  look {look:6} quarters {first + 1} and {second + 1}: disc 3 {hand.letters(3):2}, disc 4"
                f" {hand.letters(4):2}, changing {hand.changing(seen, 3):2} and {hand.changing(seen, 4):2}; bound on"
                f" the smaller disc {bound:.0f}, {'proved best' if proved else 'not proved'}",
                flush=True,
            )
        show_look(seen, look, found, args, random.Random(args.seed))


def show_look(seen: Seen, look: str, found: list, args: argparse.Namespace, rng: random.Random) -> None:
    least = [hand.least() for hand, _, _ in found]
    bounds = [bound for _, bound, _ in found]
    proved = sum(1 for _, _, done in found if done)
    best = max((hand for hand, _, _ in found), key=lambda hand: (hand.least(), hand.letters(3) + hand.letters(4)))
    print(
        f"look {look}: letters on the poorer disc {min(least)} to {max(least)} of {SIGNS}, bound {min(bounds):.0f} to"
        f" {max(bounds):.0f}, proved best in {proved} of {len(found)} pairs of quarters"
    )
    print(f"  the rule with most letters (quarters {best.quarter(3) + 1} and {best.quarter(4) + 1}):")
    for line in best.described(seen):
        print(f"    {line}")
    check_both_ways(seen, best, args.code, rng)


def most_letters(
    seen: Seen, look: str, places: dict[int, tuple[int, ...]], args: argparse.Namespace
) -> tuple[Hand, float, bool]:
    """The rule and the letters with most letters on the poorer disc, then most in all."""
    model, use, act = rule_model(seen, look, places, args.code, args.rule == "each", CUTS[args.cut])
    least = model.new_int_var(0, SIGNS, "least")
    for disc in DISCS:
        model.add(least <= sum(use[disc, place] for place in places[disc]))
    model.maximize(WEIGHT * least + sum(use.values()))
    solver, proved = solved(model, args)
    rule = {key: action for (key, action), chosen in act.items() if solver.value(chosen)}
    used = {disc: tuple(place for place in places[disc] if solver.value(use[disc, place])) for disc in DISCS}
    return Hand(look, rule, used, args.rule == "each"), solver.best_objective_bound // WEIGHT, proved


def rule_model(
    seen: Seen, look: str, places: dict[int, tuple[int, ...]], code: str, each: bool, sources: tuple[str, ...]
) -> tuple[cp_model.CpModel, dict, dict]:
    """
    use[disc, place]: the letter of the place is carried. act[key, action]: the rule copies `action` (a view and a
    piece) when the thing under the line of the look is of the class in `key` (with `each`, the class and the disc).
    In a used column every used place must cut a piece, and no two used places may cut pieces the reader confuses.
    """
    model = cp_model.CpModel()
    use = {(disc, place): model.new_bool_var(f"use_{disc}_{place}") for disc in DISCS for place in places[disc]}
    actions = [(view, kind) for view in sources for kind in range(len(seen.kinds))]
    act: dict[tuple, cp_model.IntVar] = {}
    for disc in DISCS:
        other = other_disc(disc)
        for column in places[other]:
            offered = []
            for place in places[disc]:
                key = rule_key(seen, look, disc, place, column, each)
                for action in actions:
                    if (key, action) not in act:
                        act[key, action] = model.new_bool_var(f"act_{key}_{action}")
                pieces = [seen.piece(disc, action, place, column) for action in actions]
                offered.append((place, key, pieces))
                for action, piece in zip(actions, pieces):
                    if piece is None:
                        model.add_bool_or(~use[disc, place], ~use[other, column], ~act[key, action])
            for at, (place, key, pieces) in enumerate(offered):
                for later, later_key, later_pieces in offered[at + 1 :]:
                    for action, piece in zip(actions, pieces):
                        for later_action, later_piece in zip(actions, later_pieces):
                            if key == later_key and action != later_action:
                                continue
                            if confused(piece, later_piece, code):
                                model.add_bool_or(
                                    ~use[disc, place],
                                    ~use[disc, later],
                                    ~use[other, column],
                                    ~act[key, action],
                                    ~act[later_key, later_action],
                                )
    for key in {key for key, _ in act}:
        model.add_exactly_one(act[key, action] for action in actions)
    return model, use, act


def confused(piece: Word | None, other: Word | None, code: str) -> bool:
    """Two pieces a reader cannot tell apart: the same, or with `prefix` one beginning the other."""
    if piece is None or other is None:
        return False
    if code == "distinct":
        return piece == other

    short, long = sorted((piece, other), key=len)
    return long[: len(short)] == short


def rule_key(seen: Seen, look: str, disc: int, place: int, column: int, each: bool) -> tuple:
    if look == FREE:
        return (f"{place}/{column}", disc)
    if look in (COLUMN, LETTER):
        sign = seen.row[(column if look == COLUMN else place) % SIGNS]
        return (f"{look} {sign}", disc) if each else (f"{look} {sign}",)

    found = ANYTHING if look == NONE else seen.classes[disc, look][place][column]
    return (found, disc) if each else (found,)


def solved(model: cp_model.CpModel, args: argparse.Namespace) -> tuple[cp_model.CpSolver, bool]:
    """
    Raises:
        ValueError: The solver ended without a rule.
    """
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_workers = args.workers
    solver.parameters.random_seed = args.seed
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        raise ValueError(f"the solver found no rule: {solver.status_name(status)}")
    return solver, status == cp_model.OPTIMAL


def check_hand(seen: Seen, hand: Hand, code: str) -> None:
    """The reader's condition again, without the solver: every used column of every disc."""
    for disc in DISCS:
        for column in hand.places[other_disc(disc)]:
            pieces = [hand.piece(seen, disc, place, column) for place in hand.places[disc]]
            assert None not in pieces, (disc, column)
            assert not any(
                confused(piece, later, code) for at, piece in enumerate(pieces) for later in pieces[at + 1 :]
            ), (disc, column)


def check_both_ways(seen: Seen, hand: Hand, code: str, rng: random.Random) -> None:
    """A writer writes random messages from a random standing; the reader gets the signs and the standing only."""
    if not hand.least():
        print("    both ways: a disc carries no letter, nothing to write")
        return

    back = 0
    for _ in range(MESSAGES):
        first = rng.choice(DISCS)
        standing = {disc: rng.choice(hand.places[disc]) for disc in DISCS}
        message = [rng.choice(hand.places[turn_of(first, step)]) for step in range(MESSAGE_STEPS)]
        pieces = written(seen, hand, message, first, dict(standing))
        assert read_by_pieces(seen, hand, pieces, first, dict(standing)) == message, (message, pieces)
        signs = tuple(sign for piece in pieces for sign in piece)
        found = readings(seen, hand, signs, first, dict(standing), most=2)
        assert code != "prefix" or found == [tuple(message)], (message, signs)
        back += found == [tuple(message)]
    print(
        f"    both ways: {MESSAGES} random messages of {MESSAGE_STEPS} letters written; read back piece by piece from"
        f" the first standing alone {MESSAGES}; from the signs with no piece marked, in one way {back}"
    )


def written(seen: Seen, hand: Hand, message: list[int], first: int, standing: dict[int, int]) -> list[Word]:
    """The writer: for every letter the disc in turn is set on its place and the rule's piece copied."""
    pieces: list[Word] = []
    for step, place in enumerate(message):
        disc = turn_of(first, step)
        pieces.append(hand.piece(seen, disc, place, standing[other_disc(disc)]))
        standing[disc] = place
    return pieces


def read_by_pieces(seen: Seen, hand: Hand, pieces: list[Word], first: int, standing: dict[int, int]) -> list[int]:
    """The reader who is given the pieces one by one: the one used place of the disc in turn that cuts each."""
    message: list[int] = []
    for step, piece in enumerate(pieces):
        disc = turn_of(first, step)
        column = standing[other_disc(disc)]
        (place,) = [place for place in hand.places[disc] if hand.piece(seen, disc, place, column) == piece]
        standing[disc] = place
        message.append(place)
    return message


def readings(
    seen: Seen, hand: Hand, signs: Word, first: int, standing: dict[int, int], most: int
) -> list[tuple[int, ...]]:
    """The reader: every run of places whose pieces are the signs, at most `most` of them."""
    found: list[tuple[int, ...]] = []
    walk = [(0, 0, standing[3], standing[4], ())]
    while walk and len(found) < most:
        at, step, place_3, place_4, message = walk.pop()
        if at == len(signs):
            found.append(message)
            continue
        disc = turn_of(first, step)
        column = place_4 if disc == 3 else place_3
        for place in hand.places[disc]:
            piece = hand.piece(seen, disc, place, column)
            if signs[at : at + len(piece)] == piece:
                here = (place, place_4) if disc == 3 else (place_3, place)
                walk.append((at + len(piece), step + 1, *here, (*message, place)))
    return found


def turn_of(first: int, step: int) -> int:
    return DISCS[(DISCS.index(first) + step) % 2]


def other_disc(disc: int) -> int:
    return DISCS[1 - DISCS.index(disc)]


def quarter_places(quarter: int) -> tuple[int, ...]:
    return tuple(range(quarter * SIGNS, (quarter + 1) * SIGNS))


def written_signs(bench: str) -> frozenset[str]:
    """The signs the clean prose writes: a piece with any other sign is not a piece of the text."""
    dial = dial_table()
    return frozenset(
        sign for row in dial.residue().clean_rows() for word in row.raw for sign in dial.signs_of(word, bench)
    )


def dial_table():
    if "dial_table" not in sys.modules:
        spec = importlib.util.spec_from_file_location("dial_table", DIAL_TABLE)
        module = importlib.util.module_from_spec(spec)
        sys.modules["dial_table"] = module
        spec.loader.exec_module(module)
    return sys.modules["dial_table"]


@dataclass
class Hand:
    """The hand's program: the view looked at, per class under its line the view and piece copied, and the places used."""

    look: str
    rule: dict[tuple, Action]
    places: dict[int, tuple[int, ...]]
    each: bool

    def letters(self, disc: int) -> int:
        return len(self.places[disc])

    def least(self) -> int:
        return min(self.letters(disc) for disc in DISCS)

    def quarter(self, disc: int) -> int:
        return self.places[disc][0] // SIGNS if self.places[disc] else 0

    def piece(self, seen: Seen, disc: int, place: int, column: int) -> Word | None:
        return seen.piece(disc, self.rule[rule_key(seen, self.look, disc, place, column, self.each)], place, column)

    def changing(self, seen: Seen, disc: int) -> int:
        """Carried letters of the disc whose piece is not the same in every used column."""
        columns = self.places[other_disc(disc)]
        return sum(
            1 for place in self.places[disc] if len({self.piece(seen, disc, place, column) for column in columns}) > 1
        )

    def described(self, seen: Seen) -> list[str]:
        lines = []
        for key, (view, kind) in sorted(self.rule.items()) if self.look != FREE else ():
            whose = f" (disc {key[1]})" if self.each else ""
            piece, under = seen.kinds[kind]
            lines.append(f"{key[0]}{whose}: copy from {view}, {piece}/{under}")
        for disc in DISCS:
            column = self.places[other_disc(disc)][0] if self.places[other_disc(disc)] else 0
            shown = " ".join(
                f"{seen.row[place % SIGNS]}={'.'.join(self.piece(seen, disc, place, column))}"
                for place in self.places[disc]
            )
            lines.append(f"disc {disc}, other disc on {seen.row[column % SIGNS]} (place {column}): {shown}")
        return lines


@dataclass
class Seen:
    """
    The wheel as the hand sees it at a step, cut by box.wheel: per disc and view the class of the thing under the
    line (`classes`) and per piece kind what is copied (`pieces`), both at [place of the disc set][place of the
    other disc]. None where the line cuts no such piece or a piece with a sign the text does not write.
    """

    classes: dict[tuple[int, str], list[list[str]]]
    pieces: dict[tuple[int, str, int], list[list[Word | None]]]
    kinds: tuple[tuple[str, str], ...]
    row: tuple[str, ...]

    @classmethod
    def looked(cls, writable: frozenset[str], nearest: bool, unique: bool, fine: bool) -> Seen:
        kinds = dial_table().PIECES
        dials = {disc: next(mark for mark in knife.markers(rings=(disc,)) if mark.item == "v") for disc in DISCS}
        classes = {}
        pieces = {}
        for disc in DISCS:
            for view in (*SOURCES, STATE):
                blade, marker_dial, ring_dial, shape = line_of(view, disc, dials)
                crossed = spread(dialing.crossed(blade, marker_dial, ring_dial, cut.SIGN, nearest), shape)
                classes[disc, view] = [[classed(crossing, writable, fine) for crossing in row] for row in crossed]
                if view == STATE:
                    continue
                for kind, (piece, under) in enumerate(kinds):
                    rule = cut.Rule(cut.SIGN, under)
                    found = spread(dialing.table(blade, piece, rule, marker_dial, ring_dial, nearest), shape)
                    pieces[disc, view, kind] = [
                        [kept(letters, crossing, writable, unique) for letters, crossing in zip(row, across)]
                        for row, across in zip(found, crossed)
                    ]
        row = tuple(atom.text for atoms in cut.ring_atoms(dialing.ROW, cut.SIGN) for atom in atoms)[:SIGNS]
        return cls(classes, pieces, kinds, row)

    def piece(self, disc: int, action: Action, place: int, column: int) -> Word | None:
        view, kind = action
        return self.pieces[disc, view, kind][place][column]


def line_of(view: str, disc: int, dials: dict[int, knife.Marker]) -> tuple[knife.Knife, knife.Marker, object, str]:
    """The knife of a view with the dials of its marker's disc and of its ring's disc, and how its table lies."""
    other = other_disc(disc)
    if view == ABOVE:
        return knife.Knife(dials[disc], STANDING_RING), dials[disc], None, "own"
    if view == ACROSS:
        return knife.Knife(dials[disc], other), dials[disc], dials[other], "both"
    if view == BACK:
        return knife.Knife(dials[other], disc), dials[other], dials[disc], "turned"
    return knife.Knife(dials[other], STANDING_RING), dials[other], None, "other"


def spread(found, shape: str) -> list[list]:
    """A table of box.wheel.dialing as [place of the disc set][place of the other disc]."""
    if shape == "both":
        return [list(row) for row in found]
    if shape == "own":
        return [[row[0]] * PLACES for row in found]
    if shape == "turned":
        return [[found[column][place] for column in range(PLACES)] for place in range(PLACES)]
    return [[found[column][0] for column in range(PLACES)] for _ in range(PLACES)]


def classed(crossing: cut.Crossing, writable: frozenset[str], fine: bool) -> str:
    """What kind of thing lies under a line: a gap, an item with an unwritten sign, a single sign, a word."""
    if crossing.item is None:
        return GAP

    signs = [atom.text for atom in crossing.atoms]
    if not set(signs) <= writable:
        return MARK
    if len(signs) == 1:
        return SIGN
    if not fine:
        return WORD

    first = crossing.on[0]
    if first <= 0:
        return WORD_START
    if first >= len(signs) - 1:
        return WORD_END
    return WORD_INSIDE


def kept(letters: Word | None, crossing: cut.Crossing, writable: frozenset[str], unique: bool) -> Word | None:
    """
    A piece the text can write, else None. `unique` (a control, not the wheel): the piece begins with the name of
    the item it is cut from, so no two items give the same piece and none begins another.
    """
    if not letters or not set(letters) <= writable:
        return None
    return (f"#{crossing.ring}:{crossing.place}", *letters) if unique else tuple(letters)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
