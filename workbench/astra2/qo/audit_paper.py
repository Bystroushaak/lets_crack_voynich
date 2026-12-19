"""Print two independently set f78r trials, their failed predictions, key and paper wheels."""

import csv
from PIL import Image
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
from audit78 import TEXT
from common import output
from paper import Polygon
from audit78 import replay
from audit_card import row
from audit_card import Card
from audit_card import HOME
from audit_card import head
from audit78 import positives
from audit_card import circle
from box.sources import paths
from audit_card import priority
from audit_card import repeated
from audit_card import validate
from audit78 import verify_pages
from matplotlib.backends.backend_pdf import PdfPages

DARK = "#163740"
TEAL = "#05645f"
CREAM = "#f5f2e9"
ORDER = range(1, 69)
BIG = 80
SMALL = 58
SECTIONS = {7: ("aud", "itse", "ruus", "tuus", "se", "ruus", "tuus"), 15: ("nusno", "bisne", "for", "te")}
WINDOWS = {7: (353, 702, 1629, 804), 15: (654, 1207, 1448, 1312)}


def heading(p, n, text):
    p.text(14, 11, "F78R     /     ČTENÍ S KOLEM F57V", 8, OCEAN, bold=True)
    p.text(196, 11, f"{text}     /     {n} Z 5", 8, GRAY, align="right", bold=True)
    p.bar(14, 16, 196, 16)


def scan(p, n, y):
    with Image.open(paths.DATA / "scans" / "f78r.jpg") as picture:
        win = WINDOWS[n]
        l, t, r, b = win
        h = 182 * (b - t) / (r - l)
        view = p.fig.add_axes([14 / 210, 1 - (y + h) / 297, 182 / 210, h / 297])
        view.imshow(picture.crop(win), interpolation="none")
        view.set_axis_off()


def printed(p, n, y):
    latin = SECTIONS[n]
    step = 182 / len(latin)
    for i, (word, cipher) in enumerate(zip(latin, TEXT[n].split(), strict=True)):
        x = 14 + i * step
        fill = LIGHT if word in ("ruus", "bisne") else PALE if word in ("tuus", "for") else CREAM
        p.rect(x, y, step - 0.6, 18, fill)
        p.text(x + step / 2, y + 5, word, 10.6, TEAL if fill != PALE else RUST, MONO, True, "center")
        p.text(x + step / 2, y + 12.6, cipher, 10.2, INK, MONO, True, "center")


