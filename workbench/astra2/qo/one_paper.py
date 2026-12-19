"""
A printable experiment using the two transcriptions of f66r.55 and a disc with just one return.
"""

import math
from paper import INK
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import LIGHT
from paper import SERIF
from ad_paper import sub
from one_home import RIM
from one_home import use
from common import output
from one_home import MISS
from ad_paper import prose
from one_home import SIGNS
from one_home import LABELS
from one_home import starts
from audit_paper import DARK
from audit_paper import TEAL
from folio_paper import rows
from wolf_paper import table
from audit_paper import CREAM
from one_home import COMMANDS
from one_home import SELECTED
from folio_paper import heading
from pointer_paper import block
from triple_paper import footer
from triple_paper import window
from matplotlib.backends.backend_pdf import PdfPages

SIZE = 9


def page(n, kind, title):
    return heading("F66R    /    JEDEN NÁVRAT", n, SIZE, kind, title)


def start():
    p = page(1, "PÍSAŘ A ČTENÁŘ", "Ella, nebo stella?")
    prose(
        p,
        41,
        "Začni s předlohou v ruce. Máš napsat ella. Pak předej kolečko někomu jinému,",
        "nastav mu jiný začátek a dej mu slovo stella. Oba zanecháte na papíře qokeey.",
    )
    for x, number, word, text, color, fill in [
        (14, 1, "ella", "qok · e · e · y", TEAL, LIGHT),
        (106, 33, "stella", "q · o · k · e · e · y", RUST, PALE),
    ]:
        p.rect(x, 57, 90, 42, fill)
        p.text(x + 45, 64, "ŠIPKA NA " + str(number), 8.6, color, bold=True, align="center")
        p.text(x + 45, 75, word, 21, INK, SERIF, True, "center")
        p.text(x + 45, 90, text, 12.4, color, MONO, True, "center")
    prose(
        p,
        110,
        "Při prvním písmenu už víš, kolik opsat. Na jedničce máš před sebou celé qok.",
        "Na třiatřicítce opíšeš jen q. Zbývající o a k teprve přijdou za písmena t a e.",
    )
    sub(p, 134, "Jak by se šipka dostala na jedno z těch dvou míst")
    window(p, "f66r", (349, 628, 1655, 737), 14, 141, 182)
    p.text(105, 164, "ykeeody    choekeey    okeody    chekeody    qokeey    dyky", 10.35, INK, MONO, True, "center")
    prose(
        p,
        177,
        "Tady začíná řádek f66r.55. Ve druhém slově čte RemoteFox i ZL dvě e za sebou.",
        "V přepisu IT je tam ch. Na tomto kole rozdíl v jediném místě změní polohu před",
        "pátým slovem. Uprostřed jsou dvě slova, která se v obou přepisech čtou stejně.",
    )
    block(
        p,
        201,
        "Odkud se vzala italština",
        [
            "Schválně jsem pojmenovala pět políček tak, aby dvojice vyšla. Se stejným klíčem",
            "vychází vedle ní třeba mleltua a uaea. Smysluplnou větu tím nezískám.",
            "Pokus ukazuje, jak by si čtenář a písař mohli předat délku tahu bez další značky.",
        ],
        True,
    )
    prose(
        p,
        246,
        "Na str. 2 je kolečko a na str. 3 postup. Stranu 4 zkus, až budeš chtít odvodit oba",
        "začátky z předchozího řádku. Na straně 7 zkusíš dopsat i konec řádku 55.",
    )
    footer(
        p,
        "Snímek MS 408, f66r.55. ZL i IT jsou přepisy stejné stránky. Rozdíl ve čtení tu slouží jako kontrolovaná změna.",
        "Černá písmena a červená čísla jsem na kolo přidala. Na f57v takový klíč doložený nemáme.",
    )
    return p


def point(pos, rad):
    theta = (pos - 1) * math.tau / 68
    return 105 + rad * math.sin(theta), 144 - rad * math.cos(theta)


