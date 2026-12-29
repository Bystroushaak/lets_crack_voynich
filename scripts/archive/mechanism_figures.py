"""
Worked figures of the mechanisms in docs/archiv/hypotezy_agenti/mechanismus.md, written as svg into images/mechanismus/.
The samples of input and output quoted in that document are printed to the output.

Every figure shows the device, the numbered steps of writing one word and a real input next to its output; all of
it is computed by the functions below, so what is drawn is a device that works: a cipher disc of cores and endings turned once a sheet (M1), a
keyword cut to a core and an ending class (M2), a word as a cell of a table (M3), the seam as a key over a 5 x 5
square (M4), a web with a turning rim of endings (M5, the idea of RemoteFox), a syllable cipher in three forms (M6)
and two discs of seventeen pieces with a counter of e between them (M7, drawn with the parts of figure_parts.py
as a thing on one pin; next to it the rod of ten small rings that was tried first). The widths of the sectors of the
outer wheel are the measured shares of the cores and the small numbers next to the words are their counts in the
transliteration; the layouts of all the devices are made up, as the document says. The cores and endings on
the wheels of M1 are the eighteen commonest of the manuscript; the pieces on the two discs of M7 are the
seventeen commonest front pieces and back pieces of the manuscript (scripts/slot_rings.py) and the syllable
parts around them are ordered by their frequency in the Latin herbal.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/mechanism_figures.py
"""

from __future__ import annotations

import math
from pathlib import Path
from collections import Counter
from label_pages import read
from lm_gain import read_text
from cipher_family import stock
from cipher_family import onset
from cipher_family import halves
from cipher_family import ranking
from syllable_id import syllabify
from slot_rings import cut
from figure_parts import prism
from figure_parts import wheel
from slot_rings import settings
from figure_parts import turning
from cipher_family import ENDINGS as DISC

OUT = Path("../images/mechanismus")
FONT = "DejaVu Sans, Verdana, Arial, sans-serif"
MONO = "DejaVu Sans Mono, Consolas, monospace"
INK = "#1d2733"
SOFT = "#6b7785"
PALE = "#eef1f4"
MARK = "#ffd98a"
BLUE = "#cfe3f7"
GREEN = "#d5ecd0"
RUST = "#b3541e"
ALPHABET = "ABCDEFGHILMNOPRSTU"
MERGED = {"K": "C", "Q": "C", "V": "U", "J": "I", "Y": "I", "X": "S", "Z": "S", "W": "U"}
BY_FREQUENCY = "EIAUTSRNOMCLPDBGFH"
DISC_CORES = ["", "k", "ch", "t", "sh", "kch", "tch", "lk", "l", "s", "cth", "lch", "d", "pch", "r", "ckh", "che", "ke"]
DISC_ENDINGS = ["or", "ol", "o", "l", "r", "ar", "al", "am", "n", "ain", "aiin", "aiiin", "y", "dy", "ey", "eey", "edy", "eedy"]
SHEETS = (5, 12)
PHRASE = "AQUA VITAE BIS IN DIE"
SEAM = {"y": "qo", "n": "o", "l": "o", "r": "o", "s": "o", "m": "o"}

CORE_OF = {"c": "k", "g": "k", "q": "k", "r": "lk", "l": "lk", "p": "ch", "b": "ch", "f": "ch", "v": "ch", "t": "t", "d": "t", "s": "sh", "z": "sh", "x": "sh", "m": "d", "n": "d"}
FORMS = {"R": ["ar", "or", "edy"], "Y": ["y", "ey", "eey"]}
SIGNS = {"et": "daiin", "in": "ol", "cum": "chedy", "de": "aiin", "ad": "or"}
RECIPE = "aqua et calor in gutture pone rosam cum melle ter die".split()

TENS = {1: "", 2: "t", 3: "k", 4: "ch", 5: "sh"}
UNITS = ["al", "ar", "ain", "aiin", "ol", "or", "y", "dy", "edy", "eedy"]
ITEMS = [34, 31, 32, 12, 47, 34, 58, 26, 35, 34]
MESSAGE = "AQUA"

SQUARE = ["EAITN", "SRUOL", "CMDPB", "QGVFH", "XYZKW"]
KEY = {
    "začátek řádku": ["d", "o", "ch", "qo", "l"],
    "po -y": ["qo", "o", "ch", "d", "l"],
    "po -n": ["ch", "o", "d", "a", "qo"],
    "po -l, -r, -s": ["o", "ch", "qo", "d", "a"],
    "po jiném": ["ch", "d", "o", "qo", "l"],
}
RESTS = ["keedy", "tain", "edy", "kal", "ar", "ol", "key", "aiin"]

WEB = ["ABCDEFGH", "IKLMNOPQ", "RSTUVXYZ"]
WEB_CORES = ["k", "t", "ch"]
WEB_RINGS = ["vnější", "střední", "vnitřní"]
WEB_ENDINGS = ["ol", "al", "ar", "ain", "y", "ey", "edy", "eedy"]
SOURCE = "latin_herbarium_egerton747"
KEYWORDS = "pater noster qui es"
MODES = ("kotouč otočený jednou za arch", "oba kruhy se točí po každém slově", "běžící klíč z jiného textu")
VERDICTS = ("pořadí řeči je v zápisu vidět: návaznost slov 0,64 bitu (rukopis 0,005)", "pořadí schová (0,001), ale předchozí koncovka prozradí další jádro: 0,21 bitu (rukopis 0,03–0,08)", "schová všechno (0,000), ale srovná četnosti naplocho; v rukopisu dělají čtyři jádra polovinu slov")
DISC_SHEETS = (5, 12)
DISC_PHRASE = "aqua vite bis in die"
COUNTS = ["nemá žádné e", "má jedno e", "má dvě e"]
COUNT_RINGS = ["ve vnější", "v prostřední", "ve vnitřní"]
COUNT_FILLS = ["#ffffff", PALE, "#dfe4ea"]
SQUARE_WORD = "qokeedy"
SQUARE_RINGS = [
    ("začátek", ["-", "o", "qo", "d", "y", "s"]),
    ("lavice", ["-", "ch", "sh"]),
    ("vysoký znak", ["-", "k", "t", "cth", "ckh"]),
    ("lavice 2", ["-", "ch"]),
    ("počet e", ["-", "e", "ee"]),
    ("a/o", ["-", "o", "a"]),
    ("počet i", ["-", "i", "ii"]),
    ("d", ["-", "d"]),
    ("koncový znak", ["-", "l", "r", "n", "s", "m"]),
    ("y", ["-", "y"]),
]
WAYS = ["nahoru", "vpravo nahoru", "vpravo", "vpravo dolů", "dolů", "vlevo dolů", "vlevo", "vlevo nahoru"]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    words = [w for page in read().values() for line in page.lines for w in line.words]
    counts = Counter("".join(w) for w in words)
    figures = {"m1_kotouce": wheels(), "m2_zkratka": abbreviation(), "m3_tabulka": table(counts), "m4_sev": seam_key(), "m5_sit": web(), "m6_slabiky": syllables(), "m7_dva_kotouce": two_discs(), "m7_krouzky": square_rings()}
    for name, body in figures.items():
        (OUT / f"{name}.svg").write_text(body, encoding="utf-8")
        print(f"  {name}.svg  {len(body)} bytes")
    print(samples())


def svg(width: int, height: int, items: list[str]) -> str:
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="{FONT}" fill="{INK}">'
    return head + f'<rect width="{width}" height="{height}" fill="#ffffff"/>' + "".join(items) + "</svg>\n"


def text(x: float, y: float, value: str, size: int = 14, anchor: str = "middle", weight: str = "normal", fill: str = INK, mono: bool = False, turn: float | None = None) -> str:
    family = f' font-family="{MONO}"' if mono else ""
    if turn is not None:
        family += f' transform="rotate({turn:.1f} {x:.1f} {y:.1f})" dominant-baseline="middle"'
    value = value.replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}"{family}>{value}</text>'


def box(x: float, y: float, w: float, h: float, fill: str = "#ffffff", stroke: str = INK, width: float = 1.2) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def line(x0: float, y0: float, x1: float, y1: float, stroke: str = INK, width: float = 1.2) -> str:
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{stroke}" stroke-width="{width}"/>'


