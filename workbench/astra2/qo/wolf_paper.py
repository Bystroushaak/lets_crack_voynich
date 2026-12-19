"""
One fixed line and one cutout. Print the two demonstration wheels at the same scale.
"""

import math
import finger
import readwolf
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
from ad_paper import sub
from common import WHEEL
from common import output
from ad_paper import FLAGS
from ad_paper import prose
from audit_paper import DARK
from audit_paper import TEAL
from audit_paper import CREAM
from line40_paper import arrow
from triple_paper import footer
from triple_paper import window
from bodies_next import read_tsv
from matplotlib.backends.backend_pdf import PdfPages

SIZE = 8
RADIUS = 65.5
CENTRE = (772, 2455, 1740, 2557)
EVIDENCE = (
    ("40.2", "sheeal", "e", "she · e · al", (772, 2455, 973, 2537)),
    ("40.7", "qokeey", "y", "qo · kee · y", (1731, 2490, 1911, 2561)),
    ("41.1", "dshedy", "d", "d · she · dy", (645, 2496, 810, 2587)),
    ("41.9", "kar", "k", "k · ar", (1986, 2526, 2127, 2620)),
)


def page(n, kind, title=""):
    p = Sheet()
    p.text(14, 11, "F57V    /    JEDNO KOLEČKO", 8, TEAL, bold=True)
    p.text(196, 11, f"{kind}     /     {n} Z {SIZE}", 8, GRAY, bold=True, align="right")
    p.bar(14, 16, 196, 16)
    if title:
        p.text(14, 29, title, 22, INK, SERIF, True)
    return p


def groups(p, y, entries, widths):
    x = 14
    for i, ((upper, lower), w) in enumerate(zip(entries, widths, strict=True)):
        fill = CREAM if i in (0, len(widths) - 1) else (LIGHT if i % 2 else PALE)
        p.rect(x, y, w - 0.7, 18, fill)
        p.text(x + w / 2, y + 5.25, upper, 10.8, INK, MONO, True, "center")
        p.text(x + w / 2, y + 12.6, lower, 11.1, RUST if fill == PALE else TEAL, MONO, True, "center")
        x += w
    assert x == 196


def table(p, y, cols, labels, records, height=8, hot=()):
    p.rect(14, y, 182, height, DARK)
    for x, label_text in zip(cols, labels, strict=True):
        p.text(x, y + height / 2, label_text, 8.35, "white", bold=True, align="center")
    for j, row in enumerate(records, 1):
        v = y + j * height
        if j in hot or j % 2:
            p.rect(14, v, 182, height, LIGHT if j in hot else CREAM)
        for x, value in zip(cols, row, strict=True):
            p.text(x, v + height / 2, value, 9.7, TEAL if j in hot else INK, MONO, j in hot, "center")
    p.bar(14, v + height, 196, v + height)


