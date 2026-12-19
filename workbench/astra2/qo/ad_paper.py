"""
Print the two different f66r cards, the ten-stroke cycle and the independent checks.
"""

from paper import INK
from paper import FINE
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import SANS
from read54 import ABC
from read54 import ROW
from paper import LIGHT
from paper import SERIF
from paper import Sheet
from paper import label
from paper import point
from common import WHEEL
from read54 import SHORT
from read54 import cycle
from common import output
from readqor import Block
from readqor import LINES
from check54 import CHOSEN
from four_paper import band
from audit_paper import DARK
from audit_paper import TEAL
from audit_paper import CREAM
from line40_paper import arrow
from triple_paper import footer
from triple_paper import window
from bodies_next import read_tsv
from matplotlib.backends.backend_pdf import PdfPages

FLAGS = ((1448, 455, 1690, 647), (2525, 1282, 2767, 1474), (1684, 2282, 1926, 2474), (717, 1603, 959, 1795))
BIG = (340, 568, 1479, 665)
END = (1467, 582, 2155, 693)
BELOW = (358, 620, 1509, 737)
PANEL = (87, 565, 2175, 833)
SIZE = 10


def page(n, kind, title=""):
    p = Sheet()
    p.text(14, 11, "F57V    /    DVAKRÁT AD UNO", 8, TEAL, bold=True)
    p.text(196, 11, f"{kind}     /     {n} Z {SIZE}", 8, GRAY, bold=True, align="right")
    p.bar(14, 16, 196, 16)
    if title:
        p.text(14, 29, title, 21.8, INK, SERIF, True)
    return p


def sub(p, y, title):
    p.text(14, y, title, 12.25, INK, SERIF, True)


def prose(p, y, *lines):
    p.lines(14, y, lines, 5.1, 9.45)


def opening(folder):
    p = page(1, "PÍSAŘOVA RUKA", "Dvakrát ad uno")
    prose(
        p,
        41,
        "Napiš dvě stejná italská slova. Zopakuj je bez přestavení kola. První o ti ukáže krátké",
        "qo, druhé celé qokar. Na konci jsi přesně tam, kde jsi začal. Můžeš jet pořád dokola.",
    )
    for i, (tag, ink, col, fill) in enumerate(
        (("Prvních pět tahů", "keodyqo", TEAL, LIGHT), ("Dalších pět tahů", "keodyqokar", RUST, PALE))
    ):
        x = 14 + 92 * i
        p.rect(x, 54, 90, 31, fill)
        p.text(x + 4, 60, tag, 9.2, col, bold=True)
        p.text(x + 4, 70, "ad uno", 13.1, INK, SERIF, True)
        p.text(x + 85, 70, ink, 14, col, MONO, True, "right")
        p.text(x + 4, 79, ("53 / 35    →    53 / 1", "53 / 1     →    53 / 35")[i], 9.9, INK, MONO)
    sub(p, 97, "Kam se to vejde v rukopisu")
    p.text(196, 97, "f66r.54    /    slova 1–5", 9.25, GRAY, MONO, True, "right")
    window(p, "f66r", BIG, 14, 103, 182)
    rows = [r for r in read_tsv(folder / "card54_words.tsv") if r["n"] == "26"]
    x = 14
    for i, (w, row) in enumerate(zip((43, 37, 39, 34, 29), rows[:5], strict=True)):
        fill = (CREAM, LIGHT, LIGHT, PALE, CREAM)[i]
        p.rect(x, 120, w - 0.55, 19, fill)
        p.text(x + w / 2, 125.3, row["written"], 10.4, INK, MONO, True, "center")
        p.text(x + w / 2, 133.7, row["plain"], 11.4, RUST if i == 3 else TEAL, MONO, True, "center")
        x += w
    p.text(14, 150, "… loro l[egni ad uno ad uno s]e legavano …", 13.6, INK, SERIF, True)
    prose(
        p,
        161,
        "V závorce je patnáct písmen z italské Croniky. První „a“ najdeš uvnitř druhého",
        "políčka. Poslední o zabírá celé čtvrté. Slova se na obou stranách dělí jinak.",
        "Mezery v ukázce jsem vyznačila podle obou předloh. Kolo je samo nevyrábí.",
    )
    p.rect(14, 183, 182, 32, CREAM)
    p.text(18, 190, "Tady se čtení rozpadne", 11, RUST, SERIF, True)
    p.lines(
        18,
        198,
        [
            "Po s následuje v knize e ze slova se. Na kole dá m. Rukopis pokračuje q.",
            "Klíč jsem sestavila až po výběru řádku. Pokus ukazuje, co by ruce zvládly.",
            "Pro překlad těch pěti slov nemám důkaz.",
        ],
        5,
        9.5,
    )
    sub(p, 229, "Zkus si to")
    prose(
        p,
        239,
        "Vystřihni obě kola na listu 8 a polož je na list 10. Postup je na listu 2. Chceš-li",
        "jen sledovat jednotlivé pohyby, najdeš je na listech 3 a 4. Na listu 9 je jiný klíč,",
        "který projede devatenáct slov na třech řádcích. Oba mají své meze.",
    )
    footer(
        p,
        "Beinecke MS 408, f66r.54. Anonimo Romano, Cronica, italský korpus, od pozice 110 257 v latin17.",
        "Číslování pozic v knize začíná nulou, na obou kolech jedničkou. Zápis znaků je v přepisu EVA.",
    )
    return p


