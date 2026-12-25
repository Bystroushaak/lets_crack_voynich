"""
The start of a line as a walk along a ring of f57v.

In Currier B the avoidance of the line start above is carried by `q` (`q` under `q` 13 against 49 dealt, `s` under
`s` 51 against 52), under `d` and `o` comes `q`, under `q` comes a bench (`line_start_beaks`, look at the table).
On the wheel `q` stands at one place only, `qokar` of ring 1, with `daram`, `okeey`, `dal`, `opaiin` right before
it. A hand that keeps its place on a ring and for the next line goes on to the nearest item that begins with the
wanted sign would write that: a sign with one copy cannot repeat without a full turn, a sign with many copies can.

Machine `RingWalk`, both ways: the message is the steps (how many items ahead), the writing is the first signs of
the items reached; the reader takes every start as the nearest item ahead with that sign. `read(write(steps)) ==
steps` for steps that do not pass over the wanted sign, `write(read(starts)) == starts` on every run of lines whose
starts stand on the ring.

Count: the mean step between the starts of lines one under the other (paragraph bodies; a line whose start is not
on the ring breaks the run; the first place of a run is averaged over the copies of its sign).

Null with the same freedom: the same ring with its items dealt into another order (300 deals). It keeps how many
copies every sign has, so the cost of `q` under `q` is the same; only the order of the items is judged.

Plant: with a strength the start of a line is written by the walk (steps drawn with a mean of three items),
otherwise it stays as it is in the text.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_line_start_ring_walk/machine.py
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import importlib.util
from pathlib import Path
from collections import Counter

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

DEALS = 300
RINGS = ("1", "3", "4")
STRENGTHS = (1.0, 0.3, 0.1)
MEAN_STEP = 3.0
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")

Starts = list[str]


def main() -> None:
    parser = argparse.ArgumentParser(description="Line starts as a walk along a ring of f57v.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    beaks = lab_machine("2026-12-24_lab_line_start_beaks", "line_start_beaks")
    wheel = harness.load_wheel()
    rings = {name: signs_of(wheel["rings"][name]) for name in RINGS}
    for name, signs in rings.items():
        print(f"ring {name}, first signs of its {len(signs)} items: {' '.join(signs)}")

    print()
    for reading in ("zl", "it"):
        paragraphs = beaks.starts_of(reading)
        rng = random.Random(f"{args.seed}/{reading}")
        print(
            f"{reading}: mean step between line starts one under the other; dealt: the items of the ring in another "
            f"order, {DEALS} deals; z below zero means shorter steps than the dealt rings."
        )
        print("  ring  way        pairs on the ring   step     dealt rings      z       reach     both ways")
        for name, signs in rings.items():
            for way in (1, -1):
                walk = RingWalk(signs, way)
                step, pairs, share = mean_step(paragraphs, walk)
                dealt = dealt_steps(paragraphs, signs, way, rng)
                mean = sum(dealt) / len(dealt)
                spread = (sum((value - mean) ** 2 for value in dealt) / len(dealt)) ** 0.5
                print(
                    f"  {name}     {'forward ' if way == 1 else 'backward'}   {pairs:5d} ({share:4.0%})        {step:6.2f}   "
                    f"{mean:6.2f} ± {spread:4.2f}   {(step - mean) / spread:+5.1f}   "
                    f"{sum(value <= step for value in dealt):3d}/{DEALS}    {both_ways(paragraphs, walk)}"
                )

        print(f"{reading}: planted walk on ring 1, forward (steps with a mean of {MEAN_STEP:.0f} items):")
        walk = RingWalk(rings["1"], 1)
        for strength in STRENGTHS:
            text = planted(paragraphs, walk, strength, rng)
            step, pairs, _ = mean_step(text, walk)
            dealt = dealt_steps(text, rings["1"], 1, rng)
            mean = sum(dealt) / len(dealt)
            spread = (sum((value - mean) ** 2 for value in dealt) / len(dealt)) ** 0.5
            print(
                f"  strength {strength:.1f}        {pairs:5d}               {step:6.2f}   {mean:6.2f} ± {spread:4.2f}   "
                f"{(step - mean) / spread:+5.1f}   {sum(value <= step for value in dealt):3d}/{DEALS}"
            )

        print(flush=True)


def dealt_steps(paragraphs: list[Starts], signs: list[str], way: int, rng: random.Random) -> list[float]:
    runs = Counter(tuple(run) for starts in paragraphs for run in runs_on_ring(starts, set(signs)))
    out = []
    for _ in range(DEALS):
        dealt = list(signs)
        rng.shuffle(dealt)
        out.append(step_over(runs, RingWalk(dealt, way)))

    return out


def mean_step(paragraphs: list[Starts], walk: RingWalk) -> tuple[float, int, float]:
    """
    The mean step over the pairs of lines one under the other whose starts both stand on the ring, the number of
    such pairs and their share of all pairs.
    """
    runs = Counter(tuple(run) for starts in paragraphs for run in runs_on_ring(starts, set(walk.signs)))
    pairs = sum((len(run) - 1) * times for run, times in runs.items())
    every = sum(len(starts) - 1 for starts in paragraphs)

    return step_over(runs, walk), pairs, pairs / max(1, every)


def step_over(runs: Counter, walk: RingWalk) -> float:
    """
    The mean step over the runs; the first place of a run is averaged over the copies of its sign.
    """
    total = 0.0
    pairs = 0
    for run, times in runs.items():
        copies = walk.places[run[0]]
        total += times * sum(sum(walk.read(list(run), place)) for place in copies) / len(copies)
        pairs += times * (len(run) - 1)

    return total / max(1, pairs)


def runs_on_ring(starts: Starts, on_ring: set[str]) -> list[Starts]:
    runs: list[Starts] = [[]]
    for sign in starts:
        if sign in on_ring:
            runs[-1].append(sign)
        else:
            runs.append([])

    return [run for run in runs if len(run) > 1]


def both_ways(paragraphs: list[Starts], walk: RingWalk) -> str:
    runs = 0
    for starts in paragraphs:
        for run in runs_on_ring(starts, set(walk.signs)):
            place = walk.places[run[0]][0]
            steps = walk.read(run, place)
            assert walk.write(steps, place) == run
            assert walk.read(walk.write(steps, place), place) == steps
            runs += 1

    return f"write(read(run)) == run on {runs}/{runs} runs"


def planted(paragraphs: list[Starts], walk: RingWalk, strength: float, rng: random.Random) -> list[Starts]:
    out = []
    count = len(walk.signs)
    for starts in paragraphs:
        place = rng.randrange(count)
        written = []
        for sign in starts:
            if rng.random() < strength:
                place = (place + walk.way * max(1, round(rng.expovariate(1 / MEAN_STEP)))) % count
                sign = walk.signs[place]
            elif sign in walk.places:
                place = (place + walk.way * walk.step(place, sign)) % count

            written.append(sign)

        out.append(written)

    return out


def signs_of(items: list[dict]) -> list[str]:
    signs = []
    for item in items:
        found = TOKEN.findall(item["units"][0]) if item["units"][0].isalpha() else []
        signs.append(found[0] if found else item["units"][0])

    return signs


def lab_machine(run: str, name: str):
    path = Path(__file__).resolve().parent.parent / run / "machine.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    return module


class RingWalk:
    """
    The hand keeps its place on the ring; a line starts with the first sign of the item the hand stops at.
    """

    def __init__(self, signs: list[str], way: int) -> None:
        self.signs = signs
        self.way = way
        self.places: dict[str, list[int]] = {}
        for place, sign in enumerate(signs):
            self.places.setdefault(sign, []).append(place)

        count = len(signs)
        self.ahead: list[dict[str, int]] = [{} for _ in signs]
        for place in range(count):
            for ahead in range(count, 0, -1):
                self.ahead[place][signs[(place + way * ahead) % count]] = ahead

    def step(self, place: int, sign: str) -> int:
        return self.ahead[place][sign]

    def read(self, starts: Starts, place: int) -> list[int]:
        """
        The steps that write the starts after the first one, the hand standing at `place` for the first.
        """
        steps = []
        for sign in starts[1:]:
            steps.append(self.step(place, sign))
            place = (place + self.way * steps[-1]) % len(self.signs)

        return steps

    def write(self, steps: list[int], place: int) -> Starts:
        starts = [self.signs[place]]
        for ahead in steps:
            assert self.step(place, self.signs[(place + self.way * ahead) % len(self.signs)]) == ahead
            place = (place + self.way * ahead) % len(self.signs)
            starts.append(self.signs[place])

        return starts


if __name__ == "__main__":
    main()
