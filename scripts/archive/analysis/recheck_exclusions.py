"""
Do four exclusions of cipher classes hold on the manuscript with the glued words cut apart? (4 Oct 2026)

The table "what is excluded as a cipher" of SIFRA.md was measured on the text as written. The glued words are a
habit of spacing and the text can be cut (scripts/unglued.py, careful and loose form). Here the old scripts of
four classes are run again as they are, on the text as written and on both cuts:

order     Letters, words, columns rearranged (docs/FACTS.md E7, E8, E15): transposition.py and grid_order.py.
          E7 has no script (first night, docs/log.md), so it is measured again here: the dependence of two
          words of a line 1 to 4 places apart (mutual information of the TOP commonest words above the same
          words shuffled inside the page, millibits), beginnings qo-, o-, q- before a tall glyph taken off,
          nothing merged. Planted: the same text with the words shuffled inside every line, and six languages
          in lines of LINE words written in order and shuffled inside the lines. Also on the form "rest" (the
          cut-off pieces left out), because a cut makes a pair of neighbours out of one word.
padding   Padding and verbose substitution (A10): slot_info.py and padding.py. The share of nearly certain
          glyphs (8 % in docs/log.md, no script) is measured again here: glyphs that carry under NEARLY_CERTAIN
          bits given the glyph before (the space is a context, not a glyph that is counted), glyphs as
          lines.GLYPHS, nothing merged; next to it the six languages by letters.
keywords  Keywords in abbreviation (core_gain.py over keyword_cipher.py): what the core of a word says about
          the core of the next one. The cipher is written as before (tables from the manuscript as written,
          same seeds) and then cut by the rule of the manuscript (unglued_machines.cut_like_the_manuscript),
          and set against the manuscript cut the same way. Apart: the cipher written with the tables of the
          cut manuscript (not cut afterwards), and the form "rest" of both. Null as before: the same words
          shuffled before writing.
keys      A key by page or sheet that renames endings or cores (H17): group_keys.py, all sections and the
          pages without drawings (ST). Its planted control (eight endings turned by a step) runs on the same
          text, so the power is measured on the cut text too. Also on the form "rest" (as many words as the
          text as written, the cut-off pieces left out), to see what the cut-off pieces do to the matching.

Stores. None of the old scripts run here keeps results between runs (checked: no file store and no cached
reader in them or in the modules they read the manuscript with), so nothing is redirected. grid_order.py scans
the period texts with a Pool of four; the scan does not read the manuscript, so it is done once with WORKERS
workers and given to all three forms. Every output starts with the count of words the old readers see in the
form; a cut form with the count of the written text is an error.

Nothing is merged here beyond what each old script merges itself.

One more form since 5 Oct 2026 (docs/pozorovani/krajni_korpusy.md): "standing", the written text with every
word cut into standing words (the column standing of corpus/tokens.tsv; scripts/corpus.py). The cut to the
end is not measured: it does not tell the manuscript from its shuffled glyphs. The transliteration of the form
is written here once, to unglued/<form>.txt, where the old readers find it. --forms says which forms the old scripts are run on, so that the outputs of
the forms measured before are not made again; line_order.txt and certain_glyphs.txt hold all forms and are
written whole. The keyword cipher keeps its rows: a text is written again only when its row lacks a form, and
then the numbers it had must come out again.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/recheck_exclusions.py [order] [padding] [keywords] [keys] [--forms standing]
Writes data/recheck/<script>_<form>.txt, line_order.txt, certain_glyphs.txt, keyword_cores.txt and .jsonl.
"""

from __future__ import annotations

import re
import sys
import json
import math
import corpus
import random
import metrics
import padding
import unglued
import argparse
import core_gain
import slot_info
import contextlib
import grid_order
import group_keys
import statistics
import transposition
import keyword_cipher
import unglued_machines
from pathlib import Path
from lines import GLYPHS
from typing import Iterator
from label_pages import read
from lm_gain import read_text
from collections import Counter
from q_marker import read_lines
from multiprocessing import Pool
from markov_match import load_corpora

