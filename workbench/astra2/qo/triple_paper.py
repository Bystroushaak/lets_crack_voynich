"""Print a self-contained Czech paper demonstration of three initial q cuts."""

import csv
from PIL import Image
from paper import INK
from paper import FINE
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from ink171 import CUTS
from ink171 import FIVE
from ink171 import cuts
from paper import LIGHT
from paper import SERIF
from paper import Sheet
from common import WHEEL
from common import write
from ink171 import TESTS
from common import output
from ink171 import accept
from paper import Polygon
from audit78 import replay
from audit_card import row
from audit_card import Card
from audit_card import head
from audit_paper import BIG
from third_cut import label
from third_cut import panel
from third_cut import trace
from audit_paper import DARK
from audit_paper import TEAL
from third_cut import verify
from audit78 import positives
from audit_card import circle
from audit_paper import CREAM
from audit_paper import SMALL
from audit_paper import inner
from audit_paper import outer
from box.sources import paths
from audit_card import repeated
from third_cut import Extension
from audit_paper import contacts
from ink171 import INK as FILLED
from itertools import permutations
from third_cut import possibilities
from audit_paper import instructions
from matplotlib.backends.backend_pdf import PdfPages

FLAGS = {13: 1, 14: 1, 31: 1, 47: 3, 64: 1}
VIEWS = (
    (1875, 451, 2219, 737),
    (2421, 1635, 2765, 1921),
    (1269, 2192, 1613, 2478),
    (653, 1131, 997, 1417),
)
SPELLINGS = (
    ("f83r.4", (1639, 443, 2230, 548), "shedy qekaiin chedy"),
    ("f83r.6", (1030, 593, 1664, 703), "olchedy qokaiin chedy"),
    ("f83r.11", (512, 916, 1167, 1018), "shedy qokaiin chkain"),
)


def header(p, n, section):
    p.text(14, 11, "F57V    /    TŘI DÉLKY JEDNOHO TAHU", 8, TEAL, bold=True)
    p.text(196, 11, f"{section}     /     {n} ZE 7", 8, GRAY, align="right", bold=True)
    p.bar(14, 16, 196, 16)


def title(n, section, name):
    p = Sheet()
    header(p, n, section)
    p.text(14, 29, name, 22.6, INK, SERIF, True)
    return p


def footer(p, a, b):
    p.bar(14, 267, 196, 267)
    p.lines(14, 274, [a, b], 4.7, 8.35, GRAY)


def window(p, folio, rect, x, y, w):
    with Image.open(paths.DATA / "scans" / (folio + ".jpg")) as source:
        l, t, r, b = rect
        h = w * (b - t) / (r - l)
        view = p.fig.add_axes([x / 210, 1 - (y + h) / 297, w / 210, h / 297])
        view.imshow(source.crop(rect), interpolation="none")
        view.set_axis_off()


def tokens(p, y, items, widths):
    x = 14
    for i, ((a, b), w) in enumerate(zip(items, widths, strict=True)):
        fill = (CREAM, LIGHT, PALE, LIGHT, CREAM)[i]
        p.rect(x, y, w - 0.65, 17, fill)
        p.text(x + w / 2, y + 5, a, 11, RUST if fill == PALE else TEAL, MONO, True, "center")
        p.text(x + w / 2, y + 12.3, b, 10.4, INK, MONO, True, "center")
        x += w
    assert x == 196


