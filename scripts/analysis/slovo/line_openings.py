"""
Line openings: an added sign, a selected word, or a mixture of both?

Independent replication of two external studies from their written method (Bouchard, "debuts de ligne",
alxbouchard/voynich-research a18002f; lobsterflo, "line openings", lobsterflo/voynich-manuscript 7c9ebe3). Their
code was read for definitions only; nothing of it is run, imported or copied.

Question: is the first word of a line better explained as (a) an ordinary word with a sign added in front, (b) an
ordinary word selected because it already starts with that sign, or (c) a mixture, and in what share? Bouchard
compared the two with a fixed 50:50 mixture and did not estimate the share.

Measure: per opening w = c + rest, the likelihood under "add" q_add(c) * P(rest) and under "select"
q_sel(c) * P(w | first unit c), P from interior words (not first, not last in the line) of the OTHER half of the
pages (alternate pages within a language), plus a fixed 1 % unit-trigram backoff as in Bouchard. The share pi of
"add" and both sign distributions are fitted by EM; pi is the measure. Beside it held-out bits per word for
Bouchard's four rules (ordinary, select, add, fixed 50:50) and for the fitted mixture, and his existence table.

Null (same code): the second word of the line, and a random interior word of the line, taken as the "opening".
Control: the manuscript with every opening replaced by a planted one (add: a sign drawn from the opening excess plus
an interior token; select: an interior token that starts with a sign drawn from the opening distribution; mixtures
0.25, 0.5, 0.75; ordinary: an interior token, negative); the fitted pi must return the planted share within 0.15.
The calibrated share maps pi linearly between the select plant (0) and the add plant (1).

Side: lobsterflo's line-above ratio R (continuation lines of a paragraph, paragraphs with n >= 3 openings, exact
permutation expectation), split by whether the lower opening reads as add or as select.

Units: canonical units of box.sources (ch, sh, benches, the a family one unit each; r and s apart). Nothing merged.
Strata: Currier language A / B x paragraph openings / other line openings; unclassified pages left out. Words with
an unreadable glyph are skipped but keep their place in the line.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/line_openings.py [--control-only]
"""

from __future__ import annotations

import re
import math
import random
import argparse
import statistics
import collections
import numpy as np
from box import control
from box import sources
from dataclasses import replace
from dataclasses import dataclass

READINGS = ("remotefox", "zl")
LANGUAGES = ("A", "B")
SCOPES = ("line", "paragraph")
BACKOFF = 0.01
SHARES = (0.0, 0.25, 0.5, 0.75, 1.0)
PLANT_SEEDS = 3
SHUFFLE_SEEDS = 10
BOOTSTRAP = 200
TOLERANCE = 0.15

PREDICTION = """\
plants: fitted pi returns 0 / 0.25 / 0.5 / 0.75 / 1 within 0.15 in every stratum; ordinary openings (negative) <= 0.15
nulls (second word, random interior word): pi <= 0.15
manuscript, paragraph openings: mostly add, calibrated share >= 0.7 (p, t, k, f before ordinary words; A21 45 %)
manuscript, other line openings: a mixture, calibrated share 0.3 to 0.6, A above B (lobsterflo: addition in A only)
line above (R): A about 0.45-0.55, B about 0.6; the deficit is no weaker for select-like openings than for add-like
(I46: the avoidance belongs to the first sign as such)
verdict per stratum: add if the bootstrap interval of the calibrated share lies above 0.8, select if below 0.2,
mixture if it lies inside 0.2 to 0.8, otherwise undecided"""

