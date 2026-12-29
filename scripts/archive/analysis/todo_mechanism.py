"""
Tests T1 to T7 of docs/archiv/hypotezy_agenti/mechanismus.md: which mechanism (M1 a palette with a window, M2 a
contraction of keywords with marks for common words, M3 a word as a table cell, M4 the seam as a key) fits.
One function per test; every test is run on the manuscript by hand, on a text made by the mechanism (planted
control), on the content-free generators and on a shuffle that removes exactly what is measured.
Words are read with the free variants merged (t = k, f = p, sh = ch, aiin = ain), as the generators write them.

t1  Is the sheet climate a position on one wheel? Units (sheets, or pages of 150+ words) by the shares of the 16
    endings ("-" is no ending). (a) principal axes against the same words dealt to the units at random; the
    ring: sd / mean of the distance from the centre in the plane of the first two axes (raw and with both axes
    scaled to one); the widest empty sector of that plane. (b) one circular order of the endings in which the
    raised endings of a unit (count above the expected one by more than one binomial sd) form a single arc:
    the order is searched on every other sheet, the share of one-arc units measured on the rest, against random
    orders on the same units; and the mean correlation of the favours of neighbours on a circle found the same
    way. Planted with the unit sizes and the total excess variance of the manuscript, one setting per sheet:
    a wheel (window of 4), families (four runs of four endings with a common favour), habits (a favour per
    ending). Generated texts by blocks; period texts by blocks of the sizes of the hand 1 sheets.
t2  Words that do not follow the fashion of their ending. For the 60 commonest words of a hand: clustering in
    neighbouring blocks of 200 words (burst.py); the same predicted from the parts (block rate = rate of the
    core x rate of the ending among the other words, both pulled to their mean by the coin-toss noise, then
    simulated); the evenness limit (95 % of random placement); the correlation of the word with the other
    words of its ending. Planted: the marks of keyword_cipher, and four fixed words put evenly into gen_e.
    Period texts: share of the 20 commonest words that are even.
t3  Unkeying the seam. Every word is (key = class of the last glyph of the word before it, carrier = kind of
    its beginning). First the sorted shares of the beginnings after every key (a clean table only reorders
    them). Then for every key a relabelling of the 8 carriers into digits is searched on odd pages so that the
    digit stream gains most from the digit before and the one before that; held-out gain on even pages, by
    alignment in the line, and with no relabelling at all. Null: a seam chain inside the page (every word drawn
    from the words of the page that follow the same key), and words shuffled inside the line. Planted: a text
    through a 5 x 5 square, the digit picks the beginning of the next gen_e word by a table and the real last
    glyph; the same with a fifth of the words wrong.
t4  Do the endings have classes? Cores with 2 to 6 occurrences, pairs on different sheets; a partition of the
    endings into 4 to 6 classes searched on half of the cores, agreement above chance measured on the rest,
    against random partitions of the same shape. (a) all 16 endings; (b) the 12 full endings, classes of two
    and more; classes of one hand used on another. Planted: the classes of keyword_cipher, and classes given
    to the rare cores of hand 3. Period texts with the last two letters as the ending.
t5  f49v and f76r: lines under the same margin glyph against lines under different ones (shared cores, ending
    profile, first word), glyphs permuted. Power: a palette by the glyph planted into gen_e words.
t6  First glyphs of lines under each other: one circular order with the transitions on steps of one and two
    places, all 5040 orders tried on half of the paragraphs, measured on the rest; against avoidance only,
    a planted step on a wheel and likings of pairs drawn at random, both of the same total coupling; gen_e.
t7  Labels of one drawing (5+): pairs with the same core, mean distance, identical pairs; against draws from
    the labels of the section, from line-final words of the page turned into the o- form, the same on another
    page of the sheet, and from the words of the page text of the label's length. Controls: the same groups
    labelled with names, numerals and ten classes.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/todo_mechanism.py [t1 ... t7]
With MECHANISM_CACHE=<folder> the generated texts are kept there between runs (gen_d takes about a minute).
"""

from __future__ import annotations

import os
import re
import sys
import math
import time
import numpy
import pickle
import random
import warnings
import itertools
import statistics
import unicodedata
from pathlib import Path
from q_marker import LOCUS
from word_parts import split
from word_parts import parts
from lm_gain import read_text
from zodiac_order import ROMAN
from collections import Counter
from pages import voynich_pages
from q_marker import PAGE_HEADER
from multiprocessing import Pool
from collections import defaultdict
from gen_d import BEST as HABIT_BEST
from lines import voynich_paragraphs
from gen_e import BEST as RECIPE_BEST
from gen_d import generate as habit_text
from gen_e import generate as recipe_text
from burst_structure import edit_distance
from todo_labels import load as load_labels
from keyword_cipher import write as cipher_text
from line_initials import read as read_initials

WHEEL = ("or", "ol", "al", "ar", "am", "ain", "n", "r", "l", "-", "y", "dy", "ey", "eey", "edy", "eedy")
FULL = ("or", "ol", "al", "ar", "am", "ain", "y", "dy", "ey", "eey", "edy", "eedy")
WINDOW = 4
UNIT = 150
RUNS = 10
SIMULATIONS = 40
MARKS = "ordered, common 200 as 8 marks"
LATIN = "latin_platearius_practica"
ITALIAN = "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento"
BLOCK = 200
SHEET = 1100
MINIMUM = 4
TOP = 60
CANDIDATES = ("chedy", "ol", "l", "chor", "daiin", "dain")
KEYS = ("y", "n", "l", "r/s", "other", "^")
MERGE = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
GALLOWS = ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh")

Word = tuple[str, ...]


def main() -> None:
    wanted = sys.argv[1:] or ["t1", "t2", "t3", "t4", "t5", "t6", "t7"]
    for name in wanted:
        started = time.time()
        print(f"\n=== {name}", flush=True)
        globals()[name](random.Random(len(name) * 101 + int(name[1:])))
        print(f"  ({time.time() - started:.0f} s)", flush=True)


def cached(name: str, build):
    folder = os.environ.get("MECHANISM_CACHE")
    if not folder:
        return build()
    path = Path(folder) / f"{name}.pickle"
    if path.exists():
        return pickle.loads(path.read_bytes())
    value = build()
    path.write_bytes(pickle.dumps(value))
    return value


def generated(names: tuple[str, ...]) -> dict[str, list]:
    template = voynich_paragraphs("B")
    makers = {
        "gen_e": lambda: recipe_text(template, random.Random(101), *RECIPE_BEST),
        "gen_e A": lambda: recipe_text(voynich_paragraphs("A"), random.Random(101), *RECIPE_BEST),
        "gen_d": lambda: habit_text(template, random.Random(101), *HABIT_BEST),
        "M2 cipher, Latin": lambda: cipher_text((LATIN, "two+last", MARKS)),
        "M2 cipher, Italian": lambda: cipher_text((ITALIAN, "two+last", MARKS)),
    }
    return {name: cached(name.replace(" ", "_").replace(",", ""), makers[name]) for name in names}


def flat(text: list) -> list[Word]:
    return [w for p in text for line in p for w in line]


