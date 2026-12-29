"""
What follows what in the text of one scribe, laid beside the wheel of f57v (RemoteFox, 8 Oct 2026, hypothesis 7
of remotefox_analyza_kola.md: "run the output of the same scribe and make the statistics of the transitions,
then try to find them in the wheels, whether I see something there once I see all the starts of the word, all
the roots, all the endings")

A sheet to look at, not a test: tables and pictures of the transitions of hands 1, 2, 3 and 5 (the wheel of
f57v is by hand 1, the leaf f66r by hand 5), and the same tables with their axes in the order of the wheel.

Text      The text of paragraphs of one hand, pages f57v and f66r left out, the first line of every paragraph
          left out (it has p and f where the other lines have k and t). Two forms of the corpus
          (metrics.STACKS): "written" and "standing" (noise and the letters before the lines taken off, the
          glued words cut into standing words).
Tables    Inside the word: start -> core, core -> ending, start -> ending (word_parts.parts), glyph -> next
          glyph, first glyph -> last glyph of the same word (words of two glyphs and more). Between words of
          one line: ending -> start of the next word, last glyph -> first glyph of the next word (the seam).
          The same two over the end of the line: last word of a line -> first word of the next line of the
          paragraph.
Measure   For a cell: how many times it was seen over what the product of the shares of its row and column
          gives. A cell seen and expected fewer than FLOOR times is not shown. For a table: the bits its row
          and column share, above the same table with its columns dealt anew SHUFFLES times.
Order     Rows and columns of the pictures stand along the first axis of the correspondence analysis of the
          table, so rows that go with the same columns stand together. Cores: the SHOWN_CORES commonest.
          The tables over the end of the line keep the order of the tables inside the line.
Wheel     The glyph tables once more with the axes in the order of the row of seventeen (ring 2) and of
          ring 4, one row and column for every place of the ring. A sign that stands on several places has
          several rows; a place whose sign the hand does not write (fewer than USED times, or noise of the corpus), a numbered sign
          or a word of ring 4 is an empty band. The glyphs that are not on the ring follow behind a gap.
Diagonal  One number: of the surplus between the signs of the ring (for every pair seen more often than
          expected its count times log2 of seen over expected, which is what the pair adds to the bits of
          the table), the share that lies on the best shifted diagonal (the second sign a fixed number of places after
          the first, round the ring), and the share within one place of the main diagonal. Null: the signs
          the hand writes dealt anew among their places on the ring, ORDERS times; the share of such orders
          with as much on their best diagonal. The text is not touched, so the null holds everything the
          text does; it asks only whether the order of the ring matters. The search over rules and turns is
          wheel_rotation_search.py, not this.
Planted   The seam table of hand 1 with a rule written into it: a share of the pairs whose first sign is on
          the ring is moved to the sign PLANTED_STEP places further on (in equal parts from every place of a
          sign that stands on several). The number must name the step and be rare among the dealt orders.
Marks     The pairs of marks of rings 1 and 3 (MARK_PAIRS; the triple d o l as d o and o l): where each lies
          in the glyph tables, in both directions, and its rank among the cells of the table by
          (seen - expected) / sqrt(expected). The pair `l m` was `l g` till 9 Oct 2026 (f57v_reading.READ).
Signs    Where the signs of the row and of ring 4 stand in the words of the hand (alone, first, inside,
          last), and the words of the wheel cut into start, core and ending with how often hand 1 writes each.
Merged    Nothing; k and t, ch and sh stay apart. In the tables in the order of the wheel f and p are one
          sign (the ninth place of the row has f twice and p twice).
Known     The seam (docs/FACTS.md D1, D15), the three shapes of the cores in k (D2), the bare cores in ch
          (D3), the weak seam of hand 1 (H11), the seam broken at the end of the line (E1), and the bits the
          parts share (D19) are known; the tables are not findings.
Pictures  ../images/spojeni/: casti_*, uvnitr_*, glyfy_*, mezi_*, radek_*, kolo_*, dvojice_*, role_*,
          souhrn_vazeb.png, kolo_slova_po_castech.png.

Run from data/ (one process, about two minutes on the Raspberry Pi 5):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg --with matplotlib python ../scripts/figures/scribe_transitions.py > scribe_transitions_run.txt
"""

from __future__ import annotations

import corpus
import metrics
import matplotlib
import numpy as np
import f57v_drawing
import matplotlib.pyplot as plt
from pathlib import Path
from word_parts import parts
from dataclasses import field
from collections import Counter
from f57v_reading import CENTRE
from f57v_reading import joined
from dataclasses import dataclass
from figures.f66r_signs import tokens
from matplotlib.patches import Rectangle
from figures import f57v_turntable as wheel
from matplotlib.colors import LinearSegmentedColormap

HANDS = ("1", "2", "3", "5")
FORMS = ("written", "standing")
FORM_NAMES = {"written": "jak je psán", "standing": "samostatná slova"}
FORM_TAGS = {"written": "psan", "standing": "rez"}
LEFT_OUT = frozenset({"f57v", "f66r"})
FOLDER = Path("../images/spojeni")
NONE = "∅"
FLOOR = 5
MARGIN = 10
SHOWN_CORES = 24
LISTED_CORES = 40
STRONGEST = 6
SHUFFLES = 20
USED = 20
ORDERS = 2000
OUTSIDE = 14
SHARES = (0.05, 0.1, 0.2, 0.35, 0.5)
PLANTED_STEP = 4
ROW_PLACES = 17
LIMIT = 3.0
MARK_PAIRS = (("o", "d"), ("l", "o"), ("s", "y"), ("l", "m"), ("f", "o"), ("a", "r"), ("v", "r"), ("o", "k"), ("l", "y"), ("y", "f"), ("d", "o"), ("o", "l"))
PARTS = ("prefix_core", "core_ending", "prefix_ending")
GLYPHS = ("inside", "edges")
BETWEEN = ("ending_prefix", "seam")
OVER_LINE = ("line_ending_prefix", "line_seam")
ON_WHEEL = ("seam", "inside", "edges", "line_seam")
ROLES = ("samo jako slovo", "první ve slově", "uvnitř slova", "poslední ve slově")

WIDTH = 10.0
LEFT = 1.3
RIGHT = 0.3
CELL = 0.36
HEAD = 1.0
TITLE = 0.55
FOOT = 1.15
DPI = 150
SURFACE = "#fcfcfb"
INK = "#0b0b0b"
SECOND = "#52514e"
MUTED = "#898781"
BAND = "#e6e4dd"
BLUE = "#2a78d6"
ORANGE = "#eb6834"
MONO = "DejaVu Sans Mono"
SCALE = LinearSegmentedColormap.from_list("less and more", ["#0d366b", "#1c5cab", "#3987e5", "#86b6ef", "#cde2fb", "#f0efec", "#f9d3cf", "#f2a29c", "#e34948", "#b02a2a", "#741515"])
AMOUNT = LinearSegmentedColormap.from_list("amount", ["#f0efec", "#cde2fb", "#86b6ef", "#3987e5", "#1c5cab", "#0d366b"])

Word = tuple[str, ...]
Text = list[list[list[Word]]]