CHANGES = """\
after a first control-only run (manuscript not measured): all-select plants on paragraph openings gave raw pi 0.17
to 0.25 (rare p/t/k/f words missing from the other half's vocabulary are explained as sign + common rest); the check
is now on the share calibrated by separate all-select and all-add plants, the verdict was already on that scale"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--control-only", action="store_true", help="planted openings only, no manuscript")
    args = parser.parse_args()

    rule = control.Rule(
        holds="share_low >= 0.2",
        checks=(),
        power=None,
        show=("pi", "share", "share_low", "share_high"),
        prediction=PREDICTION,
        changes=CHANGES,
    )
    run = control.Control("line_openings", rule, fit_mixture, seed=20261218, script=__file__)
    texts = {reading: sources.pages(reading=reading, kind="P") for reading in READINGS}
    print(run.header(*(sources.banner(text) for text in texts.values())))
    print()

    lines = {reading: read_lines(text) for reading, text in texts.items()}
    rng = random.Random(run.seed)

    print("== Control: planted openings in the manuscript's own lines (default reading) ==")
    calibration = report_plants(lines["remotefox"], rng)
    if args.control_only:
        return

    for reading in READINGS:
        print(f"\n== Manuscript, reading {reading} ==")
        report_existence(lines[reading])
        report_bits(lines[reading])
        fits = report_shares(lines[reading], calibration, rng)
        report_letters(fits, with_a21=reading == "zl")
        report_line_above(lines[reading], fits)

    print("\n== Examples (default reading) ==")
    report_examples(lines["remotefox"])


def read_lines(text: sources.manuscript.Text) -> list[Line]:
    """Every paragraph-text line of an A or B page; pages alternate between two halves within a language."""
    seen = collections.Counter()
    out = []
    paragraph_id = 0
    for page in text:
        if page.language not in LANGUAGES:
            continue

        half = seen[page.language] % 2
        seen[page.language] += 1
        for paragraph in page.paragraphs:
            paragraph_id += 1
            for number, line in enumerate(paragraph):
                if not line:
                    continue

                out.append(
                    Line(
                        page=page.name,
                        half=half,
                        language=page.language,
                        locus=line[0].locus,
                        scope="paragraph" if number == 0 else "line",
                        paragraph=paragraph_id,
                        row=number,
                        words=tuple(units_of(word) for word in line),
                        sign=line[0].sign,
                    )
                )

    return out


def units_of(word: sources.Word) -> tuple[str, ...] | None:
    if not re.fullmatch(r"[a-z]+", word.written):
        return None

    return tuple("".join(unit[0]) for unit in word.units)


def report_plants(lines: list[Line], rng: random.Random) -> dict[tuple[str, str], tuple[float, float]]:
    """
    Fitted pi on planted openings. Calibration plants (all select, all add) fix the scale per stratum; separate
    plants at every share are then checked on the calibrated scale. Returns the calibration per stratum.
    """
    pools = opening_pools(lines)
    calibration = {}
    failed = []
    print(
        f"raw pi and calibrated share, median of {PLANT_SEEDS} plants; calibration by {PLANT_SEEDS} separate all-select and all-add plants"
    )
    print(
        f"pass = calibrated median within {TOLERANCE} of the planted share; ordinary (negative) on the calibrated scale <= {TOLERANCE}"
    )
    print(
        f"{'stratum':14} {'select / add calib':>20} "
        + " ".join(f"{'add ' + str(share):>17}" for share in SHARES)
        + f" {'ordinary':>17}"
    )
    for language in LANGUAGES:
        for scope in SCOPES:
            zero, one = (planted_pi(lines, pools, share, language, scope, rng) for share in (0.0, 1.0))
            calibration[(language, scope)] = (zero, one)
            cells = []
            for share in (*SHARES, "ordinary"):
                raw = planted_pi(lines, pools, share, language, scope, rng)
                calibrated = (raw - zero) / (one - zero)
                ok = calibrated <= TOLERANCE if share == "ordinary" else abs(calibrated - share) <= TOLERANCE
                if not ok:
                    failed.append(f"{language} {scope} {share}")
                cells.append(f"{raw:.2f} -> {calibrated:.2f}{'' if ok else ' FAIL'}")

            print(
                f"{language + ' ' + scope:14} {f'{zero:.2f} / {one:.2f}':>20} "
                + " ".join(f"{cell:>17}" for cell in cells)
            )

    print(f"control: {'passed' if not failed else 'FAILED ' + ', '.join(failed)}")
    return calibration


def planted_pi(
    lines: list[Line],
    pools: dict[tuple[str, str], Pool],
    share: float | str,
    language: str,
    scope: str,
    rng: random.Random,
) -> float:
    return statistics.median(
        fit_records(score(plant_openings(lines, pools, share, rng), "opening", language, scope))[0]
        for _ in range(PLANT_SEEDS)
    )


def opening_pools(lines: list[Line]) -> dict[tuple[str, str], Pool]:
    """Per stratum: the real opening signs, their excess over interior first units, interior tokens by first unit."""
    pools = {}
    for language in LANGUAGES:
        interior = [word for line in lines if line.language == language for word in interior_words(line)]
        interior_first = collections.Counter(word[0] for word in interior)
        by_first = collections.defaultdict(list)
        for word in interior:
            by_first[word[0]].append(word)

        for scope in SCOPES:
            openings = [
                line.words[0]
                for line in lines
                if line.language == language and line.scope == scope and len(line.words) >= 2 and line.words[0]
            ]
            first = collections.Counter(word[0] for word in openings)
            total = sum(first.values())
            excess = {
                sign: max(0.0, count / total - interior_first[sign] / len(interior)) for sign, count in first.items()
            }
            selectable = {sign: count for sign, count in first.items() if by_first[sign]}
            pools[(language, scope)] = Pool(interior, by_first, excess, selectable)

    return pools


def plant_openings(
    lines: list[Line], pools: dict[tuple[str, str], Pool], share: float | str, rng: random.Random
) -> list[Line]:
    out = []
    for line in lines:
        if len(line.words) < 2 or not line.words[0]:
            out.append(line)
            continue

        pool = pools[(line.language, line.scope)]
        if share == "ordinary":
            word = rng.choice(pool.interior)
        elif rng.random() < share:
            sign = rng.choices(list(pool.excess), weights=list(pool.excess.values()))[0]
            word = (sign, *rng.choice(pool.interior))
        else:
            sign = rng.choices(list(pool.selectable), weights=list(pool.selectable.values()))[0]
            word = rng.choice(pool.by_first[sign])

        out.append(replace(line, words=(word, *line.words[1:])))

    return out


def interior_words(line: Line) -> list[tuple[str, ...]]:
    return [word for word in line.words[1:-1] if word]


def score(lines: list[Line], role: str, language: str, scope: str, rng: random.Random | None = None) -> list[Scored]:
    """
    Component likelihoods of every role word of a stratum under the vocabulary of the other half.

    Role "opening" is the first word of a line with at least two words, "second" the second word of a line with at
    least three, "shuffled" a random interior word of such a line (rng required).
    """
    stratum = [line for line in lines if line.language == language]
    chosen = {k: role_word(line, role, rng) for k, line in enumerate(stratum) if line.scope == scope}
    vocabularies = {}
    for half in (0, 1):
        interior = [word for line in stratum if line.half == half for word in interior_words(line)]
        extra = {word for k, word in chosen.items() if word and stratum[k].half == half}
        vocabularies[half] = Vocabulary(interior, extra)

    out = []
    for k, word in chosen.items():
        line = stratum[k]
        if not word:
            continue

        vocabulary = vocabularies[1 - line.half]
        out.append(
            Scored(
                line=line,
                word=word,
                add=vocabulary.p_rest(word),
                select=vocabulary.p_given_first(word),
                ordinary=vocabulary.p_word(word),
                backoff=vocabulary.backoff(word),
            )
        )

    return out


def role_word(line: Line, role: str, rng: random.Random | None) -> tuple[str, ...] | None:
    if role == "opening":
        return line.words[0] if len(line.words) >= 2 else None
    if len(line.words) < 3:
        return None
    if role == "second":
        return line.words[1]
    if role == "shuffled":
        return rng.choice(line.words[1:-1])

    raise ValueError(f"unknown role {role!r}")


def fit_records(
    records: list[Scored], fixed_pi: float | None = None
) -> tuple[float, dict[str, float], dict[str, float]]:
    signs = sorted({record.word[0] for record in records})
    index = {sign: k for k, sign in enumerate(signs)}
    first = np.array([index[record.word[0]] for record in records])
    add = np.array([record.add for record in records])
    select = np.array([record.select for record in records])
    backoff = np.array([record.backoff for record in records])
    pi, q_add, q_select = fit_mixture(first, add, select, backoff, len(signs), fixed_pi)
    return pi, dict(zip(signs, q_add)), dict(zip(signs, q_select))


def fit_mixture(
    first: np.ndarray,
    add: np.ndarray,
    select: np.ndarray,
    backoff: np.ndarray,
    signs: int,
    fixed_pi: float | None = None,
    steps: int = 400,
) -> tuple[float, np.ndarray, np.ndarray]:
    """
    EM for P(w) = (1 - b) * (pi * q_add(c) * add + (1 - pi) * q_select(c) * select) + b * backoff.

    Returns pi and both sign distributions; with fixed_pi only the distributions are fitted.
    """
    start = np.bincount(first, minlength=signs) + 1e-3
    q_add = start / start.sum()
    q_select = q_add.copy()
    pi = 0.5 if fixed_pi is None else fixed_pi
    for _ in range(steps):
        a = (1 - BACKOFF) * pi * q_add[first] * add
        s = (1 - BACKOFF) * (1 - pi) * q_select[first] * select
        total = a + s + BACKOFF * backoff
        r_add = a / total
        r_select = s / total
        if fixed_pi is None:
            pi = r_add.sum() / (r_add.sum() + r_select.sum())
        q_add = np.bincount(first, r_add, signs) + 1e-6
        q_add /= q_add.sum()
        q_select = np.bincount(first, r_select, signs) + 1e-6
        q_select /= q_select.sum()

    return float(pi), q_add, q_select


def posterior_add(record: Scored, pi: float, q_add: dict[str, float], q_select: dict[str, float]) -> float | None:
    """Share of add among add and select for one opening; None when neither explains it (both zero)."""
    a = pi * q_add[record.word[0]] * record.add
    s = (1 - pi) * q_select[record.word[0]] * record.select
    if a + s == 0:
        return None

    return a / (a + s)


def report_existence(lines: list[Line]) -> None:
    """Bouchard's measure 1: whole form / form without its first unit among interior words of the other half."""
    print("existence among interior words of the other half: whole form, without first unit (n)")
    for language in LANGUAGES:
        vocab = {
            half: collections.Counter(
                w for line in lines if line.language == language and line.half == half for w in interior_words(line)
            )
            for half in (0, 1)
        }
        cells = []
        for name, picked in (
            ("line", lambda line: line.scope == "line" and len(line.words) >= 2 and line.words[0]),
            ("paragraph", lambda line: line.scope == "paragraph" and len(line.words) >= 2 and line.words[0]),
        ):
            words = [
                (line.words[0], vocab[1 - line.half]) for line in lines if line.language == language and picked(line)
            ]
            cells.append(existence_cell(name, words))

        interior = [
            (w, vocab[1 - line.half]) for line in lines if line.language == language for w in interior_words(line)
        ]
        cells.append(existence_cell("interior", interior))
        print(f"  {language}: " + "; ".join(cells))


