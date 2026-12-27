"""
Does a word that begins with `q` need another word after it?

Anchor: f85r1.19 `okchy okchdy otchedy dam lam`, the short last line of a paragraph that the scribe set flush to the
right margin. In the thirteen flush or centred lines of Currier B a `q` word stands inside the line and never last.

Machine: `FollowerMark`. The message is the text without `q`; the writer puts `q` in front of a word only when
another word of the paragraph follows it, the reader drops every `q`. `read(write(x)) == x` on every paragraph.

Measure: the share of words with `q` in front at places where the text goes on (last word of a line, word before a
drawing) and where it stops (last word of a paragraph), with the second and third word from the paragraph end.

Null: words dealt from inside the lines that follow a word with the same last sign and the same bench, once with
and once without the same length. This null is the seam working forward alone.

Check: three planted places cut from inside the lines: as they stand, as they stand but with long words, and with
`q` dropped from half of the words. The first two must stay silent and the third must be seen.

Run from the repository root: python3 -B data/results/2026-12-27_lab_q_needs_a_follower/machine.py --reading zl
"""

import re
import sys
import math
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from collections.abc import Callable

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"))

import harness

MARK = "q"
CLEAN = ("f85r1", "f66r")
FLUSH = ("Pr", "Pc", "Pt")
BENCH_WITH_GALLOWS = re.compile(r"c[ktpf]h")
ENDS = "ynrlmsod"
MIN_WORDS = 4
MIN_POOL = 5
DEALS = 300
CHECKS = 30
CHECK_DEALS = 100
CHECK_SIZE = 450
RATE = 0.5
SHORT_LINE = 0.7
SHOWN = 16
FAR_WORDS = 9
FAR_LINES = 6
REACH = 4
OPEN_GALLOWS = re.compile(r"o[ktpf]")
BENCH_FIRST = re.compile(r"[cs]h|c[ktpf]h")
CORE = re.compile(r"c[ktpf]h|[cs]h|[ktpf]")
SHORT_WORD = re.compile(r"[oa][lr]")
FRONT_KINDS = ("q", "o", "ol, al, or, ar", "l, r", "nothing", "y", "d", "s", "other")
FRONTS = ("q", "o and a gallows", "gallows", "bench", "o", "y", "d", "s", "l", "a", "other")
INSIDE = "inside"
GOES_ON = ("before the last of a line", "last of a line", "before a drawing")
STOPS = ("third from the paragraph end", "second from the paragraph end", "last of a paragraph")
NO_WORD_BEFORE = ("after a drawing", "first of a line")
PLACES = (*GOES_ON, *STOPS, *NO_WORD_BEFORE)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--language", default="B", choices=("A", "B"))
    args = parser.parse_args()

    rng = random.Random(20261227)
    pages = load_pages(args.reading)
    sites = [site for page in pages if page.language == args.language for site in sites_of(page)]
    inside = [site for site in sites if site.place == INSIDE]
    pools = pools_of(inside)
    print(f"reading {args.reading}, language {args.language}: {len(inside)} words inside lines")

    check_both_ways(pages, args.language)
    check_the_test(inside, pools, rng)
    show_places(sites, pools, rng)
    show_after_y(sites, pools, rng)
    show_paragraph_ends(sites, pools, rng)
    show_trace(sites, pools, rng)
    show_fronts(sites, pools, rng)
    show_front_of_the_same_body(sites, rng)
    show_short_word_before(sites)
    show_run_to_the_end(pages, args.language, pools, rng)
    show_reach(pages, args.language, pools, rng)
    show_front_further_back(pages, args.language, sites, rng)
    show_flush_lines(pages, sites, args.language)
    show_anchor()


def check_both_ways(pages: list, language: str) -> None:
    """
    The reader gets the unmarked text back from every paragraph; the strict writer fails where a `q` word is last.
    """
    machine = FollowerMark(MARK)
    paragraphs = [
        [word.written for line in paragraph for word in line if is_word(word)]
        for page in pages
        if page.language == language
        for paragraph in page.paragraphs
    ]
    paragraphs = [words for words in paragraphs if len(words) >= 2]
    missed = 0
    for words in paragraphs:
        plain = machine.read(words)
        wanted = [word.startswith(MARK) for word in words]
        written = machine.write(plain, wanted)
        assert machine.read(written) == plain
        missed += written != words

    print(f"\nboth ways: {len(paragraphs)} paragraphs read back without the mark, all of them")
    print(f"  the strict writer does not write {missed} paragraphs as they stand (their last word begins with q)")


