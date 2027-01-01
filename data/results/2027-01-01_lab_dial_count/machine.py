"""
The drawn wheel f57v, a dial on a sign of the row: does the sign say, by its rank in its group, how many signs to copy?

Question: the unwritten marks cut the row of ring 2 into groups of written signs: `o l d r` | `v` | `x k m f` |
`169v` | `t s` | `170` `171` | `y e` | `172`. A disc is turned until its dial lies on a sign of the row (that sign is
the letter) and the same sign says after which sign of the item under the knife the hand cuts: its rank in its group
(`o` 1, `l` 2, `d` 3, `r` 4; `x` 1, `k` 2, `m` 3, `f` 4; `t` 1, `s` 2; `y` 1, `e` 2). Nothing is counted in the head
and nothing stands on an angle inside an item. RemoteFox's idea is "something tells you how many signs to take" (18
and 19 Nov 2026, main repo, loupani_obalky.md L37); that the row sign's rank is that something is the thesis of
fable_astrolab, not his.

Machine (DialCount): inscriptions, angles and marks are constants of the drawn f57v read through box.wheel; layout
12|3|4 and the dial (the bare `v` of the disc's ring) as in the run dial_table. A step: disc 3 or 4 is set with its
dial on one of the 68 signs of the row; the letter is the sign (place % 17); the disc's one knife (a mark of the disc
over ring 1, or a mark of rings 1 and 2 over the ring of the disc: the knives of dial_table) shows an item; the piece
copied is cut out of that item by the count of the sign, wherever in the item the line lies. A word is one to three
steps, the discs taking turns. The program of the hand is (knife of disc 3, knife of disc 4, which disc begins):
every one is tried, nothing is left to a solver's time limit. An unwritten mark under the dial is no step.
Measure: word tokens that read back in exactly one way (one run of letters with its cuts; the reader finds the item
and the count from the piece, and from them the sign), at the best program of the hand.
Axes (all without free parameters; 2 x 2 x 3 x 2 = 24 variants, every one a look):
  x      `x` a written sign (groups of 4, 4, 2, 2) or an unwritten mark (4, 3, 2, 2);
  order  the count is the rank from the start of the group, or the distance to its end;
  what   head: the counted end of the item is copied; tail: the item without it; mixed: a head from ring 1 and a tail
         from the turning ring (the shape `qok|ar` + `ot|eeody`);
  side   counted from the left (head = first n, tail = without the first n) or from the right (tail = last n, head =
         without the last n).
The theory's own variant, named before the run: x written, rank, mixed, left.
Nulls, the same code:
  counts  the same counts dealt among the written signs of the row (200 deals), every deal with its own best
          program: the judge;
  groups  (added after the first fit, to read its one lead) the counts of every group dealt inside the group: a
          group keeps its counts 1 to its size and neighbouring signs keep different counts, only the order goes;
  ceiling the best assignment of any counts 1 to 4 to the written signs (CP-SAT; found and bound both given);
  wheels  the drawn counts on wheels with the items of rings 1, 3 and 4 dealt among places of items of the same
          length (box.wheel.dealt_items, matched), for comparison only: it judges the inscriptions, not the row.
Check: `plant` replaces a share of the words of the real lines by words this machine writes with the drawn counts
and hidden knives, each read back in one way; the drawn counts must then stand above the dealt ones (at most 1 % of
the deals as high) at the shares 1.0 and 0.5, or the result is "not evaluable". The shares 0.25 and 0.1 only show
where the measure stops seeing. Both ways: what the reader finds the writer writes again.
Expected before the run (written 1 Jan 2027 before the first run on the text): few words are written at all (the
wheel has no `edy` and no bench with a gallows), under a tenth of the clean prose in most variants. The drawn counts
stay inside the range of the dealt ones; I351 to I353 found nothing that sets the count and three machines of this
family came out "drawn = dealt". Threshold: the theory stands only if, in its own variant, at most 2 of 200 deals
are as high as the drawn counts on the clean prose and on the rest of the B prose in both ZL and IT. Of the 24
variants one or two may reach 5 % on one text by chance: a variant counts only if it does so on all three texts, and
one good variant of 24 is not a finding.
Merged: `ch`, `sh` and the family of `a` (`aiin`, `ain`, `ar`, `al`, `am`, `air`, `aiir`) are one sign each, in the
words and in the items (box.wheel.cut, UNIT); a gallows inside a bench is read as the gallows and the bench
(`--bench undone`, the forced cell gallows-into-bench-after-bench). The rest of the B prose is read as the lab's
data give it (rare `g`, `j`, `u` of ZL are left).

Run from the repository root: python3 -B data/results/2027-01-01_lab_dial_count/machine.py anchor
"""

from __future__ import annotations

import sys
import random
import argparse
import functools
import statistics
import importlib.util
import multiprocessing
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from ortools.sat.python import cp_model

from box.wheel import cut
from box.wheel import knife
from box.wheel import dialing

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
DIAL_TABLE = LAB.parent / "2026-12-31_lab_dial_table/machine.py"
UNWRITTEN = ("v", "@169;v", "@170;", "@171;", "@172;")
X = "x"
X_WRITTEN = "x written"
X_MARK = "x mark"
RANK = "rank"
TO_END = "to end"
HEAD = "head"
TAIL = "tail"
MIXED = "mixed"
LEFT = "left"
RIGHT = "right"
KIND = {(HEAD, LEFT): "first", (TAIL, LEFT): "dropfirst", (HEAD, RIGHT): "droplast", (TAIL, RIGHT): "last"}
MOST_COUNT = 4
MOST_STEPS = 3
STEP_SHARES = ((1, 0.2), (2, 0.5), (3, 0.3))
STRENGTHS = (1.0, 0.5, 0.25, 0.1)
ANCHORS = ("f66r.54", "f66r.51", "f85r1.3")
PAIR = ("qokeeody", "qokeody")
HEAD_RINGS = (1,)
TAIL_RINGS = (3, 4)
CLEAN = "clean"
REST_ZL = "rest zl"
REST_IT = "rest it"
BLOCK = 3000
LEAST_LETTERS = 5
LEAST_WORDS = 20
TRIES = 400
SHOWN = 3
WORDS_SHOWN = 30
ANYWHERE = "anywhere"
IN_GROUPS = "inside groups"
DEALS = (ANYWHERE, IN_GROUPS)

