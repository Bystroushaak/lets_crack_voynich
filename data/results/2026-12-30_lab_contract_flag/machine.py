"""
One flag writes both things the wheel does not hold: a gallows inside a bench and a single `i`.

Place: f85r1.12 `tdain okeody lchdy lkor oeeseary dar shedaiin oto daiin`. One line writes the same piece once with
one `i` and twice with two. The wheel has `i` only as a pair (eight items, `daiin`, `aiin`, `daiir` ...) and a gallows
only beside a bench (`tchor`, `pchchy` ...), never inside it. Astra's bound I539 names exactly these two things as
what a table of wheel pieces cannot write.

Cell: both are the same act of the hand, two neighbouring units drawn as one (`t` + `ch` -> `cth`, `ii` -> `i`), and
one flag says when. The writer takes neutral words (wheel forms: gallows beside the bench, double `i`) and a flag for
each word, line or leaf, and contracts everything the flag covers. The reader gives the neutral words and the flag
back and breaks where two things under one flag disagree. Pairs right after a bench are left alone, the forced cell
`gallows-into-bench-after-bench` already writes them.

Null: the two forms dealt again among the things of one kind inside the leaf (for the leaf scope: over all leaves).
Plant: the same writer with a hidden flag for each word or line and half of the things disobeying it.

Run from the repository root: python3 -B data/results/2026-12-30_lab_contract_flag/machine.py --reading zl --nulls 200
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import statistics
import importlib.util
from pathlib import Path
from collections import Counter
from collections import defaultdict

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB))

import harness

BENCH_STATE = LAB.parent / "2026-12-28_lab_bench_state/machine.py"
PLACE = "f85r1.12"
UNIT = re.compile(r"c[ktpf]h|[ktpf]ch|ch|sh|i+|.")
PAIR = re.compile(r"c[ktpf]h|[ktpf]ch")
BENCHES = ("ch", "sh")
GALLOWS_KT = "k t + bench"
GALLOWS_PF = "p f + bench"
GALLOWS = (GALLOWS_KT, GALLOWS_PF)
STROKE_N = "i before n"
STROKE_R = "i before r"
KINDS = (GALLOWS_KT, GALLOWS_PF, STROKE_N, STROKE_R)
PAIRINGS = (
    (GALLOWS_KT, STROKE_N),
    (GALLOWS_KT, STROKE_R),
    (GALLOWS_PF, STROKE_N),
    (STROKE_N, STROKE_R),
    (GALLOWS_KT, GALLOWS_KT),
    (GALLOWS_PF, GALLOWS_PF),
    (GALLOWS_KT, GALLOWS_PF),
    (STROKE_N, STROKE_N),
    (STROKE_R, STROKE_R),
)
SCOPES = ("word", "line", "leaf")
SEED = 20261230
SLIPS = 0.5

Line = list[str]
Thing = tuple[tuple, str, bool]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--nulls", type=int, default=0)
    parser.add_argument("--plants", type=int, default=0, help="number of planted flags per scope")
    args = parser.parse_args()

    bench = bench_state()
    leaves = bench.prose_leaves(args.reading)
    clean = {page: [(line.locus, bench.words_of(line)) for line in harness.load_clean(page)] for page in bench.PAGES}

    check_both_ways(leaves)
    show_place(clean)
    show_clean(clean)
    things = things_of(leaves)
    show_shares(things)
    if args.nulls:
        show_null(things, args.nulls)
    if args.plants:
        show_plant(things, args.nulls or 100, args.plants)


def bench_state():
    spec = importlib.util.spec_from_file_location("bench_state", BENCH_STATE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    return module


def check_both_ways(leaves: dict[str, list[Line]]) -> None:
    words = [word for lines in leaves.values() for line in lines for word in line]
    broken = [word for word in words if read(word)[1] == "mixed"]
    for word in words:
        neutral, flag = read(word)
        if flag != "mixed":
            assert written(neutral, bool(flag)) == word, (word, neutral, flag)

    print(f"both ways: {len(words) - len(broken)} of {len(words)} words written from the neutral form and read back")
    print(f"  the reader with one flag per word breaks on {len(broken)}: {' '.join(sorted(set(broken))[:14])}")


def show_place(clean: dict[str, list[tuple[str, Line]]]) -> None:
    line = next(words for page in clean.values() for locus, words in page if locus == PLACE)
    print(f"\n{PLACE}: {' '.join(line)}")
    for word in line:
        for kind, contracted in features_of(word):
            print(f"  {word:12} {kind:11} {'contracted' if contracted else 'as on the wheel'}")

    forms = {contracted for word in line for _, contracted in features_of(word)}
    print(f"  one flag for the line: {'holds' if len(forms) < 2 else 'broken, the line writes both forms'}")


def show_clean(clean: dict[str, list[tuple[str, Line]]]) -> None:
    print("\nclean pages, every line and word that holds a free gallows pair and an `i`:")
    for page, lines in clean.items():
        tally = Counter()
        for locus, words in lines:
            kinds = defaultdict(set)
            for word in words:
                for kind, contracted in features_of(word):
                    kinds[kind in GALLOWS].add(contracted)
                both = {kind in GALLOWS for kind, _ in features_of(word)}
                if len(both) == 2:
                    print(f"  word {locus} {word}")

            if len(kinds) == 2:
                agree = len(kinds[True]) == 1 and kinds[True] == kinds[False]
                tally["agree" if agree else "differ"] += 1

        print(f"  {page}: lines with both kinds {sum(tally.values())}, all in one form {tally['agree']}")


def show_shares(things: list[Thing]) -> None:
    print("\nshare written contracted (B prose without the clean pages):")
    for kind in KINDS:
        forms = [contracted for _, name, contracted in things if name == kind]
        print(f"  {kind:11} {sum(forms)} of {len(forms)}")


def show_null(things: list[Thing], draws: int) -> None:
    rng = random.Random(SEED)
    print(f"\nagreeing pairs of things under one flag, text against {draws} dealings:")
    for scope in SCOPES:
        text = agreement(things, scope)
        dealt_counts = [agreement(dealt(things, scope, rng), scope) for _ in range(draws)]
        for pairing in PAIRINGS:
            agree, total = text[pairing]
            if not total:
                continue

            values = [counts[pairing][0] for counts in dealt_counts]
            above = sum(value >= agree for value in values)
            print(
                f"  {scope:5} {pairing[0]:11} x {pairing[1]:11} {agree:7} of {total:7}"
                f"   dealt {statistics.mean(values):9.1f} +- {statistics.pstdev(values):6.1f}   {above} of {draws} reach it"
            )


def show_plant(things: list[Thing], draws: int, plants: int) -> None:
    rng = random.Random(SEED + 1)
    print(f"\nplant, a hidden flag with {SLIPS:.0%} of the things disobeying, each against {draws} own dealings:")
    for scope in ("word", "line"):
        for number in range(plants):
            plant = planted(things, scope, rng)
            text = agreement(plant, scope)
            dealt_counts = [agreement(dealt(plant, scope, rng), scope) for _ in range(draws)]
            for pairing in ((GALLOWS_KT, STROKE_N), (GALLOWS_KT, STROKE_R)):
                agree, total = text[pairing]
                values = [counts[pairing][0] for counts in dealt_counts]
                above = sum(value >= agree for value in values)
                print(
                    f"  {scope:5} plant {number} {pairing[1]:11} {agree:6} of {total:6}"
                    f"   dealt {statistics.mean(values):8.1f}   {above} of {draws} reach it"
                )


def written(neutral: str, flag: bool) -> str:
    return "".join(turned(neutral, flag))


def read(word: str) -> tuple[str, bool | None | str]:
    forms = {contracted for _, contracted in features_of(word)}
    if len(forms) == 2:
        return word, "mixed"

    flag = forms.pop() if forms else None
    return "".join(turned(word, False)), flag


def turned(word: str, contract: bool) -> list[str]:
    units = UNIT.findall(word)
    out = []
    for index, unit in enumerate(units):
        before = units[index - 1] if index else ""
        after = units[index + 1] if index + 1 < len(units) else ""
        if PAIR.fullmatch(unit) and not is_bench(before):
            gallows = unit.strip("ch")
            unit = f"c{gallows}h" if contract else f"{gallows}ch"
        elif unit in ("i", "ii") and after in ("n", "r"):
            unit = "i" if contract else "ii"

        out.append(unit)

    return out


def features_of(word: str) -> list[tuple[str, bool]]:
    units = UNIT.findall(word)
    found = []
    for index, unit in enumerate(units):
        before = units[index - 1] if index else ""
        after = units[index + 1] if index + 1 < len(units) else ""
        if PAIR.fullmatch(unit) and not is_bench(before):
            kind = GALLOWS_KT if unit.strip("ch") in "kt" else GALLOWS_PF
            found.append((kind, unit.startswith("c")))
        elif unit in ("i", "ii") and after in ("n", "r"):
            found.append((STROKE_N if after == "n" else STROKE_R, unit == "i"))

    return found


def is_bench(unit: str) -> bool:
    return unit in BENCHES or bool(PAIR.fullmatch(unit))


def things_of(leaves: dict[str, list[Line]]) -> list[Thing]:
    things = []
    for folio, lines in leaves.items():
        for row, line in enumerate(lines):
            for column, word in enumerate(line):
                for kind, contracted in features_of(word):
                    things.append(((folio, row, column), kind, contracted))

    return things


def agreement(things: list[Thing], scope: str) -> dict[tuple[str, str], tuple[int, int]]:
    depth = SCOPES.index(scope)
    units = defaultdict(Counter)
    for where, kind, contracted in things:
        units[where[: 3 - depth]][kind, contracted] += 1

    sums = {pairing: [0, 0] for pairing in PAIRINGS}
    for counts in units.values():
        for first, second in PAIRINGS:
            on_first, off_first = counts[first, True], counts[first, False]
            on_second, off_second = counts[second, True], counts[second, False]
            if first == second:
                size = on_first + off_first
                agree = on_first * (on_first - 1) // 2 + off_first * (off_first - 1) // 2
                total = size * (size - 1) // 2
            else:
                agree = on_first * on_second + off_first * off_second
                total = (on_first + off_first) * (on_second + off_second)

            sums[first, second][0] += agree
            sums[first, second][1] += total

    return {pairing: (agree, total) for pairing, (agree, total) in sums.items()}


def dealt(things: list[Thing], scope: str, rng: random.Random) -> list[Thing]:
    pools = defaultdict(list)
    for where, kind, contracted in things:
        pools[pool_of(where, kind, scope)].append(contracted)

    for forms in pools.values():
        rng.shuffle(forms)

    return [(where, kind, pools[pool_of(where, kind, scope)].pop()) for where, kind, _ in things]


def pool_of(where: tuple, kind: str, scope: str) -> tuple:
    return (kind,) if scope == "leaf" else (kind, where[0])


def planted(things: list[Thing], scope: str, rng: random.Random) -> list[Thing]:
    depth = SCOPES.index(scope)
    rates = {}
    for kind in KINDS:
        forms = [contracted for _, name, contracted in things if name == kind]
        rates[kind] = sum(forms) / len(forms)

    flags = {}
    plant = []
    for where, kind, _ in things:
        unit = where[: 3 - depth]
        if unit not in flags:
            flags[unit] = rng.random() < 0.3

        obeys = rng.random() >= SLIPS
        plant.append((where, kind, flags[unit] if obeys else rng.random() < rates[kind]))

    return plant


if __name__ == "__main__":
    main()
