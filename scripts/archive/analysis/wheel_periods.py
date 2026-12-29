"""
Is a turning wheel seen in the text? A search for the period of a wheel. (RemoteFox, 3 Oct 2026)

A wheel of P places moved on by one place after every word, line or sheet comes back after P steps, so the piece
of the word it sets at place t and at place t + P is written from the same position. The test, for the front
piece, the count of e and the back piece of the word (scripts/slot_rings.py), hand by hand:
1. series: every word in reading order; the first words of lines, line by line; the first words of lines that
   begin with the same letter (y, d, s, o, q, ch, sh), each letter apart; a series starts again on every sheet;
   and the sheets themselves, each as its shares of the commonest pieces;
2. folding: for every lag L the share of pairs (t, t + L) inside one sheet with the same value; the excess of
   lag L over the mean of lags L - 2, L - 1, L + 1 and L + 2 (lag 1 twice for L = 2, so that the slow fall of the echo does not count), in standard
   deviations of the same excess in the series shuffled inside every sheet, divided by the spread of these values
   over all lags when the real series spreads more than the shuffled ones. The score of P is the sum over its
   multiples up to REACH over the square root of their number. For sheets: the correlation of the shares of
   sheets s and s + L against the sheets put in random order;
3. spectrum: every common value as a series of 0 and 1, the mean periodogram over the values and over pieces of
   sheets, against the same series shuffled; the score of P is the power at 1/P and its harmonics;
4. the circle: the eight commonest values put in the circular order in which neighbours in the text go most
   often one or two places on (all 5040 orders, as test T6 of docs/archiv/hypotezy_agenti/mechanismus.md), found on
   every other sheet and measured on the rest.
Controls: the series shuffled inside the sheet; a wheel planted into the hands themselves and into texts written
with the cipher "syllables, two discs" of scripts/cipher_family.py, moved on by one place after every word, line,
sheet or line that begins with a given letter, with P = 4, 6, 12, 17 and acting on a share of the words only;
two wheels at once, one on the front piece and one on the back piece.

Parts, chosen on the command line (all when none is given): controls, power, manuscript, circle, figures\n(../images/stroje/periody_01_skladani.svg and periody_02_spektrum.svg).
Rows are kept in wheel_periods_rows.jsonl, the curves for the figures in wheel_periods_curves.json.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_periods.py
"""

from __future__ import annotations

import sys
import json
import zlib
import numpy
import random
import itertools
import statistics
from pathlib import Path
from lines import GLYPHS
from slot_rings import cut
from slot_rings import three
from label_pages import read
from lm_gain import read_text
from collections import Counter
from multiprocessing import Pool
from figure_parts import svg
from figure_parts import INK
from figure_parts import RUST
from figure_parts import PALE
from figure_parts import SOFT
from figure_parts import text
from todo_mechanism import match
from todo_mechanism import transitions
from todo_mechanism import circle_step
from todo_mechanism import simulate_column
from todo_mechanism import plain_information
from machines_grille import latin
from cipher_family import write_discs

PERIODS = range(2, 41)
REACH = 120
SHUFFLES = 20
SHEET_SHUFFLES = 300
FOUND = 5.0
WHEELS = (4, 6, 12, 17)
SHARES = (1.0, 0.5, 0.25, 0.1)
PAIRS = ((4, 17), (6, 12), (17, 6))
LETTERS = ("y", "d", "s", "o", "q", "ch", "sh")
PIECES = ("front", "e", "back")
DISC = 17
LINE = 10
SHEET = 300
CHUNK = 512
FFT = 1024
HARMONICS = 3
CATEGORIES = 12
TEXTS = 6
SEEDS = 2
ROWS = Path("wheel_periods_rows.jsonl")
CURVES = Path("wheel_periods_curves.json")
ORDERS = numpy.array([(0,) + p for p in itertools.permutations(range(1, 8))])

Text = list[list[tuple[str, list]]]