def first(card, hand):
    p = title(1, "PÍSAŘ A ČTENÁŘ", "Třikrát stejné písmeno")
    p.lines(
        14,
        41,
        [
            "Představ si, že máš přečíst dvě stejná slova za sebou. Poprvé vezmeš qok najednou.",
            "Podruhé si necháš k na další tah. Poznáš to podle toho, jak se zastavil malý kotouč.",
        ],
        5.05,
        9.7,
    )
    p.text(14, 55, "f80v.8    /    posledních pět slov", 9.6, TEAL, MONO, True)
    p.text(196, 55, "Začni na velké 14 a malé 6.", 9.5, GRAY, align="right")
    window(p, "f80v", (1740, 833, 2565, 936), 14, 60, 182)
    inputs = ["".join(m["letter"] for m in hand if m["word"] == i) for i in range(1, 6)]
    assert inputs == ["chih", "bsne", "busno", "bime", "ne"]
    tokens(p, 85, zip(inputs, FIVE.split()), [32, 44, 44, 36, 26])
    p.lines(
        14,
        109,
        [
            "Nahoře je zkušební vstup, pod ním přepis rukopisu. Mezery jsem přidala pro srovnání.",
            "Vstup vyšel z dodatečně sestaveného klíče. Neznám význam těch pěti slov.",
        ],
        5,
        9.5,
    )
    x = (16.5, 30, 44, 59.5, 74, 89)
    p.rect(14, 122, 89, 6.8, DARK)
    for pos, u in zip(x, ("Před", "Čti", "Malý", "Kruh", "Zápis", "Po")):
        p.text(pos, 125.5, u, 7.85, "white", bold=True)
    for j, m in enumerate(hand):
        y = 131.6 + j * 5.60
        focus = m["after"] == 53
        fill = LIGHT if m["word"] in (2, 4) else PALE if m["word"] == 3 else CREAM
        p.rect(14, y - 2.8, 89, 5.6, TEAL if focus else fill)
        if not j or m["word"] != hand[j - 1]["word"]:
            p.bar(14, y - 2.8, 103, y - 2.8, GRAY)
        for pos, k in zip(x, ("before", "letter", "spoke", "ring", "mark", "after")):
            v = "R" + str(m[k]) if k == "ring" else m[k]
            ink = RUST if k == "mark" else TEAL if k == "letter" else INK
            p.text(pos, y, v, 9.25, "white" if focus else ink, MONO, focus or k in ("letter", "mark"))
    p.bar(14, y + 2.8, 103, y + 2.8)
    p.text(110, 126, "Když píšeš b", 12.5, INK, SERIF, True)
    p.lines(
        110,
        135,
        [
            "V těchto třech případech máš na",
            "velkém zelené b. Otoč oběma na",
            "velkou 53. Z jejího qokar opiš tolik",
            "znaků, kolik určuje malý kotouč.",
        ],
        4.85,
        9.35,
    )
    for j, m in enumerate([r for r in hand if r["after"] == 53]):
        y = 160 + 8.1 * j
        p.rect(110, y - 3.85, 86, 7.7, LIGHT if j != 1 else PALE)
        p.text(113, y, f'{m["before"]} → 53', 9.6, INK, MONO, True)
        p.text(141, y, f'malá {m["spoke"]}', 9, GRAY, MONO)
        p.text(178, y, m["mark"], 10, TEAL, MONO, True)
    p.text(110, 191, "Když čteš q", 12.5, INK, SERIF, True)
    p.lines(
        110,
        200,
        [
            "Otoč stejně. Malá 47 ti řekne b.",
            "U středu má trojku. Škrtni celé qok.",
            "Příště malá 30 také ukáže b. Číslice",
            "chybí, takže škrtni dva znaky, qo.",
            "Na malé 64 je jednička. Zapiš b",
            "a škrtni jen q. Na o dojde příště.",
        ],
        5,
        9.35,
    )
    p.bar(14, 240, 196, 240)
    p.lines(
        14,
        247,
        [
            "Velký kotouč vždy nech, kde skončil. Malý vrať po každém písmenu na 6. Při mezeře",
            "nic neposouvej. Kartu klíče najdeš na listu 5. Kotouče a podložku na listech 6 a 7.",
            "Předchozí slovo qokain s touto kartou nepřečtu. Chybí mi zápis pro ain.",
        ],
        5.1,
        9.45,
    )
    footer(
        p,
        "Beinecke MS 408, f80v.8. ZL a IT se na těchto pěti slovech shodují.",
        "Čísla jsou dílky projektové mřížky o 68 polohách. Oba kotouče a klíč jsou moje pomůcka k pokusu.",
    )
    return p


