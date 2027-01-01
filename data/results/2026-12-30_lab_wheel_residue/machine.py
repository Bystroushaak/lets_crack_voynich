"""
Where the readable wheel breaks, and what the gallows inside the bench does on a wheel that never saw one.

Question: the wheel of three free rings with a single reading (run single_reading) leaves an eighth of the clean
prose and a fifth of the rest of B unwritten. Do the unwritten words pile up on what the wheel does not carry
(the gallows inside the bench, the single stroke, the edges of the line, the in-line twins), or are they spread
as the length and the rarity of a word predict? And if the bench with a gallows is a flag: which operation of
the hand makes the flagged words writable?

Machine: the wheel of single_reading (rings of 36 places, one item on a place, a word is one to three items
from the outside inwards). `fit --wheel full` fits it on the clean prose (f66r, f85r1) with both written steps
undone; `fit --wheel blind` fits it without every word that holds a gallows and a bench together (`cXh` or
`X ch`), so the wheel never saw one; `fit --wheel spelled` hides only the words with `cXh`. `words` shows every
clean word with the sign as the wheel reads it. An operation says how the sign `cXh` is taken (`beside` X ch, `after`
ch X, `gallows` X, `bench` ch, `nothing`, `strokes` e X e) and what the hand does there: the rings in another
order, or a cut at the sign after which the hand goes on inwards (`joint`), reads the same ring again (`again`)
or starts from the outer ring (`reset`). The reader finds every setting that writes the word under the
operation; the writer writes the word from a setting; what the reader finds must write the word again.
Measure: `residue`: unwritten words in a group against the share expected from words of the same length and
rarity (hypergeometric z). `bench`: the share of word types with the sign that an operation writes.
Null: the same operation on words that spell the gallows beside the bench (`X ch`), cut at the same place, and
on ordinary words of the same length cut at the same place.
Check: `plant`: a hidden wheel writes a text where the sign comes from a known operation; a wheel fitted blind
on that text must put the planted operation first.
Decided before the run: an operation is a candidate when it writes the signed types at least 10 points above
the spelled ones under the same operation, in ZL and in IT, and above `beside` read through.
Merged: the single stroke is undone (`ain` is `aiin`); the bench with a gallows is undone only where said.

Run from the repository root: python3 -B
data/results/2026-12-30_lab_wheel_residue/machine.py residue --reading zl
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
import importlib.util
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from itertools import permutations

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
HERE = Path(__file__).resolve().parent
SINGLE_READING = LAB.parent / "2026-12-30_lab_single_reading/machine.py"
GALLOWS = "ktpf"
BENCH = "ch"
RENDERS = {"beside": "Xb", "after": "bX", "gallows": "X", "bench": "b", "nothing": "", "strokes": "eXe"}
SPLITS = ("joint", "again", "reset")
SIDES = ("before", "inside", "after")
WHEELS = ("full", "blind", "spelled")
PLANTS = ("contraction", "reversed", "reset")
BANDS = (1, 2, 5, 20)
LONGEST = 8
TRIES = 20000

Word = tuple[str, ...]
Way = tuple[tuple[int, Word], ...]
Reading = tuple[Way, ...]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("fit", "residue", "bench", "words", "plant"))
    parser.add_argument("--wheel", default="blind", choices=WHEELS, help="the wheel to fit or to read with")
    parser.add_argument("--gallows", default=GALLOWS, help="bench: only the signs with these gallows")
    parser.add_argument("--kind", default="reset", choices=PLANTS, help="plant: the operation planted")
    parser.add_argument("--reading", default="zl", help="the transcription of the rest of B, zl or it")
    parser.add_argument("--rings", type=int, default=3)
    parser.add_argument("--places", type=int, default=36)
    parser.add_argument("--support", type=int, default=2, help="least words an item must serve to be a candidate")
    parser.add_argument("--seconds", type=float, default=55.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--rows", type=int, default=16, help="bench: the operations shown")
    args = parser.parse_args()
    args.many = False

    if args.command == "fit":
        show_fit(args)
    elif args.command == "residue":
        show_residue(args)
    elif args.command == "bench":
        show_bench(args)
    elif args.command == "words":
        show_words(args)
    else:
        show_plant(args)


def show_fit(args: argparse.Namespace) -> None:
    rows = clean_rows()
    lines = fit_lines(rows, args.wheel)
    kept = sum(len(words) for _, words in lines)
    print(f"wheel {args.wheel}: fitted on {kept} of {sum(len(row.words) for row in rows)} clean words", flush=True)
    wheel = single.picked(lines, args)
    total, done, alone = single.counts(wheel, lines)
    print(f"  written {done} of {total}, with a single reading {alone}")
    for _, words in lines:
        for word in words:
            assert len(parses(wheel, word, standard(wheel))) == len(wheel.ways(word)), "the two readers must agree"

    store(args.wheel, wheel)
    print(f"  stored as {stored_path(args.wheel, args.rings).name}")


def fit_lines(rows: list[Row], name: str) -> list[tuple[str, list[Word]]]:
    """
    The words a wheel is fitted on, both written steps undone.

    The blind wheel never sees a gallows by a bench; the spelled wheel sees it spelled (`X ch`), never inside.
    """
    hidden = {"full": (), "blind": (True, False), "spelled": (True,)}[name]
    lines = []
    for row in rows:
        words = [undone(units) for units in row.words if not any(m.inside in hidden for m in marks_of(units))]
        if words:
            lines.append((row.place, words))

    return lines


def show_residue(args: argparse.Namespace) -> None:
    wheel = stored("full")
    print("wheel full (fitted on the clean prose, both written steps undone)")
    clean = tokens_of(clean_rows())
    show_groups("clean prose (the text the wheel was fitted on)", wheel, clean)
    show_unwritten(wheel, clean_rows())
    rest = tokens_of(rest_rows(args.reading))
    show_groups(f"rest of the B prose ({args.reading})", wheel, rest)


def show_groups(name: str, wheel, tokens: list[Token]) -> None:
    """
    Unwritten words of every group against what the length and the rarity of its words predict.
    """
    counts = Counter(token.word for token in tokens)
    lost = {word: not wheel.ways(word) for word in counts}
    cells: Counter = Counter()
    lost_cells: Counter = Counter()
    for token in tokens:
        cells[stratum(token.word, counts)] += 1
        lost_cells[stratum(token.word, counts)] += lost[token.word]

    total = sum(lost_cells.values())
    print(f"\n{name}: {len(tokens)} words, unwritten {total} ({total / len(tokens):.1%})")
    print(f"  {'group':<34}{'words':>7}{'unwritten':>11}{'expected':>10}{'z':>7}")
    for group, title in GROUPS.items():
        inside = [token for token in tokens if getattr(token, group)]
        seen = sum(lost[token.word] for token in inside)
        expected, spread = 0.0, 0.0
        for cell, size in Counter(stratum(token.word, counts) for token in inside).items():
            share = lost_cells[cell] / cells[cell]
            expected += size * share
            if cells[cell] > 1:
                spread += size * (cells[cell] - size) / (cells[cell] - 1) * share * (1 - share)

        z = (seen - expected) / math.sqrt(spread) if spread else 0.0
        print(f"  {title:<34}{len(inside):>7}{seen:>11}{expected:>10.1f}{z:>+7.1f}")

    print("  by length (signs of the row): " + "  ".join(by_length(tokens, lost)))


def by_length(tokens: list[Token], lost: dict[Word, bool]) -> list[str]:
    sizes: Counter = Counter()
    gone: Counter = Counter()
    for token in tokens:
        length = min(len(token.word), LONGEST)
        sizes[length] += 1
        gone[length] += lost[token.word]

    return [f"{length}: {gone[length]}/{sizes[length]}" for length in sorted(sizes)]


def show_unwritten(wheel, rows: list[Row]) -> None:
    print("  unwritten words of the clean prose, as written:")
    for row in rows:
        gone = [raw for raw, units in zip(row.raw, row.words) if not wheel.ways(undone(units))]
        if gone:
            print(f"    {row.place:<10} {' '.join(gone)}")


def show_bench(args: argparse.Namespace) -> None:
    wheel = stored(args.wheel, args.rings)
    print(f"wheel {args.wheel} of {args.rings} rings, signs with the gallows {args.gallows}")
    show_operations("clean prose", wheel, tokens_of(clean_rows()), args.rows, args.gallows)
    rest = tokens_of(rest_rows(args.reading))
    show_operations(f"rest of the B prose ({args.reading})", wheel, rest, args.rows, args.gallows)


def show_words(args: argparse.Namespace) -> None:
    """
    Every clean word with the gallows inside the bench as the wheel reads it: without the gallows, without the
    bench, and with both.
    """
    wheel = stored(args.wheel, args.rings)
    shown = {
        "no gallows": Operation("bench", None, "before", "reset"),
        "no bench": Operation("gallows", None, "before", "reset"),
        "both": Operation("beside", standard(wheel), None, None),
    }
    done: Counter = Counter()
    print(f"wheel {args.wheel} of {args.rings} rings; the bar is the place of the sign")
    for row in clean_rows():
        for raw, units in zip(row.raw, row.words):
            marks = [marked for marked in marks_of(units) if marked.inside]
            if len(marks) != 1:
                continue

            found = {name: readings(wheel, marks[0], operation) for name, operation in shown.items()}
            done.update(name for name, ways in found.items() if ways)
            done["words"] += 1
            print(
                f"  {row.place:<9} {raw:<11}"
                + "".join(f"{name}: {spelled_out(ways):<24}" for name, ways in found.items())
            )

    print("  written: " + ", ".join(f"{name} {done[name]}" for name in shown) + f", of {done['words']} words")


def spelled_out(found: list[Reading]) -> str:
    if not found:
        return "-"

    first = " | ".join("+".join("".join(piece) for _, piece in way) for way in found[0])
    return first + (f" ({len(found)} ways)" if len(found) > 1 else "")


def show_operations(
    name: str, wheel, tokens: list[Token], shown: int, gallows: str = GALLOWS
) -> list[tuple[float, Operation]]:
    """
    Every operation on the words with the sign, beside the same operation on the spelled and the ordinary words.
    """
    counts = Counter(token.written for token in tokens)
    signed, spelled, ordinary, several = sorted_out(counts)
    signed = [marked for marked in signed if marked.gallows in gallows]
    spelled = [marked for marked in spelled if marked.gallows in gallows]
    by_length: dict[int, list[Word]] = {}
    for word in ordinary:
        by_length.setdefault(len(word), []).append(word)

    plain_share = sum(bool(parses(wheel, word, standard(wheel))) for word in ordinary) / len(ordinary)
    print(f"\n{name}: with the sign {len(signed)} types ({sum(counts[m.written] for m in signed)} words), ")
    print(f"  spelled beside {len(spelled)} types, several signs {several} types, ordinary {len(ordinary)} types")
    print(f"  ordinary types written by the wheel: {plain_share:.1%}")
    if not signed:
        return []

    check_both_ways(wheel, signed)
    table = []
    cache: dict[tuple, float | None] = {}
    for operation in operations(len(wheel.rings)):
        found = [len(readings(wheel, marked, operation)) for marked in signed]
        words = sum(counts[marked.written] for marked, ways in zip(signed, found) if ways)
        twins = [bool(readings(wheel, marked, operation)) for marked in spelled]
        matched = [control(wheel, by_length, operation, marked, cache) for marked in signed]
        matched = [share for share in matched if share is not None]
        table.append(
            (
                sum(ways > 0 for ways in found) / len(signed),
                operation,
                sum(ways == 1 for ways in found) / len(signed),
                sum(twins) / len(twins) if twins else float("nan"),
                sum(matched) / len(matched) if matched else float("nan"),
                words / sum(counts[marked.written] for marked in signed),
            )
        )

    table.sort(key=lambda row: (-row[0], row[1].name))
    print(f"  {'operation':<34}{'signed':>8}{'single':>8}{'spelled':>9}{'ordinary':>10}{'words':>8}")
    for share, operation, alone, twins, matched, words in table[:shown]:
        print(f"  {operation.name:<34}{share:>8.1%}{alone:>8.1%}{twins:>9.1%}{matched:>10.1%}{words:>8.1%}")

    show_joints(wheel, signed, spelled)
    return [(row[0], row[1]) for row in table]


def show_joints(wheel, signed: list[Marked], spelled: list[Marked]) -> None:
    """
    Where the items meet around the sign, read as X ch through the word with a single reading.
    """
    through = Operation("beside", standard(wheel), None, None)
    for name, group in (("signed", signed), ("spelled", spelled)):
        places: Counter = Counter()
        read = 0
        for marked in group:
            found = readings(wheel, marked, through)
            if len(found) != 1:
                continue

            read += 1
            joints, length = set(), 0
            for _, piece in found[0][0][:-1]:
                length += len(piece)
                joints.add(length - len(marked.left))

            places["before X"] += 0 in joints
            places["between X and ch"] += 1 in joints
            places["after ch"] += 2 in joints

        print(f"  items meet, {name} ({read} read one way): " + ", ".join(f"{k} {v}" for k, v in places.items()))


def check_both_ways(wheel, signed: list[Marked]) -> None:
    for operation in operations(len(wheel.rings)):
        for marked in signed:
            for reading in readings(wheel, marked, operation):
                assert (
                    written(operation, marked.gallows, reading, len(marked.left)) == marked.written
                ), "what the reader finds must write the word again"


def show_plant(args: argparse.Namespace) -> None:
    """
    A hidden wheel writes a text where the sign comes from one operation; the blind fit must name it.
    """
    rng = random.Random(single.discs.base.SEED)
    hidden = stored("blind")
    planted = PLANTED[args.kind](len(hidden.rings))
    print(f"planted: {planted.name}", flush=True)
    fit_rows = [replanted(row, hidden, None, rng) for row in clean_rows()]
    lines = fit_lines(fit_rows, "blind")
    found = single.picked(lines, args)
    total, done, alone = single.counts(found, lines)
    print(f"  wheel found on the planted clean prose: written {done} of {total}, single reading {alone}")
    text = [replanted(row, hidden, args.kind, rng) for row in rest_rows(args.reading)]
    for marked in sorted_out(Counter(word for row in text for word in row.words))[0]:
        assert readings(hidden, marked, planted), "the reader with the hidden wheel must read what was planted"

    table = show_operations("planted rest", found, tokens_of(text), args.rows)
    best = table[0][0]
    share = next(share for share, operation in table if operation == planted)
    print(f"  planted operation writes {share:.1%}, the best operation {best:.1%}")
    print(f"  check: {'passes' if share >= 0.9 and share >= best - 0.02 else 'FAILS'}")


def replanted(row: Row, hidden, kind: str | None, rng: random.Random) -> Row:
    """
    The row with every word replaced by a word of the hidden wheel; words with the sign by a planted one.
    """
    words = []
    for units in row.words:
        signs = [marked for marked in marks_of(units) if marked.inside]
        if kind is None or len(signs) != 1:
            words.append(single.planted_word(hidden, rng))
        else:
            words.append(planted_sign(hidden, kind, signs[0].gallows, rng))

    return Row(row.place, tuple("".join(word) for word in words), tuple(words), row.opening)


def planted_sign(hidden, kind: str, gallows: str, rng: random.Random) -> Word:
    for _ in range(TRIES):
        if kind == "reset":
            word = single.planted_word(hidden, rng) + (f"c{gallows}h",) + single.planted_word(hidden, rng)
        elif kind == "reversed":
            setting = single.drawn(hidden, rng)
            units = [unit for ring, place in reversed(setting) for unit in hidden.rings[ring][place]]
            spots = [index for index, unit in enumerate(units) if unit in GALLOWS]
            if not spots:
                continue

            spot = rng.choice(spots)
            word = tuple(units[:spot]) + (f"c{units[spot]}h",) + tuple(units[spot + 1 :])
        else:
            units = single.planted_word(hidden, rng)
            spots = [marked for marked in marks_of(units)]
            if len(spots) != 1:
                continue

            word = spots[0].left + (f"c{spots[0].gallows}h",) + spots[0].right

        if len(marks_of(word)) == 1:
            return word

    raise ValueError(f"the hidden wheel writes no word for the planted operation {kind}")


def sorted_out(counts: Counter) -> tuple[list[Marked], list[Marked], list[Word], int]:
    """
    Word types by their sign: gallows inside the bench, gallows spelled beside it, none, several.
    """
    signed, spelled, ordinary, several = [], [], [], 0
    for units in sorted(counts):
        marks = marks_of(units)
        if not marks:
            ordinary.append(units)
        elif len(marks) > 1:
            several += 1
        elif marks[0].inside:
            signed.append(marks[0])
        else:
            spelled.append(marks[0])

    return signed, spelled, ordinary, several


def control(wheel, by_length: dict[int, list[Word]], operation: Operation, marked: Marked, cache: dict):
    """
    The share of ordinary types of the same length that the operation writes when cut at the same place.
    """
    sign = sign_of(operation.render, marked.gallows)
    length = len(marked.left) + len(sign) + len(marked.right)
    cut = len(marked.left) + {None: 0, "before": 0, "inside": 1, "after": len(sign)}[operation.side]
    key = (operation.order, operation.split, length, cut if operation.side else None)
    if key not in cache:
        words = by_length.get(length, [])
        if operation.side is None:
            done = [bool(parses(wheel, word, operation.order)) for word in words]
        else:
            done = [bool(two_parts(wheel, word[:cut], word[cut:], operation.split)) for word in words]

        cache[key] = sum(done) / len(done) if done else None

    return cache[key]


def readings(wheel, marked: Marked, operation: Operation) -> list[Reading]:
    """
    The reader: every setting that writes the word when the sign is taken as the operation says.
    """
    sign = sign_of(operation.render, marked.gallows)
    if operation.side is None:
        whole = marked.left + sign + marked.right
        return [(way,) for way in parses(wheel, whole, operation.order)] if whole else []

    cut = {"before": 0, "inside": 1, "after": len(sign)}[operation.side]
    return two_parts(wheel, marked.left + sign[:cut], sign[cut:] + marked.right, operation.split)


def written(operation: Operation, gallows: str, reading: Reading, cut: int) -> Word:
    """
    The writer: the items of the setting one after another, the sign put where the operation took it from.
    """
    units = tuple(unit for way in reading for _, piece in way for unit in piece)
    sign = sign_of(operation.render, gallows)
    if units[cut : cut + len(sign)] != sign:
        raise ValueError("the setting does not hold the sign at the cut")

    return units[:cut] + (f"c{gallows}h",) + units[cut + len(sign) :]


def two_parts(wheel, first: Word, second: Word, split: str) -> list[Reading]:
    """
    The word cut in two: after the cut the hand goes on inwards, reads the same ring again, or starts anew.
    """
    if not first and not second:
        return []

    rings = len(wheel.rings)
    found = []
    for head in parses(wheel, first, standard(wheel)) if first else [()]:
        last = head[-1][0] if head else -1
        start = {"joint": last + 1, "again": max(last, 0), "reset": 0}[split]
        for tail in parses(wheel, second, tuple(range(start, rings))) if second else [()]:
            found.append((head, tail))

    return found


def parses(wheel, word: Word, order: tuple[int, ...]) -> list[Way]:
    """
    Every way to cut the word into items lying on the rings taken in the given order; rings may be skipped.
    """
    return list(walked(wheel, word, order, 0, 0))


def walked(wheel, word: Word, order: tuple[int, ...], start: int, position: int):
    if start == len(word):
        yield ()
        return

    for index in range(position, len(order)):
        items = wheel.place[order[index]]
        for stop in range(start + 1, len(word) + 1):
            if word[start:stop] in items:
                for rest in walked(wheel, word, order, stop, index + 1):
                    yield ((order[index], word[start:stop]), *rest)


def operations(rings: int) -> list[Operation]:
    found = []
    for render, signs in RENDERS.items():
        found.extend(Operation(render, order, None, None) for order in permutations(range(rings)))
        for side in SIDES:
            if len(signs) < {"before": 0, "inside": 2, "after": 1}[side]:
                continue

            found.extend(Operation(render, None, side, split) for split in SPLITS)

    return found


def sign_of(render: str, gallows: str) -> Word:
    return tuple(gallows if sign == "X" else BENCH if sign == "b" else sign for sign in RENDERS[render])


def standard(wheel) -> tuple[int, ...]:
    return tuple(range(len(wheel.rings)))


def marks_of(units: Word) -> list[Marked]:
    """
    Every place where a gallows and a bench stand together: inside (`cXh`) or spelled beside (`X ch`).
    """
    found = []
    for index, unit in enumerate(units):
        inside = source.INSIDE.fullmatch(unit)
        if inside:
            found.append(Marked(units[:index], inside.group(1), units[index + 1 :], True))
        elif unit in GALLOWS and units[index + 1 : index + 2] == (BENCH,):
            found.append(Marked(units[:index], unit, units[index + 2 :], False))

    return found


def plain(word: str) -> Word:
    """
    The signs of a word as written, the single stroke undone, the gallows left inside the bench.
    """
    units = source.UNIT.findall(word)
    return tuple("aii" + unit[-1] if source.ONE_STROKE.fullmatch(unit) else unit for unit in units)


def undone(units: Word) -> Word:
    found: list[str] = []
    for unit in units:
        inside = source.INSIDE.fullmatch(unit)
        found.extend([inside.group(1), BENCH] if inside else [unit])

    return tuple(found)


def tokens_of(rows: list[Row]) -> list[Token]:
    found = []
    for row in rows:
        words = [undone(units) for units in row.words]
        for index, raw in enumerate(row.raw):
            others = words[:index] + words[index + 1 :]
            found.append(
                Token(
                    word=words[index],
                    written=row.words[index],
                    bench=bool(source.INSIDE.search(raw)),
                    stroke=bool(source.ONE_STROKE.search(raw)),
                    first=index == 0,
                    last=index == len(words) - 1,
                    opening=row.opening,
                    repeat=words[index] in others,
                    twin=any(one_apart(words[index], other) for other in others),
                )
            )

    return found


def one_apart(first: Word, second: Word) -> bool:
    """
    The two words differ by exactly one sign: one put in, left out or changed.
    """
    if first == second or abs(len(first) - len(second)) > 1:
        return False

    if len(first) > len(second):
        first, second = second, first

    same = 0
    while same < len(first) and first[same] == second[same]:
        same += 1

    return first[same + (len(first) == len(second)) :] == second[same + 1 :]


def stratum(word: Word, counts: Counter) -> tuple[int, int]:
    return min(len(word), LONGEST), sum(counts[word] >= band for band in BANDS)


def clean_rows() -> list[Row]:
    """
    The clean prose with its paragraphs: lines of one word (the two columns of f66r) are left out.
    """
    rows = []
    for page in source.PAGES:
        paragraph = None
        for line in source.harness.load_clean(page):
            words = source.table.readings_of(line.raw_text)[0]
            if len(words) > 1:
                rows.append(row_of(line.locus, words, line.para_idx != paragraph))
                paragraph = line.para_idx

    return rows


def rest_rows(reading: str) -> list[Row]:
    state = source.loaded(source.BENCH_STATE)
    rows = []
    for folio, paragraphs in sorted(state.probes._as_folio_dict(state.harness.load_b(reading)).items()):
        if folio in source.PAGES:
            continue

        for lines in paragraphs:
            rows.extend(row_of(folio, words, index == 0) for index, words in enumerate(lines) if words)

    return rows


def row_of(place: str, words, opening: bool) -> Row:
    return Row(place, tuple(words), tuple(plain(word) for word in words), opening)


def stored_path(name: str, rings: int = 3) -> Path:
    return HERE / (f"wheel_{name}.json" if rings == 3 else f"wheel_{name}_{rings}.json")


def store(name: str, wheel) -> None:
    rings = [[list(item) if item else None for item in ring] for ring in wheel.rings]
    stored_path(name, len(rings)).write_text(json.dumps({"rings": rings}, indent=1) + "\n", encoding="utf-8")


def stored(name: str, rings: int = 3):
    path = stored_path(name, rings)
    if not path.exists():
        raise ValueError(f"no stored wheel {path.name}: run fit --wheel {name} first")

    rings = json.loads(path.read_text(encoding="utf-8"))["rings"]
    return single.discs.Wheel(tuple(tuple(tuple(item) if item else None for item in ring) for ring in rings))


def loaded(path: Path):
    spec = importlib.util.spec_from_file_location(path.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    return module


@dataclass(frozen=True)
class Row:
    place: str
    raw: tuple[str, ...]
    words: tuple[Word, ...]
    opening: bool


@dataclass(frozen=True)
class Token:
    word: Word
    written: Word
    bench: bool
    stroke: bool
    first: bool
    last: bool
    opening: bool
    repeat: bool
    twin: bool


@dataclass(frozen=True)
class Marked:
    left: Word
    gallows: str
    right: Word
    inside: bool

    @property
    def written(self) -> Word:
        middle = (f"c{self.gallows}h",) if self.inside else (self.gallows, BENCH)
        return self.left + middle + self.right


@dataclass(frozen=True)
class Operation:
    render: str
    order: tuple[int, ...] | None
    side: str | None
    split: str | None

    @property
    def name(self) -> str:
        if self.side:
            return f"{self.render}, {self.split} {self.side} the sign"

        if self.order == tuple(range(len(self.order))):
            return f"{self.render}, through"

        return f"{self.render}, rings {''.join(str(ring + 1) for ring in self.order)}"


GROUPS = {
    "bench": "gallows inside the bench",
    "stroke": "single stroke (ain, air)",
    "first": "first word of the line",
    "last": "last word of the line",
    "opening": "first line of a paragraph",
    "repeat": "same word again in the line",
    "twin": "one sign from a word of the line",
}
PLANTED = {
    "contraction": lambda rings: Operation("beside", tuple(range(rings)), None, None),
    "reversed": lambda rings: Operation("gallows", tuple(reversed(range(rings))), None, None),
    "reset": lambda rings: Operation("nothing", None, "before", "reset"),
}

single = loaded(SINGLE_READING)
source = single.discs.base.loaded(single.discs.base.TABLE_SIZE)

if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