def main() -> None:
    chosen = sys.argv[1:] or ["controls", "power", "manuscript", "circle", "figures"]
    curves = json.loads(CURVES.read_text()) if CURVES.exists() else {}
    rows = [json.loads(line) for line in ROWS.read_text().splitlines()] if ROWS.exists() else []
    done = {row["job"] for row in rows}
    jobs = []
    if "controls" in chosen:
        jobs += [f"control|{base}|{view}|{piece}|{mixed}" for base in bases() for view in views(base) for piece in PIECES for mixed in (0, 1)]
    if "power" in chosen:
        jobs += [f"power|{base}|{mode}|{p}|{share}|{seed}" for base in bases() for mode in modes(base) for p in WHEELS for share in SHARES for seed in range(SEEDS)]
        jobs += [f"pair|{base}|{a}-{b}|{share}|{seed}" for base in bases() for a, b in PAIRS for share in SHARES[:3] for seed in range(SEEDS)]
    if "manuscript" in chosen:
        jobs += [f"hand|{hand}|{view}|{piece}" for hand in "123" for view in views(hand) for piece in PIECES]
    todo = [job for job in jobs if job not in done]
    with Pool(2) as pool, ROWS.open("a") as store:
        for row in pool.imap_unordered(run, todo):
            rows.append(row)
            store.write(json.dumps(row) + "\n")
            store.flush()
    wanted = set(jobs)
    rows = [row for row in rows if row["job"] in wanted]
    if "controls" in chosen:
        report_controls(rows)
    if "power" in chosen:
        report_power(rows)
    if "manuscript" in chosen:
        report_manuscript(rows)
        curves.update(figure_curves())
    if "circle" in chosen:
        circle()
    CURVES.write_text(json.dumps(curves))
    if "figures" in chosen or len(sys.argv) == 1:
        figures(curves)


def bases() -> list[str]:
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    names = [name for name in sorted(groups.values()) if latin(name)][::2][:TEXTS]
    return ["1", "2", "3"] + names


def views(base: str) -> list[str]:
    return ["word", "line", "sheet"] + ([f"letter {x}" for x in LETTERS] if base in "123" else [])


def modes(base: str) -> list[str]:
    return ["word", "line", "sheet"] + (["letter"] if base in "123" else [])


def hand_text(hand: str) -> Text:
    """
    The paragraph text of one hand as sheets in the order they first come, a sheet as lines, a line as the first
    glyph of the line and the words as (front piece, count of e, back piece), None where the word does not cut.
    """
    sheets: dict[str, list] = {}
    for page in read().values():
        if page.hand != hand:
            continue
        for line in page.lines:
            if line.kind.startswith("P") and line.words:
                words = [three(c) if (c := cut(w)) else None for w in line.words]
                sheets.setdefault(page.sheet, []).append((line.words[0][0], words))
    return list(sheets.values())


