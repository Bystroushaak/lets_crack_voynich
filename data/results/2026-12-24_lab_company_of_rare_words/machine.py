"""
Company of rare words (lab task 10): a measure that depends on the input.

Question: the closures M59 and M66 show that none of the known fingerprints of Currier B needs a plaintext. Is there
a count that a mechanism without input cannot make and that a text with content gives through any machine that
keeps the identity of a word at least in part? In a text with content the same rare words keep company: what
stands together in one paragraph stands together in other paragraphs on the same matter, far away in the book. When
every paragraph draws its "topic" by itself (as M59 does), no two rare words meet more often than chance gives.

Machine `code book`: every plaintext word has one code word (or three, taken in turn); the reader looks the code
word up. It keeps the identity of a word, so it lets the content through. Machine M66 (run of neon_astrolab) is the
mechanism without input: the lab's closure of 21 fingerprints, trained on the odd folios of the manuscript.

Measure: rare words (outside the most frequent ones, present in two paragraphs at least) against paragraphs, a word
is in a paragraph or it is not; the order of words plays no part. For every pair of paragraphs on different
bifolios (and, more strictly, in different quires) the number of rare words they share, s; counted is the sum of
s(s-1)/2, the number of pairs of rare words that meet again.

Null: the same graph rewired inside every page (`--inside page`, the stricter one) or inside every bifolio, every
word keeping the number of paragraphs it stands in there and every paragraph its number of rare words. Whatever a
page, a bifolio, a section or a hand sets stays; only who stands with whom is dealt again. The sum of s itself
cannot change under this null, only how it is clumped.

Control: a medieval Latin text (herbal, Trotula, baths) poured into the folios, paragraphs and lines of Currier B
and written by the code book must stand far above the null; the text written by M66 must stand at the null. Planted
topics in the manuscript's own words show how weak a company the count still sees. A last text is the manuscript
with the endings dealt among the words of every paragraph: it keeps what a paragraph prefers and breaks the words.

What is merged or left out: the first line of every paragraph is left out (it has a vocabulary of its own); a
word is taken three ways: as written; as its body (core and ending with the gallows
letter, the run of `e` and the strokes of `i` merged, the prefix left out; the split of M59); as its core with the
kind of bench kept; and as its core alone, `ch` and `sh` merged too, so that none of the five page settings of M59 (`q`, `ee`, `aiin`/`edy`, `k`/`t`, `sh`/`ch`)
can reach it.

Run from the repo root:
timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_company_of_rare_words/machine.py
(`--inside bifolio` for the looser null; one core is enough, OMP_NUM_THREADS=1)
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path
from dataclasses import dataclass
from collections import Counter

import numpy
from scipy import sparse

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

DEALS = 60
TRADES = 6
FREQUENT = 30
STRENGTHS = (0.3, 0.1)
TOPICS = 40
TOPIC_WORDS = 12
LATIN = ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt")
VIEWS = ("word", "body", "core+bench", "core")
SCOPES = ("other bifolio", "other quire")

Paragraph = tuple[str, list[str]]


def main() -> None:
    parser = argparse.ArgumentParser(description="Company of rare words across paragraphs on different bifolios.")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--inside", choices=("bifolio", "page"), default="page")
    args = parser.parse_args()
    global INSIDE
    INSIDE = args.inside

    m66 = machine("2026-12-24_lab_m66_unified_21_closure", "m66")
    m46 = machine("2026-12-24_lab_m46_per_para_rekey_f5", "m46")
    m59 = m66.m59_mod
    codex = m59.load_codex_meta()
    place = {folio: ((meta["Q"], meta["B"]), meta["Q"]) for folio, meta in codex.items()}
    meta_zl, _, book_zl = m59.load_b_data("zl", codex)
    zl = bodies_of(book_zl)

    print(
        f"Currier B, ZL: {len(zl)} paragraphs on {len({place[folio][0] for folio, _ in zl})} bifolios in {len({place[folio][1] for folio, _ in zl})} quires."
    )
    print(
        f"Rare = outside the {FREQUENT} most frequent and in two paragraphs at least; {DEALS} rewirings inside every {INSIDE}."
    )
    print(
        "  text                              view    rare words   scope           pairs that meet again   rewired            z        reach"
    )

    latin = poured(m46.load_alpha_words(list(LATIN), max_words=35000), zl)
    for label, copies in (("Latin by the code book", 1), ("Latin, three code words a word", 3)):
        show(label, code_book(latin, copies, random.Random(args.seed)), place, m59, args.seed, views=VIEWS[:1])

    closure = m66.M66Unified21CodexWheel(seed=6601)
    closure.fit_odd(meta_zl, book_zl)
    written = closure.generate_codex(meta_zl, book_zl, seed=6602)[1]
    show(
        "M66, no input",
        bodies_of(written),
        place,
        m59,
        args.seed,
    )

    for strength in STRENGTHS:
        show(
            f"B with planted topics, {strength:.2f}",
            planted_topics(zl, strength, random.Random(args.seed)),
            place,
            m59,
            args.seed,
        )

    show("Currier B, ZL", zl, place, m59, args.seed)
    show(
        "B ZL, endings dealt in paragraph",
        endings_dealt(zl, m59, random.Random(args.seed)),
        place,
        m59,
        args.seed,
        views=VIEWS[1:2],
    )
    it = bodies_of(m59.load_b_data("it", codex)[2])
    show("Currier B, IT", it, place, m59, args.seed)
    show(
        "B IT, endings dealt in paragraph",
        endings_dealt(it, m59, random.Random(args.seed)),
        place,
        m59,
        args.seed,
        views=VIEWS[1:2],
    )


def bodies_of(book: list[dict]) -> list[Paragraph]:
    """
    Every paragraph as its folio and the words of its lines without the first line; one-line paragraphs drop out.

    The first line of a paragraph has a vocabulary of its own (`p`, `f`, rare cores), in the manuscript and in M66,
    and short paragraphs are full of it: that alone makes the same rare words meet in many paragraphs.
    """
    return [
        (paragraph["folio"], [word for line in paragraph["lines"][1:] for word in line])
        for paragraph in book
        if len(paragraph["lines"]) > 1
    ]


def show(label: str, text: list[Paragraph], place: dict, m59, seed: int, views: tuple[str, ...] = VIEWS) -> None:
    for view in views:
        rows = judge(text, view, place, m59, random.Random(seed))
        for scope in SCOPES:
            row = rows[scope]
            print(
                f"  {label:32s}  {view:5s}   {row.words:6d}       {scope:13s}   {row.own:10d}              "
                f"{row.mean:9.1f} ± {row.spread:6.1f}   {row.z:+6.1f}   {row.reach:3d}/{row.deals}",
                flush=True,
            )


def judge(text: list[Paragraph], view: str, place: dict, m59, rng: random.Random) -> dict[str, Verdict]:
    """
    Pairs of rare words that meet again in paragraphs on different bifolios and in different quires, against rewirings.
    """
    items = [[item_of(word, view, m59) for word in words] for _, words in text]
    counted = Counter(item for paragraph in items for item in paragraph)
    frequent = {item for item, _ in counted.most_common(FREQUENT)}
    spread = Counter(item for paragraph in items for item in set(paragraph))
    code = {
        item: number
        for number, item in enumerate(sorted(item for item in spread if spread[item] >= 2 and item not in frequent))
    }
    rows = [{code[item] for item in paragraph if item in code} for paragraph in items]
    bifolio = numpy.array([hash(place[folio][0]) for folio, _ in text])
    quire = numpy.array([hash(place[folio][1]) for folio, _ in text])
    masks = {
        SCOPES[0]: numpy.triu(bifolio[:, None] != bifolio[None, :], 1),
        SCOPES[1]: numpy.triu(quire[:, None] != quire[None, :], 1),
    }
    groups: dict = {}
    for number, (folio, _) in enumerate(text):
        groups.setdefault(folio if INSIDE == "page" else place[folio][0], []).append(number)

    own = meetings(rows, len(code), masks)
    dealt = {scope: [] for scope in SCOPES}
    for _ in range(DEALS):
        rewire(rows, list(groups.values()), rng)
        again = meetings(rows, len(code), masks)
        for scope in SCOPES:
            dealt[scope].append(again[scope])

    out = {}
    for scope in SCOPES:
        values = numpy.array(dealt[scope], dtype=float)
        deviation = float(values.std())
        z = (own[scope] - float(values.mean())) / deviation if deviation else 0.0
        out[scope] = Verdict(
            len(code), own[scope], float(values.mean()), deviation, z, int((values >= own[scope]).sum()), DEALS
        )

    return out


def meetings(rows: list[set[int]], width: int, masks: dict[str, numpy.ndarray]) -> dict[str, int]:
    """
    Sum of s(s-1)/2 over the pairs of paragraphs of every scope, s = rare words the two paragraphs share.
    """
    lengths = [len(row) for row in rows]
    columns = numpy.fromiter((item for row in rows for item in row), dtype=numpy.int32, count=sum(lengths))
    pointers = numpy.concatenate(([0], numpy.cumsum(lengths))).astype(numpy.int32)
    table = sparse.csr_matrix(
        (numpy.ones(len(columns), dtype=numpy.int32), columns, pointers), shape=(len(rows), width)
    )
    shared = (table @ table.T).toarray()
    again = shared * (shared - 1) // 2

    return {scope: int(again[mask].sum()) for scope, mask in masks.items()}


def rewire(rows: list[set[int]], groups: list[list[int]], rng: random.Random) -> None:
    """
    Trades between two paragraphs of one bifolio: what only one of them has is pooled and dealt back, sizes kept.
    """
    for group in groups:
        if len(group) < 2:
            continue

        for _ in range(TRADES * len(group)):
            first, second = rng.sample(group, 2)
            common = rows[first] & rows[second]
            only_first = rows[first] - common
            pool = sorted(only_first | (rows[second] - common))
            rng.shuffle(pool)
            rows[first] = common | set(pool[: len(only_first)])
            rows[second] = common | set(pool[len(only_first) :])


def item_of(word: str, view: str, m59) -> str:
    if view == "word" or not word.isalpha():
        return word

    body = BODIES.get(word)
    if body is None:
        body = BODIES.setdefault(word, m59.col_collapse(*m59.pme_split(word)[1:]))

    if view == "body":
        return "|".join(body)

    return body[0] if view == "core+bench" else body[0].replace("sh", "ch")


def code_book(text: list[Paragraph], copies: int, rng: random.Random) -> list[Paragraph]:
    """
    Every plaintext word written as its code word, one of `copies` taken at random; read back and compared.
    """
    ranks = {
        word: rank for rank, (word, _) in enumerate(Counter(word for _, words in text for word in words).most_common())
    }
    plain = {rank: word for word, rank in ranks.items()}
    written = [(folio, [f"w{ranks[word]}.{rng.randrange(copies)}" for word in words]) for folio, words in text]
    read = [(folio, [plain[int(code[1:].split(".")[0])] for code in words]) for folio, words in written]
    assert read == text

    return written


def poured(words: list[str], shape: list[Paragraph]) -> list[Paragraph]:
    """
    A stream of words poured into the paragraphs of the shape, in order.
    """
    out = []
    at = 0
    for folio, paragraph in shape:
        if at + len(paragraph) > len(words):
            at = 0

        out.append((folio, words[at : at + len(paragraph)]))
        at += len(paragraph)

    return out


def endings_dealt(text: list[Paragraph], m59, rng: random.Random) -> list[Paragraph]:
    """
    Every paragraph with the endings of its words dealt among them; cores, prefixes and the set of endings stay.

    If the bodies keep company only because a paragraph prefers some endings, this text keeps the company; if the
    same whole bodies come together, it loses it.
    """
    out = []
    for folio, words in text:
        parts = [m59.pme_split(word) for word in words]
        endings = [ending for _, _, ending in parts]
        rng.shuffle(endings)
        out.append((folio, [prefix + core + ending for (prefix, core, _), ending in zip(parts, endings)]))

    return out


def planted_topics(text: list[Paragraph], strength: float, rng: random.Random) -> list[Paragraph]:
    """
    The manuscript with topics planted: every paragraph has one of TOPICS topics, and each of its rare words is,
    with the given strength, replaced by a word of that topic (TOPIC_WORDS rare words of the book).
    """
    counted = Counter(word for _, words in text for word in words)
    frequent = {word for word, _ in counted.most_common(FREQUENT)}
    rare = sorted(word for word, count in counted.items() if word not in frequent and count >= 3)
    topics = [rng.sample(rare, TOPIC_WORDS) for _ in range(TOPICS)]
    out = []
    for folio, words in text:
        topic = rng.choice(topics)
        out.append(
            (folio, [rng.choice(topic) if word not in frequent and rng.random() < strength else word for word in words])
        )

    return out


def machine(run: str, name: str):
    """
    The machine of another run of the lab, loaded from its file.
    """
    spec = importlib.util.spec_from_file_location(name, Path(__file__).resolve().parent.parent / run / "machine.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    return module


BODIES: dict[str, tuple[str, str]] = {}
INSIDE = "page"


@dataclass(frozen=True)
class Verdict:
    words: int
    own: int
    mean: float
    spread: float
    z: float
    reach: int
    deals: int


if __name__ == "__main__":
    main()