def main() -> None:
    matplotlib.use("Agg")
    plt.rcParams["font.family"] = "DejaVu Sans"
    SCALE.set_bad((0, 0, 0, 0))
    FOLDER.mkdir(parents=True, exist_ok=True)
    dealer = np.random.default_rng(0)
    rings = wheel_orders()
    samples = [sample_of(hand, form, dealer) for hand in HANDS for form in FORMS]

    print("# Přechody v textu jednoho písaře a kolo f57v\n")
    print(f"Podklad k dívání k hypotéze 7 RemoteFox. Text odstavců po rukách, bez stránek f57v a f66r a bez prvního řádku každého odstavce. Prázdná část slova je `{NONE}`. Nic se neslučuje (`k` a `t`, `ch` a `sh` zůstávají zvlášť); jen v tabulkách v pořadí kola jsou `f` a `p` jeden znak.\n")
    show_sizes(samples)
    show_shared_bits(samples)
    for hand in HANDS:
        show_parts([sample for sample in samples if sample.hand == hand])
    for sample in samples:
        show_transitions(sample)

    show_wheel(rings, samples)
    show_diagonals(samples, rings, dealer)
    show_planted(samples[0], rings, dealer)
    show_mark_pairs(samples)
    show_signs_in_words(samples, rings)
    show_wheel_words(samples[0])


def sample_of(hand: str, form: str, dealer: np.random.Generator) -> Sample:
    text = text_of(hand, form)
    counts = counted(text)
    tables = {key: Table(counts[key]) for key in TABLES}
    return Sample(
        hand=hand,
        form=form,
        paragraphs=len(text),
        lines=sum(len(paragraph) for paragraph in text),
        words=Counter("".join(word) for paragraph in text for line in paragraph for word in line),
        tables=tables,
        on_wheel={key: Table(as_one_sign(counts[key])) for key in ON_WHEEL},
        roles=counts["roles"],
        bits={key: bits_above_shuffled(tables[key], dealer) for key in TABLES},
    )


def text_of(hand: str, form: str) -> Text:
    """
    The text of paragraphs of the hand as paragraphs of lines of words, without the pages of LEFT_OUT and
    without the first line of every paragraph.
    """
    found = [paragraph for paragraph in corpus.paragraph_tokens(hands=hand) if paragraph[0][0].page not in LEFT_OUT]
    return corpus.in_layers([paragraph[1:] for paragraph in found], metrics.STACKS[form])


def counted(text: Text) -> dict[str, Counter]:
    found: dict[str, Counter] = {key: Counter() for key in (*TABLES, "roles")}
    for paragraph in text:
        for line in paragraph:
            for word in line:
                count_word(found, word)

            for before, after in zip(line, line[1:]):
                found["ending_prefix"][cut(before)[2], cut(after)[0]] += 1
                found["seam"][before[-1], after[0]] += 1

        for above, below in zip(paragraph, paragraph[1:]):
            found["line_ending_prefix"][cut(above[-1])[2], cut(below[0])[0]] += 1
            found["line_seam"][above[-1][-1], below[0][0]] += 1

    return found


def count_word(found: dict[str, Counter], word: Word) -> None:
    prefix, core, ending = cut(word)
    found["prefix_core"][prefix, core] += 1
    found["core_ending"][core, ending] += 1
    found["prefix_ending"][prefix, ending] += 1
    found["inside"].update(zip(word, word[1:]))
    if len(word) == 1:
        found["roles"][same(word[0]), ROLES[0]] += 1
        return

    found["edges"][word[0], word[-1]] += 1
    found["roles"][same(word[0]), ROLES[1]] += 1
    found["roles"][same(word[-1]), ROLES[3]] += 1
    found["roles"].update((same(glyph), ROLES[2]) for glyph in word[1:-1])


def cut(word: Word) -> tuple[str, str, str]:
    prefix, core, ending = parts(word)
    return prefix.replace("-", NONE), core.replace("-", NONE), ending.replace("-", NONE)


def same(glyph: str) -> str:
    return "f/p" if glyph in ("f", "p") else glyph


def as_one_sign(counts: Counter) -> Counter:
    found: Counter = Counter()
    for (before, after), count in counts.items():
        found[same(before), same(after)] += count
    return found


def bits_above_shuffled(table: Table, dealer: np.random.Generator) -> float:
    """
    The bits the row and the column of the table share, above the same pairs with the columns dealt anew.
    """
    if not table.total:
        return 0.0

    rows = {name: place for place, name in enumerate(table.rows)}
    columns = {name: place for place, name in enumerate(table.columns)}
    seen = np.array(list(table.counts.values()))
    left = np.repeat([rows[row] for row, _ in table.counts], seen)
    right = np.repeat([columns[column] for _, column in table.counts], seen)
    dealt = [shared_bits(left, dealer.permutation(right), len(columns)) for _ in range(SHUFFLES)]
    return shared_bits(left, right, len(columns)) - sum(dealt) / SHUFFLES


def shared_bits(left: np.ndarray, right: np.ndarray, columns: int) -> float:
    return entropy(np.bincount(left)) + entropy(np.bincount(right)) - entropy(np.bincount(left * columns + right))


def entropy(counts: np.ndarray) -> float:
    shares = counts[counts > 0] / counts.sum()
    return float(-(shares * np.log2(shares)).sum())


def show_sizes(samples: list[Sample]) -> None:
    print("## Kolik textu\n")
    print("| ruka | podoba | odstavců | řádků | slov | různých slov | dvojic slov v řádku | dvojic přes konec řádku |")
    print("|---|---|---|---|---|---|---|---|")
    for sample in samples:
        print(f"| {sample.hand} | {FORM_NAMES[sample.form]} | {sample.paragraphs} | {sample.lines} | {sum(sample.words.values())} | {len(sample.words)} | {sample.tables['seam'].total} | {sample.tables['line_seam'].total} |")
    print(f"\nRuka 5 má bez listu f66r jen pár set slov: její tabulky jsou skoro prázdné (políčko se ukazuje, až když je viděno nebo čekáno aspoň {FLOOR}krát) a čísla z nich jsou hrubá.\n")


def show_shared_bits(samples: list[Sample]) -> None:
    print("## Jak silná je která vazba\n")
    print(f"Bity, které o sobě řádek a sloupec tabulky říkají, nad touž tabulkou se sloupci rozdanými znovu ({SHUFFLES} rozdání). Jak je psán / samostatná slova. Známé: `docs/FACTS.md` D19 (začátek a jádro 0,58, jádro a koncovka 0,90 až 1,01, koncovka a začátek dalšího slova 0,04 až 0,12), D1 (šev), E1 (přes konec řádku nic).\n")
    print("| tabulka | " + " | ".join(f"ruka {hand}" for hand in HANDS) + " |")
    print("|---|" + "---|" * len(HANDS))
    for key, names in TABLES.items():
        cells = [" / ".join(czech(sample.bits[key], 3) for sample in samples if sample.hand == hand) for hand in HANDS]
        print(f"| {names.title} | " + " | ".join(cells) + " |")
    print()
    draw_shared_bits(samples)


def show_parts(of_hand: list[Sample]) -> None:
    """
    Every start, every core and every ending of the hand with its count, in both forms.
    """
    hand = of_hand[0].hand
    print(f"## Ruka {hand}: začátky, jádra a koncovky\n")
    for sample in of_hand:
        total = sum(sample.words.values())
        print(f"### Ruka {hand}, {FORM_NAMES[sample.form]} ({total} slov)\n")
        for name, counts in sample.parts().items():
            listed = counts.most_common(LISTED_CORES)
            print(f"**{name}** ({len(counts)} různých): " + ", ".join(f"`{part}` {count} ({czech(count / total * 100, 1)} %)" for part, count in listed))
            rest = counts.most_common()[LISTED_CORES:]
            if rest:
                print("\nDalší: " + ", ".join(f"`{part}` {count}" for part, count in rest if count > 1) + ". Jednou: " + ", ".join(f"`{part}`" for part, count in rest if count == 1) + ".")
            print()
    draw_parts(of_hand)


