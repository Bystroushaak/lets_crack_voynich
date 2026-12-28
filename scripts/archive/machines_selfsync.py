"""
A cipher that sets itself by the last glyph on the page: do the regularities of the manuscript fall out of the
procedure by themselves? (RemoteFox, 5 Oct 2026)

Question. The 68 machines measured against the four forms of the manuscript (scripts/metrics.py) fail on the seam,
on the words written once and on the favour of endings; the scribe's recipe fits best, but it is a rule the scribe
would have to keep in his head. Here the row of the table (the position of the disc) for the next word is taken
from the LAST GLYPH OF THE WORD JUST WRITTEN, which the reader sees on the page; a line starts from a fixed row.
Nothing is watched by the scribe: he looks at the last glyph, goes to that row, finds the unit, copies the word.

The machines (all over real texts of data/period, the ten texts the rest of the cipher family is measured on):
  N0   syllable -> whole word of the stock by rank, no state (what the stock alone gives)
  D1   the same list as a disc turned by the row (unit of rank i -> word of rank i + row); line starts at rest
  P1   syllable -> body (word without its beginning) by rank; the beginning is taken from the ring of beginnings
       that stand before such a body, at the place (row + 1 when the syllable opens a word of the text)
  P1x  P1 without the return to rest at the line start (control: the seam must then cross the line break)
  P2   P1 and the habit of writing a word of one or two glyphs without a space before the next word
  L1   P1 over pairs of letters instead of syllables
  M2   P2 over a nomenclator: the 200 commonest words of the text are units, the rest goes by syllables
  W2   P2 over a book of words: every word of the text is a unit (as many as the stock has bodies; the rest is
       left out)
  P3   P1 with the line written by leaps: a strip of numbers says in which order the units of the line are taken
       (every LEAP-th, then the same from the next one); the reader lays the same strip over the line and reads
       in its order, which he can, because the row of any word is told by the glyph in front of it
  P4   P3 with the habit of P2
  P1s  P1 over the same units shuffled (control: what is left is the table, not the text; it also shows what P1
       would give if something else hid the order of the text)

What a machine takes from the manuscript (B, text of paragraphs as written, free variants merged): the list of
words or of bodies ordered by frequency (its "script"), which beginnings stand before a body starting with a given
glyph (shares above RING_FLOOR, ordered by frequency), and which last glyphs are common enough to have a row of
their own (above ROW_FLOOR). It takes no table of what follows what: the row a word is written in is set by the
text written so far, the unit by the input. The units are matched to the stock by rank of frequency in the text.
The order of the rows (y, n, l, r, any other, line start = turn the ring by 0 to 5 places) is arbitrary and was
not fitted.

Measure: metrics.measured on the text taken through the layers of each of the four corpora (metrics.in_stack),
the number of the 36 measures inside the range of B and the list of those outside, per text and by medians.
Compared with the stored rows of O2, O10, S1, Naibbe, the recipe and the shuffled letters
(metrics/machines_<corpus>.tsv). Reading back: the written text alone is read with the table (the row from the
last glyph of the word before); the share of the letters of the input that return, the share of units whose
"opens a word" mark returns, and the units lost for one damaged glyph (one glyph in every ERRORS-th word replaced).
The edge of the line (docs/FACTS.md A25): the share of words with a beginning or a tall glyph in front, for the
first word of a line, the second and the words inside, by the same function on the manuscript and on the machines.

Controls: N0 (no state: no seam), P1x (no rest: seam across the break), P1s (shuffled input).
Merged: the stock comes from corpus.paragraphs(... + ("merged",)), so the machines write merged glyphs only.

Trials before the full run (two texts, the seam, the vocabulary and the gain only; one full run of P1 on one
text): a first prediction that any table with rows gives a seam was wrong for the disc (D1 0.01 to 0.03 bits);
P1 gave 0.32 and 15 to 21 measures on the Middle Dutch text, with the word-bigram gain at 1.2 bits.

Predictions for the full run, written after those trials and before it:
- N0: seam under 0.05 bits, 25 to 45 % of different words once, 9 to 13 measures.
- D1: seam under 0.05 bits (the disc moves whole words, the first glyphs of a row stay the same mixture).
- P1: seam 0.28 to 0.40 bits as written (above the range of B, inside it in the cut corpora), last glyph better
  than the word, 13 to 21 measures; seam across the break 10 to 50 mbit although the line starts at rest,
  because the syllables of the text run on over the break (N0 will show the same without any state).
  P1x: across the break above 100 mbit.
- P2: 5 to 10 points more of the different words once than P1 as written; the cut corpora as P1.
- M2, W2: the vocabulary and the words once nearest to the manuscript (W2 55 to 62 % once), seam above P1.
- All over real text: word-bigram gain 0.3 to 1.2 bits and repeated pairs far above the range; P1s inside.
- Nothing gives the favour of endings by sheet, the bursts of frequent words or the word returning after one.
- P3, P4 (added after the first full run, in which P1s had 18 to 24 measures and P1 13 to 19; predicted before
  they were measured): word-bigram gain 0.01 to 0.1 bits, ten times under P1 and still above the range as
  written; repeated pairs inside the range; seam across the break inside the range; 16 to 20 measures as
  written, 19 to 23 in the cut corpora. P4 reads back worse than P2: a glued pair that cannot be cut moves the
  whole line on the strip.
- The edge of the line: the first word of a line of P1 has a beginning or a tall glyph more often than a word
  inside (the row of the line start turns the rings), the second word does not differ from the inside.
- Reading back: 100 % of letters without the gluing habit, 97 to 99 % with it, W2 under 95 % (words outside
  the book); one damaged glyph costs 1.0 to 1.3 units.

Second round (5 Oct 2026, after the first was written up). Three things the best machine (P4) lacks, tried as
by-products of the procedure and not as rules the scribe would watch; all on top of P4:
  P5   the rest of the line start is no row of its own: the line starts in the row of the last glyph after
       which the table has a beginning most often
  P6   the rest is a row of its own in which every ring is the ring without the empty place, so every body is
       offered a beginning (those seen before such a body in at least FRONT_FLOOR of the words)
  P7   every unit has OPTIONS spellings (the same core with the ending 0, 1, 2 places further in the list of
       endings by frequency); the scribe has one leaf of the list for a sheet (SHEET_LINES lines) with one of the
       spellings of every unit on it
  P8   the same spellings; the scribe keeps a favourite one for every unit and changes it once in 1 / DRIFT uses
  P9   P6 and P7
  P10  the same spellings; the scribe writes the first one and takes another in one use of 1 / SLIP (added
       after the trial below)
  P11  P6 and P10
They take two more things from the manuscript: the rarer beginnings before a body (P6, P9, P10) and the list of
the endings by frequency (P7 to P10). The reader knows all spellings of a unit, so nothing is lost in reading.
Also measured, with nothing added to the machines: what the last word of a line ends in and how often the first
and the last word of a line are words written once.

Predictions for the second round, written before any of its machines was run:
- P5: the first word has a beginning or a tall glyph in 65 to 75 % (bodies on ch get none), the second word as
  inside; words once at the line start as often as inside (the row is not its own any more).
- P6: the first word marked in 95 to 100 % (too many; the manuscript 88 %), the second word as inside, so
  A27 does not fall out; once at the line start 2 to 4 times as often as inside; one or two measures more
  than P4 as written, none more in the clean corpus, where the letter is taken off.
- P7: ending climate above the range (over 250 mbit) and sheet -> back piece inside or above it; 8 to 12
  points more of the different words once (about 60 %); words bound to a paragraph and own repeated words go
  up and out of the range (the trouble of the glossary S8); top-10 coverage falls further.
- P8: ending climate 40 to 90 mbit, the same gain in words once, words bound to a paragraph up less than P7.
- The last word of a line ends in y or m as often as a word inside and is not once more often: the machines
  do nothing there.
- Reading back as P4 (96 to 97 % of letters). Word-bigram gain stays 0.03 to 0.05.
Trial on two texts (the edge of the line, ending climate, vocabulary): P7 gave an ending climate of 168 and 171
mbit, not above the range, and 2 990 to 3 210 different words with hardly more of them once; P8 fewer once than
P4. Spellings used equally often make new common words, not rare ones. P10 was added for that, predicted before
it was run: 58 to 66 % of the different words once, 20 to 35 % more different words than P4, top-10 coverage
and ending climate as P4, words bound to a paragraph as P4.

The spellings of P7 to P11 turned out to spoil the stock: three endings for one core use up the common cores
(k, ch) after five units instead of sixteen, and the four commonest cores fall from 40 to 25 %. Three machines
with spellings that leave the stock alone were added and measured in a second call, appended to the output:
  P12  as P7, but only the commonest units have OPTIONS spellings (as many units as the stock has bodies to
       spare, the homophones of the ciphers of the time) and a spelling is a whole body of the stock
  P13  as P10 with the spellings of P12
  P14  P6 and P12
Predicted before they were run or tried: four cores as P4 (38 to 42 %); P12 ending climate 60 to 150 mbit,
2 300 to 2 900 different words, 50 to 56 % of them once, top-10 coverage under 0.11, words bound to a paragraph
above 1.3, 13 to 17 measures as written; P13 as P4 within one or two measures, one to three points more words
once.

The second round is measured after scripts/metrics.py was changed (5 Oct, second review): the vocabulary is
counted on 9 000 words instead of 10 000 (the ranges of the two measures of the vocabulary moved, the other 34
are the same), the text of a machine has its free variants merged after the layers (these machines write merged
glyphs anyway), and a piece of the manuscript against a range made from another piece is printed as the ceiling
of the scale. The rows of the machines measured before are read from metrics/machines_<corpus>.tsv, or, while
those are being measured again, from the earlier run kept as metrics/machines_unmerged_<corpus>.tsv (texts not
merged, vocabulary on 10 000 words); the output says which.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_selfsync.py > machines_selfsync_run.txt
Second round:   PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_selfsync.py P4 P5 P6 P7 P8 P9 P10 P11 > machines_selfsync_run2.txt
                PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_selfsync.py P12 P13 P14 >> machines_selfsync_run2.txt
"""