OUT = Path("recheck")
SOURCE = Path("ZL3b-n.txt")
WRITTEN = "written"
CUTS = ("careful", "loose")
ENDS = ("standing",)
FORMS = (WRITTEN, *CUTS, *ENDS)
REST = "rest"
WORKERS = 2
HANDS = ("1", "2", "3")
DISTANCES = (1, 2, 3, 4)
TOP = 200
LINE = 10
PAGE_LINES = 25
SHUFFLES = 10
SIZE = 23_000
NEARLY_CERTAIN = 0.5
SHOWN_PAIRS = 50
BEGINNING = re.compile(r"^(qo|o|q)(?=[ktpf]|c[ktpf]h)")
LANGUAGES = ("Latin", "German", "Old Czech", "Czech", "Italian", "Spanish")
CIPHER = "two+last"
AS_MADE = "as made"

Page = list[list[str]]


def main() -> None:
    parts = {"order": order, "padding": padded, "keywords": keywords, "keys": keys}
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("parts", nargs="*", help=f"which classes to measure, of {' '.join(parts)} (default all)")
    parser.add_argument("--forms", nargs="+", default=list(FORMS), choices=FORMS, help="the forms the old scripts are run on (default all)")
    asked = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    write_forms()
    for name in asked.parts or list(parts):
        parts[name](tuple(asked.forms))


def write_forms() -> None:
    """
    The transliteration with every word cut as the columns standing and pieces of the corpus cut it, written
    where unglued.read_as_manuscript looks for a form; an unreadable word stays as it is.
    """
    for form in ENDS:
        path = unglued.path_of(form)
        if path.exists():
            continue

        rows = iter(corpus.tokens())
        out = []
        for locus in unglued.read_source():
            if not isinstance(locus, unglued.Locus):
                out.append(locus)
                continue

            body, expected = [], []
            for word, space in zip(locus.words, locus.spaces + [""]):
                token = next(rows)
                if token.written != word:
                    raise ValueError(f"{locus.tag}: the corpus has {token.written} where the transliteration has {word}")

                parts = getattr(token, form).split()
                expected += parts
                body.append(".".join(parts) + space)
            text = "".join(body)
            if unglued.tokenize(text) != expected:
                raise ValueError(f"{locus.tag}: the stored words do not read back")

            out.append(locus.tag + locus.marks + text + locus.close)
        path.write_text("\n".join(out) + "\n", encoding="latin-1")
        print(f"{path} written", file=sys.stderr, flush=True)


def order(forms: tuple[str, ...]) -> None:
    grid_order.Pool = PeriodTextsScannedOnce
    for form in forms:
        run_old_script(transposition, form)
        run_old_script(grid_order, form)

    with (OUT / "line_order.txt").open("w") as out, contextlib.redirect_stdout(out):
        line_order()


def padded(forms: tuple[str, ...]) -> None:
    for form in forms:
        run_old_script(slot_info, form)
        run_old_script(padding, form)

    with (OUT / "certain_glyphs.txt").open("w") as out, contextlib.redirect_stdout(out):
        certain_glyphs()


def keys(forms: tuple[str, ...]) -> None:
    for form in (*forms, REST) if WRITTEN in forms else forms:
        run_old_script(group_keys, form)
        run_old_script(group_keys, form, arguments=("ST",))


def run_old_script(module, form: str, arguments: tuple[str, ...] = ()) -> None:
    """
    The main of an old script with the manuscript read in the form, its print stored in recheck/.
    """
    path = OUT / ("_".join([module.__name__, *arguments, form]) + ".txt")
    print(f"{path} ...", file=sys.stderr, flush=True)
    written = words_seen()
    argv = sys.argv
    sys.argv = [module.__name__, *arguments]
    try:
        with path.open("w") as out, contextlib.redirect_stdout(out), unglued.read_as_manuscript(form):
            print(words_read(form, written) + "\n", flush=True)
            module.main()
    finally:
        sys.argv = argv


