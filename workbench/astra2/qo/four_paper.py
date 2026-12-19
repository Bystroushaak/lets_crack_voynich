"""Make a working pair of discs, traces and limits for the four temporary homes."""

from paper import INK
from paper import FINE
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import SANS
from paper import LIGHT
from paper import SERIF
from paper import Sheet
from paper import label
from paper import point
from read68 import slot
from common import WHEEL
from four_homes import X
from four_homes import Y
from read68 import PAPER
from read68 import cycle
from read68 import trace
from common import output
from paper import Polygon
from read68 import decode
from read68 import encode
from read68 import letter
from common import sources
from read68 import DEFAULT
from read68 import contacts
from audit_paper import DARK
from audit_paper import TEAL
from four_homes import START
from audit_paper import CREAM
from four_homes import TARGET
from triple_paper import footer
from triple_paper import window
from bodies_next import read_tsv
from matplotlib.backends.backend_pdf import PdfPages

COUNT = 9
LONG = (944, 2441, 1725, 2554)
EVEN = (1486, 1431, 2076, 1553)
ODD = (597, 2683, 1333, 2796)
FIVE = (384, 2650, 1734, 2792)
END = (664, 929, 1475, 1046)
FIELDS = ((1940, 453, 2460, 921), (2150, 1695, 2730, 2253), (961, 1945, 1551, 2488), (650, 790, 1210, 1331))
SHORT = (3740, 1003, 3948, 1081)
DOUBLE = (1501, 1575, 1840, 1683)
SPECIAL = "#685487"
PURPLE = "#f1edf6"
TOUCH = {8: ("K", "kee", TEAL), 46: ("D", "dy", RUST), 56: ("V", "k", SPECIAL), 53: ("Q", "q / qo", INK)}


def header(p, i, topic):
    p.text(14, 11, "F57V    /    ČTYŘI NÁVRATY", 8, TEAL, bold=True)
    p.text(196, 11, f"{topic}     /     {i} Z {COUNT}", 8, GRAY, bold=True, align="right")
    p.bar(14, 16, 196, 16)


def title(i, topic, text):
    p = Sheet()
    header(p, i, topic)
    p.text(14, 29, text, 21.5, INK, SERIF, True)
    return p


def band(p, x, y, w, values, ink=TEAL, bg=LIGHT, s=11):
    size = w / len(values)
    for i, word in enumerate(values):
        p.rect(x + i * size, y, size - 0.65, 9, bg)
        p.text(x + (i + 0.5) * size, y + 4.5, word, s, ink, MONO, True, "center")


def first():
    p = title(1, "ZKOUŠKA NA F108V", "Třikrát stejné slovo")
    p.lines(
        14,
        41,
        [
            "Zkus napsat kus věty z knihy Michaela Scota. Na každé písmeno jednou otočíš oběma",
            "kotouči. Opíšeš jeden nebo víc znaků. Třikrát za sebou ti vyjde stejné slovo.",
        ],
        5,
        9.6,
    )
    p.text(14, 55, "f108v.40    /    slova 3–6", 9.6, TEAL, MONO, True)
    p.text(196, 55, "… animalium quedam habent corrium …", 10.2, GRAY, SERIF, align="right")
    window(p, "f108v", LONG, 14, 60, 182)
    band(p, 14, 88, 182, ("qokeedy", "qokeedy", "qokeedy", "qotey"), INK, CREAM)
    band(p, 14, 97.5, 182, ("m c u", "e d a m", "h a b", "e …"))
    p.lines(
        14,
        114,
        [
            "Vezmi poslední m z animalium, celé quedam a začátek habe ze slova habent. Na řadě",
            "sedmnácti písmen používám místo latinského q písmeno c. Dostaneš mcuedamhabe.",
            "Mezery v zeleném řádku jsem přidala až podle toho, jak vycházejí tahy.",
        ],
        5.05,
        9.45,
    )
    p.text(14, 136, "Kdy odtrhneš pero?", 13.1, INK, SERIF, True)
    for i, (letters, marks, home) in enumerate(
        (("mcu", ("qo", "kee", "dy"), 2), ("edam", ("q", "o", "kee", "dy"), 53), ("hab", ("qo", "kee", "dy"), 36))
    ):
        x = 14 + i * 61.1
        for j, (c, w) in enumerate(zip(letters, marks, strict=True)):
            width = 59.8 / len(marks)
            fill = PALE if i == 2 and j == 1 else LIGHT if j == 0 else CREAM
            p.rect(x + j * width, 144, width - 0.65, 20, fill)
            p.text(x + (j + 0.5) * width, 149.5, c, 12, TEAL, MONO, True, "center")
            p.text(x + (j + 0.5) * width, 158.5, w, 11.4, INK, MONO, True, "center")
        p.text(x + 29.7, 170, "po prvním tahu na " + str(home), 8.65, GRAY, align="center")
    p.lines(
        14,
        181,
        [
            "V prvním i třetím slově vidíš qo a pak kee. Jak má čtenář poznat, že jednou má vzít c",
            "a podruhé a? Při třetím qo zůstane malý kotouč o půl otáčky jinde. Na jediný tah.",
            "Po dy jsou obě kola ve stejné poloze. Z pozdějšího textu už rozdíl nevyčteš.",
        ],
        5,
        9.55,
    )
    p.rect(14, 203, 182, 36, PALE)
    p.text(18, 211, "Zkus přečíst o čtyři znaky víc.", 12.2, RUST, SERIF, True)
    p.lines(
        18,
        220,
        [
            "Poslední e napíše samotné q. Předloha teď žádá nt, které by dalo aiinr.",
            "Na stránce ale zbývá otey. Kolo ho přečte jako dleo. Také vlevo chybí u.",
            "Klíč jsem sestavila podle úryvku. Význam rukopisu zůstává otevřený.",
        ],
        5,
        9.45,
    )
    p.lines(
        14,
        248,
        [
            "K pokusu vytiskni listy 8 a 9 ve stejném měřítku. Návod je na listu 2. Kontrolní",
            "tahy najdeš na listu 3. Na dalších listech zkusíš dvě místa, kde se klíč prozradí.",
        ],
        5,
        9.45,
    )
    footer(
        p,
        "Beinecke MS 408, f108v.40. ZL a IT tu čtou stejná slova. Číslování poloh začíná jedničkou.",
        "Liber introductorius, pozice 335 011 v souvislém vstupu latin17, od nuly. Zkouška s vymyšleným klíčem.",
    )
    return p


