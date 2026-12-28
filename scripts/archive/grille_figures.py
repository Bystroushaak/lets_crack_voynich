"""
Figures of the turning grille for docs/archiv/hypotezy_agenti/mechanismus.md (group f), written as svg into images/stroje/.

The four machines of scripts/machines_grille.py as things one can hold: the grille with its windows and the
marked corner, the square under it in the four positions with what is written in each, and the square copied out
by rows. Everything drawn is computed by the functions of machines_grille.py with the same windows as in its
printed examples. And two charts of scripts/grille_test.py from grille_test_profiles.json: the folded profiles
(a text written through a grille at the right and at a wrong period, the manuscript at its best period) and
the periodograms.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/grille_figures.py
"""

from __future__ import annotations

import json
import random
from pathlib import Path
from figure_parts import INK
from figure_parts import svg
from figure_parts import BLUE
from figure_parts import MARK
from figure_parts import PALE
from figure_parts import RUST
from figure_parts import SOFT
from figure_parts import WOOD
from figure_parts import text
from figure_parts import GREEN
from figure_parts import arrow
from lm_gain import read_text
from figure_parts import polygon
from figure_parts import turning
from cipher_family import onset
from cipher_family import halves
from cipher_family import OUTPUT
from cipher_family import VOWELS
from cipher_family import ranking
from syllable_id import syllabify
from machines_grille import LONG
from machines_grille import SHORT
from machines_grille import grille
from machines_grille import pieces
from machines_grille import filling
from machines_grille import through
from machines_grille import REFERENCE
from machines_grille import positions
from machines_grille import tables_of
from machines_grille import back_through
from machines_grille import halves_order
from machines_grille import syllable_words

OUT = Path("../images/stroje")
SQUARE_TURNS = ("poloha 1", "poloha 2: otočeno o 90°", "poloha 3: otočeno o 180°", "poloha 4: otočeno o 270°")
STRIP_TURNS = ("poloha 1", "poloha 2: otočený koncem napřed", "poloha 3: obrácený rubem nahoru", "poloha 4: rubem nahoru a koncem napřed")
DEEP = "#1f5fa8"
RAMP = ("#f3f6fa", "#d5e3f3", "#a9c6e8", "#6fa0d6", "#3c78bd", "#1f4f8f")


def main() -> None:
    plain = [w for w in read_text(REFERENCE) if w]
    syllables = [s for w in plain for s in syllabify(w, VOWELS)]
    tables = tables_of([halves(s) for s in syllables][:OUTPUT])
    discs = [ranking([onset(s)[k] for s in syllables][:OUTPUT]) for k in (0, 1)]
    rng = random.Random(4)
    small, big, strip, half = grille("square", 4, 4, rng, apart=True), grille("square", 6, 6, rng, apart=True), grille("strip", 2, 8, rng, apart=True), grille("square", 4, 4, rng, apart=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "mrizka_01_ctverec_slova.svg").write_text(device("G1: čtverec 4 × 4, v každém okénku celé slovo", "square", 4, 4, small, SHORT, tables, 62, 62, SQUARE_TURNS, grille("square", 4, 4, random.Random(9), apart=True)), encoding="utf-8")
    (OUT / "mrizka_02_casti_slova.svg").write_text(halves_figure(half, discs), encoding="utf-8")
    (OUT / "mrizka_03_pasek.svg").write_text(device("G3: pásek 2 × 8 přikládaný na dva řádky, obracený a otáčený", "strip", 2, 8, strip, SHORT, tables, 66, 46, STRIP_TURNS, grille("strip", 2, 8, random.Random(9), apart=True)), encoding="utf-8")
    (OUT / "mrizka_04_velikosti.svg").write_text(sizes(small, big, tables), encoding="utf-8")
    store = Path("grille_test_profiles.json")
    if store.exists():
        kept = json.loads(store.read_text())
        (OUT / "mrizka_05_slozeni.svg").write_text(folding(kept), encoding="utf-8")
        (OUT / "mrizka_06_spektrum.svg").write_text(spectra(kept), encoding="utf-8")


def rect(x: float, y: float, w: float, h: float, fill: str = "#ffffff", stroke: str = SOFT, width: float = 0.8, opacity: float = 1.0) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" fill-opacity="{opacity}"/>'


