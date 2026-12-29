"""
Three tests proposed by the "historian" agent (docs/archiv/hypotezy_agenti/historik.md), 2 Oct 2026.

1. A wheel or table whose setting changes with every line and is noted by the first glyph of the line.
   Then lines that start with the same glyph share a key: the words INSIDE the line (first word left out)
   depend on the first glyph, and inside one class of lines word order and repeated runs come back.
   a) bits the first glyph of the line tells about a word inside it, against the first glyphs shuffled among
      the lines of the same page (page colour stays),
   b) held-out gain from the previous word, lines of one class only, against the same number of lines
      taken at random,
   c) repeated runs of 3 words between lines of one class, against random classes of the same sizes.
   Control: a Latin text in lines of 9 words, every line under one of 6 word-level keys named by a letter.
2. A sparse message: only marked words carry it. Streams of the words that have a bench (ch/sh), a gallows,
   a bench gallows (cth ckh cph cfh), no beginning, the beginning qo: held-out gain from the previous word
   of the stream, against the stream shuffled inside the page.
3. Do long glyph strings repeat in the content-free generator as often as in the manuscript?

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_key.py
"""

from __future__ import annotations

import math
import random
import statistics
from collections import Counter
from gen_d import BEST
from gen_d import generate
from repeats import measure as repeated
from lines import voynich_paragraphs
from extra_letter import read
from word_parts import split
from lm_gain import read_text
from part_attention import gain
from collections import defaultdict

SHUFFLES = 60
KEYS = 6


def main() -> None:
    rng = random.Random(101)
    paragraphs = read()
    for language in ("A", "B"):
        pages = defaultdict(list)
        for number, (lang, paragraph) in enumerate(paragraphs):
            if lang == language:
                for line in paragraph[1:]:
                    if len(line) >= 4:
                        pages[number].append((line[0][0], ["".join(w) for w in line[1:]]))
        report(f"Voynich {language}, lines 2+ of paragraphs", list(pages.values()), rng)

    latin = read_text("latin_herbarium_egerton747")[:20_000]
    keyed, plain = [], []
    for start in range(0, len(latin), 9 * 30):
        page_keyed, page_plain = [], []
        for k in range(start, min(start + 9 * 30, len(latin)), 9):
            words = latin[k : k + 9]
            key = rng.randrange(KEYS)
            page_keyed.append((str(key), [f"{w}{key}" for w in words[1:]]))
            page_plain.append((words[0][0], words[1:]))
        keyed.append(page_keyed)
        plain.append(page_plain)
    report("control: Latin, a key per line named by its first letter", keyed, rng)
    report("control: Latin as written, lines of 9 words", plain, rng)

    print("\n  2. streams of marked words: held-out gain from the previous word of the stream, above the stream shuffled inside the page")
    marks = {
        "has a bench (ch, sh)": lambda w: "ch" in w or "sh" in w,
        "has a plain gallows (k t p f)": lambda w: any(g in w for g in "ktpf"),
        "has a bench gallows": lambda w: any(g in w for g in ("cth", "ckh", "cph", "cfh")),
        "no beginning": lambda w: not split(w)[0],
        "beginning qo": lambda w: split(w)[0] == ("q", "o"),
        "no ending": lambda w: not split(w)[2],
        "longer than 6 glyphs": lambda w: len(w) > 6,
    }
    for language in ("A", "B"):
        pages = defaultdict(list)
        for number, (lang, paragraph) in enumerate(paragraphs):
            if lang == language:
                pages[number] += [w for line in paragraph for w in line]
        for name, mark in marks.items():
            streams = [["".join(w) for w in page if mark(w)] for page in pages.values()]
            streams = [s for s in streams if len(s) >= 4]
            null = statistics.fmean(stream_gain([rng.sample(s, len(s)) for s in streams]) for _ in range(10))
            print(f"     {language} {name:<32}{sum(map(len, streams)):>7} words   {stream_gain(streams) - null:>7.3f}")

    print("\n  3. positions per 1000 inside a repeated run (3 / 4 words; 12 / 16 / 20 glyphs), first 10 000 words of B")
    template = voynich_paragraphs("B")
    real = [w for p in template for line in p for w in line][:10_000]
    values = repeated(real)
    print(f"     Voynich B (variants merged)        {values[0]:>7.1f}{values[1]:>7.1f}   {values[4]:>7.1f}{values[5]:>7.1f}{values[6]:>7.1f}")
    for seed in (101, 7, 8):
        fake = [w for p in generate(template, random.Random(seed), *BEST) for line in p for w in line][:10_000]
        values = repeated(fake)
        print(f"     content-free generator, seed {seed:<4} {values[0]:>7.1f}{values[1]:>7.1f}   {values[4]:>7.1f}{values[5]:>7.1f}{values[6]:>7.1f}")
    mixed = real[:]
    rng.shuffle(mixed)
    values = repeated(mixed)
    print(f"     Voynich B, words shuffled          {values[0]:>7.1f}{values[1]:>7.1f}   {values[4]:>7.1f}{values[5]:>7.1f}{values[6]:>7.1f}")


