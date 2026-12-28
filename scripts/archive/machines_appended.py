"""
Do machines built on the two layers of the vocabulary close the holes of S1? (RemoteFox, 3 Oct 2026)

The vocabulary of the manuscript has two layers (docs/FACTS.md A16, scripts/long_discs.py): 72 % of the words fit
the pattern front piece + count of e + back piece and are 1 397 different; the other 28 % carry two thirds of the
vocabulary and 81 % of them can be cut into two words that fit, typically l or ol before a common word. S1 of
scripts/machines_synthesis.py (a sheet of 514 open cells, the commonest words of the input on cells, the others
abbreviated by one cell with a prefix, a grille changed by the sheet, rules of copying) fails on the words that
stand once (34 % against 65 %), on the vocabulary (2 108 against 3 290) and on the fashion of the sheet. The
machines here are built over it (its Writer, lay, grilled, labelled, measured are used as they are; the sheet is
its sheet() with other limits):

S4   S1 with the large sheet: every cell is open where the manuscript has the form at least once.
S5a  S4 where a word that is not on the list takes an appendage instead of the prefix of S1: a short piece that
     the manuscript glues before a word of that first glyph (l, ol, r, che...; from the words outside the pattern
     cut in two, with their frequencies), and only one that takes the word out of the pattern, so that it is not
     read as another cell. The appendage carries the class of the last letter of the input word;
     the commonest last letters take none, as many of them as bring the share of appended words closest to the
     share of the manuscript words outside the pattern.
S5b  S4 where the scribe pads that share of the words (those without the prefix of S1) with an appendage of his
     free choice, drawn by the frequencies of the manuscript, 2.5 times more often one of the two pieces that are
     the fashion of the sheet. It carries nothing; the reader takes it off.
S6   two long discs instead of the sheet and no list of words: the onset of the first syllable sets the front
     disc (all cores), the rest of the first syllable the back disc (all counts of e with back pieces), a closed
     combination is a stop and the back disc goes on to the next open one. The places on both discs go by the
     frequency of the piece (shares of 124 and 243 places, every piece at least once: 154 and 347 places). After every word the front disc is turned by the place of the back piece just
     written and the back disc by the place of the core just written (the chain with a stop of M7 B, O2, S3);
     back to rest at the start of a line. No grille.
S7   the discs of S6 without the chain, the appendage of S5a on every word (class of the last letter), the
     grille of S1.
S8   added: the large sheet as a full glossary. All the words of the input are ranked by frequency; the first
     sheetful stands on the cells, the next sheetfuls on the same cells with the first, the second... appendage of
     the first glyph of the cell. It is the upper limit of what a cell with an appendage can keep of the input
     (every word its own form), so it says whether the hole of S1 is the abbreviation or the size of the sheet.
     Two discs with stops and no chain are the same thing as a sheet when the words are put on them the same way,
     so S7 differs from S5a only by having no list; S8 is the other end, a list of everything.

Measures: those of S1 to S3 (machines_synthesis.measured), and on the same output
- locality (docs/FACTS.md P43, scripts/topic_locality.py): own repeated words a document and the ratio of words
  bound to a paragraph, documents of 90 words, words without their beginning,
- the share of words outside the pattern and how many of the different ones can be cut into two words that fit
  (as scripts/long_discs.py),
- the fashion of the sheet on the first glyph after the beginning (where an appendage stands): bits the block of
  300 words knows about it above the same glyphs dealt at random,
- reading back: the share of words whose cell and appendage come from one word of the input only, the share
  whose written form comes apart into beginning, appendage and cell in one way only, and for the chain the
  share that lands where no other setting lands.
Nothing is merged: the sheet holds the forms as transcribed, so the vocabulary is set against the manuscript as
transcribed (hands 2 and 3, first 20 000 words: 4 261 different, 68 % once) next to the 3 290 of the merged B.

What is put in by the tables and what is a test. The cells, the pieces, the appendages, the seam and the line
rules are read off the manuscript, so the shape of the word, the pieces, the seam, the edges of the line, the
binding of front and back piece, the closed cells, the words found in B and the share outside the pattern come
largely for free. Tests are what the input and the machine must give: the words that stand once, the size of the
vocabulary, the fashion of the sheet, locality, the gain of the next word, the trace of the state, the four
cores. Control: the same machine over the same text with the words of the input shuffled (mixed); what comes out
the same is not earned by the machine over a text.

Predictions, written before measuring (medians over the texts; S1 and the manuscript in brackets):
- S4: different words 2 800 (S1 2 108; manuscript 3 290 merged, 4 261 as transcribed), once 40 % (34 %; 65 to
  68 %), four cores 42 %, word gain 0.000, sheet -> back piece 0.045 (0.042; 0.11 to 0.15), outside the pattern
  7 % (manuscript 28 %), bound ratio 1.3 (S1 1.3; manuscript 1.08 to 1.15), own words 0.02. The size of the sheet
  does not close the hole.
- S5a: appended 20 % of the words, different words 3 200, once 45 %, spread of length 1.55 (S1 1.43; 1.56),
  outside the pattern 20 %, sheet -> back piece 0.045, bound ratio 1.3; cell and appendage from one word only
  in 83 % of the words.
- S5b: different words 4 500, once 55 %, and the same in the mixed control (the pad is dice, not text); sheet ->
  back piece stays 0.045, because the appendage is a front piece; sheet -> first glyph at least twice that of S4;
  outside the pattern 30 %.
- S6: word gain 0.03 (S3 0.060), ending -> core 0.25 (manuscript 0.03 to 0.08), four cores 22 % (45 and 53 %),
  different words 3 500, once 45 %, sheet -> back piece 0.01, landing single in 60 % of the words. The longer
  discs bring vocabulary and bring back the trace of the state.
- S7: word gain 0.000, four cores 45 % (they come from the onsets of the input), different words 1 800, once
  30 %, binding of front and back piece 0.25 (S1 0.44; 0.32 to 0.35), read back from one word 15 %. Farther
  than S1 on the vocabulary.
- S8: different words 5 500, once 62 %, outside the pattern 22 %, read back 97 %; fails on locality: own words
  0.3 a document (manuscript 0.01 to 0.07), bound ratio 1.45 (1.08 to 1.15). A machine that keeps every rare
  word keeps what the text is about.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_appended.py [tables] [reference] [machines] [examples] [summary] [every=N] [S4 ...]
"""

