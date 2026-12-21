"""
The wheel of f57v as RemoteFox reads it (7 Oct 2026), where that differs from the transliteration: one place
for every drawing of the wheel (f57v_drawing.py, theory_page_figures.py). The table of angles
(data/f57v_prstence.tsv) keeps the items of the transliteration; the readings are laid over it by joined().

Words     JOINED: neighbours read as one word where the transliteration has an uncertain space (`s,aiin` at the
          end of ring 1, read `saiin`, and `dy,das`, read `dydas`; on the scan the gap inside `dydas` is 0.75
          degrees, the gaps round it 1.8 and 2.25; inside `saiin` 0.15). `sal,y` at the start of ring 1 is
          read `saly` (RemoteFox, 8 Oct 2026; till then `sa` and the marks `l` and `y`): the word stands in
          the column of words of f66r, the other leaf of the sheet. It is written wide.
Pieces    PIECES: the three pieces of `saly` between its gaps, for the scripts that measure those gaps
          (in_pieces). The gap between sa and l is 0.85 degrees and that between l and y 1.05, the gaps
          round the word 1.55 and 2.5; in the height of the bodies of the letters that is 17 and 20 points of
          the scan, between s and a 7.
Read      READ: the sixteenth place of the row (`I` in the first quarter, a slip of the pen written once in the
          whole manuscript, `c` in the other three) and the `c` of ring 4 (7.70 to 12.35 degrees, under the
          sign 170) are read `e` (RemoteFox, 11 Oct 2026, after looking at ten bare `c` of the book: one
          bow, the same as `e`; the bench `ch` is two bows joined by a bar and `cth` is `e t e`; till then
          read `c`); `{ch'}` in ring 3, written once in the whole manuscript, is read as a `sh` whose hook
          came out as a short stroke. `kedar` of ring 3 (207.20 to 220.35 degrees; IT has `tedas`) is read `tedar`
          (RemoteFox, 21 Dec 2026, on the scan): its gallows has the loop on the left, as the t of `tchor` and `chety`
          on the same ring; the k of `dkedar` has none.
          CENTRE: the same for the centre: `ara?arar` of the transliteration, read `aralarar`; the fourth
          sign is whole on the scan, and after `ar` the script writes `al` twice as often as `ar`.
          `a` of ring 4 (111.40 to 114.55 degrees; the transliteration has `[a:?]`) is read `y` (RemoteFox,
          8 Oct 2026, on the scan: "the one beside it, that a, looks like y").
          `g` of ring 1 (11.60 to 13.90 degrees, after `soefchees` and `l`) is read `m` (RemoteFox, 9 Oct
          2026: "there is no g, it is m"): `g` and `m` are one closing stroke, on a curved and on a straight
          stroke (sign_b.py). The centre already reads `otodaram` where the transliteration has `otodara[g:m]`.
Split     SPLIT: `dar` of ring 4 is read `d` and `as` (RemoteFox, 2 Nov 2026: "počítejme že to dar -> d as", "to d stojí
          dost před tím"): on the scan the ink of d ends at 163.8 degrees, a starts at 165.2 and is faded, the last
          sign is no plain r.
Doubted   DOUBTED: single signs the transliteration reads r that RemoteFox does not ("neither s nor r,
          something like a 2 turned round"): the twelfth place of the row in each quarter and the sign of
          ring 4 after `ar` and `o`. Read r till 2 Nov 2026 (his decision of 8 Oct), now tried as s, DOUBTED_AS
          (RemoteFox, 2 Nov 2026: "možná zkus že r? = s"; the last sign of `as`, SPLIT, has its shape). Still doubted:
          a green question mark is drawn beside it (DOUBT); doubted() tells them, by ring and angle of start.
Marks     RED: items of two glyphs read as marks, not words (`vs` and `ar` at the start of ring 1, `yf` and
          `vo` in ring 3); they are drawn as the single marks are, in MARKED.
Signs     A rare sign of the transliteration with no letter of its own is shown by its number (169v, 170,
          171, 172), in the pictures in a colour of its own (NUMBERED).
Shapes    SHAPES: a sign the transliteration writes by the number of another, read as a sign of its own. The 171 of
          ring 4 (74.35 to 84.95 degrees) has four closed loops, the four 171 of the row three (RemoteFox, 4 Nov 2026:
          "171 na řadě 2 vypadá jinak než na řadě 4, huh. na řadě 2 má tři smyčky, na 4 čtyři"; 5 Nov 2026:
          "jo, 171' udělej"). Read @1171; (a number outside the transliteration's, which ends at 255), shown 171'
          (NAMES, named()). His note: perhaps a special pictogram; the book never writes it, it stands only here.
          images/teorie/f57v_znak_171_kopie.jpg, remotefox/remotefox_analyza_kola.md "Znak 171 ve všech pěti místech".
"""