def second(card, hand):
    p = title(2, "PROČ ZKOUŠET TŘI DÉLKY", "Co vynutí dvě stejná slova")
    p.lines(
        14,
        41,
        [
            "Zkus u q jen dvě možnosti. Vezmi q a pak o, nebo vezmi qo. Předpokládej, že samotné q",
            "končí vždy na stejném místě. Také qo má pevný cíl. Může být jinde. Čti bez hádání.",
        ],
        5.15,
        9.65,
    )
    for j, (f, w, line, raw) in enumerate(
        (
            ("f50r", (456, 338, 737, 425), 5, "qokchdy  qokchdy"),
            ("f78r", (645, 1211, 1118, 1329), 15, "qokchdy  qokedy"),
        )
    ):
        x = 14 + j * 93
        p.text(x, 56, f"{f}.{line}", 9.7, TEAL, MONO, True)
        window(p, f, w, x, 61, 89)
        p.text(x + 44.5, 94, raw, 10.6, INK, MONO, True, "center")
    p.bar(14, 101, 196, 101)
    p.text(14, 111, "Kde může být ke jeden tah?", 13.6, INK, SERIF, True)
    p.lines(
        14,
        121,
        [
            "Kdyby jedna cesta vždy brala ke, v qokchdy ji nepoužiješ. Za k je ch. Na kole chybí",
            "také úsek kch. Obě qokchdy na f50r tedy musí projít tou druhou cestou. Stejnou",
            "dvojici máš na f80v.8. Po prvním slově se znovu dostaneš k samostatnému k.",
            "Co se stane na f78r? První slovo je stejné. Druhé musí začít stejnou cestou jako",
            "na f50r. Ani v něm proto nesmíš vzít ke. Právě to ale potřebuje můj pokus s latinou.",
        ],
        5.35,
        9.55,
    )
    p.rect(14, 153, 182, 32, CREAM)
    for x, u, w in (
        (35, "nusno", "qo k ch d y"),
        (84, "bisne", "q o ke d y"),
        (133, "for", "o ked y"),
        (176, "te", "d al"),
    ):
        p.text(x, 161, u, 12, TEAL, MONO, True, "center")
        p.text(x, 170, w, 10.5, RUST, MONO, True, "center")
        p.text(x, 179, w.replace(" ", ""), 9, INK, MONO, True, "center")
    p.lines(
        14,
        193,
        [
            "Při startu 49 tohle kolo opravdu zapíše kus „…nus nobis ne forte“ z knihy O následování",
            "Krista. Třetí možnost, celé qok, zachrání opakování na f80v. Tím omezení obejdu.",
            "Další písmeno m by však dalo t. Za dal v rukopisu následuje o.",
        ],
        5.1,
        9.45,
    )
    p.text(14, 218, "Kolik jsem si směla vybrat", 13.5, INK, SERIF, True)
    p.lines(
        14,
        228,
        [
            "Na dílku 64 už z latiny potřebuji q. Na dalších třech kopiích b mám celkem 27 voleb",
            "délek. Pět jich připustí zdvojení a qoty. Když přidám sheol a dy, zbývají tři. Jediná",
            "z nich mění jen dva dílky proti původnímu pravidlu, kdy každé b na 53 dávalo q.",
            "Vytištěná karta přečte 640 z 1 495 dalších trojic začínajících na qok. Přeházením",
            "stejných délek na b dostanu 640 až 643. Pořadí jsem vybrala podle ukázky na f80v.",
        ],
        5.15,
        9.45,
    )
    footer(
        p,
        "Předpokládám jeden klíč, žádný posun při mezeře a čtení bez hádání dalších znaků. Přepis beru doslova.",
        "Na f78r začínám druhým slovem. Čtení jsem vybrala po prohledání 43 knih. Znovu nastavuji začátek úryvku.",
    )
    return p


