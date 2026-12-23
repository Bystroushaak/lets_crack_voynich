"""
A bench as a flag: is a gallows written in a bench when it is the row sign itself, and bare when it is copied?

Question  f66r.76 has `qocthedy qokedy`: one word with `t` in a bench, then with a bare `k`. RemoteFox, 1 Nov 2026:
          "it normally takes from circle 4, and when it takes from 2, then it puts the sign into a bench". All four
          gallows that stand in benches (k, t, p, f) are signs of the row. Does the drawn wheel write the words
          with a benched gallows by taking that gallows from ring 2, and the words with a bare one without it?
Machine   the wheel is one disc (1234, no turning). A word is one to --most pieces cut by one thread
          (box.wheel.compose, units of the canon). A bench with a gallows is opened: --open gallows reads
          cth as t, --open ligature as t + ch (words without ch after the gallows stay in the comparison,
          so the contrast of that reading is not to be read).
Writer    write() spells a placement: a gallows taken from ring 2 goes into a bench, any other stays bare.
Reader    a placement follows the rule when every benched gallows of the word comes from ring 2 and no bare one
          does; assert write(placement) == word for each of them.
Measure   words with exactly one gallows that some thread writes. row: the gallows can come from ring 2;
          other: it can come from elsewhere. contrast = share(row | benched) - share(row | bare).
Null      --shuffles N: the bench flags dealt again among the written words with the same gallows.
          --dealt N: wheels with the items of rings 1, 3, 4 dealt among places of as many signs, one process each.
Check     --plants N: the same words respelled by write() on the drawn wheel, with the gallows from the row as
          often as it takes to give the number of benches the pages have; each plant against its own shuffles.
Merged    nothing; a bench is opened to the bare gallows, the `e` it may absorb (I385) is not given back.
          Words through box.sources in RemoteFox's reading.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 results/2026-12-23_f66r_76_bench_row/bench_row.py --pages f85r1,f66r --dealt 30
"""

from __future__ import annotations

import random
import argparse
import statistics
import multiprocessing
from dataclasses import dataclass
from concurrent.futures import ProcessPoolExecutor

from box import wheel
from box import sources
from box.wheel import compose
from box.wheel import dealt_items

Letters = tuple[str, ...]

LAYOUT = "1234"
DRAWN = 0
ROW = 2
WORKERS = 2
BENCHES = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
BENCH_OF = {gallows: bench for bench, gallows in BENCHES.items()}
BENCH = "ch"
GALLOWS = "gallows"
LIGATURE = "ligature"


def main() -> None:
    args = parse_args()
    words = one_gallows_words(tuple(args.pages.split(",")), args.open == LIGATURE)
    seeds = [DRAWN] + list(range(1, args.dealt + 1))

    with ProcessPoolExecutor(
        max_workers=args.workers, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1
    ) as pool:
        read = list(pool.map(read_all, seeds, [words] * len(seeds), [args.most] * len(seeds)))

    rng = random.Random(args.seed)
    drawn = read[0]
    report_words(words, drawn)
    benched = [word.benched for word in words]
    real = report_wheel("drawn wheel", words, drawn, benched, args.shuffles, rng)

    dealt = [contrast(words, found, benched) for found in read[1:]]
    if dealt:
        print(
            f"dealt {len(dealt)}x: contrast mean {statistics.mean(dealt):+.3f}, min {min(dealt):+.3f}, "
            f"max {max(dealt):+.3f}; {sum(one >= real for one in dealt)} of {len(dealt)} reach the drawn {real:+.3f}"
        )

    if args.plants:
        report_plants(words, drawn, args.plants, args.shuffles, rng)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--pages", default="f85r1,f66r")
    parser.add_argument("--most", type=int, default=3)
    parser.add_argument("--open", choices=(GALLOWS, LIGATURE), default=GALLOWS, help="cth read as t, or as t + ch")
    parser.add_argument("--dealt", type=int, default=30)
    parser.add_argument("--shuffles", type=int, default=2000)
    parser.add_argument("--plants", type=int, default=200)
    parser.add_argument("--workers", type=int, default=WORKERS)
    parser.add_argument("--seed", type=int, default=1)
    return parser.parse_args()


