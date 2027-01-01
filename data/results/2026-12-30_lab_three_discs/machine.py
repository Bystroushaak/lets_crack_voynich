"""
Several discs turning under one thread, inscriptions unknown: which rings keep together during a line.

Question: RemoteFox, 30 Dec 2026 (translated): "what do you mean, a disc. More discs rotate." The run two_rings
had one turning disc. Here every ring is a disc of its own: `rings` rings of `places` places, one item on a
place, one thread. A word is one to `rings` items lying under the same thread, read from the outside inwards
(a ring may be passed over). The program is a layout: rings written together, as in `12|3`, keep their mutual
turn for the whole line (set at the line start), and the groups turn freely against each other between words.
`123` holds everything for the line, `1|2|3` holds nothing.

Measure: the number of words of the clean prose (f66r, f85r1) the best wheel writes; CP-SAT picks and places the
items, an independent reader counts the words again from the found rings. Floor: whole words only as items.
Null: the words of each page dealt among its lines (lengths of lines kept), solved by the same code; with
`--kept` a word repeated in a line stays repeated, since a repeat costs the solver nothing.
Check: a text written by a hidden wheel under the same layout must come back.
Merged: benched gallows and the single stroke are undone as in the table (`cXh` is X + `ch`, `ain` is `aiin`).

Needs CP-SAT (ortools), see the head of the run 2026-12-30_two_rings.

Run from the repository root: python3 -B
data/results/2026-12-30_lab_three_discs/machine.py fit --layout "12|3"
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from itertools import product
from itertools import pairwise
from functools import cached_property
from itertools import combinations
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

from ortools.sat.python import cp_model

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
TWO_RINGS = LAB.parent / "2026-12-30_lab_two_rings/machine.py"
SHOWN = ("f66r.54", "f85r1.11")
OFFERED = 60

Word = tuple[str, ...]
Line = tuple[str, list[Word]]
Way = tuple[tuple[int, Word], ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("fit", "plant", "floor"))
    parser.add_argument("--layout", default="12|3", help="rings kept together for a line, e.g. 123, 12|3, 1|2|3")
    parser.add_argument("--places", type=int, default=36)
    parser.add_argument("--support", type=int, default=2, help="least words an item must serve to be a candidate")
    parser.add_argument("--seconds", type=float, default=60.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--dealt", type=int, default=0, help="solve this draw of the dealt text instead (0 = text)")
    parser.add_argument("--kept", action="store_true", help="deal so that a word repeated in a line stays repeated")
    args = parser.parse_args()

    task = Task(args.places, layout_of(args.layout), args.support, args.seconds, args.workers)
    lines = base.prose(True)
    if args.command == "floor":
        show_floor(lines, task)
    elif args.command == "fit":
        show_fit(lines, task, args.dealt, args.kept)
    else:
        show_plant(lines, task, args.dealt)


def show_floor(lines: list[Line], task: Task) -> None:
    counts = Counter(word for _, words in lines for word in words)
    size = task.rings * task.places
    print(f"prose: {len(lines)} lines, {sum(counts.values())} words, {len(counts)} different")
    print(f"  the {size} commonest whole words write {sum(count for _, count in counts.most_common(size))}")


def show_fit(lines: list[Line], task: Task, draw: int, kept: bool) -> None:
    if draw:
        lines = (dealt_with_repeats if kept else base.dealt)(lines, random.Random(base.SEED + draw))

    name = f"dealt text{', repeats kept' if kept else ''}, draw {draw}" if draw else "text"
    print(f"{name}: {task.described()}", flush=True)
    wheel = fitted(lines, task)
    total = sum(len(words) for _, words in lines)
    print(f"  words written: {written(wheel, lines, task.layout)} of {total} (best not proved)")
    if draw:
        return

    show_wheel(wheel)
    for locus, words in lines:
        if locus in SHOWN:
            show_line(wheel, locus, words, task.layout)


def show_plant(lines: list[Line], task: Task, draw: int) -> None:
    """
    A hidden wheel writes a text of the same shape under the layout; the solver must find a wheel that writes it.
    """
    rng = random.Random(base.SEED)
    hidden = hidden_wheel(lines, task, rng)
    text = hidden_text(hidden, lines, task.layout, rng)
    planted = written(hidden, text, task.layout)
    if draw:
        text = base.dealt(text, random.Random(base.SEED + draw))

    name = f"planted text dealt, draw {draw}" if draw else "planted text"
    print(f"{name}: {task.described()}", flush=True)
    wheel = fitted(text, task)
    counted = written(wheel, text, task.layout)
    total = sum(len(words) for _, words in text)
    print(f"  words written: {counted} of {total} (best not proved)")
    if not draw:
        print(f"  check: {'passes' if counted >= 0.95 * planted else 'FAILS'} (the hidden wheel writes {planted})")


def show_wheel(wheel: Wheel) -> None:
    print("  place: ring 1 | ring 2 | ...")
    for place in range(wheel.places):
        print(f"    {place:>2}: " + " | ".join(f"{''.join(ring[place] or ('-',)):<9}" for ring in wheel.rings))


def show_line(wheel: Wheel, locus: str, words: list[Word], layout: Layout) -> None:
    _, turns = line_written(wheel, words, layout)
    print(f"  {locus}: turns of the held rings {turns}")
    for word in words:
        way = next((way for way in wheel.ways(word) if holds(wheel, way, layout, turns)), None)
        shown = " + ".join(f"{''.join(piece)} (ring {ring + 1})" for ring, piece in way) if way else "not written"
        print(f"    {''.join(word):<12} {shown}")


def fitted(lines: list[Line], task: Task) -> Wheel:
    """
    Find the wheel in three steps: the items, their places under the layout, then both at once.
    """
    offered = candidates(lines, task)
    loose = picked(lines, task.shortened(0.2, task.layout), offered, task.layout)
    print(f"  step 1, items picked, places not yet decided: {loose[1]}", flush=True)
    if not task.layout.held:
        return loose[0]

    items = [sorted(filter(None, ring)) for ring in loose[0].rings]
    arranged = solved(lines, task.shortened(0.55, task.layout), items, None, every=True)
    print(f"  step 2, the same items placed under the layout: {arranged[1]}", flush=True)
    common = commonest(lines, task, OFFERED)
    wider = [sorted(set(found) | set(often)) for found, often in zip(items, common)]
    joint = solved(lines, task.shortened(0.25, task.layout), wider, arranged[0])
    print(f"  step 3, with the {OFFERED} commonest items of each ring on offer: {joint[1]}", flush=True)

    return max((arranged[0], joint[0]), key=lambda wheel: written(wheel, lines, task.layout))


def picked(lines: list[Line], task: Task, items: list[list[Word]], layout: Layout) -> tuple[Wheel, int]:
    """
    Pick at most `places` items for every ring so that the most words are written.

    Places are not decided here. Of the layout only what needs no places is kept: within a line an item of a
    held ring faces a single item of the other ring of its group.
    """
    model = cp_model.CpModel()
    stands = [{item: model.new_bool_var("") for item in ring} for ring in items]
    for ring in stands:
        model.add(sum(ring.values()) <= task.places)

    total = []
    for _, words in lines:
        paired: dict[tuple, cp_model.IntVar] = {}
        for word, count in Counter(words).items():
            options = []
            for way in ways_of(word, task.rings):
                if any(piece not in stands[ring] for ring, piece in way):
                    continue

                used = model.new_bool_var("")
                for ring, piece in way:
                    model.add_implication(used, stands[ring][piece])

                for tie in layout.tied(way):
                    if tie not in paired:
                        paired[tie] = model.new_bool_var("")
                    model.add_implication(used, paired[tie])

                options.append(used)

            if options:
                done = model.new_bool_var("")
                model.add_bool_or(options).only_enforce_if(done)
                total.append(count * done)

        for side in (0, 1):
            facing: dict[tuple, list] = defaultdict(list)
            for tie, pair in paired.items():
                facing[(tie[side], tie[1 - side][0])].append(pair)

            for pairs in facing.values():
                model.add_at_most_one(pairs)

    model.maximize(sum(total))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = task.seconds
    solver.parameters.num_workers = task.workers
    solver.parameters.random_seed = base.SEED % 1000
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return Wheel(tuple((None,) * task.places for _ in items)), 0

    rings = []
    for ring in stands:
        found = [item for item, stand in ring.items() if solver.value(stand)]
        rings.append(tuple(found + [None] * (task.places - len(found))))

    return Wheel(tuple(rings)), int(solver.objective_value)


def solved(
    lines: list[Line], task: Task, items: list[list[Word]], hint: Wheel | None, every: bool = False
) -> tuple[Wheel, int]:
    """
    Place the given items on the rings so that the most words are written (CP-SAT).

    With `every` each given item stands on its ring, so their places are all different.
    """
    places = task.places
    layout = task.layout
    model = cp_model.CpModel()
    spots = [{item: [model.new_bool_var("") for _ in range(places)] for item in ring} for ring in items]
    laid = [base.ring_of(model, ring, places, every) for ring in spots]
    stands = [found[0] for found in laid]
    where = [found[1] for found in laid]
    if every and items[0]:
        model.add(where[0][items[0][0]] == 0)

    known: dict[int, list] = {}
    total = []
    for number, (_, words) in enumerate(lines):
        turns = {ring: model.new_int_var(0, places - 1, "") for ring in layout.turning}
        if number == 0:
            for turn in turns.values():
                model.add(turn == 0)

        mutual: dict[tuple[int, int], cp_model.IntVar] = {}
        under: dict[tuple, list] = {}
        for word, count in Counter(words).items():
            options = []
            for way in ways_of(word, task.rings):
                if any(piece not in stands[ring] for ring, piece in way):
                    continue

                used = model.new_bool_var("")
                for ring, piece in way:
                    model.add_implication(used, stands[ring][piece])

                for (outer, head), (inner, end) in layout.tied(way):
                    if (outer, head, inner) not in under:
                        turn = mutual_turn(model, layout, turns, mutual, outer, inner, places)
                        shifted = base.around(model, where[outer][head], turn, places)
                        under[(outer, head, inner)] = base.switches(model, shifted, places, known)

                    for below, spot in zip(under[(outer, head, inner)], spots[inner][end]):
                        model.add_bool_or([~used, ~below, spot])

                options.append(used)

            if options:
                done = model.new_bool_var("")
                model.add_bool_or(options).only_enforce_if(done)
                total.append(count * done)

    if hint:
        for ring, known_ring in zip(spots, hint.rings):
            base.hinted(model, ring, known_ring)

    model.maximize(sum(total))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = task.seconds
    solver.parameters.num_workers = task.workers
    solver.parameters.random_seed = base.SEED % 1000
    # The tables are large; repeated presolve rounds and symmetry detection cost half a minute and find nothing.
    solver.parameters.max_presolve_iterations = 1
    solver.parameters.symmetry_level = 0
    solver.parameters.cp_model_probing_level = 0
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return hint or Wheel(tuple((None,) * places for _ in items)), 0

    return Wheel(tuple(base.laid(solver, ring, places) for ring in spots)), int(solver.objective_value)


def mutual_turn(model, layout: Layout, turns: dict, mutual: dict, outer: int, inner: int, places: int):
    """
    The turn of the inner ring against the outer one of the same group in this line.
    """
    if outer not in turns:
        return turns[inner]

    if (outer, inner) not in mutual:
        mutual[(outer, inner)] = base.around(model, turns[inner], turns[outer], places)

    return mutual[(outer, inner)]


def ways_of(word: Word, rings: int) -> list[Way]:
    """
    Every way to write a word: cut into one to `rings` pieces, the pieces on rings from the outside inwards.
    """
    found = []
    for count in range(1, min(rings, len(word)) + 1):
        for cuts in combinations(range(1, len(word)), count - 1):
            pieces = [word[start:stop] for start, stop in pairwise((0, *cuts, len(word)))]
            for chosen in combinations(range(rings), count):
                found.append(tuple(zip(chosen, pieces)))

    return found


def candidates(lines: list[Line], task: Task) -> list[list[Word]]:
    served = pieces_served(lines, task.rings)
    return [sorted(item for item, count in ring.items() if count >= task.support) for ring in served]


def commonest(lines: list[Line], task: Task, size: int) -> list[list[Word]]:
    return [[item for item, _ in ring.most_common(size)] for ring in pieces_served(lines, task.rings)]


def pieces_served(lines: list[Line], rings: int) -> list[Counter]:
    served: list[Counter] = [Counter() for _ in range(rings)]
    for _, words in lines:
        for word in words:
            for ring, piece in {step for way in ways_of(word, rings) for step in way}:
                served[ring][piece] += 1

    return served


def written(wheel: Wheel, lines: list[Line], layout: Layout) -> int:
    """
    The reader: the most words the wheel writes when every line sets its held rings as suits it best.
    """
    return sum(line_written(wheel, words, layout)[0] for _, words in lines)


def line_written(wheel: Wheel, words: list[Word], layout: Layout) -> tuple[int, dict[int, int]]:
    ways = [wheel.ways(word) for word in words]
    best = (-1, {})
    for setting in product(range(wheel.places), repeat=len(layout.turning)):
        turns = dict(zip(layout.turning, setting))
        count = sum(any(holds(wheel, way, layout, turns) for way in found) for found in ways)
        if count > best[0]:
            best = (count, turns)

    return best


def holds(wheel: Wheel, way: Way, layout: Layout, turns: dict[int, int]) -> bool:
    for (outer, head), (inner, end) in layout.tied(way):
        facing = (wheel.place[outer][head] - wheel.place[inner][end]) % wheel.places
        if facing != (turns[inner] - turns.get(outer, 0)) % wheel.places:
            return False

    return True


def hidden_wheel(lines: list[Line], task: Task, rng: random.Random) -> Wheel:
    """
    A wheel for the check: words of the text cut at random into as many pieces as rings, the commonest pieces.
    """
    served: list[Counter] = [Counter() for _ in range(task.rings)]
    for _, words in lines:
        for word in words:
            if len(word) >= task.rings:
                cuts = sorted(rng.sample(range(1, len(word)), task.rings - 1))
                for ring, (start, stop) in enumerate(pairwise((0, *cuts, len(word)))):
                    served[ring][word[start:stop]] += 1

    rings = []
    for ring in served:
        items = [item for item, _ in ring.most_common(task.places)]
        rng.shuffle(items)
        rings.append(tuple(items))

    return Wheel(tuple(rings))


def hidden_text(wheel: Wheel, lines: list[Line], layout: Layout, rng: random.Random) -> list[Line]:
    """
    Write lines of the same lengths: held rings are set once a line, the groups turn at random between words.
    """
    rings = len(wheel.rings)
    text = []
    for locus, words in lines:
        set_once = [rng.randrange(wheel.places) for _ in range(rings)]
        row = []
        for _ in words:
            moved = [rng.randrange(wheel.places) for _ in layout.groups]
            thread = rng.randrange(wheel.places)
            taken = range(rings) if rng.random() < 0.6 else sorted(rng.sample(range(rings), rings - 1))
            row.append(
                tuple(
                    unit
                    for ring in taken
                    for unit in wheel.rings[ring][
                        (thread - set_once[ring] - moved[layout.group_of[ring]]) % wheel.places
                    ]
                )
            )

        text.append((locus, row))

    return text


def dealt_with_repeats(lines: list[Line], rng: random.Random) -> list[Line]:
    """
    The different words of each page dealt among its lines; a word repeated in a line travels with its repeats.
    """
    pages: dict[str, list[tuple[Word, int]]] = defaultdict(list)
    for locus, words in lines:
        pages[locus.split(".")[0]].extend(Counter(words).items())

    for bundles in pages.values():
        rng.shuffle(bundles)

    text = []
    for locus, words in lines:
        row = []
        for _ in set(words):
            word, count = pages[locus.split(".")[0]].pop()
            row.extend([word] * count)
        text.append((locus, row))

    return text


def layout_of(name: str) -> Layout:
    groups = tuple(tuple(int(ring) - 1 for ring in group) for group in name.split("|"))
    rings = sorted(ring for group in groups for ring in group)
    if rings != list(range(len(rings))):
        raise ValueError(f"layout {name} must name every ring once, from 1")

    return Layout(name, groups)


def loaded(path: Path):
    spec = importlib.util.spec_from_file_location(path.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    return module


@dataclass(frozen=True)
class Layout:
    name: str
    groups: tuple[tuple[int, ...], ...]

    @staticmethod
    def free(rings: int) -> Layout:
        return Layout("|".join(str(ring + 1) for ring in range(rings)), tuple((ring,) for ring in range(rings)))

    @cached_property
    def group_of(self) -> dict[int, int]:
        return {ring: number for number, group in enumerate(self.groups) for ring in group}

    @cached_property
    def turning(self) -> tuple[int, ...]:
        """
        Rings whose turn against the first ring of their group is set for the line.
        """
        return tuple(ring for group in self.groups for ring in sorted(group)[1:])

    @property
    def held(self) -> bool:
        return bool(self.turning)

    def tied(self, way: Way) -> list[tuple[tuple[int, Word], tuple[int, Word]]]:
        """
        Neighbouring pieces of a way that lie on rings of one group: these must face each other.
        """
        last: dict[int, tuple[int, Word]] = {}
        found = []
        for step in way:
            group = self.group_of[step[0]]
            if group in last:
                found.append((last[group], step))
            last[group] = step

        return found


@dataclass(frozen=True)
class Task:
    places: int
    layout: Layout
    support: int
    seconds: float
    workers: int

    @property
    def rings(self) -> int:
        return len(self.layout.group_of)

    def described(self) -> str:
        return f"{self.rings} rings of {self.places} places, held together for a line: {self.layout.name}"

    def shortened(self, share: float, layout: Layout) -> Task:
        return Task(self.places, layout, self.support, self.seconds * share, self.workers)


@dataclass(frozen=True)
class Wheel:
    rings: tuple[tuple[Word | None, ...], ...]

    @property
    def places(self) -> int:
        return len(self.rings[0])

    @cached_property
    def place(self) -> list[dict[Word, int]]:
        return [{item: place for place, item in enumerate(ring) if item is not None} for ring in self.rings]

    def ways(self, word: Word) -> list[Way]:
        found = ways_of(word, len(self.rings))
        return [way for way in found if all(piece in self.place[ring] for ring, piece in way)]


base = loaded(TWO_RINGS)

if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
