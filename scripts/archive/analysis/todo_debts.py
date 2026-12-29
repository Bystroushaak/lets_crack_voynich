"""
The measurement debts of TODO.md (section 9), one function per question. (RemoteFox, 2 Oct 2026)

hand_four: the rules of the script for hand 4, whose text is almost only rings and rays (loci C and R are
  taken as lines), next to hands 1, 2, 3 and 5 measured on paragraph lines by the same code; for every number
  the range of samples of the same size cut from hands 1 to 3. Controls: the words of every ring shuffled;
  the line marks of hand 3 planted into the shuffled rings.
seriation: sheets of one hand put into the order in which neighbours are most alike (endings, beginnings,
  che against cho), compared with the order of the sheets in the book and inside the quires. Controls: the
  words dealt to the sheets at random; a gradient of the real strength planted into them; the hand's own text
  and real texts cut into pieces of the sheet sizes (is the reading order recovered?).
spread: the 21 facts of the sieve (facts.py) on Voynich B and A: value, the two halves, page bootstrap and
  random halves of the pages without replacement. The resampling is slow and is stored in todo_debts.tsv;
  --resample computes it again.
similarity: Voynich A against B by measures that need no graph matching: shared words and cores, agreement
  of the endings of shared cores, bits per word and per glyph that a model of one sample costs on the other.
  Scale: two halves of one text, two books of one language, related and unrelated languages.
labels: the share of labels found in the text under every definition (types or occurrences, minimum length,
  all labels or pages with text, raw or merged glyphs), with Ponzi's classes of match.
syllables: how unevenly the most frequent syllables of real texts fall into neighbouring blocks (the
  measure of burst.py), against the words and letters of the same texts and against Voynich words.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/todo_debts.py [question ...] [--resample]
"""

from __future__ import annotations

import math
import random
import argparse
import functools
import statistics
import numpy as np
from facts import FACTS
from facts import score
from lines import GLYPHS
from pathlib import Path
from burst import adjacent
from q_marker import LOCUS
from variants import merge
from seam_rule import guess
from seam_rule import start
from label_pages import read
from lm_gain import evaluate
from word_parts import parts
from lm_gain import read_text
from q_marker import PAGE_VAR
from q_marker import tokenize
from collections import Counter
from forward import fingerprint
from pages import voynich_pages
from multiprocessing import Pool
from q_marker import PAGE_HEADER
from lm_gain import voynich_class
from variants import FREE_VARIANTS
from collections import defaultdict
from lexical_share import syllabify
from ending_typology import features
from lines import mutual_information

TRANSCRIPTION = Path("ZL3b-n.txt")
RESAMPLED = Path("todo_debts.tsv")
BOOTSTRAPS = 200
HALF_SAMPLES = 40
WORKERS = 3
VARIANTS = dict(FREE_VARIANTS, sh="ch")
GLYPH_CODES: dict[str, str] = {}
GALLOWS = ("k", "p", "ckh", "cph")
SAMPLES = 40
SHUFFLES = 200
PLANTINGS = 100
SHEET_GROUPS = {"hand 1": ("1", None), "hand 1, herbal sheets": ("1", "H"), "hand 2": ("2", None), "hand 3": ("3", None)}
MINIMUM_SHEET = 200
RESTARTS = 20
NOISE = 20
ORDERS = 5000
SCAN_WORDS = 12_000
BURST_TOKENS = 8_000
WINDOW = 5_000
CHUNK = 500
ALPHABET = 64
PAIRS = 40
MINIMUM_TEXT = 40
FAMILIES = {
    "romance": ("italian", "italianmed", "venetian", "northitalian", "lombard", "sicilian", "castilian", "aragonese", "catalan", "occitan", "portuguese", "frm", "francoitalian", "latin", "navarro", "leonese", "sardinian", "friulian", "piedmontese", "romansh", "judeocastilian"),
    "germanic": ("enhg", "mhg", "mdu", "mnd", "me", "oldenglish", "oldnorse", "gothic"),
    "slavic": ("oldczech", "polish", "croatian"),
    "celtic": ("welsh", "irish", "breton", "cornish", "manx", "gaelic"),
    "finnic": ("finnish", "estonian"),
}
EDGE_MEASURES = ("line start with y/s/d", "inner word with y/s/d", "line start with o", "inner word with o", "-am at line end", "-am inside line", "-y at line end", "-y inside line")

Word = tuple[str, ...]
Line = list[Word]
Paragraph = list[Line]


def main() -> None:
    questions = {"hand_four": hand_four, "seriation": seriation, "spread": spread, "similarity": similarity, "labels": labels, "syllables": syllables}
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("questions", nargs="*", choices=[*questions, []], help="which questions to compute (default: all)")
    parser.add_argument("--resample", action="store_true", help="recompute the stored resampling of the fact sieve")
    arguments = parser.parse_args()

    for name in arguments.questions or questions:
        print(f"\n===== {name}")
        if name == "spread":
            spread(arguments.resample)
            continue

        questions[name]()


def hand_four() -> None:
    """
    Hand 4 next to the other hands, with a ring or a ray as its line.
    """
    rng = random.Random(4)
    pages = read()
    groups = {f"hand {hand}": lines_of(pages, hand, "P") for hand in "1235"}
    groups["4 paragraphs"] = lines_of(pages, "4", "P")
    groups["4 rays"] = lines_of(pages, "4", "R")
    groups["4 rings"] = lines_of(pages, "4", "C")
    for section in "ZCA":
        groups[f"4 rings {section}"] = lines_of(pages, "4", "C", section)

    rings = groups["4 rings"]
    size = sum(map(len, rings))
    edges = sum(len(line) > 2 for line in rings)
    print(f"  hand 4: {size} words in {len(rings)} rings ({edges} with more than two words), {sum(map(len, groups['4 rays']))} words in {len(groups['4 rays'])} rays, {sum(map(len, groups['4 paragraphs']))} words in paragraph lines")

    rows = {name: measure_hand(lines, rng) for name, lines in groups.items()}
    ranges = {}
    for hand in "123":
        own = groups[f"hand {hand}"]
        long = [line for line in own if len(line) > 2]
        by_words = [measure_hand(run_of_words(own, size, rng), rng) for _ in range(SAMPLES)]
        by_lines = [measure_hand(run_of_lines(long, edges, rng), rng) for _ in range(SAMPLES)]
        ranges[hand] = {name: percentiles([s[name] for s in (by_lines if name in EDGE_MEASURES else by_words)]) for name in by_words[0]}

    names = list(rows["4 rings"])[1:]
    print("  words: " + ", ".join(f"{group} {values['words']}" for group, values in rows.items()))
    print(f"\n  the last three columns: 5th–95th percentile of {SAMPLES} runs of hand 1, 2, 3 of the size of the rings ({size} words; for the line marks {edges} lines)")
    print(f"  {'':<28}" + "".join(f"{name:>13}" for name in rows) + "".join(f"{'as rings: ' + h:>16}" for h in "123"))
    for name in names:
        cells = "".join(f"{rows[group][name]:>13.3f}" for group in rows)
        spans = "".join(f"{f'{ranges[h][name][0]:.3f}–{ranges[h][name][1]:.3f}':>16}" for h in "123")
        inside = [h for h in "123" if ranges[h][name][0] <= rows["4 rings"][name] <= ranges[h][name][1]]
        print(f"  {name:<28}{cells}{spans}   rings inside: {''.join(inside) or 'none'}")

    report_ring_controls(rings, groups["hand 3"], rng)


