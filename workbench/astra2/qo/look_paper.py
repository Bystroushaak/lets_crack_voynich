"""
Two-letter writer at the 17.5 degree table. An adversarial reader, an exact bound, and two manuscript joins.
"""

from paper import INK
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import LIGHT
from ad_paper import sub
from common import folio
from common import output
from look_two import read
from ad_paper import prose
from look_check import old
from look_two import NAMES
from look_two import TABLE
from look_two import pieces
from audit_paper import DARK
from audit_paper import TEAL
from folio_paper import rows
from look_two import convert
from wolf_paper import table
from audit_paper import CREAM
from folio_paper import heading
from pointer_paper import block
from triple_paper import footer
from triple_paper import window
from aqua import convert as water
from matplotlib.backends.backend_pdf import PdfPages

SIZE = 6
LEFT = (1, 10, 9, 6, 3)
RIGHT = (1, 12, 16, 11, 12)


def page(n, section, title):
    return heading("F57V   /   KDY SE ROZHODNE O Q", n, SIZE, section, title)


def band(p, y, word):
    slots = tuple(NAMES.index(c) + 1 for c in word)
    marks = pieces(slots)
    for i, (c, x, m) in enumerate(zip(word, slots, marks, strict=True)):
        start = 14 + i * 30
        p.rect(start, y, 29.3, 25, (PALE, LIGHT, LIGHT, CREAM)[i])
        for r, (v, size, color) in enumerate(
            ((f"{(3,2,1,4)[i]} / {x}", 8.3, GRAY), (c, 11.1, INK), (m, 12.0, RUST if not i else TEAL))
        ):
            p.text(start + 14.65, y + 5 + 7.5 * r, v, size, color, MONO, True, "center")
    p.rect(134, y, 62, 25, DARK)
    p.text(165, y + 8.5, word, 11.3, "white", MONO, True, "center")
    p.text(165, y + 17, "".join(marks), 11.3, "white", MONO, True, "center")


def first():
    p = page(1, "PÍSAŘ", "Dare a dire na čtyři tahy")
    prose(
        p,
        41,
        "Představ si, že máš před sebou dare dire. Na prvním d zvedneš oči o dvě písmena",
        "dál. Uvidíš ar nebo ir. Teď už víš, zda máš napsat qo nebo rovnou qok.",
    )
    band(p, 57, "dare")
    band(p, 84, "dire")
    p.text(14, 116, "V každém políčku je nahoře šipka a místo v abecedě, uprostřed předloha, dole opis.", 8.9, GRAY)
    sub(p, 130, "Co si musíš pamatovat")
    prose(
        p,
        140,
        "Jedeš pořád 3, 2, 1, 4, 3 a dál. Za každé písmeno předlohy uděláš právě jeden tah.",
        "Mezeru přepiš, šipku nech být. V každém tahu opisuj z tabulky na další straně.",
        "Pouze na šipce 3 u prvního políčka se podívej po následujících písmenech.",
    )
    block(
        p,
        163,
        "Malá poznámka na okraj při tomto pojmenování písmen",
        [
            "Před ar napiš qo. Před ir napiš qok. Také před posledním t ve slově napiš qok.",
            "Ve všech ostatních případech na tomto místě napiš q. Přes mezeru se nedívej.",
        ],
    )
    sub(p, 203, "Kam se poděl rozdíl mezi a a i")
    prose(
        p,
        213,
        "Pro a na šipce 2 opíšeš ka, pro i opíšeš ai. Jednou je k součástí tohoto druhého",
        "tahu, podruhé ho vezmeš hned v prvním. Obě slova opouštíš se šipkou 3.",
        "Pro aire od šipky 3 vyjde daiin. U ire od šipky 2 vyjde aiin.",
    )
    prose(
        p,
        239,
        "Všechna čtyři slova má Ceccova Acerba. Podle toho jsem políčka pojmenovala.",
        "Tohle je ukázka zápisu s předlohou. Z úryvku se zatím italská věta přečíst nedá.",
    )
    footer(
        p,
        "Tabulku našla druhá Astra v I586. Doplnila jsem pravidlo pro písaře, jména políček a zkoušky na dalších stranách.",
        "V projektovém textu Acerba jsou oddělené počty pro dare, dire, aire, ire postupně 6, 4, 44, 3.",
    )
    return p