def use():
    p = page(2, "NÁVOD PRO LIST 8", "Písmeno pod velkou 53")
    prose(
        p,
        40,
        "Pod šipku dej velkou 32 a malou 1. Na malém kole najdeš čtyřikrát stejnou abecedu.",
        "Každé písmeno má jeden tmavý bod s opisem. Navíc se dívej proti velké 53.",
    )
    sub(p, 60, "Když píšeš")
    prose(
        p,
        70,
        "Vezmi jedno písmeno předlohy. Je to právě to proti velké 53? Pak drž obě kola u sebe",
        "a otoč jimi, až bude 53 pod šipkou. Na malé si přečti značku. Je-li tam p, opiš z velké",
        "celé qokar. Ve všech ostatních případech jen qo.",
    )
    prose(
        p,
        90,
        "Pro každé jiné písmeno najdi jeho tmavý bod na malém kole. Opět otoč oběma koly",
        "společně. Až bude bod pod šipkou, opiš přesně to, co je u něj vytištěné.",
    )
    for i, (u, r) in enumerate(zip((9, 26, 43, 60), FLAGS, strict=True)):
        x = 14 + 46 * i
        window(p, "f57v", r, x, 103, 44)
        p.rect(x, 139, 44, 9, LIGHT if i < 2 else PALE)
        code = "f   qo" if i < 2 else "p   qokar"
        p.text(x + 22, 143.5, f"{u:>2}   {code}", 10, TEAL if i < 2 else RUST, MONO, True, "center")
    prose(
        p,
        156,
        "Na f57v se uprostřed výřezů dvakrát opakuje f a dvakrát p. V mém klíči leží pokaždé",
        "na písmenu o. Rozhoduje značka v okamžiku opisu, dokud jsou obě kola u sebe.",
    )
    sub(p, 176, "Návrat po každém písmenu")
    prose(
        p,
        185,
        "Velké nech stát. Po běžném opisu vrať jen malé na 1. Po qo nebo qokar vrať malé",
        "na barevné číslo v té čtvrtině, ve které máš prst. Možnosti jsou 1, 18, 35 a 52.",
        "Po mezeře nic dalšího nedělej.",
    )
    sub(p, 209, "Když čteš")
    prose(
        p,
        218,
        "Začíná zbytek textu na q? Dostaň společným obratem pod šipku velkou 53. Na malé",
        "vidíš vstupní písmeno a podle p poznáš, jestli škrtáš qo, nebo qokar. Musí sedět celé.",
    )
    prose(
        p,
        234,
        "Jinak vezmi nejdelší shodný opis u tmavého bodu. Kdyby jeho písmeno stálo proti",
        "velké 53, čtení selhalo. Jinak otoč obě kola k bodu a zapiš si písmeno. V obou",
        "případech vrať malé stejně jako při psaní. Další písmeno předlohy vědět nemusíš.",
    )
    footer(
        p,
        "Sken f57v, druhý okruh. Čísla sledují čtyři sedmnáctice v pořadí použitých poloh VM2.",
        "Latinská písmena, tmavé body, šipka a způsob vracení jsou moje zkušební volby. Na skenu vyznačené nejsou.",
    )
    return p


