"""Make a four-sheet Czech paper reader for the fitted Egerton fragment."""

import csv
from paper import INK
from paper import FINE
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import SANS
from paper import LIGHT
from paper import OCEAN
from paper import SERIF
from paper import Sheet
from paper import label
from paper import point
from common import folio
from compact import TEXT
from common import output
from compact import STATE
from paper import Polygon
from alphabet import under
from compact import MESSAGE
from matplotlib.backends.backend_pdf import PdfPages

ORDER = tuple(range(1, 69))
HOME = 4
BASE = 80
SMALL = 60
BLANK = "#e4ebeb"
DARK = "#173a45"


def read(directory, filename):
    with (directory / filename).open() as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def slot(n):
    return (n - 1) % 17 + 1


def align(n):
    return (n - 1) % 68 + 1


class Card:
    def __init__(self, directory):
        self.rows = read(directory, "card.tsv")
        self.default = {r["letter"]: r for r in self.rows if r["row"] == "0"}
        self.alphabet = {int(r["position"]): c for c, r in self.default.items()}
        self.changes = {(int(r["row"]), r["letter"]): r for r in self.rows if r["row"] != "0"}
        self.trace = read(directory, "sucus.tsv")
        self.contacts = {(int(r["ring"]), int(r["spoke"])): r["unit"] for r in self.rows}
        self.contacts[1, 53] = "q"
        self.check(directory)

    def latin(self, p):
        return self.alphabet[slot(p)]

    def priority(self, s):
        return self.latin(align(53 + HOME - s))

    def move(self, s, c):
        if self.priority(s) == c:
            p = align(53 + HOME - s)
            return p, 53, 1, "qo" if p <= 34 else "q"
        use = self.changes.get((slot(s), c), self.default[c])
        ring = int(use["ring"])
        spoke = int(use["spoke"])
        if ring == 1:
            j = spoke
            p = align(j + HOME - s)
        else:
            p = spoke
            j = align(s + p - HOME)
        return p, j, ring, use["unit"]

    def inverse(self, s, w):
        k = slot(s)
        if w.startswith("q"):
            c = self.priority(s)
        else:
            possible = [c for (r, c), entry in self.changes.items() if r == k and entry["unit"] == w]
            if not possible:
                possible = [c for c, entry in self.default.items() if entry["unit"] == w]
            if len(possible) != 1:
                return None
            c = possible[0]
        _p, j, _ring, written = self.move(s, c)
        if written != w:
            return None
        return c, j

    def check(self, directory):
        assert len(self.default) == 17 and len(self.changes) == 22
        for (ring, p), w in self.contacts.items():
            assert under(p - 1, ring) == w
        assert all(self.contacts[r, i] == v for (r, i), v in self.contacts.items())
        rows = read(directory, "compact.tsv")
        assert len(rows) == 1156
        for r in rows:
            s = int(r["state"])
            c = r["input"]
            p, j, ring, w = self.move(s, c)
            assert self.latin(p) == c and align(s + p - HOME) == j
            assert (p, j, ring, w) == (int(r["inner"]), int(r["outer"]), int(r["ring"]), r["wrote"])
            assert self.inverse(s, w) == (c, j)
        assert "".join(r["letter"] for r in self.trace) == MESSAGE
        assert "".join(r["wrote"] for r in self.trace) == TEXT
        s = STATE + 1
        for r in self.trace:
            p, j, ring, w = self.move(s, r["letter"])
            assert (p, j, ring, w) == (int(r["spoke"]), int(r["after"]), int(r["ring"]), r["wrote"])
            s = j
        for reading in ("zl", "it"):
            words = folio("f108v", reading)["f108v.40"]
            assert "".join(x.written for x in words[3:6]) == TEXT
        print("Verified 1156 printed addresses and their inverses, plus every move of the phrase.")


def heading(p, n, text):
    p.text(14, 11, "F57V     /     ZKOUŠKA NA LATINĚ", 8, OCEAN, bold=True)
    p.text(196, 11, f"{text}     /     {n} ZE 4", 8, GRAY, align="right", bold=True)
    p.bar(14, 16, 196, 16)