def arrow(x0: float, y0: float, x1: float, y1: float, stroke: str = SOFT, width: float = 1.5) -> str:
    angle = math.atan2(y1 - y0, x1 - x0)
    tips = [(x1 - 9 * math.cos(angle + s), y1 - 9 * math.sin(angle + s)) for s in (0.4, -0.4)]
    head = f'<polygon points="{x1:.1f},{y1:.1f} {tips[0][0]:.1f},{tips[0][1]:.1f} {tips[1][0]:.1f},{tips[1][1]:.1f}" fill="{stroke}"/>'
    return line(x0, y0, x1, y1, stroke, width) + head


def polar(cx: float, cy: float, r: float, degrees: float) -> tuple[float, float]:
    angle = math.radians(degrees - 90)
    return cx + r * math.cos(angle), cy + r * math.sin(angle)


def sector(cx: float, cy: float, inner: float, outer: float, start: float, end: float, fill: str, stroke: str = INK, width: float = 1.0) -> str:
    large = 1 if end - start > 180 else 0
    a, b = polar(cx, cy, outer, start), polar(cx, cy, outer, end)
    c, d = polar(cx, cy, inner, end), polar(cx, cy, inner, start)
    path = f"M{a[0]:.1f},{a[1]:.1f} A{outer},{outer} 0 {large} 1 {b[0]:.1f},{b[1]:.1f} L{c[0]:.1f},{c[1]:.1f} A{inner},{inner} 0 {large} 0 {d[0]:.1f},{d[1]:.1f} Z"
    return f'<path d="{path}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def strip(items: list[str], y: float, steps: list[tuple[str, list[str], str]], between: list[str] | None = None) -> float:
    """
    A row of boxes, one per written word: a heading, the lines of the reasoning and the word in large type.
    """
    gap = 36
    w = (960 - gap * (len(steps) - 1)) / len(steps)
    h = 52 + 19 * max(len(lines) for _, lines, _ in steps) + 30
    for n, (heading, lines, result) in enumerate(steps):
        x = 20 + (w + gap) * n
        items.append(box(x, y, w, h, PALE))
        items.append(text(x + w / 2, y + 22, heading, 13, weight="bold"))
        for k, value in enumerate(lines):
            items.append(text(x + 10, y + 46 + 19 * k, value, 12, "start"))
        items.append(text(x + w / 2, y + h - 14, result, 19, weight="bold", mono=True))
        if n < len(steps) - 1:
            items.append(arrow(x + w + 3, y + h / 2, x + w + gap - 3, y + h / 2))
            if between:
                items.append(text(x + w + gap / 2, y + h / 2 - 10, between[n], 12, weight="bold", mono=True))
    return y + h


def aligned(items: list[str], y: float, rows: list[tuple[str, list[str], bool, str]]) -> float:
    """
    Input and output under each other, one column per unit, so that the eye sees what became what.
    """
    left, h = 130, 30
    w = (980 - left) / len(rows[0][1])
    for r, (label, cells, mono, fill) in enumerate(rows):
        items.append(text(left - 10, y + h * r + 20, label, 12, "end", fill=SOFT))
        for c, value in enumerate(cells):
            items.append(box(left + w * c, y + h * r, w, h, fill, SOFT, 0.8))
            size = 14 if len(value) * 8.6 < w - 4 else 11
            items.append(text(left + w * c + w / 2, y + h * r + 20, value, size, weight="bold" if mono else "normal", mono=mono))
    return y + h * len(rows)


def begin_for(core: str, previous: str) -> str:
    return SEAM.get(previous[-1:], "") if core[:1] in ("k", "t", "l") and previous else ""


def plain(message: str) -> str:
    letters = [MERGED.get(c, c) for c in message.upper() if c.isalpha()]
    return "".join(c for c in letters if c in ALPHABET)


def disc_encode(message: str, key: int) -> list[tuple[str, str, str, str, str]]:
    letters = plain(message)
    letters += "H" * (len(letters) % 2)
    out, previous = [], ""
    for first, second in zip(letters[::2], letters[1::2]):
        core = DISC_CORES[BY_FREQUENCY.index(first)]
        ending = DISC_ENDINGS[(ALPHABET.index(second) + key) % len(ALPHABET)]
        begin = begin_for(core, previous) if core[:1] in ("k", "t") else ""
        previous = begin + core + ending
        out.append((first, second, core, ending, previous))
    return out


def disc_decode(words: list[str], key: int) -> str:
    out, previous = "", ""
    for word in words:
        rest = word
        for begin in ("qo", "o"):
            if previous and SEAM.get(previous[-1]) == begin and word.startswith(begin) and word[len(begin) : len(begin) + 1] in ("k", "t"):
                rest = word[len(begin) :]
        pairs = [(c, e) for c in DISC_CORES for e in DISC_ENDINGS if c + e == rest]
        core, ending = max(pairs, key=lambda pair: len(pair[1]))
        out += BY_FREQUENCY[DISC_CORES.index(core)] + ALPHABET[(DISC_ENDINGS.index(ending) - key) % len(ALPHABET)]
        previous = word
    return out


def before_ending(word: str) -> str:
    return max((e for e in DISC_ENDINGS if word.endswith(e)), key=len) if word else ""


def radial(cx: float, cy: float, r: float, degrees: float, value: str, size: int, weight: str = "normal", fill: str = INK) -> str:
    x, y = polar(cx, cy, r, degrees)
    return text(x, y, value, size, weight=weight, fill=fill, mono=True, turn=degrees - 90 if degrees % 360 <= 180 else degrees + 90)


def disc(items: list[str], cx: float, cy: float, key: int, first: str, second: str, before: str) -> None:
    turn = 360 / len(ALPHABET)
    for i, letter in enumerate(ALPHABET):
        a, b = i * turn - turn / 2, i * turn + turn / 2
        shade = MARK if letter == first else BLUE if letter == second else "#ffffff"
        items.append(sector(cx, cy, 136, 160, a, b, shade, INK, 1.0))
        x, y = polar(cx, cy, 148, i * turn)
        items.append(text(x, y + 5, letter, 14, weight="bold"))
        items.append(sector(cx, cy, 100, 136, a, b, MARK if letter == first else "#f7f9fb", SOFT, 0.8))
        items.append(radial(cx, cy, 118, i * turn, DISC_CORES[BY_FREQUENCY.index(letter)] or "∅", 11, "bold" if letter == first else "normal", RUST))
        ending = DISC_ENDINGS[(i + key) % len(ALPHABET)]
        items.append(sector(cx, cy, 58, 96, a, b, BLUE if letter == second else GREEN, INK, 0.9))
        items.append(radial(cx, cy, 77, i * turn, ending, 11, "bold" if letter == second else "normal"))
        carried = before.endswith(ending) and before[: len(before) - len(ending)].endswith(tuple(c for c in DISC_CORES if c) + ("",)) and ending == before_ending(before)
        items.append(sector(cx, cy, 38, 58, a, b, "#f3c9a8" if carried else "#fbeee3", RUST, 0.7))
        items.append(radial(cx, cy, 48, i * turn, SEAM.get(ending[-1], "·"), 9, "bold" if carried else "normal", RUST))
    items.append(f'<circle cx="{cx}" cy="{cy}" r="36" fill="{PALE}" stroke="{SOFT}"/>')
    items.append(text(cx, cy - 4, "pod A je", 9, fill=SOFT))
    items.append(text(cx, cy + 12, DISC_ENDINGS[key % len(ALPHABET)], 13, weight="bold", mono=True))