def overview(card, moves):
    p = Sheet()
    heading(p, 1, "DVA ÚRYVKY")
    p.text(14, 30, "Servus tuus", 26, INK, SERIF, True)
    p.text(14, 43, "Jak se dá na sedm slov rukopisu napasovat opravdová věta a kde to praskne.", 10.8)
    p.lines(
        14,
        53,
        [
            "V knize O následování Krista jsem našla dvě místa, která jdou s jedním dodatečně",
            "sestaveným klíčem psát i číst. Pro každý úryvek jsem směla nastavit jiný začátek.",
        ],
        5.2,
        9.8,
    )
    p.text(14, 70, "f78r.7    /    slova 1 až 7", 10, TEAL, MONO, True)
    p.text(196, 70, "audit servus tuus servus tuus", 11, INK, SERIF, True, "right")
    scan(p, 7, 75)
    printed(p, 7, 92)
    p.lines(
        14,
        117,
        [
            "Čti horní políčka za sebou. Latinské „v“ píšu jako „u“. Obě „servus“ se dělí na „se“",
            "a „ruus“. První „se“ přitom patří do stejného políčka jako „it“ z konce „audit“.",
        ],
        5.2,
        9.5,
    )
    p.text(14, 134, "f78r.15    /    slova 2 až 5", 10, TEAL, MONO, True)
    p.text(196, 134, "…nus nobis ne forte", 11, INK, SERIF, True, "right")
    scan(p, 15, 139)
    printed(p, 15, 165)
    p.lines(
        14,
        190,
        [
            "Tady začínám až koncem slova dominus. Všimni si rozdílu mezi qokedy a okedy.",
            "Pro bisne opíšu kousek ke z rkedam. Pro for vezmu ze stejného místa celé ked.",
        ],
        5.2,
        9.6,
    )
    p.bar(14, 203, 196, 203)
    p.text(14, 213, "Další písmeno už nesedí", 15, INK, SERIF, True)
    for i, (n, more, actual, expected) in enumerate(((7, "ego", "y", "s"), (15, "moriamur", "t", "o"))):
        s = 56 if n == 7 else 41
        assert card.encode(s, more[0])[0] == actual
        y = 224 + i * 9
        p.rect(14, y - 4, 182, 8, LIGHT if not i else PALE)
        p.text(18, y, f"f78r.{n}", 9, INK, MONO, True)
        p.text(52, y, more, 9.8, INK, MONO, True)
        p.text(99, y, f"Klíč píše  {actual}", 9.4, RUST, MONO, True)
        p.text(148, y, f"Na listu je  {expected}", 9.3, TEAL, MONO, True)
    p.lines(
        14,
        246,
        [
            "Ani při volbě jiných tahů a doplnění zbylých písmen se v tomhle modelu nedostanu",
            "přes or a začátek dalšího okeed na řádku 15. To platí i bez mezery mezi dal a or.",
            "Prošla jsem 43 knih a větu vybrala až podle shody. Její význam tak nic nedokládá.",
        ],
        5.35,
        9.6,
    )
    p.bar(14, 268, 196, 268)
    p.lines(
        14,
        275,
        [
            "Výřezy z Beinecke MS 408, f78r. Přepisy ZL a IT se na zobrazených skupinách znaků shodují.",
            "Latina podle projektového textu Imitatio Christi, od písmen 74 118 a 74 306 po zúžení na 17 písmen.",
        ],
        4.7,
        8.35,
        GRAY,
    )
    return p


def local_table(p, moves, line, x):
    rows = [m for m in moves if m["line"] == line]
    p.text(x, 52, f"f78r.{line}   /   začni na {rows[0]['before']}", 10, TEAL, MONO, True)
    keys = ("before", "letter", "spoke", "ring", "mark", "after")
    cols = (2.5, 17, 30, 44, 55, 75)
    p.rect(x, 57, 88, 7, DARK)
    for pos, u in zip(cols, ("Před", "Čti", "Malý", "Kruh", "Zápis", "Po")):
        p.text(x + pos, 60.5, u, 7.8, "white", bold=True)
    for i, m in enumerate(rows):
        y = 67 + 6 * i
        fill = (
            LIGHT
            if m["word"] in ((3, 6) if line == 7 else (3,))
            else PALE if m["word"] in ((4, 7) if line == 7 else (4,)) else CREAM
        )
        p.rect(x, y - 3, 88, 6, fill)
        if not i or m["word"] != rows[i - 1]["word"]:
            p.bar(x, y - 3, x + 88, y - 3, GRAY, 0.58)
        for pos, k in zip(cols, keys):
            v = ("R" + str(m[k])) if k == "ring" else m[k]
            p.text(
                x + pos,
                y,
                v,
                9.5,
                RUST if k == "mark" else TEAL if k == "letter" else INK,
                MONO,
                k in ("letter", "mark"),
            )
    p.bar(x, y + 3, x + 88, y + 3, GRAY, 0.58)


