"""
The drawn wheel f57v with a dial set on a sign of the row: does the sign under the dial pick what is copied?

Question: on the wheel as it is drawn (layout 12|3|4: rings 1 and 2 stand, ring 3 and ring 4 turn each by itself), a
disc is turned until its dial lies on a sign of the row and one piece is copied. In the family of 13 Nov 2026
(main repo, dial_sieve, I314 to I319) what is copied after a letter was one part per disc, the same for every
letter. Here the part is picked by the sign under the dial (L16 of the main repo: a rule of choice by the state of
the wheel): a table of 2 x 17 cells, each cell a knife and a kind of piece. Is there a table that writes the clean
prose so that every word reads back in one way, and does the drawn wheel carry such a table better than a wheel
with its items dealt?

Machine: inscriptions, angles and marks are constants read from box.wheel (the drawn f57v); nothing on the rings is
chosen by the solver. A step: a disc (3 or 4) is set with its dial (the bare `v` of its ring) on one of the 68
signs of the row; the letter is the sign (place % 17), the quarter is the writer's choice. The part of the cell
(disc, letter) says which knife cuts (a mark of the disc over ring 1, or a mark of rings 1 and 2 over the ring of
the disc) and which piece is taken (whole, the sign on the line, before or after the line with the sign under the
line before, after, nearer or skipped). A word is one to four steps, the discs take turns. The writer writes a word
from letters and quarters; the reader finds every run of letters that writes a word. CP-SAT picks the part of every
cell; a piece may be offered by one letter of a disc only, or the reader could not tell the letters apart.
Measure: words of the clean prose (f66r, f85r1) that read back in exactly one way.
Tables: `letter`: the sign under the dial picks the knife and the kind of piece; `kind`: the disc has one knife and
the sign picks only the kind of piece; `disc`: one knife and one kind per disc for all letters (dial_sieve).
Null: the same solver on the wheel with the items of rings 1, 3 and 4 dealt among places of items of the same
length (box.wheel.dealt_items, matched; the marks stay).
Check: `plant` writes a text from a hidden table on the drawn wheel; the fit must read it back whole, and the same
text fitted on a dealt wheel must fall.
Expected before the run (written 31 Dec 2026 before the first fit): the table by letter writes more than one part
per disc on every wheel, and the drawn wheel stays inside the range of the dealt ones (as I370 and I402 found for
cuts by count).
Merged: a gallows inside a bench is read as the gallows and the bench (`--bench undone`, the forced cell
gallows-into-bench-after-bench); with `--bench kept` such a word has a sign the wheel does not have.

Run from the repository root: python3 -B
data/results/2026-12-31_lab_dial_table/machine.py fit --wheel drawn
"""

from __future__ import annotations

import re
import sys
import json
import random
import argparse
import importlib.util
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

from ortools.sat.python import cp_model

from box.wheel import cut
from box.wheel import knife
from box.wheel import dialing
from box.wheel import dealt_items

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
HERE = Path(__file__).resolve().parent
RESIDUE = LAB.parent / "2026-12-30_lab_wheel_residue/machine.py"
DISCS = (3, 4)
STANDING = (1, 2)
CUT_FROM_DISC = 1
PLACES = dialing.PLACES
SIGNS = dialing.QUARTER
QUARTERS = PLACES // SIGNS
MOST_STEPS = 4
PIECES = (
    (cut.WHOLE, cut.SKIP),
    (cut.ON, cut.SKIP),
    (cut.BEFORE, cut.BEFORE),
    (cut.BEFORE, cut.SKIP),
    (cut.BEFORE, cut.NEARER),
    (cut.AFTER, cut.AFTER),
    (cut.AFTER, cut.SKIP),
    (cut.AFTER, cut.NEARER),
)
SIGN = re.compile(r"c[ktpf]h|ch|sh|.")
INSIDE = re.compile(r"c([ktpf])h")
BENCH = "ch"
STEP_SHARES = ((1, 0.15), (2, 0.5), (3, 0.3), (4, 0.05))
TABLES = ("letter", "kind", "disc")
ANCHOR = "f66r.54"

