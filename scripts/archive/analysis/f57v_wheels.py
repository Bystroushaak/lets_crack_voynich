"""
Devices built on the wheel of f57v, as one family with parameters, searched by brute force against control wheels.

Question. RemoteFox, 5 Oct 2026: f57v is the key; the centre says "make a wheel, and one more permutation on
top"; the cross says what to do when which quarter comes out. Build the rings as they are (scripts/f57v_wheel.py),
make many devices that differ only in how the page is READ, and let them grind. Does any reading of the real
wheel write text nearer to the manuscript than the same reading of a wheel with other content?

The family. The content is fixed by the page; a member is a reading, written as a code of ten fields
unit-select-pointer-step-move-rest-order-programme-half-schedule, e.g. l-P134-m-g-b-l-0321-v-0-0:
  unit       l letter (the 17 commonest letters of the text take the 17 places in alphabetical order),
             s syllable, w word (the 68 commonest take the 68 marks by rank; what has no place is not written)
  select     M   the mark of the row itself (the row against a copy of itself); a word of the text = a word
             W r the whole item of ring r standing against the mark; a unit = a written piece
             J r the same, the items of one word of the text written together
             P abc the beginning of the item of ring a, the core of ring b, the ending of ring c at one mark
             T abc three units: beginning by the first from ring a, core by the second from b, ending from c
             X r two units as coordinates: the first turns the wheel by its place, the second is read on ring r
  pointer    m read under the mark; x read mirrored about the axis of the two hands that reach the rings
  step       what moves the state k: n nothing, p every written piece, w every word of the text, l every line,
             g the last glyph just written (its place in the row, 0 when it has none: self-synchronising),
             u the unit just written (its place)
  move       what k moves: q the quarter (along the order), t the ring read (rigidly, by the angle of k marks),
             b both
  rest       when k returns to 0: l line, p paragraph, g page (30 lines), n never
  order      the order of the four quarters (4! = 24); 0321 is the one read from the hands on 5 Oct 2026
  programme  what happens when a quarter comes out: n nothing; c read in the quarter its figure points at (the
             next of the order); w swap the quarters in pairs of the order; o every second quarter of the order
             is read on the opposite side of the wheel; b every second is read backwards (place 17 for 1);
             r every second takes the next ring; v by the view of its figure: front as it stands, back on the
             opposite side, profile to the right one quarter clockwise, profile to the left one against
  half       what the half with p at the ninth place does: 0 nothing, b row backwards, o opposite side,
             r next ring, x the piece written backwards
  schedule   the column of f49v as settings by line (coordinator, 5 Oct): 0 off; else two letters. Line k of a
             page sets k to the place of the k-th sign of p o r y e @140 (9, 1, 4 or 12, 15), counted through
             paragraphs. First letter = what e and the little arc do: k keep the last setting, r rest (0),
             q next quarter (e one, the arc two). Second = which form of the cycle: a "f, r at place 4" (half
             A forced), b "p, r at place 12" (half B forced), c the first cycle of a page a, the others b.
One rule for all members; nothing is fitted per member. The family has 66 306 240 codes after dropping
parameters that cannot matter (no step: no move, no rest); it is sampled, never enumerated.

Two conditions before measuring. (a) Reading back: the written text (after the gluing habit) is read with the
wheel alone, the state followed as the rules say; a unit counts when every reading that remains gives it (up to four readings of a word are followed). Columns:
covered (letters of the input the page has room for), read (written units read back), back (letters of the
whole input that return), cost (units lost for one damaged glyph, one in every 50th word). A member passes at
read >= 0.8; the counts at 0.3, 0.5 and 0.95 are printed too. (b) Material: every written piece is a mark, an item, or parts of items of the wheel (checked on
the pieces written; column made), and the code says which.

The sieve (own light code, 8 numbers on the first 2000 written words, free variants merged, words with a glyph
the transliteration cannot write left out as in the manuscript's text): seam (bits the last glyph of a word
says about the first glyph of the next inside a line, minus the same after shuffling), four commonest cores
(word_parts.core), word-bigram gain (bits one word says about the next, minus the same with the words shuffled
inside the line, the first and the last word of the line kept in place: without that the edges of the line,
rich in words written once, make the manuscript come out below zero), word length and its spread, different words, the share of them written once, the share of
words with a glyph rarer than 0.1 % of the manuscript's glyphs. Reference: language B by the same code in
windows of 2000 words, pages taken alternately: the odd half to choose, the even half to judge. Distance of a
text = mean over the 8 measures of |value - mean of the half| / spread of its windows (floored at 5 % of the
mean, capped at 10); hits = measures within 3 spreads.

The gluing habit, the one table read off the manuscript (odd pages of B): a piece of one or two glyphs is
written together with the next word with the share by the first glyph of that word. Measured here on pairs
where the short piece is not one of the beginnings o q d y s qo, so that ordinary words are not counted
(docs/FACTS.md P48 measures the same on the cut corpus, which is being rebuilt).

Controls, the point: the same members on control wheels (shuffled, replaced, common row; several of each).
Two checks before any measuring, on the page itself:
  examples   the groups "one to three marks + word" of rings 1 and 3: marks as coordinates (the last the place,
             the ones before it the state), read by each member in one stated position (the best of the four
             quarters for all groups); hits = the word found, or its beginning, core, ending
             and the other reading (docs/pozorovani/f57v_polozky_cteni.md): the marks as a record of the state
             after the word before them (step g; is the mark the wheel then points at one of the marks?)
  f49v       with the schedule on: do the pieces a member can write in the setting of the sign of line k hold
             the parts of the words of line k of f49v more than with the signs shuffled among the lines
             (the control of T5); planted control: half of the words replaced by pieces of the setting

Pitfalls kept: one rule for all; the best members are chosen on the odd half and judged on the even, and the page
is compared with the control wheels three times: among members that pass reading back, among those that read at
least 0.3, and among all (the last says how the material looks, not that a cipher was found); the number
of members tried is printed with the best; no table from the manuscript's text but the gluing habit and the
list of glyphs. Not merged: the wheel's glyphs are raw EVA; merging happens only before measuring.

Run from data/:
  pilot (wheel, reference, both checks, a few hundred members on three texts with the controls, resumable):
    PYTHONPATH=../scripts uv run --project .. python ../scripts/f57v_wheels.py pilot > f57v_wheels_run.txt
  full search (one process, resumable, appends to f57v_wheels_full.tsv; members=, wheels= and texts= optional;
  about 136 ms a run on the Raspberry Pi with three other jobs, a member is 26 runs: an hour for 1 000 members):
    PYTHONPATH=../scripts uv run --project .. python ../scripts/f57v_wheels.py full members=20000 > f57v_wheels_full_run.txt
  the same split among processes, each with its own table (part=1/3, part=2/3, part=3/3), then `report full`:
    PYTHONPATH=../scripts uv run --project .. python ../scripts/f57v_wheels.py full members=20000 part=1/3 > f57v_wheels_full_run_1.txt
  the tables again from what is stored: ... f57v_wheels.py report [full]
"""

from __future__ import annotations

import re
import sys
import math
import time
import random
import functools
import itertools
import statistics
from pathlib import Path
from word_parts import core
from q_marker import LOCUS
from word_parts import split
from q_marker import tokenize
from f57v_wheel import PLACES
from f57v_wheel import GLYPHS
from f57v_wheel import shuffled
from f57v_wheel import replaced
from f57v_wheel import describe
from f57v_wheel import CANDIDATE
from q_marker import PAGE_VAR
from collections import Counter
from f57v_wheel import page_wheel
from dataclasses import dataclass
from q_marker import PAGE_HEADER
from f57v_wheel import with_common_row