def third(card, hand):
    p = title(3, "VÝBĚR PODLE OBRÁZKU", "Záleží na vyplněné smyčce?")
    p.lines(
        14,
        41,
        [
            "Na řadě sedmnácti znaků se čtyřikrát vrátí sousedé 170 a 171. Na prvních dvou kopiích",
            "171 vidím jednu smyčku vyplněnou. V tabulce pod výřezy je moje pravidlo pro velkou 53.",
        ],
        5.05,
        9.5,
    )
    for i, view in enumerate(VIEWS):
        x = 14 + 46 * i
        window(p, "f57v", view, x, 53, 44)
        p.rect(x, 90.3, 44, 6.6, DARK)
        p.text(x + 22, 93.6, f"ČTVRTINA  {i+1}", 7.9, "white", bold=True, align="center")
        for j, (mark, c) in enumerate(((170, "b"), (171, "r"))):
            pos = 13 + j + 17 * i
            assert WHEEL.row[pos - 1] == f"@{mark};" and card.latin[repeated(pos)] == c
            y = 100.7 + 7.5 * j
            p.rect(x, y - 3.6, 44, 7.2, LIGHT if not j else PALE)
            p.text(x + 2, y, f"{mark} {c}", 8.3, GRAY, MONO)
            p.text(x + 17, y, f"{pos}", 9.2, INK, MONO, True)
            p.text(x + 25, y, "→", 9, GRAY, MONO)
            p.text(x + 31, y, "qok"[: FLAGS.get(pos, 2)], 9.4, RUST if j else TEAL, MONO, True)
    p.text(14, 122, "Dvě místa na f107v", 13.6, INK, SERIF, True)
    window(p, "f107v", (754, 1142, 1198, 1263), 14, 130, 73)
    window(p, "f107v", (674, 2404, 1363, 2559), 91, 128, 105)
    p.text(50.5, 157, "18   qokchey qekchdy", 9.25, INK, MONO, True, "center")
    p.text(143.5, 157, "38   okchey qokchey qokaiin", 9.25, INK, MONO, True, "center")
    p.lines(
        14,
        167,
        [
            "Na řádku 18 začni na 12. Vezmi celé qok, potom ch, e, y. Z velké 28 na 53 dojedeš",
            "s malou 31. Přečti r a vezmi jen q. Zbývá ekchdy. Kdyby se tu vždy bralo qo, čtení",
            "skončí. Na řádku 38 začni na 1. Po okchey dojedeš z 61 na 53 s malou 66. Ta bere qo.",
            "Samotná dvojice slov z řádku 18 by dovolila zkrátit i 66. Právě okchey to vylučuje.",
        ],
        5.1,
        9.4,
    )
    p.bar(14, 190, 196, 190)
    p.text(14, 200, "Co zbyde po kontrole", 13.6, INK, SERIF, True)
    p.lines(
        14,
        210,
        [
            "Nechala jsem všech 59 tahů z f78r a f80v. Ze 120 možných změn na jednom dílku",
            "pomůže oběma řádkům jen zkrácení na 31. Z 55 dvojic sousedních čtvrtin vyhoví",
            "jen 14 a 31. Tak vznikla shoda s výplní. Samotná 31 stačí.",
            "Na 2 625 dalších dvojicích slov přibylo 11 čitelných a jedna přestala vycházet.",
            "Stejný nebo větší přírůstek má 34 z 55 nastavení. Každé dvojici povoluji nový start.",
            "S jednou další opravou karty mohu přesunout krátké q na 9. Se dvěma vystačím",
            "s původní 64. Číslo 31 tedy závisí i na tom, jak krátkou kartu jsem chtěla.",
        ],
        5.1,
        9.45,
    )
    footer(
        p,
        "Beinecke MS 408, f57v a f107v. Výřezy nechávám v orientaci stránky. Používám znak 171 z řady R2.",
        "Tabulka délek je pokus. Vybraná místa už jsem znala. Z obrázku samotného nedokážu pravidlo vyčíst.",
    )
    return p


