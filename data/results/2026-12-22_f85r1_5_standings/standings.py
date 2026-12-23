"""
Standings of the two-disc wheel along a line: how few times must the hand move a disc to write it?

Question  A word is one to --most pieces cut by one thread on the wheel 12|34 (box.wheel.compose, units of the canon,
          the unit under the thread goes either way). A standing is where the thread lies on the outer disc (rings
          1, 2) and on the inner disc (rings 3, 4, centre). Between two words a disc has moved when the arcs of its
          thread do not meet. Which chain of standings writes the line with the fewest moves, and which words does
          one standing write in a row?
Measure   per line: the fewest disc moves, the words no thread writes, one cheapest chain with every standing.
Writer    write() cuts every piece of a step again through box.wheel.cut.cross at the middle of its arc, without
          compose; the word must come back as it is written: assert write(read(word)) == word.
Null      --shuffles N: the same line with its words in another order, by the same code (the words are the same, so
          only the order is judged). Dealt wheels are not here yet.
Merged    nothing; the words are read through box.sources in RemoteFox's reading where it exists.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 results/2026-12-22_f85r1_5_standings/standings.py --lines f85r1.5
"""

from __future__ import annotations

import random
import argparse
from dataclasses import dataclass

from box import wheel
from box import sources
from box.wheel import cut
from box.wheel import arcs
from box.wheel import compose

OUTER = 0
INNER = 1
DISC_NAMES = {OUTER: "outer", INNER: "inner"}
LAYOUT = "12|34"
KEPT_PER_WORD = 4000


def main() -> None:
    args = parse_args()
    available = compose.pieces(wheel.Wheel(discs=LAYOUT, stacked=False), sides=(compose.FRONT,))
    rng = random.Random(args.seed)

    loci = args.lines.split(",")
    if args.page:
        loci = list(dict.fromkeys(word.locus for word in sources.page(args.page).words()))

    real_total, shuffled_total = 0, [0] * args.shuffles
    for locus in loci:
        page = sources.page(locus.rsplit(".", 1)[0])
        words = [word for word in page.words() if word.locus == locus]
        if len(words) < 2:
            continue

        ways = [compose.placements(word.readings(), available, most=args.most) for word in words]
        chain = cheapest_chain(ways)

        print(f"{locus}: {len(words)} words, {sum(not found for found in ways)} no thread writes, fewest disc moves {chain.moves}")
        for word, step in zip(words, chain.steps):
            if not args.page:
                print(describe_step(word.written, step))
            if step.placement is not None:
                assert write(step.placement) in word.readings(), (word.written, write(step.placement))

        if args.shuffles:
            shuffled = report_shuffles(ways, chain.moves, args.shuffles, rng)
            real_total += chain.moves
            shuffled_total = [total + one for total, one in zip(shuffled_total, shuffled)]

    if args.shuffles and len(loci) > 1:
        at_most = sum(one <= real_total for one in shuffled_total)
        print(f"all lines: real {real_total} moves, shuffled mean {sum(shuffled_total) / args.shuffles:.2f}, min {min(shuffled_total)}; {at_most} of {args.shuffles} need at most the real")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--lines", default="f85r1.5", help="loci, comma-separated")
    parser.add_argument("--page", default="", help="every line of this page instead of --lines, chains not printed")
    parser.add_argument("--most", type=int, default=3, help="the most pieces a word may have")
    parser.add_argument("--shuffles", type=int, default=0, help="orders of the same words to compare with")
    parser.add_argument("--seed", type=int, default=1)
    return parser.parse_args()


