"""
Does the end of a paragraph come back inside paragraphs?

Anchor: f85r1.5 to f85r1.7. The paragraph ends `... shey pchey qokeey chor ol shedy` and the next one opens with
`pchedy`; inside lines the same page writes `tchedy kchedy` and `kedy tedy`. The run `q_needs_a_follower` found
that `q` thins out over the last three words of a paragraph. If that is the trace of a unit of text that ends, the
same thinning should stand before words inside lines that look like the first word of a paragraph (a bare gallows
in front).

Machine: `WindDown`. The message is units of words without `q`; the writer marks wanted words with `q`, except
that near the end of a unit it leaves the mark off with the rates measured at paragraph ends; the reader drops
every `q`. `read(write(x)) == x` on every line.

Measure: share of `q` words one, two and three words before a marker word inside a line.

Null: words from inside lines that follow a word with the same last sign and bench, have the same length, and
themselves end in the same two signs and carry the same bench (what the seam hands to the next word).

Check: a text with the seam and nothing else (every next word drawn from the words that follow the same last
sign and bench) must stay silent; the same text with unit ends written by the machine before every marker must
be seen.

Run from the repository root: python3 -B data/results/2026-12-27_lab_ends_inside_paragraphs/machine.py --reading zl
"""

import re
import sys
import random
import argparse
import itertools
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"))

import harness

MARK = "q"
ENDS = "ynrlmsod"
BENCH_WITH_GALLOWS = re.compile(r"c[ktpf]h")
OPEN_GALLOWS = re.compile(r"o[ktpf]")
MIN_WORDS = 5
MIN_POOL = 5
MIN_SAMPLE = 20
DEALS = 300
CHECKS = 10
CHECK_DEALS = 100
REACH = 3
KEPT = (0.36, 0.71, 0.76)
MARKERS = ("p or f first", "t or k first", "o and a gallows first", "bench first", "q first")
START_LIKE = ("p or f first", "t or k first")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--language", default="B", choices=("A", "B"))
    args = parser.parse_args()

    rng = random.Random(20261227)
    lines, openers = load_lines(args.reading, args.language)
    print(f"reading {args.reading}, language {args.language}: {len(lines)} whole lines inside paragraphs")
    show_openers(openers)
    check_both_ways(lines, rng)
    check_the_test(lines, rng)
    show_before_markers("manuscript", lines, rng, DEALS)


def show_openers(openers: list[str]) -> None:
    kinds = Counter(marker_of(word) for word in openers)
    print(f"\nfirst words of paragraphs: {len(openers)}")
    print(
        "  " + ", ".join(f"{kind or 'other'} {100 * count / len(openers):.1f} %" for kind, count in kinds.most_common())
    )


def check_both_ways(lines: list[list[str]], rng: random.Random) -> None:
    machine = WindDown(MARK, KEPT)
    for line in lines:
        plain = machine.read(line)
        wanted = [word.startswith(MARK) for word in line]
        ends = [index for index, word in enumerate(line) if marker_of(word) in START_LIKE]
        assert machine.read(machine.write(plain, wanted, ends, rng)) == plain

    print(f"\nboth ways: {len(lines)} lines read back without the mark, all of them")


def check_the_test(lines: list[list[str]], rng: random.Random) -> None:
    """
    Texts with the seam alone, and the same texts with unit ends written before every start-like word.
    """
    followers = followers_of(lines)
    machine = WindDown(MARK, KEPT)
    found: dict[tuple[str, str, int], list[float]] = {}
    for _ in range(CHECKS):
        chained = [chain_of(line, followers, rng) for line in lines]
        ended = []
        for line in chained:
            wanted = [word.startswith(MARK) for word in line]
            ends = [index for index, word in enumerate(line) if marker_of(word) in START_LIKE]
            ended.append(machine.write(machine.read(line), wanted, ends, rng))

        for name, text in (("seam alone", chained), ("unit ends written", ended)):
            pools = pools_of(text)
            for marker in ("start-like", "bench first"):
                for back in range(1, REACH + 1):
                    chosen = before_markers(text, marker, back)
                    found.setdefault((name, marker, back), []).append(against_deals(chosen, pools, rng, CHECK_DEALS)[3])

    print(f"\ncheck of the test: {CHECKS} texts of the size of the manuscript, z of the share of q words")
    print(f"  {'text':20s} {'marker':14s} " + " ".join(f"{back} before: mean, spread" for back in range(1, REACH + 1)))
    for name in ("seam alone", "unit ends written"):
        for marker in ("start-like", "bench first"):
            cells = [found[(name, marker, back)] for back in range(1, REACH + 1)]
            print(
                f"  {name:20s} {marker:14s} "
                + " ".join(f"{statistics.mean(cell):+13.1f} {statistics.stdev(cell):7.1f}" for cell in cells)
            )


def show_before_markers(name: str, lines: list[list[str]], rng: random.Random, deals: int) -> None:
    pools = pools_of(lines)
    print(f"\n{name}: share of q words before a marker word inside a line, percent, dealt, z")
    print(f"  {'marker':24s} " + " ".join(f"{str(back) + ' before':>32s}" for back in range(1, REACH + 1)))
    for marker in ("start-like", *MARKERS):
        row = f"  {marker:24s} "
        for back in range(1, REACH + 1):
            chosen = before_markers(lines, marker, back)
            if len(chosen) < MIN_SAMPLE:
                row += f" {len(chosen):5d}: {'too few':>24s} "
                continue

            seen, mean, _, z = against_deals(chosen, pools, rng, deals)
            row += f" {len(chosen):5d}: {seen:5.1f} vs {mean:5.1f}  z {z:+5.1f} "

        print(row)