def disc(make=page):
    p = make(2, "VYSTŘIHNI", "Jedenáctku vždycky k prstu")
    prose(
        p,
        40,
        "Vystřihni kruh po vnější čáře. Připevni ho uprostřed na list papíru. Na list těsně",
        "nad okraj kola nakresli šipku. Pro první pokus pod ni nastav " + ("jedničku." if make == page else "dvojku."),
    )
    for radius, fill in ((89, "white"), (86, CREAM), (79, PALE), (72, "white"), (63, LIGHT), (46, "white")):
        p.circle(105, 144, radius, fill, INK if radius == 89 else GRAY, 0.76 if radius == 89 else 0.32)
    for pos in range(1, 69):
        theta = -(pos - 1) * 360 / 68
        slot = (pos - 1) % 17
        special = pos == 11
        p.bar(*point(pos - 0.5, 46), *point(pos - 0.5, 89), TEAL if not slot else "#b1bfbc", 1.3 if not slot else 0.29)
        p.bar(*point(pos, 86.2), *point(pos, 88.9), RUST if special else DARK, 2.4 if special else 0.58)
        p.text(*point(pos, 82.5), pos, 8.35, RUST if special else INK, MONO, special, "center", theta)
        p.text(*point(pos, 75.5), len(COMMANDS[pos - 1]), 10, RUST, MONO, True, "center", theta)
        p.text(*point(pos, 67.5), LABELS[slot], 11.5, INK, MONO, True, "center", theta)
        if pos == RIM[slot]:
            p.text(*point(pos, 54.5), SIGNS[slot], 10.7, TEAL, MONO, True, "center", theta + 90)
        if special:
            p.text(*point(pos, 39.5), "11", 17, RUST, MONO, True, "center", theta)
    p.text(105, 119, "K PRSTU", 8.6, GRAY, bold=True, align="center")
    p.text(105, 129, "Vždy 11", 14, INK, SERIF, True, "center")
    p.cross(105, 144)
    p.text(105, 156, "1  q       2  qo       3  qok", 10, RUST, MONO, True, "center")
    p.text(
        105,
        164,
        "1   ella       33   stella" if make == page else "2   q       5   qo",
        9.6,
        TEAL,
        MONO,
        True,
        "center",
    )
    p.text(105, 174, "Nový řádek    −18", 10.2, INK, SERIF, True, "center")
    prose(
        p,
        244,
        "Čti od okraje ke středu. Pořadí políček jde po směru hodinových ručiček. Červená",
        "číslice říká, kolik vzít z qok. Černé písmeno najdeš čtyřikrát. Jen jedna jeho kopie",
        "má zelenou značku. Tu hledej při běžném tahu, ať je kolo otočené jakkoliv.",
    )
    footer(
        p,
        "Tisk A4. Při 100 % má kruh průměr 178 mm. Tmavá čára odděluje čtvrtiny. Pod šipkou čti vždy celé jedno políčko.",
        "Na konci řádku vrať číslo pod šipkou o 18 míst zpátky. Na běžné mezeře s kolem nehýbej.",
    )
    return p


def hands(folder):
    p = page(3, "NÁVOD", "Píšu e. Kdy bude na papíře k?")
    prose(
        p,
        41,
        "První písmeno slova porovnej s černým písmenem pod šipkou. Jsou stejná? Opiš",
        "podle červené číslice q, qo nebo qok. Prst polož na papír hned vedle šipky.",
        "Při neshodě i kdekoli uvnitř slova najdi u svého písmene zelenou značku. Opiš ji.",
        "Polož prst na papír k tomuhle políčku. V obou případech otáčej kolem, až k prstu",
        "přijede jedenáctka. Pusť a pokračuj dalším písmenem předlohy.",
    )
    sub(p, 77, "Nejdřív začni na 1. Potom znovu nastav 33.")
    records = [
        (r["word"], r["top"], r["letter"], r["mark"], r["place"], r["after"]) for r in rows(folder, "one_strokes")
    ]
    table(
        p,
        84,
        (33, 61, 88, 117, 148, 181),
        ("Slovo", "Nahoře", "Vstup", "Píšu", "U prstu", "Pak"),
        records,
        8.2,
        (1, 5, 7),
    )
    prose(
        p,
        185,
        "Při prvním e z ella stojíš na 1 a vidíš e už pod šipkou. Červená trojka dá qok.",
        "Při e ze stella jsi uprostřed slova. Zelená značka pro e je na 18. Na papír přijde k.",
    )
    block(
        p,
        204,
        "Při čtení otáčej stejným směrem jako při psaní",
        [
            "Dostal jsi qokeey. Jestli je nahoře 33, čti s a vezmi jen q. K prstu dojeď s 11.",
            "Dál najdeš zelené o na 29 a přečteš t. K prstu zase přivez 11. Pokračuj podle",
            "zelených značek k, e, e, y. Zbude ti stella. Na začátku s 1 by vyšlo ella.",
        ],
    )
    prose(
        p,
        249,
        "Zelené aiin čti celé. Samostatné i na kole není. Při čtení běžného začátku hlídej,",
        "jestli by pisatel nemusel místo něj napsat výjimku. Takový rozpor uvidíš na str. 5.",
    )
    footer(
        p,
        "Sloupec U prstu označuje číslo na kole před otočením. Během otáčení zůstává prst na podložce.",
        "Pořadí slov a mezery jsou zadané. Původní pravopis ani jazyk ukázka neurčuje.",
    )
    return p