TRANSLITERATION = Path("ZL3b-n.txt")
TABLE = Path("f57v_wheels.tsv")
FULL_TABLE = Path("f57v_wheels_full.tsv")
READ_RINGS = (1, 3, 4)
READINGS = 4
MARKS = PLACES * 4
UNITS = "lsw"
SELECTS = ("M",) + tuple(f"{kind}{ring}" for kind in "WJX" for ring in READ_RINGS) + tuple(kind + "".join(map(str, rings)) for kind in "PT" for rings in itertools.permutations(READ_RINGS))
POINTERS = "mx"
STEPS = "npwlgu"
MOVES = "qtb"
RESTS = "lpgn"
ORDERS = tuple(itertools.permutations(range(4)))
PROGRAMMES = "ncwobrv"
HALVES = "0borx"
SCHEDULES = ("0",) + tuple(reading + form for reading in "krq" for form in "abc")
CYCLE = ("p", "o", "r", "y", "e", "@140;")
SIGN_PLACES = {"f": 8, "p": 8, "o": 0, "r": 3, "@192;": 11, "y": 14, "k": 6, "d": 2}
SIGN_FORMS = {"f": "a", "r": "a", "p": "b", "@192;": "b"}
PAGE_LINES = 30
TAKEN = 40000
OUTPUT = 3600
SAMPLE = 2000
SHORT = 2
ERRORS = 50
PASSES = 0.8
FLOORS = (0.3, 0.5, 0.8, 0.95)
SHUFFLES = 3
RARE = 0.001
SPREAD_FLOOR = 0.05
FAR = 10.0
NEAR = 3.0
BEGINNINGS = {("o",), ("q",), ("d",), ("y",), ("s",), ("q", "o")}
PAIR_FLOOR = 5
PILOT_TEXTS = ("frm_cent_nouvelles_nouvelles_1", "mdu_ars_moriendi_1488", "occitan_legenda_aurea_tausend")
PILOT_MEMBERS = 240
PILOT_CONTROLS = 4
PANEL = 8
EXAMPLE_MEMBERS = 3000
LINE_MEMBERS = 2000
LINE_SHUFFLES = 500
PLANTED = 60
SEED = 57
VARIANTS = {"t": "k", "f": "p", "cth": "ckh", "cfh": "cph", "sh": "ch"}
MEASURES = ("seam", "cores4", "gain", "length", "spread", "kinds", "once", "rare")
COLUMNS = ("code", "wheel", "text", "covered", "read", "back", "cost", "made", "pieces", "words", *MEASURES, "dist_odd", "dist_even", "hits_even")
VOWELS = "aeiouy"

Word = tuple[str, ...]
Key = tuple[int, int, str]
Line = list[Word]


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "pilot"
    options = dict(arg.split("=") for arg in sys.argv[2:] if "=" in arg)
    book = Manuscript()
    if mode == "pilot":
        describe(page_wheel())
        print_family()
        print_capacity()
        print_reference(book)
        check_examples(book)
        check_f49v(book)
        search(book, TABLE, pilot_members(), PILOT_TEXTS, PILOT_CONTROLS, panel=True)
        report(book, [TABLE])
    elif mode == "full":
        members = sample(int(options.get("members", 20000)), random.Random(SEED + 1))
        names = tuple(options["texts"].split(",")) if "texts" in options else PILOT_TEXTS[:2]
        part, parts = map(int, options.get("part", "1/1").split("/"))
        table = FULL_TABLE if parts == 1 else FULL_TABLE.with_name(f"{FULL_TABLE.stem}_{part}.tsv")
        search(book, table, members[part - 1 :: parts], names, int(options.get("wheels", PILOT_CONTROLS)), panel=False)
        report(book, [table])
    elif mode == "report":
        report(book, sorted(Path(".").glob(f"{FULL_TABLE.stem}*.tsv")) if "full" in sys.argv[2:] else [TABLE])
    elif mode == "examples":
        check_examples(book)
    elif mode == "f49v":
        check_f49v(book)
    else:
        raise ValueError(f"unknown mode {mode}")


def print_family() -> None:
    plain = sum(1 for step in STEPS for move in MOVES for rest in RESTS if canonical_state(step, move, rest, "0") == (step, move, rest))
    scheduled = sum(1 for step in STEPS for move in MOVES for rest in RESTS if canonical_state(step, move, rest, "ka") == (step, move, rest))
    size = len(UNITS) * len(SELECTS) * len(POINTERS) * len(ORDERS) * len(PROGRAMMES) * len(HALVES) * (plain + scheduled * (len(SCHEDULES) - 1))
    print(f"\nTHE FAMILY: {size} codes ({len(UNITS)} units x {len(SELECTS)} selections x {len(POINTERS)} pointers x {len(ORDERS)} orders x {len(PROGRAMMES)} programmes x {len(HALVES)} half switches x ({plain} states without the schedule + {len(SCHEDULES) - 1} schedules x {scheduled} states))")
    print(f"  selections: {' '.join(SELECTS)}")
    print(f"  the order read from the hands on 5 Oct 2026 (guess): {''.join(map(str, CANDIDATE))}")


def print_capacity() -> None:
    """
    Why most members cannot be read back: how many different things stand against the seventeen marks of a quarter.
    """
    wheel = page_wheel()
    print("\nROOM ON THE PAGE: different items under the 17 marks of each quarter (17 would be needed to tell 17 units apart)")
    print(f"  {'':<34}" + "".join(f"{f'quarter {q + 1}':>11}" for q in range(4)) + f"{'all 68 marks':>14}")
    plain = lambda select: Device(Member("l", select, "m", "n", "q", "l", (0, 1, 2, 3), "n", "0", "0"), wheel)
    rows = [(f"ring {ring}: whole item", plain(f"W{ring}")) for ring in READ_RINGS] + [("beginning 1 + core 3 + ending 4", plain("P134")), ("the row itself", plain("M"))]
    for label, device in rows:
        quarters = [{device.encode((0, shift, ""), (place,)) for place in range(PLACES)} for shift in range(4)]
        print(f"  {label:<34}" + "".join(f"{len(found):>11}" for found in quarters) + f"{len(set.union(*quarters)):>14}")


def pilot_members() -> list[Member]:
    return sample(PILOT_MEMBERS, random.Random(SEED))


def sample(count: int, rng: random.Random) -> list[Member]:
    """
    Members drawn evenly over every parameter, except that half of them have the order read from the hands and
    six in ten have the schedule off; the same seed gives the same members.
    """
    found: dict[str, Member] = {}
    while len(found) < count:
        order = CANDIDATE if rng.random() < 0.5 else rng.choice(ORDERS)
        schedule = "0" if rng.random() < 0.6 else rng.choice(SCHEDULES[1:])
        step, move, rest = canonical_state(rng.choice(STEPS), rng.choice(MOVES), rng.choice(RESTS), schedule)
        member = Member(rng.choice(UNITS), rng.choice(SELECTS), rng.choice(POINTERS), step, move, rest, order, rng.choice(PROGRAMMES), rng.choice(HALVES), schedule)
        found.setdefault(member.code, member)
    return list(found.values())


def canonical_state(step: str, move: str, rest: str, schedule: str) -> tuple[str, str, str]:
    if step == "l" and rest == "l":
        step = "n"
    if step == "n":
        rest = "l"
    if step == "n" and schedule == "0":
        move = "q"
    return step, move, rest


def order_panel(members: list[Member]) -> list[Member]:
    """
    A few members in which the order of the quarters matters, each in all 24 orders (real wheel only).
    """
    bases = [m for m in members if m.programme in "cwv" and m.move in "qb" and m.step in "pgu" and m.schedule == "0"][:PANEL]
    return [Member(m.unit, m.select, m.pointer, m.step, m.move, m.rest, order, m.programme, m.half, m.schedule) for m in bases for order in ORDERS]