def trace_page(folder):
    p = page(3, "VŠECH OSM SLOV", "Čtení od první čárky")
    prose(
        p,
        41,
        "Zakryj sloupec Vstup a čti rukopis, nebo zakryj Opis a piš podle předlohy. Dvojice",
        "čísel ukazuje velké a malé kolo pod šipkou. Bod je poloha malého kola při opisu.",
    )
    rows = [r for r in read_tsv(folder / "card54_trace.tsv") if r["n"] == "26"]
    cols = (20, 38, 64, 86, 105, 125, 153, 181)
    p.rect(14, 54, 182, 7.5, DARK)
    for x, t in zip(cols, ("Tah", "Slovo", "Před", "Vstup", "Bod", "Opis", "Po návratu", "Proti 53"), strict=True):
        p.text(x, 57.75, t, 8.5, "white", bold=True, align="center")
    for i, r in enumerate(rows):
        y = 61.5 + 6.05 * i
        hot = r["ring"] == "1"
        if hot or int(r["word"]) % 2 == 0:
            p.rect(14, y, 182, 6.05, (PALE if i == 13 else LIGHT) if hot else CREAM)
        parts = (
            i + 1,
            r["word"],
            r["outer"] + "/" + r["inner"],
            r["letter"],
            r["pos"],
            r["mark"],
            r["stop"] + "/" + r["reset"],
            r["under53"],
        )
        for x, t in zip(cols, parts, strict=True):
            p.text(
                x, y + 3.03, t, 9.15, (RUST if i == 13 else TEAL) if hot else INK, MONO, hot or x in (86, 125), "center"
            )
    p.bar(14, 219, 196, 219)
    p.text(14, 227, "f66r.54   /   slova 6–8", 9.25, GRAY, MONO, True)
    p.text(196, 227, "qokeeody      okedy      kodary", 10.35, INK, MONO, True, "right")
    window(p, "f66r", END, 14, 231, 96)
    p.lines(116, 236, ["Naše jména písmen dávají", "rgn   daun   bdin", "Kniha už tady nesedí."], 5.5, 9.45)
    p.text(14, 256, "Po všech 26 tazích stojí velké na 33, malé na 1.", 9.35, INK, bold=True)
    footer(
        p,
        "Proti 53 je číslo na malém kole před tahem. Když ho použiješ, dorazíš na velkou 53. Pět takových řádků je barevných.",
        "Kontrola všech 4 624 jednotlivých voleb, všech 78 608 dvojic a 272 dlouhých zpráv prošla oběma směry.",
    )
    return p


def miniature(p, x, y, mark, colour):
    p.circle(x, y, 36.5, "white", INK, 0.8)
    p.circle(x, y, 27.5, edge=FINE)
    for i in range(68):
        a, b = point(y, 35.9, i * 360 / 68)
        c, d = point(y, 34.2, i * 360 / 68)
        p.bar(a + x - 105, b, c + x - 105, d, FINE, 0.65)
    for i in (9, 26, 43, 60):
        a, b = point(y, 22.1, (i - mark) * 360 / 68)
        p.circle(a + x - 105, b, 4.7, colour if i == mark else CREAM, "none")
        p.text(a + x - 105, b, WHEEL.row[i - 1], 12.2, "white" if i == mark else INK, MONO, True, "center")
        a, b = point(y, 14.4, (i - mark) * 360 / 68)
        p.text(a + x - 105, b, i, 8.5, INK, MONO, True, "center")
    p.text(x, y - 31.4, "53", 10.9, INK, MONO, True, "center")
    p.text(x, y, "o", 16.3, colour, SERIF, True, "center")
    arrow(p, x, y - 37.3, colour)


