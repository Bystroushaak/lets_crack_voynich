"""
Three tests proposed by the "typologist" and "coder" agents (docs/archiv/hypotezy_agenti/), 2 Oct 2026.

1. Order broken at a long distance: held-out bits the word `gap` places back adds to a word, for gaps up to
   300 inside one page, minus the page shuffled. A text written out of order by a fixed rule has a spike at
   one gap; so far only gaps up to 12 were measured.
2. A run-length code in a free variant: a letter written as the number of words with one form before a word
   with the other form (k then t, ch then sh, ain then aiin, o then qo, short then long e). Then the lengths
   of neighbouring runs depend on each other like neighbouring letters. Held-out bits the previous run length
   adds to the next, minus the runs shuffled inside the page. Control: a Latin text written that way.
3. Spaces made regular: every gap between two glyphs gets a space when most gaps with the same two glyphs
   on the left and on the right have one. If unstable spacing hides repeated content, dependence between
   words and repeated runs should come back in the re-spaced text.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/agent_tests.py
"""

from __future__ import annotations

import random
import statistics
from collections import Counter
from extra_letter import read
from word_parts import split
from lm_gain import read_text
from space_info import gaps
from repeats import covered
from ending_channel import gain
from collections import defaultdict

LONG = tuple(range(1, 41)) + tuple(range(45, 301, 5))
CAP = 12