def search(book: Manuscript, table: Path, members: list[Member], names: tuple[str, ...], controls: int, panel: bool) -> None:
    wheels = control_wheels(book, controls)
    done = {tuple(line.split("\t")[:3]) for line in table.read_text().splitlines()[1:]} if table.exists() else set()
    if not table.exists():
        table.write_text("\t".join(COLUMNS) + "\n")

    jobs = [(label, wheel, member) for label, wheel in wheels.items() for member in members]
    if panel:
        jobs += [("page", wheels["page"], member) for member in order_panel(members) if member not in members]

    started, made = time.time(), 0
    with table.open("a") as out:
        for label, wheel, member in jobs:
            if all((member.code, label, name) in done for name in names):
                continue

            device = Device(member, wheel)
            for name in names:
                if (member.code, label, name) in done:
                    continue

                row = run(book, device, name)
                out.write("\t".join([member.code, label, name] + [shown(row[column]) for column in COLUMNS[3:]]) + "\n")
                out.flush()
                made += 1
    seconds = time.time() - started
    print(f"\nSEARCH: {len(members)} members, {len(wheels)} wheels, {len(names)} texts; {made} runs made now in {seconds:.0f} s" + (f" ({seconds / made * 1000:.0f} ms a run)" if made else ""))


def control_wheels(book: Manuscript, count: int) -> dict[str, object]:
    real = page_wheel()
    wheels = {"page": real}
    for k in range(count):
        wheels[f"shuffled{k}"] = shuffled(real, random.Random(f"shuffled{k}"))
        wheels[f"replaced{k}"] = replaced(real, random.Random(f"replaced{k}"), book.kinds, book.alone)
        wheels[f"common{k}"] = with_common_row(real, random.Random(f"common{k}"), book.common)
    return wheels


def run(book: Manuscript, device: Device, name: str) -> dict[str, float]:
    plan = layout(name, device.member.unit, device.grouping)
    written = write(device, plan, book.glue, random.Random(name))
    clean = read_back(device, plan, written)
    damaged_text, damaged = with_damage(written, device.wheel, random.Random(name + "damage"))
    after = read_back(device, plan, damaged_text)
    units = sum(len(chunk.addresses) for line in plan.lines for chunk in line.chunks)
    pieces = {piece for line in written for _, parts in line for piece, _ in parts}
    values = measured([[word for word, _ in line] for line in written], book)
    return {
        "covered": plan.covered / plan.letters,
        "read": clean[0] / max(units, 1),
        "back": clean[1] / plan.letters,
        "cost": (clean[0] - after[0]) / max(damaged, 1),
        "made": sum(device.is_material(piece) for piece in pieces) / max(len(pieces), 1),
        "pieces": len(pieces),
        **values,
        "dist_odd": distance(values, book.reference["odd"])[0],
        "dist_even": distance(values, book.reference["even"])[0],
        "hits_even": distance(values, book.reference["even"])[1],
    }


def write(device: Device, plan: Layout, glue: dict[str, float], rng: random.Random) -> list[list[tuple[Word, list[tuple[Word, Chunk]]]]]:
    """
    The text as written: lines of written words, each with the pieces glued into it and the chunk of every piece.
    """
    member, k, out = device.member, 0, []
    for line in plan.lines:
        k = device.state_at_line(k, line)
        setting = device.setting(line.number)
        written: list[tuple[Word, list[tuple[Word, Chunk]]]] = []
        short = False
        for chunk in line.chunks:
            piece = device.encode(device.key(k, setting), chunk.addresses)
            if piece is None:
                continue

            if short and rng.random() < glue.get(piece[0], glue[""]):
                written[-1] = (written[-1][0] + piece, written[-1][1] + [(piece, chunk)])
            else:
                written.append((piece, [(piece, chunk)]))
            short = len(piece) <= SHORT
            k = device.state_after(k, piece, chunk.addresses, chunk.closes if member.step == "w" else False)
        out.append(written)
    return out


def read_back(device: Device, plan: Layout, written: list[list[tuple[Word, list[tuple[Word, Chunk]]]]]) -> tuple[int, int]:
    """
    Units and letters that return when the written words are read with the wheel alone.
    """
    k, units, letters = 0, 0, 0
    knows_words = device.grouping == "word"
    for line, words in zip(plan.lines, written):
        k = device.state_at_line(k, line)
        setting = device.setting(line.number)
        for word, parts in words:
            readings, k = read_word(device, word, k, setting, knows_words)
            truth = sum((chunk.addresses for _, chunk in parts), ())
            sizes = sum((chunk.sizes for _, chunk in parts), ())
            for at, address in enumerate(truth):
                if readings and all(len(reading) == len(truth) and reading[at] == address for reading in readings):
                    units += 1
                    letters += sizes[at]
    return units, letters


def read_word(device: Device, word: Word, k: int, setting: tuple[int, int, str], knows_words: bool) -> tuple[list[Word], int]:
    """
    One written word read as one piece, or as a short piece and the rest when it cannot be read whole; the
    readings that remain (units on which all of them agree count as read) and the state after it.
    """
    found = device.decode(device.key(k, setting), word)
    if found:
        return found, device.state_after(k, word, found[0], knows_words)

    for size in range(1, min(SHORT, len(word) - 1) + 1):
        head, tail = word[:size], word[size:]
        first = device.decode(device.key(k, setting), head)
        if not first:
            continue

        between = device.state_after(k, head, first[0], knows_words)
        second = device.decode(device.key(between, setting), tail)
        if second:
            return [a + b for a in first for b in second], device.state_after(between, tail, second[0], knows_words)

    return [], device.state_after(k, word, None, knows_words)


def with_damage(written: list, wheel, rng: random.Random) -> tuple[list, int]:
    glyphs = sorted({g for item in wheel.items for g in item.glyphs})
    out, damaged, seen = [], 0, 0
    for line in written:
        out.append([])
        for word, parts in line:
            seen += 1
            if seen % ERRORS == 0:
                at = rng.randrange(len(word))
                word = word[:at] + (rng.choice([g for g in glyphs if g != word[at]]),) + word[at + 1 :]
                damaged += 1
            out[-1].append((word, parts))
    return out, damaged


@functools.lru_cache(maxsize=64)
def layout(name: str, unit: str, grouping: str | int) -> Layout:
    """
    The input laid out in pages, paragraphs and lines of chunks (a chunk is what becomes one written piece),
    the same for every member with the same unit and grouping.
    """
    words = text_words(name)
    units = [[w] if unit == "w" else list(w) if unit == "l" else syllabify(w, VOWELS) for w in words]
    counted = Counter(u for word in units for u in word)
    if unit == "l":
        addresses = {u: place for place, u in enumerate(sorted(u for u, _ in counted.most_common(PLACES)))}
    else:
        addresses = {u: rank for rank, (u, _) in enumerate(counted.most_common(MARKS))}

    chunks, seen, covered = [], 0, 0
    if grouping == "word":
        for word in units:
            seen += sum(map(len, word))
            known = [u for u in word if u in addresses]
            if known:
                chunks.append(Chunk(tuple(addresses[u] for u in known), tuple(map(len, known)), True, seen))
    else:
        open_chunk: list[tuple[int, int]] = []
        for word in units:
            for at, u in enumerate(word):
                seen += len(u)
                if u not in addresses:
                    continue

                open_chunk.append((addresses[u], len(u)))
                if len(open_chunk) == grouping:
                    chunks.append(Chunk(tuple(a for a, _ in open_chunk), tuple(n for _, n in open_chunk), at == len(word) - 1, seen))
                    open_chunk = []

    rng = random.Random(name)
    lines, at = [], 0
    while at < min(len(chunks), OUTPUT):
        for k in range(rng.randint(3, 8)):
            size = rng.randint(7, 12)
            lines.append(TextLine(chunks[at : at + size], len(lines) % PAGE_LINES, k == 0))
            at += size
    used = [chunk for line in lines for chunk in line.chunks]
    return Layout(lines, used[-1].upto, sum(sum(chunk.sizes) for chunk in used))


