"""
f57v read as a literal drawing of discs: six questions, each with a control (RemoteFox, 3 Oct 2026)

1. Items "marks + word" of rings 1 and 3 as samples "input -> output": is there a rule from the first mark to the
   beginning of the word and from the last mark to its end, against the same items with the words shuffled; the
   reverse reading (the word is the input); the marks as numbers of places of the series of seventeen.
2. The series of seventeen as the rim of a disc: how many of its marks are the first glyph of one of the 17
   commonest front pieces of the word or the last glyph of one of the commonest back pieces, against 17 random
   glyphs of the alphabet of the manuscript.
3. The three empty bands between the rings: ink, concentric traces and small dots on the scan against an empty
   stretch of parchment outside the circle; the radii of the eight circles against simple ratios.
4. The fourth ring: how many single glyphs, which repeat, whether it follows or mirrors the series of seventeen.
5. The eight inscriptions at the figures and the centre: how alike they are, against inscriptions of other pages
   with circles.
6. Three devices built from what the page offers (a disc of seventeen marks, the second ring against the fourth
   as drawn, the table of items), the word AQUA written with each, and the first lines of f1r, f49v and f58r read
   back with each; the frequencies of what comes out against Latin and Italian.

7. The chain: the inscriptions between the figures as one word passed through four settings; the shortest
   rewriting of every inscription into the next, whether the steps share an operation, against random
   inscriptions of other pages with circles.

Writes images/stroje/f57v_01_kotouc_sedmnact.svg, f57v_02_dva_kotouce.svg, f57v_03_tabulka_polozek.svg and
f57v_04_retez_postav.svg.

The words of f57v_03 are lettered in the reading of RemoteFox (READ of f57v_reading.py); the measures keep the
transliteration.

Run from data/: PYTHONPATH=../scripts:../scripts/figures uv run --project .. python ../scripts/archive/analysis/f57v_device.py > f57v_device_run.txt
"""

from __future__ import annotations

import re
import csv
import math
import numpy
import random
from PIL import Image
from pathlib import Path
from figure_parts import svg
from figure_parts import BLUE
from figure_parts import RUST
from figure_parts import SOFT
from figure_parts import text
from figure_parts import GREEN
from figure_parts import arrow
from figure_parts import table
from figure_parts import wheel
from label_pages import read
from slot_rings import settings
from word_parts import parts
from collections import Counter
from lm_gain import read_text
from f57v_reading import READ as READINGS
from scipy.ndimage import label
from scipy.ndimage import gaussian_filter
from scipy.ndimage import map_coordinates

ROW = ("o", "l", "d", "r", "v", "x", "k", "m", "p", "‹169›", "t", "r2", "‹170›", "‹171›", "y", "c", "‹172›")
PLACE = {"o": (1,), "l": (2,), "d": (3,), "r": (4, 12), "v": (5,), "x": (6,), "k": (7,), "m": (8,), "p": (9,), "f": (9,), "‹169›": (10,), "t": (11,), "‹170›": (13,), "‹171›": (14,), "y": (15,), "c": (16,), "I": (16,), "‹172›": (17,)}
LETTERS = "ABCDEFGILMNOPRSTU"
FOLD = {"q": "c", "k": "c", "x": "s", "y": "i", "z": "s", "j": "i", "v": "u", "w": "u"}
GLYPH = re.compile(r"‹\d+›|c[ktpf]h|ch|sh|i+|.")
INSCRIPTIONS = ("otodaram", "oparairdly", "olkeedal", "otardaly", "arkaldy", "ara?arar", "okeely", "ocfhor", "okear")
FIGURE_LABELS = INSCRIPTIONS[:4]
CIRCLES = (514, 601, 677, 783, 871, 971, 1069, 1180)
EMPTY = ((601, 677), (783, 871), (971, 1069))
WRITTEN = ((514, 601), (677, 783), (871, 971), (1069, 1180))
CENTRE = (1728.0, 1459.0)
OUTSIDE = (1200, 1275, 115, 250)
PAGES = ("f1r", "f49v", "f58r")
TEXTS = ("latin_gesta_romanorum", "italian_novellino")
SHUFFLES = 20000
SEED = 57
FIGURES = Path("../images/stroje")


def main() -> None:
    rng = random.Random(SEED)
    rings = read_rings()
    items = read_items()
    pages = read()
    print("f57v as a drawing of discs")
    samples(items, rng)
    rim(pages, rng)
    bands(rng)
    fourth(rings, rng)
    inscriptions(pages, rng)
    numbers_out = devices(rings, items, pages, rng)
    chain(pages, items, rng)
    draw_disc(numbers_out)


def glyphs(word: str) -> tuple[str, ...]:
    word = re.sub(r"@(\d+);v?", r"‹\1›", word).replace("'", "")
    return tuple(GLYPH.findall(word))


def read_rings() -> dict[int, list[tuple[tuple[str, ...], float, float]]]:
    rings: dict[int, list] = {1: [], 2: [], 3: [], 4: []}
    for row in csv.DictReader(Path("f57v_prstence.tsv").open(encoding="utf-8"), delimiter="\t"):
        start, end = float(row["uhel_zacatku"]), float(row["uhel_konce"])
        rings[int(row["prstenec"])].append((glyphs(row["text"]), start, end if end >= start else end + 360))
    return rings


def read_items() -> list[tuple[int, tuple[str, ...], tuple[str, ...], str]]:
    rows = csv.DictReader(Path("f57v_polozky.tsv").open(encoding="utf-8"), delimiter="\t")
    return [(int(r["prstenec"]), tuple(g for m in r["znacky"].split() for g in glyphs(m)), glyphs(r["slovo"]), r["zdroj"]) for r in rows]


def explained(pairs: list[tuple[str, str]]) -> int:
    """
    How many items a rule "key -> value" explains beyond the trivial: for every key the count of its commonest
    value minus one, summed. A key that stands once explains nothing, whatever its value.
    """
    seen: dict[str, Counter] = {}
    for key, value in pairs:
        seen.setdefault(key, Counter())[value] += 1
    return sum(max(c.values()) - 1 for c in seen.values())


def testable(keys: list[str]) -> int:
    return sum(n - 1 for n in Counter(keys).values())


ATTRIBUTES = {
    "first glyph": lambda w: w[0],
    "first two glyphs": lambda w: "".join(w[:2]),
    "prefix (word_parts)": lambda w: parts(w)[0],
    "last glyph": lambda w: w[-1],
    "last two glyphs": lambda w: "".join(w[-2:]),
    "ending (word_parts)": lambda w: parts(w)[2],
}
ROLES = {"first mark": lambda m: m[0], "last mark": lambda m: m[-1], "all marks": lambda m: " ".join(m)}


def samples(items: list, rng: random.Random) -> None:
    print("\n1. items 'marks + word' as samples input -> output")
    for ring, marks, word, source in items:
        places = [("/".join(map(str, PLACE[m])) if m in PLACE else "-") for m in marks]
        print(f"     ring {ring}  [{' '.join(marks)}] {''.join(word):10s} places of the marks in the series: {' '.join(places):8s} prefix {parts(word)[0]:3s} core {parts(word)[1]:7s} ending {parts(word)[2]:5s} {source}")
    for name, chosen in (("ring 1", [i for i in items if i[0] == 1]), ("ring 3", [i for i in items if i[0] == 3]), ("both rings as one setting", items)):
        print(f"\n   {name}: {len(chosen)} items")
        for role, key in ROLES.items():
            keys = [key(i[1]) for i in chosen]
            print(f"     {role}: {len(set(keys))} different, repeats that can test a rule: {testable(keys)}")
            if not testable(keys):
                continue
            for attribute, value in ATTRIBUTES.items():
                forward = rule(chosen, key, value, rng)
                print(f"        {role} -> {attribute:20s} explained {forward[0]} of {testable(keys)}; words shuffled: mean {forward[1]:.2f}, as many or more in {forward[2]:.0%}")
        print("     the other way (the word is the input, the marks come out):")
        for attribute, value in ATTRIBUTES.items():
            values = [value(i[2]) for i in chosen]
            for role, key in list(ROLES.items())[:2]:
                back = rule(chosen, lambda m, k=key: k(m), value, rng, reverse=True)
                print(f"        {attribute:20s} -> {role:10s} repeats {testable(values)}, explained {back[0]}; shuffled: mean {back[1]:.2f}, as many or more in {back[2]:.0%}")
    planted(items, rng)
    contained(items, rng)
    numbers(items, rng)
    shifted(items, rng)


def rule(chosen: list, key, value, rng: random.Random, reverse: bool = False) -> tuple[int, float, float]:
    marks = [key(i[1]) for i in chosen]
    words = [value(i[2]) for i in chosen]
    pair = (lambda m, w: list(zip(w, m))) if reverse else (lambda m, w: list(zip(m, w)))
    real = explained(pair(marks, words))
    hits = []
    for _ in range(SHUFFLES):
        rng.shuffle(words)
        hits.append(explained(pair(marks, words)))
    return real, sum(hits) / len(hits), sum(h >= real for h in hits) / len(hits)