def existence_cell(name: str, words: list[tuple[tuple[str, ...], collections.Counter]]) -> str:
    whole = sum(word in vocab for word, vocab in words)
    rest = sum(len(word) > 1 and word[1:] in vocab for word, vocab in words)
    return f"{name} {whole / len(words):.0%} {rest / len(words):.0%} ({len(words)})"


def report_bits(lines: list[Line]) -> None:
    """Held-out bits per opening: Bouchard's four fixed rules and the mixture fitted on the other half's openings."""
    print(
        "held-out bits per opening (lower is better): ordinary / select / add / fixed 50:50 (Bouchard's rules); fitted select / fitted add / fitted mixture"
    )
    for language in LANGUAGES:
        for scope in SCOPES:
            records = score(lines, "opening", language, scope)
            rows = collections.defaultdict(float)
            for half in (0, 1):
                train = [record for record in records if record.line.half == half]
                test = [record for record in records if record.line.half != half]
                for name, bits in held_out_bits(lines, language, scope, half, train, test).items():
                    rows[name] += bits

            n = len(records)
            names = ("ordinary", "select", "add", "fixed 50:50", "fit select", "fit add", "fit mixture")
            print(f"  {language} {scope:9} n {n:5}: " + " / ".join(f"{rows[name] / n:.2f}" for name in names))


