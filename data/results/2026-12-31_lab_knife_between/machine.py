"""
The drawn wheel f57v with a knife between its two turning discs: is there an alphabet a reader can read?

Question: on the wheel as it is drawn (layout 12|3|4: rings 1 and 2 stand, ring 3 and ring 4 turn each by itself) a
disc is turned until its dial lies on a sign of the row and one piece is copied. When the knife is a mark of one
turning disc over the ring of the other, the piece depends on where both discs stand: the cipher has a state, the
only shape of this family that is not a fixed table letter -> piece (main repo I299). With one knife per disc, or
one knife and a fallback, no such alphabet gives every letter its own piece (main repo I325, I326); both name the
hole left: a free choice among parts. Here every letter has its own knife and its own kind of piece, a table of
2 x 17 cells, and CP-SAT says how many letters a table a reader can read carries.

Machine: inscriptions, angles and marks are constants read from box.wheel (the drawn f57v); nothing on the rings is
chosen by the solver. A step: disc 3 or disc 4 is set with its dial (the bare `v` of its ring) on one of the 68
signs of the row; the letter is the sign (place % 17). The cell (disc, letter) names a knife (a mark of ring 3 over
ring 4, or a mark of ring 4 over ring 3) and the piece taken (whole, the sign on the line, before or after the line
with the sign under the line before, after, nearer or skipped). The discs take turns all along a line, so the piece
of a step is given by the place just set and the place the other disc was left at.
Reader: knows where both discs stand before a step. `distinct`: in every column (place of the other disc) no two
places of the disc give the same piece, a condition any reader needs. `prefix`: no piece begins another either, so
the reader reads a line sign by sign with no spaces given and never chooses.
Parts: `between`: every cell takes a knife between the turning discs. `mixed`: a cell may also take a knife
against the standing rings as in dial_table (a mark of the disc over ring 1, a mark of rings 1 and 2 over the ring
of the disc); its piece then depends on its own disc alone. `q` stands on the wheel only in `qokar` of the standing
ring 1, so no word in `qo` is written without such a cell (main repo I316). The solver then looks, among tables
that carry most letters, for the one with most cells between the turning discs.
Survey: the most letters (signs of the row, 17 per disc) a readable table carries on its poorer disc; a letter is
carried when in every used column some used copy of it cuts a piece of written signs. Rows: `quarters a and b`:
each disc is held in one quarter of the row (the state of I325), all 16 pairs; `own copy a letter`: every letter is
set on one copy of its sign and the solver picks which; `all four copies`: the hand may use any copy and the reader
must tell which.
Fit: the readable table (discs held in given quarters) that writes most words of the given lines of the clean
prose and, among those, most steps by cells that cut between the turning discs (marked `*`): the share of the text
that can depend on the state. A line is a walk for the solver: at every sign the disc in turn is set on a letter and its piece must be the
signs that follow, inside one word; a word no letter writes is skipped and the walk goes on from any standing.
Null: the same solver on the wheel with the items of rings 1, 3 and 4 dealt among places of items of the same
length (box.wheel.dealt_items, matched; the marks stay).
Check: every table is verified outside the solver; a writer writes random messages (survey) or the runs of words
the solver walked (fit) and the reader reads them back from the signs and the first standing alone. `plant` writes
lines by a hidden readable table; the fit must write them whole on the drawn wheel and fall on a dealt one.
Gap: a line that falls between two items cuts `nothing`, or the `nearest` item as if it lay on its edge sign
(box.wheel.dialing, Nearest).
Control: `--unique` takes every item of rings 3 and 4 as an inscription of its own (a piece carries the name of its
item); the same solver must then carry more letters, or the count says nothing about the inscriptions.
Expected before the run (written 31 Dec 2026 before the first solve): with `prefix` and the discs held in quarters
no table carries all 17 letters of both discs on the drawn wheel (one knife gave 12 of 17, I325); a knife per
letter adds a few, to 14 to 16; and the dealt wheels give the same within a letter or two.
Merged: a gallows inside a bench is read as the gallows and the bench (`--bench undone`, the forced cell
gallows-into-bench-after-bench).

Run from the repository root: python3 -B
data/results/2026-12-31_lab_knife_between/machine.py survey --wheel drawn
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from dataclasses import dataclass
from collections import defaultdict

from ortools.sat.python import cp_model

from box.wheel import cut
from box.wheel import knife
from box.wheel import dialing

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
HERE = Path(__file__).resolve().parent
DIAL_TABLE = LAB.parent / "2026-12-31_lab_dial_table/machine.py"
DISCS = (3, 4)
PLACES = dialing.PLACES
SIGNS = dialing.QUARTER
QUARTERS = PLACES // SIGNS
CODES = ("prefix", "distinct")
PARTS = ("between", "mixed")
GAPS = ("nothing", "nearest")
WEIGHT = 2 * SIGNS + 1
MESSAGES = 200
MESSAGE_STEPS = 30
ANCHOR = "f66r.53,f66r.54,f66r.55"

Word = tuple[str, ...]
Cell = tuple[int, int]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("survey", "fit", "plant"))
    parser.add_argument("--wheel", default="drawn", help="drawn, or matched.<seed> for the wheel with its items dealt")
    parser.add_argument("--code", default="prefix", choices=CODES, help="what the reader needs (module, Reader)")
    parser.add_argument("--parts", default="between", choices=PARTS, help="what a cell may take (module, Parts)")
    parser.add_argument("--bench", default="undone", choices=("undone", "kept"))
    parser.add_argument("--only", help="survey: only the rows whose name begins so")
    parser.add_argument(
        "--gap", default="nothing", choices=GAPS, help="what a line between two items cuts (module, Gap)"
    )
    parser.add_argument(
        "--unique", action="store_true", help="control: every item of rings 3 and 4 an inscription of its own"
    )
    parser.add_argument("--quarters", default="1,1", help="fit, plant: the quarter of the row each disc is held in")
    parser.add_argument("--letters", type=int, default=SIGNS, help="fit, plant: letters every disc must carry")
    parser.add_argument("--stateful", type=int, default=0, help="fit, plant: cells that must cut between the discs")
    parser.add_argument("--state-steps", type=int, default=0, help="fit: steps of the text such cells must write")
    parser.add_argument("--whole", action="store_true", help="fit: no word may be skipped")
    parser.add_argument("--lines", default=ANCHOR, help="fit: lines to write, by name or page, comma separated, or all")
    parser.add_argument("--text", help="fit: a file of words instead of the clean prose (one line of the text a row)")
    parser.add_argument("--shown", type=int, default=3, help="fit: lines printed step by step")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--seconds", type=float, default=120.0)
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()

    dial_table().installed(args.wheel)
    {"survey": show_survey, "fit": show_fit, "plant": show_plant}[args.command](args)


def show_fit(args: argparse.Namespace) -> None:
    wheel = Wheel.cut_out(written_signs(args.bench), args.parts, args.unique, args.gap == "nearest")
    rows = chosen_rows(args)
    quarters = quarters_of(args)
    table, chains, bound, proved = fitted_text(wheel, rows, quarters, args)

    words = sum(len(row_words) for _, row_words in rows)
    done = sum(len(chain.words) for found in chains.values() for chain in found)
    whole = sum(1 for place, row_words in rows if sum(len(chain.words) for chain in chains[place]) == len(row_words))
    print(
        f"wheel {args.wheel}, reader {args.code}, parts {args.parts}, discs held in quarters {quarters[3] + 1} and"
        f" {quarters[4] + 1}, a line in a gap cuts {args.gap}; asked: at least {args.letters} letters a disc,"
        f" {args.stateful} cells between the discs, {args.state_steps} steps by them"
        f"{', no word skipped' if args.whole else ''}"
    )
    print(f"  text {args.text or 'clean prose'}, lines {args.lines}: {len(rows)} lines, {words} words")
    print(
        f"  words written: {done} of {words} (the solver's bound {bound:.0f}, {'proved best' if proved else 'not proved'});"
        f" lines written whole: {whole} of {len(rows)}; runs of words: {sum(len(found) for found in chains.values())}"
    )
    steps = [step for found in chains.values() for chain in found for step in chain.steps]
    with_state = sum(1 for disc, letter, _ in steps if table.cells[disc, letter] in wheel.between)
    print(f"  steps written by cells that cut between the turning discs: {with_state} of {len(steps)}")
    print(
        f"  letters carried: disc 3 {table.letters(3)}, disc 4 {table.letters(4)};"
        f" cells whose knife lies between the turning discs: {table.stateful(wheel)} of {len(table.cells)}"
    )
    show_table(wheel, table)
    check_table(wheel, table, args.code)
    check_chains(wheel, table, rows, chains, args.code)
    for place, row_words in rows[: args.shown]:
        show_row(wheel, table, place, row_words, chains[place])


def show_plant(args: argparse.Namespace) -> None:
    wheel = Wheel.cut_out(written_signs(args.bench), args.parts, args.unique, args.gap == "nearest")
    rng = random.Random(args.seed)
    quarters = quarters_of(args)
    hidden = hidden_table(wheel, quarters, args, rng)
    rows = planted_rows(wheel, hidden, chosen_rows(args), rng)
    path = HERE / "plants" / f"plant_{args.parts}_{args.gap}_{args.stateful}_{args.seed}.txt"
    path.parent.mkdir(exist_ok=True)
    lines = (f"{place}\t{' '.join('.'.join(word) for word in row_words)}\n" for place, row_words in rows)
    path.write_text("".join(lines), encoding="utf-8")
    print(
        f"plant {args.seed}: a hidden table on the {args.wheel} wheel (quarters {quarters[3] + 1} and {quarters[4] + 1},"
        f" {hidden.stateful(wheel)} of {len(hidden.cells)} cells between the discs) wrote {len(rows)} lines,"
        f" {sum(len(row_words) for _, row_words in rows)} words -> {path.name}"
    )
    show_table(wheel, hidden)
    check_table(wheel, hidden, args.code)


def quarters_of(args: argparse.Namespace) -> dict[int, int]:
    """
    Raises:
        ValueError: Not two quarters 1 to 4.
    """
    found = [int(one) - 1 for one in args.quarters.split(",")]
    if len(found) != len(DISCS) or not all(0 <= one < QUARTERS for one in found):
        raise ValueError(f"--quarters takes a quarter 1 to {QUARTERS} for disc 3 and for disc 4, not {args.quarters!r}")
    return dict(zip(DISCS, found))


def chosen_rows(args: argparse.Namespace) -> list[tuple[str, list[Word]]]:
    """
    Raises:
        ValueError: No line of the text has one of the names.
    """
    rows = dial_table().text_rows(args)
    if args.lines == "all" or args.text:
        return rows

    names = args.lines.split(",")
    kept = [row for row in rows if row[0] in names or row[0].split(".")[0] in names]
    if not kept:
        raise ValueError(f"no line of the clean prose is named {args.lines!r}")
    return kept


def held_places(quarters: dict[int, int]) -> dict[int, tuple[int, ...]]:
    """The places of the row each disc may be set on when it is held in one quarter."""
    return {disc: tuple(range(quarters[disc] * SIGNS, (quarters[disc] + 1) * SIGNS)) for disc in DISCS}


def emitted(
    wheel: Wheel, places: dict[int, tuple[int, ...]], own_copy: bool = False
) -> dict[int, list[dict[Word, dict[int, list[int]]]]]:
    """
    [disc][place the other disc stands on, as its index in `places`][piece][cell] the parts of the cell that cut
    the piece. A cell is the sign the disc is set on (its parts then listed once for every copy of the sign that
    cuts the piece), or with own_copy the place itself.
    """
    found: dict[int, list[dict[Word, dict[int, list[int]]]]] = {}
    for disc in DISCS:
        other = DISCS[1 - DISCS.index(disc)]
        found[disc] = [{} for _ in places[other]]
        for index, part in enumerate(wheel.parts[disc]):
            for place in places[disc]:
                cell = place if own_copy else place % SIGNS
                for column, standing in enumerate(places[other]):
                    piece = wheel.seen(part, disc, place, standing)
                    if piece is not None:
                        found[disc][column].setdefault(piece, {}).setdefault(cell, []).append(index)
    return found


def table_model(
    wheel: Wheel,
    emit: dict,
    places: dict[int, tuple[int, ...]],
    code: str,
    letters: int,
    stateful: int,
    own_copy: bool = False,
) -> tuple[cp_model.CpModel, dict, dict]:
    """
    The hand's table as a model: one part per carried cell, readable in every column (module, Reader), with at
    least `letters` letters a disc and `stateful` cells between the turning discs. A cell is a sign of the row, set
    on any of its copies in `places`; with own_copy a cell is a place and a letter has at most one.
    """
    model = cp_model.CpModel()
    cells = {disc: places[disc] if own_copy else tuple(range(SIGNS)) for disc in DISCS}
    chosen = {
        (disc, cell, index): model.new_bool_var(f"cell_{disc}_{cell}_{index}")
        for disc in DISCS
        for cell in cells[disc]
        for index in range(len(wheel.parts[disc]))
    }
    active = {(disc, cell): model.new_bool_var(f"letter_{disc}_{cell}") for disc in DISCS for cell in cells[disc]}
    for (disc, cell), variable in active.items():
        model.add(sum(chosen[disc, cell, index] for index in range(len(wheel.parts[disc]))) == variable)

    for disc in DISCS:
        other = DISCS[1 - DISCS.index(disc)]
        model.add(sum(active[disc, cell] for cell in cells[disc]) >= letters)
        if own_copy:
            for letter in range(SIGNS):
                model.add_at_most_one(active[disc, cell] for cell in cells[disc] if cell % SIGNS == letter)
        for column, standing in enumerate(places[other]):
            stands = active[other, standing if own_copy else standing % SIGNS]
            pieces = emit[disc][column]
            same_piece = {
                piece: [chosen[disc, cell, index] for cell, indices in by_cell.items() for index in indices]
                for piece, by_cell in pieces.items()
            }
            for cell in cells[disc]:
                cuts = {index for by_cell in pieces.values() for index in by_cell.get(cell, ())}
                model.add_bool_or([*(chosen[disc, cell, index] for index in cuts), ~active[disc, cell], ~stands])
            for piece, same in same_piece.items():
                clash = list(same)
                if code == "prefix":
                    clash += [one for stop in range(1, len(piece)) for one in same_piece.get(piece[:stop], ())]
                if len(clash) > 1:
                    model.add(sum(clash) <= 1).only_enforce_if(stands)

    model.add(sum(between_cells(wheel, chosen)) >= stateful)
    return model, chosen, active


def between_cells(wheel: Wheel, chosen: dict) -> list:
    return [variable for (disc, _, index), variable in chosen.items() if wheel.parts[disc][index] in wheel.between]


def solved(model: cp_model.CpModel, args: argparse.Namespace) -> tuple[cp_model.CpSolver, bool]:
    """
    Raises:
        ValueError: The solver ended without a table.
    """
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_workers = args.workers
    solver.parameters.random_seed = args.seed
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        raise ValueError(f"the solver found no table: {solver.status_name(status)}")
    return solver, status == cp_model.OPTIMAL


def show_survey(args: argparse.Namespace) -> None:
    """
    The most letters a readable table carries: per pair of quarters the discs are held in, with a copy of its own
    for every letter, and with all four copies free.
    """
    wheel = Wheel.cut_out(written_signs(args.bench), args.parts, args.unique, args.gap == "nearest")
    control = ", CONTROL: every item of rings 3 and 4 an inscription of its own" if args.unique else ""
    print(
        f"wheel {args.wheel}, reader {args.code}, parts {args.parts}, a line in a gap cuts {args.gap}{control}:"
        " the most letters a readable table carries"
    )
    print(
        f"parts a cell may take: disc 3 {len(wheel.parts[3])}, disc 4 {len(wheel.parts[4])}, of them with a knife"
        f" between the turning discs {len(wheel.between)}"
    )
    everywhere = {disc: tuple(range(PLACES)) for disc in DISCS}
    held = [
        (f"quarters {first + 1} and {second + 1}", held_places({3: first, 4: second}), False)
        for first in range(QUARTERS)
        for second in range(QUARTERS)
    ]
    kept = None
    for name, places, own_copy in [
        *held,
        ("own copy a letter", everywhere, True),
        ("all four copies", everywhere, False),
    ]:
        if args.only and not name.startswith(args.only):
            continue
        table, bound, proved = most_letters(wheel, places, own_copy, args)
        check_table(wheel, table, args.code, quiet=True)
        print(
            f"  {name:17} disc 3 {table.letters(3):2}, disc 4 {table.letters(4):2}, cells between the discs"
            f" {table.stateful(wheel):2} of {len(table.cells):2}; bound on the smaller disc {bound:.0f},"
            f" {'proved best' if proved else 'not proved'}",
            flush=True,
        )
        if kept is None or min(table.letters(3), table.letters(4)) > min(kept.letters(3), kept.letters(4)):
            kept = table
    if kept is not None:
        print("the table with most letters on its poorer disc:")
        show_table(wheel, kept)
        check_table(wheel, kept, args.code)
        check_both_ways(wheel, kept, args.code, random.Random(args.seed))


def most_letters(
    wheel: Wheel, places: dict[int, tuple[int, ...]], own_copy: bool, args: argparse.Namespace
) -> tuple[Table, float, bool]:
    """The readable table that carries most letters on its poorer disc, then most in all, then most cells between the discs."""
    emit = emitted(wheel, places, own_copy)
    model, chosen, active = table_model(wheel, emit, places, args.code, 0, 0, own_copy)
    least = model.new_int_var(0, SIGNS, "least")
    for disc in DISCS:
        model.add(least <= sum(variable for (cell_disc, _), variable in active.items() if cell_disc == disc))
    model.maximize(WEIGHT * WEIGHT * least + WEIGHT * sum(active.values()) + sum(between_cells(wheel, chosen)))
    solver, proved = solved(model, args)
    table = table_of(wheel, chosen, places, solver, own_copy)
    return table, solver.best_objective_bound // (WEIGHT * WEIGHT), proved


def fitted_text(
    wheel: Wheel, rows: list[tuple[str, list[Word]]], quarters: dict[int, int], args: argparse.Namespace
) -> tuple[Table, dict[str, list[Chain]], float, bool]:
    """
    The readable table that writes most words of the lines and, among those, most steps by cells that cut between
    the turning discs; the runs of words it writes, the solver's bound on the
    number of words and whether the fit is proved best. A line is a walk: at every sign the disc in turn is set on a
    letter and its piece must be the signs that follow, inside one word; a word no letter writes is skipped and the
    walk goes on from any standing.

    Raises:
        ValueError: The solver ended without a table.
    """
    places = held_places(quarters)
    emit = emitted(wheel, places)
    model, chosen, active = table_model(wheel, emit, places, args.code, args.letters, args.stateful)
    between = {
        disc: frozenset(index for index, part in enumerate(wheel.parts[disc]) if part in wheel.between)
        for disc in DISCS
    }
    flows = [Flow.laid(model, chosen, active, emit, between, place, words) for place, words in rows]
    skipped = [variable for flow in flows for variable in flow.skipped]
    most = sum(len(flow.signs) for flow in flows) + 1
    model.add(sum(variable for flow in flows for variable in flow.stateful) >= args.state_steps)
    if args.whole:
        model.add(sum(skipped) == 0)
    model.maximize(most * (len(skipped) - sum(skipped)) + sum(variable for flow in flows for variable in flow.stateful))

    solver, proved = solved(model, args)
    table = table_of(wheel, chosen, places, solver)
    chains = {flow.place: flow.walked(solver) for flow in flows}
    return table, chains, solver.best_objective_bound // most, proved


def table_of(
    wheel: Wheel, chosen: dict, places: dict[int, tuple[int, ...]], solver: cp_model.CpSolver, own_copy: bool = False
) -> Table:
    taken = [(disc, cell, index) for (disc, cell, index), variable in chosen.items() if solver.value(variable)]
    cells = {(disc, cell % SIGNS): wheel.parts[disc][index] for disc, cell, index in taken}
    if own_copy:
        return Table(cells, {disc: tuple(cell for cell_disc, cell, _ in taken if cell_disc == disc) for disc in DISCS})

    return Table(
        cells, {disc: tuple(place for place in places[disc] if (disc, place % SIGNS) in cells) for disc in DISCS}
    )


def check_chains(
    wheel: Wheel, table: Table, rows: list[tuple[str, list[Word]]], chains: dict[str, list[Chain]], code: str
) -> None:
    """Every run of words the solver walked: the writer writes it from its letters, the reader reads the letters back."""
    runs = one = 0
    for place, words in rows:
        for chain in chains[place]:
            signs = tuple(sign for index in chain.words for sign in words[index])
            message = [letter for _, letter, _ in chain.steps]
            first = chain.steps[0][0]
            assert written(wheel, table, message, first, chain.standing(table)) == signs, (place, chain)
            found = readings(wheel, table, signs, first, chain.standing(table), most=2 if code == "distinct" else 1)
            assert tuple(message) in found, (place, chain)
            runs += 1
            one += len(found) == 1
    print(
        f"  both ways: {runs} runs of words written from their letters and read back from the signs; in one way {one}"
    )


def show_row(wheel: Wheel, table: Table, place: str, words: list[Word], chains: list[Chain]) -> None:
    print(f"  {place}:")
    by_word: dict[int, list[str]] = defaultdict(list)
    begins = {}
    for chain in chains:
        begins[chain.words[0]] = chain
        at = 0
        index = chain.words[0]
        for disc, letter, piece in chain.steps:
            while at == len(words[index]):
                at = 0
                index += 1
            state = "*" if table.cells[disc, letter] in wheel.between else ""
            by_word[index].append(f"disc {disc} on {wheel.row[letter]} = {''.join(piece)}{state}")
            at += len(piece)
    for index, word in enumerate(words):
        if index in begins:
            chain = begins[index]
            other = DISCS[1 - DISCS.index(chain.steps[0][0])]
            print(f"    -- from disc {other} standing on {wheel.row[chain.column]}")
        print(f"    {''.join(word):12} {'  '.join(by_word[index]) if index in by_word else 'not written'}")


def hidden_table(wheel: Wheel, quarters: dict[int, int], args: argparse.Namespace, rng: random.Random) -> Table:
    """
    A readable table drawn by the solver under random weights of the parts, with the letters and the cells between
    the discs asked for.

    Raises:
        ValueError: No readable table meets what is asked.
    """
    places = held_places(quarters)
    model, chosen, _ = table_model(wheel, emitted(wheel, places), places, args.code, args.letters, args.stateful)
    model.maximize(sum(rng.randrange(1000) * variable for variable in chosen.values()))
    solver, _ = solved(model, args)
    return table_of(wheel, chosen, places, solver)


def planted_rows(
    wheel: Wheel, hidden: Table, shape: list[tuple[str, list[Word]]], rng: random.Random
) -> list[tuple[str, list[Word]]]:
    """A text in the shape of the given lines: random letters, the discs in turn all along a line, one to four letters a word."""
    dial = dial_table()
    letters = {disc: [letter for cell_disc, letter in hidden.cells if cell_disc == disc] for disc in DISCS}
    rows = []
    for place, shape_words in shape:
        disc = rng.choice(DISCS)
        standing = {one: rng.choice(hidden.places[one]) for one in DISCS}
        words = []
        for _ in shape_words:
            steps = rng.choices([count for count, _ in dial.STEP_SHARES], [share for _, share in dial.STEP_SHARES])[0]
            message = [rng.choice(letters[DISCS[(DISCS.index(disc) + step) % 2]]) for step in range(steps)]
            words.append(written(wheel, hidden, message, disc, standing))
            disc = DISCS[(DISCS.index(disc) + steps) % 2]
        rows.append((place, words))
    return rows


def show_table(wheel: Wheel, table: Table) -> None:
    for disc in DISCS:
        other = DISCS[1 - DISCS.index(disc)]
        quarters = sorted({place // SIGNS + 1 for place in table.places[disc]})
        print(f"  disc {disc} (dial {wheel.dials[disc].describe()}), copies used in quarter {quarters}:")
        for letter in range(SIGNS):
            part = table.cells.get((disc, letter))
            if part is None:
                print(f"    {wheel.row[letter]:7} -")
                continue
            pieces = [
                wheel.seen(part, disc, place, column)
                for place in table.places[disc]
                if place % SIGNS == letter
                for column in table.places[other]
            ]
            shown = " ".join("".join(piece) if piece else "-" for piece in pieces)
            print(f"    {wheel.row[letter]:7} {part.name:40} {shown}")


def check_table(wheel: Wheel, table: Table, code: str, quiet: bool = False) -> None:
    """The reader's condition again, without the solver: every used column of every disc."""
    for disc in DISCS:
        other = DISCS[1 - DISCS.index(disc)]
        for column in table.places[other]:
            cut_here = table.cut_in(wheel, disc, column)
            pieces = [piece for _, piece in cut_here]
            assert len({place % SIGNS for place, _ in cut_here}) == table.letters(disc), (disc, column)
            assert len(pieces) == len(set(pieces)), (disc, column)
            if code == "prefix":
                assert not any(a != b and b[: len(a)] == a for a in pieces for b in pieces), (disc, column)
    if not quiet:
        print(
            "  checked outside the solver: every carried letter has a piece in every used column, no two places share one"
        )


