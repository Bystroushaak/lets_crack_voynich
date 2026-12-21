"""
The reading of the bench (EVA ch) as an axis, not a fixed choice (RemoteFox 23 Oct 2026: "the main problem is that
ch is almost absent from the rings"; whatever ch is, the wheel must be able to write the text from what it has).

Readings of the bench (and in step with it the bench with s, r or d, EVA sh, and the bench gallows, EVA cth ckh cph
cfh, the bench with a gallows):
    A  ch = e e (the canon); sh = the bench with s|r|d in 3 orders (see, ese, ees ...); cth = t e e | e t e | e e t
    B  ch = e (one sign, another shape of e); sh = s e | e s (s|r|d); cth = t e | e t
    C  ch, sh, cth each its own unit; the wheel then must write them as units
    D  ch = the first two e of a run joined by the scribe: the same values as A (every value measure is A's); it
       differs only in the model of the scribe, measured by where the bench stands in a run of e (part 4)
    E  ch and ee the same value, the choice of shape carries the state (turn of the wheel): part 5
Side axes with ch held at A: cth fixed tee / ete / eet / te / et / own; sh fixed Xee / eXe / eeX / Xe / eX / own.

Part 1  WHEEL (the main measure). Every contiguous stretch of units of every item of rings 1 to 4 (the wheel read in
        the same reading) is a piece. Every word of the five pages is cut into the fewest pieces (the reading of a
        word with alternatives takes the best one: the canon's "a word takes the reading the wheel can write").
        Measures: share of words the wheel can write at all; units per piece over writable words (the wheel writes
        in bigger chunks = higher); share of units that stand alone on the wheel as a one-unit item (pokus 28).
        Null: the same wheel with the units inside every item shuffled (same items, same inventory, order
        destroyed), NULLS draws; gain = real - mean null, z over the nulls' spread.
Part 2  TEXT, fixed canonical reading per word: merging (tokens whose written type reads the same as another written
        type), seam (I(last unit; first unit of the next word) in a line, minus words permuted within the page),
        word build (I(unit; place in word) / H(unit), minus units shuffled within the word), and the row of
        ring 3 (count of e in ofchey shes okeeod lkeeol dkedar aros and chedaiin chety deeodal tchor tedar dal,
        pokus 27 hypothesis 6: 3 3 2 2 1 0 twice).
Part 3  CHECK for part 1: Latin written by the wheel (key letter -> item cell of rings 1, 3, 4, word driver +1 turn,
        an edit per machine: whole, first2, last2, half1, half2), the shape of the five pages, foreign units F 0.3
        (stretches of the pages' own words in the true reading), 4 % local scribe errors (wrong letter, a piece
        left out; never a slip of state). The true reading of ch is A, B or C: the wheel read in it writes units,
        the scribe renders them: A a run of >= 2 e starts with the bench at p 0.7, B a run of >= 1 e starts with
        the bench at q 0.5 (the first e in the bench shape), C the unit ch is the bench. Each plant is read back
        in A, B and C and measured as the manuscript. Predicted (written before the manuscript): the true reading
        has the highest gain in units per piece in >= 80 % of plants.
Part 4  WHERE THE BENCH STANDS in a run of e (controller 23 Oct: C 5781, Ce 4249, eC 90 ...): runs of {ch, e} in
        paragraph text of the whole book (ZL, the book as context) per hand, and the five pages; the joining
        probability by the run's value in A (first two e joined) and in B (first e in the bench shape), its
        homogeneity (G test, one constant p per model); and the candidate scribe's rule "after a gallows apart,
        elsewhere joined": joined share of runs of value >= 2 (A) by the glyph before, per hand.
Part 5  DOES THE CHOICE OF SHAPE CARRY STATE (E; method of FAKTA B2, kt_rule.py: held-out accuracy on odd pages and
        information over a null): occurrences = runs of value >= 2 in A, choice = the run starts with the bench or
        not; and in B's pairing the runs of value 2 in B (bench + e against e e). Factors inside the word (glyph
        before, glyph after, run value, place in word) and of state (word place in line, first line of a
        paragraph, seam = last glyph of the word before, hand, page, words since the last run on the line, the
        previous choice on the line). Null (controller 23 Oct): the choice permuted only among places with the same
        glyph before, the same hand and the same run value (in A for A's pairing, in B for B's); excess information in % of H(choice), z over NULLS_E.
        Check: plants on the same places, the choice replaced by (r) random at the stratum's rate: must not be
        found (z > 3 on no state factor); (s1) a seam state: bench iff the last glyph of the word before is in a
        random half, followed at FOLLOW; (s2) a periodic turn: bench iff the word's place in the line is a
        multiple of 3, at FOLLOW; (s3) a page state: a page's rate 0.2 or 0.8 at FOLLOW. Each must be found by
        its factor (z > 3).
Text      ONLY f66r, f49v, f58r, f85r1, f85r2 in RemoteFox's readings (remotefox/cteni/*.txt: ch, sh, ckh, cth etc.
          and the begun bench ct ... as written; an {a|b} takes its first; a word with _ dropped; loci
          that are labels or the column signs of f49v left out). The book (ZL paragraph text) only in parts 4 and
          5 as context.
What merges: k and t, f and p kept apart; r and s kept apart (rs_hook off); runs of i one unit; the a family one unit.
What RemoteFox said vs what the agent added: RemoteFox: ch reads as ee in the canon and he doubts it, the wheel must
write the text, ch looks like ee but che appears, the choice ee/ch might be a turn. The agent (and the controller)
added: readings B, C, D, E as named, the piece = any stretch of an item, the within-item shuffle as null, the plant
machines and rendering rates, the factors and strata of part 5.

Source of the text: by default his readings (page_readings: the pages he has read, ZL rendered in the reading notation
for the rest; the run of 23 Oct was made so); --reading zl renders all five pages from ZL.
Randomness (page_seed): the check, the wheel and text nulls per reading and the choice part draw from streams of
their own.
Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/bench_reading_axis.py > bench_reading_axis_run.txt
"""