def planted(items: list, rng: random.Random) -> None:
    """
    The control with a signal put in: the same marks, but every word is built by a rule from its marks (first
    mark -> front piece, last mark -> back piece). The measure has to find it wherever a mark repeats.
    """
    front, back = settings()
    marks = sorted({m for i in items for m in i[1]})
    fronts = {m: front[k % len(front)] or "o" for k, m in enumerate(marks)}
    backs = {m: back[(k * 3) % len(back)] or "y" for k, m in enumerate(marks)}
    made = [(i[0], i[1], glyphs(fronts[i[1][0]] + backs[i[1][-1]]), i[3]) for i in items]
    print("\n   control with a planted rule (first mark -> front piece, last mark -> back piece), the marks as on the page:")
    for name, ring in (("ring 1", 1), ("ring 3", 3)):
        chosen = [i for i in made if i[0] == ring]
        for role, attribute in (("first mark", "first glyph"), ("last mark", "last glyph")):
            keys = [ROLES[role](i[1]) for i in chosen]
            if not testable(keys):
                print(f"     {name}, {role}: no mark repeats, the planted rule cannot be seen")
                continue
            found = rule(chosen, ROLES[role], ATTRIBUTES[attribute], rng)
            print(f"     {name}, {role} -> {attribute}: explained {found[0]} of {testable(keys)}; shuffled mean {found[1]:.2f}, as many or more in {found[2]:.1%}")


def contained(items: list, rng: random.Random) -> None:
    def count(chosen: list, words: list) -> tuple[int, int]:
        every = sum(all(m in w for m in i[1]) for i, w in zip(chosen, words))
        some = sum(any(m in w for m in i[1]) for i, w in zip(chosen, words))
        return every, some

    words = [i[2] for i in items]
    real = count(items, words)
    hits = []
    for _ in range(SHUFFLES):
        rng.shuffle(words)
        hits.append(count(items, words))
    print(f"\n   the word contains its marks: all of them in {real[0]} of {len(items)} items (shuffled {sum(h[0] for h in hits) / len(hits):.2f}, as many or more {sum(h[0] >= real[0] for h in hits) / len(hits):.0%}); at least one in {real[1]} (shuffled {sum(h[1] for h in hits) / len(hits):.2f}, as many or more {sum(h[1] >= real[1] for h in hits) / len(hits):.0%})")


def numbers(items: list, rng: random.Random) -> None:
    marks = [m for i in items for m in i[1]]
    inside = [m for m in marks if m in PLACE]
    print(f"\n   marks as numbers of places: {len(inside)} of {len(marks)} marks of the items stand in the series of seventeen; outside it: {' '.join(sorted(Counter(m for m in marks if m not in PLACE).elements()))}")
    pairs = [i for i in items if len(i[1]) >= 2]
    groups = Counter((i[0], i[1]) for i in pairs)
    print(f"   items with two or three marks: {len(pairs)}; the same group twice inside one ring: {sum(n > 1 for n in groups.values())} (a rule 'pair of places -> word' cannot be tested inside a ring)")
    first = [(PLACE[i[1][0]][0], len(i[2]), i[2].count("e")) for i in items if i[1][0] in PLACE]
    for name, column in (("length of the word", 1), ("count of e in the word", 2)):
        real = correlation([f[0] for f in first], [f[column] for f in first])
        values = [f[column] for f in first]
        hits = []
        for _ in range(SHUFFLES):
            rng.shuffle(values)
            hits.append(abs(correlation([f[0] for f in first], values)))
        print(f"   place of the first mark against {name}: correlation {real:+.2f} over {len(first)} items; shuffled as strong or stronger in {sum(h >= abs(real) for h in hits) / len(hits):.0%}")


def correlation(a: list, b: list) -> float:
    return float(numpy.corrcoef(a, b)[0, 1]) if len(set(a)) > 1 and len(set(b)) > 1 else 0.0


def shifted(items: list, rng: random.Random) -> None:
    """
    Ring = setting: if ring 3 is ring 1 with the disc turned by k places, the word begins in ring 3 under mark m
    the way it begins in ring 1 under the mark k places further. Count the agreements for the best k.
    """
    def best(first: dict, third: list) -> tuple[int, int]:
        scores = []
        for k in range(17):
            scores.append(sum(1 for place, glyph in third if glyph in first.get((place - 1 + k) % 17 + 1, ())))
        return max(scores), scores.index(max(scores))

    one = [i for i in items if i[0] == 1 and i[1][0] in PLACE]
    three = [i for i in items if i[0] == 3 and i[1][0] in PLACE]
    words = [i[2][0] for i in one]
    places = [PLACE[i[1][0]][0] for i in one]
    third = [(PLACE[i[1][0]][0], i[2][0]) for i in three]

    def table_of(values: list) -> dict:
        found: dict[int, set] = {}
        for place, glyph in zip(places, values):
            found.setdefault(place, set()).add(glyph)
        return found

    real = best(table_of(words), third)
    hits = []
    for _ in range(4000):
        rng.shuffle(words)
        hits.append(best(table_of(words), third)[0])
    print(f"   ring 3 as ring 1 turned by k places (first mark -> first glyph of the word): best k = {real[1]} with {real[0]} of {len(third)} items agreeing; words of ring 1 shuffled: mean of the best {sum(hits) / len(hits):.2f}, as many or more in {sum(h >= real[0] for h in hits) / len(hits):.0%}")
    same = [(a[1], "".join(a[2]), "".join(b[2])) for a in items for b in items if a[0] == 1 and b[0] == 3 and a[1] == b[1]]
    for marks, a, b in same:
        print(f"   the same marks in both rings: [{' '.join(marks)}] ring 1 {a} ({'/'.join(parts(glyphs(a)))}), ring 3 {b} ({'/'.join(parts(glyphs(b)))})")


def alphabet(pages: dict) -> Counter:
    return Counter("i" if g.startswith("i") else g for page in pages.values() if page.hand in "123" for line in page.lines if line.kind.startswith("P") for w in line.words for g in w)


def rim(pages: dict, rng: random.Random) -> None:
    print("\n2. the series of seventeen as the rim of a disc")
    front, back = settings(pages)
    print("   17 commonest front pieces: " + " ".join(f or "-" for f in front))
    print("   17 commonest back pieces:  " + " ".join(b or "-" for b in back))
    starts = {glyphs(f)[0] for f in front if f}
    ends = {glyphs(b)[-1] for b in back if b}
    inner = {g for f in front if f for g in glyphs(f)} | {g for b in back if b for g in glyphs(b)}
    print(f"   first glyphs of the front pieces: {' '.join(sorted(starts))}; last glyphs of the back pieces: {' '.join(sorted(ends))}")
    plain = [("r" if m == "r2" else m) for m in ROW]
    seen = alphabet(pages)
    total = sum(seen.values())
    letters = [g for g, n in seen.most_common() if n >= 20]
    print(f"   alphabet of the text (glyphs standing 20 times or more in paragraphs of hands 1 to 3): {len(letters)}: " + " ".join(f"{g} {seen[g] / total:.1%}" for g in letters))

    def score(marks: list[str]) -> tuple[int, int, int, int]:
        return sum(m in starts for m in marks), sum(m in ends for m in marks), sum(m in starts or m in ends for m in marks), sum(m in inner for m in marks)

    real = score(plain)
    print(f"   of the 17 marks: first glyph of a front piece {real[0]} ({' '.join(m for m in plain if m in starts)}), last glyph of a back piece {real[1]} ({' '.join(m for m in plain if m in ends)}), one or the other {real[2]}, anywhere in a piece {real[3]}")
    ordinary = sorted({m for m in plain if m in seen and seen[m] >= 20} | {"p"})
    print(f"   marks of the series that are glyphs of the alphabet: {len(ordinary)} different ({' '.join(ordinary)}; p and f are one place); never or almost never in the text: {' '.join(m for m in ROW if m not in ordinary and m != 'r2')}")
    real = score(ordinary)
    print(f"   of these {len(ordinary)}: first glyph of a front piece {real[0]}, last glyph of a back piece {real[1]}, one or the other {real[2]}, anywhere in a piece {real[3]}")
    for name, weights in ((f"{len(ordinary)} random different glyphs of the alphabet, every glyph as likely", None), (f"{len(ordinary)} random different glyphs drawn by their frequency in the text", seen)):
        hits = [score(rng.sample(letters, len(ordinary)) if weights is None else weighted(letters, weights, len(ordinary), rng)) for _ in range(SHUFFLES)]
        print(f"   {name}:")
        for k, what in enumerate(("first glyph of a front piece", "last glyph of a back piece", "one or the other", "anywhere in a piece")):
            print(f"        {what:30s} series {real[k]:2d}, random mean {sum(h[k] for h in hits) / len(hits):.2f}, as many or more in {sum(h[k] >= real[k] for h in hits) / len(hits):.0%}, as few or fewer in {sum(h[k] <= real[k] for h in hits) / len(hits):.0%}")
    covered = sum(seen[m] for m in set(plain) if m in seen) / total
    missing = [g for g in letters if g not in plain]
    print(f"   share of the glyphs of the text that are marks of the series: {covered:.1%}; common glyphs the series lacks: " + " ".join(f"{g} {seen[g] / total:.1%}" for g in missing[:10]))
    slots = {"beginning": ("q", "o", "d", "y", "s"), "bench": ("ch", "sh"), "tall glyph": ("k", "t", "p", "f"), "count of e": ("e",), "a/o": ("a", "o"), "count of i": ("i",), "d": ("d",), "closing glyph": ("n", "r", "l", "m", "s"), "y": ("y",)}
    print("   the places of the word and which of their glyphs the series has (p and f counted as one place of the series):")
    for name, options in slots.items():
        have = [g for g in options if g in plain or g == "f"]
        print(f"        {name:14s} has {' '.join(have) or '-':10s} lacks {' '.join(g for g in options if g not in have) or '-'}")
    quarters = [(308.6, 46.3), (46.3, 135.2), (135.2, 219.9), (219.9, 308.6)]
    heads = (12, 95, 178, 273)
    print("   four repetitions against the four figures (angle of the middle of the repetition, angle of the head of the figure under it):")
    for (a, b), head in zip(quarters, heads):
        middle = (a + ((b - a) % 360) / 2) % 360
        diagonal = min(((a - d + 180) % 360 - 180 for d in (45, 135, 225, 315)), key=abs)
        print(f"        {a:6.1f} to {b:6.1f}  middle {middle:6.1f}  head {head:4d}  apart {abs((middle - head + 180) % 360 - 180):4.1f}  start from the diagonal {diagonal:+5.1f}")
    pitch = (5.77, 5.27, 5.03, 4.87)
    print("   room on the rim: mean pitch of the four repetitions " + ", ".join(f"{p:.2f}" for p in pitch) + f" degrees; at the pitch of the first repetition the rim holds {360 / pitch[0]:.0f} marks = {360 / pitch[0] / 17:.2f} repetitions; at the mean pitch {360 / 5.29:.0f} marks")