def cycle_page():
    p = page(4, "TAHY 5–14", "Co po sobě nechalo první o")
    prose(
        p,
        40,
        "Zkus jen deset písmen ad uno ad uno. Začni rovnou na 53 a 35, kam tě přivedlo egni.",
        "U obou o zastav v okamžiku opisu. Malé kolo ještě nevracej.",
    )
    for i, (tag, where, turn, col, bg) in enumerate(
        (("První o    /    tah 9", 9, "45 / 1", TEAL, LIGHT), ("Druhé o    /    tah 14", 43, "11 / 1", RUST, PALE))
    ):
        x = 14 + 92 * i
        p.text(x + 45, 58, tag, 11.3, col, SERIF, True, "center")
        miniature(p, x + 45, 107, where, col)
        p.text(x + 45, 151, "Před otočením    " + turn, 9.45, GRAY, MONO, True, "center")
        band(p, x, 158, 90, ("a", "d", "u", "n", "o"), INK, CREAM, 11)
        band(p, x, 168, 90, ("ke", "o", "d", "y", ("qo", "qokar")[i]), col, bg, 10.6)
        p.text(x + 45, 185, ("Vrať malé na 1.", "Vrať malé na 35.")[i], 10.25, col, bold=True, align="center")
    sub(p, 201, "Stačí kousek papíru nechat stát")
    prose(
        p,
        211,
        "Poprvé máš u velké 53 malou 9 se značkou f. Opíšeš qo. Vrať malé na začátek",
        "první čtvrtiny. Pod šipkou zůstane velká 53 a vedle ní malá 1.",
    )
    prose(
        p,
        227,
        "Na druhé adun použiješ úplně stejné čtyři body jako předtím. Jen jsi vyšel odjinud.",
        "K velké 53 teď přijde malá 43 se značkou p. Opíšeš celé qokar a vrátíš malou na 35.",
    )
    p.rect(14, 242, 182, 15, LIGHT)
    p.text(
        105,
        249.5,
        "53 / 35     →     keodyqo     →     53 / 1     →     keodyqokar     →     53 / 35",
        9.25,
        TEAL,
        MONO,
        True,
        "center",
    )
    footer(
        p,
        "Na malém kole ukazuji jen čtyři kopie o a jejich značky. Na velkém jen 53. Čísla obou kol rostou po směru hodin.",
        "Čtenář začíná stejně. U prvního q vezme z qokeody jen qo. U druhého přečte qokar jako jeden tah.",
    )
    return p


def check_page():
    p = page(5, "KONTROLA NA DALŠÍM TEXTU", "Odkud se bere k po qo")
    prose(
        p,
        41,
        "Stejným klíčem jsem nechala projít zbytek Croniky. Vynechala jsem vybraný úryvek",
        "a tisíc písmen po obou stranách. Pak jsem hledala qok bez ohledu na hranice tahů.",
    )
    sub(p, 60, "Tři tmavé body začínají na k")
    for j, (letter, number, mark, action) in enumerate(
        (("b", 18, "k", "Spustí další qo."), ("a", 16, "ke", "Začíná na k."), ("g", 12, "keeod", "Začíná na k."))
    ):
        x = 14 + j * 61
        p.rect(x, 67, 60, 21, PALE if not j else LIGHT)
        p.text(x + 4, 73, f"{letter}    {number}    {mark}", 11, RUST if not j else TEAL, MONO, True)
        p.text(x + 4, 82, action, 9.35)
    prose(
        p,
        97,
        "Po každém qo je proti velké 53 jedna z malých 1, 18, 35 nebo 52. Na všech stojí b.",
        "Dostaneš-li teď v předloze b, musíš znovu na 53. Obyčejné k je zablokované. Na k",
        "ti zbývá jen a nebo g. Celé qokar počítám zvlášť, protože k v něm už je.",
    )
    sub(p, 122, "Kolik q pokračuje jako qok, když vynechám qokar")
    p.text(14, 132, "Jmenovatelem zůstávají všechna q se čtyřmi dalšími znaky ve stejném úseku.", 9.1, GRAY)
    for i, (title, frac, number, col) in enumerate(
        (
            ("Rukopis, shoda přepisů", 2292 / 4050, "56,6 %", TEAL),
            ("Cronica před úryvkem", 1014 / 6479, "≤ 15,7 %", RUST),
            ("Cronica za úryvkem", 1590 / 10640, "≤ 15,0 %", RUST),
        )
    ):
        y = 142 + i * 12
        p.text(14, y + 3.45, title, 9.3)
        p.rect(69, y, 99, 6.9, CREAM)
        p.rect(69, y, 99 * frac, 6.9, col)
        p.text(196, y + 3.45, number, 10.3, col, MONO, True, "right")
    prose(
        p,
        187,
        "V rukopisu je 4 050 použitelných q, z nich 2 415 zahajuje qok a 123 zahajuje qokar.",
        "U knihy jsem započítala každou příležitost s dalším a nebo g. Vyzkoušela jsem každý",
        "začátek a všech 40 320 přejmenování osmi písmen, která v ukázce nebyla potřeba.",
    )
    p.rect(14, 207, 182, 32, CREAM)
    p.text(18, 214, "Co tedy musel vědět písař?", 11.1, INK, SERIF, True)
    p.lines(
        18,
        222,
        [
            "U takové karty bych zkusila rozhodnout o celém qok už při prvním tahu.",
            "Jinak musím měnit další možnosti pro k, nastavení nebo předlohu. Výsledek",
            "sám neříká, kterou z těchto věcí měl skutečný písař k dispozici.",
        ],
        5,
        9.3,
    )
    p.lines(
        14,
        248,
        [
            "Počítám průběžný zápis každé ze dvou dlouhých částí. I s celými qokar dal ukázkový klíč",
            "nejvýš 20,2 %. Z kratších bloků po 1 024 písmenech vyšlo na pevné mřížce nejvíc 41,2 %.",
        ],
        5,
        9.1,
        GRAY,
    )
    footer(
        p,
        "Přepisy ZL a IT, čisté shodné úseky uvnitř řádku mimo f57v, f66r a f108v. Obě části knihy mají 109 257 a 182 218 písmen.",
        "Horní meze jsou zaokrouhlené nahoru. Počítám příchozí písmeno po qo i tam, kde by před ním ve skutečnosti bylo qokar.",
    )
    return p