def words_read(form: str, written: dict[str, int]) -> str:
    """
    The words the old readers see now, as a line for the head of an output; a cut form that reads as many
    words as the written text was not read.
    """
    seen = words_seen()
    if form != WRITTEN and seen == written:
        raise ValueError(f"form {form} reads the same counts of words as the text as written: {seen}")

    told = ", ".join(f"{key} {value} (written {written[key]})" for key, value in seen.items())
    return f"form {form}; words read: {told}"


def words_seen() -> dict[str, int]:
    seen = Counter()
    for line in read_lines(SOURCE):
        if line.locus_type == "P" and line.language in ("A", "B"):
            seen[f"paragraphs {line.language}"] += len(line.words)
    for page in read().values():
        if page.hand in HANDS:
            seen[f"hand {page.hand}"] += sum(len(line.words) for line in page.lines if line.kind.startswith("P"))
    return dict(sorted(seen.items()))


def line_order() -> None:
    print("E7 again: dependence of two words of a line by their distance (millibits above the words shuffled inside the page)")
    print(f"  {'':<44}" + "".join(f"{d:>7}" for d in DISTANCES) + "   d2/d1   words")
    rng = random.Random(7)
    for language in ("A", "B"):
        for form in (*FORMS, REST):
            pages = manuscript_pages(language, form)
            told_curve(f"Voynich {language}, {form}", pages)
            told_curve(f"Voynich {language}, {form}, shuffled inside the lines", shuffled_inside_lines(pages, rng))

    corpora = load_corpora()
    for language in LANGUAGES:
        words = corpora[language][:SIZE]
        lines = [words[i : i + LINE] for i in range(0, len(words) - LINE + 1, LINE)]
        pages = [lines[i : i + PAGE_LINES] for i in range(0, len(lines), PAGE_LINES)]
        told_curve(language, pages)
        told_curve(f"{language}, shuffled inside the lines", shuffled_inside_lines(pages, rng))


def manuscript_pages(language: str, form: str) -> list[Page]:
    pages: dict[str, Page] = {}
    with unglued.read_as_manuscript(form):
        for line in read_lines(SOURCE):
            if line.locus_type == "P" and line.language == language:
                pages.setdefault(line.page, []).append([BEGINNING.sub("", w) for w in line.words])
    return list(pages.values())


def shuffled_inside_lines(pages: list[Page], rng: random.Random) -> list[Page]:
    return [[rng.sample(line, len(line)) for line in page] for page in pages]


def told_curve(label: str, pages: list[Page]) -> None:
    curve = [dependence_inside_line(pages, distance) for distance in DISTANCES]
    words = sum(len(line) for page in pages for line in page)
    print(f"  {label:<44}" + "".join(f"{v:>7.0f}" for v in curve) + f"{curve[1] / curve[0]:>8.2f}{words:>8}", flush=True)


def dependence_inside_line(pages: list[Page], distance: int) -> float:
    vocabulary = {w for w, _ in Counter(w for page in pages for line in page for w in line).most_common(TOP)}
    real = transposition.mutual_information(pairs_inside_line(pages, distance, vocabulary))
    rng = random.Random(408)
    null = []
    for _ in range(SHUFFLES):
        mixed = [transposition.shuffle_page(page, rng) for page in pages]
        null.append(transposition.mutual_information(pairs_inside_line(mixed, distance, vocabulary)))
    return 1000 * (real - statistics.fmean(null))


def pairs_inside_line(pages: list[Page], distance: int, vocabulary: set[str]) -> list[tuple[str, str]]:
    def label(word: str) -> str:
        return word if word in vocabulary else "<other>"

    return [(label(a), label(b)) for page in pages for line in page for a, b in zip(line, line[distance:])]


def certain_glyphs() -> None:
    print(f"glyphs that carry under {NEARLY_CERTAIN} bits given the glyph before (the space is a context only); bits a glyph, space counted")
    for form in FORMS:
        with unglued.read_as_manuscript(form):
            words = [w for line in read_lines(SOURCE) if line.locus_type == "P" and line.language == "B" for w in line.words if "?" not in w]
        told_certain(f"Voynich B, {form}", [GLYPHS.findall(w) for w in words])
        told_certain(f"Voynich B, {form}, plain EVA letters", [list(w) for w in words])

    corpora = load_corpora()
    for language in LANGUAGES:
        told_certain(language, [list(w) for w in corpora[language][:SIZE]])


