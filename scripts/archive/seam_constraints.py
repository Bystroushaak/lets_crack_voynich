"""
Which whole families of wheel machines can the seam table of the manuscript rule out, before any key is searched?
(RemoteFox, 16 Oct 2026: "opak bruteforce ... podíváš se na kolo a rukopis ... nastavíš to jako constrainy a pak
odřezáváš celé rodiny a větve, co ty constrainy nesplňují nebo splňovat nemůžou"; "už jen z tabulky švů jde
odvodit, co to být nemůže".)

Family    a letter (or a unit of letters) of the plain text is written as a piece of the wheel; which piece is a
          function of the letter and of the setting of the wheel (input ring 2 or 4, any program, any emission:
          whole, half, first or last glyphs, sign, projection; any key; any turn angle and step). Every letter
          writes at least one glyph. No rewrite that looks at the NEIGHBOUR word (a context-free rewrite of an
          ending, e.g. sito_stateful's end_fwd / end_rev, is a function of the letter too and stays inside).
          So the last glyph of a word is a function f of the last plain letter of its unit, the first glyph of
          the next word a function g of the first letter of the next unit, for the setting the pair is written in.
Branches  what the setting may change with, as the pairs that share f and g ("grouping"):
            text        one setting for the whole text (no state)
            page        one per page (theory: "jednou na stránku")
            line        one per line: the turn per line, from the page's setting or not (I123 page / pageline)
            page_place  the turn moves after every Voynich word and goes back to the page's setting at every
                        line start (sito_stateful fixed start, fingerprints I128): a pair at places k, k+1 of
                        any line of page p has the settings p0 + k*step and p0 + (k+1)*step, the same in every
                        line of the page, for EVERY step 0 to 67 and every angle of a step
          and the unit of plain text per Voynich word, as the language table it puts at the seam:
            letter      one letter or a group of 2 to 3 letters per word: end and start are adjacent letters of
                        the running text (letter bigrams, word spaces dropped)
            word        a whole plain word per Voynich word: last letter of a word -> first letter of the next
          Not covered: a turn after every plain LETTER with whole words or groups (the setting at the end of a
          word then hangs on the unseen length of the unit, so no two pairs share a setting).
Constraint  for one setting the joint of (end glyph, next start glyph) is the language's table pushed through f and
          g. Its lift for the cell (e, s), joint over the product of the shares, is the lift of two LETTER SETS
          (Y = f^-1(e), A = g^-1(s)) in the language, and Y and A carry the shares the setting gives e and s.
          Lmin(x, z) / Lmax(x, z) = the smallest / largest lift any letter sets with shares x and z have in the
          language (rows: every set of the commonest last letters enumerated, the rare rest (share delta) bounded
          by adding it to the row share; columns: fractional, a relaxation). Inside a group the manuscript lift
          must lie in [Lmin, Lmax] at the group's own shares; over the groups R = sum O / sum E with E = the
          count shuffling inside the group gives, and the family's bound is the E-weighted mean of Lmin (Lmax).
          A cell where the manuscript is below every lift the language can give (or above) cuts the family.
Cells     every (last glyph, next first glyph) with an expected count of at least MIN_EXPECTED, lift at most
          AVOID or at least ATTRACT under the grouping "text", chosen on the EVEN pages; the test runs on the ODD
          pages (no cell is picked and judged on the same words).
Verdict   per cell: bootstrap over the pages (DRAWS draws) of R - Bmin (avoided cells) and R - Bmax (attracted);
          the family is cut when for some cell the whole (1 - ALPHA / cells) interval is beyond the bound.
Null      the controls below; there is no null of the manuscript itself, the bound plays its part.
Control   for every language, unit and grouping, two texts in the skeleton of the odd pages (same pages, lines,
          places), the plain units of the language laid in order on the words:
            sound   a member of the family: per group a random f and g (every letter its glyph drawn from the
                    manuscript's shares of ends and starts); must NOT be cut, or the bound is wrong
            power   the same, then every start redrawn from the manuscript's start given the end before it
                    (even pages): a seam state of the manuscript's strength; must be cut, else the test is blind
                    for this language and a manuscript "not cut" says nothing ("slabé")
Merges    the manuscript in the alphabet of the wheel (canon_alphabet.to_wheel: ch -> e e, bench gallows ->
          gallows e e, t -> k, f -> p, runs of i -> i, sh kept); q at the start of a word taken off by default (the
          wheel has no q; --q keep shows the other reading); form B (hands 2 and 3) by default, --form A (hand 1)
          against its own seam, never the two mixed (MANUSCRIPT.md: the seam of A is weaker); the five cuts of the corpus
          (careful, loose, pieces, standing, bucket) over the layers noise and letters (the extra letter at the
          line start off). The language text: diacritics stripped, no other fold (a fold would merge letters,
          which narrows the maps instead of widening them).

Queue     `seam_constraints: --form A --rs merge --languages ofr` (lamac_queue.SCRIPTS; job seamc_<form>_q<q>_rs<rs>_
          <languages>_<cuts>), the verdicts and the controls as JSON in --checkpoint; rows in data/seam_constraints_jobs.txt.
          Reads data/corpus/tokens.tsv and period/, nothing else.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/seam_constraints.py > seam_constraints_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

import numpy as np
from scipy.stats import poisson

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import lamac  # noqa: E402
import canon_alphabet as canon  # noqa: E402
from language_model import Language  # noqa: E402

LANGUAGES = ("ofr", "latin", "frm", "italianmed", "castilian", "occitan", "mhg", "oldczech", "enhg", "me")
CUTS = ("careful", "loose", "pieces", "standing", "bucket")
UNITS = ("letter", "word")
GROUPINGS = ("text", "page", "line", "page_place")
FORMS = {"B": "23", "A": "1"}
GRID = 51
ROW_SHARE = 0.995
MAX_ROWS = 20
MIN_EXPECTED = 30
AVOID = 0.5
ATTRACT = 2.0
DRAWS = 2000
ALPHA = 0.05
CHUNK = 1 << 15
PLAIN_UNITS = 200000
SHARE_Z = 0.84
EXTREME_TOLERANCE = 0.03

Word = tuple[str, ...]


def main() -> None:
    args = parse_args()
    rng = random.Random(7)
    words = {lang: [w for w in Language(lang)._words() if w] for lang in args.languages}
    bounds = {(lang, unit): Bounds.of(seam_table(words[lang], unit), lang, unit) for lang in args.languages for unit in UNITS}
    print_bounds(bounds)

    extremes: dict = {}
    summary: dict = {}
    found: dict[str, dict[str, list[str]]] = {}
    passed: dict[str, bool] = {}
    for cut in args.cuts:
        even, odd = manuscript(cut, args.form, args.q, args.rs)
        cells = chosen_cells(even)
        print(f"\n########## form {args.form} (hands {FORMS[args.form]}), cut {cut}, q {args.q}, rs {args.rs}: {sum(len(p.pairs) for p in odd)} pairs on {len(odd)} odd pages, cells chosen on {len(even)} even pages")
        print_cells(cells, even)
        verdicts = {}
        for grouping in GROUPINGS:
            verdicts[grouping] = {key: judge(odd, cells, bound, grouping, np.random.default_rng(1)) for key, bound in bounds.items()}
        hold_extreme(verdicts, odd, cells, bounds, words, extremes, rng)
        print_manuscript(verdicts, cells)
        for grouping, by_key in verdicts.items():
            for key, v in by_key.items():
                summary.setdefault((grouping, *key), []).append(bool(v.cutting))
                found.setdefault(f"{grouping} {key[0]} {key[1]}", {})[cut] = [f"-{cells[k].end}>{cells[k].start}" for k in v.cutting]
        if cut == args.cuts[0] and not args.no_controls:
            passed.update(controls(odd, even, cells, bounds, rng, args.languages))
    print_summary(summary, args.cuts)
    if args.checkpoint:
        save(args.checkpoint, {"finished": True, "form": args.form, "q": args.q, "rs": args.rs, "cuts": args.cuts, "families": found, "controls": passed})


def save(path: Path, record: dict) -> None:
    """
    The finished verdicts onto the disk and into the store. Until 18 Oct 2026 only onto the disk: the runner
    acked by the local copy, collect-results found nothing in the store and left 28 result messages unacked.
    """
    data = json.dumps(record, indent=1).encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)
    lamac.push_checkpoint_bytes(path.stem, data, force=True)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--languages", nargs="+", default=list(LANGUAGES))
    p.add_argument("--cuts", nargs="+", default=list(CUTS))
    p.add_argument("--form", choices=tuple(FORMS), default="B", help="the form of the text, each against its own seam (MANUSCRIPT.md: A and B differ in the seam)")
    p.add_argument("--q", choices=("strip", "keep"), default="strip")
    p.add_argument("--rs", choices=("keep", "merge"), default="keep", help="merge: s read as r (RemoteFox: the twelfth place of the row and the hooks of ring 4 may be one letter, P51)")
    p.add_argument("--no-controls", action="store_true", help="skip the controls (they run on the first cut only)")
    p.add_argument("--checkpoint", type=Path, default=None, help="queue job: the verdicts as JSON with finished = true at the end")
    return p.parse_args()


def seam_table(words: list[str], unit: str) -> Counter:
    """(last letter, first letter of the next unit) over the running text, PLAIN_UNITS units at most."""
    if unit == "word":
        return Counter((a[-1], b[0]) for a, b in zip(words[:PLAIN_UNITS], words[1:PLAIN_UNITS + 1]))
    stream = "".join(words[:PLAIN_UNITS])
    return Counter(zip(stream, stream[1:]))


def print_bounds(bounds: dict[tuple[str, str], Bounds]) -> None:
    print("language tables: rows enumerated / letters, share of the rare rows bounded (delta); lift bounds at shares x = z = 0.2 and 0.4")
    for (lang, unit), b in bounds.items():
        print(f"   {lang:<11} {unit:<6} rows {b.rows_enumerated}/{b.letters}, delta {b.delta:.3f}; Lmin {b.lmin_at(0.2, 0.2):.2f} / {b.lmin_at(0.4, 0.4):.2f}, Lmax {b.lmax_at(0.2, 0.2):.2f} / {b.lmax_at(0.4, 0.4):.2f}")


def manuscript(cut: str, form: str = "B", q: str = "strip", rs: str = "keep") -> tuple[list[Page], list[Page]]:
    """The pages of a form (B: hands 2 and 3, A: hand 1) as lines of words in the wheel's alphabet, even and odd pages."""
    layers = ("noise", "letters", cut)
    pages: dict[str, Page] = {}
    for paragraph in corpus.paragraph_tokens(language=form, hands=FORMS[form]):
        for line in paragraph:
            words = [as_wheel(w, q, rs) for token in line for w in corpus.words_of(token, layers)]
            words = [w for w in words if w]
            if len(words) < 2:
                continue
            name = line[0].page
            pages.setdefault(name, Page(name, [])).add_line(words)
    ordered = [pages[name] for name in sorted(pages)]
    return ordered[0::2], ordered[1::2]