from __future__ import annotations

import sys
import corpus
import random
import metrics
import functools
import statistics
import machines_synthesis as ms
from pathlib import Path
from word_parts import split
from lm_gain import read_text
from collections import Counter
from dataclasses import dataclass
from multiprocessing import Pool
from syllable_id import syllabify
from difflib import SequenceMatcher
from collections import defaultdict

WORKERS = 2
OUTPUT = 20000
TAKEN = 40000
VOWELS = "aeiouy"
RING_FLOOR = 0.05
FRONT_FLOOR = 0.01
OPTIONS = 3
SHEET_LINES = 30
DRIFT = 0.02
SLIP = 0.05
ROW_FLOOR = 0.10
GLUED_LENGTH = 2
ERRORS = 50
LEAP = 4
TALL = ("k", "p", "ckh", "cph")
LONG_LINE = 5
EVERY_WORD = 10**9
SECOND_ROUND = ("P5", "P6", "P7", "P8", "P9", "P10", "P11", "P12", "P13", "P14")
COMPARED = ("O2", "O10", "S1", "Naibbe", "recipe", "shuffled")
MAIN = "written"
KINDS = f"different words in {metrics.VOCABULARY}"
KINDS_BEFORE = "different words in 10000"
SHOWN = (
    "seam (bits)",
    "word boundary coupling",
    "coupling inside line (mbit)",
    "last glyph / word as predictor",
    "coupling across line (mbit)",
    "of them once",
    "words written once",
    KINDS,
    "four commonest cores",
    "word-bigram gain (bits)",
    "once: line start / inside",
    "own repeated words",
    "words bound to a paragraph",
    "ending climate (mbit)",
    "sheet -> back piece (bits)",
    "frequent words in bursts",
)