def weighted(letters: list[str], weights: Counter, size: int, rng: random.Random) -> list[str]:
    pool = list(letters)
    drawn = []
    while len(drawn) < size and pool:
        pick = rng.choices(pool, [weights[g] for g in pool])[0]
        pool.remove(pick)
        drawn.append(pick)
    return drawn


def unroll(scan: numpy.ndarray, inner: float, outer: float, start: float, end: float, step: float = 0.2) -> numpy.ndarray:
    angle = numpy.radians(numpy.arange(start, end, step) - 90)
    radius = numpy.arange(inner, outer, 1.0)
    xs = CENTRE[0] + radius[:, None] * numpy.cos(angle)[None, :]
    ys = CENTRE[1] + radius[:, None] * numpy.sin(angle)[None, :]
    return map_coordinates(scan, [ys, xs], order=1)


def traces(strip: numpy.ndarray, edge: int, sector: int = 50) -> tuple[float, float, float, float]:
    """
    Of a strip of an annulus (radius down, angle across) with the circles cut off by the edge: the share of ink,
    the concentric trace (in every sector of ten degrees the darkest row of the medians across the sector,
    against the local background; the median of the sectors, so that a line that wobbles by a few points is
    still found), the number of small dark dots for 100 000 points, and the roughness of the surface without ink.
    """
    flat = strip - gaussian_filter(strip, 15)
    body = flat[edge : flat.shape[0] - edge]
    ink = body < -18
    depths = [float(numpy.median(body[:, c : c + sector], axis=1).min()) for c in range(0, body.shape[1] - sector + 1, sector)]
    parts_found, count = label(ink)
    sizes = numpy.bincount(parts_found.ravel())[1:] if count else numpy.array([])
    dots = int(((sizes >= 4) & (sizes <= 60)).sum())
    return float(ink.mean()), float(numpy.median(depths)), dots / body.size * 100000, float(body[~ink].std())


def bands(rng: random.Random) -> None:
    print("\n3. the empty bands and the radii")
    scan = numpy.asarray(Image.open("scans/f57v.jpg").convert("L")).astype(float)
    line = [traces(unroll(scan, radius - 14, radius + 14, 0, 360), 0)[1] for radius in CIRCLES]
    print("   depth of the eight drawn circles, measured the same way (grey levels under the background): " + " ".join(f"{d:.0f}" for d in line))
    print("   band                         ink      deepest concentric trace   small dots per 100 000 points   roughness")
    rows = [(f"empty band {a} to {b}", unroll(scan, a, b, 0, 360)) for a, b in EMPTY]
    rows += [(f"written ring {a} to {b}", unroll(scan, a, b, 0, 360)) for a, b in WRITTEN]
    rows.append((f"bare parchment outside, {OUTSIDE[0]} to {OUTSIDE[1]}, {OUTSIDE[2]} to {OUTSIDE[3]} degrees", unroll(scan, OUTSIDE[0] - 12, OUTSIDE[1] + 12, OUTSIDE[2], OUTSIDE[3])))
    for name, strip in rows:
        ink, trace, dots, rough = traces(strip, 12)
        print(f"   {name:60s} {ink:6.2%}   {trace:6.1f} ({trace / (sum(line) / len(line)):.0%} of a drawn circle)   {dots:6.1f}   {rough:5.2f}")
    print("   empty bands by quarters (ink share; the tails of tall glyphs of the neighbouring rings reach into the bands):")
    for a, b in EMPTY:
        print(f"        {a} to {b}: " + "  ".join(f"{q * 90:3d}-{q * 90 + 90:3d}: {traces(unroll(scan, a, b, q * 90, q * 90 + 90), 12)[0]:.2%} (middle third {traces(unroll(scan, a + (b - a) / 3, b - (b - a) / 3, q * 90, q * 90 + 90), 0)[0]:.2%})" for q in range(4)))
    ratios(rng)


def ratios(rng: random.Random) -> None:
    radii = numpy.array(CIRCLES, dtype=float)
    steps = numpy.diff(radii)
    print(f"   radii {' '.join(str(r) for r in CIRCLES)}; steps {' '.join(f'{s:.0f}' for s in steps)}; mean step {steps.mean():.1f}, spread {steps.std():.1f} ({steps.std() / steps.mean():.0%})")
    print("   radius as a share of the outermost: " + " ".join(f"{r / radii[-1]:.3f}" for r in radii))
    fractions = sorted({p / q for q in range(2, 7) for p in range(1, q)})

    def simple(values: numpy.ndarray) -> int:
        return sum(any(abs(v / values[-1] - f) <= 0.01 for f in fractions) for v in values[:-1])

    def module(values: numpy.ndarray) -> float:
        best = 1.0
        for unit in numpy.arange(60, 131, 0.5):
            rest = values / unit
            best = min(best, float(numpy.sqrt(numpy.mean((rest - numpy.round(rest)) ** 2))))
        return best

    def ladder(values: numpy.ndarray) -> float:
        fit = numpy.polyfit(numpy.arange(len(values)), values, 1)
        return float(numpy.sqrt(numpy.mean((numpy.polyval(fit, numpy.arange(len(values))) - values) ** 2)))

    real = simple(radii), module(radii), ladder(radii)
    hits = []
    for _ in range(3000):
        while True:
            drawn = numpy.sort(numpy.array([radii[0]] + [rng.uniform(radii[0], radii[-1]) for _ in range(6)] + [radii[-1]]))
            if numpy.diff(drawn).min() >= 60:
                break
        hits.append((simple(drawn), module(drawn), ladder(drawn)))
    print(f"   radii within 1 % of a simple fraction of the outermost (denominators 2 to 6): {real[0]} of 7; random radii (same span, steps of 60 points or more): mean {sum(h[0] for h in hits) / len(hits):.2f}, as many or more in {sum(h[0] >= real[0] for h in hits) / len(hits):.0%}")
    print(f"   all radii as multiples of one unit (unit 60 to 130 points, mean distance from a whole number of units): {real[1]:.3f}; random radii {sum(h[1] for h in hits) / len(hits):.3f}, as good or better in {sum(h[1] <= real[1] for h in hits) / len(hits):.0%}")
    print(f"   equal steps (distance from a straight ladder, points): {real[2]:.1f}; random radii {sum(h[2] for h in hits) / len(hits):.1f}, as good or better in {sum(h[2] <= real[2] for h in hits) / len(hits):.0%}")
    areas = [math.pi * (b * b - a * a) for a, b in WRITTEN]
    print("   widths of the written rings 87 106 100 111, of the empty bands 76 88 98; rim lengths of the written rings (middle radius): " + " ".join(f"{2 * math.pi * (a + b) / 2:.0f}" for a, b in WRITTEN) + "; areas in millions of points: " + " ".join(f"{a / 1e6:.2f}" for a in areas))


def fourth(rings: dict, rng: random.Random) -> None:
    print("\n4. the fourth ring")
    pieces = [p[0] for p in rings[4]]
    singles = [p[0] for p in pieces if len(p) == 1]
    words = ["".join(p) for p in pieces if len(p) > 1]
    print("   pieces: " + " ".join("".join(p) for p in pieces))
    print(f"   single glyphs {len(singles)}, words {len(words)} ({' '.join(words)}); different single glyphs {len(set(singles))}")
    print("   counts: " + " ".join(f"{g}×{n}" for g, n in Counter(singles).most_common()))
    plain = ["r" if m == "r2" else m for m in ROW]
    print(f"   single glyphs that stand in the series: {sum(g in plain or g == 'f' for g in singles)} of {len(singles)}; outside it: {' '.join(g for g in singles if g not in plain and g != 'f')}; marks of the series the fourth ring lacks: {' '.join(m for m in ROW if m != 'r2' and m not in singles and not (m == 'p' and 'f' in singles))}")
    print(f"   first seventeen single glyphs: {' '.join(singles[:17])}: {len(set(singles[:17]))} different (a second disc of seventeen would have 17)")
    blocks = []
    block = []
    for p in pieces:
        if len(p) == 1:
            block.append(p[0])
        elif block:
            blocks.append(block)
            block = []
    if block:
        blocks.append(block)
    print("   runs of single glyphs between the words: " + " | ".join(f"{' '.join(b)} ({len(b)})" for b in blocks))
    places = [PLACE[g][0] if g in PLACE else 0 for g in singles]
    print("   places in the series: " + " ".join(str(p) if p else "-" for p in places))

    def neighbours(sequence: list[int]) -> tuple[int, int, int, int]:
        up = sum(1 for a, b in zip(sequence, sequence[1:]) if a and b and (b - a) % 17 == 1)
        down = sum(1 for a, b in zip(sequence, sequence[1:]) if a and b and (a - b) % 17 == 1)
        rising = longest(sequence, lambda a, b: b > a)
        falling = longest(sequence, lambda a, b: b < a)
        return up, down, rising, falling

    real = neighbours(places)
    hits = []
    mixed = list(places)
    for _ in range(SHUFFLES):
        rng.shuffle(mixed)
        hits.append(neighbours(mixed))
    for k, name in enumerate(("neighbours in the order of the series", "neighbours in the reversed order (mirror)", "longest rising run", "longest falling run")):
        print(f"   {name:42s} {real[k]:2d}; shuffled mean {sum(h[k] for h in hits) / len(hits):.2f}, as many or more in {sum(h[k] >= real[k] for h in hits) / len(hits):.0%}")
    repeats = Counter(tuple(singles[i : i + 2]) for i in range(len(singles) - 1))
    triples = Counter(tuple(singles[i : i + 3]) for i in range(len(singles) - 2))
    print("   pairs standing twice or more: " + (" ".join(f"{' '.join(p)}×{n}" for p, n in repeats.items() if n > 1) or "none") + "; triples standing twice: " + (" ".join(" ".join(p) for p, n in triples.items() if n > 1) or "none"))
    twice = sum(n > 1 for n in repeats.values())
    hits2 = []
    mixed = list(singles)
    for _ in range(SHUFFLES):
        rng.shuffle(mixed)
        hits2.append(sum(n > 1 for n in Counter(zip(mixed, mixed[1:])).values()))
    print(f"   pairs repeated: {twice}; shuffled mean {sum(hits2) / len(hits2):.2f}, as many or more in {sum(h >= twice for h in hits2) / len(hits2):.0%}")
    plant = [((i * 1) % 17) + 1 for i in range(len(places))]
    print(f"   control, a ring that repeats the series: neighbours in order {neighbours(plant)[0]} of {len(plant) - 1}, longest rising run {neighbours(plant)[2]}")