def wheels() -> str:
    message = MESSAGE
    letters = plain(message)
    items = [text(500, 30, "M1: šifrovací kotouč, který se pootočí jednou za arch", 20, weight="bold")]
    items.append(text(500, 54, "Slovo má tři části a kotouč tři kruhy: jádro (červené, pevné), koncovka (zelená, otáčí se) a začátek (oranžový proužek na zeleném kotouči).", 13, fill=SOFT))
    items.append(text(500, 78, f"Zprávu nesou jen dvě části: slovo = dvě písmena. {message} se píše A C U A (abeceda má 18 písmen, Q = C), tedy dvojice {letters[:2]} a {letters[2:4]}.", 14, weight="bold"))
    panels = [(SHEETS[0], 0, "první arch"), (SHEETS[0], 1, "první arch"), (SHEETS[1], 0, "další arch: kotouč pootočen")]
    made = {key: disc_encode(message, key) for key in SHEETS}
    for assert_key in SHEETS:
        assert disc_decode([step[-1] for step in made[assert_key]], assert_key) == letters
    for n, (key, pair, title) in enumerate(panels):
        top = 98 + 350 * n
        first, second, core, ending, word = made[key][pair]
        before = made[key][pair - 1][-1] if pair else ""
        cx, cy = 185, top + 172
        items.append(box(10, top, 980, 338, "#ffffff", PALE, 2))
        disc(items, cx, cy, key, first, second, before if core[:1] in ("k", "t") else "")
        x = 395
        items.append(text(x, top + 40, f"{title}, dvojice {first}{second}", 18, "start", "bold"))
        begin = word[: len(word) - len(core + ending)]
        lines = [
            f"① První písmeno {first}: najdi ho na vnějším kruhu (žluté).",
            f"     Pod ním je v červeném kruhu jádro: {core or '∅, tedy žádné'}.",
            f"② Druhé písmeno {second}: najdi ho na vnějším kruhu (modré).",
            f"     Jdi od něj dovnitř až na zelený kotouč. Stojí tam: {ending}.",
            f"③ Jádro a koncovka: {core or 'nic'} + {ending}",
        ]
        if begin:
            lines.append(f"④ Začátek (před k, t): na zeleném kotouči najdi koncovku minulého slova, -{before_ending(before)}.")
            lines.append(f"     V oranžovém proužku pod ní stojí: {begin}.")
        elif core[:1] in ("k", "t"):
            lines.append("④ Začátek (před k, t): žádné slovo před tím není, takže nic.")
        else:
            lines.append("④ Začátek se píše jen před jádrem k a t; tady nic.")
        for k, value in enumerate(lines):
            items.append(text(x, top + 78 + 27 * k, value, 14, "start"))
        items.append(text(x + 400, top + 78 + 27 * len(lines) + 16, "= " + word, 24, "start", "bold", mono=True))
        if n == 2:
            items.append(text(x, top + 300, f"Tatáž dvojice {first}{second} byla na prvním archu {made[SHEETS[0]][0][-1]}.", 13, "start", "bold", RUST))
            items.append(text(x, top + 320, "Písmena se nezměnila, pootočil se jen zelený kotouč.", 13, "start", "bold", RUST))
    y = 98 + 350 * len(panels) + 22
    items.append(text(20, y, f"Výsledek: {message} na dvou arších", 15, "start", "bold"))
    y = aligned(items, y + 12, [("dvojice písmen", [a + b for a, b, _, _, _ in made[SHEETS[0]]], False, "#ffffff"), ("první arch", [step[-1] for step in made[SHEETS[0]]], True, MARK), ("další arch", [step[-1] for step in made[SHEETS[1]]], True, GREEN)])
    y += 38
    phrase = disc_encode(PHRASE, SHEETS[0])
    other = disc_encode(PHRASE, SHEETS[1])
    assert disc_decode([step[-1] for step in other], SHEETS[1]).rstrip("H") == plain(PHRASE)
    items.append(text(20, y, f"Delší ukázka: {PHRASE} (voda života dvakrát denně)", 15, "start", "bold"))
    y = aligned(items, y + 12, [("dvojice písmen", [a + b for a, b, _, _, _ in phrase], False, "#ffffff"), ("první arch", [step[-1] for step in phrase], True, MARK), ("další arch", [step[-1] for step in other], True, GREEN)])
    items.append(text(500, y + 26, "Častá písmena (E, I, A) padnou na každém archu na jiné koncovky: proto má každý arch „své“ koncovky.", 14, weight="bold"))
    items.append(text(500, y + 50, "Čtení zpět: začátek qo- a o- zahoď. Jádro najdi v červeném kruhu, nad ním je první písmeno; koncovku na zeleném kotouči, nad ní je druhé.", 12, fill=SOFT))
    items.append(text(500, y + 70, "Musíš vědět, jak byl kotouč na tom archu natočený.", 12, fill=SOFT))
    return svg(1000, int(y + 86), items)


def abbreviate(keyword: str, fashion: dict[str, str], previous: str) -> tuple[str, str]:
    if keyword in SIGNS:
        return SIGNS[keyword], "značka"
    core = CORE_OF.get(keyword[0], "")
    kind = "Y" if keyword[-1] in "aeiou" else "R"
    return begin_for(core, previous) + core + fashion[kind], f"{keyword[0]}→{core or '∅'}, {kind}"


def explain(keyword: str, fashion: dict[str, str], previous: str) -> list[tuple[str, list[str], str]]:
    core = CORE_OF.get(keyword[0], "")
    kind = "Y" if keyword[-1] in "aeiou" else "R"
    group = next((letters for letters in ("c g q", "t d", "p b f v", "s z x", "r l", "m n") if keyword[0] in letters), "a e i o u h")
    begin = begin_for(core, previous)
    if core[:1] not in ("k", "t", "l"):
        why = ["začátek se dává jen před", "jádro k, t, lk: tady nic"]
    elif not previous:
        why = ["první slovo řádku:", "žádný začátek"]
    else:
        why = [f"slovo před tím končí -{previous[-1]}", f"po -{previous[-1]} se píše {begin or 'nic'}"]
    return [
        ("① první písmeno", [f"{keyword[0]} je ve skupině {group}", f"tabulka 1 → jádro {core or '∅ (žádné)'}"], core or "∅"),
        ("② poslední písmeno", [f"{keyword[-1]} je {'samohláska' if kind == 'Y' else 'souhláska'} → třída {kind}", f"na tomhle archu se nosí {fashion[kind]}"], fashion[kind]),
        ("③ začátek podle souseda", why, begin or "–"),
        ("④ slož to", ["začátek + jádro + koncovka", ""], abbreviate(keyword, fashion, previous)[0]),
    ]


def abbreviate_all(keywords: list[str], fashion: dict[str, str]) -> list[tuple[str, str]]:
    out, previous = [], ""
    for keyword in keywords:
        word, how = abbreviate(keyword, fashion, previous)
        out.append((word, how))
        previous = word
    return out


def abbreviation() -> str:
    ar = {"R": "ar", "Y": "y"}
    edy = {"R": "edy", "Y": "eey"}
    items = [text(500, 30, "M2: heslo ve zkratce, podobu koncovky volí arch", 20, weight="bold")]
    items.append(text(20, 66, "tabulka 1: první písmeno hesla → jádro", 13, "start", "bold"))
    groups = [("c g q", "k"), ("t d", "t"), ("p b f v", "ch"), ("s z x", "sh"), ("r l", "lk"), ("m n", "d"), ("a e i o u h", "∅")]
    for n, (letters, core) in enumerate(groups):
        items.append(box(20 + 86 * n, 76, 80, 42, BLUE))
        items.append(text(60 + 86 * n, 93, letters, 12))
        items.append(text(60 + 86 * n, 112, core, 14, weight="bold", mono=True))
    items.append(text(640, 66, "tabulka 2: poslední písmeno → třída", 13, "start", "bold"))
    for n, (name, letters) in enumerate((("R", "souhláska"), ("Y", "samohláska"))):
        items.append(box(640 + 172 * n, 76, 166, 42, GREEN))
        items.append(text(723 + 172 * n, 93, f"{letters} → třída {name}", 12))
        items.append(text(723 + 172 * n, 112, " | ".join(FORMS[name]), 14, weight="bold", mono=True))
    items.append(text(20, 146, "tabulka 3: běžné slovo → značka:    " + "  ·  ".join(f"{k} → {v}" for k, v in SIGNS.items()), 13, "start", "bold"))
    y = 182
    for keyword, meaning, previous in (("aqua", "voda", ""), ("calor", "teplo", "daiin")):
        where = f"po slově {previous}" if previous else "první slovo řádku"
        items.append(text(20, y, f"Jak se zapíše heslo {keyword} ({meaning}), {where}", 15, "start", "bold"))
        y = strip(items, y + 14, explain(keyword, ar, previous)) + 40
    y -= 40
    y += 40
    items.append(text(20, y, "Ukázka: řádek receptu, hesla za sebou", 15, "start", "bold"))
    first = abbreviate_all(RECIPE, ar)
    second = abbreviate_all(RECIPE, edy)
    y = aligned(items, y + 12, [("hesla", RECIPE, False, "#ffffff"), ("jak", [how for _, how in first], False, PALE), ("arch „ar, y“", [w for w, _ in first], True, MARK), ("arch „edy, eey“", [w for w, _ in second], True, GREEN)])
    y += 40
    items.append(text(20, y, "Proč to nejde přečíst zpět: jiná hesla, stejný zápis", 15, "start", "bold"))
    same = ["calor", "color", "cor", "guttur", "crater", "quater"]
    y = aligned(items, y + 12, [("hesla", same, False, "#ffffff"), ("po slově na -y", [abbreviate(k, ar, "y")[0] for k in same], True, MARK)])
    items.append(text(500, y + 26, "Převod z hesla nechá první písmeno a druh konce; zbytek zahodí. Kdo obsah zná, vzpomene si. Kdo ne, má desítky možností na slovo.", 13, fill=SOFT))
    return svg(1000, int(y + 42), items)


