"""
Does the mark `q` count the words around it?

Anchor: f85r1.19 `okchy okchdy otchedy dam lam`, a line of five words that stands alone, flush right. Three of
its words begin with `o`, none with `qo`. Known: `q` thins out three words before a paragraph end (I687), after a
break in writing (line start E13, drawing I663) and an isolated label has almost none (D9).

Machine: a word that begins with `o` gets `q` in front with the chance

    base (the same word, the end of the word before it, the page)
    x start factor (first or second word after the hand started again: paragraph, line, drawing)
    x end factor (one to six words left to the end of the paragraph).

The reader takes `q` away. Both factors are measured only where the other side is far: the start factor on words
with seven or more words left, the end factor on the third and later words of lines that are not the first line.

Test outside the sample: words near both sides at once (short last lines, one-line paragraphs), lines that stand
alone and labels. Five rules predict how many of them carry `q`: nothing counts, only the end, only the start,
the smaller of the two, the product. A sixth rule, the sum (two sources of the mark, one from the words before
and one from the words after, each lost on its own side), was formed only after the product fell on the labels.

Check: the text is marked again by each rule with the measured factors, the factors are measured again and every
rule is judged; a rule must fit its own text and reject the others where the test has power.

Run from the repository root:
    python3 -B data/results/2026-12-27_lab_q_counts_neighbours/machine.py --reading zl --language B
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import functools
from pathlib import Path
from collections import Counter
from dataclasses import replace
from dataclasses import dataclass

import numpy

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB))

import harness

MARK = "q"
OPEN = "o"
ANCHOR = "f85r1.19"
FLUSH = ("Pr", "Pc", "Pt")
ENDS = "ynrlmsod"
CORE = re.compile(r"c[ktpf]h|[cs]h|[ktpf]")
FAR = 7
MIN_POOL = 20
MIN_SAMPLE = 20
PAGE_WEIGHT = 20
CEILING = 0.98
CHECKS = 20
FITS = 0.025
NOTHING = "nothing counts"
PRODUCT = "the product"
SUM = "the sum"
RULES = (NOTHING, "only the end", "only the start", "the smaller", PRODUCT, SUM)
USES_START = RULES[2:]
ROUNDS = 4
ANY = ("any",)
AXES = ("drawing", "line", "paragraph")
LABEL_GROUPS = {"f66r": "column of f66r", "fRos": "labels of the map"}
OTHER_LABELS = "labels by figures"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--language", default="B", choices=("A", "B"))
    args = parser.parse_args()
    rng = random.Random(2026_12_27)

    spots = load_spots(args.reading, args.language)
    print(
        f"Reading {args.reading}, Currier {args.language}: {len(spots)} words, {sum(s.eligible for s in spots)} begin with o or qo"
    )
    check_both_ways(spots, rng)
    model = fitted(spots)
    show_factors(model, spots)
    show_other_half(spots)
    show_rules(model, spots)
    show_marked_labels(model, spots)
    show_lines_alone(spots)
    show_anchor(model, spots)
    check_the_test(model, spots, rng)


def check_both_ways(spots: list[Spot], rng: random.Random) -> None:
    """
    The manuscript itself must be one writing of the machine, and the reader must give the plain words back.
    """
    writer = RunningMark(MARK)
    plain = [spot.plain for spot in spots]
    written = writer.write(plain, [float(spot.marked) for spot in spots], rng)
    assert written == [spot.word for spot in spots]
    assert writer.read(written) == plain
    odd = sum(spot.word.startswith(MARK) and not spot.marked for spot in spots)
    print(
        f"Both ways: {len(spots)} words written and read back; {odd} words with q before another sign stay as they are"
    )


def show_factors(model: Model, spots: list[Spot]) -> None:
    reference = [spot for spot in spots if is_reference(spot)]
    seen, expected = seen_and_expected(model, reference, NOTHING)
    print(f"\nBase: {len(reference)} words far from both sides, {seen} with q, the base expects {expected:.0f}")
    print("\nStart factor (seven or more words left)        words   with q   base expects   factor")
    for key in sorted(model.starts):
        chosen = [
            spot for spot in spots if spot.kind == "text" and spot.eligible and spot.start == key and spot.left >= FAR
        ]
        print_factor(f"{ordinal(key[1])} word after a {key[0]} start", model, chosen, model.starts[key])

    print("\nEnd factor (third or later word of a line)      words   with q   base expects   factor")
    for left in sorted(model.ends):
        chosen = [spot for spot in spots if in_the_middle(spot) and spot.left == left]
        print_factor(f"{left} left to the paragraph end", model, chosen, model.ends[left])


def show_other_half(spots: list[Spot]) -> None:
    """
    Factors measured on every second page must predict the same places on the other pages.
    """
    names = sorted({spot.page for spot in spots})
    first = set(names[::2])
    model = fitted([spot for spot in spots if spot.page in first])
    others = [spot for spot in spots if spot.page not in first and spot.kind == "text" and spot.eligible]
    print(
        "\nThe other half of the pages (factors from every second page)   words   with q   expected   chance of so few / so many"
    )
    rows = [
        (f"{left} left to the paragraph end", [s for s in others if in_the_middle(s) and s.left == left])
        for left in (1, 2, 3)
    ]
    rows += [
        (f"first word after a {axis} start", [s for s in others if s.start == (axis, 1) and s.left >= FAR])
        for axis in AXES
    ]
    for name, chosen in rows:
        print_judged(name, model, chosen, PRODUCT)


def show_rules(model: Model, spots: list[Spot]) -> None:
    print("\nOutside the sample: which rule predicts how many words carry q")
    for name, chosen in test_sets(spots).items():
        if len(chosen) < MIN_SAMPLE:
            print(f"\n{name}: {len(chosen)} words that begin with o or qo, too few")
            continue

        print(f"\n{name}: {len(chosen)} words begin with o or qo, {sum(s.marked for s in chosen)} of them with q")
        print("  rule                                   expected   chance of so few / so many")
        axes = AXES if chosen[0].kind == "label" else AXES[:1]
        for rule in RULES:
            for axis in axes if rule in USES_START else axes[:1]:
                note = f" (label start as a {axis} start)" if chosen[0].kind == "label" and rule in USES_START else ""
                print_judged(f"  {rule}{note}", model, chosen, rule, axis, counts=False)


def show_marked_labels(model: Model, spots: list[Spot]) -> None:
    marked = [spot for spot in spots if spot.kind == "label" and spot.marked]
    print(f"\nLabels that carry q ({len(marked)}):")
    for spot in marked:
        print(
            f"  {spot.locus:<12} {spot.word:<12} {ordinal(spot.since)} of {spot.since + spot.left - 1} words, {spot.group}"
        )


def show_lines_alone(spots: list[Spot]) -> None:
    lines: dict[str, list[str]] = {}
    for spot in spots:
        if spot.kind == "alone":
            lines.setdefault(spot.locus, []).append(spot.word)

    print(f"\nLines that stand alone ({len(lines)}):")
    for locus, words in lines.items():
        print(f"  {locus:<12} {' '.join(words)}")


def show_anchor(model: Model, spots: list[Spot]) -> None:
    line = [spot for spot in spots if spot.locus == ANCHOR]
    print(f"\nAnchor {ANCHOR} ({line[0].kind if line else 'not in this reading'}):")
    for spot in line:
        chance = model.chance(spot, PRODUCT) if spot.eligible else 0.0
        base = model.chance(spot, NOTHING) if spot.eligible else 0.0
        print(
            f"  {spot.word:<10} {spot.since} from the start, {spot.left} left; chance of q {100 * chance:4.1f} % (base {100 * base:4.1f} %)"
        )


def check_the_test(model: Model, spots: list[Spot], rng: random.Random) -> None:
    """
    Texts marked again by each rule: how often each rule is judged to fit, in a hundred.
    """
    names = list(test_sets(spots))
    fits = {name: Counter() for name in names}
    fewer = {name: Counter() for name in names}
    real = {name: sum(spot.marked for spot in chosen) for name, chosen in test_sets(spots).items()}
    for rule in RULES:
        for _ in range(CHECKS):
            planted = marked_again(spots, model, rule, rng)
            again = fitted(planted)
            for name, chosen in test_sets(planted).items():
                if len(chosen) < MIN_SAMPLE:
                    continue

                marked = sum(spot.marked for spot in chosen)
                fewer[name][rule] += marked <= real[name]
                for judged in RULES:
                    low, high = tails([again.chance(spot, judged) for spot in chosen], marked)
                    fits[name][rule, judged] += min(low, high) >= FITS

    print(
        f"\nCheck of the test ({CHECKS} texts marked again by each rule): share of texts in which the judged rule fits, %"
    )
    for name in names:
        if not fits[name]:
            continue

        print(f"\n{name}\n  written by \\ judged   " + "".join(f"{rule:>16}" for rule in RULES))
        for rule in RULES:
            print(f"  {rule:<22}" + "".join(f"{100 * fits[name][rule, judged] / CHECKS:>16.0f}" for judged in RULES))

        few = ", ".join(f"{rule} {fewer[name][rule]}" for rule in RULES)
        print(f"  texts of {CHECKS} with as few marked words as the manuscript ({real[name]}): {few}")


def print_factor(name: str, model: Model, chosen: list[Spot], factor: float) -> None:
    seen, expected = seen_and_expected(model, chosen, NOTHING)
    print(f"  {name:<44}{len(chosen):>6}{seen:>9}{expected:>15.1f}{factor:>9.2f}")


def print_judged(
    name: str, model: Model, chosen: list[Spot], rule: str, axis: str = AXES[0], counts: bool = True
) -> None:
    if len(chosen) < MIN_SAMPLE:
        print(f"  {name:<62} too few ({len(chosen)})")
        return

    chances = [model.chance(spot, rule, axis) for spot in chosen]
    seen = sum(spot.marked for spot in chosen)
    low, high = tails(chances, seen)
    front = f"  {name:<62}{len(chosen):>6}{seen:>9}" if counts else f"{name:<41}"
    print(f"{front}{sum(chances):>11.1f}{low:>12.3f} / {high:.3f}")


def test_sets(spots: list[Spot]) -> dict[str, list[Spot]]:
    """
    Places that no factor was measured on.
    """
    eligible = [spot for spot in spots if spot.eligible]
    sets = {
        "Text near both sides": [s for s in eligible if s.kind == "text" and s.start is not None and s.left < FAR],
        "Lines that stand alone": [s for s in eligible if s.kind == "alone"],
    }
    for group in (*LABEL_GROUPS.values(), OTHER_LABELS):
        sets[group.capitalize()] = [s for s in eligible if s.kind == "label" and s.group == group]

    return sets


def marked_again(spots: list[Spot], model: Model, rule: str, rng: random.Random) -> list[Spot]:
    writer = RunningMark(MARK)
    chances = [model.chance(spot, rule) if spot.eligible else 0.0 for spot in spots]
    written = writer.write([spot.plain if spot.eligible else spot.word for spot in spots], chances, rng)
    return [replace(spot, word=word) for spot, word in zip(spots, written)]


def fitted(spots: list[Spot]) -> Model:
    """
    Base from the words far from both sides, then each factor where the other side is far.
    """
    base = Base([spot for spot in spots if is_reference(spot)])
    model = Model(base, {}, {})
    text = [spot for spot in spots if spot.kind == "text" and spot.eligible]
    starts = {}
    for key in sorted({spot.start for spot in text if spot.start is not None}):
        chosen = [spot for spot in text if spot.start == key and spot.left >= FAR]
        if len(chosen) >= MIN_SAMPLE:
            starts[key] = ratio(model, chosen)

    ends = {}
    for left in range(1, FAR):
        chosen = [spot for spot in text if in_the_middle(spot) and spot.left == left]
        if len(chosen) >= MIN_SAMPLE:
            ends[left] = ratio(model, chosen)

    return Model(base, starts, ends)


def ratio(model: Model, chosen: list[Spot]) -> float:
    seen, expected = seen_and_expected(model, chosen, NOTHING)
    return seen / expected


def seen_and_expected(model: Model, chosen: list[Spot], rule: str) -> tuple[int, float]:
    return sum(spot.marked for spot in chosen), sum(model.chance(spot, rule) for spot in chosen)


def tails(chances: list[float], seen: int) -> tuple[float, float]:
    """
    Exact chance of that few or fewer and of that many or more, when every word is marked with its own chance.
    """
    spread = numpy.zeros(len(chances) + 1)
    spread[0] = 1.0
    for chance in chances:
        moved = spread * chance
        spread = spread * (1 - chance)
        spread[1:] += moved[:-1]

    return float(spread[: seen + 1].sum()), float(spread[seen:].sum())


def is_reference(spot: Spot) -> bool:
    return in_the_middle(spot) and spot.left >= FAR


def in_the_middle(spot: Spot) -> bool:
    return spot.kind == "text" and spot.eligible and spot.start is None


def load_spots(reading: str, language: str) -> list[Spot]:
    harness.attach_voynich_box()
    from box import sources

    spots = []
    for page in sources.pages(reading=reading, kind="P"):
        if page.language == language:
            spots.extend(text_spots(page))

    for page in sources.pages(reading=reading, kind="L"):
        if page.language == language:
            spots.extend(label_spots(page))

    return spots


def text_spots(page) -> list[Spot]:
    spots = []
    for paragraph in page.paragraphs:
        lines = [[word for word in line if is_word(word)] for line in paragraph]
        for alone, unit in units_of([line for line in lines if line]):
            total = sum(len(line) for line in unit)
            passed = 0
            for number, line in enumerate(unit):
                for piece_number, piece in enumerate(pieces_of(line)):
                    for index, word in enumerate(piece):
                        start = start_of(number == 0 and not alone, piece_number, index + 1)
                        before = piece[index - 1].written if index else ""
                        kind = "alone" if alone else "text"
                        spots.append(
                            Spot(
                                word.written, before, page.name, kind, start, index + 1, total - passed, word.locus, ""
                            )
                        )
                        passed += 1

    return spots


def label_spots(page) -> list[Spot]:
    group = LABEL_GROUPS.get(page.name, OTHER_LABELS)
    spots = []
    for paragraph in page.paragraphs:
        for line in paragraph:
            words = [word for word in line if is_word(word)]
            for index, word in enumerate(words):
                start = ("label", index + 1) if index < 2 else None
                before = words[index - 1].written if index else ""
                spots.append(
                    Spot(
                        word.written,
                        before,
                        page.name,
                        "label",
                        start,
                        index + 1,
                        len(words) - index,
                        word.locus,
                        group,
                    )
                )

    return spots


def units_of(lines: list[list]) -> list[tuple[bool, list[list]]]:
    """
    A line that stands alone (flush right, centred, a title) is a unit of its own and ends the unit before it.
    """
    units = []
    running: list[list] = []
    for line in lines:
        if line[0].locus_type not in FLUSH:
            running.append(line)
            continue

        if running:
            units.append((False, running))
            running = []

        units.append((True, [line]))

    if running:
        units.append((False, running))

    return units


def pieces_of(line: list) -> list[list]:
    pieces: list[list] = []
    for word in line:
        if pieces and pieces[-1][-1].part == word.part:
            pieces[-1].append(word)
        else:
            pieces.append([word])

    return pieces


def start_of(first_line: bool, piece_number: int, since: int) -> tuple[str, int] | None:
    """
    Which start of writing a word is near: the whole first line belongs to the paragraph start.
    """
    if first_line:
        return ("paragraph", min(since, 3))

    if since > 2:
        return None

    return ("drawing" if piece_number else "line", since)


def keys_of(spot: Spot) -> tuple[tuple, ...]:
    return keys_for(spot.plain, end_of(spot.before))


@functools.cache
def keys_for(plain: str, end: str) -> tuple[tuple, ...]:
    found = CORE.search(plain)
    core = found.group() if found else ""
    last = plain[-1]
    if not end:
        return (("word", plain), ("core", core, last), ("core", core), ANY)

    return (
        ("word", plain, end),
        ("word", plain),
        ("core", core, last, end),
        ("core", core, last),
        ("core", core),
        ANY,
    )


def end_of(before: str) -> str:
    if not before:
        return ""

    return before[-1] if before[-1] in ENDS else "other"


def is_word(word) -> bool:
    return bool(word.written) and word.written.isalpha()


def ordinal(number: int) -> str:
    return {1: "first", 2: "second", 3: "third or later"}.get(number, f"{number}th")


class Base:
    """
    Chance of the mark far from both sides: the rate of the pool of the word times the factor of the page, fitted
    in turns so that neither is counted twice. Every word is in one pool only: the same word after the same end if
    there are enough of them, else the same word, else the words left over with the same core, last sign and end,
    and so on. A rare word is thus judged by rare words. A word with no word before it is judged by pools made
    over all ends. The average page has the factor one, which is also what a page without words far from both
    sides gets.
    """

    def __init__(self, reference: list[Spot]) -> None:
        self.pools, members = pooled(reference)
        self.rates: dict[tuple, float] = {}
        self.of_page: dict[str, float] = {}
        for _ in range(ROUNDS):
            self.rates = rates_of(members, self.of_page)
            seen: Counter = Counter()
            expected: Counter = Counter()
            for spot, key in members:
                seen[spot.page] += spot.marked
                expected[spot.page] += self.rates[key]

            mean = sum(seen.values()) / sum(expected.values())
            raw = {page: (seen[page] + PAGE_WEIGHT * mean) / (expected[page] + PAGE_WEIGHT) for page in expected}
            scale = sum(expected[page] * raw[page] for page in raw) / sum(expected.values())
            self.of_page = {page: factor / scale for page, factor in raw.items()}

        self.bare_pools, bare = pooled([replace(spot, before="") for spot in reference])
        self.bare_rates = rates_of(bare, self.of_page)

    def chance(self, spot: Spot) -> float:
        pools, rates = (self.pools, self.rates) if spot.before else (self.bare_pools, self.bare_rates)
        key = next(key for key in keys_of(spot) if key in pools)
        return min(CEILING, rates[key] * self.of_page.get(spot.page, 1.0))


def pooled(spots: list[Spot]) -> tuple[set[tuple], list[tuple[Spot, tuple]]]:
    """
    Every word into the first pool of its chain that has enough words left for it.
    """
    pools: set[tuple] = {ANY}
    members = []
    rest = spots
    for level in range(len(keys_of(spots[0]))):
        counts = Counter(keys_of(spot)[level] for spot in rest)
        pools |= {key for key, count in counts.items() if count >= MIN_POOL}
        members += [(spot, keys_of(spot)[level]) for spot in rest if keys_of(spot)[level] in pools]
        rest = [spot for spot in rest if keys_of(spot)[level] not in pools]

    return pools, members


def rates_of(members: list[tuple[Spot, tuple]], of_page: dict[str, float]) -> dict[tuple, float]:
    marks: Counter = Counter()
    weights: Counter = Counter()
    for spot, key in members:
        marks[key] += spot.marked
        weights[key] += of_page.get(spot.page, 1.0)

    return {key: marks[key] / weights[key] for key in weights}


@dataclass(frozen=True)
class Model:
    base: Base
    starts: dict[tuple[str, int], float]
    ends: dict[int, float]

    def chance(self, spot: Spot, rule: str, axis: str = AXES[0]) -> float:
        key = spot.start
        if key is not None and key[0] == "label":
            key = (axis, key[1])

        start = self.starts.get(key, 1.0)
        end = self.ends.get(spot.left, 1.0)
        factor = {
            NOTHING: 1.0,
            "only the end": end,
            "only the start": start,
            "the smaller": min(start, end),
            PRODUCT: start * end,
            SUM: max(0.0, start + end - 1),
        }[rule]
        return min(CEILING, self.base.chance(spot) * factor)


@dataclass(frozen=True)
class RunningMark:
    mark: str

    def write(self, plain: list[str], chances: list[float], rng: random.Random) -> list[str]:
        return [self.mark + word if rng.random() < chance else word for word, chance in zip(plain, chances)]

    def read(self, written: list[str]) -> list[str]:
        return [word[len(self.mark) :] if word.startswith(self.mark + OPEN) else word for word in written]


@dataclass(frozen=True)
class Spot:
    word: str
    before: str
    page: str
    kind: str
    start: tuple[str, int] | None
    since: int
    left: int
    locus: str
    group: str

    @property
    def marked(self) -> bool:
        return self.word.startswith(MARK + OPEN)

    @property
    def plain(self) -> str:
        return self.word[len(MARK) :] if self.marked else self.word

    @property
    def eligible(self) -> bool:
        return self.plain.startswith(OPEN)


if __name__ == "__main__":
    main()