def walk(card, moves):
    p = Sheet()
    heading(p, 2, "VŠECHNY TAHY")
    p.text(14, 29, "Co udělá písař", 23, INK, SERIF, True)
    p.lines(
        14,
        39,
        [
            "Před a Po jsou polohy velkého kotouče. Sloupec Malý platí těsně po společném otočení.",
            "Pak malý vždy vrať na 6. Při mezeře s ničím nehýbej. Každý barevný blok je jedno slovo.",
        ],
        5.1,
        9.65,
    )
    local_table(p, moves, 7, 14)
    local_table(p, moves, 15, 108)
    p.text(108, 165, "Tři řezy do rkedam", 12, INK, SERIF, True)
    for i, (s, c, u, written) in enumerate(
        ((53, "u", "k", "r[k]edam"), (64, "s", "ke", "r[ke]dam"), (67, "o", "ked", "r[ked]am"))
    ):
        _small, big, r, w = card.move(s, c)
        assert w == u and big == 18 and r == 1
        y = 174 + 7 * i
        p.text(108, y, str(s), 9.5, GRAY, MONO)
        p.text(121, y, c, 10.2, TEAL, MONO, True)
        p.text(134, y, written, 10.1, RUST, MONO, True)
        p.text(172, y, "→ 18", 10, INK, MONO)
    p.lines(
        108,
        197,
        [
            "Čtenář při k otáčí oběma na velkou 18.",
            "Písmeno pod šipkou mu řekne, jak",
            "dlouhý kus má ze zápisu odebrat.",
        ],
        5.3,
        9.4,
    )
    p.bar(14, 222, 196, 222)
    p.text(14, 232, "Zkus přečíst qokedy dvakrát za sebou", 13.8, INK, SERIF, True)
    p.lines(
        14,
        242,
        [
            "Začni na velké 11 a malé 6. Při q otoč oběma na velkou 53. Na malé 48 najdeš r.",
            "Vezmi ze zápisu qo. Další tři tahy na k, e a dy ti dají u, u a s. Velký zůstane na 56.",
            "Znovu vidíš q. Tentokrát s velkou 53 dorazí malá 3 s písmenem t. Zbytek je stejný.",
            "Získáš ruus a tuus. Kdybys mezi slovy vrátil velký kotouč na 11, četl bys ruus dvakrát.",
        ],
        5.55,
        9.75,
    )
    p.bar(14, 268, 196, 268)
    p.lines(
        14,
        275,
        [
            "Na obou řádcích začni samostatně. Kdyby kotouče běžely stále dál, mezi úryvky by chyběly tahy",
            "na některá q. Podrobnosti jsou na podložce. Samotné kotouče vystřihni ze čtvrtého listu.",
        ],
        4.65,
        8.5,
        GRAY,
    )
    return p


def printed_row(i):
    return "10+" if i == 44 else str(i)


def key_table(p, x, w, fields, data):
    p.rect(x, 54, w, 7, DARK)
    for dx, title in fields:
        p.text(x + dx, 57.5, title, 8.15, "white", bold=True)
    for i, rec in enumerate(data):
        y = 63.7 + 5.23 * i
        if not i % 2:
            p.rect(x, y - 2.615, w, 5.23, LIGHT)
        if rec[0] == "10+":
            p.rect(x, y - 2.615, w, 5.23, PALE)
        for j, ((dx, _), v) in enumerate(zip(fields, rec, strict=True)):
            last = j == len(rec) - 1
            p.text(x + dx, y, v, 9.25, RUST if last else INK, MONO, last)
    p.bar(x, y + 2.615, x + w, y + 2.615)