Word = tuple[str, ...]
Counts = tuple[int, ...]
Step = tuple[int, int]
Reading = tuple[Step, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("anchor", "fit", "words", "ceiling", "wheels", "plant"))
    parser.add_argument("--deal", default=ANYWHERE, choices=DEALS, help="where the counts of a deal may land")
    parser.add_argument("--shapes", nargs="*", default=[shape.name for shape in SHAPES], help="shapes to fit")
    parser.add_argument("--variant", default=PRIMARY.name, help="the variant shown by `words`")
    parser.add_argument("--nearest", action="store_true", help="a line in a gap takes the nearer item (dialing)")
    parser.add_argument("--bench", default="undone", choices=("undone", "kept"))
    parser.add_argument("--only-clean", action="store_true", help="fit the clean prose only, not the rest of B")
    parser.add_argument("--deals", type=int, default=200)
    parser.add_argument("--wheels", type=int, default=20, help="how many wheels with dealt items")
    parser.add_argument("--plants", type=int, default=2, help="hidden programs per variant")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--seconds", type=float, default=20.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--processes", type=int, default=2)
    args = parser.parse_args()

    commands = {
        "anchor": show_anchor,
        "fit": show_fit,
        "words": show_words,
        "ceiling": show_ceiling,
        "wheels": show_wheels,
        "plant": show_plant,
    }
    commands[args.command](args)


def show_anchor(args: argparse.Namespace) -> None:
    """The place in the text: what counts and what signs of the row the theory's own variant needs, word by word."""
    dial = Dial.cut_out(args.nearest)
    rows = clean_rows(args.bench)
    counts = drawn_counts(PRIMARY.x, PRIMARY.order)
    print(f"== anchor: {PRIMARY.name}, nearest {args.nearest}, bench {args.bench}")
    print(f"row {' '.join(row_signs())}")
    for variant in VARIANTS[:: len(SHAPES)]:
        print(f"  counts {variant.x}, {variant.order}: {shown_counts(drawn_counts(variant.x, variant.order))}")

    print("what the shape needs, whatever the knives (head of an item of ring 1, tail of an item of ring 3 or 4):")
    found = catalogue(PRIMARY.shape)
    for place in ANCHORS:
        print(f"  {place}:")
        for word in next(words for name, words in rows if name == place):
            print(f"    {''.join(word):10} {shown_needs(word, found, counts)}")

    offers = Offers.of(dial, PRIMARY.shape, Counter(word for _, words in rows for word in words))
    score, program = best(offers.scores(counts))
    hand = Hand(dial, PRIMARY.shape, program, counts)
    print(f"the best program of the hand on the clean prose ({score} words in one way): {hand.describe()}")
    show_lines(hand, rows)

    pair = Counter(units_of(word, args.bench) for word in PAIR)
    print(f"programs of the hand that write both {' and '.join(PAIR)} ({ANCHORS[0]}), of {programs_of(dial)} programs:")
    for variant in VARIANTS:
        able = Offers.of(dial, variant.shape, pair)
        writers = able.writers(drawn_counts(variant.x, variant.order))
        dealt = sum(1 for deal in deals_of(variant.x, args.deals, args.seed) if able.writers(deal))
        print(
            f"  {variant.name:36} drawn counts {len(writers):3d} programs; deals with such a program {dealt} of {args.deals}"
        )
        if variant != PRIMARY or not writers:
            continue

        matrices = offers.scores(counts)
        program = max(writers, key=lambda one: one.score_in(matrices))
        hand = Hand(dial, PRIMARY.shape, program, counts)
        print(
            f"    the best of them on the clean prose ({program.score_in(matrices)} words in one way): {hand.describe()}"
        )
        show_lines(hand, rows)


def show_lines(hand: Hand, rows: list[tuple[str, list[Word]]]) -> None:
    for place in ANCHORS:
        print(f"  {place}:")
        for word in next(words for name, words in rows if name == place):
            print(f"    {''.join(word):10} {shown_readings(hand, word)}")


def programs_of(dial: Dial) -> int:
    return len(DISCS) * len(dial.knives[DISCS[0]]) * len(dial.knives[DISCS[1]])


def show_fit(args: argparse.Namespace) -> None:
    jobs = [
        FitJob(shape, args.nearest, args.bench, args.only_clean, args.deals, args.seed, args.deal)
        for shape in SHAPES
        if shape.name in args.shapes
    ]
    print(f"== fit: drawn counts against {args.deals} deals of the same counts, dealt {args.deal}")
    print(f"nearest {args.nearest}, bench {args.bench}, seed {args.seed}; every number is the best program of the hand")
    print("refit: the program fitted on that text; carried: the program fitted on the clean prose, read on that text")
    lines = [line for found in in_processes(fit_shape, jobs, args.processes) for line in found]
    for line in lines:
        print(line.shown())

    texts = sorted({line.text for line in lines if line.way == "refit"})
    for most in (2, 10):
        good = [
            name
            for name in sorted({line.variant for line in lines})
            if all(line.against.as_high <= most for line in lines if line.variant == name and line.way == "refit")
        ]
        print(
            f"variants with at most {most} of {args.deals} deals as high on every text ({', '.join(texts)}): {len(good)} of {len({line.variant for line in lines})}{': ' + '; '.join(good) if good else ''}"
        )