def show_transitions(sample: Sample) -> None:
    print(f"## Ruka {sample.hand}, {FORM_NAMES[sample.form]}: tabulky přechodů\n")
    print(f"Číslo v políčku: kolikrát častěji dvojice stojí, než dá součin četností řádku a sloupce (1,0 = jak se čeká). `·` = viděno i čekáno méně než {FLOOR}krát. U jména řádku a sloupce je počet. Řádky a sloupce jsou seřazené tak, aby ty, které jdou se stejnými protějšky, stály u sebe.\n")
    shown: dict[str, tuple[list[str], list[str]]] = {}
    for key in (*PARTS, *GLYPHS, *BETWEEN):
        shown[key] = ordered(sample.tables[key])
    for line_key, key in zip(OVER_LINE, BETWEEN):
        shown[line_key] = with_a_shown_cell(sample.tables[line_key], *shown[key])

    for key in TABLES:
        show_table(sample, key, *shown[key])

    tag = f"r{sample.hand}_{FORM_TAGS[sample.form]}"
    for name, keys in (("uvnitr", PARTS), ("glyfy", GLYPHS), ("mezi", BETWEEN), ("radek", OVER_LINE)):
        panels = [Panel(TABLES[key].title, sample.tables[key], *shown[key]) for key in keys if shown[key][0] and shown[key][1]]
        if panels:
            draw_panels(panels, f"Ruka {sample.hand}, {FORM_NAMES[sample.form]}: {FIGURES[name]}", FOLDER / f"{name}_{tag}.png")


def ordered(table: Table) -> tuple[list[str], list[str]]:
    """
    The rows and the columns worth showing (seen MARGIN times, the SHOWN_CORES commonest, with a cell seen or
    expected FLOOR times), along the first axis of the correspondence analysis of their part of the table.
    """
    rows = [name for name, count in table.rows.most_common(SHOWN_CORES) if count >= MARGIN]
    columns = [name for name, count in table.columns.most_common(SHOWN_CORES) if count >= MARGIN]
    rows, columns = with_a_shown_cell(table, rows, columns)
    if len(rows) < 2 or len(columns) < 2:
        return rows, columns

    seen = table.seen(rows, columns) + 1e-9
    shares = seen / seen.sum()
    by_row, by_column = shares.sum(1), shares.sum(0)
    product = np.outer(by_row, by_column)
    left, _, right = np.linalg.svd((shares - product) / np.sqrt(product), full_matrices=False)
    turn = -1 if left[np.argmax(by_row), 0] > 0 else 1
    row_order = np.argsort(turn * left[:, 0] / np.sqrt(by_row), kind="stable")
    column_order = np.argsort(turn * right[0] / np.sqrt(by_column), kind="stable")
    return [rows[place] for place in row_order], [columns[place] for place in column_order]


def with_a_shown_cell(table: Table, rows: list[str], columns: list[str]) -> tuple[list[str], list[str]]:
    shown = (table.seen(rows, columns) >= FLOOR) | (table.expected(rows, columns) >= FLOOR)
    return [name for name, kept in zip(rows, shown.any(1)) if kept], [name for name, kept in zip(columns, shown.any(0)) if kept]


def show_table(sample: Sample, key: str, rows: list[str], columns: list[str]) -> None:
    table = sample.tables[key]
    print(f"### Ruka {sample.hand}, {FORM_NAMES[sample.form]}: {TABLES[key].title}\n")
    print(f"Řádky: {TABLES[key].rows}. Sloupce: {TABLES[key].columns}. Dvojic {table.total}; vazba {czech(sample.bits[key], 3)} bitu nad zamíchanou tabulkou.\n")
    if not rows or not columns:
        print("Na tabulku je málo dat.\n")
        return

    seen, expected = table.seen(rows, columns), table.expected(rows, columns)
    print("| | " + " | ".join(f"`{name}` {table.columns[name]}" for name in columns) + " |")
    print("|---|" + "---|" * len(columns))
    for place, name in enumerate(rows):
        cells = ["·" if seen[place, k] < FLOOR and expected[place, k] < FLOOR else czech(seen[place, k] / expected[place, k], 1) for k in range(len(columns))]
        print(f"| `{name}` {table.rows[name]} | " + " | ".join(cells) + " |")

    found = cells_of(table)
    print("\nNejvíc nad očekáváním: " + "; ".join(told(cell) for cell in found[:STRONGEST]) + ".")
    print("\nNejvíc pod očekáváním: " + "; ".join(told(cell) for cell in found[::-1][:STRONGEST] if cell.seen < cell.expected) + ".\n")


def cells_of(table: Table) -> list[Cell]:
    """
    The cells of the table seen or expected FLOOR times and more, the largest surplus first.
    """
    rows = [name for name, count in table.rows.items() if count >= FLOOR]
    columns = [name for name, count in table.columns.items() if count >= FLOOR]
    seen, expected = table.seen(rows, columns), table.expected(rows, columns)
    found = [Cell(rows[r], columns[c], int(seen[r, c]), float(expected[r, c])) for r, c in zip(*np.nonzero((seen >= FLOOR) | (expected >= FLOOR)))]
    return sorted(found, key=lambda cell: -cell.surplus)


def told(cell: Cell) -> str:
    return f"`{cell.row}` → `{cell.column}` {cell.seen}× (čeká se {czech(cell.expected, 1)}; {czech(cell.seen / cell.expected, 1)}×)"


def show_wheel(rings: list[Ring], samples: list[Sample]) -> None:
    print("## Kolo: pořadí os\n")
    print(f"Tabulky glyfů znovu, s řádky a sloupci v pořadí míst prstence. Znak, který stojí na víc místech, má víc řádků (stejných). Místo s číslovaným znakem, se slovem nebo se znakem, který ruka nepíše aspoň {USED}krát, je prázdný pruh. `f` a `p` jsou tu jeden znak.\n")
    for ring in rings:
        print(f"**{ring.name}** ({len(ring.places)} míst): " + " ".join(f"`{place}`" for place in ring.places) + "\n")
    print("| ruka | podoba | znaky řady, které ruka píše | znaky čtvrtého prstence, které ruka píše |")
    print("|---|---|---|---|")
    for sample in samples:
        print(f"| {sample.hand} | {FORM_NAMES[sample.form]} | " + " | ".join(" ".join(f"`{sign}`" for sign in sorted(set(ring.signs) & sample.written())) for ring in rings) + " |")
    print()


def show_diagonals(samples: list[Sample], rings: list[Ring], dealer: np.random.Generator) -> None:
    """
    For every glyph table and both orders of the wheel: how much of the surplus lies on one diagonal, against
    the same signs dealt anew among their places; and the picture of the table in that order.
    """
    print("## Skládají se silné přechody do úhlopříčky?\n")
    print(f"Přebytek = váha dvojic, které stojí častěji, než se čeká: počet dvojice krát log2 poměru viděno ku čekáno (tolik dvojice přidává k bitům tabulky; častá a zároveň silná dvojice váží nejvíc), sečtený přes dvojice znaků prstence, které ruka píše, místo po místu. **Nejlepší posun:** podíl přebytku na jedné posunuté úhlopříčce (druhý znak stojí o stálý počet míst za prvním, po směru čtení prstence, dokola), u nejlepšího posunu. **Pás:** podíl přebytku nejvýš jedno místo od hlavní úhlopříčky. Vedle průměr při náhodném pořadí (znaky, které ruka píše, rozdané znovu mezi svá místa na prstenci, {ORDERS} rozdání) a podíl rozdání, která dají tolik nebo víc. **Na prstenci:** jaký díl přebytku celé tabulky leží mezi znaky prstence.\n")
    for ring in rings:
        print(f"### Pořadí: {ring.name}\n")
        print("| tabulka | ruka | podoba | znaků | na prstenci | nejlepší posun | podíl na něm | náhodné pořadí | tolik nebo víc | nejvíc nesou | pás ±1 | náhodné pořadí | tolik nebo víc | nejvíc nesou |")
        print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for key in ON_WHEEL:
            for sample in samples:
                found = diagonal(sample.on_wheel[key], ring, sample.written(), dealer)
                if found is None:
                    print(f"| {TABLES[key].short} | {sample.hand} | {FORM_NAMES[sample.form]} | málo dat | | | | | | | | | | |")
                    continue

                print(f"| {TABLES[key].short} | {sample.hand} | {FORM_NAMES[sample.form]} | {found.signs} | {percent(found.on_ring)} | +{found.step} | {percent(found.best)} | {percent(found.dealt_best)} | {percent(found.as_good_best)} | {found.carried} | {percent(found.band)} | {percent(found.dealt_band)} | {percent(found.as_good_band)} | {found.band_carried} |")
                if sample.form == "written" or key == "seam":
                    draw_on_wheel(sample, key, ring, found, FOLDER / f"kolo_{ring.tag}_{TABLES[key].tag}_r{sample.hand}_{FORM_TAGS[sample.form]}.png")
        print()