from __future__ import annotations

import re
import sys
import math
import random
import itertools
from pathlib import Path
from collections import Counter
from collections import defaultdict
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import corpus  # noqa: E402
from box.sources import ring_table  # noqa: E402
import page_readings  # noqa: E402
import page_seed  # noqa: E402
from box.language import unit_stream  # noqa: E402
from q_marker import LOCUS  # noqa: E402
from q_marker import PAGE_VAR  # noqa: E402
from q_marker import tokenize  # noqa: E402
from q_marker import PAGE_HEADER  # noqa: E402

PAGES = ("f66r", "f49v", "f58r", "f85r1", "f85r2")
READING = "remotefox"
ZL = Path("ZL3b-n.txt")
NULLS = 50
PLANT_NULLS = 10
NULLS_E = 200
PLANT_REPS = 6
PLANT_F = 0.3
ERRORS = 0.04
P_JOIN_A = 0.7
Q_JOIN_B = 0.5
FOLLOW = 0.5
Z = 3.0
SEED = 23
SH_LETTERS = ("s", "r", "d")
GALLOWS = ("k", "t", "p", "f")
UNIT_EVA = re.compile(r"@\d+;|ai*[nr]|a[lm]|c[ktpf]h|ch|sh|i+|.")
A_FAMILY = re.compile(r"ai*[nr]|a[lm]")
BENCH_SIGN = re.compile(r"c[ktpf]h?|ch|sh")
SINGLE_EVA = {"c": ("e",), "g": ("m",), "h": ("e",), "I": ("e",), "j": ("d",), "b": ("i", "n"), "u": ("an",)}
RING3_ROWS = (("ofchey", "shes", "okeeod", "lkeeol", "dkedar", "aros"), ("chedaiin", "chety", "deeodal", "tchor", "tedar", "dal"))
EDITS = ("whole", "first2", "last2", "half1", "half2")
SKIP_NOTES = ("popisek", "znak ve sloupci")


@dataclass(frozen=True)
class Reading:
    name: str
    bench: str
    sh: tuple[str, ...]
    gal: tuple[str, ...]


Word = tuple[str, ...]
Tokens = tuple[str, ...]


def build_readings() -> tuple[list[Reading], list[Reading]]:
    long3 = ("Xee", "eXe", "eeX")
    short2 = ("Xe", "eX")
    main = [
        Reading("A", "ee", long3, long3),
        Reading("B", "e", short2, short2),
        Reading("C", "own", ("own",), ("own",)),
    ]
    side = [Reading(f"A cth={t}", "ee", long3, (t,)) for t in ("Xee", "eXe", "eeX", "Xe", "eX", "own")]
    side += [Reading(f"A sh={t}", "ee", (t,), long3) for t in ("Xee", "eXe", "eeX", "Xe", "eX", "own")]
    return main, side