def reader_table():
    p = page(2, "ČTENÁŘ", "Jak dlouhý je první tah")
    prose(
        p,
        41,
        "Začni na dohodnuté šipce. Najdi ve sloupci opis, který odpovídá začátku textu.",
        "Vlevo přečti písmeno, přeskoč jeho opis a přejdi k další šipce. Výjimka je oranžová.",
    )
    xs = (25, 45, 71, 107, 142, 178)
    p.rect(14, 55, 182, 8, DARK)
    for x, s in zip(xs, ("Místo", "Vstup", "1", "2", "3", "4")):
        p.text(x, 59, s, 8.7, "white", bold=True, align="center")
    for j, c in enumerate(NAMES):
        y = 63 + 7.65 * j
        if not j % 2:
            p.rect(14, y, 182, 7.65, CREAM)
        for k, t in enumerate((str(j + 1), c, *(r[j] for r in TABLE))):
            change = k == 4 and not j
            if change:
                p.rect(xs[k] - 17, y, 34, 7.65, PALE)
            p.text(
                xs[k],
                y + 3.82,
                "q / qo / qok" if change else t,
                9.3,
                RUST if change else TEAL if k == 1 else INK,
                MONO,
                change or k == 1,
                "center",
            )
    p.bar(14, 193.05, 196, 193.05)
    p.bar(55, 63, 55, 193.05)
    prose(
        p,
        203,
        "U oranžového políčka se podívej na začátek zbytku slova. Při qokaii vezmi qok.",
        "Stejně postupuj, zbývá-li právě qoky. Při qokai bez druhého i vezmi qo.",
        "V ostatních případech vezmi q. Ve všech třech případech přečteš jedno d.",
    )
    prose(
        p,
        226,
        "Proč můžeš věřit druhému i? Kdyby šlo o qo·ka·i nebo q·ok·a, další tah na šipce 4",
        "by musel začínat i. Takový tam není. A q·ok·y na konci slova také neprojde.",
        "Šipka 1 neumí samotné y. Nakonec si přečtené slovo zkus znovu zapsat.",
    )
    footer(
        p,
        "Podklad je tabulka při 17,5°. Písmena vybereš v protilehlé čtvrtině druhého kruhu, nejbližší opis čteš po směru hodin.",
        "Mezi písmeny postupuj k další šipce proti směru hodin. V každém sloupci je všech 17 možností.",
    )
    return p


def collision():
    p = page(3, "ZKOUŠKA JEDNOZNAČNOSTI", "Když se podíváš jen o písmeno dál")
    prose(
        p,
        41,
        "Zachovej tabulku i oba příklady. U prvního políčka na šipce 3 nech písaře vybrat",
        "délku opisu podle jediného dalšího písmene. Zkusíme každé takové pravidlo najednou.",
    )
    sub(p, 64, "Dvě volby už jsou určené")
    prose(
        p,
        74,
        "Aby vyšlo qokain, musí před místem 10 napsat qo. Pro qokaiin musí před místem 12",
        "napsat qok. Obě dělení jsou tu jediná i při zcela volné délce prvního opisu.",
    )
    table(
        p,
        93,
        (50, 116, 169),
        ("Políčka", "Pět tahů", "Výsledek"),
        [("1 10  9  6  3", "qo·ka·i·k·ar", "qokaikar"), ("1 12 16 11 12", "qok·ai·k·a·r", "qokaikar")],
        10,
        (2,),
    )
    block(
        p,
        134,
        "Stejný začátek, stejný konec, stejná délka předlohy",
        [
            "Obě cesty začnou na šipce 3 a skončí před šipkou 2. Můžeš za ně připojit libovolný",
            "stejný zbytek textu. Čtenář, který nezná předlohu, mezi těmi dvěma nerozhodne.",
        ],
        True,
    )
    prose(
        p,
        169,
        "Tahle kolize je vyrobená. Při použití původního pravidla I586 se ale dvě podobné",
        "kolize skutečně najdou v rukopisu. U obou lze v páru začít na stejné šipce 3.",
    )
    table(
        p,
        186,
        (41, 81, 123, 172),
        ("Místo v ZL", "Slovo", "První čtení", "Druhé čtení"),
        [
            ("f58v.23.7", "qokalar", "q·ok·a·l·ar", "qo·ka·l·a·r"),
            ("f112v.27.6", "qokeear", "q·ok·e·e·ar", "qok·e·e·a·r"),
        ],
        9,
    )
    prose(
        p,
        226,
        "Poznámka ze strany 1 ponechá u obou první čtení. Pokud bys na začátku qokeear",
        "neznal šipku, můžeš ovšem na dvojce přečíst také qo·k·e·e·ar. Dohoda o tom,",
        "kde začít, musí být pro písaře i čtenáře stejná.",
    )
    footer(
        p,
        "I586 volí na šipce 3 v prvním políčku q před opisem začínajícím o, qo před k a jinak qok.",
        "V důkazu povoluji libovolnou volbu pro každé následující písmeno. Omezení platí pro tuto tabulku a známé mezery.",
    )
    return p


