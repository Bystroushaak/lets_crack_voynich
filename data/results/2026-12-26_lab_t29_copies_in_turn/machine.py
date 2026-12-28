"""
Task 29, step 1: one letter per word, four copies of each sign, which copy does the hand take?

Each letter sits on one sign of the row of seventeen, which stands four times on ring 2. The word
written is what the chosen copy gives, one fixed word per (sign, copy). Three rules for the copy:
`per_letter` (RemoteFox 15 Dec: first, second, third, fourth, counted for each letter),
`stay` (the same, but the hand does not move when the same letter comes again at once),
`seam` (the copy is chosen by the last sign of the word before, as M89 found).
Every rule restarts at the start of a line, so a slip stays in its line.
"""

from __future__ import annotations

import re
import sys
import random
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"))

import probes
import harness

RULES = ("per_letter", "stay", "seam")


def main() -> None:
    table, end_class = make_table(random.Random(7))
    lines = latin_lines()
    print("== Latin, 17 letters, line lengths of Currier B")
    for rule in RULES:
        written = [write(rule, line, table, end_class) for line in lines]
        assert [read(rule, line, table, end_class) for line in written] == lines
        print(f"  {rule:10} round trip {len(lines)}/{len(lines)} | {repeats(written)}")

    print("\n== Currier B prose, all lines")
    for reading in ("zl", "it"):
        b_lines = [list(l.words) for f in harness.load_b(reading).values() for p in f for l in p]
        print(f"  {reading}: {repeats(b_lines)}")

    print("\n== his clean pages")
    for page in ("f66r", "f85r1"):
        loaded = harness.load_clean(page, 3)
        clean = [[first_reading(w) for w in line.words] for line in loaded]
        print(f"  {page}: {repeats(clean)}")
        for line, words in zip(loaded, clean):
            for lag in (1, 2):
                for i in range(len(words) - lag):
                    if words[i] == words[i + lag]:
                        print(f"    lag {lag}: {line.locus} {' '.join(words[i : i + lag + 1])}")


def first_reading(word: str) -> str:
    """`k{o|a}lar` -> `kolar`: where the reading offers alternatives, take the first."""
    return re.sub(r"\{([^|}]*)[^}]*\}", r"\1", word)


def make_table(rng: random.Random) -> tuple[dict[tuple[int, int], str], dict[str, int]]:
    """One distinct word for each of the 68 places; each word ends in one of four kinds of sign."""
    table = {(sign, copy): f"w{sign}.{copy}" for sign in range(17) for copy in range(4)}
    return table, {word: rng.randrange(4) for word in table.values()}


def latin_lines() -> list[list[int]]:
    stream = probes.load_latin_stream(40000)
    lengths = [len(l.words) for f in harness.load_b("zl").values() for p in f for l in p]
    lines, at = [], 0
    for size in lengths:
        if at + size > len(stream):
            break
        lines.append(stream[at : at + size])
        at += size
    return lines


def write(rule: str, letters: list[int], table: dict, end_class: dict) -> list[str]:
    words, counters, before = [], defaultdict(int), None
    for letter in letters:
        copy = choose_copy(rule, letter, counters, before, end_class, words)
        words.append(table[letter, copy])
        before = letter
    return words


def choose_copy(rule: str, letter: int, counters: dict, before: int | None, end_class: dict, words: list[str]) -> int:
    if rule == "seam":
        return end_class[words[-1]] if words else 0
    if rule == "stay" and letter == before:
        return (counters[letter] - 1) % 4
    copy = counters[letter] % 4
    counters[letter] += 1
    return copy


def read(rule: str, words: list[str], table: dict, end_class: dict) -> list[int]:
    place = {word: key for key, word in table.items()}
    letters, counters, before, seen = [], defaultdict(int), None, []
    for word in words:
        letter, copy = place[word]
        expected = choose_copy(rule, letter, counters, before, end_class, seen)
        assert copy == expected, f"{rule}: {word} is copy {copy}, the rule gives {expected}"
        letters.append(letter)
        seen.append(word)
        before = letter
    return letters


def repeats(lines: list[list]) -> str:
    pairs = {lag: [0, 0] for lag in (1, 2, 4)}
    for line in lines:
        for lag, count in pairs.items():
            for i in range(len(line) - lag):
                count[0] += line[i] == line[i + lag]
                count[1] += 1
    return " | ".join(f"same word at lag {lag}: {100 * n / max(t, 1):.2f} %" for lag, (n, t) in pairs.items())


if __name__ == "__main__":
    main()