def across(folder):
    p = page(4, "F66R.54 A .55", "Kde se vezmou oba začátky")
    prose(
        p,
        41,
        "Začni řádek 54 na jedničce. Malá čísla pod slovy udávají polohu po posledním tahu.",
        "I kdybys začal na jiném z 68 políček, po šestém slově už bude nahoře vždy 41.",
    )
    window(p, "f66r", (340, 562, 2180, 694), 14, 54, 182)
    data = rows(folder, "one_lines")
    a = [t for t in data if t["line"] == "54" and t["reading"] == "rf"]
    x = 14
    for r, width in zip(a, (25, 24, 24, 19, 18, 26, 22, 24), strict=True):
        p.rect(x, 72, width - 0.25, 16, LIGHT if int(r["index"]) >= 6 else CREAM)
        p.text(x + width / 2, 76.4, r["word"], 9, INK, MONO, True, "center")
        p.text(x + width / 2, 83.5, r["end"], 10, TEAL, MONO, True, "center")
        x += width
    assert x == 196
    prose(
        p,
        99,
        "Po kodary je nahoře 34. Vrať se o čtvrt kola a ještě o jedno políčko. Pod šipkou",
        "je 16. To je výchozí poloha pro obě verze následujícího řádku.",
    )
    sub(p, 119, "Čísla před slovem a po něm")
    first = [r for r in data if r["line"] == "55" and r["reading"] == "rf"]
    other = [r for r in data if r["line"] == "55" and r["reading"] == "it"]
    table(
        p,
        125,
        (25, 51, 86, 115, 148, 183),
        ("Před", "RemoteFox a ZL", "Po", "Před", "IT", "Po"),
        [(x["start"], x["word"], x["end"], y["start"], y["word"], y["end"]) for x, y in zip(first, other, strict=True)],
        8.6,
        (2, 5),
    )
    prose(
        p,
        195,
        "Při ee přivezeš dvakrát jedenáctku k pozici 44, při ch jednou k pozici 45.",
        "Tím se cesty rozejdou. Po dvou dalších slovech vidíš na jedné cestě e a trojku,",
        "na druhé s a jedničku. Při čtení qokeey už nemusíš vědět, co se stalo předtím.",
    )
    block(
        p,
        220,
        "Co ještě zbývá na řádku",
        [
            "Za dyky je chctho. Zelené značky na kole na tohle slovo nestačí. Obě cesty se",
            "zastaví. Na straně 7 zkusíš jednu písařskou zkratku a dočteš i další řádek.",
        ],
        True,
    )
    footer(
        p,
        "Kolo jsem vybrala bez f66r. Celý řádek 54 a prvních šest slov 55 jsem ověřila v obou směrech.",
        "Zápis choekeey je i ve čtení označeném paper. Přepisy se v této ukázce liší pouze uvnitř druhého slova na řádku 55.",
    )
    return p