def second():
    p = title(2, "NÁVOD PRO OBĚ RUCE", "Jak psát a jak číst")
    p.lines(
        14,
        41,
        [
            "Vystřihni obě kola z listu 8. Na podložku 9 dej velké, na ně malé. Spoj středy nýtkem.",
            "Pod šipku dej velkou 44 a malou 2. Před každým tahem se podívej po obvodu.",
            "Čísla jsou polohy. Malá písmena na světlém i tmavém pozadí patří předloze.",
        ],
        5,
        9.45,
    )
    p.text(14, 62, "Nejdřív se podívej proti velké 53.", 13.2, INK, SERIF, True)
    p.lines(
        14,
        71,
        [
            "Písmeno přímo pod ní má přednost. Vezmi ho pro q nebo qo. Jeho běžný zápis teď",
            "vynech. Číslo v barevném políčku malého kola určuje délku tahu i příští nastavení.",
        ],
        5,
        9.4,
    )
    for j, (tag, w, h) in enumerate((("bez čísla", "qo", 2), ("53", "q", 53), ("36", "qo", 36), ("19", "qo", 19))):
        x = 14 + j * 45.7
        p.rect(x, 82, 44.9, 22.7, LIGHT if j != 1 else PALE)
        p.text(x + 22.45, 86.6, tag, 9.0, GRAY, MONO, True, "center")
        p.text(x + 22.45, 93.1, w, 11.6, TEAL if j != 1 else RUST, MONO, True, "center")
        p.text(x + 22.45, 100, "vrať na " + str(h), 8.95, INK, align="center")
    p.text(14, 115, "Potkala se dvě stejná velká písmena?", 13.1, INK, SERIF, True)
    for i, (code, main, extra, col, bg) in enumerate(
        (
            ("K", "Pod 8 je c. Opiš kee z velké 8.", "Písmeno a teď dává ar z malé 46.", TEAL, LIGHT),
            ("D", "Pod 46 je u nebo b. Z velké 46 opiš dy.", "Písmeno m teď dává dar z malé 45.", RUST, PALE),
            ("V", "Pod 56 je d. Opiš k z velké 56.", "Vynech běžné o z malé 5.", SPECIAL, PURPLE),
        )
    ):
        y = 123 + 13.5 * i
        p.rect(14, y, 14, 12, bg)
        p.text(21, y + 6, code, 12, col, MONO, True, "center")
        p.text(32, y + 3.4, main, 9.4, INK, bold=True)
        p.text(32, y + 8.8, extra, 9.3, GRAY)
    p.lines(
        14,
        171,
        [
            "Platí jen stejné dvojice K, D nebo V na témže paprsku. Při výměně vždy vynech původní",
            "volbu obou písmen. Jinak platí tmavá kolečka a zápis přímo pod nimi. Rezavé nápisy",
            "uvnitř malého kola patří jen k výměnám u K a D.",
        ],
        5.0,
        9.35,
    )
    p.text(14, 192, "Jeden tah", 13.1, INK, SERIF, True)
    p.lines(
        14,
        201,
        [
            "Píšeš-li, vyhledej vstupní písmeno. Čteš-li, najdi nabízený zápis. Zkus vždy nejdelší",
            "shodu. U k zkus nejprve kee, u s nejprve sh. Když nic nesedí, tady čtení končí.",
            "Otáčej oběma koly společně, až bude vybrané místo pod šipkou. Přečti písmeno",
            "a opiš celý odpovídající zápis. Při čtení ho celý přeškrtni a zapiš si písmeno.",
        ],
        5.1,
        9.5,
    )
    p.rect(14, 224, 182, 25.5, CREAM)
    p.lines(
        18,
        231,
        [
            "Velké kolo nech stát. Vrať jen malé na 2. Výjimky u velké 53 máš nahoře.",
            "Po každém tahu si souběhy prohlédni znovu. Mezera mezi slovy nic nemění.",
            "Při ručním pokusu čti bez mezer. Původní mezery předlohy se přitom ztratí.",
        ],
        5.3,
        9.35,
    )
    footer(
        p,
        "Na kotoučích jsou vybrané úseky f57v přepsané v EVA. Malá písmena, barevné pokyny a čep jsou moje.",
        "Pořadí písmen, vysvětlení značek a délky opisovaných úseků nejsou doloženým klíčem.",
    )
    return p


