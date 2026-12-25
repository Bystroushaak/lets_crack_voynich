"""
One track walked two ways: forward along the line, a step back for the new line?

Line starts of Currier B have a direction down the page (`line_start_ring_from_text`): under `d` and `o` comes `q`,
under `q` a bench. Along a line the order of the same signs is the other way round: a word on `sh` stands before a
word on `q`, a word on `q` before a word on `o` or `d`. A hand that walks one ring of starts forward from word to
word and goes one step back for every new line would write both.

Machine: `RingWalk` (from `line_start_ring_walk`) on one ring of the nine frequent line starts, forward for the
first signs of the words of a line, backward for the first signs of the lines; both ways on every run.

The ring is not picked by eye and not from the line starts: the best round (as in `line_start_ring_from_text`) is
searched only on the INNER words of lines (first and last word of a line left out), then turned round and judged
on the line starts: the sum of "forward minus backward" of the table of line starts along the turned ring.

Nulls for the line starts: `inside` (dealt inside the paragraph) and `rank` (dealt among lines with the same place
in their paragraphs, which keeps a drift down the paragraph).

Null with the same freedom, exact: how many of all 40,320 directed rounds through the nine signs have a sum on
the line starts at least as high as the turned ring of the words. A direction of the line starts that has nothing
to do with the words agrees with the turned ring only by chance, and this counts that chance.

Plants: line starts dealt inside paragraphs and then, with a strength, written by a walk backward on the ring of
the words (`mirror`) or by a walk on a ring in another order (`other ring`: a direction with no mirror).

Also across folios: the ring from the words of every other folio judged on the line starts of the rest.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_two_way_track/machine.py
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import importlib.util
from pathlib import Path

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

DEALS = 300
PLANTS = 20
RELABELINGS = 20000
STRENGTHS = (0.25, 0.1)
SIGNS = ("d", "y", "s", "q", "o", "t", "sh", "ch", "l")
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")

Starts = list[str]
Folio = tuple[list[Starts], list[Starts]]


def main() -> None:
    parser = argparse.ArgumentParser(description="One ring of starts walked forward along lines and backward down.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    ring = lab_machine("2026-12-24_line_start_ring_from_text", "line_start_ring_from_text")
    walks = lab_machine("2026-12-24_line_start_ring_walk", "line_start_ring_walk")
    rounds = ring.rounds_of(len(SIGNS))
    signs = list(SIGNS)
    for reading in ("zl", "it"):
        folios = folios_of(reading)
        rng = random.Random(f"{args.seed}/{reading}")
        halves = (folios[0::2], folios[1::2])
        print(f"{reading}: ring from the inner words of lines, turned round, judged on the line starts; {DEALS} deals.")
        print(
            "  words from   starts from   ring along the line (forward)        sum on starts   inside            rank            rounds as good"
        )
        for label, learn, judge in (
            ("all", folios, folios),
            ("half 1", halves[0], halves[1]),
            ("half 2", halves[1], halves[0]),
        ):
            along = [run for words, _ in learn for run in words]
            down = [starts for _, lines in judge for starts in lines]
            best = best_round(ring, along, signs, rounds)
            turned = best[::-1]
            own = ring.round_sum(ring.table_of(down, signs), turned)
            cells = []
            for null in (ring.dealt_inside, ring.dealt_by_rank):
                draws = [ring.round_sum(ring.table_of(null(down, rng), signs), turned) for _ in range(DEALS)]
                cells.append(f"{ring.z_of(own, draws):+5.1f} {sum(draw >= own for draw in draws):3d}/{DEALS}")

            every = ring.skew_of(ring.table_of(down, signs))[rounds, numpy.roll(rounds, -1, axis=1)].sum(axis=1)
            cells.append(f"{int((every >= own - 1e-9).sum()):5d}/{len(every)}")
            name = "all" if label == "all" else ("half 2" if label == "half 1" else "half 1")
            print(
                f"  {label:10s}   {name:10s}    {' '.join(signs[place] for place in best):32s}     {own:+6.2f}          "
                f"{cells[0]}       {cells[1]}       {cells[2]}"
            )
            if label == "all":
                track = [signs[place] for place in best]
                print(
                    f"      both ways: {both_ways(walks, along, track)} along lines, {both_ways(walks, down, track[::-1])} down"
                )

        along = [run for words, _ in folios for run in words]
        down = [starts for _, lines in folios for starts in lines]
        print(f"{reading}: {tables_against(ring, along, down, signs, rng)}")
        best = best_round(ring, along, signs, rounds)
        track = [signs[place] for place in best]
        print(
            f"{reading}: plants on line starts dealt inside paragraphs, {PLANTS} texts each; z against their own deals inside."
        )
        for strength in STRENGTHS:
            for label in ("mirror", "other ring"):
                found = []
                for _ in range(PLANTS):
                    hidden = track[::-1] if label == "mirror" else rng.sample(track, len(track))
                    text = planted(ring.dealt_inside(down, rng), walks.RingWalk(hidden, 1), strength, rng)
                    own = ring.round_sum(ring.table_of(text, signs), best[::-1])
                    draws = [
                        ring.round_sum(ring.table_of(ring.dealt_inside(text, rng), signs), best[::-1])
                        for _ in range(60)
                    ]
                    found.append(ring.z_of(own, draws))

                mean = sum(found) / len(found)
                print(
                    f"  {label:10s} strength {strength:4.2f}: z {mean:+5.1f} (from {min(found):+5.1f} to {max(found):+5.1f}), "
                    f"{sum(value > 2.5 for value in found)}/{PLANTS} above +2.5"
                )

        print(flush=True)


def tables_against(ring, along: list[Starts], down: list[Starts], signs: list[str], rng: random.Random) -> str:
    """
    The two one-way tables against each other over all pairs of signs, with no ring searched: the correlation of
    "forward minus backward" along the line with the same down the margin, and how many relabelings of the signs
    of the margin table give a correlation as far below zero.
    """
    upper = numpy.triu(numpy.ones((len(signs), len(signs)), dtype=bool), 1)
    line = ring.skew_of(ring.table_of(along, signs))
    margin = ring.skew_of(ring.table_of(down, signs))
    own = float(numpy.corrcoef(line[upper], margin[upper])[0, 1])
    as_low = 0
    for _ in range(RELABELINGS):
        order = rng.sample(range(len(signs)), len(signs))
        dealt = margin[numpy.ix_(order, order)]
        as_low += float(numpy.corrcoef(line[upper], dealt[upper])[0, 1]) <= own

    strongest = sorted(
        ((line[a, b], margin[a, b], signs[a], signs[b]) for a in range(len(signs)) for b in range(len(signs)) if a < b),
        key=lambda found: -abs(found[0]),
    )[:6]
    shown = ", ".join(
        f"{left}>{right} line {along_:+.1f} margin {down_:+.1f}" for along_, down_, left, right in strongest
    )

    return (
        f"the two tables over all 36 pairs of signs: r {own:+.2f}, as low in {as_low}/{RELABELINGS} relabelings of "
        f"the margin table; strongest pairs along the line: {shown}"
    )


def best_round(ring, runs: list[Starts], signs: list[str], rounds: numpy.ndarray) -> numpy.ndarray:
    skew = ring.skew_of(ring.table_of(runs, signs))

    return rounds[int(numpy.argmax(skew[rounds, numpy.roll(rounds, -1, axis=1)].sum(axis=1)))]


def both_ways(walks, runs: list[Starts], track: list[str]) -> str:
    walk = walks.RingWalk(track, 1)
    count = 0
    for starts in runs:
        for run in walks.runs_on_ring(starts, set(track)):
            place = walk.places[run[0]][0]
            steps = walk.read(run, place)
            assert walk.write(steps, place) == run
            count += 1

    return f"write(read(run)) == run on {count}/{count} runs"


def planted(paragraphs: list[Starts], walk, strength: float, rng: random.Random) -> list[Starts]:
    out = []
    count = len(walk.signs)
    for starts in paragraphs:
        place = rng.randrange(count)
        written = []
        for sign in starts:
            if rng.random() < strength:
                place = (place + rng.randint(1, 3)) % count
                sign = walk.signs[place]
            elif sign in walk.places:
                place = walk.places[sign][0]

            written.append(sign)

        out.append(written)

    return out


def folios_of(reading: str) -> list[Folio]:
    """
    For every folio: the first signs of the inner words of every body line, and the line starts of every paragraph
    body (first lines of paragraphs left out in both).
    """
    book = harness.load_b(reading, min_words=1)
    folios = []
    for _, found in sorted(book.items()):
        words = []
        lines = []
        for paragraph in found:
            starts = []
            for line in paragraph[1:]:
                firsts = [TOKEN.findall(word)[0] for word in line.words if TOKEN.findall(word)]
                if firsts:
                    starts.append(firsts[0])
                    words.append(firsts[1:-1])

            if len(starts) > 1:
                lines.append(starts)

        folios.append((words, lines))

    return folios


def lab_machine(run: str, name: str):
    path = Path(__file__).resolve().parent.parent / f"2026-12-24_lab_{run.split('_', 1)[1]}" / "machine.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