def cell(number: int) -> str:
    ten, unit = (number - 1) // 10, (number - 1) % 10
    core = TENS[ten]
    return ("" if core in ("ch", "sh") else "o") + core + UNITS[unit]


def table(counts: Counter) -> str:
    items = [text(500, 30, "M3: slovo jako políčko tabulky (číslo položky)", 20, weight="bold")]
    items.append(text(500, 54, "řádek (desítka) → jádro, sloupec (jednotka) → koncovka; malé číslo vpravo = kolikrát slovo v rukopisu je", 13, fill=SOFT))
    left, top, w, h = 110, 80, 86, 50
    for c, ending in enumerate(UNITS):
        items.append(box(left + w * c, top, w, 36, GREEN))
        items.append(text(left + w * c + w / 2, top + 16, f"jednotka {(c + 1) % 10}", 11, fill=SOFT))
        items.append(text(left + w * c + w / 2, top + 31, "-" + ending, 13, weight="bold", mono=True))
    for r, (ten, core) in enumerate(TENS.items()):
        y = top + 36 + h * r
        items.append(box(left - 90, y, 90, h, BLUE))
        items.append(text(left - 45, y + 20, f"{ten}1 až {ten + 1}0", 11, fill=SOFT))
        items.append(text(left - 45, y + 38, (core or "∅") + "-", 14, weight="bold", mono=True))
        for c in range(10):
            number = ten * 10 + c + 1
            word = cell(number)
            chosen = number == 34
            items.append(box(left + w * c, y, w, h, MARK if chosen else "#ffffff"))
            items.append(text(left + w * c + w / 2, y + 22, word, 14, weight="bold" if chosen else "normal", mono=True))
            items.append(text(left + w * c + 5, y + 43, str(number), 11, "start", fill=SOFT))
            items.append(text(left + w * c + w - 5, y + 43, f"{counts[word]}×", 11, "end", fill=SOFT))
    y = top + 36 + h * len(TENS) + 36
    items.append(text(20, y, "Jak se zapíše aqua, když je v seznamu položka číslo 34", 15, "start", "bold"))
    steps = [
        ("① desítka", ["34 leží v řádku 31 až 40", "ten řádek má jádro k"], "k"),
        ("② jednotka", ["4 je čtvrtý sloupec", "ten má koncovku -aiin"], "aiin"),
        ("③ slož to", ["o + jádro + koncovka", "(políčko je v tabulce žluté)"], cell(34)),
    ]
    y = strip(items, y + 14, steps)
    y += 40
    items.append(text(20, y, "Ukázka: řada položek ze seznamu (34 = aqua)", 15, "start", "bold"))
    y = aligned(items, y + 12, [("čísla položek", [str(n) for n in ITEMS], False, "#ffffff"), ("zápis", [cell(n) for n in ITEMS], True, MARK)])
    items.append(text(500, y + 26, "Zpět to přečte ten, kdo má seznam: najde slovo v tabulce, přečte číslo a podívá se, co je v seznamu pod ním. Bez seznamu je to jen řada čísel.", 13, fill=SOFT))
    return svg(1000, int(y + 42), items)


def digits(letter: str) -> tuple[int, int]:
    for r, row in enumerate(SQUARE):
        if letter in row:
            return r + 1, row.index(letter) + 1
    raise ValueError(letter)


def key_row(previous: str) -> str:
    if not previous:
        return "začátek řádku"
    if previous in "yn":
        return f"po -{previous}"
    return "po -l, -r, -s" if previous in "lrs" else "po jiném"


def seam_encode(message: str) -> list[tuple[int, str, str]]:
    steps, previous = [], ""
    stream = [d for letter in message for d in digits(letter)]
    for n, digit in enumerate(stream):
        row = key_row(previous)
        word = KEY[row][digit - 1] + RESTS[n % len(RESTS)]
        steps.append((digit, row, word))
        previous = word[-1]
    return steps


def seam_decode(words: list[str]) -> str:
    stream, previous = [], ""
    for word in words:
        cells = KEY[key_row(previous)]
        begin = max((b for b in cells if word.startswith(b)), key=len)
        stream.append(cells.index(begin) + 1)
        previous = word[-1]
    return "".join(SQUARE[a - 1][b - 1] for a, b in zip(stream[::2], stream[1::2]))


def seam_key() -> str:
    items = [text(500, 30, "M4: šev jako klíč", 20, weight="bold")]
    items.append(text(155, 70, "čtverec: písmeno = řádek, sloupec", 13, weight="bold"))
    left, top, s = 50, 85, 34
    for c in range(5):
        items.append(text(left + s * (c + 1) + s / 2, top + 22, str(c + 1), 13, fill=SOFT))
        items.append(text(left + s / 2, top + s * (c + 1) + 22, str(c + 1), 13, fill=SOFT))
    for r, row in enumerate(SQUARE):
        for c, letter in enumerate(row):
            items.append(box(left + s * (c + 1), top + s * (r + 1), s, s, MARK if letter in MESSAGE else "#ffffff"))
            items.append(text(left + s * (c + 1) + s / 2, top + s * (r + 1) + 23, letter, 15, weight="bold"))
    items.append(text(640, 70, "tabulka začátků: řádek podle posledního znaku slova před tím, sloupec podle číslice", 13, weight="bold"))
    left2, w, h = 330, 96, 34
    for c in range(5):
        items.append(box(left2 + 150 + w * c, top, w, h, GREEN))
        items.append(text(left2 + 150 + w * c + w / 2, top + 22, f"číslice {c + 1}", 13, weight="bold"))
    for r, (name, cells) in enumerate(KEY.items()):
        y = top + h * (r + 1)
        items.append(box(left2, y, 150, h, BLUE))
        items.append(text(left2 + 75, y + 22, name, 13, weight="bold"))
        for c, begin in enumerate(cells):
            items.append(box(left2 + 150 + w * c, y, w, h))
            items.append(text(left2 + 150 + w * c + w / 2, y + 22, begin + "-", 14, mono=True))
    y = 326
    message = MESSAGE
    made = seam_encode(message)
    assert seam_decode([word for _, _, word in made]) == message
    pairs = ", ".join(f"{letter} = řádek {digits(letter)[0]}, sloupec {digits(letter)[1]}" for letter in dict.fromkeys(message))
    items.append(text(20, y, f"Jak se zapíše {message}. Ve čtverci: {pairs}.", 15, "start", "bold"))
    items.append(text(20, y + 22, "Číslice za sebou: " + " ".join(str(d) for d, _, _ in made) + ". Každá číslice je jedno slovo.", 14, "start"))
    y += 22
    for half in (0, 4):
        steps = []
        for n, (digit, row, word) in enumerate(made[half : half + 4], half):
            begin = KEY[row][digit - 1]
            steps.append((f"{n + 1}. slovo: číslice {digit} ({message[n // 2]})", [f"① řádek tabulky: {row}", f"② sloupec {digit} → začátek {begin}-", f"③ zbytek libovolný: -{word[len(begin):]}"], word))
        y = strip(items, y + 14, steps, ["-" + word[-1] for _, _, word in made[half : half + 4]])
    y += 40
    items.append(text(20, y, "Výsledek", 15, "start", "bold"))
    letters = [x for letter in message for x in (letter, "")]
    y = aligned(items, y + 12, [("písmeno", letters, False, "#ffffff"), ("číslice", [str(d) for d, _, _ in made], False, PALE), ("řádek tabulky", [row.replace("začátek řádku", "zač. řádku") for _, row, _ in made], False, PALE), ("zápis", [word for _, _, word in made], True, MARK)])
    items.append(text(500, y + 26, "Čtení zpět: u každého slova vezmi řádek tabulky podle konce slova před ním, najdi v něm začátek slova, sloupec je číslice. Dvě číslice = písmeno ve čtverci.", 12, fill=SOFT))
    return svg(1000, int(y + 42), items)


def web_encode(message: str) -> list[tuple[str, int, int, int, str, str]]:
    steps, shift = [], 0
    for letter in message:
        ring = next(r for r, row in enumerate(WEB) if letter in row)
        way = WEB[ring].index(letter)
        ending = WEB_ENDINGS[(way - shift) % 8]
        steps.append((letter, shift, ring, way, ending, WEB_CORES[ring] + ending))
        shift = -WEB_ENDINGS.index(ending) % 8
    return steps