def held_out_bits(
    lines: list[Line], language: str, scope: str, half: int, train: list[Scored], test: list[Scored]
) -> dict[str, float]:
    """Rules learned on half `half` (its openings, its interior first units), scored on the other half's openings."""
    interior_first = collections.Counter(
        w[0] for line in lines if line.language == language and line.half == half for w in interior_words(line)
    )
    opened = collections.Counter(record.word[0] for record in train)
    n_open = sum(opened.values())
    n_interior = sum(interior_first.values())
    select_q = {sign: (opened[sign] + 0.5) / (n_open + 0.5 * 40) for sign in set(opened) | {r.word[0] for r in test}}
    excess = {sign: max(0.0, count / n_open - interior_first[sign] / n_interior) for sign, count in opened.items()}
    norm = sum(excess.values()) or 1.0
    add_q = collections.defaultdict(float, {sign: value / norm for sign, value in excess.items()})

    fitted = {
        name: fit_records(train, fixed)
        for name, fixed in (("fit select", 0.0), ("fit add", 1.0), ("fit mixture", None))
    }
    bits = collections.defaultdict(float)
    for record in test:
        c = record.word[0]
        p_select = select_q[c] * record.select
        p_add = add_q[c] * record.add
        for name, p in (
            ("ordinary", record.ordinary),
            ("select", p_select),
            ("add", p_add),
            ("fixed 50:50", 0.5 * p_select + 0.5 * p_add),
        ):
            bits[name] -= math.log2((1 - BACKOFF) * p + BACKOFF * record.backoff)
        for name, (pi, q_add, q_select) in fitted.items():
            p = pi * q_add.get(c, 0.0) * record.add + (1 - pi) * q_select.get(c, 0.0) * record.select
            bits[name] -= math.log2((1 - BACKOFF) * p + BACKOFF * record.backoff)

    return bits