Word = tuple[str, ...]
Text = list[list[list[Word]]]
Unit = tuple[str, str]
Mark = tuple[Unit, bool]


def main() -> None:
    codes = sys.argv[1:]
    machines = [m for m in MACHINES if m.code in codes or not codes and m.code not in SECOND_ROUND]
    names = texts()
    for stack in metrics.STACKS:
        table_of(stack)
        metrics.ranges(stack)
        stored_medians(stack)

    describe_stock()
    print_stored_failures()
    jobs = [(m.code, name) for name in names for m in machines]
    print(f"\n{len(jobs)} runs: {len(machines)} machines on {len(names)} texts", flush=True)
    rows = []
    with Pool(WORKERS) as pool:
        for row in pool.imap_unordered(run, jobs):
            rows.append(row)
            print_run(row)

    summary(rows, machines)


def texts() -> list[str]:
    """
    Every fifth language group of the cipher family: the ten texts its machines outside the first round use.
    """
    return ms.chosen_texts()[::5]


def describe_stock() -> None:
    found = stock()
    print("stock taken from B as written, free variants merged")
    print(f"  words {len(found.words)}, bodies {len(found.bodies)}; rows by the last glyph: {', '.join(found.rows)}, any other, line start")
    print("  rings of beginnings by the first glyph of the body: " + "; ".join(f"{glyph}: {' '.join(''.join(b) or '-' for b in ring)}" for glyph, ring in list(found.rings.items())[:12]))


def print_stored_failures() -> None:
    """
    Why O2 and O10 fall: their stored medians next to the machines of the same rings without the chain.
    """
    chain, plain = ("O2", "O10"), ("O1", "O3", "O6", "O9")
    stored, bounds = stored_medians(MAIN), metrics.ranges(MAIN)
    table = table_of(MAIN)
    print(f"\nO2 and O10 against the machines of the same rings without the chain ({MAIN}; ! = outside the range of B)")
    print(f"  {'measure':<34}{'B':>9}" + "".join(f"{code:>10}" for code in chain + plain))
    for name in bounds:
        cells = "".join(f"{metrics.shown(stored[code][name]) + ('' if within(stored[code][name], bounds[name]) else '!'):>10}" for code in chain + plain)
        print(f"  {name:<34}{metrics.shown(table[name]['B']):>9}{cells}")
    for code in chain:
        print(f"  {code}: inside " + " / ".join(f"{stack} {len(metrics.inside(stored_medians(stack)[code], metrics.ranges(stack)))}" for stack in metrics.STACKS))