from __future__ import annotations

import sys
import json
import math
import random
import functools
import statistics
import machines_synthesis as ms
from pathlib import Path
from lines import GLYPHS
from slot_rings import cut
from lm_gain import read_text
from collections import Counter
from cipher_family import onset
from cipher_family import SHEET
from cipher_family import VOWELS
from cipher_family import ranking
from syllable_id import syllabify
from multiprocessing import Pool
from machines_labels import mutual
from collections import defaultdict
from topic_locality import locality
from machines_labels import read_rows
from machines_words import manuscript

STORE = Path("machines_appended")
MACHINES = ("S1", "S4", "S5a", "S5b", "S6", "S7", "S8")
PLAIN = "plain"
CHAINED = ("S6",)
PREFIXED = ("S1", "S4", "S5b")
APPENDED = ("S5a", "S5b", "S7", "S8")
SMALL_SHEET = (ms.ROWS, ms.COLUMNS, ms.OPEN, ms.RING)
LARGE_SHEET = (1000, 1000, 1, 200)
OUTPUT = ms.OUTPUT
SHORT = 2
PIECES = 6
RARE = 5
LIKED = 2
COMMON = 6
FRONT_PLACES = 124
BACK_PLACES = 243
DOCUMENT = 90
WORKERS = 2
DEALS = 3


def main() -> None:
    STORE.mkdir(exist_ok=True)
    chosen = sys.argv[1:] or ["tables", "reference", "machines", "summary"]

    if "tables" in chosen:
        tables()

    if "reference" in chosen:
        reference()

    if "examples" in chosen:
        examples()

    if "machines" in chosen:
        machines()

    if "summary" in chosen:
        summary()


def tables() -> None:
    """
    What is read off the manuscript: the two sheets, the appendages and the discs.
    """
    for label, large in (("sheet of S1", False), ("large sheet", True)):
        use_sheet(large)
        table = ms.sheet()
        print(f"  {label}: {len(table.rows)} rows, {len(table.columns)} columns, {len(table.open)} open cells, prefixes {table.prefixes[:2]}")

    print(f"  words of hands 1 to 3 outside the pattern: {outside_share():.1%}")
    print(f"  appendages by the first glyph of the word they stand before (at most {PIECES}, each at least {RARE} times):")
    for glyph, options in sorted(glued().items(), key=lambda item: -sum(n for _, n in item[1])):
        print(f"    before {glyph:<4} " + ", ".join(f"{piece} {n}" for piece, n in options))

    print(f"  commonest appendages (the fashion of a sheet is {LIKED} of them): {', '.join(common_pieces())}")
    front, back = rings()
    table = ms.sheet()
    print(f"  front disc: {len(front)} places, " + ", ".join(f"{table.rows[r] or '-'} {n}" for r, n in Counter(front).most_common(8)))
    print(f"  back disc: {len(back)} places, " + ", ".join(f"{''.join(table.columns[c]) or '-'} {n}" for c, n in Counter(back).most_common(8)))