def diagonal(table: Table, ring: Ring, written: set[str], dealer: np.random.Generator) -> Diagonal | None:
    signs = sorted(set(ring.signs) & written)
    surplus = surplus_of(table, signs, signs)
    if len(signs) < 3 or not surplus.sum():
        return None

    holds = np.array([[sign == held for held in signs] for sign in ring.signs], dtype=float)
    on_places = holds @ surplus @ holds.T
    shares = diagonal_shares(on_places)
    dealt = np.array([diagonal_shares(dealt_holds @ surplus @ dealt_holds.T) for dealt_holds in (holds[:, dealer.permutation(len(signs))] for _ in range(ORDERS))])
    everywhere = surplus_of(table, list(table.rows), list(table.columns))
    return Diagonal(
        signs=len(signs),
        on_ring=float(surplus.sum() / everywhere.sum()),
        step=int(np.argmax(shares)),
        best=float(shares.max()),
        dealt_best=float(dealt.max(1).mean()),
        as_good_best=float((dealt.max(1) >= shares.max() - 1e-12).mean()),
        band=float(band_of(shares)),
        dealt_band=float(np.mean([band_of(row) for row in dealt])),
        as_good_band=float(np.mean([band_of(row) >= band_of(shares) - 1e-12 for row in dealt])),
        carried=carriers(on_places, ring, (int(np.argmax(shares)),)),
        band_carried=carriers(on_places, ring, (-1, 0, 1)),
    )


def surplus_of(table: Table, rows: list[str], columns: list[str]) -> np.ndarray:
    """
    What every cell seen more often than expected adds to the bits of the table: its count times the doublings
    of seen over expected; nothing for the other cells.
    """
    seen, expected = table.seen(rows, columns), table.expected(rows, columns)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(seen > expected, seen * np.log2(seen / expected), 0.0)


def diagonal_shares(on_places: np.ndarray) -> np.ndarray:
    """
    Of the surplus laid on the places of the ring (a sign on several places counts on each), the share on every
    shifted diagonal: column place = row place + step, round the ring.
    """
    size = len(on_places)
    places = np.arange(size)
    return np.array([on_places[places, (places + step) % size].sum() for step in range(size)]) / on_places.sum()


def carriers(on_places: np.ndarray, ring: Ring, steps: tuple[int, ...]) -> str:
    """
    The three pairs of signs that carry most of the surplus of the diagonals of the steps, with their shares.
    """
    size = len(on_places)
    found: Counter = Counter()
    for step in steps:
        for place in range(size):
            found[ring.signs[place], ring.signs[(place + step) % size]] += on_places[place, (place + step) % size]

    total = sum(found.values())
    return ", ".join(f"`{before}`→`{after}` {percent(amount / total)}" for (before, after), amount in found.most_common(3) if amount)


def band_of(shares: np.ndarray) -> float:
    return shares[0] + shares[1] + shares[-1]


def show_planted(sample: Sample, rings: list[Ring], dealer: np.random.Generator) -> None:
    print("## Kontrola: pravidlo zasazené do tabulky švu\n")
    print(f"Šev ruky {sample.hand} ({FORM_NAMES[sample.form]}), do kterého je zapsané pravidlo „další slovo začíná znakem o {PLANTED_STEP} místa dál po prstenci“: daný díl dvojic, jejichž první znak na prstenci stojí, je přesunut na ten znak (u znaku na víc místech stejným dílem z každého místa). Číslo musí posun pojmenovat a náhodné pořadí ho nesmí dát.\n")
    print("| pořadí | díl dvojic | nejlepší posun | podíl na něm | náhodné pořadí | tolik nebo víc |")
    print("|---|---|---|---|---|---|")
    for ring in rings:
        for share in (0.0, *SHARES):
            found = diagonal(planted(sample.on_wheel["seam"], ring, sample.written(), share), ring, sample.written(), dealer)
            print(f"| {ring.name} | {percent(share)} | +{found.step} | {percent(found.best)} | {percent(found.dealt_best)} | {percent(found.as_good_best)} |")
    print()


def planted(table: Table, ring: Ring, written: set[str], share: float) -> Table:
    """
    The table with a rule written into it: of the pairs whose first sign stands on the ring, the share is moved,
    in equal parts for every place of that sign, to the sign PLANTED_STEP places behind that place (where the
    hand writes that sign).
    """
    moved = Counter(table.counts)
    for (before, after), count in table.counts.items():
        places = [place for place, sign in enumerate(ring.signs) if sign == before]
        for place in places:
            target = ring.signs[(place + PLANTED_STEP) % len(ring.signs)]
            if target in written:
                moved[before, after] -= count * share / len(places)
                moved[before, target] += count * share / len(places)
    return Table(moved)


def show_mark_pairs(samples: list[Sample]) -> None:
    print("## Dvojice značek z prstenců 1 a 3 v tabulkách přechodů\n")
    print(f"Pro každou dvojici a každé místo: kolikrát je viděna, kolikrát se čeká, poměr, a pořadí políčka mezi všemi políčky tabulky podle přebytku (1. = největší přebytek; (viděno − čekáno) / √čekáno). Trojice `d o l` je vedena jako `d o` a `o l`. „Málo dat“ = viděno i čekáno méně než {FLOOR}krát. Jak se dvojice chovají podrobně (střídání, poloha v řádku), měří `scripts/mark_pairs_in_text.py`.\n")
    for sample in samples:
        ranked = {key: cells_of(sample.tables[key]) for key in ON_WHEEL}
        print(f"### Ruka {sample.hand}, {FORM_NAMES[sample.form]}\n")
        print("| dvojice | " + " | ".join(f"{PLACES[key]}: jak stojí | obráceně" for key in ON_WHEEL) + " |")
        print("|---|" + "---|---|" * len(ON_WHEEL))
        for first, second in MARK_PAIRS:
            cells = [place_of(sample.tables[key], ranked[key], *pair) for key in ON_WHEEL for pair in ((first, second), (second, first))]
            print(f"| `{first} {second}` | " + " | ".join(cells) + " |")
        print()
        if sample.form == "written":
            draw_mark_pairs(sample, FOLDER / f"dvojice_r{sample.hand}_{FORM_TAGS[sample.form]}.png")


def place_of(table: Table, ranked: list[Cell], row: str, column: str) -> str:
    seen, expected = table.counts[row, column], table.expected([row], [column])[0, 0]
    if seen < FLOOR and expected < FLOOR:
        return f"málo dat ({seen}×)"

    rank = next(place for place, cell in enumerate(ranked, 1) if (cell.row, cell.column) == (row, column))
    return f"{seen}× / {czech(expected, 1)} = {czech(seen / expected, 1)}×; {rank}. z {len(ranked)}"