from __future__ import annotations

MARKED = "#b00000"
NUMBERED = "#7b1fa2"
JOINED = {"prstenec1": [("sal", "y"), ("dy", "das"), ("s", "aiin")]}
PIECES = {("prstenec1", "saly"): (("sa", 311.60, 315.35), ("l", 316.20, 318.20), ("y", 319.25, 321.00))}
READ = {("prstenec3", "ch'"): "sh", ("prstenec3", "eeety"): "chety", ("prstenec3", "kedar"): "tedar", ("prstenec2", "I"): "e", ("prstenec2", "c"): "e", ("prstenec4", "c"): "e", ("prstenec4", "a"): "y", ("prstenec1", "g"): "m"}
DOUBT = "#00a651"
DOUBTED = {("prstenec2", 8.85), ("prstenec2", 98.70), ("prstenec2", 189.50), ("prstenec2", 272.20), ("prstenec4", 103.95)}
DOUBTED_AS = "s"
SPLIT = {("prstenec4", 160.60): (("d", 160.60, 163.90), ("as", 165.15, 172.40))}
SHAPES = {("prstenec4", 74.35): "@1171;"}
NAMES = {"@1171;": "@171';"}
CENTRE = {"ara?arar": "aralarar"}
RED = {("prstenec1", "vs"), ("prstenec1", "ar"), ("prstenec3", "yf"), ("prstenec3", "vo")}

Item = tuple[str, float, float]


def joined(items: dict[str, list[Item]]) -> dict[str, list[Item]]:
    """
    The items of the rings as RemoteFox reads them: the neighbours of JOINED made one item each, the signs of
    READ replaced, the places of DOUBTED read DOUBTED_AS, the places of SHAPES read as their own sign, the items of
    SPLIT cut in two.
    """
    out = {}
    for name, found in items.items():
        made: list[Item] = []
        for item in found:
            if (name, item[1]) in SPLIT:
                made.extend(SPLIT[(name, item[1])])
            elif made and (made[-1][0], item[0]) in JOINED.get(name, []):
                made[-1] = (made[-1][0] + item[0], made[-1][1], item[2])
            elif (name, item[1]) in SHAPES:
                made.append((SHAPES[(name, item[1])], item[1], item[2]))
            else:
                made.append((DOUBTED_AS if (name, item[1]) in DOUBTED else READ.get((name, item[0]), item[0]), item[1], item[2]))
        out[name] = made
    return out


def named(text: str) -> str:
    """The text with every numbered sign of SHAPES written by its name for the pictures (@1171; -> @171';)."""
    for sign, name in NAMES.items():
        text = text.replace(sign, name)
    return text


def doubted(name: str, item: Item) -> bool:
    """
    Whether the reading of the item is kept for now but doubted (DOUBTED).
    """
    return (name, item[1]) in DOUBTED


def in_pieces(items: dict[str, list[Item]]) -> dict[str, list[Item]]:
    """
    The items of joined() with the words of PIECES written out as their pieces.
    """
    return {name: [piece for item in found for piece in PIECES.get((name, item[0]), (item,))] for name, found in items.items()}
