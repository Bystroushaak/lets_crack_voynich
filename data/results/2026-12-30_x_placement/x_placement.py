"""
Where the words with x stand in the running text: late in the paragraph, in long paragraphs, late in the line?

Question  The wheel has x seven times (four in the row of ring 2, ring 3 once, ring 4 twice) and the book writes it rarely. If it is rare
          because the wheel reaches that place only after a long walk, words with x stand late in a paragraph,
          in long paragraphs and late in a line (RemoteFox, 30 Dec 2026; prediction registered in README.md).
Measure   Over the words with x in the text of paragraphs, one count per word: mean relative line in the
          paragraph (i - 0.5) / L, mean paragraph length L in lines, mean relative word in the line
          (k - 0.5) / n, share on the first line of a paragraph.
Null      For every x word one word drawn uniformly from the paragraph text of the same page, DRAWS times, the
          same measures. One-sided p in the predicted direction.
Control   Planted: as many marks as x words on the same pages; plant "last line" puts a mark on a random word of
          the last line of a paragraph at least as long as the page's median paragraph (and >= 3 lines), plant
          "line end" on the last word of a random line; each at full strength and at half (every mark planted
          with probability 0.5, else a random word of the page). Power = share of PLANTS sets beyond the 95th
          percentile of the null. Negative: every word type with 15 to 30 occurrences on 10 to 20 pages, and the
          words with g, through the same code: does x stand outside what rare things do?
Context   The lines with x (the x word left out) against lines without x from the same page (one random word
          left out): units per word, q per word, benches (ckh cth cph cfh) per word, runs of two or more e per
          word. Description only.
Reading   box.sources default (RemoteFox's reading where he read the page, ZL elsewhere), kind P; paragraphs as
          corpus.paragraph_tokens cuts them by the ZL marks. f57v left out. Nothing is merged; x is looked up in
          the written EVA of the main spelling. Labels and circular texts with x are listed apart, no measure.
Neighbourhood  Second wave, descriptive, many comparisons (listed at the end with how many fall under p < 0.01):
          N0 x against random words of all of B and of hand 3, x by language and hand; N1 the place of x in
          its word and N2 the glyph before and after it against a random glyph of the same page and against
          the signs of the row there; N3 counts of k t p f q, benches, e-runs, ch, sh, aiin family, units and
          the k share in the x word, the words around it, the rest of its line and the lines above and below,
          against the same context of a random word of the same page; N4 the words before and after x and
          their starts; N5 x words on one line or neighbouring lines; N6 which sign in the place of x gives
          a word of the book, against the same for words with one k, t, p, f, d, l, r or m.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 results/2026-12-30_x_placement/x_placement.py > results/2026-12-30_x_placement/x_placement_run.txt
"""

from __future__ import annotations

import re
import math
import random
import statistics
import numpy as np
from dataclasses import dataclass
from collections import Counter
from collections import defaultdict

from box import sources

WHEEL = "f57v"
SIGN = "x"
DRAWS = 10_000
FAMILY_DRAWS = 2_000
PLANTS = 1_000
SEED = 20261230
RARE_COUNT = (15, 30)
RARE_PAGES = (10, 20)
BENCH = re.compile(r"c[ktpf]h")
E_RUN = re.compile(r"e{2,}")
SECTIONS = {"H": "herbal", "S": "stars", "B": "balneo", "P": "pharma", "C": "cosmo", "T": "text", "A": "astro", "Z": "zodiac"}
MEASURES = ("line in paragraph", "paragraph length", "word in line", "first line share")
LATER = (True, True, True, False)


@dataclass(frozen=True, slots=True)
class Spot:
    page: str
    hand: str
    section: str
    paragraph: int
    line: int
    length: int
    at: int
    width: int
    word: sources.Word
    words: tuple[sources.Word, ...]
    paragraph_first: str

    def values(self) -> tuple[float, float, float, float]:
        return ((self.line - 0.5) / self.length, self.length, (self.at - 0.5) / self.width, float(self.line == 1))


def spots(text) -> list[Spot]:
    out = []
    for page in text:
        if page.name == WHEEL:
            continue

        section = SECTIONS.get(page.picture, page.picture)
        for p, paragraph in enumerate(page.paragraphs, 1):
            for i, line in enumerate(paragraph, 1):
                for k, word in enumerate(line, 1):
                    out.append(Spot(page.name, page.hand, section, p, i, len(paragraph), k, len(line), word, tuple(line), paragraph[0][0].written))
    return out


def mean_values(chosen: list[Spot]) -> np.ndarray:
    return np.array([spot.values() for spot in chosen]).mean(axis=0)