Word = tuple[str, ...]
Step = tuple[int, int]
Reading = tuple[Step, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("fit", "line", "rest", "plant"))
    parser.add_argument("--wheel", default="drawn", help="drawn, or matched.<seed> for the wheel with its items dealt")
    parser.add_argument(
        "--table", default="letter", choices=TABLES, help="what the sign under the dial picks (module, Tables)"
    )
    parser.add_argument("--text", help="a file of words to fit instead of the clean prose (one line of the text a row)")
    parser.add_argument("--bench", default="undone", choices=("undone", "kept"))
    parser.add_argument("--name", default=ANCHOR, help="the line shown by `line`")
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--seconds", type=float, default=60.0)
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()

    installed(args.wheel)
    {"fit": show_fit, "line": show_line, "rest": show_rest, "plant": show_plant}[args.command](args)


def installed(name: str) -> None:
    """
    The wheel of this process: the drawn one, or its items dealt among places of items of the same length.

    Raises:
        ValueError: A name that is neither `drawn` nor `matched.<seed>`.
    """
    if name == "drawn":
        return
    kind, _, seed = name.partition(".")
    if kind != "matched" or not seed.isdigit():
        raise ValueError(f"a wheel is drawn or matched.<seed>, not {name!r}")

    dealt_items.install(int(seed), matched=True)


def show_fit(args: argparse.Namespace) -> None:
    rows = text_rows(args)
    counts = Counter(word for _, words in rows for word in words)
    wheel = Wheel.cut_out()
    table, bound = fitted(wheel, counts, args)
    name = f"{args.wheel}_{args.table}" + (f"_{Path(args.text).stem}" if args.text else "")
    store(name, table)

    print(f"wheel {args.wheel}, table by {args.table}, bench {args.bench}, text {args.text or 'clean prose'}")
    print(f"parts a cell may take: disc 3 {len(wheel.parts[3])}, disc 4 {len(wheel.parts[4])}")
    show_counts(wheel, table, counts, bound)
    show_table(wheel, table)
    check_both_ways(wheel, table, counts, random.Random(args.seed))
    if not args.text:
        show_row(wheel, table, next(row for row in rows if row[0] == args.name))


def show_line(args: argparse.Namespace) -> None:
    wheel = Wheel.cut_out()
    table = stored(f"{args.wheel}_{args.table}", wheel)
    show_row(wheel, table, next(row for row in text_rows(args) if row[0] == args.name))


def show_rest(args: argparse.Namespace) -> None:
    wheel = Wheel.cut_out()
    table = stored(f"{args.wheel}_{args.table}", wheel)
    rows = [(row.place, [signs_of(word, args.bench) for word in row.raw]) for row in residue().rest_rows(args.reading)]
    counts = Counter(word for _, words in rows for word in words)
    print(f"wheel {args.wheel}, table by {args.table}, the rest of the B prose ({args.reading})")
    show_counts(wheel, table, counts, None)


def show_plant(args: argparse.Namespace) -> None:
    wheel = Wheel.cut_out()
    rng = random.Random(args.seed)
    hidden = hidden_table(wheel, rng, args.table)
    rows = planted_rows(wheel, hidden, rng)
    path = HERE / "plants" / f"plant_{args.table}_{args.seed}.txt"
    path.parent.mkdir(exist_ok=True)
    path.write_text(
        "".join(f"{place}\t{' '.join('.'.join(word) for word in words)}\n" for place, words in rows), encoding="utf-8"
    )

    counts = Counter(word for _, words in rows for word in words)
    table, bound = fitted(wheel, counts, args)
    print(
        f"plant {args.seed}: a hidden table on the {args.wheel} wheel wrote {sum(counts.values())} words, {len(counts)} types -> {path.name}"
    )
    print(f"  hidden table: {len(hidden.cells)} cells used, begins with disc {hidden.first}")
    show_counts(wheel, table, counts, bound)
    same = sum(
        1
        for cell, part in hidden.cells.items()
        if cell in table.cells and wheel.offer(cell, table.cells[cell]) == wheel.offer(cell, part)
    )
    print(f"  cells of the hidden table found with the same pieces: {same} of {len(hidden.cells)}")
    check_both_ways(wheel, table, counts, rng)