def report_ring_controls(raw_rings: list[Line], raw_model: list[Line], rng: random.Random) -> None:
    """
    The line marks and the seam of the rings against the same rings with the words of every ring shuffled,
    and the share of shuffled texts in which the marks and the seam of hand 3 would be found once planted.
    """
    rings = [[merged(w) for w in line] for line in raw_rings]
    model = [[merged(w) for w in line] for line in raw_model]
    observed = line_marks(rings)
    target = line_marks(model)
    pairs = [(a[-1], start(b)) for line in model for a, b in zip(line, line[1:])]
    starts = Counter(s for _, s in pairs)
    after = defaultdict(Counter)
    for last, first in pairs:
        after[last][first] += 1
    lift = {(last, first): (count + 1) / (sum(row.values()) + 1) / (starts[first] / len(pairs)) for last, row in after.items() for first, count in row.items()}

    pool = [w for line in rings for w in line]
    marked = [w for w in pool if w[0] in ("y", "s", "d")]
    final = {"-am": [w for w in pool if w[-2:] == ("a", "m")], "-y": [w for w in pool if w[-1] == "y"]}
    excess = lambda edge, inner: max(0.0, (target[edge] - target[inner]) / (1 - target[inner]))
    chance = {"start": excess("line start with y/s/d", "inner word with y/s/d"), "-am": excess("-am at line end", "-am inside line")}

    null, planted = [], []
    for i in range(SHUFFLES):
        shuffled = [rng.sample(line, len(line)) for line in rings]
        null.append(contrasts(line_marks(shuffled)))
        if i >= PLANTINGS:
            continue

        text = []
        for line in shuffled:
            line = chained(line, lift, rng)
            if len(line) > 2 and rng.random() < chance["start"]:
                line[0] = rng.choice(marked)
            if len(line) > 2 and rng.random() < chance["-am"]:
                line[-1] = rng.choice(final["-am"])
            text.append(line)
        planted.append(contrasts(line_marks(text)))

    seen = contrasts(observed)
    wanted = contrasts(target)
    print(f"\n  rings against {SHUFFLES} shuffles of the words inside every ring; planted = marks and seam of hand 3 put into {PLANTINGS} shuffled texts")
    print(f"  {'':<34}{'rings':>9}{'shuffled':>10}{'sd':>8}{'z':>7}{'p':>7}{'hand 3':>9}{'planted':>9}{'found':>7}")
    for name in seen:
        column = sorted(n[name] for n in null)
        mean, sd = statistics.fmean(column), statistics.stdev(column)
        p = sum(v >= seen[name] for v in column) / len(column)
        threshold = column[int(0.95 * len(column))]
        found = sum(v[name] > threshold for v in planted) / len(planted)
        print(f"  {name:<34}{seen[name]:>9.3f}{mean:>10.3f}{sd:>8.3f}{(seen[name] - mean) / sd:>+7.1f}{p:>7.3f}{wanted[name]:>9.3f}{statistics.fmean(v[name] for v in planted):>9.3f}{found:>7.0%}")


def chained(line: Line, lift: dict, rng: random.Random) -> Line:
    """
    The words of one line reordered so that every next word is drawn from the rest by the seam table.
    """
    rest = list(line)
    out = [rest.pop(rng.randrange(len(rest)))]
    while rest:
        weights = [lift.get((out[-1][-1], start(w)), 1.0) for w in rest]
        out.append(rest.pop(rng.choices(range(len(rest)), weights)[0]))
    return out


def contrasts(marks: dict[str, float]) -> dict[str, float]:
    return {
        "y/s/d: line start minus inner": marks["line start with y/s/d"] - marks["inner word with y/s/d"],
        "o-: line start minus inner": marks["line start with o"] - marks["inner word with o"],
        "-am: line end minus inner": marks["-am at line end"] - marks["-am inside line"],
        "-y: line end minus inner": marks["-y at line end"] - marks["-y inside line"],
        "qo-: after -y minus after other": marks["qo- after -y"] - marks["qo- after other endings"],
        "seam: accuracy gained": marks["seam: accuracy gained"],
        "seam: last glyph on start (mbit)": marks["seam: last glyph on start (mbit)"],
    }


def line_marks(lines: list[Line]) -> dict[str, float]:
    inside = [(a, b) for line in lines for a, b in zip(line, line[1:])]
    train = [((a[-1],), start(b)) for a, b in inside[::2]]
    test = [((a[-1],), start(b)) for a, b in inside[1::2]]
    long = [line for line in lines if len(line) > 2]
    first = [line[0] for line in long]
    last = [line[-1] for line in long]
    inner = [w for line in long for w in line[1:-1]]
    is_marked = lambda w: w[0] in ("y", "s", "d")
    return {
        "qo- after -y": share(start(b) == "qo" for a, b in inside if a[-1] == "y"),
        "qo- after other endings": share(start(b) == "qo" for a, b in inside if a[-1] != "y"),
        "seam: accuracy gained": guess(train, test) - guess([((), o) for _, o in train], [((), o) for _, o in test]) if test else math.nan,
        "seam: last glyph on start (mbit)": 1000 * mutual_information([(a[-1], start(b)) for a, b in inside]) if inside else math.nan,
        "line start with y/s/d": share(map(is_marked, first)),
        "inner word with y/s/d": share(map(is_marked, inner)),
        "line start with o": share(w[0] == "o" for w in first),
        "inner word with o": share(w[0] == "o" for w in inner),
        "-am at line end": share(w[-2:] == ("a", "m") for w in last),
        "-am inside line": share(w[-2:] == ("a", "m") for w in inner),
        "-y at line end": share(w[-1] == "y" for w in last),
        "-y inside line": share(w[-1] == "y" for w in inner),
    }