def web_decode(words: list[str]) -> str:
    out, shift = "", 0
    for word in words:
        core = next(c for c in sorted(WEB_CORES, key=len, reverse=True) if word.startswith(c))
        at = WEB_ENDINGS.index(word[len(core) :])
        out += WEB[WEB_CORES.index(core)][(at + shift) % 8]
        shift = -at % 8
    return out


def web() -> str:
    message = MESSAGE
    made = web_encode(message)
    assert web_decode([step[-1] for step in made]) == message
    items = [text(500, 30, "M5: síť s otočným věncem koncovek", 20, weight="bold")]
    items.append(text(500, 54, "Síť s písmeny se nehýbe; každý kruh má červený štítek s jádrem, které dává. Zelený věnec s koncovkami se otáčí. Značka ▼ je pevná.", 13, fill=SOFT))
    items.append(text(500, 76, f"Zapisujeme slovo {message}, písmeno po písmenu. Každé písmeno je jedno slovo.", 15, weight="bold"))
    turn = 45
    for n, (letter, shift, ring, way, ending, word) in enumerate(made):
        top = 96 + 330 * n
        cx, cy = 190, top + 170
        items.append(box(10, top, 980, 318, "#ffffff", PALE, 2))
        for d in range(8):
            for r in range(3):
                inner, outer = 32 + 28 * (2 - r), 60 + 28 * (2 - r)
                here = r == ring and d == way
                items.append(sector(cx, cy, inner, outer, d * turn - turn / 2, d * turn + turn / 2, MARK if here else "#ffffff", SOFT, 0.8))
                x, y = polar(cx, cy, (inner + outer) / 2, d * turn)
                items.append(text(x, y + 5, WEB[r][d], 14, weight="bold"))
            name = WEB_ENDINGS[(d - shift) % 8]
            items.append(sector(cx, cy, 119, 152, d * turn - turn / 2, d * turn + turn / 2, MARK if d == way else GREEN, INK, 1.0))
            x, y = polar(cx, cy, 135, d * turn)
            items.append(text(x, y + 5, name, 13, weight="bold" if d == way else "normal", mono=True))
        items.append(f'<circle cx="{cx}" cy="{cy}" r="31" fill="{PALE}" stroke="{SOFT}"/>')
        for r, core in enumerate(WEB_CORES):
            x, y = polar(cx, cy, 46 + 28 * (2 - r), 22.5)
            items.append(f'<rect x="{x - 12:.1f}" y="{y - 9:.1f}" width="24" height="17" rx="4" fill="#ffffff" stroke="{RUST}" stroke-width="1"/>')
            items.append(text(x, y + 4, core, 12, weight="bold", fill=RUST, mono=True))
        a, b = polar(cx, cy, 74 + 28 * (2 - ring), way * turn), polar(cx, cy, 117, way * turn)
        if ring:
            items.append(arrow(a[0], a[1], b[0], b[1], RUST, 3))
        items.append(text(cx, cy - 157, "▼", 16, fill=RUST))
        x = 400
        items.append(text(x, top + 44, f"{n + 1}. písmeno: {letter}", 18, "start", "bold"))
        lines = [
            f"① Najdi {letter} v síti: {WEB_RINGS[ring]} kruh, směr {WAYS[way]}.",
            f"② Kruh dává jádro (červený štítek v kruhu): {WEB_RINGS[ring]} kruh = {WEB_CORES[ring]}.",
            f"③ Jdi tím směrem ven až na věnec. Stojí tam: {ending}.",
            f"④ Napiš jádro a koncovku: {WEB_CORES[ring]} + {ending}",
        ]
        for k, value in enumerate(lines):
            items.append(text(x, top + 84 + 30 * k, value, 14, "start"))
        items.append(text(x + 330, top + 84 + 30 * 3 + 2, "= " + word, 22, "start", "bold", mono=True))
        last = "⑤ Otoč věncem, až bude " + ending + " nahoře u značky ▼." if (way - 0) % 8 else f"⑤ {ending} už u značky ▼ je, věnec nech být."
        items.append(text(x, top + 84 + 30 * 4 + 14, last, 14, "start", "bold", RUST))
        if n < len(made) - 1:
            items.append(text(x, top + 84 + 30 * 5 + 22, "Na dalším obrázku je věnec už pootočený.", 12, "start", fill=SOFT))
    y = 96 + 330 * len(made) + 24
    items.append(text(20, y, "Výsledek", 15, "start", "bold"))
    y = aligned(items, y + 12, [("písmena", list(message), False, "#ffffff"), ("zápis", [step[-1] for step in made], True, MARK)])
    items.append(text(500, y + 28, f"Totéž písmeno A vyšlo poprvé jako {made[0][-1]}, podruhé jako {made[-1][-1]}: mezitím se věnec otočil.", 14, weight="bold"))
    items.append(text(500, y + 52, "Čtení zpět: jádro řekne kruh, koncovku najdi na věnci a jdi od ní dovnitř do toho kruhu. Pak otoč věnec stejně jako písař.", 13, fill=SOFT))
    return svg(1000, int(y + 68), items)


def syllable_tables() -> tuple[dict, dict, list[str]]:
    units = [halves(part) for word in read_text(SOURCE) for part in syllabify(word, "aeiouy")][:20000]
    rank = ranking([head for head, _ in units])
    place = {coda: i for i, coda in enumerate(sorted(ranking([coda for _, coda in units])))}
    return rank, place, stock()


def syllable_encode(message: str, mode: int, key: int = 5) -> list[tuple]:
    rank, place, ring = syllable_tables()
    units = [halves(part) for word in message.lower().split() for part in syllabify(word, "aeiouy")]
    other = [halves(part) for word in KEYWORDS.split() for part in syllabify(word, "aeiouy")]
    steps, core, ending, previous = [], "", "or", ""
    for i, (head, coda) in enumerate(units):
        turn = (0, 0)
        if mode == 1:
            turn = (DISC.index(ending), ring.index(core))
        if mode == 2:
            turn = (rank.get(other[i % len(other)][0], 0), place.get(other[i % len(other)][1], 0))
        rank.setdefault(head, len(rank))
        place.setdefault(coda, len(place))
        core = ring[(rank[head] + turn[0]) % len(ring)]
        ending = DISC[(place[coda] + turn[1] + key) % len(DISC)]
        begin = SEAM.get(previous[-1:], "") if previous and core[:1] in ("k", "t") else ""
        previous = begin + core + ending
        steps.append((head + coda, head, coda, rank[head] + 1, turn[0], core, place[coda] + 1, turn[1] + key, ending, begin, previous, "".join(other[i % len(other)])))
    return steps


def syllables() -> str:
    message = MESSAGE.lower() + " calor"
    rank, place, ring = syllable_tables()
    items = [text(500, 30, "M6: slabičná šifra na třech částech slova", 20, weight="bold")]
    items.append(text(500, 54, "Slovo = jedna slabika. První půlka slabiky (až po samohlásku) dá jádro, druhá půlka dá koncovku. Zápis je asi dvakrát delší než vstup.", 13, fill=SOFT))
    first = syllable_encode(message, 0)
    y = 86
    items.append(text(20, y, f"Krok 0: rozděl „{message}“ na slabiky a každou slabiku na dvě půlky", 15, "start", "bold"))
    y = aligned(items, y + 12, [("slabika", [step[0] for step in first], False, "#ffffff"), ("první půlka", [step[1] for step in first], False, MARK), ("druhá půlka", [step[2] or "nic" for step in first], False, GREEN)])
    y += 34
    items.append(text(20, y, f"Tabulka jader má {len(ring)} řádků (řádek 1 = nejčastější začátek slabiky). Kotouč koncovek má {len(DISC)} míst.", 13, "start"))
    items.append(text(20, y + 20, "Tři podoby téže šifry se liší jen tím, o kolik se tabulka a kotouč před každým slovem posunou.", 13, "start"))
    y += 30
    results = []
    for mode, title in enumerate(MODES):
        made = syllable_encode(message, mode)
        results.append((title, [step[10] for step in made]))
        y += 30
        items.append(text(20, y, f"{'ABC'[mode]}. {title}", 15, "start", "bold"))
        steps = []
        for step in made:
            syllable, head, coda, row, turn_core, core, spot, turn_end, ending, begin, word, keyed = step
            lines = [
                f"jádro: „{head}“ je řádek {row}",
                f"  posun +{turn_core} → {ring.index(core) + 1}: {core or '∅'}",
                f"koncovka: „{coda or 'nic'}“ je místo {spot}",
                f"  posun +{turn_end} → {ending}",
                f"začátek: {begin or 'nic'}",
            ]
            steps.append((f"slabika {syllable}" + (f", klíč {keyed}" if mode == 2 else ""), lines, word))
        y = strip(items, y + 12, steps)
        items.append(text(20, y + 20, "Změřeno na 50 jazycích: " + VERDICTS[mode] + ".", 12, "start", fill=RUST))
        y += 26
    y += 30
    items.append(text(20, y, "Výsledek: totéž vstupní slovo ve třech podobách šifry", 15, "start", "bold"))
    y = aligned(items, y + 12, [("slabiky", [step[0] for step in first], False, "#ffffff")] + [("ABC"[n], words, True, (MARK, GREEN, BLUE)[n]) for n, (_, words) in enumerate(results)])
    items.append(text(500, y + 26, "U A a B je posun vidět v textu nebo je stálý, takže čtení zpět jde s tabulkou. U C je potřeba mít i text klíče.", 13, fill=SOFT))
    return svg(1000, int(y + 42), items)