def page_null(chosen: list[Spot], by_page: dict[str, np.ndarray], draws: int, rng: np.random.Generator) -> np.ndarray:
    """The four means over draws sets of one word from the page of every chosen word; shape (draws, 4)."""
    total = np.zeros((draws, 4))
    for page, count in Counter(spot.page for spot in chosen).items():
        pool = by_page[page]
        total += pool[rng.integers(0, len(pool), size=(draws, count))].sum(axis=1)
    return total / len(chosen)


def p_later(observed: np.ndarray, null: np.ndarray) -> list[float]:
    return [float(((null[:, m] >= observed[m]) if later else (null[:, m] <= observed[m])).mean()) for m, later in enumerate(LATER)]


def z_scores(observed: np.ndarray, null: np.ndarray) -> np.ndarray:
    return (observed - null.mean(axis=0)) / null.std(axis=0)


def plant_sets(chosen: list[Spot], kind: str, strength: float, by_page_spots: dict[str, list[Spot]], rng: random.Random) -> list[list[Spot]]:
    targets = {}
    for page, spots_here in by_page_spots.items():
        if kind == "last line":
            lengths = {(s.paragraph, s.length) for s in spots_here}
            floor = max(3, statistics.median(length for _, length in lengths))
            long = [s for s in spots_here if s.length >= floor and s.line == s.length]
            targets[page] = long or [s for s in spots_here if s.line == s.length and s.length == max(length for _, length in lengths)]
        elif kind == "long paragraph":
            longest = max(s.length for s in spots_here)
            targets[page] = [s for s in spots_here if s.length == longest]
        else:
            targets[page] = [s for s in spots_here if s.at == s.width]
    out = []
    for _ in range(PLANTS):
        out.append([rng.choice(targets[spot.page]) if rng.random() < strength else rng.choice(by_page_spots[spot.page]) for spot in chosen])
    return out


def together(chosen: list[Spot]) -> tuple[int, int, int]:
    """Pairs of distinct chosen words on one line, within two lines of one paragraph, and side by side."""
    line, near, side = 0, 0, 0
    unique = list({id(s): s for s in chosen}.values())
    for a in range(len(unique)):
        for b in range(a + 1, len(unique)):
            one, two = unique[a], unique[b]
            if one.page != two.page or one.paragraph != two.paragraph:
                continue
            line += one.line == two.line
            near += abs(one.line - two.line) <= 2
            side += one.line == two.line and abs(one.at - two.at) == 1
    return line, near, side


def has(spot: Spot, needle: str) -> bool:
    return needle in spot.word.written


def word_context(word: sources.Word) -> tuple[float, float, float, float]:
    return (len(word.units), word.written.count("q"), len(BENCH.findall(word.written)), len(E_RUN.findall(word.written)))


def line_context(words: list[sources.Word]) -> np.ndarray:
    if not words:
        return np.full(4, np.nan)
    return np.array([word_context(word) for word in words], dtype=float).mean(axis=0)


def show(word: sources.Word | None) -> str:
    return word.written if word else "-"