def bound(folder):
    p = page(4, "MEZ PRAVIDLA", "O kolik by pomohla lepší poznámka")
    prose(
        p,
        41,
        "Povolím písaři zvláštní volbu mezi q, qo a qok pro každou z 307 možností, co přijde",
        "dál. Patří sem konec, jedno písmeno před koncem nebo některá ze 17 × 17 dvojic.",
        "Při dohodnuté první šipce musí každý zápis připouštět jen jednu předlohu.",
    )
    table(
        p,
        65,
        (57, 112, 147, 180),
        ("Volba na šipce 3", "Lichá folia", "Sudá folia", "Kolize"),
        [
            ("Volná při psaní", "8 516", "8 381", 194),
            ("I586", "8 466", "8 326", 185),
            ("Tři výjimky", "8 417", "8 269", 0),
            ("Nejlepší pro lichá", "8 432", "8 274", 0),
        ],
        9,
        (3,),
    )
    prose(
        p,
        121,
        "Počítám jednotlivé výskyty slov, kterým můžu vybrat první šipku. V posledním",
        "sloupci počítám výskyty na sudých foliích, které lze i z téže šipky číst vícekrát.",
    )
    sub(p, 144, "Proč nestačí přidat dalších pár výjimek")
    prose(
        p,
        155,
        "Za prvním políčkem přijde na šipce 2 místo 16, pak mezera. Lze získat qy, qoy",
        "nebo qoky. Na lichých foliích mají četnosti 1, 4 a 72. Vybereš jediné pravidlo,",
        "takže přijdeš přinejmenším o pět zápisů. Podobných nezávislých skupin je devět.",
    )
    losses = {r["group"]: int(r["group_loss"]) for r in rows(folder, "look_groups")}
    assert len(losses) == 9 and sum(losses.values()) == 84
    p.rect(14, 178, 182, 14, LIGHT)
    p.text(
        105,
        185,
        "8 516 − (" + " + ".join(str(x) for x in losses.values()) + ") = 8 432",
        11.65,
        DARK,
        MONO,
        True,
        "center",
    )
    prose(
        p,
        204,
        "Žádná z těch devíti skupin nesdílí započítaná slova s druhou. V největší stačí",
        "probrat sedm možností, které se mohou navzájem vylučovat. Volbu dosahující",
        "součtu 8 432 jsem také našla. Víc v rámci této tabulky z dvojic nezískáš.",
    )
    block(
        p,
        226,
        "Delší pohled písaře sám nevyřeší neznámou šipku.",
        [
            "I u tří výjimek zůstává na sudých foliích 1 505 slov s několika čteními, pokud",
            "neznáš vstupní šipku. Při plynulém psaní projde 1 z 1 900 víceslovných řádků.",
        ],
        True,
    )
    footer(
        p,
        "ZL, celé řádky P bez otazníků. 16 189 slov na lichých foliích a 16 145 na sudých. Mimo f57v, f66r, f108v a fRos.",
        "Maximalizuji počet výskytů u lichých folií. Naměřený počet na sudých patří jednomu takto získanému řešení.",
    )
    return p


