"""
The four rings in the order they are drawn: single signs on rings 2 and 4 as written, rings 1 and 3 unknown.

Question: the wheel of three free rings has one place for the middle of a word, and a word with a gallows by a
bench wants two (run wheel_residue). On f57v the single signs stand on two rings: ring 2 is the row, ring 4 is
single signs but for five words, and both carry the gallows and no bench; rings 1 and 3 mix words and marks.
Does the text want its single signs where the drawing has them, second and fourth from the outside?

Machine: four rings. Ring 2 and ring 4 carry their items as drawn (data/f57v_wheel.json; the signs that are
never written are left out); rings 1 and 3 have as many places as drawn (51 and 31) and their items are picked
by CP-SAT. A word is one item from every ring used, the rings taken in order from the outside inwards; a ring
may be skipped. The writer writes a word from the places under the thread, the reader finds every setting that
writes the word; a word counts when it has exactly one.
Measure: words of the clean prose (f66r, f85r1) with exactly one reading, and the same wheel on the rest of the
B prose (ZL, IT).
Null: the same four rings in each of the 23 other orders, the same solver and the same count.
Check: `plant`: a hidden wheel of one order writes a text; the wheels fitted in every order must put the hidden
order first.
`--blind` fits without every word with a gallows by a bench and reads those words whole (X ch).
Merged: benched gallows and the single stroke are undone as in the table (`cXh` is X + `ch`, `ain` is `aiin`).

Run from the repository root: python3 -B
data/results/2026-12-30_lab_drawn_order/machine.py fit --order 1234
"""

from __future__ import annotations

import sys
import json
import random
import argparse
import importlib.util
from pathlib import Path
from collections import Counter

from ortools.sat.python import cp_model

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
HERE = Path(__file__).resolve().parent
RESIDUE = LAB.parent / "2026-12-30_lab_wheel_residue/machine.py"
DRAWN = LAB / "data/f57v_wheel.json"
WRITTEN_AS_DRAWN = (2, 4)
PLACES = {1: 51, 3: 31}
PRIVATE = 0xE000
PLANTED = 637

Word = tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("fit", "plant"))
    parser.add_argument("--order", default="1234", help="the drawn rings from the outside inwards, 1234 as drawn")
    parser.add_argument("--hidden", default="1234", help="plant: the order of the hidden wheel")
    parser.add_argument("--blind", action="store_true", help="fit without the words with a gallows by a bench")
    parser.add_argument("--support", type=int, default=2, help="least words an item must serve to be a candidate")
    parser.add_argument("--seconds", type=float, default=45.0)
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    order = order_of(args.order)

    if args.command == "fit":
        show_fit(order, args)
    else:
        show_plant(order, args)


def show_fit(order: tuple[int, ...], args: argparse.Namespace) -> None:
    rows = residue.clean_rows()
    lines = residue.fit_lines(rows, "blind" if args.blind else "full")
    text = Counter(word for _, words in lines for word in words)
    print(f"order {shown(order)}{', blind' if args.blind else ''}: {sum(text.values())} clean words", flush=True)
    wheel = fitted(text, order, args)
    check_both_ways(wheel, text)
    show_counts("clean prose", wheel, text)
    for reading in ("zl", "it"):
        rest = Counter(token.word for token in residue.tokens_of(residue.rest_rows(reading)))
        show_counts(f"rest of the B prose ({reading})", wheel, rest)
        if args.blind:
            show_signed(reading, wheel)

    store(order, args.blind, wheel)
    show_wheel(wheel, order)


def show_signed(reading: str, wheel) -> None:
    """
    The words with a gallows by a bench, read whole (X ch) by a wheel that never saw one.
    """
    written = Counter(token.written for token in residue.tokens_of(residue.rest_rows(reading)))
    signed, spelled, ordinary, _ = residue.sorted_out(written)
    through = residue.Operation("beside", residue.standard(wheel), None, None)
    for name, group in (("gallows inside the bench", signed), ("gallows spelled beside", spelled)):
        found = [len(residue.readings(wheel, marked, through)) for marked in group]
        words = sum(written[marked.written] for marked, ways in zip(group, found) if ways)
        total = sum(written[marked.written] for marked in group)
        print(
            f"    {name}: {sum(ways > 0 for ways in found)} of {len(group)} types written whole, "
            f"{sum(ways == 1 for ways in found)} in one way; {words} of {total} words"
        )

    plain = sum(bool(wheel.ways(word)) for word in ordinary)
    print(f"    ordinary types: {plain} of {len(ordinary)} written")


def show_plant(order: tuple[int, ...], args: argparse.Namespace) -> None:
    """
    A hidden wheel of one order writes a text of single readings; a wheel of the asked order is fitted on it.
    """
    hidden = stored(order_of(args.hidden), False)
    rng = random.Random(residue.single.discs.base.SEED)
    text = Counter(residue.single.planted_word(hidden, rng) for _ in range(PLANTED))
    print(
        f"hidden order {shown(order_of(args.hidden))}, fitted order {shown(order)}: {PLANTED} planted words", flush=True
    )
    show_counts("planted text, hidden wheel", hidden, text)
    wheel = fitted(text, order, args)
    check_both_ways(wheel, text)
    show_counts("planted text, wheel found", wheel, text)


