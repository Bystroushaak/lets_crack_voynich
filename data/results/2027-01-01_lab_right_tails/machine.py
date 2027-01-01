"""
The drawn wheel f57v read by the ends of its inner items: is it laid out for a reader of tails, and does the text know?

Question: in the run dial_count the drawn wheel read more words than every one of 20 wheels with dealt items when
the hand copied the last n signs of the item of ring 3 or 4 lying under a standing mark (variant "x written, rank,
mixed/right": clean prose 103 against 72 to 99). The theory of fable_astrolab (not RemoteFox's): the inscriptions of
rings 3 and 4 stand so that the end of the item under a standing mark differs from one standing of the dial to
another, so a reader knows from the copied end where the disc stood. Two things follow and are kept apart here:
  (A) a property of the drawing, no text: the drawn wheel gives more tails that no other standing gives than wheels
      with the same items dealt;
  (B) a property of the text: the drawn wheel reads the Voynich text above dealt wheels by more than it reads
      FOREIGN texts above them (texts written by this same machine on dealt wheels). Only (B) is a trace of use;
      I295 (main repo) found that a drawn wheel may read even foreign plants better than dealt wheels.

Machine (RightTails): the machine DialCount of the run dial_count, imported, in ONE variant, named here before the
first run and not changed: "x written, rank, mixed/right" (layout 12|3|4; a disc is set with its dial, the bare `v`
of its ring, on a sign of the row; the sign is the letter and its rank in its group between unwritten marks is the
count n, `o` 1 `l` 2 `d` 3 `r` 4, `x` 1 `k` 2 `m` 3 `f` 4, `t` 1 `s` 2, `y` 1 `e` 2; the disc's one knife shows an
item; under a standing mark of rings 1 and 2 the last n signs of the item of the disc's ring are copied, under a
mark of the disc the item of ring 1 without its last n). A word is one to three steps, the discs taking turns; the
program of the hand is (knife of disc 3, knife of disc 4, which disc begins), 1,984 programs, every wheel and every
text gets its best one. This variant was picked after a look at 20 wheels, so it is judged on new wheels only.
Measure: word tokens read back in exactly one way (one cut and one run of letters) at the best program.
Nulls, the same code (a wheel per process, box.wheel.dealt_items):
  matched  500 wheels with the items of rings 1, 3 and 4 dealt among places of items of as many signs, seeds 1001
           to 1500 (dial_count used 1 to 20): the judge. An item alone in its length stands (`oteeody`, `yf`).
  turned   200: rings 3 and 4 each turned as a whole against its dial by a random angle (the order of items stays);
  free     200: the items dealt inside their ring whatever their length;
  pooled   200: the items dealt among places of as many signs of any of the rings 1, 3, 4 (I639's second null);
  redrawn  100: every item without a mark moved by up to half a place of the row, never past the middle of the gap
           to its neighbour (a procedure may not stand on exact angles); and the gap rule `nearest` on 200 wheels.
(A) without text, over the knives that are standing marks: per disc the standings of the dial (of 68) whose tail no
other standing gives, the letters (of the 12 written signs) with a tail no other letter gives, and the tails given
by one letter only; at the best knife and as the mean over knives, both discs summed; beside it the same for heads
counted from the left (first n).
(B) calibration: 20 foreign texts in the shape of the clean prose (the real lines, every word replaced), each
written by this machine on its own dealt wheel (matched, seeds 2001 to 2020) with a hidden program of two
standing-mark knives, read by the drawn wheel and by the same 500 wheels. The lead of the drawn wheel on a text is
its number over the mean of the 500 (and the distance in their spreads, z). 10 more texts by any hidden program of
the variant (seeds 2021 to 2030) and the 20 at the share 0.25 put into the real lines stand beside.
Check: texts written on the DRAWN wheel (6 hidden programs, shares 1.0 and 0.25 put into the real lines) must be
read by the drawn wheel above the dealt ones and above the calibration, or (B) is "not evaluable". Both ways: every
word put is read back in one way by its writer (dial_count's check_both_ways on every hidden hand); the fast count
here must give dial_count's own number on the clean prose on every wheel (asserted).
Where the lead comes from: per word the tokens the drawn wheel reads minus the share of matched wheels reading it;
the same with one item of rings 3 and 4 left out (on 200 matched wheels for the five items the look had named:
`lkeeol`, `tedar`, `teodar`, `deeodal`, `chety`); the next programs of the hand after the best.
Expected before the first run on new wheels (written 1 Jan 2027): the lead shrinks. 103 against a mean near 87 with
a spread near 7 is two spreads, so I expect the drawn wheel above most of the 500 but not above 98 % of them on the
clean prose; the rest of B may hold better (more tokens). (A): three machines of this family gave "drawn = dealt"
for the readable alphabet, so I expect the drawn wheel inside the dealt ones; heads from the left no higher. (B): I
expect the lead on the Voynich text inside the leads on foreign texts, as in I295: the short tails (`ol`, `ar`, `al`,
`y`, `dar`) are tails of the same items on every dealt wheel and the text is full of them whatever wrote it.
Thresholds, set before the run:
  T1 replication  at most 2 % of the 500 matched wheels as high as the drawn one on the clean prose AND on the rest
                  of B in ZL AND in IT; otherwise the lead was chance of selection and the cell is proposed excluded;
  T2 (A)          at most 2 % of the matched wheels give as many unique tails (standings, best knives) as the drawn
                  one: then, and only then, the signature is proposed;
  T3 (B)          the lead on the clean prose is above the lead on at least 19 of the 20 foreign texts, by ratio
                  and by z; on the rest of B by ratio (z grows with the size of a text); otherwise the win of the
                  drawing is not a finding about the text;
  T4 evaluable    every text written on the drawn wheel: at most 1 % of the matched wheels as high, and its lead
                  above every foreign text of the same share.
Merged: as dial_count (`ch`, `sh` and the family of `a` one sign each, a gallows inside a bench undone); the rest of
B as the lab's data give it. ZL and IT are two transcriptions of the same pages, not two samples.

Run from the repository root: python3 -B data/results/2027-01-01_lab_right_tails/machine.py wheel
"""