def main() -> None:
    rng = np.random.default_rng(SEED)
    plant_rng = random.Random(SEED)
    text = sources.pages()
    print(sources.banner(text))
    print(text.describe())
    every = spots(text)
    chosen = [spot for spot in every if has(spot, SIGN)]
    by_page_spots: dict[str, list[Spot]] = defaultdict(list)
    for spot in every:
        by_page_spots[spot.page].append(spot)
    by_page = {page: np.array([s.values() for s in here]) for page, here in by_page_spots.items()}
    pages_with = sorted({spot.page for spot in chosen}, key=lambda name: [s.page for s in every].index(name))
    print(f"\nwords with {SIGN} in the text of paragraphs (f57v out): {len(chosen)} on {len(pages_with)} pages: {', '.join(pages_with)}")
    print("same pages, all words: " + ", ".join(f"{page} {len(by_page_spots[page])}" for page in pages_with))

    print("\n== 1. Every x word in the text of paragraphs ==")
    print("page   hand section  para line/L  word/n  word           before         after          line starts    paragraph starts")
    for spot in chosen:
        before = spot.words[spot.at - 2] if spot.at > 1 else None
        after = spot.words[spot.at] if spot.at < spot.width else None
        print(f"{spot.page:6} {spot.hand:4} {spot.section:8} {spot.paragraph:4} {spot.line:2}/{spot.length:<3} {spot.at:3}/{spot.width:<3} {spot.word.written:14} {show(before):14} {show(after):14} {spot.words[0].written:14} {spot.paragraph_first}")
    print("\nthe lines whole:")
    for spot in chosen:
        line = " ".join(f"[{w.written}]" if w is spot.word else w.written for w in spot.words)
        print(f"{spot.word.locus:9} (para {spot.paragraph}, line {spot.line} of {spot.length}): {line}")

    print("\n== labels and circular texts with x (described, not measured) ==")
    for kind, name in (("L", "label"), ("C", "circle"), ("R", "radius")):
        for word in sources.pages(kind=kind).words():
            if SIGN in word.written and word.page != WHEEL:
                column = " (f66r column)" if word.page == "f66r" and word.written == SIGN else ""
                print(f"{word.locus:10} {name:6} {word.locus_type:3} hand {word.hand} {word.written}{column}")

    observed = mean_values(chosen)
    null = page_null(chosen, by_page, DRAWS, rng)
    p = p_later(observed, null)
    z = z_scores(observed, null)
    print(f"\n== 2./3. x against words from the same pages ({DRAWS} draws) ==")
    print("measure              x       null mean  null 5-95 %      z      one-sided p (predicted direction)")
    for m, name in enumerate(MEASURES):
        lo, hi = np.percentile(null[:, m], [5, 95])
        print(f"{name:20} {observed[m]:7.3f}  {null[:, m].mean():9.3f}  {lo:6.3f}-{hi:<6.3f}  {z[m]:+6.2f}   {p[m]:.4f} ({'higher' if LATER[m] else 'lower'})")
    print(f"also: on the last line of its paragraph {sum(s.line == s.length for s in chosen)} of {len(chosen)}, last word of the line {sum(s.at == s.width for s in chosen)}, first word {sum(s.at == 1 for s in chosen)}, single-line paragraphs {sum(s.length == 1 for s in chosen)}")
    print("the same over all words of these pages: " + ", ".join(f"{name} {value:.3f}" for name, value in zip(("last line", "last word", "first word", "single-line"), np.mean([[s.line == s.length, s.at == s.width, s.at == 1, s.length == 1] for page in pages_with for s in by_page_spots[page]], axis=0))))
    print("weighted by the x pages: " + ", ".join(f"{name} {value:.3f}" for name, value in zip(("last line", "last word", "first word", "single-line"), np.sum([np.mean([[s.line == s.length, s.at == s.width, s.at == 1, s.length == 1] for s in by_page_spots[page]], axis=0) * count for page, count in Counter(s.page for s in chosen).items()], axis=0) / len(chosen))))

    print(f"\n== control: planted marks ({PLANTS} sets of {len(chosen)}, same pages, null as above) ==")
    cut = [np.percentile(null[:, m], 95 if later else 5) for m, later in enumerate(LATER)]
    print("plant                          " + "  ".join(f"{name:>18}" for name in MEASURES) + "   (power = share beyond the null's 95th percentile; mean of the set)")
    for kind in ("last line", "long paragraph", "line end"):
        for strength in (1.0, 0.5):
            sets = plant_sets(chosen, kind, strength, by_page_spots, plant_rng)
            values = np.array([mean_values(s) for s in sets])
            power = [float(((values[:, m] >= cut[m]) if LATER[m] else (values[:, m] <= cut[m])).mean()) for m in range(4)]
            print(f"{kind:14} strength {strength:.1f}    " + "  ".join(f"{power[m]:9.3f} ({values[:, m].mean():6.3f})" for m in range(4)))

    print(f"\n== negative control: rare word types ({RARE_COUNT[0]}-{RARE_COUNT[1]} words on {RARE_PAGES[0]}-{RARE_PAGES[1]} pages) and words with g ==")
    types: dict[str, list[Spot]] = defaultdict(list)
    for spot in every:
        types[spot.word.written].append(spot)
    rare = {name: found for name, found in types.items() if RARE_COUNT[0] <= len(found) <= RARE_COUNT[1] and RARE_PAGES[0] <= len({s.page for s in found}) <= RARE_PAGES[1] and SIGN not in name}
    family_z, family_p = [], []
    for name, found in sorted(rare.items()):
        their_null = page_null(found, by_page, FAMILY_DRAWS, rng)
        family_z.append(z_scores(mean_values(found), their_null))
        family_p.append(p_later(mean_values(found), their_null))
    family_z, family_p = np.array(family_z), np.array(family_p)
    print(f"{len(rare)} types, e.g. {', '.join(sorted(rare)[:12])}")
    print("measure              types with p <= 0.05 (predicted direction)   z of types: 5 / 50 / 95 %   x's z   types with z beyond x's")
    for m, name in enumerate(MEASURES):
        beyond = (family_z[:, m] >= z[m]) if LATER[m] else (family_z[:, m] <= z[m])
        lo, mid, hi = np.percentile(family_z[:, m], [5, 50, 95])
        print(f"{name:20} {int((family_p[:, m] <= 0.05).sum()):3} of {len(rare)} ({(family_p[:, m] <= 0.05).mean():.3f})                  {lo:+5.2f} / {mid:+5.2f} / {hi:+5.2f}      {z[m]:+5.2f}   {int(beyond.sum())} ({beyond.mean():.3f})")
    with_g = [spot for spot in every if has(spot, "g")]
    g_observed = mean_values(with_g)
    g_null = page_null(with_g, by_page, DRAWS, rng)
    g_p, g_z = p_later(g_observed, g_null), z_scores(g_observed, g_null)
    print(f"words with g: {len(with_g)} on {len({s.page for s in with_g})} pages: " + "; ".join(f"{name} {g_observed[m]:.3f} (null {g_null[:, m].mean():.3f}, z {g_z[m]:+.2f}, p {g_p[m]:.4f})" for m, name in enumerate(MEASURES)))

    print(f"\n== exploratory (not registered): do x words come together? ({DRAWS} draws of words from the same pages) ==")
    observed_pairs = together(chosen)
    page_pools = {page: by_page_spots[page] for page in pages_with}
    counts = Counter(s.page for s in chosen)
    py_pairs = random.Random(SEED + 1)
    null_pairs = np.array([together([py_pairs.choice(page_pools[page]) for page, count in counts.items() for _ in range(count)]) for _ in range(DRAWS)])
    for m, name in enumerate(("pairs on one line", "pairs within 2 lines of one paragraph", "pairs of neighbouring words")):
        print(f"{name:40} x {observed_pairs[m]}   null mean {null_pairs[:, m].mean():.3f}, 95 % {np.percentile(null_pairs[:, m], 95):.0f}, p(null >= x) {(null_pairs[:, m] >= observed_pairs[m]).mean():.4f}")

    print(f"\n== 4. the lines with x against other lines of the same pages ({DRAWS} draws; the x word / one random word left out) ==")
    x_lines = {(s.page, s.word.locus) for s in chosen}
    lines_by_page: dict[str, list[tuple[sources.Word, ...]]] = defaultdict(list)
    for spot in every:
        if spot.at == 1 and (spot.page, spot.word.locus) not in x_lines:
            lines_by_page[spot.page].append(spot.words)
    observed_context = np.nanmean([line_context([w for w in s.words if w is not s.word]) for s in chosen], axis=0)
    py = random.Random(SEED)
    null_context = np.empty((DRAWS, 4))
    for d in range(DRAWS):
        rows = []
        for spot in chosen:
            line = list(py.choice(lines_by_page[spot.page]))
            line.pop(py.randrange(len(line)))
            rows.append(line_context(line))
        null_context[d] = np.nanmean(rows, axis=0)
    print("per word              x lines   null mean   null 5-95 %       two-sided p")
    for m, name in enumerate(("units", "q", "benches", "e-runs (ee+)")):
        lo, hi = np.percentile(null_context[:, m], [5, 95])
        two = 2 * min((null_context[:, m] >= observed_context[m]).mean(), (null_context[:, m] <= observed_context[m]).mean())
        print(f"{name:20} {observed_context[m]:8.3f}   {null_context[:, m].mean():8.3f}   {lo:6.3f}-{hi:<6.3f}      {min(1.0, two):.4f}")
    print(f"x words themselves: units {np.mean([len(s.word.units) for s in chosen]):.2f}, q {sum(s.word.written.count('q') for s in chosen)}, benches {sum(len(BENCH.findall(s.word.written)) for s in chosen)}, e-runs {sum(len(E_RUN.findall(s.word.written)) for s in chosen)}")

    neighbourhood(every, chosen)
    replaced(every, len(chosen))