def show_signs_in_words(samples: list[Sample], rings: list[Ring]) -> None:
    print("## Kde ve slovech stojí znaky kola\n")
    print("Pro každý znak řady sedmnácti a čtvrtého prstence: kolikrát ho ruka píše a kde ve slově (procenta výskytů znaku). Jak je psán.\n")
    for sample in samples:
        if sample.form != "written":
            continue

        print(f"### Ruka {sample.hand}\n")
        print("| znak | výskytů | " + " | ".join(ROLES) + " |")
        print("|---|---|" + "---|" * len(ROLES))
        for sign in dict.fromkeys(sign for ring in rings for sign in ring.signs if sign):
            total = sum(sample.roles[sign, role] for role in ROLES)
            print(f"| `{sign}` | {total} | " + " | ".join(percent(sample.roles[sign, role] / total) if total else "–" for role in ROLES) + " |")
        print()
        draw_signs_in_words(sample, rings, FOLDER / f"role_r{sample.hand}_{FORM_TAGS[sample.form]}.png")


def show_wheel_words(sample: Sample) -> None:
    """
    Every word of the wheel cut into start, core and ending, with how often the hand writes each part.
    """
    found = wheel_words()
    by_part = sample.parts()
    print("## Slova kola po částech\n")
    print(f"Každé slovo kola rozložené na začátek, jádro a koncovku (`word_parts`), a kolikrát tu část píše ruka {sample.hand} ({FORM_NAMES[sample.form]}, {sum(sample.words.values())} slov). Poslední sloupec: kolikrát ruka píše celé slovo.\n")
    print("| kde | slovo | začátek | jádro | koncovka | celé slovo |")
    print("|---|---|---|---|---|---|")
    for where, word in found:
        pieces = cut(word)
        print(f"| {where} | `{''.join(word)}` | " + " | ".join(f"`{piece}` {counts[piece]}" for piece, counts in zip(pieces, by_part.values())) + f" | {sample.words[''.join(word)]} |")
    unknown = [word for _, word in found if not by_part["Jádra"][cut(word)[1]]]
    whole = [word for _, word in found if sample.words["".join(word)]]
    print(f"\nZe {len(found)} slov kola (opakovaná se počítají pokaždé) píše ruka {sample.hand} celé slovo u {len(whole)}; jádro, které ruka nepíše ani jednou, má {len(unknown)}: " + ", ".join(f"`{''.join(word)}`" for word in unknown) + ".\n")
    draw_wheel_words(sample, found, FOLDER / "kolo_slova_po_castech.png")


def wheel_words() -> list[tuple[str, Word]]:
    items = joined(wheel.ring_items())
    found = [(f"{ring}. prstenec", token) for ring in (1, 3, 4) for token in tokens(f"prstenec{ring}", items[f"prstenec{ring}"]) if len(token) > 1]
    centre = [text for label, *_ in (*f57v_drawing.ALONG, *f57v_drawing.RAYS) for text in CENTRE.get(label, label).split()]
    return found + [("střed", corpus.glyphs_of(text, False)) for text in centre] + [("vně kruhu", corpus.glyphs_of(f57v_drawing.OUTSIDE[0], False))]


def wheel_orders() -> list[Ring]:
    """
    The two rings of single signs as RemoteFox reads them: the row of seventeen (the first quarter of ring 2,
    one sign for every place) and ring 4.
    """
    items = joined(wheel.ring_items())
    row = [tokens("prstenec2", [item])[0] for item in items["prstenec2"][:ROW_PLACES]]
    return [ring_of("řada sedmnácti", "rada", row), ring_of("čtvrtý prstenec", "prstenec4", tokens("prstenec4", items["prstenec4"]))]


def ring_of(name: str, tag: str, found: list[Word]) -> Ring:
    signs = [same(token[0]) if len(token) == 1 and not token[0].isdigit() else None for token in found]
    return Ring(name, tag, [sign or "".join(token) for sign, token in zip(signs, found)], signs)


def draw_shared_bits(samples: list[Sample]) -> None:
    names = [TABLES[key].short for key in TABLES]
    figure, axes = plt.subplots(1, len(HANDS), figsize=(WIDTH, 4.6), sharey=True, sharex=True, facecolor=SURFACE)
    for hand, panel in zip(HANDS, axes):
        for shift, form, colour in ((-0.19, "written", BLUE), (0.19, "standing", ORANGE)):
            sample = next(sample for sample in samples if sample.hand == hand and sample.form == form)
            panel.barh(np.arange(len(names)) + shift, [max(sample.bits[key], 0) for key in TABLES], height=0.34, color=colour, label=FORM_NAMES[form])
        panel.set_title(f"ruka {hand}", fontsize=10, loc="left", color=INK)
        tidy(panel)
        panel.grid(axis="x", color="#e1e0d9", linewidth=0.6)
        panel.set_axisbelow(True)
        panel.set_xlabel("bity", fontsize=8, color=SECOND)
        panel.xaxis.set_major_formatter(lambda value, _: czech(value, 1))

    axes[0].set_yticks(range(len(names)), names, fontsize=8)
    axes[0].invert_yaxis()
    axes[0].legend(loc="lower right", fontsize=8, frameon=False)
    figure.suptitle("Jak silná je která vazba: bity nad zamíchanou tabulkou", fontsize=12, fontweight="bold", x=0.01, ha="left", color=INK)
    figure.text(0.01, 0.015, "Nejsilnější vazba je uvnitř slova (jádro a koncovka, glyf a další glyf); šev mezi slovy je řádově slabší a u ruky 1 nejslabší. Ruka 5 má jen pár set slov.", fontsize=7.5, color=SECOND)
    figure.subplots_adjust(left=0.33, right=0.985, top=0.86, bottom=0.14, wspace=0.12)
    figure.savefig(FOLDER / "souhrn_vazeb.png", dpi=DPI)
    plt.close(figure)


def draw_parts(of_hand: list[Sample]) -> None:
    """
    The starts, the commonest cores and the endings of the hand as bars (as written) with the standing words as
    dots beside them, in per cent of the words.
    """
    written, standing = of_hand
    shown = SHOWN_CORES + 6
    figure, axes = plt.subplots(1, 3, figsize=(WIDTH, 0.21 * shown + 1.5), facecolor=SURFACE)
    for panel, (name, counts), cut_counts in zip(axes, written.parts().items(), standing.parts().values()):
        listed = counts.most_common(shown)
        total, cut_total = sum(counts.values()), sum(cut_counts.values())
        places = np.arange(len(listed))
        panel.barh(places, [count / total * 100 for _, count in listed], height=0.62, color=BLUE, label=FORM_NAMES["written"])
        panel.scatter([cut_counts[part] / cut_total * 100 for part, _ in listed], places, s=22, color=ORANGE, zorder=3, edgecolor=SURFACE, linewidth=0.8, label=FORM_NAMES["standing"])
        for place, (part, count) in enumerate(listed):
            panel.text(max(count / total, cut_counts[part] / cut_total) * 100, place, f"   {count}", va="center", fontsize=6.5, color=SECOND)
        panel.set_yticks(places, [part for part, _ in listed], fontsize=8, family=MONO)
        panel.set_ylim(shown - 0.4, -0.6)
        panel.set_title(f"{name}: {len(counts)} různých" + (f", {shown} nejčastějších" if len(counts) > shown else ""), fontsize=9.5, loc="left", color=INK)
        panel.set_xlabel("% slov", fontsize=8, color=SECOND)
        panel.margins(x=0.16)
        tidy(panel)

    axes[0].legend(loc="lower right", fontsize=8, frameon=False)
    figure.suptitle(f"Ruka {written.hand}: z čeho se slova skládají ({sum(written.words.values())} slov; číslo u sloupce je počet v textu, jak je psán)", fontsize=12, fontweight="bold", x=0.01, ha="left", color=INK)
    figure.subplots_adjust(left=0.06, right=0.985, top=0.9, bottom=0.08, wspace=0.28)
    figure.savefig(FOLDER / f"casti_r{written.hand}.png", dpi=DPI)
    plt.close(figure)