def check_both_ways(wheel: Wheel, table: Table, code: str, rng: random.Random) -> None:
    """A writer writes random messages from a random standing; the reader gets the signs and the standing only."""
    if not all(table.letters(disc) for disc in DISCS):
        print("  both ways: a disc carries no letter, nothing to write")
        return

    back = 0
    for _ in range(MESSAGES):
        first = rng.choice(DISCS)
        standing = {disc: rng.choice(table.places[disc]) for disc in DISCS}
        message = []
        for step in range(MESSAGE_STEPS):
            disc = DISCS[(DISCS.index(first) + step) % 2]
            message.append(rng.choice([letter for cell_disc, letter in table.cells if cell_disc == disc]))
        signs = written(wheel, table, message, first, dict(standing))
        found = readings(wheel, table, signs, first, dict(standing), most=2 if code == "distinct" else 1)
        assert tuple(message) in found, (message, signs)
        back += len(found) == 1
    print(
        f"  both ways: {MESSAGES} random messages of {MESSAGE_STEPS} letters written and read from the signs and the"
        f" first standing alone; read back in one way {back}"
    )


def written(wheel: Wheel, table: Table, message: list[int], first: int, standing: dict[int, int]) -> Word:
    """The writer: for every letter the disc in turn is set on a used copy that cuts a piece; the pieces in a row."""
    signs: list[str] = []
    for step, letter in enumerate(message):
        disc = DISCS[(DISCS.index(first) + step) % 2]
        other = DISCS[1 - DISCS.index(disc)]
        place, piece = next(
            (place, piece)
            for piece, place in table.offered(wheel, disc, standing[other]).items()
            if place % SIGNS == letter
        )
        standing[disc] = place
        signs.extend(piece)
    return tuple(signs)