def show_words(args: argparse.Namespace) -> None:
    """What the best program of the hand writes under one variant: the words read back in one way, most frequent first."""
    variant = next(one for one in VARIANTS if one.name == args.variant)
    dial = Dial.cut_out(args.nearest)
    words = loaded_texts(args.bench, True)[CLEAN]
    counts = drawn_counts(variant.x, variant.order)
    score, program = best(Offers.of(dial, variant.shape, words).scores(counts))
    hand = Hand(dial, variant.shape, program, counts)
    print(f"== words: {variant.name}, nearest {args.nearest}, bench {args.bench}; counts {shown_counts(counts)}")
    print(f"the best program on the clean prose ({score} words in one way): {hand.describe()}")
    for disc in DISCS:
        offered = {
            row_signs()[letter]: sorted({"".join(hand.piece_at(disc, place)) for place in places})
            for letter, places in sorted(hand.places[disc].items())
        }
        print(f"  disc {disc}: " + "; ".join(f"{sign} {' '.join(pieces)}" for sign, pieces in offered.items()))
    alone = [(tokens, word) for word, tokens in words.items() if len(hand.readings(word)) == 1]
    for tokens, word in sorted(alone, reverse=True)[:WORDS_SHOWN]:
        print(f"  {tokens:3d} {''.join(word):10} {shown_readings(hand, word)}")


def fit_shape(job: FitJob) -> list[Line]:
    """One shape of piece: both groupings and both orders of the count against the dealt counts, on every text."""
    dial = Dial.cut_out(job.nearest)
    texts = loaded_texts(job.bench, job.only_clean)
    offers = {name: Offers.of(dial, job.shape, counts) for name, counts in texts.items()}
    lines = []
    for x in XS:
        dealt = [fitted(offers, counts) for counts in deals_of(x, job.deals, job.seed, job.deal)]
        for order in ORDERS:
            variant = Variant(job.shape, x, order)
            counts = drawn_counts(x, order)
            drawn = fitted(offers, counts)
            hand = Hand(dial, job.shape, drawn[CLEAN, "program"], counts)
            runs = check_both_ways(hand, texts[CLEAN], random.Random(job.seed))
            for key in drawn:
                if key[1] == "program":
                    continue
                note = f"{hand.describe()}; {runs}" if key == (CLEAN, "refit") else ""
                against = Against(drawn[key], tuple(one[key] for one in dealt))
                lines.append(Line(variant.name, key[0], key[1], sum(texts[key[0]].values()), against, note))
    return lines


def fitted(offers: dict[str, Offers], counts: Counts) -> dict[tuple[str, str], object]:
    """Per text the best program's number under the counts, and the clean prose's best program carried to the rest."""
    found: dict[tuple[str, str], object] = {}
    program = None
    for name, offer in offers.items():
        matrices = offer.scores(counts)
        score, own = best(matrices)
        found[name, "refit"] = score
        if name == CLEAN:
            program = own
            found[name, "program"] = own
        else:
            found[name, "carried"] = program.score_in(matrices)
    return found


def show_ceiling(args: argparse.Namespace) -> None:
    dial = Dial.cut_out(args.nearest)
    words = loaded_texts(args.bench, True)[CLEAN]
    print(f"== ceiling: the best assignment of any counts 1 to {MOST_COUNT} to the written signs (CP-SAT), clean prose")
    print(f"nearest {args.nearest}, bench {args.bench}, {args.seconds:.0f} s and {args.workers} workers a model")
    for shape in SHAPES:
        offers = Offers.of(dial, shape, words)
        for x in XS:
            drawn = {order: best(offers.scores(drawn_counts(x, order))) for order in ORDERS}
            hint = max(ORDERS, key=lambda order: drawn[order][0])
            top = ceiling(offers, drawn_counts(x, hint), drawn[hint][1], args)
            print(
                f"  {shape.name:12} {x:10} drawn {drawn[RANK][0]:3d} (rank) {drawn[TO_END][0]:3d} (to end); found {top.found:3d}, bound {top.bound:.0f} ({top.status}); counts {shown_counts(top.counts)}"
            )


def ceiling(offers: Offers, hint: Counts, hinted: Program, args: argparse.Namespace) -> Ceiling:
    """
    The assignment of counts to the written signs (those with a count in `hint`) and the program of the hand that
    let most words read back in one way: a word is alone when one of its cuts has every piece offered by one letter
    and every other cut has a piece no letter offers.
    """
    written = [sign for sign, count in enumerate(hint) if count]
    model = cp_model.CpModel()
    count_is = {(sign, count): model.new_bool_var(f"count_{sign}_{count}") for sign in written for count in COUNTS}
    knife_is = {
        (disc, index): model.new_bool_var(f"knife_{disc}_{index}")
        for disc in DISCS
        for index in range(len(offers.holds[disc]))
    }
    begins_with_3 = model.new_bool_var("first")
    for sign in written:
        model.add_exactly_one(count_is[sign, count] for count in COUNTS)
        model.add_hint(count_is[sign, hint[sign]], 1)
    for disc in DISCS:
        model.add_exactly_one(variable for (of, _), variable in knife_is.items() if of == disc)
        model.add_hint(knife_is[disc, hinted.knife(disc)], 1)
    model.add_hint(begins_with_3, hinted.first == DISCS[0])

    offered: dict[tuple[int, int], list[cp_model.IntVar]] = defaultdict(list)
    for disc in DISCS:
        for index, sign, count, piece in zip(*np.nonzero(offers.holds[disc][..., :-1])):
            if (int(sign), int(count) + 1) not in count_is:
                continue
            both = model.new_bool_var(f"both_{disc}_{index}_{sign}_{count}")
            model.add_implication(both, knife_is[disc, int(index)])
            model.add_implication(both, count_is[int(sign), int(count) + 1])
            model.add_bool_or([both, ~knife_is[disc, int(index)], ~count_is[int(sign), int(count) + 1]])
            offered[disc, int(piece)].append(both)

    none = {}
    one = {}
    for key, cells in offered.items():
        none[key] = model.new_bool_var(f"none_{len(none)}")
        one[key] = model.new_bool_var(f"one_{len(one)}")
        model.add(sum(cells) == 0).only_enforce_if(none[key])
        model.add(sum(cells) == 1).only_enforce_if(one[key])

    alone = []
    for first, rows in offers.splits.items():
        begins = begins_with_3 if first == DISCS[0] else ~begins_with_3
        for word, cuts in rows.by_word(first).items():
            usable = [pieces for pieces in cuts if all(key in offered for key in pieces)]
            if not usable:
                continue
            whole = [model.new_bool_var(f"cut_{len(alone)}_{index}") for index in range(len(usable))]
            here = model.new_bool_var(f"alone_{len(alone)}")
            model.add_implication(here, begins)
            model.add(sum(whole) == 1).only_enforce_if(here)
            for variable, pieces in zip(whole, usable):
                for key in pieces:
                    model.add_implication(variable, one[key])
                model.add_bool_or([~here, variable, *(none[key] for key in pieces)])
            alone.append((rows.tokens_of[word], here))

    model.maximize(sum(tokens * variable for tokens, variable in alone))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_workers = args.workers
    solver.parameters.random_seed = args.seed
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        raise ValueError(f"the solver found no assignment: {solver.status_name(status)}")

    counts = tuple(
        next(count for count in COUNTS if solver.value(count_is[sign, count])) if sign in written else 0
        for sign in range(SIGNS)
    )
    program = Program(
        DISCS[0] if solver.value(begins_with_3) else DISCS[1],
        tuple(
            next(index for (of, index), variable in knife_is.items() if of == disc and solver.value(variable))
            for disc in DISCS
        ),
    )
    found = program.score_in(offers.scores(counts))
    if found < round(solver.objective_value):
        raise ValueError(f"the solver's {solver.objective_value:.0f} words are only {found} by the reader")

    return Ceiling(found, solver.best_objective_bound, solver.status_name(status), counts, program)