def one_gallows_words(pages: tuple[str, ...], ligature: bool) -> tuple[Asked, ...]:
    """The words of the pages that have exactly one gallows in every reading, benches opened."""
    asked = []
    for name in pages:
        for word in sources.page(name).words():
            opened = tuple(open_benches(reading, ligature) for reading in word.readings())
            if (
                all(len(where) == 1 for _, where in opened)
                and len({reading[where[0]] for reading, where in opened}) == 1
            ):
                asked.append(
                    Asked(
                        locus=word.locus,
                        written=word.written,
                        spelled=tuple(word.readings()),
                        bare=tuple(reading for reading, _ in opened),
                        at=tuple(where[0] for _, where in opened),
                        ligature=ligature,
                    )
                )
    return tuple(asked)


def open_benches(reading: Letters, ligature: bool) -> tuple[Letters, tuple[int, ...]]:
    """The reading with every benched gallows opened (cth to t, or to t + ch), and where its gallows stand."""
    opened: list[str] = []
    for unit in reading:
        opened.append(BENCHES.get(unit, unit))
        if ligature and unit in BENCHES:
            opened.append(BENCH)
    bare = tuple(opened)
    return bare, tuple(index for index, unit in enumerate(bare) if unit in BENCH_OF)


def read_all(seed: int, words: tuple[Asked, ...], most: int) -> tuple[Found, ...]:
    """What one wheel offers for every word: the drawn one (seed DRAWN) or the one dealt by the seed."""
    if seed != DRAWN:
        dealt_items.install(seed, matched=True)

    pieces = compose.pieces(wheel.Wheel(discs=LAYOUT, stacked=False), sides=(compose.FRONT,))
    known: dict[tuple[Letters, ...], Found] = {}
    found = []
    for word in words:
        if word.spelled not in known:
            known[word.spelled] = read(word, pieces, most)
        found.append(known[word.spelled])
    return tuple(found)


def read(word: Asked, pieces: list, most: int) -> Found:
    """Where the gallows of the word can come from, with one placement shown for the row and one for elsewhere."""
    row = other = ""
    for placement in compose.placements(word.bare, pieces, most=most):
        index = word.bare.index(placement.reading)
        from_row = sources_of(placement)[word.at[index]]
        if from_row == word.benched:
            assert write(placement, word.ligature) == word.spelled[index], (word.written, placement.describe())

        if from_row and not row:
            row = placement.describe()
        if not from_row and not other:
            other = placement.describe()
    return Found(row, other)


def write(placement: compose.Placement, ligature: bool) -> Letters:
    """The placement spelled by the rule: a gallows taken from the row goes into a bench (with the ch after it)."""
    spelled: list[str] = []
    swallowed = False
    for index, (unit, from_row) in enumerate(zip(placement.reading, sources_of(placement))):
        if swallowed:
            swallowed = False
            continue

        follows = placement.reading[index + 1 : index + 2] == (BENCH,)
        if from_row and unit in BENCH_OF and (follows or not ligature):
            spelled.append(BENCH_OF[unit])
            swallowed = ligature
        else:
            spelled.append(unit)
    return tuple(spelled)


def sources_of(placement: compose.Placement) -> tuple[bool, ...]:
    """For every unit of the placement: does it come from the row?"""
    from_row: list[bool] = []
    for piece in placement.pieces:
        reading = next(
            reading
            for reading in piece.readings
            if reading == placement.reading[len(from_row) : len(from_row) + len(reading)]
        )
        from_row.extend([piece.ring == ROW] * len(reading))
    return tuple(from_row)


def report_words(words: tuple[Asked, ...], found: tuple[Found, ...]) -> None:
    seen = set()
    for word, one in zip(words, found):
        if word.benched and word.written not in seen:
            seen.add(word.written)
            print(f"  {word.locus:10} {word.written:12} row: {one.row or '-':60} elsewhere: {one.other or '-'}")