def cheapest_chain(ways: list[list[compose.Placement]]) -> Chain:
    """
    The chain of placements, one per word, with the fewest disc moves. The arcs of a disc are carried and narrowed
    from word to word; a word that uses no piece of a disc leaves its arc as it was; a word no thread writes is
    stepped over.
    """
    frontier: dict[Standing, Chain] = {Standing(None, None): Chain(0, ())}

    for found in ways:
        if not found:
            frontier = {standing: Chain(chain.moves, chain.steps + (Step(None, standing, ()),)) for standing, chain in frontier.items()}
            continue

        reached: dict[Standing, Chain] = {}
        for standing, chain in frontier.items():
            for placement in found:
                after, moved = move_to(standing, placement)
                longer = Chain(chain.moves + len(moved), chain.steps + (Step(placement, after, moved),))
                if after not in reached or longer.moves < reached[after].moves:
                    reached[after] = longer

        kept = sorted(reached.items(), key=lambda pair: pair[1].moves)[:KEPT_PER_WORD]
        frontier = dict(kept)

    return min(frontier.values(), key=lambda chain: chain.moves)


def move_to(standing: Standing, placement: compose.Placement) -> tuple[Standing, tuple[int, ...]]:
    """The standing after the word is written, and the discs that had to move for it."""
    now = [standing.outer, standing.inner]
    moved = []

    for disc in (OUTER, INNER):
        wanted = placement.arc(disc)
        if wanted is None:
            continue

        wanted = arcs.arc(*wanted)
        if now[disc] is None:
            now[disc] = wanted
            continue

        common = arcs.meet(now[disc], wanted)
        if common is None:
            moved.append(disc)
            common = wanted
        now[disc] = common

    return Standing(now[OUTER], now[INNER]), tuple(moved)


def write(placement: compose.Placement) -> tuple[str, ...]:
    """The letters the thread cuts out at the middle of the placement's arcs, piece by piece, through cut alone."""
    letters: list[str] = []

    for piece in placement.pieces:
        angle = arcs.middle(arcs.arc(*placement.arc(piece.disc)))
        if not any(piece.units in spans_under(crossing) for crossing in cut.cross(piece.ring, angle, cut.UNIT) if crossing.place == piece.place):
            raise ValueError(f"the thread at {angle:.2f} does not cut {piece.describe()}")

        reading = next(reading for reading in piece.readings if reading == placement.reading[len(letters) : len(letters) + len(reading)])
        letters.extend(reading)

    return tuple(letters)


def spans_under(crossing: cut.Crossing) -> list[tuple[int, int]]:
    """The pieces a line cuts out of the item it crosses; along a ray the run it lies on is a piece too (cut.where)."""
    spans = [piece.atoms for piece in cut.pieces(crossing, compose.RULE)]
    if crossing.item is not None and crossing.item.layout == cut.RAY:
        spans.append(crossing.on)
    return spans


def describe_step(written: str, step: Step) -> str:
    if step.placement is None:
        return f"  {written:10} no thread writes it"

    moved = "+".join(DISC_NAMES[disc] for disc in step.moved) or "stands"
    spelled = " + ".join(piece.describe() for piece in step.placement.pieces)
    return f"  {written:10} {moved:12} outer {describe_arc(step.standing.outer):15} inner {describe_arc(step.standing.inner):15} {spelled}"


def describe_arc(arc: arcs.Arc | None) -> str:
    if arc is None:
        return "free"
    return f"{arc[0] % 360:.2f}..{arc[1] % 360:.2f}"


def report_shuffles(ways: list[list[compose.Placement]], real: int, count: int, rng: random.Random) -> list[int]:
    moves = []
    for _ in range(count):
        order = ways[:]
        rng.shuffle(order)
        moves.append(cheapest_chain(order).moves)

    at_most = sum(one <= real for one in moves)
    print(f"  word order shuffled {count}x: moves mean {sum(moves) / count:.2f}, min {min(moves)}, max {max(moves)}; {at_most} of {count} need at most the real {real}")
    return moves


@dataclass(frozen=True)
class Standing:
    outer: arcs.Arc | None
    inner: arcs.Arc | None


@dataclass(frozen=True)
class Step:
    placement: compose.Placement | None
    standing: Standing
    moved: tuple[int, ...]


@dataclass(frozen=True)
class Chain:
    moves: int
    steps: tuple[Step, ...]


if __name__ == "__main__":
    main()