def opening():
    p = page(1, "DVOJÍ DĚLENÍ", "Al lupo, al lupo, al lupo")
    prose(
        p,
        41,
        "Polož prst na stůl vedle písmene. Opiš značku. Otoč papírovým kolečkem, až k prstu",
        "dojede b. Zkus tímhle pohybem třikrát napsat „al lupo“. Pokaždé vyjde keedyqo.",
    )
    p.text(14, 56, "f108v.40    /    slova 2–6", 9.5, TEAL, MONO, True)
    p.text(196, 56, "Zajímají mě tři stejná slova uprostřed.", 9.3, GRAY, align="right")
    window(p, "f108v", CENTRE, 14, 61, 182)
    sub(p, 91, "Když čteš podle mezer v rukopisu")
    groups(
        p,
        97,
        (("al", "r"), ("qokeedy", "ealluf"), ("qokeedy", "oalluf"), ("qokeedy", "oalluf"), ("qot", "oe")),
        (22, 44, 44, 44, 28),
    )
    prose(
        p,
        123,
        "Vlevo beru jen konec sheeal, vpravo začátek qotey. Pod přepisem je vždy výsledek",
        "čtení na mém kolečku. Přesuň všechna čtyři qo i s jejich vstupem o sloupec doleva.",
    )
    sub(p, 143, "Když píšeš podle italské věty")
    groups(
        p,
        149,
        (("alqo", "re"), ("keedyqo", "allufo"), ("keedyqo", "allufo"), ("keedyqo", "allufo"), ("t", "e")),
        (29, 44, 44, 44, 21),
    )
    p.text(105, 178, "… gridA[re al lupo al lupo al lupo e] Accostandosi …", 12.1, INK, SERIF, True, "center")
    prose(
        p,
        189,
        "Po spojení je zápis na obou řádcích úplně stejný. Na kolečku je sedmnáct písmen.",
        "Podle zvolené redukce latin17 sdílí p místo s f, proto se z lupo stane lufo.",
    )
    p.rect(14, 205, 182, 32, CREAM)
    p.text(18, 212, "Zkus přečíst o písmeno víc", 11, RUST, SERIF, True)
    p.lines(
        18,
        220,
        [
            "U obou velkých A bych v textu potřebovala značku k nebo qo. V rukopisu je",
            "pokaždé e a na kolečku to znamená l. Klíč jsem sestavila až po nalezení věty.",
            "Dostala jsem přesnou shodu 21 písmen a hned za oběma konci chybu.",
        ],
        5,
        9.5,
    )
    prose(
        p,
        248,
        "K vyzkoušení stačí listy 2, 7 a 8. Na listech 4 a 5 ukazuju, jak se dá ta italská věta",
        "vyloučit i bez mého klíče. Na listu 6 zkusíš jiné kolečko pro f66r.",
    )
    footer(
        p,
        "Beinecke MS 408, f108v.40. Franco Sacchetti, Trecentonovelle, pozice 54 290 až 54 310 v latin17 od nuly.",
        "Výřez je sken. Přepis je EVA. Písmena předlohy, klíč i obsluha kolečka jsou moje zkušební volby.",
    )
    return p


def mini(p, x, y, start):
    rim = finger.WOLF.put(start)
    p.circle(x, y, 30, "white", FINE, 0.85)
    p.circle(x, y, 19, edge=FINE, width=0.6)
    arrow(p, x, y - 30.5, RUST)
    for j, sector in enumerate(rim):
        a = j * 360 / 17

        def at(r, theta):
            t = math.radians(theta)
            return x + r * math.sin(t), y - r * math.cos(t)

        edge = a - 180 / 17
        p.bar(*at(19, edge), *at(30, edge), FINE, 0.55)
        hit = sector.letter == "b"
        if hit or j == 11:
            p.circle(*at(24.6, a), 3.62, TEAL if hit else RUST, "none")
        p.text(*at(24.6, a), sector.letter, 11.3, "white" if hit or j == 11 else INK, MONO, True, "center")
    t = 11 * 360 / 17
    p.bar(*at(31, t), *at(38, t), RUST, 2.4)
    p.circle(*at(38, t), 1.75, RUST, "none")
    p.text(x, y - 4, "před" if start == 1 else "po", 10.9, INK, SERIF, True, "center")
    p.text(x, y + 4.5, "nahoře " + rim[0].letter, 8.3, GRAY, MONO, True, "center")