def instructions(card, moves, header=None):
    p = Sheet()
    if header:
        header(p, 5, "KARTA KLÍČE")
    else:
        heading(p, 3, "KARTA KLÍČE")
    p.text(14, 29, "Jeden tah na písmeno", 23, INK, SERIF, True)
    p.lines(
        14,
        40,
        [
            "Pod šipkou čti na velkém kotouči od okraje jeho číslo, řádek, zelené písmeno pro q",
            "a hnědé pro k. Vždy se dívej před otočením. Poloha 44 i 61 má zvláštní řádek 10+.",
        ],
        5.05,
        9.75,
    )

    def entry(c, v):
        r, i, u = v
        return c, "R" + str(r), i, u

    key_table(
        p,
        14,
        79,
        ((3, "Vstup"), (21, "Kruh"), (39, "Dílek"), (58, "Zápis")),
        [entry(c, card.base[i]) for c, i in sorted(card.key.items())],
    )
    special = sorted((s, card.latin[i], v) for (s, i), v in card.edits.items())
    key_table(
        p,
        98,
        98,
        ((3, "Řádek"), (23, "Vstup"), (42, "Kruh"), (60, "Dílek"), (79, "Zápis")),
        [(printed_row(s), *entry(c, v)) for s, c, v in special],
    )
    p.text(14, 161, "Přednost mají q a k", 11.7, INK, SERIF, True)
    if header:
        p.lines(
            14,
            169,
            [
                "Zelené písmeno vede na velkou 53.",
                "Na malém najdi číslici u středu.",
                "1 dává q, 3 dává qok. Jinak piš qo.",
            ],
            4.55,
            9.05,
            TEAL,
        )
    else:
        p.lines(14, 170, ["Zelené písmeno vede na velkou 53.", "Pro b napiš q. Jinak napiš qo."], 4.95, 9.25, TEAL)
    p.lines(
        14,
        184,
        ["Hnědé písmeno vede na velkou 18.", "Pro s napiš ke, pro o napiš ked.", "Jinak napiš k."],
        4.95,
        9.25,
        RUST,
    )
    p.lines(14, 204, ["R1 je na velkém kotouči.", "R3 a R4 jsou na malém.", "Malý vždy vrať na 6."], 5, 9.4)
    p.text(14, 229, "Když píšeš", 13, INK, SERIF, True)
    p.lines(
        14,
        237,
        [
            "Pokud vstupní písmeno nevede na q ani k, hledej řádek s písmenem vpravo. Když dvojice",
            "chybí, vezmi údaj vlevo. Otoč oběma spolu na daný dílek a opiš uvedený kousek.",
        ],
        5.05,
        9.5,
    )
    p.text(14, 254, "Když čteš", 13, INK, SERIF, True)
    p.lines(
        14,
        262,
        [
            "Při q nebo k otoč na 53 nebo 18 a přečti vstup na malém kotouči. Odeber z textu tolik",
            "znaků jako při psaní. Jindy najdi první znak v tabulkách. Vyřaď volby přebité výjimkou",
            "nebo předností q a k. Ber aiin, al, am, ar, ch a sh vcelku. U t prověř i te, u d prověř i dy.",
            "Ověř celý zápis odvozený pro dané písmeno. Při neshodě skonči. Otáčíš stejně jako při psaní.",
        ],
        5.15,
        9.4,
    )
    return p


def contacts(card):
    labels = {(1, 53): "qo", (1, 18): "ked"}
    for v in card.entries():
        a = (v["ring"], v["spoke"])
        if a in labels:
            assert labels[a] == v["wrote"]
        labels[a] = v["wrote"]
    return labels


def outer(p, card, faces, starts=(58, 49)):
    cy = 87
    p.circle(105, cy, BIG, "white", INK, 0.95)
    for radius in (74.8, 70.7, 66.55, 62.6, 58.4):
        p.circle(105, cy, radius, edge=FINE, width=0.42)
    for s in ORDER:
        a = (s - 58) * 360 / 68
        edge = a - 180 / 68
        heavy = repeated(s) == 1
        p.bar(*point(cy, 58.55, edge), *point(cy, 79.7, edge), INK if heavy else FINE, 0.8 if heavy else 0.33)
        if s in (*starts, 53, 18):
            p.circle(*point(cy, 77.2, a), 2.42, DARK if s in starts else TEAL if s == 53 else RUST, "none")
        label(p, cy, 77.2, a, s, 8.75, "white" if s in (*starts, 53, 18) else INK, MONO, True)
        label(p, cy, 72.7, a, printed_row(row(s)), 7.35, GRAY, MONO, True)
        for r, target, ink in ((68.6, 53, TEAL), (64.6, 18, RUST)):
            c = card.latin[repeated(target + HOME - s)]
            assert priority(s, card.key[c])[1] == target
            label(p, cy, r, a, c, 9.35, ink, MONO, True)
        if (1, s) in faces:
            val = faces[1, s]
            label(p, cy, 60.5, a, val, 7.85 if len(val) > 2 else 8.6, INK, MONO, True)
    p.cross(105, cy)
    p.text(105, cy - 24, "Velký kotouč", 17, INK, SERIF, True, "center")
    p.text(105, cy - 14, "R1     /     DÍLKY 1 AŽ 68", 8, GRAY, SANS, True, "center")
    p.text(105, cy + 14, "Písmeno pro q vede na 53.", 10, TEAL, SANS, True, "center")
    p.text(105, cy + 22, "Písmeno pro k vede na 18.", 10, RUST, SANS, True, "center")
    p.text(105, cy + 32, "Navrch přijde malý kotouč.", 9, GRAY, align="center")