from __future__ import annotations

import sys
import random
import argparse
import statistics
import dataclasses
import importlib.util
import multiprocessing
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

import numpy as np

from box.wheel import cut
from box.wheel import knife
from box.wheel import dialing
from box.wheel import dealt_items

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
DIAL_COUNT = LAB.parent / "2027-01-01_lab_dial_count/machine.py"
MAIN_NAME = "x written, rank, mixed/right"
PLACES_SHOWN = ("f66r.51", "f66r.54", "f85r1.3", "f85r1.29")
NAMED_ITEMS = ("lkeeol", "tedar", "teodar", "deeodal", "chety")
ALL_NAMED = "all five"
MATCHED = "matched"
TURNED = "turned"
FREE = "free"
POOLED = "pooled"
REDRAWN = "redrawn"
DRAWN = "drawn"
FIRST_MATCHED = 1001
FIRST_FOREIGN = 2001
FOREIGN_TAILS = 20
FOREIGN_ANY = 10
PLANTS = 6
SHARES = (1.0, 0.25)
HALF_PLACE = 360 / 68 / 2
WORDS_AT_ONCE = 300
WORDS_SHOWN = 18
PROGRAMS_SHOWN = 5
REPLICATED = 0.02
SEEN = 0.01

Word = tuple[str, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("wheel", "judge"))
    parser.add_argument("--matched", type=int, default=500, help="wheels of the judging null")
    parser.add_argument("--others", type=int, default=200, help="wheels of each of the nulls turned, free, pooled")
    parser.add_argument("--redrawn", type=int, default=100)
    parser.add_argument("--left-out", type=int, default=200, help="matched wheels read again without a named item")
    parser.add_argument("--processes", type=int, default=2)
    args = parser.parse_args()

    {"wheel": show_wheel, "judge": show_judge}[args.command](args)


def show_wheel(args: argparse.Namespace) -> None:
    """What is given and what the hand does: the items and what `matched` leaves standing, the program, the four lines."""
    dial = DC.Dial.cut_out(False)
    counts = DC.drawn_counts(MAIN.x, MAIN.order)
    print(f"== wheel: {MAIN.name}; counts {DC.shown_counts(counts)}")
    for ring in dealt_items.DEALT_RINGS:
        print(f"  ring {ring}, what `matched` may move: {shown_lengths(ring)}")

    words = Counter(word for _, line in DC.clean_rows("undone") for word in line)
    vocabulary: dict[Word, int] = {}
    text = Text.of(words, vocabulary)
    tables = Tables.of(dial, counts, vocabulary)
    score, program = DC.best(alone_by_program(text, tables))
    hand = DC.Hand(dial, MAIN.shape, program, counts)
    print(f"the best program on the clean prose ({score} of {sum(words.values())} words in one way): {hand.describe()}")
    print(f"  {DC.check_both_ways(hand, words, random.Random(1))}")
    for disc in DC.DISCS:
        print(f"  disc {disc}, the tail each letter gives (* no other letter gives it): {shown_alphabet(hand, disc)}")

    for place in PLACES_SHOWN:
        print(f"  {place}:")
        for word in next(line for name, line in DC.clean_rows("undone") if name == place):
            print(f"    {''.join(word):10} {shown_steps(hand, word)}")

    found = tails_of(dial, counts)
    print("unique tails of the drawn wheel, both discs summed (best knife of each disc; mean over its knives):")
    for side in (DC.RIGHT, DC.LEFT):
        print(
            f"  {side:5} "
            + "; ".join(
                f"{name} {found[side, name, 'best']:.0f} ({found[side, name, 'mean']:.1f})" for name in TAIL_MEASURES
            )
        )


def shown_lengths(ring: int) -> str:
    groups: dict[int, list[str]] = defaultdict(list)
    standing = []
    for item in cut.items(ring, cut.CANON):
        name = "".join(atom.text for atom in cut.atoms_of(item, cut.UNIT))
        if dealt_items.holds_mark(item, knife.SPECIAL):
            standing.append(name)
        else:
            groups[len(cut.atoms_of(item, cut.SIGN))].append(name)
    alone = [names[0] for names in groups.values() if len(names) == 1]
    moving = "; ".join(f"{size} signs: {' '.join(names)}" for size, names in sorted(groups.items()) if len(names) > 1)
    return f"{moving}; alone in their length, standing: {' '.join(alone) or 'none'}; with a mark, standing: {' '.join(standing)}"


