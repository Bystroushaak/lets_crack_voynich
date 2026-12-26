"""
Is the last word of a line that ends in `m` a word of its own line, closed with `am`?

Anchor (clean reading): f85r1.3 `tarar otedy opcheey ykdair chy qotedy qokchdy otedy cheol saiin otedam`, f85r1.2
`... otedy ... otedy chckhdy otam`, f85r1.29 `... okar otar otchy okam`, f85r1.30 `... otal otchdy otalom`,
f66r.74 `ydaiin shedy otchedy oteochey tolchedy lsheody otam`. Words in `-m` stand mainly at the right margin
(A32) and lines that end in them are no longer than others, so `m` is not a word squeezed into the last room.
The line looks as if the hand took a word that already stands in it, cut it and closed it with `am`.

Machine `ClosedAtMargin`: every word of the line is written out, and the last one is either written out or given
as "the word at place i, cut after n signs, closed with `am` / `om` / `m`". `write(*read(x)) == x` on every line.

Count, for the last word of every line, by its last sign (`m`, `y`, `n`, `l`, `r`, other):
- `head 2`, `head 3`: an earlier word of the line starts with the same two / three signs (bench as one sign);
- `stem` (last words in `m` only): the word without its closing `am` / `om` / `m` is the start of a longer
  earlier word of the line (stem of two signs or more).
Each against the same lines with the last words dealt among the lines of the page that end in the same kind of
word (so the last word keeps its place at the margin and its page, and only loses its own line). The same for the
word before the last, as a measure of how alike the words of one line are anyway. For the stems that find a
longer word in the line: how that word ends, against the deal.

Plants on a text whose last words are dealt (no tie to the line): plain; `closed` (with a share the last word of
an `m` line is an earlier word of the line that ends in `y` or `ar`, cut before that ending and closed with `am`).

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-26_lab_closed_at_margin/machine.py --reading zl
(`--reading it`; `--language A`; `--lines body` leaves out the first lines of paragraphs)
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import statistics
import functools
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

UNIT = re.compile(r"c[ktpf]h|ch|sh|.")
CLOSINGS = ("am", "om", "m")
KINDS = ("m", "y", "n", "l", "r")
REST = "other"
SAME = "="
CLEAN = ("f85r1", "f66r")
TURNS = 500
TAIL = 5
PLANTS = 8
PLANT_TURNS = 200
PLANT_TAIL = 2
SHARES = (0.1, 0.2)
CUT_ENDINGS = ("y", "ar")
SHOWN_ENDINGS = 8
COUNTS = ("head 2", "head 3", "stem")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--language", default="B", choices=("A", "B"))
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--lines", default="all", choices=("all", "body"))
    args = parser.parse_args()

    show_anchors()
    rows = lines_of(args.language, args.reading, args.lines == "body")
    check_both_ways(rows)
    rng = random.Random(26)
    report(rows, f"Currier {args.language} {args.reading.upper()}, lines {args.lines}", rng)
    show_plants(place_of(rows, -1), rng)


def show_anchors() -> None:
    for folio in CLEAN:
        for line in harness.load_clean(folio):
            words = [str(word) for word in line.words if str(word).isalpha()]
            if len(words) < 3 or not words[-1].endswith("m"):
                continue

            stem, _ = closed(words[-1])
            longer = [word for word in words[:-1] if len(stem) >= 2 and word.startswith(stem) and len(word) > len(stem)]
            print(f"{line.locus:10s} {words[-1]:10s} {' '.join(longer) or '-':24s} | {' '.join(words)}")


def check_both_ways(rows: list[Row]) -> None:
    machine = ClosedAtMargin()
    marks = 0
    for row in rows:
        before, last = machine.read(row.words)
        assert machine.write(before, last) == row.words
        marks += last[0] == SAME

    print(f"\nboth ways: ClosedAtMargin {len(rows)}/{len(rows)} lines, {marks} last words given as a word of the line")


def report(rows: list[Row], label: str, rng: random.Random) -> None:
    kinds = Counter(kind_of(row.words[-1]) for row in rows)
    print(
        f"\n== {label}: {len(rows)} lines; last word ends in " + ", ".join(f"{k} {n}" for k, n in kinds.most_common())
    )
    print("  word at             lines  count       seen   dealt           z   as high")
    for place, name in ((-1, "last"), (-2, "before last")):
        layout = place_of(rows, place)
        found = judged(layout, layout.words, TURNS, rng)
        lines = Counter(kind_of(word) for word in layout.words)
        for kind in (*KINDS, REST):
            for count in COUNTS:
                verdict = found.get((kind, count))
                if verdict is None:
                    continue

                print(
                    f"  {name:11s} -{kind:6s} {lines[kind]:5d}  {count:7s} {verdict.seen:7d}  {verdict.mean:6.1f} +- {verdict.spread:4.1f}"
                    f"  {verdict.z:+5.1f}  {verdict.high:4d}/{TURNS}"
                )

    show_endings(place_of(rows, -1), rng)


def show_endings(layout: Place, rng: random.Random) -> None:
    """
    For the `m` lines whose stem starts a longer word of the line: how that longer word goes on after the stem.
    """
    seen = endings_after_stem(layout, layout.words)
    dealt = Counter()
    for _ in range(TURNS):
        dealt.update(endings_after_stem(layout, dealt_words(layout, layout.words, rng)))

    print("  the longer word goes on after the stem with (seen / dealt mean):")
    for ending, count in seen.most_common(SHOWN_ENDINGS):
        print(f"    {ending:8s} {count:4d} / {dealt[ending] / TURNS:5.1f}")


def endings_after_stem(layout: Place, words: list[str]) -> Counter:
    out = Counter()
    for word, before in zip(words, layout.before):
        kind, _, _, stem = parts_of(word)
        if kind != "m" or len(stem) < 2:
            continue

        for other in before:
            if other.startswith(stem) and len(other) > len(stem):
                out[other[len(stem) :]] += 1
                break

    return out


def show_plants(layout: Place, rng: random.Random) -> None:
    print(
        f"  plants, {PLANTS} texts each (seen = at most {PLANT_TAIL} of {PLANT_TURNS} deals as high), last word in -m:"
    )
    print("  hand                     closed  head 2  head 3    stem   seen: head 2  head 3  stem")
    hands = [("plain dealt text", None, 0.0)]
    for ending in CUT_ENDINGS:
        for share in SHARES:
            hands.append((f"closed from -{ending} {share}", ending, share))

    for name, ending, share in hands:
        texts = []
        closed_words = []
        for _ in range(PLANTS):
            base = dealt_words(layout, layout.words, rng)
            planted, done = (base, 0) if ending is None else closed_from(layout, base, ending, share, rng)
            closed_words.append(done)
            texts.append(judged(layout, planted, PLANT_TURNS, rng, only=("m",)))

        above = [
            statistics.mean(text[("m", count)].seen - text[("m", count)].mean for text in texts) for count in COUNTS
        ]
        seen = [sum(text[("m", count)].high <= PLANT_TAIL for text in texts) for count in COUNTS]
        print(
            f"  {name:24s} {statistics.mean(closed_words):6.1f} "
            + " ".join(f"{value:+7.1f}" for value in above)
            + "          "
            + "     ".join(f"{count}/{PLANTS}" for count in seen)
        )


def judged(layout: Place, words: list[str], turns: int, rng: random.Random, only: tuple[str, ...] = ()) -> dict:
    kinds = only or (*KINDS, REST)
    seen = counted(layout, words, kinds)
    dealt = {key: [] for key in seen}
    for _ in range(turns):
        for key, value in counted(layout, dealt_words(layout, words, rng), kinds).items():
            dealt[key].append(value)

    return {
        key: Verdict(
            seen=value,
            mean=statistics.mean(dealt[key]),
            spread=statistics.pstdev(dealt[key]),
            high=sum(other >= value for other in dealt[key]),
        )
        for key, value in seen.items()
    }


def counted(layout: Place, words: list[str], kinds: tuple[str, ...]) -> dict[tuple[str, str], int]:
    """
    Lines whose word at the place shares its head with a word that stands before it in the line, by the kind of
    the word; for words in `m` also lines where the stem starts a longer word.
    """
    out = {(kind, count): 0 for kind in kinds for count in COUNTS[:2]}
    if "m" in kinds:
        out[("m", "stem")] = 0

    for word, (two, three), starts in zip(words, layout.heads, layout.starts):
        kind, head_two, head_three, stem = parts_of(word)
        if kind not in kinds:
            continue

        if head_two in two:
            out[(kind, "head 2")] += 1

        if head_three in three:
            out[(kind, "head 3")] += 1

        if kind == "m" and len(stem) >= 2 and stem in starts:
            out[("m", "stem")] += 1

    return out


def dealt_words(layout: Place, words: list[str], rng: random.Random) -> list[str]:
    """
    The words at the place dealt among the lines of the same page whose word there ends in the same kind of sign.
    """
    out = list(words)
    for members in layout.groups:
        moved = [words[number] for number in members]
        rng.shuffle(moved)
        for number, word in zip(members, moved):
            out[number] = word

    return out


def closed_from(
    layout: Place, words: list[str], ending: str, share: float, rng: random.Random
) -> tuple[list[str], int]:
    """
    A text where, with the given share, the last word of a line that ends in `m` is an earlier word of that line
    that ends in `ending`, cut before the ending and closed with `am`.
    """
    out = list(words)
    done = 0
    for number, before in enumerate(layout.before):
        if kind_of(words[number]) != "m":
            continue

        sources = [word for word in before if word.endswith(ending) and len(word) - len(ending) >= 2]
        if sources and rng.random() < share:
            source = rng.choice(sources)
            out[number] = source[: len(source) - len(ending)] + "am"
            done += 1

    return out, done


def place_of(rows: list[Row], place: int) -> Place:
    words, before, heads, starts = [], [], [], []
    groups: dict[tuple[str, str], list[int]] = {}
    for row in rows:
        earlier = row.words[:place]
        groups.setdefault((row.page, kind_of(row.words[place])), []).append(len(words))
        words.append(row.words[place])
        before.append(earlier)
        signs = [UNIT.findall(word) for word in earlier]
        heads.append(
            (
                frozenset("".join(found[:2]) for found in signs if len(found) >= 2),
                frozenset("".join(found[:3]) for found in signs if len(found) >= 3),
            )
        )
        starts.append(frozenset(word[:size] for word in earlier for size in range(2, len(word))))

    return Place(words=words, before=before, heads=heads, starts=starts, groups=list(groups.values()))


@functools.cache
def parts_of(word: str) -> tuple[str, str, str, str]:
    """
    Kind of the last sign, the first two and three signs (empty when the word is shorter), the stem.
    """
    signs = UNIT.findall(word)
    return (
        kind_of(word),
        "".join(signs[:2]) if len(signs) >= 2 else "",
        "".join(signs[:3]) if len(signs) >= 3 else "",
        closed(word)[0],
    )


def kind_of(word: str) -> str:
    return word[-1] if word[-1] in KINDS else REST


def closed(word: str) -> tuple[str, str]:
    for closing in CLOSINGS:
        if word.endswith(closing):
            return word[: len(word) - len(closing)], closing

    return word, ""


def lines_of(language: str, reading: str, body_only: bool) -> list[Row]:
    out = []
    for page, paragraph in paragraphs_of(language, reading):
        out.extend(Row(page, line) for line in (paragraph[1:] if body_only else paragraph))

    return out


def paragraphs_of(language: str, reading: str):
    if language == "B":
        for folio, paragraphs in sorted(harness.load_b(reading, min_words=3).items()):
            for paragraph in paragraphs:
                yield folio, [list(line.words) for line in paragraph]

        return

    harness.attach_voynich_box()
    from box import sources

    for page in sources.pages(reading=reading, kind="P"):
        if page.language != language:
            continue

        for paragraph in page.paragraphs:
            lines = [[word.written for word in line if word.written and word.written.isalpha()] for line in paragraph]
            yield page.name, [line for line in lines if len(line) >= 3]


class ClosedAtMargin:
    """
    The words of a line before the last are written out. The last word is written out, or given as an earlier word
    of the line (the nearest one that starts with its stem), cut after the stem and closed with `am`, `om` or `m`.
    """

    def read(self, words: list[str]) -> tuple[list[str], tuple]:
        before, last = words[:-1], words[-1]
        stem, closing = closed(last)
        if closing and stem:
            for place in range(len(before) - 1, -1, -1):
                if before[place].startswith(stem) and len(before[place]) > len(stem):
                    return before, (SAME, place, len(stem), closing)

        return before, (last,)

    def write(self, before: list[str], last: tuple) -> list[str]:
        if last[0] != SAME:
            return [*before, last[0]]

        _, place, cut, closing = last
        return [*before, before[place][:cut] + closing]


@dataclass(frozen=True)
class Row:
    page: str
    words: list[str]


@dataclass(frozen=True)
class Place:
    """
    The words at one place of the lines (last, or before last) and what stands before them in their lines.
    """

    words: list[str]
    before: list[list[str]]
    heads: list[tuple[frozenset, frozenset]]
    starts: list[frozenset]
    groups: list[list[int]]


@dataclass(frozen=True)
class Verdict:
    seen: int
    mean: float
    spread: float
    high: int

    @property
    def z(self) -> float:
        return (self.seen - self.mean) / self.spread if self.spread else 0.0


if __name__ == "__main__":
    main()