def show_counts(wheel: Wheel, table: Table, counts: Counter, bound: float | None) -> None:
    one = any_way = 0
    for word, count in counts.items():
        found = readings(wheel, table, word)
        one += count * (len(found) == 1)
        any_way += count * bool(found)
    total = sum(counts.values())
    best = "" if bound is None else f" (the solver's bound {bound:.0f})"
    print(f"  words read back in one way: {one} of {total}{best}; written in any way: {any_way}")
    print(
        f"  cells used: disc 3 {sum(1 for disc, _ in table.cells if disc == 3)} of {SIGNS}, disc 4 {sum(1 for disc, _ in table.cells if disc == 4)} of {SIGNS}; a word begins with disc {table.first}"
    )


def show_table(wheel: Wheel, table: Table) -> None:
    for disc in DISCS:
        print(f"  disc {disc} (dial {wheel.dials[disc].describe()}):")
        for letter in range(SIGNS):
            part = table.cells.get((disc, letter))
            if part is None:
                continue
            pieces = wheel.at[disc][part][letter::SIGNS]
            shown = "  ".join(
                f"q{quarter + 1} {''.join(piece) if piece else '-'}" for quarter, piece in enumerate(pieces)
            )
            print(f"    {wheel.row[letter]:7} {part.name:42} {shown}")


def show_row(wheel: Wheel, table: Table, row: tuple[str, list[Word]]) -> None:
    place, words = row
    print(f"  {place}:")
    for word in words:
        found = readings(wheel, table, word)
        if not found:
            print(f"    {''.join(word):12} not written")
            continue
        for reading in found:
            steps = "  ".join(f"disc {disc} on {wheel.row[letter]}" for disc, letter in reading)
            print(
                f"    {''.join(word):12} {steps}  =  {' + '.join(''.join(piece) for piece in pieces_of(wheel, table, word, reading))}"
            )


def check_both_ways(wheel: Wheel, table: Table, counts: Counter, rng: random.Random) -> None:
    """What the reader finds the writer must write again; what the writer writes the reader must find."""
    for word in counts:
        for reading in readings(wheel, table, word):
            assert any(
                written(wheel, table, setting) == word for setting in settings_of(wheel, table, word, reading)
            ), word

    tried = back = 0
    used = {disc: [letter for cell_disc, letter in table.cells if cell_disc == disc] for disc in DISCS}
    while tried < 200 and all(used.values()):
        setting = random_setting(wheel, table, used, rng)
        if setting is None:
            continue
        word = written(wheel, table, setting)
        found = readings(wheel, table, word)
        reading = tuple((disc, place % SIGNS) for disc, place in setting)
        assert reading in found, (setting, word)
        tried += 1
        back += len(found) == 1
    print(f"  both ways: every reading writes its word again; of {tried} random messages {back} read back in one way")