def cipher_text(name: str) -> Text:
    """
    A text of the comparison corpus written with the cipher "syllables, two discs", laid out in lines of LINE
    words and sheets of SHEET words (the back disc of the cipher is turned once a sheet).
    """
    plain = [w for w in read_text(name) if w]
    written, _ = write_discs("syllables, two discs", plain, random.Random(name))
    words = [tuple(GLYPHS.findall(w)) for w in written]
    lines = [words[i : i + LINE] for i in range(0, len(words), LINE)]
    lines = [(line[0][0] if line[0] else "-", [three(c) if (c := cut(w)) else None for w in line]) for line in lines]
    return [lines[i : i + SHEET // LINE] for i in range(0, len(lines), SHEET // LINE)]


def text_of(base: str) -> Text:
    return hand_text(base) if base in "123" else cipher_text(base)


def plant(text: Text, piece: int, period: int, mode: str, share: float, rng: random.Random, letter: str | None = None, start: int = 0) -> Text:
    """
    A wheel of `period` places stepping by one: the piece of a word is moved `position` places on along the disc
    of the DISC commonest values of that piece (values off the disc stay). The position moves on after every word,
    line, sheet, or line that begins with `letter`; the wheel acts on a `share` of the words.
    """
    disc = [v for v, _ in Counter(w[piece] for sheet in text for _, line in sheet for w in line if w).most_common(DISC)]
    place = {v: i for i, v in enumerate(disc)}
    out, step = [], start
    for sheet in text:
        out.append([])
        for first, line in sheet:
            if mode == "letter" and first == letter:
                step += 1
            new = []
            for w in line:
                if w and w[piece] in place and rng.random() < share:
                    w = list(w)
                    w[piece] = disc[(place[w[piece]] + step % period) % len(disc)]
                    w = tuple(w)
                new.append(w)
                if mode == "word":
                    step += 1
            out[-1].append((first, new))
            if mode == "line":
                step += 1
        if mode == "sheet":
            step += 1
    return out


def series(text: Text, piece: int, view: str) -> list[numpy.ndarray]:
    """
    The values of one piece, numbered by frequency, -1 for words that do not cut, one array per sheet.
    """
    if view == "word":
        raw = [[w[piece] if w else None for _, line in sheet for w in line] for sheet in text]
    elif view == "line":
        raw = [[line[0][piece] if line[0] else None for _, line in sheet] for sheet in text]
    else:
        letter = view.split()[1]
        raw = [[line[0][piece] if line[0] else None for first, line in sheet if first == letter] for sheet in text]
    rank = {v: i for i, (v, _) in enumerate(Counter(v for s in raw for v in s if v is not None).most_common())}
    return [numpy.array([rank[v] if v is not None else -1 for v in s], dtype=numpy.int64) for s in raw]


def profiles(text: Text, piece: int) -> numpy.ndarray:
    seen = Counter(w[piece] for sheet in text for _, line in sheet for w in line if w)
    common = [v for v, _ in seen.most_common(15)]
    out = []
    for sheet in text:
        here = Counter(w[piece] for _, line in sheet for w in line if w)
        total = max(sum(here.values()), 1)
        out.append([here[v] / total for v in common])
    table = numpy.array(out)
    return table - table.mean(0)


def joined(segments: list[numpy.ndarray]) -> numpy.ndarray:
    gap = numpy.full(REACH + 3, -1)
    return numpy.concatenate([x for s in segments for x in (s, gap)]) if segments else gap


def rates(x: numpy.ndarray) -> numpy.ndarray:
    out = numpy.full(REACH + 3, numpy.nan)
    for lag in range(1, REACH + 3):
        a, b = x[:-lag], x[lag:]
        both = (a >= 0) & (b >= 0)
        pairs = both.sum()
        if pairs >= 20:
            out[lag] = ((a == b) & both).sum() / pairs
    return out


def mixed(segments: list[numpy.ndarray], rng: numpy.random.Generator) -> list[numpy.ndarray]:
    return [rng.permutation(s) for s in segments]


def excess(r: numpy.ndarray) -> numpy.ndarray:
    out = numpy.full(REACH + 1, numpy.nan)
    out[2:] = r[2 : REACH + 1] - (r[1:REACH] + r[3 : REACH + 2] + numpy.r_[r[1], r[1 : REACH - 1]] + r[4 : REACH + 3]) / 4
    return out


def combed(e: numpy.ndarray, reach: int) -> dict[int, float]:
    out = {}
    for period in PERIODS:
        lags = [k * period for k in range(1, reach // period + 1) if not numpy.isnan(e[k * period])]
        if lags:
            out[period] = float(sum(e[lag] for lag in lags) / len(lags) ** 0.5)
    return out


def spread(values: numpy.ndarray) -> float:
    values = values[~numpy.isnan(values)]
    if len(values) < 8:
        return 1.0
    middle = numpy.median(values)
    return max(1.0, 1.4826 * float(numpy.median(numpy.abs(values - middle))))


def fold_scan(segments: list[numpy.ndarray], rng: numpy.random.Generator) -> tuple[dict[int, float], numpy.ndarray, float]:
    """
    The score of every period by folding, the normalised excess of every lag, and the spread taken off.
    """
    real = excess(rates(joined(segments)))
    null = numpy.array([excess(rates(joined(mixed(segments, rng)))) for _ in range(SHUFFLES)])
    with numpy.errstate(invalid="ignore", divide="ignore"):
        e = (real - numpy.nanmean(null, 0)) / numpy.nanstd(null, 0)
    e[~numpy.isfinite(e)] = numpy.nan
    s = spread(e[2:])
    return combed(e / s, REACH), e / s, s


def power_of(segments: list[numpy.ndarray]) -> numpy.ndarray | None:
    chunks = [s[i : i + CHUNK] for s in segments for i in range(0, len(s), CHUNK)]
    chunks = [c for c in chunks if len(c) >= 2 * max(PERIODS)]
    if not chunks:
        return None
    seen = Counter(int(v) for c in chunks for v in c if v >= 0)
    total = sum(seen.values())
    common = [v for v, n in seen.most_common(CATEGORIES) if n >= 0.02 * total]
    out = numpy.zeros(FFT // 2 + 1)
    for c in chunks:
        hot = (c[:, None] == numpy.array(common)[None, :]).astype(float)
        hot -= hot.mean(0)
        out += (numpy.abs(numpy.fft.rfft(hot, FFT, axis=0)) ** 2).sum(1)
    return out / sum(len(c) for c in chunks) / max(len(common), 1)


def spectrum_scan(segments: list[numpy.ndarray], rng: numpy.random.Generator) -> tuple[dict[int, float], numpy.ndarray, numpy.ndarray] | None:
    """
    The score of every period by the spectrum, the periodogram against the shuffled mean (1 = nothing), and the
    normalised power of every line.
    """
    real = power_of(segments)
    if real is None:
        return None
    null = numpy.array([power_of(mixed(segments, rng)) for _ in range(SHUFFLES)])
    n = (real - null.mean(0)) / numpy.maximum(null.std(0), 1e-12)
    low = int(FFT / (max(PERIODS) + 1))
    n /= spread(n[low:])
    out = {}
    for period in PERIODS:
        bins = [round(k * FFT / period) for k in range(1, HARMONICS + 1) if k / period <= 0.5]
        out[period] = float(sum(n[b] for b in bins) / len(bins) ** 0.5)
    return out, real / null.mean(0), n


def sheet_scan(table: numpy.ndarray, rng: numpy.random.Generator) -> dict[int, float]:
    """
    The score of every period from the shares of the sheets: correlation of sheets s and s + L against the sheets
    in random order.
    """
    count = len(table)
    norm = table / numpy.maximum(numpy.linalg.norm(table, axis=1, keepdims=True), 1e-12)

    def lagged(order: numpy.ndarray) -> numpy.ndarray:
        rows = norm[order]
        return numpy.array([numpy.mean((rows[:-lag] * rows[lag:]).sum(1)) if count - lag >= 3 else numpy.nan for lag in range(1, count)])

    real = lagged(numpy.arange(count))
    null = numpy.array([lagged(rng.permutation(count)) for _ in range(SHEET_SHUFFLES)])
    e = (real - null.mean(0)) / numpy.maximum(null.std(0), 1e-12)
    out = {}
    for period in PERIODS:
        lags = [k * period for k in range(1, count) if k * period < count and not numpy.isnan(e[k * period - 1])]
        if lags:
            out[period] = float(sum(e[lag - 1] for lag in lags) / len(lags) ** 0.5)
    return out


def best(curve: dict[int, float] | None) -> tuple[int, float]:
    if not curve:
        return 0, float("nan")
    period = max(curve, key=curve.get)
    return period, round(curve[period], 2)


def scan(text: Text, piece: int, view: str, rng: numpy.random.Generator) -> dict:
    if view == "sheet":
        return {"fold": best(sheet_scan(profiles(text, piece), rng))}
    segments = series(text, piece, view)
    folding, _, s = fold_scan(segments, rng)
    row = {"fold": best(folding), "spread": round(s, 2), "units": int(sum((x >= 0).sum() for x in segments))}
    if view == "word":
        spectrum = spectrum_scan(segments, rng)
        row["spectrum"] = best(spectrum[0] if spectrum else None)
    return row


def shuffled_text(text: Text, rng: random.Random) -> Text:
    out = []
    for sheet in text:
        words = [w for _, line in sheet for w in line]
        rng.shuffle(words)
        at, new = 0, []
        for first, line in sheet:
            new.append((first, words[at : at + len(line)]))
            at += len(line)
        out.append(new)
    return out


def run(job: str) -> dict:
    kind, base, *rest = job.split("|")
    generator = numpy.random.default_rng(zlib.crc32(job.encode()))
    rng = random.Random(job)
    text = text_of(base)
    row = {"job": job}
    if kind == "control":
        view, piece, shuffle = rest
        if shuffle == "1":
            text = shuffled_text(text, rng)
        row |= scan(text, PIECES.index(piece), view, generator)
    elif kind == "hand":
        view, piece = rest
        row |= scan(text, PIECES.index(piece), view, generator)
    elif kind == "power":
        mode, period, share, seed = rest
        period, share = int(period), float(share)
        letter = None
        view = mode
        if mode == "letter":
            letter = Counter(first for sheet in text for first, _ in sheet if first in LETTERS).most_common(1)[0][0]
            view = f"letter {letter}"
        planted = plant(text, 2, period, mode, share, rng, letter, rng.randrange(period))
        row |= scan(planted, 2, view, generator) | {"letter": letter}
    else:
        pair, share, seed = rest
        a, b = map(int, pair.split("-"))
        planted = plant(text, 0, a, "word", float(share), rng, None, rng.randrange(a))
        planted = plant(planted, 2, b, "word", float(share), rng, None, rng.randrange(b))
        row["front"] = scan(planted, 0, "word", generator)
        row["back"] = scan(planted, 2, "word", generator)
    return row


def parse(job: str) -> list[str]:
    return job.split("|")


def report_controls(rows: list[dict]) -> None:
    print("  controls without a wheel: the highest score over P = 2 to 40 (folding / spectrum), hands and texts of the two-disc cipher")
    print(f"  found = the best P scores at least {FOUND}")
    for shuffle, title in (("1", "shuffled inside the sheet"), ("0", "as written (only the cipher texts; the hands are the question)")):
        for view in ("word", "line", "sheet", "letter"):
            here = [r for r in rows if parse(r["job"])[0] == "control" and parse(r["job"])[4] == shuffle and parse(r["job"])[2].startswith(view)]
            if shuffle == "0":
                here = [r for r in here if parse(r["job"])[1] not in "123"]
            if not here:
                continue
            folds = [r["fold"][1] for r in here if r["fold"][0]]
            line = f"     {title:<62}{view:<7} folding: {len(folds)} series, highest {max(folds):5.1f}, median {statistics.median(folds):4.1f}, at least {FOUND}: {sum(f >= FOUND for f in folds)}"
            spectra = [r["spectrum"][1] for r in here if "spectrum" in r and r["spectrum"][0]]
            if spectra:
                line += f"; spectrum highest {max(spectra):5.1f}, median {statistics.median(spectra):4.1f}, at least {FOUND}: {sum(s >= FOUND for s in spectra)}"
            print(line)


def report_power(rows: list[dict]) -> None:
    print("\n  power: a wheel planted on the back piece; share of the planted texts in which the best P is the right one and scores at least the threshold")
    print("  (hands 1, 2, 3 and the cipher texts together; in brackets the hands alone)")
    planted = [r for r in rows if parse(r["job"])[0] == "power"]
    for mode in ("word", "line", "sheet", "letter"):
        for method in ("fold", "spectrum"):
            here = [r for r in planted if parse(r["job"])[2] == mode and method in r]
            if not here:
                continue
            print(f"\n     step after every {mode}, {method}" + (" (lines that begin with the hand's commonest letter of y d s o q ch sh)" if mode == "letter" else ""))
            for period in WHEELS:
                cells = []
                for share in SHARES:
                    mine = [r for r in here if int(parse(r["job"])[3]) == period and float(parse(r["job"])[4]) == share]
                    hands = [r for r in mine if parse(r["job"])[1] in "123"]
                    hit = lambda r: r[method][0] == period and r[method][1] >= FOUND
                    cells.append(f"{share:>4}: {sum(map(hit, mine)) / len(mine):4.0%} ({sum(map(hit, hands)) / max(len(hands), 1):4.0%})")
                print(f"        P {period:>2}   " + "   ".join(cells))
    print("\n  two wheels at once, every word: front piece P1, back piece P2; both right and at least the threshold (folding)")
    pairs = [r for r in rows if parse(r["job"])[0] == "pair"]
    for a, b in PAIRS:
        cells = []
        for share in SHARES[:3]:
            mine = [r for r in pairs if parse(r["job"])[2] == f"{a}-{b}" and float(parse(r["job"])[3]) == share]
            front = sum(r["front"]["fold"][0] == a and r["front"]["fold"][1] >= FOUND for r in mine)
            back = sum(r["back"]["fold"][0] == b and r["back"]["fold"][1] >= FOUND for r in mine)
            both = sum(r["front"]["fold"][0] == a and r["front"]["fold"][1] >= FOUND and r["back"]["fold"][0] == b and r["back"]["fold"][1] >= FOUND for r in mine)
            cells.append(f"share {share}: front {front / len(mine):4.0%}, back {back / len(mine):4.0%}, both {both / len(mine):4.0%}")
        print(f"     P1 {a:>2}, P2 {b:>2}   " + "   ".join(cells))


def report_manuscript(rows: list[dict]) -> None:
    print("\n  the manuscript, paragraph text: best P (2 to 40) and its score, folding and (for words) spectrum; the spread taken off in brackets")
    for hand in "123":
        for view in views(hand):
            cells = []
            for piece in PIECES:
                row = next(r for r in rows if r["job"] == f"hand|{hand}|{view}|{piece}")
                cell = f"{piece:<5} P {row['fold'][0]:>2} {row['fold'][1]:5.1f}"
                if "spread" in row:
                    cell += f" ({row['spread']:.1f})"
                if "spectrum" in row:
                    cell += f" spectrum P {row['spectrum'][0]:>2} {row['spectrum'][1]:5.1f}"
                if "units" in row:
                    cell += f" n {row['units']}"
                cells.append(cell)
            flag = " <" if any(r["fold"][1] >= FOUND or r.get("spectrum", (0, 0))[1] >= FOUND for r in rows if r["job"].startswith(f"hand|{hand}|{view}|")) else ""
            print(f"     hand {hand}  {view:<9}" + "  |  ".join(cells) + flag)


def figure_curves() -> dict:
    """
    The curves for the figures: hand 2, back pieces, every word, as written, shuffled, and with a wheel of 17
    planted on half of the words.
    """
    generator = numpy.random.default_rng(17)
    text = hand_text("2")
    out = {}
    for name, version in (("hand", text), ("shuffled", shuffled_text(text, random.Random(2))), ("planted", plant(text, 2, 17, "word", 0.5, random.Random(3)))):
        segments = series(version, 2, "word")
        folding, e, _ = fold_scan(segments, generator)
        spectrum = spectrum_scan(segments, generator)
        out[name] = {"curve": {str(p): v for p, v in folding.items()}, "lags": [None if numpy.isnan(v) else round(float(v), 2) for v in e], "periodogram": [round(float(v), 3) for v in spectrum[1]], "spectrum": {str(p): v for p, v in spectrum[0].items()}}
    return out


def circle() -> None:
    print("\n  the circle (test T6 on neighbouring words): the 8 commonest values, all 5040 circular orders found on every other sheet, measured on the rest;")
    print("  step = share of transitions between different values going one or two places on, minus what the frequencies give")
    rng = random.Random(6)
    for hand in "123":
        text = hand_text(hand)
        for piece in (0, 2):
            columns = coded(text, piece)
            real = circle_step(columns, ORDERS)
            mixes = [circle_step([rng.sample(c, len(c)) for c in columns], ORDERS) for _ in range(SHUFFLES)]
            line = f"     hand {hand}  {PIECES[piece]:<5}  {real:+.3f}   shuffled {statistics.fmean(mixes):+.3f} ± {statistics.pstdev(mixes):.3f} (highest {max(mixes):+.3f})"
            for share in (0.25, 0.1, 0.05):
                made = [circle_step(stepped(columns, share, rng), ORDERS) for _ in range(5)]
                line += f"   planted {share:.0%}: {statistics.fmean(made):+.3f} (lowest {min(made):+.3f})"
            print(line)
            print("        " + likings(columns, real, rng))


def likings(columns: list[list[int]], real: float, rng: random.Random) -> str:
    """
    Neighbours drawn from random likings of pairs without any circle, with the same coupling (bits) as the hand.
    """
    generator = numpy.random.default_rng(rng.randrange(10**9))
    table = transitions(columns)
    coupling = plain_information(table)
    share = table.sum(1) / table.sum()
    runs = [len(run) for column in columns for run in "".join("x" if v >= 0 else " " for v in column).split() if len(run) >= 2]
    base = numpy.tile(share, (8, 1))
    noise = generator.standard_normal((8, 8))
    width = match(lambda x: plain_information(transitions(simulate_column(runs, share, base * numpy.exp(x * noise), 0.0, None, generator))), coupling, 3.0)
    made = [circle_step(simulate_column(runs, share, base * numpy.exp(width * generator.standard_normal((8, 8))), 0.0, None, generator), ORDERS) for _ in range(SHUFFLES)]
    return f"coupling of neighbours {coupling:.3f} bit; random likings of pairs, no circle, same coupling: {statistics.fmean(made):+.3f} ± {statistics.pstdev(made):.3f} (highest {max(made):+.3f}), at or above the hand {sum(m >= real for m in made)} of {len(made)}"


def coded(text: Text, piece: int) -> list[list[int]]:
    seen = Counter(w[piece] for sheet in text for _, line in sheet for w in line if w)
    common = [v for v, _ in seen.most_common(8)]
    return [[common.index(w[piece]) if w and w[piece] in common else -1 for _, line in sheet for w in line] for sheet in text]


def stepped(columns: list[list[int]], share: float, rng: random.Random) -> list[list[int]]:
    """
    With chance `share` the value of a word is the next on a hidden circle after the value of the word before.
    """
    wheel = list(range(8))
    rng.shuffle(wheel)
    place = {v: i for i, v in enumerate(wheel)}
    out = []
    for column in columns:
        new = list(column[:1])
        for v in column[1:]:
            if new[-1] >= 0 and v >= 0 and rng.random() < share:
                v = wheel[(place[new[-1]] + 1) % 8]
            new.append(v)
        out.append(new)
    return out


SHOWN = (("planted", "Ruka 2 se zasazeným kolem o 17 polohách (krok po každém slově, na polovině slov)"), ("hand", "Ruka 2, jak je napsaná"), ("shuffled", "Ruka 2, slova zamíchaná uvnitř archu"))
OUT = Path("../images/stroje")


def figures(curves: dict) -> None:
    if not all(name in curves for name, _ in SHOWN):
        return
    OUT.joinpath("periody_01_skladani.svg").write_text(folding_figure(curves), encoding="utf-8")
    OUT.joinpath("periody_02_spektrum.svg").write_text(spectrum_figure(curves), encoding="utf-8")


def axes(items: list[str], x: float, y: float, wide: float, high: float, low: float, top: float, levels: tuple) -> callable:
    sy = lambda v: y + high - (min(max(v, low), top) - low) / (top - low) * high
    for level in levels:
        items.append(f'<line x1="{x:.1f}" y1="{sy(level):.1f}" x2="{x + wide:.1f}" y2="{sy(level):.1f}" stroke="{PALE}" stroke-width="1"/>')
        items.append(text(x - 6, sy(level) + 4, f"{level:g}".replace(".", ",").replace("-", "−"), 10, "end", fill=SOFT))
    return sy


def lag_panel(items: list[str], x: float, y: float, wide: float, high: float, values: list, title: str) -> None:
    items.append(text(x, y - 10, title, 13, "start", weight="bold"))
    sy = axes(items, x, y, wide, high, -4, 8, (-4, 0, 4, 8))
    sx = lambda lag: x + (lag - 1) / (REACH - 1) * wide
    for lag in range(17, REACH + 1, 17):
        items.append(f'<line x1="{sx(lag):.1f}" y1="{y:.1f}" x2="{sx(lag):.1f}" y2="{y + high:.1f}" stroke="{RUST}" stroke-width="1" stroke-dasharray="3 3"/>')
    for lag, v in enumerate(values):
        if v is not None and lag >= 2:
            items.append(f'<rect x="{sx(lag) - 2:.1f}" y="{min(sy(v), sy(0)):.1f}" width="4" height="{abs(sy(v) - sy(0)):.1f}" fill="{RUST if lag % 17 == 0 else INK}"/>')
    for lag in (1, 17, 34, 51, 68, 85, 102, 119):
        items.append(text(sx(lag), y + high + 14, str(lag), 10, fill=SOFT))


def period_panel(items: list[str], x: float, y: float, wide: float, high: float, values: dict, title: str) -> None:
    items.append(text(x, y - 10, title, 13, "start", weight="bold"))
    sy = axes(items, x, y, wide, high, -2, 12, (0, FOUND, 10))
    items.append(text(x + wide, sy(FOUND) - 4, f"práh {FOUND:g}".replace(".", ","), 10, "end", fill=RUST))
    periods = sorted(int(p) for p in values)
    sx = lambda p: x + (p - periods[0]) / (periods[-1] - periods[0]) * wide
    path = " ".join(f"{sx(p):.1f},{sy(values[str(p)]):.1f}" for p in periods)
    items.append(f'<polyline points="{path}" fill="none" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    top = max(periods, key=lambda p: values[str(p)])
    items.append(f'<circle cx="{sx(top):.1f}" cy="{sy(values[str(top)]):.1f}" r="4" fill="{RUST}" stroke="#ffffff" stroke-width="2"/>')
    items.append(text(sx(top) + 8, sy(values[str(top)]) + 4, f"P = {top}: {values[str(top)]:.1f}".replace(".", ","), 11, "start"))
    for p in (2, 10, 17, 20, 30, 40):
        items.append(text(sx(p), y + high + 14, str(p), 10, fill=SOFT))


def folding_figure(curves: dict) -> str:
    width = 1200
    items = [text(width / 2, 30, "Skládání přes periodu: je hodnota na místě t stejná jako na místě t + L?", 18, weight="bold")]
    items.append(text(40, 56, "Vlevo: o kolik častěji je zadní kus slova stejný jako u slova o L dál, než u sousedních posunů (ve směrodatných odchylkách zamíchaného textu). Čárkovaně násobky 17.", 12, "start", fill=SOFT))
    items.append(text(40, 74, "Vpravo: skóre počtu poloh P (součet přes násobky P). Kolo s P polohami zvedne posuny P, 2P, 3P a skóre u P přejde práh.", 12, "start", fill=SOFT))
    y = 120
    for name, title in SHOWN:
        lag_panel(items, 70, y, 640, 150, curves[name]["lags"], title)
        period_panel(items, 800, y, 360, 150, curves[name]["curve"], "skóre podle P")
        items.append(text(70 + 320, y + 180, "posun L ve slovech", 11, fill=SOFT))
        items.append(text(800 + 180, y + 180, "počet poloh P", 11, fill=SOFT))
        y += 240
    return svg(width, int(y), items)


def spectrum_figure(curves: dict) -> str:
    width = 1200
    items = [text(width / 2, 30, "Spektrum: každá hodnota zadního kusu jako řada 0 a 1, průměrný periodogram", 18, weight="bold")]
    items.append(text(40, 56, "Vodorovně perioda ve slovech (vlevo dlouhé, vpravo krátké), svisle výkon proti zamíchanému textu (1 = nic). Trojúhelníčky: násobky 1/17.", 12, "start", fill=SOFT))
    y = 110
    for name, title in SHOWN:
        values = curves[name]["periodogram"]
        n = len(values) - 1
        items.append(text(70, y - 10, title, 13, "start", weight="bold"))
        sy = axes(items, 70, y, 1080, 120, 0, 3, (1, 2, 3))
        sx = lambda k: 70 + k / n * 1080
        points = " ".join(f"{sx(k):.1f},{sy(v):.1f}" for k, v in enumerate(values) if k >= FFT // 64)
        items.append(f'<polyline points="{points}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
        for k in range(1, 9):
            at = sx(k * FFT / 17)
            items.append(f'<path d="M{at:.1f},{y + 123:.1f} l-4,7 l8,0 z" fill="{RUST}"/>')
        for cycle in (40, 17, 10, 8, 6, 5, 4, 3, 2.5, 2):
            items.append(text(sx(FFT / cycle), y + 146, f"{cycle:g}".replace(".", ","), 10, fill=SOFT))
        y += 200
    items.append(text(70 + 540, y - 30, "perioda ve slovech", 11, fill=SOFT))
    return svg(width, int(y), items)


if __name__ == "__main__":
    main()
