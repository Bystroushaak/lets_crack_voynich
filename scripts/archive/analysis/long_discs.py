"""
Would longer discs, or more than one setting in a word, give the vocabulary of the manuscript? (RemoteFox, 3 Oct 2026)

The two discs of seventeen pieces and the counter of e (M7 of docs/archiv/hypotezy_agenti/mechanismus.md) write 867
different words at most; the manuscript has thousands and two thirds of them once. Seventeen is the number of
pieces above 1 % of the words, not the number of pieces there are. Three counts on the first SIZE paragraph words
of hands 2 and 3 as transcribed (no merging of free variants, so the numbers are larger than the 3 290 of the
merged text):

discs     Front pieces and back pieces of the words that fit the pattern front piece + count of e + back piece
          (scripts/slot_rings.py), with their frequencies, taken as two discs that turn independently: the
          commonest N pieces of each, and all of them. How many different words come out, how many of them once,
          and how many of the written words the manuscript has.
outside   The words that do not fit the pattern: how many, how many different, how many of them can be cut into
          two words that fit.
appended  One setting a word drawn from the words of the manuscript that fit the pattern, and in the share of
          words that the manuscript has outside the pattern a second setting written into the same word: any
          setting, or a short one (up to SHORT glyphs). Vocabulary and the length of the word against the
          manuscript. The first setting is drawn from the manuscript itself, so this is a count of what such a
          word-building gives, not a machine: it says nothing about order or about what is written.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/long_discs.py > long_discs_run.txt
"""

from __future__ import annotations

import random
import statistics
from slot_rings import cut
from slot_rings import three
from collections import Counter
from machines_words import manuscript

SIZE = 20000
HANDS = "23"
DISCS = (17, 30, 60, None)
RUNS = 10
SHORT = 2
SHOWN = 14

Word = tuple[str, ...]


def main() -> None:
    words = list(manuscript(HANDS, merged=False))[:SIZE]
    fitting = [w for w in words if cut(w)]
    outside = [w for w in words if not cut(w)]
    rng = random.Random(2)
    print(f"hands {HANDS}, first {len(words)} paragraph words as transcribed")
    show("all words", words)
    show("words that fit the pattern", fitting)
    show("words outside the pattern", outside)
    discs(fitting, rng)
    cuts(outside)
    appended(words, fitting, len(outside) / len(words), rng)


def once(words: list) -> float:
    seen = Counter(words)
    return sum(1 for n in seen.values() if n == 1) / len(seen)


def show(label: str, words: list[Word]) -> None:
    lengths = [len(w) for w in words]
    print(f"  {label:<44} {len(words):>6} written, {len(set(words)):>5} different, {once(words):.0%} once, length {statistics.fmean(lengths):.2f} ± {statistics.pstdev(lengths):.2f}")


def discs(fitting: list[Word], rng: random.Random) -> None:
    parts = [three(cut(w)) for w in fitting]
    real = set(parts)
    fronts, counts, backs = (Counter(p[k] for p in parts) for k in range(3))
    print(f"\n  discs: {len(fronts)} different front pieces, {len(counts)} counts of e, {len(backs)} different back pieces; the pattern words are {len(real)} different, {once(parts):.0%} once")
    for size in DISCS:
        runs = []
        for _ in range(RUNS):
            front, back = fronts.most_common(size), backs.most_common(size)
            drawn = list(
                zip(
                    rng.choices([p for p, _ in front], [n for _, n in front], k=len(parts)),
                    rng.choices(list(counts), list(counts.values()), k=len(parts)),
                    rng.choices([p for p, _ in back], [n for _, n in back], k=len(parts)),
                )
            )
            runs.append((len(set(drawn)), once(drawn), sum(w in real for w in drawn) / len(drawn), sum(w in real for w in set(drawn)) / len(set(drawn))))
        label = f"independent discs of {size}" if size else "independent discs of all pieces"
        print(f"    {label:<34} {mean(runs, 0):6.0f} different, {mean(runs, 1):.0%} once; of the written words the manuscript has {mean(runs, 2):.0%} of the tokens and {mean(runs, 3):.0%} of the different words")


def mean(runs: list[tuple], column: int) -> float:
    return statistics.fmean(run[column] for run in runs)


def cuts(outside: list[Word]) -> None:
    different = set(outside)
    two = sum(1 for w in different if any(cut(w[:k]) and cut(w[k:]) for k in range(1, len(w))))
    print(f"\n  outside: of the {len(different)} different words outside the pattern {two} ({two / len(different):.0%}) can be cut into two words that fit")
    print("    commonest: " + ", ".join(f"{''.join(w)} {n}" for w, n in Counter(outside).most_common(SHOWN)))


def appended(words: list[Word], fitting: list[Word], share: float, rng: random.Random) -> None:
    print(f"\n  appended: one setting a word, in {share:.0%} of the words a second setting in the same word")
    for label, second in (("the second setting is any setting", fitting), (f"the second setting is short (up to {SHORT} glyphs)", [w for w in fitting if len(w) <= SHORT])):
        runs = []
        for _ in range(RUNS):
            made = [rng.choice(fitting) + (rng.choice(second) if rng.random() < share else ()) for _ in words]
            lengths = [len(w) for w in made]
            runs.append((len(set(made)), once(made), statistics.fmean(lengths), statistics.pstdev(lengths)))
        print(f"    {label:<48} {mean(runs, 0):6.0f} different, {mean(runs, 1):.0%} once, length {mean(runs, 2):.2f} ± {mean(runs, 3):.2f}")


if __name__ == "__main__":
    main()
