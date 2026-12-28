"""
Rules that readers saw by eye and nobody counted: docs/FACTS.md rows P5 and P8, docs/pozorovani/SOUHRN.md
("seen by one reader"), section 8 of the three grammars in docs/gramatika/, and two debts from TODO.md.
(RemoteFox, 2 Oct 2026)

Raw EVA, paragraph text, hands 1, 2 and 3 apart. A rule "X never stands at Y" is always printed with the
number of X that would stand at Y if the same occurrences fell on random places of their own pages.

markers       no line marker (y, d, s) in front of a first word on q: first words read as letter + base by the
              beginning of the base; what the count on q would be at the rate of the other beginnings.
positions     the positional rules (daiin and saiin do not open a paragraph, l- neither, bare aiin, dy, oly do
              not open a line, am only at the line end, s only before a or o, and four more from the grammars):
              count at the place, count expected at random places of the page, and the same given the known
              facts (gallows open paragraphs, line-final shapes, the seam after -s).
family        -edy as -ed + a swappable end: what follows ed, od, eod; whether the stems in front of -edal,
              -edar, -edaiin are the stems of -edy; where in the line and on which pages they stand.
formulas      "daiin shey" and "y cheeo l + k/t" as line openers, repeated line-final triples: real against
              words shuffled inside the page among places of the same kind, and against line tails swapped
              among lines whose first word ends in the same glyph (keeps the seam).
conjunction   "X s Y": are the words around a free s alike (ending, core, first glyph) more often than the
              words around any other place of the page; other frequent words as pivots; a planted conjunction;
              real conjunctions in period texts.
strokes       dain / daiin / daiiin as a counter: where each stands in the line and the paragraph against
              stroke counts permuted among the d-words of the page; planted "first dain, then daiin".
lists         lines where five words share the first glyph (four the first two glyphs) against the page
              shuffle; a planted list line; period texts.
echo          debt 1: the same ending on neighbours. The measure of endings.py against the split endings of
              word_parts, with and without identical words (the same stem and the same ending is the same word), against five controls from "nothing held" to
              "page, place in the line and seam held".
habit         debt 2: one stroke (ain) against two (aiin) by hand, section, sheet and page; the other habits
              of the hand on the same groups; where the choice agrees (line, paragraph, page, sheet).
leftovers     the smaller questions: order of line beginnings in a paragraph, what follows -s, qokain, ol,
              qol and the a-forms and e-forms of qo-words, k against t by page, y + gallows as o + gallows,
              the last zodiac page of hand 4, labels rhyming with the next line, p/f as k/t of the first line,
              gallows lines inside a paragraph, couplets of line openers, neighbours of label words, and the
              line-initial letter in parallel passages.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/todo_rules.py
"""

from __future__ import annotations

import re
import math
import random
import endings
import parallels
import numpy as np
from pathlib import Path
from lines import GLYPHS
from itertools import groupby
from word_parts import parts
from label_pages import read
from functools import lru_cache
from lm_gain import read_text
from collections import Counter
from dataclasses import replace
from dataclasses import dataclass
from itertools import combinations
from collections import defaultdict
from grammar_tests2 import languages
from grammar_tests2 import paragraph_starts

HANDS = ("1", "2", "3")
MARKS = ("y", "d", "s")
HIGH = ("k", "t", "p", "f")
RUNS = 200
ECHO_RUNS = 30
SAMPLE = 20_000
ENDS = ("y", "aiin", "ain", "al", "ar", "ol", "or", "am", "")
CONJUNCTIONS = {
    "latin": ("et",), "italian": ("e", "et"), "castilian": ("e", "et", "y"), "occitan": ("e", "et"), "oldczech": ("a", "i"),
    "enhg": ("und", "vnd", "vnnd", "unnd"), "mhg": ("und", "unde", "vnd", "unt"), "me": ("and", "ant"), "mdu": ("ende", "en"),
    "portuguese": ("e",), "catalan": ("e", "i"), "venetian": ("e", "et"), "hungarian": ("es", "s"), "croatian": ("i", "a"), "aragonese": ("e", "et"),
}


@dataclass
class Row:
    page: str
    hand: str
    section: str
    sheet: str
    locus: str
    words: list[str]
    opens: bool
    paragraph: int
    number: int
    closes: bool = False


def main() -> None:
    pages = read()
    rows = load(pages)
    texts = period()
    markers(rows)
    positions(rows)
    family(rows)
    formulas(rows)
    conjunction(rows, pages, texts)
    strokes(rows)
    lists(rows, texts)
    echo(rows, texts)
    habit(rows)
    leftovers(rows, pages)


def load(pages: dict) -> list[Row]:
    starts = paragraph_starts()
    rows: list[Row] = []
    paragraph = 0
    for page in pages.values():
        for line in page.lines:
            if not line.kind.startswith("P") or not line.words:
                continue
            opens = line.locus in starts
            fresh = opens or not rows or rows[-1].page != page.name
            paragraph += fresh
            rows.append(Row(page.name, page.hand, page.section, page.sheet, line.locus, ["".join(w) for w in line.words], opens, paragraph, 0 if fresh else rows[-1].number + 1))
    for row, after in zip(rows, rows[1:] + [None]):
        row.closes = after is None or after.paragraph != row.paragraph
    return rows


def period() -> dict[str, list[str]]:
    out = {}
    for group in CONJUNCTIONS:
        for path in sorted(Path("period").glob(f"{group}_*.txt")):
            if path.stat().st_size < 6 * SAMPLE:
                continue
            words = read_text(path.stem)
            if len(words) >= SAMPLE:
                out[path.stem] = words[:SAMPLE]
                break
    return out


@lru_cache(maxsize=None)
def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


@lru_cache(maxsize=None)
def cut(word: str) -> tuple[str, str, str]:
    return parts(glyphs(word))


def place(row: Row, i: int) -> int:
    return 0 if i == 0 else 2 if i == len(row.words) - 1 else 1


def of(rows: list[Row], hand: str, section: str = "") -> list[Row]:
    return [row for row in rows if row.hand == hand and (not section or row.section == section)]


def mixed(rows: list[Row], rng: random.Random, kinds: bool = True) -> list[Row]:
    """
    Words shuffled inside a page: among places of the same kind (first, inner, last word of a line), or among
    all places.
    """
    out = [replace(row, words=list(row.words)) for row in rows]
    by_page = defaultdict(list)
    for row in out:
        by_page[row.page].append(row)
    for group in by_page.values():
        for kind in (0, 1, 2) if kinds else (None,):
            cells = [(row, i) for row in group for i in range(len(row.words)) if kind is None or place(row, i) == kind]
            words = [row.words[i] for row, i in cells]
            rng.shuffle(words)
            for (row, i), word in zip(cells, words):
                row.words[i] = word
    return out


def tails(rows: list[Row], rng: random.Random, paged: bool = False) -> list[Row]:
    """
    Everything after the first word swapped among lines whose first word ends in the same glyph (of the whole
    text, or of the same page).
    """
    out = [replace(row, words=list(row.words)) for row in rows]
    groups = defaultdict(list)
    for row in out:
        groups[row.words[0][-1], row.page if paged else ""].append(row)
    for group in groups.values():
        rest = [row.words[1:] for row in group]
        rng.shuffle(rest)
        for row, tail in zip(group, rest):
            row.words = row.words[:1] + tail
    return out


def against(real: float, runs: list[float]) -> str:
    mean, sd = float(np.mean(runs)), float(np.std(runs))
    return f"{real:g} ({mean:.1f} ± {sd:.1f}; z {(real - mean) / max(sd, 1e-9):+.1f}; as high in {sum(r >= real for r in runs)}/{len(runs)})"


def placement(rows: list[Row], x, y, domain=None, runs: int = 2000) -> tuple[int, int, float, float, float]:
    """
    X at Y: count of X, count at Y, the count expected when the X of a page fall on random places of that
    page, and the share of such draws at or below / at or above the real count.
    """
    cells = defaultdict(lambda: [0, 0, 0, 0])
    for row in rows:
        for i in range(len(row.words)):
            if domain and not domain(row, i):
                continue
            cell = cells[row.page]
            at, found = bool(y(row, i)), bool(x(row, i))
            cell[0] += 1
            cell[1] += at
            cell[2] += found
            cell[3] += at and found
    used = [c for c in cells.values() if c[2]]
    total, hits = sum(c[2] for c in used), sum(c[3] for c in used)
    expected = sum(c[2] * c[1] / c[0] for c in used)
    rng = np.random.default_rng(5)
    draws = sum((rng.hypergeometric(c[1], c[0] - c[1], c[2], size=runs) for c in used), np.zeros(runs))
    return total, hits, expected, float((draws <= hits).mean()), float((draws >= hits).mean())


