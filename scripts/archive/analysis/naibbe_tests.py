"""
The Naibbe cipher of Greshko (2025) under the measures of the project, with and without table choices copied
from the neighbours, and the manuscript cut by the Naibbe tables. (tests K1, K1b and K2 of
docs/archiv/hypotezy_agenti/kralyk.md, 3 Oct 2026)

The cipher (data/naibbe/naibbe.py, data/naibbe/references/naibbe_tables.csv, see data/naibbe/ZDROJ.md): the text
without spaces is cut into pieces of one letter (17/36) and two letters; a card from a deck of 52 picks one of
six tables for every letter (alpha 20, beta1 to beta3 8 each, gamma1 and gamma2 4 each, drawn without return);
one letter is written as the whole word of its table, two letters as the front piece of the first and the back
piece of the second, drawn again when that makes a whole word. The cipher is written here from the tables so
that the letter, the table and the role of every word are kept; mode "verify" checks it word for word against
the author's own function under the same seed (it needs pandas: add --with pandas).

K1. The cipher writes one text of every language group written in Latin letters (machines_synthesis.
chosen_texts), 20 000 words of each, in lines of 10 words, paragraphs of 8 lines and sheets of 300 words, and
the author's own ciphertext of Pliny is laid out the same way. Measured like the machines of
docs/archiv/hypotezy_agenti/mechanismus.md: the facts of scripts/facts.py, the gain of the previous word on words and
on cores, ending -> next core, the four commonest cores, the different words in 20 000 and the share standing
once, the share of the words that stand in Voynich B, glyphs per letter of the input, the seam
(machines_grille.seam_bits) and the binding of front and back piece (machines_synthesis.binding). And four
measures of the neighbours, each as a ratio to the same words shuffled inside blocks of 30 lines: the same
front piece beside, the same front piece above, the same core within three words, a word at most one glyph
away beside. The manuscript goes through the same functions.

K1b. Rule S1 of docs/archiv/hypotezy_agenti/kralyk_naibbe_c.md: with probability p (0.5 and 0.9) the table of a
letter is the table that a random neighbour used in the same role (whole word, front piece, back piece), else
a card. Neighbours are the three words before on the line and the word above with its two neighbours, inside
the paragraph; a neighbourhood without the role draws a card.

K2. The words of the manuscript (paragraph text of hands 2 and 3 in language B; hand 1 apart) are read by the
tables the way the reader of the cipher would: a whole word of the tables first, else every cut into a front
piece and a back piece. Counted: words with no reading, one reading, more readings. Then, on neighbours inside
a line: (a) what the last letter of a word says about the first letter of the next word; (b) what the table
of a word (of its whole word or front piece) says about the table of the next word, and what the last glyph
of a word says about the table of the next word, on the same pairs, each also with the other one known. Two
nulls, 24 draws each: the words shuffled inside the page, and scripts/null_readings.permuted, which moves a
word only to a place whose word has the same first glyph, last glyph and tall glyph or not (it keeps the seam
and FAKTA D18).
Control of K2: the same reading and the same measures on the ciphertexts of K1 and K1b, where the letter and
the table of every word are known. The letters must come out bound like letters of the plain text, and the
copied tables of K1b must show. If they do not, K2 says nothing about the manuscript. The control with errors:
the same after half of the words of the ciphertext were replaced by words of Voynich B drawn at random.

Merged before the measures of K1: t -> k, f -> p, cth -> ckh, cfh -> cph, ii -> i, sh -> ch, exactly as
lines.voynich_paragraphs merges the manuscript (the facts are calibrated on that); the different words are
given unmerged too. K2 reads the unmerged words (the tables tell k from t and ch from sh); only its second
null merges like scripts/null_readings.py.

Prediction, written before the first run:
- K1: the gain of the previous word stays under 0.025 (six to 36 spellings of every piece), the seam is at
  most 0.03 bits against 0.2 of the manuscript, the binding of front and back piece is under 0.1 against 0.32,
  the gain on cores is above the manuscript (over 0.005), 12 to 15 facts of 21 pass, the different words in
  20 000 are 2 500 to 5 000 with 40 to 55 % standing once, half to two thirds of the words stand in B, and the
  output has about 3 glyphs to a letter.
- K1b: copying does not make the seam (it stays under 0.05); it makes neighbours share the front piece far
  more than in the manuscript (ratio over 1.3 at p = 0.5, beside and above, the manuscript about 1.0 to 1.1),
  and it lowers the number of different words. So it moves away from the manuscript, not towards it.
- K2 control: the letters read back from the ciphertext are bound by more than 0.1 bits above both nulls, and
  the copied tables of K1b stand out by more than five standard deviations; without copying they do not.
- K2 manuscript: more than half of the words can be read as a front and a back piece, few as a whole word; the
  letters read from them are bound by under 0.03 bits above the null that keeps the seam; the table follows the
  last glyph of the word before, not its table.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with pandas python ../scripts/naibbe_tests.py verify write manuscript summary > naibbe_tests_run.txt
"""