def instructions(folder):
    p = page(2, "PRVNÍ OTÁČKA", "Nehet zůstane na stole")
    prose(
        p,
        40,
        "Vystřihni horní kolečko z listu 7. Na listu 8 spoj oba křížky nýtkem. Nastav b pod",
        "šipku. Najdi a, první písmeno předlohy. Polož nehet na podložku vedle a. Opiš k.",
    )
    mini(p, 62, 88, 1)
    mini(p, 155, 88, 7)
    p.text(105, 88, "→", 20, INK, SANS, True, "center")
    prose(
        p,
        129,
        "Rezavá čárka vlevo dole ukazuje místo pro nehet. Otoč kolečkem tak, aby k nehtu",
        "dojelo zelené b. Pod horní šipkou teď stojí r. Prst můžeš zvednout.",
    )
    sub(p, 148, "Pokaždé stejný pohyb")
    prose(
        p,
        157,
        "Pro každé další písmeno udělej totéž. Jen když je už pod šipkou, opiš místo běžné",
        "značky qo. Prst pak patří přímo na šipku. I k němu přivez b.",
    )
    rows = [r for r in read_tsv(folder / "finger_trace.tsv") if r["test"] == "call"]
    table(
        p,
        170,
        (26, 52, 81, 109, 145, 179),
        ("Tah", "Nahoře", "Vstup", "Opiš", "K prstu", "Pak nahoře"),
        [(r["step"], r["shows"], r["letter"], r["mark"], "b", r["next"]) for r in rows],
        7.5,
        (6,),
    )
    sub(p, 233, "Teď od značek zpět k písmenům")
    prose(
        p,
        242,
        "Nastav znovu b a čti keedyqo zleva doprava. U značky k najdi a. U obou e najdi l.",
        "Pokaždé přivez b k prstu. U qo vezmi písmeno přímo pod šipkou. Běžnou značku",
        "pro písmeno pod šipkou nesmíš přijmout. Na konci máš allufo a nahoře b.",
    )
    footer(
        p,
        "Na obrázcích jsem písmena pro snazší srovnání nechala vzpřímená. Prst spočívá na podložce vně kruhu.",
        "Krátký zápis můžeš číst i bez vyznačených hranic. Žádná z běžných značek nezačíná jinou celou značkou.",
    )
    return p


def trace_page(folder):
    p = page(3, "ZPÁTKY K RUKOPISU", "Které o otevře další slovo")
    prose(
        p,
        41,
        "Nastav pod šipku d. Napiš r z konce slova gridare. Dostaneš al a nahoře teď máš e.",
        "Právě e potřebuješ jako další písmeno. Opiš tedy qo a přivez b až k šipce.",
    )
    groups(
        p,
        55,
        (("r", "al"), ("e", "qo"), ("al lupo", "keedyqo"), ("al lupo", "keedyqo"), ("al lupo", "keedyqo"), ("e", "t")),
        (18, 20, 42, 42, 42, 18),
    )
    prose(
        p,
        82,
        "První qo patří k poslednímu e v gridare. Každé další qo patří k o v lupo. Poslední e",
        "napíšeš jako t. Začínáš i končíš na d. Vstup e se tu zapsal dvěma způsoby.",
    )
    sub(p, 102, "Všech deset slov")
    prose(
        p,
        111,
        "Pro celý řádek začni na f. Zakryj si sloupec se vstupem a čti postupně. Levé a pravé",
        "písmeno v tabulce ukazují, co máš mít pod šipkou před slovem a po něm.",
    )
    rows = [r for r in read_tsv(folder / "wolf_words.tsv")]
    records = [
        (
            r["number"],
            readwolf.NAMES[(53 - int(r["start"])) % 17],
            r["word"],
            r["moves"].replace("|", "·"),
            r["source"],
            readwolf.NAMES[(53 - int(r["end"])) % 17],
        )
        for r in rows
    ]
    table(
        p,
        125,
        (21, 36, 64, 108, 155, 185),
        ("Č.", "Před", "EVA", "Jednotlivé tahy", "Vstup", "Po"),
        records,
        8,
        (3, 4, 5),
    )
    sub(p, 225, "Kolik vlků by muselo být v předloze")
    prose(
        p,
        235,
        "Po qokeedy stojí vždycky nahoře o. Když další slovo začíná q, je v předloze nutně",
        "allufo. Na f108v takových míst počítám 13 a v celém shodném přepisu 102.",
        "V celém Sacchettim je allufo jen pětkrát. Při souvislém opisu každé dvojice slov",
        "bych musela některá místa použít víckrát už na téhle jediné stránce.",
    )
    footer(
        p,
        "Počet vychází ze souvislých úseků shody přepisů. Počítám přilehlá slova qokeedy a q… ve stejném úseku.",
        "Pro tento pevný klíč, s jedním startem pro dvojici. Původní pravopis ani mezery nelze z kolečka obnovit.",
    )
    return p