def inner(p, card, faces, counts=None):
    cy = 229
    p.circle(105, cy, SMALL, "white", INK, 0.95)
    for radius in (53.2, 48.2, 40, 32):
        p.circle(105, cy, radius, edge=FINE, width=0.42)
    for s in ORDER:
        a = (s - HOME) * 360 / 68
        edge = a - 180 / 68
        heavy = repeated(s) == 1
        p.bar(*point(cy, 32.2, edge), *point(cy, 57.9, edge), INK if heavy else FINE, 0.8 if heavy else 0.33)
        if s == HOME:
            p.circle(*point(cy, 55.55, a), 2.2, DARK, "none")
        label(p, cy, 55.55, a, s, 7.45, "white" if s == HOME else INK, MONO, True)
        p.circle(*point(cy, 50.7, a), 2.10, LIGHT, "none")
        label(p, cy, 50.7, a, card.latin[repeated(s)], 9.45, INK, MONO, True)
        if counts and s in counts:
            p.circle(*point(cy, 30, a), 1.31, TEAL if counts[s] == 1 else DARK, "none")
            label(p, cy, 30, a, counts[s], 7.65, "white", MONO, True)
        for ring, radius, ink in ((3, 44.1, TEAL), (4, 36, RUST)):
            if (ring, s) in faces:
                val = faces[ring, s]
                orient = -a + 90 if len(val) > 1 else -a
                p.text(*point(cy, radius, a), val, 7.85 if len(val) > 3 else 8.4, ink, MONO, True, "center", orient)
    p.cross(105, cy)
    p.text(105, cy - 19, "Písmena", 14, INK, SERIF, True, "center")
    p.text(105, cy - 11, "R3", 9, TEAL, SANS, True, "center")
    p.text(105, cy - 6, "R4", 9, RUST, SANS, True, "center")
    p.text(105, cy + 9, "Po tahu vrať na 6.", 8.65, INK, SANS, True, "center")
    if counts:
        p.text(105, cy + 15, "53   1 q   3 qok   jinak qo", 7.65, TEAL, MONO, True, "center")
    else:
        p.text(105, cy + 16, "53   b → q   jinak qo", 8.3, TEAL, MONO, True, "center")
    p.text(105, cy + 21, "18   s → ke   o → ked", 8.0, RUST, MONO, True, "center")


def cutouts(card, moves):
    p = Sheet()
    faces = contacts(card)
    outer(p, card, faces)
    inner(p, card, faces)
    p.text(10, 11, "04   /   05", 7, GRAY, bold=True)
    p.text(10, 281, "VYSTŘIHNI", 7, GRAY, bold=True)
    p.text(10, 286, "PO OBVODU", 7, GRAY, bold=True)
    return p