@functools.lru_cache(maxsize=16)
def text_words(name: str) -> tuple[str, ...]:
    return tuple(w for w in read_text(name) if w)[:TAKEN]


def read_text(name: str) -> list[str]:
    from lm_gain import read_text as period_text

    return period_text(name)


def syllabify(word: str, vowels: str) -> list[str]:
    from syllable_id import syllabify as cut

    return cut(word, vowels)


def measured(lines: list[Line], book: Manuscript) -> dict[str, float]:
    """
    The eight numbers of the sieve on the first SAMPLE words of a text given as lines of words (raw glyphs):
    words with a glyph that has no letter are counted by `rare` and left out, free variants are merged.
    """
    kept: list[Line] = []
    total = rare = 0
    for line in lines:
        if total >= SAMPLE:
            break

        line = line[: SAMPLE - total]
        total += len(line)
        rare += sum(any(g not in book.usual for g in word) for word in line)
        kept.append([merged(word) for word in line if not any(g.startswith("@") or g == "?" for g in word)])

    words = [word for line in kept for word in line]
    if len(words) < 50:
        return {"words": len(words), **{name: float("nan") for name in MEASURES}}

    pairs = [(a, b) for line in kept for a, b in zip(line, line[1:])]
    rng = random.Random(len(words))
    seam = information([(a[-1], b[0]) for a, b in pairs]) - statistics.fmean(information(list(zip([a[-1] for a, _ in pairs], rng.sample([b[0] for _, b in pairs], len(pairs))))) for _ in range(SHUFFLES))
    mixed = []
    for _ in range(SHUFFLES):
        moved = [line[:1] + rng.sample(line[1:-1], len(line) - 2) + line[-1:] if len(line) > 3 else line for line in kept]
        mixed.append(information([(a, b) for line in moved for a, b in zip(line, line[1:])]))
    counts = Counter(words)
    cores = Counter(core(word) for word in words)
    lengths = [len(word) for word in words]
    return {
        "words": len(words),
        "seam": seam,
        "cores4": sum(n for _, n in cores.most_common(4)) / len(words),
        "gain": information(pairs) - statistics.fmean(mixed),
        "length": statistics.fmean(lengths),
        "spread": statistics.pstdev(lengths),
        "kinds": len(counts) * SAMPLE / len(words),
        "once": sum(1 for n in counts.values() if n == 1) / len(counts),
        "rare": rare / total,
    }


def merged(word: Word) -> Word:
    return tuple("i" if glyph[0] == "i" else VARIANTS.get(glyph, glyph) for glyph in word)


def information(pairs: list[tuple]) -> float:
    if not pairs:
        return 0.0

    both, left, right, n = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs), len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in both.items())


def distance(values: dict[str, float], reference: dict[str, tuple[float, float]]) -> tuple[float, int]:
    """
    Mean distance from a half of the manuscript in spreads of its windows, and how many measures are near.
    """
    far = []
    for name in MEASURES:
        mean, spread = reference[name]
        value = values[name]
        far.append(FAR if math.isnan(value) else min(abs(value - mean) / max(spread, SPREAD_FLOOR * abs(mean), 1e-3), FAR))
    return statistics.fmean(far), sum(d <= NEAR for d in far)


def print_reference(book: Manuscript) -> None:
    print(f"\nREFERENCE: language B, text of paragraphs, by the code of the sieve in windows of {SAMPLE} words (mean and spread of the windows)")
    print(f"  {'':<10}{'windows':>8}" + "".join(f"{name:>16}" for name in MEASURES))
    for label, found in book.reference.items():
        print(f"  {label:<10}{book.windows[label]:>8}" + "".join(f"{found[name][0]:>9.3f} ±{found[name][1]:<5.3f}" for name in MEASURES))
    odd_to_even = distance({name: book.reference["odd"][name][0] for name in MEASURES}, book.reference["even"])
    print(f"  the odd half against the even half: distance {odd_to_even[0]:.2f}, {odd_to_even[1]} of {len(MEASURES)} measures near; language A against the even half of B: distance {book.other[0]:.2f}, {book.other[1]} near")
    print("  the gluing habit (odd pages of B): share of short pieces written together with the next word, by its first glyph")
    print("    " + "  ".join(f"{glyph or 'any'} {share:.2f}" for glyph, share in sorted(book.glue.items(), key=lambda item: -item[1])))


def check_examples(book: Manuscript) -> None:
    """
    The groups "marks + word" as worked examples: each member reads the marks as coordinates and should find
    the word; the same on control wheels, whose groups are found by the same rule.
    """
    rng = random.Random(SEED + 2)
    members = []
    while len(members) < EXAMPLE_MEMBERS:
        select = rng.choice([s for s in SELECTS if s[0] in "WPXT"])
        members.append(Member("l", select, rng.choice(POINTERS), "n", rng.choice(MOVES), "l", CANDIDATE if rng.random() < 0.5 else rng.choice(ORDERS), rng.choice(PROGRAMMES), rng.choice(HALVES), "0"))
    members = list({m.code: m for m in members}.values())
    wheels = control_wheels(book, PILOT_CONTROLS)
    print(f"\nWORKED EXAMPLES: the groups 'marks + word' of rings 1 and 3 read as coordinates by {len(members)} members (selections W, P, X, T; one stated position for all groups, the best of four)")
    print("  a hit = the word itself; parts = its beginning, core and ending found (of those that are not empty)")
    print(f"  {'wheel':<12}{'groups':>7}{'with places':>12}{'members with a hit':>20}{'most hits':>10}{'mean parts':>11}{'most parts':>11}")
    rows = {}
    for label, wheel in wheels.items():
        groups = wheel.groups()
        usable = [g for g in groups if all(len(mark) == 1 and mark[0] in wheel.places for mark in g.marks)]
        scores = [example_hits(Device(member, wheel), usable) for member in members]
        rows[label] = scores
        print(f"  {label:<12}{len(groups):>7}{len(usable):>12}{sum(1 for hits, _ in scores if hits):>20}{max(hits for hits, _ in scores):>10}{statistics.fmean(parts for _, parts in scores):>11.2f}{max(parts for _, parts in scores):>11}")
    real = rows["page"]
    others = [scores for label, scores in rows.items() if label != "page"]
    print(f"  control wheels with as many members with a hit as the page or more: {sum(sum(1 for h, _ in s if h) >= sum(1 for h, _ in real if h) for s in others)} of {len(others)}; with as high mean parts or higher: {sum(statistics.fmean(p for _, p in s) >= statistics.fmean(p for _, p in real) for s in others)} of {len(others)}")
    best = max(zip(real, members), key=lambda found: (found[0][0], found[0][1]))
    print(f"  the page's best member of {len(members)} tried: {best[1].code}, {best[0][0]} words and {best[0][1]} parts")
    print_state_records(wheels, members)
    candidate = [score for score, member in zip(real, members) if member.order == CANDIDATE]
    rest = [score for score, member in zip(real, members) if member.order != CANDIDATE]
    print(f"  the order read from the hands against the other orders, on the page: mean parts {statistics.fmean(p for _, p in candidate):.2f} ({len(candidate)} members) against {statistics.fmean(p for _, p in rest):.2f} ({len(rest)})")