def refusal():
    p = page(5, "F111R.13", "Když ruka musí napsat další q")
    prose(
        p,
        41,
        "Zkus přečíst těchto šest slov z jiného listu. Nabízím ti libovolný začátek i možnost",
        "přepsat červené číslice, jak chceš. Zelené značky a návrat na 11 musí zůstat.",
    )
    window(p, "f111r", (306, 815, 1187, 911), 14, 55, 182)
    p.text(105, 83, MISS, 13, INK, MONO, True, "center")
    prose(
        p,
        97,
        "V prvním slově je po qo značka sh. Vzít qok tedy nejde. Zkus kratší tahy.",
        "Čísla v tabulce udávají, co je pod šipkou před dalším slovem.",
    )
    table(
        p,
        111,
        (39, 83, 120, 148, 176),
        ("První tah", "2. lchdy", "3. lshedy", "5. lr", "6. al"),
        [("q", 34, 66, 65, 24), ("qo", 52, 16, "–", "–")],
        9,
    )
    sub(p, 151, "Kratší cesta skončí na třetím slově")
    prose(
        p,
        161,
        "Po qo dojedeš před lshedy na 16. Tam je černé s se zeleným l. První písmeno",
        "slova je právě pod šipkou, a tak musíš napsat výjimku. Rukopis začíná na l.",
    )
    sub(p, 185, "Druhá cesta vydrží do šestého")
    prose(
        p,
        195,
        "Když začneš samotným q, dojedeš před al na 24. Je tam totéž černé písmeno",
        "jako u zeleného a na 41. Opět musí přijít q. Na stránce stojí a.",
    )
    block(
        p,
        215,
        "Proč se to neukázalo při výběru kolečka",
        [
            "Oba přepisy se shodují v těchto šesti slovech. Dál na témže řádku rozdělují slova",
            "různě. Původní zkouška takový řádek celý vynechala. Stačí vrátit jen jeho začátek",
            "a kolo selže. Totéž platí pro krátký úsek na f106v.13.",
        ],
        True,
    )
    footer(
        p,
        "Začátky můžeš nastavit na 2 pro q a na 5 pro qo. Po prvním tahu je nahoře vždy jedenáctka.",
        "Na f106v.13 se po qo zastavíš před al a po q před ykaiin. Příslušné polohy jsou v one_miss.tsv.",
    )
    return p


def sources_test():
    p = page(6, "KONTROLA", "Co umí kolo a co říká předloha")
    prose(
        p,
        41,
        "Nejdřív se podívej na dvě obyčejná slova z řádku 55. Žádné nezačíná na q.",
        "Každá zelená značka musí být pokaždé totéž vstupní písmeno, ať je nahoře cokoli.",
    )
    sub(p, 63, "Dej každé značce pracovní jméno")
    table(
        p,
        70,
        (46, 110, 169),
        ("Slovo", "Značky", "Vzorec"),
        [
            ("ykeeody", "y k e e o d y", "A B C C D E A"),
            ("choekeey", "ch o e k e e y", "F D C B C C A"),
            ("choekchy", "ch o e k ch y", "F D C B F A"),
        ],
        9,
        (1,),
    )
    prose(
        p,
        117,
        "Ve spojeném slovníku 61 knih má první vzorec 11 možností. Druhý má 10,",
        "alternativa z IT má 423. K prvnímu slovu nejde přidat ani jednu možnost tak,",
        "aby v obou slovech zůstalo každé písmeno stejné. Ani kdyby byla daleko od sebe.",
    )
    prose(
        p,
        143,
        "Zkusila jsem i souvislý text bez mezer. Ani jedna dvojice v téhle podobě nikde",
        "nevyšla. Jiný jazyk, jiné dělení nebo zvláštní význam zdvojeného e zůstávají otevřené.",
    )
    sub(p, 165, "Jak snadné je najít kolo")
    prose(
        p,
        175,
        "U 662 přechodů mezi řádky jsem ponechala jen slova, na která stačí našich",
        "17 značek. Každý úsek může začít jinde. Jediná fyzická sestava s jedním návratem",
        "a bez pohybu při mezeře zvládla vybrané úseky i tyto přechody. Má různé tabulky.",
    )
    prose(
        p,
        201,
        "Stejně jsem hledala i po výměně začátků řádků. Na dvojicích řádků jsem našla",
        "řešení i v 56 ze 199 výměn uvnitř téže strany. Na větším výběru 1 131 přechodů",
        "už nevyhoví žádný stálý posun, ani kdybych směla volit délku q při každém tahu.",
    )
    block(
        p,
        225,
        "Co zůstane bez dosazených jmen",
        [
            "Na vytištěném kole umí písař i čtenář zopakovat stejnou cestu. Jiná přípustná",
            "tabulka může délky změnit. Jen 38 z 68 červených číslic je vynucených výběrem.",
        ],
        False,
    )
    footer(
        p,
        "Vzorce označují shody písmen. Knihy mají stejnou abecedu o 17 písmenech. Dvojici ch čtu jako jednu značku.",
        "Výběr a kontroly jsou v lines.md. Rukopis neudává těchto 68 číslic ani konkrétní jména písmen.",
    )
    return p