def third():
    p = title(3, "KONTROLA POHYBU", "Jedenáct tahů tam a zpátky")
    p.lines(
        14,
        41,
        [
            "Zakryj si sloupec Vstup a čti z rukopisu na prvním listu. Nebo zakryj sloupec Opiš",
            "a vezmi po řadě mcuedamhabe. Čísla před tahem i po něm čti pod pevnou šipkou.",
        ],
        5,
        9.5,
    )
    p.rect(14, 54, 182, 9, DARK)
    cols = (20, 38, 61, 83, 106, 129, 155, 182)
    for x, label_ in zip(
        cols, ("Tah", "Velké", "Malé", "Vstup", "Dojdi na", "Opiš", "Velké po", "Malé po"), strict=True
    ):
        p.text(x, 58.5, label_, 8.5, "white", bold=True, align="center")
    for row in trace(START, TARGET):
        i = row["number"]
        y = 63 + 9.4 * (i - 1)
        if i in (1, 4, 8, 11):
            p.rect(14, y, 182, 9.4, LIGHT if i != 8 else PALE)
        elif i % 2 == 0:
            p.rect(14, y, 182, 9.4, CREAM)
        for x, k in zip(cols, ("number", "before", "home", "letter", "spoke", "mark", "after", "reset"), strict=True):
            col = RUST if k == "mark" else TEAL if k == "letter" else INK
            p.text(x, y + 4.7, row[k], 10.6, col, MONO, k in ("letter", "mark", "reset"), "center")
    p.bar(14, 166.4, 196, 166.4)
    p.lines(
        14,
        174,
        [
            "Dojdi na znamená číslo na malém kole při společném pohybu. Teprve potom vrať malé",
            "na číslo v posledním sloupci. Při prvním tahu tak dostaneš pod šipku velkou 53 s malou 11.",
        ],
        5,
        9.2,
    )
    p.text(14, 190, "Rozhodující jsou dva tahy po qo.", 13.2, INK, SERIF, True)
    for i, (first, last, where, c, text) in enumerate(
        ((2, 25, 8, "c", "K je proti K."), (36, 12, 29, "a", "K je mimo K."))
    ):
        x = 14 + i * 91.5
        p.rect(x, 198, 90.3, 33, LIGHT if not i else PALE)
        p.text(x + 4, 204, f"Velká 53, malá {first}. {text}", 9.1, INK, bold=True)
        p.text(x + 4, 214, f"kee  →  {c}    přes malou {last}", 10.6, TEAL if not i else RUST, MONO, True)
        p.text(x + 4, 225, f"Na velké teď čteš {where}.", 9.5, INK)
    p.lines(
        14,
        240,
        [
            "Po první cestě je pod velkou 46 u na malé 40. Po druhé je tam b na malé 19.",
            "V obou případech se potkají D. Opíšeš dy a vrátíš malou na 2. Když v osmém",
            "tahu zapomeneš na návrat na 36, přečteš na konci hcu místo hab.",
        ],
        5,
        9.4,
    )
    footer(
        p,
        "Třetí q přivezlo pod šipku malou 48 se znakem 171. Při druhém q tam byla malá 9 se znakem f.",
        "Už při prvním pohledu na q víš z polohy kol, jestli máš přečíst q, nebo celé qo. Totéž platí i v 11. tahu.",
    )
    return p


