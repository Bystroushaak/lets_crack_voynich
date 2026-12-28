"""
Does the choice of `k` against `t` hold because the hand copies the gallows it wrote last, or because a setting
is held under the text?

Anchor: f85r1.14 to 16 (clean reading): `darar sheedy keody`, `qokeeodain chey okaiin`, `shoiin qokar okar`:
five `k` in a row over three lines. Words near each other share the gallows (I394), the share of `t` grows along
a line with the gallows already written (I680) and the choice is remembered across a word without a gallows
(lab run M64). I394 left open whether that is the drift of one setting. Two hands write a run of `k`:

- `CopyLast`: with some share the hand writes the gallows it wrote last, otherwise the one the paragraph and
  the place in the line give. Nothing is carried but the last gallows on the page.
- `SlowSetting`: a setting `k` or `t` is held under the text and changes on a schedule (every second line, every
  fourth line, every 48 words); a gallows follows it with some share. The setting is carried.

Both are codecs: `write(*read(signs)) == signs` on every paragraph body of every text used here. They part two and
more gallows on: a copy of the last gallows fades as a power of its share, a held setting does not.

Counts: the words with a plain `k` or `t` of a paragraph body in reading order (first line of the paragraph left
out); for the lags 1 to 12 in such words the number of pairs with the same gallows above the exact expectation of
dealing the gallows inside the body. Against

- `inside`: the gallows dealt inside the body;
- `rank`: dealt inside the body among the gallows with the same rank in their line (keeps the clock of I680);
- `chain`: the `rank` deal written again by `CopyLast` at the share that gives the text its lag 1, so the share
  of the paragraph, the clock in the line and the copy of the last gallows are all kept and nothing else.
  `far` is the sum over the lags 2 to 12.

The same word standing near itself brings the same gallows without any setting, so the count is repeated over
the pairs of different words only (`other words`), the words dealt together with their gallows.

Plants on the `rank` deal at the strength that gives the lag 1 of the text; every planted text goes through the
same fit and chain as the manuscript. A planted `CopyLast` must not be seen beyond its chain, `SlowSetting` must.

Run from the repository root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_gallows_copy_or_setting/machine.py
"""

from __future__ import annotations

import re
import sys
import random
import argparse
from pathlib import Path
from itertools import pairwise
from dataclasses import dataclass

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

DEALS = 300
PLANTS = 8
PLANT_DRAWS = 100
FIT_DRAWS = 40
LAGS = (1, 2, 3, 4, 6, 8, 12)
RANKS = 6
SCHEDULES = (
    ("by lines, every second", "line", 2),
    ("by lines, every fourth", "line", 4),
    ("by words, every 48", "word", 48),
)
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")
BENCHED = {"ckh": "k", "cth": "t"}

Line = list[tuple[int, str, str]]
Body = list[Line]