def main() -> None:
    global READING
    if any(arg.startswith("--reading") for arg in sys.argv):
        READING = corpus.reading_from_argv()
    hands = page_hands()
    pages = {p: load_reading(p) for p in PAGES}
    main_readings, side_readings = build_readings()
    n_words = sum(len(w) for lines in pages.values() for w in lines)
    print(f"Five pages, RemoteFox's readings: {n_words} words in {sum(len(v) for v in pages.values())} lines; hands {', '.join(f'{p} {hands.get(p, "?")}' for p in PAGES)}")
    bench_count = sum(t == "B" for lines in pages.values() for line in lines for w in line for t in w)
    units_A = sum(len(realize(w, main_readings[0])[0]) for lines in pages.values() for line in lines for w in line)
    print(f"bench ch on the five pages: {bench_count} (in A units: {units_A} units)\n")

    print("=== Part 3: CHECK of the wheel measure (predicted: the true reading has the highest gain in units/piece in >= 80 % of plants)")
    check_ok = plant_check(pages, main_readings, page_seed.rng(SEED, "five", "check"))

    print("\n=== Part 1: WHEEL, five pages (D = A in values)")
    print(f"  {'reading':<14} {'writable':>9} {'standalone':>11} {'units/piece':>12} {'null':>7} {'gain':>7} {'z':>6}   bench standalone on wheel / bench inside items")
    for reading in main_readings + side_readings:
        report_wheel(reading, all_words(pages), page_seed.rng(SEED, "five", "wheel null", reading.name), NULLS)
    print(f"\n  check {'PASSED' if check_ok else 'FAILED'}")

    print("\n=== Part 2: TEXT, five pages, canonical (first) reading per word")
    print(f"  {'reading':<14} {'merged tok':>10} {'merged typ':>10} {'seam exc':>9} {'z':>6} {'build exc':>10} {'z':>6}   ring 3 rows (count of e)")
    for reading in main_readings + side_readings:
        report_text(reading, pages, page_seed.rng(SEED, "five", "text null", reading.name))

    print("\n=== Example: three words of f66r with a bench, in every reading, and the pieces the wheel writes them with")
    show_examples(pages["f66r"], main_readings)

    book = load_book()
    print(f"\n=== Part 4: WHERE THE BENCH STANDS in a run of e (book ZL paragraph text {sum(len(l.words) for l in book)} words as context; five pages)")
    report_runs(book, pages, hands)

    print("\n=== Part 5: DOES THE CHOICE OF SHAPE CARRY STATE (E)")
    report_choice(book, pages, hands, page_seed.rng(SEED, "five", "choice"))


def page_hands() -> dict[str, str]:
    hands: dict[str, str] = {}
    for raw in ZL.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            hands[header.group(1)] = dict(PAGE_VAR.findall(header.group(2))).get("H", "?")
    return hands


def load_reading(page: str) -> list[list[Tokens]]:
    """The paragraph and circle lines of one reading file as lines of words of tokens (B bench, S sh, G:x bench gallows)."""
    lines: list[list[Tokens]] = []
    for raw in page_readings.page_text(page, READING).splitlines():
        if raw.startswith("#") or "\t" not in raw:
            continue
        _, rest = raw.split("\t", 1)
        text, _, note = rest.partition("#")
        if any(s in note for s in SKIP_NOTES):
            continue
        words = []
        for w in re.split(r"[ ,/]+", text.strip()):
            w = w.rstrip("?")
            if not w:
                continue
            tokens = reading_tokens(w)
            if tokens and "_" not in tokens:
                words.append(tokens)
        if words:
            lines.append(words)
    return lines


def reading_tokens(word: str) -> Tokens:
    out: list[str] = []
    i = 0
    while i < len(word):
        c = word[i]
        if c == "{":
            j, depth = i, 0
            while True:
                depth += {"{": 1, "}": -1}.get(word[j], 0)
                if depth == 0:
                    break
                j += 1
            out.extend(brace_tokens(word[i + 1 : j]))
            i = j + 1
            continue
        if c == "(":
            j = word.index(")", i)
            out.append("#" + word[i + 1 : j])
            i = j + 1
            continue
        m = BENCH_SIGN.match(word, i)
        if m:
            out.append(bench_token(m.group()))
            i = m.end()
            continue
        m = A_FAMILY.match(word, i)
        if m:
            out.append(m.group())
            i = m.end()
            continue
        out.append(c)
        i += 1
    return tuple(out)


def bench_token(sign: str) -> str:
    """The token of a bench sign as the reading files write it: ch B, sh S, a bench gallows or a begun bench G:x."""
    return {"ch": "B", "sh": "S"}.get(sign, "G:" + sign[1:2])


def brace_tokens(inside: str) -> list[str]:
    alts = top_level_split(inside)
    benches = [a for a in alts if len(a) == 3 and a.count("e") == 2 and a.replace("e", "") in GALLOWS]
    if benches and len(benches) == len([a for a in alts if len(a) == 3]):
        return ["G:" + benches[0].replace("e", "")]
    return list(reading_tokens(alts[0]))


def top_level_split(text: str) -> list[str]:
    parts, depth, cur = [], 0, ""
    for c in text:
        depth += {"{": 1, "}": -1}.get(c, 0)
        if c == "|" and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += c
    return parts + [cur]


def eva_tokens(word: str) -> Tokens:
    """An EVA word (ZL or a wheel item) in the same tokens as the readings."""
    out: list[str] = []
    for unit in UNIT_EVA.findall(word):
        if unit == "ch":
            out.append("B")
        elif unit == "sh":
            out.append("S")
        elif len(unit) == 3 and unit[0] == "c" and unit[2] == "h":
            out.append("G:" + unit[1])
        elif unit.startswith("@"):
            out.append("#" + unit[1:-1])
        elif A_FAMILY.fullmatch(unit):
            out.append(unit)
        elif unit.startswith("i") and unit.strip("i") == "":
            out.append("i")
        else:
            out.extend(SINGLE_EVA.get(unit, (unit,)))
    return tuple(out)


