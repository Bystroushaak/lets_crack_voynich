"""
Labels in the text (lab task 10): does the text of a page name the labels of its drawings?

In a book with content a label names something the text beside it speaks of, so the word of a label should stand
in the prose of its own page more often than a word that only looks alike. The main repo has P18 (the text of a
page does not speak of its labels) and lab run M60 found a weak agreement of labels with their page. A label and
the prose of one page share the settings of that page (`q`, the run of `e`, endings, gallows, benches), and that
alone makes them agree.

Measure, without the order of words: how often the word of a label stands in the prose of its page, per 1000 prose
words and label (an opening `q` taken off, labels of three signs and more, pages with three labels and fifty prose
words at least; the whole manuscript, languages A and B and the pages without a language).

Null `page`: the same label in the prose of another labelled page of the same language.

Null `features`: labels of one language with the same features (first sign, gallows, bench, longest run of `e`,
ending) change places among themselves. Every page keeps its number of labels of every kind and every word its
frequency; only which word stands by which page is dealt. Labels with nobody to change places with are left out.

Control: the manuscript with labels named in the text: with a strength, one prose word of the page is replaced by
the label. The count must see it against both nulls.

No cipher machine is written here; the control is the planted naming.

Run from the repository root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_labels_in_text/machine.py
"""

from __future__ import annotations

import re
import sys
import random
import argparse
from pathlib import Path
from collections import Counter

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

import harness

harness.attach_voynich_box()

from box import sources

DEALS = 400
SHORTEST = 3
FEWEST_LABELS = 3
FEWEST_PROSE = 50
STRENGTHS = (0.5, 0.2, 0.1)
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")

Page = tuple[str, list[str], list[str]]


def main() -> None:
    parser = argparse.ArgumentParser(description="Labels in the prose of their own page.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    print(f"A label word in the prose of its page, per 1000 prose words and label; {DEALS} draws for each null.")
    print(
        "  text                         labels   own     other page        z      reach     same features    z      reach    labels with a match"
    )
    for reading in ("zl", "it"):
        pages = pages_of(reading)
        show(f"{reading}, manuscript", pages, args.seed)
        for language in ("A", "B"):
            show(f"{reading}, language {language}", [page for page in pages if page[0] == language], args.seed)

        for strength in STRENGTHS:
            show(
                f"{reading}, labels named, {strength:.1f}", named(pages, strength, random.Random(args.seed)), args.seed
            )


def show(label: str, pages: list[Page], seed: int) -> None:
    rng = random.Random(seed)
    counted = [Counter(prose) for _, _, prose in pages]
    sizes = [len(prose) for _, _, prose in pages]

    def rate(word: str, page: int) -> float:
        return counted[page][word] / sizes[page] * 1000

    count = sum(len(labels) for _, labels, _ in pages)
    own = sum(rate(word, number) for number, (_, labels, _) in enumerate(pages) for word in labels) / count
    same_language = [
        [other for other, (tongue, _, _) in enumerate(pages) if other != number and tongue == language]
        for number, (language, _, _) in enumerate(pages)
    ]
    elsewhere = []
    for _ in range(DEALS):
        total = 0.0
        for number, (_, labels, _) in enumerate(pages):
            if same_language[number]:
                total += sum(rate(word, rng.choice(same_language[number])) for word in labels)

        elsewhere.append(total / count)

    classes: dict[tuple, list[tuple[int, str]]] = {}
    for number, (language, labels, _) in enumerate(pages):
        for word in labels:
            classes.setdefault((language, features(word)), []).append((number, word))

    mixed = [
        slots
        for slots in classes.values()
        if len({number for number, _ in slots}) > 1 and len({word for _, word in slots}) > 1
    ]
    matched = sum(len(slots) for slots in mixed)
    own_matched = sum(rate(word, number) for slots in mixed for number, word in slots) / max(1, matched)
    decoys = []
    for _ in range(DEALS if mixed else 1):
        total = 0.0
        for slots in mixed:
            words = [word for _, word in slots]
            rng.shuffle(words)
            total += sum(rate(word, number) for (number, _), word in zip(slots, words))

        decoys.append(total / max(1, matched))

    cells = []
    for value, draws in ((own, elsewhere), (own_matched, decoys)):
        mean = sum(draws) / len(draws)
        spread = (sum((draw - mean) ** 2 for draw in draws) / len(draws)) ** 0.5
        z = (value - mean) / spread if spread else 0.0
        cells.append(
            f"{value:.3f}   {mean:.3f} ± {spread:.3f}   {z:+5.1f}   {sum(draw >= value for draw in draws):3d}/{len(draws)}"
        )

    print(f"  {label:27s}  {count:5d}   {cells[0]}    {cells[1]}    {matched}", flush=True)


def features(word: str) -> tuple:
    """
    What the settings of a page show in a word: first sign, gallows, bench, longest run of `e`, ending.
    """
    tokens = TOKEN.findall(word)
    gallows = next((token for token in tokens if token in "ktpf"), "-")
    bench = next((token if token in ("ch", "sh") else "cXh" for token in tokens if token.endswith("h")), "-")
    run = max((len(found) for found in re.findall(r"e+", word)), default=0)
    if re.search(r"a?i+[nr]$", word):
        ending = "aiin"
    elif word.endswith("dy"):
        ending = "dy"
    else:
        ending = word[-1] if word[-1] in "ylrm" else "other"

    first = word[0] if word[0] in "odsy" else "-"

    return first, gallows, bench, min(run, 2), ending


def named(pages: list[Page], strength: float, rng: random.Random) -> list[Page]:
    """
    The pages with labels named in the text: for every label, with the given strength, one prose word of the page
    is replaced by the label.
    """
    out = []
    for language, labels, prose in pages:
        prose = list(prose)
        for word in labels:
            if rng.random() < strength:
                prose[rng.randrange(len(prose))] = word

        out.append((language, labels, prose))

    return out


def pages_of(reading: str) -> list[Page]:
    """
    Language, label words and prose words of every page with enough of both; an opening `q` is taken off.
    """
    prose = {
        page.name: [bare(word.written) for word in page.words() if alphabetic(word.written)]
        for page in sources.pages(reading=reading, kind="P")
    }
    pages = []
    for page in sources.pages(reading=reading, kind="L"):
        labels = [
            bare(word.written) for word in page.words() if alphabetic(word.written) and len(word.written) >= SHORTEST
        ]
        text = prose.get(page.name, [])
        if len(labels) >= FEWEST_LABELS and len(text) >= FEWEST_PROSE:
            pages.append((getattr(page, "language", "-") or "-", labels, text))

    return pages


def alphabetic(written: str | None) -> bool:
    return bool(written) and written.isalpha()


def bare(word: str) -> str:
    return word[1:] if word.startswith("q") and len(word) > 2 else word


if __name__ == "__main__":
    main()