def walk(card):
    p = Sheet()
    heading(p, 1, "ČTENÍ")
    p.text(14, 29, "Dvakrát qokeedy", 24, INK, SERIF, True)
    p.text(14, 41, "Stejný zápis může při druhém průchodu nést jiná písmena.", 11)
    p.lines(
        14,
        51,
        [
            "V herbáři Egerton 747 stojí detur sucus eius cum pulvere. Začni posledním r slova detur.",
            "Vezmi úsek až po pulv. V použité abecedě se p píše jako f a v jako u.",
        ],
        5,
        9.7,
    )
    for x, b, txt, colour, fg in [
        (14, 64, "r s u c u s", LIGHT, OCEAN),
        (79, 69, "e i u s c u m", PALE, RUST),
        (149, 47, "f u l u", LIGHT, OCEAN),
    ]:
        p.rect(x, 63, b, 18, colour)
        p.text(x + b / 2, 68, txt, 11, fg, MONO, True, "center")
        p.text(x + b / 2, 76, "qotey" if x == 149 else "qokeedy", 13, INK, MONO, True, "center")
    p.text(14, 90, "Nastav velký kotouč na 42, malý na 4. Při mezeře nic nepřestavuj.", 10, bold=True)
    p.rect(14, 97, 182, 8, DARK)
    cols = (17, 31, 53, 76, 108, 140, 170)
    for x, t in zip(cols, ("Tah", "Velký", "Vstup", "Malý po tahu", "Prstenec", "Zápis", "Velký po")):
        p.text(x, 101, t, 8, "white", bold=True)
    for i, r in enumerate(card.trace):
        y = 109 + 6.9 * i
        if r["letter"] == "u":
            p.rect(14, y - 3.45, 182, 6.9, LIGHT)
        if r["wrote"].startswith("q"):
            p.rect(14, y - 3.45, 182, 6.9, PALE)
        values = (i + 1, r["before"], r["letter"], r["spoke"], "R" + r["ring"], r["wrote"], r["after"])
        for j, (x, t) in enumerate(zip(cols, values)):
            p.text(x, y, t, 9.5, RUST if j == 5 else INK, MONO, j in (2, 5))
        if i in (5, 12, 16):
            p.bar(14, y + 3.45, 196, y + 3.45)
    p.text(14, 233, "Kde se dvě čtení rozejdou", 13, INK, SERIF, True)
    p.lines(
        14,
        241,
        [
            "V 1. tahu vezmeš ze zápisu qo. V 7. tahu je na malém kotouči pod šipkou 54.",
            "Vezmeš tedy pouze q a další o napíše i. V obou případech zůstane velký kotouč",
            "na 53. Šest zelených řádků ukazuje, co postupně píše stejné vstupní u.",
        ],
        5.25,
        9.7,
    )
    p.bar(14, 259, 196, 259)
    p.lines(
        14,
        266,
        [
            "Klíč jsem sestavila pro f108v.40, slova 4 až 6. Se stejným pravidlem pro q a nejvýš 22 výjimkami",
            "šlo na vzor od druhého tahu napasovat nejméně 189 ze 199 dalších úryvků herbáře. Každý dostal",
            "vlastní klíč. Vstupy pro první k, o a t musely být různé. Význam rukopisu zůstává otevřený.",
        ],
        4.7,
        8.6,
        GRAY,
    )
    return p


def small_table(p, x, w, fields, data):
    p.rect(x, 53, w, 7, DARK)
    for pos, key in fields:
        p.text(x + pos, 56.5, key, 8, "white", bold=True)
    for i, row in enumerate(data):
        y = 63 + 5.9 * i
        if i % 2 == 0:
            p.rect(x, y - 2.95, w, 5.9, LIGHT)
        for k, ((pos, _), value) in enumerate(zip(fields, row)):
            p.text(x + pos, y, value, 9.0, RUST if k == len(fields) - 1 else INK, MONO, k == len(fields) - 1)
    p.bar(x, y + 3, w + x, y + 3)