GLYPH = re.compile(r"c[ktpf]h|ch|sh|.")
AIIN = re.compile(r"a?i+[nr]")
FEATURES = ("k", "t", "p", "f", "q", "bench", "e-run", "ch", "sh", "aiin")
STARTS = ("qo", "q", "ch", "sh", "o", "d", "y", "s", "l", "k", "t", "p", "f", "a", "other")
SHARP = 0.01


def glyph_counts(written: str, units: int) -> list[float]:
    """Counts of FEATURES in a written EVA word (a gallows inside a bench counts as the bench only), then 1 word and its units."""
    plain = BENCH.sub(" ", written)
    bare = plain.replace("ch", " ").replace("sh", " ")
    return [bare.count("k"), bare.count("t"), bare.count("p"), bare.count("f"), written.count("q"), len(BENCH.findall(written)), len(E_RUN.findall(written)), plain.count("ch"), plain.count("sh"), len(AIIN.findall(written)), 1, units]


def start_class(written: str) -> str:
    return next((start for start in STARTS[:-1] if written.startswith(start)), "other")


def two_sided(observed: float, null: np.ndarray) -> float:
    return float(min(1.0, 2 * min((null >= observed).mean(), (null <= observed).mean())))


class Neighbourhood:
    """
    Per-word arrays over every word of the paragraph text, and for every word its contexts: the word itself, the
    word before and after it in the line, the rest of its line, the line above and below it on the page. A null
    draw takes, for every x word, a random word of the same page and the same context of that word.
    """

    def __init__(self, every: list[Spot]) -> None:
        self.every = every
        count = len(every)
        self.words = np.array([glyph_counts(s.word.written, len(s.word.units)) for s in every] + [[0.0] * (len(FEATURES) + 2)])
        starts = np.zeros((count + 1, len(STARTS)))
        for i, spot in enumerate(every):
            starts[i, STARTS.index(start_class(spot.word.written))] = 1
        self.starts = starts
        keys = [(s.page, s.paragraph, s.line) for s in every]
        line_ids, line_members, page_lines = {}, defaultdict(list), defaultdict(list)
        for i, key in enumerate(keys):
            if key not in line_ids:
                line_ids[key] = len(line_ids)
                page_lines[key[0]].append(line_ids[key])
            line_members[line_ids[key]].append(i)
        line_sum = np.array([self.words[line_members[n]].sum(axis=0) for n in range(len(line_ids))] + [np.zeros(self.words.shape[1])])
        above, below = {}, {}
        for lines in page_lines.values():
            for n, line in enumerate(lines):
                above[line] = lines[n - 1] if n else len(line_ids)
                below[line] = lines[n + 1] if n + 1 < len(lines) else len(line_ids)
        own = np.array([line_ids[key] for key in keys])
        self.before = np.array([i - 1 if s.at > 1 else count for i, s in enumerate(every)] + [count])
        self.after = np.array([i + 1 if s.at < s.width else count for i, s in enumerate(every)] + [count])
        zero = np.zeros((1, self.words.shape[1]))
        self.contexts = {
            "the x word": self.words,
            "word before": self.words[self.before],
            "word after": self.words[self.after],
            "rest of the line": np.vstack([line_sum[own] - self.words[:count], zero]),
            "line above": np.vstack([line_sum[[above[n] for n in own]], zero]),
            "line below": np.vstack([line_sum[[below[n] for n in own]], zero]),
        }
        self.pages: dict[str, np.ndarray] = defaultdict(list)
        for i, spot in enumerate(every):
            self.pages[spot.page].append(i)
        self.pages = {page: np.array(found) for page, found in self.pages.items()}

    def draws(self, chosen: list[int], times: int, rng: np.random.Generator) -> np.ndarray:
        out = np.empty((times, len(chosen)), dtype=int)
        for column, i in enumerate(chosen):
            pool = self.pages[self.every[i].page]
            out[:, column] = pool[rng.integers(0, len(pool), size=times)]
        return out