def limits():
    p = page(6, "KDE SE KLÍČ ROZBIJE", "Proč nejde přidat jedno e")
    prose(
        p,
        41,
        "Nech na kole stejná písmena a jen se podívej o řádek níž. Hned ve druhém a pátém",
        "slově už potřebuješ zápis, který se s tímhle dělením nesnese.",
    )
    window(p, "f66r", BELOW, 14, 55, 182)
    band(p, 14, 75, 182, ("ykeeody", "choekeey", "okeody", "chekeody", "qokeey"), TEAL, LIGHT, 10.6)
    sub(p, 95, "Zkus přečíst qokeey")
    prose(
        p,
        105,
        "Po qo zůstává keey. Obyčejné k je zablokované. Vezmeš tedy ke a zbude ey. Na kartě",
        "žádný běžný opis nezačíná na e. Ani jiné počáteční nastavení nepomůže.",
    )
    prose(
        p,
        121,
        "Šlo by doplnit bod pro kee? Na obou vnitřních prstencích se dá takový opis začít jen",
        "na dvanáctém nebo šestnáctém místě sedmnáctice. První je obsazené zápisem keeod,",
        "druhé zápisem ke. Pro třetí různé písmeno bys potřeboval další místo.",
    )
    sub(p, 146, "Proč nestačí připsat e někam jinam")
    p.text(14, 157, "S vlastním e by čtenář dostal dvě různé cesty ke stejnému zápisu.", 9.55)
    for i, (tag, values) in enumerate((("První cesta", ("k", "e", "ke")), ("Druhá cesta", ("ke", "k", "e")))):
        y = 165 + 11 * i
        p.text(14, y + 4.5, tag, 9.5, INK, bold=True)
        band(p, 55, y, 88, values, TEAL if not i else RUST, LIGHT if not i else PALE, 11)
        p.text(178, y + 4.5, "keke", 11.4, INK, MONO, True, "center")
    prose(
        p,
        196,
        "Na obou cestách použiješ stejné tři body, každý právě jednou. Malé vracíš na 1.",
        "Velké proto skončí na stejném místě. Každý krok může vynutit q jen z jedné výchozí",
        "polohy v sedmnáctici. I po vyškrtnutí šesti poloh jich přebývá jedenáct.",
    )
    p.rect(14, 217, 182, 39, CREAM)
    p.text(18, 225, "Osm slov od začátku do konce", 11.2, INK, SERIF, True)
    p.lines(
        18,
        233,
        [
            "Bez ohledu na čtenáře se dají poskládat na 21 tahů. S jedním trvalým vnitřním",
            "bodem pro každé písmeno, povinným q a čtením bez mezer potřebuji aspoň 26.",
            "Když žádný běžný opis nesmí začínat jiným celým opisem, vyjde nejméně 28.",
            "To vše platí pro zde použité výřezy z poloh VM2 a návrat po běžném tahu.",
        ],
        5,
        9.15,
    )
    footer(
        p,
        "Sken f66r.55. V přepisu IT je druhé slovo choekchy. Páté qokeey zůstává i tam.",
        "Kolize keke je příklad pro případ přidaného e. Sčítání posunů platí mezi běžnými tahy, při kterých se neobjeví q.",
    )
    return p