def as_wheel(word: Word, q: str, rs: str = "keep") -> Word:
    out = canon.to_wheel(word)
    if q == "strip" and out[:1] == ("q",):
        out = out[1:]
    if rs == "merge":
        out = tuple("r" if g == "s" else g for g in out)
    return out


def chosen_cells(pages: list[Page]) -> list[Cell]:
    """Cells far from independence under the grouping text, expected count at least MIN_EXPECTED."""
    pairs = [(e, s) for page in pages for _, _, e, s in page.pairs]
    joint = Counter(pairs)
    ends = Counter(e for e, _ in pairs)
    starts = Counter(s for _, s in pairs)
    n = len(pairs)
    cells = []
    for e, ne in ends.items():
        for s, ns in starts.items():
            expected = ne * ns / n
            if expected < MIN_EXPECTED:
                continue
            lift = joint[e, s] / expected
            if lift <= AVOID:
                cells.append(Cell(e, s, "avoid"))
            elif lift >= ATTRACT:
                cells.append(Cell(e, s, "attract"))
    return sorted(cells, key=lambda c: (c.kind, c.end, c.start))


def print_cells(cells: list[Cell], pages: list[Page]) -> None:
    pairs = [(e, s) for page in pages for _, _, e, s in page.pairs]
    joint, ends, starts, n = Counter(pairs), Counter(e for e, _ in pairs), Counter(s for _, s in pairs), len(pairs)
    shown = ", ".join(f"-{c.end}>{c.start} {joint[c.end, c.start] * n / (ends[c.end] * starts[c.start]):.2f}" for c in cells)
    print(f"   cells (even pages, lift): {len(cells)}: {shown}")