def shown_alphabet(hand, disc: int) -> str:
    letters_of: dict[Word, set[int]] = defaultdict(set)
    for letter, places in hand.places[disc].items():
        for place in places:
            letters_of[hand.piece_at(disc, place)].add(letter)
    shown = []
    for letter, places in sorted(hand.places[disc].items()):
        pieces = sorted({hand.piece_at(disc, place) for place in places})
        shown.append(
            f"{DC.row_signs()[letter]} "
            + " ".join("".join(piece) + "*" * (len(letters_of[piece]) == 1) for piece in pieces)
        )
    return "; ".join(shown)


def shown_steps(hand, word: Word) -> str:
    found = hand.readings(word)
    if len(found) != 1:
        return f"{len(found)} readings" if found else "not written"

    steps = []
    for disc, place in hand.settings_of(word, found[0])[0]:
        blade = hand.dial.knives[disc][hand.program.knife(disc)]
        sign = DC.row_signs()[place % DC.SIGNS]
        item = "".join(hand.item_at(disc, place))
        count = hand.counts[place % DC.SIGNS]
        cut_out_of = f"last {count} of {item}" if blade.ring == disc else f"{item} without its last {count}"
        steps.append(
            f"{''.join(hand.piece_at(disc, place))} = {cut_out_of} (ring {blade.ring}) under {blade.marker.describe()}, dial of disc {disc} on {sign} (copy {place // DC.SIGNS + 1})"
        )
    return "  +  ".join(steps)


def show_judge(args: argparse.Namespace) -> None:
    global TEXTS

    words = DC.loaded_texts("undone", False)
    written = in_processes(written_texts, writing_jobs(), args.processes)
    foreign = [one for found in written for one in found]
    words.update({one.name: one.words for one in foreign})
    TEXTS = {name: Text.of(counts, VOCABULARY) for name, counts in words.items()}

    names = {
        MATCHED: [f"{MATCHED}.{seed}" for seed in range(FIRST_MATCHED, FIRST_MATCHED + args.matched)],
        TURNED: [f"{TURNED}.{seed}" for seed in range(1, args.others + 1)],
        FREE: [f"{FREE}.{seed}" for seed in range(1, args.others + 1)],
        POOLED: [f"{POOLED}.{seed}" for seed in range(1, args.others + 1)],
        REDRAWN: [f"{REDRAWN}.{seed}" for seed in range(1, args.redrawn + 1)],
    }
    jobs = [WheelJob(DRAWN, False, tuple(TEXTS), NAMED, True), WheelJob(DRAWN, True, VOYNICH, (), False)]
    jobs += [
        WheelJob(name, False, tuple(TEXTS), NAMED if at < args.left_out else (), True)
        for at, name in enumerate(names[MATCHED])
    ]
    jobs += [WheelJob(name, True, VOYNICH, (), False) for name in names[MATCHED][: args.others]]
    jobs += [WheelJob(name, False, VOYNICH, (), True) for kind in (TURNED, FREE, POOLED) for name in names[kind]]
    jobs += [WheelJob(name, False, VOYNICH, (), False) for name in names[REDRAWN]]
    found = {(read.wheel, read.nearest): read for read in in_processes(read_by_wheel, jobs, args.processes)}
    drawn = found[DRAWN, False]
    reads = {kind: [found[name, False] for name in wheels] for kind, wheels in names.items()}
    print(f"== judge: {MAIN.name}; every number is the best of the 1,984 programs of the hand on that wheel and text")
    print(f"the fast count gave dial_count's own number on the clean prose on all {len(jobs)} wheels")

    show_replication(drawn, reads, found, names, args)
    show_tails(drawn, reads)
    show_calibration(drawn, reads[MATCHED], foreign)
    show_sources(drawn, reads[MATCHED][: args.left_out], reads[MATCHED])


def writing_jobs() -> list[WriteJob]:
    jobs = [WriteJob(f"{MATCHED}.{FIRST_FOREIGN + at}", 1, SHARES, True) for at in range(FOREIGN_TAILS)]
    jobs += [
        WriteJob(f"{MATCHED}.{FIRST_FOREIGN + FOREIGN_TAILS + at}", 1, SHARES[:1], False) for at in range(FOREIGN_ANY)
    ]
    return [*jobs, WriteJob(DRAWN, PLANTS, SHARES, True)]


def written_texts(job: WriteJob) -> list[Written]:
    """Texts in the shape of the clean prose written by the machine on one wheel with hidden programs (a process a wheel)."""
    turned = installed(job.wheel)
    dial = cut_out(False, turned)
    counts = DC.drawn_counts(MAIN.x, MAIN.order)
    rows = DC.clean_rows("undone")
    found = []
    for at in range(job.programs):
        rng = random.Random(f"{job.wheel}.{at}.{job.tails}")
        hidden = hidden_hand(dial, counts, rng, job.tails)
        for share in job.shares:
            words, put = DC.planted_words(rows, hidden, share, rng)
            DC.check_both_ways(hidden, Counter(word for word in words if len(hidden.readings(word)) == 1), rng)
            found.append(
                Written(
                    f"{job.wheel}.{at} {'tails' if job.tails else 'any'} {share}",
                    job.wheel,
                    job.tails,
                    share,
                    put,
                    hidden.describe(),
                    words,
                )
            )
    return found