def print_state_records(wheels: dict[str, object], members: list[Member]) -> None:
    """
    The other reading (docs/pozorovani/f57v_polozky_cteni.md): the marks record the state the device is in after
    the word BEFORE them. The state is set by the last glyph of that word (step g); the mark is the one of the
    row that then stands where the first place is read.
    """
    readers = list({(m.pointer, m.move, m.order, m.programme, m.half): Member("l", "W1", m.pointer, "g", m.move, "l", m.order, m.programme, m.half, "0") for m in members}.values())
    print(f"  the marks as a record of the state after the word before them ({len(readers)} readings of where the wheel then points; step g)")
    print(f"  {'wheel':<12}{'groups':>7}{'last glyph = last mark':>24}{'= any mark':>11}{'pointed mark = last mark: mean':>32}{'most':>6}{'= any mark: mean':>18}{'most':>6}")
    means = {}
    for label, wheel in wheels.items():
        groups = wheel.groups()
        plain = sum(g.before[-1:] == g.marks[-1] for g in groups), sum(g.before[-1:] in g.marks for g in groups)
        scores = [state_hits(Device(member, wheel), groups) for member in readers]
        means[label] = statistics.fmean(any_mark for _, any_mark in scores)
        print(f"  {label:<12}{len(groups):>7}{plain[0]:>24}{plain[1]:>11}{statistics.fmean(last for last, _ in scores):>32.2f}{max(last for last, _ in scores):>6}{means[label]:>18.2f}{max(any_mark for _, any_mark in scores):>6}")
    others = [mean for label, mean in means.items() if label != "page"]
    print(f"  control wheels where the pointed mark is one of the marks as often as on the page or more often: {sum(mean >= means['page'] for mean in others)} of {len(others)}")


def state_hits(device: Device, groups: list) -> tuple[int, int]:
    last = any_mark = 0
    for group in groups:
        state = device.state_after(0, group.before, None, False)
        mark = device.wheel.under(2, device.spot((state % MARKS, 0, ""), 0)[0]).glyphs
        last += mark == group.marks[-1]
        any_mark += mark in group.marks
    return last, any_mark


def example_hits(device: Device, groups: list) -> tuple[int, int]:
    best = (0, 0)
    for quarter in range(4):
        hits = parts = 0
        for group in groups:
            places = [device.wheel.places[mark[0]] for mark in group.marks]
            size = device.grouping if isinstance(device.grouping, int) else 1
            if len(places) < size and size == 3:
                continue

            chunk = tuple(quarter * PLACES + place for place in places[-min(size, len(places)) :])
            if len(chunk) < size:
                chunk = chunk * size
            state = sum(place + 1 for place in places[: len(places) - min(size, len(places))])
            piece = device.encode((state % MARKS, 0, ""), chunk)
            if piece is None:
                continue

            hits += piece == group.word
            parts += sum(1 for mine, theirs in zip(split(piece), split(group.word)) if theirs and mine == theirs)
        best = max(best, (hits, parts))
    return best


def check_f49v(book: Manuscript) -> None:
    """
    The column of f49v as a schedule: the setting of the sign of a line against the words of that line.
    """
    wheel = page_wheel()
    lines = [(sign, words) for sign, words in book.f49v if words]
    print(f"\nF49V: the column as a schedule of settings, {len(lines)} lines: {' '.join(sign for sign, _ in lines)}")
    print(f"  places on the wheel: {', '.join(f'{sign} {place + 1}' for sign, place in SIGN_PLACES.items())}; e and @140; (the little arc) by the reading; s and @164; set nothing (line left out)")
    print("  the cycle p o r y e arc restarts by lines, not by paragraphs; interruptions k, d, y are places too and are used as such")
    rng = random.Random(SEED + 3)
    members = []
    while len(members) < LINE_MEMBERS:
        select = rng.choice([s for s in SELECTS if s[0] in "WP"])
        members.append(Member("l", select, rng.choice(POINTERS), "n", rng.choice(MOVES), "l", CANDIDATE if rng.random() < 0.5 else rng.choice(ORDERS), rng.choice(PROGRAMMES), rng.choice(HALVES), rng.choice(SCHEDULES[1:])))
    members = list({m.code: m for m in members}.values())
    by_reading: dict[str, list[float]] = {}
    informative, planted = [], []
    for member in members:
        device = Device(member, wheel)
        keyed = [(key, words) for (sign, words), key in zip(lines, column_keys(member, [sign for sign, _ in lines])) if key is not None]
        share = shuffled_share(device, keyed, rng)
        if share is None:
            continue

        informative.append((share, member))
        by_reading.setdefault(member.schedule, []).append(share)
        if len(planted) < PLANTED:
            planted.append(shuffled_share(device, [(key, planted_words(device, key, words, rng)) for key, words in keyed], rng))
    shares = [share for share, _ in informative]
    print(f"  members tried {len(members)} (selections W and P, schedule on); the setting changes what can be written in {len(informative)} of them")
    print(f"  score = parts of the words of a line (beginning, core, ending; whole word three more) that the member can write in the setting of the line's sign; p = share of {LINE_SHUFFLES} shuffles of the signs among the lines with the same score or more")
    print(f"  {'schedule (e and arc / form)':<30}{'members':>8}{'p <= 0.05':>10}{'expected':>9}{'lowest p':>10}{'median p':>10}")
    for schedule in SCHEDULES[1:]:
        found = by_reading.get(schedule, [])
        if found:
            print(f"  {schedule:<30}{len(found):>8}{sum(p <= 0.05 for p in found):>10}{0.05 * len(found):>9.1f}{min(found):>10.3f}{statistics.median(found):>10.2f}")
    print(f"  {'all':<30}{len(shares):>8}{sum(p <= 0.05 for p in shares):>10}{0.05 * len(shares):>9.1f}{min(shares):>10.3f}{statistics.median(shares):>10.2f}")
    best = min(informative, key=lambda found: found[0])
    print(f"  the best of {len(informative)}: {best[1].code}, p {best[0]:.3f}; by chance the lowest of {len(informative)} would be about {1 / len(informative):.4f} or the floor of the shuffles {1 / (LINE_SHUFFLES + 1):.4f}")
    print(f"  planted control (half of the words of every line replaced by pieces of its setting, {len(planted)} members): p <= 0.05 in {sum(p <= 0.05 for p in planted if p is not None)}, median p {statistics.median(p for p in planted if p is not None):.3f}")


def column_keys(member: Member, signs: list[str]) -> list[Key | None]:
    """
    The setting of every line of f49v from its sign, as the schedule of the member reads it.
    """
    reading, form = member.schedule
    base, shift, cycle_form, out = 0, 0, "a", []
    for sign in signs:
        if sign in ("f", "p"):
            cycle_form, shift = SIGN_FORMS[sign], 0
        if sign in SIGN_PLACES:
            base = SIGN_PLACES[sign]
        elif sign in ("e", "@140;"):
            base = 0 if reading == "r" else base
            shift += (1 if sign == "e" else 2) if reading == "q" else 0
        else:
            out.append(None)
            continue

        out.append((base, shift % 4, cycle_form if form == "c" else form))
    return out


def shuffled_share(device: Device, keyed: list[tuple[Key, Line]], rng: random.Random) -> float | None:
    keys = [key for key, _ in keyed]
    scores = {key: [line_score(device, key, words) for _, words in keyed] for key in set(keys)}
    if all(len(set(column)) == 1 for column in zip(*scores.values())):
        return None

    real = sum(scores[key][at] for at, key in enumerate(keys))
    as_good = 0
    for _ in range(LINE_SHUFFLES):
        moved = rng.sample(keys, len(keys))
        as_good += sum(scores[key][at] for at, key in enumerate(moved)) >= real
    return (as_good + 1) / (LINE_SHUFFLES + 1)