def laid(items: list[str], x: float, y: float, rows: int, columns: int, w: float, h: float, written: dict, windows: list | None = None, corner: int | None = None, tint=None) -> None:
    """
    The square on the leaf with what is written in it and, when windows are given, the grille lying on it: the
    grille covers everything but its windows, the words just written through the windows are marked, and a
    cut corner shows which way the grille is turned.
    """
    fresh = set(windows or [])
    for r in range(rows):
        for c in range(columns):
            items.append(rect(x + c * w, y + r * h, w, h, tint(r, c) if tint else "#ffffff"))
            if (r, c) in written and (r, c) not in fresh:
                items.append(text(x + c * w + w / 2, y + r * h + h / 2 + 4, written[r, c][0], 10, mono=True))
    if windows is None:
        items.append(rect(x, y, columns * w, rows * h, "none", INK, 1.6))
        return
    for r in range(rows):
        for c in range(columns):
            if (r, c) not in fresh:
                items.append(rect(x + c * w + 1, y + r * h + 1, w - 2, h - 2, WOOD, "none", 0, 0.86))
    for r, c in fresh:
        items.append(rect(x + c * w + 3, y + r * h + 3, w - 6, h - 6, MARK if (r, c) in written else "#ffffff", RUST, 2.2))
        if (r, c) in written:
            items.append(text(x + c * w + w / 2, y + r * h + h / 2 + (0 if written[r, c][1] else 4), written[r, c][0], 10, weight="bold", mono=True))
            items.append(text(x + c * w + w / 2, y + r * h + h / 2 + 14, written[r, c][1], 9, fill=RUST))
    items.append(rect(x, y, columns * w, rows * h, "none", INK, 2))
    if corner is not None:
        cx, cy = x + (columns * w if corner in (1, 2) else 0), y + (rows * h if corner in (2, 3) else 0)
        sx, sy = (-1 if corner in (1, 2) else 1), (-1 if corner in (2, 3) else 1)
        items.append(polygon([(cx, cy), (cx + 15 * sx, cy), (cx, cy + 15 * sy)], RUST, RUST, 1))


def corners(kind: str) -> tuple[int, ...]:
    return (0, 1, 2, 3) if kind == "square" else (0, 2, 3, 1)


def wrapped(items: list[str], x: float, y: float, label: str, words: list[str], per: int, fill: str = INK) -> float:
    items.append(text(x, y, label, 12, "start", fill=SOFT))
    for k in range(0, len(words), per):
        items.append(text(x + 190, y, " ".join(words[k : k + per]), 12, "start", mono=True, fill=fill))
        y += 18
    return y + 4


