"""
Does a machine that hides the order of speech by shuffling whole words also hide what the text is about?

The gain of the next word from the word before it is zero for any shuffled text, so a grille over whole words
(S1 of docs/archiv/hypotezy_agenti/mechanismus.md) passes it by construction. Two measures that do not look at the
order of words inside a document are taken here instead:
- own words (P39, scripts/todo_anchors.py): forms that stand in one document only and at least twice there,
  per document,
- bound words (P14, scripts/grammar_tests2.py): (paragraph, word) pairs where the word stands on two or more
  lines of the paragraph and in neither neighbouring paragraph.
Both against the same words dealt anew: among all documents, and among the documents of one block of BLOCK
documents (the fashion of a sheet and the slow drift of a text make own words too; the block deal keeps them).

Three kinds of text go through the same measure:
- the plain text: two real herbals cut into entries (heading removed) and one text of every language group cut
  into documents of DOCUMENT words,
- the same text written by S1 (list of words on a sheet, abbreviation, grille changed by the sheet, copying
  rules); documents are cut from the written text at the same places,
- the manuscript: paragraph text of hands 1, 2 and 3 cut into documents of DOCUMENT words,
- a text without content: the scribe's recipe (scripts/gen_e.py) over the template of Voynich B, next to
  Voynich B read the same way; what the fashion of the sheet and the echo make without any topic.
Written words are measured without their beginning (qo, o, q, d, y, s), which the copying adds by the word
before; the manuscript the same way.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/topic_locality.py [herbals] [texts] [manuscript] [recipe]
"""

from __future__ import annotations

import sys
import gen_e
import random
import statistics
from collections import Counter
from lm_gain import read_text
from multiprocessing import Pool
from todo_anchors import entries
from todo_anchors import HERBALS
from grammar_tests2 import bound
from todo_anchors import exclusive
from lines import voynich_paragraphs
from machines_synthesis import lay
from machines_synthesis import Writer
from machines_synthesis import grilled
from machines_words import manuscript
from machines_synthesis import split_begin
from machines_synthesis import chosen_texts

DOCUMENT = 90
BLOCK = 10
LINE = 10
PAGE = 8
DEALS = 40
OUTPUT = 20000
WORKERS = 3
HANDS = ("1", "2", "3")
SEEDS = (101, 7, 8)

Documents = list[list[str]]


def main() -> None:
    wanted = sys.argv[1:] or ["herbals", "texts", "manuscript", "recipe"]

    if "herbals" in wanted:
        herbals()

    if "texts" in wanted:
        texts()

    if "manuscript" in wanted:
        hands()

    if "recipe" in wanted:
        recipe()


def herbals() -> None:
    print("\nReal herbals cut into entries, heading removed")
    for stem, pattern in HERBALS.items():
        documents = [body for _, body in entries(stem, pattern)]
        print(f"\n  {stem}: {len(documents)} entries, {sum(map(len, documents))} words")
        show("plain", locality(documents, random.Random(stem)))
        show("written by S1", locality(written_by_s1(documents, random.Random(stem + "S1")), random.Random(stem)))


def texts() -> None:
    names = chosen_texts()
    print(f"\nOne text of every language group, documents of {DOCUMENT} words, first {OUTPUT} words; z of own words and of bound words")
    with Pool(WORKERS) as pool:
        rows = pool.map(text_row, names)

    print(f"  {'text':<44}{'plain all':>10}{'plain block':>12}{'S1 all':>10}{'S1 block':>10}{'plain bound':>12}{'S1 bound':>10}{'plain ratio':>12}{'S1 ratio':>10}")
    for name, plain, s1 in rows:
        print(f"  {name[:42]:<44}{plain['own z all']:>10.1f}{plain['own z block']:>12.1f}{s1['own z all']:>10.1f}{s1['own z block']:>10.1f}{plain['bound z']:>12.1f}{s1['bound z']:>10.1f}{plain['bound ratio']:>12.2f}{s1['bound ratio']:>10.2f}")

    for label, pick in (("plain", 1), ("written by S1", 2)):
        for key in ("own z all", "own z block", "bound z", "bound ratio"):
            values = sorted(row[pick][key] for row in rows)
            print(f"  {label:<14}{key:<13} least {values[0]:6.1f}   5 % {values[len(values) // 20]:6.1f}   median {statistics.median(values):6.1f}   most {values[-1]:6.1f}   above 3: {sum(v > 3 for v in values)} of {len(values)}   above 1.15: {sum(v > 1.15 for v in values)}")