def disc_tables() -> tuple[list[str], list[str], list[str], list[str]]:
    units = [onset(part) for word in read_text(SOURCE) if word for part in syllabify(word, "aeiouy")][:20000]
    front, back = settings()
    heads = [head for head, _ in Counter(head for head, _ in units).most_common(len(front))]
    rests = [rest for rest, _ in Counter(rest for _, rest in units).most_common(3 * len(back))]
    return heads, rests, front, back


def two_encode(message: str, key: int, tables: tuple) -> list[tuple]:
    heads, rests, front, back = tables
    steps = []
    for part in [part for word in message.lower().split() for part in syllabify(word, "aeiouy")]:
        head, rest = onset(part)
        a, place = heads.index(head), rests.index(rest)
        count, b = place // len(back), (place % len(back) + key) % len(back)
        steps.append((part, head, rest, a, place, count, b, front[a] + "e" * count + back[b]))
    return steps


def two_decode(words: list[str], key: int, tables: tuple) -> list[str]:
    heads, rests, front, back = tables
    out = []
    for word in words:
        ways = {heads[a] + rests[n * len(back) + (b - key) % len(back)] for a in range(len(front)) for n in range(3) for b in range(len(back)) if front[a] + "e" * n + back[b] == word}
        assert len(ways) == 1, (word, ways)
        out += ways
    return out


def disc_rings(tables: tuple, key: int, step: tuple | None = None) -> list[dict]:
    """
    The device from the rim to the pin: the front disc, the fixed ring with the track of onsets and the three
    tracks of the counter, and the back disc turned by the key.
    """
    heads, rests, front, back = tables
    size = len(front)
    a, place, b = (step[3], step[4], step[6]) if step else (None, None, None)
    rings = [
        {"labels": [piece or "∅" for piece in front], "inner": 180, "outer": 215, "fill": BLUE, "picked": a, "size": 13},
        {"labels": [head or "∅" for head in heads], "inner": 158, "outer": 180, "fill": "#ffffff", "picked": a, "size": 12},
    ]
    for n in range(3):
        inside = place is not None and place // size == n
        rings.append({"labels": rests[n * size : (n + 1) * size], "inner": 138 - 20 * n, "outer": 158 - 20 * n, "fill": COUNT_FILLS[n], "picked": place % size if inside else None, "size": 9})
    rings.append({"labels": [piece or "∅" for piece in back], "inner": 50, "outer": 98, "fill": GREEN, "offset": key, "picked": b, "size": 10})
    return rings


def leader(items: list[str], x: float, y: float, to: tuple[float, float], name: str, lines: list[str]) -> None:
    items.append(line(x - 6, y - 4, to[0], to[1], RUST, 1.0))
    items.append(f'<circle cx="{to[0]:.1f}" cy="{to[1]:.1f}" r="3.5" fill="{RUST}"/>')
    items.append(text(x, y, name, 14, "start", "bold"))
    for k, value in enumerate(lines):
        items.append(text(x, y + 18 + 17 * k, value, 12, "start", fill=SOFT))


def layers(items: list[str], cx: float, y: float) -> None:
    """
    The device from the side, the layers lifted apart: the back disc on top, the fixed ring under it, the front
    disc at the bottom, one pin through all three.
    """
    items.append(line(cx, y - 14, cx, y + 86, INK, 3))
    for n, (name, half, fill) in enumerate((("zadní kotouč", 70, GREEN), ("pevný kroužek", 128, "#ffffff"), ("přední kotouč", 154, BLUE))):
        at = y + 8 + 30 * n
        items.append(f'<ellipse cx="{cx}" cy="{at + 5}" rx="{half}" ry="11" fill="{fill}" stroke="{INK}" stroke-width="1"/>')
        items.append(f'<ellipse cx="{cx}" cy="{at}" rx="{half}" ry="11" fill="{fill}" stroke="{INK}" stroke-width="1"/>')
        items.append(line(cx, at - 11, cx, at + 2, INK, 3))
        items.append(text(cx + 162, at + 6, name, 11, "start", fill=SOFT))
    items.append(text(cx + 8, y - 6, "čep", 11, "start", fill=SOFT))