def report(label: str, pages: list[list[tuple[str, list[str]]]], rng: random.Random) -> None:
    lines = [line for page in pages for line in page]
    observed = information(lines)
    nulls = []
    for _ in range(SHUFFLES):
        mixed = []
        for page in pages:
            keys = [k for k, _ in page]
            rng.shuffle(keys)
            mixed += [(k, words) for k, (_, words) in zip(keys, page)]
        nulls.append(information(mixed))
    classes = [k for k, n in Counter(k for k, _ in lines).most_common(6) if n >= 60]
    inside, outside, runs, runs_null = [], [], 0, []
    for key in classes:
        own = [words for k, words in lines if k == key]
        inside.append(line_gain(own))
        outside.append(statistics.fmean(line_gain(rng.sample([w for _, w in lines], len(own))) for _ in range(6)))
    sizes = [sum(k == key for k, _ in lines) for key in classes]
    runs = sum(shared_runs([words for k, words in lines if k == key]) for key in classes)
    for _ in range(20):
        pool = rng.sample([w for _, w in lines], len(lines))
        start, total = 0, 0
        for size in sizes:
            total += shared_runs(pool[start : start + size])
            start += size
        runs_null.append(total)
    print(f"\n  1. {label}: {len(lines)} lines, classes {' '.join(classes)}")
    print(f"     a) first glyph -> word inside the line: {1000 * observed:.1f} mbit per word; first glyphs shuffled inside the page: {1000 * statistics.fmean(nulls):.1f} (highest {1000 * max(nulls):.1f})")
    print(f"     b) gain from the previous word inside one class: {statistics.fmean(inside):.3f}; same number of random lines: {statistics.fmean(outside):.3f}")
    print(f"     c) runs of 3 words shared by two lines of one class: {runs}; random classes: {statistics.fmean(runs_null):.1f} (highest {max(runs_null)})")


def information(lines: list[tuple[str, list[str]]]) -> float:
    joint = Counter((k, w) for k, words in lines for w in words)
    keys = Counter()
    words = Counter()
    for (k, w), n in joint.items():
        keys[k] += n
        words[w] += n
    total = sum(joint.values())
    return sum(n / total * math.log2(n * total / (keys[k] * words[w])) for (k, w), n in joint.items())


def line_gain(lines: list[list[str]]) -> float:
    train = [(a, b) for line in lines[::2] for a, b in zip(line, line[1:])]
    test = [(a, b) for line in lines[1::2] for a, b in zip(line, line[1:])]
    return gain(train, test)


def stream_gain(streams: list[list[str]]) -> float:
    train = [(a, b) for s in streams[::2] for a, b in zip(s, s[1:])]
    test = [(a, b) for s in streams[1::2] for a, b in zip(s, s[1:])]
    return gain(train, test)


def shared_runs(lines: list[list[str]]) -> int:
    seen = Counter()
    for line in lines:
        for run in {tuple(line[i : i + 3]) for i in range(len(line) - 2)}:
            seen[run] += 1
    return sum(n - 1 for n in seen.values() if n > 1)


if __name__ == "__main__":
    main()