def longer(folder):
    p = page(7, "JINÝ KLÍČ PRO LIST 9", "Tři řádky na jedno nastavení")
    prose(
        p,
        41,
        "Na levém okraji vedle qor jsou pod sebou y, d a o. Nastav velkou 8 a malou 38.",
        "Proti velké 53 je malá 15 se znakem y. Pak už se sloupce nedotýkej.",
    )
    window(p, "f66r", PANEL, 14, 54, 182)
    for i, row in enumerate(r for r in read_tsv(folder / "qor_rows.tsv") if r["it"] == "0" and r["bench"] == "tch"):
        y = 82 + 23.5 * i
        p.rect(14, y, 182, 22.7, LIGHT if i % 2 == 0 else CREAM)
        p.text(17, y + 4.5, "ř. " + row["line"], 9, TEAL, bold=True)
        p.text(41, y + 4.5, row["raw"], 9.65, INK, MONO, True)
        p.text(41, y + 11.5, row["letters"], 9.5, INK, MONO)
        p.text(17, y + 18.1, "Proti 53", 8.6, GRAY)
        p.text(
            41,
            y + 18.1,
            f'{row["initial"]} ({row["sign"]})   →   {row["final"]} ({row["shown"]})',
            9.35,
            TEAL,
            MONO,
            True,
        )
        p.text(192, y + 18.1, "Pod šipkou pak " + row["end"] + " a 38", 8.8, INK, align="right")
    sub(p, 162, "Co se změnilo")
    prose(
        p,
        172,
        "Po běžném tahu vracej malé na 38. U velké 53 vezmi celé qokar při p a jinak qok.",
        "Vracíš opět v téže čtvrtině, na 4, 21, 38 nebo 55. V chctho rozepiš cth jako t a ch.",
        "Při psaní naopak spoj každé t a ch do cth. Začínáš až na qokeeody. Levé qor vynech.",
    )
    prose(
        p,
        193,
        "Všech 88 písmen pod přepisem slouží ke kontrole pohybu. Přiřadila jsem je v pořadí",
        "latin17. Nemám k nim předlohu. S druhým pravopisem choekchy z IT přečteš 87 tahů",
        "a před třetím řádkem stojí proti 53 jiné o, na malé 52.",
    )
    sub(p, 217, "Jak vzácná je shoda s okrajem")
    prose(
        p,
        227,
        "Po prvním y jsem zkusila všech 240 dvojic dalších různých míst v první sedmnáctici.",
        "Pro každou jsem směla vybrat klíč znovu. Prošlo 21 dvojic, mezi nimi d a o. Navíc",
        "můžeš místo y začít kdekoli v první čtvrtině. První qok tě vždycky vrátí na 4.",
    )
    p.lines(
        14,
        250,
        [
            "Po třetím řádku ukáže kolo m. U dalšího řádku je f a začíná nový oddíl dary.",
            "V součtu za zbylých 24 použitelných řádků vyšlo 261 z 999 záměn značek stejně dobře nebo lépe.",
        ],
        5,
        8.85,
        GRAY,
    )
    footer(
        p,
        "Beinecke MS 408, f66r.54–57. Při čtení vybírej nejdelší možný běžný opis. Ostatní pokyny z listu 2 zůstávají.",
        "Na kopii číslo 25 je m ve druhém okruhu f57v. Abeceda uvnitř mého malého kola má jinou funkci.",
    )
    return p