def joints():
    p = page(5, "F75V", "Co musí písař udělat v mezeře")
    prose(
        p,
        41,
        "Na téže stránce najdeš tato dvě pokračování slova qokedy. Oba přepisy",
        "ZL a IT se v těchto dvojicích shodují. Prohlédni si pravé slovo.",
    )
    for j, (box, t, s) in enumerate(
        (((882, 775, 1314, 905), "f75v.14", "qokedy  qokedy"), ((1706, 2645, 2095, 2783), "f75v.60", "qokedy  qoky"))
    ):
        x = 14 + 93 * j
        window(p, "f75v", box, x, 57, 89)
        p.text(x + 44.5, 94.5, t, 9.3, GRAY, MONO, True, "center")
        p.text(x + 44.5, 102, s, 11.8, TEAL, MONO, True, "center")
    table(
        p,
        113,
        (44, 96, 148, 179),
        ("Slovo", "Vstupní políčka", "Začíná", "Končí před"),
        [("qokedy", "1 16 1 10 16", 2, 1), ("qoky", "1 16", 3, 1)],
        9,
        (2,),
    )
    prose(
        p,
        151,
        "Po slově vlevo stojíš vždy před šipkou 1. I kdybys znal celé předchozí slovo a první",
        "dvě písmena následujícího, vidíš v obou případech totéž. Přesto máš pokaždé začít",
        "jinde. Pomohl by pohled za druhé písmeno. Jednou uvidíš 1, podruhé konec slova.",
    )
    sub(p, 177, "Kolik přechodů se dá tímto způsobem zapamatovat")
    table(
        p,
        186,
        (51, 105, 143, 178),
        ("Po předchozím slově", "1 písmeno", "2 písmena", "3 písmena"),
        [("Ze 117 dvojic", 95, 111, 117), ("Ze 79 uvnitř", 59, 73, 79)],
        8.7,
        (1,),
    )
    prose(
        p,
        224,
        "Dovolila jsem samostatný pohyb po každém z osmi slov podle začátku následujícího.",
        "V tabulce je nejlepší počet správných kroků. Úplná volnost po třetím písmenu",
        "znamená, že už v těchto dvojicích není spor. Čtenář by stále potřeboval vlastní návod.",
    )
    footer(
        p,
        "Druhá stejná dvojice qokedy qokedy je na f75v.46. Výběr osmi slov zahrnuje i qokain, qokaiin, daiin, aiin, dy a qokeedy.",
        "Vnitřní dvojice mají navíc známé okolní slovo na každé straně. Při pouhém pokračování šipek projde 23 ze 117.",
    )
    return p