def main() -> None:
    rng = random.Random(107)
    paragraphs = read()
    pages = {"A": defaultdict(list), "B": defaultdict(list)}
    page_of = {}
    number = -1
    previous = None
    for language, paragraph in paragraphs:
        if language in pages:
            pages[language][id(paragraph)] = paragraph
    streams = {}
    for language in ("A", "B"):
        streams[language] = page_streams(language)

    print("  1. bits the word `gap` places back adds, above the page shuffled; pages of 320+ words only for the long gaps")
    for language in ("A", "B"):
        units = [["".join(w) for w in page] for page in streams[language]]
        values = {}
        for gap in LONG:
            usable = [u for u in units if len(u) >= gap + 20]
            if sum(len(u) - gap for u in usable) < 3000:
                continue
            null = statistics.fmean(gain([rng.sample(u, len(u)) for u in usable], gap) for _ in range(3))
            values[gap] = gain(usable, gap) - null
        rest = [v for g, v in values.items() if g >= 3]
        spread = statistics.pstdev(rest)
        top = sorted(((v, g) for g, v in values.items() if g >= 3), reverse=True)[:5]
        print(f"     Voynich {language}: gap 1 {values[1]:.3f}, gap 2 {values[2]:.3f}; gaps 3–{max(values)}: mean {statistics.fmean(rest):.4f}, sd {spread:.4f}; highest: " + ", ".join(f"gap {g}: {v:.3f}" for v, g in top))
    latin = read_text("latin_herbarium_egerton747")[:24_000]
    for label, order in (("Latin as written", latin), ("Latin, every block of 60 words written back to front", [w for i in range(0, len(latin), 60) for w in reversed(latin[i : i + 60])]), ("Latin, words dealt into 17 columns and written column by column", [w for i in range(0, len(latin), 340) for c in range(17) for w in latin[i : i + 340][c::17]])):
        units = [order[i : i + 340] for i in range(0, len(order), 340)]
        values = {}
        for gap in LONG:
            usable = [u for u in units if len(u) >= gap + 20]
            null = statistics.fmean(gain([rng.sample(u, len(u)) for u in usable], gap) for _ in range(2))
            values[gap] = gain(usable, gap) - null
        top = sorted(((v, g) for g, v in values.items()), reverse=True)[:4]
        print(f"     {label}: highest: " + ", ".join(f"gap {g}: {v:.3f}" for v, g in top))

    print("\n  2. run lengths in a free variant: bits the previous run adds to the next, above runs shuffled inside the page")
    channels = {
        "k / t": lambda w: next((int(g == "t") for g in w if g in ("k", "t")), None),
        "ch / sh": lambda w: next((int(g == "sh") for g in w if g in ("ch", "sh")), None),
        "ain / aiin": lambda w: {("a", "i", "n"): 0, ("a", "ii", "n"): 1}.get(tuple(w[-3:])),
        "o / qo": lambda w: {("o",): 0, ("q", "o"): 1}.get(split(w)[0]),
        "e / ee": lambda w: {"edy": 0, "ey": 0, "eedy": 1, "eey": 1}.get("".join(split(w)[2])),
    }
    for language in ("A", "B"):
        for name, bit in channels.items():
            cells = []
            for marked in (1, 0):
                runs = []
                for page in streams[language]:
                    bits = [b for w in page if (b := bit(w)) is not None]
                    lengths, count = [], 0
                    for b in bits:
                        if b == marked:
                            lengths.append(str(min(count, CAP)))
                            count = 0
                        else:
                            count += 1
                    if len(lengths) >= 4:
                        runs.append(lengths)
                if sum(map(len, runs)) < 400:
                    cells.append("     –")
                    continue
                null = statistics.fmean(gain([rng.sample(r, len(r)) for r in runs], 1) for _ in range(20))
                cells.append(f"{gain(runs, 1) - null:>6.3f} ({sum(map(len, runs))} runs)")
            print(f"     {language} {name:<11} second form ends a run: {cells[0]:<22} first form ends a run: {cells[1]}")
    letters = [c for w in latin for c in w][:6000]
    rank = {c: i for i, (c, _) in enumerate(Counter(letters).most_common())}
    runs = [[str(min(rank[c], CAP)) for c in letters[i : i + 40]] for i in range(0, len(letters), 40)]
    null = statistics.fmean(gain([rng.sample(r, len(r)) for r in runs], 1) for _ in range(20))
    print(f"     control, Latin letters written as run lengths: {gain(runs, 1) - null:.3f} ({len(letters)} runs)")

    print("\n  3. spaces made regular: gain from the previous word above the line shuffled; positions per 1000 in repeated runs of 3 / 4 words")
    for language in ("A", "B"):
        lines = [line for lang, p in paragraphs if lang == language for line in p if len(line) >= 3]
        votes = defaultdict(lambda: [0, 0])
        for line in lines:
            for context, space in gaps(line):
                votes[context][int(space)] += 1
        respaced = []
        changed = total = 0
        for line in lines:
            glyphs = [g for w in line for g in w]
            words, current = [], [glyphs[0]]
            for (context, space), glyph in zip(gaps(line), glyphs[1:]):
                decision = votes[context][1] > votes[context][0]
                changed += decision != space
                total += 1
                if decision:
                    words.append(tuple(current))
                    current = []
                current.append(glyph)
            words.append(tuple(current))
            respaced.append(words)
        print(f"     Voynich {language}: {changed} of {total} gaps changed ({changed / total:.1%}); words {sum(map(len, lines))} -> {sum(map(len, respaced))}")
        for label, text in (("as written", lines), ("re-spaced", respaced)):
            strings = [["".join(w) for w in line] for line in text]
            null = statistics.fmean(gain([rng.sample(l, len(l)) for l in strings], 1) for _ in range(5))
            flat = [w for line in strings for w in line][:10_000]
            mixed = [w for line in strings for w in rng.sample(line, len(line))][:10_000]
            print(f"        {label:<11} gain {gain(strings, 1) - null:>6.3f}; repeated runs {covered(flat, 3):.1f} / {covered(flat, 4):.1f} (words shuffled inside the line {covered(mixed, 3):.1f} / {covered(mixed, 4):.1f}); different words {len(set(w for l in strings for w in l))}")


def page_streams(language: str) -> list[list[tuple[str, ...]]]:
    from pathlib import Path
    from lines import GLYPHS
    from q_marker import LOCUS
    from q_marker import tokenize
    from q_marker import PAGE_VAR
    from q_marker import PAGE_HEADER

    out, keep = [], False
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            keep = dict(PAGE_VAR.findall(header.group(2))).get("L") == language
            if keep:
                out.append([])
            continue
        locus = LOCUS.match(raw)
        if keep and locus and locus.group(4) == "P":
            out[-1] += [tuple(GLYPHS.findall(w)) for w in tokenize(locus.group(6)) if "?" not in w and w]
    return [page for page in out if len(page) >= 30]


if __name__ == "__main__":
    main()