def guards():
    p = page(4, "ČTYŘI SLOVA Z F108V", "Co vynutí sousední slova")
    prose(
        p,
        41,
        "Teď odlož můj klíč. Dej každému písmenu jednu stálou značku z vnitřních okruhů",
        "f57v. Výjimku dovol jen u q na vnější 53. Čtenář musí umět rozlišit každý spojený",
        "zápis. Délku značky u q i čtvrtinu, kam se po ní vrátí, nechám volnou.",
    )
    for i, (locus, word, c, example, rect) in enumerate(EVIDENCE):
        x = 14 + 46 * i
        width = 43.8
        height = width * (rect[3] - rect[1]) / (rect[2] - rect[0])
        p.text(x + 22, 64, locus, 9, GRAY, MONO, True, "center")
        window(p, "f108v", rect, x, 92 - height / 2, width)
        p.rect(x, 107, 44, 26, LIGHT if i % 2 == 0 else CREAM)
        p.text(x + 22, 112, word, 10.6, INK, MONO, True, "center")
        p.text(x + 22, 120, example, 8.5, GRAY, MONO, False, "center")
        p.text(x + 22, 128, c, 12.7, TEAL, MONO, True, "center")
    prose(
        p,
        142,
        "Uprostřed každého políčka je jedno možné dělení. Dole je tah, který musí zůstat",
        "samostatný při každém dělení. Třeba v sheeal vezmeš she nebo sh a zbude aspoň",
        "jedno e. Ověřila jsem i možnost přejít přes mezeru. Tady žádný takový tah není.",
    )
    sub(p, 167, "Proč se nemůže přidat ještě značka dy")
    prose(
        p,
        176,
        "Kdyby dy šlo psát také jedním tahem, prohoď pořadí obou způsobů zápisu. Jednou",
        "napiš d · y · dy a podruhé dy · d · y. Dvakrát dostaneš dydy a po těch třech tazích",
        "bude kolečko pokaždé ve stejné poloze. Zbytek textu už nepomůže.",
    )
    prose(
        p,
        197,
        "Každý plánovaný tah má jedinou špatnou výchozí polohu ze sedmnácti,",
        "ve které by se místo něj vynutilo q. Na obě cesty stačí vynechat nejvýš šest poloh.",
        "Totéž platí pro k · e a ke i pro k · e · e a kee. Vždy zbude bezpečný začátek.",
    )
    p.rect(14, 217, 182, 33, LIGHT)
    p.text(18, 224, "Ze čtrnácti možností zůstanou tři", 11.4, TEAL, SERIF, True)
    for j, cut in enumerate(("qok · e · e · d · y", "qo · k · e · e · d · y", "q · o · k · e · e · d · y")):
        p.text(18, 232 + 6.4 * j, cut, 10.2, INK, MONO, True)
    p.text(193, 239, "Konec je vždy e · e · d · y.", 9.6, TEAL, bold=True, align="right")
    footer(
        p,
        "Slova 40.2, 40.7, 41.1 a 41.9 z f108v se shodují v přepisech ZL a IT. Značky beru podle VM2.",
        "Po běžném tahu musí být posun pro dané písmeno pevný a návrat stejný. U zásahu q může být jiný.",
    )
    return p