def run(job: tuple[str, str]) -> dict:
    code, name = job
    machine = next(m for m in MACHINES if m.code == code)
    written = write(machine, name)
    values = {stack: metrics.measured(metrics.merged(metrics.in_stack(written.text, stack)), metrics.known_words(stack)) for stack in metrics.STACKS}
    return {"machine": code, "name": name, "values": values, **read_back(machine, written, random.Random(name)), **line_edge(written.text)}


def write(machine: Machine, name: str) -> Written:
    """
    The text of one machine over one text of data/period, as paragraphs of lines of words, with the marks every
    line was written from.
    """
    rng = random.Random(name + machine.code)
    marks = marks_of(name, machine.unit, machine.listed)
    if machine.shuffled:
        rng.shuffle(marks)

    table = Table(machine, Counter(unit for unit, _ in marks).most_common())
    habit = Habit(machine, rng)
    text, source, at, total, row = [], [], 0, 0, table.start
    while total < OUTPUT and at + 12 < len(marks):
        text.append([])
        for _ in range(rng.randint(3, 8)):
            size = rng.randint(7, 12)
            if machine.rest:
                row = table.start

            habit.next_line()
            line, row = written_line(machine, table, habit, marks[at : at + size], row, rng)
            source.append(marks[at : at + size])
            text[-1].append(line)
            at, total = at + size, total + len(line)
    return Written(text, source, table)


def written_line(machine: Machine, table: Table, habit: Habit, marks: list[Mark], row: int, rng: random.Random) -> tuple[list[Word], int]:
    line, short = [], False
    known = [mark for mark in marks if table.word(row, *mark) is not None]
    if machine.leaps:
        known = [known[at] for at in leaps(len(known))]

    for unit, opens in known:
        word = table.word(row, unit, opens, habit.option(unit))
        if short and rng.random() < machine.glue:
            line[-1] = line[-1] + word
        else:
            line.append(word)
        short = len(word) <= GLUED_LENGTH
        row = table.row_after(word)
    return line, row


def read_back(machine: Machine, written: Written, rng: random.Random) -> dict:
    """
    The written text read with the table alone, and the same text with one glyph damaged in every ERRORS-th word.
    """
    table = written.table
    lines = [line for paragraph in written.text for line in paragraph]
    letters = sum(len(unit[1]) for marks in written.source for unit, _ in marks)
    clean = [returned(marks, read_line(machine, table, line, before)) for marks, line, before in zip(written.source, lines, rows_before(machine, table, lines))]
    damaged_lines, damaged = with_damage(lines, table, rng)
    after = [returned(marks, read_line(machine, table, line, before)) for marks, line, before in zip(written.source, damaged_lines, rows_before(machine, table, damaged_lines))]
    units = sum(len(marks) for marks in written.source)
    return {
        "letters back": sum(found[0] for found in clean) / letters,
        "units back": sum(found[1] for found in clean) / units,
        "word openings back": sum(found[2] for found in clean) / units,
        "units lost per damaged glyph": (sum(found[1] for found in clean) - sum(found[1] for found in after)) / max(damaged, 1),
        "units outside the table": sum(table.word(table.start, unit, opens) is None for marks in written.source for unit, opens in marks) / units,
        "glyphs per letter": sum(len(w) for line in lines for w in line) / letters,
        "table size": len(table.units),
    }


def rows_before(machine: Machine, table: Table, lines: list[list[Word]]) -> list[int]:
    """
    The row every line starts in, as the reader finds it: rest, or the last glyph of the line above.
    """
    if machine.rest:
        return [table.start] * len(lines)

    return [table.start] + [table.row_after(line[-1]) if line else table.start for line in lines[:-1]]


def read_line(machine: Machine, table: Table, line: list[Word], row: int) -> list[Mark | None]:
    out = []
    for word in line:
        pieces = [word]
        if table.reading(row, word) is None and machine.glue:
            pieces = unglued(table, word, row)

        for piece in pieces:
            out.append(table.reading(row, piece))
            row = table.row_after(piece)
    if not machine.leaps:
        return out

    in_order = [None] * len(out)
    for read, at in zip(out, leaps(len(out))):
        in_order[at] = read
    return in_order


def leaps(size: int) -> list[int]:
    """
    The strip: the order in which the places of a line of the text are taken.
    """
    return [at for first in range(LEAP) for at in range(first, size, LEAP)]


def unglued(table: Table, word: Word, row: int) -> list[Word]:
    """
    A word the row does not know, cut after its first one or two glyphs when both pieces can then be read.
    """
    for size in range(1, GLUED_LENGTH + 1):
        head, rest = word[:size], word[size:]
        if rest and table.reading(row, head) is not None and table.reading(table.row_after(head), rest) is not None:
            return [head, rest]

    return [word]