def fourth(card, hand):
    p = title(4, "JINÁ MOŽNOST", "Co když je to jen pravopis?")
    p.lines(
        14,
        41,
        [
            "Představ si, že máš napsat qo a další tah začíná k, t, p nebo f. Můžeš očko zavřít,",
            "nechat je otevřené nebo je vynechat. Všechny tři tvary přečteš stejně, pokud při q",
            "podle polohy víš, že máš čekat právě qo. Samostatného q ani celého qok se to netýká.",
        ],
        5.05,
        9.6,
    )
    for j, (tag, rect, s) in enumerate(SPELLINGS):
        y = 60 + j * 21
        window(p, "f83r", rect, 14, y, 95)
        p.text(115, y + 3.5, tag, 9.1, TEAL, MONO, True)
        p.text(115, y + 11.5, s, 10.05, INK, MONO, True)
    p.lines(
        14,
        129,
        [
            "Na řádku 4 a 11 předchází shedy. Následující slovo začíná v obou případech ch.",
            "Na řádku 6 se vrací celé chedy. Kdyby původní zápis byl pokaždé qokaiin,",
            "samotné předchozí slovo a začátek dalšího nedokážou vybrat mezi e a o.",
        ],
        5.05,
        9.45,
    )
    p.text(14, 151, "Kdy by čtenář ztratil písmeno", 13.6, INK, SERIF, True)
    p.lines(14, 161, ["Začni na velké 58. První písmeno a dá qo. Oba následující postupy končí na velké 18."], 5, 9.45)
    p.rect(14, 168, 182, 7, DARK)
    for x, s in zip((17, 49, 86, 163), ("Vstup", "Zápis", "Co udělá písař", "Na listu")):
        p.text(x, 171.5, s, 8.35, "white", bold=True)
    for i, (plain, raw, change) in enumerate(
        (("a u", "qo k", "Nechá očko otevřené."), ("a h d", "qo e k", "Vynechá o před e."))
    ):
        y = 180 + 10 * i
        assert card.encode(58, plain.replace(" ", "")) == (raw.replace(" ", ""), 18)
        p.rect(14, y - 4.9, 182, 9.8, LIGHT if not i else PALE)
        p.text(17, y, plain, 10, TEAL, MONO, True)
        p.text(49, y, raw, 10, INK, MONO, True)
        p.text(86, y, change, 9.6)
        p.text(163, y, "qek", 10.6, RUST, MONO, True)
    p.lines(
        14,
        204,
        [
            "Čtenář nepozná ani z pokračování, zda měl číst au nebo ahd. Musíš se domluvit předem.",
            "Pro první postup můžeš u qok povolit qek i qk. Před skutečným ek ale o vždy napiš.",
            "Pro druhý postup smíš o vynechat před vším kromě dalšího o. Čekáš-li na kole qo,",
            "pak qek rozvineš na qoek. Také qoo musí zůstat qoo. Obě dohody fungují zvlášť.",
        ],
        5.05,
        9.4,
    )
    p.lines(
        14,
        232,
        [
            "U 26 výskytů qe před šibenicí je verze s qo místo qe na témže listu 11krát. Verze",
            "s přidaným o se tam neobjeví ani jednou. V celém vzorku je ale před šibenicí 3 557",
            "začátků qo proti pouhým 20 qoe. Už z toho má první postup velkou výhodu.",
        ],
        5.05,
        9.4,
        TEAL,
    )
    footer(
        p,
        "Beinecke MS 408, f83r. Počítám začátky slov ve shodě přepisů ZL a IT. Na listu 1 až 3 čtu doslova.",
        "Obě dohody zvlášť přečtou i ukázku z f107v.18 bez zkrácení na 31. Dávají odlišný vstup.",
    )
    return p