def longest(sequence: list[int], grows) -> int:
    best = run = 1
    for a, b in zip(sequence, sequence[1:]):
        run = run + 1 if a and b and grows(a, b) else 1
        best = max(best, run)
    return best


def distance(a: tuple, b: tuple) -> int:
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def likeness(words: list[tuple[str, ...]]) -> tuple[float, float, float, float]:
    pairs = [(a, b) for i, a in enumerate(words) for b in words[i + 1 :]]
    apart = sum(distance(a, b) / max(len(a), len(b)) for a, b in pairs) / len(pairs)
    return apart, sum(w[0] == "o" for w in words) / len(words), sum(a[-1] == b[-1] for a, b in pairs) / len(pairs), sum(a[-2:] == b[-2:] for a, b in pairs) / len(pairs)


def inscriptions(pages: dict, rng: random.Random) -> None:
    print("\n5. the eight inscriptions")
    words = [glyphs(w) for w in INSCRIPTIONS]
    for w in words:
        print(f"     {''.join(w):11s} {len(w)} glyphs   prefix {parts(w)[0]:3s} core {parts(w)[1]:8s} ending {parts(w)[2]}")
    real = likeness(words)
    pool: dict[str, list] = {}
    for page in pages.values():
        if page.section in "CAZ" and page.name != "f57v":
            found = [w for line in page.lines if line.kind[0] in "LR" for w in line.words if len("".join(w)) >= 5]
            if found:
                pool[page.name] = found
    everything = [w for found in pool.values() for w in found]
    print(f"   inscriptions of other pages with circles (sections C, A, Z; labels and rays; words of 5 letters or more): {len(everything)} words on {len(pool)} pages")
    drawn = [likeness(rng.sample(everything, len(words))) for _ in range(SHUFFLES)]
    full = [name for name, found in pool.items() if len(found) >= len(words)]
    same = [likeness(rng.sample(pool[rng.choice(full)], len(words))) for _ in range(SHUFFLES)]
    index = by_length(everything)
    sized = [likeness(matched(index, words, rng)) for _ in range(SHUFFLES)]
    names = ("mean distance of two inscriptions (0 same, 1 nothing in common)", "share beginning with o", "pairs with the same last glyph", "pairs with the same last two glyphs")
    for k, name in enumerate(names):
        closer = (lambda h: h[k] <= real[k]) if k == 0 else (lambda h: h[k] >= real[k])
        print(f"   {name:62s} f57v {real[k]:.3f}; nine random from all pages {sum(h[k] for h in drawn) / len(drawn):.3f} (as alike or more in {sum(map(closer, drawn)) / len(drawn):.0%}); nine of the same lengths {sum(h[k] for h in sized) / len(sized):.3f} ({sum(map(closer, sized)) / len(sized):.0%}); nine from one page ({len(full)} pages) {sum(h[k] for h in same) / len(same):.3f} ({sum(map(closer, same)) / len(same):.0%})")
    four = [glyphs(w) for w in FIGURE_LABELS]
    share = sum(w[0] == "o" for w in everything) / len(everything)
    print(f"   the four labels of the figures all begin with o; share of inscriptions beginning with o on the other pages {share:.0%}, so four of four by chance {share ** 4:.0%}")
    print("   patterns of repeated glyphs (the same input under four settings of a turned disc would give the same pattern): " + "  ".join(f"{''.join(w)} {pattern(w)}" for w in four))
    plain = {("r" if m == "r2" else m) for m in ROW}
    inside = sum(g in plain for w in words for g in w)
    print(f"   glyphs of the inscriptions that are marks of the series: {inside} of {sum(len(w) for w in words)}")
    planted_words = [tuple(ROW[(LETTERS.index(c) + k) % 17] for c in "AMICUS") for k in (0, 4, 8, 12)]
    print("   control, one input (AMICUS) under four settings of the disc of seventeen: patterns " + " ".join(pattern(w) for w in planted_words) + f"; begin with the same glyph: {len({w[0] for w in planted_words}) == 1}")


def matched(index: dict[int, list], targets: list[tuple], rng: random.Random) -> list[tuple] | None:
    """
    For every target word a random word of the pool of the same length give or take one glyph, or None when the
    pool has no such word.
    """
    drawn = []
    for word in targets:
        options = [w for n in (len(word) - 1, len(word), len(word) + 1) for w in index.get(n, [])]
        if not options:
            return None
        drawn.append(rng.choice(options))
    return drawn


def by_length(words: list[tuple]) -> dict[int, list]:
    index: dict[int, list] = {}
    for w in words:
        index.setdefault(len(w), []).append(w)
    return index


def pattern(word: tuple[str, ...]) -> str:
    seen: dict[str, int] = {}
    return ".".join(str(seen.setdefault(g, len(seen) + 1)) for g in word)


def fold(words: list[str]) -> list[str]:
    out = []
    for w in words:
        w = "".join(FOLD.get(c, c) for c in w).upper()
        w = "".join(c for c in w if c in LETTERS)
        if w:
            out.append(w)
    return out


def profile(counts: Counter, size: int = 17) -> list[float]:
    total = sum(counts.values()) or 1
    values = sorted((n / total for n in counts.values()), reverse=True)[:size]
    return values + [0.0] * (size - len(values))


def apart(a: list[float], b: list[float]) -> float:
    return sum(abs(x - y) for x, y in zip(a, b)) / 2


def shared(pairs: list[tuple[str, str]], rng: random.Random) -> float:
    """
    Bits the neighbouring letters share, above the same pairs with the second letters shuffled.
    """
    def bits(found: list) -> float:
        joint, left, right = Counter(found), Counter(a for a, _ in found), Counter(b for _, b in found)
        n = len(found)
        return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())

    if len(pairs) < 50:
        return float("nan")
    second = [b for _, b in pairs]
    floor = []
    for _ in range(10):
        rng.shuffle(second)
        floor.append(bits(list(zip([a for a, _ in pairs], second))))
    return bits(pairs) - sum(floor) / len(floor)


def under(angle: float, ring: list) -> tuple[str, ...]:
    for piece, start, end in ring:
        if start <= angle <= end or start <= angle + 360 <= end:
            return piece
    return min(ring, key=lambda p: min(abs((angle - a + 180) % 360 - 180) for a in (p[1], p[2])))[0]