def sources(folder):
    p = page(5, "KONTROLA PŘEDLOHY", "Dvě místa na 8,9 milionu písmen")
    prose(
        p,
        41,
        "Čtyři samostatné značky e · e · d · y vyžadují čtyři písmena. První dvě stejná, další",
        "dvě odlišná od sebe i od prvního. V každém ze tří slov to musí být stejná čtveřice.",
        "Podle dělení začátku qok nechám mezi čtveřicemi jedno, dvě nebo tři písmena.",
    )
    rows = read_tsv(folder / "literal_hits.tsv")
    for j, r in enumerate(rows):
        y = 63 + 39 * j
        p.rect(14, y, 182, 36, LIGHT if j else CREAM)
        p.text(
            18,
            y + 6,
            ("Anonimo Romano    /    Cronica", "Franco Sacchetti    /    Trecentonovelle")[j],
            10.3,
            INK,
            SERIF,
            True,
        )
        p.text(192, y + 6, ("83 833", "54 293")[j], 9, GRAY, MONO, True, "right")
        p.text(18, y + 15, ("… quelli cavalli colli quali …", "… gridare al lupo al lupo al lupo e …")[j], 10, INK)
        x = 18
        for i, v in enumerate(
            (r["before"], r["ending"], ("aua", "oa")[j], r["ending"], ("o", "oa")[j], r["ending"], r["after"][:4])
        ):
            p.text(x, y + 26, v, 12.5, RUST if i == 0 else TEAL if i % 2 else GRAY, MONO, i % 2 == 1)
            x += 3.8 * (len(v) + 1)
    sub(p, 150, "Kde musí být ještě jedno l")
    prose(
        p,
        160,
        "V obou případech by samostatné e znamenalo l. Ve slově sheeal musí být taky e.",
        "Za posledním e zbývá jeden nebo dva tahy na al a pak jeden až tři na qok.",
        "Hledám tedy l tři až šest písmen před začátkem první čtveřice.",
    )
    p.text(105, 183, "c o n c   u e   l l i c          i d a r   e a   l l u f", 11.6, INK, MONO, True, "center")
    prose(
        p,
        195,
        "Vlevo vychází conc, vpravo idar. Ani jednou l. Abych obě možnosti vyloučila,",
        "nemusela jsem určit pořadí písmen na kolečku ani jeho počáteční polohu.",
    )
    sub(p, 214, "A když zahodím celý další řádek")
    prose(
        p,
        224,
        "Pak může být dy jeden tah a je víc možností. Pro každou z 24 sad značek, které",
        "mohou pokrýt řádek 40, nechám měnit písmena i dělení u q. Samotnou trojici jde",
        "umístit na 3 684 míst. Se slovy sheeal a qotey po stranách zůstane 38. Přidám dvě",
        "další qokeey a nezbude žádné. Ani tady jsem ještě nepotřebovala otáčet kolem.",
    )
    footer(
        p,
        "43 knih, celkem 8 909 036 písmen v latin17. Po jednom zamíchání každé knihy vyšlo 3 499, 8 a 0 míst.",
        "Test vylučuje souvislý úryvek z těchto knih za daných pravidel. Předlohu rukopisu neznáme.",
    )
    return p