def discs(n, card, names, tag, col):
    p = Sheet()
    p.text(9, 11, f"0{n}   /   {SIZE}", 7.8, GRAY, bold=True)
    data = {pos: (r, w) for pos, r, w in card.marks}
    h0 = (card.home - 1) % 17 + 1
    for j, (cy, rad) in enumerate(((87, 80), (229, 58))):
        large = j == 0
        start = card.start if large else card.home
        p.circle(105, cy, rad, "white", INK, 0.95)
        circles = (74.5, 63, 58.4) if large else (53.15, 48.2, 34.8, 28.2)
        for k in circles:
            p.circle(105, cy, k, edge=FINE, width=0.5)
        for pos in range(1, 69):
            a = (pos - start) * 360 / 68
            edge = a - 180 / 68
            quarter = (pos - 1) % 17 == 0
            p.bar(
                *point(cy, circles[-1], edge),
                *point(cy, rad - 0.16, edge),
                INK if quarter else FINE,
                0.85 if quarter else 0.43,
            )
            hit = pos in (53, start) if large else (pos - card.home) % 17 == 0
            radius = 77.15 if large else 55.65
            if hit:
                p.circle(*point(cy, radius, a), 2.52 if large else 2.15, col if not large or pos == 53 else INK, "none")
            label(p, cy, radius, a, pos, 8.85 if large else 7.3, "white" if hit else INK, MONO, True)
            if large:
                if pos == 53:
                    p.circle(*point(cy, 60.7, a), 2.05, col, "none")
                    label(p, cy, 60.7, a, "Q", 8.65, "white", MONO, True)
                    p.text(*point(cy, 68.8, a), "qokar", 10.05, col, MONO, True, "center", 90 - a)
                continue
            c = names[(pos - 1) % 17]
            ordinary = pos in data
            if ordinary:
                p.circle(*point(cy, 50.7, a), 2.04, INK, "none")
            label(p, cy, 50.7, a, c, 9.25, "white" if ordinary else INK, MONO, True)
            if ordinary:
                ring, w = data[pos]
                p.text(
                    *point(cy, 41.65, a),
                    w,
                    8.55 if len(w) <= 4 else 8.15,
                    INK if ring == 3 else col,
                    MONO,
                    True,
                    "center",
                    90 - a,
                )
            glyph = WHEEL.row[pos - 1]
            if glyph in ("f", "p", "y", "d", "o", "m"):
                if glyph == "p":
                    cx, y = point(cy, 31.5, a)
                    p.rect(cx - 1.6, y - 1.6, 3.2, 3.2, RUST)
                label(
                    p,
                    cy,
                    31.5,
                    a,
                    glyph,
                    8.35,
                    "white" if glyph == "p" else (TEAL if glyph == "f" else GRAY),
                    MONO,
                    True,
                )
        p.cross(105, cy)
    p.text(105, 64, tag, 16, col, SERIF, True, "center")
    p.text(105, 73, "VELKÉ KOLO", 8, INK, SANS, True, "center")
    p.text(105, 102, "Začni na velké " + str(card.start) + ".", 10, INK, SANS, True, "center")
    p.text(105, 110, "Po tahu nech stát.", 9, GRAY, align="center")
    p.text(105, 210, tag, 12, col, SERIF, True, "center")
    p.text(105, 216, "MALÉ KOLO", 7.5, GRAY, SANS, True, "center")
    p.text(105, 222, "u p celé qokar", 8.45, RUST, MONO, True, "center")
    p.text(105, 236, "jinak u 53 jen " + card.short, 8.25, INK, MONO, True, "center")
    p.text(105, 241.5, "Běžně na " + str(card.home) + ".", 8.2, INK, bold=True, align="center")
    p.text(105, 247, " ".join(str(h0 + 17 * i) for i in range(4)), 8.15, col, MONO, True, "center")
    p.text(10, 281, "VYSTŘIHNI", 7.2, GRAY, bold=True)
    p.text(10, 286, "PO OBVODU", 7.2, GRAY, bold=True)
    return p