def line_score(device: Device, key: Key, words: Line) -> int:
    whole, parts = device.reachable(key)
    return sum(3 * (word in whole) + sum(1 for at, part in enumerate(split(word)) if part and part in parts[at]) for word in words)


def planted_words(device: Device, key: Key, words: Line, rng: random.Random) -> Line:
    whole = sorted(device.reachable(key)[0])
    return [rng.choice(whole) if whole and at % 2 == 0 else word for at, word in enumerate(words)]


def report(book: Manuscript, tables: list[Path]) -> None:
    rows = [dict(zip(COLUMNS, line.split("\t"))) for table in tables for line in table.read_text().splitlines()[1:]]
    for row in rows:
        for column in COLUMNS[3:]:
            row[column] = float(row[column])
    by_wheel: dict[str, dict[str, list[dict]]] = {}
    for row in rows:
        by_wheel.setdefault(row["wheel"], {}).setdefault(row["code"], []).append(row)
    texts = sorted({row["text"] for row in rows})
    whole = {label: {code: mine for code, mine in codes.items() if len(mine) == len(texts)} for label, codes in by_wheel.items()}
    common = set.intersection(*(set(codes) for codes in whole.values()))
    print(f"\nRESULTS from {', '.join(map(str, tables))}: {len(rows)} runs, {len(texts)} texts, {len(whole)} wheels; {len(common)} members measured on every wheel and text (medians over the texts below)")
    if not common:
        return

    members = {label: {code: med(whole[label][code]) for code in common} for label in sorted(whole, key=lambda name: (name != "page", name))}
    print("\n  CONDITION (a), READING BACK: members that read back at least the given share of the units they wrote")
    print(f"  {'wheel':<12}" + "".join(f"{f'read >= {floor}':>13}" for floor in FLOORS) + f"{'median read':>13}{'best read':>11}{'median back':>13}{'best back':>11}{'cost: median':>14}{'made: lowest':>14}")
    for label, mine in members.items():
        found = list(mine.values())
        print(f"  {label:<12}" + "".join(f"{sum(r['read'] >= floor for r in found):>13}" for floor in FLOORS) + f"{statistics.median(r['read'] for r in found):>13.2f}{max(r['read'] for r in found):>11.2f}{statistics.median(r['back'] for r in found):>13.2f}{max(r['back'] for r in found):>11.2f}{statistics.median(r['cost'] for r in found):>14.2f}{min(r['made'] for r in found):>14.2f}")
    for floor in (PASSES, FLOORS[0], 0.0):
        print_against_controls(members, floor)
    print_best(members["page"], len(common))
    print_by_parameter(members["page"])
    print_orders(by_wheel["page"], texts)


def print_against_controls(members: dict[str, dict[str, dict]], floor: float) -> None:
    """
    The best members of the page against the best members of every control wheel, among those that read back at
    least the floor; chosen on the odd half of B, judged on the even half.
    """
    chosen = {label: sorted((row for row in mine.values() if row["read"] >= floor), key=lambda row: row["dist_odd"]) for label, mine in members.items()}
    title = f"members with read >= {floor}" if floor else "ALL members, the reading condition dropped (such a device need not be a cipher)"
    print(f"\n  THE SIEVE, PAGE AGAINST CONTROL WHEELS: {title}; lower distance = nearer to the manuscript")
    real = chosen["page"]
    if len(real) < 2:
        print(f"    the page has {len(real)} such member{'s' if len(real) != 1 else ''}: nothing to compare" + (f" ({real[0]['code']}, distance {real[0]['dist_even']:.2f})" if real else ""))
        return

    five = lambda found: statistics.fmean(row["dist_even"] for row in found[:5])
    print(f"    {'wheels':<10}{'members':>18}{'best':>24}{'mean of the five best':>30}{'median':>24}")
    print(f"    {'page':<10}{len(real):>18}{real[0]['dist_even']:>24.2f}{five(real):>30.2f}{statistics.median(r['dist_even'] for r in real):>24.2f}")
    for kind in ("shuffled", "replaced", "common"):
        others = [found for label, found in chosen.items() if label.startswith(kind) and found]
        if not others:
            continue

        cells = [" ".join(f"{value:.2f}" for value in sorted(values)) for values in ([o[0]["dist_even"] for o in others], [five(o) for o in others], [statistics.median(r["dist_even"] for r in o) for o in others])]
        print(f"    {kind:<10}{' '.join(str(len(o)) for o in others):>18}{cells[0]:>24}{cells[1]:>30}{cells[2]:>24}")
    others = [found for label, found in chosen.items() if label != "page" and found]
    print(f"    control wheels as near as the page or nearer, of {len(others)}: by the best member {sum(o[0]['dist_even'] <= real[0]['dist_even'] for o in others)}, by the five best {sum(five(o) <= five(real) for o in others)}, by the median {sum(statistics.median(r['dist_even'] for r in o) <= statistics.median(r['dist_even'] for r in real) for o in others)}")


def print_best(mine: dict[str, dict], tried: int) -> None:
    for floor in (FLOORS[0], 0.0):
        chosen = sorted((row for row in mine.values() if row["read"] >= floor), key=lambda row: row["dist_odd"])
        print(f"\n  the page's best members of {tried} tried, among the {len(chosen)} with read >= {floor} (medians over the texts; dist and hits on the even half)")
        print(f"  {'code':<30}{'read':>6}{'back':>6}{'cost':>6}" + "".join(f"{name:>8}" for name in MEASURES) + f"{'dist':>7}{'hits':>5}")
        for row in chosen[:6]:
            print(f"  {row['code']:<30}{row['read']:>6.2f}{row['back']:>6.2f}{row['cost']:>6.2f}" + "".join(f"{row[name]:>8.3f}" for name in MEASURES) + f"{row['dist_even']:>7.2f}{row['hits_even']:>5.0f}")


def print_by_parameter(mine: dict[str, dict]) -> None:
    print("\n  the page by parameter: members / median read / best read / median distance (even half)")
    names = ("unit", "select", "pointer", "step", "move", "rest", "order", "programme", "half", "schedule")
    for at, name in enumerate(names):
        groups: dict[str, list[dict]] = {}
        for code, row in mine.items():
            value = code.split("-")[at]
            value = value[0] if name == "select" else "hands" if name == "order" and value == "".join(map(str, CANDIDATE)) else "other" if name == "order" else "on" if name == "schedule" and value != "0" else value
            groups.setdefault(value, []).append(row)
        print(f"    {name:<10}" + "  ".join(f"{value}: {len(found)}/{statistics.median(r['read'] for r in found):.2f}/{max(r['read'] for r in found):.2f}/{statistics.median(r['dist_even'] for r in found):.1f}" for value, found in sorted(groups.items())))


def print_orders(codes: dict[str, list[dict]], texts: list[str]) -> None:
    """
    The members measured in all 24 orders: where the order read from the hands stands among them.
    """
    panels: dict[str, dict[str, dict]] = {}
    for code, mine in codes.items():
        if len(mine) != len(texts):
            continue

        fields = code.split("-")
        panels.setdefault("-".join(fields[:6] + ["*"] + fields[7:]), {})[fields[6]] = med(mine)
    full = {base: found for base, found in panels.items() if len(found) == len(ORDERS)}
    if not full:
        return

    hands = "".join(map(str, CANDIDATE))
    print(f"\n  the order of the quarters: {len(full)} members measured in all 24 orders on the page; rank of the order read from the hands ({hands}) by distance (1 = nearest of 24) and by reading back")
    for base, found in full.items():
        by_distance = sorted(found, key=lambda order: found[order]["dist_even"])
        different = len({round(row["dist_even"], 3) for row in found.values()})
        print(f"    {base:<32} rank {by_distance.index(hands) + 1:>2} of 24 ({different} different results); read {found[hands]['read']:.2f} (orders {min(r['read'] for r in found.values()):.2f} to {max(r['read'] for r in found.values()):.2f}); nearest order {by_distance[0]} {found[by_distance[0]]['dist_even']:.2f}, hands {found[hands]['dist_even']:.2f}")