def rates(total: np.ndarray) -> np.ndarray:
    """Per word rates of FEATURES and units from summed counts (last axis: FEATURES, words, units), then the share of k in k + t."""
    words = np.maximum(total[..., len(FEATURES)], 1)
    per_word = total[..., : len(FEATURES)] / words[..., None]
    units = total[..., len(FEATURES) + 1] / words
    k_share = total[..., 0] / np.maximum(total[..., 0] + total[..., 1], 1)
    return np.concatenate([per_word, units[..., None], k_share[..., None]], axis=-1)


def glyph_places(every: list[Spot]) -> dict[str, list[tuple[str, str, str, str]]]:
    """For every page, every glyph of its paragraph text as (glyph, place in the word, glyph before, glyph after)."""
    out: dict[str, list] = defaultdict(list)
    for spot in every:
        glyphs = GLYPH.findall(spot.word.written)
        for n, glyph in enumerate(glyphs):
            place = "alone" if len(glyphs) == 1 else "first" if n == 0 else "last" if n == len(glyphs) - 1 else "inside"
            out[spot.page].append((glyph, place, glyphs[n - 1] if n else "start", glyphs[n + 1] if n + 1 < len(glyphs) else "end"))
    return out


def words_before(every: list[Spot]) -> np.ndarray:
    """For every word, the number of words before it in its paragraph."""
    out, here, seen = [], None, 0
    for spot in every:
        key = (spot.page, spot.paragraph)
        seen = seen + 1 if key == here else 0
        here = key
        out.append(seen)
    return np.array(out, dtype=float)