def tools(card, hand):
    p = Sheet()
    faces = contacts(card)
    faces[1, 53] = "qok"
    outer(p, card, faces, (12, 14, 29, 63))
    inner(p, card, faces, FLAGS)
    p.text(10, 11, "06   /   07", 7, GRAY, bold=True)
    p.text(10, 281, "VYSTŘIHNI", 7, GRAY, bold=True)
    p.text(10, 286, "PO OBVODU", 7, GRAY, bold=True)
    return p


def frame(card, hand):
    p = Sheet()
    header(p, 7, "PODLOŽKA")
    p.text(105, 21, "PEVNÁ ŠIPKA", 8, INK, bold=True, align="center")
    p.ax.add_patch(Polygon([(101.7, 24), (108.3, 24), (105, 30)], closed=True, color=INK))
    p.circle(105, 111, BIG, edge=FINE, width=1)
    p.circle(105, 111, SMALL, edge=FINE)
    p.cross(105, 111)
    p.text(105, 89, "Spoj středy", 16, INK, SERIF, True, "center")
    p.text(105, 100, "Do středu patří papírový spojovač.", 10, GRAY, align="center")
    p.text(105, 123, "Vytiskni listy 6 a 7 ve stejném měřítku.", 10, align="center")
    p.text(105, 130, "Vystřihni oba kotouče a polož je sem.", 10, align="center")
    p.text(105, 137, "Navrchu je menší. Podložka zůstává stát.", 10, align="center")
    p.text(14, 202, "Začni rovnou u prvního qokchdy", 13.8, INK, SERIF, True)
    p.lines(
        14,
        211,
        [
            "Chceš napsat bsne. Pod šipku nastav velkou 12 a malou 6. Na velkém máš zelené b.",
            "Otoč oběma spolu na velkou 53. Na malé 47 vidíš b a u středu trojku. Napiš qok.",
            "Malý vrať na 6. Pro s hledej řádek 2 na kartě. Výjimka chybí, takže v levé tabulce",
            "najdeš R3, dílek 45. Otoč oběma na malou 45, napiš ch. Velký zůstane na 24.",
        ],
        5.05,
        9.45,
    )
    p.lines(
        14,
        235,
        [
            "Malý vrať na 6. Pro n otoč oběma na malou 10 a opiš z R4 d. Velký je na 28.",
            "Malý vrať na 6. Pro e otoč oběma na malou 7 a opiš z R3 y. Velký je na 29.",
            "Malý vrať na 6. Teď napiš busno. Zase máš zelené b, tentokrát k velké 53 přijede",
            "malá 30. Bez číslice u středu piš jen qo. Pro další písmeno u se podívej po hnědé.",
        ],
        5.05,
        9.45,
    )
    footer(
        p,
        "Malé číslice 1 a 3 u středu platí jedině při příjezdu na velkou 53. Bez číslice vezmi dva znaky.",
        "Modré kroužky kolem čísel na obvodu velkého kotouče označují čtyři polohy z první ukázky.",
    )
    return p