def fourth():
    p = title(4, "JEDNO NEBO DVĚ E", "Kdy poznáš konec tahu")
    p.lines(
        14,
        41,
        [
            "Nastav velkou 53 a malou 2. K je proti K a současně V proti V. V tomhle nastavení",
            "můžeš napsat samotné k i celé kee. Zkus, jestli by se to při čtení mohlo splést.",
        ],
        5,
        9.45,
    )
    p.rect(14, 54, 182, 8, DARK)
    for x, s in ((18, "Vstup"), (52, "Tahy"), (108, "Velké kolo"), (162, "Výsledek")):
        p.text(x, 58, s, 8.7, "white", bold=True)
    for i, (plain, moves, stops, w) in enumerate(
        (("c", "kee", "8", "kee"), ("d e", "k   e", "56   63", "ke"), ("d e e", "k   e   qo", "56   63   53", "keqo"))
    ):
        y = 62 + 10 * i
        p.rect(14, y, 182, 10, (LIGHT, CREAM, PALE)[i])
        for x, t in ((18, plain), (52, moves), (108, stops), (162, w)):
            p.text(x, y + 5, t, 10.5, RUST if i == 2 else INK, MONO, True)
    p.lines(
        14,
        101,
        [
            "Po k zůstane velká 56. První e tě dostane na 63. Na malém kole pod velkou 53 tam",
            "právě stojí e na dílku 60. Teď má přednost a musí dát qo. Druhé samostatné e se",
            "tedy za k nedá napsat. Když vidíš kee, vezmi ho celé. Jinak vezmi samotné k.",
        ],
        5,
        9.45,
    )
    p.text(14, 122, "Proč právě 56?", 12.9, INK, SERIF, True)
    p.lines(
        14,
        131,
        [
            "Na začátku pokusu máš na třech okruzích deset míst, kde lze vzít k. Malá 25 je už",
            "potřeba pro kee. Na malé 12 nedostaneš ani první samostatné e. Sedm dalších míst",
            "by dovolilo obě e a čtenář by musel hádat. Zbývá velká 56, v nápisu okal.",
        ],
        5.05,
        9.35,
    )
    p.text(14, 153, "Proč srovnat obě 53?", 13.1, INK, SERIF, True)
    p.lines(
        14,
        162,
        [
            "Zkus velkou 29, malou 2. Na obou ukázkách se pod 53 dostane písmeno e na malé 26.",
            "Vezmeš pouze q a obě 53 srovnáš. V tu chvíli je proti K další K. Dvojice V chybí.",
        ],
        5,
        9.4,
    )
    for i, (x, folio, rect, tag, word, source) in enumerate(
        (
            (14, "f83v", DOUBLE, "f83v.14   /   5–6", "qolchdy qol", "edbrm edb"),
            (106, "c_101v_part_and_102r", SHORT, "f102r2.10   /   8", "qkeeey", "eceo"),
        )
    ):
        p.text(x, 177, tag, 9.3, TEAL, MONO, True)
        window(p, folio, rect, x, 181, 90 if not i else 79)
        p.rect(x, 212, 90, 17, CREAM)
        p.text(x + 45, 216.8, word, 11.3, INK, MONO, True, "center")
        p.text(x + 45, 224, source, 10.7, TEAL, MONO, True, "center")
    p.lines(
        14,
        238,
        [
            "Vlevo po q musí následovat o pro d, pak l pro b. Kdybys vzal rovnou qo, písmeno",
            "b by teď patřilo velké 53 a pro l by ti chybělo. Vpravo potřebuješ kee pro c a ještě",
            "jedno e. Srovnání obou 53 dovolí obě čtení. Písmena vyšla z pokusného klíče.",
        ],
        5,
        9.4,
    )
    footer(
        p,
        "Beinecke MS 408, f83v a f102r2. U druhého výřezu je přepis méně zřetelný. ZL i IT mají qkeeey.",
        "Jednoznačnost platí při znalosti výchozí polohy a tabulky. Neurčuje, jak autor zacházel s písmenem e.",
    )
    return p


def fifth():
    p = title(5, "POVEL U ZNAKU 172", "Kratší, delší, kratší")
    p.lines(
        14,
        41,
        [
            "Začni znovu na velké 44 a malé 2. V obou řádcích je stejné první i poslední slovo.",
            "V prostředním se liší jediné e. Zkus najít, kdy se obě ruce musí rozhodnout jinak.",
        ],
        5,
        9.45,
    )
    for y, tag, folio, rect, terms, plain, width in (
        (60, "f79v.19   /   5–7", "f79v", EVEN, (Y, Y, Y), ("m d e m", "r d e m", "r d e m"), 137),
        (119, "f76r.52   /   2–4", "f76r", ODD, (Y, X, Y), ("m d e m", "r a m", "r d e m"), 178),
    ):
        p.text(14, y - 5, tag, 9.25, TEAL, MONO, True)
        window(p, folio, rect, 105 - width / 2, y, width)
        band(p, 14, y + 29, 182, terms, INK, CREAM)
        band(p, 14, y + 38.5, 182, plain)
    p.lines(
        14,
        175,
        [
            "Po prvním slově stojíš na 55. Pod velkou 53 je r na malé 68, v přepisu znak 172.",
            "Opiš qo a vrať malou na 19. Teď máš na výběr podle dalšího písmene předlohy.",
        ],
        5,
        9.5,
    )
    for i, (a, b, c, stop, next_) in enumerate(
        (("d e m", "k | e | dy", "56   63   55", 55, 68), ("a m", "kee | dy", "46   38", 38, 17))
    ):
        x = 14 + i * 91.5
        p.rect(x, 190, 90.4, 37, LIGHT if i == 0 else PALE)
        p.text(x + 5, 197, a, 11.3, TEAL if not i else RUST, MONO, True)
        p.text(x + 85, 197, b, 10.75, INK, MONO, True, "right")
        p.text(x + 5, 207, "Velké", 9, GRAY)
        p.text(x + 85, 207, c, 10.4, INK, MONO, True, "right")
        p.text(x + 5, 219, f"Z {stop} vidíš pod 53 malou {next_}.", 9.15, INK)
    p.lines(
        14,
        236,
        [
            "Na malé 17 i 68 je totéž r a stejný povel 172. Při dalším q se malá zase vrátí na 19.",
            "Po prvním krátkém slově můžeš ta dvě slova dál libovolně střídat. Čtenář přitom",
            "pozná i rozdíl mezi ram a rdem. Zatím nic neví o tom, zda je to dobrá latina.",
        ],
        5.15,
        9.45,
    )
    footer(
        p,
        "Beinecke MS 408. Stejné trojice jsou také na f75r.13 a f84r.15. Zkouším souvislá slova bez otočení v mezeře.",
        "Na f75r.13 beru tři slova za předělem. Následující qokain ani dar na f79v.19 tahle sestava nepřečte.",
    )
    return p