def judge(pages: list[Page], cells: list[Cell], bound: Bounds, grouping: str, rng: np.random.Generator) -> Verdict:
    """The bootstrap verdict of one family on the pages (see the module): which cells cut it."""
    o, e, lo, hi = page_sums(pages, cells, bound, grouping)
    draws = rng.integers(0, len(pages), size=(DRAWS, len(pages)))
    so, se, slo, shi = (x[draws].sum(axis=1) for x in (o, e, lo, hi))
    with np.errstate(invalid="ignore", divide="ignore"):
        r, bmin, bmax = so / se, slo / se, shi / se
        r0, bmin0, bmax0 = o.sum(0) / e.sum(0), lo.sum(0) / e.sum(0), hi.sum(0) / e.sum(0)
    q = ALPHA / max(1, len(cells))
    count, expected, low, high = o.sum(0), e.sum(0), lo.sum(0), hi.sum(0)
    cutting = []
    for k, cell in enumerate(cells):
        if not np.isfinite(r0[k]) or expected[k] < MIN_EXPECTED:
            continue
        if cell.kind == "avoid" and np.nanquantile(r[:, k] - bmin[:, k], 1 - q) < 0 and poisson.cdf(count[k], low[k]) < q:
            cutting.append(k)
        if cell.kind == "attract" and np.nanquantile(r[:, k] - bmax[:, k], q) > 0 and poisson.sf(count[k] - 1, high[k]) < q:
            cutting.append(k)
    return Verdict(r0, bmin0, bmax0, cutting)


