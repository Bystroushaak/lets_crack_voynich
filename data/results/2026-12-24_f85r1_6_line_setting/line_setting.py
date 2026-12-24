"""
The first sign of a line as the setting of the wheel: does a line's own setting cut more of its words?

Question  On f85r1 the first word of a line is mostly an ordinary word with one more sign in front: `t|chedy`,
          `r|oraiin`, `t|sheed`, `y|dair`, `k|chedar`. The signs in front, `y t o r d s k`, are signs of the row
          of seventeen. RemoteFox, 13 Dec 2026: a sign at the start of a line that sets something; his reading of
          the beaks: the beak of ring 3 points at the row. Put together: the first sign of a line names the row
          sign the beak is turned to, and the line is written at that turn.
Machine   discs 12|34. The setting of a line is its first sign, a place of the row (0 to 16). The inner disc
          (rings 3, 4) is turned until the beak points at one of the four copies of that sign. A word is one
          piece of ring 1 and one piece of ring 3 or 4 under one thread at that turn, in either order
          (box.wheel.compose pieces: a whole item or one cut). The letter of a word is the row sign under the
          thread.
Writer    write_line(setting, letters): the setting sign, then for every letter a word that is cut at that
          setting with the thread on that letter and on no other.
Reader    read_line(setting, words): the letters back; assert read_line(write_line(x)) == x for every setting.
Measure   own: words of the lines that can be cut at the line's own setting. The first word is left out
          (--first out), because the sign in front goes with the kind of its word (E14); --first in counts it
          without its first sign.
Null      the settings dealt among the lines of the same page, --shuffles times, same code; and the same dealt
          only among lines of the page whose first word ends in the same sign, because the ending of a word acts
          on the beginning of the next (I669). Both controls stay inside the text. Beside them --dealt N wheels
          with the items of rings 1, 3, 4 dealt among places of as many signs (box.wheel.dealt_items, matched);
          they say whether the drawn inscriptions matter.
Check     --plants N texts for each share: in that share of the words the word is replaced by a word of
          language B that the machine cuts at the setting of its line; the lines and their settings stay.
Lines     language B, lines inside paragraphs (the first line of a paragraph is left out, I255). --reading
          remotefox: his reading where he has one, ZL elsewhere; zl; it. --lines all: every line whose first
          sign is a row sign. --lines extra: only lines whose first word without that sign is a word of
          language B.
Merged    `f` and `p` of place 9 are one setting; a bench with a gallows is one unit that is not on the wheel.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 results/2026-12-24_f85r1_6_line_setting/line_setting.py --dealt 20 --plants 20
"""

from __future__ import annotations

import random
import argparse
import statistics
import multiprocessing
from collections import Counter
from collections import defaultdict
from dataclasses import dataclass
from concurrent.futures import ProcessPoolExecutor

from box import wheel
from box import sources
from box.wheel import compose
from box.wheel import dealt_items

Letters = tuple[str, ...]
Cuts = dict[Letters, dict[int, set[int]]]

LAYOUT = "12|34"
DRAWN = 0
ROW = 2
OUTER = 1
INNER = (3, 4)
QUARTER = 17
WORKERS = 2
ANCHORS = ("f85r1.5", "f85r1.6")
SHARES = (0.5, 0.25, 0.1, 0.05)
PLANT_SHUFFLES = 200


