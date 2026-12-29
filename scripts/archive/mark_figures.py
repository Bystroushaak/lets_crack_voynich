"""
Figures of the ciphers built on the row of seventeen marks of f57v (M8 to M11 of
docs/archiv/hypotezy_agenti/mechanismus.md), written as svg into images/mechanismus/.

Every figure has three parts: the device at rest with its parts named, the word AQUA written step by step with
the device drawn in the position in which it is read, and the result with what another setting changes. The
devices are things a scribe could make in an afternoon: a wheel with a turning disc and four stops (M8), a
strip sliding under a fixed strip (M9), a wheel turned under a pointer (M10) and a sheet with a table and a
column of headwords (M11). Every word drawn is computed by the ciphers of cipher_marks.py and read back by
their readers before it is drawn. Which piece stands under which mark is made up; only the order of the marks
is from the page. The samples quoted in the document are printed to the output.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/mark_figures.py
"""

from __future__ import annotations

from pathlib import Path
from itertools import cycle
from cipher_marks import BACK
from cipher_marks import SIZE
from cipher_marks import TALL
from figure_parts import WOOD
from lm_gain import read_text
from cipher_marks import FRONT
from cipher_marks import STOPS
from cipher_marks import table
from figure_parts import arrow
from figure_parts import wheel
from functools import lru_cache
from collections import Counter
from cipher_marks import unpairs
from figure_parts import turning
from cipher_marks import counting
from cipher_marks import quarters
from mechanism_figures import INK
from mechanism_figures import box
from mechanism_figures import svg
from cipher_marks import HEADWORDS
from cipher_marks import headwords
from mechanism_figures import BLUE
from mechanism_figures import MARK
from mechanism_figures import PALE
from mechanism_figures import RUST
from mechanism_figures import SOFT
from mechanism_figures import text
from cipher_marks import line_marks
from mechanism_figures import GREEN
from mechanism_figures import polar
from mechanism_figures import sector
from mechanism_figures import SOURCE
from mechanism_figures import aligned
from cipher_marks import read_counting
from cipher_marks import read_quarters
from cipher_marks import read_headwords
from cipher_marks import read_line_marks

OUT = Path("../images/mechanismus")
MARKS = ["o", "l", "d", "r", "v", "x", "k", "m", "p", "✚", "t", "2", "△", "◇", "y", "c", "Ψ"]
LETTERS = "ABCDEFGILMNOPRSTU"
MERGED = {"K": "C", "Q": "C", "V": "U", "W": "U", "J": "I", "Y": "I", "X": "S", "Z": "S"}
FRONT_ORDER = "EIATUSRNOMCLPDBGF"
BACK_ORDER = "AEIUCTSRNOMGPDBLF"
FRONT_RING = tuple(FRONT[FRONT_ORDER.index(c)] for c in LETTERS)
BACK_RING = tuple(BACK[BACK_ORDER.index(c)] for c in LETTERS)
STOP_RING = [TALL[STOPS.index(i)] if i in STOPS else "" for i in range(SIZE)]
SHOWN = ["p", "o", "r", "y", "e", "ɔ"]
SECOND = "#f3b79f"
MESSAGE = "AQUA"
PHRASE = "AQUA VITAE BIS IN DIE"
CHOICES = "tkpkftkk"
LEGEND = "Značky jsou řada z f57v v jejím pořadí. ✚ △ ◇ Ψ stojí za čtyři vzácné znaky, které přepis neumí napsat písmenem; 2 je druhý tvar r."
COUNT = ["Slovo zápisu = dvě písmena vstupu: první dá přední kus, druhé zadní kus. Mezi ně se z hlavy píše počítadlo e:", "nic = slovo vstupu tu nekončí, e = končí za dvojicí, ee = končí mezi oběma písmeny, eee = druhé písmeno je jen výplň."]
SHORT = ("žádné e", "e (konec slova)", "ee (konec uvnitř)", "eee (výplň)")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    figures = {"m8_kolo_se_zastavkami": stops_figure(), "m9_pasek_radku": strip_figure(), "m10_kolo_s_ukazatelem": pointer_figure(), "m11_tabulka_s_hesly": sheet_figure()}
    for name, body in figures.items():
        (OUT / f"{name}.svg").write_text(body, encoding="utf-8")
        print(f"  {name}.svg  {len(body)} bytes")
    print(samples())


def numbers(message: str) -> list[list[int]]:
    words = [[LETTERS.index(MERGED.get(c, c)) for c in word.upper() if MERGED.get(c, c) in LETTERS] for word in message.split()]
    return [w for w in words if w]


def spelled(words: list[list[int]]) -> str:
    return " ".join("".join(LETTERS[x] for x in w) for w in words)


def duo(step: tuple) -> str:
    return LETTERS[step[2]] + ("" if step[4] == 3 else LETTERS[step[3]])


def shown(piece: str) -> str:
    return piece or "∅"