def page_sums(pages: list[Page], cells: list[Cell], bound: Bounds, grouping: str) -> tuple[np.ndarray, ...]:
    """Per page and cell: observed count, expected inside the groups, and the expected weighted by Lmin and Lmax."""
    shape = (len(pages), len(cells))
    o, e, lo, hi = np.zeros(shape), np.zeros(shape), np.zeros(shape), np.zeros(shape)
    for p, page in enumerate(pages):
        for group in page.groups(grouping):
            n = len(group)
            ends = Counter(x for x, _ in group)
            starts = Counter(y for _, y in group)
            joint = Counter(group)
            for k, cell in enumerate(cells):
                ne, ns = ends[cell.end], starts[cell.start]
                if not ne or not ns:
                    continue
                expected = ne * ns / n
                o[p, k] += joint[cell.end, cell.start]
                e[p, k] += expected
                lo[p, k] += expected * bound.lmin_at(share_low(ne, n), share_low(ns, n))
                hi[p, k] += expected * bound.lmax_at(share_low(ne, n), share_low(ns, n))
    return o, e, lo, hi


def share_low(count: int, n: int) -> float:
    """
    The one-sided Wilson lower bound (z = SHARE_Z) of a group's share: Lmin and Lmax are monotone in the shares
    (Lmin grows, Lmax falls), and a share seen in a small group is the larger the more the group counts in E,
    so the bound is taken at a share the setting surely has, not at the one seen.
    """
    p = count / n
    z2 = SHARE_Z * SHARE_Z
    centre = p + z2 / (2 * n)
    spread = SHARE_Z * math.sqrt(p * (1 - p) / n + z2 / (4 * n * n))
    return max(0.0, (centre - spread) / (1 + z2 / n))