def show_wheels(args: argparse.Namespace) -> None:
    names = ["drawn", *(f"matched.{seed}" for seed in range(1, args.wheels + 1))]
    jobs = [WheelJob(name, args.nearest, args.bench, args.only_clean) for name in names]
    found = in_processes(one_wheel, jobs, args.processes)
    print(f"== wheels: the drawn counts on the drawn wheel and on {args.wheels} wheels with items dealt (matched)")
    print(f"nearest {args.nearest}, bench {args.bench}; every number is the best program of the hand on that wheel")
    for variant in VARIANTS:
        for text in found[0][variant.name]:
            against = Against(found[0][variant.name][text], tuple(wheel[variant.name][text] for wheel in found[1:]))
            print(f"  {variant.name:36} {text:8} {against.shown('wheels')}")


def one_wheel(job: WheelJob) -> dict[str, dict[str, int]]:
    """The drawn counts of every variant at their best program on one wheel; a dealt wheel wants a process of its own."""
    dial_table().installed(job.wheel)
    dial = Dial.cut_out(job.nearest)
    texts = loaded_texts(job.bench, job.only_clean)
    found: dict[str, dict[str, int]] = {}
    for shape in SHAPES:
        offers = {name: Offers.of(dial, shape, counts) for name, counts in texts.items()}
        for x in XS:
            for order in ORDERS:
                counts = drawn_counts(x, order)
                found[Variant(shape, x, order).name] = {
                    name: best(offer.scores(counts))[0] for name, offer in offers.items()
                }
    return found


def show_plant(args: argparse.Namespace) -> None:
    jobs = [PlantJob(variant, args.nearest, args.bench, args.deals, args.plants, args.seed) for variant in VARIANTS]
    print("== plant: words of this machine (drawn counts, hidden knives) put into the real lines of the clean prose")
    print(f"nearest {args.nearest}, bench {args.bench}; drawn counts against {args.deals} deals, best program each")
    for lines in in_processes(planted_variant, jobs, args.processes):
        for line in lines:
            print(line)


def planted_variant(job: PlantJob) -> list[str]:
    dial = Dial.cut_out(job.nearest)
    rows = clean_rows(job.bench)
    counts = drawn_counts(job.variant.x, job.variant.order)
    dealt = deals_of(job.variant.x, job.deals, job.seed)
    lines = []
    for plant in range(job.plants):
        rng = random.Random(f"{job.variant.name}.{job.seed}.{plant}")
        hidden = hidden_hand(dial, job.variant.shape, counts, rng)
        for strength in STRENGTHS:
            words, put = planted_words(rows, hidden, strength, rng)
            offers = Offers.of(dial, job.variant.shape, words)
            score, found = best(offers.scores(counts))
            against = Against(score, tuple(best(offers.scores(deal))[0] for deal in dealt))
            same = "the hidden program" if found == hidden.program else "another program"
            verdict = "seen" if against.as_high <= job.deals // 100 else "NOT seen"
            lines.append(
                f"  {job.variant.name:36} plant {plant} strength {strength:.2f}: {put:3d} words put; {against.shown('deals')}; {same}; {verdict}"
            )
    return lines


def hidden_hand(dial: Dial, shape: Shape, counts: Counts, rng: random.Random) -> Hand:
    """
    A program drawn at random that gives the hand something to write: on each disc at least LEAST_LETTERS letters
    with a piece, and at least LEAST_WORDS different words read back in one way among TRIES random messages.

    Raises:
        ValueError: No such program among TRIES draws.
    """
    for _ in range(TRIES):
        program = Program(rng.choice(DISCS), tuple(rng.randrange(len(dial.knives[disc])) for disc in DISCS))
        hand = Hand(dial, shape, program, counts)
        if any(len(hand.places[disc]) < LEAST_LETTERS for disc in DISCS):
            continue

        words = {hand.written(hand.random_setting(rng)) for _ in range(TRIES)}
        if sum(1 for word in words if len(hand.readings(word)) == 1) >= LEAST_WORDS:
            return hand

    raise ValueError(f"no program of the shape {shape.name} writes {LEAST_WORDS} words that read back in one way")


