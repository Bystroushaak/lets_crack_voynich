"""
Freely turning discs, inscriptions unknown: what is left when every word must have a single reading.

Question: with a disc that turns freely between words the wheel writes almost everything (two rings of 36 write
478 of 637 words, three write 615: runs two_rings and three_discs). The solver gets there with many items of a
single sign, so one word can be cut in several ways, and a reader who has the same wheel cannot tell how the
discs stood. Here every ring is a free disc again (`rings` rings of `places` places, one item on a place, a word
is one to `rings` items under one thread from the outside inwards), but no word of the text may have more than
one reading with the items on the wheel.

Machine: the writer takes a message (for every word the places under the thread, ring by ring) and writes the
words; the reader finds the places again from the words alone. `read(write(x)) == x` is asserted on every
message tried.
Measure: the number of words of the clean prose (f66r, f85r1) the best wheel writes, with and without the
single reading; CP-SAT picks the items, the reader counts again.
Check: a text written by a hidden wheel that has a single reading everywhere must come back.
Unseen text: the wheel found on every other line reads the other lines, and the wheel of the clean prose reads
the rest of the B prose (ZL and IT).
Comparison: the same on Latin of the period folded to 17 letters (`latin`), as many words in the same lines.
Merged: benched gallows and the single stroke are undone as in the table (`cXh` is X + `ch`, `ain` is `aiin`).

Run from the repository root: python3 -B
data/results/2026-12-30_lab_single_reading/machine.py fit --rings 3
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib
import importlib.util
from pathlib import Path
from itertools import product
from itertools import combinations
from collections import Counter

from ortools.sat.python import cp_model

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
THREE_DISCS = LAB.parent / "2026-12-30_lab_three_discs/machine.py"
SHOWN = ("f66r.54", "f66r.68")
MESSAGES = 200
REST = 22504
LATIN = ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt")
LETTERS = "abcdefghijklmnopq"

Word = tuple[str, ...]
Line = tuple[str, list[Word]]
Way = tuple[tuple[int, Word], ...]
Setting = tuple[tuple[int, int], ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("fit", "plant", "unseen", "others", "latin"))
    parser.add_argument("--rings", type=int, default=3)
    parser.add_argument("--places", type=int, default=36)
    parser.add_argument("--support", type=int, default=2, help="least words an item must serve to be a candidate")
    parser.add_argument("--seconds", type=float, default=60.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--many", action="store_true", help="allow several readings of a word (the loose wheel)")
    parser.add_argument("--reading", default="zl", help="others: the transcription of the rest of B, zl or it")
    args = parser.parse_args()

    lines = discs.base.prose(True)
    kind = "several readings allowed" if args.many else "single reading"
    print(f"{args.rings} free rings of {args.places} places, {kind}", flush=True)
    if args.command == "fit":
        show_fit(lines, args)
    elif args.command == "plant":
        show_plant(lines, args)
    elif args.command == "unseen":
        show_unseen(lines, args)
    elif args.command == "others":
        show_others(lines, args)
    else:
        show_latin(lines, args)


def show_fit(lines: list[Line], args: argparse.Namespace) -> None:
    wheel = picked(lines, args)
    show_counts("text", wheel, lines)
    show_round_trip(wheel, lines)
    show_wheel(wheel)
    for locus, words in lines:
        if locus in SHOWN:
            print(f"  {locus}:")
            for word in words:
                print(f"    {''.join(word):<12} {shown(wheel.ways(word))}")


def show_plant(lines: list[Line], args: argparse.Namespace) -> None:
    """
    A hidden wheel with a single reading everywhere writes a text of the same shape; the solver must match it.
    """
    rng = random.Random(discs.base.SEED)
    hidden = picked(lines, args)
    text = [(locus, [planted_word(hidden, rng) for _ in words]) for locus, words in lines]
    show_counts("planted text, hidden wheel", hidden, text)
    found = picked(text, args)
    total, done, single = counts(found, text)
    show_counts("planted text, wheel found", found, text)
    print(f"  check: {'passes' if done >= 0.95 * total and single == done else 'FAILS'}")


def planted_word(wheel, rng: random.Random) -> Word:
    """
    A word of the hidden wheel that the wheel itself reads in a single way.
    """
    while True:
        word = written(wheel, drawn(wheel, rng))
        if len(read(wheel, word)) == 1:
            return word


def show_unseen(lines: list[Line], args: argparse.Namespace) -> None:
    seen = lines[0::2]
    unseen = lines[1::2]
    wheel = picked(seen, args)
    show_counts(f"seen, {len(seen)} lines", wheel, seen)
    show_counts(f"unseen, {len(unseen)} lines", wheel, unseen)


def show_others(lines: list[Line], args: argparse.Namespace) -> None:
    wheel = picked(lines, args)
    show_counts("clean prose", wheel, lines)
    source = discs.base.loaded(discs.base.TABLE_SIZE)
    clean = {locus.split(".")[0] for locus, _ in lines}
    rest = [
        (folio, [source.units_of(word, True) for word in words])
        for folio, words in source.corpus_lines(args.reading)
        if folio not in clean
    ]
    show_counts(f"rest of the B prose ({args.reading}), {len({folio for folio, _ in rest})} leaves", wheel, rest)


def show_latin(lines: list[Line], args: argparse.Namespace) -> None:
    """
    The same question asked of Latin: a wheel from as many words in lines of the same lengths, then the rest.
    """
    words = latin_words()
    start = 0
    shaped = []
    for locus, row in lines:
        shaped.append((locus, words[start : start + len(row)]))
        start += len(row)

    wheel = picked(shaped, args)
    show_counts("Latin, the first words in lines of the same lengths", wheel, shaped)
    show_counts("Latin, the words after them", wheel, [("rest", words[start : start + REST])])


def latin_words() -> list[Word]:
    """
    Latin of the period folded to seventeen letters, as the lab's probes fold it; a word is a run of letters.
    """
    if str(LAB) not in sys.path:
        sys.path.insert(0, str(LAB))

    probes = importlib.import_module("probes")
    found = []
    for name in LATIN:
        for raw in (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower().split():
            word = tuple(LETTERS[probes.FOLD17_MAP[sign]] for sign in raw if sign in probes.FOLD17_MAP)
            if word:
                found.append(word)

    return found


def show_counts(name: str, wheel, lines: list[Line]) -> None:
    total, done, single = counts(wheel, lines)
    whole = sum(all(wheel.ways(word) for word in words) for _, words in lines)
    print(f"  {name}: written {done} of {total}, with a single reading {single}; whole lines {whole} of {len(lines)}")


def show_round_trip(wheel, lines: list[Line]) -> None:
    """
    The writer and the reader both ways: random messages, and the text itself where the wheel writes it.
    """
    rng = random.Random(discs.base.SEED)
    back = 0
    for _ in range(MESSAGES):
        message = [drawn(wheel, rng) for _ in range(8)]
        found = [read(wheel, written(wheel, setting)) for setting in message]
        back += all(len(settings) == 1 and settings[0] == setting for settings, setting in zip(found, message))

    print(f"  random messages of 8 words read back as written: {back} of {MESSAGES}")
    print(f"  strings the wheel can write in more than one way: {collisions(wheel)}")
    for _, words in lines:
        for word in words:
            for setting in read(wheel, word):
                assert written(wheel, setting) == word, "what the reader finds must write the word again"


def show_wheel(wheel) -> None:
    lengths = [Counter(len(item) for item in ring if item) for ring in wheel.rings]
    for number, ring in enumerate(lengths, 1):
        longer = sum(ring.values()) - ring[1] - ring[2]
        print(f"  ring {number}: {sum(ring.values())} items, of one sign {ring[1]}, of two {ring[2]}, longer {longer}")
    print("  place: ring 1 | ring 2 | ...")
    for place in range(wheel.places):
        print(f"    {place:>2}: " + " | ".join(f"{''.join(ring[place] or ('-',)):<9}" for ring in wheel.rings))


def shown(ways: list[Way]) -> str:
    if not ways:
        return "not written"

    return "   or   ".join(" + ".join(f"{''.join(piece)} (ring {ring + 1})" for ring, piece in way) for way in ways)


def picked(lines: list[Line], args: argparse.Namespace):
    """
    Pick at most `places` items for every ring so that the most words are written (CP-SAT).

    Unless `many` is set, no word of the text may be writable in two ways with the items picked.
    """
    offered = candidates(lines, args.rings, args.support)
    model = cp_model.CpModel()
    stands = [{item: model.new_bool_var("") for item in ring} for ring in offered]
    for ring in stands:
        model.add(sum(ring.values()) <= args.places)

    total = []
    for word, count in Counter(word for _, words in lines for word in words).items():
        possible = []
        for way in discs.ways_of(word, args.rings):
            if any(piece not in stands[ring] for ring, piece in way):
                continue

            items = [stands[ring][piece] for ring, piece in way]
            if len(items) == 1:
                possible.append(items[0])
                continue

            together = model.new_bool_var("")
            model.add_bool_and(items).only_enforce_if(together)
            model.add_bool_or([~item for item in items] + [together])
            possible.append(together)

        if not possible:
            continue

        if args.many:
            done = model.new_bool_var("")
            model.add_bool_or(possible).only_enforce_if(done)
            total.append(count * done)
        else:
            model.add_at_most_one(possible)
            total.append(count * sum(possible))

    model.maximize(sum(total))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_workers = args.workers
    solver.parameters.random_seed = discs.base.SEED % 1000
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        raise ValueError(f"the solver found no wheel: {solver.status_name(status)}")

    proved = "the best, proved" if status == cp_model.OPTIMAL else f"cannot exceed {int(solver.best_objective_bound)}"
    print(f"  solver: {int(solver.objective_value)} ({proved})", flush=True)
    rings = []
    for ring in stands:
        found = [item for item, stand in ring.items() if solver.value(stand)]
        rings.append(tuple(found + [None] * (args.places - len(found))))

    return discs.Wheel(tuple(rings))


def candidates(lines: list[Line], rings: int, support: int) -> list[list[Word]]:
    served = discs.pieces_served(lines, rings)
    return [sorted(item for item, count in ring.items() if count >= support) for ring in served]


def counts(wheel, lines: list[Line]) -> tuple[int, int, int]:
    """
    Words of the lines, how many the wheel writes, and how many of those it writes in a single way.
    """
    found = [len(wheel.ways(word)) for _, words in lines for word in words]
    return len(found), sum(ways > 0 for ways in found), sum(ways == 1 for ways in found)


def written(wheel, setting: Setting) -> Word:
    """
    The writer: the items lying on the given places of the given rings, from the outside inwards.
    """
    return tuple(unit for ring, place in setting for unit in wheel.rings[ring][place])


def read(wheel, word: Word) -> list[Setting]:
    """
    The reader: every setting that writes the word; one of them means the reader knows how the discs stood.
    """
    return [tuple((ring, wheel.place[ring][piece]) for ring, piece in way) for way in wheel.ways(word)]


def drawn(wheel, rng: random.Random) -> Setting:
    """
    A random message for one word: one to all rings, a random item on each.
    """
    rings = len(wheel.rings)
    taken = sorted(rng.sample(range(rings), rng.randint(1, rings)))
    return tuple((ring, rng.choice(sorted(wheel.place[ring].values()))) for ring in taken)


def collisions(wheel) -> int:
    """
    Strings the wheel can write in more than one way, over everything it can write.
    """
    rings = len(wheel.rings)
    seen: Counter = Counter()
    for count in range(1, rings + 1):
        for taken in combinations(range(rings), count):
            for items in product(*(sorted(wheel.place[ring]) for ring in taken)):
                seen[tuple(unit for item in items for unit in item)] += 1

    return sum(1 for ways in seen.values() if ways > 1)


def loaded(path: Path):
    spec = importlib.util.spec_from_file_location(path.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    return module


discs = loaded(THREE_DISCS)

if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