def by_quarters(message: str, choices: str = CHOICES, stop: int = 0) -> list[tuple]:
    chosen = cycle(choices)
    made = quarters(numbers(message), lambda: next(chosen), FRONT_RING, BACK_RING, stop)
    assert unpairs(read_quarters([step[0] for step in made], FRONT_RING, BACK_RING, stop)) == numbers(message)
    return made


def by_line_marks(message: str, row: int = 0) -> list[tuple]:
    made = line_marks(numbers(message), FRONT_RING, BACK_RING, row * 10)
    assert unpairs(read_line_marks([step[0] for step in made], FRONT_RING, BACK_RING, row * 10)) == numbers(message)
    return made


def by_counting(message: str, start: int = 0, last: int = SIZE - 1) -> list[tuple]:
    made = counting(numbers(message), FRONT_RING, BACK_RING, start, 10, last)
    assert unpairs(read_counting([step[0] for step in made], FRONT_RING, BACK_RING, start, 10, last)) == numbers(message)
    return made


@lru_cache(maxsize=None)
def column(without: tuple[str, ...] = ()) -> tuple[tuple[tuple, str, str], ...]:
    """
    The column of headwords: the commonest words of the Latin herbal, each with a word of f66r or f57v.
    """
    seen = Counter(w for w in read_text(SOURCE) if w not in without)
    out = {}
    for word, _ in seen.most_common():
        key = tuple(x for w in numbers(word) for x in w)
        if len(key) > 1 and key not in out:
            out[key] = (key, word, HEADWORDS[len(out)])
        if len(out) == len(HEADWORDS):
            return tuple(out.values())
    raise ValueError(SOURCE)


def book(without: tuple[str, ...] = ()) -> dict[tuple, str]:
    return {key: code for key, _, code in column(without)}


def by_headwords(message: str, without: tuple[str, ...] = ()) -> list[tuple]:
    made = headwords(numbers(message), book(without), FRONT_RING, BACK_RING)
    assert read_headwords([step[0] for step in made], book(without), FRONT_RING, BACK_RING) == numbers(message)
    return made


def by_table(message: str) -> list[tuple]:
    made = table(numbers(message), FRONT_RING, BACK_RING)
    assert unpairs([step[2:5] for step in made]) == numbers(message)
    return made


def count_note(n: int) -> str:
    return ("slovo vstupu tu nekončí: žádné e", "za dvojicí končí slovo vstupu: e", "mezi písmeny končí slovo vstupu: ee", "druhé písmeno je výplň: eee")[n]


def part(items: list[str], y: float, title: str) -> float:
    items.append(f'<line x1="20" y1="{y - 20:.1f}" x2="980" y2="{y - 20:.1f}" stroke="{PALE}" stroke-width="2"/>')
    items.append(text(20, y, title, 16, "start", "bold"))
    return y + 14


def lines(items: list[str], x: float, y: float, values: list[str], size: int = 13, fill: str = INK, gap: int = 20) -> float:
    for k, value in enumerate(values):
        items.append(text(x, y + gap * k, value, size, "start", "bold" if value.startswith("=") else "normal", fill))
    return y + gap * len(values)


def swatch(items: list[str], x: float, y: float, fill: str, values: list[str]) -> float:
    items.append(box(x, y - 11, 14, 14, fill, SOFT, 1))
    return lines(items, x + 24, y, values) + 6


def pick(items: list[str], cx: float, cy: float, ring: dict, index: int, fill: str = SECOND) -> None:
    labels = ring["labels"]
    step = 360 / len(labels)
    centre = (index - ring.get("offset", 0)) * step
    items.append(sector(cx, cy, ring["inner"], ring["outer"], centre - step / 2, centre + step / 2, fill, INK, 1.6))
    x, y = polar(cx, cy, (ring["inner"] + ring["outer"]) / 2, centre)
    size = ring.get("size", 12)
    if ring["outer"] - ring["inner"] < 9 * len(labels[index]):
        items.append(text(x, y, labels[index], size, weight="bold", mono=True, turn=centre - 90 if centre % 360 <= 180 else centre + 90))
    else:
        items.append(text(x, y + size / 3, labels[index], size, weight="bold", mono=True))


def stops_wheel(items: list[str], cx: float, cy: float, stop: int, first: int | None = None, second: int | None = None, turned: bool = False) -> float:
    turn = STOPS[stop]
    rings = [
        {"labels": MARKS, "inner": 154, "outer": 176, "size": 12},
        {"labels": list(LETTERS), "inner": 134, "outer": 154, "fill": PALE, "picked": first, "size": 13},
        {"labels": [shown(p) for p in FRONT_RING], "inner": 88, "outer": 132, "fill": BLUE, "offset": turn, "picked": None if first is None else (first + turn) % SIZE, "size": 11},
        {"labels": list(BACK_RING), "inner": 60, "outer": 88, "fill": GREEN, "offset": turn, "size": 11},
        {"labels": STOP_RING, "inner": 44, "outer": 60, "fill": WOOD, "offset": turn, "picked": turn, "size": 12},
    ]
    bottom = wheel(items, cx, cy, rings)
    if second is not None:
        pick(items, cx, cy, rings[1], second)
        pick(items, cx, cy, rings[3], (second + turn) % SIZE)
    if turned:
        items.append(turning(cx, cy, 27, 325, 215))
    return bottom


