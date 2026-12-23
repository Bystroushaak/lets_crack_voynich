"""
Is the extra sign before the first word of a line a setting? Language B, lines inside paragraphs.

If it were, the hand would begin at a like place after a like sign: the second and third word of two lines with the
same sign would agree more often than those of two lines with different signs. The first word is left out, because the
sign goes with the word it stands on (E14). Pairs of lines are compared at the same distance in lines only, since near
lines are alike anyway. Control: the signs dealt again among the lines of a page, and more strictly among those whose
first word has the same last sign, because the ending of a word acts on the beginning of the next. Planted: every sign has its own short
list from which the two words are written.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts OMP_NUM_THREADS=1 python3 counts_line_mark.py
"""

import re
import argparse
import numpy as np
import writing
from box import sources
from functools import partial
from collections import Counter
from dataclasses import dataclass
from multiprocessing import Pool

WORD = re.compile(r"((?:qo|[oldry]|ch|sh|)[ktpf])(e*(?!h).+)")
EXTRA = ("d", "y", "s")
FEATURES = ("whole word", "first sign", "last sign", "tall sign", "run of e", "head", "tail")
FARTHEST = 8
LIST = 17
SHARES = (1.0, 0.5, 0.25)
PLANTS = 24


@dataclass(frozen=True)
class Line:
    page: int
    number: int
    extra: str
    first: str
    ending: str
    words: tuple[str, str]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=1000)
    args = parser.parse_args()

    with Pool(12) as pool:
        for reading in ("remotefox", "it"):
            lines = load_lines(reading)
            marked = [line for line in lines if line.extra]
            print(f"\nreading {reading}: {len(lines)} lines, {len(marked)} with an extra sign", end=" ")
            print(dict(Counter(line.extra for line in marked)))
            for name, chosen, signs in (
                ("extra sign d, y, s", marked, [line.extra for line in marked]),
                ("first sign, whatever it is", lines, [line.first for line in lines]),
            ):
                print(f"  {name}: agreement of words 2 and 3, same sign minus different, in points")
                jobs = [(chosen, signs, feature, args.rounds) for feature in FEATURES]
                for feature, (real, mean, reached) in zip(FEATURES, pool.starmap(judge, jobs), strict=True):
                    print(f"    {feature:11} {100 * real:+5.2f}  dealt {100 * mean:+5.2f}, {reached} of {args.rounds} reach it")
            print("  extra sign, dealt only among lines whose first word ends alike:")
            jobs = [
                (marked, [line.extra for line in marked], feature, args.rounds, places, True)
                for places in ((0,), (1,))
                for feature in FEATURES[:3]
            ]
            for job, (real, mean, reached) in zip(jobs, pool.starmap(judge, jobs), strict=True):
                print(
                    f"    word {job[4][0] + 2}, {job[2]:11} {100 * real:+5.2f}  dealt {100 * mean:+5.2f},"
                    f" {reached} of {args.rounds} reach it"
                )
            if reading == "remotefox":
                for share in SHARES:
                    found = pool.map(partial(judge_plant, marked, share), range(PLANTS))
                    seen = {f: sum(result[i] <= 2 for result in found) for i, f in enumerate(FEATURES)}
                    print(f"  planted in {share:.0%} of the lines, seen (2 of 200 or fewer): {seen}")


def load_lines(reading: str) -> list[Line]:
    pages = sources.pages(reading, language="B")
    inside = Counter(word.written for page in pages for line in page.lines() for word in line[1:])
    lines = []
    for number, page in enumerate(pages):
        count = 0
        for paragraph in page.paragraphs:
            for place, line in enumerate(paragraph):
                count += 1
                if place and len(line) > 3:
                    first = writing.split_signs(line[0].written)
                    rest = "".join(first[1:])
                    extra = first[0] if first[0] in EXTRA and inside[rest] >= 3 else ""
                    lines.append(Line(number, count, extra, first[0], first[-1], (line[1].written, line[2].written)))

    return lines


def find_feature(word: str, feature: str) -> str | None:
    signs = writing.split_signs(word)
    if feature in ("whole word", "first sign", "last sign"):
        return {"whole word": word, "first sign": signs[0], "last sign": signs[-1]}[feature]
    if not (match := WORD.fullmatch(word)):
        return None
    head, tail = match.groups()

    return {"tall sign": head[-1], "run of e": re.match("e*", tail)[0], "head": head, "tail": tail}[feature]


def judge(
    lines: list[Line],
    signs: list[str],
    feature: str,
    rounds: int,
    places: tuple[int, ...] = (0, 1),
    same_ending: bool = False,
) -> tuple[float, float, int]:
    """Return the difference in agreement, its mean for dealt signs and how many of these reach it."""
    rng = np.random.default_rng(1)
    pages = np.array([line.page for line in lines])
    numbers = np.array([line.number for line in lines])
    left, right = np.nonzero(np.triu(pages[:, None] == pages[None, :], 1))
    agree, known = np.zeros(len(left)), np.zeros(len(left))
    for place in places:
        values = [find_feature(line.words[place], feature) for line in lines]
        codes = np.unique([value or "" for value in values], return_inverse=True)[1]
        there = np.array([value is not None for value in values])
        both = there[left] & there[right]
        agree += both & (codes[left] == codes[right])
        known += both
    apart = np.minimum(numbers[right] - numbers[left], FARTHEST)
    usual = np.bincount(apart, agree, FARTHEST + 1) / np.maximum(np.bincount(apart, known, FARTHEST + 1), 1)
    excess = agree - known * usual[apart]
    codes = np.unique(signs, return_inverse=True)[1]

    def measure(dealt: np.ndarray) -> float:
        same = dealt[left] == dealt[right]
        return excess[same].sum() / known[same].sum() - excess[~same].sum() / known[~same].sum()

    real = measure(codes)
    endings = np.unique([line.ending if same_ending else "" for line in lines], return_inverse=True)[1]
    groups = pages * (endings.max() + 1) + endings
    order = np.argsort(groups, kind="stable")
    values = []
    for _ in range(rounds):
        dealt = np.empty_like(codes)
        dealt[order] = codes[np.lexsort((rng.random(len(codes)), groups))]
        values.append(measure(dealt))

    return real, float(np.mean(values)), int(np.sum(np.array(values) >= real))


def judge_plant(lines: list[Line], share: float, seed: int) -> list[int]:
    rng = np.random.default_rng(seed)
    stock = [word for line in lines for word in line.words]
    lists = {sign: rng.choice(stock, LIST) for sign in EXTRA}
    planted = [
        Line(line.page, line.number, line.extra, line.first, line.ending, tuple(map(str, rng.choice(lists[line.extra], 2))))
        if rng.random() < share
        else line
        for line in lines
    ]

    return [judge(planted, [line.extra for line in planted], feature, 200)[2] for feature in FEATURES]


if __name__ == "__main__":
    main()