def fitted(wheel: Wheel, counts: Counter, args: argparse.Namespace) -> tuple[Table, float]:
    """
    The table that lets most words of the text read back in exactly one way, and the solver's bound on that number.
    """
    wanted = {
        word[start:stop] for word in counts for start in range(len(word)) for stop in range(start + 1, len(word) + 1)
    }
    model = cp_model.CpModel()
    begins_with_3 = model.new_bool_var("first")
    chosen: dict[tuple[int, int, frozenset], cp_model.IntVar] = {}
    groups: dict[tuple[int, int, frozenset], list[Part]] = defaultdict(list)
    offering: dict[tuple[int, Word], list[cp_model.IntVar]] = defaultdict(list)

    for disc in DISCS:
        for letter in range(SIGNS):
            for part in wheel.parts[disc]:
                offered = frozenset(wheel.offer((disc, letter), part)) & wanted
                if offered:
                    groups[disc, letter, offered].append(part)
            cell = [key for key in groups if key[:2] == (disc, letter)]
            for key in cell:
                chosen[key] = model.new_bool_var(f"cell_{disc}_{letter}_{len(chosen)}")
                for piece in key[2]:
                    offering[disc, piece].append(chosen[key])
            model.add_at_most_one(chosen[key] for key in cell)

    if args.table == "disc":
        one_per_disc(model, groups, chosen, lambda part: part)
    if args.table == "kind":
        one_per_disc(model, groups, chosen, lambda part: part.blade)

    offered_by = {}
    for key, cells in offering.items():
        offered_by[key] = model.new_bool_var(f"piece_{len(offered_by)}")
        model.add(sum(cells) == offered_by[key])

    alone = {}
    for word in counts:
        ways = []
        for first in DISCS:
            for split in splits_of(word):
                pieces = [
                    offered_by.get((DISCS[(DISCS.index(first) + step) % 2], piece)) for step, piece in enumerate(split)
                ]
                if any(piece is None for piece in pieces):
                    continue
                way = model.new_bool_var(f"way_{len(alone)}_{len(ways)}")
                needs = [*pieces, begins_with_3 if first == 3 else ~begins_with_3]
                model.add_bool_and(needs).only_enforce_if(way)
                model.add_bool_or([~need for need in needs]).only_enforce_if(~way)
                ways.append(way)
        if not ways:
            continue
        alone[word] = model.new_bool_var(f"alone_{len(alone)}")
        model.add(sum(ways) == 1).only_enforce_if(alone[word])

    model.maximize(sum(counts[word] * variable for word, variable in alone.items()))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_workers = args.workers
    solver.parameters.random_seed = args.seed
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        raise ValueError(f"the solver found no table: {solver.status_name(status)}")

    cells = {key[:2]: groups[key] for key, variable in chosen.items() if solver.value(variable)}
    cells = {cell: agreeing(parts, cells, args.table) for cell, parts in cells.items()}
    return Table(cells, 3 if solver.value(begins_with_3) else 4), solver.best_objective_bound


def one_per_disc(model: cp_model.CpModel, groups: dict, chosen: dict, shared) -> None:
    """
    Every cell of a disc shares what `shared` takes of its part: the whole part (the shape of dial_sieve) or the
    knife alone, the kind of piece then left to the letter. A cell is used with it or left out.
    """
    for disc in DISCS:
        held = sorted({shared(part) for key in chosen if key[0] == disc for part in groups[key]}, key=repr)
        whole_disc = {value: model.new_bool_var(f"shared_{disc}_{index}") for index, value in enumerate(held)}
        model.add_exactly_one(whole_disc.values())
        for key, variable in chosen.items():
            if key[0] == disc:
                model.add(variable <= sum(whole_disc[value] for value in {shared(part) for part in groups[key]}))


def agreeing(parts: list[Part], cells: dict[tuple[int, int], list[Part]], table: str) -> Part:
    """Of the parts that offer a cell the same pieces, the one the whole disc can share under the table's shape."""
    if table == "letter":
        return parts[0]

    shared = (lambda part: part) if table == "disc" else (lambda part: part.blade)
    disc = parts[0].blade.ring if parts[0].blade.marker.ring in STANDING else parts[0].blade.marker.ring
    others = [{shared(part) for part in found} for (cell_disc, _), found in cells.items() if cell_disc == disc]
    return next(part for part in parts if all(shared(part) in other for other in others))


def splits_of(word: Word, most: int = MOST_STEPS) -> list[tuple[Word, ...]]:
    if not word:
        return [()]
    if most == 0:
        return []

    return [(word[:stop], *rest) for stop in range(1, len(word) + 1) for rest in splits_of(word[stop:], most - 1)]


def readings(wheel: Wheel, table: Table, word: Word) -> list[Reading]:
    """Every run of letters (disc, sign of the row) that writes the word, the discs taking turns from the table's first."""
    by_piece = table.letters_by_piece(wheel)
    found = set()
    for split in splits_of(word):
        runs: list[Reading] = [()]
        for step, piece in enumerate(split):
            disc = table.disc_at(step)
            runs = [(*run, (disc, letter)) for run in runs for letter in by_piece[disc].get(piece, ())]
        found.update(runs)
    return sorted(found)


def pieces_of(wheel: Wheel, table: Table, word: Word, reading: Reading) -> tuple[Word, ...]:
    """The pieces the word falls into under a reading (the first split that fits)."""
    for split in splits_of(word):
        if len(split) == len(reading) and all(
            piece in wheel.offer(step, table.cells[step]) for step, piece in zip(reading, split)
        ):
            return split
    raise ValueError(f"the reading {reading} does not write {''.join(word)}")