def sixth():
    p = title(6, "KONTROLA NA OBOU STRANÁCH", "A teď čtvrté slovo")
    p.text(14, 42, "f84r.15    /    slova 4–7", 9.5, TEAL, MONO, True)
    window(p, "f84r", END, 14, 47, 182)
    band(p, 14, 75, 182, (Y, X, Y, "chedy"), INK, CREAM)
    band(p, 14, 84.5, 182, ("mdem", "ram", "rdem", "×"))
    p.lines(
        14,
        102,
        [
            "Dojdi jako na minulém listu na velkou 55 a malou 2. Chceš číst ch. Na malé 34 je",
            "u něj r. Jenže pod velkou 53 leží také r, na malé 68. Přednost má qo. Žádné jiné",
            "písmeno ti ch nedá. Ani změna počáteční polohy nepomůže. Po qokedy končíš vždy",
            "na 55. Ve 210 pokračováních po qokedy je takových začátků s ch celkem 28.",
        ],
        5.1,
        9.5,
    )
    p.text(14, 131, "Co by muselo být v předloze?", 13.35, INK, SERIF, True)
    p.lines(
        14,
        141,
        [
            "První písmeno trojice se může měnit. Škrtni ho. Zbytek je pokaždé stejný. Zkus třeba",
            "všechna d nahradit za v, e za a a tak dál. Každé písmeno přejmenuj v obou řádcích stejně.",
        ],
        5.1,
        9.25,
    )
    for j, (tag, code, places, books) in enumerate(
        (("f79v.19", "demrdemrdem", "9 začátků", "2 knihy"), ("f76r.52", "demramrdem", "55 začátků", "19 knih"))
    ):
        y = 158 + j * 11
        p.rect(14, y - 5, 182, 10.4, LIGHT if not j else PALE)
        for x, v in ((17, tag), (54, code), (118, places), (163, books)):
            p.text(x, y, v, 10, INK, MONO, True)
    p.lines(
        14,
        182,
        [
            "V celých 43 knihách není jediné společné přiřazení pro obě trojice. U Jacopona da Todi",
            "se dvakrát objeví vale vale vale. Po převodu v na u vyhoví prvnímu řádku, hned na",
            "několika posunutých začátcích. Pro druhý by ale bylo potřeba jiné pořadí písmen.",
        ],
        5.1,
        9.4,
    )
    p.text(14, 205, "f75r.38    /    celý řádek", 9.45, TEAL, MONO, True)
    window(p, "f75r", FIVE, 14, 210, 182)
    for x, word in zip((28, 59, 90, 120, 152, 182), (X, X, Y, Y, X, "ldy"), strict=True):
        p.text(x, 235, word, 10.35, INK, MONO, True, "center")
    p.lines(
        14,
        245,
        [
            "Z velké 44 a malé 2 přečteš mcu edam hdem rdem ram bm. Kolo řádek zvládne.",
            "Už prvních pět slov nemá možný protějšek v těchto knihách při žádném přejmenování.",
        ],
        5,
        9.3,
    )
    footer(
        p,
        "Zkusila jsem všech 8 909 036 písmen v textech přepsaných do latin17. Započítávám i začátky uvnitř slov.",
        "Předpokládám souvislý vstup a jeden klíč. Cizí předlohu, jinou abecedu nebo změnu postupu to nevylučuje.",
    )
    return p


