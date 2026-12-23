"""
A thread laid on the wheel as it is drawn: which row sign does it lie on while neighbouring words are written?

Question  f85r1.28 has `otor odor ar` and f85r1.29 `or`, `okar otar`, `okam`. On the drawn wheel, nothing turned, one
          ray under the `o` that opens the second quarter of the row (46..50 degrees) writes them all: ring 1
          `rkedam`, the row `o`, ring 4 the mark `k`, the centre inscriptions `otodaram` and `aralarar`. Does the
          hand keep the thread on one row sign while it writes neighbouring words, and is that the drawn wheel or
          any wheel with these items?
Machine   the wheel is one disc (1234, no turning). A word is one to --most pieces cut by one thread
          (box.wheel.compose, units of the canon, the unit under the thread goes either way). The thread lies on a
          row sign: the circle is split into 68 sectors, one per sign of ring 2, each reaching half way to its
          neighbours. A word has a home on every sign whose sector meets the arc of one of its placements.
Writer    write() cuts every piece again through box.wheel.cut.cross at the middle of the common arc of placement
          and sector, without compose; the word must come back: assert write(read(word)) == word.
Measure   stays: neighbouring words of a line, both written by the thread and not the same word, that share a home.
          Beside it the fewest moves of the thread per line (a word no thread writes is stepped over).
Null      --shuffles N: the words of each line in another order, same code, same wheel.
          --dealt N: N wheels with the items of rings 1, 3, 4 dealt among places of as many signs
          (box.wheel.dealt_items, matched), one process each. The row stays as drawn.
Check     --plant: the text is rewritten by this machine on the wheel --plant-wheel (0 the drawn one, otherwise the
          dealt one of that seed): runs of two or three different words of the pages that share a home there, put
          in place of real words from --plant-share of the positions. The wheel the plant was written on must stand
          out among the others, the drawn one must not when the plant is foreign.
Merged    nothing; words through box.sources in RemoteFox's reading (f85r1 and f66r are read from the scan by him).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 results/2026-12-23_f85r1_28_page_thread/page_thread.py --pages f85r1,f66r --shuffles 200 --dealt 100
"""

from __future__ import annotations

import random
import argparse
import multiprocessing
from dataclasses import dataclass
from concurrent.futures import ProcessPoolExecutor

from box import wheel
from box import sources
from box.wheel import cut
from box.wheel import arcs
from box.wheel import compose
from box.wheel import dealt_items

Letters = tuple[str, ...]
Text = tuple[tuple[str, tuple["Spelled", ...]], ...]

LAYOUT = "1234"
DRAWN = 0
ROW = 2
QUARTER = 17
WORKERS = 2
RUN_LENGTHS = (2, 3)
FEWEST_ON_A_SIGN = 3


