"""
Where the writing stops, which part of the word is missing: the core, the `e` run, or both?

Anchor (clean reading): f85r1.5 `tchedy kchedy qodaiin olkeedy oraiin olshedy okchy kedy tedy tdam` keeps a
gallows in its last word and drops the `e`; f85r1.19 `okchy okchdy otchedy dam lam` ends in two words without a
core. `margin_ledger` (I685): words with an `e` run are half as frequent at the three stops of the writing and
stand there in no other form. Nobody split that by the parts of the word.

Parts: `core` = the first cluster of gallows and benches (`k t p f ch sh ckh cth cph cfh`), `run` = an `e` in the
word. The canonical cutter of `box.sources` fails on the words of the margin (`tdam`, `oldy`, `lo`, `otalom`), so
the core is found by a plain pattern.

Machine `StopStep`: at a stop the hand writes the word it would write inside a line with one part left out:
`the run`, `the core` (the run stays), `the core and the run`. `read(write(word)) == word` with the piece left out
given back to the reader; a reader without the piece cannot restore the word, which is the point of the question.

Count: the words at each stop against the same number of words dealt from inside the lines (and dealt with the
same lengths). Each step leaves its own trace: `the run` lowers the share of runs among words with a core and
leaves the share of cores; `the core` raises runs among words without a core; `the core and the run` lowers the
share of cores and raises `q` in front of words without a core. The place before the last of a line is the
reference of the same code. The word after a drawing and the first word of a later line show whether the
missing cores moved over the obstacle.

Plants: the dealt words with one step applied to half of the words it takes; shown as z on the same scale.

Run from the repository root:
timeout -s KILL 90 .venv/bin/python3 -B data/results/2026-12-26_lab_core_at_stop/machine.py --reading zl
(`--reading it`, `--language A`)
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"))

import harness

CORE = re.compile(r"(?:c[ktpf]h|[cs]h|[ktpf])+")
BENCH = re.compile(r"c[ktpf]h|[cs]h")
MIN_WORDS = 4
MIN_LINES = 20
CLEAN = ("f85r1", "f66r")
DEALS = 300
PLANTS = 20
RATE = 0.5
SHOWN = 10
REFERENCE = "before the last of a line"
STOPS = ("before a drawing", "last of a line", "last of a paragraph")
AFTER = ("after a drawing", "first of a line")
MEASURES = (
    "with a core",
    "run, with a core",
    "run, no core",
    "q in front, no core",
    "bench, with a core",
    "t of k and t",
    "q in front, with a core",
    "signs",
)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reading", default="zl", choices=("zl", "it"))
    parser.add_argument("--language", default="B", choices=("A", "B"))
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    rng = random.Random(args.seed)

    places = words_by_place(args.reading, args.language)
    inside = places.pop("inside")
    print(f"reading {args.reading}, Currier {args.language}; {len(inside)} words inside the lines")
    check_both_ways(inside)
    show_anchor()
    if args.language == "B":
        show_sections(args.reading)

    for name, words in places.items():
        show_place(name, words, inside, rng)


def check_both_ways(inside: list[str]) -> None:
    """
    Every step, written and read back on every word it takes.
    """
    for step in STEPS:
        taken = [word for word in inside if step.takes(word)]
        for word in taken:
            written, piece = step.write(word)
            assert written != word
            assert step.read(written, piece) == word

        print(f"  round trip, {step.name}: {len(taken)}/{len(taken)} words")


def show_anchor() -> None:
    cored, bare = [], []
    inner = []
    for line in harness.load_clean("f85r1"):
        words = [str(word) for word in line.words if str(word).isalpha()]
        if len(words) < MIN_WORDS:
            continue

        inner.extend(words[1:-1])
        (cored if has_core(words[-1]) else bare).append(words[-1])

    print(
        f"  f85r1 (clean): inside the lines {share(sum(map(has_core, inner)), len(inner)):.0f} per cent of words"
        f" have a core; of {len(cored) + len(bare)} last words {len(cored)} have one"
    )
    print("    last words with a core: " + " ".join(cored))
    print("    last words without:     " + " ".join(bare))


def show_sections(reading: str) -> None:
    """
    The share of words with a core inside the lines and at the last place of a line, by section and on the two
    clean pages as this reading has them (`harness.load_b`; lines broken by a drawing are in).
    """
    groups: dict[str, dict[str, list[str]]] = {}
    for folio, paragraphs in harness.load_b(reading, min_words=MIN_WORDS).items():
        names = [harness.folio_section(folio)] + ([folio] if folio in CLEAN else [])
        for paragraph in paragraphs:
            for number, line in enumerate(paragraph):
                words = [str(word) for word in line.words if str(word).isalpha()]
                if len(words) < MIN_WORDS:
                    continue

                for name in names:
                    places = groups.setdefault(name, {"inside": [], "last": []})
                    places["inside"].extend(words[1:-1])
                    if number < len(paragraph) - 1:
                        places["last"].append(words[-1])

    print("  with a core by section, inside the lines -> last of a line (lines):")
    for name, places in sorted(groups.items()):
        if len(places["last"]) < MIN_LINES:
            continue

        inside = share(sum(map(has_core, places["inside"])), len(places["inside"]))
        last = share(sum(map(has_core, places["last"])), len(places["last"]))
        print(f"    {name:13s} {inside:5.1f} -> {last:5.1f} ({len(places['last'])})")


def show_place(name: str, words: list[str], inside: list[str], rng: random.Random) -> None:
    """
    One place against deals from inside the lines, with the three plants on the same scale.
    """
    pools: dict[int, list[str]] = {}
    for word in inside:
        pools.setdefault(len(word), []).append(word)

    words = [word for word in words if len(word) in pools]
    seen = signature(words)
    plain = [signature(rng.choices(inside, k=len(words))) for _ in range(DEALS)]
    sized = [signature([rng.choice(pools[len(word)]) for word in words]) for _ in range(DEALS)]
    planted = {
        step.name: [signature(step.at_rate(rng.choices(inside, k=len(words)), rng)) for _ in range(PLANTS)]
        for step in STEPS
    }

    print(f"\n{name}: {len(words)} words")
    print(
        f"  {'measure':24s} {'seen':>6s} {'dealt':>13s} {'z':>6s} {'same lengths':>13s} {'z':>6s}"
        "   plants, z: run / core / core and run"
    )
    for measure in MEASURES:
        mean, spread = centre_of(plain, measure)
        sized_mean, sized_spread = centre_of(sized, measure)
        plants = " / ".join(
            f"{(statistics.mean(found[measure] for found in planted[step.name]) - mean) / spread:+6.1f}"
            for step in STEPS
        )
        print(
            f"  {measure:24s} {seen[measure]:6.2f} {mean:6.2f} +-{spread:5.2f} {(seen[measure] - mean) / spread:+6.1f}"
            f" {sized_mean:6.2f} +-{sized_spread:5.2f} {(seen[measure] - sized_mean) / sized_spread:+6.1f}   {plants}"
        )

    for label, wanted in (("with a core", True), ("without", False)):
        common = Counter(word for word in words if has_core(word) == wanted).most_common(SHOWN)
        print(f"  most frequent {label}: " + ", ".join(f"{word} {count}" for word, count in common))


def centre_of(deals: list[dict[str, float]], measure: str) -> tuple[float, float]:
    values = [deal[measure] for deal in deals]
    return statistics.mean(values), statistics.pstdev(values) or 1e-9


def signature(words: list[str]) -> dict[str, float]:
    """
    What each step would move: shares in per cent, and the mean number of signs.
    """
    cored = [word for word in words if has_core(word)]
    bare = [word for word in words if not has_core(word)]
    cores = [CORE.search(word).group() for word in cored]
    with_k = sum("k" in core and "t" not in core for core in cores)
    with_t = sum("t" in core and "k" not in core for core in cores)

    return {
        "with a core": share(len(cored), len(words)),
        "run, with a core": share(sum(map(has_run, cored)), len(cored)),
        "run, no core": share(sum(map(has_run, bare)), len(bare)),
        "q in front, no core": share(sum(word.startswith("q") for word in bare), len(bare)),
        "bench, with a core": share(sum(BENCH.search(core) is not None for core in cores), len(cored)),
        "t of k and t": share(with_t, with_k + with_t),
        "q in front, with a core": share(sum(word.startswith("q") for word in cored), len(cored)),
        "signs": statistics.mean(len(word) for word in words),
    }


def words_by_place(reading: str, language: str) -> dict[str, list[str]]:
    """
    Words inside the lines, at the reference place and at the three stops, from `box.sources` (it keeps the piece
    of a line on each side of a drawing).
    """
    harness.attach_voynich_box()
    from box import sources

    places: dict[str, list[str]] = {name: [] for name in ("inside", REFERENCE, *STOPS, *AFTER)}
    for page in sources.pages(reading=reading, kind="P"):
        if page.language != language:
            continue

        for paragraph in page.paragraphs:
            for number, line in enumerate(paragraph):
                words = [word for word in line if word.written and word.written.isalpha()]
                pieces = [
                    [word.written for word in words if word.part == part] for part in sorted({w.part for w in words})
                ]
                if len(pieces) > 1:
                    places["before a drawing"].extend(piece[-1] for piece in pieces[:-1] if len(piece) >= 2)
                    places["after a drawing"].extend(piece[0] for piece in pieces[1:] if len(piece) >= 2)
                    continue

                if not pieces or len(pieces[0]) < MIN_WORDS:
                    continue

                places["inside"].extend(pieces[0][1:-1])
                if number:
                    places["first of a line"].append(pieces[0][0])

                if number < len(paragraph) - 1:
                    places[REFERENCE].append(pieces[0][-2])
                    places["last of a line"].append(pieces[0][-1])
                else:
                    places["last of a paragraph"].append(pieces[0][-1])

    return places


def has_core(word: str) -> bool:
    return CORE.search(word) is not None


def has_run(word: str) -> bool:
    return "e" in word


def share(count: int, total: int) -> float:
    return 100 * count / total if total else 0.0


@dataclass(frozen=True)
class StopStep:
    """
    One part of the word left out at a stop; `pattern` finds the part.
    """

    name: str
    pattern: re.Pattern[str]

    def takes(self, word: str) -> bool:
        return self.pattern.search(word) is not None

    def write(self, word: str) -> tuple[str, tuple[int, str]]:
        found = self.pattern.search(word)

        return word[: found.start()] + word[found.end() :], (found.start(), found.group())

    def read(self, written: str, piece: tuple[int, str]) -> str:
        start, left_out = piece

        return written[:start] + left_out + written[start:]

    def at_rate(self, words: list[str], rng: random.Random) -> list[str]:
        """
        The plant: the step applied to a share `RATE` of the words it takes; a word left empty stays as it was.
        """
        planted = []
        for word in words:
            written = self.write(word)[0] if self.takes(word) and rng.random() < RATE else word
            planted.append(written or word)

        return planted


STEPS = (
    StopStep("the run", re.compile(r"e+")),
    StopStep("the core", CORE),
    StopStep("the core and the run", re.compile(CORE.pattern + r"e*")),
)


if __name__ == "__main__":
    main()