from __future__ import annotations

import os
import csv
import sys
import json
import math
import random
import functools
import statistics
import unicodedata
import importlib.util
from pathlib import Path
from lines import GLYPHS
from facts import FACTS
from facts import Context
from variants import merge
from core_gain import gain
from core_gain import cores
from label_pages import read
from lm_gain import read_text
from word_parts import parts
from collections import Counter
from q_marker import read_lines
from null_readings import MERGE
from null_readings import edges
from dataclasses import dataclass
from rotating_web import mutual
from multiprocessing import Pool
from cipher_family import traces
from collections import defaultdict
from cipher_family import variety
from null_readings import permuted
from rotating_web import shuffled
from machines_labels import pieces
from variants import FREE_VARIANTS
from lines import voynich_paragraphs
from machines_grille import seam_bits
from machines_synthesis import binding
from burst_structure import edit_distance
from machines_synthesis import chosen_texts

SOURCE = Path("naibbe")
STORE = Path("naibbe_tests")
AUTHOR = "author's ciphertext of Pliny"
TABLES = ("alpha", "beta1", "beta2", "beta3", "gamma1", "gamma2")
CARDS = {"alpha": 20, "beta1": 8, "beta2": 8, "beta3": 8, "gamma1": 4, "gamma2": 4}
ONE_LETTER = 17 / 36
LIGATURES = {"æ": "ae", "œ": "oe", "ð": "d", "þ": "th", "ł": "l", "ß": "ss", "ø": "o"}
SAME = {"w": "uu", "j": "i", "k": "c"}
COPYING = (0.0, 0.5, 0.9)
BEFORE = 3
OUTPUT = 20000
FEED = 34000
SHEET = 300
LINE = 10
PARAGRAPH = 8
SHUFFLES = 24
SPOILED = 0.5
VARIANTS = dict(FREE_VARIANTS, sh="ch")
GAIN = "word-bigram gain (bits)"
MEASURES = ("facts", "word gain", "core gain", "ending core", "four", "kinds", "once", "kinds unmerged", "once unmerged", "found", "found unmerged", "length", "seam", "binding", "front beside", "front above", "core within 3", "near beside")
LINKS = ("letter", "table after table", "table after last glyph", "table after table, last glyph known", "table after last glyph, table known", "table after table in the same role")

Glyphs = tuple[str, ...]


def main() -> None:
    STORE.mkdir(exist_ok=True)
    chosen = sys.argv[1:] or ["write", "manuscript", "summary"]
    if "verify" in chosen:
        verify()
    if "write" in chosen:
        write_all()
    if "manuscript" in chosen:
        manuscript()
    if "summary" in chosen:
        summary()