def hidden_hand(dial, counts, rng: random.Random, tails: bool):
    """
    A hidden program that gives the hand something to write (dial_count's hidden_hand); `tails`: both knives are
    standing marks over the ring of the disc, so every piece is the tail of an item of ring 3 or 4.

    Raises:
        ValueError: No such program among dial_count's TRIES draws.
    """
    if not tails:
        return DC.hidden_hand(dial, MAIN.shape, counts, rng)

    knives = {disc: [at for at, blade in enumerate(dial.knives[disc]) if blade.ring == disc] for disc in DC.DISCS}
    for _ in range(DC.TRIES):
        program = DC.Program(rng.choice(DC.DISCS), tuple(rng.choice(knives[disc]) for disc in DC.DISCS))
        hand = DC.Hand(dial, MAIN.shape, program, counts)
        if any(len(hand.places[disc]) < DC.LEAST_LETTERS for disc in DC.DISCS):
            continue

        words = {hand.written(hand.random_setting(rng)) for _ in range(DC.TRIES)}
        if sum(1 for word in words if len(hand.readings(word)) == 1) >= DC.LEAST_WORDS:
            return hand

    raise ValueError(f"no program of two standing-mark knives writes {DC.LEAST_WORDS} words that read back in one way")


def read_by_wheel(job: WheelJob) -> Read:
    """One wheel (a process of its own) reads every text named; beside it what the job asks for."""
    turned = installed(job.wheel)
    dial = cut_out(job.nearest, turned)
    counts = DC.drawn_counts(MAIN.x, MAIN.order)
    tables = Tables.of(dial, counts, VOCABULARY)
    found = Read(job.wheel, job.nearest, {}, {}, {}, {}, {}, {})
    for name in job.texts:
        matrices = alone_by_program(TEXTS[name], tables)
        found.scores[name], program = DC.best(matrices)
        if name not in VOYNICH:
            continue

        found.programs[name] = program
        found.alone[name] = alone_under(TEXTS[name], tables, program)
        if job.wheel == DRAWN and not job.nearest:
            found.next_best[name] = next_programs(dial, matrices)

    slow = DC.best(DC.Offers.of(dial, MAIN.shape, TEXTS[DC.CLEAN].words).scores(counts))[0]
    assert slow == found.scores[DC.CLEAN], (job.wheel, slow, found.scores[DC.CLEAN])

    if job.tails:
        found.tails = tails_of(dial, counts)
    for item in job.without:
        left = left_out(dial, NAMED_ITEMS if item == ALL_NAMED else (item,))
        less = Tables.of(left, counts, VOCABULARY)
        for name in VOYNICH:
            found.without[item, name] = DC.best(alone_by_program(TEXTS[name], less))[0]
    if job.wheel == DRAWN and not job.nearest:
        for item in inner_items(dial):
            less = Tables.of(left_out(dial, (item,)), counts, VOCABULARY)
            for name in VOYNICH:
                found.without[item, name] = DC.best(alone_by_program(TEXTS[name], less))[0]
        found.sources = sources_of(dial, counts, found.programs)
    return found


def installed(name: str) -> dict[int, float]:
    """
    The wheel of this process by its name (module, Nulls); for `turned` nothing is installed and the turn of each
    disc's ring against its dial is returned.

    Raises:
        ValueError: An unknown kind of wheel.
    """
    kind, _, seed = name.partition(".")
    if kind == DRAWN:
        return {}
    if kind == TURNED:
        rng = random.Random(f"{TURNED}.{seed}")
        return {disc: rng.uniform(0, 360) for disc in DC.DISCS}
    if kind == REDRAWN:
        install_redrawn(int(seed))
        return {}
    if kind not in (MATCHED, FREE, POOLED):
        raise ValueError(f"a wheel is drawn, matched, turned, free, pooled or redrawn, not {name!r}")

    dealt_items.install(int(seed), pooled=kind == POOLED, matched=kind != FREE)
    return {}


def install_redrawn(seed: int) -> None:
    """
    cut.items of this process gives the wheel drawn again by an unsteady hand: on rings 1, 3 and 4 every item without
    a mark is moved along its ring by up to half a place of the row, never past the middle of the drawn gap to its
    neighbour.

    Raises:
        ValueError: The process has cut the wheel already (cut's caches hold it).
    """
    if cut.items.cache_info().currsize or cut.ring_atoms.cache_info().currsize:
        raise ValueError("the wheel has been cut in this process already")

    drawn = cut.items
    moved: dict = {}

    def items(ring: int, alphabet=cut.CANON):
        if ring not in dealt_items.DEALT_RINGS:
            return drawn(ring, alphabet)
        if (ring, alphabet) not in moved:
            moved[ring, alphabet] = redrawn_ring(drawn(ring, alphabet), random.Random(f"{REDRAWN}.{seed}.{ring}"))
        return moved[ring, alphabet]

    cut.items = items