def stops_figure() -> str:
    made = by_quarters(MESSAGE)
    items = [text(500, 30, "M8: kolo se čtyřmi zastávkami, přepíná vysoký znak", 20, weight="bold")]
    items.append(text(500, 54, "Řada sedmnácti značek je abeceda. Čtyři opakování řady na f57v jsou tu čtyři polohy téhož kotouče, tedy čtyři abecedy.", 13, fill=SOFT))
    y = part(items, 96, "1. Pomůcka: pevný kruh a na něm otočný kotouč")
    bottom = stops_wheel(items, 205, y + 215, 0)
    x, row = 430, y + 40
    row = swatch(items, x, row, "#ffffff", ["Pevný kruh: sedmnáct značek a pod každou jedno písmeno.", "Abeceda má 17 písmen: K a Q se píšou C, V jako U, J a Y jako I,", "X a Z jako S, H se nepíše."])
    row = swatch(items, x, row, BLUE, ["Kotouč, modrý kruh: přední kusy slova (∅ = žádný)."])
    row = swatch(items, x, row, GREEN, ["Kotouč, zelený kruh: zadní kusy slova."])
    row = swatch(items, x, row, WOOD, ["Kotouč, vnitřní kruh: čtyři zastávky k, t, p, f. Kotouč stojí vždy tak,", "že jedna z nich je pod ukazatelem."])
    row = lines(items, x, row + 8, ["Vyrobí se ze dvou kruhů pergamenu nebo tenkého dřeva na jednom čepu.", "Pohyblivá část je jedna: kotouč."], 13, RUST)
    row = lines(items, x, row + 12, ["Slovo zápisu = dvě písmena vstupu: první dá přední kus, druhé zadní kus.", "Mezi ně se z hlavy píše počítadlo e: nic = slovo vstupu tu nekončí,", "e = končí za dvojicí, ee = končí mezi oběma písmeny,", "eee = druhé písmeno je jen výplň."])
    lines(items, x, row + 12, ["Vysoký znak v předním kusu (na kole psaný k) smí písař napsat jako", "k, t, p nebo f. Kterou podobu napíše, na té zastávce se čte další slovo."])
    y = part(items, bottom + 50, f"2. Zápis slova {MESSAGE}: píše se A C U A, tedy dvojice AC a UA")
    for n, step in enumerate(made):
        word, _, a, b, count, stop, tall = step
        cx = 250 + 500 * n
        items.append(text(cx, y + 22, f"{n + 1}. slovo: dvojice {duo(step)}, kotouč na zastávce {TALL[stop]}", 15, weight="bold"))
        low = stops_wheel(items, cx, y + 252, stop, a, b, n > 0)
        piece = FRONT_RING[(a + STOPS[stop]) % SIZE]
        notes = [
            f"① {LETTERS[a]} na pevném kruhu (žluté), pod ním na kotouči přední kus {shown(piece)}.",
            f"② {LETTERS[b]} na pevném kruhu (růžové), pod ním zadní kus {BACK_RING[(b + STOPS[stop]) % SIZE]}.",
            f"③ Počítadlo: {count_note(count)}.",
            f"④ Vysoký znak píše písař jako {tall}." if tall else "④ Přední kus nemá vysoký znak, kotouč zůstane stát.",
            f"= {word}",
        ]
        if tall and n < len(made) - 1:
            notes.insert(4, f"     Před dalším slovem otočí kotouč na zastávku {tall}.")
        lines(items, cx - 225, low + 18, notes)
    y = part(items, y + 252 + 176 + 12 + 18 + 20 * 6 + 36, "3. Výsledek a co se změní")
    y = aligned(items, y + 4, [("dvojice písmen", [duo(s) for s in made], False, "#ffffff"), ("zastávka", [TALL[s[5]] for s in made], False, WOOD), ("zápis", [s[0] for s in made], True, MARK)])
    y += 34
    items.append(text(20, y, "Jiná volba písaře v prvním slově: druhé slovo se čte na jiné zastávce a vyjde jinak", 14, "start", "bold"))
    rows = [("dvojice písmen", [duo(s) for s in made], False, "#ffffff")]
    for tall, fill in zip(TALL, (MARK, GREEN, BLUE, PALE)):
        rows.append((f"písař napíše {tall}", [s[0] for s in by_quarters(MESSAGE, tall + "k")], True, fill))
    y = aligned(items, y + 12, rows)
    y += 34
    long = by_quarters(PHRASE)
    items.append(text(20, y, f"Delší ukázka: {PHRASE} (písař střídá vysoké znaky po svém)", 14, "start", "bold"))
    y = aligned(items, y + 12, [("dvojice písmen", [duo(s) for s in long], False, "#ffffff"), ("zastávka", [TALL[s[5]] for s in long], False, WOOD), ("zápis", [s[0] for s in long], True, MARK)])
    y = lines(items, 20, y + 26, ["Čtení zpět: vysoký znak minulého slova řekne zastávku. Kotouč se na ni otočí, přední kus se najde v modrém kruhu a zadní v zeleném;", "nad nimi stojí na pevném kruhu obě písmena.", LEGEND, "Které písmeno a který kus stojí pod kterou značkou, je vymyšlené. Z f57v je jen pořadí značek a to, že se řada opakuje čtyřikrát."], 12, SOFT)
    return svg(1000, int(y + 4), items)