def settings_of(wheel: Wheel, table: Table, word: Word, reading: Reading) -> list[tuple[tuple[int, int], ...]]:
    """One setting (disc, place of the dial) per reading: for every step the first quarter that gives its piece."""
    split = pieces_of(wheel, table, word, reading)
    setting = []
    for (disc, letter), piece in zip(reading, split):
        quarter = next(
            q for q in range(QUARTERS) if wheel.at[disc][table.cells[disc, letter]][letter + SIGNS * q] == piece
        )
        setting.append((disc, letter + SIGNS * quarter))
    return [tuple(setting)]


def written(wheel: Wheel, table: Table, setting: tuple[tuple[int, int], ...]) -> Word | None:
    """The writer: the dials set one after another, each step copies the piece its cell cuts at that place."""
    word: list[str] = []
    for step, (disc, place) in enumerate(setting):
        part = table.cells.get((disc, place % SIGNS))
        if disc != table.disc_at(step) or part is None or wheel.at[disc][part][place] is None:
            return None
        word.extend(wheel.at[disc][part][place])
    return tuple(word)


def random_setting(
    wheel: Wheel, table: Table, used: dict[int, list[int]], rng: random.Random
) -> tuple[tuple[int, int], ...] | None:
    steps = rng.choices([count for count, _ in STEP_SHARES], [share for _, share in STEP_SHARES])[0]
    setting = []
    for step in range(steps):
        disc = table.disc_at(step)
        letter = rng.choice(used[disc])
        places = [
            place
            for place in range(letter, PLACES, SIGNS)
            if wheel.at[disc][table.cells[disc, letter]][place] is not None
        ]
        if not places:
            return None
        setting.append((disc, rng.choice(places)))
    return tuple(setting)


def hidden_table(wheel: Wheel, rng: random.Random, table: str) -> Table:
    """
    A table of the given shape drawn at random in which no piece is offered by two letters of one disc.
    """
    cells = {}
    for disc in DISCS:
        taken: set[Word] = set()
        first = rng.choice(wheel.parts[disc])
        allowed = [
            part
            for part in wheel.parts[disc]
            if table == "letter" or (part == first if table == "disc" else part.blade == first.blade)
        ]
        for letter in rng.sample(range(SIGNS), SIGNS):
            fitting = [
                part for part in allowed if (offer := set(wheel.offer((disc, letter), part))) and not offer & taken
            ]
            if not fitting:
                continue
            cells[disc, letter] = rng.choice(fitting)
            taken |= set(wheel.offer((disc, letter), cells[disc, letter]))
    return Table(cells, rng.choice(DISCS))


def planted_rows(wheel: Wheel, hidden: Table, rng: random.Random) -> list[tuple[str, list[Word]]]:
    """A text in the shape of the clean prose, every word written by the hidden table and read back in one way."""
    used = {disc: [letter for cell_disc, letter in hidden.cells if cell_disc == disc] for disc in DISCS}
    rows = []
    for row in residue().clean_rows():
        words = []
        while len(words) < len(row.raw):
            setting = random_setting(wheel, hidden, used, rng)
            word = written(wheel, hidden, setting) if setting else None
            if word and len(readings(wheel, hidden, word)) == 1:
                words.append(word)
        rows.append((row.place, words))
    return rows


def text_rows(args: argparse.Namespace) -> list[tuple[str, list[Word]]]:
    if args.text:
        lines = Path(args.text).read_text(encoding="utf-8").splitlines()
        return [
            (place, [tuple(word.split(".")) for word in words.split()])
            for place, words in (line.split("\t") for line in lines)
        ]

    return [(row.place, [signs_of(word, args.bench) for word in row.raw]) for row in residue().clean_rows()]


def signs_of(word: str, bench: str) -> Word:
    """The word as signs of the wheel; a gallows inside a bench as the gallows and the bench when undone."""
    found: list[str] = []
    for sign in SIGN.findall(word):
        inside = INSIDE.fullmatch(sign)
        found.extend([inside.group(1), BENCH] if inside and bench == "undone" else [sign])
    return tuple(found)