def redrawn_ring(items: tuple, rng: random.Random) -> tuple:
    found = []
    for at, item in enumerate(items):
        if dealt_items.holds_mark(item, knife.SPECIAL):
            found.append(item)
            continue

        before = (item.start - items[at - 1].end) % 360 / 2
        after = (items[(at + 1) % len(items)].start - item.end) % 360 / 2
        by = rng.uniform(-min(HALF_PLACE, before), min(HALF_PLACE, after))
        glyphs = tuple(
            dataclasses.replace(glyph, start=(glyph.start + by) % 360, end=(glyph.end + by) % 360)
            for glyph in item.glyphs
        )
        units = tuple(
            dataclasses.replace(unit, start=(unit.start + by) % 360, end=(unit.end + by) % 360) for unit in item.units
        )
        found.append(dataclasses.replace(item, glyphs=glyphs, units=units))
    return tuple(found)


def cut_out(nearest: bool, turned: dict[int, float]):
    """dial_count's Dial of this process's wheel; `turned`: each disc's ring turned as a whole against its dial."""
    dial = DC.Dial.cut_out(nearest)
    if not turned:
        return dial

    dials = {
        disc: dataclasses.replace(mark, angle=(mark.angle - turned[disc]) % 360) for disc, mark in dial.dials.items()
    }
    items = {
        disc: tuple(DC.items_under(blade, disc, dials[disc], nearest) for blade in dial.knives[disc])
        for disc in DC.DISCS
    }
    return DC.Dial(dials, dial.knives, items)


def left_out(dial, names: tuple[str, ...]):
    """The wheel with the named items rubbed out: a line on one of them cuts nothing."""
    items = {
        disc: tuple(
            tuple(None if item is None or "".join(item) in names else item for item in under)
            for under in dial.items[disc]
        )
        for disc in DC.DISCS
    }
    return DC.Dial(dial.dials, dial.knives, items)


def inner_items(dial) -> list[str]:
    """The items of rings 3 and 4 of more than one sign, by name."""
    found = {
        "".join(item)
        for disc in DC.DISCS
        for blade, under in zip(dial.knives[disc], dial.items[disc])
        for item in under
        if blade.ring == disc and item is not None and len(item) > 1
    }
    return sorted(found)


def pieces_under(dial, counts, disc: int, index: int, kind: str | None = None) -> list[Word | None]:
    """[68] the writer's step of dial_count's Hand.piece_at for one knife at every place of the dial."""
    kind = kind or MAIN.shape.kind_of(dial.knives[disc][index])
    return [
        (
            dialing.counted(item, f"{kind}{counts[place % DC.SIGNS]}")
            if item is not None and counts[place % DC.SIGNS]
            else None
        )
        for place, item in enumerate(dial.items[disc][index])
    ]


def tails_of(dial, counts) -> dict[tuple[str, str, str], float]:
    """
    (A), no text: over the knives that are standing marks over the disc's ring, per side (right: last n, the
    machine; left: first n) the unique pieces by three counts (TAIL_MEASURES), at the best knife of each disc and as
    the mean over its knives, both discs summed.
    """
    found: dict[tuple[str, str, str], float] = defaultdict(float)
    for side, kind in ((DC.RIGHT, "last"), (DC.LEFT, "first")):
        for disc in DC.DISCS:
            by_knife = [
                unique_pieces(pieces_under(dial, counts, disc, index, kind))
                for index, blade in enumerate(dial.knives[disc])
                if blade.ring == disc
            ]
            for at, name in enumerate(TAIL_MEASURES):
                found[side, name, "best"] += max(one[at] for one in by_knife)
                found[side, name, "mean"] += statistics.mean(one[at] for one in by_knife)
    return dict(found)


def unique_pieces(pieces: list[Word | None]) -> tuple[int, int, int]:
    """Standings whose piece no other standing gives; letters with a piece no other letter gives; pieces of one letter."""
    standings = Counter(piece for piece in pieces if piece is not None)
    letters_of: dict[Word, set[int]] = defaultdict(set)
    for place, piece in enumerate(pieces):
        if piece is not None:
            letters_of[piece].add(place % DC.SIGNS)
    own = [next(iter(letters)) for letters in letters_of.values() if len(letters) == 1]
    return sum(1 for count in standings.values() if count == 1), len(set(own)), len(own)


def sources_of(dial, counts, programs: dict) -> dict[str, dict[Word, tuple[str, ...]]]:
    """Per Voynich text, per word the drawn wheel reads in one way at its best program: the items its pieces are cut from."""
    found = {}
    for name, program in programs.items():
        hand = DC.Hand(dial, MAIN.shape, program, counts)
        found[name] = {}
        for word in TEXTS[name].types:
            readings = hand.readings(word)
            if len(readings) == 1:
                setting = hand.settings_of(word, readings[0])[0]
                found[name][word] = tuple("".join(hand.item_at(disc, place)) for disc, place in setting)
    return found


def next_programs(dial, matrices: dict[int, np.ndarray]) -> list[str]:
    """The best programs of the hand in turn, each with another pair of knives than those before it."""
    ranked = sorted(
        (
            (int(matrix[ahead, behind]), first, ahead, behind)
            for first, matrix in matrices.items()
            for ahead, behind in np.ndindex(matrix.shape)
        ),
        reverse=True,
    )
    shown = []
    for score, first, ahead, behind in ranked[:PROGRAMS_SHOWN]:
        other = DC.disc_at(first, 1)
        shown.append(
            f"{score} (begins with disc {first}; disc {first}: {dial.knives[first][ahead].describe()}, disc {other}: {dial.knives[other][behind].describe()})"
        )
    return shown


