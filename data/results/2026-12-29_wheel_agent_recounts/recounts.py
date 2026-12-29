"""
Recounts behind the numbers the wheel agent gave for the facts I679 to I692, B2 and I394.

Every subcommand prints the numbers of one fact, for RemoteFox's reading (his pages, ZL elsewhere) and for IT,
in language B and A. The seeds are fixed, so a run repeats itself; the facts quote earlier runs with other
seeds, so values that come from deals differ in the last digit.

Run from `data/`:
    PYTHONPATH=../scripts python3 results/2026-12-29_wheel_agent_recounts/recounts.py all
"""

from __future__ import annotations

import re
import csv
import math
import numpy
import random
import argparse
import statistics
from box import sources
from pathlib import Path
from itertools import pairwise
from collections import Counter
from box.sources import slot_cut
from box.plaintext import folded17
from itertools import combinations
from collections import defaultdict
from collections.abc import Callable

READINGS = ("remotefox", "it")
LANGUAGES = ("B", "A")
UNIT = re.compile(r"c[ktpf]h|ch|sh|ai*[nr]|a[lm]|.")
CORE = re.compile(r"c[ktpf]h|[cs]h|[ktpf]")
GALLOWS = re.compile(r"[ktpf]")
E_RUN_END = re.compile(r"(eedy|edy|eey|ey)$")
BENCH_FIRST = re.compile(r"[cs]h|c[ktpf]h")
STARTS_TABLE = Path(__file__).resolve().parents[1] / "2026-12-16_attached" / "starts.tsv"
NINE = ("y", "d", "q", "ch", "sh", "t", "s", "o", "l")
ENDS = "ynrlmsod"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("what", choices=[*COUNTS, "all"])
    args = parser.parse_args()

    for name in COUNTS if args.what == "all" else [args.what]:
        print(f"\n######## {name}: {COUNTS[name].__doc__.strip().splitlines()[0]}")
        COUNTS[name](random.Random(20261229))


def seam(rng: random.Random) -> None:
    """
    I679: share of words in q- after a word in -y minus after another ending, inside lines and across a drawing.
    """
    for reading, language in every_text():
        sets: dict[str, list[tuple[str, str]]] = defaultdict(list)
        for page in sources.pages(reading, kind="P", language=language):
            for line in page.lines():
                words = plain_words(line)
                broken = any(word.before == "/" for word in words)
                for left, right in pairwise(words):
                    pair = (left.written, right.written)
                    if right.before == "/":
                        sets["across a drawing"].append(pair)
                        continue

                    sets["inside, all lines"].append(pair)
                    if broken:
                        sets["inside, lines that hold a drawing"].append(pair)

        print(f"{reading} {language}")
        for name in ("inside, lines that hold a drawing", "across a drawing", "inside, all lines"):
            after_y = [right.startswith("q") for left, right in sets[name] if left.endswith("y")]
            other = [right.startswith("q") for left, right in sets[name] if not left.endswith("y")]
            gap = sum(after_y) / len(after_y) - sum(other) / len(other)
            print(
                f"   {name}: {gap:+.3f} (after -y {sum(after_y)}/{len(after_y)}, after another ending {sum(other)}/{len(other)})"
            )


def drawing_endings(rng: random.Random) -> None:
    """
    I679: endings -ry / -ly and -m of the word before a drawing, of the last word of a line and inside lines.
    """
    for reading, language in every_text():
        places: dict[str, list[str]] = defaultdict(list)
        for page in sources.pages(reading, kind="P", language=language):
            for paragraph in page.paragraphs:
                for number, line in enumerate(paragraph):
                    words = plain_words(line)
                    if len(words) < 3:
                        continue

                    breaks = {index for index, word in enumerate(words) if word.before == "/"}
                    edge = {0, len(words) - 1} | breaks | {index - 1 for index in breaks}
                    end = "last word of a paragraph" if number == len(paragraph) - 1 else "last word of a line"
                    places[end].append(words[-1].written)
                    places["word before a drawing"].extend(words[index - 1].written for index in breaks if index)
                    places["inside"].extend(word.written for index, word in enumerate(words) if index not in edge)

        print(f"{reading} {language}, lines of 3 or more words")
        for name, found in places.items():
            print(
                f"   {name} ({len(found)}): -ry / -ly {share(found, lambda w: w.endswith(('ry', 'ly'))):.1f} %, -m {share(found, lambda w: w.endswith('m')):.1f} %"
            )


def clock(rng: random.Random) -> None:
    """
    I680: slope of the share of t (and of ee) per earlier word with a gallows in the line, against a word chain.
    """
    for reading in READINGS:
        lines = [
            [word.written for word in plain_words(line)]
            for page in sources.pages(reading, kind="P", language="B")
            for line in page.lines()
        ]
        lines = [line for line in lines if len(line) >= 4]
        chains = [chain_of(lines, rng) for _ in range(40)]
        print(
            f"{reading} B, {len(lines)} lines of 4 or more words; points per earlier word with a gallows / per other earlier word"
        )
        for label, outcome, gap in (
            ("share of t among k and t", "t", 0),
            ("the same, counting only words two or more back", "t", 1),
            ("share of words with ee among words with a gallows", "ee", 0),
        ):
            real = line_slopes(lines, outcome, gap)
            made = numpy.array([line_slopes(chain, outcome, gap) for chain in chains])
            extreme = int((made[:, 0] >= real[0]).sum() if real[0] > 0 else (made[:, 0] <= real[0]).sum())
            print(
                f"   {label}: {real[0]:+.2f} / {real[1]:+.2f}; chain by the whole word before {made[:, 0].mean():+.2f} +- {made[:, 0].std():.2f}, z {(real[0] - made[:, 0].mean()) / made[:, 0].std():+.1f}, {extreme} of 40 chains as extreme"
            )