def devices(rings: dict, items: list, pages: dict, rng: random.Random) -> tuple[float, int]:
    print("\n6. three devices built from the page")
    print(f"   the page gives no alphabet of the input; assumed: the 17 marks are 17 Latin letters in the order of the alphabet ({' '.join(LETTERS)}; H dropped, Q and K written C, X and Z written S, Y and J written I, V written U)")
    quarters = [[under((s + e) / 2 % 360, rings[4]) for _, s, e in rings[2][q * 17 : q * 17 + 17]] for q in range(4)]
    text_words = {name: [w for line in pages[name].lines if line.kind.startswith("P") for w in line.words] for name in PAGES}
    whole = [w for page in pages.values() for line in page.lines if line.kind.startswith("P") for w in line.words]
    languages = {name: fold(read_text(name)[:60000]) for name in TEXTS}

    print("\n   device 1: a disc of seventeen marks against a ring of seventeen letters, setting = how far the disc is turned")
    for k in (0, 4):
        print(f"     setting {k}: " + " ".join(f"{c}={ROW[(i + k) % 17]}" for i, c in enumerate(LETTERS)))
        print(f"     AQUA -> {' '.join(fold(['aqua'])[0])} -> " + " ".join(ROW[(LETTERS.index(c) + k) % 17] for c in fold(["aqua"])[0]))
    sentence = "aqua vitae est medicina omnium infirmitatum"
    print(f"     '{sentence}' at setting 0 -> " + " . ".join(" ".join(ROW[LETTERS.index(c)] for c in w) for w in fold(sentence.split())))
    decode = {("r" if m == "r2" else m): LETTERS[i] for i, m in reversed(list(enumerate(ROW)))}
    decode["f"] = decode["p"]
    print("     read back (setting 0; r is two marks of the series that the transliteration cannot tell apart, read as D; a dot is a glyph that is not on the disc):")
    for name in PAGES:
        for line in [l for l in pages[name].lines if l.kind.startswith("P")][:3]:
            print(f"        {line.locus:9s} {' '.join(''.join(w) for w in line.words)}")
            print(f"        {'':9s} {' '.join(''.join(decode.get(g, '·') for g in w) for w in line.words)}")
    report_reading("device 1", {**text_words, "whole text": whole}, lambda w: [decode.get(g) for g in w], languages, rng)
    used = Counter(g for w in whole for g in w)
    total = sum(used.values())
    print("     how often every mark of the disc stands in the text: " + " ".join(f"{m}={(used[m] + (used['f'] if m == 'p' else 0)) / total:.2%}" for m in ROW if m != "r2") + "; marks under 0,1 %: " + str(sum((used[m] + (used["f"] if m == "p" else 0)) / total < 0.001 for m in ROW if m != "r2") + 0))
    for name, words in languages.items():
        counts = Counter(c for w in words for c in w)
        low = min(counts[c] / sum(counts.values()) for c in LETTERS)
        print(f"     {name}: rarest of the 17 letters {low:.2%}; letters under 0,1 %: {sum(counts[c] / sum(counts.values()) < 0.001 for c in LETTERS)}")

    print("\n   device 2: the second ring against the fourth ring as they stand on the page, setting = quarter (figure)")
    for q, row in enumerate(quarters, 1):
        outputs = ["".join(p) for p in row]
        print(f"     quarter {q}: " + " ".join(f"{m}>{o}" for m, o in zip(ROW, outputs)) + f"   different outputs {len(set(outputs))} of 17")
        print(f"       AQUA -> " + " ".join(outputs[LETTERS.index(c)] for c in fold(["aqua"])[0]))
    print(f"     '{sentence}' at quarter 1 -> " + " . ".join(" ".join("".join(quarters[0][LETTERS.index(c)]) for c in w) for w in fold(sentence.split())))
    for q, row in enumerate(quarters, 1):
        back: dict[str, set] = {}
        for i, piece in enumerate(row):
            back.setdefault("".join(piece), set()).add(LETTERS[i])
        whole_words = sum("".join(w) in back for w in whole) / len(whole)
        glyph_hits = [len(back[g]) for w in whole for g in w if g in back]
        print(f"     quarter {q} read back on the whole text: words that are an output as they stand {whole_words:.1%}; glyphs that are an output {len(glyph_hits) / total:.1%}, each standing for {sum(glyph_hits) / max(1, len(glyph_hits)):.2f} letters on average; outputs: " + " ".join(f"{o}={''.join(sorted(l))}" for o, l in back.items()))
    first = {}
    for i, piece in enumerate(quarters[0]):
        first.setdefault("".join(piece), LETTERS[i])
    print("     read back (quarter 1, the first letter that fits; a dot is a glyph that is no output):")
    for name in PAGES:
        for line in [l for l in pages[name].lines if l.kind.startswith("P")][:2]:
            print(f"        {line.locus:9s} {' '.join(''.join(w) for w in line.words)}")
            print(f"        {'':9s} {' '.join(first.get(''.join(w), ''.join(first.get(g, '·') for g in w)) for w in line.words)}")
    report_reading("device 2, quarter 1", {**text_words, "whole text": whole}, lambda w: [first.get(g) for g in w], languages, rng)

    print("\n   device 3: the table of items, a group of marks -> a word, one column for ring 1 and one for ring 3")
    groups = list(dict.fromkeys(i[1] for i in items))
    for g in groups:
        cells = ["/".join("".join(i[2]) for i in items if i[1] == g and i[0] == ring) or "-" for ring in (1, 3)]
        letters = "".join(LETTERS[PLACE[m][0] - 1] if m in PLACE else "?" for m in g)
        print(f"     [{' '.join(g):7s}] letters {letters:4s} ring 1: {cells[0]:16s} ring 3: {cells[1]}")
    usable = {tuple(LETTERS[p - 1] for p in combo) for g in groups if all(m in PLACE for m in g) for combo in product_of([PLACE[m] for m in g])}
    print(f"     groups of marks: {len(groups)}; groups all of whose marks stand in the series (so that they can be letters): {sum(all(m in PLACE for m in g) for g in groups)}; as letters: {' '.join(''.join(u) for u in sorted(usable))}")
    aqua = fold(["aqua"])[0]
    print(f"     AQUA -> {aqua} -> pairs {aqua[:2]} {aqua[2:]} -> marks [{' '.join(ROW[LETTERS.index(c)] for c in aqua[:2])}] [{' '.join(ROW[LETTERS.index(c)] for c in aqua[2:])}] -> ring 1: soefchees + (not in the table); ring 3: okeeod + (not in the table)")
    table_words = {}
    for i in items:
        if all(m in PLACE for m in i[1]):
            for combo in product_of([PLACE[m] for m in i[1]]):
                table_words.setdefault((i[0], "".join(LETTERS[p - 1] for p in combo)), "".join(i[2]))
    for ring in (1, 3):
        written = []
        for w in fold(sentence.split()):
            written.append(" ".join(table_words.get((ring, w[i : i + 2]), f"[{w[i : i + 2]}?]") for i in range(0, len(w), 2)))
        print(f"     '{sentence}' with the column of ring {ring} -> " + " . ".join(written))
    for name, words in languages.items():
        pairs = [w[i : i + 2] for w in words for i in range(0, len(w), 2)]
        hit = sum(tuple(p) in usable for p in pairs)
        print(f"     {name}: {hit / len(pairs):.1%} of the pairs of letters are in the table ({len(set(pairs))} different pairs in the text, the table has {len([u for u in usable if len(u) == 2])} pairs and {len([u for u in usable if len(u) == 1])} single letters)")
    item_words = list(dict.fromkeys("".join(i[2]) for i in items))
    count = Counter("".join(w) for w in whole)
    print("     the words of the items in the paragraph text of the whole manuscript: " + " ".join(f"{w}={count[w]}" for w in item_words))
    here = {"".join(i[2]) for i in items}
    others = [("".join(p[0])) for ring in (1, 3) for p in rings[ring] if len(p[0]) > 1 and "".join(p[0]) not in here]
    other_pages = ["".join(w) for page in pages.values() if page.name != "f57v" for line in page.lines if line.kind.startswith("C") for w in line.words if len(w) > 1]
    for name, found in (("words of the items", item_words), ("the other words of rings 1 and 3", list(dict.fromkeys(others))), ("words of the circular texts of other pages", list(dict.fromkeys(other_pages)))):
        print(f"     {name:45s} {len(found):4d} different, standing in the paragraph text: {sum(count[w] > 0 for w in found) / len(found):.0%}, five times or more: {sum(count[w] >= 5 for w in found) / len(found):.0%}")
    for name in PAGES:
        words = ["".join(w) for w in text_words[name]]
        print(f"     {name}: {sum(w in here for w in words)} of {len(words)} words are words of the table ({' '.join(sorted({w for w in words if w in here})) or 'none'})")
    print(f"     whole text: {sum(count[w] for w in here) / len(whole):.1%} of the words are words of the table (daiin and aiin make {(count['daiin'] + count['aiin']) / len(whole):.1%})")
    pieces_reading(pages, whole, text_words, languages, rng)
    on_disc = sum(used[g] for g in set(decode)) / total
    rare = sum((used[m] + (used["f"] if m == "p" else 0)) / total < 0.001 for m in ROW if m != "r2")
    covered = [sum(tuple(w[i : i + 2]) in usable for w in words for i in range(0, len(w), 2)) / sum(len(range(0, len(w), 2)) for w in words) for words in languages.values()]
    draw_two(quarters)
    draw_table(items, groups, covered, sum(all(m in PLACE for m in g) for g in groups))
    return on_disc, rare


def product_of(options: list[tuple[int, ...]]) -> list[tuple[int, ...]]:
    out: list[tuple[int, ...]] = [()]
    for option in options:
        out = [o + (p,) for o in out for p in option]
    return out


def report_reading(name: str, texts: dict, read_word, languages: dict, rng: random.Random) -> None:
    print(f"     {name}: what comes out")
    latin = {n: profile(Counter(c for w in words for c in w)) for n, words in languages.items()}
    for title, words in texts.items():
        read_words = [read_word(w) for w in words]
        letters = [c for w in read_words for c in w]
        got = [c for c in letters if c]
        pairs = [(a, b) for w in read_words for a, b in zip(w, w[1:]) if a and b]
        counts = Counter(got)
        print(f"        {title:10s} {len(words):6d} words, glyphs read {len(got) / max(1, len(letters)):.0%}, words read whole {sum(all(w) for w in read_words) / max(1, len(words)):.0%}, different letters used {len(counts)} of 17, most common " + " ".join(f"{c} {n / len(got):.0%}" for c, n in counts.most_common(5)) + "; distance of the sorted frequencies from " + ", ".join(f"{n.split('_')[0]} {apart(profile(counts), p):.2f}" for n, p in latin.items()) + f"; neighbouring letters share {shared(pairs, rng):.2f} bit ({len(pairs)} pairs)")
    names = list(languages)
    words = languages[names[0]]
    half = len(words) // 2
    print(f"        scale of the distance: two halves of the Latin text {apart(profile(Counter(c for w in words[:half] for c in w)), profile(Counter(c for w in words[half:] for c in w))):.2f}; Latin against Italian {apart(latin[names[0]], latin[names[1]]):.2f}; Latin against 17 equally common letters {apart(latin[names[0]], [1 / 17] * 17):.2f}; Latin written with the device and read back {apart(latin[names[0]], profile(Counter(c for w in words for c in w))):.2f}")
    for n, found in languages.items():
        pairs = [(a, b) for w in found[:20000] for a, b in zip(w, w[1:])]
        mixed = [c for w in found[:20000] for c in w]
        rng.shuffle(mixed)
        print(f"        {n}: neighbouring letters share {shared(pairs, rng):.2f} bit; the same letters shuffled {shared(list(zip(mixed, mixed[1:])), rng):.2f}")