def benches():
    p = page(7, "F66R.55 A .56", "Jak dopsat chctho")
    window(p, "f66r", (1667, 646, 2176, 735), 14, 40, 82)
    window(p, "f66r", (345, 702, 1103, 774), 102, 44, 94)
    p.text(55, 61, "chctho   rotaiin", 10.3, INK, MONO, True, "center")
    p.text(149, 61, "dsheol   okaiin   sheodaiin", 9.6, INK, MONO, True, "center")
    prose(
        p,
        75,
        "Na kole chybí cth. Písař a čtenář se mohou předem dohodnout, co jím zkrátí.",
        "Zkus ch a za ním t. Hned po obyčejném ch nebo sh se podívej o písmeno dál.",
        "Pokud máš napsat ch a pak t, napiš je přes sebe jako cth. Kolem otoč dvakrát.",
        "Při čtení rozepiš cth zpátky na ch a t. Na mezeře už nic nespojuj.",
    )
    sub(p, 107, "Po dyky je pod šipkou 27")
    prose(
        p,
        117,
        "Vezmi předlohu mmrt. První m dá ch, druhé m a následující r spojíš do cth.",
        "Poslední t dá o. Zkus i jiné dohody. Vpravo jsou čísla pod šipkou.",
    )
    table(
        p,
        134,
        (36, 68, 101, 140, 177),
        ("Za cth", "Vstup", "Po chctho", "Po rotaiin", "Řádek 56"),
        [("ch · t", "mmrt", 39, 63, "45 → 45"), ("t · ch", "mrmt", 39, 63, "45 → 45"), ("t", "mrt", 5, 29, "11 → 11")],
        9,
        (1,),
    )
    prose(
        p,
        181,
        "Změnou pořadí tahů se výsledek pohybu nezmění. Když ch vynecháš, zmizí",
        "přesně půl otáčky. Zelené ch leží na 45 a k prstu vždy přivážíš jedenáctku.",
        "Pro IT začni místo na 27 na dvojce. Po chctho vyjde 14, 14 nebo 48.",
    )
    block(
        p,
        207,
        "Kde skončíš po devatenáctém slově",
        [
            "Na posledním řádku otočíš o −140, −45 a −155 políček. To je pět celých otáček.",
            "Všech 19 slov tak přečteš i napíšeš při všech třech dohodách. Na vytištěné tabulce",
            "funguje každá z nich z libovolného začátku řádku 54, u obou čtení řádku 55.",
        ],
    )
    prose(
        p,
        249,
        "Že se po řádku 56 vrátím na stejnou značku, jsem zjistila až z výsledků.",
        "Vyšel i na 12 z 245 vybraných sestav. Sám o sobě neurčí správnou zkratku.",
    )
    footer(
        p,
        "Jména jsou pořád dosazená. Řádek 56 vyjde jako uclts teo cltuo. Pro češtinu ani italštinu to nedává větu.",
        "Snímky MS 408, závěr f66r.55 a f66r.56. Pokus lze přehrát pomocí one_bench.py.",
    )
    return p