def show_counts(name: str, wheel, text: Counter) -> None:
    ways = {word: len(wheel.ways(word)) for word in text}
    total = sum(text.values())
    alone = sum(count for word, count in text.items() if ways[word] == 1)
    done = sum(count for word, count in text.items() if ways[word])
    types = sum(1 for word in text if ways[word] == 1)
    print(
        f"  {name}: one reading {alone} of {total} words ({alone / total:.1%}), written {done}; types {types} of {len(text)}"
    )


def show_wheel(wheel, order: tuple[int, ...]) -> None:
    for ring, items in zip(order, wheel.rings):
        if ring in PLACES:
            found = sorted("".join(item) for item in items if item)
            print(f"  ring {ring} ({len(found)} of {PLACES[ring]} places): {' '.join(found)}")


def check_both_ways(wheel, text: Counter) -> None:
    for word in text:
        for setting in residue.single.read(wheel, word):
            assert residue.single.written(wheel, setting) == word, "what the reader finds must write the word again"


def fitted(text: Counter, order: tuple[int, ...], args: argparse.Namespace):
    """
    Pick the items of the two unknown rings so that the most words have exactly one reading (CP-SAT).
    """
    drawn = drawn_items()
    ways = {word: possible(word, order, drawn) for word in text}
    served: dict[int, Counter] = {position: Counter() for position, ring in enumerate(order) if ring in PLACES}
    for word, found in ways.items():
        for position, piece in {step for way in found for step in way if step[0] in served}:
            served[position][piece] += text[word]

    model = cp_model.CpModel()
    stands = {
        position: {piece: model.new_bool_var("") for piece, count in sorted(ring.items()) if count >= args.support}
        for position, ring in served.items()
    }
    for position, ring in stands.items():
        model.add(sum(ring.values()) <= PLACES[order[position]])

    total = []
    for word, found in ways.items():
        always, sometimes = 0, []
        for way in found:
            free = [step for step in way if step[0] in stands]
            if any(piece not in stands[position] for position, piece in free):
                continue

            items = [stands[position][piece] for position, piece in free]
            if not items:
                always += 1
            elif len(items) == 1:
                sometimes.append(items[0])
            else:
                together = model.new_bool_var("")
                model.add_bool_and(items).only_enforce_if(together)
                model.add_bool_or([~item for item in items] + [together])
                sometimes.append(together)

        if always > 1 or not always + len(sometimes):
            continue

        alone = model.new_bool_var("")
        model.add(sum(sometimes) + always == 1).only_enforce_if(alone)
        total.append(text[word] * alone)

    model.maximize(sum(total))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_workers = args.workers
    solver.parameters.random_seed = residue.single.discs.base.SEED % 1000
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        raise ValueError(f"the solver found no wheel: {solver.status_name(status)}")

    proved = "the best, proved" if status == cp_model.OPTIMAL else f"cannot exceed {int(solver.best_objective_bound)}"
    print(f"  solver: {int(solver.objective_value)} ({proved})", flush=True)
    rings = []
    for position, ring in enumerate(order):
        if position in stands:
            found = [piece for piece, stand in stands[position].items() if solver.value(stand)]
            rings.append(tuple(found + [None] * (PLACES[ring] - len(found))))
        else:
            rings.append(tuple(sorted(drawn[ring])))

    return residue.single.discs.Wheel(tuple(rings))


def possible(word: Word, order: tuple[int, ...], drawn: dict[int, frozenset[Word]]) -> list:
    """
    Every way to cut the word over the rings in order where the pieces on the drawn rings are items drawn there.
    """
    return [
        way
        for way in residue.single.discs.ways_of(word, len(order))
        if all(order[position] in PLACES or piece in drawn[order[position]] for position, piece in way)
    ]


def drawn_items() -> dict[int, frozenset[Word]]:
    """
    The items of rings 2 and 4 as drawn on f57v, without the signs that are never written in the text.
    """
    rings = json.loads(DRAWN.read_text(encoding="utf-8"))["rings"]
    found = {}
    for ring in WRITTEN_AS_DRAWN:
        items = {tuple(item["units"]) for item in rings[str(ring)]}
        found[ring] = frozenset(item for item in items if all(is_written(unit) for unit in item))

    return found


def is_written(unit: str) -> bool:
    return unit != "v" and all(ord(sign) < PRIVATE for sign in unit)


def order_of(name: str) -> tuple[int, ...]:
    order = tuple(int(sign) for sign in name)
    if sorted(order) != [1, 2, 3, 4]:
        raise ValueError(f"an order names each of the rings 1 to 4 once, got {name}")

    return order


def shown(order: tuple[int, ...]) -> str:
    return "".join(str(ring) for ring in order)


def stored_path(order: tuple[int, ...], blind: bool) -> Path:
    return HERE / "wheels" / f"wheel_{shown(order)}{'_blind' if blind else ''}.json"


def store(order: tuple[int, ...], blind: bool, wheel) -> None:
    rings = [[list(item) if item else None for item in ring] for ring in wheel.rings]
    path = stored_path(order, blind)
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps({"order": shown(order), "rings": rings}) + "\n", encoding="utf-8")


def stored(order: tuple[int, ...], blind: bool):
    path = stored_path(order, blind)
    if not path.exists():
        raise ValueError(f"no stored wheel {path.name}: run fit --order {shown(order)} first")

    rings = json.loads(path.read_text(encoding="utf-8"))["rings"]
    return residue.single.discs.Wheel(tuple(tuple(tuple(item) if item else None for item in ring) for ring in rings))


def loaded(path: Path):
    spec = importlib.util.spec_from_file_location(path.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    return module


residue = loaded(RESIDUE)

if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