def hold_extreme(verdicts: dict[str, dict[tuple[str, str], Verdict]], pages: list[Page], cells: list[Cell], bounds: dict[tuple[str, str], Bounds], words: dict[str, list[str]], extremes: dict, rng: random.Random) -> None:
    """
    Every cell that cuts a family is tried on the family's own extreme: a text with one setting for all pages, whose
    letter sets for the cell come as close to the bound as the language allows at the manuscript's shares. A cell
    that cuts its own extreme says nothing about the manuscript and is dropped from the verdict (printed).
    """
    pairs = [(e, s) for page in pages for _, _, e, s in page.pairs]
    ends, starts, n = Counter(e for e, _ in pairs), Counter(s for _, s in pairs), len(pairs)
    for grouping, by_key in verdicts.items():
        for (lang, unit), v in by_key.items():
            kept = []
            for k in v.cutting:
                cell = cells[k]
                x, z = round(ends[cell.end] / n, 2), round(starts[cell.start] / n, 2)
                key = (lang, unit, cell.kind, x, z)
                if key not in extremes:
                    extremes[key] = bounds[lang, unit].extreme_sets(x, z, cell.kind)
                letters_y, letters_a, lift = extremes[key]
                text = extreme_member(pages, words[lang], unit, cell, letters_y, letters_a, ends, starts, rng)
                own = judge(text, [cell], bounds[lang, unit], grouping, np.random.default_rng(4))
                if own.cutting:
                    v.dropped.append((k, own.r[0]))
                else:
                    v.held.append((k, own.r[0], lift))
                    kept.append(k)
            v.cutting = kept