def seventh():
    p = title(7, "CO JE SKUTEČNĚ NA F57V", "Dvě značky ve čtyřech kopiích")
    p.lines(
        14,
        41,
        [
            "Na druhém okruhu je čtyřikrát řada sedmnácti pozic. V každém výřezu hledej spojitou",
            "kresbu se smyčkami a o tři místa po směru hodin znak podobný kladívku.",
        ],
        5.05,
        9.45,
    )
    for i, area in enumerate(FIELDS):
        x = 14 + 46 * i
        window(p, "f57v", area, x, 54, 44)
        p.rect(x, 97.5, 44, 7, DARK)
        p.text(x + 22, 101, f"dílky {14+17*i} a {17+17*i}", 8.4, "white", bold=True, align="center")
        p.text(x + 22, 110, "171      172", 10, TEAL, MONO, True, "center")
    p.lines(
        14,
        120,
        [
            "Čísla 171 a 172 jsou jména znaků v přepisu. V pokusu jsem pod ně napsala h a r.",
            "Jejich úlohu jsem vybrala podle příkladů. Čtyři návraty pocházejí ze čtyř kopií",
            "téhož místa v řadě. Malá 2, 19, 36 i 53 totiž nesou stejné vstupní písmeno b.",
        ],
        5,
        9.45,
    )
    p.text(14, 142, "Kde pomohla možnost volby", 13.15, INK, SERIF, True)
    p.lines(
        14,
        152,
        [
            "Nech dvě zvláštní značky vracet na 36 a 19. Můžeš je umístit na 17 × 16 různých",
            "dvojic míst. S vytištěnými písmeny a tahy dokáže jen dvojice 171 a 172 zároveň napsat",
            "vybranou latinu a připustit obě trojice z listu 5. Na výběru těchto míst jsem ale pracovala",
            "už při stavbě klíče. Proto jsem porovnala všech 272 voleb i na delších úsecích.",
        ],
        5,
        9.2,
    )
    for i, (tag, n, den) in enumerate(
        (
            ("jedno slovo s q", "3 176", "4 202"),
            ("dvojice obsahující q", "2 811", "6 221"),
            ("všechny délky dohromady", "9 321", "37 616"),
        )
    ):
        y = 181 + 10.2 * i
        p.rect(14, y - 4.9, 182, 9.9, CREAM if i == 1 else LIGHT)
        p.text(18, y, tag, 9.45, INK, bold=True)
        p.text(133, y, n, 10.6, TEAL, MONO, True, "right")
        p.text(146, y, "z", 9.6, GRAY)
        p.text(188, y, den, 10.6, INK, MONO, True, "right")
    p.lines(
        14,
        216,
        [
            "Každému úseku jsem dovolila vlastní start. V součtu se 193 jiných rozmístění vyrovnalo",
            "téhle kartičce nebo ji překonalo. Nejúspěšnější jich přečte 9 348. Často se zadrhneš",
            "na prostém qokain. Na kole umím opsat aiin, ale tady by bylo potřeba ain.",
        ],
        5.1,
        9.45,
    )
    p.rect(14, 236, 182, 23.5, PALE)
    p.lines(
        18,
        243,
        [
            "Co si z toho beru? Poslední tah může polohu na chvíli uchovat i úplně smazat.",
            "Máme způsob, jak to udělat rukama. Pro volbu povelů na skutečném rukopisu",
            "mi zatím chybí nezávislý důvod.",
        ],
        5.05,
        9.25,
    )
    footer(
        p,
        "Beinecke MS 408, f57v. Pro srovnání beru neporušené úseky se shodou ZL a IT mimo f57v, f66r a f108v.",
        "Úseky s q se překrývají. Počítám přečtení od začátku do konce při zachování hranic slov v rukopisu.",
    )
    return p


def small_code(j):
    if j in (8, 25):
        return "K", TEAL
    if j in PAPER.marks.dy:
        return "D", RUST
    if j in PAPER.marks.k:
        return "V", SPECIAL
    if WHEEL.row[j - 1] == "f":
        return "53", INK
    if slot(j) == 14:
        return "36", INK
    if slot(j) == 17:
        return "19", INK
    return "", GRAY


def outer(p):
    cy = 87
    p.circle(105, cy, 80, "white", INK, 0.95)
    for r in (74.7, 64, 58.4):
        p.circle(105, cy, r, edge=FINE, width=0.55)
    for j in range(1, 69):
        a = (j - 44) * 360 / 68
        edge = a - 180 / 68
        strong = slot(j) == 1
        p.bar(*point(cy, 58.5, edge), *point(cy, 79.8, edge), INK if strong else FINE, 0.85 if strong else 0.38)
        flag = j in TOUCH
        col = TOUCH[j][2] if flag else INK
        if flag or j == 44:
            p.circle(*point(cy, 77.2, a), 2.42, col, "none")
        label(p, cy, 77.2, a, j, 8.85, "white" if flag or j == 44 else INK, MONO, True)
        if flag:
            code, w, colour = TOUCH[j]
            p.circle(*point(cy, 61.25, a), 2.3, colour, "none")
            label(p, cy, 61.25, a, code, 9, "white", MONO, True)
            p.text(*point(cy, 69.3, a), w, 7.15 if j == 53 else 9.5, colour, MONO, True, "center", 90 - a)
        elif slot(j) == 1:
            label(p, cy, 69.2, a, "·", 11, GRAY, MONO, True)
    p.cross(105, cy)
    p.text(105, cy - 24, "Velké kolo", 16, INK, SERIF, True, "center")
    p.text(105, cy - 15, "NA NĚ POLOŽ MALÉ", 8, GRAY, SANS, True, "center")
    p.text(105, cy + 15, "Výchozí poloha pro list 1 je 44.", 10, TEAL, SANS, True, "center")
    p.text(105, cy + 23, "Po tahu zůstane stát.", 9, GRAY, align="center")


