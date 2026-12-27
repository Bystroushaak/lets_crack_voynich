"""
One carried state decides how a gallows and a bench are written together.

Place: f85r1.8 `daiin chckhdy qotchdy opchsd qokchdy otchy`. One line writes the pair (gallows, bench) with the
gallows inside the bench once (`ckh`, right after a bench) and beside it three times (`tch`, `kch`, `tch`, after `o`).
f85r1.2 has `qocthdy`, the same word as `qotchdy` in line 8, written the other way.

Cell: the pair is one thing taken from the wheel (ring 1 `pchchy`, `soefchees`, ring 3 `tchor`, `ofchey`: always the
gallows first). The hand keeps one state of two values. Every written sign switches it on, switches it off or leaves
it. The pair is written with the gallows inside the bench when the state is on. The writer turns neutral words into
the written line, the reader turns the line back and names the pairs the state does not explain.

The effects of the signs are read off the odd leaves of Currier B and tried on the even ones and on the clean pages
in his reading. Null: the two forms dealt again among the pairs of each leaf. Plant: the forms written by this machine
with a hidden table of effects and the same share of mistakes as the manuscript leaves.

Run from the repository root: python3 -B data/results/2026-12-28_lab_bench_state/machine.py --reading zl
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB))

import probes
import harness
import table

PAGES = ("f66r", "f85r1")
PLACE = "f85r1.8"
STANDINGS = ("right after a bench", "bench, then e / o / a", "word start", "word start after o / qo", "elsewhere")
UNIT = re.compile(r"c[ktpf]h|[ktpf]ch|ch|sh|.")
INSIDE = re.compile(r"c([ktpf])h")
BESIDE = re.compile(r"([ktpf])ch")
SET = 1
RESET = 0
KEEP = None
EFFECTS = (KEEP, SET, RESET)
NAMES = {KEEP: "keeps", SET: "on", RESET: "off"}
LINE = "^"
SPACE = "_"
PAIR_INSIDE = "X-in"
PAIR_BESIDE = "X-by"
SEED = 20261228

Line = list[str]
Effects = dict[str, int | None]
Case = tuple[tuple[str, ...], int]
Clean = dict[str, list[tuple[str, Line]]]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--nulls", type=int, default=0)
    parser.add_argument("--plants", type=int, default=0, help="number of planted tables")
    parser.add_argument("--deal", type=int, default=0, help="batch number, changes the dealing")
    args = parser.parse_args()

    leaves = prose_leaves(args.reading)
    odd, even = halves(leaves)
    clean = {page: [(line.locus, words_of(line)) for line in harness.load_clean(page)] for page in PAGES}

    whole = fitted([case for lines in leaves.values() for case in cases_of(lines)])
    check_both_ways(whole, leaves)
    show_place(whole, clean)
    show_halves(odd, even, clean)
    show_ablation(odd, even)
    show_where(leaves, clean)
    if args.nulls:
        show_null(odd, even, args.nulls, args.deal)
    if args.plants:
        show_plant(odd, even, args.plants, args.deal)


def show_place(effects: Effects, clean: Clean) -> None:
    print("Table of effects read off all prose leaves but the clean pages")
    for effect in (SET, RESET, KEEP):
        signs = sorted(sign for sign, value in effects.items() if value is effect)
        print(f"  {NAMES[effect]:5} {' '.join(signs)}")

    print(f"\nPlace {PLACE}, written by the machine from neutral words")
    line = next(words for locus, words in clean["f85r1"] if locus == PLACE)
    neutral = [neutral_of(word) for word in line]
    print(f"  on the page : {' '.join(line)}")
    print(f"  neutral     : {' '.join(neutral)}")
    print(f"  the machine : {' '.join(written(neutral, effects))}")


def show_halves(odd: list[Line], even: list[Line], clean: Clean) -> None:
    print("\nRead off one half of the leaves, tried on the other")
    for name, source, target in (("odd -> even", odd, even), ("even -> odd", even, odd)):
        effects = fitted(cases_of(source))
        print(f"  {name}: {described(cases_of(target), effects)}")

    effects = fitted(cases_of(odd) + cases_of(even))
    for page, lines in clean.items():
        print(f"  all leaves -> {page} in his reading: {described(cases_of([words for _, words in lines]), effects)}")
        for locus, line in lines:
            neutral = [neutral_of(word) for word in line]
            again = written(neutral, effects)
            wrong = [f"{word} (machine {other})" for word, other in zip(line, again) if word != other]
            if wrong:
                print(f"      {locus:9} {'; '.join(wrong)}")


def show_ablation(odd: list[Line], even: list[Line]) -> None:
    print("\nWhat the carried state adds, odd -> even")
    train, test = cases_of(odd), cases_of(even)
    near = fitted(train, signs=(), fixed={LINE: RESET})
    print(f"  no state, always beside: {described(test, near)}")
    for name, reach in (("the sign right before", 1), ("up to the space", None)):
        cut_train = [(shortened(context, reach), form) for context, form in train]
        cut_test = [(shortened(context, reach), form) for context, form in test]
        effects = fitted(cut_train, keep_allowed=reach is None)
        print(f"  {name}: {described(cut_test, effects)}")
    print(f"  across spaces to the line start: {described(test, fitted(train))}")


def show_where(leaves: dict[str, list[Line]], clean: Clean) -> None:
    """
    Every pair by what stands before it in the word and by its gallows: where the form is fixed and where it is free.
    """
    print("\nWhere a pair stands and how it is written (inside / beside)")
    sources = [("B prose without the clean pages", [line for lines in leaves.values() for line in lines])]
    sources += [(f"{page} in his reading", [words for _, words in lines]) for page, lines in clean.items()]
    for name, lines in sources:
        counts: Counter = Counter()
        for (context, form), letter in zip(cases_of(lines), gallows_of(lines)):
            counts[standing(context), letter in "kt", form] += 1
        print(f"  {name}")
        for place in STANDINGS:
            cells = [
                f"{label} {counts[place, kt, 1]:4} / {counts[place, kt, 0]:4}"
                for label, kt in (("k t", True), ("p f", False))
            ]
            print(f"    {place:24} {'    '.join(cells)}")


def standing(context: tuple[str, ...]) -> str:
    benches = ("ch", "sh", PAIR_INSIDE, PAIR_BESIDE)
    if context[0] in benches:
        return STANDINGS[0]
    index = 0
    while context[index] in ("e", "o", "a"):
        index += 1
    if index and context[index] in benches:
        return STANDINGS[1]
    if context[0] in (SPACE, LINE):
        return STANDINGS[2]
    if context[0] == "o" and (context[1] in (SPACE, LINE) or (context[1] == "q" and context[2] in (SPACE, LINE))):
        return STANDINGS[3]
    return STANDINGS[4]


def gallows_of(lines: list[Line]) -> list[str]:
    letters = []
    for line in lines:
        for word in line:
            for unit in UNIT.findall(word):
                if INSIDE.fullmatch(unit):
                    letters.append(unit[1])
                elif BESIDE.fullmatch(unit):
                    letters.append(unit[0])

    return letters


def show_null(odd: list[Line], even: list[Line], draws: int, batch: int) -> None:
    rng = random.Random(SEED + batch)
    train, test = cases_of(odd), cases_of(even)
    real = gain(train, test)
    gains = [gain(dealt(train, rng), dealt(test, rng)) for _ in range(draws)]
    above = sum(value >= real for value in gains)
    print(f"\nNull, forms dealt again among the pairs ({draws} draws, batch {batch})")
    print(
        f"  pairs written right beyond one constant form: text {real}, dealt {mean_sd(gains)}; at least {real} in {above}"
    )


def show_plant(odd: list[Line], even: list[Line], plants: int, batch: int) -> None:
    rng = random.Random(SEED + 1000 + batch)
    train, test = cases_of(odd), cases_of(even)
    truth = fitted(train)
    slips = 1 - right(test, truth) / len(test)
    signs = sorted(sign for sign in truth if sign != LINE)
    print(
        f"\nPlant, the effects of the table dealt among the signs, {slips:.1%} slips, 100 dealings each (batch {batch})"
    )
    for _ in range(plants):
        values = [truth[sign] for sign in signs]
        rng.shuffle(values)
        hidden = dict(zip(signs, values)) | {LINE: RESET}
        planted_train, planted_test = planted(train, hidden, slips, rng), planted(test, hidden, slips, rng)
        real = gain(planted_train, planted_test)
        gains = [gain(dealt(planted_train, rng), dealt(planted_test, rng)) for _ in range(100)]
        inside = sum(form for _, form in planted_test)
        above = sum(value >= real for value in gains)
        print(
            f"  plant with {inside} of {len(planted_test)} inside: gain {real}, dealt {mean_sd(gains)}; at least {real} in {above}"
        )


def gain(train: list[Case], test: list[Case]) -> int:
    """
    Pairs of the test half written right by the table read off the train half, beyond the better constant form.
    """
    beside = beside_count(test)
    return right(test, fitted(train)) - max(beside, len(test) - beside)


def check_both_ways(effects: Effects, leaves: dict[str, list[Line]]) -> None:
    rng = random.Random(SEED)
    lines = [line for lines in leaves.values() for line in lines if line]
    for line in rng.sample(lines, 200):
        neutral = [neutral_of(word) for word in line]
        text = written(neutral, effects)
        assert [neutral_of(word) for word in text] == neutral, (line, text)
        assert written([neutral_of(word) for word in text], effects) == text
    print("Both ways: 200 lines written from neutral words and read back\n")


def written(neutral: Line, effects: Effects) -> Line:
    """
    Write a line of neutral words (every pair as gallows then bench): the state decides the form of each pair.
    """
    state = effects[LINE]
    line = []
    for index, word in enumerate(neutral):
        if index:
            state = moved(state, effects.get(SPACE))
        out = []
        for unit in UNIT.findall(word):
            if BESIDE.fullmatch(unit):
                unit = f"c{unit[0]}h" if state == SET else unit
            state = moved(state, effects.get(kind_of(unit)))
            out.append(unit)
        line.append("".join(out))

    return line


def neutral_of(word: str) -> str:
    return INSIDE.sub(r"\1ch", word)


def moved(state: int, effect: int | None) -> int:
    return state if effect is KEEP else effect


def kind_of(unit: str) -> str:
    if INSIDE.fullmatch(unit):
        return PAIR_INSIDE
    if BESIDE.fullmatch(unit):
        return PAIR_BESIDE
    return unit


def cases_of(lines: list[Line]) -> list[Case]:
    """
    Every pair of the lines with the signs before it, nearest first, back to the line start, and its form.
    """
    cases = []
    for line in lines:
        before: list[str] = [LINE]
        for index, word in enumerate(line):
            if index:
                before.append(SPACE)
            for unit in UNIT.findall(word):
                kind = kind_of(unit)
                if kind in (PAIR_INSIDE, PAIR_BESIDE):
                    cases.append((tuple(reversed(before)), int(kind == PAIR_INSIDE)))
                before.append(kind)

    return cases


def shortened(context: tuple[str, ...], reach: int | None) -> tuple[str, ...]:
    if reach is not None:
        return context[:reach] + (LINE,)
    cut = context.index(SPACE) if SPACE in context else len(context) - 1
    return context[:cut] + (LINE,)


def fitted(
    cases: list[Case],
    signs: tuple[str, ...] | None = None,
    fixed: Effects | None = None,
    keep_allowed: bool = True,
) -> Effects:
    """
    The table of effects that writes the most pairs right; one sign changed at a time until nothing improves.
    """
    counts = Counter(cases)
    if signs is None:
        signs = tuple(sorted({sign for context, _ in counts for sign in context} - {LINE}))
    effects: Effects = {sign: RESET for sign in signs}
    effects[LINE] = RESET
    effects.update(fixed or {})
    options = EFFECTS if keep_allowed else (SET, RESET)
    best = right_counted(counts, effects)
    improved = True
    while improved:
        improved = False
        for sign in signs + (LINE,):
            for option in options if sign != LINE else (SET, RESET):
                if option is effects[sign]:
                    continue
                trial = dict(effects)
                trial[sign] = option
                score = right_counted(counts, trial)
                if score > best:
                    best, effects, improved = score, trial, True

    return effects


def right(cases: list[Case], effects: Effects) -> int:
    return right_counted(Counter(cases), effects)


def right_counted(counts: Counter, effects: Effects) -> int:
    return sum(count for (context, form), count in counts.items() if state_at(context, effects) == form)


def state_at(context: tuple[str, ...], effects: Effects) -> int:
    for sign in context:
        effect = effects.get(sign)
        if effect is not KEEP:
            return effect

    return RESET


def beside_count(cases: list[Case]) -> int:
    return sum(1 for _, form in cases if not form)


def described(cases: list[Case], effects: Effects) -> str:
    inside = [case for case in cases if case[1]]
    beside = [case for case in cases if not case[1]]
    hit = sum(state_at(context, effects) for context, _ in inside)
    false = sum(state_at(context, effects) for context, _ in beside)
    total = hit + len(beside) - false
    return (
        f"{total} of {len(cases)} pairs right ({total / len(cases):.1%}; always beside {len(beside)}); "
        f"inside {hit} of {len(inside)}, beside written inside {false} of {len(beside)}"
    )


def dealt(cases: list[Case], rng: random.Random) -> list[Case]:
    forms = [form for _, form in cases]
    rng.shuffle(forms)
    return [(context, form) for (context, _), form in zip(cases, forms)]


def planted(cases: list[Case], hidden: Effects, slips: float, rng: random.Random) -> list[Case]:
    out = []
    for context, _ in cases:
        form = state_at(context, hidden)
        out.append((context, 1 - form if rng.random() < slips else form))

    return out


def mean_sd(values: list[int]) -> str:
    spread = statistics.pstdev(values) if len(values) > 1 else 0.0
    return f"{statistics.mean(values):.1f} +- {spread:.1f}"


def halves(leaves: dict[str, list[Line]]) -> tuple[list[Line], list[Line]]:
    odd, even = [], []
    for index, folio in enumerate(sorted(leaves)):
        (even if index % 2 else odd).extend(leaves[folio])

    return odd, even


def prose_leaves(reading: str) -> dict[str, list[Line]]:
    leaves = {}
    for folio, paragraphs in probes._as_folio_dict(harness.load_b(reading)).items():
        if folio in PAGES:
            continue
        leaves[folio] = [list(line) for lines in paragraphs for line in lines]

    return leaves


def words_of(line: harness.CleanLine) -> Line:
    return table.readings_of(line.raw_text)[0]


if __name__ == "__main__":
    main()