def returned(marks: list[Mark], read: list[Mark | None]) -> tuple[int, int, int]:
    """
    Letters and units of the line that came back in their order, and units that came back with the mark of
    opening a word.
    """
    units = [unit for unit, _ in marks]
    found = [reading[0] if reading else None for reading in read]
    letters, count, openings = 0, 0, 0
    for block in SequenceMatcher(None, units, found, autojunk=False).get_matching_blocks():
        for k in range(block.size):
            unit, opens = marks[block.a + k]
            letters += len(unit[1])
            count += 1
            openings += read[block.b + k][1] == opens
    return letters, count, openings


def with_damage(lines: list[list[Word]], table: Table, rng: random.Random) -> tuple[list[list[Word]], int]:
    glyphs = sorted({g for word in stock().words for g in word})
    out, damaged, seen = [], 0, 0
    for line in lines:
        out.append([])
        for word in line:
            seen += 1
            if seen % ERRORS == 0:
                at = rng.randrange(len(word))
                word = word[:at] + (rng.choice([g for g in glyphs if g != word[at]]),) + word[at + 1 :]
                damaged += 1
            out[-1].append(word)
    return out, damaged


def line_edge(text: Text) -> dict[str, float]:
    """
    What the edges of the line do against its inside: the share of words that open with a beginning or a tall
    glyph, that end in y or in m, and that are written once in the text.
    """
    lines = [line for paragraph in text for line in paragraph if len(line) >= LONG_LINE]
    counts = Counter(w for paragraph in text for line in paragraph for w in line)
    places = {"first": [line[0] for line in lines], "second": [line[1] for line in lines], "inside": [w for line in lines for w in line[2:-1]], "last": [line[-1] for line in lines]}
    kinds = {"marked": lambda w: bool(split(w)[0]) or w[0] in TALL, "ends in y": lambda w: w[-1] == "y", "ends in m": lambda w: w[-1] == "m", "once": lambda w: counts[w] == 1}
    wanted = (("first", "marked"), ("second", "marked"), ("inside", "marked"), ("last", "ends in y"), ("inside", "ends in y"), ("last", "ends in m"), ("inside", "ends in m"), ("first", "once"), ("last", "once"), ("inside", "once"))
    return {f"{place} {kind}": sum(map(kinds[kind], places[place])) / len(places[place]) for place, kind in wanted}


def marks_of(name: str, unit: str, listed: int) -> list[Mark]:
    """
    The input as units, each with the mark "opens a word of the text"; the listed commonest words are units of
    their own.
    """
    words = [w for w in read_text(name) if w][:TAKEN]
    if unit == "pair":
        return [(("pair", w[at : at + 2]), at == 0) for w in words for at in range(0, len(w), 2)]

    whole = {w for w, _ in Counter(words).most_common(listed)}
    out = []
    for w in words:
        if w in whole:
            out.append((("word", w), True))
            continue

        out.extend((("syllable", s), k == 0) for k, s in enumerate(syllabify(w, VOWELS)))
    return out


def print_run(row: dict) -> None:
    counts = "  ".join(f"{stack} {len(inside_of(row, stack)):>2}" for stack in metrics.STACKS)
    values = row["values"][MAIN]
    print(
        f"  {row['machine']:<5}{row['name'][:30]:<32}{counts}  seam {values['seam (bits)']:.3f}  across {values['coupling across line (mbit)']:6.1f}  "
        f"once {values['of them once']:.2f}  kinds {values[KINDS]:.0f}  back {row['letters back']:.3f}",
        flush=True,
    )


