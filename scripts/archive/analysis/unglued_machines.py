"""
The machines and the ciphers measured against the manuscript with the glued words cut apart (RemoteFox, 4 Oct 2026)

The 74 machines of docs/archiv/hypotezy_agenti/mechanismus.md, the family of compact ciphers, the Naibbe cipher and the
scribe's recipe (scripts/gen_e.py) were all measured against the manuscript as written, where a short piece is
glued to the next word (docs/FACTS.md A17). The output of a machine does not change here; what it is set against
does. scripts/unglued.py makes the cut manuscript (careful and loose form).

How a machine is measured again. The old script of the machine is run as it was (same text, same seed); the text
it measures is taken at the place where it builds facts.Context, so the old scripts are not changed and nothing
is written into their stores. That text is then cut by the function of scripts/unglued.py with the pieces of the
manuscript (l, ol, r, or... on the side the manuscript glues them) and the words of the machine's own output as
the rests, so that a machine which glues a prefix or an appendage itself (S1 to S8, W8) is set cut against the
cut manuscript. A machine that glues nothing is hardly cut; the share of its words cut is printed. Then the same
measures on the cut text and on the cut manuscript:
- the 21 facts of scripts/facts.py with ranges moved by the shift of the halves of B (unglued.shifted_facts),
- the gain of the next word and of the next core, ending -> next core, the four commonest cores, the different
  words in the first 20 000 and the share of them once, the spread of the length, the share outside the pattern,
  the words found in the cut B, the seam, the binding of front and back piece, own words and words bound to a
  paragraph (docs/FACTS.md P43), and the bits a block of 300 words knows about the back piece.
"In the band" counts four measures as the old summary table did, with the bands set from the cut manuscript the
same way: the gain of the next word from the lower of A and B minus 0.02 to the higher plus 0.02; the four cores
from the lower of A and B minus five points to the higher plus five; at least 61 % of the different words of B
(2 000 of 3 290 in the old table); length at most 2.0 glyphs a letter (the old value; cutting does not change
it). Ties go by the facts passed.

Controls. A machine without a text: the cipher over shuffled letters of the family, and S1, S5a and S8 over the
shuffled words of the input (what comes out the same is the tables, not the text). The check of the cutting
function is in scripts/unglued.py. The row "as made" repeats the old measures on the text as the machine wrote
it, to show that the text is the one measured before. Circle: the sheet, the pieces, the appendages, the seam
table and the line rules of the machines were read off the manuscript as written, glued words and all; the
shape of the word, the share outside the pattern, the seam and the words found in B come from those tables on
either side of the cut.

Texts: every machine on the texts its own script used, thinned (S machines every second of 50, the other first
machines and the rest fewer; the count is printed). Medians over the texts.

Predictions, written before the first run (careful form, medians):
- cut manuscript B: gain of the next word 0.033, four cores 69 %, 1 894 different words, 63 % once (measured in
  scripts/unglued.py before this script was written; not a prediction).
- S1: 15 % of its words cut; gain of the next word 0.02; four cores 48 % (below the band of 50 to 74 %);
  1 500 different words, 30 % once; passes 11 facts. S5a: 20 % cut, 1 800 words, 35 % once, four cores 47 %.
  S8: 2 600 words, 55 % once, four cores 47 %, own words stay 0.2 a document.
- No machine of the S family is in the band on all four measures any more: the four cores fall out.
- O10, O2, M7 B: nothing to cut (under 2 % of the words); the vocabulary gets into the band (1 359, 987 and 855
  against at least 1 155) for O10 only; four cores 45 to 51 % fall out of the band. G1, G2 unchanged.
- W8 stays out on the length of the word. Naibbe: under 3 % cut, four cores 47 % out of the band, no seam.
- The recipe gen_e: 15 % cut (it copies the glued words of B), passes 18 of 21.
- Shuffled letters: unchanged, 13 or 14 facts, the highest count of the family again.
- New order: the first twelve are no longer led by S1; a chain machine (O10) or a control leads. Nothing fits
  on all four bands and on the words once at the same time.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/unglued_machines.py [reference] [first] [rest] [summary] > unglued/machines_<mode>_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import gen_e
import random
import functools
import statistics
import cipher_marks
import naibbe_tests
import machine_prism
import cipher_family
import machines_edges
import machines_words
import machines_grille
import machines_labels
import machines_appended
import machines_synthesis as ms
from pathlib import Path
from facts import Fact
from facts import FACTS
from facts import Context
from unglued import SIZE
from unglued import fits
from unglued import share
from unglued import Cutter
from unglued import WRITTEN
from core_gain import gain
from core_gain import cores
from collections import Counter
from unglued import paragraphs
from dataclasses import dataclass
from multiprocessing import Pool
from cipher_family import traces
from unglued import shifted_facts
from cipher_family import variety
from machines_labels import pieces
from unglued import manuscript_cutter
from machines_appended import favour
from topic_locality import locality
from machines_grille import seam_bits

STORE = Path("unglued")
RUNS = STORE / "machines_runs.jsonl"
REFERENCE = STORE / "machines_reference.json"
OLD_TABLE = STORE / "old_table.tsv"
GAIN = "word-bigram gain (bits)"
WORKERS = 3
SHEET = 300
DOCUMENT = 90
GAIN_PAD = 0.02
CORES_PAD = 0.05
KINDS_SHARE = 2000 / 3290
LENGTH_MOST = 2.0
RECIPE_SEEDS = ("101", "7", "8")
AS_MADE = "as made"
MAIN = "careful"
SHOWN = 12
ONCE_FAR = 0.10
SHEET_FAR = 0.5
OWN_FAR = 0.1

Word = tuple[str, ...]
Text = list[list[list[Word]]]


def main() -> None:
    STORE.mkdir(exist_ok=True)
    wanted = sys.argv[1:] or ["reference", "first", "rest", "summary"]
    if "reference" in wanted:
        reference()

    if "first" in wanted:
        machines(first=True)

    if "rest" in wanted:
        machines(first=False)

    if "summary" in wanted:
        summary()

    if "markdown" in wanted:
        markdown()


def reference() -> None:
    """
    The ranges of the sieve and the measures of the manuscript for every form, stored for the workers.
    """
    out = {}
    for form in (WRITTEN, "careful", "loose"):
        facts = shifted_facts(form)
        ranges = {fact.name: (fact.low, fact.high) for fact in facts}
        known = sorted({"".join(w) for p in paragraphs("B", form) for line in p for w in line})
        out[form] = {"ranges": ranges, "known": known}
        REFERENCE.write_text(json.dumps(out))
        for language in "AB":
            text = paragraphs(language, form)
            out[form][language] = measure(text, form)
        half = len(paragraphs("B", form)) // 2
        out[form]["B1"] = measure(paragraphs("B", form)[:half], form)
        out[form]["B2"] = measure(paragraphs("B", form)[half:], form)
        out[form]["bands"] = bands(out[form])
        REFERENCE.write_text(json.dumps(out))
        print(f"\nmanuscript, {form}: bands {told_bands(out[form]['bands'])}")
        for label in ("A", "B", "B1", "B2"):
            print(f"  {label:<3}" + told(out[form][label]))
        print("  ranges moved from the old ones: " + "; ".join(f"{fact.name} {old.low:g}..{old.high:g} -> {fact.low:.3g}..{fact.high:.3g}" for fact, old in zip(facts, FACTS) if (fact.low, fact.high) != (old.low, old.high)))


def bands(rows: dict) -> dict[str, tuple[float, float]]:
    gains = [rows[language]["word gain"] for language in "AB"]
    four = [rows[language]["four"] for language in "AB"]
    return {
        "word gain": (min(gains) - GAIN_PAD, max(gains) + GAIN_PAD),
        "four": (min(four) - CORES_PAD, max(four) + CORES_PAD),
        "kinds": (KINDS_SHARE * rows["B"]["kinds"], math.inf),
    }


def told_bands(found: dict) -> str:
    return f"gain of the next word {found['word gain'][0]:.3f} to {found['word gain'][1]:.3f}, four cores {found['four'][0]:.0%} to {found['four'][1]:.0%}, different words at least {found['kinds'][0]:.0f}, length at most {LENGTH_MOST}"


def told(row: dict) -> str:
    return (
        f"facts {row['facts']:>2}  word gain {row['word gain']:.3f}  core gain {row['core gain']:.3f}  ending->core {row['ending core']:.3f}  four {row['four']:.0%}  "
        f"kinds {row['kinds']:>5}  once {row['once']:.0%}  spread {row['spread']:.2f}  outside {row['outside']:.0%}  in B {row['found']:.0%}  seam {row['seam']:.3f}  "
        f"binding {row['binding']:.3f}  own {row['own words']:.2f}  bound {row['bound ratio']:.2f}  sheet {row['sheet back']:.3f}"
    )


def machines(first: bool) -> None:
    done = {(r["machine"], r["name"]) for r in rows_of(RUNS)}
    jobs = [(machine.code, name) for machine in MACHINES if machine.first == first for name in machine.texts() if (machine.code, name) not in done]
    print(f"{len(jobs)} runs to do, {len(done)} kept", flush=True)
    with Pool(WORKERS) as pool, RUNS.open("a") as store:
        for row in pool.imap_unordered(run, jobs):
            if row is None:
                continue

            store.write(json.dumps(row) + "\n")
            store.flush()
            print(f"  {row['machine']:<12}{row['name'][:36]:<38}cut {row[MAIN]['cut']:.1%}  {told(row[MAIN])}", flush=True)


def run(job: tuple[str, str]) -> dict | None:
    code, name = job
    machine = next(m for m in MACHINES if m.code == code)
    text = machine.write(name)
    if text is None:
        return None

    row = {"machine": code, "name": name, AS_MADE: measure(text, WRITTEN)}
    for form in ("careful", "loose") if machine.first else ("careful",):
        cut_text, cut_share = cut_like_the_manuscript(text, form)
        row[form] = {"cut": cut_share, **measure(cut_text, form)}
    return row


def cut_like_the_manuscript(text: Text, form: str) -> tuple[Text, float]:
    cutter = Cutter([line for p in text for line in p], pieces=manuscript_cutter().pieces)
    rule = cutter.loose if form == "loose" else cutter.careful
    out = [[[part for w in line for part in rule(w)] for line in p] for p in text]
    return out, share(len(rule(w)) > 1 for p in text for line in p for w in line)


@functools.lru_cache
def stored_reference(form: str, stamp: float) -> dict:
    return json.loads(REFERENCE.read_text())[form]


def measure(text: Text, form: str) -> dict:
    stored = stored_reference(form, REFERENCE.stat().st_mtime)
    context = Context(text)
    failed, values = [], {}
    for name, (low, high) in stored["ranges"].items():
        fact = next(f for f in FACTS if f.name == name)
        try:
            value = fact.measure(context)
        except ZeroDivisionError:
            value = math.nan
        values[name] = value
        if not low <= value <= high:
            failed.append(name)

    lines = [line for p in context.paragraphs for line in p]
    words = ["".join(w) for line in lines for w in line]
    known = set(stored["known"])
    ending_core, _, four = traces(context.paragraphs)
    rng = random.Random(1)
    kinds, once = variety(words)[1][1:]
    lengths = [len(w) for line in lines for w in line]
    bodies = [ms.split_begin(w)[1] for w in words]
    found = locality([bodies[at : at + DOCUMENT] for at in range(0, len(bodies) - DOCUMENT + 1, DOCUMENT)], rng)
    backs = [pieces(w)[4] for w in words]
    return {
        "words": len(words),
        "facts": len(FACTS) - len(failed),
        "failed": failed,
        "values": values,
        "word gain": values[GAIN],
        "core gain": gain(cores(context.paragraphs)),
        "ending core": ending_core,
        "four": four,
        "kinds": kinds,
        "once": once,
        "glyphs": statistics.fmean(lengths),
        "spread": statistics.pstdev(lengths),
        "outside": share(not fits(w) for line in lines for w in line),
        "found": share(w in known for w in words),
        "seam": seam_bits(lines),
        "binding": ms.binding([["".join(w) for w in line] for line in lines], rng),
        "own words": found["own"],
        "bound ratio": found["bound ratio"],
        "sheet back": favour([backs[at : at + SHEET] for at in range(0, len(backs) - SHEET + 1, SHEET)], rng),
    }


def summary() -> None:
    stored = json.loads(REFERENCE.read_text())
    old = old_table()
    for form in ("careful", "loose"):
        ranked = placed(form)
        table = [p for p in ranked if p.machine.old in old]
        print(f"\n{form} form: the manuscript cut, {told_bands(stored[form]['bands'])}")
        for label in ("A", "B"):
            print(f"  manuscript {label}: " + told(stored[form][label]))
        print(f"\n  {'new':>3} {'old':>3}  {'machine':<34}{'texts':>5}{'cut':>6}{'band':>5}{'was':>4}{'facts':>6}{'was':>5}{'gain':>7}{'was':>7}{'four':>6}{'was':>5}{'kinds':>7}{'was':>7}{'once':>6}{'outside':>8}{'ending->core':>13}{'own':>6}{'bound':>6}  fails on now (was)")
        for place, p in enumerate(table, 1):
            print(f"  {place:>3} {p.old_place or '-':>3}  {p.machine.label:<34}{len(p.rows):>5}{p.med('cut'):>6.0%}{p.inside:>5}{p.was('band'):>4}{p.med('facts'):>6.1f}{p.was('facts'):>5}{p.med('word gain'):>7.3f}{p.was('gain'):>7}{p.med('four'):>6.0%}{p.was('four'):>5}{p.med('kinds'):>7.0f}{p.was('kinds'):>7}{p.med('once'):>6.0%}{p.med('outside'):>8.0%}{p.med('ending core'):>13.3f}{p.med('own words'):>6.2f}{p.med('bound ratio'):>6.2f}  {p.fails() or 'nothing of the four'} ({p.was('fails')})")
        print("\n  not in the old table (controls, Naibbe, the recipe):")
        for p in ranked:
            if p.machine.old not in old:
                print(f"      {p.machine.label:<38}{len(p.rows):>5}{p.med('cut'):>6.0%}{p.inside:>5}  {p.med('facts'):>5.1f}  " + told(p.medians()) + f"  fails on: {p.fails() or 'nothing of the four'}")
        print("\n  all measures, the first of the table (medians):")
        for p in table[:SHOWN]:
            print(f"      {p.machine.label:<34}" + told(p.medians()))
        print("\n  facts that fail in more than half of the texts, the first of the table:")
        for p in table[:SHOWN]:
            often = Counter(f for r in p.rows for f in r[form]["failed"])
            print(f"      {p.machine.label:<34}" + ", ".join(f"{f} ({n})" for f, n in often.most_common() if n > len(p.rows) / 2))
        print("\n  as made, against the manuscript as written (the old measure repeated on the same texts): facts, gain, four, kinds; and the old table")
        for p in table[:SHOWN] + [q for q in ranked if q.machine.old not in old]:
            made = [r[AS_MADE] for r in p.rows]
            print(f"      {p.machine.label:<34}facts {med(made, 'facts'):>4.1f} ({p.was('facts')})  gain {med(made, 'word gain'):.3f} ({p.was('gain')})  four {med(made, 'four'):.0%} ({p.was('four')})  kinds {med(made, 'kinds'):.0f} ({p.was('kinds')})  once {med(made, 'once'):.0%}")
        unmeasured = [name for name in old if name not in {m.old for m in MACHINES}]
        print(f"\n  in the old table and not measured here ({len(unmeasured)}): " + "; ".join(unmeasured))


def placed(form: str) -> list[Placed]:
    stored = json.loads(REFERENCE.read_text())
    rows = rows_of(RUNS)
    old = old_table()
    found = []
    for machine in MACHINES:
        mine = [r for r in rows if r["machine"] == machine.code and form in r]
        if mine:
            found.append(Placed(machine, mine, form, stored[form]["bands"], old.get(machine.old), stored[form]["B"]))
    return sorted(found, key=lambda p: (-p.inside, -p.med("facts")))


def markdown() -> None:
    """
    The summary table for the documents, in Czech, machines of the old table by their old names.
    """
    old = old_table()
    for form in ("careful", "loose"):
        ranked = placed(form)
        print(f"\n{form}\n")
        print("| nové místo | staré | stroj | textů | slov rozříznuto | v pásmu (dřív) | návaznost slov (dřív) | čtyři jádra (dřív) | různých slov na 20 000 (dřív) | z nich jednou (dřív) | fakta z 21 (dřív) | na čem padá teď (dřív) |")
        print("|---|---|---|---|---|---|---|---|---|---|---|---|")
        for place, p in enumerate((q for q in ranked if q.machine.old in old), 1):
            print(f"| {place} | {p.old_place} | {p.machine.old} | {len(p.rows)} | {czech(p.med('cut'), '.0%')} | {p.inside} ({p.was('band')}) | {czech(p.med('word gain'), '.3f')} ({czech(p.made('word gain'), '.3f')}) | {czech(p.med('four'), '.0%')} ({czech(p.made('four'), '.0%')}) | {czech(p.med('kinds'), ',.0f')} ({czech(p.made('kinds'), ',.0f')}) | {czech(p.med('once'), '.0%')} ({czech(p.made('once'), '.0%')}) | {czech(p.med('facts'), 'g')} ({czech(p.made('facts'), 'g')}) | {p.fails_czech()} ({p.was('fails')}) |")
        print("\n| mimo starou tabulku | textů | slov rozříznuto | v pásmu | návaznost slov | čtyři jádra | různých slov na 20 000 | z nich jednou | fakta z 21 | koncovka → jádro | šev | vlastní slova | na čem padá |")
        print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for p in ranked:
            if p.machine.old not in old:
                print(f"| {p.machine.label} | {len(p.rows)} | {czech(p.med('cut'), '.0%')} | {p.inside} | {czech(p.med('word gain'), '.3f')} | {czech(p.med('four'), '.0%')} | {czech(p.med('kinds'), ',.0f')} | {czech(p.med('once'), '.0%')} | {czech(p.med('facts'), 'g')} | {czech(p.med('ending core'), '.3f')} | {czech(p.med('seam'), '.3f')} | {czech(p.med('own words'), '.2f')} | {p.fails_czech()} |")


def czech(value: float, form: str) -> str:
    return format(value, form).replace(",", " ").replace(".", ",").replace("%", " %").replace("-", "−")


def old_table() -> dict[str, dict[str, str]]:
    out = {}
    for place, line in enumerate(OLD_TABLE.read_text().splitlines(), 1):
        name, band, gain_, four, kinds, length, facts, fails = [cell.strip() for cell in line.split("|")]
        out[name] = {"place": place, "band": band, "gain": gain_, "four": four.replace(" ", ""), "kinds": kinds.replace(" ", ""), "length": length, "facts": facts, "fails": fails}
    return out


def rows_of(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.exists() else []


def med(rows: list[dict], key: str) -> float:
    values = [r[key] for r in rows if not (isinstance(r[key], float) and math.isnan(r[key]))]
    return statistics.median(values) if values else math.nan


def taking(text: Text) -> None:
    """
    Stands in for facts.Context inside an old script: hands the text out instead of measuring it.
    """
    raise TextTaken(text)


def text_of(module, call, job) -> Text | None:
    module.Context = taking
    try:
        call(job)
    except TextTaken as taken:
        return taken.text
    finally:
        module.Context = Context
    return None


def sheet_text(job: tuple) -> Text | None:
    return text_of(ms, machines_appended.run, job)


def small_sheet_text(job: tuple) -> Text | None:
    """
    S2 and S3 are written from the sheet of S1; a worker that wrote S4 to S8 before holds the large one.
    """
    machines_appended.use_sheet(False)
    return text_of(ms, ms.run, job)


def prism_text(job: tuple) -> Text | None:
    machine_prism.STORE = STORE / "no_prism_store"
    return text_of(machine_prism, machine_prism.run, job)


def recipe_text(seed: str) -> Text:
    return gen_e.generate(paragraphs("B", WRITTEN), random.Random(int(seed)), *gen_e.BEST)


def recipe_seeds() -> list[str]:
    return list(RECIPE_SEEDS)


@functools.lru_cache
def latin_texts() -> tuple[str, ...]:
    return tuple(ms.chosen_texts())


@functools.lru_cache
def edge_texts() -> tuple[str, ...]:
    return tuple(machines_edges.texts())


@functools.lru_cache
def word_texts() -> tuple[str, ...]:
    return tuple(machines_words.chosen_texts())


def naibbe_texts() -> list[str]:
    return [naibbe_tests.AUTHOR, *latin_texts()[::5]]


def thinned(texts, step: int):
    return lambda: texts()[::step]


class TextTaken(Exception):
    def __init__(self, text: Text) -> None:
        super().__init__("text taken")
        self.text = text


@dataclass
class Machine:
    code: str
    label: str
    old: str
    write: object
    texts: object
    first: bool = False


class Placed:
    """
    One machine in the summary: its rows in one form, the bands it is set against, and its row of the old table.
    """

    def __init__(self, machine: Machine, rows: list[dict], form: str, bands_: dict, old: dict | None, manuscript: dict) -> None:
        self.machine = machine
        self.manuscript = manuscript
        self.rows = rows
        self.form = form
        self.bands = bands_
        self.old = old
        self.old_place = old["place"] if old else None
        self.out = [name for name in ("word gain", "four", "kinds") if not bands_[name][0] <= self.med(name) <= (bands_[name][1] or math.inf)]
        if old and old["length"].replace(",", ".").replace("pod ", "").strip() and float(old["length"].replace(",", ".").replace("pod ", "")) > LENGTH_MOST:
            self.out.append("length")
        self.inside = 4 - len(self.out)

    def med(self, key: str) -> float:
        return med([r[self.form] for r in self.rows], key)

    def made(self, key: str) -> float:
        """
        The median of the text as the machine made it, against the manuscript as written, on the same texts.
        """
        return med([r[AS_MADE] for r in self.rows], key)

    def medians(self) -> dict:
        keys = ("facts", "word gain", "core gain", "ending core", "four", "kinds", "once", "spread", "outside", "found", "seam", "binding", "own words", "bound ratio", "sheet back")
        return {key: self.med(key) for key in keys}

    def was(self, key: str) -> str:
        return self.old[key] if self.old and self.old[key] else "-"

    def fails(self) -> str:
        return ", ".join(self.out)

    def fails_czech(self) -> str:
        """
        The bands the machine is out of; when it is in all four, what else is far from the cut B: the words
        once (more than ten points), the sheet (under half), own words (more than 0.1 above).
        """
        names = {"word gain": "návaznost", "four": "jádra", "kinds": "slovník", "length": "délka"}
        if self.out:
            return ", ".join(names[name] for name in self.out)

        beyond = []
        if abs(self.med("once") - self.manuscript["once"]) > ONCE_FAR:
            beyond.append("slova jednou")
        if self.med("sheet back") < SHEET_FAR * self.manuscript["sheet back"]:
            beyond.append("arch")
        if self.med("own words") > self.manuscript["own words"] + OWN_FAR:
            beyond.append("lokalita slov")
        return ", ".join(beyond) or "nic z měřeného"


def family(code: str, label: str, old: str, cipher: str, first: bool = False) -> Machine:
    return Machine(code, label, old, lambda name: text_of(cipher_family, cipher_family.run, (name, cipher)), thinned(latin_texts, 2 if first else 5), first)


def sheet(code: str, label: str, old: str, machine: str, mixed: bool = False, first: bool = False) -> Machine:
    return Machine(code, label, old, lambda name: sheet_text((name, machine, mixed)), thinned(latin_texts, 2 if first else 5), first)


def edge(code: str, label: str, old: str, first: bool = False) -> Machine:
    return Machine(code, label, old, lambda name: text_of(machines_edges, machines_edges.run, (name, code)), edge_texts, first)


def word(code: str, label: str, old: str, first: bool = False) -> Machine:
    texts = thinned(latin_texts, 4) if first else word_texts
    return Machine(code, label, old, lambda name: text_of(machines_words, machines_words.run, (name, code)), texts, first)


def label_machine(code: str, label: str, old: str) -> Machine:
    return Machine(code, label, old, lambda name: text_of(machines_labels, machines_labels.measure, (name, code)), thinned(latin_texts, 5))


def grille(code: str, label: str, old: str, machine: str, first: bool = False) -> Machine:
    return Machine(code, label, old, lambda name: text_of(machines_grille, machines_grille.run, (name, machine)), thinned(latin_texts, 4), first)


def marks(code: str, label: str, old: str, cipher: str) -> Machine:
    return Machine(code, label, old, lambda name: text_of(cipher_marks, cipher_marks.run, (name, cipher, False)), thinned(latin_texts, 5))


def prism(code: str, label: str, old: str, way: str) -> Machine:
    return Machine(code, label, old, lambda name: prism_text((name, way)), thinned(latin_texts, 5))


def naibbe(code: str, label: str, copying: float) -> Machine:
    texts = thinned(latin_texts, 5) if copying else naibbe_texts
    return Machine(code, label, code, lambda name: text_of(naibbe_tests, naibbe_tests.run, (name, copying)), texts, True)


MACHINES = (
    sheet("S1", "S1 list, grille by sheet, copying", "S1 list se seznamem, mřížka po arších, opis", "S1", first=True),
    sheet("S4", "S4 large sheet", "S4 velký list (1 016 políček), mřížka po arších", "S4", first=True),
    sheet("S5a", "S5a large sheet, appendage", "S5a velký list, přívěsek nese konec slova, mřížka", "S5a", first=True),
    sheet("S8", "S8 sheet as a full glossary", "S8 list jako úplný glosář, přívěsek = dávka", "S8", first=True),
    word("W8", "W8 nomenclator, grille, seam", "W8 nomenklátor, zkratka, mřížka, šev", first=True),
    edge("O10", "O10 chain and habits of the edges", "O10 řetěz a zvyky okrajů", first=True),
    edge("O2", "O2 chain with a stop", "O2 řetěz s dorazem", first=True),
    family("M7 B", "M7 B two discs, both turn", "M7 B dva kotouče, točí se po slově", "syllables, two discs, both turn", first=True),
    grille("G1", "G1 square, word in a window", "G1 čtverec, slovo v okénku", "G1 windows apart", first=True),
    grille("G2", "G2 square of halves", "G2 čtverec z půlek", "G2 pieces 6x6", first=True),
    naibbe("Naibbe", "Naibbe, the author's tables", 0.0),
    naibbe("Naibbe copied", "Naibbe, table copied in 9 of 10", 0.9),
    Machine("recipe", "the scribe's recipe (gen_e)", "recipe", recipe_text, recipe_seeds, True),
    family("shuffled", "control: shuffled letters", "shuffled", "shuffled", first=True),
    sheet("S1 mixed", "control: S1 over shuffled words", "S1 mixed", "S1", mixed=True, first=True),
    sheet("S5a mixed", "control: S5a over shuffled words", "S5a mixed", "S5a", mixed=True, first=True),
    sheet("S8 mixed", "control: S8 over shuffled words", "S8 mixed", "S8", mixed=True, first=True),
    family("pairs both", "pairs, both rings turn", "dvojice, oba kruhy se točí", "both turn"),
    family("M1", "M1 pairs of letters", "M1 kotouč se třemi kruhy", "pairs"),
    family("consonants", "consonants", "souhlásky", "consonants"),
    family("key 3/4", "running key on three quarters", "běžící klíč u tří čtvrtin slov", "syllables, key on three quarters"),
    family("M6 B", "M6 B syllables, both turn", "M6 B slabiky, točí se po slově", "syllables, both turn"),
    family("M7 A", "M7 A two discs by the sheet", "M7 A dva kotouče za arch (= P4)", "syllables, two discs"),
    family("triples", "triples of letters", "trojice písmen", "triples"),
    family("M6 C", "M6 C syllables, running key", "M6 C slabiky, běžící klíč", "syllables, running key"),
    family("fillers", "syllables with fillers", "výplň", "syllables, fillers"),
    family("M6 A", "M6 A syllables", "M6 A slabiky, kotouč za arch", "syllables"),
    family("step in line", "syllables, step in line", "slabiky, krok po řádku", "syllables, step in line"),
    family("key 1/2", "running key on a half", "běžící klíč u poloviny slov", "syllables, key on a half"),
    family("first syllables", "first syllables only", "jen první slabika", "first syllables"),
    family("key 1/4", "running key on a quarter", "běžící klíč u čtvrtiny slov", "syllables, key on a quarter"),
    family("leaps", "line by leaps", "řádek na přeskáčku", "syllables, line by leaps"),
    family("indicator", "indicator", "indikátor", "indicator"),
    family("key from input", "syllables, key from input", "slabiky, klíč ze vstupu", "syllables, key from input"),
    sheet("S5b", "S5b appendage by fashion", "S5b velký list, přívěsek podle módy archu", "S5b"),
    sheet("S6", "S6 long discs on a chain", "S6 dlouhé kotouče na řetězu", "S6"),
    sheet("S7", "S7 long discs, appendage, grille", "S7 dlouhé kotouče, přívěsek, mřížka", "S7"),
    Machine("S2", "S2 sheet with doubles", "S2 list s dvojníky slov", lambda name: small_sheet_text((name, "S2")), thinned(latin_texts, 5)),
    Machine("S3", "S3 sheet on a chain", "S3 list na řetězu s dorazem", lambda name: small_sheet_text((name, "S3")), thinned(latin_texts, 5)),
    grille("G3", "G3 strip over two lines", "G3 pásek přes dva řádky", "G3 strip 2x8"),
    grille("G4", "G4 grille by sheet", "G4 mřížka podle archu", "G4 size by sheet"),
    edge("O1", "O1 mark of the line", "O1 značka řádku"),
    edge("O3", "O3 strip by lines", "O3 pásek po řádcích"),
    edge("O4", "O4 key of the paragraph", "O4 klíč odstavce"),
    edge("O5", "O5 column as a second message", "O5 sloupec jako druhá zpráva"),
    edge("O6", "O6 filler on the edges", "O6 výplň na okrajích"),
    edge("O7", "O7 check glyph", "O7 kontrolní znak"),
    edge("O8", "O8 counter of lines", "O8 počítadlo řádků"),
    edge("O9", "O9 check word", "O9 kontrolní slovo"),
    word("W1", "W1 syllables one after another", "W1 slabiky za sebou"),
    word("W2", "W2 turned after every word", "W2 otočení po slově"),
    word("W3", "W3 grille of words", "W3 mřížka slov"),
    word("W4", "W4 abbreviation", "W4 zkratka"),
    word("W5", "W5 list and spelling", "W5 seznam a hláskování"),
    word("W6", "W6 syllables by the disc", "W6 slabiky podle kotouče"),
    word("W7", "W7 nomenclator and abbreviation", "W7 nomenklátor a zkratka"),
    label_machine("P1", "P1 label sets the disc", "P1 popisek nastavuje kotouč"),
    label_machine("P2", "P2 rest position", "P2 klidová poloha"),
    label_machine("P3", "P3 disc exchanged", "P3 vyměněný kotouč"),
    label_machine("P5", "P5 front disc does not return", "P5 přední kotouč se nevrací"),
    label_machine("P6", "P6 stops", "P6 zarážky"),
    label_machine("P7", "P7 grille on the table", "P7 mřížka na tabulce"),
    label_machine("P8", "P8 e as a carry", "P8 `e` jako přenos"),
    label_machine("P9", "P9 list of the sheet", "P9 seznam archu"),
    label_machine("P10", "P10 two sets of discs", "P10 dvě sady kotoučů"),
    prism("M7b a", "M7b a prism, syllable as a number", "M7b a hranol, slabika jako číslo", "syllable as a number"),
    prism("M7b b", "M7b b prism, syllable in pieces", "M7b b hranol, slabika po kusech", "syllable in three pieces"),
    marks("M8", "M8 wheel with four stops", "M8 kolo se čtyřmi zastávkami", "quarters"),
    marks("M9", "M9 sliding strip", "M9 posuvný pásek", "line marks"),
    marks("M10", "M10 wheel with a pointer", "M10 kolo s ukazatelem", "counting on"),
    marks("M11", "M11 sheet with headwords", "M11 list s hesly", "headwords"),
    marks("table", "bare table 17 x 17", "holá tabulka 17 × 17", "table"),
    marks("table bare", "bare table without e", "holá tabulka bez počítadla `e`", cipher_marks.BARE),
)


if __name__ == "__main__":
    main()