def inner(p):
    cy = 229
    p.circle(105, cy, 58, "white", INK, 0.95)
    for r in (53.15, 48.45, 43.9, 32.6):
        p.circle(105, cy, r, edge=FINE, width=0.45)
    normal = {n: w for c, (n, r, w) in DEFAULT.items()}
    for j in range(1, 69):
        a = (j - 2) * 360 / 68
        edge = a - 180 / 68
        strong = slot(j) == 1
        p.bar(*point(cy, 32.7, edge), *point(cy, 57.85, edge), GRAY if strong else FINE, 0.65 if strong else 0.34)
        if j in (2, 19, 36, 53):
            p.circle(*point(cy, 55.55, a), 2.18, TEAL, "none")
        label(p, cy, 55.55, a, j, 7.25, "white" if j in (2, 19, 36, 53) else INK, MONO, True)
        p.circle(*point(cy, 50.75, a), 2.04, INK if j in normal else LIGHT, "none")
        label(p, cy, 50.75, a, letter(j), 9.2, "white" if j in normal else INK, MONO, True)
        key, col = small_code(j)
        if key:
            p.circle(*point(cy, 46.14, a), 2.04, col, "none")
            label(p, cy, 46.14, a, key, 7.15 if key.isdigit() else 8.6, "white", MONO, True)
        u = normal.get(j, {45: "dar", 46: "ar"}.get(j))
        if u:
            p.text(
                *point(cy, 38.3, a),
                u,
                9.6 if len(u) < 4 else 8.7,
                INK if j in normal else RUST,
                MONO,
                True,
                "center",
                90 - a,
            )
    p.cross(105, cy)
    p.text(105, cy - 20, "Malé kolo", 12, INK, SERIF, True, "center")
    p.text(105, cy - 12, "PO TAHU ZPĚT NA 2", 7, TEAL, SANS, True, "center")
    p.text(105, cy + 10, "Na 53 platí číslo", 8.7, INK, align="center")
    p.text(105, cy + 15, "pod písmenem.", 8.7, INK, align="center")
    p.text(105, cy + 21, "53 bere q, jinak qo.", 7.7, TEAL, SANS, True, "center")


def discs():
    p = Sheet()
    p.text(10, 11, "08  /  09", 7.15, GRAY, bold=True)
    p.text(10, 281, "VYSTŘIHNI", 7.2, GRAY, bold=True)
    p.text(10, 286, "PO OBVODU", 7.2, GRAY, bold=True)
    outer(p)
    inner(p)
    return p


def base():
    p = Sheet()
    header(p, 9, "PODLOŽKA")
    p.text(105, 21, "PEVNÁ ŠIPKA", 8, INK, bold=True, align="center")
    p.ax.add_patch(Polygon([(101.8, 24), (108.2, 24), (105, 30.5)], closed=True, color=INK))
    p.circle(105, 111, 80.1, edge=FINE, width=0.95)
    p.circle(105, 111, 58, edge=FINE)
    p.cross(105, 111)
    p.text(105, 95, "Nejdřív velké, potom malé.", 11, INK, SERIF, True, "center")
    p.text(105, 127, "Oba křížky nad středem.", 9.5, GRAY, align="center")
    p.text(14, 201, "Podívej se po obvodu, pak otoč oběma.", 13.25, INK, SERIF, True)
    for i, (tag, a, b, ink) in enumerate(
        (
            ("Q", "Vždy na 53. Číslo 53 uvnitř bere q, jinak qo.", "Přednost před vším ostatním.", INK),
            ("K", "K proti K. Na velké 8 dej c → kee.", "Pro a vezmi malou 46 → ar.", TEAL),
            ("D", "D proti D. Na 46 dej u nebo b → dy.", "Pro m vezmi malou 45 → dar.", RUST),
            ("V", "V proti V. Na velké 56 dej d → k.", "Vynech běžné d → o.", SPECIAL),
        )
    ):
        y = 212 + 9 * i
        p.circle(18, y, 3.55, ink, "none")
        p.text(18, y, tag, 10, "white", MONO, True, "center")
        p.text(25, y, a, 9.15)
        p.text(124, y, b, 9, GRAY)
    p.lines(
        14,
        251,
        [
            "Jinak platí tmavě označené písmeno a jeho zápis. Vždy vynech původní volbu",
            "přesunutého písmene. Zkus nejdřív kee před k a sh před s. Velké kolo nech",
            "po tahu stát. Malé vrať na 2, při Q na uvedené číslo, pokud tam nějaké je.",
        ],
        5.2,
        9.45,
    )
    p.bar(14, 270, 64, 270, INK, 1)
    for x in (14, 64):
        p.bar(x, 268.5, x, 271.5, INK, 1)
    p.text(39, 276, "Kontrola 50 mm", 8.2, GRAY, align="center")
    p.text(196, 275, "Velká 44, malá 2. Zkus mcuedamhabe.", 9.6, TEAL, bold=True, align="right")
    return p