def alone_by_program(text: Text, tables: Tables) -> dict[int, np.ndarray]:
    """Per disc that begins: [its knife][the other disc's knife] the tokens of the words cut in exactly one way."""
    found = {}
    for first in DC.DISCS:
        ahead = tables.letters[first]
        behind = tables.letters[DC.disc_at(first, 1)]
        total = np.zeros((len(ahead), len(behind)), dtype=np.int64)
        for types, ways in ways_of(text, ahead, behind):
            total += np.tensordot(text.tokens[types], ways == 1, axes=1)
        found[first] = total
    return found


def alone_under(text: Text, tables: Tables, program) -> np.ndarray:
    """[type of the text] whether the program reads the word in exactly one way."""
    first = program.first
    other = DC.disc_at(first, 1)
    ahead = tables.letters[first][[program.knife(first)]]
    behind = tables.letters[other][[program.knife(other)]]
    alone = np.zeros(len(text.types), dtype=bool)
    for types, ways in ways_of(text, ahead, behind):
        alone[types] = ways[:, 0, 0] == 1
    return alone


def ways_of(text: Text, ahead: np.ndarray, behind: np.ndarray):
    """
    Per block of words: their types and [word][knife of the disc that begins][knife of the other] in how many ways
    (cuts and runs of letters) each is written; words no knife can write at all are left out.
    """
    offered_ahead = ahead.any(axis=0)
    offered_behind = behind.any(axis=0)
    rows = np.flatnonzero(
        offered_ahead[text.pieces[:, 0]] & offered_behind[text.pieces[:, 1]] & offered_ahead[text.pieces[:, 2]]
    )
    if not len(rows):
        return

    word = text.word[rows]
    starts = np.flatnonzero(np.r_[True, word[1:] != word[:-1]])
    for at in range(0, len(starts), WORDS_AT_ONCE):
        group = starts[at : at + WORDS_AT_ONCE]
        low = group[0]
        high = starts[at + WORDS_AT_ONCE] if at + WORDS_AT_ONCE < len(starts) else len(rows)
        cuts = text.pieces[rows[low:high]]
        own = ahead[:, cuts[:, 0]] * ahead[:, cuts[:, 2]]
        each = np.einsum("is,js->sij", own, behind[:, cuts[:, 1]])
        yield word[group], np.add.reduceat(each, group - low, axis=0)


def show_replication(
    drawn: Read, reads: dict[str, list[Read]], found: dict, names: dict[str, list[str]], args: argparse.Namespace
) -> None:
    print("-- 1. the drawn wheel against wheels it was not picked on (as high: wheels with at least the drawn number)")
    for kind in (MATCHED, TURNED, FREE, POOLED, REDRAWN):
        for name in VOYNICH:
            against = DC.Against(drawn.scores[name], tuple(read.scores[name] for read in reads[kind]))
            print(f"  {kind:8} {name:8} {against.shown('wheels')}{shown_lead(against)}")

    near = [found[name, True] for name in names[MATCHED][: args.others]]
    for name in VOYNICH:
        against = DC.Against(found[DRAWN, True].scores[name], tuple(read.scores[name] for read in near))
        print(
            f"  {MATCHED:8} {name:8} a line in a gap takes the nearer item: {against.shown('wheels')}{shown_lead(against)}"
        )

    matched = {name: sorted(read.scores[name] for read in reads[MATCHED]) for name in VOYNICH}
    most = int(len(reads[MATCHED]) * REPLICATED)
    still = sum(
        1
        for read in reads[REDRAWN]
        if all(sum(1 for value in matched[name] if value >= read.scores[name]) <= most for name in VOYNICH)
    )
    print(
        f"  redrawn wheels with at most {most} of {len(reads[MATCHED])} matched wheels as high on all three texts: {still} of {len(reads[REDRAWN])}"
    )
    held = all(
        DC.Against(drawn.scores[name], tuple(read.scores[name] for read in reads[MATCHED])).as_high <= most
        for name in VOYNICH
    )
    print(
        f"  T1 (at most {most} of {len(reads[MATCHED])} matched wheels as high on all three texts): {'holds' if held else 'does NOT hold'}"
    )


def show_tails(drawn: Read, reads: dict[str, list[Read]]) -> None:
    print("-- 2. (A) no text: unique pieces under the standing marks, both discs summed")
    for side in (DC.RIGHT, DC.LEFT):
        for name in TAIL_MEASURES:
            for way in ("best", "mean"):
                key = (side, name, way)
                shown = []
                for kind in (MATCHED, TURNED, FREE, POOLED):
                    dealt = [read.tails[key] for read in reads[kind]]
                    as_high = sum(1 for value in dealt if value >= drawn.tails[key] - 1e-9)
                    shown.append(
                        f"{kind} {min(dealt):.1f} to {max(dealt):.1f}, mean {statistics.mean(dealt):.1f}, as high {as_high} of {len(dealt)}"
                    )
                what = "tails, last n" if side == DC.RIGHT else "heads, first n"
                print(f"  {what:14} {name:9} {way:4} drawn {drawn.tails[key]:5.1f}; " + "; ".join(shown))

    key = (DC.RIGHT, TAIL_MEASURES[0], "best")
    dealt = [read.tails[key] for read in reads[MATCHED]]
    as_high = sum(1 for value in dealt if value >= drawn.tails[key])
    held = as_high <= int(len(dealt) * REPLICATED)
    print(
        f"  T2 (unique tails by standings at the best knives: at most 2 % of the matched wheels as high): {'holds' if held else 'does NOT hold'} ({as_high} of {len(dealt)})"
    )


