"""
Synthesis of the machines of docs/archiv/hypotezy_agenti/mechanismus.md (RemoteFox, 3 Oct 2026).

All three machines share one sheet and one way of copying out:
- the sheet: a table whose rows are the cores of the word (the front piece without its beginning) and whose
  columns are a count of e with a back piece; a cell is open where the manuscript has that word at least three
  times, the other cells are struck out. The commonest words of the input stand on the open cells (the commonest
  word on the commonest cell), the other words are abbreviated: the onset of the first syllable picks the row,
  the rest of the first syllable the open cell in the row, and the last letter of the word a short prefix
  (l, ol, r...), which also tells the reader that the word is not on the list,
- copying out: the beginning of every word (qo, o, d, y, s or nothing) is chosen from the table of the seam of
  the manuscript by the last glyph of the word before it in the line; the first word of a line takes a prefix
  from the table of line starts, other than the first glyph of the line above; the first word of a paragraph
  takes p or t; the scribe breaks the line after a word without e when the line is nearly full and writes a
  closing r of the last word as m; a label is a word with nothing before it (o before a tall glyph).
They differ in how the order of speech is hidden:
- S1: the input words go through a turning grille, whole words in the windows; the size of the grille goes with
  the sheet (3 x 3, 4 x 4, 5 x 5, 6 x 6 one after another),
- S2: the commonest words have several cells (homophones) in proportion to how often the manuscript writes them;
  the scribe picks one freely, more often one whose back piece is the fashion of the sheet,
- S3: the chain with a stop of O2 and O10 over the sheet: after every word the ring of rows is turned by the
  column just written and the ring of columns by the row just written; a struck-out cell is passed over; back
  to rest at the start of every line.
Measured on one text of every language group written in Latin letters like the family of scripts/cipher_family.py,
with the measures of the shape of the word (scripts/machines_words.py), the sheet and the labels
(scripts/machines_labels.py), the seam and the edges of the line, and the binding of front and back piece.
Mode "extra" takes the same new measures on M7 A, M7 B and W8 and runs W8 and O10 on more texts.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_synthesis.py [reference] [machines] [extra] [period] [examples] [summary] [figures]
"""

from __future__ import annotations

import sys
import json
import math
import random
import functools
import statistics
from pathlib import Path
from lines import GLYPHS
from facts import FACTS
from facts import Context
from core_gain import gain
from core_gain import cores
from lm_gain import read_text
from collections import Counter
from dataclasses import field
from grille_test import best
from grille_test import scan
from grille_test import whole
from grille_test import COARSE
from dataclasses import dataclass
from multiprocessing import Pool
from collections import defaultdict
from cipher_family import onset
from cipher_family import SHEET
from cipher_family import traces
from cipher_family import VOWELS
from cipher_family import ranking
from cipher_family import variety
from machines_labels import own
from machines_labels import BACK
from machines_labels import above
from machines_labels import FRONT
from machines_labels import pieces
from machines_labels import read_rows
from machines_grille import grille
from machines_grille import filling
from machines_grille import seam_bits
from machines_words import shape
from machines_words import groups
from machines_words import manuscript
from syllable_id import syllabify
from lines import voynich_paragraphs
from machines_labels import manuscript_own

STORE = Path("machines_synthesis")
MACHINES = ("S1", "S2", "S3")
OUTPUT = 20000
ROWS = 20
COLUMNS = 60
OPEN = 2
LISTED = 0.5
RING = 34
PREFIXES = 5
CANDIDATES = ("l", "ol", "r", "or", "al", "ar")
SIDES = (3, 4, 5, 6)
PAGE = 150
LABELS = 5
FASHION = 2.5
TALL = ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh")
BEGINNINGS = ("qo", "q", "o", "d", "y", "s")
REFERENCE = "latin_herbarium_egerton747"
PHRASE = "aqua vitae bis in die recipe radicem et folia salviae et coque in vino albo"
GAIN = "word-bigram gain (bits)"
KEPT = ("word length spread", "hapax share", "top-10 word coverage", "frequent words in bursts", "ending climate (mbit)")


@dataclass
class Sheet:
    rows: list[str]
    columns: list[tuple[str, str]]
    open: dict[tuple[int, int], int]
    ranked: list[tuple[int, int]]
    by_row: dict[int, list[int]]
    prefixes: list[str]
    seam: dict
    inside: dict
    start: dict
    ring: list[int]