def check45():
    p = page(8, "F45R.3", "Kdy poznáš chybějící půlotáčku")
    window(p, "f45r", (147, 324, 640, 383), 14, 40, 182)
    p.text(105, 71, "qo    chcthy    kchol    daiin    qoaiin", 12.1, INK, MONO, True, "center")
    prose(
        p,
        85,
        "Začni prvním slovem. Pokud vezmeš celé qo najednou, po návratu je nahoře 11.",
        "Na jedenáctce je právě písmeno pro ch. Na začátku dalšího slova bys tedy musel",
        "napsat q. Tady vidíš ch. Zbývá začít samotným q a potom napsat o.",
    )
    sub(p, 115, "Po každém slově se podívej na šipku")
    table(
        p,
        122,
        (31, 60, 88, 116, 146, 178),
        ("Za cth", "qo", "chcthy", "kchol", "daiin", "Další tah"),
        [("ch · t", 61, 66, 2, 10, "q"), ("t · ch", 61, 66, 2, 10, "q"), ("t", 61, 32, 36, 44, "qok")],
        9.5,
        (1, 2),
    )
    prose(
        p,
        172,
        "Nahoře na 10 je jednička. Napiš q, pak o a nakonec aiin. Na 44 je trojka.",
        "Celé qok se do začátku qoaiin nevejde. Na téhle tabulce uspějí dvě delší čtení",
        "ze 37 výchozích poloh. Kratší čtení ze žádné.",
    )
    block(
        p,
        198,
        "Stačilo by přepsat trojku na 44?",
        [
            "Samotná změna číslice by rozbila jeden z původních 5 234 úseků. Pokud mají",
            "všechny původní úseky zůstat čitelné alespoň z jednoho začátku, musíš",
            "změnit nejméně osm číslic. Pak už se dá použít i krátké čtení.",
        ],
        True,
    )
    prose(
        p,
        243,
        "Ve 107 okolích s jedním takovým cth jen tady rozhodl rozdíl o tom, zda vůbec",
        "existuje průchod. Ve většině okolí se šipka k dalšímu q ani nedostane.",
    )
    footer(
        p,
        "Snímek MS 408, prvních pět slov f45r.3. Začínat můžeš na 2 pro q nebo na 5 pro qo.",
        "Osm změn platí pro tuto geometrii a původní zadání před spojováním značek. Příklady jsou v bench_new.tsv.",
    )
    return p


def quartet():
    p = page(9, "KONTROLA ZÁPISU", "Čtyři zápisy pro tři vstupy")
    prose(
        p,
        41,
        "Představ si, že čteš chckhy. Za prostřední ckh zkus k a ch, potom ch a k,",
        "nakonec samotné k. Pokaždé najdeš na stejné straně i celé rozepsané slovo.",
    )
    samples = (
        ("f16v", "k · ch", (1186, 1316, 1375, 1412), (849, 1384, 1064, 1495), "chkchy", "10", "11"),
        ("f76v", "ch · k", (1324, 1678, 1531, 1780), (1710, 2781, 1912, 2868), "chchky", "21", "37"),
        ("f46r", "k", (269, 410, 358, 462), (489, 415, 565, 474), "chky", "8", "8"),
    )
    for j, (leaf, parts, one, two, raw, a, b) in enumerate(samples):
        y = 60 + 39 * j
        p.rect(14, y, 182, 37, CREAM if j != 1 else LIGHT)
        p.text(19, y + 10, leaf, 12, INK, SERIF, True)
        p.text(19, y + 23, parts, 10, TEAL, MONO, True)
        for cx, r, w, n in ((82, one, "chckhy", a), (157, two, raw, b)):
            width = 21 * (r[2] - r[0]) / (r[3] - r[1])
            window(p, leaf, r, cx - width / 2, y + 3, width)
            p.text(cx, y + 30, w + "  ·  ř. " + n, 9.25, INK, MONO, True, "center")
    prose(
        p,
        185,
        "Na f46r je mezi nimi jen shy shdy. V prostřední dvojici by čtenář obě slova",
        "přečetl jako mmea. Písař, který vidí jen mmea a ví, na které je stránce, by pořád",
        "potřeboval vědět, kterou podobu zvolit.",
    )
    block(
        p,
        207,
        "Co kdyby si písař mohl vybrat sám?",
        [
            "Čtenáři by to nevadilo. U obou podob udělá stejné pohyby. Třeba z jedničky",
            "skončí u obou na 37. Pokud má i písař vždycky vědět, co napsat, jedna možnost",
            "je podívat se na polohu kola. Příklad je v sešitě Kam se ztratila otáčka?",
        ],
    )
    prose(
        p,
        247,
        "Ze 16 663 shodných slov vychází chckhy, chkchy, chchky, chky celkem 72, 1, 1 a 7.",
        "U t jsou počty podobné. Pro chcthy, chtchy, chchty, chty vychází 56, 1, 1 a 5.",
    )
    footer(
        p,
        "MS 408. ZL a IT na f16v.10 jinak dělí chy dy. Shodný konec s chckhy proto ukazuji zvlášť, mimo počty dole.",
        "Předpokládám stejné čtení ckh na všech třech stranách a rozlišitelné tvary podle přepisů. Skeny můžeš posoudit sám.",
    )
    return p


