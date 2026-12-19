"""
A printable disc, a working writer and independent failure tests for the four-slot key.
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
from common import output
from gate_four import RIM
from gate_four import TOP
from gate_four import use
from ad_paper import prose
from gate_four import turn
from gate_four import SIGNS
from audit_paper import DARK
from audit_paper import TEAL
from folio_paper import rows
from gate_four import FITTED
from wolf_paper import table
from audit_paper import CREAM
from gate_four import LENGTHS
from wolf_paper import groups
from gate_four import SELECTED
from folio_paper import heading
from gate_four import BOCCACCIO
from pointer_paper import block
from triple_paper import footer
from triple_paper import window
from matplotlib.backends.backend_pdf import PdfPages

SIZE = 11
SPOKEN = ("dove", "due", "muove", "due", "due", "diis", "un", "m", "verte")
INITIAL = 11
RADIUS = 89


def page(n, section, title):
    return heading("F57V    /    JEDNO KOLO A PRST", n, SIZE, section, title)


def words():
    start = INITIAL
    for i, w in enumerate(FITTED.split()):
        pos = start
        actions = []
        for j, c in enumerate(w):
            z = turn(pos, BOCCACCIO.index(c) + 1, j == 0, BOCCACCIO)
            pos = z.end
            actions.append(z.output)
        assert "".join(actions) == SELECTED.split()[i]
        yield i + 1, start, SPOKEN[i], "·".join(actions), "".join(actions), pos
        start = pos


def first():
    p = page(1, "F88R.27", "Třikrát qokol")
    prose(
        p,
        41,
        "Na čtvrtém a pátém místě stojí dvě různá slova. Zkus pod ně napsat dvakrát stejné",
        "italské due. Na tomhle kole to jde. Před prvním d ukazuje šipka jinam než před druhým.",
    )
    window(p, "f88r", (545, 2672, 2048, 2770), 14, 55, 182)
    p.text(105, 73, SELECTED, 10.15, INK, MONO, True, "center")
    groups(
        p,
        82,
        (("dove", "qokol"), ("due", "chol"), ("muove", "qokol"), ("due", "qokol"), ("due", "chol")),
        (36, 36, 38, 36, 36),
    )
    sub(p, 113, "Jedna šipka na papíře a pod ní otočné kolečko")
    prose(
        p,
        123,
        "Pod šipku dej číslo 11. V každém slově čti vstup po písmenech. Píšu u i za v.",
        "Při prvním písmenu se podívej, jestli je právě pod šipkou. V tom případě rozhodne",
        "červená číslice o délce q. Jinak opiš zelenou značku u daného písmene.",
    )
    table(
        p,
        143,
        (24, 48, 80, 120, 158, 186),
        ("Slovo", "Nahoře", "Předloha", "Po tazích", "Zápis", "Pak"),
        list(words())[:5],
        9,
        (4, 5),
    )
    block(
        p,
        207,
        "Všimni si, co se stalo s d.",
        [
            "Na pozici 11 píšeš za d dvojici qo. Na pozici 28 má totéž d napsat qok.",
            "Po posledním e se kolo zastaví na 68. Tam je jiné písmeno, takže pro d",
            "sáhneš po běžném ch. Právě tím dostaneš qokol a hned za ním chol.",
        ],
    )
    prose(
        p,
        247,
        "Jména písmen jsem zvolila pro ukázku. Všech pět slov takhle za sebou v prohledaných",
        "knihách není. Na straně 4 uvidíš, co doopravdy stojí za muove due u Boccaccia.",
    )
    footer(
        p,
        "Snímek MS 408, f88r.27. Přepisy ZL a IT se shodují na všech devíti slovech.",
        "Strany 2 a 3 stačí ke zkoušce. Čísla a názvy písmen jsem na papírové kolo doplnila.",
    )
    return p


def point(pos, rad):
    ang = math.tau * (pos - 11) / 68
    return 105 + rad * math.sin(ang), 144 - rad * math.cos(ang)


def disc():
    p = page(2, "VYSTŘIHNI", "Čtyři kopie abecedy")
    prose(
        p,
        40,
        "Vystřihni kruh po vnější čáře. Na jiný list nakresli šipku, která míří dolů na jeho okraj.",
        "Střed kolečka přichyť k listu tak, aby ses mohl prstem opřít o papír těsně za obvodem.",
    )
    for radius, fill in ((RADIUS, "white"), (86, CREAM), (79, PALE), (72, "white"), (63, LIGHT), (46, "white")):
        p.circle(105, 144, radius, fill, INK if radius == RADIUS else GRAY, 0.76 if radius == RADIUS else 0.32)
    for pos in range(1, 69):
        theta = -(pos - 11) * 360 / 68
        special = pos in (11, 45)
        slot = (pos - 1) % 17
        p.bar(*point(pos - 0.5, 46), *point(pos - 0.5, 89), TEAL if not slot else "#b1bfbc", 1.3 if not slot else 0.29)
        p.bar(*point(pos, 86.2), *point(pos, 88.9), RUST if special else DARK, 2.4 if special else 0.58)
        p.text(*point(pos, 82.5), pos, 8.35, RUST if special else INK, MONO, special, "center", theta)
        p.text(*point(pos, 75.5), len(TOP[pos - 1]), 10, RUST, MONO, True, "center", theta)
        p.text(*point(pos, 67.5), BOCCACCIO[slot], 11.5, INK, MONO, True, "center", theta)
        if pos == RIM[slot]:
            p.text(*point(pos, 54.5), SIGNS[slot], 10.7, TEAL, MONO, True, "center", theta + 90)
        if special:
            p.text(*point(pos, 40.5), pos, 17, RUST, MONO, True, "center", theta)
    p.text(105, 119, "K PRSTU", 8.6, GRAY, bold=True, align="center")
    p.text(105, 126, "11    první běžný tah", 10.2, INK, SERIF, True, "center")
    p.text(105, 133, "45    všechny ostatní", 10.2, INK, SERIF, True, "center")
    p.cross(105, 144)
    p.text(105, 156, "1  q       2  qo       3  qok", 10, RUST, MONO, True, "center")
    p.text(105, 164, "f88r.27    /    začni na 11", 9.15, TEAL, MONO, True, "center")
    p.text(105, 173, "dove   due   muove   due   due", 9.8, INK, SERIF, True, "center")
    prose(
        p,
        244,
        "Čti od vnějšího okraje. Číslo polohy, délka výjimky, písmeno a zelená běžná značka.",
        "Černé písmeno je čtyřikrát. Jen jedna kopie má zelený popisek. Sem patří prst při",
        "běžném tahu. Čísla 11 a 45 jsou proti sobě. Tmavá čára odděluje čtvrtiny.",
    )
    footer(
        p,
        "Tisk A4. Průměr při 100 % je 178 mm. Pro pokus stačí udržet střed na jednom místě.",
        "Všechny kroky jde udělat i podle čísel na straně 6. Při čtení nech viditelné mezery mezi slovy.",
    )
    return p


def hands():
    p = page(3, "NÁVOD", "Jak napsat a přečíst due")
    block(
        p,
        39,
        "1   Na začátku slova zkontroluj šipku.",
        [
            "Pokud vidíš svoje první písmeno přímo pod ní, opiš podle červeného čísla q, qo",
            "nebo qok. Přivez 45 pod šipku. Tím jsi první písmeno vyřídil. Dál pokračuj bodem 2.",
        ],
        True,
    )
    block(
        p,
        67,
        "2   Pro běžný tah najdi kopii svého písmene se zelenou značkou.",
        [
            "Opiš ji. Přidrž prst vedle ní na podložce. Přivez k prstu 11, pokud jde o první",
            "písmeno slova. Uvnitř slova vždy přivez 45. Zvedni prst. V mezeře s kolem nehýbej.",
        ],
    )
    sub(p, 104, "Zkus dvě due ze čtvrtého a pátého místa")
    records = []
    pos = 28
    for j in (4, 5):
        for k, c in enumerate("due"):
            step = turn(pos, BOCCACCIO.index(c) + 1, k == 0, BOCCACCIO)
            records.append(
                (
                    j,
                    pos,
                    c,
                    step.output,
                    "šipka" if step.output == "qok" else (RIM[BOCCACCIO.index(c)]),
                    step.home,
                    step.end,
                )
            )
            pos = step.end
    assert pos == 57
    table(
        p,
        113,
        (25, 50, 78, 105, 131, 160, 185),
        ("Slovo", "Nahoře", "Vstup", "Píšu", "U prstu", "Přivezu", "Pak"),
        records,
        8.5,
        (1, 4),
    )
    prose(
        p,
        183,
        "Poprvé je na 28 písmeno d. Podruhé je na 68 písmeno r. Hledej proto d se zeleným ch",
        "na pozici 45. Prst dej vedle 45 a přivez k němu 11. Nahoře ti vyjde 34.",
    )
    sub(p, 203, "Teď zakryj vstup a zkus qokol chol")
    prose(
        p,
        213,
        "Na 28 vidíš červenou trojku. Z prvního slova si vezmi celé qok a přečti d přímo",
        "pod šipkou. Zelené o a l ti vrátí u a e. Pak čti ch, o, l. Pohybuj kolem pořád stejně.",
        "Na začátku musíš odmítnout běžnou značku pro písmeno, které je nahoře.",
    )
    prose(
        p,
        238,
        "Uvnitř slova už žádné q přijít nesmí. Z běžných značek má jedině aiin na začátku",
        "jinou celou značku, totiž a. Samotné i v nabídce chybí, takže v aiin vezmi vždy celek.",
    )
    footer(
        p,
        "Na pozici 11 je d bez zelené značky. Na pozici 45 je d se zeleným ch. Pozor na jejich různé úlohy.",
        "Vstupní abeceda je dohodnutá. K přečtení potřebuješ znát první polohu a hranice slov.",
    )
    return p


def book():
    p = page(4, "KONTROLA PŘEDLOHY", "Co následuje po muove due")
    prose(
        p,
        41,
        "Ve výkladu k Dantovu Peklu má Boccaccio vedle sebe přesně ta dvě slova, která se",
        "na kole promění v qokol qokol. Přidala jsem jim sousedy podle téhož klíče.",
    )
    table(
        p,
        55,
        (24, 48, 80, 120, 158, 186),
        ("Slovo", "Nahoře", "Předloha", "Po tazích", "Zápis", "Pak"),
        list(words()),
        8.5,
        (3, 4, 5),
    )
    p.text(14, 150, "Boccaccio", 9.6, GRAY, bold=True)
    p.text(55, 150, "… si   muove   due   volte   di levante …", 11, INK, SERIF, True)
    p.text(14, 160, "Od čísla 18", 9.6, GRAY, bold=True)
    p.text(55, 160, "       qokol   qokol   oktal", 10.9, RUST, MONO, True)
    p.text(14, 170, "Na f88r.27", 9.6, GRAY, bold=True)
    p.text(55, 170, "       qokol   qokol   chol", 10.9, TEAL, MONO, True)
    block(
        p,
        182,
        "U třetího slova je konec.",
        [
            "Za prvním due potřebuje kolo druhé due. Ve zdroji je volte. I při jiných jménech",
            "písmen musí obě místa zabrat stejné tři vstupy. Volte zabere pět.",
        ],
        True,
    )
    prose(
        p,
        219,
        "Když dovolím hledat slova kdekoli v knize, můžu v devíti z 61 knih sestavit všech",
        "devět pozic téhož řádku. Každé takové čtení používá jednu abecedu. Mezi 175 různými",
        "řádky dovolí nejlepší shoda jen jedno z osmi skutečných sousedství.",
        "Při promíchání písmen se zachováním délek slov takový slovník poskytne 52 knih.",
        "Ani jedna skutečná kniha neobsahuje všech prvních pět slov po sobě.",
    )
    footer(
        p,
        "Zdrojový soubor italian_boccaccio_comento_inferno, začátek muove na indexu 240 432 od nuly.",
        "Podoby diis, un, m, verte jsem k ukázce vybrala zvlášť. Zápis nerozlišuje u a v.",
    )
    return p


def three():
    p = page(5, "PROČ ROZLIŠOVAT KOPIE", "Spor u znaku 172")
    prose(
        p,
        40,
        "Nech stejné zelené značky. Na každé ze 17 míst dej stejný červený pokyn ve všech",
        "čtyřech kopiích. Sleduj polohu jen v jedné čtvrtině. Z 18 je zase 1, z 34 zase 17.",
        "Na f57v je na prvním místě o a na sedmnáctém zvláštní znak s číslem 172.",
    )
    t = [
        (
            60,
            "f114v",
            (1300, 337, 2240, 440),
            "qotchd dol   /   qotchedy choty",
            "Za qotchd vezmi qo, jinak si vynutíš další q už před dol. Dojdeš na 1.",
            "Tam musí být samotné q. Při qo bys potřeboval q před choty.",
        ),
        (
            120,
            "f77v",
            (1100, 1327, 2215, 1442),
            "qeedeey olchey lchey   /   qedy",
            "Na začátku qeedeey připadá v úvahu jen q. Po lchey přijdeš na 17.",
            "Tady také musí být samotné q, protože další slovo začíná qe.",
        ),
        (
            180,
            "f79r",
            (1054, 1088, 1855, 1190),
            "qotal   /   qol cheey chey",
            "Začátek qotal lze vzít jako q nebo qo. Vyjde ti 17 nebo 1.",
            "Na obou místech už máš q. Jenže v qol musíš vzít qo, jinak nedojdeš přes chey.",
        ),
    ]
    for i, (y, f, rect, marks, first, second) in enumerate(t):
        p.text(14, y, ("f114v.3", "f77v.14", "f79r.14")[i], 9.5, RUST if i == 2 else TEAL, MONO, True)
        p.text(50, y, marks, 10, INK, MONO, True)
        window(p, f, rect, 14, y + 5, 162 if i == 2 else 182)
        prose(p, y + 34, first, second)
        if i < 2:
            p.bar(14, y + 48, 196, y + 48)
    prose(
        p,
        237,
        "U 172 můžeš zkusit pokaždé zvolit délku sám. Pro sousední dvojice příkazů tahle",
        "úleva stačí. Všech pět možných zbytků tabulky pak narazí právě na f88r.27.",
        "Tam se musí podařit tři rozhodnutí za sebou, bez přestavení mezi nimi.",
    )
    footer(
        p,
        "Pracuji s umístěním zelených značek z tohoto kola. Návrat je vždy na 11 po zmenšení čísla na 1 až 17.",
        "Toto je jediná rozporná trojice z 234 odlišných podmínek. Každá dvojice sama řešení má.",
    )
    return p


def copies():
    p = page(6, "UMÍSTĚNÍ A POKYNY", "Kolik míst musí znát čtvrtinu")
    prose(
        p,
        40,
        "Základem je 17 různých značek z vnitřních okruhů f57v. V prvním výběru prošlo",
        "jediné ze 751 rozmístění při společném návratu na jedno ze 17 míst. U každého q",
        "jsem zatím dovolila číst libovolně dlouhý začátek z q, qo, qok, qokar.",
    )
    p.text(14, 61, "Čísla na vystřihovánce. Zelená značka patří jen na uvedenou pozici.", 9.3, TEAL, bold=True)
    x0 = 46
    p.rect(14, 67, 182, 7.8, DARK)
    for i in range(17):
        x = x0 + (i + 0.5) * 8.8
        if i + 1 in (11, 15, 16, 17):
            p.rect(x - 4.4, 74.8, 8.8, 48, PALE)
        p.text(x, 70.9, i + 1, 8.5, "white", MONO, True, "center")
        for j, t in enumerate((BOCCACCIO[i], SIGNS[i], RIM[i], *(line[i] for line in LENGTHS))):
            color = TEAL if j in (1, 2) else RUST if j > 2 else INK
            p.text(x, 78.4 + j * 6.8, t, 8.05 if j == 1 else 9.1, color, MONO, j in (0, 1), "center")
    for j, k in enumerate(("Místo", "Písmeno", "Značka", "Pozice", "I", "II", "III", "IV")):
        p.text(16, 70.9 if j == 0 else 78.4 + (j - 1) * 6.8, k, 8.65, "white" if not j else INK, bold=True)
    p.bar(14, 95.3, 196, 95.3)
    p.bar(14, 123, 196, 123)
    prose(
        p,
        132,
        "Při běžném tahu dej novou polohu rovnou staré plus číslo návratu minus pozice",
        "zelené značky. Počítej dokola od 1 do 68. Při q dej nahoru rovnou 45.",
    )
    sub(p, 150, "Kde může být pokaždé jiná délka")
    table(
        p,
        158,
        (39, 83, 128, 175),
        ("Počet míst", "Výběrů", "Volná délka", "Na kole"),
        [(1, 17, 0, 0), (2, 136, 0, 0), (3, 680, 13, 0), (4, "2 380", 179, 1)],
        8,
        (4,),
    )
    prose(
        p,
        208,
        "Ve třetím sloupci dovolím na vybraných místech cokoli při každé návštěvě. Ve čtvrtém",
        "musí červená číslice na každé fyzické kopii vydržet od začátku až do konce.",
        "Po sjednocení otočení o celé čtvrtiny zůstane jediná čtveřice 11, 15, 16, 17.",
        "Existuje osm tabulek. Liší se jen na pozicích 32 a 34. Ani rozlišení obou polovin",
        "podle f a p u všech sedmnácti míst současně na řešení nestačí.",
    )
    prose(
        p,
        244,
        "Počítala jsem jen fyzické varianty prvního rozmístění. Číslice pro délku q jsou",
        "získané ze zkoumaného textu. Na stránce rukopisu takhle vypsané nejsou.",
    )
    footer(
        p,
        "Základ tvoří 3 494 úseků od q v 2 439 řetězech, včetně 1 055 navazujících dvojic. Každý řetěz má volný start.",
        "Dvě kontroly dávají stejnou čtveřici. U jedné jsem sledovala průchod, u druhé všechny možnosti jeho přerušení.",
    )
    return p


def failures():
    p = page(7, "SLOVO NAVÍC", "Kde se kolečko zastaví")
    prose(
        p,
        40,
        "U všech osmi tabulek se podaří zapsat původních 2 439 řetězů. U každého z nich",
        "zbývá několik možných začátků. Stačí doplnit vynechaný konec z prvního řádku f108v.",
    )
    window(p, "f108v", (753, 181, 2015, 311), 14, 53, 182)
    p.text(105, 79, "qokeedar  otedy  qokeedy  lky  ltal  aiin  oteo", 10.4, INK, MONO, True, "center")
    table(
        p,
        88,
        (39, 82, 121, 165),
        ("První tah", "Před ltal", "Před oteo", "První spor"),
        [("q", 39, 63, "o   →   q"), ("qo", 38, "–", "l   →   qo"), ("qok", 39, 63, "o   →   q")],
        8,
        (1, 3),
    )
    prose(
        p,
        129,
        "Původní zkouška končila u aiin. Na 63 je nahoře u, tedy písmeno se značkou o.",
        "Při prvním písmenu slova teď povinně přijde q. Na stránce je ale oteo.",
    )
    sub(p, 151, "Na f95v1.6 selže i libovolná volba délky")
    window(p, "f95v", (247, 401, 1315, 483), 14, 160, 182)
    p.text(105, 182, "qokshy dchdy shedy dkshey chefar otchdy ol shedar chdam", 9.8, INK, MONO, True, "center")
    prose(
        p,
        194,
        "Začni libovolně. Pořiď si i jinou tabulku červených číslic. První tah může být",
        "jen q, qo nebo qok. Problém nastane vždy před běžným začátkem slova.",
    )
    table(
        p,
        208,
        (39, 83, 121, 163),
        ("První tah", "Které slovo", "Potřebuji", "Povinně"),
        [("q", "9   chdam", "ch", "výjimka"), ("qo", "7   ol", "o", "výjimka"), ("qok", "2   dchdy", "d", "výjimka")],
        8,
    )
    prose(
        p,
        249,
        "Tyto dvě ukázky vymezují platnost klíče. První spor platí pro osm tabulek. Druhý",
        "už plyne ze samotného rozmístění a návratu, i kdybych směla číst každé q jinak.",
    )
    footer(
        p,
        "K původním úsekům jsem vrátila celá slova včetně f, x a v. Z 2 539 takových řetězů dva selžou.",
        "Stejná dvojice selže i s běžnými slovy před prvním q. Podklady najdeš v gate.md a gate_four_check.py.",
    )
    return p


def seventh():
    p = page(8, "F88R.27   /   SEDMÉ SLOVO", "Stačí jediná mezera před o")
    prose(
        p,
        40,
        "Čti od čtvrtého slova. Zpočátku nemusíš znát předlohu, číslice na obvodu ani polohu",
        "kola před qokol. Ponecháme jen zelené značky, povinnou výjimku a návraty ze strany 6.",
    )
    window(p, "f88r", (1075, 2676, 1657, 2781), 14, 54, 182)
    for x, word in zip((40, 90, 139, 182), ("qokol", "chol", "cheey", "or"), strict=True):
        p.text(x, 93, word, 13.2, INK, MONO, True, "center")
    prose(
        p,
        105,
        "Počítej jen do sedmnácti jako na straně 5. Jedenáctka je začátek po každém q, qo",
        "nebo qok. Přidej zbytek slova a podívej se, kde budeš před následujícím ch.",
    )
    table(
        p,
        121,
        (42, 82, 117, 146, 178),
        ("Čtvrté slovo", "Před chol", "Před cheey", "Před or", "Kde končí"),
        [("q·o·k·o·l", 11, "–", "–", "chol"), ("qo·k·o·l", 12, 1, 12, "or"), ("qok·o·l", 17, 6, 17, "projde")],
        9,
        (3,),
    )
    sub(p, 172, "Proč se poloha před chol a před or shoduje")
    prose(
        p,
        182,
        "Pro ch zůstaneš stát na místě, o tě vrátí o jedno, l tě pošle o sedm dopředu.",
        "Slovo chol tak udělá šest kroků. Při cheey uděláš nulu, jeden, jeden a devět.",
        "Dohromady je to přesně sedmnáct. Za oběma slovy jsi ve stejném políčku.",
    )
    block(
        p,
        207,
        "Na 11 by ses musel zastavit už před ch. Na 12 až před o.",
        [
            "Na 11 je zelené ch, na 12 zelené o. Při shodě na začátku slova bys musel napsat q.",
            "Rukopis tam má právě ch a o. Z těch tří dělení proto přežije jen qok·o·l.",
        ],
        True,
    )
    prose(
        p,
        247,
        "Záleží na začátku slova, nikoli na délce or. Stačilo by samotné o. Připočítat k předchozímu",
        "slovu celé or by výsledek změnilo. Oba přepisy tu mezeru mají a na snímku je dobře vidět.",
    )
    footer(
        p,
        "MS 408, f88r.27, slova 4 až 7. Při výpočtu do 17 mají obě návratové značky 11 a 45 stejný účinek.",
        "Samo dělení qok·o·l ještě neurčuje vstupní písmeno. To závisí na poloze po třetím slově. Zkouška pokračuje na straně 9.",
    )
    return p


def omission():
    p = page(9, "VYNECHANÝ ŘÁDEK", "Změň jedinou číslici na kole")
    prose(
        p,
        40,
        "Na vystřihovánce přepiš u pozice 28 červenou trojku na dvojku. Začni opět na 11.",
        "Čtvrté slovo teď rozdělíš jako první. Zkus číst dál. Čísla udávají polohu po slově.",
    )
    table(
        p,
        58,
        (34, 75, 105, 143, 175),
        ("Slovo", "S trojkou", "Poloha", "S dvojkou", "Poloha"),
        [
            ("qokol", "dove", 29, "dove", 29),
            ("chol", "due", 18, "due", 18),
            ("qokol", "muove", 28, "muove", 28),
            ("qokol", "due", 68, "dove", 29),
            ("chol", "due", 57, "due", 18),
            ("cheey", "diis", 34, "diis", 63),
            ("or", "un", 65, "spor", "–"),
        ],
        8.3,
        (4, 7),
    )
    prose(
        p,
        135,
        "Na 63 je u. Písař by za ně musel na začátku slova napsat q. S dvojkou už nepomůže",
        "ani zvolit libovolně jiné počáteční číslo. Přitom na ostatních úsecích obě verze fungují.",
    )
    sub(p, 154, "Co určuje zbytek rukopisu")
    prose(
        p,
        164,
        "Vynechala jsem celý řádek f88r.27 a zopakovala hledání na 2 438 zbývajících řetězech.",
        "Stále je potřeba rozlišit čtvrtiny aspoň na čtyřech místech. Vyjde 705 nejúspornějších",
        "tabulek ve třinácti variantách rozmístění, návratů a výběru těchto čtyř míst.",
    )
    table(
        p,
        185,
        (63, 122, 168),
        ("Z vynechaného řádku", "Přečte", "Slova 2, 4, 5 stejná"),
        [
            ("Prvních šest slov", 509, 8),
            ("Přidám o po mezeře", 8, 8),
            ("Všech devět slov", 8, 8),
            ("Spojím cheeyor", 509, 8),
        ],
        7.8,
        (2,),
    )
    prose(
        p,
        235,
        "Teprve při požadavku přečíst tento řádek včetně mezery vyjde pro všech osm tabulek",
        "na místech 2, 4 a 5 stejné slovo. Políčka 11, 12, 4 mají v mém příkladu jména d, u, e.",
        "Řádek jsem už před zkouškou znala. Zlomek 8 ze 705 proto neudává pravděpodobnost.",
    )
    footer(
        p,
        "Při přesném rozmístění z vystřihovánky zůstane bez řádku 16 tabulek. Osm má na pozici 28 číslo 2 a osm číslo 3.",
        "Viz gate_seven.py. S volnou číslicí na každé pozici lze opravit f108v.1. Na f95v1.6 rozpor trvá.",
    )
    return p


def same_start():
    p = page(10, "ZAČÁTEK ŘÁDKU", "Proč první daiin nestačí")
    prose(
        p,
        40,
        "Začni oba řádky na stejném čísle a zkus dojít k prvnímu q. První slovo v obou případech",
        "čteš jako d·aiin. Je to stejná dvojice vstupních písmen na místech 17 a 1.",
    )
    window(p, "f76v", (902, 2714, 1975, 2814), 14, 53, 182)
    p.text(105, 76, "f76v.36    daiin cheol teey lshety okeey qeedy", 10.2, INK, MONO, True, "center")
    window(p, "f113r", (228, 2361, 1435, 2457), 14, 83, 182)
    p.text(105, 104, "f113r.38    daiin sheor qoteey daiin okchedy sheos aiin", 9.7, INK, MONO, True, "center")
    sub(p, 119, "Kolik míst se posune číslo pod šipkou")
    table(
        p,
        125,
        (31, 57, 98, 149, 183),
        ("Řádek", "daiin", "Další slova", "Jejich posun", "Celkem"),
        [("f76v.36", "+4", "cheol teey lshety okeey", "−10−27−7+5", "−35"), ("f113r.38", "+4", "sheor", "−39", "−35")],
        8.3,
    )
    prose(
        p,
        160,
        "Čtyři slova v prvním řádku udělají celkem −39. Úplně stejně jako samotné sheor.",
        "I s daiin je to v obou řádcích −35 míst. Před prvním q tedy čteš stejnou červenou číslici.",
    )
    block(
        p,
        179,
        "Na jednom místě by musela být jednička i dvojka",
        [
            "Do qeedy se vejde jen samotné q. Kdybys tak začal i qoteey, dojedeš přes o, t, e, e, y",
            "na 51. Tam máš zelené d. Na začátku dalšího daiin ho musíš nahradit výjimkou.",
            "Proto musíš číst qo·t·e·e·y. Pak dojedeš na 52 a obyčejné d lze napsat.",
        ],
        True,
    )
    prose(
        p,
        220,
        "Na vystřihovánce lze první řádek začít na 20 místech a druhý na 29. Žádné nemají",
        "společné. Zkus spojit qoteeydaiin. Písmeno d už uvnitř slova nemá výjimku a rázem",
        "funguje pro oba řádky všech 20 původních začátků prvního řádku.",
    )
    prose(
        p,
        246,
        "Písař si na tomto kole nemůže vybírat start jen podle prvního vstupního slova.",
        "Kdyby si přenesl polohu odjinud, měl zvláštní značku či četl dál, mohl by začít různě.",
    )
    footer(
        p,
        "Oba úryvky souhlasí v ZL a IT. Na f113r výpočet používá jen první čtyři slova. Posuny počítám po všech 68 místech.",
        "Platí pro konkrétní zelené značky a návraty ze strany 2. Změnu mezery jsem zkusila jen jako kontrolu.",
    )
    return p


def caution():
    p = page(11, "KONTROLA", "Kolik toho určil samotný řádek")
    prose(
        p,
        41,
        "Na straně 8 šlo odvodit délku tahu i bez červených číslic. Ke čtení konkrétního písmene",
        "už potřebuješ vědět, co je nahoře. Tady se výsledek mění s tím, co smí tabulka umět.",
    )
    sub(p, 64, "Tři slova z f88r.27 a čísla vstupních písmen")
    table(
        p,
        71,
        (41, 86, 130, 173),
        ("Kolo", "2. chol", "4. qokol", "5. chol"),
        [
            ("A", "11 12 4", "11 12 4", "11 12 4"),
            ("B", "11 12 4", "11 12 4", "11 12 4"),
            ("C", "11 12 4", "12 12 4", "11 12 4"),
        ],
        9,
        (3,),
    )
    prose(
        p,
        117,
        "A je vystřihovánka. U čtyř písmen smí různé kopie nést různou číslici. Když vrátím",
        "celá slova na oříznutých okrajích původního výběru, potřebuji už pět takových míst.",
        "Na větší výběr pasují B i C. Obě přečtou na čtvrtém místě qok·o·l. U C se před qok",
        "zastaví kolo o písmeno dál. Rovnost druhého a čtvrtého slova tím padá.",
    )
    sub(p, 151, "Když mezi sebou zaměním úseky textu")
    prose(
        p,
        161,
        "Rozstříhám řetězy před každým dalším q. Úseky mezi řezy nechám celé. Zaměním je",
        "tam, kde se shoduje počet slov, možné délky prvního tahu i místo na začátku, uvnitř",
        "či na konci řetězu. Při každém losování znovu hledám kolo se čtyřmi dělenými místy.",
    )
    table(
        p,
        182,
        (61, 124, 170),
        ("Které úseky smím vyměnit", "Losování", "Bez chyby"),
        [("Napříč stranami", 199, 81), ("Pouze na téže straně", 199, 93)],
        9,
    )
    block(
        p,
        221,
        "Co zkusit s tužkou",
        [
            "Polož kolo na 28. Napiš due dvakrát. Jestli ti vyšlo qokol chol, umíš zacházet s tímto",
            "klíčem. I perfektní shoda na vybraných úsecích ovšem vychází často také po výměně.",
            "K přečtení rukopisu bych potřebovala klíč fungující i za jejich okrajem.",
        ],
        False,
    )
    footer(
        p,
        "Původní výběr má 2 439 řetězů, rozšířený 2 524. Každý smí začít v jiné poloze. Nejde o celé souvislé stránky.",
        "Srovnání najdeš v gate_holdout.md. Příklad písaře a obě volby počátečního slova v gate_four.py a gate_start.py.",
    )
    return p


def check(folder):
    assert [int(r["possible"]) for r in rows(folder, "gate_start")[:2]] == [20, 29]
    assert [
        sum(int(r["feasible"]) for r in rows(folder, "gate_refit_" + tag + "_1_199")) for tag in ("across", "same_side")
    ] == [81, 93]
    assert {r["slots4"] for r in rows(folder, "gate_extra") if r["ok"] == "1" and r["panel"] == "closed"} == {
        "11 12 4",
        "12 12 4",
    }
    assert [int(r["cards"]) for r in rows(folder, "gate_seven")] == [705, 705, 705, 705, 509, 509, 8, 8, 8]
    assert [int(r["cards"]) for r in rows(folder, "gate_joins")] == [8, 8, 509, 8]
    assert [int(r["next"]) for r in rows(folder, "gate_28")] == [
        29,
        18,
        28,
        29,
        18,
        63,
        29,
        18,
        28,
        68,
        57,
        34,
        65,
        7,
        18,
    ]
    assert len(rows(folder, "gate_leave_keys")) == 13
    assert sum(int(r["passes"]) for r in rows(folder, "gate_closed") if r["panel"] == "closed") == 86

    assert use(FITTED, 11, names=BOCCACCIO) == (SELECTED, 18)
    assert use("muoue due uolte", 18, names=BOCCACCIO) == ("qokol qokol oktal", 18)
    assert len(rows(folder, "gate_nine")) == 175 and max(int(r["neighbours"]) for r in rows(folder, "gate_nine")) == 1
    assert [r["tables"] for r in rows(folder, "gate_cut_check")] == ["8"]
    assert sum(int(r["resolved"]) for r in rows(folder, "gate_min_4")) == 1
    assert [sum(int(r["whole"]) for r in rows(folder, "gate_few") if r["n"] == str(n)) for n in range(1, 5)] == [
        0,
        0,
        13,
        179,
    ]
    assert all(r["total"] == r["pass"] == "2439" for r in rows(folder, "gate_four_panels") if r["panel"] == "earlier")
    assert {r["line"] for r in rows(folder, "gate_four_reject")} == {"f108v.1", "f95v1.6"}
    assert tuple(i + 1 for i, c in enumerate(zip(*LENGTHS, strict=True)) if len(set(c)) > 1) == (11, 15, 16, 17)
    assert tuple(int(s) for s in "".join(LENGTHS)) == tuple(map(len, TOP))
    assert tuple(w.replace("v", "u") for w in SPOKEN) == tuple(FITTED.split())
    assert len(set(RIM)) == 17
    for i, p in enumerate(RIM):
        assert (p - 1) % 17 == i
    assert all(
        math.isclose(point(i, RADIUS)[k] + point(i + 34, RADIUS)[k], v)
        for i in range(1, 35)
        for k, v in enumerate((210, 288))
    )


def run(folder):
    check(folder)
    with PdfPages(
        folder / "trikrat-qokol.pdf", metadata={"Title": "Třikrát qokol", "CreationDate": None, "ModDate": None}
    ) as pdf:
        for builder in (first, disc, hands, book, three, copies, failures, seventh, omission, same_start, caution):
            pdf.savefig(builder().fig)
        assert pdf.get_pagecount() == SIZE


if __name__ == "__main__":
    run(output(__doc__))