def line_starts(rng: random.Random) -> None:
    """
    I682: first signs of lines one under another inside a paragraph: one-way pairs, two nulls, the second line.
    """
    for reading, language in every_text():
        starts, along = [], Counter()
        for page in sources.pages(reading, kind="P", language=language):
            for paragraph in page.paragraphs:
                lines = [[word.written for word in plain_words(line)] for line in paragraph]
                starts.append([first_unit(line[0]) for line in lines[1:] if line])
                for line in lines:
                    inner = [first_unit(word) for word in line[1:-1]]
                    along.update(
                        (left, right)
                        for left, right in pairwise(inner)
                        if left in NINE and right in NINE and left != right
                    )

        real = pair_table(starts)
        stat = one_way(real)
        nulls = {
            "dealt inside the paragraph": [
                one_way(pair_table([rng.sample(signs, len(signs)) for signs in starts])) for _ in range(300)
            ],
            "dealt between paragraphs at the same line rank": [
                one_way(pair_table(dealt_by_rank(starts, rng))) for _ in range(300)
            ],
        }
        print(f"{reading} {language}: {sum(real.values())} pairs; one-way statistic {stat:.1f}")
        for name, draws in nulls.items():
            mean, spread = mean_and_spread(draws)
            print(
                f"   {name}: {mean:.1f} +- {spread:.1f}, z {(stat - mean) / spread:+.1f}, {sum(d >= stat for d in draws)} of 300 reach it"
            )

        print(
            "   over : under, forward : back  "
            + ", ".join(
                f"{a} over {b} {real[a, b]}:{real[b, a]}"
                for a, b in (("y", "d"), ("d", "q"), ("q", "ch"), ("q", "sh"), ("o", "q"))
            )
        )
        pairs = list(combinations(NINE, 2))
        down = [signed(real, a, b) for a, b in pairs]
        across = [signed(along, a, b) for a, b in pairs]
        r = correlation(down, across)
        low = 0
        for _ in range(5000):
            relabel = dict(zip(NINE, rng.sample(NINE, len(NINE))))
            low += correlation([signed(real, relabel[a], relabel[b]) for a, b in pairs], across) <= r

        print(
            f"   table down the margin against table along the line over 36 pairs: r {r:+.2f}, as low in {low} of 5000 relabelings"
        )
        long = [signs for signs in starts if len(signs) >= 3]
        seen = sum(signs[0] == "q" for signs in long)
        expected = sum(sum(sign == "q" for sign in signs) / len(signs) for signs in long)
        low = sum(sum(rng.choice(signs) == "q" for signs in long) <= seen for _ in range(3000))
        print(
            f"   second line of paragraphs with 4 or more lines starts with q {seen} of {len(long)}; share of q among the starts from the second line on, summed over paragraphs {expected:.1f}; as few in {low} of 3000 draws"
        )


def company(rng: random.Random) -> None:
    """
    I683: pairs of rare whole words that meet again in paragraph bodies on other leaves, against rewiring inside pages.
    """
    for reading, language in every_text():
        bodies = []
        for page in sources.pages(reading, kind="P", language=language):
            leaf = re.match(r"f\d+", page.name)
            for paragraph in page.paragraphs:
                words = [word.written for line in paragraph[1:] for word in plain_words(line)]
                if words:
                    bodies.append((page.name, leaf.group(0) if leaf else page.name, words))

        counts = Counter(word for _, _, words in bodies for word in words)
        frequent = {word for word, _ in counts.most_common(30)}
        spread_of = Counter(word for _, _, words in bodies for word in set(words))
        rare = sorted(word for word, where in spread_of.items() if where >= 2 and word not in frequent)
        index = {word: number for number, word in enumerate(rare)}
        members = [{index[word] for word in words if word in index} for _, _, words in bodies]
        leaves = numpy.array([leaf for _, leaf, _ in bodies])
        other_leaf = numpy.triu(leaves[:, None] != leaves[None, :], 1)
        by_page: dict[str, list[int]] = defaultdict(list)
        for row, (page_name, _, _) in enumerate(bodies):
            by_page[page_name].append(row)

        real = meet_again(members, len(rare), other_leaf)
        dealt = numpy.array([meet_again(rewired(members, by_page, rng), len(rare), other_leaf) for _ in range(120)])
        print(
            f"{reading} {language}: {len(bodies)} paragraph bodies, {sum(counts.values())} words, {len(counts)} different, {len(rare)} rare; meet again {real} against {dealt.mean():.0f} +- {dealt.std():.0f}, ratio {real / dealt.mean():.3f}, z {(real - dealt.mean()) / dealt.std():+.1f}, {int((dealt >= real).sum())} of 120 rewirings reach it"
        )


def extra_sign(rng: random.Random) -> None:
    """
    I684: an extra sign before the first word of a line when the word alone would start like the line above (ZL only).
    """
    with open(STARTS_TABLE, newline="") as handle:
        rows = [row for row in csv.DictReader(handle, delimiter="\t") if row["scope"] in ("paragraph", "line")]

    by_line = {(row["page"], int(row["locus_no"])): row for row in rows}
    for language, hand in (("A", None), ("A", "1"), ("B", None), ("B", "2"), ("B", "3")):
        cases = []
        for (page, number), row in by_line.items():
            upper = by_line.get((page, number - 1))
            if (
                upper is None
                or row["language"] != language
                or row["scope"] != "line"
                or upper["scope"] != "line"
                or (hand and row["hand"] != hand)
            ):
                continue

            base = row["base"] if row["letter"] else row["word"]
            cases.append((first_unit(base), first_unit(upper["word"]), bool(row["letter"])))

        clash = [case for case in cases if case[0] == case[1]]
        marked = sum(case[2] for case in clash)
        groups: dict[str, list[int]] = defaultdict(list)
        for number, case in enumerate(cases):
            groups[case[0]].append(number)

        draws = []
        for _ in range(500):
            marks = [case[2] for case in cases]
            for rows_of_group in groups.values():
                values = [marks[row] for row in rows_of_group]
                rng.shuffle(values)
                for row, value in zip(rows_of_group, values):
                    marks[row] = value

            draws.append(sum(marks[number] for number, case in enumerate(cases) if case[0] == case[1]))

        mean, spread = mean_and_spread(draws)
        print(
            f"{language}{' hand ' + hand if hand else ''}: {len(cases)} lines; base starts like the line above {len(clash)}, with an extra sign {marked}, dealt among lines with the same base start {mean:.1f} +- {spread:.1f}, z {(marked - mean) / spread:+.1f}, {sum(d >= marked for d in draws)} of 500"
        )


