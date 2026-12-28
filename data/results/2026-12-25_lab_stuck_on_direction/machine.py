"""
Is the one way of line starts down a paragraph made by a sign stuck in front of the word at a clash?

Anchor: f85r1.14 to 16 (clean reading) start with `darar`, `qokeeodain`, `shoiin`. Line starts step one way from
the start of the line above and remember no more than that line (`step_or_turning_disc`). Sticking a sign on is a
step that only goes one way: a hand whose word starts like the line above puts a sign in front of it (`qo...`
under `o...`), and nothing ever takes a sign off, so `o` stands above `q` more often than `q` above `o`.

- `StuckOn`: the hand has a word for the line start; when it starts like the written line above, the hand may
  stick the mark of that sign in front. The reader sees a mark followed by the sign the line above starts with
  and takes the mark off. `write(*read(lines)) == lines` on every paragraph body of every text used here.
- `StepDown` (control): the hand takes another word, one that starts some places on along a ring from the start
  above. Nothing is stuck on.

Counts, without a table of marks: a line is `stuck` when its second sign is the first sign of the line above and
its first sign is not. `taken off` reads every such line without its first sign. The one way of a table of line
starts is the sum, over the pairs of frequent signs, of the squared distance of "above minus below" from what the
same code gives on the first words dealt inside their paragraph bodies (so what taking off does to any text is
in the null as well).

Plants on the first words dealt inside the bodies: `StuckOn` sticks the commonest mark of the text on at every
clash (strength 1) or at every second one; `StepDown` at the strength that gives the one way of the text. A
planted `StuckOn` must lose its one way when the marks are taken off, a planted `StepDown` must keep it.

Run from the repository root:
timeout -s KILL 90 python3 -B data/results/2026-12-25_lab_stuck_on_direction/machine.py
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from itertools import pairwise
from collections import Counter

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

DEALS = 300
PLANTS = 12
PLANT_DRAWS = 100
STRENGTHS = (0.5, 0.35, 0.25, 0.15, 0.1, 0.07)
SHARES = (1.0, 0.5)

Word = tuple[str, ...]
Body = list[Word]


def main() -> None:
    parser = argparse.ArgumentParser(description="The one way of line starts with the stuck signs taken off.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    step = lab_machine("fable_astrolab", "2026-12-25_step_or_turning_disc", "step_or_turning_disc")
    for reading in ("zl", "it"):
        for language in ("B", "A"):
            rng = random.Random(f"{args.seed}/{reading}/{language}")
            draws = numpy.random.default_rng(rng.getrandbits(32))
            show(step, reading, language, first_words_of(step, language, reading), rng, draws)


def show(step, reading: str, language: str, bodies: list[Body], rng: random.Random, draws) -> None:
    starts = [[word[0] for word in body] for body in bodies]
    signs = step.frequent(starts)
    shape = step.shape_of(starts)
    first, second = codes_of(bodies, signs)
    order = step.ordered(signs, step.tables_of(first[None, :], shape.pairs[1], len(signs) + 1)[0])
    marks = marks_of(bodies)
    machine = StuckOn(marks)
    kept = sum(machine.write(*machine.read(body)) == body for body in bodies)
    print(
        f"{reading} {language}: {len(bodies)} paragraph bodies, {len(first)} lines; round trip StuckOn {kept}/{len(bodies)}; "
        f"marks of the text (sign above: sign stuck on) "
        + " ".join(f"{sign}:{mark}" for sign, mark in sorted(marks.items()))
    )

    own = measured(step, first[None, :], second[None, :], shape, len(signs))
    dealt = measured(step, *dealt_inside(first, second, shape, DEALS, draws), shape, len(signs))
    stuck_z = (own["stuck"][0] - dealt["stuck"].mean()) / dealt["stuck"].std()
    print(
        f"  stuck lines {int(own['stuck'][0])} against {dealt['stuck'].mean():.1f} +- {dealt['stuck'].std():.1f} dealt "
        f"(z {stuck_z:+.1f}, {int((dealt['stuck'] >= own['stuck'][0]).sum())}/{DEALS} as many); "
        + cells_of(bodies, signs)
    )
    for name in ("written", "taken off"):
        z, high = beyond(own[name][0], dealt[name], dealt[name + " both"])
        print(f"  one way, {name:9s}: z {z:+5.1f}, as high {high:3d}/{DEALS}")

    target = beyond(own["written"][0], dealt["written"], dealt["written both"])[0]
    pool: dict[str, list[Word]] = {}
    for body in bodies:
        for word in body:
            pool.setdefault(word[0], []).append(word)

    for share in SHARES:
        texts = []
        stuck = 0
        misread = 0
        for _ in range(PLANTS):
            text = []
            for body in bodies:
                base = rng.sample(body, len(body))
                flags = machine.flagged(base, share, rng)
                lines = machine.write(base, flags)
                if machine.write(*machine.read(lines)) != lines:
                    raise ValueError("StuckOn: a planted body does not come back")

                stuck += sum(flags)
                misread += sum(seen != meant for seen, meant in zip(machine.read(lines)[1], flags))
                text.append(lines)

            texts.append(text)

        summed(f"StuckOn at {share:4.2f} of clashes", scores(step, texts, signs, shape, draws))
        print(
            f"    the hand stuck {stuck / PLANTS:.0f} signs a text; the reader took {misread / PLANTS:.0f} more lines "
            f"a text for stuck where nothing was stuck"
        )

    best = None
    for strength in STRENGTHS:
        texts = [
            [stepped(rng.sample(body, len(body)), order, pool, strength, rng) for body in bodies] for _ in range(PLANTS)
        ]
        found = scores(step, texts, signs, shape, draws)
        miss = abs(float(numpy.median([score[0] for score in found])) - target)
        if best is None or miss < best[0]:
            best = (miss, strength, found)

    summed(f"StepDown at strength {best[1]:4.2f}  ", best[2])
    print(flush=True)


def summed(label: str, found: list[tuple[float, int, float, int]]) -> None:
    middle = numpy.median(numpy.array(found), axis=0)
    limit = PLANT_DRAWS // 100
    print(
        f"  planted {label}: written z {middle[0]:+5.1f} (at most 1 % in {sum(score[1] <= limit for score in found)}/{PLANTS}), "
        f"taken off z {middle[2]:+5.1f} (at most 1 % in {sum(score[3] <= limit for score in found)}/{PLANTS})"
    )


def scores(step, texts: list[list[Body]], signs: list[str], shape, draws) -> list[tuple[float, int, float, int]]:
    out = []
    for text in texts:
        first, second = codes_of(text, signs)
        own = measured(step, first[None, :], second[None, :], shape, len(signs))
        dealt = measured(step, *dealt_inside(first, second, shape, PLANT_DRAWS, draws), shape, len(signs))
        out.append(
            beyond(own["written"][0], dealt["written"], dealt["written both"])
            + beyond(own["taken off"][0], dealt["taken off"], dealt["taken off both"])
        )

    return out


class StuckOn:
    """
    The hand has a word for the line start. When the word starts like the written line above and the flag says so,
    the hand sticks the mark of that sign in front. The reader takes a mark off when the sign after it is the sign
    the line above starts with.
    """

    def __init__(self, marks: dict[str, str]) -> None:
        self.marks = marks

    def read(self, lines: Body) -> tuple[Body, list[bool]]:
        words = []
        flags = []
        for at, line in enumerate(lines):
            above = lines[at - 1][0] if at else None
            stuck = above is not None and len(line) > 1 and line[1] == above and line[0] == self.marks.get(above)
            words.append(line[1:] if stuck else line)
            flags.append(stuck)

        return words, flags

    def write(self, words: Body, flags: list[bool]) -> Body:
        lines: Body = []
        for word, stuck in zip(words, flags):
            lines.append((self.marks[lines[-1][0]], *word) if stuck else word)

        return lines

    def flagged(self, base: Body, share: float, rng: random.Random) -> list[bool]:
        """
        Where a hand that sticks a mark on at the share of its clashes would stick one writing these words.
        """
        flags = []
        above = None
        for word in base:
            stuck = above is not None and word[0] == above and above in self.marks and rng.random() < share
            flags.append(stuck)
            above = self.marks[above] if stuck else word[0]

        return flags


def stepped(base: Body, ring: list[str], pool: dict[str, list[Word]], strength: float, rng: random.Random) -> Body:
    """
    The control: with the strength the hand takes another word, one that starts one or two places on along the
    ring from the start of the line above.
    """
    place = {sign: number for number, sign in enumerate(ring)}
    lines: Body = []
    for word in base:
        if lines and lines[-1][0] in place and rng.random() < strength:
            word = rng.choice(pool[ring[(place[lines[-1][0]] + rng.choice((1, 2))) % len(ring)]])

        lines.append(word)

    return lines


def measured(step, first: numpy.ndarray, second: numpy.ndarray, shape, signs: int) -> dict[str, numpy.ndarray]:
    """
    For every text the number of stuck lines and "above minus below" over the pairs of frequent signs, as written
    and with the stuck signs taken off.
    """
    upper, lower = shape.pairs[1]
    stuck = (second[:, lower] == first[:, upper]) & (first[:, lower] != first[:, upper]) & (first[:, upper] < signs)
    taken = first.copy()
    taken[:, lower] = numpy.where(stuck, second[:, lower], first[:, lower])
    out = {"stuck": stuck.sum(axis=1)}
    pairs = numpy.triu(numpy.ones((signs, signs), dtype=bool), 1)
    for name, texts in (("written", first), ("taken off", taken)):
        table = step.tables_of(texts, shape.pairs[1], signs + 1)[:, :signs, :signs]
        out[name] = (table - table.transpose(0, 2, 1))[:, pairs]
        out[name + " both"] = (table + table.transpose(0, 2, 1))[:, pairs]

    return out


def beyond(own: numpy.ndarray, found: numpy.ndarray, both: numpy.ndarray) -> tuple[float, int]:
    """
    How far "above minus below" stands from what the dealt texts give, summed over the pairs that are seen at
    least five times in the dealt texts; as z against the same sum for every dealt text, and how many reach it.
    """
    counted = both.mean(axis=0) >= 5
    middle = found.mean(axis=0)
    spread = numpy.maximum(found.std(axis=0), 1.0)
    value = float((((own - middle) / spread) ** 2)[counted].sum())
    values = (((found - middle) / spread) ** 2)[:, counted].sum(axis=1)

    return float((value - values.mean()) / values.std()), int((values >= value).sum())


def dealt_inside(first: numpy.ndarray, second: numpy.ndarray, shape, count: int, draws) -> tuple[numpy.ndarray, ...]:
    order = numpy.argsort(shape.body[None, :] + draws.random((count, len(first))), axis=1)

    return first[order], second[order]


def codes_of(bodies: list[Body], signs: list[str]) -> tuple[numpy.ndarray, numpy.ndarray]:
    """
    The first and the second sign of every line as the place of the sign among the frequent ones; any other sign
    and a missing second sign get places of their own, so they never look like a frequent sign.
    """
    place = {sign: number for number, sign in enumerate(signs)}
    first = [place.get(word[0], len(signs)) for body in bodies for word in body]
    second = [
        place.get(word[1], len(signs) + 1) if len(word) > 1 else len(signs) + 2 for body in bodies for word in body
    ]

    return numpy.array(first), numpy.array(second)


def marks_of(bodies: list[Body]) -> dict[str, str]:
    """
    For every sign the sign that most often stands in front of it in a stuck line under a line starting with it.
    """
    found: dict[str, Counter] = {}
    for body in bodies:
        for above, line in pairwise(body):
            if len(line) > 1 and line[1] == above[0] and line[0] != above[0]:
                found.setdefault(above[0], Counter())[line[0]] += 1

    return {sign: counts.most_common(1)[0][0] for sign, counts in found.items()}


def cells_of(bodies: list[Body], signs: list[str]) -> str:
    found = Counter()
    for body in bodies:
        for above, line in pairwise(body):
            if len(line) > 1 and line[1] == above[0] and line[0] != above[0] and above[0] in signs:
                found[f"{line[0]}+{above[0]} under {above[0]}"] += 1

    return "most: " + ", ".join(f"{cell} {count}" for cell, count in found.most_common(6))


def first_words_of(step, language: str, reading: str) -> list[Body]:
    """
    The first word of every line of every paragraph of the language as its signs, the first line of the paragraph
    left out.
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
        words = [
            [tuple(step.TOKEN.findall(word)) for word in line if step.TOKEN.findall(word)] for line in paragraph[1:]
        ]
        body = [line[0] for line in words if line]
        if len(body) > 1:
            out.append(body)

    return out


def lab_machine(agent: str, run: str, name: str):
    path = LAB_ROOT.parent / f"{run[:10]}_lab_{run[11:]}" / "machine.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