def med(rows: list[dict]) -> dict:
    return {"code": rows[0]["code"], **{column: statistics.median(row[column] for row in rows) for column in COLUMNS[3:]}}


def shown(value: float) -> str:
    return f"{value:.4f}".rstrip("0").rstrip(".") if isinstance(value, float) else str(value)


class Device:
    """
    One member of the family on one wheel: what it writes for a chunk of units in a state, and the same read
    the other way. It knows nothing of the text.
    """

    def __init__(self, member: Member, wheel) -> None:
        self.member = member
        self.wheel = wheel
        self.kind = member.select[0]
        self.rings = tuple(int(ring) for ring in member.select[1:])
        self.size = PLACES if member.unit == "l" else MARKS
        self.grouping: str | int = "word" if self.kind in "MJ" else {"W": 1, "P": 1, "X": 2, "T": 3}[self.kind]
        self.singles: dict[tuple[Key, int, int], Word] = {}
        self.inverses: dict[tuple[Key, int], dict[Word, list[int]]] = {}
        self.material: tuple[set[Word], ...] | None = None
        self.decoded: dict[tuple[Key, Word], list[Word]] = {}

    def setting(self, line: int) -> tuple[int, int, str]:
        """
        What the schedule sets at the start of a line of a page: the place, the quarters moved, the form.
        """
        schedule = self.member.schedule
        if schedule == "0":
            return 0, 0, ""

        reading, form = schedule
        cycle, at = divmod(line, len(CYCLE))
        form = ("a" if cycle == 0 else "b") if form == "c" else form
        place = (SIGN_PLACES["p"], SIGN_PLACES["o"], SIGN_PLACES["r"] if form == "a" else SIGN_PLACES["@192;"], SIGN_PLACES["y"])[min(at, 3)]
        if at < 4 or reading == "k":
            return place, 0, form

        return (0 if reading == "r" else place), (at - 3 if reading == "q" else 0), form

    def key(self, k: int, setting: tuple[int, int, str]) -> Key:
        return (k + setting[0]) % MARKS, setting[1], setting[2]

    def state_at_line(self, k: int, line: TextLine) -> int:
        rest = self.member.rest
        if rest == "l" or rest == "p" and line.opens_paragraph or rest == "g" and line.number == 0:
            return 0

        return k + 1 if self.member.step == "l" else k

    def state_after(self, k: int, piece: Word, chunk: Word | None, closes: bool) -> int:
        step = self.member.step
        if step == "p":
            return k + 1

        if step == "g":
            return self.wheel.places.get(piece[-1], -1) + 1

        if step == "u" and chunk is not None:
            return chunk[-1] % PLACES + 1

        return k + 1 if step == "w" and closes else k

    def spot(self, key: Key, address: int) -> tuple[float, int, bool]:
        """
        Where on the page the unit is read in a state: the angle, how many rings further, and backwards or not.
        """
        member, wheel = self.member, self.wheel
        state, shift, form = key
        at, place = divmod(address, PLACES)
        at = (at + shift + (state if member.move in "qb" else 0)) % 4
        quarter = member.order[at]
        if form and wheel.second_half[quarter] != (form == "b"):
            quarter = (quarter + 2) % 4
            at = member.order.index(quarter)

        came, further, backwards = quarter, 0, False
        programme = member.programme
        if programme == "c":
            quarter = member.order[(at + 1) % 4]
        elif programme == "w":
            quarter = member.order[at ^ 1]
        elif programme == "o" and at % 2:
            quarter = (quarter + 2) % 4
        elif programme == "b" and at % 2:
            place = PLACES - 1 - place
        elif programme == "r" and at % 2:
            further += 1
        elif programme == "v":
            quarter = (quarter + {"front": 0, "back": 2, "facing right": 1, "facing left": 3}[wheel.views[quarter]]) % 4

        if wheel.second_half[came]:
            if member.half == "b":
                place = PLACES - 1 - place
            elif member.half == "o":
                quarter = (quarter + 2) % 4
            elif member.half == "r":
                further += 1
            elif member.half == "x":
                backwards = True

        angle = wheel.row[quarter * PLACES + place].centre
        if member.pointer == "x":
            angle = 2 * wheel.axis - angle
        if member.move in "tb":
            angle -= wheel.turn_of(state)
        return angle % 360, further, backwards

    def single(self, key: Key, address: int, role: int) -> Word:
        """
        What one unit gives in one role: the mark, the item, or the part of the item (which may be empty).
        """
        found = self.singles.get((key, address, role))
        if found is None:
            angle, further, backwards = self.spot(key, address)
            if self.kind == "M":
                found = self.wheel.under(2, angle).glyphs
            else:
                ring = READ_RINGS[(READ_RINGS.index(self.rings[role if self.kind in "PT" else 0]) + further) % len(READ_RINGS)]
                found = self.wheel.under(ring, angle).glyphs
                if self.kind in "PT":
                    found = split(found)[role]
            if backwards:
                found = found[::-1]
            self.singles[key, address, role] = found
        return found

    def encode(self, key: Key, chunk: Word) -> Word | None:
        if self.kind == "P":
            piece = self.single(key, chunk[0], 0) + self.single(key, chunk[0], 1) + self.single(key, chunk[0], 2)
        elif self.kind == "T":
            piece = self.single(key, chunk[0], 0) + self.single(key, chunk[1], 1) + self.single(key, chunk[2], 2)
        elif self.kind == "X":
            piece = self.single(self.set_by(key, chunk[0]), chunk[1], 0)
        else:
            piece = sum((self.single(key, address, 0) for address in chunk), ())
        return piece or None

    def set_by(self, key: Key, address: int) -> Key:
        return (key[0] + address % PLACES + 1) % MARKS, key[1], key[2]

    def inverse(self, key: Key, role: int) -> dict[Word, list[int]]:
        found = self.inverses.get((key, role))
        if found is None:
            found = {}
            for address in range(self.size):
                piece = self.encode(key, (address,)) or () if self.kind == "P" else self.single(key, address, role)
                found.setdefault(piece, []).append(address)
            self.inverses[key, role] = found
        return found

    def decode(self, key: Key, word: Word) -> list[Word]:
        """
        The chunks that are written as the word in the state, READINGS of them at most.
        """
        found = self.decoded.get((key, word))
        if found is None:
            found = self.decoded[key, word] = self.readings_of(key, word)
        return found

    def readings_of(self, key: Key, word: Word) -> list[Word]:
        if self.kind in "WP":
            return [(address,) for address in self.inverse(key, 0).get(word, [])[:READINGS]]

        if self.kind == "X":
            found = [(first, second) for first in range(self.size) for second in self.inverse(self.set_by(key, first), 0).get(word, [])]
            return found[:READINGS]

        if self.kind == "T":
            tables = [self.inverse(key, role) for role in range(3)]
            found = []
            for a in range(len(word) + 1):
                if word[:a] not in tables[0]:
                    continue

                for b in range(a, len(word) + 1):
                    if word[a:b] in tables[1] and word[b:] in tables[2]:
                        found += [(x, y, z) for x in tables[0][word[:a]] for y in tables[1][word[a:b]] for z in tables[2][word[b:]]]
                        if len(found) >= READINGS:
                            return found[:READINGS]
            return found

        return self.cut_in_pieces(self.inverse(key, 0), word, 0, {})[:READINGS]

    def cut_in_pieces(self, table: dict[Word, list[int]], word: Word, at: int, dead: dict[int, bool]) -> list[Word]:
        if at == len(word):
            return [()]

        if dead.get(at):
            return []

        found: list[Word] = []
        for end in range(at + 1, len(word) + 1):
            for address in table.get(word[at:end], []):
                found += [(address,) + rest for rest in self.cut_in_pieces(table, word, end, dead)]
                if len(found) >= READINGS:
                    return found
        dead[at] = not found
        return found

    def reachable(self, key: Key) -> tuple[set[Word], tuple[set[Word], set[Word], set[Word]]]:
        """
        Everything one unit can write in a state, and the beginnings, cores and endings of those pieces.
        """
        whole = {piece for piece in (self.encode(key, (address,)) for address in range(self.size)) if piece}
        cut = [split(piece) for piece in whole]
        return whole, tuple({parts[at] for parts in cut if parts[at]} for at in range(3))

    def is_material(self, piece: Word) -> bool:
        """
        Whether a written piece is made of the wheel as the selection says: marks, items, or their parts.
        """
        if self.material is None:
            items = {item.glyphs for item in self.wheel.items if item.ring != 2}
            marks = {item.glyphs for item in self.wheel.rings[2]}
            cut = [split(glyphs) for glyphs in items]
            self.material = (marks, items, *({parts[at] for parts in cut} | {parts[at][::-1] for parts in cut} for at in range(3)))
        marks, items, begins, cores, ends = self.material
        if self.kind in "PT":
            return self.of_parts(piece, begins, cores, ends)

        stock = marks if self.kind == "M" else items
        table = {glyphs: [0] for glyphs in stock | {glyphs[::-1] for glyphs in stock}}
        return bool(self.cut_in_pieces(table, piece, 0, {}))

    def of_parts(self, piece: Word, begins: set[Word], cores: set[Word], ends: set[Word]) -> bool:
        return any(piece[:a] in begins and piece[a:b] in cores and piece[b:] in ends for a in range(len(piece) + 1) for b in range(a, len(piece) + 1))