def backing(card, moves):
    p = Sheet()
    heading(p, 5, "PODLOŽKA")
    p.text(105, 21, "PEVNÁ ŠIPKA", 8, INK, bold=True, align="center")
    p.ax.add_patch(Polygon([(101.7, 24), (108.3, 24), (105, 30)], closed=True, color=INK))
    p.circle(105, 111, BIG, edge=FINE, width=1)
    p.circle(105, 111, SMALL, edge=FINE)
    p.cross(105, 111)
    p.text(105, 89, "Spoj středy", 16, INK, SERIF, True, "center")
    p.text(105, 100, "Do středu patří papírový spojovač.", 10, GRAY, align="center")
    p.text(105, 123, "Vytiskni listy 4 a 5 ve stejném měřítku.", 10, align="center")
    p.text(105, 130, "Vyřízni oba kotouče a polož je sem.", 10, align="center")
    p.text(105, 137, "Navrchu je menší. Podložka zůstává stát.", 10, align="center")
    p.text(14, 202, "První tři tahy dávají qokal", 14, INK, SERIF, True)
    p.lines(
        14,
        211,
        [
            "Začni na velké 58 a malé 6. Na velkém vidíš zelené a. Otoč oběma na velkou 53.",
            "Malá 1 má písmeno a. Napiš qo. Vrať malý na 6. Na velké 53 je teď hnědé u.",
            "Pro u otoč oběma na velkou 18. Malá 39 nese u. Napiš k. Vrať malý na 6.",
            "Pro d vezmi z karty R4, dílek 53. Otoč oběma na malou 53. Napiš al. Velký je na 65.",
        ],
        5.2,
        9.55,
    )
    p.text(14, 239, "Co se děje mezi ukázkami", 13, INK, SERIF, True)
    p.lines(
        14,
        247,
        [
            "Mezi úryvky zbývá v knize 163 písmen. Na pergamenu je mezi nimi patnáct q, vždy",
            "před ok nebo ot. Ze 720 doplnění šesti písmen abecedy dojede 44 na správné místo.",
            "Jen dvě by cestou nabídla patnáct q. Některá jsou hned za sebou, takže se tam",
            "nevejdou další tahy. Při novém nastavení na začátku řádku tato námitka odpadá.",
        ],
        5.15,
        9.45,
    )
    p.bar(14, 270, 196, 270)
    p.lines(
        14,
        276,
        [
            "Polohy opisovaných kousků jsou z projektové mřížky f57v. Oba kotouče, abeceda, barvy a výjimky",
            "jsou moje konstrukce pro tuto ukázku. Mezi prstenci R1, R3 a R4 si vybíráš podle karty.",
        ],
        4.7,
        8.45,
        GRAY,
    )
    return p


def check_paper(card, moves):
    """Check that the printed lookup alone is sufficient from every position."""
    faces = contacts(card)
    for s in ORDER:
        top = {}
        for target in (53, 18):
            top[card.latin[repeated(target + HOME - s)]] = target
        symbols = {}
        for c, i in card.key.items():
            if c in top:
                dest = top[c]
                p = circle(dest + HOME - s)
                mark = ("q" if c == "b" else "qo") if dest == 53 else ({"s": "ke", "o": "ked"}.get(c, "k"))
                assert faces[1, dest].startswith(mark)
                r = 1
            else:
                r, d, mark = card.edits.get((row(s), i), card.base[i])
                assert faces[r, d] == mark
                p = circle(d + HOME - s) if r == 1 else d
                dest = circle(s + p - HOME)
            assert card.latin[repeated(p)] == c
            assert (p, dest, r, mark) == card.rows[s, c]
            assert head(mark) not in symbols
            symbols[head(mark)] = c
        assert len(symbols) == 17
    for n, fragments in SECTIONS.items():
        labels = [r["word"] for r in moves if r["line"] == n]
        for j, word in enumerate(fragments, start=min(labels)):
            assert "".join(r["letter"] for r in moves if r["line"] == n and r["word"] == j) == word
    assert card.decode(11, "qokedyqokedy") == ("ruustuus", 56)
    print("Both excerpts, word boundaries and all printed lookup entries checked.")


def run(directory):
    verify_pages()
    with (directory / "audit_links.tsv").open() as handle:
        summary = list(csv.DictReader(handle, delimiter="\t"))
    link = next(v for v in summary if v["case"] == "2")
    assert [int(link[k]) for k in ("letters", "required", "total", "arrive", "enough_q", "separate")] == [
        163,
        15,
        720,
        44,
        2,
        0,
    ]
    card = Card.load(directory)
    assert len(card.edits) == 30
    record = positives(directory)[1]
    moves = list(replay(record))
    check_paper(card, moves)
    validate(card, record, moves)
    info = {"Title": "Servus tuus   /   Co lze napsat kolem f57v", "CreationDate": None, "ModDate": None}
    with PdfPages(directory / "servus-tuus.pdf", metadata=info) as pdf:
        for page in (overview, walk, instructions, cutouts, backing):
            pdf.savefig(page(card, moves).fig)


if __name__ == "__main__":
    run(output(__doc__))