def check(directory, card, hand):
    def read(name):
        with (directory / (name + ".tsv")).open() as handle:
            return list(csv.DictReader(handle, delimiter="\t"))

    faces = contacts(card)
    faces[1, 53] = "qok"
    assert FLAGS == {s: v for s, v in cuts(card).items() if v != 2}
    for s in range(1, 69):
        priority = {card.latin[repeated(j + 6 - s)]: j for j in (53, 18)}
        seen = set()
        for c, i in card.key.items():
            if c in priority:
                j = priority[c]
                p = circle(j + 6 - s)
                r = 1
                u = faces[1, 53][: FLAGS.get(p, 2)] if j == 53 else {"s": "ke", "o": "ked"}.get(c, "k")
            else:
                r, t, u = card.edits.get((row(s), i), card.base[i])
                assert faces[r, t] == u
                p = t if r != 1 else circle(t + 6 - s)
                j = circle(s + p - 6)
            assert card.latin[repeated(p)] == c and card.rows[s, c] == (p, j, r, u)
            assert head(u) not in seen
            seen.add(head(u))
        assert len(seen) == 17
    trace_data = list(replay(positives(directory)[1]))
    verify(card, hand + trace_data)
    assert card.encode(12, "bsne") == ("qokchdy", 29)
    assert card.encode(29, "busno") == ("qokchdy", 63)
    assert card.encode(63, "bime") == ("qoty", 23)
    assert card.encode(49, "nusnobisneforte") == ("qokchdyqokedyokedydal", 41)
    assert card.decode(12, TESTS[0][-1].replace(" ", "")) == ("bsherhdsno", 63)
    assert card.decode(1, TESTS[2][-1].replace(" ", "")) == ("ilshemushemuo", 3)
    assert not accept(card, "qokain")
    cov = [r for r in read("third_coverage") if r["scope"] == "other" and r["width"] == "3" and r["cuts"] != "1111"]
    assert {r["sites"] for r in cov} == {"1495"}
    numbers = [int(r["passed"]) for r in cov]
    assert (min(numbers), max(numbers)) == (638, 641)
    assert next(r["passed"] for r in cov if r["cuts"] == "1231") == "638"
    items = list(panel())
    with_marks = []
    for perm in permutations((1, 2, 3)):
        trial = Extension(card, perm + (1,), dict.fromkeys(FILLED, 1))
        target = next(r for r in possibilities(trial, items) if r["scope"] == "other" and r["width"] == 3)
        with_marks.append(dict(cuts=label(trial.cuts), **target))
    assert sorted(r["passed"] for r in with_marks) == [640, 640, 641, 641, 641, 643]
    assert with_marks[0]["cuts"] == "1231" and with_marks[0]["passed"] == 640
    write(directory / "ink171_triples.tsv", with_marks)
    for text, n in (("qokchdy qokchdy qoty", 5), (FIVE, 3)):
        raw = [r for r in read("third_cut") if r["text"] == text and int(r["split"])]
        assert len(raw) == n
    assert [r["cuts"] for r in raw if int(r["edits"]) == 2] == ["1231"]
    for mode, n in (("one", 120), ("half", 55)):
        scan = [r for r in read("ink171_scan") if r["mode"] == mode and int(r["full"])]
        assert len(scan) == n and sum(int(r["three"]) for r in scan) == 1
    comparisons = [
        r for r in read("ink171_transfer") if r["scope"] == "other" and r["count"] == "sites" and " " in r["name"]
    ]
    assert len(comparisons) == 55 and sum(int(r["net"]) >= 10 for r in comparisons) == 34
    assert next((r["n"], r["gain"], r["lost"]) for r in comparisons if r["name"] == "14 31") == ("2625", "11", "1")
    assert [r["on_side"] for r in read("rewrite_stats") if r["sample"] == "agreement" and r["family"] == "qeX"] == [
        "11",
        "0",
        "11",
    ]
    print("All 1156 printed entries, worked passages and selected counts passed.")


def run(directory):
    card = Extension(Card.load(directory), CUTS, dict.fromkeys(FILLED, 1))
    hand = list(trace(card, 14, FIVE))
    check(directory, card, hand)
    info = {"Title": "Tři délky jednoho tahu   /   Papírové kolo f57v", "CreationDate": None, "ModDate": None}
    with PdfPages(directory / "tri-delky.pdf", metadata=info) as pdf:
        for page in (first, second, third, fourth, instructions, tools, frame):
            if page is instructions:
                sheet = page(card, hand, header=header)
            else:
                sheet = page(card, hand)
            pdf.savefig(sheet.fig)


if __name__ == "__main__":
    run(output(__doc__))