def residue():
    if "residue" not in sys.modules:
        spec = importlib.util.spec_from_file_location("residue", RESIDUE)
        module = importlib.util.module_from_spec(spec)
        sys.modules["residue"] = module
        spec.loader.exec_module(module)
    return sys.modules["residue"]


def store(name: str, table: Table) -> None:
    cells = [[disc, letter, part.as_list()] for (disc, letter), part in sorted(table.cells.items())]
    folder = HERE / "tables"
    folder.mkdir(exist_ok=True)
    (folder / f"table_{name}.json").write_text(
        json.dumps({"first": table.first, "cells": cells}, indent=1) + "\n", encoding="utf-8"
    )


def stored(name: str, wheel: Wheel) -> Table:
    path = HERE / "tables" / f"table_{name}.json"
    if not path.exists():
        raise ValueError(f"no stored table {path.name}: run fit first")

    kept = json.loads(path.read_text(encoding="utf-8"))
    by_list = {tuple(part.as_list()): part for disc in DISCS for part in wheel.parts[disc]}
    return Table({(disc, letter): by_list[tuple(part)] for disc, letter, part in kept["cells"]}, kept["first"])


@dataclass(frozen=True)
class Part:
    blade: knife.Knife
    kind: str
    under: str

    @property
    def name(self) -> str:
        mark = self.blade.marker
        return f"{mark.text} r{mark.ring}:{mark.place} over r{self.blade.ring}, {self.kind}/{self.under}"

    def as_list(self) -> list:
        mark = self.blade.marker
        return [mark.ring, mark.place, mark.sign, self.blade.ring, self.kind, self.under]


@dataclass
class Table:
    cells: dict[tuple[int, int], Part]
    first: int

    def disc_at(self, step: int) -> int:
        return DISCS[(DISCS.index(self.first) + step) % 2]

    def letters_by_piece(self, wheel: Wheel) -> dict[int, dict[Word, list[int]]]:
        found: dict[int, dict[Word, list[int]]] = {disc: defaultdict(list) for disc in DISCS}
        for (disc, letter), part in sorted(self.cells.items()):
            for piece in sorted(set(wheel.offer((disc, letter), part))):
                found[disc][piece].append(letter)
        return found


@dataclass
class Wheel:
    """
    The wheel as cut by box.wheel: per disc its dial, the parts a cell may take, and per part the piece at every
    place of the dial (None where the knife cuts no such piece). `row` names the 17 signs of the row.
    """

    dials: dict[int, knife.Marker]
    parts: dict[int, tuple[Part, ...]]
    at: dict[int, dict[Part, tuple[Word | None, ...]]]
    row: tuple[str, ...]

    @classmethod
    def cut_out(cls) -> Wheel:
        dials = {disc: next(mark for mark in knife.markers(rings=(disc,)) if mark.item == "v") for disc in DISCS}
        standing = knife.markers(rings=STANDING)
        parts = {}
        at = {}
        for disc in DISCS:
            blades = [knife.Knife(mark, CUT_FROM_DISC) for mark in knife.markers(rings=(disc,))]
            blades += [knife.Knife(mark, disc) for mark in standing]
            parts[disc] = tuple(Part(blade, kind, under) for blade in blades for kind, under in PIECES)
            at[disc] = {part: pieces_at(part, disc, dials[disc]) for part in parts[disc]}
        row = tuple(atom.text for atoms in cut.ring_atoms(dialing.ROW, cut.SIGN) for atom in atoms)[:SIGNS]
        return cls(dials, parts, at, row)

    def offer(self, cell: tuple[int, int], part: Part) -> tuple[Word, ...]:
        """The pieces the cell (disc, letter) offers with the part: one per quarter where the knife cuts one."""
        disc, letter = cell
        return tuple(piece for piece in self.at[disc][part][letter::SIGNS] if piece is not None)


def pieces_at(part: Part, disc: int, dial: knife.Marker) -> tuple[Word | None, ...]:
    rule = cut.Rule(cut.SIGN, part.under)
    if part.blade.marker.ring == disc:
        return tuple(row[0] for row in dialing.table(part.blade, part.kind, rule, dial, None))

    return tuple(dialing.table(part.blade, part.kind, rule, None, dial)[0])


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