def stops(rng: random.Random) -> None:
    """
    I685: words ending in a run of e at the three places where writing stops, against words of the same length.
    """
    for reading, language in every_text():
        ends: dict[str, list[tuple[str, str]]] = defaultdict(list)
        stock = Stock()
        after: dict[str, list[str]] = defaultdict(list)
        for page in sources.pages(reading, kind="P", language=language):
            for paragraph in page.paragraphs:
                for number, line in enumerate(paragraph):
                    words = [word.written for word in line]
                    if len(words) < 3:
                        continue

                    breaks = [index for index, word in enumerate(line) if word.before == "/"]
                    edge = {0, len(words) - 1} | set(breaks) | {index - 1 for index in breaks}
                    stock.add(page.name, [word for index, word in enumerate(words) if index not in edge])
                    ends["before a drawing"].extend((page.name, words[index - 1]) for index in breaks if index)
                    last = number == len(paragraph) - 1
                    ends["end of a paragraph" if last else "end of a line"].append((page.name, words[-1]))
                    if not last and len(paragraph[number + 1]) >= 3:
                        after["first word of the next line"].append(paragraph[number + 1][0].written)
                        after["second word of the next line"].append(paragraph[number + 1][1].written)

        inside = stock.everything()
        print(
            f"{reading} {language}, lines of 3 or more words: inside {len(inside)} words, run of e {share(inside, ends_in_run):.1f} %, bare -dy {share(inside, bare_dy):.1f} %, -am {share(inside, lambda w: w.endswith('am')):.1f} %"
        )
        for place, found in ends.items():
            words = [word for _, word in found]
            print(
                f"   {place} ({len(words)}, {statistics.mean(map(len, words)):.2f} signs): run of e {stock.against(found, ends_in_run, False, rng)}; same page {stock.against(found, ends_in_run, True, rng)}; bare -dy {share(words, bare_dy):.1f} %, -am {share(words, lambda w: w.endswith('am')):.1f} %"
            )

        for place, words in after.items():
            print(f"   {place}: run of e {share(words, ends_in_run):.1f} %")


def core_at_stops(rng: random.Random) -> None:
    """
    I686: words with a gallows or a bench by place in the line, against words of the same length; q among them.
    """
    for reading, language in every_text():
        places: dict[str, list[tuple[str, str]]] = defaultdict(list)
        stock = Stock()
        for page in sources.pages(reading, kind="P", language=language):
            for paragraph in page.paragraphs:
                for number, line in enumerate(paragraph):
                    words = [word.written for word in line]
                    if len(words) < 4:
                        continue

                    breaks = [index for index, word in enumerate(line) if word.before == "/"]
                    edge = {0, len(words) - 1} | set(breaks) | {index - 1 for index in breaks}
                    stock.add(page.name, [word for index, word in enumerate(words) if index not in edge])
                    for index in breaks:
                        if index:
                            places["before a drawing"].append((page.name, words[index - 1]))
                        places["after a drawing"].append((page.name, words[index]))

                    last = number == len(paragraph) - 1
                    places["last in the paragraph" if last else "last in the line"].append((page.name, words[-1]))
                    if number:
                        places["first in the line"].append((page.name, words[0]))

        inside = stock.everything()
        print(
            f"{reading} {language}, lines of 4 or more words: inside {len(inside)} words, with a core {share(inside, has_core):.1f} %"
        )
        for place in (
            "before a drawing",
            "last in the line",
            "last in the paragraph",
            "after a drawing",
            "first in the line",
        ):
            found = places[place]
            cored = [(page, word) for page, word in found if has_core(word)]
            print(
                f"   {place} ({len(found)}): with a core {stock.against(found, has_core, False, rng)}; same page {stock.against(found, has_core, True, rng)}"
            )
            print(
                f"      of the words with a core, q in front {stock.against(cored, lambda w: w.startswith('q'), True, rng, only=has_core)}; begins with a bench, all words {stock.against(found, lambda w: bool(BENCH_FIRST.match(w)), True, rng)}"
            )


def fullness(rng: random.Random) -> None:
    """
    I686, control: the loss of cores on the last word of a line by how full the line is against its paragraph.
    """
    for reading, language in every_text():
        rows, stock = [], Stock()
        for page in sources.pages(reading, kind="P", language=language):
            for paragraph in page.paragraphs:
                body = []
                for number, line in enumerate(paragraph):
                    words = [word.written for word in plain_words(line)]
                    if number in (0, len(paragraph) - 1) or len(words) < 4 or any(word.before == "/" for word in line):
                        continue
                    body.append(words)

                if len(body) < 3:
                    continue

                widths = [sum(len(word) + 1 for word in words) for words in body]
                middle = statistics.median(widths)
                for words, width in zip(body, widths):
                    rows.append((width / middle, words[-1]))
                    stock.add("*", words[1:-1])

        rows.sort()
        third = len(rows) // 3
        print(
            f"{reading} {language}: {len(rows)} body lines, thirds by the length of the line in signs against the median of its paragraph"
        )
        for label, part in (
            ("emptiest", rows[:third]),
            ("middle", rows[third : 2 * third]),
            ("fullest", rows[2 * third :]),
        ):
            found = [("*", word) for _, word in part]
            print(
                f"   {label} third ({part[0][0]:.2f} to {part[-1][0]:.2f}): last word with a core {stock.against(found, has_core, True, rng)}"
            )


