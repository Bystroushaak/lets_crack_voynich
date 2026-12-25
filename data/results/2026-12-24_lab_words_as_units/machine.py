"""
Words as units (lab task 10): does a paragraph have favourite words, or only favourite pieces?

The bodies of words cluster inside a paragraph (lab run M37), and the closures M59 and M66 give every paragraph a
drawn "topic" for it. Run `company_of_rare_words` found that a part of that clustering is what a paragraph prefers
in endings and benches. A paragraph that only sets which prefixes, cores and endings it likes repeats a whole word
as often as its pieces meet by chance. A paragraph with words of its own (a topic, or words copied from the lines
above) repeats whole words more often than that.

Measure, without the order of words: pairs of tokens of the same whole word in one paragraph on different lines
(first lines of paragraphs left out), counted for rare words (outside the thirty most frequent of the text) and for
all words; also for lines two and more apart.

Null `page`: the words of a page dealt among its places, so a word keeps its page and loses its paragraph. It
tells whether whole words cluster in paragraphs at all.

Null `pieces`: inside every paragraph, among its words with the same core, the prefixes are dealt and so are the
endings (the split of M59: prefix, core, ending). The paragraph keeps every piece it has and every core keeps the
prefixes and endings it stood with; lost is only which prefix went with which ending. It tells whether a whole
word comes again as a unit, or as often as its pieces meet. Counted on all words, because dealing pieces turns
frequent words into rare ones and back. The ratio of the text to this null is then set against the same ratio of
texts with the words dealt inside pages: those have no paragraphs of their own and keep the ties of prefix and
ending that hold in the whole book.

Control: a text with words copied inside the paragraph (every word is, with a strength, replaced by another word
of its paragraph) must stand above both nulls. Latin poured into the paragraphs of Currier B is judged against the
page null. The text of M66 without input and the manuscript are judged the same way.

Run from the repo root (one core):
OMP_NUM_THREADS=1 timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_words_as_units/machine.py
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from collections import Counter

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

DEALS = 60
FREQUENT = 30
STRENGTHS = (0.05, 0.02)
BASE_TEXTS = 12
BASE_PIECES = 4
LATIN = ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt")
ROWS = (("rare words", "page"), ("all words", "page"), ("all words", "pieces"))

Body = tuple[str, list[list[str]]]
Parts = tuple[str, str, str]


def main() -> None:
    parser = argparse.ArgumentParser(description="Whole words against their pieces inside a paragraph.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    company = run_beside("2026-12-24_lab_company_of_rare_words")
    m66 = company.machine("2026-12-24_lab_m66_unified_21_closure", "m66")
    m46 = company.machine("2026-12-24_lab_m46_per_para_rekey_f5", "m46")
    m59 = m66.m59_mod
    codex = m59.load_codex_meta()
    meta_zl, _, book_zl = m59.load_b_data("zl", codex)
    zl = bodies_of(book_zl)
    it = bodies_of(m59.load_b_data("it", codex)[2])

    print(f"Pairs of tokens of the same whole word in one paragraph on different lines; {DEALS} deals for each null.")
    print(
        "  text                      words       null     lines 1+ apart: own, dealt, ratio, z, reach          lines 2+ apart: own, dealt, ratio, z, reach"
    )
    show("Latin in the shape of B", poured(m46.load_alpha_words(list(LATIN), max_words=35000), zl), None, args.seed)
    closure = m66.M66Unified21CodexWheel(seed=6601)
    closure.fit_odd(meta_zl, book_zl)
    show(
        "M66 without input", bodies_of(closure.generate_codex(meta_zl, book_zl, seed=6602)[1]), m59.pme_split, args.seed
    )
    for strength in STRENGTHS:
        show(
            f"B with words copied, {strength:.2f}",
            copied(zl, strength, random.Random(args.seed)),
            m59.pme_split,
            args.seed,
        )

    show("Currier B, ZL", zl, m59.pme_split, args.seed)
    show("Currier B, IT", it, m59.pme_split, args.seed)


def show(label: str, text: list[Body], cut, seed: int) -> None:
    """
    One line for every row: the count, its mean and spread in the deals, their ratio, z, and how many deals reach it.

    `cut` None: the words of the text cannot be split, the `pieces` null is left out.
    """
    PARTS.clear()
    rng = random.Random(seed)
    counted = Counter(word for _, lines in text for line in lines for word in line)
    frequent = {word for word, _ in counted.most_common(FREQUENT)}
    for words, null in ROWS:
        if null == "pieces" and cut is None:
            continue

        left_out = frequent if words == "rare words" else set()
        own = repeats(text, left_out)
        dealt = [
            repeats(dealt_in_pages(text, rng) if null == "page" else pieces_dealt(text, cut, rng), left_out)
            for _ in range(DEALS)
        ]
        cells = []
        for index in (0, 1):
            values = [draw[index] for draw in dealt]
            mean = sum(values) / len(values)
            spread = (sum((value - mean) ** 2 for value in values) / len(values)) ** 0.5
            z = (own[index] - mean) / spread if spread else 0.0
            reach = sum(value >= own[index] for value in values)
            cells.append(
                f"{own[index]:6d}  {mean:8.1f} ± {spread:5.1f}  {own[index] / mean:.3f}  {z:+6.1f}  {reach:3d}/{DEALS}"
            )

        print(f"  {label:24s}  {words:10s}  {null:6s}   {cells[0]}    {cells[1]}", flush=True)

    if cut is not None:
        print(
            f"  {label:24s}  the `pieces` ratio of the text with words dealt inside pages: {book_wide(text, cut, rng)}",
            flush=True,
        )


def book_wide(text: list[Body], cut, rng: random.Random) -> str:
    """
    The ratio of whole words to dealt pieces for texts with the words dealt inside pages, and where the text stands.

    A text dealt inside pages has no paragraphs of its own but keeps the ties of prefix and ending that hold in the
    whole book, so its ratio is what those ties alone give.
    """
    own = repeats(text, set())
    pieces = [repeats(pieces_dealt(text, cut, rng), set()) for _ in range(BASE_PIECES * 3)]
    ratios = []
    for _ in range(BASE_TEXTS):
        dealt = dealt_in_pages(text, rng)
        base = repeats(dealt, set())
        again = [repeats(pieces_dealt(dealt, cut, rng), set()) for _ in range(BASE_PIECES)]
        ratios.append([base[index] / (sum(draw[index] for draw in again) / len(again)) for index in (0, 1)])

    cells = []
    for index, apart in enumerate(("1+", "2+")):
        values = [ratio[index] for ratio in ratios]
        mean = sum(values) / len(values)
        spread = (sum((value - mean) ** 2 for value in values) / len(values)) ** 0.5
        text_ratio = own[index] / (sum(draw[index] for draw in pieces) / len(pieces))
        cells.append(
            f"lines {apart}: text {text_ratio:.3f}, dealt {mean:.3f} ± {spread:.3f}, z {(text_ratio - mean) / spread:+.1f}"
        )

    return "; ".join(cells)


def repeats(text: list[Body], left_out: set[str]) -> tuple[int, int]:
    """
    Pairs of tokens of the same word in one paragraph on different lines, and on lines two and more apart.
    """
    near = 0
    far = 0
    for _, lines in text:
        where: dict[str, list[int]] = {}
        for number, line in enumerate(lines):
            for word in line:
                if word not in left_out:
                    where.setdefault(word, []).append(number)

        for numbers in where.values():
            for first in range(len(numbers)):
                for second in range(first + 1, len(numbers)):
                    gap = numbers[second] - numbers[first]
                    near += gap >= 1
                    far += gap >= 2

    return near, far


def dealt_in_pages(text: list[Body], rng: random.Random) -> list[Body]:
    """
    The words of every page dealt among the places of that page.
    """
    pool: dict[str, list[str]] = {}
    for folio, lines in text:
        pool.setdefault(folio, []).extend(word for line in lines for word in line)

    for words in pool.values():
        rng.shuffle(words)

    return relined(text, pool)


def pieces_dealt(text: list[Body], cut, rng: random.Random) -> list[Body]:
    """
    Inside every paragraph, among its words with the same core, the prefixes dealt and the endings dealt.
    """
    out = []
    for folio, lines in text:
        parts = [PARTS.get(word) or PARTS.setdefault(word, cut(word)) for line in lines for word in line]
        places: dict[str, list[int]] = {}
        for place, (_, core, _) in enumerate(parts):
            places.setdefault(core, []).append(place)

        words = [""] * len(parts)
        for core, where in places.items():
            prefixes = [parts[place][0] for place in where]
            endings = [parts[place][2] for place in where]
            rng.shuffle(prefixes)
            rng.shuffle(endings)
            for place, prefix, ending in zip(where, prefixes, endings):
                words[place] = prefix + core + ending

        out.extend(relined([(folio, lines)], {folio: words}))

    return out


def copied(text: list[Body], strength: float, rng: random.Random) -> list[Body]:
    """
    Every word replaced, with the given strength, by another word of its paragraph.
    """
    out = []
    for folio, lines in text:
        pool = [word for line in lines for word in line]
        out.append(
            (folio, [[rng.choice(pool) if rng.random() < strength else word for word in line] for line in lines])
        )

    return out


def poured(words: list[str], shape: list[Body]) -> list[Body]:
    """
    A stream of words poured into the lines of the shape, in order, starting again when it runs out.
    """
    needed = sum(len(line) for _, lines in shape for line in lines)
    stream = (words * (needed // len(words) + 1))[:needed]
    folios = {}
    at = 0
    for folio, lines in shape:
        count = sum(len(line) for line in lines)
        folios.setdefault(folio, []).extend(stream[at : at + count])
        at += count

    return relined(shape, folios)


def relined(shape: list[Body], words: dict[str, list[str]]) -> list[Body]:
    """
    The words of every folio laid, in order, into the paragraphs and lines of the shape.
    """
    at = dict.fromkeys(words, 0)
    out = []
    for folio, lines in shape:
        new = []
        for line in lines:
            new.append(words[folio][at[folio] : at[folio] + len(line)])
            at[folio] += len(line)

        out.append((folio, new))

    return out


def bodies_of(book: list[dict]) -> list[Body]:
    """
    Every paragraph as its folio and its lines without the first; one-line paragraphs drop out.
    """
    return [(paragraph["folio"], paragraph["lines"][1:]) for paragraph in book if len(paragraph["lines"]) > 1]


def run_beside(run: str):
    """
    The machine of another run of this agent, loaded from its file.
    """
    spec = importlib.util.spec_from_file_location(
        "company", Path(__file__).resolve().parent.parent / run / "machine.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules["company"] = module
    spec.loader.exec_module(module)

    return module


PARTS: dict[str, Parts] = {}


if __name__ == "__main__":
    main()