def planted_words(
    rows: list[tuple[str, list[Word]]], hidden: Hand, strength: float, rng: random.Random
) -> tuple[Counter, int]:
    """The words of the real lines, a share of them replaced by words the hidden hand writes and reads in one way."""
    words: Counter = Counter()
    put = 0
    for _, line in rows:
        for word in line:
            if rng.random() < strength:
                word = hidden.random_word(rng)
                put += 1
            words[word] += 1
    return words, put


def check_both_ways(hand: Hand, words: Counter, rng: random.Random) -> str:
    """
    What the reader finds the writer must write again, and what the writer writes the reader must find; the number
    of words alone by their runs of letters beside the number alone by their cuts (the measure).
    """
    by_letters = 0
    for word, tokens in words.items():
        found = hand.readings(word)
        by_letters += tokens * (len(found) == 1)
        for reading in found:
            assert any(hand.written(setting) == word for setting in hand.settings_of(word, reading)), word

    back = 0
    tried = 200 if all(hand.places[disc] for disc in DISCS) else 0
    for _ in range(tried):
        setting = hand.random_setting(rng)
        word = hand.written(setting)
        found = hand.readings(word)
        assert tuple((disc, place % SIGNS) for disc, place in setting) in found, (setting, word)
        back += len(found) == 1
    return f"both ways held, {back} of {tried} random messages read back in one way; alone by letters {by_letters}"


def catalogue(shape: Shape) -> dict[Word, list[Source]]:
    """Every piece the shape can cut out of an item, with the item and the count that gives it (no knife, no angle)."""
    found: dict[Word, list[Source]] = defaultdict(list)
    for what, rings in ((HEAD, HEAD_RINGS), (TAIL, TAIL_RINGS)):
        for ring in rings:
            for item in sorted({tuple(atom.text for atom in atoms) for atoms in cut.ring_atoms(ring, cut.UNIT)}):
                for count in COUNTS:
                    piece = dialing.counted(item, f"{KIND[what, shape.side]}{count}")
                    if piece:
                        found[piece].append(Source(ring, "".join(item), what, count))
    return found


def shown_needs(word: Word, found: dict[Word, list[Source]], counts: Counts) -> str:
    signs = {
        count: " ".join(sign for sign, own in zip(row_signs(), counts) if own == count) or "no sign" for count in COUNTS
    }
    cuts = [split for split in dial_table().splits_of(word, MOST_STEPS) if all(piece in found for piece in split)]
    if not cuts:
        return "no cut into at most three such pieces"

    fewest = min(len(split) for split in cuts)
    shown = []
    for split in [split for split in cuts if len(split) == fewest][:SHOWN]:
        parts = []
        for piece in split:
            source = found[piece][0]
            needed = sorted({one.count for one in found[piece]})
            others = len({(one.ring, one.item) for one in found[piece]}) - 1
            more = f" and {others} more" if others else ""
            parts.append(
                f"{''.join(piece)} ({source.what} of {source.item} r{source.ring}{more}; count {'/'.join(map(str, needed))}: {' | '.join(signs[count] for count in needed)})"
            )
        shown.append(" + ".join(parts))
    return "  or  ".join(shown)


def shown_readings(hand: Hand, word: Word) -> str:
    found = hand.readings(word)
    if not found:
        return "not written"

    shown = []
    for reading in found[:SHOWN]:
        setting = hand.settings_of(word, reading)[0]
        steps = [
            f"disc {disc} on {row_signs()[place % SIGNS]} (copy {place // SIGNS + 1}, count {hand.counts[place % SIGNS]}): {''.join(hand.piece_at(disc, place))} of {''.join(hand.item_at(disc, place))}"
            for disc, place in setting
        ]
        shown.append("  ".join(steps))
    return f"{len(found)} reading{'s' * (len(found) > 1)}: " + "  or  ".join(shown)


def shown_counts(counts: Counts) -> str:
    return " ".join(f"{sign}{count}" if count else f"({sign})" for sign, count in zip(row_signs(), counts))


def best(matrices: dict[int, np.ndarray]) -> tuple[int, Program]:
    """The highest number over every program of the hand, and the first program that reaches it."""
    found = None
    for first, matrix in matrices.items():
        ahead, behind = np.unravel_index(int(matrix.argmax()), matrix.shape)
        score = int(matrix[ahead, behind])
        if found is None or score > found[0]:
            knives = (int(ahead), int(behind)) if first == DISCS[0] else (int(behind), int(ahead))
            found = (score, Program(first, knives))
    return found


def drawn_counts(x: str, order: str) -> Counts:
    """
    The count of every sign of the row as the drawing gives it: its rank in its group of written signs between two
    unwritten marks (or its distance to the end of the group); 0 for an unwritten mark.
    """
    counts = [0] * SIGNS
    for group in groups_of(x):
        for rank, member in enumerate(group, 1):
            counts[member] = rank if order == RANK else len(group) - rank + 1
    return tuple(counts)


def groups_of(x: str) -> list[list[int]]:
    """The groups of written signs of the row between two unwritten marks, as places of the row."""
    marks = {*UNWRITTEN, *((X,) if x == X_MARK else ())}
    groups: list[list[int]] = [[]]
    for index, sign in enumerate(row_signs()):
        if sign in marks:
            groups.append([])
        else:
            groups[-1].append(index)
    return [group for group in groups if group]


def deals_of(x: str, deals: int, seed: int, deal: str = "anywhere") -> list[Counts]:
    """
    The drawn counts dealt among the written signs of the row: the same counts, each on another sign of the row
    (anywhere) or of its own group (inside groups).
    """
    rng = random.Random(f"{seed}.{x}.{deal}" if deal != ANYWHERE else f"{seed}.{x}")
    drawn = drawn_counts(x, RANK)
    groups = groups_of(x)
    pools = groups if deal == IN_GROUPS else [[sign for group in groups for sign in group]]
    found = []
    for _ in range(deals):
        dealt = [0] * SIGNS
        for pool in pools:
            for sign, count in zip(pool, rng.sample([drawn[sign] for sign in pool], len(pool))):
                dealt[sign] = count
        found.append(tuple(dealt))
    return found