def check_the_test(inside: list["Site"], pools: dict[tuple, list[str]], rng: random.Random) -> None:
    """
    Planted places of the size of the paragraph ends, cut from inside the lines.
    """
    long_ones = [site for site in inside if len(site.word) >= 6]
    plants = {
        "seam alone": lambda: rng.sample(inside, CHECK_SIZE),
        "seam alone, long words": lambda: rng.sample(long_ones, CHECK_SIZE // 2)
        + rng.sample(inside, CHECK_SIZE - CHECK_SIZE // 2),
        "mark dropped from a half": lambda: [dropped(site, rng) for site in rng.sample(inside, CHECK_SIZE)],
    }
    print(f"\ncheck of the test: {CHECKS} planted places of {CHECK_SIZE} words each, z against the same deals")
    for name, plant in plants.items():
        found = []
        variety = []
        for _ in range(CHECKS):
            planted = plant()
            found.append(against_deals(planted, pools, rng, True, CHECK_DEALS)[3])
            variety.append(against_deals(planted, pools, rng, True, CHECK_DEALS, different_in_a_hundred)[3])

        beyond = sum(abs(z) > 2 for z in found)
        print(
            f"  {name:26s} z mean {statistics.mean(found):+5.1f}, spread {statistics.stdev(found):4.1f},"
            f" beyond 2 in {beyond} of {CHECKS}; different words in a hundred, z mean {statistics.mean(variety):+5.1f}"
        )


def show_places(sites: list["Site"], pools: dict[tuple, list[str]], rng: random.Random) -> None:
    print(f"\nshare of words with {MARK} in front, in percent; dealt words follow the same last sign and bench")
    print(f"  {'place':30s} {'words':>6s} {'seen':>6s} {'dealt':>13s} {'z':>6s} {'same length':>13s} {'z':>6s}")
    for place in (INSIDE, *PLACES):
        print_row(place, [site for site in sites if site.place == place], pools, rng)


def show_after_y(sites: list["Site"], pools: dict[tuple, list[str]], rng: random.Random) -> None:
    print("\nthe same, only words that follow a word ending in y")
    print(f"  {'place':30s} {'words':>6s} {'seen':>6s} {'dealt':>13s} {'z':>6s} {'same length':>13s} {'z':>6s}")
    for place in (INSIDE, *GOES_ON, *STOPS):
        chosen = [site for site in sites if site.place == place and site.before and site.before.endswith("y")]
        print_row(place, chosen, pools, rng)


def show_paragraph_ends(sites: list["Site"], pools: dict[tuple, list[str]], rng: random.Random) -> None:
    last = [site for site in sites if site.place == "last of a paragraph"]
    print("\nlast word of a paragraph by its line")
    print(f"  {'line':30s} {'words':>6s} {'seen':>6s} {'dealt':>13s} {'z':>6s} {'same length':>13s} {'z':>6s}")
    print_row("ends before the margin", [site for site in last if site.fullness < SHORT_LINE], pools, rng)
    print_row("reaches the margin", [site for site in last if site.fullness >= SHORT_LINE], pools, rng)

    marked = [site for site in last if site.word.startswith(MARK)]
    print(f"\nparagraphs whose last word begins with {MARK}: {len(marked)} of {len(last)}")
    print("  " + ", ".join(f"{word} {count}" for word, count in Counter(s.word for s in marked).most_common(SHOWN)))
    print("  " + "; ".join(f"{site.locus} {site.before} {site.word}" for site in marked[:SHOWN]))


def show_run_to_the_end(pages: list, language: str, pools: dict[tuple, list[str]], rng: random.Random) -> None:
    """
    How far from the paragraph end the loss reaches: by word within the last line and by line.
    """
    by_word, by_line, _ = ends_and_runs(pages, language)
    print("\nlast line of a paragraph, by word counted from the end")
    print(f"  {'word':30s} {'words':>6s} {'seen':>6s} {'dealt':>13s} {'z':>6s} {'same length':>13s} {'z':>6s}")
    for back in range(1, FAR_WORDS + 1):
        print_row(f"{back} from the end", by_word.get(back, []), pools, rng)

    print("\nwords inside a line (not its first, last or the one before the last), by line counted from the end")
    print(f"  {'line':30s} {'words':>6s} {'seen':>6s} {'dealt':>13s} {'z':>6s} {'same length':>13s} {'z':>6s}")
    for back in range(1, FAR_LINES + 1):
        print_row(f"line {back} from the end", by_line.get(back, []), pools, rng)


def show_trace(sites: list["Site"], pools: dict[tuple, list[str]], rng: random.Random) -> None:
    """
    Is the mark simply left off (`qokeey` written `okeey`)? Then words with `o` and a gallows in front gain what
    the marked words lose and the two together stay. The planted place is the same step on dealt words.
    """
    traces = (
        ("q in front", marked_share),
        ("o and a gallows in front", open_share),
        ("either of the two", either_share),
        ("different words in a hundred", different_in_a_hundred),
    )
    print("\ntrace of the mark left off, against words of the same length after the same last sign and bench")
    print(f"  {'place':30s} {'measure':30s} {'seen':>6s} {'dealt':>13s} {'z':>6s}   planted, z")
    for place in ("last of a line", *STOPS):
        chosen = [site for site in sites if site.place == place]
        planted = [dropped(redealt(site, pools, rng), rng) for site in chosen]
        for name, measure in traces:
            seen, mean, spread, z = against_deals(chosen, pools, rng, True, DEALS, measure)
            plant_z = against_deals(planted, pools, rng, True, DEALS, measure)[3]
            print(f"  {place:30s} {name:30s} {seen:6.1f} {mean:6.1f} +-{spread:4.1f} {z:+6.1f}   {plant_z:+6.1f}")


def show_fronts(sites: list["Site"], pools: dict[tuple, list[str]], rng: random.Random) -> None:
    """
    What stands in front of the word where the marked words are missing.
    """
    places = ("last of a line", "second from the paragraph end", "last of a paragraph")
    print("\nfront of the word, share in percent and z against words of the same length after the same sign and bench")
    print(f"  {'front':22s}" + "".join(f" {place:>32s}" for place in places))
    for front in FRONTS:
        row = f"  {front:22s}"
        for place in places:
            chosen = [site for site in sites if site.place == place]
            seen, mean, _, z = against_deals(chosen, pools, rng, True, DEALS, share_of_front(front))
            row += f" {seen:11.1f} vs {mean:5.1f}  z {z:+5.1f}  "

        print(row)


def show_front_of_the_same_body(sites: list["Site"], rng: random.Random) -> None:
    """
    Words with a gallows or a bench, cut before it: what stands before the same body inside the lines and at
    the place. The deal gives every body a front that the same body carries inside the lines.
    """
    fronts_of: dict[tuple, list[str]] = {}
    for site in sites:
        if site.place == INSIDE and CORE.search(site.word):
            front, body = cut_before_the_core(site.word)
            for key in body_keys(body):
                fronts_of.setdefault(key, []).append(front)

    places = ("last of a line", "second from the paragraph end", "last of a paragraph")
    print("\nfront before the same body (the word from its first gallows or bench on), percent and z")
    print(f"  {'front':22s}" + "".join(f" {place:>32s}" for place in places))
    rows = {kind: f"  {kind:22s}" for kind in FRONT_KINDS}
    for place in places:
        cut = [cut_before_the_core(site.word) for site in sites if site.place == place and CORE.search(site.word)]
        drawn_from = [
            next(fronts_of[key] for key in body_keys(body) if len(fronts_of.get(key, ())) >= MIN_POOL)
            for _, body in cut
        ]
        seen = Counter(kind_of_front(front) for front, _ in cut)
        dealt = [Counter(kind_of_front(rng.choice(pool)) for pool in drawn_from) for _ in range(DEALS)]
        for kind in FRONT_KINDS:
            shares = [100 * deal[kind] / len(cut) for deal in dealt]
            mean = statistics.mean(shares)
            z = (100 * seen[kind] / len(cut) - mean) / (statistics.stdev(shares) or 1.0)
            rows[kind] += f" {100 * seen[kind] / len(cut):11.1f} vs {mean:5.1f}  z {z:+5.1f}  "

    print("\n".join(rows.values()))


def show_short_word_before(sites: list["Site"]) -> None:
    """
    Is `olkedy` only `ol kedy` written together? Then glued and apart would add up to the same share everywhere.
    """
    places = (INSIDE, "before the last of a line", "last of a line", *STOPS)
    print("\nwords with a gallows or a bench: ol, al, or, ar glued in front, or standing apart right before; percent")
    print(f"  {'place':30s} {'words':>6s} {'glued':>6s} {'apart':>6s} {'both':>6s} {'z of both against inside':>26s}")
    usual = 0.0
    for place in places:
        cut = [
            (site.before, *cut_before_the_core(site.word))
            for site in sites
            if site.place == place and CORE.search(site.word)
        ]
        glued = sum(SHORT_WORD.fullmatch(front) is not None for _, front, _ in cut) / len(cut)
        apart = sum(
            SHORT_WORD.fullmatch(before) is not None for before, front, _ in cut if not SHORT_WORD.fullmatch(front)
        ) / len(cut)
        both = glued + apart
        usual = usual or both
        z = (both - usual) / math.sqrt(usual * (1 - usual) / len(cut))
        print(f"  {place:30s} {len(cut):6d} {100 * glued:6.1f} {100 * apart:6.1f} {100 * both:6.1f} {z:+26.1f}")


def show_front_further_back(pages: list, language: str, sites: list["Site"], rng: random.Random) -> None:
    """
    The same lines as their own control: the front before the same body on the words further from the end. A
    page that only had its own share of fronts would show there as well.
    """
    by_word, _, _ = ends_and_runs(pages, language)
    fronts_of: dict[tuple, list[str]] = {}
    for site in sites:
        if site.place == INSIDE and CORE.search(site.word):
            front, body = cut_before_the_core(site.word)
            for key in body_keys(body):
                fronts_of.setdefault(key, []).append(front)

    kinds = ("q", "o", "ol, al, or, ar")
    print("\nlast line of a paragraph: front before the same body by word from the end, percent, dealt and z")
    print(f"  {'words from the end':20s} {'words':>6s}" + "".join(f" {kind:>26s}" for kind in kinds))
    for name, backs in (("1", (1,)), ("2", (2,)), ("3", (3,)), ("4 to 6", (4, 5, 6)), ("7 to 9", (7, 8, 9))):
        cut = [
            cut_before_the_core(site.word) for back in backs for site in by_word.get(back, []) if CORE.search(site.word)
        ]
        drawn_from = [
            next(fronts_of[key] for key in body_keys(body) if len(fronts_of.get(key, ())) >= MIN_POOL)
            for _, body in cut
        ]
        seen = Counter(kind_of_front(front) for front, _ in cut)
        dealt = [Counter(kind_of_front(rng.choice(pool)) for pool in drawn_from) for _ in range(DEALS)]
        row = f"  {name:20s} {len(cut):6d}"
        for kind in kinds:
            shares = [100 * deal[kind] / len(cut) for deal in dealt]
            mean = statistics.mean(shares)
            z = (100 * seen[kind] / len(cut) - mean) / (statistics.stdev(shares) or 1.0)
            row += f" {100 * seen[kind] / len(cut):7.1f} vs {mean:5.1f}  z {z:+5.1f}"

        print(row)


def show_reach(pages: list, language: str, pools: dict[tuple, list[str]], rng: random.Random) -> None:
    """
    Does the loss two and three words before the end follow from the last word alone? Planted ends are runs of
    consecutive words from inside the lines, kept less often when their last word is marked.
    """
    by_word, _, runs = ends_and_runs(pages, language)
    seen, _, _, _ = against_deals(by_word[1], pools, rng, True, DEALS)
    usual = marked_share([run[0].word for run in runs])
    kept = seen / usual
    found: dict[int, list[float]] = {back: [] for back in range(1, REACH + 1)}
    for _ in range(CHECKS):
        planted = []
        while len(planted) < CHECK_SIZE:
            run = rng.choice(runs)
            if not run[0].word.startswith(MARK) or rng.random() < kept:
                planted.append(run)

        for back, values in found.items():
            values.append(against_deals([run[back - 1] for run in planted], pools, rng, True, CHECK_DEALS)[3])

    print(f"\nreach: planted ends where only the last word is touched (a marked last word kept in {kept:.2f} of cases)")
    print(f"  {'word':30s} {'planted z':>10s} {'spread':>7s} {'manuscript z':>13s}")
    for back, values in found.items():
        z = against_deals(by_word[back], pools, rng, True, DEALS)[3]
        print(
            f"  {str(back) + ' from the end':30s} {statistics.mean(values):+10.1f} {statistics.stdev(values):7.1f}"
            f" {z:+13.1f}"
        )


def show_flush_lines(pages: list, sites: list["Site"], language: str) -> None:
    """
    Lines that the scribe set flush right (Pr), centred (Pc) or apart as a title (Pt): he knew all their words
    before he wrote the first one.
    """
    margin = [site.word for site in sites if site.place == "last of a line"]
    inside = [site.word for site in sites if site.place == INSIDE]
    m_rate = sum(word.endswith("m") for word in margin) / len(margin)
    q_rate = sum(word.startswith(MARK) for word in inside) / len(inside)

    print("\nlines set flush right (Pr), centred (Pc) or apart (Pt)")
    counts: dict[tuple[str, str], Counter] = {}
    for page in pages:
        lines: dict[str, list] = {}
        for word in page.words():
            if word.locus_type in FLUSH and is_word(word):
                lines.setdefault(word.locus, []).append(word)

        for locus, found in lines.items():
            words = [word.written for word in found]
            kind = found[0].locus_type
            tally = counts.setdefault((page.language, kind), Counter())
            tally["lines"] += 1
            tally["last ends in m"] += words[-1].endswith("m")
            tally["last begins with q"] += words[-1].startswith(MARK)
            tally["q before the last"] += sum(word.startswith(MARK) for word in words[:-1])
            tally["words before the last"] += len(words) - 1
            print(f"  {page.language or '-'} {kind} {locus:10s} {' '.join(words)}")

    for (written_in, kind), tally in sorted(counts.items(), key=lambda item: (str(item[0][0]), item[0][1])):
        print(
            f"  language {written_in or '-'} {kind}: {tally['lines']} lines, last word ends in m {tally['last ends in m']},"
            f" begins with {MARK} {tally['last begins with q']};"
            f" {MARK} before the last {tally['q before the last']} of {tally['words before the last']}"
        )

    flush = counts.get((language, "Pr"), Counter())
    every = sum((tally for (written_in, _), tally in counts.items() if written_in == language), Counter())
    print(
        f"  ordinary last word of a line ends in m in {100 * m_rate:.1f} %; inside a line {100 * q_rate:.1f} % begin with q"
    )
    print(
        f"  {language} flush right: m on {flush['last ends in m']} of {flush['lines']} lines,"
        f" chance of that many or more {tail(flush['last ends in m'], flush['lines'], m_rate):.4f}"
    )
    print(
        f"  {language} all three kinds: {MARK} on {every['last begins with q']} of {every['lines']} last words,"
        f" chance of that few {1 - tail(every['last begins with q'] + 1, every['lines'], q_rate):.3f}"
    )


def show_anchor() -> None:
    """
    The two pages read from the scan: where the `q` words stand in their paragraphs.
    """
    harness.attach_voynich_box()
    from box import sources

    print("\nanchor pages in the clean reading")
    for page in sources.pages(kind="P"):
        if page.name not in CLEAN:
            continue

        every = [word.written for word in page.words() if is_word(word)]
        ends = []
        for paragraph in page.paragraphs:
            words = [word.written for line in paragraph for word in line if is_word(word)]
            if len(words) >= 2:
                ends.append(words[-1])

        print(
            f"  {page.name}: {sum(word.startswith(MARK) for word in every)} of {len(every)} words begin with {MARK};"
            f" last words of paragraphs: {' '.join(ends)}"
        )


def print_row(name: str, chosen: list["Site"], pools: dict[tuple, list[str]], rng: random.Random) -> None:
    if len(chosen) < MIN_POOL:
        print(f"  {name:30s} {len(chosen):6d}   too few")
        return

    seen, mean, spread, z = against_deals(chosen, pools, rng, False, DEALS)
    _, sized_mean, sized_spread, sized_z = against_deals(chosen, pools, rng, True, DEALS)
    print(
        f"  {name:30s} {len(chosen):6d} {seen:6.1f} {mean:6.1f} +-{spread:4.1f} {z:+6.1f}"
        f" {sized_mean:6.1f} +-{sized_spread:4.1f} {sized_z:+6.1f}"
    )


def against_deals(
    chosen: list["Site"],
    pools: dict[tuple, list[str]],
    rng: random.Random,
    with_length: bool,
    deals: int,
    measure: Callable[[list[str]], float] | None = None,
) -> tuple[float, float, float, float]:
    """
    Seen value of the measure (the share of marked words unless told otherwise), mean and spread of the deals, z.
    """
    measure = measure or marked_share
    drawn_from = [pool_for(site, pools, with_length) for site in chosen]
    seen = measure([site.word for site in chosen])
    dealt = [measure([rng.choice(pool) for pool in drawn_from]) for _ in range(deals)]
    mean = statistics.mean(dealt)
    spread = statistics.stdev(dealt)
    return seen, mean, spread, (seen - mean) / spread


def pool_for(site: "Site", pools: dict[tuple, list[str]], with_length: bool) -> list[str]:
    end = end_of(site.before)
    bench = bench_of(site.before)
    size = len(site.word)
    keys = (
        (("lb", size, end, bench), ("le", size, end), ("l", size), ("all",))
        if with_length
        else (("eb", end, bench), ("e", end), ("all",))
    )
    for key in keys:
        if len(pools.get(key, ())) >= MIN_POOL:
            return pools[key]

    return pools[("all",)]


def pools_of(inside: list["Site"]) -> dict[tuple, list[str]]:
    pools: dict[tuple, list[str]] = {}
    for site in inside:
        end = end_of(site.before)
        bench = bench_of(site.before)
        size = len(site.word)
        for key in (("lb", size, end, bench), ("le", size, end), ("l", size), ("eb", end, bench), ("e", end), ("all",)):
            pools.setdefault(key, []).append(site.word)

    return pools


def sites_of(page) -> list["Site"]:
    """
    Every word of the page that stands at one of the places, with the word before it in the same piece of a line.
    """
    sites = []
    for paragraph in page.paragraphs:
        signs = [sum(len(word.written) + 1 for word in line if is_word(word)) for line in paragraph]
        for number, line in enumerate(paragraph):
            if number == 0:
                continue

            words = [word for word in line if is_word(word)]
            pieces = [[word for word in words if word.part == part] for part in sorted({w.part for w in words})]
            is_last = number == len(paragraph) - 1
            others = signs[:number] + signs[number + 1 :]
            fullness = signs[number] / statistics.median(others) if others else 1.0
            for index, piece in enumerate(pieces):
                goes_on = index < len(pieces) - 1
                if index and len(piece) >= 2:
                    sites.append(site_at(piece, 0, "after a drawing", fullness))

                if goes_on and len(piece) >= 2:
                    sites.append(site_at(piece, len(piece) - 1, "before a drawing", fullness))

                if goes_on:
                    continue

                if is_last:
                    for back, place in enumerate(reversed(STOPS), start=1):
                        if len(piece) > back:
                            sites.append(site_at(piece, len(piece) - back, place, fullness))

                    continue

                if len(pieces) > 1 or len(piece) < MIN_WORDS:
                    continue

                sites.append(site_at(piece, 0, "first of a line", fullness))
                sites.append(site_at(piece, len(piece) - 2, "before the last of a line", fullness))
                sites.append(site_at(piece, len(piece) - 1, "last of a line", fullness))
                sites.extend(site_at(piece, place, INSIDE, fullness) for place in range(1, len(piece) - 2))

    return sites


def ends_and_runs(pages: list, language: str) -> tuple[dict[int, list["Site"]], dict[int, list["Site"]], list]:
    """
    Words of the last line of a paragraph by their count from the end, words inside lines by the count of the line
    from the end, and runs of consecutive words from inside the lines (the last word of the run first).
    """
    by_word: dict[int, list[Site]] = {}
    by_line: dict[int, list[Site]] = {}
    runs = []
    for page in pages:
        if page.language != language:
            continue

        for paragraph in page.paragraphs:
            lines = [[word for word in line if is_word(word)] for line in paragraph]
            whole = [line for line in lines[1:] if len({word.part for word in line}) == 1]
            for line in whole[:-1]:
                runs.extend(
                    [site_at(line, end - back, "", 1.0) for back in range(REACH)] for end in range(REACH, len(line) - 1)
                )

            if len(lines) < 2 or not lines[-1] or len({word.part for word in lines[-1]}) > 1:
                continue

            last = lines[-1]
            for back in range(1, len(last)):
                by_word.setdefault(back, []).append(site_at(last, len(last) - back, "", 1.0))

            for back, line in enumerate(reversed(whole), start=1):
                if len(line) >= MIN_WORDS:
                    by_line.setdefault(back, []).extend(site_at(line, at, "", 1.0) for at in range(1, len(line) - 2))

    return by_word, by_line, runs


def redealt(site: "Site", pools: dict[tuple, list[str]], rng: random.Random) -> "Site":
    return Site(rng.choice(pool_for(site, pools, True)), site.before, site.place, site.locus, site.kind, site.fullness)


def site_at(piece: list, index: int, place: str, fullness: float) -> "Site":
    word = piece[index]
    before = piece[index - 1].written if index else ""
    return Site(word.written, before, place, word.locus, word.locus_type, fullness)


def load_pages(reading: str) -> list:
    harness.attach_voynich_box()
    from box import sources

    return list(sources.pages(reading=reading, kind="P"))


def dropped(site: "Site", rng: random.Random) -> "Site":
    if site.word.startswith(MARK) and rng.random() < RATE:
        return Site(site.word.removeprefix(MARK), site.before, site.place, site.locus, site.kind, site.fullness)

    return site


def marked_share(words: list[str]) -> float:
    return 100 * sum(word.startswith(MARK) for word in words) / len(words)


def open_share(words: list[str]) -> float:
    return 100 * sum(OPEN_GALLOWS.match(word) is not None for word in words) / len(words)


def either_share(words: list[str]) -> float:
    return marked_share(words) + open_share(words)


def share_of_front(front: str) -> Callable[[list[str]], float]:
    return lambda words: 100 * sum(front_of(word) == front for word in words) / len(words)


def front_of(word: str) -> str:
    if word.startswith(MARK):
        return "q"

    if OPEN_GALLOWS.match(word):
        return "o and a gallows"

    if BENCH_FIRST.match(word):
        return "bench"

    if word[0] in "ktpf":
        return "gallows"

    return word[0] if word[0] in "oydsla" else "other"


def cut_before_the_core(word: str) -> tuple[str, str]:
    start = CORE.search(word).start()
    return word[:start], word[start:]


def body_keys(body: str) -> tuple[tuple, ...]:
    core = CORE.match(body).group()
    return (("body", body), ("core and end", core, body[-1]), ("core", core), ("any",))


def kind_of_front(front: str) -> str:
    if front.startswith(MARK):
        return "q"

    if front in ("", "o", "y", "d", "s"):
        return front or "nothing"

    if SHORT_WORD.fullmatch(front):
        return "ol, al, or, ar"

    return "l, r" if front in ("l", "r") else "other"


def different_in_a_hundred(words: list[str]) -> float:
    return 100 * len(set(words)) / len(words)


def end_of(before: str) -> str:
    if not before:
        return ""

    return before[-1] if before[-1] in ENDS else "other"


def bench_of(before: str) -> str:
    if "sh" in before:
        return "sh"

    if BENCH_WITH_GALLOWS.search(before):
        return "cxh"

    return "ch" if "ch" in before else "none"


def is_word(word) -> bool:
    return bool(word.written) and word.written.isalpha()


def tail(hits: int, trials: int, rate: float) -> float:
    return sum(math.comb(trials, k) * rate**k * (1 - rate) ** (trials - k) for k in range(hits, trials + 1))


@dataclass(frozen=True)
class FollowerMark:
    mark: str

    def write(self, plain: list[str], wanted: list[bool]) -> list[str]:
        last = len(plain) - 1
        return [
            self.mark + word if wish and index < last else word for index, (word, wish) in enumerate(zip(plain, wanted))
        ]

    def read(self, written: list[str]) -> list[str]:
        return [word.removeprefix(self.mark) for word in written]


@dataclass(frozen=True)
class Site:
    word: str
    before: str
    place: str
    locus: str
    kind: str
    fullness: float


if __name__ == "__main__":
    main()