def realize(tokens: Tokens, reading: Reading, cap: int = 81) -> list[Word]:
    """Every reading of a word in units, the canonical first."""
    per = [token_readings(t, reading) for t in tokens]
    return [tuple(u for part in combo for u in part) for combo in itertools.islice(itertools.product(*per), cap)]


def token_readings(token: str, reading: Reading) -> list[Word]:
    if token == "B":
        return [{"ee": ("e", "e"), "e": ("e",), "own": ("ch",)}[reading.bench]]
    if token == "S":
        return [fill(t, x, "sh") for t in reading.sh for x in SH_LETTERS] if reading.sh != ("own",) else [("sh",)]
    if token.startswith("G:"):
        x = token[2:]
        return [fill(t, x, f"c{x}h") for t in reading.gal]
    return [(token,)]


def fill(template: str, letter: str, own: str) -> Word:
    if template == "own":
        return (own,)
    return tuple(letter if c == "X" else "e" for c in template)


def all_words(pages: dict[str, list[list[Tokens]]]) -> list[Tokens]:
    return [w for lines in pages.values() for line in lines for w in line]


def wheel_items(reading: Reading) -> list[tuple[str, list[Word]]]:
    rings = ring_table.load_rings()
    return [(text, realize(eva_tokens(text), reading, cap=9)) for r in (1, 2, 3, 4) for text, _, _ in rings[r]]


def piece_table(items: list[tuple[str, list[Word]]]) -> tuple[dict[Word, str], int]:
    table: dict[Word, str] = {}
    longest = 1
    for text, alts in items:
        for units in alts:
            longest = max(longest, len(units))
            for i in range(len(units)):
                for j in range(i + 1, len(units) + 1):
                    table.setdefault(units[i:j], text)
    return table, longest


def shuffled_items(items: list[tuple[str, list[Word]]], rng: random.Random) -> list[tuple[str, list[Word]]]:
    return [(text, [tuple(rng.sample(units, len(units))) for units in alts]) for text, alts in items]


def segment(word: Word, table: dict[Word, str], longest: int) -> list[Word] | None:
    """The fewest wheel pieces that write the word, or None."""
    n = len(word)
    best: list[tuple[int, int] | None] = [None] * (n + 1)
    best[0] = (0, 0)
    for i in range(n):
        if best[i] is None:
            continue
        for j in range(i + 1, min(n, i + longest) + 1):
            if word[i:j] in table and (best[j] is None or best[i][0] + 1 < best[j][0]):
                best[j] = (best[i][0] + 1, i)
    if best[n] is None:
        return None
    pieces, j = [], n
    while j > 0:
        i = best[j][1]
        pieces.append(word[i:j])
        j = i
    return pieces[::-1]


def wheel_cover(words: list[list[Word]], table: dict[Word, str], longest: int) -> tuple[float, float]:
    """Share of words writable and units per piece over writable words, each word taking its best reading."""
    writable = units = pieces = 0
    for alts in words:
        best = None
        for w in alts:
            seg = segment(w, table, longest)
            if seg is not None and (best is None or len(seg) / len(w) < len(best[1]) / len(best[0])):
                best = (w, seg)
        if best is None:
            continue
        writable += 1
        units += len(best[0])
        pieces += len(best[1])
    return writable / len(words), units / pieces if pieces else 0.0


def standalone_share(words: list[list[Word]], items: list[tuple[str, list[Word]]]) -> float:
    alone = {alts[0][0] for _, alts in items if len(alts[0]) == 1}
    units = [u for alts in words for u in alts[0]]
    return sum(u in alone for u in units) / len(units)


def wheel_gain(words: list[list[Word]], reading: Reading, rng: random.Random, draws: int) -> dict[str, float]:
    items = wheel_items(reading)
    table, longest = piece_table(items)
    share, upp = wheel_cover(words, table, longest)
    nulls = []
    for _ in range(draws):
        t, lg = piece_table(shuffled_items(items, rng))
        nulls.append(wheel_cover(words, t, lg)[1])
    mean = sum(nulls) / len(nulls)
    sd = (sum((x - mean) ** 2 for x in nulls) / (len(nulls) - 1)) ** 0.5 or 1e-9
    return {"writable": share, "upp": upp, "null": mean, "gain": upp - mean, "z": (upp - mean) / sd, "standalone": standalone_share(words, items)}


def report_wheel(reading: Reading, words: list[Tokens], rng: random.Random, draws: int) -> None:
    alts = [realize(w, reading) for w in words]
    g = wheel_gain(alts, reading, rng, draws)
    items = wheel_items(reading)
    own = {"ee": ("e", "e"), "e": ("e",), "own": ("ch",)}[reading.bench]
    alone = sum(1 for _, a in items if a[0] == own)
    inside = sum(1 for text, a in items if "ch" in text)
    print(f"  {reading.name:<14} {g['writable']:9.1%} {g['standalone']:11.1%} {g['upp']:12.3f} {g['null']:7.3f} {g['gain']:+7.3f} {g['z']:6.1f}   {alone} / {inside} items")