def check_bench(folder):
    assert len(rows(folder, "bench_three")) == 408
    assert {
        tuple(a[t] for t in ("order", "before", "after", "finish", "final"))
        for a in rows(folder, "bench_three")
        if a["reading"] == "rf"
    } == {("tch", "27", "39", "63", "45"), ("cht", "27", "39", "63", "45"), ("t", "27", "5", "29", "11")}
    entries = [r for r in rows(folder, "bench_joints") if r["k"] == "0"]
    assert len(entries) == 107 and [r["where"] for r in entries if bool(int(r["one"])) != bool(int(r["two"]))] == [
        "f45r.3.2"
    ]
    assert any(r["where"] == "f45r.3.2" and r["two"] == "37" for r in entries)
    assert sum(r["shift"] == "0" for r in rows(folder, "bench_transfer")) == 12
    assert len(rows(folder, "bench_new")) == 4 and all(r["edits"] == "8" for r in rows(folder, "bench_new"))
    a = rows(folder, "bench_pairs")
    assert [int(r["n_plain"]) for r in a] == [1, 1, 5, 1, 1, 7] and [int(r["n_joined"]) for r in a] == [56] * 3 + [
        72
    ] * 3
    assert all(r["same_side"] == "1" for r in a[3:])
    assert a[4]["after"] == "37" and a[4]["input"] == "mmea"


def check(folder):
    check_bench(folder)
    assert [use(w, p, names=LABELS) for w, p in (("ella", 1), ("stella", 33))] == [("qokeey", 56), ("qokeey", 31)]
    assert not list(starts(MISS))
    assert len(list(starts(SELECTED))) == 68
    assert sum(len(t["commands"].split()) == 1 for t in rows(folder, "gate_pin")) == 38
    assert sum(int(t["physical"]) for t in rows(folder, "gate_one") if int(t["draw"]) and int(t["side"])) == 56
    assert len(rows(folder, "gate_pin_pairs")) == 340
    assert len(rows(folder, "one_lines")) == 28 and len(rows(folder, "one_strokes")) == 10
    assert sum(int(t["passes"]) for t in rows(folder, "gate_joint")) == 245
    assert all(int(r["miss"]) for r in rows(folder, "gate_clean_turns") if r["panel"] == "aligned")
    words = [
        t for t in rows(folder, "gate_plain") if t["sample"] == "ordered" and t["rule"] == "full" and t["step"] == "3"
    ]
    assert len(words) == 124 and not any(int(t["vocab"]) or int(t["stream"] or 0) for t in words)
    assert [(t["left"], t["right"]) for t in words if t["book"] == "pooled"] == [("11", "10"), ("11", "423")]
    assert len(COMMANDS) == 68 and set(COMMANDS) == {"q", "qo", "qok"}


def run(folder):
    check(folder)
    with PdfPages(
        folder / "ella-stella.pdf", metadata={"Title": "Ella, nebo stella?", "CreationDate": None, "ModDate": None}
    ) as pdf:
        for p in (
            start(),
            disc(),
            hands(folder),
            across(folder),
            refusal(),
            sources_test(),
            benches(),
            check45(),
            quartet(),
        ):
            pdf.savefig(p.fig)
        assert pdf.get_pagecount() == SIZE


if __name__ == "__main__":
    run(output(__doc__))