def paragraph_end(rng: random.Random) -> None:
    """
    I687: q in front by the count of the word from the end of a paragraph, against inside words after the same seam.
    """
    for reading, language in every_text():
        pools: dict[tuple, list[str]] = defaultdict(list)
        page_pools: dict[tuple, list[str]] = defaultdict(list)
        from_end: dict[int, list[tuple[str, str, str]]] = defaultdict(list)
        line_last = []
        fronts: dict[str, list[str]] = defaultdict(list)
        fronts_by_core: dict[tuple[str, str], list[str]] = defaultdict(list)
        for page in sources.pages(reading, kind="P", language=language):
            for paragraph in page.paragraphs:
                for number, line in enumerate(paragraph):
                    if number == 0 or any(word.before == "/" for word in line):
                        continue

                    words = [word.written for word in plain_words(line)]
                    if number == len(paragraph) - 1:
                        for back in range(1, 6):
                            if len(words) > back:
                                from_end[back].append((page.name, words[-back - 1], words[-back]))
                        continue

                    if len(words) < 5:
                        continue

                    line_last.append((page.name, words[-2], words[-1]))
                    for place in range(1, len(words) - 2):
                        before, word = words[place - 1], words[place]
                        for key in seam_keys(before, word):
                            pools[key].append(word)

                        page_pools[page.name,].append(word)
                        page_pools[page.name, before.endswith("y")].append(word)
                        found = CORE.search(word)
                        if found:
                            body = word[found.start() :]
                            fronts[body].append(front_kind(word))
                            fronts_by_core[found.group(), body[-1]].append(front_kind(word))

        print(
            f"{reading} {language}: q in front; seam null = inside words after the same last sign and bench of the word before and of the same length"
        )
        for back in range(1, 6):
            print(
                f"   word {back} from the end of a paragraph ({len(from_end[back])}): {seam_null(from_end[back], pools, rng)}; inside words of the same page {page_null(from_end[back], page_pools, rng)}"
            )

        print(f"   last word of an ordinary line ({len(line_last)}): {seam_null(line_last, pools, rng)}")
        after_y = [site for site in from_end[1] if site[1].endswith("y")]
        print(f"   last word of a paragraph after a word in -y ({len(after_y)}): {seam_null(after_y, pools, rng)}")
        for back in (1, 2):
            cored = [word for _, _, word in from_end[back] if CORE.search(word)]
            real = Counter(front_kind(word) for word in cored)
            made: dict[str, list[float]] = defaultdict(list)
            for _ in range(300):
                tally = Counter()
                for word in cored:
                    found = CORE.search(word)
                    body = word[found.start() :]
                    pool = (
                        fronts[body]
                        if len(fronts.get(body, ())) >= 5
                        else fronts_by_core.get((found.group(), body[-1]))
                    )
                    tally[rng.choice(pool) if pool else front_kind(word)] += 1
                for kind in ("q", "o", "ol/al/or/ar"):
                    made[kind].append(100 * tally[kind] / len(cored))

            parts = []
            for kind in ("q", "o", "ol/al/or/ar"):
                mean, spread = mean_and_spread(made[kind])
                parts.append(
                    f"{kind} {100 * real[kind] / len(cored):.1f} against {mean:.1f} +- {spread:.1f} (z {(100 * real[kind] / len(cored) - mean) / spread:+.1f})"
                )
            print(
                f"   word {back} from the end, front with the same body ({len(cored)} words with a core): {'; '.join(parts)}"
            )


def q_base(rng: random.Random) -> None:
    """
    I687, I663, E13, D9: q among words in o / qo against the same word after the same end, times the page level.
    """
    for reading, language in every_text():
        spots: dict[str, list[tuple]] = defaultdict(list)
        second: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0])
        for page in sources.pages(reading, kind="P", language=language):
            for paragraph in page.paragraphs:
                lines = [plain_words(line) for line in paragraph]
                total = sum(len(line) for line in lines)
                seen = 0
                for number, line in enumerate(lines):
                    since_drawing = 99
                    for index, word in enumerate(line):
                        seen += 1
                        to_end = total - seen + 1
                        since_drawing = 1 if word.before == "/" else since_drawing + 1
                        before = line[index - 1].written if index and word.before != "/" else ""
                        plain = word.written.removeprefix("q")
                        if number and index == 0 and len(line) >= 4:
                            row = second["second line of a paragraph" if number == 1 else "third and later lines"]
                            row[2] += 1
                            row[1] += plain.startswith("o")
                            row[0] += plain.startswith("o") and word.written.startswith("q")
                        if not plain.startswith("o"):
                            continue

                        if number == 0:
                            place = "first word of a paragraph" if index == 0 else "first line"
                        elif to_end <= 4:
                            place = f"{to_end} to the end of the paragraph"
                        elif since_drawing <= 2:
                            place = f"word {since_drawing} after a drawing"
                        elif index == 0:
                            place = "first word of a line"
                        elif index == len(line) - 1:
                            place = "last word of a line"
                        else:
                            place = "reference" if to_end >= 7 and since_drawing >= 4 else "between"
                        spots[place].append((page.name, plain, word.written.startswith("q"), end_class(before)))

        labels = []
        for page in sources.pages(reading, kind="L", language=language):
            if page.name in ("fRos", "f66r"):
                continue
            for line in page.lines():
                words = [word.written for word in plain_words(line)]
                for index, word in enumerate(words):
                    plain = word.removeprefix("q")
                    if plain.startswith("o"):
                        labels.append(
                            (page.name, plain, word.startswith("q"), end_class(words[index - 1] if index else ""))
                        )

        spots["labels by figures"] = labels
        expected = base_model(spots["reference"])
        print(
            f"{reading} {language}: reference {len(spots['reference'])} words in o / qo, q on {sum(spot[2] for spot in spots['reference'])}"
        )
        for place in (
            "first word of a paragraph",
            "first word of a line",
            "word 1 after a drawing",
            "word 2 after a drawing",
            "last word of a line",
            "4 to the end of the paragraph",
            "3 to the end of the paragraph",
            "2 to the end of the paragraph",
            "1 to the end of the paragraph",
            "labels by figures",
        ):
            chosen = spots[place]
            if not chosen:
                continue
            chances = [expected(spot) for spot in chosen]
            hits, awaited = sum(spot[2] for spot in chosen), sum(chances)
            spread = sum(p * (1 - p) for p in chances) ** 0.5
            print(
                f"   {place}: q on {hits} of {len(chosen)}, expected {awaited:.1f} +- {spread:.1f}, ratio {hits / awaited:.2f}, z {(hits - awaited) / spread:+.1f}"
            )

        for name, (marked, opened, lines_seen) in second.items():
            print(
                f"   {name}: {lines_seen} lines, first word in o / qo {opened}, of those with q {marked} ({100 * marked / max(1, opened):.1f} %)"
            )