def two_discs() -> str:
    tables = disc_tables()
    heads, rests, front, back = tables
    size = len(front)
    first, second = DISC_SHEETS
    made = {key: two_encode(MESSAGE, key, tables) for key in DISC_SHEETS}
    phrase = {key: two_encode(DISC_PHRASE, key, tables) for key in DISC_SHEETS}
    for key in DISC_SHEETS:
        for steps in (made[key], phrase[key]):
            assert two_decode([step[-1] for step in steps], key, tables) == [step[0] for step in steps]
    items = [text(500, 30, "M7: dva kotouče po sedmnácti a počítadlo e", 20, weight="bold")]
    items.append(text(500, 54, "Slovo = přední kus + počet e + zadní kus. Na kotoučích je sedmnáct nejčastějších předních a zadních kusů rukopisu.", 13, fill=SOFT))

    top = 76
    items.append(box(10, top, 980, 520, "#ffffff", PALE, 2))
    items.append(text(24, top + 24, "1. Pomůcka v klidu", 16, "start", "bold"))
    cx, cy = 250, top + 280
    wheel(items, cx, cy, disc_rings(tables, first), "čep")
    items.append(turning(cx, cy, 222, 10, 38))
    items.append(turning(cx, cy, 41, 150, 210))
    x = 530
    edge = 180 / size
    leader(items, x, top + 62, (cx + 12, cy - 229), "ukazatel", [f"Pevná značka. Co pod ní stojí, to je nastavení: teď {front[0]} a {back[first]}."])
    leader(items, x, top + 122, polar(cx, cy, 198, 5 * edge), "přední kotouč (modrý)", ["17 předních kusů slova. V podobě A stojí,", "v podobě B se pootočí po každém slově."])
    leader(items, x, top + 192, polar(cx, cy, 169, 7 * edge), "pevný kroužek, vnější stopa", ["17 začátků slabik (souhlásky před samohláskou;", "∅ = slabika začíná samohláskou)."])
    leader(items, x, top + 262, polar(cx, cy, 128, 9 * edge), "pevný kroužek, tři stopy počítadla e", ["51 zbytků slabik. Stopa říká počet e:", "vnější žádné, prostřední jedno, vnitřní dvě."])
    leader(items, x, top + 332, polar(cx, cy, 74, 11 * edge), "zadní kotouč (zelený)", ["17 zadních kusů slova.", "Pootočí se jednou za arch."])
    items.append(text(x, top + 404, "Z boku: dva kotouče a kroužek na jednom čepu", 13, "start", "bold"))
    layers(items, x + 170, top + 424)

    top += 536
    parts = ", ".join(step[0] for step in made[first])
    items.append(box(10, top, 980, 670, "#ffffff", PALE, 2))
    items.append(text(24, top + 24, f"2. Zápis slova {MESSAGE} po slabikách ({parts}); slovo = jedna slabika", 16, "start", "bold"))
    for n, step in enumerate(made[first]):
        part, head, rest, a, place, count, b, word = step
        cx, cy = 250 + 500 * n, top + 290
        wheel(items, cx, cy, disc_rings(tables, first, step))
        left = cx - 232
        items.append(box(left, top + 524, 464, 134, PALE))
        begins = f"Začátek „{head}“ najdi na pevném kroužku (vnější stopa)." if head else "Slabika začíná samohláskou: políčko ∅ na pevném kroužku."
        lines = [
            f"① {begins}",
            f"② O políčko ven stojí na předním kotouči: {front[a] or '∅ (nic)'}.",
            f"③ Zbytek „{rest}“ leží {COUNT_RINGS[count]} stopě počítadla: slovo {COUNTS[count]}.",
            f"④ Od něj dovnitř stojí na zadním kotouči: {back[b] or '∅ (nic)'}.",
        ]
        items.append(text(left + 12, top + 546, f"slabika {part}", 14, "start", "bold"))
        for k, value in enumerate(lines):
            items.append(text(left + 12, top + 568 + 19 * k, value, 12, "start"))
        items.append(text(left + 12, top + 648, f"⑤ {front[a] or 'nic'} + {'e' * count or 'nic'} + {back[b] or 'nic'}", 12, "start"))
        items.append(text(left + 452, top + 648, "= " + word, 20, "end", "bold", mono=True))

    top += 686
    moved = (second - first) % size
    step = made[second][1]
    items.append(box(10, top, 980, 520, "#ffffff", PALE, 2))
    items.append(text(24, top + 24, "3. Další arch: zadní kotouč pootočen", 16, "start", "bold"))
    cx, cy = 250, top + 280
    wheel(items, cx, cy, disc_rings(tables, second, step))
    items.append(turning(cx, cy, 34, 0, -moved * 360 / size))
    x = 530
    notes = [
        (f"Otáčí se jen zadní kotouč: o {moved} míst proti směru hodin.", "bold", RUST),
        (f"Pod ukazatelem stál zadní kus {back[first]}, teď tam stojí {back[second]}.", "normal", INK),
        ("Přední kotouč a pevný kroužek zůstaly, jak byly.", "normal", INK),
        ("", "normal", INK),
        (f"Slabika {step[0]}: začátek „{step[1]}“ dá pořád přední kus {front[step[3]]},", "normal", INK),
        (f"zbytek „{step[2]}“ leží pořád {COUNT_RINGS[step[5]]} stopě (slovo {COUNTS[step[5]]}),", "normal", INK),
        (f"ale pod ním teď na zadním kotouči stojí {back[step[6]]}.", "normal", INK),
    ]
    for k, (value, weight, fill) in enumerate(notes):
        items.append(text(x, top + 90 + 24 * k, value, 14, "start", weight, fill))
    items.append(text(x, top + 290, f"{front[step[3]]} + {'e' * step[5] or 'nic'} + {back[step[6]]}", 14, "start"))
    items.append(text(x + 180, top + 294, "= " + step[-1], 24, "start", "bold", mono=True))
    items.append(text(x, top + 330, f"Na prvním archu byla tatáž slabika {made[first][1][-1]}.", 14, "start", "bold", RUST))
    items.append(text(x, top + 380, "V podobě B se po každém slově pootočí oba kotouče:", 12, "start", fill=SOFT))
    items.append(text(x, top + 398, "přední o tolik míst, kolikátý zadní kus se právě napsal,", 12, "start", fill=SOFT))
    items.append(text(x, top + 416, "zadní o tolik, kolikátý přední kus se právě napsal.", 12, "start", fill=SOFT))

    y = top + 520 + 30
    items.append(text(20, y, f"Výsledek: {MESSAGE} na dvou arších", 15, "start", "bold"))
    y = aligned(items, y + 12, [("slabika", [step[0] for step in made[first]], False, "#ffffff"), ("první arch", [step[-1] for step in made[first]], True, MARK), ("další arch", [step[-1] for step in made[second]], True, GREEN)])
    y += 38
    items.append(text(20, y, f"Delší ukázka: {DISC_PHRASE} (voda života dvakrát denně)", 15, "start", "bold"))
    y = aligned(items, y + 12, [("slabika", [step[0] for step in phrase[first]], False, "#ffffff"), ("začátek, zbytek", [f"{step[1] or '∅'} + {step[2]}" for step in phrase[first]], False, PALE), ("první arch", [step[-1] for step in phrase[first]], True, MARK), ("další arch", [step[-1] for step in phrase[second]], True, GREEN)])
    items.append(text(500, y + 26, f"Dva kotouče a počítadlo umí {size} × 3 × {len(back)} = {size * 3 * len(back)} nastavení. Pohyblivé části jsou dvě.", 14, weight="bold"))
    items.append(text(500, y + 50, "Čtení zpět: odděl přední kus, spočítej e, zbytek je zadní kus. Přední kus najdi na předním kotouči, o políčko dovnitř je začátek slabiky.", 12, fill=SOFT))
    items.append(text(500, y + 70, "Zadní kus najdi na zadním kotouči a jdi ven do stopy počítadla podle počtu e: tam je zbytek slabiky.", 12, fill=SOFT))
    twice = sum(n > 1 for n in Counter(f + "e" * n + b for f in front for n in range(3) for b in back).values())
    items.append(text(500, y + 90, f"{twice} slov jde složit dvojím způsobem (ol je ∅ + ol i o + l) a jedno nastavení (∅, žádné e, ∅) nenapíše nic.", 12, fill=SOFT))
    return svg(1000, int(y + 106), items)


def square_rings() -> str:
    """
    What was tried first: a small ring of a few faces for every place of the word, threaded on one rod.
    """
    places = cut((SQUARE_WORD,))
    rings = [{"faces": faces, "front": faces.index(value), "name": name} for (name, faces), value in zip(SQUARE_RINGS, places)]
    free = math.prod(len(faces) for _, faces in SQUARE_RINGS)
    items = [text(500, 30, "Zkoušená podoba: deset hranatých kroužků na jedné tyčce", 20, weight="bold")]
    items.append(text(500, 54, f"Každé místo slova má svůj kroužek o 2, 3, 5 nebo 6 stranách. Nastaveno je slovo {SQUARE_WORD}; strana „-“ znamená nic.", 13, fill=SOFT))
    x, width = 150, 64
    bottom = prism(items, x, 84, rings, width)
    for a, b, name, tie in ((0, 3, "přední kus", "místa svázaná 0,27 až 0,40 bitu"), (4, 4, "počet e", ""), (5, 9, "zadní kus", "místa svázaná 0,3 až 0,66 bitu")):
        left, right = x + a * (width + 10), x + b * (width + 10) + width
        items.append(line(left, bottom, right, bottom, RUST, 2))
        items.append(line(left, bottom - 6, left, bottom, RUST, 2))
        items.append(line(right, bottom - 6, right, bottom, RUST, 2))
        items.append(text((left + right) / 2, bottom + 18, name, 13, weight="bold", fill=RUST))
        items.append(text((left + right) / 2, bottom + 35, tie, 11, fill=SOFT))
    sides = " × ".join(str(len(faces)) for _, faces in SQUARE_RINGS)
    items.append(text(500, bottom + 66, f"Deset volných kroužků: {sides} = {free:,}".replace(",", " ") + " nastavení, 12,5 až 13,1 bitu na slovo.", 14, weight="bold"))
    items.append(text(500, bottom + 88, "Text: 935 až 1 317 nastavení na ruku, 7,8 až 8,5 bitu na slovo. Kroužky uvnitř předního a zadního kusu se netočí zvlášť.", 13, fill=SOFT))
    return svg(1000, int(bottom + 104), items)


