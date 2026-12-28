"""
M105: does the hand carry the length of the run of `e` over a line break (M101)?

Machine `HeldRun`: the first word of a line takes the run length of the last word of the line above
with a given chance, otherwise its own. Read back, every such word is `same as held` or a new length.
"""

from __future__ import annotations

import re
import sys
import random
from pathlib import Path
from collections import defaultdict
from dataclasses import replace
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"))

import harness

DEALS = 300
HELD = "="


@dataclass(frozen=True)
class Word:
    folio: str
    skeleton: str
    run: int | None


Pair = tuple[int, int]


def main(reading: str) -> None:
    words, places = load(reading)
    over_break = places["last > first below"]
    check_round_trip(words, over_break)
    print(f"== {reading}: both words have `e`, skeletons differ; pairs with the same length (1 or 2+)")
    for place, pairs in places.items():
        print(f"  {place:27} {describe(words, pairs)}")

    for share in (0.0, 0.15, 0.3):
        ranks = [rank(plant(words, over_break, share, seed), over_break, "skeleton", 60)[2] for seed in range(12)]
        print(f"  PLANT held over the break {share:.0%}: seen {sum(r == 0 for r in ranks)}/12")


def load(reading: str) -> tuple[list[Word], dict[str, list[Pair]]]:
    words: list[Word] = []
    places: dict[str, list[Pair]] = defaultdict(list)
    for folio, paragraphs in harness.load_b(reading).items():
        for paragraph in paragraphs:
            lines = []
            for line in paragraph:
                lines.append(range(len(words), len(words) + len(line.words)))
                words += [cut_run(folio, w) for w in line.words]

            body = lines[1:]
            for line in body:
                places["neighbours in the line"] += list(zip(line, line[1:]))
            for above, line in zip(body, body[1:]):
                places["last > first below"].append((above[-1], line[0]))
                places["last > second below"].append((above[-1], line[1]))
                places["last but one > first below"].append((above[-2], line[0]))
                places["first > first below"].append((above[0], line[0]))
                places["last > last below"].append((above[-1], line[-1]))
    return words, places


def cut_run(folio: str, word: str) -> Word:
    match = re.search("ee+", word) or re.search("e", word)
    if match is None:
        return Word(folio, word, None)

    return Word(folio, word[: match.start()] + "E" + word[match.end() :], min(len(match[0]), 2))


def describe(words: list[Word], pairs: list[Pair]) -> str:
    cells = []
    for null in ("folio", "skeleton"):
        real, mean, above, deviation = rank(words, pairs, null, DEALS)
        cells.append(f"dealt by {null}: {mean:.1f} z {(real - mean) / deviation:+.1f} {above}/{DEALS}")
    return f"{real}/{len(usable(words, pairs))} | " + " | ".join(cells)


def rank(words: list[Word], pairs: list[Pair], null: str, deals: int) -> tuple[int, float, int, float]:
    """Deal run lengths among the words with `e` of one folio, or of one folio and one skeleton."""
    kept = usable(words, pairs)
    groups = group(words, null)
    runs = [w.run for w in words]
    real = sum(runs[a] == runs[b] for a, b in kept)
    rng = random.Random(4)
    dealt = []
    for _ in range(deals):
        for members in groups:
            own = [words[i].run for i in members]
            rng.shuffle(own)
            for i, run in zip(members, own):
                runs[i] = run
        dealt.append(sum(runs[a] == runs[b] for a, b in kept))

    mean = sum(dealt) / deals
    deviation = (sum((d - mean) ** 2 for d in dealt) / deals) ** 0.5
    return real, mean, sum(d >= real for d in dealt), deviation


def usable(words: list[Word], pairs: list[Pair]) -> list[Pair]:
    return [(a, b) for a, b in pairs if words[a].run and words[b].run and words[a].skeleton != words[b].skeleton]


def group(words: list[Word], null: str) -> list[list[int]]:
    groups: dict[tuple, list[int]] = defaultdict(list)
    for index, word in enumerate(words):
        if word.run:
            groups[(word.folio, word.skeleton if null == "skeleton" else "")].append(index)
    return [members for members in groups.values() if len(members) > 1]


def plant(words: list[Word], pairs: list[Pair], share: float, seed: int) -> list[Word]:
    """Deal the runs within folio and skeleton, then let the hand hold the run over the break."""
    rng = random.Random(seed)
    dealt = words[:]
    for members in group(words, "skeleton"):
        own = [words[i].run for i in members]
        rng.shuffle(own)
        for i, run in zip(members, own):
            dealt[i] = replace(words[i], run=run)

    kept = usable(dealt, pairs)
    return write(dealt, kept, [HELD if rng.random() < share else dealt[b].run for _, b in kept])


def write(words: list[Word], pairs: list[Pair], message: list) -> list[Word]:
    out = words[:]
    for (above, below), run in zip(pairs, message):
        out[below] = replace(out[below], run=out[above].run if run == HELD else run)
    return out


def read(words: list[Word], pairs: list[Pair]) -> list:
    return [HELD if words[a].run == words[b].run else words[b].run for a, b in pairs]


def check_round_trip(words: list[Word], pairs: list[Pair]) -> None:
    kept = usable(words, pairs)
    assert write(words, kept, read(words, kept)) == words


if __name__ == "__main__":
    main(sys.argv[1])