@functools.cache
def row_signs() -> tuple[str, ...]:
    return tuple(atom.text for atoms in cut.ring_atoms(dialing.ROW, cut.SIGN) for atom in atoms)[:SIGNS]


def loaded_texts(bench: str, only_clean: bool) -> dict[str, Counter]:
    texts = {CLEAN: Counter(word for _, words in clean_rows(bench) for word in words)}
    if not only_clean:
        for name, reading in ((REST_ZL, "zl"), (REST_IT, "it")):
            rows = dial_table().residue().rest_rows(reading)
            texts[name] = Counter(units_of(word, bench) for row in rows for word in row.raw)
    return texts


def clean_rows(bench: str) -> list[tuple[str, list[Word]]]:
    return [(row.place, [units_of(word, bench) for word in row.raw]) for row in dial_table().residue().clean_rows()]


def units_of(word: str, bench: str) -> Word:
    """The word as units of the canon (`ch`, `sh`, the family of `a` one each); a gallows inside a bench undone."""
    residue = dial_table().residue()
    units = tuple(residue.source.UNIT.findall(word))
    return residue.undone(units) if bench == "undone" else units


def in_processes(work, jobs: list, processes: int) -> list:
    """Every job in a process of its own (a dealt wheel is installed once per process), `processes` at a time."""
    context = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(max_workers=processes, mp_context=context, max_tasks_per_child=1) as pool:
        return list(pool.map(work, jobs))


def dial_table():
    if "dial_table" not in sys.modules:
        spec = importlib.util.spec_from_file_location("dial_table", DIAL_TABLE)
        module = importlib.util.module_from_spec(spec)
        sys.modules["dial_table"] = module
        spec.loader.exec_module(module)
    return sys.modules["dial_table"]


DISCS = dial_table().DISCS
STANDING = dial_table().STANDING
CUT_FROM_DISC = dial_table().CUT_FROM_DISC
PLACES = dial_table().PLACES
SIGNS = dial_table().SIGNS
QUARTERS = dial_table().QUARTERS
COUNTS = tuple(range(1, MOST_COUNT + 1))


def disc_at(first: int, step: int) -> int:
    return DISCS[(DISCS.index(first) + step) % len(DISCS)]


@dataclass(frozen=True)
class Shape:
    """What is copied (head, tail, or a head from ring 1 and a tail from the turning ring) and from which side it is counted."""

    what: str
    side: str

    @property
    def name(self) -> str:
        return f"{self.what}/{self.side}"

    def kind_of(self, blade: knife.Knife) -> str:
        what = self.what
        if what == MIXED:
            what = HEAD if blade.ring == CUT_FROM_DISC else TAIL
        return KIND[what, self.side]


@dataclass(frozen=True)
class Variant:
    shape: Shape
    x: str
    order: str

    @property
    def name(self) -> str:
        return f"{self.x}, {self.order}, {self.shape.name}"


SHAPES = tuple(Shape(what, side) for what in (MIXED, HEAD, TAIL) for side in (LEFT, RIGHT))
XS = (X_WRITTEN, X_MARK)
ORDERS = (RANK, TO_END)
VARIANTS = tuple(Variant(shape, x, order) for x in XS for order in ORDERS for shape in SHAPES)
PRIMARY = Variant(Shape(MIXED, LEFT), X_WRITTEN, RANK)


@dataclass(frozen=True)
class Program:
    """The program of the hand: which disc begins a word and the one knife of disc 3 and of disc 4 (by index)."""

    first: int
    knives: tuple[int, int]

    def knife(self, disc: int) -> int:
        return self.knives[DISCS.index(disc)]

    def score_in(self, matrices: dict[int, np.ndarray]) -> int:
        return int(matrices[self.first][self.knife(self.first), self.knife(disc_at(self.first, 1))])


@dataclass
class Hand:
    """The machine with everything set: the wheel, the shape of piece, the program and the counts of the row signs."""

    dial: Dial
    shape: Shape
    program: Program
    counts: Counts

    def __post_init__(self) -> None:
        self.by_piece: dict[int, dict[Word, list[int]]] = {disc: defaultdict(list) for disc in DISCS}
        self.places: dict[int, dict[int, list[int]]] = {disc: defaultdict(list) for disc in DISCS}
        for disc in DISCS:
            for place in range(PLACES):
                piece = self.piece_at(disc, place)
                if piece is None:
                    continue
                self.places[disc][place % SIGNS].append(place)
                if place % SIGNS not in self.by_piece[disc][piece]:
                    self.by_piece[disc][piece].append(place % SIGNS)

    def describe(self) -> str:
        knives = ", ".join(
            f"disc {disc}: {self.dial.knives[disc][self.program.knife(disc)].describe()}" for disc in DISCS
        )
        return f"a word begins with disc {self.program.first}; {knives}"

    def item_at(self, disc: int, place: int) -> Word | None:
        return self.dial.items[disc][self.program.knife(disc)][place]

    def piece_at(self, disc: int, place: int) -> Word | None:
        """The writer's step: the dial of the disc on a place of the row, the item under the knife cut by the sign's count."""
        count = self.counts[place % SIGNS]
        item = self.item_at(disc, place)
        if not count or item is None:
            return None

        return dialing.counted(item, f"{self.shape.kind_of(self.dial.knives[disc][self.program.knife(disc)])}{count}")

    def written(self, setting: tuple[Step, ...]) -> Word:
        return tuple(sign for disc, place in setting for sign in self.piece_at(disc, place))

    def readings(self, word: Word) -> list[Reading]:
        """The reader: every run of letters (disc, sign of the row) whose pieces, one after another, are the word."""
        found = set()
        for split in dial_table().splits_of(word, MOST_STEPS):
            runs: list[Reading] = [()]
            for step, piece in enumerate(split):
                disc = disc_at(self.program.first, step)
                runs = [(*run, (disc, letter)) for run in runs for letter in self.by_piece[disc].get(piece, ())]
            found.update(runs)
        return sorted(found)

    def settings_of(self, word: Word, reading: Reading) -> list[tuple[Step, ...]]:
        """The settings (disc, place of the dial) that write the word under the reading, one per cut of the word."""
        found = []
        for split in dial_table().splits_of(word, MOST_STEPS):
            if len(split) != len(reading):
                continue
            setting = []
            for (disc, letter), piece in zip(reading, split):
                places = [place for place in self.places[disc].get(letter, ()) if self.piece_at(disc, place) == piece]
                if not places:
                    break
                setting.append((disc, places[0]))
            if len(setting) == len(reading):
                found.append(tuple(setting))
        return found

    def random_setting(self, rng: random.Random) -> tuple[Step, ...]:
        steps = rng.choices([count for count, _ in STEP_SHARES], [share for _, share in STEP_SHARES])[0]
        setting = []
        for step in range(steps):
            disc = disc_at(self.program.first, step)
            letter = rng.choice(sorted(self.places[disc]))
            setting.append((disc, rng.choice(self.places[disc][letter])))
        return tuple(setting)

    def random_word(self, rng: random.Random) -> Word:
        """
        A word of a random message that reads back in one way.

        Raises:
            ValueError: No such word among TRIES random messages.
        """
        for _ in range(TRIES):
            word = self.written(self.random_setting(rng))
            if len(self.readings(word)) == 1:
                return word

        raise ValueError(f"the hand writes no word that reads back in one way: {self.describe()}")