def verify() -> None:
    """
    The author's encrypt_naibbe and write() on the same letters under the same seed must give the same words.
    """
    spec = importlib.util.spec_from_file_location("naibbe_author", SOURCE / "naibbe.py")
    author = importlib.util.module_from_spec(spec)
    home = os.getcwd()
    os.chdir(SOURCE)
    spec.loader.exec_module(author)
    os.chdir(home)

    pliny = (SOURCE / "input/examples/nathist_book16.txt").read_text()
    print(f"  verify: the author's clean_line and clean() agree on Pliny: {author.clean_line(pliny) == clean(pliny)}")
    texts = {"Pliny, book 16": clean(pliny)}
    for name in chosen_texts()[:3]:
        texts[name] = clean(" ".join(read_text(name)))[:FEED]
    for seed, (name, letters) in enumerate(texts.items()):
        random.seed(seed)
        theirs = author.encrypt_naibbe(letters, author.naibbe_tables, author.placeholder_to_glyph)
        mine = [token.word for token in write(letters, 0.0, random.Random(seed), random.Random(seed), None)]
        print(f"  verify: {name[:40]:<42}{len(letters):>6} letters, author {len(theirs)} words, write() {len(mine)} words, the same word for word: {theirs == mine}", flush=True)


def clean(text: str) -> str:
    """
    The author's clean_line, and then nothing but the 23 letters of the tables.
    """
    text = "".join(c for c in unicodedata.normalize("NFD", text.lower()) if unicodedata.category(c) != "Mn")
    text = "".join(LIGATURES.get(c, c) for c in text)
    text = "".join(SAME.get(c, c) for c in text if c.isalpha())
    known = {letter for _, letter in tables()["unigram"]}
    return "".join(c for c in text if c in known)