def between_pages(every: list[Spot], chosen: list[Spot], rng: np.random.Generator) -> None:
    """Paragraph length and words before x against random words of all language B, and inside hand 3; x by language and hand."""
    print(f"\n== N0. between pages: x against random words of the whole of language B and of hand 3 ({DRAWS} draws) ==")
    index = {id(spot): i for i, spot in enumerate(every)}
    length = np.array([s.length for s in every], dtype=float)
    before = words_before(every)
    for name, pool_of, mine in (("language B", lambda s: s.word.language == "B", chosen), ("hand 3", lambda s: s.hand == "3", [s for s in chosen if s.hand == "3"])):
        pool = np.array([i for i, s in enumerate(every) if pool_of(s)])
        picks = pool[rng.integers(0, len(pool), size=(DRAWS, len(mine)))]
        ids = [index[id(s)] for s in mine]
        for measure, values in (("paragraph length (lines)", length), ("words before it in its paragraph", before)):
            x_value, null = values[ids].mean(), values[picks].mean(axis=1)
            print(f"{name:10} {len(mine):2} x words  {measure:34} x {x_value:6.2f}  null {null.mean():6.2f}  share of draws >= x {(null >= x_value).mean():.3f}")
    words = Counter(s.word.language for s in every)
    hands_b = Counter(s.hand for s in every if s.word.language == "B")
    x_lang = Counter(s.word.language for s in chosen)
    x_hand = Counter(s.hand for s in chosen)
    share_b = words["B"] / (words["A"] + words["B"])
    print(f"words: A {words['A']}, B {words['B']}; x words A {x_lang.get('A', 0)}, B {x_lang.get('B', 0)}; at the rate of B, A would have {len(chosen) / words['B'] * words['A']:.1f}; chance that all {len(chosen)} fall in B by the share of words: {share_b ** len(chosen):.5f}")
    total_b = sum(hands_b.values())
    for hand in sorted(hands_b):
        share = hands_b[hand] / total_b
        k = x_hand.get(hand, 0)
        tail = sum(math.comb(len(chosen), j) * share**j * (1 - share) ** (len(chosen) - j) for j in range(k, len(chosen) + 1))
        print(f"hand {hand}: {hands_b[hand]} words of B ({share:.3f}), x words {k}, P(>= {k}) {tail:.4f}")