@dataclass
class Offers:
    """
    A text against the wheel under one shape of piece: per disc, which piece of the text each knife cuts out at each
    sign of the row under each count (holds[disc][knife, sign, count - 1, piece]; the last column stands for "no
    piece"), and the cuts of the words into such pieces for each disc that may begin.
    """

    holds: dict[int, np.ndarray]
    splits: dict[int, Splits]
    words: int

    @classmethod
    def of(cls, dial: Dial, shape: Shape, words: Counter) -> Offers:
        wanted = {
            word[start:stop] for word in words for start in range(len(word)) for stop in range(start + 1, len(word) + 1)
        }
        ids: dict[int, dict[Word, int]] = {}
        holds = {}
        for disc in DISCS:
            ids[disc] = {}
            found = []
            for index, blade in enumerate(dial.knives[disc]):
                kind = shape.kind_of(blade)
                for place, item in enumerate(dial.items[disc][index]):
                    for count in COUNTS if item is not None else ():
                        piece = dialing.counted(item, f"{kind}{count}")
                        if piece in wanted:
                            found.append((index, place % SIGNS, count - 1, ids[disc].setdefault(piece, len(ids[disc]))))
            holds[disc] = np.zeros((len(dial.knives[disc]), SIGNS, MOST_COUNT, len(ids[disc]) + 1), dtype=bool)
            if found:
                holds[disc][tuple(np.array(found).T)] = True
        return cls(holds, {first: Splits.of(words, ids, first) for first in DISCS}, len(words))

    def scores(self, counts: Counts) -> dict[int, np.ndarray]:
        """Per disc that begins: [its knife][the other disc's knife] the word tokens cut in exactly one way."""
        letters = self.letters(counts)
        return {first: rows.alone(letters[first], letters[disc_at(first, 1)]) for first, rows in self.splits.items()}

    def writers(self, counts: Counts) -> list[Program]:
        """The programs of the hand that write every word of the text in at least one way under the counts."""
        letters = self.letters(counts)
        found = []
        for first, rows in self.splits.items():
            every = rows.every_word(letters[first], letters[disc_at(first, 1)], self.words)
            for ahead, behind in zip(*np.nonzero(every)):
                knives = (int(ahead), int(behind)) if first == DISCS[0] else (int(behind), int(ahead))
                found.append(Program(first, knives))
        return found

    def letters(self, counts: Counts) -> dict[int, np.ndarray]:
        """Per disc [knife, piece] how many letters offer the piece under the counts; the column "no piece" is one."""
        letters = {}
        for disc, held in self.holds.items():
            chosen = [held[:, sign, count - 1, :] for sign, count in enumerate(counts) if count]
            letters[disc] = np.sum(chosen, axis=0, dtype=np.int32)
            letters[disc][:, -1] = 1
        return letters