def report_shares(
    lines: list[Line], calibration: dict[tuple[str, str], tuple[float, float]], rng: random.Random
) -> dict[tuple[str, str], Fit]:
    """Fitted add share pi with a page bootstrap, the two nulls and the calibrated share per stratum."""
    print(
        "fitted add share pi [95 % page bootstrap]; nulls: second word, random interior word (mean of seeds); calibrated share = (pi - select plant) / (add plant - select plant)"
    )
    fits = {}
    for language in LANGUAGES:
        for scope in SCOPES:
            records = score(lines, "opening", language, scope)
            pi, q_add, q_select = fit_records(records)
            low, high = bootstrap_pi(records, rng)
            second = fit_records(score(lines, "second", language, scope))[0]
            shuffled = statistics.mean(
                fit_records(score(lines, "shuffled", language, scope, rng))[0] for _ in range(SHUFFLE_SEEDS)
            )
            zero, one = calibration[(language, scope)]
            share, share_low, share_high = ((value - zero) / (one - zero) for value in (pi, low, high))
            verdict = (
                "add"
                if share_low > 0.8
                else (
                    "select"
                    if share_high < 0.2
                    else "mixture" if share_low >= 0.2 and share_high <= 0.8 else "undecided"
                )
            )
            print(
                f"  {language} {scope:9} n {len(records):5}: pi {pi:.3f} [{low:.3f} {high:.3f}]  null second {second:.3f}  null shuffled {shuffled:.3f}"
                f"  calibrated {share:.2f} [{share_low:.2f} {share_high:.2f}]  -> {verdict}"
            )
            fits[(language, scope)] = Fit(records, pi, q_add, q_select)

    return fits