def extreme_member(pages: list[Page], words: list[str], unit: str, cell: Cell, letters_y: set[str], letters_a: set[str], ends: Counter, starts: Counter, rng: random.Random) -> list[Page]:
    """One setting for the whole text: the letters of Y end in the cell's glyph, of A start with its glyph."""
    other_ends = [(g, c) for g, c in ends.items() if g != cell.end]
    other_starts = [(g, c) for g, c in starts.items() if g != cell.start]
    f: dict[str, str] = {}
    g: dict[str, str] = {}

    def end_of(letter: str) -> str:
        if letter not in f:
            f[letter] = cell.end if letter in letters_y else rng.choices(*zip(*other_ends))[0]
        return f[letter]

    def start_of(letter: str) -> str:
        if letter not in g:
            g[letter] = cell.start if letter in letters_a else rng.choices(*zip(*other_starts))[0]
        return g[letter]

    units = plain_units(words, unit, rng)
    at = rng.randrange(len(units) // 2)
    out = []
    for page in pages:
        new = Page(page.name, [])
        for line in page.lines:
            plain = units[at:at + len(line)]
            at = (at + len(line)) % (len(units) - 50)
            new.add_line([(start_of(u[0]), end_of(u[-1])) for u in plain])
        out.append(new)
    return out


def print_manuscript(verdicts: dict[str, dict[tuple[str, str], Verdict]], cells: list[Cell]) -> None:
    print("   manuscript (odd pages): family = language x unit x grouping; CUT by the cells listed (R against the bound),")
    print("   each cell tried on the family's own extreme first (ext R = the extreme member's R, must stay inside the bound)")
    for grouping, by_key in verdicts.items():
        for (lang, unit), v in by_key.items():
            print(f"      {grouping:<10} {lang:<11} {unit:<6} {'CUT ' if v.cutting else 'open'} {v.describe(cells)}")


def print_summary(summary: dict, cuts: list[str]) -> None:
    print(f"\n########## summary: in how many of the {len(cuts)} cuts ({', '.join(cuts)}) the family is CUT")
    for grouping in GROUPINGS:
        for unit in UNITS:
            row = [(lang, sum(flags)) for (g, lang, u), flags in summary.items() if g == grouping and u == unit]
            print(f"   {grouping:<10} {unit:<6} " + "  ".join(f"{lang} {k}/{len(cuts)}" for lang, k in row))


def controls(odd: list[Page], even: list[Page], cells: list[Cell], bounds: dict[tuple[str, str], Bounds], rng: random.Random, languages: list[str]) -> dict[str, bool]:
    """Sound (a family member, must stay open) and power (a seam state, must be cut), per language, unit, grouping."""
    passed = {}
    end_share = Counter(e for page in even for _, _, e, _ in page.pairs)
    start_share = Counter(s for page in even for _, _, _, s in page.pairs)
    after: dict[str, Counter] = {}
    for page in even:
        for _, _, e, s in page.pairs:
            after.setdefault(e, Counter())[s] += 1
    print("\n   controls on the skeleton of the odd pages: sound must stay open, power must be CUT")
    for lang in languages:
        words = [w for w in Language(lang)._words() if w]
        for unit in UNITS:
            for grouping in GROUPINGS:
                sound = member(odd, words, unit, grouping, end_share, start_share, rng)
                power = seam_state(sound, after, rng)
                vs = judge(sound, cells, bounds[lang, unit], grouping, np.random.default_rng(2))
                vp = judge(power, cells, bounds[lang, unit], grouping, np.random.default_rng(3))
                ok = not vs.cutting and bool(vp.cutting)
                passed[f"{grouping} {lang} {unit}"] = ok
                why = "; ".join(f"-{cells[k].end}>{cells[k].start} R {vs.r[k]:.2f} bound {vs.bmin[k] if cells[k].kind == 'avoid' else vs.bmax[k]:.2f}" for k in vs.cutting)
                print(f"      {grouping:<10} {lang:<11} {unit:<6} sound {'CUT (bound wrong: ' + why + ')' if vs.cutting else 'open'}, power {'CUT' if vp.cutting else 'open (blind)'} -> {'passed' if ok else 'FAILED'}")
    return passed


def member(pages: list[Page], words: list[str], unit: str, grouping: str, end_share: Counter, start_share: Counter, rng: random.Random) -> list[Page]:
    """A text of the family in the skeleton of the pages: plain units in order, f and g drawn anew for every group."""
    units = plain_units(words, unit, rng)
    at = rng.randrange(len(units) // 2)
    ends, end_w = zip(*end_share.items())
    starts, start_w = zip(*start_share.items())
    maps: dict = {}

    def glyph(table: dict, letter: str, choices: tuple, weights: tuple) -> str:
        if letter not in table:
            table[letter] = rng.choices(choices, weights)[0]
        return table[letter]

    out = []
    for page in pages:
        new = Page(page.name, [])
        for li, line in enumerate(page.lines):
            plain = units[at:at + len(line)]
            at = (at + len(line)) % (len(units) - 50)
            row = []
            for k in range(len(line)):
                f = maps.setdefault(("f", group_key(grouping, page.name, li, k)), {})
                g = maps.setdefault(("g", group_key(grouping, page.name, li, k - 1)), {})
                row.append((glyph(g, plain[k][0], starts, start_w), glyph(f, plain[k][-1], ends, end_w)))
            new.add_line([tuple(x) for x in row])
        out.append(new)
    return out


def plain_units(words: list[str], unit: str, rng: random.Random) -> list[str]:
    if unit == "word":
        return words[:PLAIN_UNITS]
    stream, out, at = "".join(words[:PLAIN_UNITS]), [], 0
    while at < len(stream) - 3:
        size = rng.choice((1, 2, 3))
        out.append(stream[at:at + size])
        at += size
    return out


def seam_state(pages: list[Page], after: dict[str, Counter], rng: random.Random) -> list[Page]:
    """Every start but the first of a line redrawn from the manuscript's starts after the end before it."""
    out = []
    for page in pages:
        new = Page(page.name, [])
        for line in page.lines:
            row = [line[0]]
            for word in line[1:]:
                table = after.get(row[-1][-1])
                start = rng.choices(list(table), list(table.values()))[0] if table else word[0]
                row.append((start, word[-1]))
            new.add_line(row)
        out.append(new)
    return out


def group_key(grouping: str, page: str, line: int, place: int) -> tuple:
    """The setting a word is written in under the grouping (place = the place of the END word of its pair)."""
    if grouping == "text":
        return ()
    if grouping == "page":
        return (page,)
    if grouping == "line":
        return (page, line)
    return (page, place)


@dataclass
class Cell:
    end: str
    start: str
    kind: str


@dataclass
class Page:
    """
    One page: its lines of words and the seam pairs (line, place of the first word, its last glyph, the next
    word's first glyph).
    """

    name: str
    lines: list[list[Word]]

    def __post_init__(self) -> None:
        self.pairs: list[tuple[int, int, str, str]] = []

    def add_line(self, words: list[Word]) -> None:
        li = len(self.lines)
        self.lines.append(words)
        self.pairs.extend((li, k, a[-1], b[0]) for k, (a, b) in enumerate(zip(words, words[1:])))

    def groups(self, grouping: str) -> list[list[tuple[str, str]]]:
        found: dict[tuple, list[tuple[str, str]]] = {}
        for li, k, e, s in self.pairs:
            found.setdefault(group_key(grouping, self.name, li, k), []).append((e, s))
        return list(found.values())


@dataclass
class Verdict:
    r: np.ndarray
    bmin: np.ndarray
    bmax: np.ndarray
    cutting: list[int]

    def __post_init__(self) -> None:
        self.held: list[tuple[int, float, float]] = []
        self.dropped: list[tuple[int, float]] = []

    def describe(self, cells: list[Cell]) -> str:
        shown = []
        for k, ext, _ in self.held:
            c = cells[k]
            bound = self.bmin[k] if c.kind == "avoid" else self.bmax[k]
            shown.append(f"-{c.end}>{c.start} R {self.r[k]:.2f} {'<' if c.kind == 'avoid' else '>'} {bound:.2f} (ext R {ext:.2f})")
        if self.dropped:
            shown.append("dropped, cut their own extreme: " + ", ".join(f"-{cells[k].end}>{cells[k].start} (ext R {ext:.2f})" for k, ext in self.dropped))
        return "; ".join(shown)


@dataclass
class Bounds:
    """Lmin and Lmax of a language's seam table on a grid of the shares x (end set) and z (start set)."""

    language: str
    unit: str
    letters: int
    rows_enumerated: int
    delta: float
    lmin: np.ndarray
    lmax: np.ndarray
    rows: list[str]
    cols: list[str]
    b: np.ndarray

    @classmethod
    def of(cls, table: Counter, language: str, unit: str) -> Bounds:
        rows = sorted({a for a, _ in table})
        cols = sorted({b for _, b in table})
        b = np.array([[table[a, c] for c in cols] for a in rows], dtype=float)
        b /= b.sum()
        r, c = b.sum(1), b.sum(0)
        order = np.argsort(-r)
        kept, cum = [], 0.0
        for i in order:
            if len(kept) >= MAX_ROWS or cum >= ROW_SHARE:
                break
            kept.append(i)
            cum += r[i]
        delta = 1.0 - cum
        lmin, lmax = row_set_bounds(b[kept], r[kept], c, delta)
        return cls(language, unit, len(rows), len(kept), delta, lmin, lmax, [rows[i] for i in kept], cols, b[kept])

    def extreme_sets(self, x: float, z: float, kind: str) -> tuple[set[str], set[str], float]:
        """
        Whole letter sets Y (last letters) and A (first letters) with shares near x and z whose lift is the least
        (avoid) or the largest (attract) of all sets of the kept rows, A filled greedily by the joint per share.
        """
        r, c = self.b.sum(1), self.b.sum(0)
        k = len(r)
        best = (math.inf if kind == "avoid" else -math.inf, 0, None)
        bits = (np.arange(1 << k)[:, None] >> np.arange(k)) & 1
        for start in range(1, 1 << k, CHUNK):
            masks = bits[start:start + CHUNK].astype(float)
            mass = masks @ r
            near = np.abs(mass - x) <= EXTREME_TOLERANCE
            if not near.any():
                continue
            joint = masks[near] @ self.b
            with np.errstate(divide="ignore", invalid="ignore"):
                ratio = np.where(c > 0, joint / c, 0.0)
            order = np.argsort(ratio if kind == "avoid" else -ratio, axis=1)
            cum_c = np.cumsum(c[order], axis=1)
            cum_j = np.cumsum(np.take_along_axis(joint, order, axis=1), axis=1)
            idx = np.clip((cum_c < z * c.sum()).sum(axis=1), 0, len(c) - 1)
            rows = np.arange(len(joint))
            lift = cum_j[rows, idx] * self.b.sum() / (mass[near] * cum_c[rows, idx])
            i = int(np.argmin(lift) if kind == "avoid" else np.argmax(lift))
            if (kind == "avoid" and lift[i] < best[0]) or (kind == "attract" and lift[i] > best[0]):
                best = (float(lift[i]), start + int(np.flatnonzero(near)[i]), order[i, : idx[i] + 1])
        lift, mask, cols = best
        letters_y = {self.rows[j] for j in range(k) if mask >> j & 1}
        return letters_y, {self.cols[j] for j in cols}, lift

    def lmin_at(self, x: float, z: float) -> float:
        return float(self.lmin[grid_index(x), grid_floor(z)])

    def lmax_at(self, x: float, z: float) -> float:
        return float(self.lmax[grid_index(x), grid_floor(z)])


def grid_index(share: float) -> int:
    return min(GRID - 1, max(0, round(share * (GRID - 1))))


def grid_floor(share: float) -> int:
    """The grid share at or below: Lmin grows and Lmax falls with the column share, so both stay bounds there."""
    return min(GRID - 1, max(0, math.floor(share * (GRID - 1) + 1e-9)))


def row_set_bounds(b: np.ndarray, r: np.ndarray, c: np.ndarray, delta: float) -> tuple[np.ndarray, np.ndarray]:
    """
    Lmin, Lmax on the grid: every set of the kept rows, the columns filled fractionally (cheapest or dearest joint
    per column share first). A set with share m serves the grid shares x in [m, m + delta] (the rare rows may join
    it), widened by half a grid step; the lift is divided by m + delta for Lmin and by m with delta added to the
    joint for Lmax, so both stay bounds.
    """
    k = len(r)
    zs = np.linspace(0, 1, GRID)
    half = 0.5 / (GRID - 1)
    lmin = np.full((GRID, GRID), np.inf)
    lmax = np.zeros((GRID, GRID))
    bits = (np.arange(1 << k)[:, None] >> np.arange(k)) & 1
    for start in range(1, 1 << k, CHUNK):
        masks = bits[start:start + CHUNK].astype(float)
        mass = masks @ r
        joint = masks @ b
        low = fill(joint, c, zs, ascending=True)
        high = fill(joint, c, zs, ascending=False)
        with np.errstate(divide="ignore", invalid="ignore"):
            lift_low = low / ((mass[:, None] + delta) * zs[None, :])
            lift_high = (high + delta) / (mass[:, None] * zs[None, :])
        x_from = np.clip(np.ceil((mass - half) * (GRID - 1)), 0, GRID - 1).astype(int)
        x_to = np.clip(np.floor((mass + delta + half) * (GRID - 1)), 0, GRID - 1).astype(int)
        for xi in range(GRID):
            inside = (x_from <= xi) & (x_to >= xi)
            if inside.any():
                lmin[xi] = np.minimum(lmin[xi], np.nanmin(lift_low[inside], axis=0))
                lmax[xi] = np.maximum(lmax[xi], np.nanmax(lift_high[inside], axis=0))
    lmin[~np.isfinite(lmin)] = 0.0
    lmin[:, 0] = 0.0
    lmax[:, 0] = np.inf
    lmax[lmax == 0] = np.inf
    return lmin, lmax


def fill(joint: np.ndarray, c: np.ndarray, zs: np.ndarray, ascending: bool) -> np.ndarray:
    """The least (most) joint a fractional set of columns with share z can have, per mask and grid share z."""
    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = np.where(c > 0, joint / c, 0.0)
    order = np.argsort(ratio if ascending else -ratio, axis=1)
    cum_c = np.concatenate([np.zeros((len(joint), 1)), np.cumsum(c[order], axis=1)], axis=1)
    cum_j = np.concatenate([np.zeros((len(joint), 1)), np.cumsum(np.take_along_axis(joint, order, axis=1), axis=1)], axis=1)
    out = np.empty((len(joint), len(zs)))
    for zi, z in enumerate(zs):
        idx = np.clip((cum_c < z).sum(axis=1), 1, cum_c.shape[1] - 1)
        rows = np.arange(len(joint))
        c0, c1 = cum_c[rows, idx - 1], cum_c[rows, idx]
        j0, j1 = cum_j[rows, idx - 1], cum_j[rows, idx]
        t = np.where(c1 > c0, (z - c0) / np.where(c1 > c0, c1 - c0, 1), 0)
        out[:, zi] = j0 + np.clip(t, 0, 1) * (j1 - j0)
    return out


if __name__ == "__main__":
    main()
