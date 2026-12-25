"""
Return of the core: the next reach for the same disc, or a window of two words?

The core of a word comes back two words later with another ending, above what a chain of words gives (lab runs M44,
M45, `echo_chain_check`). Alternation by the place of the word in the line fell (M37). Two machines can write such a
return, and they differ in what stands between the two words:

`Discs`: every kind of word is read from its own disc and a disc keeps the core it showed last. A word is either a
RETURN (the kept core of its disc with a new prefix and ending) or a NEW word. The reader knows the disc from the
kind of the word. The core then comes back at the next word of the same kind, however many words of other kinds
stand between.

`Skip`: the discs again, used in turns: a RETURN takes the core its disc showed the time before last. The core then
comes back past exactly one word of the same kind. This machine was added after the first two broke on the count.

`Window`: a RETURN takes the core of the word one or two places back, whatever its kind.

Both are written both ways (`write(read(line)) == line` on every line; the writer refuses a NEW word with the kept
core, so two messages never give one writing).

Count: among pairs of words of the same kind in one line (first and last word of the line are not pair members),
the share with the same core and another ending, by the distance and by the number of words of the same kind
between. First lines of paragraphs are left out (they have a vocabulary of their own). Null: the inner words of
the lines dealt inside the paragraph among the inner places of the same kind (40 deals). Control: chain texts
(every next word drawn from the words that follow the same word in the book), which have no memory past one word.
Plants: every chain text rewritten by each machine with a strength, read against the same chains.

Sample the hypothesis was not made on: `Skip` was read off the table of language B. Two sets of pairs were not
looked at before: pairs over the line break (a plant of `Skip` that carries its discs over the lines calibrates
them) and Currier A (`--language A`, from the main repo; anchors and verdicts stay on B).

Kinds are an axis: one kind (plain distances), bench in the core or not, gallows in the core or not, the four
classes of both. The cut of a
word and the collapsed core are those of lab run M45.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_return_by_disc/machine.py
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_return_by_disc/machine.py --language A
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from dataclasses import dataclass

import numpy

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

DEALS = 40
CHAINS = 16
CHAIN_DEALS = 8
STRENGTH = 0.04
LAGS = (1, 2, 3, 4, 5, 6)
CELLS = (
    "next to it",
    "2 apart, other kind between",
    "2 apart, same kind between",
    "3-5 apart, only other kinds between",
    "3-5 apart, one of the same kind between",
    "3-5 apart, more of the same kind between",
    "over the line break, next word of its kind",
    "over the line break, one of its kind between",
    "over the line break, more of its kind between",
)
POOLS = {
    "2-5 apart, next word of its kind": (1, 3),
    "2-5 apart, one word of its kind between": (2, 4),
}
ROWS = CELLS + tuple(POOLS)
KINDS = {
    "one kind": lambda core: 0,
    "bench or not": lambda core: int("C" in core),
    "gallows or not": lambda core: int("k" in core or "p" in core),
    "four classes": lambda core: 2 * int("C" in core) + int("k" in core or "p" in core),
}

Paragraph = list[list[str]]
Move = tuple
CUTS: dict[str, tuple[str, str, str]] = {}
COLLAPSED: dict[str, tuple[str, str]] = {}
M45 = None


def main() -> None:
    parser = argparse.ArgumentParser(description="Return of the core by disc or by window.")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--language", default="B", help="B, or A as the sample the hypothesis was not made on")
    args = parser.parse_args()

    global M45
    M45 = lab_machine("2026-12-24_m45_rare_echo_crossline", "m45")
    echo = lab_machine("2026-12-24_echo_chain_check", "echo_chain_check")
    if args.language == "B":
        show_anchors()

    for reading in ("zl", "it"):
        label = f"{args.language} {reading}"
        paragraphs = bodies_of(args.language, reading)
        rng = random.Random(f"{args.seed}/{reading}")
        deals = numpy.random.default_rng(args.seed)
        chains = [echo.chain_of(paragraphs, "whole word", rng) for _ in range(CHAINS)]
        window = Window()
        by_window = [planted(chain, window, STRENGTH, rng) for chain in chains]
        print(f"{label}: {both_ways(paragraphs, window)}")
        for name, kind in KINDS.items():
            machines = (Discs(kind), Skip(kind))
            for machine in machines:
                print(f"{label}: {both_ways(paragraphs, machine)}")

            own, own_z, pairs = above_deals(paragraphs, kind, deals, DEALS)
            chained = numpy.array([above_deals(chain, kind, deals, CHAIN_DEALS)[0] for chain in chains])
            written = [[planted(chain, machine, STRENGTH, rng) for chain in chains] for machine in machines]
            written.append(by_window)
            written.append([planted(chain, machines[1], STRENGTH, rng, carried=True) for chain in chains])
            plants = [
                numpy.array([above_deals(text, kind, deals, CHAIN_DEALS)[0] for text in texts]) for texts in written
            ]
            print(
                f"{label}, kinds `{name}`: same core with another ending, points of share above the deal among "
                f"inner places of the same kind in the paragraph; chain: mean ± spread of {CHAINS}; z: to the chains."
            )
            print(
                "  between the two words                            pairs   manuscript (z of deals)   chain of words     z"
                "       planted: discs   z       skip    z       window   z       skip over lines   z"
            )
            for row, cell in enumerate(ROWS):
                mean = float(chained[:, row].mean())
                spread = float(chained[:, row].std())
                cells = "     ".join(
                    f"{float(plant[:, row].mean()):+5.2f}  {(float(plant[:, row].mean()) - mean) / spread if spread else 0.0:+5.1f}"
                    for plant in plants
                )
                to_chain = f"{(own[row] - mean) / spread:+5.1f}" if spread and row else "  n/a"
                print(
                    f"  {cell:46s}  {int(pairs[row]):6d}   {own[row]:+5.2f} ({own_z[row]:+5.1f})           "
                    f"{mean:+5.2f} ± {spread:4.2f}   {to_chain}              {cells}"
                )

            print(flush=True)


def bodies_of(language: str, reading: str) -> list[Paragraph]:
    """
    Paragraphs without their first lines; language B from the lab data, language A from the main repo.
    """
    if language == "B":
        book = harness.load_b(reading, min_words=3)
        found = [[list(line.words) for line in paragraph] for _, pages in sorted(book.items()) for paragraph in pages]
    else:
        harness.attach_voynich_box()
        from box import sources

        found = []
        for page in sources.pages(reading=reading, kind="P"):
            if page.language != language:
                continue

            for paragraph in page.paragraphs:
                lines = [
                    [word.written for word in line if word.written and word.written.isalpha()] for line in paragraph
                ]
                found.append([line for line in lines if len(line) >= 3])

    return [paragraph[1:] for paragraph in found if len(paragraph) > 1]


def show_anchors() -> None:
    """
    Lines of the clean pages where a core comes back past words of other kinds only (kinds: bench or not).
    """
    kind = KINDS["bench or not"]
    print("Anchors on the clean pages (kinds `bench or not`): a core back past words of the other kind only.")
    for page in ("f66r", "f85r1"):
        for line in harness.load_clean(page):
            words = [word for word in line.words if word.isalpha()]
            cores = [collapsed(word) for word in words]
            for left in range(len(words)):
                for right in range(left + 2, min(left + 6, len(words))):
                    same = cores[left][0] == cores[right][0] and cores[left][1] != cores[right][1]
                    between = [kind(core) for core, _ in cores[left + 1 : right]]
                    if same and cores[left][0] and kind(cores[left][0]) not in between:
                        print(f"  {line.locus:10s} {' '.join(words[left : right + 1])}")

    print()


def both_ways(paragraphs: list[Paragraph], machine: Discs | Skip | Window) -> str:
    """
    Read every line into a message and write it back; say how many words the machine reads as a RETURN.
    """
    lines = 0
    words = 0
    returns = 0
    for paragraph in paragraphs:
        for line in paragraph:
            message = machine.read(line)
            assert machine.write(message) == line
            assert machine.read(machine.write(message)) == message
            lines += 1
            words += len(line)
            returns += sum(move[0] == "return" for move in message)

    return f"{machine.name}: write(read(line)) == line on {lines}/{lines} lines; {returns} of {words} words read as RETURN ({returns / words:.2%})"


def above_deals(
    paragraphs: list[Paragraph], kind, deals: numpy.random.Generator, count: int
) -> tuple[numpy.ndarray, numpy.ndarray, numpy.ndarray]:
    """
    For every cell: the share of returns minus its mean over the deals (in points), its z, and the number of pairs.
    """
    table = table_of(paragraphs, kind)
    cells = cells_of(table)
    pairs = pooled(numpy.array([len(left) for left, _ in cells], dtype=float))
    own = pooled(returns_in(table.core, table.ending, cells))
    movable = numpy.flatnonzero(table.inner)
    groups = (table.paragraph * (int(table.kind.max()) + 1) + table.kind)[movable]
    places = movable[numpy.argsort(groups, kind="stable")]
    dealt = []
    for _ in range(count):
        mixed = movable[numpy.lexsort((deals.random(len(groups)), groups))]
        core = table.core.copy()
        ending = table.ending.copy()
        core[places] = table.core[mixed]
        ending[places] = table.ending[mixed]
        dealt.append(pooled(returns_in(core, ending, cells)))

    dealt = numpy.array(dealt)
    spread = dealt.std(axis=0)
    safe = numpy.where(pairs > 0, pairs, 1.0)

    return (
        (own - dealt.mean(axis=0)) / safe * 100,
        (own - dealt.mean(axis=0)) / numpy.where(spread > 0, spread, 1.0),
        pairs,
    )


def pooled(counts: numpy.ndarray) -> numpy.ndarray:
    return numpy.concatenate([counts, [counts[list(cells)].sum() for cells in POOLS.values()]])


def returns_in(core: numpy.ndarray, ending: numpy.ndarray, cells: list) -> numpy.ndarray:
    return numpy.array(
        [float(((core[left] == core[right]) & (ending[left] != ending[right])).sum()) for left, right in cells]
    )


def cells_of(table: Table) -> list[tuple[numpy.ndarray, numpy.ndarray]]:
    """
    Pairs of inner words of the same kind, in one line or in two lines one after the other, sorted into the cells
    by distance and by the number of same-kind words between (in the order of reading).
    """
    count = len(table.line)
    kinds = int(table.kind.max()) + 1
    running = numpy.zeros((kinds, count + 1), dtype=int)
    for value in range(kinds):
        running[value, 1:] = numpy.cumsum(table.kind == value)

    found: list[tuple[list, list]] = [([numpy.zeros(0, dtype=int)], [numpy.zeros(0, dtype=int)]) for _ in CELLS]
    for lag in LAGS:
        left = numpy.arange(count - lag)
        right = left + lag
        members = table.inner[left] & table.inner[right] & (table.kind[left] == table.kind[right])
        between = running[table.kind[left], right] - running[table.kind[left], left + 1]
        inside = members & (table.line[left] == table.line[right])
        over = members & (table.line[left] + 1 == table.line[right]) & (table.paragraph[left] == table.paragraph[right])
        if lag == 1:
            masks = {0: inside}
        elif lag == 2:
            masks = {1: inside & (between == 0), 2: inside & (between == 1)}
        else:
            masks = {
                3: inside & (between == 0) & (lag <= 5),
                4: inside & (between == 1) & (lag <= 5),
                5: inside & (between >= 2) & (lag <= 5),
                6: over & (between == 0),
                7: over & (between == 1),
                8: over & (between >= 2),
            }

        for cell, mask in masks.items():
            found[cell][0].append(left[mask])
            found[cell][1].append(right[mask])

    return [(numpy.concatenate(left), numpy.concatenate(right)) for left, right in found]


def table_of(paragraphs: list[Paragraph], kind) -> Table:
    line = []
    paragraph = []
    inner = []
    core = []
    ending = []
    cores: dict[str, int] = {}
    endings: dict[str, int] = {}
    number = 0
    for at, lines in enumerate(paragraphs):
        for words in lines:
            for place, word in enumerate(words):
                middle, end = collapsed(word)
                line.append(number)
                paragraph.append(at)
                inner.append(0 < place < len(words) - 1)
                core.append(cores.setdefault(middle, len(cores)))
                ending.append(endings.setdefault(end, len(endings)))

            number += 1

    kind_of_core = numpy.array([kind(middle) for middle in cores])
    core = numpy.array(core)

    return Table(
        numpy.array(line), numpy.array(paragraph), numpy.array(inner), core, numpy.array(ending), kind_of_core[core]
    )


def planted(
    base: list[Paragraph], machine: Discs | Skip | Window, strength: float, rng: random.Random, carried: bool = False
) -> list[Paragraph]:
    """
    The base text with returns of the machine: with the strength a word takes the core the machine keeps for it,
    with its own prefix and ending. The machine starts anew on every line, or (`carried`) only on every paragraph.
    The result is checked to be a writing of the machine.
    """
    out = []
    for paragraph in base:
        written: list[str] = []
        lines = []
        for line in paragraph:
            if not carried:
                written = []

            start = len(written)
            for word in line:
                core = machine.kept_for(written, word, rng) if rng.random() < strength else None
                prefix, _, ending = cut(word)
                if core is not None and cut(prefix + core + ending) == (prefix, core, ending):
                    word = prefix + core + ending

                written.append(word)

            lines.append(written[start:])
            assert carried or machine.write(machine.read(lines[-1])) == lines[-1]

        assert not carried or machine.write(machine.read(written)) == written
        out.append(lines)

    return out


def cut(word: str) -> tuple[str, str, str]:
    if word not in CUTS:
        CUTS[word] = M45.split_exact_pme(word)

    return CUTS[word]


def collapsed(word: str) -> tuple[str, str]:
    if word not in COLLAPSED:
        COLLAPSED[word] = M45.me_col(word)

    return COLLAPSED[word]


def lab_machine(run: str, name: str):
    path = Path(__file__).resolve().parent.parent / f"2026-12-24_lab_{run.split('_', 1)[1]}" / "machine.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    return module


class Discs:
    """
    One disc for every kind of word; a disc keeps the core it showed last, from the start of the line.
    """

    def __init__(self, kind) -> None:
        self.kind = kind
        self.name = "discs"

    def disc_of(self, word: str) -> int:
        return self.kind(collapsed(word)[0])

    def read(self, words: list[str]) -> list[Move]:
        kept: dict[int, str] = {}
        message = []
        for word in words:
            prefix, core, ending = cut(word)
            disc = self.disc_of(word)
            message.append(("return", disc, prefix, ending) if kept.get(disc) == core else ("new", word))
            kept[disc] = core

        return message

    def write(self, message: list[Move]) -> list[str]:
        kept: dict[int, str] = {}
        words = []
        for move in message:
            if move[0] == "return":
                _, disc, prefix, ending = move
                word = prefix + kept[disc] + ending
            else:
                word = move[1]
                assert kept.get(self.disc_of(word)) != cut(word)[1]

            kept[self.disc_of(word)] = cut(word)[1]
            words.append(word)

        return words

    def kept_for(self, written: list[str], word: str, rng: random.Random) -> str | None:
        disc = self.disc_of(word)

        return next((cut(earlier)[1] for earlier in reversed(written) if self.disc_of(earlier) == disc), None)


class Skip(Discs):
    """
    One disc for every kind of word, used in turns: a return takes the core the disc showed the time before last.
    """

    def __init__(self, kind) -> None:
        super().__init__(kind)
        self.name = "skip"

    def read(self, words: list[str]) -> list[Move]:
        shown: dict[int, list[str]] = {}
        message = []
        for word in words:
            prefix, core, ending = cut(word)
            disc = self.disc_of(word)
            earlier = shown.setdefault(disc, [])
            message.append(("return", disc, prefix, ending) if earlier[-2:-1] == [core] else ("new", word))
            earlier.append(core)

        return message

    def write(self, message: list[Move]) -> list[str]:
        shown: dict[int, list[str]] = {}
        words = []
        for move in message:
            if move[0] == "return":
                _, disc, prefix, ending = move
                word = prefix + shown[disc][-2] + ending
            else:
                word = move[1]
                assert shown.get(self.disc_of(word), [])[-2:-1] != [cut(word)[1]]

            shown.setdefault(self.disc_of(word), []).append(cut(word)[1])
            words.append(word)

        return words

    def kept_for(self, written: list[str], word: str, rng: random.Random) -> str | None:
        disc = self.disc_of(word)
        cores = [cut(earlier)[1] for earlier in written if self.disc_of(earlier) == disc]

        return cores[-2] if len(cores) > 1 else None


class Window:
    """
    A return takes the core of the word one or two places back in the line, whatever its kind.
    """

    name = "window"

    def read(self, words: list[str]) -> list[Move]:
        cores: list[str] = []
        message = []
        for word in words:
            prefix, core, ending = cut(word)
            back = next((step for step in (1, 2) if len(cores) >= step and cores[-step] == core), 0)
            message.append(("return", back, prefix, ending) if back else ("new", word))
            cores.append(core)

        return message

    def write(self, message: list[Move]) -> list[str]:
        cores: list[str] = []
        words = []
        for move in message:
            if move[0] == "return":
                _, back, prefix, ending = move
                assert back == 1 or len(cores) < 1 or cores[-1] != cores[-2]
                word = prefix + cores[-back] + ending
            else:
                word = move[1]
                assert cut(word)[1] not in cores[-2:]

            cores.append(cut(word)[1])
            words.append(word)

        return words

    def kept_for(self, written: list[str], word: str, rng: random.Random) -> str | None:
        if not written:
            return None

        return cut(written[-rng.randint(1, min(2, len(written)))])[1]


@dataclass
class Table:
    line: numpy.ndarray
    paragraph: numpy.ndarray
    inner: numpy.ndarray
    core: numpy.ndarray
    ending: numpy.ndarray
    kind: numpy.ndarray


if __name__ == "__main__":
    main()