def told_certain(label: str, words: list[list[str]]) -> None:
    stream = [" "]
    for word in words:
        stream += word + [" "]
    pairs = Counter(zip(stream, stream[1:]))
    before = Counter(stream[:-1])
    bits = {pair: -math.log2(n / before[pair[0]]) for pair, n in pairs.items()}
    glyphs = sum(n for (_, b), n in pairs.items() if b != " ")
    certain = {pair: n for pair, n in pairs.items() if pair[1] != " " and bits[pair] < NEARLY_CERTAIN}
    mean = sum(bits[pair] * n for pair, n in pairs.items()) / sum(pairs.values())
    shown = ", ".join(f"{a.strip() or '_'}>{b} {2 ** -bits[a, b]:.0%}" for (a, b), n in sorted(certain.items(), key=lambda item: -item[1]) if n >= SHOWN_PAIRS)
    print(f"  {label:<40}{sum(certain.values()) / glyphs:>7.1%}   {mean:.2f} bits   {len(words)} words   {shown}", flush=True)


def keywords(forms: tuple[str, ...]) -> None:
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    store = OUT / "keyword_cores.jsonl"
    kept = {(row["name"], row["mend"], row["order"], row["tables"]): row for row in map(json.loads, store.read_text().splitlines())} if store.exists() else {}
    jobs = [(name, mend, order, tables) for name in sorted(groups.values()) for mend in core_gain.MENDS for order in core_gain.ORDERS for tables in FORMS]
    jobs = [job for job in jobs if job not in kept or (job[3] == WRITTEN and any(form not in kept[job] for form in (*CUTS, *ENDS)))]
    print(f"{OUT / 'keyword_cores.txt'} ... {len(jobs)} texts to write, {len(kept)} rows kept", file=sys.stderr, flush=True)
    with Pool(WORKERS) as pool:
        for done, row in enumerate(pool.imap_unordered(keyword_row, jobs), 1):
            if done % 50 == 0:
                print(f"  {done} of {len(jobs)}", file=sys.stderr, flush=True)
            if not row:
                continue

            key = (row["name"], row["mend"], row["order"], row["tables"])
            moved = [name for name, value in kept.get(key, {}).items() if row[name] != value]
            if moved:
                raise ValueError(f"{key}: written again, the stored numbers do not come out: {moved}")
            kept[key] = row

    rows = list(kept.values())
    store.write_text("".join(json.dumps(row) + "\n" for row in sorted(rows, key=lambda r: (r["name"], r["mend"], r["order"], r["tables"]))))
    with (OUT / "keyword_cores.txt").open("w") as out, contextlib.redirect_stdout(out):
        told_keywords(rows)


def keyword_row(job: tuple[str, str, str, str]) -> dict | None:
    """
    One text written with the keyword abbreviation (tables from the manuscript in the form `tables`), the gain
    of the next core as made, and for the cipher of the written tables also cut the way the manuscript is.
    """
    name, mend, order, tables = job
    keyword_cipher.read_text = core_gain.mixed if order == "shuffled" else read_text
    with unglued.read_as_manuscript(tables):
        text = keyword_cipher.write((name, CIPHER, mend))
    if text is None:
        return None

    row = {"name": name, "mend": mend, "order": order, "tables": tables, AS_MADE: core_gain.gain(core_gain.cores(text))}
    if tables != WRITTEN:
        return row

    for form in CUTS:
        cut, share = unglued_machines.cut_like_the_manuscript(text, form)
        row[form] = core_gain.gain(core_gain.cores(cut))
        row[f"{form} cut"] = share

    for form in ENDS:
        cut = metrics.cut_text(text, form)
        row[form] = core_gain.gain(core_gain.cores(cut))
        row[f"{form} cut"] = 1 - sum(len(line) for p in text for line in p) / sum(len(line) for p in cut for line in p)

    row[REST] = core_gain.gain(core_gain.cores(pieces_left_out(text)))
    return row