def report_wheel(
    name: str,
    words: tuple[Asked, ...],
    found: tuple[Found, ...],
    benched: list[bool],
    shuffles: int,
    rng: random.Random,
) -> float:
    for label, flag in (("benched", True), ("bare", False)):
        ones = [one for one, is_benched in zip(found, benched) if is_benched == flag]
        written = [one for one in ones if one.written]
        print(
            f"{name}, {label}: {len(ones)} words, {len(written)} written; gallows from the row possible "
            f"{sum(bool(one.row) for one in written)}, from elsewhere possible {sum(bool(one.other) for one in written)}, "
            f"only the row {sum(bool(one.row) and not one.other for one in written)}, "
            f"only elsewhere {sum(bool(one.other) and not one.row for one in written)}"
        )

    his = sum(bool(one.row) if flag else bool(one.other) for one, flag in zip(found, benched))
    swapped = sum(bool(one.other) if flag else bool(one.row) for one, flag in zip(found, benched))
    real = contrast(words, found, benched)
    nulls = [contrast(words, found, shuffled_flags(words, found, benched, rng)) for _ in range(shuffles)]
    print(f"{name}: words the rule writes {his}, the opposite rule {swapped}")
    print(
        f"{name}: contrast {real:+.3f}; flags shuffled {shuffles}x: mean {statistics.mean(nulls):+.3f}, "
        f"{sum(one >= real for one in nulls)} reach it"
    )
    return real


def contrast(words: tuple[Asked, ...], found: tuple[Found, ...], benched: list[bool]) -> float:
    """Among written words: the share whose gallows can come from the row, benched minus bare."""
    shares = []
    for flag in (True, False):
        written = [one for one, is_benched in zip(found, benched) if is_benched == flag and one.written]
        shares.append(sum(bool(one.row) for one in written) / len(written) if written else 0.0)
    return shares[0] - shares[1]


def shuffled_flags(
    words: tuple[Asked, ...], found: tuple[Found, ...], benched: list[bool], rng: random.Random
) -> list[bool]:
    """The bench flags dealt again among the written words that have the same gallows."""
    dealt = list(benched)
    for gallows in BENCH_OF:
        where = [index for index, word in enumerate(words) if word.gallows == gallows and found[index].written]
        flags = [benched[index] for index in where]
        rng.shuffle(flags)
        for index, flag in zip(where, flags):
            dealt[index] = flag
    return dealt


def report_plants(
    words: tuple[Asked, ...], found: tuple[Found, ...], plants: int, shuffles: int, rng: random.Random
) -> None:
    """Texts respelled by the rule on this wheel: how often does the contrast stand out of its own shuffles?"""
    written = [index for index, one in enumerate(found) if one.written]
    wanted = sum(words[index].benched for index in written)
    forced = sum(not found[index].other for index in written)
    free = sum(bool(found[index].row) and bool(found[index].other) for index in written)
    often = max(0.0, min(1.0, (wanted - forced) / free)) if free else 0.0

    seen = benches = 0
    contrasts = []
    for _ in range(plants):
        flags = [False] * len(words)
        for index in written:
            one = found[index]
            flags[index] = not one.other or (bool(one.row) and rng.random() < often)
        benches += sum(flags)

        planted = contrast(words, found, flags)
        nulls = [contrast(words, found, shuffled_flags(words, found, flags, rng)) for _ in range(shuffles // 10)]
        contrasts.append(planted)
        seen += sum(one >= planted for one in nulls) <= len(nulls) * 0.05

    print(
        f"planted {plants}x on the drawn wheel ({benches / plants:.1f} benches per text, the pages have {wanted} "
        f"among written words; a free gallows takes the row with chance {often:.3f}): contrast mean "
        f"{statistics.mean(contrasts):+.3f}; {seen} of {plants} stand out of their own shuffles at 0.05"
    )


@dataclass(frozen=True)
class Asked:
    locus: str
    written: str
    spelled: tuple[Letters, ...]
    bare: tuple[Letters, ...]
    at: tuple[int, ...]
    ligature: bool

    @property
    def gallows(self) -> str:
        return self.bare[0][self.at[0]]

    @property
    def benched(self) -> bool:
        return self.spelled[0][self.at[0]] in BENCHES


@dataclass(frozen=True)
class Found:
    row: str
    other: str

    @property
    def written(self) -> bool:
        return bool(self.row or self.other)


if __name__ == "__main__":
    main()