def printed(s, h):
    def below(j):
        return cycle(j + h - s)

    result = {letter(p): (p, u, 2) for p, r, u in DEFAULT.values()}
    for j in (8, 46, 56):
        p = below(j)
        if small_code(p)[0] == TOUCH[j][0]:
            result[letter(p)] = p, TOUCH[j][1], 2
            if j == 8:
                result["a"] = (46, "ar", 2)
            if j == 46:
                result["m"] = (45, "dar", 2)
    q = below(53)
    label_ = small_code(q)[0]
    value = int(label_) if label_.isdigit() else 2
    result[letter(q)] = q, "q" if value == 53 else "qo", value
    return result


def verify(directory):
    for s in range(1, 69):
        for h in (2, 19, 36, 53):
            menu = printed(s, h)
            for c, (p, r, w) in contacts((s - h) % 68, PAPER.marks).items():
                row = next(trace((s, h), c))
                assert menu[c] == (p, w, row["reset"])
                assert (row["after"] - s - p + h) % 68 == 0
    assert decode(START, X * 3 + "qotey") == ("mcuedamhabedleo", (47, 2))
    assert decode(START, X * 2 + Y * 2 + X + "ldy")[0] == "mcuedamhdemrdemrambm"
    assert decode(START, Y + X + Y)[0] == "mdemramrdem"
    assert not decode(START, Y + X + Y + "chedy")
    assert encode((53, 2), "dee")[0] == "keqo"
    assert encode((29, 2), "edbrmedb")[0] == "qolchdyqol"
    assert encode((29, 2), "eceo")[0] == "qkeeey"
    assert decode((53, 2), "keedy")[0] == "cu" and decode((53, 36), "keedy")[0] == "ab"
    assert encode(START, TARGET)[0] == X * 3 + "q"
    for reading in ("zl", "it"):
        for locus, i, target in (
            ("f108v.40", 3, (X, X, X, "qotey")),
            ("f76r.52", 2, (Y, X, Y)),
            ("f79v.19", 5, (Y, Y, Y)),
            ("f84r.15", 4, (Y, X, Y, "chedy")),
            ("f75r.38", 1, (X, X, Y, Y, X, "ldy")),
            ("f83v.14", 5, ("qolchdy", "qol")),
            ("f102r2.10", 8, ("qkeeey",)),
        ):
            terms = tuple(
                w.written for w in sources.page(locus.split(".")[0], reading=reading).words() if w.locus == locus
            )
            assert terms[i - 1 : i - 1 + len(target)] == target
    rows = read_tsv(directory / "dy_follow.tsv")
    assert len(rows) == 210 and sum(int(v["conflict"]) for v in rows) == 28
    numbers = read_tsv(directory / "dy_sites.tsv")
    assert [sum(int(v["paper"]) for v in numbers if v["n"] == str(n)) for n in (1, 2)] == [3176, 2811]
    assert [sum(v["n"] == str(n) for v in numbers) for n in (1, 2)] == [4202, 6221]
    hits = read_tsv(directory / "supply_hits.tsv")
    for test, n, k in (("YYY", 9, 2), ("YXY", 55, 19)):
        cut = [r for r in hits if r["test"] == test]
        assert len(cut) == n and len({r["book"] for r in cut}) == k
    assert all(int(r["hits"]) == 0 for r in read_tsv(directory / "supply68.tsv") if r["test"] == "XXYYX")
    choices = [r for r in read_tsv(directory / "dy_scores.tsv") if r["group"] == "pair"]
    assert len(choices) == 272
    assert [(r["a"], r["b"]) for r in choices if r["latin"] == r["yy"] == r["yxy"] == "1"] == [("14", "17")]
    assert sum(int(r["all_new"]) >= 9321 for r in choices) == 194
    assert max(int(r["all_new"]) for r in choices) == 9348
    print("All 4624 printed options, concrete readings and reported numbers checked.")


def run(directory):
    verify(directory)
    information = {"Title": "Čtyři návraty   /   Papírové kolo f57v", "CreationDate": None, "ModDate": None}
    with PdfPages(directory / "ctyri-navraty.pdf", metadata=information) as pdf:
        for builder in (first, second, third, fourth, fifth, sixth, seventh, discs, base):
            p = builder()
            pdf.savefig(p.fig)
            p.fig.clear()


if __name__ == "__main__":
    run(output(__doc__))