def strips(items: list[str], y: float, stop: int, first: int | None = None, second: int | None = None, moved: bool = False) -> float:
    """
    The fixed strip with the marks and the letters and under it the sliding strip of front pieces, back pieces
    and the six stops; the strip is drawn pulled to the left by the number of the stop.
    """
    cell, left = 35, 205
    items.append(f'<rect x="{left - 8}" y="{y:.1f}" width="{SIZE * cell + 16}" height="48" fill="{WOOD}" stroke="{SOFT}"/>')
    for i in range(SIZE):
        fill = MARK if i == first else SECOND if i == second else "#ffffff"
        items.append(box(left + i * cell, y + 5, cell, 38, fill, INK, 1.6 if i in (first, second) else 0.8))
        items.append(text(left + i * cell + cell / 2, y + 19, MARKS[i], 11, fill=SOFT, mono=True))
        items.append(text(left + i * cell + cell / 2, y + 37, LETTERS[i], 14, weight="bold"))
    for j in range(SIZE + len(SHOWN) - 1):
        at = j - stop
        x = left + at * cell
        inside = 0 <= at < SIZE
        for row, ring, colour, chosen in ((0, FRONT_RING, BLUE, first), (1, BACK_RING, GREEN, second)):
            here = inside and at == chosen
            fill = (MARK if row == 0 else SECOND) if here else colour if inside else "#f4f6f8"
            items.append(box(x, y + 54 + 26 * row, cell, 26, fill, INK if here else SOFT, 1.6 if here else 0.8))
            items.append(text(x + cell / 2, y + 71 + 26 * row, shown(ring[j % SIZE]), 10, weight="bold" if here else "normal", fill=INK if inside else SOFT, mono=True))
        if j < len(SHOWN):
            items.append(box(x, y + 106, cell, 22, MARK if j == stop else WOOD, INK if j == stop else SOFT, 1.6 if j == stop else 0.8))
            items.append(text(x + cell / 2, y + 122, SHOWN[j] + (f" {j}" if j else ""), 11, weight="bold" if j == stop else "normal", mono=True))
    items.append(arrow(left + cell / 2, y + 150, left + cell / 2, y + 131))
    items.append(text(left + cell / 2 + 10, y + 150, "ryska: značka řádku", 11, "start", fill=RUST))
    for chosen in (first, second):
        if chosen is not None:
            items.append(arrow(left + chosen * cell + cell / 2, y - 18, left + chosen * cell + cell / 2, y - 2))
    if moved:
        items.append(arrow(left + SIZE * cell - 20, y + 142, left + SIZE * cell - 20 - 35 * 3, y + 142))
        items.append(text(left + SIZE * cell - 20 - 35 * 3 - 8, y + 146, "pásek se posune o jedno políčko doleva", 11, "end", fill=RUST))
    items.append(text(left - 16, y + 30, "pevný pásek", 11, "end", fill=SOFT))
    return y + 158