def bench_state(rng: random.Random) -> None:
    """
    I690: a gallows next to a bench written inside it or before it, by what stands before it in the word.
    """
    for reading, language in every_text():
        table: Counter = Counter()
        right = total = inside = inside_after = 0
        for page in sources.pages(reading, kind="P", language=language):
            for word in page.words():
                for form, gallows, place in bench_pairs(word.written):
                    table[place, "k t" if gallows in "kt" else "p f", form] += 1
                    predicted = "inside" if place in ("right after a bench", "a bench, then e / o / a") else "before"
                    right += predicted == form
                    total += 1
                    inside += form == "inside"
                    inside_after += form == "inside" and predicted == "inside"

        before = sum(count for (_, _, form), count in table.items() if form == "before")
        print(
            f"{reading} {language}: {total} pairs; one state right in {right} ({100 * right / total:.1f} %), always before {100 * before / total:.1f} %; gallows inside a bench {inside}, of them after a bench {inside_after} ({100 * inside_after / inside:.1f} %)"
        )
        for place in (
            "right after a bench",
            "a bench, then e / o / a",
            "start of a word",
            "start of a word after o / qo",
            "other",
        ):
            print(
                f"   {place}: "
                + "; ".join(
                    f"{kind} {table[place, kind, 'inside']} inside / {table[place, kind, 'before']} before"
                    for kind in ("k t", "p f")
                )
            )


def adjacent_repeat(rng: random.Random) -> None:
    """
    I691: the same core in the next word against two to four words away; one plain letter per word for comparison.
    """
    shape = []
    for reading, language in every_text():
        lines = [
            [word.written for word in plain_words(line)]
            for page in sources.pages(reading, kind="P", language=language)
            for line in page.lines()
        ]
        lines = [line for line in lines if len(line) >= 3]
        shape = shape or [len(line) for line in lines]
        print(f"{reading} {language}, {len(lines)} lines of 3 or more words")
        print(
            f"   middle by slot_cut (slots 1 to 5): {repeat_profile([[slot_middle(word) for word in line] for line in lines], rng, 200)}"
        )
        print(
            f"   first cluster of gallows and benches with its e: {repeat_profile([[simple_core(word) for word in line] for line in lines], rng, 200)}"
        )
        print(f"   whole word: {repeat_profile(lines, rng, 200)}")

    for language in ("latin", "italian"):
        letters = [str(sign) for sign in folded17.plain(language, sum(shape))]
        laid, at = [], 0
        for size in shape:
            laid.append(letters[at : at + size])
            at += size
        print(f"{language} letters folded to 17, one per word in the lines of B: {repeat_profile(laid, rng, 60)}")


def kt_information(rng: random.Random) -> None:
    """
    B2: share of the choice of k against t that one feature gives above choices dealt inside the page.
    """
    for reading, language in every_text():
        rows = []
        for page in sources.pages(reading, kind="P", language=language):
            for line in page.lines():
                words = [word.written for word in plain_words(line)]
                earlier, last = 0, "none"
                for index, word in enumerate(words):
                    found = GALLOWS.search(word)
                    if not found:
                        continue
                    kind = found.group()
                    if kind in "kt":
                        rows.append(
                            {
                                "kind": kind,
                                "page": page.name,
                                "earlier": min(earlier, 6),
                                "last": last,
                                "frame": (word[: found.start()], word[found.end() :]),
                                "before": words[index - 1][-1] if index else "|",
                                "place": min(index, 9),
                            }
                        )
                    earlier += 1
                    last = kind if kind in "kt" else "pf"

        kinds = [row["kind"] for row in rows]
        total = entropy(Counter(kinds))
        by_page: dict[str, list[int]] = defaultdict(list)
        for number, row in enumerate(rows):
            by_page[row["page"]].append(number)

        print(
            f"{reading} {language}: {len(rows)} words whose first gallows is k or t, share of t {kinds.count('t') / len(kinds):.3f}, choice {total:.3f} bit"
        )
        for label, key in (
            ("frame of the word", "frame"),
            ("page", "page"),
            ("the gallows before it in the line", "last"),
            ("place in the line", "place"),
            ("earlier words with a gallows in the line", "earlier"),
            ("last sign of the word before", "before"),
        ):
            real = information([(row["kind"], row[key]) for row in rows])
            made = []
            for _ in range(60):
                dealt = list(kinds)
                if key == "page":
                    rng.shuffle(dealt)
                else:
                    deal_inside(dealt, by_page.values(), rng)
                made.append(information([(kind, row[key]) for kind, row in zip(dealt, rows)]))
            mean, spread = mean_and_spread(made)
            print(
                f"   {label}: {100 * (real - mean) / total:.1f} % of the choice above the null, z {(real - mean) / spread:+.1f}"
            )