class Manuscript:
    """
    What is read off the manuscript: the reference of the sieve from language B, the gluing habit from its odd
    pages, the list of glyphs, the words for the control wheels, and the lines of f49v with their signs.
    """

    def __init__(self) -> None:
        pages = self.read_pages()
        text = [word for _, _, lines in pages for line in lines for word in line]
        glyphs = Counter(g for word in text for g in word)
        self.usual = {g for g, n in glyphs.items() if n >= RARE * sum(glyphs.values()) and g != "?" and not g.startswith("@")}
        self.common = [g for g, _ in glyphs.most_common() if g in self.usual]
        clean = [word for word in text if all(g != "?" and not g.startswith("@") for g in word)]
        self.kinds = sorted(set(clean))
        self.alone = [word for word in clean if len(word) == 1]
        b_pages = [lines for _, language, lines in pages if language == "B" and lines]
        halves = {"all B": b_pages, "odd": b_pages[0::2], "even": b_pages[1::2]}
        self.glue = self.gluing_habit([line for lines in halves["odd"] for line in lines])
        self.reference, self.windows = {}, {}
        for label, mine in halves.items():
            self.reference[label], self.windows[label] = self.windows_of([line for lines in mine for line in lines])
        a_lines = [line for _, language, lines in pages if language == "A" for line in lines]
        a_reference, _ = self.windows_of(a_lines)
        self.other = distance({name: a_reference[name][0] for name in MEASURES}, self.reference["even"])
        self.f49v = self.read_column()

    def read_pages(self) -> list[tuple[str, str, list[Line]]]:
        """
        The text of paragraphs by page, raw glyphs; a glyph without a letter is kept as "?".
        """
        pages: list[tuple[str, str, list[Line]]] = []
        for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
            header = PAGE_HEADER.match(raw)
            if header:
                pages.append((header.group(1), dict(PAGE_VAR.findall(header.group(2))).get("L", "?"), []))
                continue

            locus = LOCUS.match(raw)
            if locus and locus.group(4) == "P":
                words = [tuple(GLYPHS.findall(word)) for word in tokenize(locus.group(6))]
                pages[-1][2].append([word for word in words if word])
        return pages

    def read_column(self) -> list[tuple[str, Line]]:
        """
        The signs of the column of f49v, each with the words of its line.
        """
        rows = re.findall(r"^<f49v\.\d+,(.)(.)(.)>\s+(.*)$", TRANSLITERATION.read_text(encoding="latin-1"), re.M)
        out: list[tuple[str, Line]] = []
        for _, kind, _, written in rows:
            if kind == "L":
                out.append((written.strip(), []))
                continue

            words = [tuple(GLYPHS.findall(word)) for word in tokenize(written)]
            out[-1] = (out[-1][0], [word for word in words if word and "?" not in word])
        return out

    def gluing_habit(self, lines: list[Line]) -> dict[str, float]:
        """
        For the first glyph of a word: how often a short piece before it is written together with it. A pair
        counts when the word stands alone PAIR_FLOOR times and the piece is no beginning of the word pattern.
        """
        alone = Counter(word for line in lines for word in line)
        short = {word for word, n in alone.items() if len(word) <= SHORT and n >= PAIR_FLOOR and word not in BEGINNINGS}
        together, apart = Counter(), Counter()
        for line in lines:
            for word in line:
                for size in range(1, SHORT + 1):
                    if word[:size] in short and alone[word[size:]] >= PAIR_FLOOR:
                        together[word[size]] += 1
                        together[""] += 1
            for a, b in zip(line, line[1:]):
                if a in short and alone[b] >= PAIR_FLOOR:
                    apart[b[0]] += 1
                    apart[""] += 1
        return {glyph: together[glyph] / (together[glyph] + apart[glyph]) for glyph in apart if together[glyph] + apart[glyph] >= 20 or glyph == ""}

    def windows_of(self, lines: list[Line]) -> tuple[dict[str, tuple[float, float]], int]:
        usual = self
        windows, current, size = [], [], 0
        for line in lines:
            current.append(line)
            size += len(line)
            if size >= SAMPLE:
                windows.append(measured(current, usual))
                current, size = [], 0
        return {name: (statistics.fmean(w[name] for w in windows), statistics.pstdev(w[name] for w in windows)) for name in MEASURES}, len(windows)


@dataclass(frozen=True)
class Member:
    unit: str
    select: str
    pointer: str
    step: str
    move: str
    rest: str
    order: tuple[int, ...]
    programme: str
    half: str
    schedule: str

    @property
    def code(self) -> str:
        return "-".join((self.unit, self.select, self.pointer, self.step, self.move, self.rest, "".join(map(str, self.order)), self.programme, self.half, self.schedule))

    @classmethod
    def from_code(cls, code: str) -> Member:
        fields = code.split("-")
        return cls(*fields[:6], tuple(int(q) for q in fields[6]), *fields[7:])


@dataclass(frozen=True)
class Chunk:
    addresses: Word
    sizes: tuple[int, ...]
    closes: bool
    upto: int


@dataclass(frozen=True)
class TextLine:
    chunks: list[Chunk]
    number: int
    opens_paragraph: bool


@dataclass(frozen=True)
class Layout:
    lines: list[TextLine]
    letters: int
    covered: int


if __name__ == "__main__":
    main()