@dataclass
class Plan:
    cells: dict[str, list[int]]
    weights: dict[str, list[float]]
    heads: dict[str, int]
    rests: dict[str, int]
    finals: dict[str, int]
    log: list = field(default_factory=list)


def main() -> None:
    STORE.mkdir(exist_ok=True)
    chosen = sys.argv[1:] or ["reference", "machines", "summary"]
    if "reference" in chosen:
        reference()
    if "examples" in chosen:
        examples()
    if "machines" in chosen:
        machines()
    if "extra" in chosen:
        extra()
    if "period" in chosen:
        period()
    if "summary" in chosen:
        summary()
    if "figures" in chosen:
        from synthesis_figures import figures

        figures()


def cell_of(word: str) -> tuple[str, str, str, str] | None:
    """
    The beginning, the core, the count of e and the back piece of a word that fits the pattern, or None.
    """
    head = FRONT.match(word)
    begin = head.group(1) or ""
    rest = word[head.end() :]
    back = BACK.search(rest).group(0)
    middle = rest[: len(rest) - len(back)]
    if middle not in ("", "e", "ee"):
        return None
    return begin, head.group(0)[len(begin) :], middle, back


def first_glyph(word: str) -> str:
    found = GLYPHS.findall(word)
    return found[0] if found else ""


def last_glyph(word: str) -> str:
    found = GLYPHS.findall(word)
    return found[-1] if found else ""


def split_begin(word: str) -> tuple[str, str]:
    begin = FRONT.match(word).group(1) or ""
    return begin, word[len(begin) :]


@functools.lru_cache
def sheet() -> Sheet:
    """
    The table drawn from the paragraph text of hands 1 to 3, the prefixes of the abbreviation and the three small
    tables of the copying: the seam (last glyph of the word before, first glyph of the body), the beginnings
    inside the line by the first glyph of the body alone, and the first words of lines.
    """
    words = manuscript("123")
    found = Counter(c[1:] for c in map(cell_of, words) if c)
    weight, across = Counter(), Counter()
    for (core, count, back), n in found.items():
        weight[core] += n
        across[(count, back)] += n
    rows = [core for core, _ in weight.most_common(ROWS)]
    columns = [col for col, _ in across.most_common(COLUMNS)]
    opened = {(r, c): found[(rows[r], *columns[c])] for r in range(len(rows)) for c in range(len(columns)) if found[(rows[r], *columns[c])] >= OPEN and rows[r] + "".join(columns[c])}
    ranked = sorted(opened, key=lambda rc: -opened[rc])
    listed = set(ranked[: int(LISTED * len(ranked))])
    by_row = {r: sorted((c for rr, c in opened if rr == r and (rr, c) not in listed), key=lambda c: -opened[(r, c)]) for r in range(len(rows))}
    strings = {rows[r] + "".join(columns[c]) for r, c in opened}
    tried = Counter()
    for word in words:
        for p in CANDIDATES:
            if word.startswith(p) and word[len(p) :] in strings and not cell_of(word):
                tried[p] += 1
    prefixes = [p for p, _ in tried.most_common(PREFIXES)]
    seam, inside, start = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter)
    for language in "AB":
        for paragraph in voynich_paragraphs(language):
            for n, line in enumerate(paragraph):
                text = ["".join(w) for w in line]
                for k, word in enumerate(text):
                    begin, body = split_begin(word)
                    if not body:
                        continue
                    if k == 0 and n > 0:
                        start[first_glyph(body)][begin] += 1
                    elif k > 0:
                        seam[(last_glyph(text[k - 1]), first_glyph(body))][begin] += 1
                        inside[first_glyph(body)][begin] += 1
    share = [weight[core] for core in rows]
    slots = [RING * s / sum(share) for s in share]
    count = [max(1, int(s)) for s in slots]
    while sum(count) < RING:
        k = max(range(len(rows)), key=lambda i: slots[i] - count[i])
        count[k] += 1
    while sum(count) > RING:
        k = max((i for i in range(len(rows)) if count[i] > 1), key=lambda i: count[i] - slots[i])
        count[k] -= 1
    ring = [r for r in range(len(rows)) for _ in range(count[r])]
    return Sheet(rows, columns, opened, ranked, by_row, prefixes, dict(seam), dict(inside), dict(start), ring)


def written_cell(rc: tuple[int, int]) -> str:
    table = sheet()
    return table.rows[rc[0]] + "".join(table.columns[rc[1]])