def markers(rows: list[Row]) -> None:
    inside = Counter(w for row in rows for w in row.words[1:])
    print("  1. markers: first words of lines read as letter (y, d, s) + base, by the first glyph of the base")
    for hand in HANDS:
        table = defaultdict(lambda: [0, 0])
        raw = Counter()
        for row in of(rows, hand):
            word = glyphs(row.words[0])
            base = "".join(word[1:])
            marked = len(word) > 2 and word[0] in MARKS and inside[base] >= 3 and inside[base] > inside[row.words[0]]
            table[word[1] if marked else word[0]][marked] += 1
            if len(word) > 1 and word[1] == "q":
                raw[word[0]] += 1
        others = [v for k, v in table.items() if k != "q"]
        rate = sum(v[1] for v in others) / sum(v[0] + v[1] for v in others)
        plain = table["q"][0]
        cells = "  ".join(f"{g} {table[g][1]}/{sum(table[g])}" for g in ("ch", "sh", "k", "t", "o", "a", "l", "d"))
        low = table["t"][1] / sum(table["t"])
        print(f"     hand {hand}: lines starting on q {plain}, with a marker in front {table['q'][1]}; rate of the other beginnings {rate:.2f} -> expected {plain * rate / (1 - rate):.0f}, chance of none {(1 - rate) ** (plain / (1 - rate)):.0e}; at the lowest rate (bases on t, {low:.2f}) expected {plain * low / (1 - low):.0f}, chance of none {(1 - low) ** (plain / (1 - low)):.0e}; marked/all: {cells}")
        inner = lambda row, i: "q" in row.words[i][1:]
        n, k, expected, low, _ = placement(of(rows, hand), inner, lambda row, i: i == 0)
        share = sum(row.words[0][0] == "q" for row in of(rows, hand)) / len(of(rows, hand))
        within = sum(w[0] == "q" for row in of(rows, hand) for w in row.words[1:]) / sum(len(row.words) - 1 for row in of(rows, hand))
        print(f"        any glyph in front of q in a first word: {dict(raw)}; words with q not first: {n}, of them first in a line {k} (random places {expected:.1f}, p {low:.3f}); q-words among first words {share:.1%}, inside lines {within:.1%}")
        opening = [row.words[0] for row in of(rows, hand) if row.opens]
        print(f"        paragraph openers: {len(opening)}, on q {sum(w[0] == 'q' for w in opening)}, gallows + q {sum(len(w) > 1 and w[0] in HIGH and w[1] == 'q' for w in opening)}")


def positions(rows: list[Row]) -> None:
    first = lambda row, i: i == 0
    last = lambda row, i: i == len(row.words) - 1
    opener = lambda row, i: i == 0 and row.opens
    follows = lambda row, i: i + 1 < len(row.words)
    inner = lambda row, i: i < len(row.words) - 1 or len(row.words) == 1
    named = lambda *names: lambda row, i: row.words[i] in names
    rules = [
        ("daiin, saiin, sain never open a paragraph", "never", named("daiin", "saiin", "sain"), opener, None),
        ("l + consonant never opens a paragraph", "never", lambda row, i: re.match("l[^aoeyi]", row.words[i]), opener, None),
        ("l + consonant opens a line", "never", lambda row, i: re.match("l[^aoeyi]", row.words[i]), first, None),
        ("bare aiin, ain never open a line", "never", named("aiin", "ain"), first, None),
        ("dy never opens a line", "never", named("dy"), first, None),
        ("dy, given it is not last", "never", named("dy"), first, inner),
        ("oly never opens a line", "never", named("oly"), first, None),
        ("oly, given it is not last", "never", named("oly"), first, inner),
        ("words of one or two glyphs open a line", "never", lambda row, i: len(glyphs(row.words[i])) <= 2, first, None),
        ("am only at the line end", "only", named("am"), last, None),
        ("s only before a word on a or o", "only", named("s"), lambda row, i: row.words[i + 1][0] in "ao", follows),
        ("qo never ends a line", "never", named("qo"), last, None),
        ("s never before a word on q", "never", named("s"), lambda row, i: row.words[i + 1][0] == "q", follows),
        ("ckh- never opens a line", "never", lambda row, i: row.words[i].startswith("ckh"), first, None),
        ("cth- opens a line", "never", lambda row, i: row.words[i].startswith("cth"), first, None),
        ("ch- opens a line", "never", lambda row, i: row.words[i].startswith("ch"), first, None),
        ("sh- opens a line", "never", lambda row, i: row.words[i].startswith("sh"), first, None),
        ("-ain/-aiin + y only at the line end", "only", lambda row, i: re.search("ai+ny$", row.words[i]), last, None),
        ("daiin, saiin, dain, sain open a line", "only", named("daiin", "saiin", "dain", "sain"), first, None),
    ]
    print("\n  2-3. positions: X at the place / all X; expected at random places of the page; share of random draws at or below (never) or at or above (only)")
    for name, sense, x, y, domain in rules:
        cells = []
        for hand in HANDS:
            n, k, expected, low, high = placement(of(rows, hand), x, y, domain)
            cells.append(f"hand {hand}: {k}/{n}, random {expected:.1f}, p {low if sense == 'never' else high:.3f}")
        print(f"     {name:<42}" + "   ".join(cells))

    print("     given the known facts:")
    for hand in HANDS:
        mine = of(rows, hand)
        opening = [row.words[0] for row in mine if row.opens]
        plain = [w for w in opening if w[0] not in HIGH]
        later = [row.words[0] for row in mine if not row.opens]
        share = sum(w in ("daiin", "saiin", "sain") for w in later) / len(later)
        liquid = sum(bool(re.match("l[^aoeyi]", w)) for w in later) / len(later)
        under = [w for w in opening if w[0] in HIGH and w[1:] in ("daiin", "saiin", "sain", "dain", "aiin", "ain")]
        liquids = [w for w in opening if re.match("[ptkf]o?l[^aoeyi]", w)]
        print(f"       hand {hand}: paragraph openers {len(opening)}, without a gallows in front {len(plain)}; daiin/saiin/sain are {share:.1%} of other line openers -> expected {len(plain) * share:.1f}; l + consonant {liquid:.1%} -> expected {len(plain) * liquid:.1f}; gallows + (d/s)aiin: {under}; gallows + (o)l + consonant: {len(liquids)} ({', '.join(liquids[:6])}); openers dain {opening.count('dain')}")
        starts = [row.words[0] for row in mine]
        within = [w for row in mine for w in row.words[1:]]
        vowel = [w for w in within if w[0] == "a"]
        bare = sum(w in ("aiin", "ain") for w in vowel) / len(vowel)
        on_a = sum(w[0] == "a" for w in starts)
        print(f"                line openers on a: {on_a} of {len(starts)} ({on_a / len(starts):.1%}; inside lines {len(vowel) / len(within):.1%}); aiin/ain are {bare:.0%} of inner a-words -> expected bare aiin among openers on a {on_a * bare:.1f}")
        ending = [(w, i == len(row.words) - 1) for row in mine for i, w in enumerate(row.words) if w.endswith("am") and len(glyphs(w)) > 2]
        final = sum(e for _, e in ending) / len(ending)
        alone = [(i == len(row.words) - 1) for row in mine for i, w in enumerate(row.words) if w == "am"]
        print(f"                other words on -am: {final:.0%} of {len(ending)} at the line end -> of {len(alone)} free am expected inside {len(alone) * (1 - final):.1f}, found {len(alone) - sum(alone)}")
        after = [row.words[i + 1][0] in "ao" for row in mine for i, w in enumerate(row.words[:-1]) if w.endswith("s") and len(w) > 1]
        free = [row.words[i + 1][0] in "ao" for row in mine for i, w in enumerate(row.words[:-1]) if w == "s"]
        anywhere = [w[0] in "ao" for row in mine for w in row.words[1:]]
        queue = [row.words[i + 1][0] == "q" for row in mine for i, w in enumerate(row.words[:-1]) if w.endswith("s") and len(w) > 1]
        print(f"                after other words on -s the next word starts with q in {np.mean(queue):.1%} of {len(queue)} (any inner word {np.mean([w[0] == 'q' for row in mine for w in row.words[1:]]):.1%}) -> of {len(free)} free s expected before q {len(free) * np.mean(queue):.1f}")
        print(f"                after other words on -s the next word starts with a or o in {np.mean(after):.0%} of {len(after)} (any inner word {np.mean(anywhere):.0%}) -> of {len(free)} free s expected {len(free) * np.mean(after):.1f}, found {sum(free)}; exceptions: {Counter(row.words[i + 1][0] for row in mine for i, w in enumerate(row.words[:-1]) if w == 's' and row.words[i + 1][0] not in 'ao').most_common(6)}")