def instructions(card):
    p = Sheet()
    heading(p, 2, "KLÍČ")
    p.text(14, 29, "Jeden tah na písmeno", 22, INK, SERIF, True)
    p.lines(
        14,
        40,
        [
            "Dílky jsou od 1 do 68. Řádek je hnědé číslo od 1 do 17 na velkém kotouči před tahem.",
            "R1 je na velkém kotouči. Na malém je zelený prstenec R3 a blíž středu hnědý R4.",
        ],
        5,
        9.6,
    )

    def line(r):
        return r["letter"], "R" + r["ring"], r["spoke"], r["unit"]

    small_table(
        p,
        14,
        79,
        ((3, "Vstup"), (20, "Kruh"), (38, "Dílek"), (58, "Znak")),
        [line(card.default[c]) for c in sorted(card.default)],
    )
    small_table(
        p,
        98,
        98,
        ((3, "Řádek"), (23, "Vstup"), (41, "Kruh"), (59, "Dílek"), (78, "Znak")),
        [(r, *line(v)) for (r, c), v in sorted(card.changes.items())],
    )
    p.lines(14, 168, ["Vlevo je běžná abeceda.", "Vpravo je 22 výjimek.", "Přednost má vždy q."], 5.1, 10, OCEAN)
    p.text(14, 199, "Když píšeš", 13, INK, SERIF, True)
    p.lines(
        14,
        207,
        [
            "1   Souhlasí vstup s malým zeleným písmenem na velkém kotouči pod šipkou? Pak otoč",
            "     oběma na velkou 53. Je-li malé číslo 1 až 34, napiš qo. Při 35 až 68 napiš jen q.",
            "2   Jinak hledej řádek a vstup vpravo. Když tam dvojice chybí, použij tabulku vlevo.",
            "     Otoč oběma kotouči na uvedený dílek příslušného kruhu. Opiš znak pod šipkou.",
            "3   Velký kotouč přidrž. Jen malý vrať na 4. Stejně jej vracej i při čtení.",
        ],
        5.1,
        9.55,
    )
    p.text(14, 239, "Když čteš", 13, INK, SERIF, True)
    p.lines(
        14,
        247,
        [
            "Při q otoč oběma na velkou 53 a z malého přečti vstup. Zvol délku jako v kroku 1.",
            "Jinak najdi řádek a znak vpravo. Když chybí, hledej znak vlevo. Otoč jako při psaní.",
            "Ověř, že nalezené písmeno by opravdu napsalo tento znak. Při neshodě čtení končí.",
            "Ber aiin, al, ar, ch a sh vcelku. Zbytek čti po jednom znaku.",
        ],
        5.1,
        9.55,
    )
    p.bar(14, 270, 196, 270)
    p.lines(
        14,
        276,
        [
            "Výběr prstence a dílku je součástí tohoto zkušebního klíče. Při R1 přivádíš pod šipku",
            "uvedený dílek velkého kotouče. Při R3 nebo R4 přivádíš dílek malého kotouče.",
        ],
        4.6,
        8.7,
        GRAY,
    )
    return p


def outer(p, card):
    cy = 87
    p.circle(105, cy, BASE, "white", INK, 1)
    for r in (74.7, 70.5, 66.1, 60.5):
        p.circle(105, cy, r, edge=FINE, width=0.42)
    for s in ORDER:
        angle = (s - 42) * 360 / 68
        edge = angle - 180 / 68
        split = slot(s) == 1
        p.bar(*point(cy, 60.7, edge), *point(cy, 79.7, edge), INK if split else FINE, 0.8 if split else 0.34)
        if s in (42, 53):
            p.circle(*point(cy, 77.1, angle), 2.45, DARK if s == 42 else RUST, "none")
        label(p, cy, 77.1, angle, s, 8.8, "white" if s in (42, 53) else INK, MONO, True)
        label(p, cy, 72.6, angle, slot(s), 7.8, RUST, MONO, True)
        label(p, cy, 68.3, angle, card.priority(s), 9, OCEAN, MONO, True)
        if (1, s) in card.contacts:
            label(p, cy, 63.4, angle, card.contacts[1, s], 9, INK, MONO, True)
    p.cross(105, cy)
    p.text(105, cy - 21, "Velký kotouč", 17, INK, SERIF, True, "center")
    p.text(105, cy - 11, "R1     /     VÝCHOZÍ DÍLEK 42", 8, OCEAN, SANS, True, "center")
    p.text(105, cy + 13, "Navrch polož menší kotouč.", 10, align="center")
    p.text(105, cy + 21, "Výřez z obvodu čti od kraje ke středu.", 9, GRAY, align="center")