def plan_for(machine: str, plain: list[str]) -> Plan:
    """
    The lists a scribe draws up for his text: the commonest words on the cells, the onsets and rests of the first
    syllables of the other words, and the last letters for the prefixes.
    """
    table = sheet()
    seen = Counter(plain)
    cells, weights = {}, {}
    size = int(LISTED * len(table.ranked))
    if machine == "S2":
        listed = [w for w, _ in seen.most_common(size // 2)]
        need = {w: seen[w] / len(plain) for w in listed}
        total = sum(table.open[rc] for rc in table.ranked[:size])
        for k, word in enumerate(listed):
            cells[word] = [k]
            need[word] -= table.open[table.ranked[k]] / total
        for k in range(len(listed), size):
            word = max(listed[:60], key=lambda w: need[w] / len(cells[w]))
            cells[word].append(k)
            need[word] -= table.open[table.ranked[k]] / total
        weights = {w: [table.open[table.ranked[k]] for k in ks] for w, ks in cells.items()}
    else:
        cells = {w: [k] for k, (w, _) in enumerate(seen.most_common(size))}
    parts = [onset(syllabify(w, VOWELS)[0]) for w in plain if w not in cells]
    finals = ranking([w[-1] for w in plain])
    return Plan(cells, weights, ranking([h for h, _ in parts]), ranking([r for _, r in parts]), finals)


def abbreviated(word: str, plan: Plan) -> tuple[str, int, int]:
    """
    The prefix, the row and the column of a word that is not on the list.
    """
    table = sheet()
    head, rest = onset(syllabify(word, VOWELS)[0])
    r = plan.heads.get(head, len(plan.heads)) % len(table.rows)
    while not table.by_row[r]:
        r = (r + 1) % len(table.rows)
    open_ = table.by_row[r]
    c = open_[plan.rests.get(rest, len(plan.rests)) % len(open_)]
    kind = plan.finals.get(word[-1], PREFIXES)
    prefix = table.prefixes[kind - 1] if kind in (1, 2) else ""
    return prefix, r, c


class Writer:
    """
    One machine writing the body of a word (the word without its beginning) from a word of the input.
    """

    def __init__(self, machine: str, plain: list[str], rng: random.Random) -> None:
        self.machine = machine
        self.plan = plan_for(machine, plain)
        self.rng = rng
        self.turn = (0, 0)
        self.fashion: set[str] = set()
        self.sheet_no = -1
        backs = Counter()
        for (r, c), n in sheet().open.items():
            backs[sheet().columns[c][1]] += n
        self.backs = [b for b, _ in backs.most_common(10)]
        self.exact = 0
        self.unique = 0

    def body(self, word: str, at: int, rest: bool) -> str:
        table = sheet()
        if at // SHEET != self.sheet_no:
            self.sheet_no = at // SHEET
            self.fashion = set(self.rng.sample(self.backs, 2))
        if rest:
            self.turn = (0, 0)
        listed = word in self.plan.cells
        if listed:
            ks = self.plan.cells[word]
            if self.machine == "S2" and len(ks) > 1:
                w = [x * (FASHION if table.columns[table.ranked[k][1]][1] in self.fashion else 1) for k, x in zip(ks, self.plan.weights[word])]
                k = self.rng.choices(ks, w)[0]
            else:
                k = ks[0]
            prefix, (r, c) = "", table.ranked[k]
        else:
            prefix, r, c = abbreviated(word, self.plan)
        if self.machine == "S3":
            r, c, single = self.chained(r, c)
            self.unique += single
        else:
            self.unique += 1
        self.exact += listed
        self.plan.log.append((word, listed, prefix, r, c))
        return prefix + written_cell((r, c))

    def chained(self, r: int, c: int) -> tuple[int, int, bool]:
        """
        The cell under the turned rings. A row stands on the ring as many times as its share of the words asks
        (seventeen places); a struck-out cell passes on to the next open cell of the row, and the reader, who
        knows the turn, reads back unambiguously unless another cell of the row passes on to the same one.
        """
        table = sheet()
        place = table.ring.index(r)
        row = table.ring[(place + self.turn[0]) % RING]
        column = (c + self.turn[1]) % len(table.columns)
        landed = self.land(row, column)
        single = sum(self.land(row, x) == landed for x in range(len(table.columns))) == 1
        self.turn = (landed, place)
        return row, landed, single

    def land(self, row: int, column: int) -> int:
        table = sheet()
        for step in range(len(table.columns)):
            x = (column + step) % len(table.columns)
            if (row, x) in table.open:
                return x
        return column


def beginning(table: dict, key, fallback: dict, glyph: str, rng: random.Random) -> str:
    seen = table.get(key) or fallback.get(glyph)
    if not seen:
        return ""
    return rng.choices(list(seen), list(seen.values()))[0]


def lay(words: list[str], writer: Writer, rng: random.Random, line_rule: bool = True) -> list[list[list[str]]]:
    """
    Copy the words out into lines and paragraphs with the rules of the copying.
    """
    table = sheet()
    paragraphs, lines, line = [], [], []
    target, size, above = rng.randint(8, 11), rng.randint(3, 8), ""
    for k, word in enumerate(words):
        fresh = not line
        body = writer.body(word, k, fresh)
        glyph = first_glyph(body)
        if fresh and not lines:
            begin = rng.choice("ppt")
        elif fresh:
            begin = beginning(table.start, glyph, {}, glyph, rng)
            for _ in range(3):
                if first_glyph(begin + body) != above:
                    break
                begin = beginning(table.start, glyph, {}, glyph, rng)
        else:
            begin = beginning(table.seam, (last_glyph(line[-1]), glyph), table.inside, glyph, rng)
        line.append(begin + body)
        if line_rule:
            full = len(line) >= target + 1 or (len(line) >= target - 1 and "e" not in body)
        else:
            full = len(line) >= target
        if full:
            if line_rule and line[-1].endswith("r"):
                line[-1] = line[-1][:-1] + "m"
            above = first_glyph(line[0])
            lines.append(line)
            line, target = [], rng.randint(8, 11)
            if len(lines) >= size:
                paragraphs.append(lines)
                lines, size = [], rng.randint(3, 8)
    if line:
        lines.append(line)
    if lines:
        paragraphs.append(lines)
    return paragraphs


def grilled(plain: list[str], rng: random.Random) -> list[str]:
    """
    The input words through a turning grille, sheet by sheet; the size of the grille goes with the sheet. The
    last square of a sheet stays unfinished: the words left go into the first windows and the empty cells are
    skipped when the square is copied out.
    """
    orders = {side: filling("square", side, side, grille("square", side, side, rng, apart=True)) for side in SIDES}
    out = []
    for n, start in enumerate(range(0, len(plain), SHEET)):
        page = plain[start : start + SHEET]
        order = orders[SIDES[n % len(SIDES)]]
        size = len(order)
        full = len(page) // size * size
        for at in range(0, full, size):
            square = [None] * size
            for k, place in enumerate(order):
                square[place] = page[at + k]
            out.extend(square)
        square = {place: word for place, word in zip(order, page[full:])}
        out.extend(square[place] for place in sorted(square))
    return out


def labelled(plain: list[str], writer: Writer, pages: int) -> list[tuple[int, str]]:
    """
    Five labels a page: the longest words of the stretch of the input that the page holds, written with nothing
    before them.
    """
    out = []
    for page in range(pages):
        stretch = plain[page * PAGE : (page + 1) * PAGE]
        for word in sorted(set(stretch), key=lambda w: (-len(w), w))[:LABELS]:
            body = writer.body(word, page * PAGE, True)
            out.append((page, ("o" if first_glyph(body) in TALL else "") + body))
    return out


def edges(paragraphs: list[list[list[str]]], rng: random.Random) -> dict[str, float]:
    """
    The edges of the line: no beginning on the first word of a line (from the second line of a paragraph) and
    inside; the last word without e and ending in m against the words inside; the first word of a paragraph on
    p or t; the same first glyph on two lines one under the other, against the lines shuffled in the paragraph.
    """
    firsts = [line[0] for p in paragraphs for line in p[1:] if len(line) > 2]
    inner = [w for p in paragraphs for line in p for w in line[1:-1]]
    lasts = [line[-1] for p in paragraphs for line in p if len(line) > 2]
    bare = lambda ws: sum(not FRONT.match(w).group(1) for w in ws) / max(1, len(ws))
    out = {"first bare": bare(firsts), "inside bare": bare(inner)}
    out["last no e"] = sum("e" not in w for w in lasts) / len(lasts)
    out["inside no e"] = sum("e" not in w for w in inner) / len(inner)
    out["last m"] = sum(w.endswith("m") for w in lasts) / len(lasts)
    out["inside m"] = sum(w.endswith("m") for w in inner) / len(inner)
    out["paragraph p t"] = sum(first_glyph(p[0][0]) in ("p", "t", "f", "k") for p in paragraphs if p and p[0]) / len(paragraphs)
    heads = [[first_glyph(line[0]) for line in p[1:] if line] for p in paragraphs]
    same = lambda groups: sum(a == b for g in groups for a, b in zip(g, g[1:])) / max(1, sum(len(g) - 1 for g in groups if g))
    mixed = statistics.mean(same([rng.sample(g, len(g)) for g in heads]) for _ in range(10))
    out["same below"] = same(heads) / mixed if mixed else math.nan
    return out


def binding(lines: list[list[str]], rng: random.Random) -> float:
    """
    What the front piece of a word says about its back piece, in bits above the back pieces shuffled inside
    blocks of 300 words.
    """
    groups_, group, count = [], [], 0
    for line in lines:
        for w in line:
            p = pieces(w)
            group.append((p[2], p[4]))
            count += 1
            if count % SHEET == 0:
                groups_.append(group)
                group = []
    if group:
        groups_.append(group)
    real, mixed, *_ = above(groups_, rng, 3)
    return real - mixed


def measured(paragraphs: list[list[list[str]]], labels: list[tuple[int, str]], used: int, rng: random.Random) -> dict:
    flat_lines = [line for p in paragraphs for line in p]
    words = [w for line in flat_lines for w in line][:OUTPUT]
    cut, at = [], 0
    for line in flat_lines:
        if at >= OUTPUT:
            break
        cut.append(line[: OUTPUT - at])
        at += len(cut[-1])
    glyphed = []
    at = 0
    for p in paragraphs:
        block = []
        for line in p:
            if at >= OUTPUT:
                break
            block.append([tuple(GLYPHS.findall(w)) for w in line[: OUTPUT - at]])
            at += len(block[-1])
        if block:
            glyphed.append(block)
    context = Context(glyphed)
    failed, values = [], {}
    for fact in FACTS:
        try:
            value = fact.measure(context)
        except ZeroDivisionError:
            value = math.nan
        values[fact.name] = value
        if not fact.low <= value <= fact.high:
            failed.append(fact.name)
    seam_, spot, head = traces(glyphed)
    known = {"".join(w) for p in voynich_paragraphs("B") for line in p for w in line}
    row = {"facts": len(FACTS) - len(failed), "failed": failed, "word gain": values[GAIN], "core gain": gain(cores(glyphed))}
    row.update({"ending core": seam_, "place ending": spot, "four": head, "found": sum(w in known for w in words) / len(words)})
    row["kinds"], row["once"] = variety(words)[1][1:]
    row["shape"] = shape(words)
    row["seam"] = seam_bits([line for block in glyphed for line in block])
    row["values"] = {k: values[k] for k in KEPT}
    row["edges"] = edges(paragraphs, rng)
    row["binding"] = binding(cut, rng)
    block_of, quire_of, page_of, at = [], [], [], 0
    for line in cut:
        block_of.append(at // SHEET)
        quire_of.append(at // (4 * SHEET))
        page_of.append(at // PAGE)
        at += len(line)
    row["own"] = own(cut, block_of, quire_of, [lab for lab in labels if lab[0] * PAGE < OUTPUT], page_of, rng)
    row["length"] = sum(len(GLYPHS.findall(w)) for w in words) / used
    return row


def write(machine: str, plain: list[str], rng: random.Random, line_rule: bool = True) -> tuple[list, list, int, Writer]:
    writer = Writer(machine, plain, rng)
    order = grilled(plain, rng) if machine == "S1" else plain
    paragraphs = lay(order, writer, rng, line_rule)
    count, used = 0, 0
    for p in paragraphs:
        for line in p:
            for _ in line:
                if count < OUTPUT:
                    used += len(order[count])
                count += 1
    labels = labelled(plain, Writer(machine, plain, random.Random(1)), OUTPUT // PAGE)
    return paragraphs, labels, used, writer


def run(job: tuple[str, str]) -> dict:
    name, machine = job
    plain = [w for w in read_text(name) if w][: OUTPUT + 200]
    rng = random.Random(name + machine)
    paragraphs, labels, used, writer = write(machine, plain, rng)
    row = {"name": name, "machine": machine}
    row.update(measured(paragraphs, labels, used, rng))
    row["listed"] = writer.exact / len(writer.plan.log)
    row["chain unique"] = writer.unique / len(writer.plan.log)
    row["abbreviation unique"] = abbreviation_unique(writer.plan.log)
    row["begin unique"] = begin_unique([w for p in paragraphs for line in p for w in line][:OUTPUT])
    return row


def abbreviation_unique(log: list) -> float:
    """
    The share of the abbreviated words whose prefix and cell come from one word of the input only.
    """
    sources = defaultdict(set)
    for word, listed, prefix, r, c in log:
        if not listed:
            sources[(prefix, r, c)].add(word)
    marked = [(prefix, r, c) for _, listed, prefix, r, c in log if not listed]
    return sum(len(sources[k]) == 1 for k in marked) / max(1, len(marked))


def begin_unique(words: list[str]) -> float:
    """
    The share of the written words from which the beginning comes off in one way only: exactly one cut into a
    beginning (or none) and a body leaves a body the sheet can write.
    """
    table = sheet()
    bodies = {written_cell(rc) for rc in table.open}
    bodies |= {p + b for p in table.prefixes for b in list(bodies)}
    out = 0
    for word in words:
        cuts =sum(word[len(b) :] in bodies for b in ("",) + BEGINNINGS if word.startswith(b))
        out += cuts == 1
    return out / len(words)


def chosen_texts() -> list[str]:
    found = groups()
    return [found[g] for g in sorted(found)]


def rows_of(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.exists() else []


def machines() -> None:
    chosen = [m for m in MACHINES if m in sys.argv[1:]] or MACHINES
    path = STORE / "runs.jsonl"
    done = {(r["name"], r["machine"]) for r in rows_of(path)}
    names = chosen_texts()
    every = int(next((a.split("=")[1] for a in sys.argv if a.startswith("every=")), "1"))
    jobs = [(name, m) for name in names[::every] for m in chosen if (name, m) not in done]
    print(f"  {len(jobs)} runs to do, {len(done)} kept", flush=True)
    with Pool(2) as pool, path.open("a") as store:
        for row in pool.imap_unordered(run, jobs):
            store.write(json.dumps(row) + "\n")
            store.flush()
            print(f"  {row['machine']} {row['name'][:40]:<42} facts {row['facts']:2} word gain {row['word gain']:.3f} four {row['four']:.0%} kinds {row['kinds']}", flush=True)


def reference() -> None:
    """
    The new measures on the manuscript: the edges of the line and the binding for language A and B, the shape of
    the word for hands 2 and 3, and the measures of the sheet and the labels for every hand.
    """
    rng = random.Random(1)
    out = {}
    for language in "AB":
        paragraphs = [[["".join(w) for w in line] for line in p] for p in voynich_paragraphs(language)]
        lines = [line for p in paragraphs for line in p]
        out[language] = {"edges": edges(paragraphs, rng), "binding": binding(lines, rng)}
        print(f"  Voynich {language}: {out[language]}", flush=True)
    out["own"] = manuscript_own(read_rows(), rng)
    print(f"  own: {out['own']}", flush=True)
    table = sheet()
    out["sheet"] = {"rows": table.rows, "columns": table.columns, "open": len(table.open), "prefixes": table.prefixes, "ring": [table.rows[r] for r in table.ring]}
    print(f"  sheet: {out['sheet']}", flush=True)
    (STORE / "reference.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


def extra_run(job: tuple[str, str]) -> dict:
    """
    The binding of the pieces, the stops and the sheet on machines measured before: M7 A and M7 B (scripts/
    cipher_family.py), W8 and O10 (their own scripts, which also give the measures of their pages).
    """
    from cipher_family import write_discs

    name, machine = job
    plain = [w for w in read_text(name) if w]
    rng = random.Random(name + machine)
    row = {"name": name, "machine": machine}
    if machine in ("M7 A", "M7 B"):
        written, _ = write_discs("syllables, two discs" + (", both turn" if machine == "M7 B" else ""), plain, rng)
        lines = [written[i : i + 10] for i in range(0, OUTPUT, 10)]
        row["binding"] = binding(lines, rng)
        row["own"] = own(lines, [n * 10 // SHEET for n in range(len(lines))], [n * 10 // (4 * SHEET) for n in range(len(lines))], [], [n * 10 // PAGE for n in range(len(lines))], rng)
        row["kinds"], row["once"] = variety(written)[1][1:]
    elif machine == "W8":
        from machines_words import run as words_run

        row.update(words_run((name, "W8")))
    elif machine == "O10":
        from machines_edges import run as edges_run

        row.update(edges_run((name, "O10")))
    return row


def extra() -> None:
    path = STORE / "extra.jsonl"
    done = {(r["name"], r["machine"]) for r in rows_of(path)}
    names = chosen_texts()
    wanted = [m for m in ("M7 A", "M7 B", "W8", "O10") if m in sys.argv[1:]] or ["M7 A", "M7 B"]
    every = int(next((a.split("=")[1] for a in sys.argv if a.startswith("every=")), "4"))
    jobs = [(name, m) for m in wanted for name in names[::every] if (name, m) not in done]
    print(f"  {len(jobs)} extra runs to do", flush=True)
    with Pool(2) as pool, path.open("a") as store:
        for row in pool.imap_unordered(extra_run, jobs):
            store.write(json.dumps(row) + "\n")
            store.flush()
            print(f"  {row['machine']} {row['name'][:40]}", flush=True)


def period_run(job: tuple[str, str]) -> dict:
    name, machine = job
    plain = [w for w in read_text(name) if w][: OUTPUT + 200]
    rng = random.Random(name + machine)
    paragraphs, _, _, _ = write(machine, plain, rng)
    words = [w for p in paragraphs for line in p for w in line][:OUTPUT]
    bodies = [split_begin(w)[1] for w in words]
    shifts = list(range(1, 25))
    return {"name": name, "machine": machine, "words": best(scan(whole(words), shifts, periods=COARSE), 0), "bodies": best(scan(whole(bodies), shifts, periods=COARSE), 0)}


def period() -> None:
    path = STORE / "period.jsonl"
    done = {(r["name"], r["machine"]) for r in rows_of(path)}
    names = chosen_texts()[::8]
    jobs = [(name, m) for name in names for m in ("S1", "S2") if (name, m) not in done]
    with Pool(2) as pool, path.open("a") as store:
        for row in pool.imap_unordered(period_run, jobs):
            store.write(json.dumps(row) + "\n")
            store.flush()
            print(f"  {row}", flush=True)


def examples() -> None:
    """
    AQUA and a longer phrase written by every machine with the tables of the Latin herbarium.
    """
    plain = [w for w in read_text(REFERENCE) if w][:OUTPUT]
    table = sheet()
    out = {}
    for machine in MACHINES:
        rng = random.Random(machine)
        writer = Writer(machine, plain, rng)
        words = PHRASE.split()
        order = grilled(words, random.Random(machine)) if machine == "S1" else words
        steps = []
        bodies = []
        for k, word in enumerate(order):
            body = writer.body(word, k, k == 0)
            _, _, prefix, r, c = writer.plan.log[-1]
            bodies.append(body)
            steps.append({"word": word, "listed": word in writer.plan.cells, "prefix": prefix, "row": table.rows[r], "column": "".join(table.columns[c]), "body": body, "turn": list(writer.turn)})
        seam_rng = random.Random(machine + "copy")
        writer2 = Writer(machine, plain, random.Random(machine))
        copied = lay(order, writer2, seam_rng)
        out[machine] = {"order": order, "steps": steps, "copied": copied, "cells of aqua": writer.plan.cells.get("aqua"), "rank of aqua": Counter(plain).most_common().index(("aqua", Counter(plain)["aqua"])) if "aqua" in plain else None}
        print(f"\n  {machine}: order {' '.join(order)}")
        for s in steps:
            print(f"     {s['word']:<10} {'list' if s['listed'] else 'abbr'}  prefix {s['prefix'] or '-':<3} row {s['row'] or '-':<5} column {s['column']:<7} -> {s['body']:<12} turn after {s['turn']}")
        print("     copied out: " + " / ".join(" ".join(line) for p in copied for line in p))
    (STORE / "examples.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


def med(rows: list[dict], key) -> float:
    values = [key(r) for r in rows]
    values = [v for v in values if v is not None and not (isinstance(v, float) and math.isnan(v))]
    return statistics.median(values) if values else math.nan


def summary() -> None:
    rows = rows_of(STORE / "runs.jsonl")
    ref = json.loads((STORE / "reference.json").read_text()) if (STORE / "reference.json").exists() else {}
    if ref:
        print(f"  manuscript A: {ref['A']}\n  manuscript B: {ref['B']}")
        for hand, values in ref["own"].items():
            print(f"  manuscript hand {hand}: " + ", ".join(f"{k} {v:.3f}" for k, v in values.items()))
    for machine in MACHINES:
        mine = [r for r in rows if r["machine"] == machine]
        if not mine:
            continue
        often = Counter(f for r in mine for f in r["failed"])
        print(f"\n  {machine}: {len(mine)} texts")
        print(f"     facts: median {med(mine, lambda r: r['facts'])}, best {max(r['facts'] for r in mine)}; fails in more than half: {', '.join(f'{f} ({n})' for f, n in often.most_common() if n > len(mine) / 2)}")
        print(f"     word gain {med(mine, lambda r: r['word gain']):.3f} (lowest {min(r['word gain'] for r in mine):.3f}, at most 0.025 in {sum(r['word gain'] <= 0.025 for r in mine)}); core gain {med(mine, lambda r: r['core gain']):.3f}; ending -> core {med(mine, lambda r: r['ending core']):.3f}; place -> ending {med(mine, lambda r: r['place ending']):.3f}; four cores {med(mine, lambda r: r['four']):.0%}")
        print(f"     kinds {med(mine, lambda r: r['kinds']):.0f} ({min(r['kinds'] for r in mine)}..{max(r['kinds'] for r in mine)}), once {med(mine, lambda r: r['once']):.0%}, found in B {med(mine, lambda r: r['found']):.0%}, length {med(mine, lambda r: r['length']):.2f}")
        sh = lambda k: med(mine, lambda r: r["shape"][k])
        pieces_ = [med(mine, lambda r, k=k: r["shape"]["pieces"][k]) for k in range(5)]
        print(f"     glyphs {sh('length'):.2f}, spread {sh('spread'):.2f}, to manuscript {sh('to manuscript'):.0%}; pieces 1/2/3/more {pieces_[0]:.0%}/{pieces_[1]:.0%}/{pieces_[2]:.0%}/{pieces_[3]:.0%}, cannot {pieces_[4]:.0%}; no e {sh('no e'):.0%}; top 10 {sh('top 10'):.0%}")
        print(f"     seam {med(mine, lambda r: r['seam']):.3f}; binding front-back {med(mine, lambda r: r['binding']):.3f}")
        print("     edges: " + ", ".join(f"{k} {med(mine, lambda r, k=k: r['edges'][k]):.2f}" for k in mine[0]["edges"]))
        print("     own: " + ", ".join(f"{k} {med(mine, lambda r, k=k: r['own'][k]):.3f}" for k in mine[0]["own"]))
        print("     values: " + ", ".join(f"{k} {med(mine, lambda r, k=k: r['values'][k]):.2f}" for k in KEPT))
        print(f"     listed {med(mine, lambda r: r['listed']):.0%}, abbreviation unique {med(mine, lambda r: r['abbreviation unique']):.0%}, chain unique {med(mine, lambda r: r['chain unique']):.0%}, beginning comes off in one way {med(mine, lambda r: r['begin unique']):.0%}")
    extra_rows = rows_of(STORE / "extra.jsonl")
    for machine in ("M7 A", "M7 B", "W8", "O10"):
        mine = [r for r in extra_rows if r["machine"] == machine]
        if not mine:
            continue
        print(f"\n  extra {machine}: {len(mine)} texts")
        if "binding" in mine[0]:
            print(f"     binding {med(mine, lambda r: r['binding']):.3f}; kinds {med(mine, lambda r: r['kinds']):.0f}; own: " + ", ".join(f"{k} {med(mine, lambda r, k=k: r['own'][k]):.3f}" for k in mine[0]["own"]))
        if machine == "W8":
            print(f"     facts {med(mine, lambda r: r['facts'])}, word gain {med(mine, lambda r: r['word gain']):.3f} (at most 0.025 in {sum(r['word gain'] <= 0.025 for r in mine)}), four {med(mine, lambda r: r['four']):.0%}, kinds {med(mine, lambda r: r['shape']['kinds']):.0f}, spread {med(mine, lambda r: r['shape']['spread']):.2f}, seam {med(mine, lambda r: r['seam']):.3f}")
        if machine == "O10":
            print(f"     facts {med(mine, lambda r: r['passed'])}, word gain {med(mine, lambda r: r['word gain']):.3f} (at most 0.025 in {sum(r['word gain'] <= 0.025 for r in mine)}), ending -> core {med(mine, lambda r: r['ending -> core']):.3f}, four {med(mine, lambda r: r['four cores']):.0%}, kinds {med(mine, lambda r: r['different words']):.0f}")
    for r in rows_of(STORE / "period.jsonl"):
        print(f"  period {r['machine']} {r['name'][:30]}: words N {r['words'][0]} z {r['words'][1]:.1f}; bodies N {r['bodies'][0]} z {r['bodies'][1]:.1f}")


if __name__ == "__main__":
    main()