def pieces_left_out(text: list) -> list:
    """
    The form "rest" of a cipher text: cut carefully with the pieces of the manuscript, the longest part kept.
    """
    cutter = unglued.Cutter([line for p in text for line in p], pieces=unglued.manuscript_cutter().pieces)
    return [[[unglued.cut_by(cutter, REST, w)[0] for w in line] for line in p] for p in text]


def told_keywords(rows: list[dict]) -> None:
    print("gain of the next core (bits): what the core of a word says about the core of the next word\n")
    manuscript = {form: manuscript_gains(form) for form in (*FORMS, REST)}
    for form, gains in manuscript.items():
        print(f"  manuscript, {form:<8}" + "   ".join(f"{key} {value:.3f}" for key, value in gains.items()))

    views = (
        ("cipher as made (tables of the written text)", WRITTEN, AS_MADE, WRITTEN),
        ("cipher cut carefully", WRITTEN, "careful", "careful"),
        ("cipher cut loosely", WRITTEN, "loose", "loose"),
        ("cipher cut carefully, pieces left out", WRITTEN, REST, REST),
        ("cipher written with the tables of the careful cut", "careful", AS_MADE, "careful"),
        ("cipher written with the tables of the loose cut", "loose", AS_MADE, "loose"),
        ("cipher cut into standing words", WRITTEN, "standing", "standing"),
        ("cipher written with the tables of the text cut into standing words", "standing", AS_MADE, "standing"),
    )
    for mend in core_gain.MENDS:
        print(f"\n  {mend}")
        for label, tables, key, against in views:
            highest = max(manuscript[against].values())
            print(f"    {label}; against the manuscript {against} (B {manuscript[against]['B']:.3f}, highest of A, B and the hands {highest:.3f})")
            for order in core_gain.ORDERS:
                mine = [r for r in rows if r["mend"] == mend and r["order"] == order and r["tables"] == tables]
                values = sorted(r[key] for r in mine)
                cut = f"   words cut, median {statistics.median(r[f'{key} cut'] for r in mine):.0%}" if f"{key} cut" in mine[0] else ""
                print(f"      {order:<9}{len(values)} texts   lowest {values[0]:.3f}   5 % {values[len(values) // 20]:.3f}   median {statistics.median(values):.3f}   highest {values[-1]:.3f}   at most B in {sum(v <= manuscript[against]['B'] for v in values)}   at most the highest in {sum(v <= highest for v in values)}{cut}")
            low = sorted((r[key], r["name"]) for r in rows if r["mend"] == mend and r["order"] == "real" and r["tables"] == tables)[:5]
            print("      lowest with the real order: " + "; ".join(f"{name[:28]} {value:.3f}" for value, name in low))


def manuscript_gains(form: str) -> dict[str, float]:
    gains = {}
    for language in "AB":
        gains[language] = core_gain.gain(core_gain.cores(unglued.paragraphs(language, form)))
    with unglued.read_as_manuscript(form):
        pages = list(read().values())
    for hand in HANDS:
        lines = [[core_gain.core(w) for w in line.words] for page in pages if page.hand == hand for line in page.lines if line.kind.startswith("P")]
        gains[f"hand {hand}"] = core_gain.gain(lines)
    return gains


class PeriodTextsScannedOnce:
    """
    Stands in for multiprocessing.Pool inside grid_order: the control on the period texts does not read the
    manuscript, so it is scanned once, with WORKERS workers, and the same rows are given for every form.
    """

    scanned: list | None = None

    def __init__(self, workers: int) -> None:
        self.asked = workers

    def __enter__(self) -> PeriodTextsScannedOnce:
        return self

    def __exit__(self, *error) -> None:
        return None

    def imap_unordered(self, function, jobs) -> Iterator:
        if PeriodTextsScannedOnce.scanned is None:
            with Pool(WORKERS) as pool:
                PeriodTextsScannedOnce.scanned = pool.map(function, list(jobs))
        return iter(PeriodTextsScannedOnce.scanned)


if __name__ == "__main__":
    main()
