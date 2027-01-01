"""
Two rings turning against each other, inscriptions unknown: what must stand where, and how the disc moves.

Question: RemoteFox reads the wheel of f57v as discs under one thread (a head from the outer ring and an end
from the inner ring, the inner disc turned). The drawn inscriptions do not write the text (I296, I302, I307).
Here the geometry is kept and the inscriptions are the unknown: two rings of `places` places, one item on a
place, one thread. A word is an item of the outer ring, an item of the inner ring, or an outer item followed by
the inner item that lies under the same thread. The turn of the inner disc is the place of the outer item minus
the place of the inner item. The program of the hand is the set of turns the disc may make between neighbouring
words of a line: `held` (none), `near` (one place either way or none), `learned K` (K turns, found by the
solver), `free` (any). Every line starts at a turn of its own.

Measure: the number of words of the clean prose (f66r, f85r1) the best wheel writes; CP-SAT places the items,
an independent reader counts the words again from the found rings. The floor is a wheel of whole words only.
Null: the words of each page dealt among its lines (lengths of lines kept), solved by the same code.
Check: a text written by a hidden wheel with a hidden program must come back.
Merged: benched gallows and the single stroke are undone as in the table (`cXh` is X + `ch`, `ain` is `aiin`).

Needs CP-SAT (ortools), which the project venv does not have: uv venv --python 3.13 <venv>, then
uv pip install --python <venv>/bin/python3 ortools scipy.

Run from the repository root: python3 -B
data/results/2026-12-30_lab_two_rings/machine.py fit --program held
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from itertools import pairwise
from functools import cached_property
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

from ortools.sat.python import cp_model

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
TABLE_SIZE = LAB.parent / "2026-12-30_lab_table_size/machine.py"
PAGES = ("f66r", "f85r1")
SHOWN = ("f66r.54", "f85r1.11", "f85r1.12")
SEED = 20261230
JOINT = 100

Word = tuple[str, ...]
Line = tuple[str, list[Word]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("fit", "plant", "holdout", "floor"))
    parser.add_argument("--program", default="held", help="held, near, free or learnedK (K turns found)")
    parser.add_argument("--places", type=int, default=36)
    parser.add_argument("--support", type=int, default=2, help="least words an item must serve to be a candidate")
    parser.add_argument("--seconds", type=float, default=66.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--dealt", type=int, default=0, help="solve this draw of the dealt text instead (0 = text)")
    parser.add_argument("--raw", action="store_true", help="do not undo benched gallows and the single stroke")
    parser.add_argument("--share", type=float, default=1.0, help="plant: the share of words written by the wheel")
    args = parser.parse_args()

    task = Task(args.places, program_of(args.program, args.places), args.support, args.seconds, args.workers)
    lines = prose(not args.raw)
    if args.command == "floor":
        show_floor(lines, task.places)
    elif args.command == "fit":
        show_fit(lines, task, args.dealt)
    elif args.command == "plant":
        show_plant(lines, task, args.dealt, args.share)
    else:
        show_holdout(lines, task, args.dealt)


def show_floor(lines: list[Line], places: int) -> None:
    """
    What a wheel writes with no pairs at all: the commonest whole words as its items.
    """
    counts = Counter(word for _, words in lines for word in words)
    once = sum(1 for count in counts.values() if count == 1)
    print(f"prose: {len(lines)} lines, {sum(counts.values())} words, {len(counts)} different, {once} of them once")
    for size in (places, 2 * places):
        print(f"  the {size} commonest whole words write {sum(count for _, count in counts.most_common(size))}")


def show_fit(lines: list[Line], task: Task, draw: int) -> None:
    if draw:
        lines = dealt(lines, random.Random(SEED + draw))

    found = fitted(lines, task)
    counted = written(found.wheel, lines, found.turns(task))
    total = sum(len(words) for _, words in lines)
    name = f"dealt text, draw {draw}" if draw else "text"
    print(f"{name}: {task.described()}", flush=True)
    print(f"  words written: {counted} of {total} (solver {found.value}; best not proved)")
    print(f"  turns between words: {shown_turns(found.turns(task), task.places)}")
    assert counted >= found.value, "the reader must write at least what the solver counted"
    if draw:
        return

    show_wheel(found.wheel)
    for locus, words in lines:
        if locus in SHOWN:
            show_line(found.wheel, locus, words, found.turns(task))


def show_plant(lines: list[Line], task: Task, draw: int, share: float) -> None:
    """
    A hidden wheel writes a text of the same shape; the solver must find a wheel that writes it again.

    With a share below one the other words stay as the manuscript has them.
    """
    rng = random.Random(SEED)
    hidden = hidden_wheel(lines, task.places, rng)
    turns = task.program.turns or hidden_turns(task.program, task.places, rng) or tuple(range(task.places))
    text = hidden_text(hidden, lines, turns, rng, share)
    planted = written(hidden, text, turns)
    if draw:
        text = dealt(text, random.Random(SEED + draw))

    found = fitted(text, task)
    counted = written(found.wheel, text, found.turns(task))
    total = sum(len(words) for _, words in text)
    name = f"planted text dealt, draw {draw}" if draw else "planted text"
    name = f"{name}, share {share}"
    print(f"{name}: {task.described()}; hidden turns {shown_turns(turns, task.places)}", flush=True)
    print(f"  words written: {counted} of {total} (solver {found.value}; best not proved)")
    print(f"  turns found: {shown_turns(found.turns(task), task.places)}")
    if not draw:
        print(f"  check: {'passes' if counted >= 0.95 * planted else 'FAILS'} (the hidden wheel writes {planted})")


def show_holdout(lines: list[Line], task: Task, draw: int) -> None:
    """
    The wheel is found on every other line and must then write the lines it has not seen.
    """
    if draw:
        lines = dealt(lines, random.Random(SEED + draw))

    seen = lines[0::2]
    unseen = lines[1::2]
    found = fitted(seen, task)
    turns = found.turns(task)
    total = sum(len(words) for _, words in unseen)
    name = f"dealt text, draw {draw}" if draw else "text"
    print(f"{name}: {task.described()}; found on {len(seen)} lines, read on {len(unseen)} others", flush=True)
    print(f"  seen lines: {written(found.wheel, seen, turns)} of {sum(len(words) for _, words in seen)}")
    print(f"  unseen lines, program kept: {written(found.wheel, unseen, turns)} of {total}")
    print(f"  unseen lines, any turn: {written(found.wheel, unseen, None)} of {total}")
    mixed = [written(found.wheel, dealt(unseen, random.Random(SEED + 100 + k)), turns) for k in range(20)]
    print(f"  unseen lines with their words dealt, program kept: {min(mixed)} to {max(mixed)} in 20 draws")


def show_wheel(wheel: Wheel) -> None:
    print("  place: outer | inner")
    for place in range(wheel.places):
        outer = "".join(wheel.outer[place] or ("-",))
        inner = "".join(wheel.inner[place] or ("-",))
        print(f"    {place:>2}: {outer:<10} | {inner}")


def show_line(wheel: Wheel, locus: str, words: list[Word], turns: tuple[int, ...] | None) -> None:
    _, path = walked(wheel, words, turns)
    print(f"  {locus}:")
    for word, turn in zip(words, path):
        print(f"    {''.join(word):<12} {described(wheel, word, turn)}")


def described(wheel: Wheel, word: Word, turn: int | None) -> str:
    if turn is None:
        return "not written"

    if word in wheel.outer_places:
        return f"outer item at {wheel.outer_places[word][0]}"

    if word in wheel.inner_places:
        return f"inner item at {wheel.inner_places[word][0]}"

    for cut in range(1, len(word)):
        for outer in wheel.outer_places.get(word[:cut], ()):
            for inner in wheel.inner_places.get(word[cut:], ()):
                if (outer - inner) % wheel.places == turn:
                    return f"{''.join(word[:cut])} at {outer} + {''.join(word[cut:])} at {inner}, turn {turn}"

    raise ValueError(f"{word} is not written at turn {turn}")


def fitted(lines: list[Line], task: Task) -> Found:
    """
    Find the wheel in three steps: the items without a program, their places under the program, all at once.
    """
    if task.program.kind == "free":
        return solved(lines, task, candidates(lines, task.support), None)

    loose = solved(lines, task.shortened(0.2, FREE), candidates(lines, task.support), None)
    print(f"  step 1, items without a program: {loose.value}", flush=True)
    items = (sorted(filter(None, loose.wheel.outer)), sorted(filter(None, loose.wheel.inner)))
    arranged = solved(lines, task.shortened(0.4, task.program), items, None, every=True)
    print(f"  step 2, the same items placed under the program: {arranged.value}", flush=True)
    wider = tuple(sorted(set(found) | set(often)) for found, often in zip(items, commonest(lines, JOINT)))
    joint = solved(lines, task.shortened(0.4, task.program), wider, arranged)
    print(f"  step 3, with the {JOINT} commonest items on offer: {joint.value}", flush=True)

    return joint if joint.value >= arranged.value else arranged


def solved(
    lines: list[Line], task: Task, items: tuple[list[Word], list[Word]], hint: Found | None, every: bool = False
) -> Found:
    """
    Place the given items on both rings so that the most words are written (CP-SAT).

    With `every` each given item stands on its ring, so their places are all different.
    """
    places = task.places
    heads, ends = items
    model = cp_model.CpModel()
    outer = {item: [model.new_bool_var("") for _ in range(places)] for item in heads}
    inner = {item: [model.new_bool_var("") for _ in range(places)] for item in ends}
    on_outer, at_outer = ring_of(model, outer, places, every)
    on_inner, at_inner = ring_of(model, inner, places, every)
    if every and heads:
        model.add(at_outer[heads[0]] == 0)

    facing: dict[tuple[Word, Word], cp_model.IntVar] = {}
    known: dict[int, list] = {}
    moves = learned_moves(model, task)
    total = []
    first = True
    for _, words in lines:
        along = line_turns(model, task, len(words), moves, known)
        if first and task.program.kind != "free":
            model.add(along[0] == 0)
            first = False

        for word, turn in zip(words, along):
            ways = [ring[word] for ring in (on_outer, on_inner) if word in ring]
            for cut in range(1, len(word)):
                pair = (word[:cut], word[cut:])
                if pair[0] not in on_outer or pair[1] not in on_inner:
                    continue

                used = model.new_bool_var("")
                model.add_implication(used, on_outer[pair[0]])
                model.add_implication(used, on_inner[pair[1]])
                if task.program.kind != "free":
                    if pair not in facing:
                        facing[pair] = around(model, at_outer[pair[0]], at_inner[pair[1]], places)
                    for lying, standing in zip(
                        switches(model, facing[pair], places, known), switches(model, turn, places, known)
                    ):
                        model.add_bool_or([~used, ~standing, lying])
                ways.append(used)

            if ways:
                done = model.new_bool_var("")
                model.add_bool_or(ways).only_enforce_if(done)
                total.append(done)

    if hint:
        hinted(model, outer, hint.wheel.outer)
        hinted(model, inner, hint.wheel.inner)

    model.maximize(sum(total))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = task.seconds
    solver.parameters.num_workers = task.workers
    solver.parameters.random_seed = SEED % 1000
    # The tables are large; repeated presolve rounds and symmetry detection cost half a minute and find nothing.
    solver.parameters.max_presolve_iterations = 1
    solver.parameters.symmetry_level = 0
    solver.parameters.cp_model_probing_level = 0
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        empty = (None,) * places
        return hint or Found(Wheel(empty, empty), 0, len(total), ())

    wheel = Wheel(laid(solver, outer, places), laid(solver, inner, places))
    found_moves = tuple(sorted({solver.value(move) for move in moves}))
    return Found(wheel, int(solver.objective_value), int(solver.best_objective_bound), found_moves)


def hinted(model: cp_model.CpModel, ring: dict[Word, list], known: tuple[Word | None, ...]) -> None:
    """
    Start the search from a wheel found before.
    """
    stands = places_of(known)
    for item, spots in ring.items():
        for place, spot in enumerate(spots):
            model.add_hint(spot, int(place in stands.get(item, ())))


def ring_of(model: cp_model.CpModel, ring: dict[Word, list], places: int, every: bool) -> tuple[dict, dict]:
    """
    One item on a place and every item at most once; returns for each item whether it stands and where.
    """
    stands = {}
    where = {}
    for item, spots in ring.items():
        stands[item] = model.new_bool_var("")
        model.add(sum(spots) == stands[item])
        where[item] = model.new_int_var(0, places - 1, "")
        for place, spot in enumerate(spots):
            model.add(where[item] == place).only_enforce_if(spot)

    for place in range(places):
        model.add_at_most_one(spots[place] for spots in ring.values())

    if every:
        model.add_bool_and(stands.values())
        model.add_all_different(where.values())

    return stands, where


def learned_moves(model: cp_model.CpModel, task: Task) -> list:
    moves = [model.new_int_var(0, task.places - 1, "") for _ in range(task.program.learned)]
    for lower, higher in pairwise(moves):
        model.add(lower < higher)

    return moves


def line_turns(model: cp_model.CpModel, task: Task, length: int, moves: list, known: dict[int, list]) -> list:
    """
    The turn of the inner disc at every word of a line, tied by the program.
    """
    places = task.places
    program = task.program
    if program.kind == "free":
        return [None] * length

    if program.turns == (0,):
        held = model.new_int_var(0, places - 1, "")
        return [held] * length

    along = [model.new_int_var(0, places - 1, "") for _ in range(length)]
    for before, after in pairwise(along):
        if program.turns:
            allowed = [(place, (place + turn) % places) for place in range(places) for turn in program.turns]
            model.add_allowed_assignments([before, after], allowed)
            continue

        step = switches(model, around(model, after, before, places), places, known)
        chosen = [model.new_bool_var("") for _ in moves]
        model.add_exactly_one(chosen)
        for move, pick in zip(moves, chosen):
            for made, meant in zip(step, switches(model, move, places, known)):
                model.add_bool_or([~pick, ~meant, made])

    return along


def switches(model: cp_model.CpModel, number: cp_model.IntVar, places: int, known: dict[int, list]) -> list:
    """
    One switch for every place a number may take, so that a clause can speak about a single value.
    """
    if number.index not in known:
        found = []
        for value in range(places):
            switch = model.new_bool_var("")
            model.add(number == value).only_enforce_if(switch)
            model.add(number != value).only_enforce_if(~switch)
            found.append(switch)

        known[number.index] = found

    return known[number.index]


def around(model: cp_model.CpModel, ahead, behind, places: int):
    """
    The difference of two places counted around the ring, as a table of allowed triples.
    """
    result = model.new_int_var(0, places - 1, "")
    triples = [(one, other, (one - other) % places) for one in range(places) for other in range(places)]
    model.add_allowed_assignments([ahead, behind, result], triples)

    return result


def laid(solver: cp_model.CpSolver, ring: dict[Word, list], places: int) -> tuple[Word | None, ...]:
    found: list[Word | None] = [None] * places
    for item, spots in ring.items():
        for place, spot in enumerate(spots):
            if solver.value(spot):
                found[place] = item

    return tuple(found)


def candidates(lines: list[Line], support: int) -> tuple[list[Word], list[Word]]:
    """
    Items worth a place: beginnings and ends of words (whole words too) that serve at least `support` words.
    """
    heads, ends = served(lines)
    return (
        sorted(item for item, count in heads.items() if count >= support),
        sorted(item for item, count in ends.items() if count >= support),
    )


def commonest(lines: list[Line], size: int) -> tuple[list[Word], list[Word]]:
    heads, ends = served(lines)
    return [item for item, _ in heads.most_common(size)], [item for item, _ in ends.most_common(size)]


def served(lines: list[Line]) -> tuple[Counter, Counter]:
    heads: Counter = Counter()
    ends: Counter = Counter()
    for _, words in lines:
        for word in words:
            for cut in range(1, len(word) + 1):
                heads[word[:cut]] += 1
                ends[word[len(word) - cut :]] += 1

    return heads, ends


def written(wheel: Wheel, lines: list[Line], turns: tuple[int, ...] | None) -> int:
    """
    The reader: the most words the wheel writes when every line starts at the turn that suits it best.
    """
    return sum(walked(wheel, words, turns)[0] for _, words in lines)


def walked(wheel: Wheel, words: list[Word], turns: tuple[int, ...] | None) -> tuple[int, list[int | None]]:
    """
    The best walk of the inner disc along a line: the count of written words and the turn at each written word.
    """
    places = wheel.places
    facts = [wheel.turns_writing(word) for word in words]
    if turns is None:
        path = [min(at) if at else (0 if always else None) for always, at in facts]
        return sum(turn is not None for turn in path), path

    score = [[int(always or turn in at) for turn in range(places)] for always, at in facts]
    best = [score[-1]]
    for row in reversed(score[:-1]):
        best.append([row[turn] + max(best[-1][(turn + move) % places] for move in turns) for turn in range(places)])

    best.reverse()
    turn = max(range(places), key=lambda start: best[0][start])
    count = best[0][turn]
    path: list[int | None] = []
    for index, row in enumerate(score):
        path.append(turn if row[turn] else None)
        if index + 1 < len(score):
            turn = max(((turn + move) % places for move in turns), key=lambda after: best[index + 1][after])

    return count, path


def hidden_wheel(lines: list[Line], places: int, rng: random.Random) -> Wheel:
    """
    A wheel for the check: the commonest beginnings and ends of the text cut at random, laid in random order.
    """
    heads: Counter = Counter()
    ends: Counter = Counter()
    for _, words in lines:
        for word in words:
            if len(word) > 1:
                cut = rng.randrange(1, len(word))
                heads[word[:cut]] += 1
                ends[word[cut:]] += 1

    outer = [item for item, _ in heads.most_common(places)]
    inner = [item for item, _ in ends.most_common(places)]
    rng.shuffle(outer)
    rng.shuffle(inner)

    return Wheel(tuple(outer), tuple(inner))


def hidden_turns(program: Program, places: int, rng: random.Random) -> tuple[int, ...]:
    return tuple(sorted(rng.sample(range(places), program.learned)))


def hidden_text(
    wheel: Wheel, lines: list[Line], turns: tuple[int, ...], rng: random.Random, share: float = 1.0
) -> list[Line]:
    text = []
    for locus, words in lines:
        turn = rng.randrange(wheel.places)
        row = []
        for word in words:
            place = rng.randrange(wheel.places)
            made = wheel.outer[place] + wheel.inner[(place - turn) % wheel.places]
            row.append(made if rng.random() < share else word)
            turn = (turn + rng.choice(turns)) % wheel.places

        text.append((locus, row))

    return text


def dealt(lines: list[Line], rng: random.Random) -> list[Line]:
    """
    The words of each page dealt among its lines; the lengths of the lines stay.
    """
    pages: dict[str, list[Word]] = defaultdict(list)
    for locus, words in lines:
        pages[locus.split(".")[0]].extend(words)

    for words in pages.values():
        rng.shuffle(words)

    return [(locus, [pages[locus.split(".")[0]].pop() for _ in words]) for locus, words in lines]


def prose(undo: bool) -> list[Line]:
    source = loaded(TABLE_SIZE)
    return [
        (locus, [source.units_of(word, undo) for word in words])
        for page in PAGES
        for locus, words in source.clean_lines(page)
    ]


def program_of(name: str, places: int) -> Program:
    if name == "held":
        return Program("held", (0,), 0)

    if name == "near":
        return Program("near", (0, 1, places - 1), 0)

    if name == "free":
        return FREE

    if name.startswith("learned"):
        return Program(name, (), int(name.removeprefix("learned")))

    raise ValueError(f"unknown program {name}")


def shown_turns(turns: tuple[int, ...] | None, places: int) -> str:
    if turns is None:
        return "any"

    return ", ".join(f"{turn if turn <= places // 2 else turn - places:+d}" for turn in turns)


def loaded(path: Path):
    spec = importlib.util.spec_from_file_location(path.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    return module


@dataclass(frozen=True)
class Program:
    kind: str
    turns: tuple[int, ...]
    learned: int


FREE = Program("free", (), 0)


@dataclass(frozen=True)
class Task:
    places: int
    program: Program
    support: int
    seconds: float
    workers: int

    def described(self) -> str:
        return f"two rings of {self.places} places, program {self.program.kind}"

    def shortened(self, share: float, program: Program) -> Task:
        return Task(self.places, program, self.support, self.seconds * share, self.workers)


@dataclass(frozen=True)
class Found:
    wheel: Wheel
    value: int
    bound: int
    moves: tuple[int, ...]

    def turns(self, task: Task) -> tuple[int, ...] | None:
        if task.program.kind == "free":
            return None

        return task.program.turns or self.moves


@dataclass(frozen=True)
class Wheel:
    outer: tuple[Word | None, ...]
    inner: tuple[Word | None, ...]

    @property
    def places(self) -> int:
        return len(self.outer)

    @cached_property
    def outer_places(self) -> dict[Word, list[int]]:
        return places_of(self.outer)

    @cached_property
    def inner_places(self) -> dict[Word, list[int]]:
        return places_of(self.inner)

    def turns_writing(self, word: Word) -> tuple[bool, frozenset[int]]:
        """
        Whether the word is an item of a ring (any turn writes it) and the turns at which a pair writes it.
        """
        always = word in self.outer_places or word in self.inner_places
        turns = set()
        for cut in range(1, len(word)):
            for outer in self.outer_places.get(word[:cut], ()):
                for inner in self.inner_places.get(word[cut:], ()):
                    turns.add((outer - inner) % self.places)

        return always, frozenset(turns)


def places_of(ring: tuple[Word | None, ...]) -> dict[Word, list[int]]:
    found: dict[Word, list[int]] = defaultdict(list)
    for place, item in enumerate(ring):
        if item is not None:
            found[item].append(place)

    return dict(found)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