def line_unit(rng: random.Random) -> None:
    """
    I394, I202: agreement of the gallows and of the run of e by distance, inside a line and across a line break.
    """
    kinds: dict[str, Callable[[str], str]] = {
        "k or t": kt_kind,
        "gallows of five kinds": gallows_class,
        "run of e after the gallows (0, 1, 2+)": run_class,
    }
    for reading, language in every_text():
        for label, classify in kinds.items():
            pages = {}
            for page in sources.pages(reading, kind="P", language=language):
                words = []
                for paragraph_number, paragraph in enumerate(page.paragraphs):
                    for line_number, line in enumerate(paragraph):
                        if line_number:
                            words.extend(
                                (classify(word.written), paragraph_number, (paragraph_number, line_number))
                                for word in plain_words(line)
                            )
                pages[page.name] = words

            real = agreement(pages)
            draws: dict[str, list[float]] = defaultdict(list)
            for _ in range(40):
                dealt = {}
                for name, words in pages.items():
                    values = [word[0] for word in words if word[0]]
                    rng.shuffle(values)
                    supply = iter(values)
                    dealt[name] = [(next(supply) if word[0] else "", *word[1:]) for word in words]
                for key, (hits, total) in agreement(dealt).items():
                    draws[key].append(hits / total)

            print(
                f"{reading} {language}, {label}, first lines of paragraphs left out; held = (rate - dealt in the page) / (1 - dealt)"
            )
            for key in (
                "same line, 1 to 3 words apart",
                "across a line break, 1 to 3 words apart",
                "same line, 4 to 10 words apart",
                "across a line break, 4 to 10 words apart",
                "across a paragraph boundary",
            ):
                hits, total = real[key]
                mean, spread = mean_and_spread(draws[key])
                print(
                    f"   {key}: {hits / total:.3f} of {total}, ratio {hits / total / mean:.3f}, held {(hits / total - mean) / (1 - mean):+.3f}, z {(hits / total - mean) / spread:+.1f}"
                )


def foot(rng: random.Random) -> None:
    """
    I692: r against s after o, against the unit before o and the unit after the foot, feet dealt inside the page.
    """
    for reading in ("remotefox", "zl", "it"):
        rows = []
        for page in sources.pages(reading, kind="P"):
            if page.hand not in ("1", "2", "3"):
                continue
            for word in page.words():
                units = UNIT.findall(word.written) if word.written.isalpha() else []
                for index in range(len(units) - 1):
                    if units[index] == "o" and units[index + 1] in ("r", "s"):
                        rows.append(
                            (
                                units[index + 1],
                                units[index - 1] if index else "START",
                                units[index + 2] if index + 2 < len(units) else "END",
                                page.name,
                            )
                        )

        feet = [row[0] for row in rows]
        by_page: dict[str, list[int]] = defaultdict(list)
        for number, row in enumerate(rows):
            by_page[row[3]].append(number)

        print(f"{reading}, hands 1 to 3: o + r {feet.count('r')}, o + s {feet.count('s')}")
        for label, column in (("the unit before o", 1), ("the unit after the foot", 2)):
            real = information([(row[0], row[column]) for row in rows])
            made = []
            for _ in range(300):
                dealt = list(feet)
                deal_inside(dealt, by_page.values(), rng)
                made.append(information([(foot_sign, row[column]) for foot_sign, row in zip(dealt, rows)]))
            mean, spread = mean_and_spread(made)
            print(
                f"   foot against {label}: {real:.4f} bit, feet dealt inside the page {mean:.4f} +- {spread:.4f}, z {(real - mean) / spread:+.1f}"
            )

        table = Counter((row[1], row[0]) for row in rows)
        print(
            "   r : s by the unit before o: "
            + ", ".join(
                f"{before} {table[before, 'r']}:{table[before, 's']}"
                for before, _ in Counter(row[1] for row in rows).most_common(8)
            )
        )


def every_text() -> list[tuple[str, str]]:
    return [(reading, language) for reading in READINGS for language in LANGUAGES]


def plain_words(line: list) -> list:
    return [word for word in line if word.written.isalpha()]


def share(words: list[str], test: Callable[[str], bool]) -> float:
    return 100 * sum(test(word) for word in words) / max(1, len(words))


def mean_and_spread(values: list[float]) -> tuple[float, float]:
    mean = sum(values) / len(values)
    return mean, (sum((value - mean) ** 2 for value in values) / len(values)) ** 0.5


def first_unit(word: str) -> str:
    found = UNIT.match(word)
    return found.group(0) if found else ""


def has_core(word: str) -> bool:
    return CORE.search(word) is not None


def ends_in_run(word: str) -> bool:
    return E_RUN_END.search(word) is not None


def bare_dy(word: str) -> bool:
    return word.endswith("dy") and not word.endswith("edy")


def end_class(before: str) -> str:
    return (before[-1] if before[-1] in ENDS else "other") if before else "|"


def deal_inside(values: list, groups, rng: random.Random) -> None:
    for members in groups:
        dealt = [values[member] for member in members]
        rng.shuffle(dealt)
        for member, value in zip(members, dealt):
            values[member] = value


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(count / total * math.log2(count / total) for count in counts.values() if count)


def information(pairs: list[tuple]) -> float:
    total = len(pairs)
    joint, left, right = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    return sum(count / total * math.log2(count * total / (left[a] * right[b])) for (a, b), count in joint.items())


def line_slopes(lines: list[list[str]], outcome: str, gap: int) -> tuple[float, float]:
    """
    Two slopes fitted together with the mean of the line taken off: per earlier word with a gallows, per other word.
    """
    by_line: dict[int, list[tuple[float, float, float]]] = defaultdict(list)
    for number, line in enumerate(lines):
        for place in range(1, len(line) - 1):
            found = GALLOWS.search(line[place])
            kind = found.group() if found else ""
            if (outcome == "t" and kind not in ("k", "t")) or (outcome == "ee" and not kind):
                continue

            before = line[: place - gap] if gap else line[:place]
            with_gallows = sum(GALLOWS.search(word) is not None for word in before)
            value = float(kind == "t") if outcome == "t" else float("ee" in line[place])
            by_line[number].append((value, with_gallows, len(before) - with_gallows))

    centred = []
    for group in by_line.values():
        if len(group) >= 2:
            block = numpy.array(group)
            centred.append(block - block.mean(axis=0))

    table = numpy.vstack(centred)
    solution = numpy.linalg.lstsq(table[:, 1:], table[:, 0], rcond=None)[0]
    return 100 * solution[0], 100 * solution[1]


def chain_of(lines: list[list[str]], rng: random.Random) -> list[list[str]]:
    """
    Lines of the same lengths where every word is drawn from the words that followed the word before it in the text.
    """
    starts = [line[0] for line in lines]
    followers: dict[str, list[str]] = defaultdict(list)
    for line in lines:
        for left, right in pairwise(line):
            followers[left].append(right)

    inner = [word for line in lines for word in line[1:]]
    made = []
    for line in lines:
        fresh = [rng.choice(starts)]
        while len(fresh) < len(line):
            fresh.append(rng.choice(followers.get(fresh[-1]) or inner))
        made.append(fresh)

    return made