def main() -> None:
    args = parse_args()
    text = real_text(tuple(args.pages.split(",")))
    shown = tuple(args.lines.split(",")) if args.lines else ()

    with ProcessPoolExecutor(
        max_workers=args.workers, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1
    ) as pool:
        if args.plant:
            text = pool.submit(planted, args.plant_wheel, text, args.most, args.plant_share, args.seed).result()
            shown = ()
            print(f"planted on wheel {args.plant_wheel} (0 = drawn), share {args.plant_share}")

        seeds = [DRAWN] + [seed for seed in range(1, args.dealt + 1)]
        if args.plant and args.plant_wheel not in seeds:
            seeds.append(args.plant_wheel)

        counted = list(
            pool.map(
                measure,
                seeds,
                [text] * len(seeds),
                [args.most] * len(seeds),
                [args.shuffles] * len(seeds),
                [args.seed] * len(seeds),
                [shown] * len(seeds),
            )
        )

    by_seed = dict(zip(seeds, counted))
    report("drawn wheel", by_seed[DRAWN], args.shuffles)
    if args.plant and args.plant_wheel != DRAWN:
        report(f"wheel {args.plant_wheel} (the plant's)", by_seed[args.plant_wheel], args.shuffles)

    others = [one for seed, one in by_seed.items() if seed != DRAWN]
    if others:
        compare("drawn", by_seed[DRAWN], others)
    if args.plant and args.plant_wheel != DRAWN:
        compare(
            f"wheel {args.plant_wheel}",
            by_seed[args.plant_wheel],
            [one for seed, one in by_seed.items() if seed != args.plant_wheel],
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--pages", default="f85r1,f66r")
    parser.add_argument(
        "--lines", default="f85r1.28,f85r1.29,f85r1.5", help="loci whose chain is printed, comma-separated"
    )
    parser.add_argument("--most", type=int, default=3, help="the most pieces a word may have")
    parser.add_argument("--shuffles", type=int, default=0, help="orders of the words of each line to compare with")
    parser.add_argument("--dealt", type=int, default=0, help="dealt wheels to compare with")
    parser.add_argument(
        "--plant", action="store_true", help="measure a text written by this machine instead of the pages"
    )
    parser.add_argument(
        "--plant-wheel",
        type=int,
        default=DRAWN,
        help="the wheel the plant is written on: 0 drawn, else the seed of a dealt one",
    )
    parser.add_argument(
        "--plant-share", type=float, default=0.3, help="the share of positions where a planted run starts"
    )
    parser.add_argument("--workers", type=int, default=WORKERS)
    parser.add_argument("--seed", type=int, default=1)
    return parser.parse_args()


def real_text(pages: tuple[str, ...]) -> Text:
    lines: dict[str, list[Spelled]] = {}
    for name in pages:
        for word in sources.page(name).words():
            lines.setdefault(word.locus, []).append(Spelled(word.written, word.readings()))
    return tuple((locus, tuple(words)) for locus, words in lines.items())


def measure(seed: int, text: Text, most: int, shuffles: int, rng_seed: int, shown: tuple[str, ...]) -> Measured:
    """The count for one wheel: the drawn one (seed DRAWN) or the one dealt by the seed. One wheel per process."""
    reader = Reader(seed, most)
    rng = random.Random(rng_seed)
    words = written = pairs = stays = moves = 0
    shuffled = [0] * shuffles

    for locus, line in text:
        homes = [reader.homes(word) for word in line]
        words += len(line)
        written += sum(bool(found) for found in homes)
        line_pairs, line_stays = count_stays(line, homes)
        pairs += line_pairs
        stays += line_stays

        chain = cheapest_chain(homes)
        moves += chain.moves
        for word, found, sign in zip(line, homes, chain.signs):
            if sign is not None:
                assert write(found[sign], reader.sectors[sign]) in word.readings, (word.written, sign)
        if locus in shown and seed == DRAWN:
            print(describe_line(locus, line, homes, chain, reader))

        for index in range(shuffles):
            order = list(zip(line, homes))
            rng.shuffle(order)
            shuffled[index] += count_stays([word for word, _ in order], [found for _, found in order])[1]

    return Measured(words, written, pairs, stays, moves, tuple(shuffled))


def count_stays(
    line: tuple[Spelled, ...] | list[Spelled], homes: list[dict[int, compose.Placement]]
) -> tuple[int, int]:
    """Neighbours both written and not the same word, and how many of them share a home."""
    pairs = stays = 0
    for index in range(len(line) - 1):
        first, second = homes[index], homes[index + 1]
        if not first or not second or line[index].written == line[index + 1].written:
            continue

        pairs += 1
        stays += bool(first.keys() & second.keys())
    return pairs, stays


def cheapest_chain(homes: list[dict[int, compose.Placement]]) -> Chain:
    """One sign per written word with the fewest moves of the thread; the first laying of the thread is free."""
    frontier: dict[int | None, tuple[int, tuple[int | None, ...]]] = {None: (0, ())}

    for found in homes:
        if not found:
            frontier = {sign: (moves, signs + (None,)) for sign, (moves, signs) in frontier.items()}
            continue

        nearest = min(frontier.values(), key=lambda reached: reached[0])
        free = None in frontier
        reached = {}
        for sign in found:
            moved = (nearest[0] + (0 if free else 1), nearest[1] + (sign,))
            stayed = frontier.get(sign)
            reached[sign] = moved if stayed is None or moved[0] < stayed[0] else (stayed[0], stayed[1] + (sign,))
        frontier = reached

    moves, signs = min(frontier.values(), key=lambda reached: reached[0])
    return Chain(moves, signs)


def write(placement: compose.Placement, sector: arcs.Arc) -> Letters:
    """The letters the thread cuts out at the middle of what placement and sector share, piece by piece, by cut alone."""
    angle = arcs.middle(arcs.meet(arcs.arc(*placement.arc(0)), sector))
    letters: list[str] = []

    for piece in placement.pieces:
        if not any(
            piece.units in spans_under(crossing)
            for crossing in cut.cross(piece.ring, angle, cut.UNIT)
            if crossing.place == piece.place
        ):
            raise ValueError(f"the thread at {angle:.2f} does not cut {piece.describe()}")

        reading = next(
            reading
            for reading in piece.readings
            if reading == placement.reading[len(letters) : len(letters) + len(reading)]
        )
        letters.extend(reading)

    return tuple(letters)


def spans_under(crossing: cut.Crossing) -> list[tuple[int, int]]:
    """The pieces a line cuts out of the item it crosses; along a ray the run it lies on is a piece too (cut.where)."""
    spans = [piece.atoms for piece in cut.pieces(crossing, compose.RULE)]
    if crossing.item is not None and crossing.item.layout == cut.RAY:
        spans.append(crossing.on)
    return spans


def planted(seed: int, text: Text, most: int, share: float, rng_seed: int) -> Text:
    """
    The text with runs written by this machine on the wheel of the seed: two or three different words of the text
    that share a home there, in place of the real words.
    """
    reader = Reader(seed, most)
    rng = random.Random(rng_seed)

    on_sign: dict[int, dict[str, Spelled]] = {}
    for _, line in text:
        for word in line:
            for sign in reader.homes(word):
                on_sign.setdefault(sign, {})[word.written] = word
    rich = [
        sorted(found.values(), key=lambda word: word.written)
        for found in on_sign.values()
        if len(found) >= FEWEST_ON_A_SIGN
    ]

    out = []
    for locus, line in text:
        words = list(line)
        index = 0
        while index < len(words):
            if rng.random() >= share:
                index += 1
                continue

            run = rng.sample(rng.choice(rich), rng.choice(RUN_LENGTHS))[: len(words) - index]
            words[index : index + len(run)] = run
            index += len(run)
        out.append((locus, tuple(words)))
    return tuple(out)


def describe_line(
    locus: str, line: tuple[Spelled, ...], homes: list[dict[int, compose.Placement]], chain: Chain, reader: Reader
) -> str:
    rows = [
        f"{locus}: {len(line)} words, {sum(not found for found in homes)} no thread writes, fewest moves of the thread {chain.moves}"
    ]
    for word, found, sign in zip(line, homes, chain.signs):
        if sign is None:
            rows.append(f"  {word.written:10} no thread writes it")
            continue

        others = " ".join(reader.name(other) for other in sorted(found) if other != sign)
        rows.append(
            f"  {word.written:10} {reader.name(sign):8} {found[sign].describe()}"
            + (f"   also on {others}" if others else "")
        )
    return "\n".join(rows)


def report(name: str, one: Measured, shuffles: int) -> None:
    print(
        f"{name}: {one.written} of {one.words} words written, {one.pairs} neighbour pairs, {one.stays} stay on a sign ({one.rate:.3f}), fewest moves {one.moves}"
    )
    if shuffles:
        at_least = sum(count >= one.stays for count in one.shuffled)
        print(
            f"  word order shuffled {shuffles}x: stays mean {one.shuffled_mean:.2f}, max {max(one.shuffled)}; {at_least} of {shuffles} reach the real {one.stays}"
        )


def compare(name: str, one: Measured, others: list[Measured]) -> None:
    for label, value in (
        ("stays", lambda m: m.stays),
        ("rate", lambda m: m.rate),
        ("stays above shuffled order", lambda m: m.stays - m.shuffled_mean),
        ("words written", lambda m: m.written),
    ):
        values = sorted(value(other) for other in others)
        at_least = sum(found >= value(one) for found in values)
        print(
            f"{name} against {len(others)} other wheels, {label}: {value(one):.3f}; others mean {sum(values) / len(values):.3f}, median {values[len(values) // 2]:.3f}, max {values[-1]:.3f}; {at_least} of {len(others)} reach it"
        )


class Reader:
    """One wheel laid flat: its pieces, the sectors of the row signs and the homes of the words read so far."""

    def __init__(self, seed: int, most: int) -> None:
        if seed != DRAWN:
            dealt_items.install(seed, matched=True)

        self.most = most
        self.row = sources.wheel.glyphs(ROW)
        self.sectors = sectors_of(self.row)
        self.available = compose.pieces(wheel.Wheel(discs=LAYOUT, stacked=False), sides=(compose.FRONT,))
        self.known: dict[tuple[Letters, ...], dict[int, compose.Placement]] = {}

    def homes(self, word: Spelled) -> dict[int, compose.Placement]:
        """The row signs the word can be written from, each with its placement of the fewest pieces."""
        if word.readings not in self.known:
            found: dict[int, compose.Placement] = {}
            for placement in compose.placements(word.readings, self.available, most=self.most):
                for sign, sector in enumerate(self.sectors):
                    if sign not in found and arcs.meet(arcs.arc(*placement.arc(0)), sector) is not None:
                        found[sign] = placement
            self.known[word.readings] = found
        return self.known[word.readings]

    def name(self, sign: int) -> str:
        return f"{self.row[sign].text}/{sign // QUARTER + 1}"


def sectors_of(row: list) -> list[arcs.Arc]:
    """The circle split among the row signs: each sector reaches half way to the neighbouring signs."""
    borders = []
    for sign, after in zip(row, row[1:] + row[:1]):
        between = (after.start - sign.end) % 360
        if between > 180:
            between -= 360
        borders.append(sign.end + between / 2)

    return [arcs.arc(before, border) for before, border in zip(borders[-1:] + borders[:-1], borders)]


@dataclass(frozen=True)
class Spelled:
    written: str
    readings: tuple[Letters, ...]


@dataclass(frozen=True)
class Chain:
    moves: int
    signs: tuple[int | None, ...]


@dataclass(frozen=True)
class Measured:
    words: int
    written: int
    pairs: int
    stays: int
    moves: int
    shuffled: tuple[int, ...]

    @property
    def rate(self) -> float:
        return self.stays / self.pairs if self.pairs else 0.0

    @property
    def shuffled_mean(self) -> float:
        return sum(self.shuffled) / len(self.shuffled) if self.shuffled else 0.0


if __name__ == "__main__":
    main()