def text_row(name: str) -> tuple[str, dict, dict]:
    words = [w for w in read_text(name) if w][:OUTPUT]
    documents = cut(words, [DOCUMENT] * (len(words) // DOCUMENT))
    plain = locality(documents, random.Random(name))
    s1 = locality(written_by_s1(documents, random.Random(name + "S1")), random.Random(name))
    return name, plain, s1


def hands() -> None:
    print(f"\nManuscript, paragraph text, documents of {DOCUMENT} words in the order of the transcription, words without their beginning")
    for hand in HANDS:
        words = [split_begin(w)[1] for w in manuscript(hand)]
        documents = cut(words, [DOCUMENT] * (len(words) // DOCUMENT))
        print(f"\n  hand {hand}: {len(documents)} documents")
        show("as written", locality(documents, random.Random(hand)))


def recipe() -> None:
    template = voynich_paragraphs("B")
    print(f"\nText without content: the scribe's recipe over the template of Voynich B, documents of {DOCUMENT} words, words without their beginning")
    show("Voynich B", locality(flat_documents(template), random.Random("B")))
    for seed in SEEDS:
        made = gen_e.generate(template, random.Random(seed), *gen_e.BEST)
        show(f"recipe {seed}", locality(flat_documents(made), random.Random(seed)))


def flat_documents(paragraphs: list) -> Documents:
    words = [split_begin("".join(w))[1] for paragraph in paragraphs for line in paragraph for w in line]
    return cut(words, [DOCUMENT] * (len(words) // DOCUMENT))


def written_by_s1(documents: Documents, rng: random.Random) -> Documents:
    """
    The documents written one after another by S1 and cut again at the same places; beginnings taken off.

    The grille moves a word by 36 places at most, so a few words at the edge of a document land in its neighbour.
    """
    plain = [w for document in documents for w in document]
    writer = Writer("S1", plain, rng)
    paragraphs = lay(grilled(plain, rng), writer, rng)
    written = [split_begin(w)[1] for paragraph in paragraphs for line in paragraph for w in line]
    return cut(written, [len(document) for document in documents])


def cut(words: list[str], lengths: list[int]) -> Documents:
    out, at = [], 0
    for length in lengths:
        out.append(words[at : at + length])
        at += length
    return out


def locality(documents: Documents, rng: random.Random) -> dict[str, float]:
    """
    Own words and bound words of the documents, and both against the words dealt anew.
    """
    own = own_words(documents)
    tied = bound_words(documents)
    dealt_all = [dealt(documents, len(documents), rng) for _ in range(DEALS)]
    dealt_block = [dealt(documents, BLOCK, rng) for _ in range(DEALS)]
    own_all = [own_words(d) for d in dealt_all]
    own_block = [own_words(d) for d in dealt_block]
    tied_block = [bound_words(d) for d in dealt_block]
    return {
        "own": own,
        "own dealt all": statistics.fmean(own_all),
        "own z all": z(own, own_all),
        "own dealt block": statistics.fmean(own_block),
        "own z block": z(own, own_block),
        "bound": tied,
        "bound dealt": statistics.fmean(tied_block),
        "bound z": z(tied, tied_block),
        "bound ratio": tied / max(statistics.fmean(tied_block), 1e-9),
    }


def own_words(documents: Documents) -> float:
    return statistics.fmean(len(repeated) for _, repeated, _ in exclusive(documents, Counter()))


def bound_words(documents: Documents) -> int:
    paragraphs = [cut(document, [LINE] * (len(document) // LINE)) for document in documents]
    pages = [paragraphs[i : i + PAGE] for i in range(0, len(paragraphs), PAGE)]
    return bound(pages)[0]


def dealt(documents: Documents, block: int, rng: random.Random) -> Documents:
    out = []
    for start in range(0, len(documents), block):
        group = documents[start : start + block]
        pool = [w for document in group for w in document]
        rng.shuffle(pool)
        out += cut(pool, [len(document) for document in group])
    return out


def z(value: float, null: list[float]) -> float:
    return (value - statistics.fmean(null)) / max(statistics.stdev(null), 1e-9)


def show(label: str, row: dict[str, float]) -> None:
    print(f"    {label:<14} own words / document {row['own']:.2f}   dealt among all {row['own dealt all']:.2f} (z {row['own z all']:+.1f})   dealt inside blocks of {BLOCK} {row['own dealt block']:.2f} (z {row['own z block']:+.1f})   bound words {row['bound']} against {row['bound dealt']:.0f} (z {row['bound z']:+.1f}, ratio {row['bound ratio']:.2f})")


if __name__ == "__main__":
    main()