def quarters(folder):
    p = page(6, "DRUHÉ KOLEČKO", "Čtyřikrát stejné b")
    prose(
        p,
        40,
        "Spodní kolečko z listu 7 má čtyři kopie abecedy. Každé písmeno má jediný tmavý",
        "bod s běžnou značkou. Nejdřív se ale vždycky podívej na písmeno pod šipkou.",
    )
    sub(p, 59, "Zkus napsat do")
    prose(
        p,
        69,
        "Pod šipku dej b číslo 1. Najdi tmavé d na 61, opiš o a přilož nehet k jeho okraji.",
        "Dovez k němu jedničku. Pod šipkou teď stojí o číslo 9. To je další vstup, takže",
        "opiš qo. Dej prst na šipku. Přivez k němu b z téže čtvrtiny jako 9, tedy jedničku.",
    )
    for i, (rect, start, stop) in enumerate(zip(FLAGS, (1, 18, 35, 52), (9, 26, 43, 60), strict=True)):
        x = 14 + 46 * i
        window(p, "f57v", rect, x, 87, 44)
        p.rect(x, 122, 44, 23, LIGHT if i < 2 else PALE)
        p.text(x + 22, 127, f"b{start}  →  o{stop}", 9.5, INK, MONO, True, "center")
        p.text(x + 22, 134, "f" if i < 2 else "p", 10, GRAY, MONO, True, "center")
        p.text(x + 22, 141, "o · qo" if i < 2 else "o · qokar", 9.8, TEAL if i < 2 else RUST, MONO, True, "center")
    prose(
        p,
        155,
        "Zopakuj do od b číslo 35. Po d máš nahoře o číslo 43. U něj je ve čtverečku p,",
        "takže opiš celé qokar. K šipce vrať 35. V obou případech jsi zpátky na začátku.",
    )
    sub(p, 174, "Delší zkouška podle f66r.54")
    rows = [r for r in read_tsv(folder / "finger_trace.tsv") if r["test"] == "twice"]
    data = []
    for group in (rows[:5], rows[5:]):
        data.append(
            (
                group[0]["line"],
                "ad uno",
                " ".join(r["line"] for r in group),
                "·".join(r["mark"] for r in group),
                group[-1]["finish"],
            )
        )
    table(p, 181, (26, 52, 94, 149, 185), ("Start", "Vstup", "Pod šipkou před tahy", "Zápis", "Konec"), data, 8, (2,))
    prose(
        p,
        216,
        "U běžného tahu přivez k prstu vždycky jedničku. Jen pro písmeno pod šipkou čti",
        "u p celé qokar a jinde qo. K šipce pak přivez barevné číslo ze stejné čtvrtiny.",
    )
    prose(
        p,
        234,
        "Při čtení q vezmi písmeno pod šipkou a zkontroluj celý opis. Jinak vezmi nejdelší",
        "shodnou značku u tmavého bodu. Její písmeno nesmí stát pod šipkou. Otáčej úplně",
        "stejně jako při psaní. V tomhle klíči už potřebuješ rozlišit všech 68 poloh.",
    )
    footer(
        p,
        "Výřezy z f57v, druhý okruh, polohy 9, 26, 43 a 60. Volba qo a qokar je moje. Na f57v ji doloženou nemám.",
        "Úplný pokus s f66r včetně čtení osmi slov a chyby na šestém slově najdeš v souboru ad-uno.pdf.",
    )
    return p


def large_type(p, cy):
    p.circle(105, cy, RADIUS, "white", INK, 0.95)
    for r in (59.6, 44.5, 29):
        p.circle(105, cy, r, edge=FINE, width=0.6)
    for i, s in enumerate(finger.WOLF.sectors):
        a = i * 360 / 17
        edge = a - 180 / 17
        p.bar(*point(cy, 29, edge), *point(cy, RADIUS, edge), FINE, 0.8)
        p.bar(*point(cy, 64, a), *point(cy, RADIUS, a), TEAL if i == 0 else GRAY, 1.4)
        label(p, cy, 62, a, i + 1, 8.4, GRAY, MONO, True)
        p.circle(*point(cy, 52, a), 6.2, TEAL if not i else INK, "none")
        label(p, cy, 52, a, s.letter, 19, "white", MONO, True)
        label(p, cy, 37.1, a, s.mark, 12.6, TEAL, MONO, True)
    p.cross(105, cy)
    p.text(105, cy - 16, "Al lupo", 15, TEAL, SERIF, True, "center")
    p.text(105, cy - 9.2, "17 PÍSMEN", 8.5, GRAY, SANS, True, "center")
    p.text(105, cy + 10, "Pod šipkou piš qo.", 9.3, RUST, SANS, True, "center")
    p.text(105, cy + 16, "K prstu přivez b.", 9.3, INK, SANS, True, "center")