def bootstrap_pi(records: list[Scored], rng: random.Random) -> tuple[float, float]:
    by_page = collections.defaultdict(list)
    for record in records:
        by_page[record.line.page].append(record)

    pages = list(by_page)
    values = []
    for _ in range(BOOTSTRAP):
        sample = [record for page in rng.choices(pages, k=len(pages)) for record in by_page[page]]
        values.append(fit_records(sample)[0])

    values.sort()
    return values[int(0.025 * BOOTSTRAP)], values[int(0.975 * BOOTSTRAP) - 1]


def report_letters(fits: dict[tuple[str, str], Fit], with_a21: bool) -> None:
    """Per opening sign with at least 20 openings: mean posterior of add; A21 marks beside it on ZL."""
    print(
        "per sign (>= 20 openings): n, mean posterior add, unexplained by both" + (", A21 marked" if with_a21 else "")
    )
    for (language, scope), fit in fits.items():
        groups = collections.defaultdict(list)
        for record in fit.records:
            groups[record.word[0]].append(record)

        cells = []
        for sign, records in sorted(groups.items(), key=lambda item: -len(item[1])):
            if len(records) < 20:
                continue

            posteriors = [posterior_add(record, fit.pi, fit.q_add, fit.q_select) for record in records]
            known = [p for p in posteriors if p is not None]
            a21 = f" A21 {sum(record.line.sign == sign for record in records)}" if with_a21 else ""
            mean = f"{statistics.mean(known):.2f}" if known else "-"
            cells.append(f"`{sign}` {len(records)} add {mean} none {len(records) - len(known)}{a21}")

        print(f"  {language} {scope}: " + "; ".join(cells))


def report_line_above(lines: list[Line], fits: dict[tuple[str, str], Fit]) -> None:
    """
    lobsterflo's lag-1 ratio: matches of the opening sign with the continuation line above, against the exact
    expectation when openings are permuted among the continuation lines of the paragraph (n >= 3).
    """
    posterior = {}
    for (language, scope), fit in fits.items():
        for record in fit.records:
            posterior[record.line.locus] = posterior_add(record, fit.pi, fit.q_add, fit.q_select)

    print(
        "line above, continuation lines, paragraphs with n >= 3: observed / expected matches = R; split by the lower opening"
    )
    for language in LANGUAGES:
        tallies = collections.defaultdict(lambda: [0, 0.0])
        paragraphs = collections.defaultdict(list)
        for line in lines:
            if line.language == language and line.scope == "line":
                paragraphs[line.paragraph].append(line)

        for rows in paragraphs.values():
            signs = {line.row: line.words[0][0] for line in rows if line.words[0]}
            n = len(signs)
            if n < 3:
                continue

            counts = collections.Counter(signs.values())
            chance = sum(k * (k - 1) for k in counts.values()) / (n * (n - 1))
            for line in rows:
                if line.row not in signs or line.row - 1 not in signs:
                    continue

                p = posterior.get(line.locus)
                kind = "unscored" if p is None else "add-like" if p > 0.5 else "select-like"
                for key in ("all", kind):
                    tallies[key][0] += signs[line.row] == signs[line.row - 1]
                    tallies[key][1] += chance

        print(
            f"  {language}: "
            + "; ".join(f"{key} {obs} / {exp:.1f} = {obs / exp:.2f}" for key, (obs, exp) in tallies.items() if exp)
        )