def pair_table(paragraphs: list[list[str]]) -> Counter:
    table: Counter = Counter()
    for signs in paragraphs:
        table.update(
            (upper, lower) for upper, lower in pairwise(signs) if upper in NINE and lower in NINE and upper != lower
        )
    return table


def one_way(table: Counter) -> float:
    return sum(
        (table[a, b] - table[b, a]) ** 2 / (table[a, b] + table[b, a])
        for a, b in combinations(NINE, 2)
        if table[a, b] + table[b, a]
    )


def signed(table: Counter, a: str, b: str) -> float:
    return (table[a, b] - table[b, a]) / max(1, table[a, b] + table[b, a]) ** 0.5


def correlation(xs: list[float], ys: list[float]) -> float:
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    top = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return top / (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5


def dealt_by_rank(starts: list[list[str]], rng: random.Random) -> list[list[str]]:
    by_rank: dict[int, list[str]] = defaultdict(list)
    for signs in starts:
        for rank, sign in enumerate(signs):
            by_rank[rank].append(sign)

    for signs in by_rank.values():
        rng.shuffle(signs)

    return [[by_rank[rank].pop() for rank in range(len(signs))] for signs in starts]


def meet_again(members: list[set[int]], width: int, other_leaf: numpy.ndarray) -> int:
    table = numpy.zeros((len(members), width), dtype=numpy.int32)
    for row, words in enumerate(members):
        table[row, list(words)] = 1

    shared = table @ table.T
    return int((shared * (shared - 1) // 2)[other_leaf].sum())


def rewired(members: list[set[int]], by_page: dict[str, list[int]], rng: random.Random) -> list[set[int]]:
    """
    The graph word to paragraph with edges swapped inside every page, the count of both ends kept.
    """
    fresh = [set(words) for words in members]
    for rows in by_page.values():
        if len(rows) < 2:
            continue

        edges = [(word, row) for row in rows for word in fresh[row]]
        for _ in range(8 * len(edges)):
            first, second = rng.randrange(len(edges)), rng.randrange(len(edges))
            (word_a, row_a), (word_b, row_b) = edges[first], edges[second]
            if row_a == row_b or word_a == word_b or word_a in fresh[row_b] or word_b in fresh[row_a]:
                continue

            fresh[row_a].remove(word_a)
            fresh[row_b].remove(word_b)
            fresh[row_a].add(word_b)
            fresh[row_b].add(word_a)
            edges[first], edges[second] = (word_b, row_a), (word_a, row_b)

    return fresh


def seam_keys(before: str, word: str) -> tuple[tuple, ...]:
    bench = "sh" if "sh" in before else "cxh" if re.search(r"c[ktpf]h", before) else "ch" if "ch" in before else "none"
    end = before[-1] if before[-1] in ENDS else "other"
    return ((len(word), end, bench), (len(word), end), (len(word),), ())


def seam_null(sites: list[tuple[str, str, str]], pools: dict[tuple, list[str]], rng: random.Random) -> str:
    def pool_for(before: str, word: str) -> list[str]:
        return next(pools[key] for key in seam_keys(before, word) if len(pools.get(key, ())) >= 20 or key == ())

    real = share([word for _, _, word in sites], lambda w: w.startswith("q"))
    draws = [
        100 * sum(rng.choice(pool_for(before, word)).startswith("q") for _, before, word in sites) / len(sites)
        for _ in range(300)
    ]
    mean, spread = mean_and_spread(draws)
    return f"{real:.1f} against {mean:.1f} +- {spread:.1f}, z {(real - mean) / spread:+.1f}"


def page_null(sites: list[tuple[str, str, str]], pools: dict[tuple, list[str]], rng: random.Random) -> str:
    usable = [site for site in sites if len(pools.get((site[0],), ())) >= 20]
    real = share([word for _, _, word in usable], lambda w: w.startswith("q"))
    draws = []
    for _ in range(300):
        hits = 0
        for page, before, _ in usable:
            pool = pools.get((page, before.endswith("y")), ())
            hits += rng.choice(pool if len(pool) >= 10 else pools[page,]).startswith("q")
        draws.append(100 * hits / len(usable))

    mean, spread = mean_and_spread(draws)
    return f"{real:.1f} against {mean:.1f} +- {spread:.1f}, z {(real - mean) / spread:+.1f}"


def front_kind(word: str) -> str:
    front = word[: CORE.search(word).start()]
    if front.startswith("q"):
        return "q"
    if front in ("", "o", "y", "d", "s"):
        return front or "nothing"
    return "ol/al/or/ar" if re.fullmatch(r"[oa][lr]", front) else "other"


def base_model(reference: list[tuple]) -> Callable[[tuple], float]:
    """
    Chance of q for a word in o: the same word after the same end among the reference words, times the page level.
    """

    def keys_of(spot: tuple) -> tuple[tuple, ...]:
        _, plain, _, end = spot
        found = CORE.search(plain)
        shape = (found.group() if found else "", plain[-1])
        return (("word", plain, end), ("word", plain), ("shape", shape, end), ("shape", shape), ("end", end), ())

    tally: dict[tuple, list[int]] = defaultdict(lambda: [0, 0])
    for spot in reference:
        for key in keys_of(spot):
            tally[key][0] += spot[2]
            tally[key][1] += 1

    def base(spot: tuple) -> float:
        hits, total = next(tally[key] for key in keys_of(spot) if tally[key][1] >= 20 or key == ())
        return hits / total

    level: dict[str, list[float]] = defaultdict(lambda: [0.0, 0.0])
    for spot in reference:
        level[spot[0]][0] += spot[2]
        level[spot[0]][1] += base(spot)

    def expected(spot: tuple) -> float:
        seen, awaited = level.get(spot[0], (0.0, 0.0))
        return min(0.98, base(spot) * (seen + 5) / (awaited + 5))

    return expected


def bench_pairs(word: str) -> list[tuple[str, str, str]]:
    """
    Every gallows + bench of the word: written inside or before the bench, the gallows, and what stands before it.
    """
    units = re.findall(r"c[ktpf]h|ch|sh|.", word)
    found = []
    state, since_bench, index = False, 0, 0
    while index < len(units):
        unit = units[index]
        form = ""
        if len(unit) == 3:
            form, gallows, step = "inside", unit[1], 1
        elif unit in "ktpf" and index + 1 < len(units) and units[index + 1] in ("ch", "sh"):
            form, gallows, step = "before", unit, 2

        if form:
            before = "".join(units[:index])
            if state:
                place = "right after a bench" if since_bench == 0 else "a bench, then e / o / a"
            elif before in ("", "o", "qo"):
                place = "start of a word" if not before else "start of a word after o / qo"
            else:
                place = "other"
            found.append((form, gallows, place))
            state, since_bench = True, 0
            index += step
            continue

        if unit in ("ch", "sh"):
            state, since_bench = True, 0
        elif unit in "eoa" and state:
            since_bench += 1
        else:
            state = False
        index += 1

    return found


def slot_middle(word: str) -> str:
    cut = slot_cut.cut(word)
    return word if cut is None else "".join("" if part == "-" else part for part in cut[1:6])


def simple_core(word: str) -> str:
    found = re.search(r"(?:c[ktpf]h|[cs]h|[ktpf])+e*", word)
    return found.group() if found else ""


def repeat_profile(lines: list[list[str]], rng: random.Random, draws: int) -> str:
    """
    Rate of the same value k words apart over the rate with the line mixed, and k = 1 over the mean of k = 2 to 4.
    """

    def rates(texts: list[list[str]]) -> list[float]:
        hits, totals = [0] * 9, [0] * 9
        for line in texts:
            for gap in range(1, min(8, len(line) - 1) + 1):
                for index in range(len(line) - gap):
                    if line[index] and line[index + gap]:
                        totals[gap] += 1
                        hits[gap] += line[index] == line[index + gap]
        return [hits[gap] / max(1, totals[gap]) for gap in range(1, 9)]

    real = rates(lines)
    mixed = [rates([rng.sample(line, len(line)) for line in lines]) for _ in range(draws)]
    mean = [sum(draw[gap] for draw in mixed) / draws for gap in range(8)]
    profile = [real[gap] / mean[gap] for gap in range(8)]
    dips = [(draw[0] / mean[0]) / (sum(draw[gap] / mean[gap] for gap in range(1, 4)) / 3) for draw in mixed]
    return f"by distance 1 to 8: {' '.join(f'{value:.2f}' for value in profile)}; next word against 2 to 4 apart {profile[0] / (sum(profile[1:4]) / 3):.2f} (mixed in the line +- {mean_and_spread(dips)[1]:.2f})"


def kt_kind(word: str) -> str:
    found = GALLOWS.search(word)
    return found.group() if found and found.group() in "kt" else ""


def gallows_class(word: str) -> str:
    found = re.search(r"c[ktpf]h|[ktpf]", word)
    return ("bench" if len(found.group()) == 3 else found.group()) if found else ""


def run_class(word: str) -> str:
    found = re.search(r"(?:c[ktpf]h|[ktpf])(e*)", word)
    return str(min(len(found.group(1)), 2)) if found else ""


def agreement(pages: dict[str, list[tuple]]) -> dict[str, list[int]]:
    tally: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for words in pages.values():
        marked = [(index, word) for index, word in enumerate(words) if word[0]]
        for position, (index, (kind, paragraph, line)) in enumerate(marked):
            for other_index, (other, other_paragraph, other_line) in marked[position + 1 : position + 14]:
                gap = other_index - index
                if gap > 10:
                    break

                if paragraph != other_paragraph:
                    key = "across a paragraph boundary"
                else:
                    key = f"{'same line' if line == other_line else 'across a line break'}, {'1 to 3' if gap <= 3 else '4 to 10'} words apart"
                tally[key][0] += kind == other
                tally[key][1] += 1

    return tally


class Stock:
    """
    Words from inside lines by page and length, the pool that words at a stop are compared with.
    """

    def __init__(self) -> None:
        self.by_page: dict[str, dict[int, list[str]]] = defaultdict(lambda: defaultdict(list))

    def add(self, page: str, words: list[str]) -> None:
        for word in words:
            self.by_page[page][len(word)].append(word)
            self.by_page["*"][len(word)].append(word)

    def everything(self) -> list[str]:
        return [word for bucket in self.by_page["*"].values() for word in bucket]

    def against(
        self,
        found: list[tuple[str, str]],
        test: Callable[[str], bool],
        same_page: bool,
        rng: random.Random,
        only: Callable[[str], bool] | None = None,
    ) -> str:
        """
        Share of the words that pass the test against words of the same length drawn from inside lines.
        """

        def pool(page: str, word: str) -> list[str]:
            words = (self.by_page[page] if same_page else self.by_page["*"]).get(len(word), [])
            return [other for other in words if only(other)] if only else words

        usable = [(page, word) for page, word in found if pool(page, word)]
        if not usable:
            return "no words to compare"

        real = share([word for _, word in usable], test)
        draws = [share([rng.choice(pool(page, word)) for page, word in usable], test) for _ in range(300)]
        mean, spread = mean_and_spread(draws)
        return f"{real:.1f} against {mean:.1f} +- {spread:.1f}, z {(real - mean) / spread:+.1f}"


COUNTS: dict[str, Callable[[random.Random], None]] = {
    "seam": seam,
    "drawing_endings": drawing_endings,
    "clock": clock,
    "line_starts": line_starts,
    "company": company,
    "extra_sign": extra_sign,
    "stops": stops,
    "core_at_stops": core_at_stops,
    "fullness": fullness,
    "paragraph_end": paragraph_end,
    "q_base": q_base,
    "bench_state": bench_state,
    "adjacent_repeat": adjacent_repeat,
    "kt_information": kt_information,
    "line_unit": line_unit,
    "foot": foot,
}


if __name__ == "__main__":
    main()