def plant_check(pages: dict[str, list[list[Tokens]]], readings: list[Reading], rng: random.Random) -> bool:
    shape = [[len(line) for line in lines] for lines in pages.values()]
    machines = [(ring_set, edit) for ring_set in ((1, 3), (3, 4), (1, 3, 4)) for edit in EDITS]
    wins = total = 0
    rows = defaultdict(list)
    for truth in readings:
        foreign = [realize(w, truth)[0] for w in all_words(pages)]
        for k in range(PLANT_REPS):
            machine = machines[rng.randrange(len(machines))]
            written = plant_text(truth, machine, shape, foreign, rng)
            gains = {}
            for reading in readings:
                alts = [realize(w, reading) for w in written]
                gains[reading.name] = wheel_gain(alts, reading, rng, PLANT_NULLS)
            top = max(gains, key=lambda n: gains[n]["gain"])
            wins += top == truth.name
            total += 1
            rows[truth.name].append(gains)
            print(f"  truth {truth.name} rep {k} {machine[0]} {machine[1]:<6}: " + "  ".join(f"{n} gain {g['gain']:+.3f} z {g['z']:5.1f} writ {g['writable']:.0%}" for n, g in gains.items()) + f"   -> top {top}")
    for name, gl in rows.items():
        tops = Counter(max(g, key=lambda n: g[n]["gain"]) for g in gl)
        print(f"  truth {name}: top " + ", ".join(f"{n} {c}" for n, c in sorted(tops.items())))
    print(f"  true reading on top in {wins} of {total} plants ({wins / total:.0%})")
    return wins / total >= 0.8


def plant_text(truth: Reading, machine: tuple[tuple[int, ...], str], shape: list[list[int]], foreign: list[Word], rng: random.Random) -> list[Tokens]:
    """Latin written by the wheel read in `truth`, rendered by the scribe into tokens (B for the bench)."""
    rings = ring_table.load_rings()
    ring_set, edit = machine
    ring_items = {r: [realize(eva_tokens(t), truth)[0] for t, _, _ in rings[r]] for r in ring_set}
    cells = [(r, i) for r in ring_set for i, units in enumerate(ring_items[r]) if len(units) >= 2 or r == 4]
    chunks = unit_stream.plain_chunks("latin", "group", rng)
    letters = "abcdefghilmnopqrstu"
    key = {c: cells[rng.randrange(len(cells))] for c in letters}
    out: list[Tokens] = []
    for page in shape:
        for line_len in page:
            line_turn = rng.randrange(17)
            for word_no in range(line_len):
                turn = line_turn + word_no
                units: list[str] = []
                for c in next(chunks):
                    roll = rng.random()
                    if roll < ERRORS / 2:
                        continue
                    if roll < ERRORS:
                        c = rng.choice(letters)
                    r, i = key.get(c, cells[0])
                    items = ring_items[r]
                    piece = edited(items[(i + turn) % len(items)], edit)
                    units.extend(piece)
                    if rng.random() < PLANT_F:
                        src = rng.choice(foreign)
                        n = min(len(piece), len(src))
                        s = rng.randrange(len(src) - n + 1)
                        units.extend(src[s : s + n])
                if units:
                    out.append(render(tuple(units), truth, rng))
    return out