def against_deals(
    chosen: list[tuple[str, str]], pools: dict[tuple, list[str]], rng: random.Random, deals: int
) -> tuple[float, float, float, float]:
    drawn_from = [pool_for(before, word, pools) for before, word in chosen]
    seen = marked_share([word for _, word in chosen])
    dealt = [marked_share([rng.choice(pool) for pool in drawn_from]) for _ in range(deals)]
    mean = statistics.mean(dealt)
    spread = statistics.stdev(dealt) or 1.0
    return seen, mean, spread, (seen - mean) / spread


def before_markers(lines: list[list[str]], marker: str, back: int) -> list[tuple[str, str]]:
    """
    The word `back` places before every marker word, with the word before it.
    """
    wanted = START_LIKE if marker == "start-like" else (marker,)
    return [
        (line[index - back - 1], line[index - back])
        for line in lines
        for index in range(back + 1, len(line))
        if marker_of(line[index]) in wanted
    ]


def pool_for(before: str, word: str, pools: dict[tuple, list[str]]) -> list[str]:
    for key in keys_of(before, word):
        if len(pools.get(key, ())) >= MIN_POOL:
            return pools[key]

    return pools[("all",)]


def pools_of(lines: list[list[str]]) -> dict[tuple, list[str]]:
    pools: dict[tuple, list[str]] = {}
    for line in lines:
        for before, word in itertools.pairwise(line[:-1]):
            for key in keys_of(before, word):
                pools.setdefault(key, []).append(word)

    return pools


def keys_of(before: str, word: str) -> tuple[tuple, ...]:
    size = len(word)
    handed = (word[-2:], bench_of(word))
    return (
        ("full", size, end_of(before), bench_of(before), *handed),
        ("no bench before", size, end_of(before), *handed),
        ("own", size, *handed),
        ("handed", *handed),
        ("all",),
    )


def followers_of(lines: list[list[str]]) -> dict[tuple[str, str], list[str]]:
    followers: dict[tuple[str, str], list[str]] = {}
    for line in lines:
        for before, word in itertools.pairwise(line):
            for key in ((end_of(before), bench_of(before)), (end_of(before), ""), ("", "")):
                followers.setdefault(key, []).append(word)

    return followers


def chain_of(line: list[str], followers: dict[tuple[str, str], list[str]], rng: random.Random) -> list[str]:
    chained = [line[0]]
    while len(chained) < len(line):
        end = end_of(chained[-1])
        keys = ((end, bench_of(chained[-1])), (end, ""), ("", ""))
        chained.append(rng.choice(next(followers[key] for key in keys if key in followers)))

    return chained


def load_lines(reading: str, language: str) -> tuple[list[list[str]], list[str]]:
    """
    Whole lines of the language that are neither the first nor the last line of a paragraph, and the first words
    of paragraphs.
    """
    harness.attach_voynich_box()
    from box import sources

    lines = []
    openers = []
    for page in sources.pages(reading=reading, kind="P"):
        if page.language != language:
            continue

        for paragraph in page.paragraphs:
            words = [[word for word in line if word.written and word.written.isalpha()] for line in paragraph]
            if len(words) >= 2 and words[0]:
                openers.append(words[0][0].written)

            for line in words[1:-1]:
                if len(line) >= MIN_WORDS and len({word.part for word in line}) == 1:
                    lines.append([word.written for word in line])

    return lines, openers


def marker_of(word: str) -> str:
    if word.startswith(MARK):
        return "q first"

    if word[0] in "pf":
        return "p or f first"

    if word[0] in "tk":
        return "t or k first"

    if OPEN_GALLOWS.match(word):
        return "o and a gallows first"

    return "bench first" if word.startswith(("ch", "sh")) else ""


def marked_share(words: list[str]) -> float:
    return 100 * sum(word.startswith(MARK) for word in words) / len(words)


def end_of(before: str) -> str:
    return before[-1] if before[-1] in ENDS else "other"


def bench_of(before: str) -> str:
    if "sh" in before:
        return "sh"

    if BENCH_WITH_GALLOWS.search(before):
        return "cxh"

    return "ch" if "ch" in before else "none"


@dataclass(frozen=True)
class WindDown:
    mark: str
    kept: tuple[float, ...]

    def write(self, plain: list[str], wanted: list[bool], starts: list[int], rng: random.Random) -> list[str]:
        """
        `starts` are the places where a new unit begins; the words right before them wind the unit down.
        """
        written = [self.mark + word if wish else word for word, wish in zip(plain, wanted)]
        for start in starts:
            for back, kept in enumerate(self.kept, start=1):
                if start - back >= 0 and rng.random() >= kept:
                    written[start - back] = plain[start - back]

        return written

    def read(self, written: list[str]) -> list[str]:
        return [word.removeprefix(self.mark) for word in written]


if __name__ == "__main__":
    main()