def draw_panels(panels: list[Panel], title: str, path: Path) -> None:
    cell = min(CELL, (WIDTH - LEFT - RIGHT) / max(len(panel.columns) for panel in panels))
    height = TITLE + sum(HEAD + len(panel.rows) * cell for panel in panels) + FOOT
    figure = plt.figure(figsize=(WIDTH, height), facecolor=SURFACE)
    figure.text(0.01, 1 - 0.32 / height, title, fontsize=12, fontweight="bold", color=INK)
    top = height - TITLE
    for panel in panels:
        top -= HEAD
        tall, wide = len(panel.rows) * cell, len(panel.columns) * cell
        axes = figure.add_axes((LEFT / WIDTH, (top - tall) / height, wide / WIDTH, tall / height))
        draw_cells(axes, panel, cell)
        top -= tall

    draw_scale(figure, height)
    figure.text(0.01, 0.12 / height, f"Číslo v políčku: kolikrát dvojice v textu stojí. U jména řádku a sloupce jeho počet. Tečka: viděno i čekáno méně než {FLOOR}krát. {NONE} = část slova chybí.", fontsize=7.5, color=SECOND)
    figure.savefig(path, dpi=DPI)
    plt.close(figure)


def draw_cells(axes: plt.Axes, panel: Panel, cell: float) -> None:
    seen, expected = panel.table.seen(panel.rows, panel.columns), panel.table.expected(panel.rows, panel.columns)
    values = doublings(seen, expected)
    axes.imshow(np.ma.masked_invalid(values), cmap=SCALE, vmin=-LIMIT, vmax=LIMIT, aspect="auto", interpolation="nearest")
    size = min(7.0, cell * 72 * 0.3)
    for row, column in np.ndindex(*values.shape):
        if np.isnan(values[row, column]):
            axes.text(column, row, "·", ha="center", va="center", fontsize=7, color=MUTED)
            continue

        axes.text(column, row, str(int(seen[row, column])), ha="center", va="center", fontsize=size, color="#ffffff" if abs(values[row, column]) > 1.6 else INK)

    axes.xaxis.tick_top()
    axes.set_xticks(range(len(panel.columns)), [f"{name}\n{panel.table.columns[name]}" for name in panel.columns], fontsize=min(8.0, cell * 72 * 0.3), family=MONO)
    axes.set_yticks(range(len(panel.rows)), [f"{name}  {panel.table.rows[name]}" for name in panel.rows], fontsize=8, family=MONO)
    axes.set_title(panel.title, fontsize=10, loc="left", pad=34, color=INK, x=(0.1 - LEFT) / (len(panel.columns) * cell))
    cell_gaps(axes, len(panel.rows), len(panel.columns))


def doublings(seen: np.ndarray, expected: np.ndarray) -> np.ndarray:
    """
    How many times the cell was seen over what is expected, in doublings, cut at LIMIT; no number where the
    cell was seen and expected fewer than FLOOR times.
    """
    with np.errstate(divide="ignore", invalid="ignore"):
        values = np.clip(np.log2(seen / expected), -LIMIT, LIMIT)

    values[(seen < FLOOR) & (expected < FLOOR)] = np.nan
    return values


def cell_gaps(axes: plt.Axes, rows: int, columns: int) -> None:
    axes.set_xticks(np.arange(0.5, columns - 1), minor=True)
    axes.set_yticks(np.arange(0.5, rows - 1), minor=True)
    axes.grid(which="minor", color=SURFACE, linewidth=1.2)
    axes.set_facecolor(SURFACE)
    axes.tick_params(which="both", length=0, colors=INK)
    for spine in axes.spines.values():
        spine.set_visible(False)


def draw_scale(figure: plt.Figure, height: float) -> None:
    axes = figure.add_axes((LEFT / WIDTH, 0.62 / height, 4.2 / WIDTH, 0.14 / height))
    axes.imshow(np.linspace(-LIMIT, LIMIT, 256)[None, :], cmap=SCALE, aspect="auto", extent=(-LIMIT, LIMIT, 0, 1))
    axes.set_yticks([])
    axes.set_xticks([-3, -2, -1, 0, 1, 2, 3], ["8× míň", "4×", "2×", "jak se čeká", "2×", "4×", "8× víc"], fontsize=7.5)
    axes.tick_params(length=2, colors=SECOND)
    for spine in axes.spines.values():
        spine.set_visible(False)
    figure.text((LEFT + 4.4) / WIDTH, 0.64 / height, "proti součinu četností řádku a sloupce", fontsize=7.5, color=SECOND)


def draw_on_wheel(sample: Sample, key: str, ring: Ring, found: Diagonal, path: Path) -> None:
    """
    The glyph table with one row and one column for every place of the ring, the glyphs that are not on the
    ring behind a gap, and the cells of the best shifted diagonal framed.
    """
    table, written = sample.on_wheel[key], sample.written()
    on_ring = [sign if sign in written else None for sign in ring.signs]
    row_axis = on_ring + [None] + [glyph for glyph, count in table.rows.most_common() if glyph not in ring.signs and count >= MARGIN][:OUTSIDE]
    column_axis = on_ring + [None] + [glyph for glyph, count in table.columns.most_common() if glyph not in ring.signs and count >= MARGIN][:OUTSIDE]
    places = len(ring.places)
    numbered = [f"{place} {label}" for place, label in enumerate(ring.places, 1)]
    known_rows = [place for place, sign in enumerate(row_axis) if sign is not None]
    known_columns = [place for place, sign in enumerate(column_axis) if sign is not None]
    row_names, column_names = [row_axis[place] for place in known_rows], [column_axis[place] for place in known_columns]
    values = np.full((len(row_axis), len(column_axis)), np.nan)
    values[np.ix_(known_rows, known_columns)] = doublings(table.seen(row_names, column_names), table.expected(row_names, column_names))

    cell = min(0.3, (WIDTH - LEFT - RIGHT) / len(column_axis))
    tall, wide = cell * len(row_axis), cell * len(column_axis)
    height = TITLE + 0.55 + 0.75 + tall + FOOT + 0.1
    figure = plt.figure(figsize=(WIDTH, height), facecolor=SURFACE)
    axes = figure.add_axes((LEFT / WIDTH, (FOOT + 0.1) / height, wide / WIDTH, tall / height))
    for place in range(places):
        if on_ring[place] is None:
            axes.add_patch(Rectangle((-0.5, place - 0.5), len(column_axis), 1, color=BAND, zorder=0.5, linewidth=0))
            axes.add_patch(Rectangle((place - 0.5, -0.5), 1, len(row_axis), color=BAND, zorder=0.5, linewidth=0))
    axes.imshow(np.ma.masked_invalid(values), cmap=SCALE, vmin=-LIMIT, vmax=LIMIT, aspect="auto", interpolation="nearest", zorder=1)
    for place in range(places):
        after = (place + found.step) % places
        if on_ring[place] is not None and on_ring[after] is not None:
            axes.add_patch(Rectangle((after - 0.5, place - 0.5), 1, 1, fill=False, edgecolor=INK, linewidth=1.1, zorder=5))

    size = min(8.0, cell * 72 * 0.56)
    axes.xaxis.tick_top()
    axes.set_xticks(range(len(column_axis)), numbered + [glyph or "" for glyph in column_axis[places:]], fontsize=size, family=MONO, rotation=90)
    axes.set_yticks(range(len(row_axis)), numbered + [glyph or "" for glyph in row_axis[places:]], fontsize=size, family=MONO)
    cell_gaps(axes, len(row_axis), len(column_axis))
    axes.set_ylabel(TABLES[key].rows, fontsize=8.5, color=SECOND)
    axes.text(places / 2 - 0.5, len(row_axis) - 0.3, f"↑ místa prstence ({ring.name})", fontsize=7.5, color=SECOND, ha="center", va="top")
    axes.text(places + (len(column_axis) - places) / 2, len(row_axis) - 0.3, "↑ znaky mimo prstenec", fontsize=7.5, color=SECOND, ha="center", va="top")

    figure.text(0.01, 1 - 0.32 / height, f"Ruka {sample.hand}, {FORM_NAMES[sample.form]}: {TABLES[key].short} v pořadí: {ring.name}", fontsize=12, fontweight="bold", color=INK)
    figure.text(0.01, 1 - 0.62 / height, f"Sloupce: {TABLES[key].columns}. Orámováno: nejlepší posun (druhý znak o {found.step} dál po prstenci) nese {percent(found.best)} přebytku mezi znaky prstence;", fontsize=8.5, color=INK)
    figure.text(0.01, 1 - 0.84 / height, f"znaky rozdané po prstenci náhodně dají průměrně {percent(found.dealt_best)} a tolik nebo víc v {percent(found.as_good_best)} rozdání. Mezi znaky prstence leží {percent(found.on_ring)} přebytku celé tabulky.", fontsize=8.5, color=INK)
    draw_scale(figure, height)
    figure.text(0.01, 0.12 / height, f"Šedý pruh: místo s číslovaným znakem, slovem nebo znakem, který ruka nepíše. Prázdné políčko: viděno i čekáno méně než {FLOOR}krát. Znak na víc místech má víc stejných řádků.", fontsize=7.5, color=SECOND)
    figure.savefig(path, dpi=DPI)
    plt.close(figure)