def device(title: str, kind: str, rows: int, columns: int, windows: list, sentence: str, tables: tuple, w: float, h: float, names: tuple, other: list) -> str:
    size = rows * columns
    syllables = [s for word in sentence.split() for s in syllabify(word, VOWELS)][:size]
    words, _ = syllable_words(sentence.split(), None, size, tables)
    wide, high = columns * w, rows * h
    across = 4 if 4 * wide + 3 * 40 <= 1120 else 2
    width = 1200
    items = [text(width / 2, 30, title, 18, weight="bold")]
    items.append(text(40, 62, "1. Pomůcka v klidu", 14, "start", weight="bold"))
    top = 84
    laid(items, 60, top, rows, columns, w, h, {}, windows, 0)
    items.append(text(60 + wide / 2, top + high + 18, "mřížka: pergamen nebo plech, okénka vyříznutá nožem", 11, fill=SOFT))
    items.append(text(60 + wide / 2, top + high + 33, f"{len(windows)} okének, čtvrtina políček; roh se značkou vlevo nahoře", 11, fill=RUST))
    left = 60 + wide + 70
    laid(items, left, top, rows, columns, w, h, {})
    items.append(text(left + wide / 2, top + high + 18, f"čtverec na listu, {rows} × {columns} políček, prázdný", 11, fill=SOFT))
    note = left + wide + 50
    if note < 760:
        items.append(text(note, top + 14, "Tabulka slabik (vymyšlená, jako u M6 A):", 12, "start", fill=SOFT))
        for k in range(min(8, size)):
            items.append(text(note, top + 36 + k * 18, f"{syllables[k]:<5}→ {words[k]}", 12, "start", mono=True))
        items.append(text(note, top + 36 + 8 * 18 + 6, "Mřížka slova nevyrábí, jen určuje,", 12, "start", fill=SOFT))
        items.append(text(note, top + 36 + 9 * 18 + 6, "kam které přijde.", 12, "start", fill=SOFT))
    y = top + high + 62
    items.append(text(40, y, f"2. Zápis věty „{' '.join(sentence.split()[:5])} …“ krok za krokem: slova se píšou do okének po řádcích, pak se mřížka otočí", 14, "start", weight="bold"))
    y += 24
    written, k = {}, 0
    gap = (width - 80 - across * wide) / max(across - 1, 1)
    for n, position in enumerate(positions(kind, rows, columns, windows)):
        for cell in position:
            written[cell] = (words[k], syllables[k])
            k += 1
        px, py = 40 + (n % across) * (wide + gap), y + (n // across) * (high + 70)
        items.append(text(px, py + 12, names[n], 12, "start", weight="bold", fill=RUST if n else INK))
        laid(items, px, py + 20, rows, columns, w, h, dict(written), position, corners(kind)[n])
        items.append(text(px, py + high + 38, "píše se: " + " ".join(syllables[k - len(position) : k]), 11, "start", fill=SOFT))
        if n % across < across - 1 and n < 3:
            if kind == "square":
                items.append(turning(px + wide + gap / 2, py + 20 + high / 2, min(gap / 2 - 6, 26), -60, 60))
                items.append(text(px + wide + gap / 2, py + 20 + high / 2 + 46, "o 90°", 11, fill=RUST))
            else:
                items.append(arrow(px + wide + 8, py + 20 + high / 2, px + wide + gap - 8, py + 20 + high / 2))
    y += ((3 // across) + 1) * (high + 70) + 6
    items.append(text(40, y, "3. Výsledek: plný čtverec se opíše po řádcích", 14, "start", weight="bold"))
    y += 16
    laid(items, 40, y, rows, columns, w, h, written)
    order = filling(kind, rows, columns, windows)
    out = through(words, order)
    tx, ty = 40 + wide + 40, y + 20
    per = 8 if tx < 500 else 4
    ty = wrapped(items, tx, ty, "vstup (pořadí řeči):", syllables, per * 2)
    ty = wrapped(items, tx, ty, "slova podle tabulky:", words, per)
    ty = wrapped(items, tx, ty, "opsáno po řádcích:", out, per, RUST)
    ty = wrapped(items, tx, ty, "čtení zpět mřížkou:", back_through(through(syllables, order), order), per * 2)
    ty = wrapped(items, tx, ty, "jinak vyříznutá mřížka:", through(words, filling(kind, rows, columns, other)), per, SOFT)
    return svg(width, int(max(y + high, ty) + 24), items)


def halves_figure(windows: list, discs: list) -> str:
    side, w, h = 4, 62, 62
    sentence = SHORT.split()
    syllables = [s for word in sentence for s in syllabify(word, VOWELS)][:8]
    made, _ = pieces(sentence, None, 8, discs)
    tint = lambda r, c: "#eaf3fb" if c % 2 == 0 else "#edf6ea"
    width = 1200
    items = [text(width / 2, 30, "G2: čtverec 4 × 4 půlek, slovo jsou dvě půlky vedle sebe", 18, weight="bold")]
    items.append(text(40, 62, "1. Pomůcka v klidu", 14, "start", weight="bold"))
    top = 84
    laid(items, 60, top, side, side, w, h, {}, windows, 0)
    items.append(text(60 + 2 * w, top + 4 * h + 18, "mřížka se 4 okénky", 11, fill=SOFT))
    left = 60 + 4 * w + 70
    laid(items, left, top, side, side, w, h, {}, tint=tint)
    for c in range(side):
        items.append(text(left + c * w + w / 2, top - 6, "přední" if c % 2 == 0 else "zadní", 10, fill=SOFT))
    for c in (0, 2):
        items.append(rect(left + c * w, top, 2 * w, 4 * h, "none", INK, 1.6))
    items.append(text(left + 2 * w, top + 4 * h + 18, "čtverec na listu: 2 slova v řádku, každé ze dvou půlek", 11, fill=SOFT))
    note = left + 4 * w + 50
    items.append(text(note, top + 14, "Dva kotouče (vymyšlené, jako u M7 A): slabika → přední kus | zadní kus", 12, "start", fill=SOFT))
    for k, (syllable, (a, b)) in enumerate(zip(syllables, made)):
        items.append(text(note, top + 36 + k * 18, f"{syllable:<5}→ {a or '-':<4}| {b}", 12, "start", mono=True))
    items.append(text(note, top + 36 + 8 * 18 + 8, "Okénko nad levou půlkou bere další přední kus,", 12, "start", fill=SOFT))
    items.append(text(note, top + 36 + 9 * 18 + 8, "okénko nad pravou půlkou další zadní kus.", 12, "start", fill=SOFT))
    y = top + 4 * h + 62
    items.append(text(40, y, "2. Zápis „aqua vitae bis in die re…“: dvě fronty kusů, přední a zadní, každá jde do svých okének", 14, "start", weight="bold"))
    y += 24
    queue = {0: iter(made), 1: iter(made)}
    names = {0: iter(syllables), 1: iter(syllables)}
    written = {}
    gap = (width - 80 - 4 * 4 * w) / 3
    for n, position in enumerate(positions("square", side, side, windows)):
        wrote = []
        for r, c in position:
            piece = next(queue[c % 2])[c % 2]
            written[r, c] = (piece or "-", next(names[c % 2]))
            wrote.append(("přední " if c % 2 == 0 else "zadní ") + (piece or "-"))
        px = 40 + n * (4 * w + gap)
        items.append(text(px, y + 12, SQUARE_TURNS[n], 12, "start", weight="bold", fill=RUST if n else INK))
        laid(items, px, y + 20, side, side, w, h, dict(written), position, n, tint)
        items.append(text(px, y + 4 * h + 38, "; ".join(wrote), 10, "start", fill=SOFT))
        if n < 3:
            items.append(turning(px + 4 * w + gap / 2, y + 20 + 2 * h, min(gap / 2 - 6, 26), -60, 60))
    y += 4 * h + 70
    items.append(text(40, y, "3. Výsledek: půlky vedle sebe se čtou jako jedno slovo", 14, "start", weight="bold"))
    y += 16
    laid(items, 40, y, side, side, w, h, written, tint=tint)
    for c in (0, 2):
        items.append(rect(40 + c * w, y, 2 * w, 4 * h, "none", INK, 1.6))
    fronts, backs = halves_order(side, windows)
    a, b = through([u[0] for u in made], fronts), through([u[1] for u in made], backs)
    tx, ty = 40 + 4 * w + 40, y + 20
    ty = wrapped(items, tx, ty, "vstup (pořadí řeči):", syllables, 8)
    ty = wrapped(items, tx, ty, "kusy podle kotoučů:", [f"{x or '-'}|{z}" for x, z in made], 8)
    ty = wrapped(items, tx, ty, "opsáno po řádcích:", [x + z for x, z in zip(a, b)], 8, RUST)
    source = [f"{syllables[i]}+{syllables[j]}" for i, j in zip(through(list(range(8)), fronts), through(list(range(8)), backs))]
    ty = wrapped(items, tx, ty, "z kterých slabik je slovo:", source, 8, SOFT)
    items.append(text(tx, ty + 8, "Přední a zadní půlka psaného slova pocházejí z různých slabik. Čtenář se stejnou mřížkou", 12, "start"))
    items.append(text(tx, ty + 26, "čte přední kusy z levých okének a zadní z pravých, obojí v pořadí zápisu, a páruje první s prvním.", 12, "start"))
    return svg(width, int(y + 4 * h + 30), items)


def small_grille(items: list[str], x: float, y: float, side: int, windows: list, cell: float, name: str) -> None:
    items.append(rect(x, y, side * cell, side * cell, WOOD, INK, 1.6))
    for r, c in windows:
        items.append(rect(x + c * cell + 1.5, y + r * cell + 1.5, cell - 3, cell - 3, "#ffffff", RUST, 1.6))
    items.append(polygon([(x, y), (x + 12, y), (x, y + 12)], RUST, RUST, 1))
    items.append(text(x + side * cell / 2, y + side * cell + 18, name, 12, weight="bold"))
    windows_count = len(windows)
    note = f"{windows_count} okének, {side * side} slov" + (", prostřední jednou" if side % 2 else "")
    items.append(text(x + side * cell / 2, y + side * cell + 34, note, 11, fill=SOFT))


def sizes(small: list, big: list, tables: tuple) -> str:
    width = 1200
    rng = random.Random(11)
    items = [text(width / 2, 30, "G4: na každém archu mřížka jiné velikosti", 18, weight="bold")]
    items.append(text(40, 62, "1. Pomůcka v klidu: čtyři mřížky v pouzdře, na okraji archu poznámka, která platí", 14, "start", weight="bold"))
    cuts = {3: grille("square", 3, 3, rng, apart=True), 4: small, 5: grille("square", 5, 5, rng, apart=True), 6: big}
    x = 60
    for side, cell in ((3, 44), (4, 40), (5, 38), (6, 35)):
        small_grille(items, x, 84, side, cuts[side], cell, f"{side} × {side}")
        x += side * cell + 45
    for k, side in enumerate((5, 3, 6, 4, 5)):
        items.append(rect(x + 10, 84 + k * 34, 170, 28, PALE, SOFT))
        items.append(text(x + 20, 84 + k * 34 + 19, f"arch {k + 1}: mřížka {side} × {side}", 12, "start"))
    y = 84 + 6 * 35 + 70
    items.append(text(40, y, "2. Zápis: postup je stejný jako u G1, mění se jen velikost čtverce (plné čtverce po čtyřech polohách)", 14, "start", weight="bold"))
    y += 26
    bottom = y
    for side, cut, sentence, w, px in ((4, small, SHORT, 62, 40), (6, big, LONG, 62, 40 + 4 * 62 + 110)):
        size = side * side
        syllables = [s for word in sentence.split() for s in syllabify(word, VOWELS)][:size]
        words, _ = syllable_words(sentence.split(), None, size, tables)
        written, k = {}, 0
        for position in positions("square", side, side, cut):
            for cell in position:
                written[cell] = (words[k], syllables[k])
                k += 1
        items.append(text(px, y + 12, f"arch s mřížkou {side} × {side}: čtverec po čtvrté poloze", 12, "start", weight="bold"))
        laid(items, px, y + 20, side, side, w, 46, written, positions("square", side, side, cut)[3], 3)
        bottom = max(bottom, y + 20 + side * 46)
    tx = 40 + 4 * 62 + 110 + 6 * 62 + 40
    items.append(text(tx, y + 34, "Sousedé ze vstupu jsou v zápisu", 12, "start"))
    items.append(text(tx, y + 52, "od sebe různě daleko podle toho,", 12, "start"))
    items.append(text(tx, y + 70, "která mřížka na archu leží.", 12, "start"))
    y = bottom + 40
    items.append(text(40, y, "3. Výsledek a co se změní: jiný arch, jiná velikost bloku; čtenář potřebuje všechny čtyři mřížky a poznámky u archů", 14, "start", weight="bold"))
    y += 24
    for side, cut, sentence in ((4, small, SHORT), (6, big, LONG)):
        size = side * side
        words, _ = syllable_words(sentence.split(), None, size, tables)
        y = wrapped(items, 40, y, f"opsáno, mřížka {side} × {side}:", through(words, filling("square", side, side, cut)), 12, RUST)
    return svg(width, int(y + 14), items)


def shade(value: float, top: float = 8.0) -> str:
    return RAMP[min(len(RAMP) - 1, max(0, int(value / top * len(RAMP))))]


def heat(items: list[str], x: float, y: float, z: list[list[float]], wide: float, high: float, title: str, note: str) -> None:
    shifts, period = len(z), len(z[0])
    w, h = wide / period, high / shifts
    items.append(text(x, y - 24, title, 13, "start", weight="bold"))
    items.append(text(x, y - 8, note, 11, "start", fill=SOFT))
    for d in range(shifts):
        for r in range(period):
            items.append(f'<rect x="{x + r * w:.1f}" y="{y + d * h:.1f}" width="{w + 0.3:.1f}" height="{h + 0.3:.1f}" fill="{shade(z[d][r])}"/>')
    items.append(rect(x, y, wide, high, "none", SOFT, 0.8))
    for d in (1, 6, 12, 18, 24):
        if d <= shifts:
            items.append(text(x - 6, y + (d - 0.5) * h + 4, str(d), 10, "end", fill=SOFT))
    items.append(text(x - 30, y + high / 2, "posun d", 11, fill=SOFT, turn=-90))
    step = 6 if period <= 40 else 12 if period <= 100 else 24
    for r in range(0, period, step):
        items.append(text(x + (r + 0.5) * w, y + high + 14, str(r + 1), 10, fill=SOFT))
    items.append(text(x + wide / 2, y + high + 30, "místo ve čtverci (p modulo N)", 11, fill=SOFT))


def curve(items: list[str], x: float, y: float, wide: float, high: float, values: dict[str, float], title: str, top: float, marks: list[int]) -> None:
    items.append(text(x, y - 10, title, 13, "start", weight="bold"))
    periods = sorted(int(p) for p in values)
    low = min(0.0, min(values.values()))
    sx = lambda p: x + (p - periods[0]) / (periods[-1] - periods[0]) * wide
    sy = lambda v: y + high - (v - low) / (top - low) * high
    for level in (0, top / 2, top):
        items.append(f'<line x1="{x:.1f}" y1="{sy(level):.1f}" x2="{x + wide:.1f}" y2="{sy(level):.1f}" stroke="{PALE}" stroke-width="1"/>')
        items.append(text(x - 6, sy(level) + 4, f"{level:.0f}", 10, "end", fill=SOFT))
    path = " ".join(f"{sx(p):.1f},{sy(min(values[str(p)], top)):.1f}" for p in periods)
    items.append(f'<polyline points="{path}" fill="none" stroke="{DEEP}" stroke-width="2" stroke-linejoin="round"/>')
    for p in range(20, 201, 20):
        items.append(text(sx(p), y + high + 14, str(p), 10, fill=SOFT))
    for p in marks:
        items.append(f'<circle cx="{sx(p):.1f}" cy="{sy(min(values[str(p)], top)):.1f}" r="4" fill="{DEEP}" stroke="#ffffff" stroke-width="2"/>')
        items.append(text(sx(p) + 8, sy(min(values[str(p)], top)) + 4, f"N = {p}: {values[str(p)]:.1f}".replace(".", ","), 11, "start"))
    items.append(text(x + wide / 2, y + high + 30, "zkoušená velikost čtverce N", 11, fill=SOFT))
    items.append(text(x - 34, y + high / 2, "hrbolatost z", 11, fill=SOFT, turn=-90))


def strongest(kept: dict) -> dict:
    return max((row for row in kept["manuscript"] if row["view"] == "whole words"), key=lambda row: row["best"][0][1])


def folding(kept: dict) -> str:
    width = 1200
    shown = kept["text"]
    hand = strongest(kept)
    items = [text(width / 2, 30, "Skládání přes periodu: co padne na stejné místo ve čtverci, se sečte", 18, weight="bold")]
    items.append(text(40, 56, "Tmavé políčko: slovo na tomhle místě čtverce a slovo o d míst dál k sobě patří častěji, než dává náhoda (stupně po 1,3 směrodatné odchylky, nejtmavší od 6,7).", 12, "start", fill=SOFT))
    for k, color in enumerate(RAMP):
        items.append(rect(980 + k * 26, 66, 26, 12, color, "none", 0))
    items.append(text(976, 77, "0", 10, "end", fill=SOFT))
    items.append(text(980 + 6 * 26 + 4, 77, "8 a víc", 10, "start", fill=SOFT))
    heat(items, 70, 130, shown["profile"]["36"], 500, 190, "Text zapsaný mřížkou 6 × 6, složeno po N = 36 (správně)", "některá místa svítí: tam mřížka pokaždé položí sousedy ze vstupu")
    heat(items, 660, 130, shown["profile"]["35"], 500, 190, "Tentýž text, složeno po N = 35 (špatně)", "vzor se v každém bloku posune o jedno místo a rozmaže se")
    period = hand["best"][0][0]
    heat(items, 70, 420, hand["profile"], 500, 190, f"Rukopis, ruka {hand['hand']}, {MODES[hand['mode']]}, nejlepší nalezené N = {period}", f"hrbolatost z = {hand['best'][0][1]:.1f}; nic nesvítí".replace(".", ","))
    curve(items, 700, 420, 440, 190, shown["curve"], "Hrbolatost podle N: text zapsaný mřížkou 6 × 6", 90, [36, 72])
    curve(items, 110, 720, 440, 150, hand["curve"], f"Hrbolatost podle N: rukopis, ruka {hand['hand']}, {MODES[hand['mode']]}", 20, [period])
    whole = next(row for row in kept["manuscript"] if row["view"] == "whole words" and row["mode"] == "whole hand" and row["hand"] == "2")
    curve(items, 700, 720, 440, 150, whole["curve"], "Hrbolatost podle N: rukopis, ruka 2, běh přes celou ruku", 20, [whole["best"][0][0]])
    return svg(width, 930, items)


MODES = {"whole hand": "běh přes celou ruku", "page": "nový začátek na stránce", "paragraph": "nový začátek v odstavci", "line": "nový začátek na řádku"}


def spectrum_row(items: list[str], x: float, y: float, wide: float, high: float, values: list[float], title: str, top: float, period: int | None) -> None:
    items.append(text(x, y - 8, title, 13, "start", weight="bold"))
    n = len(values) - 1
    sx = lambda k: x + k / n * wide
    sy = lambda v: y + high - min(v, top) / top * high
    for level in (1, top / 2, top):
        items.append(f'<line x1="{x:.1f}" y1="{sy(level):.1f}" x2="{x + wide:.1f}" y2="{sy(level):.1f}" stroke="{PALE}" stroke-width="1"/>')
        items.append(text(x - 6, sy(level) + 4, f"{level:.0f}", 10, "end", fill=SOFT))
    bins = int(wide)
    points = []
    for b in range(bins):
        chunk = values[b * n // bins : max((b + 1) * n // bins, b * n // bins + 1)]
        points.append(f"{x + b:.1f},{sy(max(chunk)):.1f}")
    items.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{DEEP}" stroke-width="1.2"/>')
    if period:
        for k in range(1, period // 2 + 1):
            items.append(polygon([(sx(2 * n * k / period), y + high + 3), (sx(2 * n * k / period) - 3, y + high + 9), (sx(2 * n * k / period) + 3, y + high + 9)], RUST, RUST, 1))
        items.append(text(x + wide, y - 8, f"trojúhelníčky: násobky 1/{period}", 11, "end", fill=RUST))
    for cycle in (50, 25, 16, 10, 8, 6, 5, 4, 3, 2.5, 2):
        items.append(text(sx(2 * n / cycle), y + high + 24, f"{cycle:g}".replace(".", ","), 10, fill=SOFT))


def spectra(kept: dict) -> str:
    width = 1200
    items = [text(width / 2, 30, "Spektrum: táž čísla jako periodogram", 18, weight="bold")]
    items.append(text(40, 56, "Vodorovně perioda ve slovech (vlevo dlouhé, vpravo krátké), svisle výkon proti místní hladině (1 = nic). Mřížka dělá čáry na násobcích 1/N.", 12, "start", fill=SOFT))
    spectrum_row(items, 70, 100, 1080, 120, kept["text"]["periodogram"], "Text zapsaný mřížkou 6 × 6", 12, 36)
    y = 280
    for row in kept["manuscript"]:
        if row["view"] == "whole words" and row["mode"] == "whole hand":
            spectrum_row(items, 70, y, 1080, 120, row["periodogram"], f"Rukopis, ruka {row['hand']}, celá slova, běh přes celou ruku", 12, None)
            y += 180
    items.append(text(70 + 540, y - 20, "perioda ve slovech", 11, fill=SOFT))
    return svg(width, int(y), items)


if __name__ == "__main__":
    main()