def neighbourhood(every: list[Spot], chosen: list[Spot]) -> None:
    rng = np.random.default_rng(SEED + 2)
    tests: list[tuple[str, float, float, float]] = []
    print("\n\n######## NEIGHBOURHOOD (second wave, 30 Dec 2026; descriptive, many comparisons, not registered) ########")
    between_pages(every, chosen, rng)

    print(f"\n== N1. the place of x in its word and N2. the glyph before and after it ({DRAWS} draws of a glyph of the same page) ==")
    places = glyph_places(every)
    x_glyphs = []
    for spot in chosen:
        glyphs = GLYPH.findall(spot.word.written)
        for n, glyph in enumerate(glyphs):
            if glyph == SIGN:
                place = "alone" if len(glyphs) == 1 else "first" if n == 0 else "last" if n == len(glyphs) - 1 else "inside"
                x_glyphs.append((spot.page, (glyph, place, glyphs[n - 1] if n else "start", glyphs[n + 1] if n + 1 < len(glyphs) else "end")))
    pages = Counter(page for page, _ in x_glyphs)
    others = {page: [row for row in places[page] if row[0] != SIGN] for page in pages}
    questions = {
        "first in word": lambda row: row[1] == "first",
        "inside the word": lambda row: row[1] == "inside",
        "last in word": lambda row: row[1] == "last",
        "alone": lambda row: row[1] == "alone",
        "after it o or a": lambda row: row[3] in ("o", "a"),
        "before it l or r": lambda row: row[2] in ("l", "r"),
        "before it the word start": lambda row: row[2] == "start",
        "after it the word end": lambda row: row[3] == "end",
    }
    observed = {name: np.mean([ask(row) for _, row in x_glyphs]) for name, ask in questions.items()}
    flags = {page: np.array([[ask(row) for ask in questions.values()] for row in rows], dtype=float) for page, rows in others.items()}
    total = np.zeros((DRAWS, len(questions)))
    for page, count in pages.items():
        total += flags[page][rng.integers(0, len(flags[page]), size=(DRAWS, count))].sum(axis=1)
    null = total / len(x_glyphs)
    compare = ("l", "d", "r", "k", "t", "p", "f")
    weighted = {}
    for glyph in compare:
        share = np.zeros(len(questions))
        for page, count in pages.items():
            rows = [row for row in places[page] if row[0] == glyph]
            if rows:
                share += count * np.mean([[ask(row) for ask in questions.values()] for row in rows], axis=0)
        weighted[glyph] = share / len(x_glyphs)
    print(f"{len(x_glyphs)} x glyphs; null = a random glyph of the same page; right: the same shares for signs of the row on the x pages, weighted like x")
    print("share                       x      null   5-95 %        p(two-sided)   " + "  ".join(f"{g:>5}" for g in compare))
    for m, name in enumerate(questions):
        lo, hi = np.percentile(null[:, m], [5, 95])
        p = two_sided(observed[name], null[:, m])
        tests.append((f"N1/N2 {name}", observed[name], null[:, m].mean(), p))
        print(f"{name:26} {observed[name]:6.3f}  {null[:, m].mean():6.3f}  {lo:5.3f}-{hi:<5.3f}   {p:.4f}         " + "  ".join(f"{weighted[g][m]:5.3f}" for g in compare))
    print("glyph before x: " + ", ".join(f"{g} {n}" for g, n in Counter(row[2] for _, row in x_glyphs).most_common()))
    print("glyph after x:  " + ", ".join(f"{g} {n}" for g, n in Counter(row[3] for _, row in x_glyphs).most_common()))
    for side, at in (("before", 2), ("after", 3)):
        expected = Counter()
        for page, count in pages.items():
            seen = Counter(row[at] for row in others[page])
            for glyph, times in seen.items():
                expected[glyph] += count * times / len(others[page])
        print(f"expected {side} a random glyph of these pages: " + ", ".join(f"{g} {n:.1f}" for g, n in expected.most_common(10)))

    print(f"\n== N3. counts around x against the same context of a random word of the same page ({DRAWS} draws) ==")
    hood = Neighbourhood(every)
    index = {id(spot): i for i, spot in enumerate(every)}
    chosen_index = [index[id(spot)] for spot in chosen]
    drawn = hood.draws(chosen_index, DRAWS, rng)
    names = [f"{f}/word" for f in FEATURES] + ["units/word", "k share of k+t"]
    for context, table in hood.contexts.items():
        observed_rates = rates(table[chosen_index].sum(axis=0))
        null_rates = rates(table[drawn].sum(axis=1))
        words = int(table[chosen_index, len(FEATURES)].sum())
        print(f"-- {context} ({words} words around the {len(chosen)} x words)")
        row = []
        for m, name in enumerate(names):
            p = two_sided(observed_rates[m], null_rates[:, m])
            tests.append((f"N3 {context}: {name}", observed_rates[m], null_rates[:, m].mean(), p))
            row.append(f"{name} {observed_rates[m]:.3f} ({null_rates[:, m].mean():.3f}, p {p:.3f})")
        for start in range(0, len(row), 4):
            print("   " + "; ".join(row[start : start + 4]))
    lone = list({(s.page, s.paragraph, s.line): index[id(s)] for s in chosen}.values())
    lone_drawn = hood.draws(lone, DRAWS, rng)
    print(f"-- the line contexts again with one x per line ({len(lone)} lines; f55r.8 and f115v.19 carry two), only the comparisons with p < {SHARP}:")
    for context in ("rest of the line", "line above", "line below"):
        table = hood.contexts[context]
        observed_rates = rates(table[lone].sum(axis=0))
        null_rates = rates(table[lone_drawn].sum(axis=1))
        for m, name in enumerate(names):
            p = two_sided(observed_rates[m], null_rates[:, m])
            if p < SHARP:
                print(f"   {context}: {name} {observed_rates[m]:.3f} ({null_rates[:, m].mean():.3f}, p {p:.4f})")

    print(f"\n== N4. the words before and after x ==")
    print("locus      before           x               after            (units before / after)")
    for spot in chosen:
        i = index[id(spot)]
        before = every[i - 1].word if spot.at > 1 else None
        after = every[i + 1].word if spot.at < spot.width else None
        print(f"{spot.word.locus:10} {show(before):16} {spot.word.written:15} {show(after):16} ({len(before.units) if before else '-'} / {len(after.units) if after else '-'})")
    for side, mapping in (("before", hood.before), ("after", hood.after)):
        table = hood.starts[mapping]
        observed_starts = table[chosen_index].sum(axis=0)
        null_starts = table[drawn].sum(axis=1)
        present = int(observed_starts.sum())
        print(f"word {side} x starts with ({present} words; null mean in brackets, two-sided p): " + ", ".join(f"{start} {int(observed_starts[n])} ({null_starts[:, n].mean():.1f}, p {two_sided(observed_starts[n], null_starts[:, n]):.3f})" for n, start in enumerate(STARTS) if observed_starts[n] or null_starts[:, n].mean() >= 1))
        for n, start in enumerate(STARTS):
            tests.append((f"N4 word {side} starts {start}", observed_starts[n], null_starts[:, n].mean(), two_sided(observed_starts[n], null_starts[:, n])))
    word_x = hood.starts[chosen_index].sum(axis=0)
    print("the x words themselves start with: " + ", ".join(f"{start} {int(word_x[n])}" for n, start in enumerate(STARTS) if word_x[n]) + " (x itself: 'other')")

    print("\n== N5. x words together: the same line or neighbouring lines of a page ==")
    page_lines = defaultdict(list)
    for spot in every:
        if spot.at == 1:
            page_lines[spot.page].append((spot.paragraph, spot.line))
    for a in range(len(chosen)):
        for b in range(a + 1, len(chosen)):
            one, two = chosen[a], chosen[b]
            if one.page != two.page:
                continue
            order = page_lines[one.page]
            gap = abs(order.index((one.paragraph, one.line)) - order.index((two.paragraph, two.line)))
            if gap > 1:
                continue
            print(f"{one.word.locus} {one.word.written} + {two.word.locus} {two.word.written} ({'same line' if gap == 0 else 'neighbouring lines'})")
            for spot in ((one,) if gap == 0 else (one, two)):
                print("    " + " ".join(f"[{w.written}]" if SIGN in w.written else w.written for w in spot.words))

    print("\n== labels and circular texts with x: whole locus (described, not measured) ==")
    for kind in ("L", "C"):
        for line in sources.pages(kind=kind).lines():
            if line and line[0].page != WHEEL and any(SIGN in w.written for w in line):
                print(f"{line[0].locus:10} {line[0].locus_type:3} " + " ".join(f"[{w.written}]" if SIGN in w.written else w.written for w in line))

    sharp = [test for test in tests if test[3] < SHARP]
    print(f"\n== summary: {len(tests)} comparisons, p < {SHARP} in {len(sharp)} (about {len(tests) * SHARP:.1f} expected by chance alone) ==")
    for name, x_value, null_mean, p in sorted(sharp, key=lambda test: test[3]):
        print(f"{name:55} x {x_value:.3f}  null {null_mean:.3f}  p {p:.4f}")