def strip_figure() -> str:
    row = 2
    made = by_line_marks(MESSAGE, row)
    items = [text(500, 30, "M9: posuvný pásek, značka před řádkem je jeho poloha", 20, weight="bold")]
    items.append(text(500, 54, "Sloupec před řádky na f49v opakuje šest značek a u pěti z nich stojí číslice 1 až 5. Tady je to poloha pásku pro ten řádek.", 13, fill=SOFT))
    y = part(items, 96, "1. Pomůcka: pevný pásek a pod ním posuvný")
    y = strips(items, y + 26, 0)
    y = swatch(items, 40, y + 16, "#ffffff", ["Pevný pásek: sedmnáct značek řady a pod každou jedno písmeno.", "Abeceda má 17 písmen: K a Q se píšou C, V jako U, J a Y jako I, X a Z jako S, H se nepíše."])
    y = swatch(items, 40, y, BLUE, ["Posuvný pásek, horní řada: přední kusy slova (∅ = žádný). Dolní zelená řada: zadní kusy.", "Pásek je o pět políček delší a začátek se na něm opakuje."])
    y = swatch(items, 40, y, WOOD, ["Posuvný pásek, spodní okraj: šest značek ze sloupce f49v, p a pak o, r, y, e, ɔ s číslicemi 1 až 5.", "Ta, která stojí u rysky, platí pro celý řádek."])
    y = lines(items, 40, y + 4, ["Vyrobí se ze dvou proužků pergamenu, užší se provlékne dvěma zářezy v širším. Pohyblivá část je jedna: posuvný pásek."], 13, RUST)
    y = lines(items, 40, y + 6, COUNT)
    y = part(items, y + 34, f"2. Zápis slova {MESSAGE} (A C U A, dvojice AC a UA) na začátku třetího řádku odstavce")
    items.append(text(20, y + 16, f"Nový řádek: pásek se posune k další značce, tady ke značce {SHOWN[row]} ({row}). Značka se napíše jako první znak řádku.", 14, "start", "bold"))
    y = strips(items, y + 50, row, moved=True)
    for n, step in enumerate(made):
        word, _, a, b, count, stop, mark = step
        items.append(text(20, y + 24, f"{n + 1}. slovo: dvojice {duo(step)}", 14, "start", "bold"))
        y = strips(items, y + 58, stop, a, b)
        notes = [
            f"① {LETTERS[a]} na pevném pásku (žluté), pod ním přední kus {shown(FRONT_RING[(a + stop) % SIZE])}.   ② {LETTERS[b]} (růžové), pod ním zadní kus {BACK_RING[(b + stop) % SIZE]}.   ③ Počítadlo: {count_note(count)}.",
            f"= {word}" + (f"   (první znak {mark} je značka řádku)" if mark else ""),
        ]
        y = lines(items, 20, y + 14, notes)
    y = part(items, y + 34, "3. Výsledek a co se změní")
    y = aligned(items, y + 4, [("dvojice písmen", [duo(s) for s in made], False, "#ffffff"), ("zápis", [s[0] for s in made], True, MARK)])
    y += 34
    items.append(text(20, y, f"Totéž slovo {MESSAGE} na začátku každého ze šesti řádků: s polohou pásku se mění oba kusy", 14, "start", "bold"))
    rows = [("řádek začíná", [f"{SHOWN[k]}" + (f" ({k})" if k else "") for k in range(len(SHOWN))], False, WOOD)]
    for n in range(len(made)):
        rows.append((f"{n + 1}. slovo", [by_line_marks(MESSAGE, k)[n][0] for k in range(len(SHOWN))], True, MARK if n == 0 else GREEN))
    y = aligned(items, y + 12, rows)
    y += 34
    long = by_line_marks(PHRASE, 0)
    other = by_line_marks(PHRASE, 3)
    items.append(text(20, y, f"Delší ukázka: {PHRASE} jako začátek řádku se značkou p a se značkou y", 14, "start", "bold"))
    y = aligned(items, y + 12, [("dvojice písmen", [duo(s) for s in long], False, "#ffffff"), ("řádek p", [s[0] for s in long], True, MARK), ("řádek y (3)", [s[0] for s in other], True, GREEN)])
    y = lines(items, 20, y + 26, ["Čtení zpět: první znak řádku řekne polohu pásku. Přední kus slova se najde v modré řadě, zadní v zelené; nad nimi stojí obě písmena.", "Značku ɔ přepis nezná, v zápisu za ni stojí s. Šest značek a číslice 1 až 5 jsou ze sloupce na f49v.", LEGEND, "Které písmeno a který kus stojí pod kterou značkou, je vymyšlené. Že značka řádku znamená posun právě o svou číslici, je taky jen návrh."], 12, SOFT)
    return svg(1000, int(y + 4), items)


def pointer_wheel(items: list[str], cx: float, cy: float, under: int, ring: int | None = None, moved: bool = False) -> float:
    rings = [
        {"labels": MARKS, "inner": 122, "outer": 142, "offset": under, "size": 12},
        {"labels": [shown(p) for p in FRONT_RING], "inner": 84, "outer": 122, "fill": BLUE, "offset": under, "picked": under if ring == 0 else None, "size": 11},
        {"labels": list(BACK_RING), "inner": 54, "outer": 84, "fill": GREEN, "offset": under, "picked": under if ring == 1 else None, "size": 11},
    ]
    bottom = wheel(items, cx, cy, rings)
    pick(items, cx, cy, rings[0], under, MARK if ring is not None else "#ffffff")
    if moved:
        items.append(turning(cx, cy, 150, 44, 13))
    return bottom