def report_examples(lines: list[Line]) -> None:
    """Real openings with their split: f66r in full, then the clearest add, select (two units or more) and unexplained."""
    vocab = {
        (language, half): collections.Counter(
            w for line in lines if line.language == language and line.half == half for w in interior_words(line)
        )
        for language in LANGUAGES
        for half in (0, 1)
    }
    print(
        "locus | opening | sign + rest | rest as interior word (count, other half) | whole as interior word | posterior add"
    )
    for language in LANGUAGES:
        for scope in SCOPES:
            records = score(lines, "opening", language, scope)
            fit = Fit(records, *fit_records(records))
            rows = [(record, posterior_add(record, fit.pi, fit.q_add, fit.q_select)) for record in records]
            f66r = [row for row in rows if row[0].line.page == "f66r"]
            split = [row for row in rows if row[1] is not None and len(row[0].word) > 1]
            add = sorted(split, key=lambda row: (-row[1], -row[0].add))[:6]
            select = sorted(split, key=lambda row: (row[1], -row[0].select))[:6]
            neither = [row for row in rows if row[1] is None][:4]
            for title, chosen in (
                ("f66r", f66r),
                ("most add-like", add),
                ("most select-like", select),
                ("explained by neither", neither),
            ):
                if not chosen:
                    continue

                print(f"  {language} {scope}, {title}:")
                for record, p in chosen:
                    other = vocab[(language, 1 - record.line.half)]
                    word = "".join(record.word)
                    rest = "".join(record.word[1:])
                    shown = "-" if p is None else f"{p:.2f}"
                    print(
                        f"    {record.line.locus}.1 | {word} | {record.word[0]} + {rest} | {rest} {other[record.word[1:]]} | {word} {other[record.word]} | {shown}"
                    )


@dataclass(frozen=True, slots=True)
class Line:
    page: str
    half: int
    language: str
    locus: str
    scope: str
    paragraph: int
    row: int
    words: tuple[tuple[str, ...] | None, ...]
    sign: str


@dataclass(frozen=True, slots=True)
class Scored:
    line: Line
    word: tuple[str, ...]
    add: float
    select: float
    ordinary: float
    backoff: float


@dataclass(frozen=True, slots=True)
class Fit:
    records: list[Scored]
    pi: float
    q_add: dict[str, float]
    q_select: dict[str, float]


@dataclass(frozen=True, slots=True)
class Pool:
    interior: list[tuple[str, ...]]
    by_first: dict[str, list[tuple[str, ...]]]
    excess: dict[str, float]
    selectable: dict[str, int]


class Vocabulary:
    """Interior words of one half of a language and a unit-trigram backoff over its word types."""

    def __init__(self, interior: list[tuple[str, ...]], extra_types: set[tuple[str, ...]]) -> None:
        self.counts = collections.Counter(interior)
        self.total = len(interior)
        self.by_first = collections.Counter(word[0] for word in interior)
        self.trigrams = collections.defaultdict(collections.Counter)
        alphabet = set()
        for word in set(self.counts) | extra_types:
            units = ("^", "^", *word, "$")
            alphabet.update(units)
            for k in range(2, len(units)):
                self.trigrams[units[k - 2 : k]][units[k]] += 1
        self.alphabet = len(alphabet)

    def p_word(self, word: tuple[str, ...]) -> float:
        return self.counts[word] / self.total

    def p_rest(self, word: tuple[str, ...]) -> float:
        return self.counts[word[1:]] / self.total if len(word) > 1 else 0.0

    def p_given_first(self, word: tuple[str, ...]) -> float:
        return self.counts[word] / self.by_first[word[0]] if self.by_first[word[0]] else 0.0

    def backoff(self, word: tuple[str, ...]) -> float:
        units = ("^", "^", *word, "$")
        log = 0.0
        for k in range(2, len(units)):
            seen = self.trigrams.get(units[k - 2 : k], collections.Counter())
            log += math.log2((seen[units[k]] + 0.05) / (sum(seen.values()) + 0.05 * self.alphabet))
        return 2**log


if __name__ == "__main__":
    main()