def edited(units: Word, edit: str) -> Word:
    n = len(units)
    if edit == "whole" or n < 2:
        return units
    if edit == "first2":
        return units[:2]
    if edit == "last2":
        return units[-2:]
    if edit == "half1":
        return units[: (n + 1) // 2]
    return units[n // 2 :]


def render(units: Word, truth: Reading, rng: random.Random) -> Tokens:
    """The scribe's written tokens of wheel units: the bench for the start of a run of e (A, B) or for the unit ch (C)."""
    out: list[str] = []
    i = 0
    while i < len(units):
        u = units[i]
        if u == "ch":
            out.append("B")
            i += 1
            continue
        if u != "e":
            out.append({"sh": "S"}.get(u, u))
            i += 1
            continue
        j = i
        while j < len(units) and units[j] == "e":
            j += 1
        run = j - i
        if truth.bench == "ee" and run >= 2 and rng.random() < P_JOIN_A:
            out += ["B"] + ["e"] * (run - 2)
        elif truth.bench == "e" and rng.random() < Q_JOIN_B:
            out += ["B"] + ["e"] * (run - 1)
        else:
            out += ["e"] * run
        i = j
    return tuple(out)


def report_text(reading: Reading, pages: dict[str, list[list[Tokens]]], rng: random.Random) -> None:
    words = all_words(pages)
    read = {w: realize(w, reading)[0] for w in set(words)}
    by_form = defaultdict(set)
    for w, f in read.items():
        by_form[f].add(w)
    merged_types = sum(1 for w in read if len(by_form[read[w]]) > 1)
    merged_tokens = sum(1 for w in words if len(by_form[read[w]]) > 1)
    page_lines = [[[read[w] for w in line] for line in lines] for lines in pages.values()]
    seam, seam_z = seam_excess(page_lines, rng)
    build, build_z = build_excess([read[w] for w in words], rng)
    rows = " | ".join(" ".join(str(sum(u == "e" for u in realize(eva_tokens(t), reading)[0])) for t in row) for row in RING3_ROWS)
    print(f"  {reading.name:<14} {merged_tokens / len(words):10.1%} {merged_types / len(read):10.1%} {seam:9.3f} {seam_z:6.1f} {build:10.3f} {build_z:6.1f}   {rows}")


def seam_excess(pages: list[list[list[Word]]], rng: random.Random, draws: int = NULLS) -> tuple[float, float]:
    real = mutual_information(seam_pairs(pages))
    nulls = []
    for _ in range(draws):
        shuffled = []
        for lines in pages:
            flat = [w for line in lines for w in line]
            rng.shuffle(flat)
            it = iter(flat)
            shuffled.append([[next(it) for _ in line] for line in lines])
        nulls.append(mutual_information(seam_pairs(shuffled)))
    return excess(real, nulls)


def seam_pairs(pages: list[list[list[Word]]]) -> list[tuple[str, str]]:
    return [(a[-1], b[0]) for lines in pages for line in lines for a, b in zip(line, line[1:]) if a and b]


def build_excess(words: list[Word], rng: random.Random, draws: int = 20) -> tuple[float, float]:
    def pairs(ws: list[Word]) -> list[tuple[tuple[int, int], str]]:
        return [((min(i, 3), min(len(w) - 1 - i, 2)), u) for w in ws for i, u in enumerate(w)]

    h = entropy(Counter(u for w in words for u in w))
    real = mutual_information(pairs(words)) / h
    nulls = [mutual_information(pairs([tuple(rng.sample(w, len(w))) for w in words])) / h for _ in range(draws)]
    return excess(real, nulls)


def excess(real: float, nulls: list[float]) -> tuple[float, float]:
    mean = sum(nulls) / len(nulls)
    sd = (sum((x - mean) ** 2 for x in nulls) / (len(nulls) - 1)) ** 0.5 or 1e-9
    return real - mean, (real - mean) / sd


def mutual_information(pairs: list[tuple]) -> float:
    joint = Counter(pairs)
    left = Counter(a for a, _ in pairs)
    right = Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values() if c)


def show_examples(lines: list[list[Tokens]], readings: list[Reading]) -> None:
    seen: list[Tokens] = []
    for line in lines:
        for w in line:
            if "B" in w and w not in seen and len(seen) < 3:
                seen.append(w)
    tables = {r.name: piece_table(wheel_items(r)) for r in readings}
    for w in seen:
        print(f"  {''.join({'B': 'ch', 'S': 'sh'}.get(t, t) for t in w)}")
        for r in readings:
            table, longest = tables[r.name]
            form = realize(w, r)[0]
            seg = segment(form, table, longest)
            how = " + ".join(f"{''.join(p)}<{table[p]}>" for p in seg) if seg else "NOT WRITABLE"
            print(f"     {r.name}: {' '.join(form):<22} {how}")


@dataclass
class BookLine:
    page: str
    hand: str
    first: bool
    words: list[Tokens]


def load_book() -> list[BookLine]:
    lines: list[BookLine] = []
    hand = "?"
    for raw in ZL.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            hand = dict(PAGE_VAR.findall(header.group(2))).get("H", "?")
            continue
        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P":
            continue
        words = [eva_tokens(w) for w in tokenize(locus.group(6)) if "?" not in w]
        if words:
            lines.append(BookLine(locus.group(1), hand, locus.group(3) in "@*", words))
    return lines


def page_lines(pages: dict[str, list[list[Tokens]]], hands: dict[str, str]) -> list[BookLine]:
    return [BookLine(p, hands.get(p, "?"), k == 0, line) for p, lines in pages.items() for k, line in enumerate(lines)]


@dataclass
class Run:
    pattern: str
    before: str
    after: str
    place: str
    word_no: int
    seam: str
    page: str
    hand: str
    first_line: bool
    since: str
    prev_choice: str

    @property
    def value_a(self) -> int:
        return sum(2 if c == "B" else 1 for c in self.pattern)

    @property
    def value_b(self) -> int:
        return len(self.pattern)


def find_runs(lines: list[BookLine]) -> list[Run]:
    runs: list[Run] = []
    for line in lines:
        last_word, prev_choice = None, "none"
        for word_no, w in enumerate(line.words):
            seam = line.words[word_no - 1][-1] if word_no else "#line"
            i = 0
            while i < len(w):
                if w[i] not in ("B", "e"):
                    i += 1
                    continue
                j = i
                while j < len(w) and w[j] in ("B", "e"):
                    j += 1
                pattern = "".join(w[i:j])
                place = "whole" if i == 0 and j == len(w) else "start" if i == 0 else "end" if j == len(w) else "mid"
                since = "none" if last_word is None else str(min(word_no - last_word, 4))
                runs.append(Run(pattern, gallows_class(w[i - 1]) if i else "#", gallows_class(w[j]) if j < len(w) else "#", place, min(word_no, 6), seam, line.page, line.hand, line.first, since, prev_choice))
                if sum(2 if c == "B" else 1 for c in pattern) >= 2:
                    last_word, prev_choice = word_no, "B" if pattern[0] == "B" else "e"
                i = j
    return runs


def gallows_class(token: str) -> str:
    return token[:2] if token.startswith("G:") else token


def report_runs(book: list[BookLine], pages: dict[str, list[list[Tokens]]], hands: dict[str, str]) -> None:
    for label, lines in (("book", book), ("five pages", page_lines(pages, hands))):
        runs = find_runs(lines)
        counts = Counter(r.pattern for r in runs)
        top = ", ".join(f"{p.replace('B', 'C')} {c}" for p, c in counts.most_common(12))
        mid = sum(c for p, c in counts.items() if "B" in p[1:])
        start = sum(c for p, c in counts.items() if p[0] == "B")
        print(f"  {label}: {top}")
        print(f"    bench at the start of a run {start}, bench later in a run {mid} (C=bench; eC, CC, eCe ...): ratio {start / max(mid, 1):.0f} : 1")
        for model in ("A", "B"):
            print(f"    model {model}: joining probability by value " + homogeneity(counts, model))
    print("\n  candidate scribe's rule 'after a gallows apart, elsewhere joined': joined share of runs of value >= 2 (A) by the glyph before, per hand (book)")
    runs = find_runs(book)
    for hand in sorted({r.hand for r in runs}):
        cells = []
        for before in ("#", "k", "t", "p", "f", "G:", "S", "l", "o", "d", "y"):
            sel = [r for r in runs if r.hand == hand and r.before == before and r.value_a >= 2]
            if len(sel) >= 20:
                cells.append(f"{before} {sum(r.pattern[0] == 'B' for r in sel) / len(sel):.0%}/{len(sel)}")
        print(f"    hand {hand}: " + "  ".join(cells))
    five = find_runs(page_lines(pages, hands))
    cells = []
    for before in ("#", "k", "t", "p", "f", "G:", "S", "l", "o", "d", "y"):
        sel = [r for r in five if r.before == before and r.value_a >= 2]
        if sel:
            cells.append(f"{before} {sum(r.pattern[0] == 'B' for r in sel) / len(sel):.0%}/{len(sel)}")
    print("    five pages: " + "  ".join(cells))


def homogeneity(counts: Counter, model: str) -> str:
    """Joined (the run starts with the bench) against not, by the run's value; the G statistic of one constant p."""
    table: dict[int, list[int]] = defaultdict(lambda: [0, 0])
    for p, c in counts.items():
        if "B" in p[1:]:
            continue
        value = sum(2 if x == "B" else 1 for x in p) if model == "A" else len(p)
        if model == "A" and value < 2:
            continue
        table[min(value, 4)][p[0] == "B"] += c
    joined = sum(v[1] for v in table.values())
    total = sum(sum(v) for v in table.values())
    p0 = joined / total
    g = 0.0
    for no, yes in table.values():
        n = no + yes
        for obs, exp in ((yes, n * p0), (no, n * (1 - p0))):
            if obs:
                g += 2 * obs * math.log(obs / exp)
    cells = "  ".join(f"{v}: {yes / (no + yes):.2f} ({no + yes})" for v, (no, yes) in sorted(table.items()))
    return f"{cells};  G = {g:.0f} on {len(table) - 1} df"


STATE_FACTORS = {
    "word place in line": lambda r: r.word_no,
    "first line of paragraph": lambda r: r.first_line,
    "seam (last glyph before)": lambda r: r.seam,
    "hand": lambda r: r.hand,
    "page": lambda r: r.page,
    "words since last run": lambda r: r.since,
    "previous choice on line": lambda r: r.prev_choice,
}
INSIDE_FACTORS = {
    "glyph after the run": lambda r: r.after,
    "place in word": lambda r: r.place,
}


def report_choice(book: list[BookLine], pages: dict[str, list[list[Tokens]]], hands: dict[str, str], rng: random.Random) -> None:
    sets = {
        "book": find_runs(book),
        "five pages": find_runs(page_lines(pages, hands)),
    }
    for label, runs in sets.items():
        pairing_a = [(r, r.pattern[0] == "B") for r in runs if r.value_a >= 2 and "B" not in r.pattern[1:]]
        pairing_b = [(r, r.pattern[0] == "B") for r in runs if r.value_b == 2 and r.pattern in ("Be", "ee")]
        for name, occ, strat in (("A/D/E pairing: bench-led run vs e e... (value >= 2 in A)", pairing_a, stratum), ("B pairing: bench+e vs e e (value 2 in B)", pairing_b, stratum_b)):
            share = sum(c for _, c in occ) / len(occ)
            print(f"\n  {label}, {name}: {len(occ)} runs, bench-led {share:.0%}")
            print(f"    {'factor':<28} {'held-out acc':>12} {'base':>6} {'excess info':>12} {'z':>6}")
            for fname, factor in {**INSIDE_FACTORS, **STATE_FACTORS}.items():
                acc, base = held_out(occ, factor, strat)
                info, z = choice_information(occ, factor, rng, NULLS_E, strat)
                print(f"    {fname:<28} {acc:12.1%} {base:6.1%} {info:12.1%} {z:6.1f}")
        print(f"\n  CHECK on {label} places (A pairing), strength FOLLOW {FOLLOW}: z of each state factor (must find: s1 seam, s2 word place, s3 page; r nothing)")
        choice_check([r for r, _ in pairing_a], rng)


def stratum(r: Run) -> tuple:
    return (r.before, r.hand, min(r.value_a, 4))


def stratum_b(r: Run) -> tuple:
    return (r.before, r.hand, min(r.value_b, 4))


def held_out(occ: list[tuple[Run, bool]], factor, stratum=stratum) -> tuple[float, float]:
    """Rule = majority choice per (stratum, factor) on even pages; baseline = majority per stratum; accuracy on odd pages."""
    order = {p: i for i, p in enumerate(dict.fromkeys(r.page for r, _ in occ))}
    train = [(r, c) for r, c in occ if order[r.page] % 2 == 0]
    test = [(r, c) for r, c in occ if order[r.page] % 2 == 1]
    if not test or not train:
        return 0.0, 0.0
    by_s: dict = defaultdict(Counter)
    by_f: dict = defaultdict(Counter)
    for r, c in train:
        by_s[stratum(r)][c] += 1
        by_f[(stratum(r), factor(r))][c] += 1
    overall = Counter(c for _, c in train).most_common(1)[0][0]

    def base_rule(r: Run) -> bool:
        return by_s[stratum(r)].most_common(1)[0][0] if stratum(r) in by_s else overall

    def rule(r: Run) -> bool:
        key = (stratum(r), factor(r))
        return by_f[key].most_common(1)[0][0] if key in by_f else base_rule(r)

    return sum(rule(r) == c for r, c in test) / len(test), sum(base_rule(r) == c for r, c in test) / len(test)


def choice_information(occ: list[tuple[Run, bool]], factor, rng: random.Random, draws: int, stratum=stratum) -> tuple[float, float]:
    """I(factor; choice | stratum) minus the same with the choice permuted within strata, in % of H(choice | stratum)."""
    groups: dict = defaultdict(list)
    for k, (r, _) in enumerate(occ):
        groups[stratum(r)].append(k)
    cats = [(stratum(r), factor(r)) for r, _ in occ]
    strata = [stratum(r) for r, _ in occ]
    choices = [c for _, c in occ]
    h = conditional_entropy(strata, choices) or 1e-9
    real = conditional_mi(cats, strata, choices)
    nulls = []
    for _ in range(draws):
        perm = list(choices)
        for idx in groups.values():
            vals = [choices[k] for k in idx]
            rng.shuffle(vals)
            for k, v in zip(idx, vals):
                perm[k] = v
        nulls.append(conditional_mi(cats, strata, perm))
    exc, z = excess(real, nulls)
    return exc / h, z


def conditional_mi(cats: list, strata: list, choices: list) -> float:
    """I(cat; choice | stratum) where cat already contains the stratum: H(choice | stratum) - H(choice | cat)."""
    return conditional_entropy(strata, choices) - conditional_entropy(cats, choices)


def conditional_entropy(keys: list, choices: list) -> float:
    joint = Counter(zip(keys, choices))
    marg = Counter(keys)
    n = len(choices)
    return -sum(c / n * math.log2(c / marg[k]) for (k, _), c in joint.items())


def choice_check(runs: list[Run], rng: random.Random) -> None:
    rate: dict = defaultdict(list)
    for r in runs:
        rate[stratum(r)].append(r.pattern[0] == "B")
    rate = {k: sum(v) / len(v) for k, v in rate.items()}
    seams = sorted({r.seam for r in runs})
    half = set(rng.sample(seams, len(seams) // 2))
    page_rate = {p: rng.choice((0.2, 0.8)) for p in {r.page for r in runs}}
    plants = {
        "r random": lambda r: rng.random() < rate[stratum(r)],
        "s1 seam": lambda r: (r.seam in half) if rng.random() < FOLLOW else rng.random() < rate[stratum(r)],
        "s2 word place": lambda r: (r.word_no % 3 == 0) if rng.random() < FOLLOW else rng.random() < rate[stratum(r)],
        "s3 page": lambda r: (rng.random() < page_rate[r.page]) if rng.random() < FOLLOW else rng.random() < rate[stratum(r)],
    }
    for name, chooser in plants.items():
        occ = [(r, chooser(r)) for r in runs]
        zs = {f: choice_information(occ, factor, rng, 50)[1] for f, factor in STATE_FACTORS.items()}
        print(f"    {name:<14} " + "  ".join(f"{f.split(' (')[0]} {z:.1f}" for f, z in zs.items()))


if __name__ == "__main__":
    main()