def measure_hand(raw: list[Line], rng: random.Random) -> dict[str, float]:
    """
    The measures of hands.py and of the small-text part of hands_full.py on any list of lines in raw glyphs.
    """
    lines = [[merged(w) for w in line] for line in raw]
    words = [w for line in lines for w in line]
    text = " ".join("".join(w) for line in raw for w in line)
    glyphs = Counter()
    pairs = Counter()
    for w in words:
        padded = ("^",) + w + ("$",)
        for a, b in zip(padded, padded[1:]):
            pairs[a, b] += 1
            glyphs[a] += 1
    bits = -sum(c / sum(pairs.values()) * math.log2(c / glyphs[a]) for (a, _), c in pairs.items())
    print_ = fingerprint([list(w) for w in words])
    typology = features(words)

    strings = [["".join(w) for w in line] for line in lines if len(line) >= 2]
    blocks = blocks_of(strings, 200)
    train = [line for i, block in enumerate(blocks) if i % 2 == 0 for line in block]
    test = [line for i, block in enumerate(blocks) if i % 2 == 1 for line in block]
    unigram, class_bigram, word_bigram = evaluate(train, test, voynich_class) if test else (math.nan,) * 3

    twice = lambda ls: share(a == b for line in ls for a, b in zip(line, line[1:]))
    aba = lambda ls: share(a == b for line in ls for a, b in zip(line, line[2:]))
    cut = lambda a, b: text.count(a) / max(1, text.count(a) + text.count(b))
    t, k = text.count("t") - text.count("cth"), text.count("k") - text.count("ckh")
    sh, ch = text.count("sh"), text.count("ch") - sum(text.count(g) for g in ("cth", "ckh", "cph", "cfh"))
    che = sum(1 for w in words for a, b in zip(w, w[1:]) if (a, b) == ("ch", "e"))
    cho = sum(1 for w in words for a, b in zip(w, w[1:]) if (a, b) == ("ch", "o"))
    return {
        "words": len(words),
        "q at word start": share(i == 0 for w in words for i, g in enumerate(w) if g == "q"),
        "n at word end": share(i == len(w) - 1 for w in words for i, g in enumerate(w) if g == "n"),
        "words with two gallows": share(sum(g in GALLOWS for g in w) >= 2 for w in words),
        "positional rigidity": print_["positional_rigidity"],
        "bits per glyph": bits,
        "one-off words": print_["hapax_share"],
        "endings for 90 % of words": typology[0],
        "endings per stem": typology[3],
        **line_marks(lines),
        "class gain (bits)": unigram - class_bigram,
        "word gain (bits)": class_bigram - word_bigram,
        "same word twice / shuffled": against_shuffled(lines, twice, rng),
        "word back after one / shuffled": against_shuffled(lines, aba, rng),
        "pairs seen twice / shuffled": against_shuffled(lines, pairs_seen_twice, rng),
        "frequent words in bursts": adjacent(words, 200, 0, 20),
        "t among k and t": t / max(1, t + k),
        "sh among ch and sh": sh / max(1, sh + ch),
        "aiin among ain and aiin": cut("aiin", "ain"),
        "words with ed": share(any(pair == ("e", "d") for pair in zip(w, w[1:])) for w in words),
        "che among che and cho": che / max(1, che + cho),
    }


def pairs_seen_twice(lines: list[Line]) -> float:
    """
    Share of neighbouring word pairs that stand in the text more than once.
    """
    pairs = [pair for line in lines for pair in zip(line, line[1:])]
    counts = Counter(pairs)
    return share(counts[pair] > 1 for pair in pairs)


def against_shuffled(lines: list[Line], rate, rng: random.Random, shuffles: int = 10) -> float:
    """
    A rate measured on the lines over its mean with the words of every line shuffled.
    """
    null = statistics.fmean(rate([rng.sample(line, len(line)) for line in lines]) for _ in range(shuffles))
    return rate(lines) / null if null else math.nan


def blocks_of(lines: list, size: int) -> list[list]:
    """
    Consecutive lines gathered into blocks of at least `size` words.
    """
    blocks = [[]]
    for line in lines:
        if sum(map(len, blocks[-1])) >= size:
            blocks.append([])
        blocks[-1].append(line)
    return blocks


def run_of_words(lines: list[Line], size: int, rng: random.Random) -> list[Line]:
    """
    Consecutive lines from a random place, as many as hold `size` words.
    """
    total = sum(map(len, lines))
    while True:
        first = rng.randrange(len(lines))
        out = []
        for line in lines[first:]:
            if sum(map(len, out)) >= size:
                return out
            out.append(line)
        if sum(map(len, out)) >= min(size, total):
            return out


def run_of_lines(lines: list[Line], count: int, rng: random.Random) -> list[Line]:
    first = rng.randrange(max(1, len(lines) - count + 1))
    return lines[first : first + count]


def lines_of(pages: dict, hand: str, kind: str, section: str | None = None) -> list[Line]:
    return [line.words for page in pages.values() if page.hand == hand and section in (None, page.section) for line in page.lines if line.kind[0] == kind and line.words]


def merged(word: Word) -> Word:
    return tuple(GLYPHS.findall(merge("".join(word), VARIANTS)))


def share(hits) -> float:
    hits = list(hits)
    return sum(hits) / len(hits) if hits else math.nan


def percentiles(values: list[float], low: float = 0.05, high: float = 0.95) -> tuple[float, float]:
    ordered = sorted(v for v in values if not math.isnan(v))
    if not ordered:
        return math.nan, math.nan
    return ordered[int(low * len(ordered))], ordered[min(len(ordered) - 1, int(high * len(ordered)))]


def seriation() -> None:
    """
    Sheets of one hand ordered so that neighbours are most alike, against the order of the book.
    """
    rng = random.Random(2)
    for group, sheets in sheets_by_group().items():
        report_sheet_order(group, sheets, rng)

    report_text_order()