def pieces_reading(pages: dict, whole: list, text_words: dict, languages: dict, rng: random.Random) -> None:
    """
    The marks as numbers of the places of two discs of pieces: the front piece of the word is one of 17 places of
    the first disc, the back piece one of 17 places of the second, so every word reads back as two letters.
    """
    from slot_rings import cut
    from slot_rings import three

    front, back = settings(pages)
    print("\n   device 3b: the marks number the places of two discs of pieces (first mark = front piece, second mark = back piece); which piece stands at which mark the page does not say, the order here is by frequency")
    print("     front disc: " + " ".join(f"{LETTERS[i]}={f or '-'}" for i, f in enumerate(front)))
    print("     back disc:  " + " ".join(f"{LETTERS[i]}={b or '-'}" for i, b in enumerate(back)))
    latin = {n: profile(Counter(c for w in words for c in w)) for n, words in languages.items()}
    for title, words in {**text_words, "whole text": whole}.items():
        cuts = [three(c) if c else None for c in map(cut, words)]
        read_words = [(LETTERS[front.index(c[0])] if c and c[0] in front else None, LETTERS[back.index(c[2])] if c and c[2] in back else None) for c in cuts]
        both = [w for w in read_words if w[0] and w[1]]
        counts_front = Counter(w[0] for w in read_words if w[0])
        counts_back = Counter(w[1] for w in read_words if w[1])
        print(f"        {title:10s} {len(words):6d} words, read whole {len(both) / len(words):.0%}; sorted frequencies of the front letters against " + ", ".join(f"{n.split('_')[0]} {apart(profile(counts_front), p):.2f}" for n, p in latin.items()) + "; of the back letters " + ", ".join(f"{n.split('_')[0]} {apart(profile(counts_back), p):.2f}" for n, p in latin.items()) + f"; front and back letter share {shared(both, rng):.2f} bit")
    for name in PAGES:
        for line in [l for l in pages[name].lines if l.kind.startswith("P")][:2]:
            cuts = [three(c) if c else None for c in map(cut, line.words)]
            print(f"        {line.locus:9s} {' '.join(''.join(w) for w in line.words)}")
            print(f"        {'':9s} {' '.join((LETTERS[front.index(c[0])] if c[0] in front else '·') + (LETTERS[back.index(c[2])] if c[2] in back else '·') if c else '··' for c in cuts)}")
    for n, found in languages.items():
        pairs = [(w[i], w[i + 1]) for w in found[:40000] for i in range(0, len(w) - 1, 2)]
        print(f"        {n}: the two letters of a pair share {shared(pairs, rng):.2f} bit")


RIM_WORDS = ("otodaram", "oparairdly", "olkeedal", "otardaly")
RAY_WORDS = ("ara?arar", "okeely", "ocfhorokear", "arkaldy")
HEADS = ((12, "horní"), (93, "pravá"), (182, "dolní"), (270, "levá"))
HANDS = ((37, 464, "horní"), (310, 248, "horní"), (119, 257, "pravá"), (137, 276, "dolní"), (215, 463, "dolní"), (236, 367, "levá"))