def draw_mark_pairs(sample: Sample, path: Path) -> None:
    columns = [(key, turned) for key in ON_WHEEL for turned in (False, True)]
    seen = np.array([[sample.tables[key].counts[(b, a) if turned else (a, b)] for key, turned in columns] for a, b in MARK_PAIRS], dtype=float)
    expected = np.array([[sample.tables[key].expected([b if turned else a], [a if turned else b])[0, 0] for key, turned in columns] for a, b in MARK_PAIRS])
    values = doublings(seen, expected)
    cell_wide, cell_tall = (WIDTH - LEFT - RIGHT) / len(columns), 0.4
    height = TITLE + HEAD + cell_tall * len(MARK_PAIRS) + FOOT
    figure = plt.figure(figsize=(WIDTH, height), facecolor=SURFACE)
    axes = figure.add_axes((LEFT / WIDTH, FOOT / height, cell_wide * len(columns) / WIDTH, cell_tall * len(MARK_PAIRS) / height))
    axes.imshow(np.ma.masked_invalid(values), cmap=SCALE, vmin=-LIMIT, vmax=LIMIT, aspect="auto", interpolation="nearest")
    for row, column in np.ndindex(*values.shape):
        weak = np.isnan(values[row, column])
        colour = MUTED if weak else "#ffffff" if abs(values[row, column]) > 1.6 else INK
        axes.text(column, row, f"{int(seen[row, column])}×\nčeká se {czech(expected[row, column], 1)}", ha="center", va="center", fontsize=6.8, color=colour)

    axes.xaxis.tick_top()
    axes.set_xticks(range(len(columns)), [f"{HEADS[key]}\n{'obráceně' if turned else 'jak stojí'}" for key, turned in columns], fontsize=7.5)
    axes.set_yticks(range(len(MARK_PAIRS)), [f"{a} {b}" for a, b in MARK_PAIRS], fontsize=9, family=MONO)
    cell_gaps(axes, len(MARK_PAIRS), len(columns))
    figure.text(0.01, 1 - 0.32 / height, f"Ruka {sample.hand}, {FORM_NAMES[sample.form]}: kde v textu leží dvojice značek z prstenců 1 a 3", fontsize=12, fontweight="bold", color=INK)
    draw_scale(figure, height)
    figure.text(0.01, 0.12 / height, f"„Jak stojí“: první značka je první z dvojice glyfů. Bez barvy: viděno i čekáno méně než {FLOOR}krát. d o a o l jsou z trojice d o l.", fontsize=7.5, color=SECOND)
    figure.savefig(path, dpi=DPI)
    plt.close(figure)


def draw_signs_in_words(sample: Sample, rings: list[Ring], path: Path) -> None:
    cell = (WIDTH - LEFT - RIGHT) / max(len(ring.places) for ring in rings)
    tall = 0.34
    height = TITLE + len(rings) * (HEAD + tall * len(ROLES)) + 0.5
    figure = plt.figure(figsize=(WIDTH, height), facecolor=SURFACE)
    top = height - TITLE
    for ring in rings:
        top -= HEAD
        totals = [sum(sample.roles[sign, role] for role in ROLES) if sign else 0 for sign in ring.signs]
        shares = np.array([[sample.roles[sign, role] / total if sign in sample.written() else np.nan for sign, total in zip(ring.signs, totals)] for role in ROLES])
        axes = figure.add_axes((LEFT / WIDTH, (top - tall * len(ROLES)) / height, cell * len(ring.places) / WIDTH, tall * len(ROLES) / height))
        axes.imshow(np.ma.masked_invalid(shares), cmap=AMOUNT, vmin=0, vmax=1, aspect="auto", interpolation="nearest")
        for row, column in np.ndindex(*shares.shape):
            if not np.isnan(shares[row, column]):
                axes.text(column, row, f"{shares[row, column] * 100:.0f}", ha="center", va="center", fontsize=min(7.0, cell * 72 * 0.42), color="#ffffff" if shares[row, column] > 0.55 else INK)

        axes.xaxis.tick_top()
        axes.set_xticks(range(len(ring.places)), [f"{label}\n{total or ''}" for label, total in zip(ring.places, totals)], fontsize=min(8.0, cell * 72 * 0.36), family=MONO, rotation=0 if len(ring.places) < 20 else 90)
        axes.set_yticks(range(len(ROLES)), ROLES, fontsize=8)
        axes.set_title(f"{ring.name}: místa v pořadí prstence, pod znakem kolikrát ho ruka píše", fontsize=10, loc="left", pad=44 if len(ring.places) >= 20 else 30, color=INK)
        cell_gaps(axes, len(ROLES), len(ring.places))
        axes.set_facecolor(BAND)
        top -= tall * len(ROLES)

    figure.text(0.01, 1 - 0.32 / height, f"Ruka {sample.hand}, {FORM_NAMES[sample.form]}: kde ve slově stojí znaky kola (% výskytů znaku)", fontsize=12, fontweight="bold", color=INK)
    figure.text(0.01, 0.12 / height, "Šedě: číslovaný znak, slovo, nebo znak, který ruka skoro nepíše. Tmavší modrá = větší díl výskytů znaku.", fontsize=7.5, color=SECOND)
    figure.savefig(path, dpi=DPI)
    plt.close(figure)