def main() -> None:
    parser = argparse.ArgumentParser(description="A copy of the last gallows against a setting held under the text.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    for reading in ("zl", "it"):
        for language in ("B", "A"):
            draws = numpy.random.default_rng(random.Random(f"{args.seed}/{reading}/{language}").getrandbits(32))
            show(reading, language, draws)


def show(reading: str, language: str, draws: numpy.random.Generator) -> None:
    bodies = bodies_of(language, reading, benched=False)
    shape = shape_of(bodies)
    codes, words = codes_of(bodies)
    machines = [CopyLast()] + [SlowSetting(kind, pace) for _, kind, pace in SCHEDULES]
    kept = [sum(machine.write(*machine.read(body)) == signs_of(body) for body in bodies) for machine in machines]
    print(
        f"{reading} {language}: {len(bodies)} paragraph bodies, {len(codes)} words with k or t ({100 * codes.mean():.1f} % t); "
        f"round trip CopyLast {kept[0]}/{len(bodies)}, SlowSetting {' '.join(f'{count}/{len(bodies)}' for count in kept[1:])}"
    )
    print("  lag in words with k or t                 " + "".join(f"{lag:8d}" for lag in LAGS) + "     far: as high")
    print("  pairs                                    " + "".join(f"{int(shape.pairs[lag].sum()):8d}" for lag in LAGS))
    own = same_of(codes[None, :], words[None, :], shape)
    print("  same gallows beyond dealing, pairs       " + "".join(f"{value:+8.1f}" for value in own["all"][0]))
    print("  the same word again, pairs               " + "".join(f"{int(value):8d}" for value in own["again"][0]))
    found = analysed(codes, words, shape, DEALS, draws)
    for name, label in (
        ("inside", "z against inside"),
        ("rank", "z against rank"),
        ("chain", "z against chain"),
        ("again rank", "the same word again, z against rank"),
        ("other rank", "other words, z against rank"),
        ("other chain", "other words, z against chain"),
    ):
        tail = ""
        if name == "chain":
            tail = f"     {found['far']:3d}/{DEALS}  (copy share {found['share']:.3f})"
        elif name == "other chain":
            tail = f"     {found['other far']:3d}/{DEALS}"

        print(f"  {label:39s}" + "".join(f"{value:+8.1f}" for value in found[name]) + tail)

    wide = bodies_of(language, reading, benched=True)
    with_benched = analysed(*codes_of(wide), shape_of(wide), DEALS, draws)
    print(
        "  with benched gallows, other, z chain   "
        + "".join(f"{value:+8.1f}" for value in with_benched["other chain"])
        + f"     {with_benched['other far']:3d}/{DEALS}  ({sum(len(line) for body in wide for line in body)} words)"
    )

    order = orders_by_rank(shape, PLANTS, draws)
    base, names = codes[order], words[order]
    report("CopyLast", copied(base, found["share"], shape, draws), names, found["share"], shape, draws)
    for label, kind, pace in SCHEDULES:
        strength = fitted_strength(codes, shape, kind, pace, own["all"][0, 0], draws)
        report(
            f"SlowSetting {label}", set_under(base, strength, shape, kind, pace, draws), names, strength, shape, draws
        )

    print(flush=True)


def report(
    label: str, texts: numpy.ndarray, names: numpy.ndarray, strength: float, shape: Shape, draws: numpy.random.Generator
) -> None:
    found = [analysed(text, name, shape, PLANT_DRAWS, draws) for text, name in zip(texts, names)]
    middle = numpy.median(numpy.array([score["other chain"] for score in found]), axis=0)
    limit = PLANT_DRAWS // 100
    print(
        f"  planted {label:31s}"
        + "".join(f"{value:+8.1f}" for value in middle)
        + f"     seen (far at most 1 %) in {sum(score['far'] <= limit for score in found)}/{PLANTS}, other words "
        f"{sum(score['other far'] <= limit for score in found)}/{PLANTS}  (strength {strength:.2f})"
    )


def analysed(
    codes: numpy.ndarray, words: numpy.ndarray, shape: Shape, count: int, draws: numpy.random.Generator
) -> dict:
    """
    The z of the counts at every lag against the nulls, the copy share fitted to lag 1 and how many chain texts
    reach the far sum of the text, over all pairs and over the pairs of different words.
    """
    own = same_of(codes[None, :], words[None, :], shape)
    order = orders_inside(shape, count, draws)
    inside = same_of(codes[order], words[order], shape)
    order = orders_by_rank(shape, count, draws)
    rank = same_of(codes[order], words[order], shape)
    share = fitted_share(codes, shape, own["all"][0, 0], draws)
    order = orders_by_rank(shape, count, draws)
    chain = same_of(copied(codes[order], share, shape, draws), words[order], shape)

    def z(name: str, null: dict) -> numpy.ndarray:
        return (own[name][0] - null[name].mean(axis=0)) / null[name].std(axis=0)

    return {
        "inside": z("all", inside),
        "rank": z("all", rank),
        "chain": z("all", chain),
        "again rank": z("again", rank),
        "other rank": z("other", rank),
        "other chain": z("other", chain),
        "far": int((chain["all"][:, 1:].sum(axis=1) >= own["all"][0, 1:].sum()).sum()),
        "other far": int((chain["other"][:, 1:].sum(axis=1) >= own["other"][0, 1:].sum()).sum()),
        "share": share,
    }


class CopyLast:
    """
    The hand writes the gallows it wrote last unless the message says to change it.
    """

    def read(self, body: Body) -> tuple[str, list[bool]]:
        signs = signs_of(body)

        return signs[0], [sign != last for last, sign in pairwise(signs)]

    def write(self, first: str, changes: list[bool]) -> list[str]:
        signs = [first]
        for change in changes:
            signs.append(("t" if signs[-1] == "k" else "k") if change else signs[-1])

        return signs


class SlowSetting:
    """
    A setting `k` or `t` is held under the text and changes with every `pace` lines or words of the paragraph body;
    a gallows follows the setting unless the message says it goes against it.
    """

    def __init__(self, kind: str, pace: int) -> None:
        self.kind = kind
        self.pace = pace

    def settings(self, body: Body) -> list[str]:
        units = [(number if self.kind == "line" else place) for number, line in enumerate(body) for place, _, _ in line]

        return ["kt"[unit // self.pace % 2] for unit in units]

    def read(self, body: Body) -> tuple[Body, list[bool]]:
        return body, [sign != setting for sign, setting in zip(signs_of(body), self.settings(body))]

    def write(self, body: Body, against: list[bool]) -> list[str]:
        return [
            ("t" if setting == "k" else "k") if goes_against else setting
            for setting, goes_against in zip(self.settings(body), against)
        ]


@dataclass
class Shape:
    """
    Where the words with a gallows stand: the body of each, where the bodies start, their sizes, the line and the
    word of each in its body, the cell of the rank deal and the pairs of every lag.
    """

    body: numpy.ndarray
    starts: numpy.ndarray
    sizes: numpy.ndarray
    line: numpy.ndarray
    word: numpy.ndarray
    cells: numpy.ndarray
    first: numpy.ndarray
    upper: dict[int, numpy.ndarray]
    pairs: dict[int, numpy.ndarray]


def shape_of(bodies: list[Body]) -> Shape:
    body = numpy.array([number for number, lines in enumerate(bodies) for line in lines for _ in line])
    line = numpy.array([number for lines in bodies for number, found in enumerate(lines) for _ in found])
    word = numpy.array([place for lines in bodies for found in lines for place, _, _ in found])
    in_line = numpy.array([rank for lines in bodies for found in lines for rank in range(len(found))])
    sizes = numpy.array([sum(len(found) for found in lines) for lines in bodies])
    starts = numpy.concatenate(([0], numpy.cumsum(sizes)[:-1]))
    rank = numpy.arange(len(body)) - starts[body]
    upper = {lag: numpy.flatnonzero(rank + lag < sizes[body]) for lag in LAGS}
    pairs = {lag: numpy.maximum(sizes - lag, 0) for lag in LAGS}
    cells = body * RANKS + numpy.minimum(in_line, RANKS - 1)

    return Shape(body, starts, sizes, line, word, cells, rank == 0, upper, pairs)


def codes_of(bodies: list[Body]) -> tuple[numpy.ndarray, numpy.ndarray]:
    """
    For every word with a gallows whether the gallows is `t`, and a number that is the same for the same word.
    """
    number: dict[str, int] = {}
    codes = [int(sign == "t") for body in bodies for sign in signs_of(body)]
    words = [number.setdefault(word, len(number)) for body in bodies for line in body for _, _, word in line]

    return numpy.array(codes), numpy.array(words)


def signs_of(body: Body) -> list[str]:
    return [sign for line in body for _, sign, _ in line]


def same_of(texts: numpy.ndarray, words: numpy.ndarray, shape: Shape) -> dict[str, numpy.ndarray]:
    """
    For every text and lag: the pairs with the same gallows minus what dealing inside the body expects (`all`),
    the pairs of different words with the same gallows (`other`) and the pairs of the same word (`again`).
    """
    high = numpy.add.reduceat(texts, shape.starts, axis=1)
    low = shape.sizes[None, :] - high
    alike = (high * (high - 1) + low * (low - 1)) / (shape.sizes * (shape.sizes - 1))[None, :]
    out = {name: numpy.empty((len(texts), len(LAGS))) for name in ("all", "other", "again")}
    for at, lag in enumerate(LAGS):
        upper = shape.upper[lag]
        same = texts[:, upper] == texts[:, upper + lag]
        again = words[:, upper] == words[:, upper + lag]
        out["all"][:, at] = same.sum(axis=1) - (alike * shape.pairs[lag][None, :]).sum(axis=1)
        out["other"][:, at] = (same & ~again).sum(axis=1)
        out["again"][:, at] = again.sum(axis=1)

    return out


def orders_inside(shape: Shape, count: int, draws: numpy.random.Generator) -> numpy.ndarray:
    return numpy.argsort(shape.body[None, :] + draws.random((count, len(shape.body))), axis=1)


def orders_by_rank(shape: Shape, count: int, draws: numpy.random.Generator) -> numpy.ndarray:
    """
    For every deal the word that comes to every place: words change places inside their body among the words
    with the same rank in their line.
    """
    order = numpy.argsort(shape.cells[None, :] + draws.random((count, len(shape.cells))), axis=1)
    out = numpy.empty_like(order)
    out[:, numpy.argsort(shape.cells, kind="stable")] = order

    return out


def copied(base: numpy.ndarray, share: float, shape: Shape, draws: numpy.random.Generator) -> numpy.ndarray:
    """
    The texts written again by `CopyLast`: with the share a gallows is the one written before it in the body.
    """
    copy = draws.random(base.shape) < share
    copy[:, shape.first] = False
    kept = numpy.maximum.accumulate(numpy.where(copy, 0, numpy.arange(base.shape[1])[None, :]), axis=1)

    return numpy.take_along_axis(base, kept, axis=1)


def set_under(
    base: numpy.ndarray, strength: float, shape: Shape, kind: str, pace: int, draws: numpy.random.Generator
) -> numpy.ndarray:
    """
    The texts written again by `SlowSetting`, the setting of each body starting at random.
    """
    unit = shape.line if kind == "line" else shape.word
    start = draws.integers(0, 2, size=(len(base), len(shape.sizes)))
    setting = (unit[None, :] // pace + start[:, shape.body]) % 2

    return numpy.where(draws.random(base.shape) < strength, setting, base)


def fitted_share(codes: numpy.ndarray, shape: Shape, target: float, draws: numpy.random.Generator) -> float:
    base = codes[orders_by_rank(shape, FIT_DRAWS, draws)]
    none = same_of(base, base, shape)["all"][:, 0].mean()
    some = same_of(copied(base, 0.2, shape, draws), base, shape)["all"][:, 0].mean()

    return float(numpy.clip(0.2 * (target - none) / (some - none), 0.0, 0.9))


def fitted_strength(
    codes: numpy.ndarray, shape: Shape, kind: str, pace: int, target: float, draws: numpy.random.Generator
) -> float:
    base = codes[orders_by_rank(shape, FIT_DRAWS, draws)]
    none = same_of(base, base, shape)["all"][:, 0].mean()
    some = same_of(set_under(base, 0.4, shape, kind, pace, draws), base, shape)["all"][:, 0].mean()

    return float(numpy.clip(0.4 * numpy.sqrt(max(target - none, 0.0) / (some - none)), 0.0, 1.0))


def bodies_of(language: str, reading: str, benched: bool) -> list[Body]:
    """
    For every paragraph of the language its lines after the first; of a line the words with `k` or `t` as (place
    of the word in the body, gallows, word). Bodies with fewer than two such words are left out.
    """
    if language == "B":
        book = harness.load_b(reading, min_words=1)
        found = [[list(line.words) for line in paragraph] for _, pages in sorted(book.items()) for paragraph in pages]
    else:
        harness.attach_voynich_box()
        from box import sources

        found = []
        for page in sources.pages(reading=reading, kind="P"):
            if page.language == language:
                found.extend(
                    [[word.written for word in line if word.written and word.written.isalpha()] for line in paragraph]
                    for paragraph in page.paragraphs
                )

    out = []
    for paragraph in found:
        body: Body = []
        place = 0
        for words in paragraph[1:]:
            line: Line = []
            for word in words:
                signs = [BENCHED.get(sign, sign) if benched else sign for sign in TOKEN.findall(word)]
                gallows = next((sign for sign in signs if sign in ("k", "t")), None)
                if gallows:
                    line.append((place, gallows, word))

                place += 1

            body.append(line)

        if sum(len(line) for line in body) >= 2:
            out.append(body)

    return out


if __name__ == "__main__":
    main()