def main() -> None:
    args = parse_args()
    jobs = [
        Job(seed, args.beak, args.lines, args.reading, args.first, args.shuffles, args.plants)
        for seed in [DRAWN, *range(1, args.dealt + 1)]
    ]

    with ProcessPoolExecutor(
        max_workers=args.workers, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1
    ) as pool:
        counted = list(pool.map(count, jobs))

    drawn, others = counted[0], counted[1:]
    print(
        f"beak {args.beak}, lines {args.lines}, reading {args.reading}, first word {args.first}: "
        f"{drawn.lines} lines, {drawn.words} words"
    )
    print(f"drawn wheel: {drawn.cut} words can be cut at some setting; at the line's own setting {drawn.own}")
    for label, null in (("the page", drawn.page), ("the page and the ending of the first word", drawn.ending)):
        print(
            f"  settings dealt inside {label}: {null.mean:.1f} (sd {null.spread:.1f}), {null.reach} of "
            f"{args.shuffles} reach it; z {null.z(drawn.own):+.2f}"
        )
    print(
        f"round trip: {drawn.settings} of {QUARTER} settings write a line; letters a setting can write, mean {drawn.alphabet:.1f}"
    )
    for line in drawn.shown:
        print("  " + line)

    for line in drawn.planted:
        print(line)

    if others:
        scores = [one.z for one in others]
        print(
            f"dealt {len(scores)}x, z of the own setting: mean {statistics.mean(scores):+.2f}, min {min(scores):+.2f}, "
            f"max {max(scores):+.2f}; {sum(score >= drawn.z for score in scores)} reach {drawn.z:+.2f}"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--beak", default="3:v", help="ring:item of the beak that is set, 3:v, 3:vo or 4:v")
    parser.add_argument("--lines", choices=("all", "extra"), default="all")
    parser.add_argument("--reading", choices=("remotefox", "zl", "it"), default="remotefox")
    parser.add_argument("--first", choices=("out", "in"), default="out", help="is the first word of a line counted")
    parser.add_argument("--dealt", type=int, default=20)
    parser.add_argument("--shuffles", type=int, default=1000)
    parser.add_argument("--plants", type=int, default=0, help="planted texts for each share")
    parser.add_argument("--workers", type=int, default=WORKERS)
    return parser.parse_args()


def count(job: Job) -> Counted:
    """The counts for one wheel: the drawn one (seed DRAWN) or the one dealt by the seed. One wheel per process."""
    row = sources.wheel.glyphs(ROW)
    signs = [middle(sign.start, sign.end) for sign in row]
    ring, text = job.beak.split(":")
    beak = next(middle(item.start, item.end) for item in sources.wheel.glyphs(int(ring)) if item.text == text)
    if job.seed != DRAWN:
        dealt_items.install(job.seed, matched=True)

    pieces = compose.pieces(wheel.Wheel(discs=LAYOUT, stacked=False), sides=(compose.FRONT,))
    outer = [piece for piece in pieces if piece.ring == OUTER]
    inner = [piece for piece in pieces if piece.ring in INNER]
    turns = [(sign - beak) % 360 for sign in signs]
    cuts = cuts_of(outer, inner, signs, turns)

    readable = readable_of(cuts)
    settings = alphabet = 0
    for setting in range(QUARTER):
        letters = sorted(readable[setting])
        if not letters:
            continue

        assert read_line(setting, write_line(setting, letters, readable), cuts) == letters, setting
        settings += 1
        alphabet += len(letters)

    places = {sign.text: place for place, sign in enumerate(row[:QUARTER])}
    places["p"] = places["f"]
    lines, vocabulary = lines_of(job, places)
    rng = random.Random(2026)
    own, page = judge(lines, cuts, job.shuffles, rng, by_ending=False)
    _, ending = judge(lines, cuts, job.shuffles, rng, by_ending=True)

    shown: list[str] = []
    planted: list[str] = []
    if job.seed == DRAWN:
        shown = [show(line, cuts, row) for line in lines if line.locus in ANCHORS]
        planted = [report_plants(lines, cuts, vocabulary, share, job.plants, rng) for share in SHARES if job.plants]

    return Counted(
        lines=len(lines),
        words=sum(len(line.words) for line in lines),
        cut=sum(any(reading in cuts for reading in word) for line in lines for word in line.words),
        own=own,
        page=page,
        ending=ending,
        settings=settings,
        alphabet=alphabet / settings if settings else 0.0,
        shown=tuple(shown),
        planted=tuple(planted),
    )


def cuts_of(outer: list, inner: list, signs: list[float], turns: list[float]) -> Cuts:
    """For every word of one outer and one inner piece: the settings that cut it, and the letters under the thread."""
    cuts: Cuts = defaultdict(lambda: defaultdict(set))
    for first in outer:
        for second in inner:
            for outer_arc in first.arcs:
                for inner_arc in second.arcs:
                    found = threads(outer_arc, inner_arc, signs, turns)
                    if not found:
                        continue

                    for front in first.readings:
                        for back in second.readings:
                            for word in (front + back, back + front):
                                for setting, letter in found:
                                    cuts[word][setting].add(letter)
    return cuts


def threads(
    outer_arc: tuple[float, float], inner_arc: tuple[float, float], signs: list[float], turns: list[float]
) -> set[tuple[int, int]]:
    """The settings at which the two arcs share a ray, each with the row sign under the middle of what they share."""
    turn = (middle(*outer_arc) - middle(*inner_arc)) % 360
    half_outer, half_inner = width(*outer_arc) / 2, width(*inner_arc) / 2

    found = set()
    for place, own in enumerate(turns):
        offset = (own - turn + 180) % 360 - 180
        if abs(offset) > half_outer + half_inner:
            continue

        low = max(-half_outer, -offset - half_inner)
        high = min(half_outer, -offset + half_inner)
        thread = (middle(*outer_arc) + (low + high) / 2) % 360
        found.add((place % QUARTER, nearest(thread, signs) % QUARTER))
    return found


def readable_of(cuts: Cuts) -> dict[int, dict[int, list[Letters]]]:
    """For every setting and letter the words that are cut there with the thread on that letter and no other."""
    readable: dict[int, dict[int, list[Letters]]] = {setting: defaultdict(list) for setting in range(QUARTER)}
    for word, by_setting in sorted(cuts.items()):
        for setting, letters in by_setting.items():
            if len(letters) == 1:
                readable[setting][next(iter(letters))].append(word)
    return readable


def write_line(setting: int, letters: list[int], readable: dict[int, dict[int, list[Letters]]]) -> list[Letters]:
    return [readable[setting][letter][0] for letter in letters]


def read_line(setting: int, words: list[Letters], cuts: Cuts) -> list[int]:
    letters = []
    for word in words:
        found = cuts[word][setting]
        assert len(found) == 1, (setting, word, found)
        letters.append(next(iter(found)))
    return letters


def lines_of(job: Job, places: dict[str, int]) -> tuple[list[Line], Counter[Letters]]:
    """The lines inside paragraphs whose first sign is a row sign, and how often every word stands in language B."""
    inside = []
    vocabulary: Counter[Letters] = Counter()
    for page in sources.pages(job.reading, language="B"):
        for word in page.words():
            vocabulary[word.readings()[0]] += 1
        for paragraph in page.paragraphs:
            inside.extend((page.name, line) for line in paragraph[1:] if line)

    lines = []
    for page, found in inside:
        first = found[0].readings()
        if first[0][0] not in places:
            continue

        rest = tuple(reading[1:] for reading in first if len(reading) > 1)
        if job.lines == "extra" and not any(reading in vocabulary for reading in rest):
            continue

        words = [word.readings() for word in found[1:]]
        if job.first == "in" and rest:
            words.insert(0, rest)
        lines.append(Line(page, found[0].locus, places[first[0][0]], first[0][-1], tuple(words)))
    return lines, vocabulary


def judge(lines: list[Line], cuts: Cuts, shuffles: int, rng: random.Random, by_ending: bool) -> tuple[int, Null]:
    """Words cut at the own setting, and the same with the settings dealt among like lines of each page."""
    table = [
        [
            sum(any(setting in cuts.get(reading, ()) for reading in word) for word in line.words)
            for setting in range(QUARTER)
        ]
        for line in lines
    ]
    own = sum(row[line.setting] for row, line in zip(table, lines))

    alike: dict[tuple[str, str], list[int]] = defaultdict(list)
    for index, line in enumerate(lines):
        alike[(line.page, line.ending if by_ending else "")].append(index)

    dealt = []
    for _ in range(shuffles):
        total = 0
        for indexes in alike.values():
            settings = [lines[index].setting for index in indexes]
            rng.shuffle(settings)
            total += sum(table[index][setting] for index, setting in zip(indexes, settings))
        dealt.append(total)

    return own, Null(statistics.mean(dealt), statistics.pstdev(dealt), sum(total >= own for total in dealt))


def report_plants(
    lines: list[Line], cuts: Cuts, vocabulary: Counter[Letters], share: float, texts: int, rng: random.Random
) -> str:
    stock: dict[int, tuple[list[Letters], list[int]]] = {}
    for setting in range(QUARTER):
        words = [word for word in vocabulary if setting in cuts.get(word, ())]
        stock[setting] = (words, [vocabulary[word] for word in words])

    scores, seen, replaced = [], 0, 0
    for _ in range(texts):
        text = []
        for line in lines:
            words, weights = stock[line.setting]
            new = []
            for word in line.words:
                if words and rng.random() < share:
                    new.append((rng.choices(words, weights)[0],))
                    replaced += 1
                else:
                    new.append(word)
            text.append(Line(line.page, line.locus, line.setting, line.ending, tuple(new)))

        own, null = judge(text, cuts, PLANT_SHUFFLES, rng, by_ending=True)
        scores.append(null.z(own))
        seen += null.reach == 0

    total = texts * sum(len(line.words) for line in lines)
    return (
        f"planted in {share:.2f} of the words ({replaced / total:.2f} replaced): z mean {statistics.mean(scores):+.1f}, "
        f"min {min(scores):+.1f}; seen (no dealing of {PLANT_SHUFFLES} reaches it) in {seen} of {texts} texts"
    )


def show(line: Line, cuts: Cuts, row: list) -> str:
    """One line as the machine reads it: every word with the letters under the thread at the line's setting."""
    read = []
    for word in line.words:
        letters = sorted({letter for reading in word for letter in cuts.get(reading, {}).get(line.setting, ())})
        mark = ",".join(row[letter].text for letter in letters) if letters else "-"
        read.append(f"{''.join(word[0])}={mark}")
    return f"{line.locus} setting {row[line.setting].text}: " + " ".join(read)


def nearest(angle: float, marks: list[float]) -> int:
    """The index of the mark nearest to the angle on the circle."""
    return min(range(len(marks)), key=lambda index: apart(angle, marks[index]))


def middle(low: float, high: float) -> float:
    return (low + width(low, high) / 2) % 360


def width(low: float, high: float) -> float:
    return (high - low) % 360


def apart(first: float, second: float) -> float:
    return abs((first - second + 180) % 360 - 180)


@dataclass(frozen=True)
class Job:
    seed: int
    beak: str
    lines: str
    reading: str
    first: str
    shuffles: int
    plants: int


@dataclass(frozen=True)
class Line:
    page: str
    locus: str
    setting: int
    ending: str
    words: tuple[tuple[Letters, ...], ...]


@dataclass(frozen=True)
class Null:
    mean: float
    spread: float
    reach: int

    def z(self, own: int) -> float:
        return (own - self.mean) / self.spread if self.spread else 0.0


@dataclass(frozen=True)
class Counted:
    lines: int
    words: int
    cut: int
    own: int
    page: Null
    ending: Null
    settings: int
    alphabet: float
    shown: tuple[str, ...]
    planted: tuple[str, ...]

    @property
    def z(self) -> float:
        return self.ending.z(self.own)


if __name__ == "__main__":
    main()