def show_calibration(drawn: Read, matched: list[Read], foreign: list[Written]) -> None:
    print("-- 3. (B) the lead of the drawn wheel (its number over the mean of the matched wheels; z in their spreads)")
    leads: dict[tuple[bool, float], list[tuple[float, float]]] = defaultdict(list)
    for one in foreign:
        against = DC.Against(drawn.scores[one.name], tuple(read.scores[one.name] for read in matched))
        if one.wheel != DRAWN:
            leads[one.tails, one.share].append((lead_of(against), z_of(against)))
        print(f"  {one.name:28} {one.put:3d} words put; {against.shown('wheels')}{shown_lead(against)}")
        if one.share == SHARES[0]:
            print(f"      written by: {one.program}")

    own = {}
    for name in VOYNICH:
        against = DC.Against(drawn.scores[name], tuple(read.scores[name] for read in matched))
        own[name] = (lead_of(against), z_of(against))
        print(f"  Voynich {name:8} lead {own[name][0]:.3f}, z {own[name][1]:+.2f}")

    for (tails, share), found in sorted(leads.items(), reverse=True):
        ratios = sorted(ratio for ratio, _ in found)
        zs = sorted(z for _, z in found)
        what = f"{len(found)} foreign texts, {'two standing-mark knives' if tails else 'any program'}, share {share}"
        print(
            f"  {what}: lead {ratios[0]:.3f} to {ratios[-1]:.3f}, median {statistics.median(ratios):.3f}; z {zs[0]:+.2f} to {zs[-1]:+.2f}, median {statistics.median(zs):+.2f}"
        )
        for name in VOYNICH:
            above = sum(1 for ratio in ratios if own[name][0] > ratio)
            above_z = sum(1 for z in zs if own[name][1] > z)
            print(f"      Voynich {name:8} above {above} of {len(found)} by ratio, {above_z} of {len(found)} by z")

    primary = leads[True, SHARES[0]]
    needed = len(primary) - 1
    by_ratio = {name: sum(1 for ratio, _ in primary if own[name][0] > ratio) for name in VOYNICH}
    by_z = sum(1 for _, z in primary if own[DC.CLEAN][1] > z)
    held = all(count >= needed for count in by_ratio.values()) and by_z >= needed
    print(
        f"  T3 (the Voynich lead above at least {needed} of {len(primary)} foreign leads; clean by ratio and z, rest by ratio): {'holds' if held else 'does NOT hold'}"
    )

    seen = []
    for one in foreign:
        if one.wheel != DRAWN:
            continue
        against = DC.Against(drawn.scores[one.name], tuple(read.scores[one.name] for read in matched))
        above = all(lead_of(against) > ratio for ratio, _ in leads[True, one.share])
        seen.append(against.as_high <= int(len(matched) * SEEN) and above)
    print(
        f"  T4 (texts written on the drawn wheel read above the matched wheels and above every foreign lead of their share): {sum(seen)} of {len(seen)}; (B) is {'evaluable' if all(seen) else 'NOT evaluable'}"
    )


def show_sources(drawn: Read, left: list[Read], matched: list[Read]) -> None:
    print("-- 4. where the lead comes from")
    for name in VOYNICH:
        print(f"  {name}: the drawn wheel's programs in turn: " + "; ".join(drawn.next_best[name]))

    for name in (DC.CLEAN, DC.REST_ZL):
        text = TEXTS[name]
        share = np.mean([read.alone[name] for read in matched], axis=0)
        excess = text.tokens * (drawn.alone[name].astype(float) - share)
        print(
            f"  {name}: tokens the drawn wheel reads minus the mean of the matched wheels, by word (sum {excess.sum():+.1f}; words only the drawn side reads {excess[excess > 0].sum():+.1f}, words the matched side reads more {excess[excess < 0].sum():+.1f})"
        )
        for at in np.argsort(-excess)[:WORDS_SHOWN]:
            word = text.types[at]
            items = " + ".join(drawn.sources[name].get(word, ("not read",)))
            print(
                f"    {excess[at]:+7.1f} {''.join(word):9} {int(text.tokens[at]):4d} tokens, read by {share[at]:.2f} of the matched wheels; drawn: {items}"
            )
        for at in np.argsort(excess)[:5]:
            print(
                f"    {excess[at]:+7.1f} {''.join(text.types[at]):9} {int(text.tokens[at]):4d} tokens, read by {share[at]:.2f} of the matched wheels; drawn: not read in one way"
            )

        by_item: dict[str, float] = defaultdict(float)
        for at, word in enumerate(text.types):
            for item in set(drawn.sources[name].get(word, ())):
                by_item[item] += excess[at]
        print(
            "    by item a word's pieces are cut from (a word of two items counts for both): "
            + "; ".join(f"{item} {value:+.1f}" for item, value in sorted(by_item.items(), key=lambda one: -one[1])[:12])
        )

    print(f"  one item rubbed out on every wheel: the drawn wheel against {len(left)} matched wheels")
    for item in NAMED:
        for name in VOYNICH:
            against = DC.Against(drawn.without[item, name], tuple(read.without[item, name] for read in left))
            print(f"    without {item:9} {name:8} {against.shown('wheels')}{shown_lead(against)}")

    print(
        "  the drawn wheel without one item of rings 3 and 4 (clean / rest zl / rest it; with all: "
        + " / ".join(str(drawn.scores[name]) for name in VOYNICH)
        + "):"
    )
    rubbed = sorted(
        {item for item, _ in drawn.without if item != ALL_NAMED}, key=lambda item: drawn.without[item, DC.REST_ZL]
    )
    print(
        "    "
        + "; ".join(f"{item} {' / '.join(str(drawn.without[item, name]) for name in VOYNICH)}" for item in rubbed)
    )