def script(a: tuple, b: tuple) -> list[tuple[str, int]]:
    """
    The shortest rewriting of one word into another, glyph by glyph: a list of (operation, place in the first
    word); the operation is "x→y" (replace), "−x" (drop) or "+y" (insert).
    """
    cost = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        cost[i][0] = i
    for j in range(len(b) + 1):
        cost[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            cost[i][j] = min(cost[i - 1][j] + 1, cost[i][j - 1] + 1, cost[i - 1][j - 1] + (a[i - 1] != b[j - 1]))
    i, j, steps = len(a), len(b), []
    while i or j:
        if i and j and cost[i][j] == cost[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            if a[i - 1] != b[j - 1]:
                steps.append((f"{a[i - 1]}→{b[j - 1]}", i))
            i, j = i - 1, j - 1
        elif i and cost[i][j] == cost[i - 1][j] + 1:
            steps.append((f"−{a[i - 1]}", i))
            i -= 1
        else:
            steps.append((f"+{b[j - 1]}", i + 1))
            j -= 1
    return steps[::-1]


def shift_of(operation: str) -> int | None:
    if "→" not in operation:
        return None
    x, y = operation.split("→")
    if x in PLACE and y in PLACE:
        return (PLACE[y][0] - PLACE[x][0]) % 17
    return None


def chain_measures(words: list[tuple]) -> tuple[float, int, int, int, int, int]:
    """
    A ring of words, every word rewritten into the next and the last into the first: the mean length of a step
    (share of the longer word), how many operations stand in two or more steps, how many stand there at the same
    place of the word, whether all the words begin with the same glyph, how many different second glyphs they
    have, and how many replacements are one and the same shift along the series of seventeen.
    """
    steps = [script(a, b) for a, b in zip(words, words[1:] + words[:1])]
    length = sum(len(st) / max(len(a), len(b)) for st, a, b in zip(steps, words, words[1:] + words[:1])) / len(steps)
    seen = Counter(op for st in steps for op in {o for o, _ in st})
    placed = Counter(op for st in steps for op in set(st))
    shifts = Counter(k for st in steps for o, _ in st if (k := shift_of(o)))
    return length, sum(n > 1 for n in seen.values()), sum(n > 1 for n in placed.values()), int(len({w[0] for w in words}) == 1), len({w[1] for w in words}), max(shifts.values(), default=0)


def chain(pages: dict, items: list, rng: random.Random) -> None:
    print("\n7. the chain: one word passed from figure to figure through four settings")
    rim_words = [glyphs(w) for w in RIM_WORDS]
    ray_words = [glyphs(w) for w in RAY_WORDS]
    both = [w for pair in zip(rim_words, ray_words) for w in pair]
    print("   places (clockwise from the top): gap top-right " + f"{RIM_WORDS[0]} / {RAY_WORDS[0]}; gap right-bottom {RIM_WORDS[1]} / {RAY_WORDS[1]}; gap bottom-left {RIM_WORDS[2]} / {RAY_WORDS[2]}; gap left-top {RIM_WORDS[3]} / {RAY_WORDS[3]}")
    print("   by pieces:")
    for w in rim_words + ray_words:
        print(f"        {''.join(w):12s} first glyph {w[0]:3s} second {w[1]:3s} count of e {sum(g == 'e' for g in w)}  ending {parts(w)[2]:4s} length {len(w)}")
    for name, words in (("round the rim", rim_words), ("the rays", ray_words), ("rim and ray in turn", both)):
        print(f"   {name}, clockwise:")
        for a, b in zip(words, words[1:] + words[:1]):
            steps = script(a, b)
            moves = [f"{o}({shift_of(o):+d})" if shift_of(o) else o for o, _ in steps]
            print(f"        {''.join(a):12s} -> {''.join(b):12s} {len(steps)} operations of {max(len(a), len(b))}: {' '.join(moves)}")
        print("        (against the clock the same steps run backwards: every x→y becomes y→x, + becomes −; the measures below do not change)")
    pool: dict[str, list] = {}
    for page in pages.values():
        if page.section in "CAZ" and page.name != "f57v":
            found = [w for line in page.lines if line.kind[0] in "LR" for w in line.words if len("".join(w)) >= 5]
            if len(found) >= 8:
                pool[page.name] = found
    everything = [w for found in pool.values() for w in found]
    names = ("mean step (share of the word rewritten)", "operations standing in two or more steps", "the same, at the same place of the word", "all begin with the same glyph", "different second glyphs", "replacements that are one shift along the series")
    for title, words in (("round the rim (4 words)", rim_words), ("the rays (4 words)", ray_words), ("rim and ray in turn (8 words)", both)):
        real = chain_measures(words)
        index = by_length(everything)
        drawn = [chain_measures(matched(index, words, rng)) for _ in range(SHUFFLES // 4)]
        pages_index = [by_length(found) for found in pool.values()]
        same = []
        while len(same) < SHUFFLES // 4:
            found = matched(rng.choice(pages_index), words, rng)
            if found and len(set(found)) == len(found):
                same.append(chain_measures(found))
        print(f"   {title}: control = as many random inscriptions of other pages with circles ({len(everything)} words, {len(pool)} pages), each of the length of the f57v word at its place give or take one glyph")
        for k, name in enumerate(names):
            alike = (lambda h: h[k] <= real[k]) if k in (0, 4) else (lambda h: h[k] >= real[k])
            print(f"        {name:48s} f57v {real[k]:5.2f}; random from all pages {sum(h[k] for h in drawn) / len(drawn):5.2f} (as regular or more in {sum(map(alike, drawn)) / len(drawn):.0%}); from one page {sum(h[k] for h in same) / len(same):5.2f} ({sum(map(alike, same)) / len(same):.0%})")
        recurring = Counter(op for a, b in zip(words, words[1:] + words[:1]) for op in {o for o, _ in script(a, b)})
        print("        operations standing in two or more steps: " + (" ".join(f"{op}×{n}" for op, n in recurring.most_common() if n > 1) or "none"))
    joint = [likeness4(matched(by_length(everything), rim_words, rng)) for _ in range(SHUFFLES)]
    real = likeness4(rim_words)
    print(f"   the four rim inscriptions: begin with the same glyph and have 3 or fewer different second glyphs and a mean step of {real[0]:.2f} or less: random four from all pages {sum(h[1] and h[2] <= 3 and h[0] <= real[0] for h in joint) / len(joint):.1%}; four beginning with o among them {sum(h[3] for h in joint) / len(joint):.1%}")
    second = [w[1] for w in rim_words]
    mapping: dict[str, set] = {}
    for a, b in zip(second, second[1:] + second[:1]):
        mapping.setdefault(a, set()).add(b)
    print(f"   second glyph round the rim: {' → '.join(second)} → {second[0]}; as a rule 'glyph -> next glyph': " + ", ".join(f"{a} gives {'/'.join(sorted(b))}" for a, b in mapping.items()) + f"; one rule for all four steps: {all(len(b) == 1 for b in mapping.values())}; places in the series {' '.join(str(PLACE[g][0]) for g in second)}, steps {' '.join(str((PLACE[b][0] - PLACE[a][0]) % 17) for a, b in zip(second, second[1:] + second[:1]))}")
    made = [tuple(ROW[(LETTERS.index(c) + k) % 17] for c in "AMICUS") for k in (0, 4, 8, 12)]
    planted = chain_measures(made)
    print(f"   control with a planted chain (AMICUS written at settings 0, 4, 8, 12 of the disc of seventeen): mean step {planted[0]:.2f}, replacements that are one shift {planted[5]} of {sum(len(script(a, b)) for a, b in zip(made, made[1:] + made[:1]))}; turned four times by 4 places the word comes back after 17 turns, not after 4 (17 has no divisor 4)")
    print("   the pairs of rings 1 and 3 under the same marks:")
    pairs = [(a[1], a[2], b[2]) for a in items for b in items if a[0] == 1 and b[0] == 3 and a[1] == b[1]]
    scripts = []
    for marks, a, b in pairs:
        steps = script(a, b)
        scripts.append({o for o, _ in steps})
        print(f"        [{' '.join(marks)}] {''.join(a):10s} -> {''.join(b):10s} {len(steps)} operations of {max(len(a), len(b))}: {' '.join(o for o, _ in steps)};  by pieces {'/'.join(parts(a))} -> {'/'.join(parts(b))}")
    common = sum(len(x & y) for i, x in enumerate(scripts) for y in scripts[i + 1 :])
    ones = [i[2] for i in items if i[0] == 1]
    threes = [i[2] for i in items if i[0] == 3]
    hits = []
    for _ in range(SHUFFLES // 4):
        found = [{o for o, _ in script(a, b)} for a, b in zip(rng.sample(ones, len(pairs)), rng.sample(threes, len(pairs)))]
        hits.append(sum(len(x & y) for i, x in enumerate(found) for y in found[i + 1 :]))
    print(f"        operations common to two of the {len(pairs)} rewritings: {common}; random words of ring 1 against random words of ring 3: mean {sum(hits) / len(hits):.2f}, as many or more in {sum(h >= common for h in hits) / len(hits):.0%}")
    print("   hands (angle, distance from the centre): " + "; ".join(f"{who} {angle}° {radius}" for angle, radius, who in HANDS))
    for (a, _), (b, _) in zip(HEADS, HEADS[1:] + HEADS[:1]):
        inside = [(angle, who) for angle, _, who in HANDS if (angle - a) % 360 < (b - a) % 360]
        print(f"        gap {a}° to {b}°: hands " + (", ".join(f"{who} at {angle}°" for angle, who in inside) or "none"))
    draw_chain(rim_words, ray_words)


def likeness4(words: list[tuple]) -> tuple[float, bool, int, bool]:
    steps = [len(script(a, b)) / max(len(a), len(b)) for a, b in zip(words, words[1:] + words[:1])]
    return sum(steps) / len(steps), len({w[0] for w in words}) == 1, len({w[1] for w in words}), all(w[0] == "o" for w in words)


def draw_chain(rim_words: list[tuple], ray_words: list[tuple]) -> None:
    from figure_parts import polar
    from figure_parts import turning

    cx, cy, radius = 500, 470, 235
    items = [text(500, 30, "Řetěz na f57v: čtyři postavy, mezi nimi nápisy, u každého kroku přepis slova na další", 17, weight="bold")]
    items.append(f'<circle cx="{cx}" cy="{cy}" r="{radius + 95}" fill="none" stroke="{SOFT}" stroke-width="1"/>')
    items.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="#ffffff" stroke="{SOFT}" stroke-width="1"/>')
    items.append(text(cx, cy + 4, "střed", 10, fill=SOFT))
    looks = {"horní": "tvář není vidět", "pravá": "hledí dolů", "dolní": "hledí vlevo", "levá": "hledí dolů ke středu"}
    for angle, name in HEADS:
        x, y = polar(cx, cy, 150, angle)
        items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="34" fill="#eef1f4" stroke="#1d2733" stroke-width="1.4"/>')
        items.append(text(x, y - 4, name, 11, weight="bold"))
        items.append(text(x, y + 10, "postava", 10, fill=SOFT))
        lx, ly = polar(cx, cy, 150, angle)
        items.append(text(lx, ly + 50 if angle not in (182,) else ly - 42, looks[name], 10, fill=SOFT))
    for angle, distance, who in HANDS:
        head = next(a for a, n in HEADS if n == who)
        a, b = polar(cx, cy, 150, head), polar(cx, cy, 60 + distance * 0.42, angle)
        items.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#1d2733" stroke-width="2" stroke-dasharray="5 3"/>')
        items.append(f'<circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="5" fill="#1d2733"/>')
    gaps = (52, 137, 226, 318)
    for k, gap in enumerate(gaps):
        x, y = polar(cx, cy, radius + 40, gap)
        items.append(f'<rect x="{x - 62:.1f}" y="{y - 26:.1f}" width="124" height="46" rx="6" fill="#fff6e0" stroke="#1d2733" stroke-width="1"/>')
        items.append(text(x, y - 8, "".join(rim_words[k]), 13, weight="bold", mono=True))
        items.append(text(x, y + 12, RAY_WORDS[k] if k != 2 else "ocfhor okear", 11, mono=True, fill=SOFT))
    for k in range(4):
        start, end = gaps[k] + 20, gaps[(k + 1) % 4] - 20 + (360 if k == 3 else 0)
        items.append(turning(cx, cy, radius + 78, start, end))
        steps = script(rim_words[k], rim_words[(k + 1) % 4])
        middle = ((start + end) / 2) % 360
        x, y = polar(cx, cy, radius + 150, middle)
        x, y = min(max(x, 150), 850), max(y, 70)
        items.append(text(x, y - 8, f"{len(steps)} změn z {max(len(rim_words[k]), len(rim_words[(k + 1) % 4]))} znaků", 12, weight="bold", fill=RUST))
        items.append(text(x, y + 10, " ".join(o for o, _ in steps), 11, mono=True, fill=RUST))
    bottom = cy + radius + 190
    recurring = Counter(op for a, b in zip(rim_words, rim_words[1:] + rim_words[:1]) for op in {o for o, _ in script(a, b)})
    again = [op for op, n in recurring.items() if n > 1]
    second = " → ".join(w[1] for w in rim_words + rim_words[:1])
    notes = [
        "Žlutě: nápis po obvodu (tučně) a paprskový nápis ve stejné mezeře mezi postavami. Čárkovaně: paže, tečka je dlaň (poloha ze skenu).",
        "Červeně: nejkratší přepis obvodového nápisu na další po směru hodin (x→y záměna, −x vypuštění, +y vložení).",
        f"Ve dvou krocích se opakuje jen {' a '.join(again) if again else 'nic'}; ve všech čtyřech žádná změna. Druhý znak jde {second}: po t jednou p, jednou t.",
        "Dlaně se scházejí ve dvou mezerách (pravá s dolní, dolní s levou). Směr kolem dokola z nich ani z pohledů nevychází.",
    ]
    for k, note in enumerate(notes):
        items.append(text(30, bottom + 20 * k, note, 12, "start", fill=SOFT if k < 2 else "#1d2733"))
    (FIGURES / "f57v_04_retez_postav.svg").write_text(svg(1000, int(bottom + 20 * len(notes) + 6), items), encoding="utf-8")


def rings_of(letter: int | None, turned: int, inner: list[str], outer_r: float, width: float = 26, inner_width: float = 30, turns: bool = False, size: int = 11) -> list[dict]:
    offset = letter or 0
    return [
        {"labels": list(LETTERS), "inner": outer_r - width, "outer": outer_r, "fill": "#ffffff", "offset": offset, "picked": letter, "size": size},
        {"labels": inner, "inner": outer_r - width - inner_width - 2, "outer": outer_r - width - 2, "fill": BLUE, "offset": (offset + turned) % 17, "picked": None if letter is None else (letter + turned) % 17, "turns": turns, "size": size - 1},
    ]


def draw_disc(found: tuple[float, int]) -> None:
    marks = ["r" if m == "r2" else m for m in ROW]
    aqua = fold(["aqua"])[0]
    items = [text(500, 30, "Pomůcka 1: kotouč se sedmnácti značkami z druhého prstence f57v", 18, weight="bold")]
    items.append(text(40, 62, "1. Pomůcka v klidu", 15, "start", weight="bold"))
    wheel(items, 230, 270, rings_of(None, 0, marks, 170, 34, 44, size=13), "čep")
    notes = [
        "Vnější mezikruží (pevné): 17 písmen latinky podle abecedy.",
        "To je předpoklad; stránka žádnou abecedu vstupu neukazuje.",
        "Vnitřní kotouč (otočný): 17 značek druhého prstence v pořadí,",
        "v jakém stojí na stránce. Znaky ‹169› až ‹172› jsou vzácné tvary.",
        "Nastavení: o kolik míst je vnitřní kotouč pootočený.",
        "Čtyři postavy = čtyři nastavení; o kolik, stránka neříká.",
        "Výroba: dva kruhy z pergamenu na jednom čepu, jeden pohyblivý díl.",
    ]
    for k, note in enumerate(notes):
        items.append(text(450, 170 + 24 * k, note, 13, "start", fill=SOFT if k in (1, 5) else "#1d2733"))
    items.append(text(40, 490, "2. Zápis slova AQUA (píše se A C U A), nastavení 0: písmeno se otočí pod ukazatel a pod ním se čte značka", 15, "start", weight="bold"))
    for k, c in enumerate(aqua):
        cx = 135 + 245 * k
        wheel(items, cx, 640, rings_of(LETTERS.index(c), 0, marks, 105, 24, 32, size=10))
        items.append(text(cx, 775, f"{k + 1}. {c} → {ROW[LETTERS.index(c)]}", 14, weight="bold"))
        if k:
            items.append(arrow(cx - 135, 640, cx - 112, 640))
    items.append(text(40, 825, "3. Výsledek a jiné nastavení", 15, "start", weight="bold"))
    items.append(text(40, 852, "Nastavení 0: AQUA → o d ‹172› o. Čtyři znaky, žádné slovo rukopisu.", 13, "start"))
    items.append(text(40, 874, "Nastavení 4 (vnitřní kotouč otočený o čtyři místa): AQUA → " + " ".join(ROW[(LETTERS.index(c) + 4) % 17] for c in aqua).replace("r2", "r") + ".", 13, "start"))
    wheel(items, 800, 1000, rings_of(0, 4, marks, 105, 24, 32, turns=True, size=10))
    items.append(text(800, 1135, "nastavení 4: A → v", 14, weight="bold"))
    items.append(text(40, 960, "Zpět se čte stejně, od značky k písmenu.", 13, "start"))
    items.append(text(40, 984, f"Text rukopisu se takhle číst nedá: na kotouči je jen {found[0] * 100:.0f} % jeho znaků", 13, "start", fill=RUST))
    items.append(text(40, 1006, f"a {found[1]} ze 16 různých značek v něm stojí méně než jednou z tisíce znaků.", 13, "start", fill=RUST))
    FIGURES.mkdir(parents=True, exist_ok=True)
    (FIGURES / "f57v_01_kotouc_sedmnact.svg").write_text(svg(1000, 1160, items), encoding="utf-8")


def draw_two(quarters: list) -> None:
    marks = ["r" if m == "r2" else m for m in ROW]
    aqua = fold(["aqua"])[0]
    inner = [["".join(p) for p in row] for row in quarters]
    items = [text(500, 30, "Pomůcka 2: druhý prstenec proti čtvrtému, jak stojí na stránce", 18, weight="bold")]
    items.append(text(40, 62, "1. Pomůcka v klidu (čtvrtina u první postavy)", 15, "start", weight="bold"))

    def both(letter: int | None, quarter: int, outer_r: float, size: int) -> list[dict]:
        offset = letter or 0
        band = 22 if outer_r > 150 else 17
        green = 62 if outer_r > 150 else 50
        return [
            {"labels": list(LETTERS), "inner": outer_r - band, "outer": outer_r, "fill": "#ffffff", "offset": offset, "picked": letter, "size": size},
            {"labels": marks, "inner": outer_r - 2 * band - 6, "outer": outer_r - band - 2, "fill": BLUE, "offset": offset, "picked": letter, "size": size - 1},
            {"labels": inner[quarter], "inner": outer_r - 2 * band - 8 - green, "outer": outer_r - 2 * band - 8, "fill": GREEN, "offset": offset, "picked": letter, "size": size - 2},
        ]

    wheel(items, 230, 280, both(None, 0, 180, 13), "čep")
    notes = [
        "Vnější mezikruží: 17 písmen latinky (předpoklad).",
        "Modré mezikruží: 17 značek druhého prstence.",
        "Zelené mezikruží: co stojí ve čtvrtém prstenci pod každou",
        "značkou, odečteno z úhlů na skenu.",
        "Nastavení: která ze čtyř čtvrtin (postav) se čte.",
        f"V první čtvrtině dá 17 značek jen {len(set(inner[0]))} různých výstupů,",
        f"ve třetí {len(set(inner[2]))} a ve čtvrté {len(set(inner[3]))}: zpět se to přečíst nedá.",
        "Výroba: tři kruhy z pergamenu, dva pohyblivé díly.",
    ]
    for k, note in enumerate(notes):
        items.append(text(460, 170 + 24 * k, note, 13, "start", fill=RUST if k in (5, 6) else "#1d2733"))
    items.append(text(40, 510, "2. Zápis slova AQUA (A C U A), první čtvrtina", 15, "start", weight="bold"))
    for k, c in enumerate(aqua):
        cx = 135 + 245 * k
        i = LETTERS.index(c)
        wheel(items, cx, 670, both(i, 0, 118, 10))
        items.append(text(cx, 812, f"{k + 1}. {c} → {marks[i]} → {inner[0][i]}", 14, weight="bold"))
        if k:
            items.append(arrow(cx - 135, 670, cx - 118, 670))
    items.append(text(40, 862, "3. Výsledek a jiné nastavení", 15, "start", weight="bold"))
    items.append(text(40, 888, "První čtvrtina: AQUA → " + " ".join(inner[0][LETTERS.index(c)] for c in aqua) + ".", 13, "start"))
    items.append(text(40, 910, "Třetí čtvrtina: AQUA → " + " ".join(inner[2][LETTERS.index(c)] for c in aqua) + ".", 13, "start"))
    items.append(text(40, 932, "Ve třetí a čtvrté čtvrtině stojí pod značkami celá slova", 13, "start"))
    items.append(text(40, 954, "(dar, teodar, otodal, sheky, oteeody), jedno pod třemi až pěti značkami.", 13, "start"))
    items.append(text(40, 976, "Různá písmena tak dají totéž slovo.", 13, "start", fill=RUST))
    wheel(items, 800, 1040, both(0, 2, 118, 10))
    items.append(text(800, 1182, f"třetí čtvrtina: A → o → {inner[2][0]}", 14, weight="bold"))
    (FIGURES / "f57v_02_dva_kotouce.svg").write_text(svg(1000, 1205, items), encoding="utf-8")


def draw_table(items_read: list, groups: list, covered: list[float], usable: int) -> None:
    def cells(chosen: list) -> list[list[str]]:
        return [["/".join(READINGS.get((f"prstenec{ring}", "".join(i[2])), "".join(i[2])) for i in items_read if i[1] == g and i[0] == ring) or "" for ring in (1, 3)] for g in chosen]

    items = [text(500, 30, "Pomůcka 3: tabulka položek z prvního a třetího prstence f57v", 18, weight="bold")]
    items.append(text(40, 62, "1. Pomůcka v klidu: skupina značek vlevo, slovo vpravo; sloupec = prstenec = nastavení", 15, "start", weight="bold"))
    names = [" ".join(g) for g in groups]
    bottom = table(items, 60, 84, ["1. prstenec", "3. prstenec"], names, cells(groups), cell=(150, 24), head=100, corner="značky")
    notes = [
        f"Tabulka je opsaná ze stránky: {len(items_read)} položek, {len(groups)} různých skupin značek.",
        "Dvě skupiny (o d, s y) a značka v mají slovo v obou sloupcích.",
        "Výroba: jeden list, žádný pohyblivý díl.",
        f"Na dvojice písmen je potřeba 289 řádků; stránka jich má {len(groups)}",
        f"a jen {usable} skupin je celých ze značek řady sedmnácti.",
    ]
    for k, note in enumerate(notes):
        items.append(text(500, 130 + 24 * k, note, 13, "start", fill=RUST if k > 2 else "#1d2733"))
    top = bottom + 30
    items.append(text(40, top, "2. Zápis slova AQUA: písmena po dvou, každé písmeno je značka řady (A = o, C = d, U = ‹172›)", 15, "start", weight="bold"))
    short = [g for g in groups if len(g) >= 2]
    short_names = [" ".join(g) for g in short]
    row = short.index(("o", "d"))
    table(items, 60, top + 50, ["1. prstenec", "3. prstenec"], short_names, cells(short), pick=(row, 1), cell=(110, 24), head=70, corner="značky")
    items.append(text(205, top + 30, "1. AQ → A C → o d → okeeod", 14, weight="bold"))
    end = table(items, 590, top + 50, ["1. prstenec", "3. prstenec"], short_names, cells(short), cell=(110, 24), head=70, corner="značky")
    items.append(text(735, top + 30, "2. UA → ‹172› o → řádek chybí", 14, weight="bold", fill=RUST))
    items.append(text(40, end + 30, "3. Výsledek a jiné nastavení", 15, "start", weight="bold"))
    items.append(text(40, end + 56, "Sloupec 3. prstence: AQ → okeeod, UA nejde zapsat. Sloupec 1. prstence: AQ → soefchees, UA nejde zapsat.", 13, "start"))
    items.append(text(40, end + 78, f"V latinském textu je v tabulce {covered[0] * 100:.0f} % dvojic písmen, v italském {covered[1] * 100:.0f} %. Zpět: ze slov tabulky stojí v textu rukopisu často jen daiin, aiin, okeey a daiir.", 13, "start", fill=RUST))
    (FIGURES / "f57v_03_tabulka_polozek.svg").write_text(svg(1000, int(end + 100), items), encoding="utf-8")


if __name__ == "__main__":
    main()