def report_sheet_order(group: str, sheets: dict[tuple[str, str], list[Word]], rng: random.Random) -> None:
    keys = list(sheets)
    pieces = list(sheets.values())
    sizes = [len(piece) for piece in pieces]
    n = len(keys)
    matrix = profiles(pieces, voynich_features)
    distance = distances(matrix)
    order = seriate(distance, rng)
    if spearman(places(order), range(n)) < 0:
        order.reverse()
    place = places(order)
    rho = spearman(place, range(n))

    steps = [distance[a][b] for a, b in zip(order, order[1:])]
    shown = "".join(f"{keys[i][0]}{keys[i][1]}" + (" | " if k < n - 1 and steps[k] > 1.5 * statistics.median(steps) else " ") for k, i in enumerate(order))
    print(f"\n  {group}: {n} sheets of at least {MINIMUM_SHEET} words, {sum(sizes)} words; book order: {' '.join(q + b for q, b in keys)}")
    print(f"    most alike neighbours (| = step over 1.5 medians): {shown}")
    print(f"    order against the book: |rho| {abs(rho):.2f} (p {order_p(rho, n):.3f}; 95 % of random orders below {order_threshold(n):.2f})")

    centered = matrix - matrix.mean(0)
    u, singular, _ = np.linalg.svd(centered, full_matrices=False)
    axis = u[:, 0] * singular[0]
    by_axis = [int(i) for i in np.argsort(axis)]
    rho_axis = spearman(places(by_axis), range(n))
    print(f"    first axis against the book: |rho| {abs(rho_axis):.2f} (p {order_p(rho_axis, n):.3f}); path against first axis |rho| {abs(spearman(place, places(by_axis))):.2f}")

    same = lambda sequence: sum(keys[a][0] == keys[b][0] for a, b in zip(sequence, sequence[1:]))
    random_orders = [rng.sample(range(n), n) for _ in range(2000)]
    null = [same(o) for o in random_orders]
    print(f"    neighbours from one quire: {same(order)} of {n - 1} (random orders {statistics.fmean(null):.1f}, p {sum(v >= same(order) for v in null) / len(null):.3f})")

    quires = defaultdict(list)
    for i, (quire, _) in enumerate(keys):
        quires[quire].append(i)
    quires = [members for members in quires.values() if len(members) >= 3]
    if quires:
        inside = lambda position: statistics.fmean(spearman(places(sorted(range(len(members)), key=lambda k: position[members[k]])), range(len(members))) for members in quires)
        observed = inside(place)
        null = []
        for _ in range(2000):
            fake = list(place)
            for members in quires:
                for i, value in zip(members, rng.sample([place[i] for i in members], len(members))):
                    fake[i] = value
            null.append(inside(fake))
        print(f"    inside the {len(quires)} quires with three or more sheets, path place against sheet number: mean rho {observed:+.2f} (p {sum(abs(v) >= abs(observed) for v in null) / len(null):.3f})")

    lags = [lag for lag in (1, 2, 3, 5, 8, 13) if lag < n]
    flat = [w for piece in pieces for w in piece]
    noise = {"ratio": [], "lags": [], "rho": [], "first": [], "total": []}
    for _ in range(NOISE):
        dealt = deal(rng.sample(flat, len(flat)), sizes)
        noise_matrix = profiles(dealt, voynich_features)
        noise_distance = distances(noise_matrix)
        noise_order = seriate(noise_distance, rng)
        noise["ratio"].append(path_ratio(noise_distance, noise_order))
        noise["lags"].append(by_lag(noise_distance, noise_order, lags))
        noise["rho"].append(abs(spearman(places(noise_order), range(n))))
        spectrum = np.linalg.svd(noise_matrix - noise_matrix.mean(0), compute_uv=False) ** 2
        noise["first"].append(spectrum[0])
        noise["total"].append(spectrum.sum())
    floor = [statistics.fmean(row[k] for row in noise["lags"]) for k in range(len(lags))]
    print(f"    path length over a random order: {path_ratio(distance, order):.2f}; words dealt to the sheets at random: {statistics.fmean(noise['ratio']):.2f} ± {statistics.stdev(noise['ratio']):.2f}; |rho| of the dealt words against the book {statistics.fmean(noise['rho']):.2f}")
    print("    distance by step along the path (dealt words in brackets): " + ", ".join(f"{lag}: {value:.3f} ({base:.3f})" for lag, value, base in zip(lags, by_lag(distance, order, lags), floor)))
    variance = singular**2
    print(f"    variance above the dealt words carried by the first axis: {(variance[0] - statistics.fmean(noise['first'])) / (variance.sum() - statistics.fmean(noise['total'])):.0%}; first axis {variance[0] / statistics.fmean(noise['first']):.1f}x the dealt words")

    early = [w for i in by_axis[: n // 2] for w in pieces[i]]
    late = [w for i in by_axis[n // 2 :] for w in pieces[i]]
    for strength in (1.0, 0.5):
        found = []
        for _ in range(NOISE):
            hidden = rng.sample(range(n), n)
            planted = []
            for rank, size in zip(hidden, sizes):
                chance = 0.5 + strength * (rank / (n - 1) - 0.5)
                planted.append([rng.choice(late) if rng.random() < chance else rng.choice(early) for _ in range(size)])
            found.append(abs(spearman(places(seriate(distances(profiles(planted, voynich_features)), rng)), hidden)))
        print(f"    planted gradient between the two halves of the first axis, strength {strength:g}: hidden order recovered with median |rho| {statistics.median(found):.2f}, above the 95 % threshold in {sum(v > order_threshold(n) for v in found) / len(found):.0%}")

    reading = deal(hand_words(*SHEET_GROUPS[group]), sizes)
    rho_reading = spearman(places(seriate(distances(profiles(reading, voynich_features)), rng)), range(n))
    plain = seriate(distances(profiles(pieces, crude_features(pieces))), rng)
    print(f"    the hand's text in reading order cut into pieces of the sheet sizes: |rho| {abs(rho_reading):.2f} (p {order_p(rho_reading, n):.3f})")
    print(f"    sheets by last two glyphs and first glyph (the profile used for real texts): against the book |rho| {abs(spearman(places(plain), range(n))):.2f}, against the path above {abs(spearman(places(plain), place)):.2f}")


def report_text_order() -> None:
    scan = period_scan()
    print(f"\n  real texts cut into consecutive pieces of the sheet sizes of every hand ({len(scan)} texts of at least {SCAN_WORDS} words, {len({t['group'] for t in scan})} language groups); is the order of the pieces recovered?")
    for group, sheets in sheets_by_group().items():
        n = len(sheets)
        true = [t["order"][group][0] for t in scan]
        shuffled = [t["order"][group][1] for t in scan]
        by_group = defaultdict(list)
        for t in scan:
            by_group[t["group"]].append(t["order"][group][0])
        medians = sorted(statistics.median(v) for v in by_group.values())
        print(
            f"    pieces of {group} ({n}): median |rho| {statistics.median(true):.2f}, above the 95 % threshold of random orders ({order_threshold(n):.2f}) {sum(v > order_threshold(n) for v in true) / len(true):.0%} of texts;"
            f" words dealt at random: median {statistics.median(shuffled):.2f}, above {sum(v > order_threshold(n) for v in shuffled) / len(shuffled):.0%}; group medians 5 % {medians[len(medians) // 20]:.2f}, median {statistics.median(medians):.2f}, 95 % {medians[-1 - len(medians) // 20]:.2f}"
        )


def voynich_features(word: Word) -> list[tuple[str, str]]:
    prefix, _, ending = parts(word)
    pairs = set(zip(word, word[1:]))
    return [("start", prefix), ("end", ending)] + [("ch", b) for b in "eo" if ("ch", b) in pairs]


def crude_features(pieces: list[list]):
    """
    The last two signs (the 15 commonest, the rest lumped) and the first sign (the 6 commonest) of a word.
    """
    words = [w for piece in pieces for w in piece]
    ends = {e for e, _ in Counter("".join(w[-2:]) for w in words).most_common(15)}
    starts = {b for b, _ in Counter("".join(w[:1]) for w in words).most_common(6)}
    lumped = lambda value, kept: value if value in kept else "*"
    return lambda w: [("end", lumped("".join(w[-2:]), ends)), ("start", lumped("".join(w[:1]), starts))]


def profiles(pieces: list[list], describe) -> np.ndarray:
    """
    Square roots of the shares of every feature in every piece.
    """
    counts = [Counter(feature for w in piece for feature in describe(w)) for piece in pieces]
    names = sorted({feature for count in counts for feature in count})
    return np.sqrt(np.array([[count[name] / len(piece) for name in names] for count, piece in zip(counts, pieces)]))


def distances(matrix: np.ndarray) -> list[list[float]]:
    difference = matrix[:, None, :] - matrix[None, :, :]
    return np.sqrt((difference**2).sum(2)).tolist()


def seriate(distance: list[list[float]], rng: random.Random) -> list[int]:
    """
    The order with the shortest path through all items: 2-opt from RESTARTS random orders.
    """
    n = len(distance)
    best, shortest = [], math.inf
    for _ in range(RESTARTS):
        order = rng.sample(range(n), n)
        improved = True
        while improved:
            improved = False
            for i in range(n - 1):
                for j in range(i + 1, n):
                    left = order[i - 1] if i else None
                    right = order[j + 1] if j < n - 1 else None
                    before = (distance[left][order[i]] if i else 0) + (distance[order[j]][right] if j < n - 1 else 0)
                    after = (distance[left][order[j]] if i else 0) + (distance[order[i]][right] if j < n - 1 else 0)
                    if after < before - 1e-12:
                        order[i : j + 1] = order[i : j + 1][::-1]
                        improved = True
        length = sum(distance[a][b] for a, b in zip(order, order[1:]))
        if length < shortest:
            best, shortest = order, length
    return best


def places(order: list[int]) -> list[int]:
    place = [0] * len(order)
    for position, item in enumerate(order):
        place[item] = position
    return place


def spearman(a, b) -> float:
    a, b = list(a), list(b)
    n = len(a)
    return 1 - 6 * sum((x - y) ** 2 for x, y in zip(a, b)) / (n * (n * n - 1))


@functools.cache
def random_order_rhos(n: int) -> list[float]:
    rng = random.Random(n)
    return sorted(abs(spearman(rng.sample(range(n), n), range(n))) for _ in range(ORDERS))


def order_threshold(n: int) -> float:
    return random_order_rhos(n)[int(0.95 * ORDERS)]


def order_p(rho: float, n: int) -> float:
    return sum(v >= abs(rho) for v in random_order_rhos(n)) / ORDERS


def path_ratio(distance: list[list[float]], order: list[int]) -> float:
    n = len(order)
    mean = sum(distance[i][j] for i in range(n) for j in range(i + 1, n)) / (n * (n - 1) / 2)
    return sum(distance[a][b] for a, b in zip(order, order[1:])) / ((n - 1) * mean)


def by_lag(distance: list[list[float]], order: list[int], lags: list[int]) -> list[float]:
    return [statistics.fmean(distance[a][b] for a, b in zip(order, order[lag:])) for lag in lags]


def deal(words: list, sizes: list[int]) -> list[list]:
    feed = iter(words)
    return [[next(feed) for _ in range(size)] for size in sizes]


@functools.cache
def sheets_by_group() -> dict[str, dict[tuple[str, str], list[Word]]]:
    """
    Paragraph words of every sheet of a hand (and section), sheets in book order (quire, then sheet number).
    """
    out = {}
    for group, (hand, section) in SHEET_GROUPS.items():
        sheets = defaultdict(list)
        for page in voynich_pages():
            if page.hand == hand and section in (None, page.section):
                sheets[page.quire, page.sheet].extend(page.words)
        out[group] = {key: words for key, words in sorted(sheets.items()) if len(words) >= MINIMUM_SHEET}
    return out


def hand_words(hand: str, section: str | None = None, language: str | None = None) -> list[Word]:
    return [w for page in voynich_pages() if page.hand == hand and section in (None, page.section) and language in (None, page.language) for w in page.words]


@functools.cache
def period_scan() -> list[dict]:
    """
    One pass over data/period for the questions that need real texts (seriation, similarity, syllables).
    """
    sizes = {group: [len(words) for words in sheets.values()] for group, sheets in sheets_by_group().items()}
    tasks = [(path.stem, sizes) for path in sorted(Path("period").glob("*.txt"))]
    with Pool(WORKERS) as pool:
        return [result for result in pool.imap(scan_text, tasks, chunksize=4) if result]


def scan_text(task: tuple[str, dict[str, list[int]]]) -> dict | None:
    name, sizes = task
    words = read_text(name)
    if len(words) < SCAN_WORDS:
        return None

    rng = random.Random(name)
    start_words = words[:BURST_TOKENS]
    letters = "".join(start_words)
    syllables = [s for w in start_words for s in syllabify(w)]
    filled = []
    for s in syllables[:BURST_TOKENS]:
        filled.append(s)
        if rng.random() < 0.5:
            filled.append(f"<{rng.randrange(8)}>")
    order = {}
    for group, pieces in sizes.items():
        text = words[: sum(pieces)]
        cut = deal(text, pieces)
        dealt = deal(rng.sample(text, len(text)), pieces)
        order[group] = tuple(abs(spearman(places(seriate(distances(profiles(p, crude_features(p))), rng)), range(len(pieces)))) for p in (cut, dealt))
    return {
        "name": name,
        "group": name.split("_", 1)[0],
        "latin": sum("a" <= c <= "z" for c in letters) / len(letters),
        "vowelled": sum(any(c in "aeiouy" for c in w) for w in start_words) / len(start_words),
        "syllables per word": len(syllables) / len(start_words),
        "bursts": {
            "words": adjacent(start_words, 200, 0, 20),
            "syllables": adjacent(syllables[:BURST_TOKENS], 200, 0, 20),
            "syllables with filler": adjacent(filled[:BURST_TOKENS], 200, 0, 20),
            "syllables shuffled": adjacent(rng.sample(syllables[:BURST_TOKENS], BURST_TOKENS), 200, 0, 20),
            "letters": adjacent(list(letters[:BURST_TOKENS]), 200, 0, 20),
        },
        "order": order,
        "windows": (words[:WINDOW], words[WINDOW : 2 * WINDOW]),
    }


def similarity() -> None:
    """
    Voynich A against B, and the same measures between real texts.

    A text here is a window of WINDOW consecutive words, cut into two samples by alternating chunks of CHUNK
    words. Shared words, stems (the word without its last two signs) and the endings of shared stems compare
    the first samples of two texts. Excess bits: what the second sample of one text costs under a model of
    the first sample of the other text, minus its cost under a model of its own first sample; averaged over
    both directions. The word model is the word counts with unseen words spelled by the sign trigram model.
    """
    rng = random.Random(5)
    scan = period_scan()
    by_group = defaultdict(list)
    for t in scan:
        by_group[t["group"]].append(t)
    texts = {t["name"]: tuple(Text(f"{t['name']} {k}", w) for k, w in enumerate(t["windows"])) for group in by_group.values() for t in group[:3]}
    first = {group: members[0]["name"] for group, members in by_group.items() if members[0]["latin"] >= 0.95}
    family = {group: name for name, groups in FAMILIES.items() for group in groups}

    classes = {"one book, next 5000 words": [], "one language, another book": [], "related languages": [], "unrelated languages": []}
    for pair in texts.values():
        classes["one book, next 5000 words"].append(pair)
    for group, members in by_group.items():
        names = [t["name"] for t in members[:3]]
        classes["one language, another book"] += [(texts[a][0], texts[b][0]) for i, a in enumerate(names) for b in names[i + 1 :] if a.rstrip("0123456789_") != b.rstrip("0123456789_")]
    groups = sorted(first)
    related = [(a, b) for i, a in enumerate(groups) for b in groups[i + 1 :] if a in family and family.get(b) == family[a]]
    unrelated = [(a, b) for i, a in enumerate(groups) for b in groups[i + 1 :] if family.get(a, a) != family.get(b, b)]
    classes["related languages"] = [(texts[first[a]][0], texts[first[b]][0]) for a, b in rng.sample(related, min(PAIRS, len(related)))]
    classes["unrelated languages"] = [(texts[first[a]][0], texts[first[b]][0]) for a, b in rng.sample(unrelated, min(PAIRS, len(unrelated)))]

    names = None
    print(f"  windows of {WINDOW} words; median (5 %–95 %) over pairs of real texts")
    for label, pairs in classes.items():
        rows = [pair_measures(a, b) for a, b in pairs]
        names = names or list(rows[0])
        if label == "one book, next 5000 words":
            print(f"  {'':<34}{'pairs':>6}" + "".join(f"{name:>24}" for name in names))
        cells = ""
        for name in names:
            low, high = percentiles([row[name] for row in rows])
            cells += f"{f'{statistics.median(row[name] for row in rows):.2f} ({low:.2f}–{high:.2f})':>24}"
        print(f"  {label:<34}{len(rows):>6}{cells}")

    voynich = voynich_windows(rng)
    encoded = {name: Text(name, ["".join(code(g) for g in w) for w in words]) for name, words in voynich.items()}
    print("\n  Voynich, the same measures (signs are glyphs); and by the project's own cut of the word: tokens whose core occurs in the other text, agreement of the endings of shared cores")
    print(f"  {'':<34}{'':>6}" + "".join(f"{name:>24}" for name in names) + f"{'core coverage':>16}{'core endings':>14}")
    listed = list(voynich)
    for i, a in enumerate(listed):
        for b in listed[i + 1 :]:
            row = pair_measures(encoded[a], encoded[b])
            coverage, endings = core_measures(voynich[a][::2], voynich[b][::2])
            print(f"  {a + ' x ' + b:<40}" + "".join(f"{row[name]:>24.2f}" for name in names) + f"{coverage:>16.2f}{endings:>14.2f}")


def voynich_windows(rng: random.Random) -> dict[str, list[Word]]:
    """
    Two consecutive windows of every large hand, and two texts drawn at random from A and B pooled.
    """
    streams = {"A hand 1": hand_words("1", language="A"), "B hand 2": hand_words("2", language="B"), "B hand 3": hand_words("3", language="B")}
    out = {}
    for name, words in streams.items():
        out[f"{name} early"] = words[:WINDOW]
        out[f"{name} late"] = words[WINDOW : 2 * WINDOW]
    pooled = out["A hand 1 early"] + out["B hand 2 late"]
    rng.shuffle(pooled)
    out["A+B mixed 1"] = pooled[:WINDOW]
    out["A+B mixed 2"] = pooled[WINDOW:]
    return out


def pair_measures(a: Text, b: Text) -> dict[str, float]:
    x, y = a.first, b.first
    types = lambda counts_x, counts_y: len(counts_x.keys() & counts_y.keys()) / len(counts_x.keys() | counts_y.keys())
    covered = lambda counts_x, counts_y: (sum(c for w, c in counts_y.items() if w in counts_x) + sum(c for w, c in counts_x.items() if w in counts_y)) / (sum(counts_x.values()) + sum(counts_y.values()))
    stems_x, stems_y = (Counter(stem(w) for w in sample.elements()) for sample in (x, y))
    endings_x, endings_y = (endings_by_stem(sample.elements(), stem, lambda w: w[-2:]) for sample in (x, y))
    excess = lambda cost: (cost(a.model, b.second) - cost(b.model, b.second) + cost(b.model, a.second) - cost(a.model, a.second)) / 2
    return {
        "shared types": types(x, y),
        "tokens of shared words": covered(x, y),
        "tokens of shared stems": covered(stems_x, stems_y),
        "endings of shared stems": ending_agreement(endings_x, endings_y),
        "excess bits per word": excess(word_cost),
        "excess bits per sign": excess(sign_cost),
    }


def core_measures(x: list[Word], y: list[Word]) -> tuple[float, float]:
    core = lambda w: parts(w)[1]
    cores_x, cores_y = Counter(map(core, x)), Counter(map(core, y))
    covered = (sum(c for k, c in cores_y.items() if k in cores_x) + sum(c for k, c in cores_x.items() if k in cores_y)) / (len(x) + len(y))
    return covered, ending_agreement(endings_by_stem(x, core, lambda w: parts(w)[2]), endings_by_stem(y, core, lambda w: parts(w)[2]))


def stem(word: str) -> str:
    return word[:-2] if len(word) > 2 else word


def endings_by_stem(words, stem_of, ending_of) -> dict:
    table = defaultdict(Counter)
    for w in words:
        table[stem_of(w)][ending_of(w)] += 1
    return table


def ending_agreement(x: dict, y: dict) -> float:
    """
    Mean overlap of the ending shares of the stems seen at least five times in both texts (1 = the same shares).
    """
    overlaps = []
    for key in x.keys() & y.keys():
        total_x, total_y = sum(x[key].values()), sum(y[key].values())
        if total_x >= 5 and total_y >= 5:
            overlaps.append(sum(min(x[key][e] / total_x, y[key][e] / total_y) for e in x[key]))
    return statistics.fmean(overlaps) if overlaps else math.nan


def word_cost(model: SignModel, sample: Counter) -> float:
    return sum(count * model.word_bits(w) for w, count in sample.items()) / sum(sample.values())


def sign_cost(model: SignModel, sample: Counter) -> float:
    return sum(count * model.sign_bits(w) for w, count in sample.items()) / sum(count * (len(w) + 1) for w, count in sample.items())


def code(glyph: str) -> str:
    """
    One character for one glyph, so that glyph words can be handled as strings.
    """
    return GLYPH_CODES.setdefault(glyph, chr(0xE000 + len(GLYPH_CODES)))


def labels() -> None:
    """
    How many labels are found in the text, under every definition in use.

    Classes of match after Ponzi (2016), in this order: the label is a word of the text; a run of two to four
    consecutive words; a part of a longer word; found only with all spaces of a line removed; nowhere.
    """
    for join_uncertain in (False, True):
        for merge_variants in (False, True):
            if join_uncertain and merge_variants:
                continue

            pages = loci(join_uncertain, merge_variants)
            paragraph = SearchText([words for page in pages.values() for kind, words in page if kind == "P"])
            running = SearchText([words for page in pages.values() for kind, words in page if kind in "PCR"])
            with_text = {name for name, page in pages.items() if sum(len(words) for kind, words in page if kind == "P") >= MINIMUM_TEXT}
            print(f"\n  uncertain spaces {'ignored' if join_uncertain else 'cut the word'}; {'free variants merged' if merge_variants else 'plain EVA'}; paragraph text {paragraph.size} words, with rings and rays {running.size}")
            print(f"  {'':<74}{'count':>6}{'word in':>10}{'word in':>10} | {'classes in paragraphs, rings and rays':<50}")
            print(f"  {'':<74}{'':>6}{'paragr.':>10}{'par+ring':>10} | {'word':>7}{'run':>7}{'part':>7}{'no space':>9}{'nowhere':>9}")
            for where, names in (("all pages", set(pages)), (f"pages with {MINIMUM_TEXT}+ words of text", with_text)):
                found = [(raw, word, len(words)) for name in names for kind, words in pages[name] if kind == "L" for raw, word in words]
                for unit, one_word in (("words of labels", False), ("one-word labels", True)):
                    for minimum in (1, 4):
                        chosen = [word for raw, word, size in found if len(raw) >= minimum and (size == 1 or not one_word)]
                        for counted, items in (("occurrences", chosen), ("types", sorted(set(chosen)))):
                            classes = Counter(running.match(word) for word in items)
                            cells = "".join(f"{classes[k] / len(items):>{width}.0%}" for k, width in (("word", 7), ("run", 7), ("part", 7), ("no space", 9), ("nowhere", 9)))
                            name = f"{where}, {unit}, {'4+ letters' if minimum > 1 else 'any length'}, {counted}"
                            print(f"  {name:<74}{len(items):>6}{sum(w in paragraph.words for w in items) / len(items):>10.0%}{classes['word'] / len(items):>10.0%} | {cells}")

            for minimum in (1, 4):
                tokens = [w for w in paragraph.tokens if len(w) >= minimum]
                counts = Counter(tokens)
                print(f"  control, words of the paragraph text of {'4+ letters' if minimum > 1 else 'any length'}: found elsewhere in the text {sum(counts[w] > 1 for w in tokens) / len(tokens):.0%} of occurrences, {sum(c > 1 for c in counts.values()) / len(counts):.0%} of types")

    report_earlier_numbers()


def report_earlier_numbers() -> None:
    """
    The two numbers of docs/FACTS.md computed by their own definitions.
    """
    plain = loci(False, False, keep_unreadable=True)
    text = {form for page in plain.values() for kind, words in page if kind == "P" for _, form in words}
    single = [words[0][1] for page in plain.values() for kind, words in page if kind == "L" and len(words) == 1]
    unreadable = sum("?" in w for w in single)
    print(f"\n  I2: one-word labels with the unreadable ones kept ({len(single)}, {unreadable} unreadable), occurrences, plain EVA, paragraph text: not found {sum(w not in text for w in single) / len(single):.1%}")

    merged_pages = loci(False, True)
    with_text = [page for page in merged_pages.values() if sum(len(words) for kind, words in page if kind == "P") >= MINIMUM_TEXT]
    text = {form for page in with_text for kind, words in page if kind == "P" for _, form in words}
    words = [form for page in with_text for kind, words in page if kind == "L" for _, form in words if len(GLYPHS.findall(form)) >= 2]
    print(f"  I11: words of labels of two glyphs or more on pages with text ({len(words)}), occurrences, variants merged, text of those pages: found {sum(w in text for w in words) / len(words):.1%}")


def loci(join_uncertain: bool, merge_variants: bool, keep_unreadable: bool = False) -> dict[str, list[tuple[str, list[tuple[str, str]]]]]:
    """
    Every page as a list of loci: the kind letter and the words, each as (plain EVA, form used for matching).
    """
    pages: dict[str, list] = {}
    for raw in TRANSCRIPTION.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            pages[header.group(1)] = []
            continue

        locus = LOCUS.match(raw)
        if not locus:
            continue

        text = locus.group(6).replace(",", "") if join_uncertain else locus.group(6)
        words = [(w, merge(w, VARIANTS) if merge_variants else w) for w in tokenize(text) if keep_unreadable or "?" not in w]
        if words:
            pages[locus.group(1)].append((locus.group(4), words))
    return pages


def syllables() -> None:
    """
    Do the frequent syllables of real texts come in bursts, as Voynich words do?
    """
    rng = random.Random(6)
    scan = [t for t in period_scan() if t["vowelled"] >= 0.9 and t["syllables per word"] >= 1.2]
    names = list(scan[0]["bursts"])
    voynich = {f"Voynich hand {hand}": [w for w in hand_words(hand)][:BURST_TOKENS] for hand in "123"}
    values = {name: adjacent(words, 200, 0, 20) for name, words in voynich.items()}
    lowest = min(values.values())
    print(f"  the 20 most frequent types in neighbouring blocks of 200 tokens, first {BURST_TOKENS} tokens (1 = coin toss)")
    for name, words in voynich.items():
        shuffled = [adjacent(rng.sample(words, len(words)), 200, 0, 20) for _ in range(SAMPLES)]
        print(f"  {name}: words {values[name]:.2f}; shuffled {statistics.fmean(shuffled):.2f} ± {statistics.stdev(shuffled):.2f}")

    print(f"\n  {len(scan)} texts that the syllable cutter can cut ({len({t['group'] for t in scan})} language groups); reach = share of texts at or above the lowest Voynich hand ({lowest:.2f})")
    print(f"  {'':<24}{'5 %':>7}{'median':>8}{'95 %':>7}{'maximum':>9}{'reach':>7}")
    for name in names:
        column = sorted(t["bursts"][name] for t in scan)
        print(f"  {name:<24}{column[len(column) // 20]:>7.2f}{statistics.median(column):>8.2f}{column[-1 - len(column) // 20]:>7.2f}{column[-1]:>9.2f}{sum(v >= lowest for v in column) / len(column):>7.0%}")

    by_group = defaultdict(list)
    for t in scan:
        by_group[t["group"]].append(t["bursts"])
    print("  language groups, median of syllables (of words): " + ", ".join(f"{group} {statistics.median(b['syllables'] for b in rows):.2f} ({statistics.median(b['words'] for b in rows):.2f})" for group, rows in sorted(by_group.items(), key=lambda item: -statistics.median(b["syllables"] for b in item[1]))))
    top = sorted(scan, key=lambda t: -t["bursts"]["syllables"])[:8]
    print("  highest: " + ", ".join(f"{t['name'][:36]} {t['bursts']['syllables']:.2f}" for t in top))
    bursty = [t for t in scan if t["bursts"]["words"] >= lowest]
    print(f"  texts whose words reach Voynich ({len(bursty)}): median of their syllables {statistics.median(t['bursts']['syllables'] for t in bursty):.2f}, {sum(t['bursts']['syllables'] >= lowest for t in bursty)} of them reach it by syllables too")


def spread(resample: bool = False) -> None:
    """
    Value and spread of every fact of the sieve on Voynich B and A.

    The range of a fact is called narrow when it is narrower than the central 95 % of the page bootstrap, and
    leaky when more than 5 % of the bootstrap texts fall outside it. A bootstrap text repeats whole pages, which
    by itself raises everything that counts repeated words, so the bias column (bootstrap mean minus the value,
    in bootstrap sd) says where the bootstrap cannot be trusted; random halves of the pages repeat nothing.
    """
    if resample or not RESAMPLED.exists():
        resample_facts()

    rows = [line.split("\t") for line in RESAMPLED.read_text().splitlines()[1:]]
    names = [fact.name for fact in FACTS]
    for language in ("B", "A"):
        table = {}
        for row in rows:
            if row[0] == language:
                table.setdefault(row[1], []).append([float(v) for v in row[3:]])

        print(f"\n  Voynich {language}: {len(table['bootstrap'])} page bootstraps, {len(table['half sample'])} random halves of the pages (sd of a half divided by sqrt 2)")
        print(f"  {'fact':<32}{'range':>12}{'value':>9}{'1st half':>9}{'2nd half':>9}{'boot sd':>9}{'boot 2.5–97.5 %':>20}{'bias/sd':>8}{'halves sd':>10}{'outside':>8}  verdict")
        for k, fact in enumerate(FACTS):
            value = table["full"][0][k]
            boot = sorted(r[k] for r in table["bootstrap"])
            halves = [r[k] for r in table["half sample"]]
            sd = statistics.stdev(boot)
            low, high = boot[int(0.025 * len(boot))], boot[int(0.975 * len(boot)) - 1]
            outside = sum(not fact.low <= v <= fact.high for v in boot) / len(boot)
            verdict = []
            if not fact.low <= value <= fact.high:
                verdict.append("value outside")
            if fact.high - fact.low < high - low:
                verdict.append("range narrower than spread")
            if outside > 0.05 and fact.low <= value <= fact.high:
                verdict.append("leaky")
            if abs(statistics.fmean(boot) - value) > sd:
                verdict.append("bootstrap biased")
            print(
                f"  {names[k]:<32}{f'{fact.low:g}–{fact.high:g}':>12}{value:>9.3f}{table['first half'][0][k]:>9.3f}{table['second half'][0][k]:>9.3f}"
                f"{sd:>9.3f}{f'{low:.3f}–{high:.3f}':>20}{(statistics.fmean(boot) - value) / sd:>+8.1f}{statistics.stdev(halves) / 2**0.5:>10.3f}{outside:>8.0%}  {', '.join(verdict)}"
            )


def resample_facts() -> None:
    """
    Rows are written as they arrive, B and A in turn, so that an interrupted run still leaves a usable table.
    """
    tasks = [(language, scheme, 0) for scheme in ("full", "first half", "second half") for language in ("B", "A")]
    tasks += [(language, "bootstrap", i) for i in range(BOOTSTRAPS) for language in ("B", "A")]
    tasks += [(language, "half sample", i) for i in range(HALF_SAMPLES) for language in ("B", "A")]

    with RESAMPLED.open("w") as table, Pool(WORKERS) as pool:
        table.write("language\tscheme\trepetition\t" + "\t".join(fact.name for fact in FACTS) + "\n")
        for done, ((language, scheme, repetition), values) in enumerate(zip(tasks, pool.imap(score_resampled, tasks)), 1):
            table.write(f"{language}\t{scheme}\t{repetition}\t" + "\t".join(f"{v:.6g}" for v in values) + "\n")
            table.flush()
            if done % 50 == 0:
                print(f"  resampling: {done} of {len(tasks)}", flush=True)


def score_resampled(task: tuple[str, str, int]) -> list[float]:
    language, scheme, repetition = task
    pages = paragraphs_by_page(language)
    paragraphs = [p for page in pages for p in page]
    rng = random.Random(f"{language} {scheme} {repetition}")
    if scheme == "first half":
        paragraphs = paragraphs[: len(paragraphs) // 2]
    if scheme == "second half":
        paragraphs = paragraphs[len(paragraphs) // 2 :]
    if scheme == "bootstrap":
        paragraphs = [p for i in sorted(rng.choices(range(len(pages)), k=len(pages))) for p in pages[i]]
    if scheme == "half sample":
        paragraphs = [p for i in sorted(rng.sample(range(len(pages)), len(pages) // 2)) for p in pages[i]]

    results = score(paragraphs)
    return [results[fact.name][0] for fact in FACTS]


@functools.cache
def paragraphs_by_page(language: str) -> list[list[Paragraph]]:
    """
    The paragraphs of lines.voynich_paragraphs, kept apart by page.
    """
    variants = dict(FREE_VARIANTS, sh="ch")
    pages: list[list[Paragraph]] = []
    current_language = None
    open_paragraph = False
    for raw in TRANSCRIPTION.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            current_language = dict(PAGE_VAR.findall(header.group(2))).get("L")
            open_paragraph = False
            pages.append([])
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or current_language != language:
            continue

        text = locus.group(6)
        words = [tuple(GLYPHS.findall(merge(w, variants))) for w in tokenize(text) if "?" not in w]
        if "<%>" in text or locus.group(3) in "@*" or not open_paragraph:
            pages[-1].append([])
            open_paragraph = True
        if words:
            pages[-1][-1].append(words)
        if "<$>" in text:
            open_paragraph = False

    return [[p for p in page if p] for page in pages if any(page)]


class Text:
    """
    A window of consecutive words as two interleaved samples, with a model of the first one.
    """

    def __init__(self, name: str, words: list[str]):
        chunks = [words[i : i + CHUNK] for i in range(0, len(words), CHUNK)]
        self.name = name
        self.first = Counter(w for chunk in chunks[0::2] for w in chunk)
        self.second = Counter(w for chunk in chunks[1::2] for w in chunk)
        self.model = SignModel(self.first)


class SignModel:
    """
    Word counts backed by an interpolated trigram model of the signs of a word.
    """

    def __init__(self, counts: Counter):
        self.counts = counts
        self.total = sum(counts.values())
        self.contexts = [Counter(), Counter(), Counter()]
        self.grams = [Counter(), Counter(), Counter()]
        self.bits: dict[str, float] = {}
        for word, count in counts.items():
            padded = "^^" + word + "$"
            for i in range(2, len(padded)):
                for order in range(3):
                    self.grams[order][padded[i - order : i + 1]] += count
                    self.contexts[order][padded[i - order : i]] += count

    def sign_bits(self, word: str) -> float:
        if word not in self.bits:
            padded = "^^" + word + "$"
            total = 0.0
            for i in range(2, len(padded)):
                p = 0.02 / ALPHABET
                for order, weight in enumerate((0.08, 0.2, 0.7)):
                    seen = self.contexts[order][padded[i - order : i]]
                    if seen:
                        p += weight * self.grams[order][padded[i - order : i + 1]] / seen
                total -= math.log2(p)
            self.bits[word] = total
        return self.bits[word]

    def word_bits(self, word: str) -> float:
        types = len(self.counts)
        return -math.log2((self.counts[word] + types * 2 ** -self.sign_bits(word)) / (self.total + types))


class SearchText:
    """
    A text prepared for looking up a label as a word, a run of words, a part of a word or across spaces.
    """

    def __init__(self, lines: list[list[tuple[str, str]]]):
        forms = [[form for _, form in line] for line in lines]
        self.tokens = [w for line in forms for w in line]
        self.size = len(self.tokens)
        self.words = set(self.tokens)
        self.runs = {"".join(line[i : i + k]) for line in forms for k in (2, 3, 4) for i in range(len(line) - k + 1)}
        self.types = " ".join(sorted(self.words))
        self.joined = "\n".join("".join(line) for line in forms)

    def match(self, label: str) -> str:
        if label in self.words:
            return "word"
        if label in self.runs:
            return "run"
        if label in self.types:
            return "part"
        if label in self.joined:
            return "no space"
        return "nowhere"


if __name__ == "__main__":
    main()