REPLACEMENTS = ("k", "t", "p", "f", "d", "l", "r", "s", "n", "m", "y", "o", "a", "e", "ch", "sh", "q", "")
CONTROL_SIGNS = ("k", "t", "p", "f", "d", "l", "r", "m")
CONTROL_DRAWS = 500


def fitting(words: list[str], sign: str, target: str, book: Counter) -> list[str]:
    """
    Words of the book that arise when `sign` is replaced by `target`; an empty target takes the sign out.
    """
    made = [word.replace(sign, target) for word in words]
    return [word for word in made if word and book[word] > 0 and sign not in word]


def replaced(every: list[Spot], sample: int) -> None:
    """
    N6: which sign in the place of x gives a word of the book, and the same for words with another sign.

    The book is the paragraph text counted by written word, tokens of plain letters only. The control draws
    `sample` words with exactly one bare k (or t, p, f, d, l, r, m) and no x, and asks which replacement fits
    most of them: a sign with a twin shows it (k and t, l and r), a sign standing in front of a word is best
    taken out.
    """
    book = Counter(spot.word.written for spot in every if spot.word.written.isalpha())
    words = [word for word in book.elements() if SIGN in word]
    print(
        f"\n== N6. {SIGN} replaced by another sign: is the result a word of the book? "
        f"({len(words)} words with {SIGN} of plain letters; outside the comparisons counted above) =="
    )
    print("in the place of x   words of the book   their occurrences   the words")
    table = []
    for target in REPLACEMENTS:
        hits = fitting(words, SIGN, target, book)
        table.append((len(hits), sum(book[word] for word in set(hits)), target, hits))

    for count, occurrences, target, hits in sorted(table, key=lambda row: (-row[0], -row[1])):
        print(f"{target or '(nothing)':19} {count:2} of {len(words):<12} {occurrences:<19} {' '.join(sorted(set(hits)))}")

    rng = random.Random(SEED)
    print(
        f"\ncontrol: {sample} random words with exactly one such sign outside a bench and no {SIGN}, "
        f"{CONTROL_DRAWS} draws; which replacement fits most words"
    )
    for sign in CONTROL_SIGNS:
        pool = [
            word
            for word in book.elements()
            if word.count(sign) == 1 and SIGN not in word and f"c{sign}h" not in word
        ]
        winners: Counter = Counter()
        best = []
        for _ in range(CONTROL_DRAWS):
            drawn = rng.sample(pool, sample)
            scores = {target: len(fitting(drawn, sign, target, book)) for target in REPLACEMENTS if target != sign}
            winner = max(scores, key=scores.get)
            winners[winner] += 1
            best.append(scores[winner])

        shown = ", ".join(f"{target or '(nothing)'} {count}" for target, count in winners.most_common(3))
        print(
            f"words with one {sign}: best replacement in {CONTROL_DRAWS} draws: {shown}; "
            f"it fits {statistics.mean(best):.1f} of {sample} words on average"
        )


if __name__ == "__main__":
    main()