def inner(p, card):
    cy = 230
    p.circle(105, cy, SMALL, "white", INK, 1)
    for r in (55, 49, 41.4, 34):
        p.circle(105, cy, r, edge=FINE, width=0.45)
    for s in ORDER:
        angle = (s - HOME) * 360 / 68
        edge = angle - 180 / 68
        p.bar(
            *point(cy, 34.2, edge), *point(cy, 59.8, edge), INK if slot(s) == 1 else FINE, 0.7 if slot(s) == 1 else 0.35
        )
        c = OCEAN if s <= 34 else RUST
        if s == HOME:
            p.circle(*point(cy, 57.4, angle), 2.25, DARK, "none")
        label(p, cy, 57.4, angle, s, 7.3, "white" if s == 4 else c, MONO, True)
        p.circle(*point(cy, 52, angle), 2.14, LIGHT if s <= 34 else PALE, "none")
        label(p, cy, 52, angle, card.latin(s), 9.2, INK, MONO, True)
        for r, v, fg in ((3, 45.1, OCEAN), (4, 37.7, RUST)):
            if (r, s) in card.contacts:
                w = card.contacts[r, s]
                x, y = point(cy, v, angle)
                orient = (-angle + 90) if len(w) >= 2 else -angle
                p.text(x, y, w, 7.4 if len(w) > 2 else 8.3, fg, MONO, True, "center", orient)
    p.cross(105, cy)
    p.text(105, cy - 19, "Písmena", 14, INK, SERIF, True, "center")
    p.text(105, cy - 11, "R3", 9, OCEAN, SANS, True, "center")
    p.text(105, cy - 6, "R4", 9, RUST, SANS, True, "center")
    p.text(105, cy + 8, "Po tahu vrať na 4.", 8.5, INK, SANS, True, "center")
    p.text(105, cy + 15, "1 až 34    qo", 8.5, OCEAN, MONO, True, "center")
    p.text(105, cy + 20, "35 až 68   q", 8.5, RUST, MONO, True, "center")


def cutouts(card):
    p = Sheet()
    outer(p, card)
    inner(p, card)
    p.text(10, 11, "03   /   04", 7, GRAY, bold=True)
    p.text(10, 281, "VYSTŘIHNI", 7, GRAY, bold=True)
    p.text(10, 286, "PO OBVODU", 7, GRAY, bold=True)
    return p


def backing(card):
    p = Sheet()
    heading(p, 4, "PODLOŽKA")
    p.text(105, 21, "PEVNÁ ŠIPKA", 8, INK, bold=True, align="center")
    p.ax.add_patch(Polygon([(101.7, 24), (108.3, 24), (105, 30)], closed=True, color=INK))
    p.circle(105, 111, BASE, edge=FINE, width=1)
    p.circle(105, 111, SMALL, edge=FINE)
    p.cross(105, 111)
    p.text(105, 89, "Spoj středy", 16, INK, SERIF, True, "center")
    p.text(105, 100, "Do středu patří papírový spojovač.", 10, GRAY, align="center")
    p.text(105, 123, "Vytiskni listy 3 a 4 ve stejném měřítku.", 10, align="center")
    p.text(105, 130, "Vyřízni oba kotouče po obvodu a polož je sem.", 10, align="center")
    p.text(105, 137, "Navrchu je menší. Podložka zůstává stát.", 10, align="center")
    p.text(14, 201, "Než začneš", 14, INK, SERIF, True)
    p.lines(
        14,
        209,
        [
            "Pod šipku nastav velkou 42 a malou 4. Na velkém kotouči uvidíš od kraje číslo 42,",
            "hnědý řádek 8 a zelené r. Je to právě r, které v prvním tahu přivolá q.",
            "Otáčej oběma spolu na velkou 53. Na malém dorazí dílek 15 s písmenem r.",
            "Patří do první poloviny, takže napiš qo. Pak vrať pouze malý kotouč na 4.",
        ],
        5.2,
        9.8,
    )
    p.text(14, 238, "Samostatná zkouška", 14, INK, SERIF, True)
    p.lines(
        14,
        246,
        [
            "Začni na velké 53 a malé 4. Zkus přečíst keedyqokeedy. Vyjde sucuseiuscum.",
            "Hned na začátku ti pomůže výjimka pro řádek 2. Znak k dává s na R4 na dílku 18.",
            "Po prvním tahu stojí velký kotouč na 67.",
        ],
        5.2,
        9.8,
    )
    p.bar(14, 264, 196, 264)
    p.lines(
        14,
        270,
        [
            "Obě kola mají 68 dílků. Zobrazené výstupy jsou výběr z projektové mřížky f57v podle I563 a I564.",
            "Ostatní kontakty jsem nechala prázdné. Latinská písmena, barvy a pravidla jsem pro ukázku doplnila.",
            "Pořadí písmen na druhé řadě je zvolené podle úryvku. Totéž platí pro výjimky na kartě.",
        ],
        4.65,
        8.45,
        GRAY,
    )
    return p


def run(directory):
    c = Card(directory)
    info = {"Title": "Dvakrát qokeedy", "CreationDate": None, "ModDate": None}
    with PdfPages(directory / "sucus.pdf", metadata=info) as pdf:
        for page in (walk, instructions, cutouts, backing):
            pdf.savefig(page(c).fig)


if __name__ == "__main__":
    run(output(__doc__))