@dataclass
class Splits:
    """
    The cuts of the words into one to three pieces the wheel can offer, the discs taking turns from `first`: per cut
    its word and the columns of its pieces (the first and third on the disc that begins, the second on the other; a
    cut of fewer pieces points at the column "no piece": no_piece, for the disc that begins and for the other), in
    blocks of whole words.
    """

    word: np.ndarray
    ahead: np.ndarray
    behind: np.ndarray
    again: np.ndarray
    tokens_of: dict[int, int]
    no_piece: tuple[int, int]
    blocks: list[tuple[int, int, np.ndarray, np.ndarray]]

    @classmethod
    def of(cls, words: Counter, ids: dict[int, dict[Word, int]], first: int) -> Splits:
        own = ids[first]
        other = ids[disc_at(first, 1)]
        rows = []
        tokens_of = {}
        for index, word in enumerate(sorted(words)):
            for split in dial_table().splits_of(word, MOST_STEPS):
                columns = [(own if step % 2 == 0 else other).get(piece) for step, piece in enumerate(split)]
                if None in columns:
                    continue
                columns += [len(other), len(own)][len(columns) - 1 :]
                rows.append((index, *columns))
                tokens_of[index] = words[word]

        found = np.array(rows, dtype=np.int64).reshape(-1, 4)
        starts = np.flatnonzero(np.r_[True, found[1:, 0] != found[:-1, 0]]) if len(found) else np.zeros(0, dtype=int)
        blocks = []
        low = 0
        while low < len(starts):
            high = low + 1
            while high < len(starts) and starts[high] - starts[low] < BLOCK:
                high += 1
            stop = starts[high] if high < len(starts) else len(found)
            tokens = np.array([tokens_of[int(found[at, 0])] for at in starts[low:high]])
            blocks.append((int(starts[low]), int(stop), starts[low:high] - starts[low], tokens))
            low = high
        return cls(found[:, 0], found[:, 1], found[:, 2], found[:, 3], tokens_of, (len(own), len(other)), blocks)

    def alone(self, ahead: np.ndarray, behind: np.ndarray) -> np.ndarray:
        """[knife of the disc that begins][knife of the other] the tokens of words with exactly one cut and one run of letters."""
        total = np.zeros((len(ahead), len(behind)), dtype=np.int64)
        for tokens, ways in self.ways(ahead, behind):
            total += np.tensordot(tokens, ways == 1, axes=1)
        return total

    def every_word(self, ahead: np.ndarray, behind: np.ndarray, words: int) -> np.ndarray:
        """[knife of the disc that begins][knife of the other] whether each of the text's `words` words is written at all."""
        written = np.zeros((len(ahead), len(behind)), dtype=np.int64)
        for _, ways in self.ways(ahead, behind):
            written += (ways > 0).sum(axis=0)
        return written == words

    def ways(self, ahead: np.ndarray, behind: np.ndarray):
        """Per block of words their tokens and [word][knife][knife] in how many ways (cuts and runs of letters) each is written."""
        for low, high, starts, tokens in self.blocks:
            own = ahead[:, self.ahead[low:high]] * ahead[:, self.again[low:high]]
            found = np.einsum("is,js->sij", own, behind[:, self.behind[low:high]])
            yield tokens, np.add.reduceat(found, starts, axis=0)

    def by_word(self, first: int) -> dict[int, list[tuple[tuple[int, int], ...]]]:
        """Per word its cuts as (disc, column of the piece) of every step."""
        second = disc_at(first, 1)
        found: dict[int, list[tuple[tuple[int, int], ...]]] = defaultdict(list)
        for word, ahead, behind, again in zip(self.word, self.ahead, self.behind, self.again):
            steps = [(first, int(ahead)), (second, int(behind)), (first, int(again))]
            found[int(word)].append(tuple(steps[: 1 + (behind < self.no_piece[1]) + (again < self.no_piece[0])]))
        return found


@dataclass
class Dial:
    """
    The drawn wheel as this machine sees it: per disc its dial, its knives, and per knife the item under the line at
    every place of the dial on the row (None in a gap), as units of the canon.
    """

    dials: dict[int, knife.Marker]
    knives: dict[int, tuple[knife.Knife, ...]]
    items: dict[int, tuple[tuple[Word | None, ...], ...]]

    @classmethod
    def cut_out(cls, nearest: bool) -> Dial:
        standing = knife.markers(rings=STANDING)
        dials = {disc: next(mark for mark in knife.markers(rings=(disc,)) if mark.item == "v") for disc in DISCS}
        knives = {}
        items = {}
        for disc in DISCS:
            blades = [knife.Knife(mark, CUT_FROM_DISC) for mark in knife.markers(rings=(disc,))]
            blades += [knife.Knife(mark, disc) for mark in standing]
            knives[disc] = tuple(blades)
            items[disc] = tuple(items_under(blade, disc, dials[disc], nearest) for blade in blades)
        return cls(dials, knives, items)


def items_under(blade: knife.Knife, disc: int, dial: knife.Marker, nearest: bool) -> tuple[Word | None, ...]:
    """[68] the item the knife's line lies on with the disc's dial on each place of the row (box.wheel.dialing)."""
    rule = cut.Rule(cut.UNIT, cut.SKIP)
    if blade.marker.ring == disc:
        dialing.checked(blade, cut.WHOLE, rule, dial, None)
        found = [row[0] for row in dialing.crossed(blade, dial, None, cut.UNIT, nearest)]
    else:
        dialing.checked(blade, cut.WHOLE, rule, None, dial)
        found = list(dialing.crossed(blade, None, dial, cut.UNIT, nearest)[0])
    return tuple(
        tuple(atom.text for atom in crossing.atoms) if crossing.item is not None else None for crossing in found
    )


@dataclass(frozen=True)
class Source:
    ring: int
    item: str
    what: str
    count: int


@dataclass(frozen=True)
class FitJob:
    shape: Shape
    nearest: bool
    bench: str
    only_clean: bool
    deals: int
    seed: int
    deal: str


@dataclass(frozen=True)
class WheelJob:
    wheel: str
    nearest: bool
    bench: str
    only_clean: bool


@dataclass(frozen=True)
class PlantJob:
    variant: Variant
    nearest: bool
    bench: str
    deals: int
    plants: int
    seed: int


@dataclass(frozen=True)
class Against:
    """The number of the drawn counts beside the same number of every deal (or of every dealt wheel)."""

    drawn: int
    dealt: tuple[int, ...]

    @property
    def as_high(self) -> int:
        return sum(1 for value in self.dealt if value >= self.drawn)

    def shown(self, unit: str) -> str:
        return f"drawn {self.drawn:5d}; {unit} {min(self.dealt)} to {max(self.dealt)}, mean {statistics.mean(self.dealt):.1f}; as high {self.as_high} of {len(self.dealt)}"


@dataclass(frozen=True)
class Line:
    variant: str
    text: str
    way: str
    tokens: int
    against: Against
    note: str

    def shown(self) -> str:
        note = f"\n      {self.note}" if self.note else ""
        return (
            f"  {self.variant:36} {self.text:8} {self.way:8} of {self.tokens:5d}: {self.against.shown('deals')}{note}"
        )


@dataclass(frozen=True)
class Ceiling:
    found: int
    bound: float
    status: str
    counts: Counts
    program: Program


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