def summary(rows: list[dict], machines: list[Machine]) -> None:
    by_code = {m.code: [row for row in rows if row["machine"] == m.code] for m in machines}
    print("\nmeasures inside the range of B, of 36: by the medians over the texts (and the median of the counts of single texts, lowest to highest)")
    print(f"  the rows of the machines measured before are read from {', '.join(stored_path(stack).name for stack in metrics.STACKS)}")
    for stack in metrics.STACKS:
        print(f"  {stack}: pieces of the manuscript against a range made from another piece: " + "; ".join(f"{label} {n}" for label, n in metrics.held_out(stack).items()))
    print(f"  {'machine':<10}" + "".join(f"{stack:>24}" for stack in metrics.STACKS))
    for code, mine in by_code.items():
        cells = []
        for stack in metrics.STACKS:
            counts = [len(inside_of(row, stack)) for row in mine]
            cells.append(f"{len(metrics.inside(medians(mine, stack), metrics.ranges(stack)))} ({statistics.median(counts):g}, {min(counts)}-{max(counts)})")
        print(f"  {code:<10}" + "".join(f"{cell:>24}" for cell in cells))
    for code in COMPARED:
        print(f"  {code:<10}" + "".join(f"{len(metrics.inside(stored_medians(stack)[code], metrics.ranges(stack))):>24}" for stack in metrics.STACKS))

    for stack in metrics.STACKS:
        print_values(by_code, stack, SHOWN if stack != MAIN else tuple(metrics.ranges(stack)))

    print("\nin how many texts every measure is inside the range of B (written / clean / careful / loose)")
    print(f"  {'measure':<34}" + "".join(f"{code:>13}" for code in by_code))
    for name in metrics.ranges(MAIN):
        cells = ["/".join(str(sum(name in inside_of(row, stack) for row in mine)) for stack in metrics.STACKS) for mine in by_code.values()]
        print(f"  {name:<34}" + "".join(f"{cell:>13}" for cell in cells))

    print("\noutside the range of B by the medians")
    for code, mine in by_code.items():
        for stack in metrics.STACKS:
            bounds = metrics.ranges(stack)
            held = metrics.inside(medians(mine, stack), bounds)
            print(f"  {code:<5}{stack:<9}" + ", ".join(name for name in bounds if name not in held))

    print(f"\nreading back and the cost (medians over the texts; one glyph damaged in every {ERRORS}th word)")
    keys = ("letters back", "units back", "word openings back", "units lost per damaged glyph", "units outside the table", "glyphs per letter", "table size")
    print(f"  {'machine':<10}" + "".join(f"{key:>30}" for key in keys))
    for code, mine in by_code.items():
        print(f"  {code:<10}" + "".join(f"{statistics.median(row[key] for row in mine):>30.3f}" for key in keys))

    print("\nthe edges of the line: words with a beginning or a tall glyph in front (marked), ending in y or m, written once (medians over the texts)")
    manuscript = line_edge(corpus.paragraphs(metrics.STACKS[MAIN] + ("merged",), language="B"))
    print(f"  {'':<14}" + "".join(f"{key:>18}" for key in manuscript))
    print(f"  {'manuscript B':<14}" + "".join(f"{value:>18.3f}" for value in manuscript.values()))
    for code, mine in by_code.items():
        print(f"  {code:<14}" + "".join(f"{statistics.median(row[key] for row in mine):>18.3f}" for key in manuscript))


def print_values(by_code: dict[str, list[dict]], stack: str, names: tuple[str, ...]) -> None:
    bounds, table, stored = metrics.ranges(stack), table_of(stack), stored_medians(stack)
    print(f"\n{stack}: medians over the texts (! = outside the range of B)")
    print(f"  {'measure':<34}{'B':>9}{'low':>9}{'high':>9}" + "".join(f"{code:>10}" for code in (*by_code, *COMPARED)))
    for name in names:
        ours = [medians(mine, stack)[name] for mine in by_code.values()]
        theirs = [stored[code][name] for code in COMPARED]
        cells = "".join(f"{metrics.shown(value) + ('' if within(value, bounds[name]) else '!'):>10}" for value in ours + theirs)
        print(f"  {name:<34}{metrics.shown(table[name]['B']):>9}{metrics.shown(bounds[name][0]):>9}{metrics.shown(bounds[name][1]):>9}{cells}")


def inside_of(row: dict, stack: str) -> list[str]:
    return metrics.inside(row["values"][stack], metrics.ranges(stack))


def medians(rows: list[dict], stack: str) -> dict[str, float]:
    return {name: statistics.median(row["values"][stack][name] for row in rows) for name in metrics.ranges(stack)}


def within(value: float, bounds: tuple[float, float]) -> bool:
    return bounds[0] <= value <= bounds[1]


@functools.lru_cache
def stored_medians(stack: str) -> dict[str, dict[str, float]]:
    """
    The medians of the machines measured before, as metrics.py summary stored them; the vocabulary of the
    earlier run, counted on more words, is kept under the name of today's measure.
    """
    lines = [line.split("\t") for line in stored_path(stack).read_text().splitlines()]
    names = [KINDS if name == KINDS_BEFORE else name for name in lines[0][5:]]
    return {cells[0]: {name: float(cell) for name, cell in zip(names, cells[5:])} for cells in lines[1:]}


def stored_path(stack: str) -> Path:
    path = metrics.STORE / f"machines_{stack}.tsv"
    return path if path.exists() else metrics.STORE / f"machines_unmerged_{stack}.tsv"


@functools.lru_cache
def table_of(stack: str) -> dict[str, dict[str, float]]:
    """
    The table of a corpus, read once at the start: the tables may be made again while the machines are written.
    """
    return metrics.stored_table(stack)


