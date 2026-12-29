"""
The numbers of STRANGE.md, SCRIBES.md and PROPERTIES.md that depend on the reading of signs, counted again in
today's wheel alphabet (RemoteFox, 28 Dec 2026: "tohle cely doprdele a cisla prepocitat pls"; the recount of
23 Oct read ch = e e and sh as a bench, which no longer holds since 1 / 7 / 9 Nov).

Question  what the measures of the recount of 23 Oct (scripts/archive/analysis/canon_recount.py) give in today's
          canon: ch and sh signs of the wheel, a gallows in a bench (ckh, cth, cph, cfh) one sign off the wheel,
          k and t two letters, family a one sign, g = m, bare h = e, b = in, u = an, j = d.
Measure   the measure functions of canon_recount.py, imported, not rewritten (book_measures, hand_measures,
          order_measures; through them forward / facts / machines_grille / seam_rule / ending_typology /
          seam_languages / order_beyond_seam / repeats), and drawing_restart.placed. One function taken over:
          canon_recount calls seam_table_canon.split, which moved verbatim to box.language.seam_table.split
          (fc75a42d); it is pointed there. The measures name glyphs as on 23 Oct (gallows k t p f, -n an a-family
          unit with n or a bare n, -am the unit am, word start y / s / d): in today's reading a bench (cth ...),
          ch and sh are signs of their own, so a word on sh does not start with s and a bench is not a k or t.
Text      only box.sources (the door of the data), ZL and IT (Takahashi) separately: the range ZL / IT is the
          spread of the transcription, no longer of fixed readings of the bench. RemoteFox's own page readings
          are not taken: the layers of the corpus (letters, careful) are learned on the text and box.sources
          refuses them on his pages, and the control must be the text of 23 Oct, which was ZL. Every word read
          in its first (canonical) reading: under today's canon each unit has one. The same selection as 23 Oct:
          paragraph text by language or hand with the layers of metrics.LAYERS, the first 3358 words of the
          clean herbal A / B, hands 1 to 3 respaced (order_beyond_seam.respace) over their paragraph lines of at
          least two words without an unreadable word, the lines cut into the pieces between drawings by
          word.part.
Control   the same code under the profile BENCH_BEFORE_7NOV on ZL (its first reading is the column "canon tee s"
          of 23 Oct: the bench in order tee, sh as the bench with s, ch = e e) against the stored output
          results/2026-10-23_canon_recount/canon_recount_run.txt, every number of that column, printed side by
          side with the deviation; a number that does not agree to its printed precision is marked !!. In section
          7 the control column is the text of the old reader itself (drawing_restart.read_lines, which parses the
          raw transcription its own way; used for this column only), the column "sources ZL 7nov" beside it the
          box.sources text under the same reading: the gap between them is the text, not the reading.
Null      each measure's own, as on 23 Oct. Comparisons with languages and machines are not counted here.

Run from data/: PYTHONPATH=../scripts timeout -s KILL 900 ~/voynich_venv/bin/python3 results/2026-12-28_reading_recount/reading_recount.py > results/2026-12-28_reading_recount/reading_recount_run.txt
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[3] / "scripts"
for folder in ("archive", "archive/analysis", "analysis/sev", "figures"):
    sys.path.append(str(SCRIPTS / folder))

import corpus
import metrics
import canon_recount
import drawing_restart
import seam_table_canon
import order_beyond_seam
from box import sources
from box.language.seam_table import split
from box.sources.alphabet import CANON
from box.sources.alphabet import Alphabet
from box.sources.alphabet import BENCH_BEFORE_7NOV

seam_table_canon.split = split

STORED = Path("results/2026-10-23_canon_recount/canon_recount_run.txt")
STORED_COLUMN = 1
CONTROL = "control ZL 7nov"
COLUMNS = {CONTROL: ("zl", BENCH_BEFORE_7NOV), "today ZL": ("zl", CANON), "today IT": ("it", CANON)}
HERBAL_WORDS = canon_recount.HERBAL_WORDS
PLACES = ("first of a line", "first behind a drawing", "inside broken lines", "inside")


def main() -> None:
    print(sources.banner(sources.pages("zl", language="B")))
    print(sources.banner(sources.pages("it", language="B")))
    print(__doc__.split("Run from")[0])
    stored = stored_column()
    tables: list[tuple[str, dict[str, dict]]] = []

    def show(label: str, rows: dict[str, dict]) -> None:
        tables.append((label, rows))
        print(f"\n  {label}")
        print(f"    {'':<44}{'23 Oct':>15}" + "".join(f"{column:>17}" for column in rows))
        for name in dict.fromkeys(name for row in rows.values() for name in row):
            old = stored.get((label, base(name)), "")
            mine = rows[CONTROL].get(name, "")
            mark = "" if agrees(old, mine) else "  !!"
            print(f"    {name:<44}{old:>15}" + "".join(f"{canon_recount.shown(rows[column].get(name, '')):>17}" for column in rows) + mark)

    print("== 1. The book, as written: languages A and B")
    for language in ("B", "A"):
        show(f"written {language}", {column: canon_recount.book_measures(paragraphs(reading, alphabet, "written", language=language), True) for column, (reading, alphabet) in COLUMNS.items()})

    print("\n== 2. Hands as written (hands 4 and 5 have little paragraph text)")
    for hand in "12345":
        show(f"written hand {hand}", {column: hand_measures(paragraphs(reading, alphabet, "written", hands=hand)) for column, (reading, alphabet) in COLUMNS.items()})

    print("\n== 3. Cut carefully (the split words)")
    show("careful B", {column: canon_recount.book_measures(paragraphs(reading, alphabet, "careful", language="B"), True) for column, (reading, alphabet) in COLUMNS.items()})
    for hand in "123":
        show(f"careful hand {hand}", {column: {"seam (bits)": canon_recount.seam_bits(lines_of(paragraphs(reading, alphabet, "careful", hands=hand)))} for column, (reading, alphabet) in COLUMNS.items()})

    print(f"\n== 4. Herbal A against herbal B, clean text, the first {HERBAL_WORDS} words")
    for language in "AB":
        rows = {}
        for column, (reading, alphabet) in COLUMNS.items():
            text = herbal(reading, alphabet, language)
            rows[column] = {"seam (bits)": canon_recount.seam_bits(lines_of(text)), "word length": mean_length(text)}
        show(f"clean herbal {language}", rows)

    print("\n== 5. Order above the seam and repeated runs, hands 1 to 3, spaces made regular")
    for hand in "123":
        texts = {column: respaced(reading, alphabet, hand) for column, (reading, alphabet) in COLUMNS.items()}
        show(f"hand {hand}", {column: canon_recount.order_measures(text) for column, text in texts.items()})
        show(f"hand {hand}, first and last word of the line dropped", {column: canon_recount.order_measures([[line[1:-1] for line in page if len(line) >= 4] for page in text]) for column, text in texts.items()})

    print("\n== 7. Words beginning with d, y or s by place in the line, behind a drawing too")
    pieces = {CONTROL: old_drawing_lines(BENCH_BEFORE_7NOV), "sources ZL 7nov": drawing_lines("zl", BENCH_BEFORE_7NOV)}
    pieces.update({column: drawing_lines(reading, alphabet) for column, (reading, alphabet) in COLUMNS.items() if column != CONTROL})
    for label, wanted in (("all hands", "12345-"), ("hand 1", "1"), ("hand 2", "2"), ("hand 3", "3")):
        rows = {}
        for column, lines in pieces.items():
            mine = [line for line in lines if line[0] in wanted]
            places = drawing_restart.placed(mine)
            places["inside broken lines"] = drawing_restart.placed([line for line in mine if len(line[2]) > 1])["inside"]
            rows[column] = {f"words {place}": len(places[place]) for place in PLACES}
            rows[column].update({place: sum(w[0] in ("d", "y", "s") for w in places[place]) / len(places[place]) for place in PLACES})
        show(label, rows)

    deviations = [(label, name) for label, rows in tables for name in rows[CONTROL] if not agrees(stored.get((label, base(name)), ""), rows[CONTROL][name])]
    print(f"\n== Control: {sum(len(rows[CONTROL]) for _, rows in tables)} numbers of the column {CONTROL}, {len(deviations)} outside the printed precision of 23 Oct")
    for label, name in deviations:
        print(f"  !! {label}: {name}")


def read(word: sources.Word) -> tuple[str, ...]:
    """The word in its first reading: the first reading of every unit."""
    return tuple(letter for unit in word.units for letter in unit[0])


def paragraphs(reading: str, alphabet: Alphabet, stack: str, **filters) -> list:
    """The paragraphs of the text as canon_recount took them from metrics.sample_text, each word in its first reading."""
    text = sources.pages(reading, alphabet=alphabet, layers=metrics.LAYERS[stack], **filters)
    return [[[read(w) for w in line] for line in paragraph] for page in text for paragraph in page.paragraphs]


def hand_measures(text: list) -> dict:
    """canon_recount.hand_measures; a hand with fewer words than one window (IT hand 4: 489) has only its count."""
    count = sum(len(line) for line in lines_of(text))
    if count < canon_recount.WINDOW:
        return {"words": count}
    return canon_recount.hand_measures(text, True)


def herbal(reading: str, alphabet: Alphabet, language: str) -> list:
    out, count = [], 0
    for paragraph in paragraphs(reading, alphabet, "clean", language=language, pictures="H"):
        if count >= HERBAL_WORDS:
            break
        out.append(paragraph)
        count += sum(map(len, paragraph))
    return out


def lines_of(text: list) -> list:
    return [line for paragraph in text for line in paragraph]


def mean_length(text: list) -> float:
    words = [w for line in lines_of(text) for w in line]
    return sum(map(len, words)) / len(words)


def respaced(reading: str, alphabet: Alphabet, hand: str) -> list:
    """
    order_beyond_seam.voynich and respace over box.sources: the paragraph lines of the hand by page, words with an
    unreadable glyph dropped, lines of at least two words; the spaces made regular on the EVA glyphs, then each
    word read in the alphabet.
    """
    pages = []
    for page in sources.pages(reading, hands=hand, alphabet=alphabet, layers=("unreadable",)):
        lines = [[tuple(order_beyond_seam.GLYPHS.findall(w.written)) for w in line] for line in page.lines()]
        lines = [line for line in lines if len(line) >= 2]
        if lines:
            pages.append(lines)
    return [[[read_eva("".join(w), alphabet) for w in line] for line in page] for page in order_beyond_seam.respace(pages)]


def read_eva(written: str, alphabet: Alphabet) -> tuple[str, ...]:
    return tuple(letter for unit in alphabet.units(written) for letter in unit[0])


def drawing_lines(reading: str, alphabet: Alphabet) -> list:
    """
    drawing_restart.read_lines over box.sources: (hand, opens a paragraph, pieces between drawings) per line, words
    in their first reading; as there only the loci of type P0 and P1 (its pattern P\\d*, not Pb Pc Pr Pt).
    """
    out = []
    for page in sources.pages(reading, alphabet=alphabet):
        for paragraph in page.paragraphs:
            for k, line in enumerate(paragraph):
                if not re.fullmatch(r"P\d*", line[0].locus_type):
                    continue
                pieces: dict[int, list] = {}
                for w in line:
                    if w.written.strip("?*"):
                        pieces.setdefault(w.part, []).append(read(w) or ("?",))
                out.append((page.hand, k == 0, list(pieces.values())))
    return out


def old_drawing_lines(alphabet: Alphabet) -> list:
    """
    The control of section 7 only: the lines exactly as canon_recount took them (drawing_restart.read_lines over the
    raw transcription, the hands and the openings from corpus.tokens), each word read in the alphabet. That reader
    parses ZL its own way (it keeps ZL alternatives as a:b, drops ? and the words of ligatures in braces), so its
    text differs from box.sources on 947 lines; the column beside it gives box.sources under the same reading.
    """
    tokens = list(corpus.tokens())
    hand_of = {token.page: token.hand for token in tokens}
    lines = drawing_restart.read_lines({(token.page, token.locus) for token in tokens if token.opens})
    return [(hand_of.get(page, "-"), opens, [[read_eva(w, alphabet) for w in piece] for piece in pieces]) for page, opens, pieces in lines]


def stored_column() -> dict[tuple[str, str], str]:
    """The column canon tee s of the run of 23 Oct, by table and measure (a count in brackets left out of the name)."""
    out, label = {}, None
    for raw in STORED.read_text(encoding="utf-8").splitlines():
        if re.fullmatch(r"  \S.*", raw):
            label = raw.strip()
            continue
        if label and raw.startswith("    ") and len(raw) > 48 and raw[4:48].strip():
            cells = raw[48:]
            value = cells[STORED_COLUMN * 15 : (STORED_COLUMN + 1) * 15].strip()
            out[label, base(raw[4:48].strip())] = value
    return out


def base(name: str) -> str:
    return re.sub(r" \(\d+\)$", "", name)


def agrees(old: str, mine) -> bool:
    if old == "" or isinstance(mine, str):
        return old == "" or old == mine[:14]
    try:
        value = float(old)
    except ValueError:
        return False
    if value != value:
        return mine != mine
    return canon_recount.shown(mine) == old or abs(mine - value) <= 0.5 * 10 ** decimals_place(old)


def decimals_place(old: str) -> int:
    """The place of the last printed digit of a number shown with 4 significant digits (0.001234 -> -6)."""
    mantissa = old.lstrip("-")
    if "." not in mantissa:
        return 0
    return -len(mantissa.split(".")[1])


if __name__ == "__main__":
    main()