def aqua():
    p = page(6, "F39V.4", "Co když q vůbec není písmeno")
    window(p, "f39v", (778, 288, 1153, 375), 14, 41, 85)
    p.text(106, 45, "chodal  ykedy qokedy  dal", 10, INK, MONO, True)
    p.lines(
        106,
        55,
        [
            "Když čteš všechno jako písmena,",
            "na šipce 2 vyjdou tyto dvě řady.",
            "16 16 1 10 16     a     1 16 1 10 16.",
        ],
        5,
        9.45,
    )
    prose(
        p,
        79,
        "Ani při libovolném přiřazení 17 písmen jsem v 61 knihách obě slova za sebou nenašla.",
        "Změním tedy postup. Začínám pokaždé šipkou 1. Je-li první opis k nebo t, předřadím",
        "ještě tah šipky 2. Po y nebo na začátku řádku qo, jindy y. Tento tah nic nespotřebuje.",
    )
    table(
        p,
        102,
        (33, 75, 126, 173),
        ("Po", "Předloha", "Tahy", "Výsledek"),
        [
            ("l", "acua", "y·k·e·d·y", "ykedy"),
            ("y", "acua", "qo·k·e·d·y", "qokedy"),
            ("y", "accua", "qo·k·ee·d·y", "qokeedy"),
        ],
        8.3,
        (2,),
    )
    prose(
        p,
        146,
        "Pro ukázku jsem znovu pojmenovala místa. Na 16 je a, na 1 c a na 10 u. Dvě c na",
        "šipce 4 píšu najednou jako ee. Pokud za c jde políčko 4, musím odlišit e následované",
        "dalším e. Opíšu proto eey. Čtenář to pozná podle eeye. Šipka 3 neumí začít ye.",
    )
    sub(p, 172, "Tři shody pro opakované čtyřpísmenné slovo tohoto tvaru")
    table(
        p,
        181,
        (62, 143),
        ("Kniha", "Okolí v knize"),
        [
            ("Herbarium Egerton", "ex  aqua aqua  et"),
            ("Michael Scot", "de  aqua aqua  est"),
            ("Jacopone", "presunzione  iaci iaci  en"),
        ],
        7.8,
    )
    prose(
        p,
        224,
        "Za oběma slovy má být dal. V tomto postupu to je jediné písmeno. Všechny tři",
        "knihy mají delší slovo. S předchozím chodal si postup neporadí vůbec.",
    )
    prose(
        p,
        243,
        "Ani volba podle předchozího y neobstojí. Na 4 148 začátcích u k či t se známým",
        "sousedem se trefí 2 416krát. Prosté pravidlo „vždy qo“ se trefí 2 823krát.",
    )
    footer(
        p,
        "Shoda ZL a IT. Počítám začátky s qo, s y i bez obou značek. Slova aqua a acqua v této abecedě píšu acua a accua.",
        "Samostatně vyzkoušíš v aqua.py. Postup pro dare z prvních pěti stran má vlastní program look_two.py.",
    )
    return p


def check(folder):
    assert convert("dare dire", False) == ("qokain qokaiin", 3)
    assert convert("aire", False) == ("daiin", 3)
    assert convert("ire", False, 2) == ("aiin", 3)
    assert "".join(old(LEFT, 3)) == "".join(old(RIGHT, 3)) == "qokaikar"
    assert pieces(LEFT) != pieces(RIGHT)
    assert read("qoky", 3) == (1, 16) and read("qokedy", 2) == (1, 16, 1, 10, 16)
    assert water("acua acua accua", after="l") == "ykedy qokedy qokeedy"
    for loc, j, w in (("f58v.23", 7, "qokalar"), ("f112v.27", 6, "qokeear")):
        assert folio(loc.split(".")[0], "zl")[loc][j - 1].written == w
    totals = rows(folder, "look_counts")
    assert [int(r["same_start"]) for r in totals[:3]] == [185, 0, 194]
    assert [int(r["ok"]) for r in totals[:6]] == [8326, 8269, 8381, 8466, 8417, 8516]
    assert [int(r["covered"]) for r in rows(folder, "look_max") if r["src"] == "zl" and r["variant"] == "best"] == [
        8432,
        8274,
    ]
    assert [int(r["best"]) for r in rows(folder, "look_gaps") if r["policy"] in ("one", "two", "three")] == [
        95,
        111,
        117,
        59,
        73,
        79,
    ]
    assert len(rows(folder, "aqua_cases")) == 3
    a = [
        r
        for r in rows(folder, "aqua_heads")
        if (r["sample"], r["scope"], r["previous"]) == ("agreement", "visible", "all")
    ]
    assert len(a) == 1 and [int(a[0][k]) for k in ("total", "actual", "always_qo")] == [4148, 2416, 2823]


def run(folder):
    check(folder)
    with PdfPages(
        folder / "dare-dire.pdf", metadata={"Title": "Dare a dire na čtyři tahy", "CreationDate": None, "ModDate": None}
    ) as pdf:
        for builder in (first, reader_table, collision, lambda: bound(folder), joints, aqua):
            pdf.savefig(builder().fig)
        assert pdf.get_pagecount() == SIZE


if __name__ == "__main__":
    run(output(__doc__))