def reference() -> None:
    """
    The new measures on the manuscript, by the same functions as on the machines.
    """
    out = {}
    for label, words in (("hands 2 and 3 as transcribed", list(manuscript("23"))[:OUTPUT]), ("hand 1 as transcribed", list(manuscript("1"))[:OUTPUT])):
        out[label] = {"words": len(words), **vocabulary(words), **pattern(words)}
        print(f"  {label}: {shown(out[label])}")

    rows = read_rows()
    for hand in "123":
        words = list(manuscript(hand))
        text = [row for row in rows if row.hand == hand and row.kind.startswith("P") and row.words]
        blocks, count = defaultdict(list), defaultdict(int)
        for row in text:
            blocks[(row.sheet, count[row.sheet] // SHEET)] += row.words
            count[row.sheet] += len(row.words)
        units = [unit for unit in blocks.values() if len(unit) >= 200]
        out[f"hand {hand}"] = {"sheet first glyph": favour([[after_beginning(w) for w in unit] for unit in units], random.Random(hand)), **local(words, random.Random(hand))}
        print(f"  hand {hand}: {shown(out[f'hand {hand}'])}")

    (STORE / "reference.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


def machines() -> None:
    chosen = [m for m in MACHINES + (PLAIN,) if m in sys.argv[1:]] or MACHINES + (PLAIN,)
    every = int(next((a.split("=")[1] for a in sys.argv if a.startswith("every=")), "1"))
    path = STORE / "runs.jsonl"
    done = {(r["name"], r["machine"], r["mixed"]) for r in ms.rows_of(path)}
    names = ms.chosen_texts()[::every]
    jobs = [(name, machine, mixed) for mixed in (False, True) for name in names for machine in chosen if not (machine == PLAIN and mixed)]
    jobs = [job for job in jobs if job not in done]
    print(f"  {len(jobs)} runs to do, {len(done)} kept", flush=True)
    with Pool(WORKERS) as pool, path.open("a") as store:
        for row in pool.imap_unordered(run, jobs):
            store.write(json.dumps(row) + "\n")
            store.flush()
            print(f"  {row['machine']:<5} {'mixed' if row['mixed'] else 'text ':<6} {row['name'][:40]:<42} kinds {row['kinds']} once {row['once']:.0%}", flush=True)


def run(job: tuple[str, str, bool]) -> dict:
    name, machine, mixed = job
    plain = [w for w in read_text(name) if w][: OUTPUT + 200]
    if mixed:
        random.Random(name + "mixed").shuffle(plain)

    row = {"name": name, "machine": machine, "mixed": mixed}
    if machine == PLAIN:
        row.update(vocabulary(plain[:OUTPUT]))
        row.update(local(plain[:OUTPUT], random.Random(name), bodies=False))
        return row

    use_sheet(machine != "S1")
    rng = random.Random(name + machine)
    paragraphs, labels, used, writer = write(machine, plain, rng)
    words = [w for p in paragraphs for line in p for w in line][:OUTPUT]
    row.update(ms.measured(paragraphs, labels, used, rng))
    row.update(pattern(words))
    row.update(local(words, random.Random(name)))
    row.update(read_back(writer, words, machine))
    bodies = vocabulary([ms.split_begin(w)[1] for w in words])
    row["body kinds"], row["body once"] = bodies["kinds"], bodies["once"]
    row["sheet first glyph"] = favour([[after_beginning(w) for w in words[at : at + SHEET]] for at in range(0, len(words) - SHEET + 1, SHEET)], rng)
    row["listed"] = writer.exact / len(writer.plan.log)
    row["appended"] = appended_share(writer)
    return row


def use_sheet(large: bool) -> None:
    """
    Set the limits of the sheet of machines_synthesis: the sheet of S1, or every cell the manuscript has.
    """
    wanted = LARGE_SHEET if large else SMALL_SHEET
    if (ms.ROWS, ms.COLUMNS, ms.OPEN, ms.RING) == wanted:
        return

    ms.ROWS, ms.COLUMNS, ms.OPEN, ms.RING = wanted
    ms.sheet.cache_clear()
    rings.cache_clear()


def write(machine: str, plain: list[str], rng: random.Random) -> tuple[list, list, int, ms.Writer]:
    writer = writer_for(machine, plain, rng)
    order = plain if machine in CHAINED else ms.grilled(plain, rng)
    paragraphs = ms.lay(order, writer, rng)
    used = sum(len(w) for w in order[:OUTPUT])
    labels = ms.labelled(plain, writer_for(machine, plain, random.Random(1)), OUTPUT // ms.PAGE)
    return paragraphs, labels, used, writer


def writer_for(machine: str, plain: list[str], rng: random.Random) -> ms.Writer:
    kinds = {"S5a": AppendingWriter, "S5b": PaddingWriter, "S6": DiscWriter, "S7": DiscWriter, "S8": GlossaryWriter}
    return kinds.get(machine, ms.Writer)(machine, plain, rng)


@functools.lru_cache
def glued() -> dict[str, list[tuple[str, int]]]:
    """
    The short pieces the manuscript glues before a word, by the first glyph of that word: the words of hands 1 to
    3 outside the pattern that can be cut into a piece of at most SHORT glyphs and a word, both fitting the pattern.
    """
    seen = defaultdict(Counter)
    for word in map(glyphs, manuscript("123")):
        if cut(word):
            continue

        at = next((k for k in range(1, min(SHORT, len(word) - 1) + 1) if cut(word[:k]) and cut(word[k:])), None)
        if at is not None:
            seen[word[at]]["".join(word[:at])] += 1

    found = {glyph: [(piece, n) for piece, n in pieces.most_common(PIECES) if n >= RARE] for glyph, pieces in seen.items()}
    return {glyph: options for glyph, options in found.items() if options}


@functools.lru_cache
def outside_share() -> float:
    words = manuscript("123")
    return sum(not cut(glyphs(w)) for w in words) / len(words)


@functools.lru_cache
def common_pieces() -> tuple[str, ...]:
    seen = Counter()
    for options in glued().values():
        seen.update(dict(options))
    return tuple(piece for piece, _ in seen.most_common(COMMON))


@functools.lru_cache
def rings() -> tuple[list[int], list[int]]:
    """
    The two discs: every core and every column of the sheet stands on its disc as many times as its share of the
    words asks, at least once.
    """
    table = ms.sheet()
    front, back = Counter(), Counter()
    for (r, c), n in table.open.items():
        front[r] += n
        back[c] += n
    return places(front, FRONT_PLACES), places(back, BACK_PLACES)


def places(weight: Counter, size: int) -> list[int]:
    total = sum(weight.values())
    count = {k: max(1, round(size * n / total)) for k, n in weight.items()}
    return [k for k in sorted(weight) for _ in range(count[k])]


def end_classes(candidates: Counter, total: int) -> dict[str, int]:
    """
    The class of the last letter that an appendage carries. The last letters of the candidate words are ranked by
    frequency; the commonest take no appendage, as many of them as bring the share of appended words closest to
    the share of the manuscript words outside the pattern.
    """
    finals = Counter()
    for word, n in candidates.items():
        finals[word[-1]] += n
    ranked = [final for final, _ in finals.most_common()]
    appended = lambda silent: sum(finals[final] for final in ranked[silent:]) / total
    silent = min(range(len(ranked) + 1), key=lambda count: abs(appended(count) - outside_share()))
    return {final: k for k, final in enumerate(ranked[silent:])}


@functools.lru_cache(maxsize=None)
def options_for(cell: str) -> tuple[tuple[str, int], ...]:
    """
    The appendages that may stand before a cell: those the manuscript glues before its first glyph and that take
    the word out of the pattern, so that the reader sees the word is appended and does not read another cell.
    """
    return tuple((piece, n) for piece, n in glued().get(ms.first_glyph(cell), []) if not cut(glyphs(piece + cell)))


def appendage(rank: int | None, cell: str) -> str:
    options = options_for(cell)
    if rank is None or not options:
        return ""
    return options[min(rank, len(options) - 1)][0]


def first_syllable(word: str) -> tuple[str, str]:
    return onset(syllabify(word, VOWELS)[0])


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def after_beginning(word: str) -> str:
    return ms.first_glyph(ms.split_begin(word)[1])


def vocabulary(words: list[str]) -> dict[str, float]:
    seen = Counter(words)
    return {"kinds": len(seen), "once": sum(n == 1 for n in seen.values()) / len(seen)}


def pattern(words: list[str]) -> dict[str, float]:
    """
    The words outside the pattern front piece + count of e + back piece, and how many of the different ones can
    be cut into two words that fit (as scripts/long_discs.py).
    """
    cut_up = [glyphs(w) for w in words]
    fitting = [w for w in cut_up if cut(w)]
    outside = [w for w in cut_up if not cut(w)]
    different = set(outside)
    two = sum(any(cut(w[:k]) and cut(w[k:]) for k in range(1, len(w))) for w in different)
    inside = vocabulary(fitting)
    return {
        "outside": len(outside) / len(words),
        "outside kinds": len(different),
        "outside once": vocabulary(outside)["once"] if outside else math.nan,
        "outside cut": two / len(different) if different else math.nan,
        "fitting kinds": inside["kinds"],
        "fitting once": inside["once"],
    }


def local(words: list[str], rng: random.Random, bodies: bool = True) -> dict[str, float]:
    """
    Own repeated words a document and the ratio of words bound to a paragraph (scripts/topic_locality.py), on
    documents of DOCUMENT words; written words without their beginning.
    """
    if bodies:
        words = [ms.split_begin(w)[1] for w in words]
    documents = [words[at : at + DOCUMENT] for at in range(0, len(words) - DOCUMENT + 1, DOCUMENT)]
    found = locality(documents, rng)
    return {"own words": found["own"], "own z block": found["own z block"], "bound ratio": found["bound ratio"], "bound z": found["bound z"]}


def favour(units: list[list[str]], rng: random.Random) -> float:
    """
    The bits the unit knows about the value, above the same values dealt among the units at random.
    """
    real = mutual([(n, value) for n, unit in enumerate(units) for value in unit])
    pool = [value for unit in units for value in unit]
    dealt = []
    for _ in range(DEALS):
        rng.shuffle(pool)
        pairs, at = [], 0
        for n, unit in enumerate(units):
            pairs += [(n, value) for value in pool[at : at + len(unit)]]
            at += len(unit)
        dealt.append(mutual(pairs))
    return real - statistics.fmean(dealt)


def read_back(writer: ms.Writer, words: list[str], machine: str) -> dict[str, float]:
    """
    How much of the input a reader with the tables gets back: the words whose cell and appendage come from one
    word of the input only, the words of the chain that land where no other setting lands, both together, and the
    written words that come apart into beginning, appendage and cell in one way only.
    """
    log = writer.plan.log
    sources = defaultdict(set)
    for word, _, piece, r, c in log:
        sources[(piece, r, c)].add(word)
    alone = [len(sources[(piece, r, c)]) == 1 for _, _, piece, r, c in log]
    single = getattr(writer, "singles", None) or [True] * len(log)
    return {
        "source unique": statistics.fmean(alone),
        "landing single": statistics.fmean(single),
        "read back": statistics.fmean(a and s for a, s in zip(alone, single)),
        "parse unique": parse_unique(words, machine),
    }


def parse_unique(words: list[str], machine: str) -> float:
    """
    The share of the written words that a reader who knows the rules takes apart in one way only: a beginning or
    none, then a cell, a prefix of S1 with a cell, or an appendage with a cell it may stand before.
    """
    table = ms.sheet()
    cells = {ms.written_cell(rc) for rc in table.open}
    prefixes = set(table.prefixes[:2]) if machine in PREFIXED else set()
    ways = {}
    for word in set(words):
        ways[word] = 0
        for begin in ("",) + ms.BEGINNINGS:
            if not word.startswith(begin):
                continue

            rest = word[len(begin) :]
            ways[word] += rest in cells
            ways[word] += sum(rest.startswith(piece) and rest[len(piece) :] in cells for piece in prefixes)
            if machine in APPENDED:
                ways[word] += sum(rest[at:] in cells and any(piece == rest[:at] for piece, _ in options_for(rest[at:])) for at in range(1, len(rest)))
    return sum(ways[word] == 1 for word in words) / len(words)


def appended_share(writer: ms.Writer) -> float:
    pads = getattr(writer, "pads", None) or [""] * len(writer.plan.log)
    return statistics.fmean(bool(piece or pad) for (_, _, piece, _, _), pad in zip(writer.plan.log, pads))


def examples() -> None:
    """
    AQUA and a longer phrase written by every machine with the tables of the Latin herbarium.
    """
    plain = [w for w in read_text(ms.REFERENCE) if w][:OUTPUT]
    rank = ranking(plain)
    out = {}
    for machine in MACHINES:
        use_sheet(machine != "S1")
        table = ms.sheet()
        words = ms.PHRASE.split()
        known = plain if machine == "S1" else plain + [w for w in words if w not in rank]
        writer = writer_for(machine, known, random.Random(machine))
        order = words if machine in CHAINED else ms.grilled(words, random.Random(machine))
        steps = []
        for k, word in enumerate(order):
            body = writer.body(word, k, k == 0)
            _, listed, piece, r, c = writer.plan.log[-1]
            pad = getattr(writer, "pads", [""])[-1]
            steps.append({"word": word, "rank": rank.get(word), "listed": listed, "appendage": pad or piece, "row": table.rows[r], "column": "".join(table.columns[c]), "body": body, "turn": list(writer.turn)})
        copied = ms.lay(order, writer_for(machine, known, random.Random(machine)), random.Random(machine + "copy"))
        out[machine] = {"order": order, "steps": steps, "copied": copied}
        print(f"\n  {machine}: order {' '.join(order)}")
        for s in steps:
            print(f"     {s['word']:<10} rank {str(s['rank']):<6} {'list' if s['listed'] else 'rest'}  appendage {s['appendage'] or '-':<4} row {s['row'] or '-':<6} column {s['column'] or '-':<7} -> {s['body']:<14} turn after {s['turn']}")
        print("     copied out: " + " / ".join(" ".join(line) for p in copied for line in p))
    (STORE / "examples.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


def summary() -> None:
    rows = ms.rows_of(STORE / "runs.jsonl")
    if (STORE / "reference.json").exists():
        print("  manuscript, new measures:")
        for label, values in json.loads((STORE / "reference.json").read_text()).items():
            print(f"    {label}: {shown(values)}")

    old = Path("machines_synthesis/reference.json")
    if old.exists():
        ref = json.loads(old.read_text())
        print(f"  manuscript A: {ref['A']}\n  manuscript B: {ref['B']}")
        for hand, values in ref["own"].items():
            print(f"  manuscript hand {hand}: " + ", ".join(f"{k} {v:.3f}" for k, v in values.items()))

    plain = [r for r in rows if r["machine"] == PLAIN]
    if plain:
        print(f"\n  input texts ({len(plain)}): " + ", ".join(f"{key} {spread(plain, lambda r, key=key: r[key], '.2f')}" for key in ("kinds", "once", "own words", "own z block", "bound ratio")))

    for mixed, title in ((False, "the text as it stands"), (True, "CONTROL: the words of the input shuffled")):
        mine = {m: [r for r in rows if r["machine"] == m and r["mixed"] == mixed] for m in MACHINES}
        mine = {m: found for m, found in mine.items() if found}
        if not mine:
            continue

        print(f"\n  {title}; median (least..most); texts: " + ", ".join(f"{m} {len(found)}" for m, found in mine.items()))
        print(f"  {'':<34}" + "".join(f"{m:>26}" for m in mine))
        for label, key, form in MEASURES:
            print(f"  {label:<34}" + "".join(f"{spread(found, key, form):>26}" for found in mine.values()))
        print(f"  {'word gain at most 0.025, texts':<34}" + "".join(f"{sum(r['word gain'] <= 0.025 for r in found):>26}" for found in mine.values()))
        print(f"  {'facts failed in over half':<34}")
        for m, found in mine.items():
            often = Counter(f for r in found for f in r["failed"])
            print(f"    {m}: " + ", ".join(f"{f} ({n})" for f, n in often.most_common() if n > len(found) / 2))


def spread(rows: list[dict], key, form: str) -> str:
    values = [key(r) for r in rows]
    values = [v for v in values if v is not None and not (isinstance(v, float) and math.isnan(v))]
    if not values:
        return "-"
    return f"{statistics.median(values):{form}} ({min(values):{form}}..{max(values):{form}})"


def shown(values: dict) -> str:
    return ", ".join(f"{k} {v:.3f}" if isinstance(v, float) else f"{k} {v}" for k, v in values.items())


class AppendingWriter(ms.Writer):
    """
    S5a: the list and the abbreviation of S1; a word that is not on the list takes an appendage by its last letter.
    """

    def __init__(self, machine: str, plain: list[str], rng: random.Random) -> None:
        super().__init__(machine, plain, rng)
        self.classes = end_classes(Counter(w for w in plain if w not in self.plan.cells), len(plain))

    def body(self, word: str, at: int, rest: bool) -> str:
        super().body(word, at, rest)
        _, listed, _, r, c = self.plan.log[-1]
        cell = ms.written_cell((r, c))
        piece = "" if listed else appendage(self.classes.get(word[-1]), cell)
        self.plan.log[-1] = (word, listed, piece, r, c)
        return piece + cell


class PaddingWriter(ms.Writer):
    """
    S5b: S1 on the large sheet; the scribe pads a share of the words by the fashion of the sheet.
    """

    def __init__(self, machine: str, plain: list[str], rng: random.Random) -> None:
        super().__init__(machine, plain, rng)
        self.liked: set[str] = set()
        self.liked_on = -1
        self.pads: list[str] = []

    def body(self, word: str, at: int, rest: bool) -> str:
        written = super().body(word, at, rest)
        if at // SHEET != self.liked_on:
            self.liked_on = at // SHEET
            self.liked = set(self.rng.sample(common_pieces(), LIKED))

        options = options_for(written)
        pad = ""
        if not self.plan.log[-1][2] and options and self.rng.random() < outside_share():
            pad = self.rng.choices([piece for piece, _ in options], [n * (ms.FASHION if piece in self.liked else 1) for piece, n in options])[0]

        self.pads.append(pad)
        return pad + written


class DiscWriter(ms.Writer):
    """
    S6 and S7: two discs with stops and no list. The first syllable sets them; S6 turns them after every word,
    S7 adds an appendage by the last letter.
    """

    def __init__(self, machine: str, plain: list[str], rng: random.Random) -> None:
        super().__init__(machine, plain, rng)
        table = ms.sheet()
        syllables = [first_syllable(w) for w in plain]
        self.heads = ranking([head for head, _ in syllables])
        self.rests = ranking([rest for _, rest in syllables])
        self.classes = {} if machine in CHAINED else end_classes(Counter(plain), len(plain))
        self.front, self.back = rings()
        self.at_front = {r: self.front.index(r) for r in set(self.front)}
        self.at_back = {c: self.back.index(c) for c in set(self.back)}
        self.landing = {r: [self.land(r, c) for c in range(len(table.columns))] for r in range(len(table.rows))}
        self.singles: list[bool] = []

    def body(self, word: str, at: int, rest: bool) -> str:
        table = ms.sheet()
        if rest:
            self.turn = (0, 0)

        head, rime = first_syllable(word)
        r = self.heads.get(head, len(self.heads)) % len(table.rows)
        c = self.landing[r][self.rests.get(rime, len(self.rests)) % len(table.columns)]
        row, column, single = self.chained(r, c) if self.machine in CHAINED else (r, c, True)
        cell = ms.written_cell((row, column))
        piece = appendage(self.classes.get(word[-1]), cell)
        self.singles.append(single)
        self.plan.log.append((word, False, piece, r, c))
        return piece + cell

    def chained(self, r: int, c: int) -> tuple[int, int, bool]:
        """
        The setting under the turned discs; a closed combination goes on to the next open one of the row. Single
        when no other setting of the two discs is written the same way under this turn.
        """
        row = self.turned_row(r)
        column = self.turned_column(row, c)
        rows = sum(self.turned_row(x) == row for x in self.at_front)
        columns = sum(self.turned_column(row, x) == column for x in self.at_back)
        self.turn = (self.at_back[column], self.at_front[row])
        return row, column, rows * columns == 1

    def turned_row(self, r: int) -> int:
        return self.front[(self.at_front[r] + self.turn[0]) % len(self.front)]

    def turned_column(self, row: int, c: int) -> int:
        return self.landing[row][self.back[(self.at_back[c] + self.turn[1]) % len(self.back)]]


class GlossaryWriter(ms.Writer):
    """
    S8: every word of the input has its own place: the first sheetful on the bare cells, the next ones on the
    cells with the first, the second... appendage that goes before the first glyph of the cell.
    """

    def __init__(self, machine: str, plain: list[str], rng: random.Random) -> None:
        super().__init__(machine, plain, rng)
        table = ms.sheet()
        self.slots = [(rc, "") for rc in table.ranked]
        for level in range(PIECES):
            for rc in table.ranked:
                options = options_for(ms.written_cell(rc))
                if len(options) > level:
                    self.slots.append((rc, options[level][0]))
        self.number = ranking(plain)

    def body(self, word: str, at: int, rest: bool) -> str:
        (r, c), piece = self.slots[self.number.get(word, len(self.number)) % len(self.slots)]
        self.exact += not piece
        self.plan.log.append((word, not piece, piece, r, c))
        return piece + ms.written_cell((r, c))


MEASURES = (
    ("facts of 21", lambda r: r["facts"], ".0f"),
    ("word gain", lambda r: r["word gain"], ".3f"),
    ("core gain", lambda r: r["core gain"], ".3f"),
    ("ending -> core", lambda r: r["ending core"], ".3f"),
    ("four cores", lambda r: r["four"], ".0%"),
    ("different words", lambda r: r["kinds"], ".0f"),
    ("of them once", lambda r: r["once"], ".0%"),
    ("different without beginning", lambda r: r["body kinds"], ".0f"),
    ("of them once", lambda r: r["body once"], ".0%"),
    ("found in B", lambda r: r["found"], ".0%"),
    ("spread of word length", lambda r: r["shape"]["spread"], ".2f"),
    ("word length", lambda r: r["shape"]["length"], ".2f"),
    ("1 piece", lambda r: r["shape"]["pieces"][0], ".0%"),
    ("2 pieces", lambda r: r["shape"]["pieces"][1], ".0%"),
    ("3 pieces", lambda r: r["shape"]["pieces"][2], ".0%"),
    ("cannot be cut into pieces", lambda r: r["shape"]["pieces"][4], ".0%"),
    ("seam", lambda r: r["seam"], ".3f"),
    ("binding front-back", lambda r: r["binding"], ".2f"),
    ("count of e ~ back piece", lambda r: r["own"]["e back bits"], ".2f"),
    ("in closed cells", lambda r: r["own"]["in closed cells"], ".0%"),
    ("first word bare", lambda r: r["edges"]["first bare"], ".0%"),
    ("inside bare", lambda r: r["edges"]["inside bare"], ".0%"),
    ("last word no e", lambda r: r["edges"]["last no e"], ".0%"),
    ("inside no e", lambda r: r["edges"]["inside no e"], ".0%"),
    ("last word on m", lambda r: r["edges"]["last m"], ".0%"),
    ("inside on m", lambda r: r["edges"]["inside m"], ".0%"),
    ("same first glyph below", lambda r: r["edges"]["same below"], ".2f"),
    ("sheet -> back piece", lambda r: r["own"]["sheet bits"], ".3f"),
    ("sheet rank correlation", lambda r: r["own"]["sheet rank"], ".2f"),
    ("sheet sorted shares", lambda r: r["own"]["sheet sorted"], ".3f"),
    ("sheet -> first glyph", lambda r: r["sheet first glyph"], ".3f"),
    ("sheet -> whole word", lambda r: r["own"]["word sheet bits"], ".3f"),
    ("labels o before tall", lambda r: r["own"].get("label o before tall"), ".0%"),
    ("labels on o", lambda r: r["own"].get("label o"), ".0%"),
    ("glyphs a letter of input", lambda r: r["length"], ".2f"),
    ("own words a document", lambda r: r["own words"], ".2f"),
    ("own words z in blocks", lambda r: r["own z block"], ".1f"),
    ("bound ratio", lambda r: r["bound ratio"], ".2f"),
    ("outside the pattern", lambda r: r["outside"], ".0%"),
    ("different outside", lambda r: r["outside kinds"], ".0f"),
    ("of them cut in two", lambda r: r["outside cut"], ".0%"),
    ("different that fit", lambda r: r["fitting kinds"], ".0f"),
    ("words on the list", lambda r: r["listed"], ".0%"),
    ("words appended", lambda r: r["appended"], ".0%"),
    ("source unique", lambda r: r["source unique"], ".0%"),
    ("landing single", lambda r: r["landing single"], ".0%"),
    ("read back", lambda r: r["read back"], ".0%"),
    ("comes apart one way", lambda r: r["parse unique"], ".0%"),
)


if __name__ == "__main__":
    main()