def pointer_figure() -> str:
    made = by_counting(MESSAGE)
    items = [text(500, 30, "M10: značky jako číslice, kolo se točí dál od místa, kde stojí", 20, weight="bold")]
    items.append(text(500, 54, "Písmeno je počet kroků po řadě sedmnácti. Kolo se před každým písmenem pootočí o tolik značek a pod ukazatelem se čte kus slova.", 13, fill=SOFT))
    y = part(items, 96, "1. Pomůcka: jedno kolo a pevný ukazatel")
    bottom = pointer_wheel(items, 190, y + 190, SIZE - 1)
    x, row = 400, y + 36
    row = swatch(items, x, row, "#ffffff", ["Vnější kruh kola: řada sedmnácti značek. Řada je i počítadlo:", "kolikátá značka, tolikáté písmeno, tolik kroků."])
    row = swatch(items, x, row, BLUE, ["Modrý kruh: přední kusy slova (∅ = žádný)."])
    row = swatch(items, x, row, GREEN, ["Zelený kruh: zadní kusy slova."])
    row = lines(items, x, row + 6, ["Vyrobí se z jednoho kruhu pergamenu nebo dřeva na čepu a z ukazatele", "na podložce. Pohyblivá část je jedna: kolo."], 13, RUST)
    row = lines(items, x, row + 10, ["Na začátku řádku stojí pod ukazatelem poslední značka řady (Ψ).", "První písmeno dvojice: otoč o tolik značek, čti přední kus.", "Druhé písmeno: otoč dál o tolik značek, čti zadní kus.", "Kolo se nevrací. Další slovo začíná tam, kde tohle skončilo."])
    lines(items, x, row + 10, ["Mezi oba kusy se z hlavy píše počítadlo e: nic = slovo vstupu", "tu nekončí, e = končí za dvojicí, ee = končí mezi oběma písmeny,", "eee = druhé písmeno je jen výplň."])
    y = aligned(items, bottom + 26, [("značka", MARKS, True, "#ffffff"), ("písmeno", list(LETTERS), False, PALE), ("kroků", [str(i + 1) for i in range(SIZE)], False, "#ffffff")])
    y = part(items, y + 50, f"2. Zápis slova {MESSAGE}: A C U A, tedy kroky {', '.join(str(x + 1) for w in numbers(MESSAGE) for x in w)}")
    reads = [(n, half, step) for n, step in enumerate(made) for half in (0, 1)]
    for k, (n, half, step) in enumerate(reads):
        word, _, a, b, count, last, first, second = step
        cx, top = 165 + 500 * (k % 2), y + 10 + 362 * (k // 2)
        letter, under, before = (a, first, last) if half == 0 else (b, second, first)
        items.append(text(cx + 70, top + 14, f"{k + 1}. písmeno: {LETTERS[letter]}, {letter + 1} {'krok' if letter == 0 else 'kroky' if letter < 4 else 'kroků'}", 15, weight="bold"))
        pointer_wheel(items, cx, top + 200, under, half, True)
        notes = [f"Kolo stálo na značce {MARKS[before]}.", f"Otoč o {letter + 1}: pod ukazatelem", f"je značka {MARKS[under]}.", f"{'Přední' if half == 0 else 'Zadní'} kus: {shown((FRONT_RING if half == 0 else BACK_RING)[under])}"]
        if half:
            notes += ["", "Počítadlo:", SHORT[count], f"= {word}"]
        lines(items, cx + 160, top + 150, notes, 12)
    y = part(items, y + 10 + 362 * 2 + 30, "3. Výsledek a co se změní")
    y = aligned(items, y + 4, [("dvojice písmen", [duo(s) for s in made], False, "#ffffff"), ("kolo stálo na", [MARKS[s[5]] for s in made], True, PALE), ("zápis", [s[0] for s in made], True, MARK)])
    y += 34
    items.append(text(20, y, f"Totéž slovo {MESSAGE} uprostřed řádku: záleží na tom, kde kolo po minulém slově stojí", 14, "start", "bold"))
    starts = (SIZE - 1, 3, 8, 14)
    rows = [("kolo stálo na", [MARKS[k] + (" (začátek řádku)" if k == SIZE - 1 else "") for k in starts], False, PALE)]
    for n in range(len(made)):
        rows.append((f"{n + 1}. slovo", [by_counting(MESSAGE, 1, k)[n][0] for k in starts], True, MARK if n == 0 else GREEN))
    y = aligned(items, y + 12, rows)
    y += 34
    long = by_counting(PHRASE)
    plain = by_table(PHRASE)
    items.append(text(20, y, f"Delší ukázka: {PHRASE}; pod tím totéž bez otáčení (každé písmeno čtené od začátku řady)", 14, "start", "bold"))
    y = aligned(items, y + 12, [("dvojice písmen", [duo(s) for s in long], False, "#ffffff"), ("kolo se točí dál", [s[0] for s in long], True, MARK), ("bez otáčení", [s[0] for s in plain], True, PALE)])
    y = lines(items, 20, y + 26, ["Čtení zpět: přední kus slova se najde v modrém kruhu, zadní v zeleném. Písmeno je počet značek od místa, kde kolo stálo, k místu, kde kus stojí.", LEGEND, "Který kus stojí pod kterou značkou, je vymyšlené."], 12, SOFT)
    return svg(1000, int(y + 4), items)


def head_cell(i: int) -> str:
    return f"{MARKS[i]} {LETTERS[i]}"


def whole_sheet(items: list[str], y: float, rows: list[int], chosen: tuple[int, int] | None = None) -> float:
    """
    The sheet, or the rows of it that are named: the head row and the head column carry the marks and the
    letters, the picked row, column and cell are marked and arrows lead to them.
    """
    x, w, h, head = 34, 52, 22, 66
    items.append(text(x + head / 2, y + 15, "1. \\ 2.", 10, fill=SOFT))
    for c in range(SIZE):
        here = chosen is not None and chosen[1] == c
        items.append(box(x + head + c * w, y, w, h, MARK if here else GREEN, INK, 1))
        items.append(text(x + head + c * w + w / 2, y + 15, head_cell(c), 12, weight="bold", mono=True))
    for k, r in enumerate(rows):
        top = y + (k + 1) * h
        lane = chosen is not None and chosen[0] == r
        items.append(box(x, top, head, h, MARK if lane else BLUE, INK, 1))
        items.append(text(x + head / 2, top + 15, head_cell(r), 12, weight="bold", mono=True))
        for c in range(SIZE):
            here = chosen == (r, c)
            near = chosen is not None and (lane or chosen[1] == c)
            items.append(box(x + head + c * w, top, w, h, MARK if here else "#fff6e0" if near else "#ffffff", INK if here else SOFT, 2.2 if here else 0.7))
            items.append(text(x + head + c * w + w / 2, top + 15, FRONT_RING[r] + BACK_RING[c], 11 if here else 10, weight="bold" if here else "normal", mono=True))
    if chosen is not None:
        middle = y + (rows.index(chosen[0]) + 1) * h + h / 2
        items.append(arrow(x - 28, middle, x - 4, middle))
        items.append(arrow(x + head + chosen[1] * w + w / 2, y - 26, x + head + chosen[1] * w + w / 2, y - 3))
    return y + (len(rows) + 1) * h + 10


def column_of_headwords(items: list[str], y: float, entries: tuple, chosen: tuple | None = None) -> float:
    w, per = 104, 9
    for k, (key, name, word) in enumerate(entries):
        x, top = 34 + w * (k % per), y + 64 * (k // per)
        here = key == chosen
        items.append(box(x, top, w - 6, 22, MARK if here else PALE, INK if here else SOFT, 1.6 if here else 0.8))
        items.append(text(x + (w - 6) / 2, top + 16, name, 12, weight="bold" if here else "normal"))
        items.append(box(x, top + 22, w - 6, 22, MARK if here else "#ffffff", INK if here else SOFT, 1.6 if here else 0.8))
        items.append(text(x + (w - 6) / 2, top + 38, word, 12, weight="bold" if here else "normal", mono=True))
        if here:
            items.append(arrow(x + (w - 6) / 2, top - 18, x + (w - 6) / 2, top - 2))
    return y + 64 * ((len(entries) + per - 1) // per) - 12


def sheet_figure() -> str:
    entries = column()
    key = tuple(numbers(MESSAGE)[0])
    made = by_headwords(MESSAGE)
    spelt = by_table(MESSAGE)
    items = [text(500, 30, "M11: list s tabulkou 17 × 17 a sloupcem hesel", 20, weight="bold")]
    items.append(text(500, 54, "Na f66r stojí vedle sloupce značek sloupec slov stavěných jako tabulka (rary, dary, fary; sals, salf, saly). Tady je to list, podle kterého se píše.", 13, fill=SOFT))
    y = part(items, 96, "1. Pomůcka: jeden list pergamenu, nic se nehýbe")
    lines(items, 34, y + 14, ["Tabulka: řádek podle prvního písmene dvojice, sloupec podle druhého. Řádky i sloupce jsou nadepsané značkami řady a písmeny.", "V políčku je přední kus řádku a zadní kus sloupce."], 12, gap=17)
    y = whole_sheet(items, y + 44, list(range(SIZE)))
    items.append(text(34, y + 18, "Sloupec hesel: sedmnáct nejčastějších slov vstupu (tady z latinského herbáře) a u každého celé slovo. Slova jsou ze sloupce na f66r a z prstenců f57v.", 12, "start"))
    y = column_of_headwords(items, y + 30, entries)
    y = lines(items, 34, y + 12, ["Vyrobí se popsáním jednoho listu: 289 políček a 17 hesel. Pohyblivá část není žádná."], 13, RUST)
    y = lines(items, 34, y + 4, ["Slovo, které je mezi hesly, se napíše jedním slovem ze sloupce. Ostatní se hláskují po dvojicích písmen podle tabulky.", *COUNT], 12)
    y = part(items, y + 30, f"2. Zápis slova {MESSAGE}")
    items.append(text(20, y + 16, f"Slovo {MESSAGE.lower()} je mezi hesly: napíše se jedním slovem ze sloupce", 14, "start", "bold"))
    y = column_of_headwords(items, y + 50, entries, key)
    y = lines(items, 20, y + 12, [f"= {made[0][0]}"])
    items.append(text(20, y + 22, f"Kdyby {MESSAGE.lower()} mezi hesly nebylo, hláskuje se: A C U A, tedy dvojice AC a UA (výřezy z tabulky)", 14, "start", "bold"))
    y += 22
    for n, step in enumerate(spelt):
        word, _, a, b, count = step
        near = sorted({max(0, min(SIZE - 3, a - 1)) + k for k in range(3)})
        items.append(text(34, y + 28, f"{n + 1}. slovo: dvojice {duo(step)}. Řádek {LETTERS[a]}, sloupec {LETTERS[b]}: v políčku {FRONT_RING[a] + BACK_RING[b]}. Počítadlo: {count_note(count)}.", 13, "start"))
        y = whole_sheet(items, y + 64, near, (a, b))
        y = lines(items, 34, y + 8, [f"= {word}"])
    y = part(items, y + 30, "3. Výsledek a co se změní")
    y = aligned(items, y + 4, [("vstup", [MESSAGE.lower(), "A C", "U A"], False, "#ffffff"), ("zápis", [made[0][0]] + [s[0] for s in spelt], True, MARK), ("jak", ["heslo ze sloupce", "tabulka", "tabulka"], False, PALE)])
    y += 34
    long = by_headwords(PHRASE)
    bare = by_headwords(PHRASE, (MESSAGE.lower(), "in"))
    items.append(text(20, y, f"Delší ukázka: {PHRASE}. List nemá nastavení; zápis změní jen jiný sloupec hesel.", 14, "start", "bold"))
    y = aligned(items, y + 12, [("vstup", [told(s) for s in long], False, "#ffffff"), ("zápis", [s[0] for s in long], True, MARK)])
    items.append(text(20, y + 26, f"Totéž s listem, kde {MESSAGE.lower()} a in mezi hesly nejsou:", 13, "start"))
    y = aligned(items, y + 38, [("vstup", [told(s) for s in bare], False, "#ffffff"), ("zápis", [s[0] for s in bare], True, GREEN)])
    y = lines(items, 20, y + 26, ["Čtení zpět: slovo ze sloupce hesel se pozná podle sloupce. Ostatní slova se najdou v tabulce: řádek je první písmeno, sloupec druhé,", "počet e říká, kde končí slovo vstupu.", LEGEND, "Které heslo má které slovo a co stojí v kterém políčku, je vymyšlené."], 12, SOFT)
    return svg(1000, int(y + 4), items)


def told(step: tuple) -> str:
    names = {key: name for key, name, _ in column()}
    return names[tuple(step[5])] if step[2] < 0 else duo(step)


def written(made: list[tuple]) -> str:
    return " ".join(step[0] for step in made)


def length(made: list[tuple]) -> float:
    return sum(len(step[0]) for step in made) / sum(len(w) for w in numbers(PHRASE))


def samples() -> str:
    out = ["", f"Slovo {MESSAGE} a věta {PHRASE} v šifrách nad řadou sedmnácti (znaků přepisu na písmeno vstupu počítáno na větě)", ""]
    rows = {
        "tabulka bez hesel": (by_table(MESSAGE), by_table(PHRASE)),
        "M8 kolo se zastávkami": (by_quarters(MESSAGE), by_quarters(PHRASE)),
        "M8, písař napíše k": (by_quarters(MESSAGE, "kk"), by_quarters(PHRASE, "k")),
        "M9 pásek, řádek p": (by_line_marks(MESSAGE, 0), by_line_marks(PHRASE, 0)),
        "M9 pásek, řádek r": (by_line_marks(MESSAGE, 2), by_line_marks(PHRASE, 2)),
        "M9 pásek, řádek y": (by_line_marks(MESSAGE, 3), by_line_marks(PHRASE, 3)),
        "M10 kolo s ukazatelem": (by_counting(MESSAGE), by_counting(PHRASE)),
        "M11 list s hesly": (by_headwords(MESSAGE), by_headwords(PHRASE)),
        "M11 bez hesel aqua a in": (by_headwords(MESSAGE, (MESSAGE.lower(), "in")), by_headwords(PHRASE, (MESSAGE.lower(), "in"))),
    }
    for name, (short, long) in rows.items():
        out.append(f"  {name:<26} {written(short):<16} {length(long):.1f}   {written(long)}")
    out += ["", "  dvojice: " + " ".join(duo(s) for s in by_table(PHRASE)), "  čteno zpět: " + spelled(unpairs([s[2:5] for s in by_table(PHRASE)]))]
    out.append("  hesla: " + ", ".join(f"{name} = {word}" for _, name, word in column()))
    out.append("  přední kusy pod písmeny: " + ", ".join(f"{c} {shown(p)}" for c, p in zip(LETTERS, FRONT_RING)))
    out.append("  zadní kusy pod písmeny: " + ", ".join(f"{c} {p}" for c, p in zip(LETTERS, BACK_RING)))
    return "\n".join(out)


if __name__ == "__main__":
    main()