def lead_of(against) -> float:
    return against.drawn / statistics.mean(against.dealt)


def z_of(against) -> float:
    spread = statistics.pstdev(against.dealt)
    return (against.drawn - statistics.mean(against.dealt)) / spread if spread else 0.0


def shown_lead(against) -> str:
    return f"; lead {lead_of(against):.3f}, z {z_of(against):+.2f}"


def in_processes(work, jobs: list, processes: int) -> list:
    """
    Every job in a forked process of its own (a wheel is installed once per process; the parent never cuts the wheel,
    and the texts it holds are inherited), `processes` at a time.
    """
    context = multiprocessing.get_context("fork")
    found = []
    with context.Pool(processes, maxtasksperchild=1) as pool:
        for at, one in enumerate(pool.imap(work, jobs, chunksize=1), 1):
            found.append(one)
            if at % 100 == 0:
                print(f"  {at} of {len(jobs)} jobs done", file=sys.stderr, flush=True)
    return found


def dial_count():
    if "dial_count" not in sys.modules:
        spec = importlib.util.spec_from_file_location("dial_count", DIAL_COUNT)
        module = importlib.util.module_from_spec(spec)
        sys.modules["dial_count"] = module
        spec.loader.exec_module(module)
    return sys.modules["dial_count"]


DC = dial_count()
MAIN = next(variant for variant in DC.VARIANTS if variant.name == MAIN_NAME)
VOYNICH = (DC.CLEAN, DC.REST_ZL, DC.REST_IT)
NAMED = (*NAMED_ITEMS, ALL_NAMED)
TAIL_MEASURES = ("standings", "letters", "pieces")
TEXTS: dict[str, Text] = {}
VOCABULARY: dict[Word, int] = {}


@dataclass
class Tables:
    """Per disc [knife][piece of the vocabulary] how many letters give the piece; column 0, "no piece", is one."""

    letters: dict[int, np.ndarray]

    @classmethod
    def of(cls, dial, counts, vocabulary: dict[Word, int]) -> Tables:
        letters = {}
        for disc in DC.DISCS:
            letters[disc] = np.zeros((len(dial.knives[disc]), len(vocabulary) + 1), dtype=np.int32)
            for index in range(len(dial.knives[disc])):
                given: dict[Word, set[int]] = defaultdict(set)
                for place, piece in enumerate(pieces_under(dial, counts, disc, index)):
                    if piece is not None:
                        given[piece].add(place % DC.SIGNS)
                for piece, signs in given.items():
                    if piece in vocabulary:
                        letters[disc][index, vocabulary[piece]] = len(signs)
            letters[disc][:, 0] = 1
        return cls(letters)


@dataclass
class Text:
    """
    A text for the fast count: its word types and their tokens, and every cut of a type into one to three pieces as
    ids of the vocabulary shared by all the texts (0: no piece), the cuts of a type together.
    """

    words: Counter
    types: tuple[Word, ...]
    tokens: np.ndarray
    word: np.ndarray
    pieces: np.ndarray

    @classmethod
    def of(cls, words: Counter, vocabulary: dict[Word, int]) -> Text:
        types = tuple(sorted(words))
        rows = []
        for index, word in enumerate(types):
            for split in DC.dial_table().splits_of(word, DC.MOST_STEPS):
                ids = [vocabulary.setdefault(piece, len(vocabulary) + 1) for piece in split]
                rows.append((index, *ids, *[0] * (DC.MOST_STEPS - len(ids))))
        found = np.array(rows, dtype=np.int64).reshape(-1, 1 + DC.MOST_STEPS)
        return cls(words, types, np.array([words[word] for word in types]), found[:, 0], found[:, 1:])


@dataclass(frozen=True)
class WriteJob:
    wheel: str
    programs: int
    shares: tuple[float, ...]
    tails: bool


@dataclass(frozen=True)
class Written:
    name: str
    wheel: str
    tails: bool
    share: float
    put: int
    program: str
    words: Counter


@dataclass(frozen=True)
class WheelJob:
    wheel: str
    nearest: bool
    texts: tuple[str, ...]
    without: tuple[str, ...]
    tails: bool


@dataclass
class Read:
    """What one wheel read: per text its best number; for the Voynich texts the program and which types it read."""

    wheel: str
    nearest: bool
    scores: dict[str, int]
    programs: dict[str, object]
    alone: dict[str, np.ndarray]
    without: dict[tuple[str, str], int]
    tails: dict[tuple[str, str, str], float]
    next_best: dict[str, list[str]]
    sources: dict[str, dict[Word, tuple[str, ...]]] = dataclasses.field(default_factory=dict)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