@functools.lru_cache
def stock() -> Stock:
    """
    What the machines take from the manuscript: words and bodies by frequency, the beginnings seen before a body
    by its first glyph (the common ones with the empty one as rings, all but the empty one as fronts), the
    endings by frequency, and the last glyphs that get a row.
    """
    words = [w for paragraph in corpus.paragraphs(metrics.STACKS[MAIN] + ("merged",), language="B") for line in paragraph for w in line]
    bodies, before, endings = Counter(), defaultdict(Counter), Counter()
    for word in words:
        beginning, core, ending = split(word)
        bodies[core + ending] += 1
        before[(core + ending)[0]][beginning] += 1
        endings[ending] += 1

    rings, fronts = {}, {}
    for glyph, seen in sorted(before.items(), key=lambda item: -sum(item[1].values())):
        rings[glyph] = [beginning for beginning, n in seen.most_common() if n >= RING_FLOOR * sum(seen.values())]
        fronts[glyph] = [beginning for beginning, n in seen.most_common() if beginning and n >= FRONT_FLOOR * sum(seen.values())]
    lasts = Counter(word[-1] for word in words)
    rows = [glyph for glyph, n in lasts.most_common() if n >= ROW_FLOOR * len(words)]
    return Stock([w for w, _ in Counter(words).most_common()], [b for b, _ in bodies.most_common()], rings, rows, fronts, [e for e, _ in endings.most_common()])


class Table:
    """
    The aid of one machine for one text: in every row (the last glyph seen, or the line start) the word of every
    unit in every spelling, and the same read the other way.
    """

    def __init__(self, machine: Machine, counted: list[tuple[Unit, int]]) -> None:
        found = stock()
        units = [unit for unit, _ in counted]
        self.rows = found.rows
        self.start = len(self.rows) + 1
        self.units: list[Unit] = []
        self.cells: list[dict[tuple[Unit, bool, int], Word]] = [{} for _ in range(self.start + 1)]
        self.readings: list[dict[Word, Mark]] = [{} for _ in range(self.start + 1)]
        if machine.form == "ring":
            self.fill_rings(units, found, machine)
        else:
            self.fill_disc(units[: len(found.words)], found.words, turned=machine.form == "disc")

        if machine.start == "common":
            self.start = max(range(len(self.rows) + 1), key=lambda row: self.with_beginning(row, dict(counted)))

    def fill_disc(self, units: list[Unit], words: list[Word], turned: bool) -> None:
        self.units = units
        for row in range(self.start + 1):
            for rank, unit in enumerate(units):
                word = words[(rank + row * turned) % len(units)]
                self.cells[row][unit, True, 0] = self.cells[row][unit, False, 0] = word
                self.readings[row][word] = (unit, None)

    def fill_rings(self, units: list[Unit], found: Stock, machine: Machine) -> None:
        bodies = iter(found.bodies)
        spare = max(len(found.bodies) - len(units), 0) // max(machine.options - 1, 1)
        for rank, unit in enumerate(units):
            wanted = machine.options if not machine.whole or rank < spare else 1
            kept = 0
            for body in bodies:
                made = self.cells_of(unit, spellings(body, found, 1 if machine.whole else machine.options), kept, found, machine)
                if made is None:
                    continue

                for (row, opens, option), (word, told) in made.items():
                    self.cells[row][unit, opens, option] = word
                    self.readings[row][word] = (unit, opens if told else None)
                kept = max(option for _, _, option in made) + 1
                if kept >= wanted:
                    break

            if not kept:
                continue

            self.units.append(unit)
            for row in range(self.start + 1):
                for opens in (False, True):
                    for option in range(kept, machine.options):
                        self.cells[row][unit, opens, option] = self.cells[row][unit, opens, option % kept]

    def cells_of(self, unit: Unit, spelled_bodies: list[Word], first: int, found: Stock, machine: Machine) -> dict | None:
        """
        The word of the unit in every row for each of the bodies, with whether the beginning tells if the unit
        opens a word; None when a word is empty or already stands for another unit in its row.
        """
        made = {}
        for option, spelled in enumerate(spelled_bodies, first):
            for row in range(self.start + 1):
                ring, turned = found.rings.get(spelled[:1] and spelled[0], [()]), row
                if row == self.start and machine.start == "filled" and found.fronts.get(spelled[:1] and spelled[0]):
                    ring, turned = found.fronts[spelled[0]], 0

                for opens in (False, True):
                    made[row, opens, option] = (ring[(turned + opens) % len(ring)] + spelled, len(ring) > 1)
        if any(not word or self.readings[row].get(word, (unit,))[0] != unit for (row, _, _), (word, _) in made.items()):
            return None

        return made

    def with_beginning(self, row: int, counts: dict[Unit, int]) -> float:
        """
        The share of the text that would be written with a beginning in the row, both marks taken as equal.
        """
        return sum(counts[unit] for (unit, _, _), word in self.cells[row].items() if split(word)[0])

    def word(self, row: int, unit: Unit, opens: bool, option: int = 0) -> Word | None:
        return self.cells[row].get((unit, opens, option))

    def reading(self, row: int, word: Word) -> Mark | None:
        return self.readings[row].get(word)

    def row_after(self, word: Word) -> int:
        return self.rows.index(word[-1]) if word[-1] in self.rows else len(self.rows)