def readings(
    wheel: Wheel, table: Table, signs: Word, first: int, standing: dict[int, int], most: int
) -> list[tuple[int, ...]]:
    """The reader: every run of letters whose pieces are the signs, at most `most` of them."""
    found: list[tuple[int, ...]] = []
    walk = [(0, 0, standing[3], standing[4], ())]
    while walk and len(found) < most:
        at, step, place_3, place_4, letters = walk.pop()
        if at == len(signs):
            found.append(letters)
            continue
        disc = DISCS[(DISCS.index(first) + step) % 2]
        column = place_4 if disc == 3 else place_3
        for piece, place in table.offered(wheel, disc, column).items():
            if signs[at : at + len(piece)] == piece:
                here = (place, place_4) if disc == 3 else (place_3, place)
                walk.append((at + len(piece), step + 1, *here, (*letters, place % SIGNS)))
    return found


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
class Chain:
    """A run of words written without a break: their indices, the sign the standing disc was on, the steps (disc, letter, piece)."""

    words: list[int]
    column: int
    steps: list[tuple[int, int, Word]]

    def standing(self, table: Table) -> dict[int, int]:
        first = self.steps[0][0]
        other = DISCS[1 - DISCS.index(first)]
        quarter = {disc: table.places[disc][0] // SIGNS for disc in DISCS}
        return {first: table.places[first][0], other: quarter[other] * SIGNS + self.column}


@dataclass
class Flow:
    """
    One line as a walk for the solver. A node is (signs written, disc in turn, sign the other disc stands on); `moves`
    lists per node what may leave it: a step (variable, end, letter), a skipped word (variable, word) or the end of
    the line; `restarts` per word the nodes the walk may go on from after it was skipped; `stateful` the steps
    whose cell cuts between the turning discs.
    """

    place: str
    bounds: list[tuple[int, int]]
    signs: Word
    begins: list
    moves: dict
    restarts: dict
    skipped: list
    stateful: list

    @classmethod
    def laid(
        cls,
        model: cp_model.CpModel,
        chosen: dict,
        active: dict,
        emit: dict,
        between: dict[int, frozenset[int]],
        place: str,
        words: list[Word],
    ) -> Flow:
        signs = tuple(sign for word in words for sign in word)
        bounds = []
        for word in words:
            start = bounds[-1][1] if bounds else 0
            bounds.append((start, start + len(word)))
        nodes = [(disc, column) for disc in DISCS for column in range(SIGNS)]
        entering: dict[tuple, list] = defaultdict(list)
        moves: dict[tuple, list] = defaultdict(list)
        restarts: dict[int, list] = defaultdict(list)

        begins = []
        for disc, column in nodes:
            variable = model.new_bool_var("")
            model.add_implication(variable, active[DISCS[1 - DISCS.index(disc)], column])
            entering[0, disc, column].append(variable)
            begins.append((variable, (0, disc, column)))
        model.add_exactly_one(variable for variable, _ in begins)

        skipped = []
        stateful: list = []
        for index, (start, stop) in enumerate(bounds):
            for at in range(start, stop):
                for end in range(at + 1, stop + 1):
                    for disc, column in nodes:
                        other = DISCS[1 - DISCS.index(disc)]
                        for letter, indices in emit[disc][column].get(signs[at:end], {}).items():
                            for with_state in (True, False):
                                group = [one for one in indices if (one in between[disc]) == with_state]
                                if not group:
                                    continue
                                variable = model.new_bool_var("")
                                model.add_bool_or([~variable, *(chosen[disc, letter, one] for one in group)])
                                moves[at, disc, column].append((variable, "step", end, letter))
                                entering[end, other, letter].append(variable)
                                if with_state:
                                    stateful.append(variable)
            skip = model.new_bool_var("")
            skipped.append(skip)
            leaving = []
            for disc, column in nodes:
                variable = model.new_bool_var("")
                moves[start, disc, column].append((variable, "skip", index, None))
                leaving.append(variable)
            model.add(sum(leaving) == skip)
            if index + 1 == len(bounds):
                continue
            coming = []
            for disc, column in nodes:
                variable = model.new_bool_var("")
                model.add_implication(variable, active[DISCS[1 - DISCS.index(disc)], column])
                entering[stop, disc, column].append(variable)
                restarts[index].append((variable, (stop, disc, column)))
                coming.append(variable)
            model.add(sum(coming) == skip)

        ends = []
        for disc, column in nodes:
            variable = model.new_bool_var("")
            moves[len(signs), disc, column].append((variable, "end", None, None))
            ends.append(variable)
        model.add(sum(ends) + skipped[-1] == 1)

        for node in set(entering) | set(moves):
            model.add(sum(entering.get(node, ())) == sum(variable for variable, *_ in moves.get(node, ())))
        return cls(place, bounds, signs, begins, moves, restarts, skipped, stateful)

    def walked(self, solver: cp_model.CpSolver) -> list[Chain]:
        """The runs of words the solver wrote on this line."""
        starts = [start for start, _ in self.bounds]
        node = next(node for variable, node in self.begins if solver.value(variable))
        chains: list[Chain] = []
        chain = None
        while True:
            _, kind, end, letter = next(move for move in self.moves[node] if solver.value(move[0]))
            if kind == "end":
                break
            at, disc, column = node
            if kind == "skip":
                chain = None
                if end + 1 == len(self.bounds):
                    break
                node = next(node for variable, node in self.restarts[end] if solver.value(variable))
                continue
            if chain is None:
                chain = Chain([], column, [])
                chains.append(chain)
            if at in starts:
                chain.words.append(starts.index(at))
            chain.steps.append((disc, letter, self.signs[at:end]))
            node = (end, DISCS[1 - DISCS.index(disc)], letter)
        return chains


@dataclass
class Table:
    """The hand's table: per cell (disc, letter) its part, and per disc the places of the row a dial may be set on."""

    cells: dict[Cell, object]
    places: dict[int, tuple[int, ...]]

    def letters(self, disc: int) -> int:
        return sum(1 for cell_disc, _ in self.cells if cell_disc == disc)

    def stateful(self, wheel: Wheel) -> int:
        return sum(1 for part in self.cells.values() if part in wheel.between)

    def cut_in(self, wheel: Wheel, disc: int, column: int) -> list[tuple[int, Word]]:
        """Every used place of the disc that cuts a piece with the other disc on `column`, with the piece."""
        found = []
        for place in self.places[disc]:
            part = self.cells.get((disc, place % SIGNS))
            piece = wheel.seen(part, disc, place, column) if part is not None else None
            if piece is not None:
                found.append((place, piece))
        return found

    def offered(self, wheel: Wheel, disc: int, column: int) -> dict[Word, int]:
        """The pieces the disc can cut with the other disc on `column`, each with the place of the dial that cuts it."""
        return {piece: place for place, piece in reversed(self.cut_in(wheel, disc, column))}


@dataclass
class Wheel:
    """
    The wheel as cut by box.wheel: the dials of both turning discs and per disc the parts a cell may take. A part
    with a knife between the two turning discs has its piece at [place of disc 3][place of disc 4] (`between`); a
    part with a knife against the standing rings has it at [place of its disc] (`standing`, as dial_table cuts
    them). None where the knife cuts no such piece or a piece with a sign the text does not write. `row` names the
    17 signs of the row.
    """

    dials: dict[int, knife.Marker]
    parts: dict[int, tuple]
    between: dict
    standing: dict[int, dict]
    row: tuple[str, ...]

    @classmethod
    def cut_out(
        cls, writable: frozenset[str], parts: str = "between", unique: bool = False, nearest: bool = False
    ) -> Wheel:
        """
        Raises:
            ValueError: The control `unique` asked for with parts other than `between`.
        """
        if unique and parts != "between":
            raise ValueError("--unique is a control of the knives between the turning discs: use --parts between")

        dial = dial_table()
        dials = {disc: next(mark for mark in knife.markers(rings=(disc,)) if mark.item == "v") for disc in DISCS}
        blades = [knife.Knife(mark, 4) for mark in knife.markers(rings=(3,))]
        blades += [knife.Knife(mark, 3) for mark in knife.markers(rings=(4,))]
        between = {
            part: pieces_at(part, dials, writable, unique, nearest)
            for part in (dial.Part(blade, kind, under) for blade in blades for kind, under in dial.PIECES)
        }
        standing: dict[int, dict] = {disc: {} for disc in DISCS}
        if parts == "mixed":
            cut_before = dial.Wheel.cut_out()
            standing = {
                disc: {part: standing_at(part, disc, dials[disc], writable, nearest) for part in cut_before.parts[disc]}
                for disc in DISCS
            }
        row = tuple(atom.text for atoms in cut.ring_atoms(dialing.ROW, cut.SIGN) for atom in atoms)[:SIGNS]
        return cls(dials, {disc: (*between, *standing[disc]) for disc in DISCS}, between, standing, row)

    def seen(self, part, disc: int, place: int, column: int) -> Word | None:
        """The piece the part cuts when `disc` is set on `place` and the other turning disc stands on `column`."""
        if part not in self.between:
            return self.standing[disc][part][place]
        return self.between[part][place][column] if disc == 3 else self.between[part][column][place]


def standing_at(
    part, disc: int, dial: knife.Marker, writable: frozenset[str], nearest: bool
) -> tuple[Word | None, ...]:
    """[place of the disc] the piece of a part whose knife lies between the disc and the standing rings (as dial_table cuts it)."""
    rule = cut.Rule(cut.SIGN, part.under)
    if part.blade.marker.ring == disc:
        found = [row[0] for row in dialing.table(part.blade, part.kind, rule, dial, None, nearest)]
    else:
        found = dialing.table(part.blade, part.kind, rule, None, dial, nearest)[0]
    return tuple(piece if piece and set(piece) <= writable else None for piece in found)


def pieces_at(
    part, dials: dict[int, knife.Marker], writable: frozenset[str], unique: bool, nearest: bool
) -> list[list[Word | None]]:
    """
    [place of disc 3][place of disc 4] the piece of the part, None for none or one the text cannot write. `unique`
    (a control, not the wheel): the piece begins with the name of the item it is cut from, so no two items of rings
    3 and 4 give the same piece and none begins another.
    """
    marked = part.blade.marker.ring
    rule = cut.Rule(cut.SIGN, part.under)
    found = dialing.table(part.blade, part.kind, rule, dials[marked], dials[part.blade.ring], nearest)
    kept = [[piece if piece and set(piece) <= writable else None for piece in row] for row in found]
    if unique:
        crossed = dialing.crossed(part.blade, dials[marked], dials[part.blade.ring], rule.atom, nearest)
        kept = [
            [(f"#{crossing.ring}:{crossing.place}", *piece) if piece else None for piece, crossing in zip(row, across)]
            for row, across in zip(kept, crossed)
        ]
    if marked == 3:
        return kept

    return [list(column) for column in zip(*kept)]


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