def base():
    p = page(10, "SPOLEČNÁ PODLOŽKA")
    p.text(105, 21, "PEVNÁ ŠIPKA", 8, INK, bold=True, align="center")
    arrow(p, 105, 30.7)
    p.circle(105, 111, 80.1, edge=FINE, width=0.9)
    p.circle(105, 111, 58, edge=FINE)
    p.cross(105, 111)
    p.text(105, 95, "Nejdřív velké, potom malé.", 11, INK, SERIF, True, "center")
    p.text(105, 127, "Oba křížky nad středem.", 9.5, GRAY, align="center")
    for i, (tag, where, turn) in enumerate(
        (
            ("AD UNO   /   list 8", "Začni na 32 a 1. Na cyklus dej 53 a 35.", "U 53 opiš qo. Při p celé qokar."),
            ("QOR   /   list 9", "Začni na 8 a 38. Proti 53 bude y.", "U 53 opiš qok. Při p celé qokar."),
        )
    ):
        x = 14 + 91.6 * i
        p.rect(x, 198, 90.4, 26, LIGHT if not i else PALE)
        p.text(x + 4, 203.5, tag, 10.2, TEAL if not i else RUST, bold=True)
        p.text(x + 4, 211, where, 9.35, INK)
        p.text(x + 4, 218, turn, 9.35, INK)
    prose(
        p,
        232,
        "Čísla jsou polohy. Hned pod čísly malého kola je tvoje abeceda. U tmavých bodů je",
        "směrem ke středu vytištěný běžný opis. Ještě blíž ke středu najdeš značky z f57v.",
        "Čtvereček p prodlužuje tah jen v okamžiku, kdy současně opisuješ z velké 53.",
    )
    prose(
        p,
        251,
        "Po opisu podrž velké kolo. Po q vrať malé na zvýrazněné číslo ve stejné čtvrtině.",
        "Jinak ho vrať na výchozí číslo, tedy 1 nebo 38. Podrobný postup je na listech 2 a 7.",
    )
    p.bar(14, 270, 64, 270, INK, 1.3)
    p.bar(14, 268.5, 14, 271.5, INK, 1.3)
    p.bar(64, 268.5, 64, 271.5, INK, 1.3)
    p.text(39, 276, "Kontrola 50 mm", 8.25, GRAY, align="center")
    p.text(196, 275, "Listy tiskni ve stejném měřítku.", 9.4, TEAL, bold=True, align="right")
    return p


def check(folder):
    assert [i + 1 for i, g in enumerate(WHEEL.row) if g == "p"] == [43, 60]
    assert [i + 1 for i, g in enumerate(WHEEL.row) if g == "f"] == [9, 26]
    assert SHORT.decode(ROW, names=CHOSEN) == ("egniadunoadunosrgndaunbdin", (33, 1))
    assert SHORT.encode("ad uno ad uno", (53, 35), CHOSEN) == ("keodyqokeodyqokar", (53, 35))
    assert Block().decode(" ".join(LINES))[1] == (66, 38)
    assert (
        sum(
            1
            for x in read_tsv(folder / "qor_continuous.tsv")
            if x["starts"].startswith("15 3 1 ") and x["bench"] == "tch" and x["mode"] == "same"
        )
        == 1
    )
    assert any(
        r["sample"] == "agreement" and [int(r[x]) for x in ("qok", "qokar", "eligible")] == [2415, 123, 4050]
        for r in read_tsv(folder / "same_book_manuscript.tsv")
    )
    assert [
        r["maximum"] for r in read_tsv(folder / "same_letters.tsv") if r["sample"] == "real" and r["test"] == "ag"
    ] == ["0.15650563", "0.14943609"]
    for row in read_tsv(folder / "card54_trace.tsv"):
        assert int(row["under53"]) == cycle(53 + int(row["inner"]) - int(row["outer"]))


def run(folder):
    check(folder)
    with PdfPages(
        folder / "ad-uno.pdf", metadata={"Title": "Dvakrát ad uno", "CreationDate": None, "ModDate": None}
    ) as pdf:
        for p in (
            opening(folder),
            use(),
            trace_page(folder),
            cycle_page(),
            check_page(),
            limits(),
            longer(folder),
            discs(8, SHORT, CHOSEN, "AD UNO", TEAL),
            discs(9, Block(), ABC, "QOR", RUST),
            base(),
        ):
            pdf.savefig(p.fig)
        assert pdf.get_pagecount() == SIZE


if __name__ == "__main__":
    run(output(__doc__))