def spellings(body: Word, found: Stock, options: int) -> list[Word]:
    """
    The spellings of one unit: its body, and the same core with the endings next in the list by frequency.
    """
    if options == 1:
        return [body]

    ending = max((e for e in found.endings if e and body[-len(e) :] == e), key=len, default=())
    core = body[: len(body) - len(ending)]
    at = found.endings.index(ending)
    return [core + found.endings[(at + k) % len(found.endings)] for k in range(options)]


class Habit:
    """
    Which spelling of a unit the scribe takes: the one on the leaf of the list he has for the sheet, his
    favourite one, which he changes now and then, or the first one with another now and then.
    """

    def __init__(self, machine: Machine, rng: random.Random) -> None:
        self.machine = machine
        self.rng = rng
        self.lines = 0
        self.leaf = 0
        self.favourite: dict[Unit, int] = {}

    def next_line(self) -> None:
        if self.machine.habit == "sheet" and self.lines % SHEET_LINES == 0:
            self.leaf = self.rng.randrange(self.machine.options)
        self.lines += 1

    def option(self, unit: Unit) -> int:
        if self.machine.habit == "sheet":
            return self.leaf

        if self.machine.habit == "slip":
            return self.rng.randrange(1, self.machine.options) if self.rng.random() < SLIP else 0

        if self.machine.habit != "favourite":
            return 0

        if unit not in self.favourite or self.rng.random() < DRIFT:
            self.favourite[unit] = self.rng.randrange(self.machine.options)
        return self.favourite[unit]


@dataclass(frozen=True)
class Machine:
    code: str
    label: str
    unit: str
    form: str
    rest: bool = True
    glue: float = 0.0
    listed: int = 0
    leaps: bool = False
    shuffled: bool = False
    start: str = "own"
    options: int = 1
    habit: str = ""
    whole: bool = False


@dataclass
class Written:
    text: Text
    source: list[list[Mark]]
    table: Table


@dataclass
class Stock:
    words: list[Word]
    bodies: list[Word]
    rings: dict[str, list[Word]]
    rows: list[str]
    fronts: dict[str, list[Word]]
    endings: list[Word]


MACHINES = (
    Machine("N0", "syllable -> word by rank, no state", "syllable", "list"),
    Machine("D1", "disc of words turned by the last glyph", "syllable", "disc"),
    Machine("P1", "body by the syllable, beginning by the row", "syllable", "ring"),
    Machine("P1x", "control: P1 without the rest at the line start", "syllable", "ring", rest=False),
    Machine("P2", "P1 and short words glued", "syllable", "ring", glue=0.5),
    Machine("L1", "P1 over pairs of letters", "pair", "ring"),
    Machine("M2", "P2 over a nomenclator of 200 words and syllables", "syllable", "ring", glue=0.5, listed=200),
    Machine("W2", "P2 over a book of all words", "syllable", "ring", glue=0.5, listed=EVERY_WORD),
    Machine("P3", "P1 with the line written by leaps", "syllable", "ring", leaps=True),
    Machine("P4", "P3 and short words glued", "syllable", "ring", glue=0.5, leaps=True),
    Machine("P1s", "control: P1 over shuffled units", "syllable", "ring", shuffled=True),
    Machine("P5", "P4, the line starts in the row with most beginnings", "syllable", "ring", glue=0.5, leaps=True, start="common"),
    Machine("P6", "P4, the rest offers a beginning to every body", "syllable", "ring", glue=0.5, leaps=True, start="filled"),
    Machine("P7", "P4, three spellings, a leaf of the list for a sheet", "syllable", "ring", glue=0.5, leaps=True, options=OPTIONS, habit="sheet"),
    Machine("P8", "P4, three spellings, a favourite kept for a while", "syllable", "ring", glue=0.5, leaps=True, options=OPTIONS, habit="favourite"),
    Machine("P9", "P6 and P7", "syllable", "ring", glue=0.5, leaps=True, start="filled", options=OPTIONS, habit="sheet"),
    Machine("P10", "P4, three spellings, the first one and another now and then", "syllable", "ring", glue=0.5, leaps=True, options=OPTIONS, habit="slip"),
    Machine("P12", "P4, whole bodies as spellings of the commonest units, a leaf for a sheet", "syllable", "ring", glue=0.5, leaps=True, options=OPTIONS, habit="sheet", whole=True),
    Machine("P13", "P4, the same spellings, the first one and another now and then", "syllable", "ring", glue=0.5, leaps=True, options=OPTIONS, habit="slip", whole=True),
    Machine("P14", "P6 and P12", "syllable", "ring", glue=0.5, leaps=True, start="filled", options=OPTIONS, habit="sheet", whole=True),
    Machine("P11", "P6 and P10", "syllable", "ring", glue=0.5, leaps=True, start="filled", options=OPTIONS, habit="slip"),
)


if __name__ == "__main__":
    main()