def fine_type(p, cy):
    p.circle(105, cy, RADIUS, "white", INK, 0.95)
    for radius in (59.1, 52.7, 36.8, 30.5):
        p.circle(105, cy, radius, edge=FINE, width=0.55)
    for i, s in enumerate(finger.AD.sectors):
        pos = i + 1
        a = i * 360 / 68
        edge = a - 180 / 68
        q = i % 17 == 0
        p.bar(*point(cy, 30.5, edge), *point(cy, RADIUS, edge), INK if q else FINE, 1.04 if q else 0.47)
        p.bar(*point(cy, 64.4, a), *point(cy, RADIUS, a), TEAL if q else GRAY, 1.23 if q else 0.8)
        if q:
            p.circle(*point(cy, 61.96, a), 2.53, TEAL, "none")
        label(p, cy, 61.96, a, pos, 8.1, "white" if q else INK, MONO, True)
        if s.mark:
            p.circle(*point(cy, 55.8, a), 2.33, INK, "none")
            p.text(*point(cy, 44.8, a), s.mark, 9.45, INK, MONO, True, "center", 90 - a)
        label(p, cy, 55.8, a, s.letter, 10.45, "white" if s.mark else INK, MONO, True)
        g = WHEEL.row[i]
        if g in ("p", "f"):
            if g == "p":
                x, y = point(cy, 33.6, a)
                p.rect(x - 1.6, y - 1.6, 3.2, 3.2, RUST)
            label(p, cy, 33.6, a, g, 8.6, "white" if g == "p" else TEAL, MONO, True)
    p.cross(105, cy)
    p.text(105, cy - 19, "Ad uno", 14, TEAL, SERIF, True, "center")
    p.text(105, cy - 11, "K prstu přivez 1.", 9, INK, SANS, True, "center")
    p.text(105, cy + 8.8, "POD ŠIPKOU", 8.2, GRAY, SANS, True, "center")
    p.text(105, cy + 14.7, "u p qokar, jinak qo", 9.4, RUST, MONO, True, "center")
    p.text(105, cy + 20.5, "b z téže čtvrtiny", 8.4, TEAL, SANS, True, "center")


def cutouts():
    p = Sheet()
    p.text(11, 12, "07   /   8", 8, GRAY, bold=True)
    p.text(199, 12, "VYSTŘIHNI", 8, GRAY, bold=True, align="right")
    large_type(p, 76)
    p.text(105, 147.2, "Vždy nasaď jen jedno kolečko.", 8.2, GRAY, bold=True, align="center")
    fine_type(p, 218.5)
    p.text(11, 282, "TISKNI", 7.5, GRAY, bold=True)
    p.text(11, 287, "JEDNOSTRANNĚ", 7.5, GRAY, bold=True)
    return p