def samples() -> str:
    ar = {"R": "ar", "Y": "y"}
    edy = {"R": "edy", "Y": "eey"}
    long_message = "AQUAVITAE"
    seam = seam_encode(MESSAGE)
    net = web_encode(MESSAGE)
    out = ["# Mechanismy: ukázky zápisu", ""]
    out.append("Ke každé pomůcce z `docs/archiv/hypotezy_agenti/mechanismus.md` skutečný vstup a to, co by z něj stálo na stránce. Všechno na téhle stránce počítá `scripts/mechanism_figures.py`; tabulky u M2 až M5 jsou vymyšlené, jde o to vidět postup a jak vypadá výstup.")
    out += ["", f"## Slovo {MESSAGE} ve všech pomůckách", ""]
    size = len(plain(PHRASE))
    grow = {
        "M1": sum(len(step[-1]) for step in disc_encode(PHRASE, SHEETS[0])) / size,
        "M4": sum(len(word) for _, _, word in seam_encode(plain(PHRASE).replace("H", ""))) / len(plain(PHRASE).replace("H", "")),
        "M5": sum(len(step[-1]) for step in web_encode(plain(PHRASE).replace("H", ""))) / len(plain(PHRASE).replace("H", "")),
    }
    out += ["| pomůcka | co je vstup | co vyjde | znaků na písmeno vstupu | dá se přečíst zpět? |", "|---|---|---|---|---|"]
    out.append(f"| M1 kotouč otáčený po arších | písmena po dvojicích | `{' '.join(step[-1] for step in disc_encode(MESSAGE, SHEETS[0]))}` na jednom archu, `{' '.join(step[-1] for step in disc_encode(MESSAGE, SHEETS[1]))}` na dalším | {grow['M1']:.1f} | ano, kdo ví, jak byl kotouč natočený |")
    out.append(f"| M2 heslo ve zkratce | slovo *aqua* jako heslo | `{abbreviate('aqua', ar, '')[0]}` na archu, kde se nosí `y`; `{abbreviate('aqua', edy, '')[0]}` tam, kde se nosí `eey` | pod 1 (zkracuje) | ne: totéž dá každé slovo od samohlásky končící samohláskou |")
    out.append(f"| M3 políčko tabulky | číslo, pod kterým je *aqua* v seznamu (tady 34) | `{cell(34)}` | pod 1 (slovo za položku) | jen se seznamem |")
    out.append(f"| M4 šev jako klíč | písmena, každé jako dvě číslice | `{' '.join(word for _, _, word in seam)}` | {grow['M4']:.1f} | ano, s tabulkou |")
    for mode, title in enumerate(MODES):
        made = syllable_encode(MESSAGE.lower(), mode)
        out.append(f"| M6{'abc'[mode]} slabiky, {title} | slabiky | `{' '.join(step[10] for step in made)}` | {sum(len(step[10]) for step in made) / len(MESSAGE):.1f} | {'ano, s tabulkou' if mode < 2 else 'ano, s tabulkou a textem klíče'} |")
    out.append(f"| M5 síť s věncem | písmena | `{' '.join(step[-1] for step in net)}` | {grow['M5']:.1f} | ano, se sítí |")
    tables = disc_tables()
    discs = {key: two_encode(DISC_PHRASE, key, tables) for key in DISC_SHEETS}
    size = len(DISC_PHRASE.replace(" ", ""))
    out.append(f"| M7 dva kotouče a počítadlo e | slabiky | `{' '.join(step[-1] for step in two_encode(MESSAGE, DISC_SHEETS[0], tables))}` na jednom archu, `{' '.join(step[-1] for step in two_encode(MESSAGE, DISC_SHEETS[1], tables))}` na dalším | {sum(len(step[-1]) for step in discs[DISC_SHEETS[0]]) / size:.1f} | ano, až na osm slov, která jdou složit dvojím způsobem |")
    out += ["", f"Délka je počítaná na větě `{PHRASE}` ve znacích přepisu bez mezer. Písař, který šetří inkoust a pergamen, nebude psát zápis několikrát delší než text: M4 a M5 na tom padají, M1 je na hraně."]
    out += ["", "U M1 vyjde totéž slovo na každém archu jinak. U M2 je vidět, proč je to otisk a ne zápis: z *aqua* zbude jediná koncovka. U M4 stojí čtyři písmena osm slov. Postup krok za krokem je v obrázcích níž."]
    out += ["", "## M1. Šifrovací kotouč otáčený po arších", "", "![kotouč s abecedou, jádry a koncovkami; zápis slova AQUA na dvou arších](../../images/mechanismus/m1_kotouce.svg)", ""]
    out.append(f"Vstup: `{PHRASE}`. Totéž na dvou arších, tedy se dvěma polohami kotouče:")
    out += ["", "```"]
    for key in SHEETS:
        out.append(" ".join(step[-1] for step in disc_encode(PHRASE, key)))
    out += ["```", ""]
    out.append(f"Zpět (počítá týž skript): `{disc_decode([step[-1] for step in disc_encode(PHRASE, SHEETS[0])], SHEETS[0])}`. Lichý počet písmen se doplní písmenem H.")
    out += ["", "## M2. Heslo ve zkratce", "", "![tabulky zkratky, postup a ukázka](../../images/mechanismus/m2_zkratka.svg)", ""]
    out.append("Vstup: `" + " ".join(RECIPE) + "` (teplo a vlažnost v hrdle, přilož růži s medem třikrát denně).")
    out += ["", "```", "arch „ar“:   " + " ".join(w for w, _ in abbreviate_all(RECIPE, ar)), "arch „edy“:  " + " ".join(w for w, _ in abbreviate_all(RECIPE, edy)), "```", ""]
    out.append("Zpět to přečíst nejde: `" + abbreviate("calor", ar, "y")[0] + "` je *calor*, *color*, *cor*, *guttur*, *crater* i každé jiné slovo od `c`, `g`, `q` končící souhláskou.")
    out += ["", "## M3. Slovo jako políčko tabulky", "", "![tabulka, postup a ukázka](../../images/mechanismus/m3_tabulka.svg)", ""]
    out.append("Vstup: položky číslo " + ", ".join(str(n) for n in ITEMS) + ".")
    out += ["", "```", " ".join(cell(n) for n in ITEMS), "```", ""]
    out.append("Zpět: slovo najdeš v tabulce, přečteš číslo a podíváš se do seznamu, co je pod ním. Bez seznamu zbude řada čísel.")
    out += ["", "## M4. Šev jako klíč", "", "![čtverec, tabulka začátků, postup a ukázka](../../images/mechanismus/m4_sev.svg)", ""]
    made = seam_encode(long_message)
    out.append(f"Vstup: `{long_message}`, číslice " + " ".join(str(d) for d, _, _ in made) + ".")
    out += ["", "```", " ".join(word for _, _, word in made), "```", ""]
    out.append(f"Zpět (počítá týž skript): `{seam_decode([word for _, _, word in made])}`. Na {len(long_message)} písmen je potřeba {len(made)} slov.")
    out += ["", "## M5. Síť s otočným věncem", "", "![síť s věncem, čtyři písmena krok za krokem](../../images/mechanismus/m5_sit.svg)", ""]
    made = web_encode(long_message)
    out.append(f"Vstup: `{long_message}`.")
    out += ["", "```", " ".join(step[-1] for step in made), "```", ""]
    letters = Counter(long_message)
    twice = ", ".join(f"{letter} jako " + " / ".join(dict.fromkeys(step[-1] for step in made if step[0] == letter)) for letter in letters if letters[letter] > 1)
    out.append(f"Zpět (počítá týž skript): `{web_decode([step[-1] for step in made])}`. Opakovaná písmena vyšla: {twice}. Síť umí napsat jen {len(WEB_CORES) * len(WEB_ENDINGS)} různých slov, což je hlavní důvod, proč na rukopis nesedí.")
    out += ["", "## M6. Slabičná šifra ve třech podobách", "", "![slabičná šifra: rozdělení na slabiky a tři způsoby posunu](../../images/mechanismus/m6_slabiky.svg)", ""]
    phrase = "aqua vitae bis in die"
    out.append(f"Vstup: `{phrase}`.")
    out += ["", "```"]
    for mode, title in enumerate(MODES):
        out.append(f"{'ABC'[mode]}  " + " ".join(step[10] for step in syllable_encode(phrase, mode)))
    out += ["```", ""]
    out.append("Tabulky jsou seřazené podle četnosti slabik v latinském herbáři (`data/period/" + SOURCE + ".txt`), stejně jako v měření `scripts/cipher_family.py`. Co o každé podobě říká měření, je v `docs/archiv/hypotezy_agenti/mechanismus.md`, oddíl „Rodina úsporných šifer“.")
    out += ["", "## M7. Dva kotouče po sedmnácti a počítadlo e", "", "![dva kotouče po sedmnácti kusech a počítadlo e mezi nimi; zápis slova AQUA po slabikách na dvou arších](../../images/mechanismus/m7_dva_kotouce.svg)", ""]
    out.append(f"Vstup: `{DISC_PHRASE}`. Totéž na dvou arších, tedy se dvěma polohami zadního kotouče:")
    out += ["", "```"]
    for key in DISC_SHEETS:
        out.append(" ".join(step[-1] for step in discs[key]))
    out += ["```", ""]
    out.append(f"Zpět (počítá týž skript): `{' '.join(two_decode([step[-1] for step in discs[DISC_SHEETS[0]]], DISC_SHEETS[0], tables))}`. Začátky slabik na pevném kroužku: `{' '.join(head or '∅' for head in tables[0])}`. Přední kusy na předním kotouči: `{' '.join(piece or '∅' for piece in tables[2])}`. Zadní kusy: `{' '.join(piece or '∅' for piece in tables[3])}`.")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    main()