@functools.lru_cache
def tables() -> dict[str, dict[tuple[str, str], str]]:
    out = defaultdict(dict)
    with (SOURCE / "references/naibbe_tables.csv").open(encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            role, table, letter = row["code"].split("_")
            out[role][(table, letter)] = row["glyphs"]
    return dict(out)


def write(letters: str, copying: float, cards: random.Random, copies: random.Random, size: int | None) -> list[Token]:
    """
    The cipher over the letters. The order of the random draws is the author's (all the cuts first, then the
    cards), so that with no copying the same seed gives his words. Word number i stands on line i // LINE.
    """
    table = tables()
    whole = set(table["unigram"].values())
    deck = Deck(cards)
    out: list[Token] = []

    def pick(role: str) -> str:
        if copying and copies.random() < copying:
            seen = [used for token in neighbours(out) for used_role, used in token.roles() if used_role == role]
            if seen:
                return copies.choice(seen)

        return deck.draw()

    for piece in respaced(letters, cards):
        if size is not None and len(out) >= size:
            break

        if len(piece) == 1:
            first = pick("unigram")
            out.append(Token(table["unigram"][(first, piece)], piece, (first,)))
            continue

        word = None
        while word is None or word in whole:
            first, second = pick("prefix"), pick("suffix")
            word = table["prefix"][(first, piece[0])] + table["suffix"][(second, piece[1])]
        out.append(Token(word, piece, (first, second)))
    return out


def respaced(letters: str, rng: random.Random) -> list[str]:
    out, at = [], 0
    while at < len(letters):
        size = 1 if at == len(letters) - 1 or rng.random() < ONE_LETTER else 2
        out.append(letters[at : at + size])
        at += size
    return out


def neighbours(written: list[Token]) -> list[Token]:
    """
    The neighbours of the word about to be written: up to three words before it on the line, and the word above
    with the words left and right of it when the line above is in the same paragraph.
    """
    at = len(written)
    line = at // LINE
    found = [written[k] for k in range(max(at - BEFORE, line * LINE), at)]
    if line % PARAGRAPH:
        found += [written[k] for k in (at - LINE - 1, at - LINE, at - LINE + 1) if k // LINE == line - 1]
    return found


def write_all() -> None:
    path = STORE / "rows.jsonl"
    done = {(r["name"], r["copying"]) for r in rows_of(path)}
    jobs = [(AUTHOR, 0.0)] + [(name, copying) for name in chosen_texts() for copying in COPYING]
    jobs = [job for job in jobs if job not in done]
    print(f"  {len(jobs)} runs to do, {len(done)} kept", flush=True)
    with Pool(3) as pool, path.open("a") as store:
        for row in pool.imap_unordered(run, jobs):
            store.write(json.dumps(row) + "\n")
            store.flush()
            print(f"  p {row['copying']:.1f} {row['name'][:40]:<42} facts {row['facts']:2} word gain {row['word gain']:.3f} seam {row['seam']:.3f} kinds {row['kinds']}", flush=True)


def run(job: tuple[str, float]) -> dict:
    name, copying = job
    rng = random.Random(f"{name} {copying}")
    dropped = 0.0
    if name == AUTHOR:
        tokens = author_tokens()[:OUTPUT]
    else:
        text = " ".join(read_text(name))
        letters = clean(text)
        dropped = 1 - len(letters) / sum(c.isalpha() for c in text)
        tokens = write(letters[:FEED], copying, rng, random.Random(f"{name} {copying} copies"), OUTPUT)
    if len(tokens) < OUTPUT:
        raise ValueError(f"{name}: only {len(tokens)} words written")

    words = [token.word for token in tokens]
    row = {"name": name, "copying": copying, "dropped": dropped}
    row.update(measured(laid([merge(w, VARIANTS) for w in words]), words, sum(len(t.letters) for t in tokens), rng))
    row["control"] = control(tokens, rng)
    return row


def author_tokens() -> list[Token]:
    """
    The author's ciphertext with the pieces of the plain text it was written from; his files are line for line
    and word for word in step. The tables he drew are not in the files.
    """
    cipher = (SOURCE / "encrypted/nathist_output_ciphertext.txt").read_text().splitlines()
    plain = (SOURCE / "respaced_plaintext/nathist_pre_encryption_respaced_plaintext.txt").read_text().splitlines()
    out = []
    for written, pieces_ in zip(cipher, plain):
        if len(written.split()) != len(pieces_.split()):
            raise ValueError("the author's ciphertext and its plain text are out of step")

        out += [Token(word, piece, None) for word, piece in zip(written.split(), pieces_.split())]
    return out


def laid(words: list[str]) -> list[list[list[str]]]:
    lines = [words[i : i + LINE] for i in range(0, len(words), LINE)]
    return [lines[i : i + PARAGRAPH] for i in range(0, len(lines), PARAGRAPH)]


def measured(paragraphs: list[list[list[str]]], unmerged: list[str], used: int | None, rng: random.Random) -> dict:
    """
    The measures of the machines on a text given as paragraphs of lines of merged words.
    """
    glyphed = [[[tuple(GLYPHS.findall(w)) for w in line] for line in p] for p in paragraphs]
    lines = [line for p in paragraphs for line in p]
    words = [w for line in lines for w in line]
    context = Context(glyphed)
    failed, values = [], {}
    for fact in FACTS:
        try:
            value = fact.measure(context)
        except ZeroDivisionError:
            value = math.nan
        values[fact.name] = value
        if not fact.low <= value <= fact.high:
            failed.append(fact.name)

    ending_core, _, four = traces(glyphed)
    row = {"words": len(words), "facts": len(FACTS) - len(failed), "failed": failed, "values": values}
    row.update({"word gain": values[GAIN], "core gain": gain(cores(glyphed)), "ending core": ending_core, "four": four})
    row["kinds"], row["once"] = variety(words)[1][1:]
    row["kinds unmerged"], row["once unmerged"] = variety(unmerged)[1][1:]
    row["found"] = sum(w in known_merged() for w in words) / len(words)
    row["found unmerged"] = sum(w in known_unmerged() for w in unmerged) / len(unmerged)
    row["glyphs"] = sum(len(w) for p in glyphed for line in p for w in line) / len(words)
    row["length"] = row["glyphs"] * len(words) / used if used else math.nan
    row["seam"] = seam_bits([line for p in glyphed for line in p])
    row["binding"] = binding(lines, rng)
    row.update(beside(lines, rng))
    return row


@functools.lru_cache
def known_merged() -> frozenset[str]:
    return frozenset("".join(w) for p in voynich_paragraphs("B") for line in p for w in line)


@functools.lru_cache
def known_unmerged() -> frozenset[str]:
    return frozenset(unmerged_words("B"))


@functools.lru_cache
def stock() -> list[str]:
    return unmerged_words("B")


def unmerged_words(language: str) -> list[str]:
    return [w for line in read_lines(Path("ZL3b-n.txt")) if line.language == language and line.locus_type == "P" for w in line.words if "?" not in w]


def beside(lines: list[list[str]], rng: random.Random) -> dict[str, float]:
    """
    How often neighbours are alike, as a ratio to the same words shuffled inside blocks of 30 lines.
    """
    blocks = [lines[i : i + SHEET // LINE] for i in range(0, len(lines), SHEET // LINE)]
    real = alike(blocks)
    mixed = [alike(shuffled(blocks, rng)) for _ in range(5)]
    out = {}
    for name, value in real.items():
        out[name] = value / statistics.mean(m[name] for m in mixed)
        out[name + " share"] = value
    return out


def alike(blocks: list[list[list[str]]]) -> dict[str, float]:
    front, near, core, above = [], [], [], []
    for block in blocks:
        for line in block:
            for a, b in zip(line, line[1:]):
                front.append(front_piece(a) == front_piece(b))
                near.append(one_glyph_away(a, b))
            core += [core_of(a) == core_of(b) for step in (1, 2, 3) for a, b in zip(line, line[step:])]
        for upper, lower in zip(block, block[1:]):
            above += [front_piece(a) == front_piece(b) for a, b in zip(upper, lower)]
    return {"front beside": statistics.mean(front), "front above": statistics.mean(above), "core within 3": statistics.mean(core), "near beside": statistics.mean(near)}


@functools.lru_cache(maxsize=None)
def front_piece(word: str) -> str:
    return pieces(word)[2]


@functools.lru_cache(maxsize=None)
def core_of(word: str) -> str:
    return parts(tuple(GLYPHS.findall(word)))[1]


@functools.lru_cache(maxsize=None)
def one_glyph_away(a: str, b: str) -> bool:
    return edit_distance(tuple(GLYPHS.findall(a)), tuple(GLYPHS.findall(b))) <= 1


def control(tokens: list[Token], rng: random.Random) -> dict:
    """
    K2 on a ciphertext: the words read back by the tables against the letters and tables they were written from.
    """
    words = [token.word for token in tokens]
    read_back = [reading(w) for w in words]
    truth = [Reading(token.letters, token.tables) for token in tokens]
    lettered = [(r, t) for r, t in zip(read_back, truth) if r.letters]
    tabled = [(r, t) for r, t in zip(read_back, truth) if r.tables and t.tables]
    glyphs = [merged_glyphs(w) for w in words]
    pages = [k // SHEET for k in range(len(words))]
    lines = [k // LINE for k in range(len(words))]
    plain = "".join(token.letters for token in tokens)
    spoiled = [rng.choice(stock()) if rng.random() < SPOILED else w for w in words]
    return {
        "readings": readings_share(words),
        "letters right": sum(r.letters == t.letters for r, t in lettered) / len(lettered),
        "tables right": sum(r.tables == t.tables for r, t in tabled) / len(tabled) if tabled else math.nan,
        "plain letters": mutual(Counter(zip(plain, plain[1:]))),
        "read": links(read_back, glyphs, pages, lines, rng),
        "truth": links(truth, glyphs, pages, lines, rng),
        "spoiled": links([reading(w) for w in spoiled], [merged_glyphs(w) for w in spoiled], pages, lines, rng),
    }


def merged_glyphs(word: str) -> Glyphs:
    return tuple(MERGE.get(g, g) for g in GLYPHS.findall(word))


@functools.lru_cache(maxsize=None)
def parses(word: str) -> tuple[tuple[str, tuple[str, ...]], ...]:
    """
    Every way the reader of the cipher can read a word: the letters and the tables. A whole word of the tables
    is read as one letter; any other word as a front piece and a back piece.
    """
    whole, front, back = spellings()
    if word in whole:
        return tuple((letter, (table,)) for table, letter in whole[word])

    out = []
    for cut in range(1, len(word)):
        for first, a in front.get(word[:cut], ()):
            out += [(a + b, (first, second)) for second, b in back.get(word[cut:], ())]
    return tuple(out)


@functools.lru_cache
def spellings() -> tuple[dict, dict, dict]:
    out = []
    for role in ("unigram", "prefix", "suffix"):
        found = defaultdict(list)
        for key, written in tables()[role].items():
            found[written].append(key)
        out.append(dict(found))
    return tuple(out)


@functools.lru_cache(maxsize=None)
def reading(word: str) -> Reading:
    """
    What all the readings of a word agree on: the letters, and the tables.
    """
    found = parses(word)
    letters = {p[0] for p in found}
    used = {p[1] for p in found}
    return Reading(letters.pop() if len(letters) == 1 else None, used.pop() if len(used) == 1 else None)


def readings_share(words: list[str]) -> dict[str, float]:
    count = Counter(min(len(parses(w)), 2) for w in words)
    kinds = Counter(min(len(parses(w)), 2) for w in set(words))
    read_ = [reading(w) for w in words]
    return {
        "none": count[0] / len(words),
        "one": count[1] / len(words),
        "more": count[2] / len(words),
        "kinds none": kinds[0] / len(set(words)),
        "kinds one": kinds[1] / len(set(words)),
        "kinds more": kinds[2] / len(set(words)),
        "whole word": sum(w in spellings()[0] for w in words) / len(words),
        "letters known": sum(r.letters is not None for r in read_) / len(words),
        "tables known": sum(r.tables is not None for r in read_) / len(words),
    }


def links(readings: list[Reading], glyphs: list[Glyphs], pages: list[int], lines: list[int], rng: random.Random) -> dict[str, dict]:
    """
    The bits of every link of LINKS between neighbours on a line, and how far they stand above the two nulls
    (bits above the mean of the null, and standard deviations of the null).
    """
    real = link_bits(list(range(len(readings))), readings, glyphs, lines)
    nulls = {
        "page": [link_bits(shuffled_places(pages, rng), readings, glyphs, lines) for _ in range(SHUFFLES)],
        "seam kept": [link_bits(permuted_places(glyphs, pages, rng), readings, glyphs, lines) for _ in range(SHUFFLES)],
    }
    out = {}
    for name, (bits, pairs) in real.items():
        out[name] = {"bits": bits, "pairs": pairs}
        for null, draws in nulls.items():
            values = [draw[name][0] for draw in draws]
            out[name][null] = (bits - statistics.fmean(values), (bits - statistics.fmean(values)) / max(statistics.stdev(values), 1e-4))
    return out


def link_bits(order: list[int], readings: list[Reading], glyphs: list[Glyphs], lines: list[int]) -> dict[str, tuple[float, int]]:
    letter, copied, seam, both, role = Counter(), Counter(), Counter(), Counter(), Counter()
    for place in range(len(order) - 1):
        if lines[place] != lines[place + 1]:
            continue

        a, b = readings[order[place]], readings[order[place + 1]]
        if a.letters and b.letters:
            letter[(a.letters[-1], b.letters[0])] += 1
        if not a.tables or not b.tables:
            continue

        last = glyphs[order[place]][-1]
        copied[(a.tables[0], b.tables[0])] += 1
        seam[(last, b.tables[0])] += 1
        both[((a.tables[0], last), b.tables[0])] += 1
        if len(a.tables) == len(b.tables):
            role.update(zip(a.tables, b.tables))

    pairs = sum(copied.values())
    return {
        "letter": (mutual(letter), sum(letter.values())),
        "table after table": (mutual(copied), pairs),
        "table after last glyph": (mutual(seam), pairs),
        "table after table, last glyph known": (mutual(both) - mutual(seam), pairs),
        "table after last glyph, table known": (mutual(both) - mutual(copied), pairs),
        "table after table in the same role": (mutual(role), sum(role.values())),
    }


def shuffled_places(pages: list[int], rng: random.Random) -> list[int]:
    pools = defaultdict(list)
    for at, page in enumerate(pages):
        pools[page].append(at)
    for pool in pools.values():
        rng.shuffle(pool)
    return [pools[page].pop() for page in pages]


def permuted_places(glyphs: list[Glyphs], pages: list[int], rng: random.Random) -> list[int]:
    """
    null_readings.permuted, giving the places the words come from instead of the words, so that the reading of
    a word moves with it. manuscript() checks that the two give the same text under the same seed.
    """
    pools = defaultdict(list)
    for at, (word, page) in enumerate(zip(glyphs, pages)):
        pools[page, edges(word)].append(at)
    for pool in pools.values():
        rng.shuffle(pool)
    return [pools[page, edges(word)].pop() for word, page in zip(glyphs, pages)]


def manuscript() -> None:
    rng = random.Random(1)
    out = {}
    for language in "BA":
        paragraphs = [[["".join(w) for w in line] for line in p] for p in voynich_paragraphs(language)]
        out[language] = measured(paragraphs, unmerged_words(language), None, rng)
        print(f"  Voynich {language}: {out[language]['words']} words, facts {out[language]['facts']}", flush=True)

    language_of = {line.page: line.language for line in read_lines(Path("ZL3b-n.txt"))}
    for name, hands, language in (("hands 2 and 3, language B", "23", "B"), ("hand 1", "1", None)):
        words, pages, lines, line_number = [], [], [], 0
        for number, page in enumerate(read().values()):
            if page.hand not in hands or (language and language_of[page.name] != language):
                continue

            for line in page.lines:
                if not line.kind.startswith("P"):
                    continue

                words += ["".join(w) for w in line.words]
                pages += [number] * len(line.words)
                lines += [line_number] * len(line.words)
                line_number += 1
        glyphs = [merged_glyphs(w) for w in words]
        same = [glyphs[k] for k in permuted_places(glyphs, pages, random.Random(7))] == permuted(glyphs, pages, random.Random(7))
        print(f"  {name}: {len(words)} words on {len(set(pages))} pages; permuted_places gives the text of null_readings.permuted: {same}", flush=True)
        out[name] = {"words": len(words), "readings": readings_share(words), "links": links([reading(w) for w in words], glyphs, pages, lines, rng)}
        out[name]["commonest unread"] = Counter(w for w in words if not parses(w)).most_common(12)
        out[name]["commonest read"] = [(w, n, parses(w)[0][0]) for w, n in Counter(w for w in words if parses(w)).most_common(12)]
    (STORE / "manuscript.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


def summary() -> None:
    rows = rows_of(STORE / "rows.jsonl")
    ref = json.loads((STORE / "manuscript.json").read_text())
    sets = [("Naibbe, cards (S0)", [r for r in rows if r["copying"] == 0.0 and r["name"] != AUTHOR])]
    sets += [(f"Naibbe-C, rule S1, p = {p}", [r for r in rows if r["copying"] == p]) for p in COPYING[1:]]
    sets.append((AUTHOR, [r for r in rows if r["name"] == AUTHOR]))

    print("\nK1 and K1b: the measures of the machines (median over the texts, least .. most)")
    print(f"  letters of the texts outside the 23 letters of the tables and left out: at most {max(r['dropped'] for r in rows):.1%} of a text")
    for title, mine in sets:
        print(f"\n  {title}: {len(mine)} texts")
        for measure in MEASURES:
            values = [r[measure] for r in mine]
            print(f"     {measure:<18}{statistics.median(values):10.3f}   {min(values):10.3f} .. {max(values):<10.3f}")
        often = Counter(f for r in mine for f in r["failed"])
        print("     facts failed in more than half of the texts: " + ", ".join(f"{f} ({n})" for f, n in often.most_common() if n > len(mine) / 2))
        print(f"     glyphs in a word {statistics.median(r['glyphs'] for r in mine):.2f}; neighbours alike, shares: " + ", ".join(f"{k} {statistics.median(r[k + ' share'] for r in mine):.3f}" for k in MEASURES[-4:]))
    for language in "BA":
        mine = ref[language]
        print(f"\n  Voynich {language}: {mine['words']} words")
        for measure in MEASURES:
            print(f"     {measure:<18}{mine[measure]:10.3f}")
        print("     facts failed: " + ", ".join(mine["failed"]))
        print(f"     glyphs in a word {mine['glyphs']:.2f}; neighbours alike, shares: " + ", ".join(f"{k} {mine[k + ' share']:.3f}" for k in MEASURES[-4:]))

    print("\nK2 control: the ciphertexts read back by the tables (median over the texts, least .. most)")
    for title, mine in sets:
        controls = [r["control"] for r in mine]
        print(f"\n  {title}: {len(mine)} texts")
        print("     words with no reading / one / more: " + " / ".join(f"{statistics.median(c['readings'][k] for c in controls):.1%}" for k in ("none", "one", "more")) + f"; whole words {statistics.median(c['readings']['whole word'] for c in controls):.1%}")
        tables_right = [c["tables right"] for c in controls if not math.isnan(c["tables right"])]
        print(f"     read back right: letters {min(c['letters right'] for c in controls):.4f} at least" + (f", tables {min(tables_right):.4f} at least" if tables_right else ", tables not in the author's files"))
        print(f"     neighbouring letters of the plain text share {statistics.median(c['plain letters'] for c in controls):.3f} bits ({min(c['plain letters'] for c in controls):.3f} .. {max(c['plain letters'] for c in controls):.3f})")
        for source, said in (("truth", "letters and tables as written"), ("read", "letters and tables read back"), ("spoiled", "read back after half of the words were replaced by words of Voynich B drawn at random")):
            print(f"     links, {said}:")
            for link in LINKS:
                show_link(link, [c[source][link] for c in controls])

    print("\nK2: the manuscript read by the tables")
    for name in ("hands 2 and 3, language B", "hand 1"):
        mine = ref[name]
        share = mine["readings"]
        print(f"\n  {name}: {mine['words']} words")
        print(f"     words with no reading {share['none']:.1%}, one reading {share['one']:.1%}, more readings {share['more']:.1%}; of the different words {share['kinds none']:.1%} / {share['kinds one']:.1%} / {share['kinds more']:.1%}")
        print(f"     whole words of the tables {share['whole word']:.1%}; letters known {share['letters known']:.1%}, tables known {share['tables known']:.1%}")
        print("     commonest words with no reading: " + ", ".join(f"{w} {n}" for w, n in mine["commonest unread"]))
        print("     commonest words with a reading: " + ", ".join(f"{w} {n} = {letters}" for w, n, letters in mine["commonest read"]))
        for link in LINKS:
            show_link(link, [mine["links"][link]])


def show_link(link: str, found: list[dict]) -> None:
    middle = lambda values: statistics.median(v for v in values if not math.isnan(v)) if any(not math.isnan(v) for v in values) else math.nan
    text = f"        {link:<38}{middle([f['bits'] for f in found]):7.3f} bits on {middle([f['pairs'] for f in found]):6.0f} pairs"
    for null in ("page", "seam kept"):
        above = [f[null][0] for f in found]
        sd = [f[null][1] for f in found]
        text += f";  above {null} {middle(above):+.3f} ({middle(sd):+6.1f} sd"
        text += f", {min(above):+.3f} .. {max(above):+.3f})" if len(found) > 1 else ")"
    print(text)


def rows_of(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.exists() else []


class Deck:
    """
    The author's deck: the cards in the order of his list, shuffled, dealt to the end and then shuffled anew.
    """

    def __init__(self, rng: random.Random) -> None:
        self.rng = rng
        self.cards: list[str] = []

    def draw(self) -> str:
        if not self.cards:
            self.cards = [table for table, count in CARDS.items() for _ in range(count)]
            self.rng.shuffle(self.cards)
            self.cards.reverse()

        return self.cards.pop()


@dataclass
class Token:
    """
    A written word with the piece of the plain text and the tables it came from (one table for a whole word,
    front and back table for a word of two letters; None when not known).
    """

    word: str
    letters: str
    tables: tuple[str, ...] | None

    def roles(self) -> tuple[tuple[str, str], ...]:
        if len(self.tables) == 1:
            return (("unigram", self.tables[0]),)

        return (("prefix", self.tables[0]), ("suffix", self.tables[1]))


@dataclass(frozen=True)
class Reading:
    letters: str | None
    tables: tuple[str, ...] | None


if __name__ == "__main__":
    main()