def quick_text(name: str, words: int) -> list[str]:
    with open(f"period/{name}.txt") as handle:
        text = unicodedata.normalize("NFD", handle.read(words * 16).lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.findall(r"[^\W\d_]+", text)[:-1][:words]


def first_texts(words: int, every: bool = False) -> list[str]:
    """
    Period texts long enough for `words` words: the first one of every language group, or all of them.
    """
    groups: dict[str, str] = {}
    names = []
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > words * 9:
            names.append(path.stem)
            groups.setdefault(path.stem.split("_")[0], path.stem)
    return names if every else sorted(groups.values())


def t1(rng: random.Random) -> None:
    generator = numpy.random.default_rng(rng.randrange(10**9))
    pages = voynich_pages()
    configs = {
        "hand 1, herbal A, by sheets": units_of(pages, lambda p: p.hand == "1" and p.section == "H", True),
        "hand 2, by pages": units_of(pages, lambda p: p.hand == "2", False),
        "hand 3, by pages": units_of(pages, lambda p: p.hand == "3" and p.language == "B", False),
        "hand 2, by sheets": units_of(pages, lambda p: p.hand == "2", True),
        "hand 3, by sheets": units_of(pages, lambda p: p.hand == "3" and p.language == "B", True),
    }
    print("  axes: variance of axis 1-3 over the mean of the same words dealt at random; e2/e1, e3/e1: excess of axis 2, 3 over axis 1")
    print("  ring: sd / mean of the distance from the centre in the plane of axes 1-2 (raw | scaled); a ring is low, a cloud about 0.5; gap: widest empty sector of that plane in degrees (two clumps of units leave a wide one)")
    print("  arc: share of held-out units whose raised endings form one arc in the order found on the other units | random orders, mean and 95 % | sd above")
    print("  next: mean correlation of neighbours on the circle found on the other units (favour of endings, held out) | random orders | sd above")
    header()
    for name, (units, groups) in configs.items():
        counts = count_endings(units)
        result = climate(counts, generator, groups=groups)
        row(f"{name} ({len(units)} units, {len(set(groups))} sheets)", result)
        sizes = counts.sum(1)
        shares = counts.sum(0) / counts.sum()
        dealt = [climate(deal(counts, generator), generator, result["noise"], groups=groups) for _ in range(RUNS)]
        row("  words dealt at random", average(dealt), spread(dealt))
        for mode in ("wheel", "families", "habits"):
            strength = calibrate(mode, result["trace"] - result["noise"].sum(), sizes, shares, result["noise"].sum(), groups, generator)
            made = [climate(planted(sizes, shares, mode, strength, groups, generator), generator, result["noise"], groups=groups) for _ in range(RUNS)]
            row(f"  planted {mode}, strength {strength:.2f}", average(made), spread(made))
        order = arc_search(elevated(counts), counts, generator)
        print(f"      order found on all units: {' '.join(WHEEL[i] for i in order)}")

    for name, text in generated(("gen_e", "gen_d", "M2 cipher, Latin", "M2 cipher, Italian")).items():
        words = flat(text)
        for size in (SHEET, 300):
            units = [[parts(w)[2] for w in words[i : i + size]] for i in range(0, len(words) - size + 1, size)]
            groups = [i * size // SHEET for i in range(len(units))]
            row(f"{name}, blocks of {size} ({len(units)} units, {len(set(groups))} sheets)", climate(count_endings(units), generator, groups=groups))

    sizes = [int(n) for n in count_endings(configs["hand 1, herbal A, by sheets"][0]).sum(1)]
    names = first_texts(sum(sizes))
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan_climate, [(name, sizes) for name in names]) if r]
    print(f"  {len(rows)} period texts (first of every language group), blocks of the sizes of the hand 1 sheets, 15 commonest last-two-letter endings + other")
    for label, pick in (("5 %", lambda c: sorted(c)[len(c) // 20]), ("median", statistics.median), ("95 %", lambda c: sorted(c)[-len(c) // 20 - 1])):
        row(f"  texts, {label}", {key: pick([r[key] for r in rows if r[key] == r[key]]) for key in rows[0] if key != "noise"})
    print(f"  texts with the held-out arc share above 95 % of random orders: {sum(r['arc'] > r['arc95'] for r in rows)} of {len(rows)}; with neighbours 2 sd above random orders: {sum(r['next_z'] > 2 for r in rows)}; with a ring under 0.35 (raw): {sum(r['ring'] < 0.35 for r in rows)}")


def units_of(pages: list, wanted, by_sheet: bool) -> tuple[list[list[str]], list]:
    """
    Endings of the words of every unit of 150+ words, and the sheet every unit lies on.
    """
    units = defaultdict(list)
    sheets = {}
    for p in pages:
        if wanted(p):
            key = (p.quire, p.sheet) if by_sheet else p.name
            units[key].extend(parts(w)[2] for w in p.words)
            sheets[key] = (p.quire, p.sheet)
    keys = [key for key, unit in units.items() if len(unit) >= UNIT]
    return [units[key] for key in keys], [sheets[key] for key in keys]


def split_units(groups: list) -> list[numpy.ndarray]:
    """
    Two halves of the units, whole sheets alternating, so that no sheet lies in both.
    """
    place = {g: i for i, g in enumerate(dict.fromkeys(groups))}
    side = numpy.array([place[g] % 2 for g in groups])
    return [side == 0, side == 1]


def count_endings(units: list[list[str]], features: tuple[str, ...] = WHEEL) -> numpy.ndarray:
    index = {f: i for i, f in enumerate(features)}
    counts = numpy.zeros((len(units), len(features)), dtype=int)
    for u, unit in enumerate(units):
        for value in unit:
            counts[u, index.get(value, len(features) - 1)] += 1
    return counts


def header() -> None:
    print(f"  {'':<52}{'ax1':>6}{'ax2':>6}{'ax3':>6}{'e2/e1':>7}{'e3/e1':>7}{'ring':>7}{'scaled':>7}{'gap':>5}{'arc':>7}{'random':>8}{'95 %':>6}{'sd':>6}{'next':>7}{'random':>8}{'sd':>6}")


def row(label: str, r: dict, sd: dict | None = None) -> None:
    text = f"  {label:<52}{r['ax1']:>6.1f}{r['ax2']:>6.1f}{r['ax3']:>6.1f}{r['e2']:>7.2f}{r['e3']:>7.2f}{r['ring']:>7.2f}{r['scaled']:>7.2f}{r['gap']:>5.0f}{r['arc']:>7.2f}{r['arc_random']:>8.2f}{r['arc95']:>6.2f}{r['arc_z']:>+6.1f}{r['next']:>7.2f}{r['next_random']:>8.2f}{r['next_z']:>+6.1f}"
    if sd:
        text += f"   (sd of runs: ring {sd['ring']:.2f}, gap {sd['gap']:.0f}, arc {sd['arc']:.2f}, next {sd['next']:.2f}, e2/e1 {sd['e2']:.2f})"
    print(text, flush=True)


def average(results: list[dict]) -> dict:
    return {key: float(numpy.mean([r[key] for r in results])) for key in results[0] if key != "noise"}


def spread(results: list[dict]) -> dict:
    with numpy.errstate(invalid="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return {key: float(numpy.nanstd([r[key] for r in results])) for key in ("ring", "gap", "arc", "next", "e2")}


def spectrum(counts: numpy.ndarray) -> tuple[numpy.ndarray, numpy.ndarray, numpy.ndarray, numpy.ndarray]:
    profile = numpy.sqrt(counts / counts.sum(1, keepdims=True))
    u, s, vt = numpy.linalg.svd(profile - profile.mean(0), full_matrices=False)
    return s**2 / (len(counts) - 1), u, s, vt


def deal(counts: numpy.ndarray, generator: numpy.random.Generator) -> numpy.ndarray:
    pool = numpy.repeat(numpy.arange(counts.shape[1]), counts.sum(0))
    generator.shuffle(pool)
    edges = numpy.cumsum(counts.sum(1))[:-1]
    return numpy.array([numpy.bincount(piece, minlength=counts.shape[1]) for piece in numpy.split(pool, edges)])


def climate(counts: numpy.ndarray, generator: numpy.random.Generator, noise: numpy.ndarray | None = None, deals: int = 60, groups: list | None = None) -> dict:
    variance, u, s, _ = spectrum(counts)
    halves = split_units(groups if groups is not None else list(range(len(counts))))
    if noise is None:
        noise = numpy.array([spectrum(deal(counts, generator))[0] for _ in range(deals)]).mean(0)
    excess = numpy.maximum(variance - noise, 0)
    raw = numpy.linalg.norm(u[:, :2] * s[:2], axis=1)
    scaled = numpy.linalg.norm(u[:, :2], axis=1)
    angles = numpy.sort(numpy.arctan2(u[:, 1] * s[1], u[:, 0] * s[0]))
    share, random_share, random95, z = arcs(counts, halves, generator)
    beside, beside_random, beside_z = neighbours(counts, halves, generator)
    real = variance[0] > 2 * noise[0]
    return {
        "ax1": variance[0] / noise[0],
        "ax2": variance[1] / noise[1],
        "ax3": variance[2] / noise[2],
        "e2": excess[1] / excess[0] if real else math.nan,
        "e3": excess[2] / excess[0] if real else math.nan,
        "ring": raw.std() / raw.mean(),
        "scaled": scaled.std() / scaled.mean(),
        "gap": float(numpy.degrees(numpy.diff(numpy.append(angles, angles[0] + 2 * math.pi)).max())),
        "arc": share,
        "arc_random": random_share,
        "arc95": random95,
        "arc_z": z,
        "next": beside,
        "next_random": beside_random,
        "next_z": beside_z,
        "trace": variance.sum(),
        "noise": noise,
    }


def elevated(counts: numpy.ndarray) -> numpy.ndarray:
    share = counts.sum(0) / counts.sum()
    expected = counts.sum(1, keepdims=True) * share
    return counts - expected > numpy.sqrt(expected * (1 - share))


def runs(raised: numpy.ndarray, order: numpy.ndarray) -> numpy.ndarray:
    turned = raised[:, order]
    starts = (turned & ~numpy.roll(turned, 1, axis=1)).sum(1)
    return numpy.where(turned.all(1), 1, starts)


def arc_search(raised: numpy.ndarray, counts: numpy.ndarray, generator: numpy.random.Generator, restarts: int = 3) -> numpy.ndarray:
    size = raised.shape[1]
    _, _, _, vt = spectrum(counts)
    starts = [numpy.argsort(numpy.arctan2(vt[1], vt[0]))] + [generator.permutation(size) for _ in range(restarts)]
    return min((climb(order, lambda o: runs(raised, o).sum()) for order in starts), key=lambda pair: pair[1])[0]


def arcs(counts: numpy.ndarray, halves: list[numpy.ndarray], generator: numpy.random.Generator, orders: int = 200) -> tuple[float, float, float, float]:
    raised = elevated(counts)
    size = raised.shape[1]
    usable = (raised.sum(1) >= 2) & (raised.sum(1) <= size - 2)
    found = 0.0
    randoms = numpy.zeros(orders)
    for train, test in ((0, 1), (1, 0)):
        order = arc_search(raised[halves[train]], counts[halves[train]], generator)
        held = raised[halves[test] & usable]
        if not len(held):
            continue
        found += (runs(held, order) == 1).mean() / 2
        randoms += numpy.array([(runs(held, generator.permutation(size)) == 1).mean() for _ in range(orders)]) / 2
    return found, randoms.mean(), float(numpy.quantile(randoms, 0.95)), (found - randoms.mean()) / max(randoms.std(), 1e-9)


def climb(order: numpy.ndarray, cost) -> tuple[numpy.ndarray, float]:
    order = order.copy()
    value = cost(order)
    improved = True
    while improved:
        improved = False
        for i in range(len(order)):
            for j in range(i + 1, len(order)):
                order[i], order[j] = order[j], order[i]
                new = cost(order)
                if new < value - 1e-12:
                    value, improved = new, True
                else:
                    order[i], order[j] = order[j], order[i]
    return order, value


def neighbours(counts: numpy.ndarray, halves: list[numpy.ndarray], generator: numpy.random.Generator, orders: int = 200) -> tuple[float, float, float]:
    """
    Favour of an ending in a unit = its count above the expected one in binomial sd; correlation of the favours of
    two endings over the units; a circle is searched in which neighbours correlate, and scored on the other units.
    """
    share = counts.sum(0) / counts.sum()
    expected = counts.sum(1, keepdims=True) * share
    favour = (counts - expected) / numpy.sqrt(numpy.maximum(expected * (1 - share), 1e-9))
    with numpy.errstate(invalid="ignore", divide="ignore"):
        tables = [numpy.nan_to_num(numpy.corrcoef(favour[half].T)) for half in halves]
    size = counts.shape[1]
    along = lambda table, order: float(table[order, numpy.roll(order, -1)].mean())
    found = 0.0
    randoms = numpy.zeros(orders)
    for train, test in ((0, 1), (1, 0)):
        best = min((climb(generator.permutation(size), lambda order: -along(tables[train], order)) for _ in range(3)), key=lambda pair: pair[1])[0]
        found += along(tables[test], best) / 2
        randoms += numpy.array([along(tables[test], generator.permutation(size)) for _ in range(orders)]) / 2
    return found, float(randoms.mean()), (found - randoms.mean()) / max(randoms.std(), 1e-9)


def planted(sizes: numpy.ndarray, shares: numpy.ndarray, mode: str, strength: float, groups: list, generator: numpy.random.Generator) -> numpy.ndarray:
    """
    Counts of endings by a planted climate, one setting per sheet: "wheel" raises WINDOW neighbours of the
    WHEEL order by the factor `strength`; "families" gives each run of four endings of that order a common
    log-normal favour of width `strength`; "habits" gives every ending its own.
    """
    features = len(shares)
    place = {g: i for i, g in enumerate(dict.fromkeys(groups))}
    sheet = numpy.array([place[g] for g in groups])
    if mode == "wheel":
        weights = numpy.ones((len(place), features))
        position = generator.integers(features, size=len(place))
        for step in range(WINDOW):
            weights[numpy.arange(len(place)), (position + step) % features] = strength
    elif mode == "families":
        weights = numpy.repeat(numpy.exp(strength * generator.standard_normal((len(place), features // 4))), 4, axis=1)
    else:
        weights = numpy.exp(strength * generator.standard_normal((len(place), features)))
    chance = shares * weights[sheet]
    chance /= chance.sum(1, keepdims=True)
    return numpy.array([generator.multinomial(n, p) for n, p in zip(sizes, chance)])


def calibrate(mode: str, target: float, sizes: numpy.ndarray, shares: numpy.ndarray, noise: float, groups: list, generator: numpy.random.Generator) -> float:
    low, high = (1.0, 30.0) if mode == "wheel" else (0.0, 3.0)
    for _ in range(12):
        middle = math.sqrt(low * high) if mode == "wheel" else (low + high) / 2
        excess = statistics.fmean(spectrum(planted(sizes, shares, mode, middle, groups, generator))[0].sum() for _ in range(8)) - noise
        low, high = (middle, high) if excess < target else (low, middle)
    return (low + high) / 2


def scan_climate(job: tuple[str, list[int]]) -> dict | None:
    name, sizes = job
    words = quick_text(name, sum(sizes))
    if len(words) < sum(sizes):
        return None
    endings = [w[-2:] for w in words]
    features = tuple(e for e, _ in Counter(endings).most_common(15)) + ("other",)
    feed = iter(endings)
    units = [[next(feed) for _ in range(size)] for size in sizes]
    return climate(count_endings(units, features), numpy.random.default_rng(len(name)), deals=20)


def t2(rng: random.Random) -> None:
    generator = numpy.random.default_rng(rng.randrange(10**9))
    pages = voynich_pages()
    print(f"  top {TOP} words, blocks of {BLOCK}: d = clustering in neighbouring blocks (1 = coin toss); even = d within 95 % of random placement;")
    print("  below = d more than 2 sd under what core x ending of the other words predict; marks = even and below; r = correlation with the other words of the ending")
    tables = {}
    for hand in ("1", "2", "3"):
        words = [w for p in pages if p.hand == hand for w in p.words]
        tables[hand] = uneven(words, generator)
        report_uneven(f"Voynich hand {hand}", tables[hand], words, generator)
        ranks = {"".join(w): (i + 1, r) for i, (w, r) in enumerate(tables[hand].items())}
        print("     candidates of the document: " + "; ".join(f"{name} rank {ranks[name][0]}, d {ranks[name][1]['d']:.2f}, predicted {ranks[name][1]['predicted']:.2f} (z {ranks[name][1]['z']:+.1f}), {'even' if ranks[name][1]['even'] else 'not even'}, r {ranks[name][1]['r']:+.2f}" if name in ranks else f"{name} not in the top {TOP}" for name in CANDIDATES))
    common = [w for w in tables["2"] if w in tables["3"]]
    for key in ("d", "z", "r"):
        a, b = [tables["2"][w][key] for w in common], [tables["3"][w][key] for w in common]
        keep = [i for i in range(len(common)) if not math.isnan(a[i]) and not math.isnan(b[i])]
        print(f"  hands 2 and 3, {len(keep)} words in both top lists: rank correlation of {key} {rank_correlation([a[i] for i in keep], [b[i] for i in keep]):+.2f}")
    for key in ("even", "below", "marks"):
        two, three = {w for w in common if tables["2"][w][key]}, {w for w in common if tables["3"][w][key]}
        print(f"  {key}: hand 2 {len(two)}, hand 3 {len(three)}, both {len(two & three)} ({' '.join(''.join(w) for w in sorted(two & three))}); expected if unrelated {len(two) * len(three) / max(len(common), 1):.1f}")

    texts = generated(("gen_e", "gen_d", "M2 cipher, Latin", "M2 cipher, Italian"))
    for name in ("gen_e", "gen_d"):
        words = flat(texts[name])[:11_000]
        report_uneven(name, uneven(words, generator), words, generator)
    words = [w for p in pages if p.hand == "3" for w in p.words]
    mixed = rng.sample(words, len(words))
    report_uneven("hand 3, words shuffled", uneven(mixed, generator), mixed, generator)

    for name, source in (("M2 cipher, Latin", LATIN), ("M2 cipher, Italian", ITALIAN)):
        words = flat(texts[name])
        plain = [w for w in read_text(source) if w]
        frequent = {w for w, _ in Counter(plain).most_common(200)}
        from_mark = defaultdict(list)
        for written, original in zip(words, plain):
            from_mark[written].append(original in frequent)
        words = words[:11_000]
        table = uneven(words, generator)
        marks = {w for w in table if statistics.fmean(from_mark[w]) >= 0.9}
        report_uneven(name, table, words, generator, marks)

    words = flat(texts["gen_e"])[:11_000]
    ranked = [w for w, _ in Counter(words).most_common(60)]
    hits = evens = false = 0
    for run in range(RUNS):
        chosen = ranked[30 + run % 6 : 60 : 8]
        places = rng.sample(range(len(words)), int(0.065 * len(words)))
        doped = list(words)
        for index, place in enumerate(places):
            doped[place] = chosen[min(int(4 * (index / len(places)) ** 1.3), 3)]
        table = uneven(doped, generator)
        if run == 0:
            report_uneven("gen_e + 4 fixed words put in evenly (6.5 % of places, 1 to 2.5 % each)", table, doped, generator, set(chosen))
        hits += sum(table[w]["marks"] for w in chosen)
        evens += sum(table[w]["even"] for w in chosen)
        false += sum(r["marks"] for w, r in table.items() if w not in chosen)
    print(f"     {RUNS} such plantings: planted words flagged as marks {hits} of {4 * RUNS} (even {evens}); other words flagged {false / RUNS:.1f} per text")

    names = first_texts(12_000, every=True)
    with Pool(4) as pool:
        shares = [s for s in pool.imap_unordered(scan_even, names) if s is not None]
    shares.sort()
    print(f"  {len(shares)} period texts, first 11 000 words: share of the 20 commonest words that are even: 5 % {shares[len(shares) // 20]:.2f}, median {statistics.median(shares):.2f}, 95 % {shares[-len(shares) // 20 - 1]:.2f}")
    for hand in ("1", "2", "3"):
        words = [w for p in pages if p.hand == hand for w in p.words]
        own = even_share(words[:11_000], generator)
        print(f"     Voynich hand {hand}: {own:.2f}; texts at or under it: {sum(s <= own for s in shares)} of {len(shares)}")


def dispersion(rows: numpy.ndarray) -> numpy.ndarray:
    a, b = rows[:, :-1].astype(float), rows[:, 1:].astype(float)
    total = a + b
    used = total >= MINIMUM
    value = numpy.where(used, (a - b) ** 2 / numpy.where(total == 0, 1, total), 0.0)
    return numpy.where(used.sum(1) > 0, value.sum(1) / numpy.maximum(used.sum(1), 1), numpy.nan)


def uneven(words: list, generator: numpy.random.Generator, top: int = TOP, cut=None, simulations: int = 300) -> dict:
    cut = cut or (lambda w: parts(w)[1:])
    blocks = [words[i : i + BLOCK] for i in range(0, len(words) - BLOCK + 1, BLOCK)]
    types = [w for w, _ in Counter(w for block in blocks for w in block).most_common(top)]
    by_word = [Counter(block) for block in blocks]
    by_core = [Counter(cut(w)[0] for w in block) for block in blocks]
    by_ending = [Counter(cut(w)[1] for w in block) for block in blocks]
    even = numpy.full(len(blocks), 1 / len(blocks))
    table = {}
    for word in types:
        core, ending = cut(word)
        own = numpy.array([c[word] for c in by_word])
        rates = []
        others = []
        for counted, value in ((by_core, core), (by_ending, ending)):
            other = numpy.array([c[value] for c in counted]) - own
            others.append(other)
            rates.append(true_rate(other) if other.sum() >= 30 else numpy.ones(len(blocks)))
        rate = rates[0] * rates[1]
        predicted = dispersion(generator.multinomial(own.sum(), rate / rate.sum(), size=simulations))
        chance = dispersion(generator.multinomial(own.sum(), even, size=simulations))
        d = float(dispersion(own[None])[0])
        z = (d - numpy.nanmean(predicted)) / max(numpy.nanstd(predicted), 1e-9)
        limit = float(numpy.nanquantile(chance, 0.95))
        table[word] = {
            "count": int(own.sum()),
            "d": d,
            "predicted": float(numpy.nanmean(predicted)),
            "z": float(z),
            "even": d <= limit,
            "below": z <= -2,
            "marks": d <= limit and z <= -2,
            "r": float(numpy.corrcoef(own, others[1])[0, 1]) if others[1].sum() >= 30 else math.nan,
        }
    return table


def true_rate(counts: numpy.ndarray) -> numpy.ndarray:
    """
    Block counts pulled to their mean so that their spread is the spread above coin-toss noise.
    """
    mean = counts.mean()
    kept = max(counts.var() - mean, 0.0) / max(counts.var(), 1e-9)
    return numpy.maximum(mean + math.sqrt(kept) * (counts - mean), 0.0) + 1e-9


def report_uneven(label: str, table: dict, words: list, generator: numpy.random.Generator, marks: set | None = None) -> None:
    rows = list(table.values())
    values = [r["d"] for r in rows]
    bins = [sum(low <= v < high for v in values) for low, high in ((0, 1.15), (1.15, 1.4), (1.4, 1.8), (1.8, 2.5), (2.5, 99))]
    name = lambda w: "".join(w) if isinstance(w, tuple) else w
    listed = lambda key: " ".join(f"{name(w)}({r['d']:.2f}/{r['predicted']:.2f})" for w, r in table.items() if r[key])
    print(f"\n  {label}: {len(words)} words; d of the top 20: {statistics.fmean(values[:20]):.2f}, predicted from parts {statistics.fmean(r['predicted'] for r in rows[:20]):.2f}; median z {statistics.median(r['z'] for r in rows):+.2f}; median r {statistics.median(r['r'] for r in rows if not math.isnan(r['r'])):+.2f}")
    print(f"     d under 1.15 / to 1.4 / to 1.8 / to 2.5 / above: {' / '.join(map(str, bins))}; even: top 20 {sum(r['even'] for r in rows[:20])}, top {len(rows)} {sum(r['even'] for r in rows)}; below parts {sum(r['below'] for r in rows)}; marks {sum(r['marks'] for r in rows)}")
    print(f"     marks (d / predicted): {listed('marks') or 'none'}")
    print(f"     even (d / predicted): {listed('even') or 'none'}")
    if marks is not None:
        inside = [w for w in table if w in marks]
        flagged = [w for w in table if table[w]["marks"]]
        print(f"     planted marks among the top {len(rows)}: {len(inside)}; flagged as marks {len(flagged)}, of them planted {sum(w in marks for w in flagged)}; planted that are even {sum(table[w]['even'] for w in inside)}, below parts {sum(table[w]['below'] for w in inside)}")
        if inside and len(inside) < len(rows):
            rest = [w for w in table if w not in marks]
            print(f"     planted / other words: median d {statistics.median(table[w]['d'] for w in inside):.2f} / {statistics.median(table[w]['d'] for w in rest):.2f}; median z {statistics.median(table[w]['z'] for w in inside):+.2f} / {statistics.median(table[w]['z'] for w in rest):+.2f}")


def rank_correlation(a: list[float], b: list[float]) -> float:
    ranks = lambda values: [sorted(values).index(v) for v in values]
    return statistics.correlation(ranks(a), ranks(b)) if len(a) > 2 else math.nan


def even_share(words: list, generator: numpy.random.Generator, top: int = 20) -> float:
    blocks = [Counter(words[i : i + BLOCK]) for i in range(0, len(words) - BLOCK + 1, BLOCK)]
    types = [w for w, _ in Counter(words).most_common(top)]
    chance = numpy.full(len(blocks), 1 / len(blocks))
    even = 0
    for word in types:
        own = numpy.array([c[word] for c in blocks])
        limit = numpy.nanquantile(dispersion(generator.multinomial(own.sum(), chance, size=200)), 0.95)
        even += dispersion(own[None])[0] <= limit
    return even / top


def scan_even(name: str) -> float | None:
    words = quick_text(name, 11_000)
    if len(words) < 11_000:
        return None
    return even_share(words, numpy.random.default_rng(len(name)))


def t3(rng: random.Random) -> None:
    generator = numpy.random.default_rng(rng.randrange(10**9))
    pages = voynich_pages()
    print("  first: sorted shares of the 8 kinds of beginning after every key; distance of the rows from one common sorted profile, against rows drawn from that profile (a clean table only reorders the columns)")
    print("  then: gain in bits, held out on even pages, from the digit before (g1), two before (g2), g1 at pairs 1-2, 3-4 of the line (in) and at pairs 2-3, 4-5 (across); train = objective reached on odd pages;")
    print("  g1 with no relabelling = the same gain when the kind of beginning itself is the digit (what repeating the kind of beginning gives without any table)")
    texts = {f"Voynich hand {hand}": [p.lines for p in pages if p.hand == hand and p.lines] for hand in ("1", "2", "3")}
    for name, text in texts.items():
        report_profile(name, text, generator)
        result = unkey(text, generator)
        show_unkey(name, result)
        nulls = [unkey(seam_chain(text, rng), generator) for _ in range(6)]
        show_unkey("  seam chain inside the page (mean of 6)", {k: statistics.fmean(n[k] for n in nulls) for k in result}, max(n["g1"] for n in nulls))
        mixed = [unkey([[rng.sample(line, len(line)) for line in page] for page in text], generator) for _ in range(3)]
        show_unkey("  words shuffled inside the line (mean of 3)", {k: statistics.fmean(n[k] for n in mixed) for k in result}, max(n["g1"] for n in mixed))

    recipe = generated(("gen_e",))["gen_e"]
    lines = [line for p in recipe for line in p]
    as_pages = [lines[i : i + 30] for i in range(0, len(lines), 30)]
    report_profile("gen_e", as_pages, generator)
    show_unkey("gen_e (no content)", unkey(as_pages, generator))
    nulls = [unkey(seam_chain(as_pages, rng), generator) for _ in range(3)]
    show_unkey("  seam chain inside the page (mean of 3)", {k: statistics.fmean(n[k] for n in nulls) for k in nulls[0]}, max(n["g1"] for n in nulls))
    for source in (LATIN, ITALIAN):
        for errors in (0.0, 0.2):
            text, digits, table = plant_key(as_pages, source, errors, rng)
            label = f"planted M4, {source.split('_')[0]}, wrong words {errors:.0%}"
            report_profile(label, text, generator)
            result = unkey(text, generator, digits, table)
            show_unkey(label, result)
            print(f"     digits read right on even pages: {result['read']:.0%} (a random key reads {result['read_random']:.0%}); the true key: train {result['true_train']:.3f}, g1 {result['true_g1']:.3f}, g2 {result['true_g2']:.3f}")


def key_of(word: Word) -> int:
    return {"y": 0, "n": 1, "l": 2, "r": 3, "s": 3}.get(word[-1], 4)


def carrier_of(word: Word) -> int:
    first = word[0]
    if first == "q":
        return 0
    if first == "o":
        return 1
    if first in GALLOWS:
        return 2
    return {"ch": 3, "sh": 3, "d": 4, "a": 5, "l": 6}.get(first, 7)


def encode(pages: list) -> dict:
    """
    Counts of pairs of states (key x carrier) one and two words apart inside lines, and one apart by alignment.
    """
    size = len(KEYS) * 8
    out = {name: numpy.zeros((size, size)) for name in ("one", "two", "in", "across")}
    states = []
    for page in pages:
        for line in page:
            row = [(5 if i == 0 else key_of(line[i - 1])) * 8 + carrier_of(word) for i, word in enumerate(line)]
            states += row
            for i in range(len(row) - 1):
                out["one"][row[i], row[i + 1]] += 1
                out["across" if i % 2 else "in"][row[i], row[i + 1]] += 1
            for i in range(len(row) - 2):
                out["two"][row[i], row[i + 2]] += 1
    out["state"] = numpy.array(states)
    return out


def digit_table(key: numpy.ndarray, pairs: numpy.ndarray) -> numpy.ndarray:
    choice = numpy.eye(8)[key.reshape(-1)]
    return choice.T @ pairs @ choice


def information(table: numpy.ndarray) -> float:
    total = table.sum()
    expected = table.sum(1, keepdims=True) * table.sum(0, keepdims=True) / total
    used = table > 0
    return float((table[used] / total * numpy.log2(table[used] / expected[used])).sum())


def objective(key: numpy.ndarray, data: dict) -> float:
    return information(digit_table(key, data["one"])) + information(digit_table(key, data["two"]))


def search_key(data: dict, generator: numpy.random.Generator, restarts: int = 8) -> tuple[numpy.ndarray, float]:
    best, best_value = None, -1.0
    for _ in range(restarts):
        key = numpy.array([generator.permutation(8) for _ in KEYS])
        key[0] = numpy.arange(8)
        value = objective(key, data)
        improved = True
        while improved:
            improved = False
            for k in range(1, len(KEYS)):
                for i in range(8):
                    for j in range(i + 1, 8):
                        key[k, i], key[k, j] = key[k, j], key[k, i]
                        new = objective(key, data)
                        if new > value + 1e-12:
                            value, improved = new, True
                        else:
                            key[k, i], key[k, j] = key[k, j], key[k, i]
        if value > best_value:
            best, best_value = key.copy(), value
    return best, best_value


def held_gain(train: numpy.ndarray, test: numpy.ndarray) -> float:
    if not test.sum() or not train.sum():
        return math.nan
    conditional = (train + 0.5) / (train + 0.5).sum(1, keepdims=True)
    single = (train.sum(0) + 0.5) / (train.sum() + 4)
    return float((test * numpy.log2(conditional / single)).sum() / test.sum())


def gains(key: numpy.ndarray, train: dict, test: dict) -> dict:
    names = {"g1": "one", "g2": "two", "in": "in", "across": "across"}
    return {name: held_gain(digit_table(key, train[pairs]), digit_table(key, test[pairs])) for name, pairs in names.items()}


def unkey(pages: list, generator: numpy.random.Generator, digits: list | None = None, table: numpy.ndarray | None = None) -> dict:
    train, test = encode(pages[1::2]), encode(pages[::2])
    key, value = search_key(train, generator)
    same = numpy.tile(numpy.arange(8), (len(KEYS), 1))
    result = {"train": value, **gains(key, train, test), "plain": gains(same, train, test)["g1"]}
    if digits is not None:
        truth = numpy.array([d for page in digits[::2] for line in page for d in line])
        result["read"] = read_right(key.reshape(-1)[test["state"]], truth)
        guesses = []
        for _ in range(10):
            other = numpy.array([generator.permutation(8) for _ in KEYS])
            guesses.append(read_right(other.reshape(-1)[test["state"]], truth))
        result["read_random"] = statistics.fmean(guesses)
        true = gains(table, train, test)
        result.update({"true_train": objective(table, train), "true_g1": true["g1"], "true_g2": true["g2"]})
    return result


def read_right(read: numpy.ndarray, truth: numpy.ndarray) -> float:
    known = truth >= 0
    confusion = numpy.zeros((5, 8))
    numpy.add.at(confusion, (truth[known], read[known]), 1)
    best = max(sum(confusion[i, p[i]] for i in range(5)) for p in itertools.permutations(range(8), 5))
    return best / known.sum()


def show_unkey(label: str, r: dict, highest: float | None = None) -> None:
    extra = f"   highest g1 {highest:+.3f}" if highest is not None else ""
    print(f"  {label:<46} train {r['train']:.3f}   g1 {r['g1']:+.3f}   g2 {r['g2']:+.3f}   in {r['in']:+.3f}   across {r['across']:+.3f}   g1 with no relabelling {r['plain']:+.3f}{extra}", flush=True)


def seam_chain(pages: list, rng: random.Random) -> list:
    """
    Every word drawn from the words of the same page that follow the same key (of the whole text when the page has none).
    """
    pools = defaultdict(list)
    for number, page in enumerate(pages):
        for line in page:
            for i, word in enumerate(line):
                key = 5 if i == 0 else key_of(line[i - 1])
                pools[key].append(word)
                pools[number, key].append(word)
    out = []
    for number, page in enumerate(pages):
        new_page = []
        for line in page:
            new_line = [rng.choice(pools[number, 5])]
            while len(new_line) < len(line):
                key = key_of(new_line[-1])
                new_line.append(rng.choice(pools.get((number, key)) or pools[key]))
            new_page.append(new_line)
        out.append(new_page)
    return out


def report_profile(label: str, pages: list, generator: numpy.random.Generator) -> None:
    table = numpy.bincount(encode(pages)["state"], minlength=48).reshape(6, 8)[:5].astype(float)
    sizes = table.sum(1)
    ordered = -numpy.sort(-table / sizes[:, None], axis=1)
    common = (ordered * sizes[:, None]).sum(0) / sizes.sum()
    distance = lambda rows: float((sizes[:, None] * (rows - common) ** 2 / numpy.maximum(common, 1e-9)).sum())
    drawn = []
    for _ in range(300):
        rows = numpy.array([generator.multinomial(int(n), common / common.sum()) / n for n in sizes])
        drawn.append(distance(-numpy.sort(-rows, axis=1)))
    tops = "  ".join(f"-{KEYS[k]} {ordered[k, 0]:.0%}/{ordered[k, 1]:.0%}/{ordered[k, 2]:.0%}" for k in range(5))
    print(f"\n  {label}: commonest three beginnings after {tops}")
    print(f"     distance from one sorted profile {distance(ordered):.0f}; rows drawn from it: mean {statistics.fmean(drawn):.0f}, highest {max(drawn):.0f}")


def plant_key(pages: list, source: str, errors: float, rng: random.Random) -> tuple[list, list, numpy.ndarray]:
    letters = [c for w in quick_text(source, 40_000) for c in w]
    alphabet = [c for c, _ in Counter(letters).most_common(25)]
    rng.shuffle(alphabet)
    square = {c: divmod(i, 5) for i, c in enumerate(alphabet)}
    stream = iter(d for c in letters if c in square for d in square[c])
    digit_rank = [d for d, _ in Counter(d for c in letters if c in square for d in square[c]).most_common()]
    words = [w for page in pages for line in page for w in line]
    after = defaultdict(Counter)
    pools = defaultdict(list)
    for page in pages:
        for line in page:
            for i, word in enumerate(line):
                key = 5 if i == 0 else key_of(line[i - 1])
                after[key][carrier_of(word)] += 1
                pools[key, carrier_of(word)].append(word)
                pools[carrier_of(word)].append(word)
    table = numpy.zeros((len(KEYS), 8), dtype=int)
    carrier_for = {}
    for key in range(len(KEYS)):
        ranked = [c for c, _ in after[key].most_common()] + [c for c in range(8) if c not in after[key]]
        for place, carrier in enumerate(ranked):
            table[key, carrier] = digit_rank[place] if place < 5 else place
            if place < 5:
                carrier_for[key, digit_rank[place]] = carrier
    out, truth = [], []
    for page in pages:
        new_page, page_truth = [], []
        for line in page:
            new_line, line_truth = [], []
            for i in range(len(line)):
                key = 5 if i == 0 else key_of(new_line[-1])
                digit = next(stream)
                if i % 2 == 0 and i == len(line) - 1:
                    next(stream)
                if rng.random() < errors:
                    new_line.append(rng.choice(words))
                    line_truth.append(-1)
                    continue
                carrier = carrier_for[key, digit]
                new_line.append(rng.choice(pools.get((key, carrier)) or pools[carrier]))
                line_truth.append(digit)
            new_page.append(new_line)
            page_truth.append(line_truth)
        out.append(new_page)
        truth.append(page_truth)
    return out, truth, table


def t4(rng: random.Random) -> None:
    generator = numpy.random.default_rng(rng.randrange(10**9))
    pages = voynich_pages()
    print("  share of the possible agreement above chance that two occurrences of a core (2-6 occurrences, different sheets) have in the ending: every ending its own class | best partition into 4, 5, 6 classes found on half of the cores, measured on the other half | random partitions of the same class sizes on the same half (mean, 95 %)")
    print("  a) all 16 endings, classes of any size")
    hands = {hand: [(c, e, f"{p.quire}{p.sheet}") for p in pages if p.hand == hand for _, c, e in [parts(w) for w in p.words]] for hand in ("1", "2", "3")}
    found = {hand: report_classes(f"Voynich hand {hand}", rows, WHEEL, generator) for hand, rows in hands.items()}
    for hand in ("1", "2", "3"):
        print(f"     hand {hand}, 5 classes on all cores: {show_classes(found[hand]['classes'], WHEEL)}")

    texts = generated(("gen_e", "M2 cipher, Latin", "M2 cipher, Italian"))
    template = Counter(split(w)[2] for w in flat(voynich_paragraphs("B")))
    ranked = ["".join(e) or "-" for e, _ in template.most_common()]
    truth = numpy.array([ranked.index(e) % 5 if e in ranked[:15] else 5 for e in WHEEL])
    made = {name: [(c, e, i // SHEET) for i, (_, c, e) in enumerate(parts(w) for w in flat(text))] for name, text in texts.items()}
    for name, rows in made.items():
        result = report_classes(name, rows, WHEEL, generator)
        if "M2" in name:
            used = truth < 5
            print(f"     known classes of the cipher: agreement above chance {kappa(truth, result['matrix'], result['pool']):.2f}; partition found (5 classes, all cores) against the known one, adjusted Rand {adjusted_rand(result['classes'][used], truth[used]):.2f}")

    print("  b) the 12 full endings only (n, l, r and no ending left out: they belong to the cut of the core), every class at least 2 endings")
    full = {hand: [r for r in rows if r[1] in FULL] for hand, rows in hands.items()}
    found = {hand: report_classes(f"Voynich hand {hand}", rows, FULL, generator, 2) for hand, rows in full.items()}
    for hand in ("1", "2", "3"):
        print(f"     hand {hand}, 4 classes on all cores: {show_classes(found[hand]['classes'], FULL)}")
    for a, b in (("2", "3"), ("3", "2"), ("1", "2"), ("2", "1")):
        matrix, pool = found[b]["matrix"], found[b]["pool"]
        randoms = [kappa(generator.permutation(found[a]["classes"]), matrix, pool) for _ in range(300)]
        print(f"     classes of hand {a} used on hand {b}: {kappa(found[a]['classes'], matrix, pool):.2f} (unmerged {kappa(numpy.arange(len(FULL)), matrix, pool):.2f}; random partitions {statistics.fmean(randoms):.2f}, 95 % {numpy.quantile(randoms, 0.95):.2f}); same partition as hand {b}'s own, adjusted Rand {adjusted_rand(found[a]['classes'], found[b]['classes']):.2f}")
    report_classes("gen_e", [r for r in made["gen_e"] if r[1] in FULL], FULL, generator, 2)
    for share in (1.0, 0.5, 0.25):
        rows, known = plant_classes(full["3"], share, rng)
        result = report_classes(f"hand 3 + classes, {share:.0%}", rows, FULL, generator, 2)
        print(f"     planted: 4 classes of 3 endings, every rare core has one and takes its ending from it in {share:.0%} of occurrences; the planted classes give {kappa(known, result['matrix'], result['pool']):.2f}; partition found against the planted one, adjusted Rand {adjusted_rand(result['classes'], known):.2f}")

    names = first_texts(11_000)
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan_classes, names) if r]
    print(f"  {len(rows)} period texts (first of every language group), 11 000 words, blocks of {SHEET}, ending = last two letters (15 commonest + other), stem = the rest (3+ letters)")
    for label, pick in (("5 %", lambda c: sorted(c)[len(c) // 20]), ("median", statistics.median), ("95 %", lambda c: sorted(c)[-len(c) // 20 - 1])):
        print(f"     {label:<8} unmerged {pick([r[0] for r in rows]):.2f}   5 classes held out {pick([r[1] for r in rows]):.2f}   random partitions {pick([r[2] for r in rows]):.2f}")
    print(f"     texts where the found classes beat 95 % of random partitions: {sum(r[1] > r[3] for r in rows)} of {len(rows)}; where merging lifts the agreement over the unmerged endings: {sum(r[1] > r[0] for r in rows)}")


def show_classes(classes: numpy.ndarray, features: tuple[str, ...]) -> str:
    groups = defaultdict(list)
    for i, c in enumerate(classes):
        groups[c].append(features[i])
    return " | ".join(" ".join(g) for g in groups.values())


def plant_classes(rows: list, share: float, rng: random.Random) -> tuple[list, numpy.ndarray]:
    order = rng.sample(range(len(FULL)), len(FULL))
    known = numpy.zeros(len(FULL), dtype=int)
    for place, ending in enumerate(order):
        known[ending] = place % 4
    seen = Counter(core for core, _, _ in rows)
    by_sheet = defaultdict(Counter)
    for _, ending, sheet in rows:
        by_sheet[sheet][ending] += 1
    of_core = {}
    out = []
    for core, ending, sheet in rows:
        if 2 <= seen[core] <= 6 and len(core) >= 3 and rng.random() < share:
            wanted = of_core.setdefault(core, rng.randrange(4))
            options = [FULL[i] for i in range(len(FULL)) if known[i] == wanted]
            ending = rng.choices(options, [by_sheet[sheet][e] + 1 for e in options])[0]
        out.append((core, ending, sheet))
    return out, known


def pair_matrix(occurrences: dict, features: tuple[str, ...], wanted=lambda core: True) -> tuple[numpy.ndarray, numpy.ndarray]:
    index = {f: i for i, f in enumerate(features)}
    matrix = numpy.zeros((len(features), len(features)))
    pool = numpy.zeros(len(features))
    for core, found in occurrences.items():
        if not 2 <= len(found) <= 6 or not wanted(core):
            continue
        for ending, _ in found:
            pool[index.get(ending, len(features) - 1)] += 1
        for (e1, s1), (e2, s2) in itertools.combinations(found, 2):
            if s1 != s2:
                i, j = index.get(e1, len(features) - 1), index.get(e2, len(features) - 1)
                matrix[i, j] += 1
                matrix[j, i] += 1
    return matrix, pool


def kappa(classes: numpy.ndarray, matrix: numpy.ndarray, pool: numpy.ndarray) -> float:
    same = classes[:, None] == classes[None, :]
    agreement = matrix[same].sum() / max(matrix.sum(), 1)
    chance = sum((pool[classes == c].sum() / pool.sum()) ** 2 for c in set(classes.tolist()))
    return (agreement - chance) / max(1 - chance, 1e-9)


def search_classes(matrix: numpy.ndarray, pool: numpy.ndarray, count: int, generator: numpy.random.Generator, least: int = 1, restarts: int = 12) -> numpy.ndarray:
    size = len(pool)
    best, best_value = None, -9.0
    for _ in range(restarts):
        classes = generator.permutation(numpy.arange(size) % count)
        value = kappa(classes, matrix, pool)
        improved = True
        while improved:
            improved = False
            for i in range(size):
                if (classes == classes[i]).sum() <= least:
                    continue
                for c in range(count):
                    kept = classes[i]
                    if c == kept:
                        continue
                    classes[i] = c
                    new = kappa(classes, matrix, pool)
                    if new > value + 1e-12:
                        value, improved = new, True
                    else:
                        classes[i] = kept
        if value > best_value:
            best, best_value = classes.copy(), value
    return best


def class_test(rows: list[tuple[str, str, object]], features: tuple[str, ...], generator: numpy.random.Generator, counts: tuple[int, ...] = (4, 5, 6), least: int = 1) -> dict:
    occurrences = defaultdict(list)
    for core, ending, sheet in rows:
        if len(core) >= 3:
            occurrences[core].append((ending, sheet))
    cores = sorted(c for c, found in occurrences.items() if 2 <= len(found) <= 6)
    halves = [set(cores[::2]), set(cores[1::2])]
    matrices = [pair_matrix(occurrences, features, lambda core, half=half: core in half) for half in halves]
    whole = pair_matrix(occurrences, features)
    plain = numpy.arange(len(features))
    out = {"pairs": int(whole[0].sum() / 2), "plain": kappa(plain, *whole), "matrix": whole[0], "pool": whole[1]}
    for count in counts:
        held, randoms = 0.0, numpy.zeros(100)
        for train, test in ((0, 1), (1, 0)):
            classes = search_classes(*matrices[train], count, generator, least)
            held += kappa(classes, *matrices[test]) / 2
            randoms += numpy.array([kappa(generator.permutation(classes), *matrices[test]) for _ in range(100)]) / 2
        out[count] = (held, float(randoms.mean()), float(numpy.quantile(randoms, 0.95)))
    out["classes"] = search_classes(*whole, 5 if least == 1 else 4, generator, least)
    return out


def report_classes(label: str, rows: list, features: tuple[str, ...], generator: numpy.random.Generator, least: int = 1) -> dict:
    result = class_test(rows, features, generator, (4, 5, 6), least)
    cells = "   ".join(f"{count} classes {result[count][0]:.2f} (random {result[count][1]:.2f}, 95 % {result[count][2]:.2f})" for count in (4, 5, 6))
    print(f"  {label:<24}{result['pairs']:>6} pairs   unmerged {result['plain']:.2f}   {cells}", flush=True)
    return result


def adjusted_rand(a: numpy.ndarray, b: numpy.ndarray) -> float:
    pairs = list(itertools.combinations(range(len(a)), 2))
    same_a = numpy.array([a[i] == a[j] for i, j in pairs])
    same_b = numpy.array([b[i] == b[j] for i, j in pairs])
    both, expected = (same_a & same_b).sum(), same_a.sum() * same_b.sum() / len(pairs)
    highest = (same_a.sum() + same_b.sum()) / 2
    return float((both - expected) / max(highest - expected, 1e-9))


def scan_classes(name: str) -> tuple[float, float, float, float] | None:
    words = quick_text(name, 11_000)
    if len(words) < 11_000:
        return None
    features = tuple(e for e, _ in Counter(w[-2:] for w in words if len(w) >= 5).most_common(15)) + ("other",)
    rows = [(w[:-2], w[-2:], i // SHEET) for i, w in enumerate(words) if len(w) >= 5]
    result = class_test(rows, features, numpy.random.default_rng(len(name)), (5,))
    return result["plain"], result[5][0], result[5][1], result[5][2]


def t5(rng: random.Random) -> None:
    generator = numpy.random.default_rng(rng.randrange(10**9))
    texts = generated(("gen_e", "gen_e A"))
    print("  lines under the same margin glyph against lines under different glyphs (mean likeness of line pairs), glyphs permuted among the lines (f49v) or among the blocks of lines that follow a glyph (f76r)")
    for page, blocks, source in (("f49v", False, "gen_e A"), ("f76r", True, "gen_e")):
        lines, glyphs, block = keyed_lines(page, blocks)
        places = dict(zip(block, glyphs))
        print(f"\n  {page}: {len(lines)} lines under a glyph, {len(places)} glyph places; glyphs: " + " ".join(f"{g}×{n}" for g, n in Counter(places.values()).most_common()))
        labels = numpy.array([sorted(set(glyphs)).index(g) for g in glyphs])
        block_of = numpy.array(block)
        for name in LIKENESS:
            value, p, pairs = key_contrast(likeness_matrix(lines, name), labels, block_of, generator, 5000)
            print(f"     {name:<28} same {value[0]:.3f}  different {value[1]:.3f}  ({pairs} same pairs)   p {p:.3f}")
        pool = flat(texts[source])
        by_ending, by_core = defaultdict(list), defaultdict(list)
        for word in pool:
            by_ending[parts(word)[2]].append(word)
            by_core[split(word)[1]].append(word)
        common = [c for c, _ in Counter(split(w)[1] for w in pool).most_common(12)]
        for kind, name in (("endings", "ending profile (cosine)"), ("cores", "shared cores (Jaccard)")):
            cells = []
            for strength in (0.25, 0.5, 0.75, 1.0):
                seen = 0
                for _ in range(60):
                    palette = {}
                    for glyph in set(glyphs):
                        if kind == "endings":
                            start = rng.randrange(len(WHEEL))
                            palette[glyph] = [w for step in range(WINDOW) for w in by_ending[WHEEL[(start + step) % len(WHEEL)]]] or pool
                        else:
                            palette[glyph] = [w for c in rng.sample(common, 3) for w in by_core[c]]
                    made = [[rng.choice(palette[glyph]) if rng.random() < strength else rng.choice(pool) for _ in line] for line, glyph in zip(lines, glyphs)]
                    seen += key_contrast(likeness_matrix(made, name), labels, block_of, generator, 200)[1] < 0.05
                cells.append(f"{strength:.2f}: {seen / 60:.0%}")
            print(f"     planted palette of {kind} by glyph ({source} words): share of words taken from the palette -> runs seen at p < 0.05: " + ", ".join(cells))
    print("\n  f66r: the column has 34 glyphs and the page 20 lines of text; the transliteration gives the column as a separate run of loci, so glyph and line cannot be paired. Not computed.")


def merged(word: Word) -> Word:
    return tuple(MERGE.get(g, g) for g in word)


def cosine(a: Counter, b: Counter) -> float:
    return sum(a[k] * b[k] for k in a) / math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values()))


LIKENESS = {
    "shared cores (Jaccard)": lambda a, b: len(a[0] & b[0]) / len(a[0] | b[0]),
    "ending profile (cosine)": lambda a, b: cosine(a[1], b[1]),
    "first word (1 - distance)": lambda a, b: 1 - edit_distance(a[2], b[2]) / max(len(a[2]), len(b[2])),
    "first glyph the same": lambda a, b: float(a[2][0] == b[2][0]),
}


def likeness_matrix(lines: list[list[Word]], name: str) -> numpy.ndarray:
    seen = [({split(w)[1] for w in line}, Counter(split(w)[2] for w in line), line[0]) for line in lines]
    return numpy.array([[LIKENESS[name](a, b) for b in seen] for a in seen])


def keyed_lines(page: str, blocks: bool) -> tuple[list[list[Word]], list[str], list[int]]:
    text = iter(next(p for p in voynich_pages() if p.name == page).lines)
    lines, glyphs, block = [], [], []
    glyph, number, inside = None, 0, False
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            inside = header.group(1) == page
            continue
        locus = LOCUS.match(raw)
        if not inside or not locus:
            continue
        if locus.group(4) == "L":
            glyph = re.sub(r"<[^>]*>", "", locus.group(6)).strip()
            number += 1
        elif locus.group(4) == "P":
            line = [merged(w) for w in next(text)]
            if "<%>" in locus.group(6) and blocks:
                glyph = None
            if glyph is not None:
                lines.append(line)
                glyphs.append(glyph)
                block.append(number)
            if not blocks:
                glyph = None
    return lines, glyphs, block


def key_contrast(matrix: numpy.ndarray, labels: numpy.ndarray, block: numpy.ndarray, generator: numpy.random.Generator, shuffles: int) -> tuple[tuple[float, float], float, int]:
    upper = numpy.triu(numpy.ones_like(matrix, dtype=bool), 1) & (block[:, None] != block[None, :])
    places = sorted(set(block.tolist()))
    of_place = numpy.array([places.index(b) for b in block])
    place_label = numpy.array([labels[numpy.argmax(of_place == i)] for i in range(len(places))])

    def contrast(marks: numpy.ndarray) -> tuple[float, float, int]:
        same = (marks[:, None] == marks[None, :]) & upper
        return matrix[same].mean(), matrix[upper & ~same].mean(), int(same.sum())

    inside, outside, pairs = contrast(labels)
    higher = 0
    for _ in range(shuffles):
        a, b, _ = contrast(generator.permutation(place_label)[of_place])
        higher += a - b >= inside - outside - 1e-12
    return (inside, outside), (higher + 1) / (shuffles + 1), pairs


def t6(rng: random.Random) -> None:
    generator = numpy.random.default_rng(rng.randrange(10**9))
    orders = numpy.array([(0,) + p for p in itertools.permutations(range(1, 8))])
    paragraphs = read_initials()
    print("  lines 2+ of paragraphs, the 8 commonest first glyphs; step = share of the transitions between different glyphs that go one or two places on along the circle, minus the share expected from the frequencies of the glyphs; order found on every other paragraph, measured on the rest")
    columns = {f"Voynich {language}": [[g for g, _ in p[1:]] for _, lang, p in paragraphs if lang == language and len(p) >= 3] for language in ("A", "B")}
    recipe = generated(("gen_e",))["gen_e"]
    columns["gen_e (avoidance only)"] = [[line[0][0] for line in p[1:]] for p in recipe if len(p) >= 3]
    for name, column in columns.items():
        glyphs = [g for g, _ in Counter(g for c in column for g in c).most_common(8)]
        coded = [[glyphs.index(g) if g in glyphs else -1 for g in c] for c in column]
        table = transitions(coded)
        coupling = plain_information(table)
        same = numpy.trace(table) / table.sum()
        share = table.sum(1) / table.sum()
        best = orders[int(numpy.argmax(step_excess(table, orders)))]
        print(f"\n  {name}: {int(table.sum())} transitions, glyphs {' '.join(glyphs)}; same glyph under itself {same:.1%} (by frequency {float((share**2).sum()):.1%}); coupling {coupling:.3f} bit")
        print(f"     held-out step excess {circle_step(coded, orders):+.3f}; best order on all paragraphs: {' '.join(glyphs[i] for i in best)}")
        mixed = [circle_step([rng.sample(c, len(c)) for c in coded], orders) for _ in range(SIMULATIONS)]
        print(f"     lines shuffled inside the paragraph: {statistics.fmean(mixed):+.3f} ± {statistics.pstdev(mixed):.3f} (highest {max(mixed):+.3f})")
        lengths = [len(c) for c in coded]
        avoid = same / float((share**2).sum())
        plain = share[None, :] * (1 + (avoid - 1) * numpy.eye(8))
        made = [circle_step(simulate_column(lengths, share, plain, 0.0, None, generator), orders) for _ in range(SIMULATIONS)]
        print(f"     avoidance only (same glyph {avoid:.2f}x, the rest by frequency): {statistics.fmean(made):+.3f} ± {statistics.pstdev(made):.3f} (highest {max(made):+.3f})")

        wheel = generator.permutation(8)
        strength = match(lambda x: plain_information(transitions(simulate_column(lengths, share, plain, x, wheel, generator))), coupling, 1.0)
        made = [circle_step(simulate_column(lengths, share, plain, strength, generator.permutation(8), generator), orders) for _ in range(SIMULATIONS)]
        print(f"     planted step on a wheel in {strength:.0%} of lines (same total coupling): {statistics.fmean(made):+.3f} ± {statistics.pstdev(made):.3f} (lowest {min(made):+.3f})")
        made = [circle_step(simulate_column(lengths, share, plain, strength / 2, generator.permutation(8), generator), orders) for _ in range(SIMULATIONS)]
        print(f"     planted step in {strength / 2:.0%} of lines: {statistics.fmean(made):+.3f} ± {statistics.pstdev(made):.3f} (lowest {min(made):+.3f})")

        noise = generator.standard_normal((8, 8))
        width = match(lambda x: plain_information(transitions(simulate_column(lengths, share, plain * numpy.exp(x * noise), 0.0, None, generator))), coupling, 2.0)
        made = [circle_step(simulate_column(lengths, share, plain * numpy.exp(width * generator.standard_normal((8, 8))), 0.0, None, generator), orders) for _ in range(SIMULATIONS)]
        print(f"     likings of pairs drawn at random, no circle (same total coupling): {statistics.fmean(made):+.3f} ± {statistics.pstdev(made):.3f} (highest {max(made):+.3f}); runs at or above the manuscript: {sum(m >= circle_step(coded, orders) for m in made)} of {SIMULATIONS}")
        lift = table / numpy.maximum(numpy.outer(table.sum(1), table.sum(0)) / table.sum(), 1e-9)
        strongest = sorted(((lift[i, j], table[i, j], glyphs[i], glyphs[j]) for i in range(8) for j in range(8) if table[i, j] >= 15 and i != j), reverse=True)[:6]
        print("     strongest transitions (lift, count): " + ", ".join(f"{a}→{b} {l:.1f}x ({int(n)})" for l, n, a, b in strongest))


def match(measure, target: float, high: float) -> float:
    low = 0.0
    for _ in range(9):
        middle = (low + high) / 2
        low, high = (middle, high) if statistics.fmean(measure(middle) for _ in range(4)) < target else (low, middle)
    return (low + high) / 2


def transitions(columns: list[list[int]]) -> numpy.ndarray:
    table = numpy.zeros((8, 8))
    for column in columns:
        for a, b in zip(column, column[1:]):
            if a >= 0 and b >= 0:
                table[a, b] += 1
    return table


def plain_information(table: numpy.ndarray) -> float:
    total = table.sum()
    expected = numpy.outer(table.sum(1), table.sum(0)) / total
    used = table > 0
    return float((table[used] / total * numpy.log2(table[used] / expected[used])).sum())


def step_excess(table: numpy.ndarray, orders: numpy.ndarray) -> numpy.ndarray:
    table = table * (1 - numpy.eye(8))
    expected = numpy.outer(table.sum(1), table.sum(0)) * (1 - numpy.eye(8))
    mask = numpy.array([[(j - i) % 8 in (1, 2) for j in range(8)] for i in range(8)], dtype=float)
    turn = lambda m: (m[orders[:, :, None], orders[:, None, :]] * mask).sum((1, 2)) / max(m.sum(), 1e-9)
    return turn(table) - turn(expected)


def circle_step(columns: list[list[int]], orders: numpy.ndarray) -> float:
    halves = [transitions(columns[::2]), transitions(columns[1::2])]
    held = 0.0
    for train, test in ((0, 1), (1, 0)):
        best = int(numpy.argmax(step_excess(halves[train], orders)))
        held += step_excess(halves[test], orders[best : best + 1])[0] / 2
    return float(held)


def simulate_column(lengths: list[int], share: numpy.ndarray, likings: numpy.ndarray, strength: float, wheel: numpy.ndarray | None, generator: numpy.random.Generator) -> list[list[int]]:
    """
    First glyphs of lines: the next one by the row of likings of the one above; with chance `strength` one or two steps on along the wheel.
    """
    place = {int(g): i for i, g in enumerate(wheel)} if wheel is not None else {}
    rows = numpy.cumsum(likings / likings.sum(1, keepdims=True), axis=1).tolist()
    start = numpy.cumsum(share / share.sum()).tolist()
    draws = iter(generator.random(3 * sum(lengths) + 3).tolist())
    pick = lambda edges, draw=None: min(sum(d > e for d in [next(draws)] for e in edges), 7)
    out = []
    for length in lengths:
        column = [pick(start)]
        while len(column) < length:
            if wheel is not None and next(draws) < strength:
                column.append(int(wheel[(place[column[-1]] + (1 if next(draws) < 0.6 else 2)) % 8]))
            else:
                column.append(pick(rows[column[-1]]))
        out.append(column)
    return out


def t7(rng: random.Random) -> None:
    book = load_labels()
    groups = defaultdict(list)
    for label in book.labels:
        groups[label.page, label.group].append(merged(label.word))
    groups = {key: words for key, words in groups.items() if len(words) >= 5}
    section_of = {page: book.pages[page].section for page, _ in groups}
    by_section = defaultdict(list)
    for label in book.labels:
        by_section[label.section].append(merged(label.word))
    finals = {name: [o_form(merged(line.words[-1])) for line in lines if len(line.words) >= 2] for name, lines in book.text.items()}
    by_length = {}
    for name, page in book.pages.items():
        by_length[name] = defaultdict(list)
        for line in page.lines:
            if line.kind[0] in "PCR":
                for word in line.words:
                    by_length[name][len(o_form(merged(word)))].append(o_form(merged(word)))
    sheet = defaultdict(list)
    for name in finals:
        sheet[book.pages[name].sheet].append(name)

    def from_section(key, words):
        return rng.sample(by_section[section_of[key[0]]], len(words))

    def from_page(key, words):
        return rng.sample(finals[key[0]], len(words)) if len(finals.get(key[0], ())) >= len(words) else None

    def from_sheet(key, words):
        others = [p for p in sheet[book.pages[key[0]].sheet] if p != key[0] and len(finals[p]) >= len(words)]
        return rng.sample(finals[rng.choice(others)], len(words)) if others else None

    def from_text(key, words):
        pool = by_length[key[0]]
        if sum(map(len, pool.values())) < 60:
            return None
        out = []
        for length, wanted in Counter(map(len, words)).items():
            options = pool.get(length) or pool.get(length - 1) or pool.get(length + 1)
            if not options:
                return None
            out += rng.sample(options, wanted) if len(options) >= wanted else rng.choices(options, k=wanted)
        return out

    sources = {
        "labels of the section": from_section,
        "line-final words of the page, o- form": from_page,
        "the same, another page of the sheet": from_sheet,
        "words of the page text of the label's length, o- form": from_text,
    }
    print("  groups of 5+ labels (first word of the label, free variants merged); observed against 300 draws of as many words per group; for the page and sheet sources only groups whose page has enough text; an empty core does not count as the same core")
    print(f"  {'':<58}{'groups':>7}{'pairs':>7}{'same core %':>22}{'mean distance':>24}{'identical pairs':>22}")
    for title, wanted in (("all sections", "BZPAC"), ("baths", "B"), ("zodiac", "Z"), ("pharma", "P"), ("astronomy and cosmology", "AC")):
        chosen = {key: words for key, words in groups.items() if section_of[key[0]] in wanted}
        if not chosen:
            continue
        print(f"  {title}")
        for name, source in sources.items():
            usable = {key: words for key, words in chosen.items() if source(key, words) is not None}
            if len(usable) < 3:
                print(f"     {name:<55}{len(usable):>7}   too few groups")
                continue
            observed = sibling_measures(list(usable.values()), core_of)
            draws = [sibling_measures([source(key, words) for key, words in usable.items()], core_of) for _ in range(300)]
            print(f"     {name:<55}{len(usable):>7}{observed[3]:>7}" + "".join(compare(observed[k], [d[k] for d in draws], scale) for k, scale in ((0, 100), (1, 1), (2, 1))))

    names = [tuple(line.split("\t")[0]) for path in sorted(Path("names").glob("*.tsv")) for line in path.read_text().splitlines()[1:] if line.strip()]
    names = sorted(set(n for n in names if len(n) >= 3))
    weights = [1 / (rank + 1) for rank in range(10)]
    makers = {
        "real names, each once in a group": lambda size: rng.sample(names, size),
        "Roman numerals counting from 1": lambda size: [tuple(ROMAN[i % 30]) for i in range(size)],
        "Roman numerals, values at random (1-30)": lambda size: [tuple(rng.choice(ROMAN)) for _ in range(size)],
        "ten classes, the same odds in every group": lambda size: [tuple(ROMAN[c]) for c in rng.choices(range(10), weights, k=size)],
        "ten classes, two favoured in every group": lambda size: favoured(size, weights, rng),
    }
    crude = lambda w: w[1:-2] if len(w) > 3 else w
    for title, wanted in (("all sections", "BZPAC"), ("baths", "B")):
        print(f"\n  controls, {title}: the same groups labelled otherwise, against draws from all the labels so made")
        chosen = {key: words for key, words in groups.items() if section_of[key[0]] in wanted}
        for name, maker in makers.items():
            made = {key: maker(len(words)) for key, words in chosen.items()}
            pool = [w for words in made.values() for w in words]
            observed = sibling_measures(list(made.values()), crude)
            draws = [sibling_measures([rng.sample(pool, len(words)) for words in made.values()], crude) for _ in range(300)]
            print(f"     {name:<55}{len(made):>7}{observed[3]:>7}" + "".join(compare(observed[k], [d[k] for d in draws], scale) for k, scale in ((0, 100), (1, 1), (2, 1))))


def favoured(size: int, weights: list[float], rng: random.Random) -> list[Word]:
    local = list(weights)
    for c in rng.sample(range(10), 2):
        local[c] *= 6
    return [tuple(ROMAN[c]) for c in rng.choices(range(10), local, k=size)]


def core_of(word: Word) -> Word:
    return split(word)[1]


def o_form(word: Word) -> Word:
    _, core, ending = split(word)
    stem = core + ending
    if not stem:
        return word
    return ("o",) + stem if stem[0] in ("k", "p", "l", "r", "e", "ckh", "cph") else stem


DISTANCES: dict = {}


def distance(a: Word, b: Word) -> float:
    key = (a, b) if a <= b else (b, a)
    if key not in DISTANCES:
        DISTANCES[key] = edit_distance(a, b) / max(len(a), len(b))
    return DISTANCES[key]


def sibling_measures(groups: list[list[Word]], core) -> tuple[float, float, float, int]:
    same = identical = pairs = 0
    total = 0.0
    for words in groups:
        cores = [core(w) for w in words]
        for i, j in itertools.combinations(range(len(words)), 2):
            pairs += 1
            same += bool(cores[i]) and cores[i] == cores[j]
            identical += words[i] == words[j]
            total += distance(words[i], words[j])
    return same / pairs, total / pairs, float(identical), pairs


def compare(observed: float, draws: list[float], scale: float) -> str:
    mean, sd = statistics.fmean(draws), statistics.pstdev(draws) or 1e-9
    return f"{observed * scale:>8.2f} | {mean * scale:.2f} {(observed - mean) / sd:+5.1f} sd"


if __name__ == "__main__":
    main()