def family(rows: list[Row]) -> None:
    print("\n  4. family: -edy as -ed + a swappable end")
    shape = {name: re.compile(f"(.*){name}({'|'.join(ENDS)})$") for name in ("ed", "od")}
    plain = re.compile(f"(.*[^d])({'|'.join(ENDS[:-1])})$")
    for hand in HANDS:
        mine = of(rows, hand)
        table = {name: Counter() for name in ("ed", "od", "eod", "other")}
        stems = defaultdict(Counter)
        where = defaultdict(Counter)
        spot = defaultdict(Counter)
        for row in mine:
            for i, word in enumerate(row.words):
                group = None
                for name in ("ed", "od"):
                    found = shape[name].fullmatch(word)
                    if found:
                        stem, end = found.groups()
                        table["eod" if name == "od" and stem.endswith("e") else name][end] += 1
                        group = f"{name}-y" if end == "y" else f"{name}-other" if end else None
                        if group:
                            stems[group][stem] += 1
                if group is None:
                    found = plain.fullmatch(word)
                    if found:
                        table["other"][found.group(2)] += 1
                        group = "plain-y" if found.group(2) == "y" else "plain-other"
                        stems[group][found.group(1)] += 1
                if group:
                    where[group][row.page] += 1
                    spot[group][place(row, i)] += 1
        print(f"     hand {hand}: what follows (tokens; '-' = nothing)")
        for name in ("ed", "od", "eod", "other"):
            total = sum(table[name].values())
            if total:
                print(f"        after {name:<6}{total:>6}   " + "  ".join(f"{e or '-'} {table[name][e]} ({table[name][e] / total:.0%})" for e in ENDS if table[name][e]))
        if sum(stems["ed-other"].values()) < 30:
            continue
        rng = random.Random(3)
        size = sum(stems["ed-other"].values())
        pool = [s for s, n in stems["ed-y"].items() for _ in range(n)]
        ceiling = []
        for _ in range(RUNS):
            rng.shuffle(pool)
            ceiling.append(cosine(Counter(pool[:size]), Counter(pool[size:])))
        covered = sum(n for s, n in stems["ed-other"].items() if s in stems["ed-y"]) / size
        print(f"        stems in front: -ed + other end ({size} tokens, {len(stems['ed-other'])} stems) against -edy: cosine {cosine(stems['ed-other'], stems['ed-y']):.2f} (a random {size} of the -edy tokens against the rest {np.mean(ceiling):.2f} ± {np.std(ceiling):.2f}); tokens whose stem also takes -edy {covered:.0%}")
        print(f"        for scale: stems of plain X + al/ar/aiin/ol/or/am against -edy {cosine(stems['plain-other'], stems['ed-y']):.2f}; -od + other end against -ed + other end {cosine(stems['od-other'], stems['ed-other']):.2f}; -od + other end against -edy {cosine(stems['od-other'], stems['ed-y']):.2f}; top stems of -ed + other: {stems['ed-other'].most_common(8)}")
        print("        place in the line (first / inner / last): " + "; ".join(f"{g} {spot[g][0] / sum(spot[g].values()):.0%} / {spot[g][1] / sum(spot[g].values()):.0%} / {spot[g][2] / sum(spot[g].values()):.0%}" for g in ("ed-y", "ed-other", "od-other", "plain-other")))
        sizes = Counter(row.page for row in mine for _ in row.words)
        names = sorted(sizes)
        weight = np.array([sizes[p] for p in names], dtype=float)
        dense = np.array([where["ed-y"][p] for p in names], dtype=float)
        draw = np.random.default_rng(9)
        cells = []
        for group in ("ed-other", "od-other", "plain-other", "plain-y"):
            count = np.array([where[group][p] for p in names], dtype=float)
            real = float((count * dense / (weight - 1)).sum() / count.sum())
            runs = [float((c * dense / (weight - 1)).sum() / c.sum()) for c in draw.multinomial(int(count.sum()), weight / weight.sum(), size=500)]
            cells.append(f"{group} {real:.3f} ({np.mean(runs):.3f} ± {np.std(runs):.3f}, z {(real - np.mean(runs)) / np.std(runs):+.1f})")
        print("        share of -edy words on the page of a token (same tokens on random pages of the hand): " + "; ".join(cells))
        base = mixed(mine, random.Random(21), kinds=False)
        other = [(row, i) for row in base for i, w in enumerate(row.words) if shape["ed"].fullmatch(w) and not w.endswith("edy")]
        hits = []
        for _ in range(40):
            copy = [replace(row, words=list(row.words)) for row in base]
            index = {row.locus: row for row in copy}
            pages_dense = sorted(sizes, key=lambda p: -where["ed-y"][p] / sizes[p])[: len(sizes) // 3]
            targets = [row for row in copy if row.page in pages_dense]
            for row, i in other:
                if rng.random() < 0.3:
                    target = rng.choice(targets)
                    j = rng.randrange(len(target.words))
                    index[row.locus].words[i], target.words[j] = target.words[j], index[row.locus].words[i]
            count = Counter(row.page for row in copy for w in row.words if shape["ed"].fullmatch(w) and not w.endswith("edy"))
            thick = Counter(row.page for row in copy for w in row.words if w.endswith("edy"))
            vector = np.array([count[p] for p in names], dtype=float)
            real = float((vector * np.array([thick[p] for p in names]) / (weight - 1)).sum() / vector.sum())
            runs = [float((c * np.array([thick[p] for p in names]) / (weight - 1)).sum() / c.sum()) for c in draw.multinomial(int(vector.sum()), weight / weight.sum(), size=200)]
            hits.append((real - np.mean(runs)) / np.std(runs))
        print(f"        planted: words shuffled over the pages' own places (no tie left), then 30 % of the -ed + other tokens moved to the third of pages richest in -edy: z {np.mean(hits):+.1f} ± {np.std(hits):.1f}, above 2 in {np.mean([h > 2 for h in hits]):.0%}")


def cosine(a: Counter, b: Counter) -> float:
    dot = sum(n * b[k] for k, n in a.items())
    return dot / math.sqrt(sum(n * n for n in a.values()) * sum(n * n for n in b.values())) if dot else 0.0


def formulas(rows: list[Row]) -> None:
    opener = re.compile("ychee?ol[kt]")
    loose = re.compile("y?chee?ol[kt]")

    def counts(text: list[Row]) -> dict[str, float]:
        out = Counter()
        heads, ends, fronts = Counter(), Counter(), Counter()
        for row in text:
            words = row.words
            joined = "".join(words)
            out["'y cheeo l' + k/t opens a line"] += bool(opener.match(joined))
            out["'(y) cheeo l' + k/t opens a line"] += bool(loose.match(joined))
            out["'cheeo l' + k/t anywhere"] += len(re.findall("chee?ol[kt]", joined))
            for i, (a, b) in enumerate(zip(words, words[1:])):
                if b == "shey" and a.endswith("aiin"):
                    out["-aiin shey anywhere"] += 1
                    out["-aiin shey opens a line"] += i == 0
                    out["daiin shey anywhere"] += a == "daiin"
                    out["daiin shey opens a line"] += a == "daiin" and i == 0
            if len(words) >= 2:
                heads[tuple(words[:2])] += 1
            if len(words) >= 3:
                ends[tuple(words[-3:])] += 1
                fronts[tuple(words[:3])] += 1
        out["most frequent pair of first two words"] = max(heads.values())
        out["pairs of first two words standing 3+ times"] = sum(n >= 3 for n in heads.values())
        out["line-final triples standing twice"] = sum(n >= 2 for n in ends.values())
        out["line-initial triples standing twice"] = sum(n >= 2 for n in fronts.values())
        return out

    print("\n  5. formulas: real (control mean ± sd; z; runs at least as high)")
    for hand, section in (("3", "S"), ("2", "B"), ("1", "H")):
        mine = of(rows, hand, section)
        real = counts(mine)
        rng = random.Random(41)
        kinds = [counts(mixed(mine, rng)) for _ in range(RUNS)]
        seam = [counts(tails(mine, rng)) for _ in range(RUNS)]
        paged = [counts(tails(mine, rng, paged=True)) for _ in range(RUNS)]
        pairs = Counter(tuple(row.words[:2]) for row in mine if len(row.words) > 1).most_common(4)
        print(f"     hand {hand}, section {section}, {len(mine)} lines; most frequent first two words: {[(' '.join(p), n) for p, n in pairs]}")
        for key in real:
            print(f"        {key:<46} page shuffle by kind of place: {against(real[key], [r[key] for r in kinds])}")
            if "open" in key or "first two" in key:
                print(f"        {'':<46} tails swapped, seam kept:      {against(real[key], [r[key] for r in seam])}")
                print(f"        {'':<46} the same inside the page:      {against(real[key], [r[key] for r in paged])}")
        found = [(row.locus, "first" if row.number == 0 else "last" if row.closes else "middle") for row in mine if loose.match("".join(row.words))]
        heads = Counter(row.words[0] for row in mine if re.fullmatch("y?chee?ol?", row.words[0]))
        print(f"        first words y?che(e)o(l): {dict(heads)}; of these {sum(heads.values())} lines, followed by (l +) k/t: {len(found)}")
        closing = sum(row.closes and row.number > 0 for row in mine) / len(mine)
        print(f"        '(y) cheeo l' + k/t lines by place in the paragraph: {dict(Counter(k for _, k in found))}; last lines are {closing:.0%} of all lines; loci: {[l for l, _ in found][:12]}")
        twice = [(" ".join(t), n) for t, n in Counter(tuple(row.words[-3:]) for row in mine if len(row.words) >= 3).items() if n > 1]
        print(f"        line-final triples standing twice: {twice}")


def conjunction(rows: list[Row], pages: dict, texts: dict) -> None:
    def alike(a: str, b: str) -> tuple[bool, bool, bool, bool]:
        x, y = cut(a), cut(b)
        return x[2] == y[2] != "-", x[1] == y[1] != "-", glyphs(a)[0] == glyphs(b)[0], a == b

    def letters(a: str, b: str) -> tuple[bool, bool, bool, bool]:
        return len(a) > 2 and len(b) > 2 and a[-2:] == b[-2:], False, a[0] == b[0], a == b

    def scores(lines: list[tuple[str, list[str]]], test, minimum: int) -> dict[str, tuple]:
        base = defaultdict(lambda: np.zeros(5))
        pivots = defaultdict(lambda: defaultdict(lambda: np.zeros(5)))
        for page, words in lines:
            for i in range(1, len(words) - 1):
                hit = np.array(test(words[i - 1], words[i + 1]) + (True,), dtype=float)
                base[page] += hit
                pivots[words[i]][page] += hit
        out = {}
        for word, found in pivots.items():
            count = sum(v[4] for v in found.values())
            if count < minimum:
                continue
            real = sum(v[:4] for v in found.values())
            rate = {p: base[p][:4] / base[p][4] for p in found}
            expected = sum(found[p][4] * rate[p] for p in found)
            sd = np.sqrt(sum(found[p][4] * rate[p] * (1 - rate[p]) for p in found))
            out[word] = (count, real, expected, (real - expected) / np.maximum(sd, 1e-9))
        return out

    names = ("same ending", "same core", "same first glyph", "same word")
    print("\n  6. conjunction: words on both sides of a pivot alike; real / expected for a random inner place of the same page (z)")
    for hand, section in (("1", "H"), ("1", "P"), ("2", ""), ("3", "")):
        mine = of(rows, hand, section)
        result = scores([(row.page, row.words) for row in mine], alike, 25)
        if "s" not in result:
            continue
        count, real, expected, z = result["s"]
        print(f"     hand {hand} {section or 'all'}: X s Y {count:.0f} times: " + "; ".join(f"{n} {real[i]:.0f} / {expected[i]:.1f} ({z[i]:+.1f})" for i, n in enumerate(names)))
        others = sorted(result.items(), key=lambda item: -item[1][3][0])
        rank = [w for w, _ in others].index("s") + 1
        print(f"        pivots with 25+ inner occurrences: {len(others)}; s is number {rank} by z of 'same ending'; top: " + ", ".join(f"{w} {v[3][0]:+.1f} (n {v[0]:.0f})" for w, v in others[:6]) + "; short ones: " + ", ".join(f"{w} {result[w][3][0]:+.1f}/{result[w][3][1]:+.1f}" for w in ("y", "or", "ol", "dy", "ar", "o", "daiin", "chol", "aiin", "dar") if w in result))
        after = Counter(row.words[i + 1] for row in mine for i, w in enumerate(row.words[:-1]) if w == "s")
        print(f"        what stands after s: {after.most_common(8)}")
        if (hand, section) != ("1", "H"):
            continue
        rng = random.Random(13)
        for share in (0.3, 0.5):
            found = []
            for _ in range(40):
                copy = mixed(mine, rng)
                by_page = defaultdict(list)
                for row in copy:
                    by_page[row.page] += [(row, i) for i in range(1, len(row.words) - 1)]
                for row in copy:
                    for i in range(1, len(row.words) - 1):
                        if row.words[i] == "s" and rng.random() < share:
                            wanted = cut(row.words[i - 1])[2]
                            cells = [(r, j) for r, j in by_page[row.page] if cut(r.words[j])[2] == wanted and r.words[j] != "s" and (r is not row or abs(j - i) > 1)]
                            if cells and wanted != "-":
                                r, j = rng.choice(cells)
                                r.words[j], row.words[i + 1] = row.words[i + 1], r.words[j]
                found.append(scores([(row.page, row.words) for row in copy], alike, 25)["s"][3][0])
            print(f"        planted: page shuffle, then after {share:.0%} of the free s a word with the ending of the word before it: z {np.mean(found):+.1f} ± {np.std(found):.1f}, above 2 in {np.mean([f > 2 for f in found]):.0%}")
    labels = Counter(page.section for page in pages.values() for line in page.lines if line.kind.startswith("L") for w in line.words if "".join(w) == "s")
    total = Counter(page.section for page in pages.values() for line in page.lines if line.kind.startswith("L") for _ in line.words)
    print(f"     free s among label words by section: {dict(labels)} of {dict(total)}")
    print("     period texts (lines of 10 words, pages of 300): conjunction, n, 'same last two letters' real / expected (z); the most frequent other word for scale")
    for name, words in texts.items():
        lines = [(i // 300, words[i : i + 10]) for i in range(0, len(words), 10)]
        result = scores(lines, letters, 25)
        known = max((w for w in CONJUNCTIONS[name.split("_")[0]] if w in result), key=lambda w: result[w][0], default=None)
        if not known:
            continue
        other = max((w for w in result if w not in CONJUNCTIONS[name.split("_")[0]]), key=lambda w: result[w][0])
        show = lambda w: f"{w} n {result[w][0]:.0f}: {result[w][1][0]:.0f} / {result[w][2][0]:.1f} ({result[w][3][0]:+.1f})"
        print(f"        {name[:34]:<36}{show(known):<40}{show(other)}")


def strokes(rows: list[Row]) -> None:
    shape = re.compile("(.*)a(i+)n$")
    print("\n  7. strokes: dain / daiin / daiiin by place")
    for hand in HANDS:
        mine = of(rows, hand)
        tokens = []
        for row in mine:
            for i, word in enumerate(row.words):
                found = shape.fullmatch(word)
                if found:
                    line = "first" if row.number == 0 else "last" if row.closes else "middle"
                    tokens.append({"page": row.page, "paragraph": row.paragraph, "stem": found.group(1), "count": len(found.group(2)), "place": place(row, i), "line": line, "section": row.section, "end": row.closes and i == len(row.words) - 1})
        d = [t for t in tokens if t["stem"] == "d"]
        for count, name in ((1, "dain"), (2, "daiin"), (3, "daiiin")):
            chosen = [t for t in d if t["count"] == count]
            if not chosen:
                continue
            spots = Counter(t["place"] for t in chosen)
            lines = Counter(t["line"] for t in chosen)
            print(f"     hand {hand} {name:<7}{len(chosen):>4}: first / inner / last word of a line {spots[0] / len(chosen):.0%} / {spots[1] / len(chosen):.0%} / {spots[2] / len(chosen):.0%}; first / middle / last line of a paragraph {lines['first'] / len(chosen):.0%} / {lines['middle'] / len(chosen):.0%} / {lines['last'] / len(chosen):.0%}; last word of a paragraph {sum(t['end'] for t in chosen) / len(chosen):.1%}; sections {dict(Counter(t['section'] for t in chosen))}")

        def measures(counts: list[int]) -> dict[str, float]:
            single = [c == 1 for c in counts]
            out = {"form x place in the line (bits x 1000)": 1000 * information(single, [t["place"] for t in d]), "form x line of the paragraph (bits x 1000)": 1000 * information(single, [t["line"] for t in d])}
            opening, later, up, down = [], [], 0, 0
            for _, group in groupby(zip(d, counts), key=lambda item: item[0]["paragraph"]):
                values = [c for _, c in group]
                opening.append(values[0] == 1)
                later += [c == 1 for c in values[1:]]
                up += sum(a < b for a, b in zip(values, values[1:]))
                down += sum(a > b for a, b in zip(values, values[1:]))
            out["one stroke: first d-word of a paragraph minus later ones (points)"] = 100 * (np.mean(opening) - np.mean(later))
            out["steps up among changes inside a paragraph (%)"] = 100 * up / max(up + down, 1)
            return out

        real = measures([t["count"] for t in d])
        rng = random.Random(23)
        by_page = defaultdict(list)
        for n, t in enumerate(d):
            by_page[t["page"]].append(n)

        def permuted() -> list[int]:
            counts = [t["count"] for t in d]
            for found in by_page.values():
                values = [counts[n] for n in found]
                rng.shuffle(values)
                for n, value in zip(found, values):
                    counts[n] = value
            return counts

        runs = [measures(permuted()) for _ in range(RUNS * 2)]
        for key in real:
            print(f"        {key:<68}{against(round(real[key], 1), [r[key] for r in runs])}")
        planted = []
        for _ in range(40):
            counts = permuted()
            for _, group in groupby(range(len(d)), key=lambda n: d[n]["paragraph"]):
                found = list(group)
                if len(found) > 1 and rng.random() < 0.3:
                    counts[found[0]], counts[found[1]] = 1, 2
            got = measures(counts)
            planted.append([(got[key] - np.mean([r[key] for r in runs])) / np.std([r[key] for r in runs]) for key in list(real)[2:]])
        print(f"        planted 'first dain, then daiin' in 30 % of paragraphs with two d-words: z of the last two measures {np.mean(planted, axis=0).round(1).tolist()}, above 2 in {(np.array(planted) > 2).mean(axis=0).round(2).tolist()}")
        pages = defaultdict(lambda: [0, 0, 0, 0])
        for t in tokens:
            cell = pages[t["page"]]
            cell[0 if t["stem"] == "d" else 2] += t["count"] == 1
            cell[1 if t["stem"] == "d" else 3] += 1
        kept = [c for c in pages.values() if c[1] >= 4 and c[3] >= 4]
        a, b = np.array([c[0] / c[1] for c in kept]), np.array([c[2] / c[3] for c in kept])
        real = float(np.corrcoef(a, b)[0, 1])
        draw = np.random.default_rng(3)
        null = [float(np.corrcoef(a, draw.permutation(b))[0, 1]) for _ in range(500)]
        print(f"        share of one stroke in d-words against other -a(i)n words across {len(kept)} pages: correlation {real:+.2f} (pages permuted {np.mean(null):+.2f} ± {np.std(null):.2f})")


def information(a: list, b: list) -> float:
    def entropy(items) -> float:
        counts = np.array(list(Counter(items).values()), dtype=float)
        share = counts / counts.sum()
        return float(-(share * np.log2(share)).sum())

    return entropy(a) + entropy(b) - entropy(zip(a, b))


def lists(rows: list[Row], texts: dict) -> None:
    def counts(lines: list[list[tuple]]) -> tuple[Counter, Counter]:
        out, which = Counter(), Counter()
        for words in lines:
            one = Counter(w[0] for w in words).most_common(1)[0]
            two = Counter(w[:2] for w in words if len(w) > 1).most_common(1)
            out["5+ words share the first glyph"] += one[1] >= 5
            out["5+ share the first glyph, at least 2/3 of the line"] += one[1] >= 5 and 3 * one[1] >= 2 * len(words)
            out["4+ words share the first two glyphs"] += bool(two) and two[0][1] >= 4
            out["5+ words share the first two glyphs"] += bool(two) and two[0][1] >= 5
            if one[1] >= 5:
                which[one[0]] += 1
        return out, which

    print("\n  8. lists: lines whose words share a beginning; real (page shuffle by kind of place)")
    for hand in HANDS:
        mine = of(rows, hand)
        shown = lambda text: [[glyphs(w) for w in row.words] for row in text]
        real, which = counts(shown(mine))
        rng = random.Random(31)
        runs = [counts(shown(mixed(mine, rng))) for _ in range(RUNS)]
        free = [counts(shown(mixed(mine, rng, kinds=False)))[0] for _ in range(RUNS // 2)]
        print(f"     hand {hand}, {len(mine)} lines ({sum(len(row.words) >= 5 for row in mine)} with 5+ words)")
        for key in real:
            print(f"        {key:<52}{against(real[key], [r[0][key] for r in runs])}; shuffled over all places {np.mean([f[key] for f in free]):.1f}")
        print(f"        which glyph (real / shuffled): " + ", ".join(f"{g} {n} / {np.mean([r[1][g] for r in runs]):.1f}" for g, n in which.most_common(6)))
        best = sorted(mine, key=lambda row: -max(Counter(glyphs(w)[0] for w in row.words).values()) / len(row.words) if len(row.words) >= 6 else 0)[:3]
        print("        examples: " + " | ".join(f"{row.locus} {' '.join(row.words)}" for row in best))
        hits = []
        key = "5+ share the first glyph, at least 2/3 of the line"
        for _ in range(30):
            copy = mixed(mine, rng)
            by_page = defaultdict(list)
            for row in copy:
                by_page[row.page].append(row)
            long = [row for row in copy if len(row.words) >= 6]
            for row in rng.sample(long, 10):
                glyph = rng.choice(row.words)[0]
                for i in range(len(row.words)):
                    cells = [(r, j) for r in by_page[row.page] if r is not row for j, w in enumerate(r.words) if w[0] == glyph]
                    if row.words[i][0] != glyph and cells:
                        r, j = rng.choice(cells)
                        r.words[j], row.words[i] = row.words[i], r.words[j]
            got = counts(shown(copy))[0][key]
            hits.append((got - np.mean([r[0][key] for r in runs])) / max(np.std([r[0][key] for r in runs]), 1e-9))
        print(f"        planted: ten list lines written into the shuffled text: z of '{key}' {np.mean(hits):+.1f} ± {np.std(hits):.1f}, above 2 in {np.mean([h > 2 for h in hits]):.0%}")
    print("     period texts (lines of 10 words, pages of 300): lines with 5+ words sharing the first letter, real (page shuffle)")
    for name, words in texts.items():
        lines = [words[i : i + 10] for i in range(0, len(words), 10)]
        rng = random.Random(7)
        real = counts(lines)[0]["5+ words share the first glyph"]
        runs = []
        for _ in range(30):
            copy = []
            for i in range(0, len(lines), 30):
                flat = [w for line in lines[i : i + 30] for w in line]
                rng.shuffle(flat)
                copy += [flat[j : j + 10] for j in range(0, len(flat), 10)]
            runs.append(counts(copy)[0]["5+ words share the first glyph"])
        print(f"        {name[:34]:<36}{against(real, runs)}")


def echo(rows: list[Row], texts: dict) -> None:
    language = languages()
    names = sorted({w for row in rows for w in row.words})
    number = {w: n for n, w in enumerate(names)}

    def codes(values: list) -> np.ndarray:
        index = {"-": -1}
        return np.array([index.setdefault(v, len(index)) for v in values])

    cuts = {
        "split ending": codes([cut(w)[2] for w in names]),
        "last glyph": codes([glyphs(w)[-1] if len(glyphs(w)) > 1 else "-" for w in names]),
        "last two glyphs": codes(["".join(glyphs(w)[-2:]) if len(glyphs(w)) > 2 else "-" for w in names]),
    }
    start = codes([cut(w)[0] + cut(w)[1][:1] for w in names])
    split = cuts["split ending"]
    edy, ol, other = split[number["chedy"]], split[number["chol"]], split[number["chor"]]

    def same(found: tuple, ending: np.ndarray, mode: str) -> int:
        a, b = found[0], found[1]
        hit = (ending[a] == ending[b]) & (ending[a] >= 0)
        if mode == "no identical":
            hit &= a != b
        return int(hit.sum())

    def both(found: tuple) -> int:
        return int(((split[found[0]] == edy) & (split[found[1]] == edy)).sum())

    def liquid(found: tuple) -> tuple[float, int]:
        a, b = split[found[0]], split[found[1]]
        chosen = np.isin(a, (ol, other)) & np.isin(b, (ol, other))
        return float((a[chosen] == b[chosen]).mean()), int(chosen.sum())

    def pairs(text: list[Row], distance: int = 1) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        found = [(a, b, 2 * page + (i + distance == len(row.words) - 1)) for page, row in text for i, (a, b) in enumerate(zip(row.words, row.words[distance:]))]
        return tuple(np.array(column) for column in zip(*found))

    def column(found: tuple, key: np.ndarray, rng: np.random.Generator) -> tuple:
        order = np.lexsort((rng.random(len(key)), key))
        out = np.empty_like(found[1])
        out[np.argsort(key, kind="stable")] = found[1][order]
        return found[0], out, found[2]

    def shuffled(text: list, rng: random.Random, kinds: bool) -> list:
        made = mixed([row for _, row in text], rng, kinds)
        return [(page, row) for (page, _), row in zip(text, made)]

    def inner(text: list, rng: random.Random) -> list:
        out = []
        for page, row in text:
            middle = row.words[1:-1]
            rng.shuffle(middle)
            out.append((page, replace(row, words=row.words[:1] + middle + row.words[-1:])))
        return out

    def controls(text: list, distance: int, seed: int) -> dict[str, list]:
        rng, draw = random.Random(seed), np.random.default_rng(seed)
        found = pairs(text, distance)
        return {
            "nothing held (second words permuted over the text)": [column(found, np.zeros(len(found[0]), dtype=int), draw) for _ in range(ECHO_RUNS)],
            "page held (words shuffled over all places)": [pairs(shuffled(text, rng, False), distance) for _ in range(ECHO_RUNS)],
            "page and place held (first, inner, last)": [pairs(shuffled(text, rng, True), distance) for _ in range(ECHO_RUNS)],
            "page, place and seam held (second words among same beginning)": [column(found, found[2] * (start.max() + 2) + start[found[1]] + 1, draw) for _ in range(ECHO_RUNS)],
            "line held (inner words shuffled in the line)": [pairs(inner(text, rng), distance) for _ in range(ECHO_RUNS)],
        }

    print("\n  9. echo: neighbours inside a line with the same ending")
    stream = endings.voynich_pages("B")
    rng = random.Random(1)
    for k in (1, 2, 3):
        observed, count = endings.same_ending_rate(stream, k, 1)
        null = [endings.same_ending_rate(endings.shuffled(stream, rng), k, 1)[0] for _ in range(20)]
        print(f"     endings.py as it is (language B, page stream across line ends, variants merged, same stem left out), last {k} glyph(s): {observed / np.mean(null):.2f} ({count} pairs)")

    page_number = {name: n for n, name in enumerate(sorted({row.page for row in rows}))}
    groups = {"language B": [row for row in rows if language[row.page] == "B"], "language A": [row for row in rows if language[row.page] == "A"], **{f"hand {hand}": of(rows, hand) for hand in HANDS}}
    for name, chosen in groups.items():
        text = [(page_number[row.page], replace(row, words=[number[w] for w in row.words])) for row in chosen if len(row.words) > 1]
        found = pairs(text)
        firsts, seconds = int((split[found[0]] == edy).sum()), int((split[found[1]] == edy).sum())
        real = both(found)
        identical = int(((found[0] == found[1]) & (split[found[0]] == edy)).sum())
        print(f"     {name}: {len(found[0])} neighbour pairs inside lines; -edy after -edy {real} (identical words among them {identical}); from the two shares alone {firsts * seconds / len(found[0]):.0f}")
        runs = controls(text, 1, 19)
        for control, made in runs.items():
            values = [both(m) for m in made]
            print(f"        -edy after -edy, {control:<64}{np.mean(values):7.0f} ± {np.std(values):.0f}   real / control {real / max(np.mean(values), 1e-9):.2f}")
        print("        every ending, real / control (z) in the order of the controls above:")
        for cut_name, ending in cuts.items():
            for mode in ("all", "no identical"):
                real = same(found, ending, mode)
                cells = []
                for made in runs.values():
                    values = [same(m, ending, mode) for m in made]
                    cells.append(f"{real / np.mean(values):.2f} ({(real - np.mean(values)) / max(np.std(values), 1e-9):+.0f})")
                print(f"        same {cut_name:<16}{mode:<14}{real:>6}   " + "  ".join(cells))
        far, apart = pairs(text, 2), controls(text, 2, 23)
        for control in list(apart)[2:4]:
            for mode in ("all", "no identical"):
                real = same(far, split, mode)
                values = [same(m, split, mode) for m in apart[control]]
                print(f"        two places apart, split ending, {mode:<14}{control:<64}{real / np.mean(values):.2f} ({(real - np.mean(values)) / np.std(values):+.0f})")
        if name == "hand 1":
            mix = Counter((row.page, cut(w)[2]) for row in chosen for w in row.words if cut(w)[2] in ("ol", "or"))
            even = {page_number[p] for p, _ in mix if 0.35 <= mix[p, "ol"] / (mix[p, "ol"] + mix[p, "or"]) <= 0.65}
            for label, part in (("all pages", text), (f"the {len(even)} pages with ol and or balanced", [item for item in text if item[0] in even])):
                share, count = liquid(pairs(part))
                made = controls(part, 1, 29)
                print(f"        both neighbours on -ol or -or, {label}: the same one in {share:.1%} of {count}; " + "; ".join(f"{control.split(' (')[0]} {np.mean([liquid(m)[0] for m in runs]):.1%} ± {np.std([liquid(m)[0] for m in runs]):.1%}" for control, runs in list(made.items())[1:]))
    print("     period texts (lines of 10, pages of 300, ending = last two letters): real / page shuffle for all pairs and without identical words; real / line shuffle")
    for name, words in texts.items():
        types = sorted(set(words))
        index = {w: n for n, w in enumerate(types)}
        ending = codes([w[-2:] if len(w) > 3 else "-" for w in types])
        text = [(i // 300, Row("", "", "", "", "", [index[w] for w in words[i : i + 10]], False, 0, 0)) for i in range(0, len(words), 10)]
        text = [(page, replace(row, page=str(page))) for page, row in text]
        rng = random.Random(3)
        found = pairs(text)
        page = [pairs(shuffled(text, rng, False)) for _ in range(8)]
        line = [pairs([(p, replace(row, words=rng.sample(row.words, len(row.words)))) for p, row in text]) for _ in range(8)]
        cells = [f"{same(found, ending, mode) / np.mean([same(m, ending, mode) for m in made]):.2f}" for made, mode in ((page, "all"), (page, "no identical"), (line, "all"))]
        print(f"        {name[:34]:<36}" + "   ".join(cells))


def habit(rows: list[Row]) -> None:
    shape = re.compile(".*a(i+)n$")
    keys = ("one stroke among -a(i)n", "dain among dain + daiin", "t among k and t", "-am at the line end", "qo- after -y", "qo- after another end", "words with ed", "che among che + cho")
    print("\n  10. habit: one stroke (-ain) among words on -ain, -aiin, -aiiin")
    by_page = defaultdict(list)
    for row in rows:
        by_page[row.page].append(row)
    tallies = {}
    for name, text in by_page.items():
        out = {key: np.zeros(2) for key in keys}
        for row in text:
            for i, word in enumerate(row.words):
                found = shape.fullmatch(word)
                if found:
                    out[keys[0]] += (len(found.group(1)) == 1, 1)
                    if word in ("dain", "daiin"):
                        out[keys[1]] += (word == "dain", 1)
                tall = [g for g in glyphs(word) if g in ("k", "t")]
                out[keys[2]] += (tall.count("t"), len(tall))
                out[keys[6]] += ("ed" in word, 1)
                out[keys[7]] += (word.count("che"), word.count("che") + word.count("cho"))
                if i == len(row.words) - 1 and len(row.words) > 1:
                    out[keys[3]] += (word.endswith("am"), 1)
                if i:
                    out[keys[4] if row.words[i - 1].endswith("y") else keys[5]] += (word.startswith("qo"), 1)
        tallies[name] = out

    def numbers(chosen: list[str]) -> dict[str, np.ndarray]:
        return {key: sum(tallies[name][key] for name in chosen) for key in keys}

    def share(cell: np.ndarray) -> float:
        return cell[0] / max(cell[1], 1)

    groups = defaultdict(list)
    for name, text in by_page.items():
        groups[text[0].hand, text[0].section].append(name)
    print("     by hand and section: share ± sd over pages drawn again (count)")
    rng = random.Random(11)
    for (hand, section), chosen in sorted(groups.items()):
        real = numbers(chosen)
        if real[keys[0]][1] < 40:
            continue
        boot = [numbers(rng.choices(chosen, k=len(chosen))) for _ in range(300)]
        print(f"        hand {hand} {section}, {len(chosen)} pages: " + "; ".join(f"{key} {share(real[key]):.0%} ± {np.std([share(b[key]) for b in boot]):.0%} ({real[key][1]:.0f})" for key in keys))
    print("     hand 2 by sheet and section:")
    sheets = defaultdict(list)
    for name, text in by_page.items():
        if text[0].hand == "2":
            sheets[text[0].sheet, text[0].section].append(name)
    values = {}
    for (sheet, section), chosen in sorted(sheets.items()):
        real = numbers(chosen)
        values[sheet, section] = share(real[keys[0]])
        print(f"        sheet {sheet} {section} ({', '.join(chosen)}): one stroke {real[keys[0]][0]:.0f}/{real[keys[0]][1]:.0f} = {share(real[keys[0]]):.0%}; dain/daiin {real[keys[1]][0]:.0f}/{real[keys[1]][1] - real[keys[1]][0]:.0f}; che {share(real[keys[7]]):.0%}; ed {share(real[keys[6]]):.0%}; t {share(real[keys[2]]):.0%}; -am last {share(real[keys[3]]):.0%}")
    bath = [v for (_, section), v in values.items() if section == "B"]
    herbal = [v for (_, section), v in values.items() if section == "H"]
    pool = bath + herbal
    gap = np.mean(bath) - np.mean(herbal)
    splits = [np.mean([pool[i] for i in chosen]) - np.mean([pool[i] for i in range(len(pool)) if i not in chosen]) for chosen in combinations(range(len(pool)), len(bath))]
    print(f"     bath sheets {np.round(bath, 2).tolist()} against herbal sheets {np.round(herbal, 2).tolist()}: gap {gap:.2f}; a gap this large in {sum(s >= gap - 1e-9 for s in splits)} of {len(splits)} ways to split the sheets")

    def scatter(cells: list[np.ndarray]) -> float:
        rate = sum(c[0] for c in cells) / sum(c[1] for c in cells)
        return sum((c[0] - rate * c[1]) ** 2 / (rate * (1 - rate) * c[1]) for c in cells if c[1]) / (sum(1 for c in cells if c[1]) - 1)

    for hand, section in (("2", "B"), ("2", "H"), ("1", "H"), ("3", "S")):
        chosen = groups[hand, section]
        by_sheet = defaultdict(list)
        for name in chosen:
            by_sheet[by_page[name][0].sheet].append(name)
        print(f"     hand {hand} {section}: scatter of the one-stroke share against a coin (1 = coin): between {len(by_sheet)} sheets {scatter([numbers(v)[keys[0]] for v in by_sheet.values()]):.1f}, between {len(chosen)} pages {scatter([tallies[name][keys[0]] for name in chosen]):.1f}, between pages inside a sheet {np.mean([scatter([tallies[name][keys[0]] for name in v]) for v in by_sheet.values() if len(v) > 1]):.1f}")
    for hand in HANDS:
        kept = [t for name, t in tallies.items() if by_page[name][0].hand == hand and t[keys[0]][1] >= 8 and t[keys[7]][1] >= 8]
        stroke = np.array([share(t[keys[0]]) for t in kept])
        print(f"     hand {hand}, {len(kept)} pages: rank correlation of the one-stroke share with the che share {ranks(np.array([share(t[keys[7]]) for t in kept]), stroke):+.2f}, with the share of words with ed {ranks(np.array([share(t[keys[6]]) for t in kept]), stroke):+.2f}, with the share of t {ranks(np.array([share(t[keys[2]]) for t in kept]), stroke):+.2f}")
    print("     share of pairs of -a(i)n words that agree in the number of strokes, by how far apart they stand:")
    for hand, section in (("1", "H"), ("2", "B"), ("2", "H"), ("3", "S")):
        cells = defaultdict(lambda: [0, 0])
        for row in of(rows, hand, section):
            for word in row.words:
                found = shape.fullmatch(word)
                if found:
                    cells[row.sheet, row.page, row.paragraph, row.locus][len(found.group(1)) == 1] += 1

        def agreeing(depth: int) -> tuple[int, int]:
            merged = defaultdict(lambda: [0, 0])
            for key, (a, b) in cells.items():
                merged[key[:depth]][0] += a
                merged[key[:depth]][1] += b
            return sum(math.comb(a, 2) + math.comb(b, 2) for a, b in merged.values()), sum(math.comb(a + b, 2) for a, b in merged.values())

        levels = [agreeing(depth) for depth in (4, 3, 2, 1, 0)]
        shown = [f"same line {levels[0][0] / levels[0][1]:.3f}"]
        for label, near, far in (("same paragraph, other line", 0, 1), ("same page, other paragraph", 1, 2), ("same sheet, other page", 2, 3), ("other sheet", 3, 4)):
            shown.append(f"{label} {(levels[far][0] - levels[near][0]) / max(levels[far][1] - levels[near][1], 1):.3f}")
        print(f"        hand {hand} {section}: " + "; ".join(shown))


def ranks(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.corrcoef(np.argsort(np.argsort(a)), np.argsort(np.argsort(b)))[0, 1])


def leftovers(rows: list[Row], pages: dict) -> None:
    print("\n  11. leftovers")
    print("     a. first glyph of the line by its number in the paragraph (paragraphs of 4+ lines): gallows / d / q")
    for hand in HANDS:
        long = {p for p, n in Counter(row.paragraph for row in of(rows, hand)).items() if n >= 4}
        table = defaultdict(Counter)
        for row in of(rows, hand):
            if row.paragraph in long:
                first = glyphs(row.words[0])[0]
                table[min(row.number, 3)]["gallows" if first in HIGH else first if first in ("d", "q") else "other"] += 1
        print(f"        hand {hand}: " + "; ".join(f"line {'4+' if n == 3 else n + 1}: {table[n]['gallows'] / sum(table[n].values()):.0%} / {table[n]['d'] / sum(table[n].values()):.0%} / {table[n]['q'] / sum(table[n].values()):.0%} ({sum(table[n].values())})" for n in range(4)))

    print("     b. what follows: trigger -> target, share of the trigger's next words (count); next to it the words that share the trigger's last glyph")
    bench = lambda w: w[0] in ("c", "s") and w[:2] in ("ch", "sh")
    tests = [
        ("word on -s (not free s) -> aiin or ain", lambda w: w.endswith("s") and len(w) > 1, lambda w: w in ("aiin", "ain"), lambda w: not w.endswith("s")),
        ("free s -> aiin or ain", lambda w: w == "s", lambda w: w in ("aiin", "ain"), lambda w: w.endswith("s") and len(w) > 1),
        ("word on -s -> any word on a", lambda w: w.endswith("s") and len(w) > 1, lambda w: w[0] == "a", lambda w: not w.endswith("s")),
        ("qokain -> ch/sh", lambda w: w == "qokain", bench, lambda w: w.endswith("n") and w != "qokain"),
        ("ol -> ch/sh", lambda w: w == "ol", bench, lambda w: w.endswith("l") and w != "ol"),
        ("qol -> ch/sh", lambda w: w == "qol", bench, lambda w: w.endswith("l") and w != "qol"),
        ("qo-word on -ain/-aiin/-al/-ar -> ch/sh", lambda w: w.startswith("qo") and cut(w)[2] in ("ain", "aiin", "al", "ar"), bench, lambda w: not w.startswith("qo") and cut(w)[2] in ("ain", "aiin", "al", "ar")),
        ("qo-word on -edy/-eedy/-ey/-eey -> qo-", lambda w: w.startswith("qo") and cut(w)[2] in ("edy", "eedy", "ey", "eey"), lambda w: w.startswith("qo"), lambda w: not w.startswith("qo") and cut(w)[2] in ("edy", "eedy", "ey", "eey")),
    ]
    for hand in HANDS:
        found = [(a, b) for row in of(rows, hand) for a, b in zip(row.words, row.words[1:])]
        for name, trigger, target, other in tests:
            mine = [target(b) for a, b in found if trigger(a)]
            rest = [target(b) for a, b in found if other(a)]
            if len(mine) >= 10:
                print(f"        hand {hand}: {name:<44}{np.mean(mine):.0%} ({len(mine)}); comparison {np.mean(rest):.0%} ({len(rest)})")
        spots = Counter(place(row, i) for row in of(rows, hand) for i, w in enumerate(row.words) if w.endswith("s") and len(w) > 1)
        everything = Counter(place(row, i) for row in of(rows, hand) for i in range(len(row.words)))
        print(f"        hand {hand}: words on -s stand first / inner / last in {spots[0] / sum(spots.values()):.0%} / {spots[1] / sum(spots.values()):.0%} / {spots[2] / sum(spots.values()):.0%} (all words {everything[0] / sum(everything.values()):.0%} / {everything[1] / sum(everything.values()):.0%} / {everything[2] / sum(everything.values()):.0%})")

    print("     c. k against t: scatter of the share of t against a coin (1 = coin), between lines, pages, sheets")
    for hand in HANDS:
        cells = defaultdict(lambda: [0, 0])
        for row in of(rows, hand):
            for word in row.words:
                for g in glyphs(word):
                    if g in ("k", "t"):
                        cells[row.sheet, row.page, row.locus][g == "t"] += 1
        rate = sum(c[1] for c in cells.values()) / sum(sum(c) for c in cells.values())
        shown = []
        for label, depth in (("lines", 3), ("pages", 2), ("sheets", 1)):
            merged = defaultdict(lambda: [0, 0])
            for key, (a, b) in cells.items():
                merged[key[:depth]][0] += a
                merged[key[:depth]][1] += b
            shown.append(f"{label} {sum((b - rate * (a + b)) ** 2 / (rate * (1 - rate) * (a + b)) for a, b in merged.values()) / (len(merged) - 1):.2f} ({len(merged)})")
        print(f"        hand {hand}: t {rate:.0%}; " + "; ".join(shown))

    print("     d. y + gallows against o + gallows")
    for hand in HANDS:
        mine = of(rows, hand)
        types = Counter(w for row in mine for w in row.words)
        for letter in ("y", "o"):
            found = [(w, i == 0) for row in mine for i, w in enumerate(row.words) if len(glyphs(w)) > 2 and glyphs(w)[0] == letter and glyphs(w)[1] in ("k", "t")]
            twin = "o" if letter == "y" else "y"
            bare = np.mean([types[w[1:]] > 0 for w, _ in found])
            print(f"        hand {hand}: {letter} + k/t {len(found)} words, first in the line {np.mean([f for _, f in found]):.0%}; the same word with {twin} exists for {np.mean([types[twin + w[1:]] > 0 for w, _ in found]):.0%}, without the letter for {bare:.0%}")

    print("     e. zodiac pages of hand 4 in order: words, share with ed, che among che + cho")
    for page in pages.values():
        if page.hand == "4" and page.section == "Z":
            words = ["".join(w) for line in page.lines for w in line.words]
            che, cho = sum(w.count("che") for w in words), sum(w.count("cho") for w in words)
            print(f"        {page.name:<8}{len(words):>5}  ed {sum('ed' in w for w in words) / len(words):.1%}  che {che}/{che + cho}  edy-words {sum(w.endswith('edy') for w in words)}  qo- {sum(w.startswith('qo') for w in words) / len(words):.1%}")

    print("     f. a label and the first word of the next locus share the first two glyphs")
    rng = random.Random(29)
    for section in ("H", "P", "B", "Z"):
        chosen = [[line for line in page.lines if line.words] for page in pages.values() if page.section == section]

        def rhymes(text: list) -> int:
            return sum(a.kind.startswith("L") and len(a.words[0]) > 1 and a.words[0][:2] == b.words[0][:2] for lines in text for a, b in zip(lines, lines[1:]))

        real = rhymes(chosen)
        runs = []
        for _ in range(RUNS):
            copy = []
            for lines in chosen:
                labels = [line.words for line in lines if line.kind.startswith("L")]
                rng.shuffle(labels)
                fresh = iter(labels)
                copy.append([replace(line, words=next(fresh)) if line.kind.startswith("L") else line for line in lines])
            runs.append(rhymes(copy))
        count = sum(a.kind.startswith("L") for lines in chosen for a in lines[:-1])
        print(f"        section {section}: {count} labels with a next locus; {against(real, runs)} (labels permuted in the page)")

    print("     g. p and f in the first line of a paragraph: gallows per word, and the twin of a p/f word")
    for hand in HANDS:
        mine = of(rows, hand)
        rate = {}
        for opening in (True, False):
            words = [w for row in mine if (row.number == 0 and row.opens) == opening for w in row.words[1:]]
            low = sum(g in ("k", "t", "ckh", "cth") for w in words for g in glyphs(w))
            tall = sum(g in ("p", "f", "cph", "cfh") for w in words for g in glyphs(w))
            rate[opening] = (low / len(words), tall / len(words), len(words))
        print(f"        hand {hand} (first word of the line left out): first lines k/t {rate[True][0]:.3f} + p/f {rate[True][1]:.3f} = {sum(rate[True][:2]):.3f} per word ({rate[True][2]} words); other lines k/t {rate[False][0]:.3f} + p/f {rate[False][1]:.3f} = {sum(rate[False][:2]):.3f} ({rate[False][2]})")
        rest = Counter(w for row in mine if not (row.number == 0 and row.opens) for w in row.words)
        on_page = defaultdict(set)
        for row in mine:
            if not (row.number == 0 and row.opens):
                on_page[row.page].update(row.words)
        swap = {"p": ("k", "t"), "f": ("k", "t"), "cph": ("ckh", "cth"), "cfh": ("ckh", "cth")}
        found = Counter()
        for row in mine:
            if not (row.number == 0 and row.opens):
                continue
            for word in row.words[1:]:
                g = glyphs(word)
                spots = [i for i, x in enumerate(g) if x in swap]
                if len(spots) != 1:
                    continue
                i = spots[0]
                twins = ["".join(g[:i] + (x,) + g[i + 1 :]) for x in swap[g[i]]]
                gone = "".join(g[:i] + (("ch",) if g[i].startswith("c") else ()) + g[i + 1 :])
                found["words"] += 1
                found["twin in the hand"] += any(rest[t] for t in twins)
                found["twin on the page"] += any(t in on_page[row.page] for t in twins)
                found["twin on another page (mean)"] += np.mean([any(t in words for t in twins) for p, words in on_page.items() if p != row.page])
                found["without the gallows in the hand"] += rest[gone] > 0
                found["itself outside first lines"] += rest[word] > 0
        usual = [w for w, n in rest.items() for _ in range(n) if sum(x in ("k", "t", "ckh", "cth") for x in glyphs(w)) == 1]
        print(f"        hand {hand}: p/f words inside first lines {found['words']}: twin with k/t in the hand {found['twin in the hand'] / found['words']:.0%}, on the same page {found['twin on the page'] / found['words']:.0%} (another page {found['twin on another page (mean)'] / found['words']:.0%}), word without the gallows {found['without the gallows in the hand'] / found['words']:.0%}, the p/f word itself outside first lines {found['itself outside first lines'] / found['words']:.0%}; a k/t word of other lines stands elsewhere too in {np.mean([rest[w] > 1 for w in usual]):.0%}")

    print("     h. lines inside a paragraph that start with a gallows (hand 3 and 2): the line above, and p/f inside")
    for hand in ("3", "2"):
        mine = of(rows, hand)
        typical = defaultdict(list)
        for row in mine:
            typical[row.page].append(len(row.words))
        groups = defaultdict(list)
        for above, row in zip(mine, mine[1:]):
            first = glyphs(row.words[0])[0]
            kind = "opens a paragraph" if row.opens else "inner, starts p/f" if first in ("p", "f") else "inner, starts t/k" if first in ("t", "k") else "inner, other"
            if above.page == row.page:
                groups[kind].append((len(above.words) / np.mean(typical[row.page]), any(g in ("p", "f", "cph", "cfh") for w in row.words[1:] for g in glyphs(w))))
        print(f"        hand {hand}: " + "; ".join(f"{kind} ({len(v)}): line above {np.mean([a for a, _ in v]):.2f} of the page's mean length, p/f after the first word {np.mean([b for _, b in v]):.0%}" for kind, v in sorted(groups.items())))

    print("     i. couplets: neighbouring lines 2+ of a paragraph that both start with q, or both with y/d/s (lines 2+ permuted in the paragraph)")
    for hand in HANDS:
        blocks = [[glyphs(row.words[0])[0] for row in group if row.number > 0] for _, group in groupby(of(rows, hand), key=lambda row: row.paragraph)]

        def doubles(text: list) -> tuple[int, int]:
            return sum(a == b == "q" for block in text for a, b in zip(block, block[1:])), sum(a in MARKS and b in MARKS for block in text for a, b in zip(block, block[1:]))

        real = doubles(blocks)
        rng = random.Random(37)
        runs = [doubles([rng.sample(block, len(block)) for block in blocks]) for _ in range(RUNS * 2)]
        print(f"        hand {hand}: q under q {against(real[0], [r[0] for r in runs])}; marker under marker {against(real[1], [r[1] for r in runs])}")

    print("     j. bath labels in the text of hand 2: share of the most frequent neighbour (left, right) against other words of the same frequency")
    mine = of(rows, "2", "B")
    labels = {"".join(line.words[0]) for page in pages.values() if page.section == "B" for line in page.lines if line.kind.startswith("L") and len(line.words) == 1}
    left, right, counts = defaultdict(Counter), defaultdict(Counter), Counter(w for row in mine for w in row.words)
    for row in mine:
        for a, b in zip(row.words, row.words[1:]):
            right[a][b] += 1
            left[b][a] += 1
    top = lambda w: (max(left[w].values(), default=0) / max(sum(left[w].values()), 1), max(right[w].values(), default=0) / max(sum(right[w].values()), 1))
    chosen = [w for w in labels if counts[w] >= 5]
    rest = [w for w in counts if w not in labels and counts[w] >= 5]
    rng = random.Random(43)
    runs = []
    for _ in range(RUNS):
        matched = [min(rng.sample(rest, 12), key=lambda r: abs(counts[r] - counts[w])) for w in chosen]
        runs.append(np.mean([top(w) for w in matched], axis=0))
    real = np.mean([top(w) for w in chosen], axis=0)
    print(f"        {len(chosen)} label words with 5+ occurrences: left {real[0]:.3f} ({np.mean(runs, axis=0)[0]:.3f} ± {np.std(runs, axis=0)[0]:.3f}), right {real[1]:.3f} ({np.mean(runs, axis=0)[1]:.3f} ± {np.std(runs, axis=0)[1]:.3f})")

    print("     k. parallel passages (scripts/parallels.py): aligned similar words where one stands first in its line and the other does not")
    tokens = parallels.read()
    first = [i == 0 or tokens[i - 1][2] != tokens[i][2] for i in range(len(tokens))]
    seen = set()
    table = defaultdict(Counter)
    for score, _, _, aligned in parallels.search(tokens):
        for i, j in aligned:
            if i is None or j is None or (i, j) in seen or tokens[i][4] != tokens[j][4]:
                continue
            seen.add((i, j))
            if first[i] == first[j]:
                group, a, b = ("both first" if first[i] else "neither first"), tokens[i][0], tokens[j][0]
            else:
                group = "one first"
                a, b = (tokens[i][0], tokens[j][0]) if first[i] else (tokens[j][0], tokens[i][0])
            if a == b:
                kind = "same word"
            elif a[1:] == b:
                kind = "first has a glyph more"
            elif b[1:] == a:
                kind = "other has a glyph more"
            elif a[1:] == b[1:]:
                kind = "first glyph differs"
            else:
                kind = "other difference"
            table[group, tokens[i][4]][kind] += 1
            if group == "one first" and kind == "first has a glyph more":
                table["letters", tokens[i][4]][a[0]] += 1
    for (group, hand), found in sorted(table.items()):
        if hand in HANDS:
            print(f"        hand {hand}, {group}: {dict(found.most_common())}")


if __name__ == "__main__":
    main()