def base():
    p = page(8, "PODLOŽKA")
    p.text(105, 24, "PEVNÁ ZNAČKA", 8.7, RUST, bold=True, align="center")
    cy = 101.5
    p.circle(105, cy, RADIUS + 0.1, edge=FINE, width=0.9)
    for i in range(1, 68):
        a = i * 360 / 68
        strong = i % 4 == 0
        p.bar(
            *point(cy, RADIUS + 0.15, a),
            *point(cy, 73 if strong else 70, a),
            TEAL if strong else GRAY,
            1.15 if strong else 0.72,
        )
    arrow(p, 105, cy - RADIUS - 0.25, RUST)
    p.cross(105, cy)
    p.text(105, cy - 11, "Na křížek patří střed vybraného kolečka.", 10, GRAY, align="center")
    p.text(105, cy + 12, "Nehet polož vedle okraje na podložku.", 10, INK, bold=True, align="center")
    p.text(105, cy + 20, "Prst se při otočce nehýbe.", 10, INK, align="center")
    for i, (name, lines) in enumerate(
        (
            ("Al lupo", ("Začni na b. K prstu přivez b.", "Pod šipkou opiš qo.", "Zkouška    al lupo  →  keedyqo")),
            (
                "Ad uno",
                (
                    "Začni na 35. K prstu přivez 1.",
                    "Pod šipkou u p piš qokar, jinde qo.",
                    "Po q vrať b ze stejné čtvrtiny.",
                ),
            ),
        )
    ):
        x = 14 + 92 * i
        p.rect(x, 184, 90, 35, LIGHT if not i else PALE)
        p.text(x + 4, 191, name, 11.3, TEAL if not i else RUST, SERIF, True)
        p.lines(x + 4, 199, lines, 6.6, 9.45)
    sub(p, 233, "Tady se můžeš zastavit")
    prose(
        p,
        243,
        "Když máš b u prstu, můžeš ruku sundat. Jediné, co budeš příště potřebovat, je poloha",
        "kolečka vůči horní šipce. Když ho uklízíš, poznamenej si číslo, které je pod ní.",
    )
    p.bar(14, 266, 64, 266, INK, 1.25)
    p.bar(14, 264.5, 14, 267.5, INK, 1.25)
    p.bar(64, 264.5, 64, 267.5, INK, 1.25)
    p.text(39, 273, "Kontrola 50 mm", 8.5, GRAY, align="center")
    p.text(196, 271, "Tiskni listy 7 a 8 ve stejném měřítku.", 9.4, TEAL, bold=True, align="right")
    return p


def check(folder):
    assert [(s.number, s.letter) for s in finger.AD.sectors if s.exception == "qokar"] == [(43, "o"), (60, "o")]
    assert [i + 1 for i, g in enumerate(WHEEL.row) if g == "p"] == [43, 60]
    assert [i + 1 for i, g in enumerate(WHEEL.row) if g == "f"] == [9, 26]
    for j, number in enumerate((1, 18, 35, 52)):
        assert finger.AD.use("do", number) == ("oqo" if j < 2 else "oqokar", number)
    assert finger.WOLF.use("al lupo", 1) == ("keedyqo", 1)
    assert finger.WOLF.use("re al lupo al lupo al lupo e", 4) == ("al" + "qokeedy" * 3 + "qot", 4)
    assert finger.WOLF.use("lre al lupo al lupo al lupo el", 13) == ("eal" + "qokeedy" * 3 + "qote", 12)
    sites = [r for r in read_tsv(folder / "wolf_sites.tsv") if r["sample"] == "agreement"]
    assert len(sites) == 102 and sum(r["line"].startswith("f108v.") for r in sites) == 13
    assert [int(r["call"]) for r in read_tsv(folder / "wolf_supply.tsv") if "sacchetti" in r["book"]] == [5]
    paths = [r for r in read_tsv(folder / "literal_paths.tsv") if r["word"] == "qokeedy"]
    assert len(paths) == 14 and sum(int(r["allowed"]) for r in paths) == 3
    assert len(list(read_tsv(folder / "wolf_tables.tsv"))) == 24
    for sample, totals in (("ordered", (3684, 38, 0)), ("shuffled", (3499, 8, 0))):
        for test, total in zip(("calls", "both", "middle"), totals, strict=True):
            rows = [r for r in read_tsv(folder / "wolf_books.tsv") if r["test"] == test and r["sample"] == sample]
            assert len(rows) == 43 and sum(int(r["free"]) for r in rows) == total
    assert [r["levels"] for r in read_tsv(folder / "finger_checks.tsv")][:2] == ["1 17", "1 18 36 68"]


def run(folder):
    check(folder)
    with PdfPages(
        folder / "al-lupo.pdf", metadata={"Title": "Al lupo, al lupo, al lupo", "CreationDate": None, "ModDate": None}
    ) as pdf:
        for sheet in (
            opening(),
            instructions(folder),
            trace_page(folder),
            guards(),
            sources(folder),
            quarters(folder),
            cutouts(),
            base(),
        ):
            pdf.savefig(sheet.fig)
        assert pdf.get_pagecount() == SIZE


if __name__ == "__main__":
    run(output(__doc__))