def draw_wheel_words(sample: Sample, found: list[tuple[str, Word]], path: Path) -> None:
    """
    The words of the wheel in two columns, every word with its start, core and ending in a cell coloured by
    how often the hand writes that part.
    """
    by_part = list(sample.parts().values())
    tallest = max(max(counts.values()) for counts in by_part)
    half = (len(found) + 1) // 2
    line = 0.24
    height = TITLE + 0.4 + half * line + 0.75
    figure = plt.figure(figsize=(WIDTH, height), facecolor=SURFACE)
    axes = figure.add_axes((0, 0, 1, 1))
    axes.set_xlim(0, WIDTH)
    axes.set_ylim(0, height)
    axes.axis("off")
    for block in range(2):
        left = 0.15 + block * 4.95
        y = height - TITLE - 0.2
        for x, name in ((0, "kde"), (1.05, "slovo"), (2.05, "začátek"), (2.95, "jádro"), (3.85, "koncovka")):
            axes.text(left + x, y, name, fontsize=8, color=SECOND, va="center")
        for place, (where, word) in enumerate(found[block * half : (block + 1) * half]):
            y = height - TITLE - 0.4 - (place + 0.5) * line
            axes.text(left, y, where, fontsize=7.5, color=SECOND, va="center")
            axes.text(left + 1.05, y, "".join(word), fontsize=8.5, family=MONO, color=INK, va="center", fontweight="bold" if sample.words["".join(word)] else "normal")
            for x, piece, counts in zip((2.05, 2.95, 3.85), cut(word), by_part):
                amount = np.log1p(counts[piece]) / np.log1p(tallest)
                axes.add_patch(Rectangle((left + x, y - line / 2 + 0.015), 0.86, line - 0.03, color=AMOUNT(amount) if counts[piece] else SURFACE, ec=MUTED if not counts[piece] else "none", linewidth=0.6))
                axes.text(left + x + 0.05, y, f"{piece} {counts[piece]}", fontsize=7.5, family=MONO, va="center", color="#ffffff" if amount > 0.6 else INK)

    axes.text(0.1, height - 0.32, f"Slova kola f57v po částech a kolikrát tu část píše ruka {sample.hand} ({FORM_NAMES[sample.form]}, {sum(sample.words.values())} slov)", fontsize=12, fontweight="bold", color=INK)
    axes.text(0.1, 0.42, "Tmavší modrá = část, kterou ruka píše častěji (měřítko po řádech). Bílé políčko s rámečkem: tu část ruka v textu nemá ani jednou.", fontsize=7.5, color=SECOND)
    axes.text(0.1, 0.2, "Tučně: celé slovo stojí i v textu ruky. Rozklad podle word_parts; slovo s neobvyklým začátkem (l-, r-, v-) má všechno před koncovkou v jádru.", fontsize=7.5, color=SECOND)
    figure.savefig(path, dpi=DPI)
    plt.close(figure)


def tidy(axes: plt.Axes) -> None:
    axes.set_facecolor(SURFACE)
    axes.tick_params(length=0, labelsize=8, colors=INK)
    for name, spine in axes.spines.items():
        spine.set_visible(name == "left")
        spine.set_color("#c3c2b7")


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


def percent(share: float) -> str:
    return f"{czech(share * 100, 1)} %"


@dataclass
class Names:
    title: str
    short: str
    tag: str
    rows: str
    columns: str


@dataclass
class Table:
    """
    The pairs of one transition with the counts of their rows and columns; what is expected of a cell is the
    product of the shares of its row and column in the whole table.
    """

    counts: Counter
    rows: Counter = field(default_factory=Counter)
    columns: Counter = field(default_factory=Counter)
    total: float = 0

    def __post_init__(self) -> None:
        for (row, column), count in self.counts.items():
            self.rows[row] += count
            self.columns[column] += count
        self.total = sum(self.counts.values())

    def seen(self, rows: list[str], columns: list[str]) -> np.ndarray:
        return np.array([[self.counts[row, column] for column in columns] for row in rows], dtype=float).reshape(len(rows), len(columns))

    def expected(self, rows: list[str], columns: list[str]) -> np.ndarray:
        return np.outer([self.rows[row] for row in rows], [self.columns[column] for column in columns]) / max(self.total, 1)


@dataclass
class Cell:
    row: str
    column: str
    seen: int
    expected: float

    @property
    def surplus(self) -> float:
        return (self.seen - self.expected) / np.sqrt(self.expected)


@dataclass
class Sample:
    """
    The text of one hand in one form of the corpus, counted.
    """

    hand: str
    form: str
    paragraphs: int
    lines: int
    words: Counter
    tables: dict[str, Table]
    on_wheel: dict[str, Table]
    roles: Counter
    bits: dict[str, float]

    def parts(self) -> dict[str, Counter]:
        return {"Začátky": self.tables["prefix_core"].rows, "Jádra": self.tables["prefix_core"].columns, "Koncovky": self.tables["core_ending"].columns}

    def written(self) -> set[str]:
        """
        The signs the hand writes USED times and more and the corpus does not take for noise, f and p as one.
        """
        totals: Counter = Counter()
        for (sign, _), count in self.roles.items():
            totals[sign] += count
        return {sign for sign, count in totals.items() if count >= USED and sign not in corpus.RARE}


@dataclass
class Ring:
    name: str
    tag: str
    places: list[str]
    signs: list[str | None]


@dataclass
class Panel:
    title: str
    table: Table
    rows: list[str]
    columns: list[str]


@dataclass
class Diagonal:
    signs: int
    on_ring: float
    step: int
    best: float
    dealt_best: float
    as_good_best: float
    band: float
    dealt_band: float
    as_good_band: float
    carried: str
    band_carried: str


TABLES = {
    "prefix_core": Names("začátek → jádro", "začátek a jádro", "zacatek_jadro", "začátek slova", "jádro téhož slova"),
    "core_ending": Names("jádro → koncovka", "jádro a koncovka", "jadro_koncovka", "jádro slova", "koncovka téhož slova"),
    "prefix_ending": Names("začátek → koncovka", "začátek a koncovka", "zacatek_koncovka", "začátek slova", "koncovka téhož slova"),
    "inside": Names("glyf → další glyf uvnitř slova", "sousední glyfy uvnitř slova", "uvnitr", "glyf", "glyf hned za ním v témže slově"),
    "edges": Names("první glyf slova → poslední glyf téhož slova", "kraje slova", "kraje", "první glyf slova", "poslední glyf téhož slova"),
    "ending_prefix": Names("koncovka → začátek dalšího slova v řádku", "koncovka a začátek dalšího slova", "koncovka_zacatek", "koncovka slova", "začátek dalšího slova v řádku"),
    "seam": Names("šev: poslední glyf → první glyf dalšího slova v řádku", "šev", "sev", "poslední glyf slova", "první glyf dalšího slova v řádku"),
    "line_ending_prefix": Names("přes konec řádku: koncovka → začátek prvního slova dalšího řádku", "koncovka a začátek přes konec řádku", "radek_koncovka_zacatek", "koncovka posledního slova řádku", "začátek prvního slova dalšího řádku"),
    "line_seam": Names("přes konec řádku: poslední glyf řádku → první glyf dalšího řádku", "šev přes konec řádku", "sev_radek", "poslední glyf řádku", "první glyf dalšího řádku"),
}
PLACES = {"seam": "šev", "inside": "uvnitř slova, hned za sebou", "edges": "kraje téhož slova", "line_seam": "šev přes konec řádku"}
HEADS = {"seam": "šev\nmezi slovy", "inside": "uvnitř slova\nhned za sebou", "edges": "kraje\ntéhož slova", "line_seam": "šev přes\nkonec řádku"}
FIGURES = {"uvnitr": "části uvnitř slova", "glyfy": "glyfy uvnitř slova", "mezi": "mezi slovy v řádku", "radek": "přes konec řádku"}


if __name__ == "__main__":
    main()
